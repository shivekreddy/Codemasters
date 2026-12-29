// Finds text in a close-up that is cut off, overlapped or faint, and web pages that do not fit their frame. It is appended to close_ups.js.
// close_ups.py calls hideText, takes a second screenshot that shows what is behind each word, then calls measure and showText.
// A box is [left, top, right, bottom].
const STOP_AT = Date.now() + 3000; // each call stops then, so that a dense page cannot use up its close-up's time limit
const MAX_FOUND = 8, MAX_ALIKE = 2, MIN_CONTRAST = 3;
const KINDS = ["frame", "cut", "overlap", "covered", "split", "faint", "crossed"]; // most important first
const NO_LETTERS = "* { -webkit-text-fill-color: transparent !important; text-decoration-color: transparent !important; transition: none !important }"
  + "text, text * { fill: transparent !important }";
const boxOf = ({ left, top, right, bottom }) => [left, top, right, bottom];
const shared = (a, b) => [Math.max(a[0], b[0]), Math.max(a[1], b[1]), Math.min(a[2], b[2]), Math.min(a[3], b[3])];
const past = (box, edge) => Math.max(edge[0] - box[0], edge[1] - box[1], box[2] - edge[2], box[3] - edge[3]);
const newPen = (w, h) => new OffscreenCanvas(w, h).getContext("2d", { willReadFrequently: true });

function rgba(color) { // transparent if it is not a plain color
  const pen = rgba.pen ??= newPen(1, 1);
  pen.clearRect(0, 0, 1, 1);
  pen.fillStyle = CSS.supports("color", color) ? color : "transparent";
  pen.fillRect(0, 0, 1, 1);
  const [red, green, blue, alpha] = pen.getImageData(0, 0, 1, 1).data;
  return [red, green, blue, alpha / 255];
}

// What an element's ancestors do to its text. Text past clip is cut off. Text past view is out of sight on purpose: it scrolls or ends in an ellipsis.
function surroundings(element, root, clip, view) {
  let opacity = 1, skip = false, escapes = false, scroller;
  for (let at = element; at && at !== root; at = at.parentElement) {
    const style = getComputedStyle(at), box = boxOf(at.getBoundingClientRect());
    opacity *= style.opacity;
    // Rotated or flipped text has no upright box, and gradient text has no single color.
    const matrix = at.getCTM?.() ?? new DOMMatrix(style.transform);
    skip ||= Math.abs(matrix.b) > 0.01 || matrix.a < 0 || style.rotate !== "none" || style.writingMode !== "horizontal-tb"
      || at.localName === "textPath" || style.backgroundClip === "text";
    if (escapes && style.position === "static" && style.transform === "none") continue; // this one does not clip an absolutely placed child
    escapes = /absolute|fixed/.test(style.position);
    if (style.overflow === "visible" || at.localName === "body" || style.display === "contents") continue;
    const collapsed = Math.min(box[2] - box[0], box[3] - box[1]) < 2;
    if (/auto|scroll/.test(style.overflow)) scroller = at;
    if (collapsed || scroller === at || style.textOverflow === "ellipsis" || style.webkitLineClamp !== "none") view = shared(view, box);
    else clip = shared(clip, box);
  }
  return { opacity, skip, clip, view, scroller };
}

// What lies over the middle of a word: "nothing", "solid", "other" (it may be see-through) or "intended" (such as a dialog's backdrop or a fixed tab bar).
function above(element, box, scroller) {
  const stack = element.ownerDocument.elementsFromPoint((box[0] + box[2]) / 2, (box[1] + box[3]) / 2);
  const kinds = stack.slice(0, Math.max(stack.indexOf(element), 0)).filter((each) => each.checkVisibility({ opacityProperty: true })).map((each) => {
    const style = getComputedStyle(each), alpha = rgba(style.backgroundColor)[3] * style.opacity;
    if (each.contains(element) || style.mixBlendMode !== "normal" || /blur/.test(style.filter)) return "other"; // an ancestor here is its ::before or ::after
    const backdrop = alpha > 0.1 && alpha < 1 && Math.min(each.offsetWidth, each.offsetHeight) >= 300;
    const floats = /fixed|sticky/.test(style.position) || (scroller && !scroller.contains(each)) || each.matches("dialog, [role=dialog], [role=menu], [role=listbox]");
    return backdrop || (alpha && floats) ? "intended" : alpha === 1 ? "solid" : "other";
  });
  return ["intended", "solid", "other"].find((kind) => kinds.includes(kind)) ?? "nothing";
}

// Runs in the artifact's frame, after show. Makes the tile's letters transparent, and gives its texts as JSON, with boxes in the screenshot's pixels.
async function hideText({ slide, scrolls, size, scale = 1, top = 0 }) {
  const root = size ? document.querySelector("iframe[popover]").contentDocument.documentElement
    : document.querySelector(`[data-slides-editor] [data-slide-surface="${CSS.escape(slide)}"]`);
  const doc = root.ownerDocument, edge = size ? [0, 0, ...size] : boxOf(root.getBoundingClientRect());
  const placed = (box) => box.map((value, n) => (value - edge[n % 2]) * scale - (n % 2 ? top : 0));
  const pen = doc.createElement("canvas").getContext("2d"), range = doc.createRange(), texts = [];
  const walker = doc.createTreeWalker(root.querySelector(":modal") ?? root, NodeFilter.SHOW_TEXT);
  for (let node; Date.now() < STOP_AT && (node = walker.nextNode());) {
    const element = node.parentElement;
    if (!node.data.trim() || !element.checkVisibility({ visibilityProperty: true }) || element.matches("details:not([open])")) continue;
    if (element.closest(":disabled, [aria-disabled=true], [inert]")) continue;
    const { opacity, skip, clip, view, scroller } = surroundings(element, root, edge, [-Infinity, -Infinity, Infinity, scrolls ? edge[3] : Infinity]);
    if (skip || opacity < 0.05) continue;
    const style = getComputedStyle(element), svg = element.ownerSVGElement, words = [];
    pen.font = [style.fontStyle, style.fontWeight, style.fontSize, style.fontFamily].join(" ");
    for (const { 0: word, index } of node.data.matchAll(/\S{1,80}/g)) {
      if (Date.now() > STOP_AT) break;
      range.setStart(node, index);
      range.setEnd(node, index + word.length);
      const [line, next] = [...range.getClientRects()].filter((rect) => rect.width);
      if (!line || !/[\p{L}\p{N}]/u.test(word)) continue;
      // A line's box is taller than its letters, so tight headings would seem to overlap.
      const ink = pen.measureText(style.textTransform === "uppercase" ? word.toUpperCase() : word);
      const zoom = line.height / (ink.fontBoundingBoxAscent + ink.fontBoundingBoxDescent), baseline = line.top + ink.fontBoundingBoxAscent * zoom;
      const box = [line.left, baseline - ink.actualBoundingBoxAscent * zoom, line.right, baseline + ink.actualBoundingBoxDescent * zoom];
      if (past(box, view) > 0 || box[2] <= clip[0] || box[0] >= clip[2]) continue; // wholly to one side is usually a closed drawer or a carousel
      const over = above(element, box, scroller);
      const split = next?.top > line.top + 2 && next.height > line.height - 1 && style.hyphens !== "auto" && /^[\p{Script=Latin}\d\p{Sc}.,%@]+$/u.test(word);
      if (over !== "intended") words.push({ word, box: placed(box), over, split, cut: past(box, clip) > Math.max(3 * zoom, line.height / 10) });
    }
    texts.push({ text: node.data.trim().slice(0, 200), words, color: svg ? style.fill : style.webkitTextFillColor, opacity: opacity * (svg ? style.fillOpacity : 1),
      huge: parseFloat(style.fontSize) >= 90, highlighted: style.backgroundImage !== "none",
      outlined: style.textShadow !== "none" || (svg ? style.stroke !== "none" : style.webkitTextStrokeWidth !== "0px") });
  }
  const sheet = globalThis.noLetters = new doc.defaultView.CSSStyleSheet();
  sheet.replaceSync(NO_LETTERS);
  doc.adoptedStyleSheets.push(sheet);
  await painted();
  return JSON.stringify(texts);
}

// Runs in the artifact's frame. Transitions stay off, or the letters would fade back in during the next screenshot.
function showText() {
  globalThis.noLetters?.replaceSync("* { transition: none !important }");
}

const differ = (a, b) => Math.max(Math.abs(a[0] - b[0]), Math.abs(a[1] - b[1]), Math.abs(a[2] - b[2]));
const hex = (color) => "#" + color.map((value) => Math.round(value).toString(16).padStart(2, "0")).join("");
const median = (list, by) => list.toSorted((a, b) => by(a) - by(b))[list.length >> 1];
const quote = (text) => "'" + String(text).replace(/\s+/g, " ").replace(/^(.{40}).+/su, "$1…") + "'";

function contrast(a, b) { // as WCAG defines it
  const linear = (value) => value <= 10 ? value / 3294.6 : ((value / 255 + 0.055) / 1.055) ** 2.4;
  const [x, y] = [a, b].map(([red, green, blue]) => 0.2126 * linear(red) + 0.7152 * linear(green) + 0.0722 * linear(blue) + 0.05);
  return Math.max(x / y, y / x);
}

// The colors inside a box, by row. A large box is sampled.
function pixels({ data, width }, [left, top, right, bottom]) {
  const steps = (from, to, most) => Array.from({ length: Math.min(to - from, most) }, (_, n) => Math.round(from + n * Math.max(1, (to - from) / most)));
  const columns = steps(left, right, 400);
  return steps(top, bottom, 80).map((y) => columns.map((x) => [0, 1, 2].map((n) => data[(y * width + x) * 4 + n])));
}

// What the two screenshots say about one word, or nothing if it is not wholly inside them.
function examine({ box, over }, [red, green, blue, alpha], drawn, bare) {
  if (Date.now() > STOP_AT || !(past(box, [0, 0, bare.width - 1, bare.height - 1]) <= 0)) return;
  const inset = (box[3] - box[1]) / 10, inner = [box[0] + inset, box[1] + inset, box[2] - inset, box[3] - inset];
  const rows = pixels(bare, inner), all = rows.flat();
  if (all.length < 12) return;
  const behind = median(all, ([r, g, b]) => r + 2 * g + b), color = [red, green, blue].map((value, n) => value * alpha + behind[n] * (1 - alpha));
  const letters = pixels(drawn, inner).flat().filter((each, n) => differ(each, all[n]) >= 12);
  // A filter or blend mode can draw the letters stronger than their CSS color.
  const ratio = contrast(color, behind), faint = ratio < MIN_CONTRAST && letters.filter((each) => contrast(each, behind) >= MIN_CONTRAST * 1.1).length <= letters.length / 10;
  // A line leaves a sharp change of color in many of the word's rows (down), its columns (across), or both if it is diagonal.
  const flat = all.filter((each) => differ(each, behind) < 12).length >= all.length * 0.4; // false on most photos
  const down = rows.filter((row) => row.some((each, x) => x > 1 && differ(each, row[x - 2]) > 30)).length / rows.length;
  const across = rows[0].filter((_, x) => rows.some((row, y) => y > 1 && differ(row[x], rows[y - 2][x]) > 30)).length / rows[0].length;
  return { box, color, behind, ratio, faint, covered: over === "solid" || (over === "other" && !letters.length && !faint),
    crossed: flat && letters.length > 0 && (down >= 0.6 || across >= 0.5 || (down >= 0.35 && across >= 0.2)) };
}

function overlap(a, b) {
  const [left, top, right, bottom] = shared(a, b);
  return Math.min(right - left, bottom - top) > Math.min(a[3] - a[1], b[3] - b[1]) / 4;
}

// Adds one tile's warnings to found, the list so far, and gives the most important of them. Each text's color is [red, green, blue, alpha].
function warnings(tile, texts, drawn, bare, found) {
  const add = (kind, words, key = words) => {
    const alike = found.filter((each) => each.kind === kind && (kind === "frame" || each.file === tile.file));
    if (alike.length >= MAX_ALIKE || alike.some((each) => each.key === key)) return;
    found.push({ kind, key, file: tile.file, line: "measured in " + tile.file.slice(0, 100) + ": " + words });
  };
  if (tile.scrolls && tile.top + tile.h >= tile.size[1] * tile.scale - 3) { // the last part of a web page
    const rows = [...Array(drawn.height - 2).keys()], corner = tile.radius * tile.scale;
    const used = (y) => pixels(drawn, [corner + 2, y, drawn.width - corner - 20, y + 1])[0].some((each, _, row) => differ(each, row[0]) >= 8);
    const gap = drawn.height - rows.findLastIndex(used), centered = !tile.top && rows.findIndex(used) > gap / 2, empty = Math.round(gap / tile.scale);
    if (tile.below > 40) add("frame", "the content is " + Math.round(tile.below) + "px taller than the frame", tile.file);
    else if (empty >= 160 && !centered) add("frame", "the bottom " + empty + "px of the frame is empty", tile.file);
  }
  const earlier = [];
  for (const { text, words, color, huge, highlighted, outlined } of texts) {
    if (Date.now() > STOP_AT) break;
    const inside = words.flatMap((word) => !word.cut && examine(word, color, drawn, bare) || []), seen = inside.filter((word) => !word.covered);
    const typical = median(seen, (word) => -word.ratio), split = words.find((word) => word.split);
    if (huge && (color[3] < 0.3 || (words.length === 1 && typical?.ratio < 1.5))) continue; // a watermark
    if (words.some((word) => word.cut)) add("cut", quote(text) + " is cut off");
    if (split) add("split", quote(split.word) + " breaks across two lines");
    if (seen.length < inside.length) add("covered", quote(text) + " is covered by something drawn over it");
    const other = earlier.find((each) => each.text !== text && each.seen.some((a) => seen.some((b) => overlap(a.box, b.box))));
    if (other) add("overlap", quote(other.text) + " overlaps " + quote(text));
    earlier.push({ text, seen });
    if (outlined) continue;
    if (typical?.faint) {
      const ratio = Math.min(typical.ratio, MIN_CONTRAST - 0.1).toFixed(1);
      add("faint", quote(text) + " has low contrast, " + ratio + ":1 (" + hex(typical.color) + " on " + hex(typical.behind) + ")", color + ratio);
    }
    if (!huge && !highlighted && seen.some((word) => word.crossed)) add("crossed", "a line or edge runs through " + quote(text));
  }
  return found.sort((a, b) => KINDS.indexOf(a.kind) - KINDS.indexOf(b.kind)).slice(0, MAX_FOUND);
}

// Runs in the viewer's own page, so the artifact never gets the screenshots and cannot lengthen the warnings.
async function measure({ tile, texts, image, bare, found }) {
  const decoded = async (base64) => {
    const shot = await createImageBitmap(new Blob([Uint8Array.from(atob(base64), (c) => c.charCodeAt(0))])), pen = newPen(shot.width, shot.height);
    pen.drawImage(shot, 0, 0);
    return pen.getImageData(0, 0, shot.width, shot.height);
  };
  const colored = JSON.parse(texts).flatMap((text) => {
    const [red, green, blue, alpha] = rgba(text.color);
    return alpha ? { ...text, color: [red, green, blue, alpha * Math.min(1, Math.max(0, text.opacity))] } : [];
  });
  return warnings(tile, colored, await decoded(image), await decoded(bare), found);
}
