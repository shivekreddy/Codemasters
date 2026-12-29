// The browser's half of close_ups.py. The data attributes are the Slides and Design editors' (appifacts, in the apps repository).
const sleep = (ms) => new Promise((done) => setTimeout(done, ms));
const painted = () => new Promise((done) => requestAnimationFrame(() => requestAnimationFrame(done)));
const find = (selector) => document.querySelector(selector);

async function until(found) {
  for (const end = Date.now() + 8000; Date.now() < end; await sleep(25)) {
    const it = found();
    if (it) return it;
  }
  throw new Error("not found");
}

async function settle(root) {
  for (const animation of root.getAnimations({ subtree: true })) {
    try { animation.finish(); } catch {} // an endless one cannot finish
  }
  const images = [...root.querySelectorAll("img")].map((image) => image.decode().catch(() => {}));
  await Promise.race([Promise.all([root.ownerDocument.fonts.ready, ...images]), sleep(1500)]);
  await painted();
}

async function showSlide({ slide }) {
  const id = CSS.escape(slide);
  (await until(() => find(`[role=option][data-slide-id="${id}"]`))).click();
  const surface = await until(() => find(`[data-slides-editor] [data-slide-surface="${id}"]`));
  await painted();
  await settle(surface);
  if (surface.querySelector("iframe")) await sleep(700); // an embed, which settle cannot see into
  const { x, y, width, height } = surface.getBoundingClientRect();
  return [x, y, width, height, 0];
}

async function showBoard({ board, page, size, radius, scrolls, scale, top, w, h }) {
  const selector = `[data-mega-frame="${CSS.escape(board)}"]`;
  const back = find("[data-testid=mega-collapse]");
  if (back) { // the design opened full window
    back.click();
    await until(() => !find("[data-testid=mega-collapse]"));
    await sleep(400);
  }
  const running = () => !find(selector + " [data-testid=mega-artboard-loading]") && find(selector + " iframe");
  const wasRunning = running();
  if (!find(selector)) {
    find("[data-testid=dc-pages]:not([aria-expanded=true])")?.click();
    (await until(() => document.querySelectorAll("[data-dc-page-row]")[page]?.querySelector("[data-kit=MenuItem]"))).click();
  }
  const holder = await until(() => find(selector));
  if (!holder.querySelector("iframe")) { // the editor runs only the artboards near the window: scroll to this one
    const { x, y } = holder.getBoundingClientRect();
    find("[data-mega-surface]").dispatchEvent(new WheelEvent("wheel", { deltaX: x - innerWidth / 2, deltaY: y - innerHeight / 2, bubbles: true, cancelable: true }));
  }
  const frame = await until(running);
  // As a popover the frame is drawn over the editor and free of the canvas's zoom, without being loaded again.
  for (const last of document.querySelectorAll("iframe[popover]")) {
    last.popover = null;
    last.style.cssText = last.dataset.styleBefore;
  }
  frame.dataset.styleBefore = frame.style.cssText;
  frame.popover = "manual";
  frame.showPopover();
  frame.style.cssText = `position:fixed; inset:0 auto auto 0; margin:0; padding:0; border:0; max-width:none; background:#fff;
    border-radius:${radius}px; box-shadow:0 0 0 ${radius}px #777;
    width:${size[0]}px; height:${size[1]}px; transform-origin:0 0; transform:translateY(${-top}px) scale(${scale})`;
  await sleep(wasRunning ? 150 : 600);
  const root = frame.contentDocument?.documentElement ?? frame;
  await settle(root);
  return [0, 0, w, h, scrolls ? root.scrollHeight - size[1] : 0];
}

// Runs in the artifact's frame. Brings a tile on screen and gives its place there, then how far a page runs past its frame.
function show(tile) {
  return "slide" in tile ? showSlide(tile) : showBoard(tile);
}

// Runs in the viewer's own page, which the artifact cannot reach. Gives one picture of the tiles, in base64. Quality drops, to a floor, until it fits bytes.
async function join({ tiles, bytes }) {
  const canvas = document.createElement("canvas");
  canvas.width = Math.max(...tiles.map((tile) => tile.x + tile.room)) + tiles[0].x;
  canvas.height = Math.max(...tiles.map((tile) => tile.y + tile.h)) + tiles[0].x;
  const pen = canvas.getContext("2d");
  pen.fillStyle = "#777";
  pen.fillRect(0, 0, canvas.width, canvas.height);
  pen.fillStyle = "#fff";
  pen.font = "16px sans-serif";
  for (const { image, label, below, x, y, w, h, room } of tiles) {
    const shot = await createImageBitmap(new Blob([Uint8Array.from(atob(image), (c) => c.charCodeAt(0))]));
    const fit = Math.min(1, w / shot.width, h / shot.height);
    pen.drawImage(shot, x, y, shot.width * fit, shot.height * fit);
    pen.fillText(below > 40 ? label + " (scrolls " + Math.round(below) + "px past its frame; that part is not shown)" : label, x, y - 6, room);
  }
  let data;
  for (const quality of [0.85, 0.6, 0.35]) {
    data = canvas.toDataURL("image/webp", quality).split(",")[1];
    if (data.length * 0.75 <= bytes) break;
  }
  return data;
}
