"""Close-ups for `auto_look.py see --artifact`: a deck's slides or a canvas's artboards at a readable size, several to a picture.

This file plans the pictures and holds the lines that auto_look.py adds to the look script; close_ups.js holds what runs in the browser.
They follow the look's first picture. If none can be taken, a deck falls back to clicking through its first slides.
measure.js checks the text in each close-up, and its warnings go in the report.
"""

import hashlib
import json
import math
import os

HERE = os.path.dirname(os.path.realpath(__file__))
# Claude Code returns at most eleven pictures and 1,800,000 base64 characters (emulatorSetUp.ts), and shrinks a picture over 2000 pixels a side.
MAX_PICTURES = 10
MAX_BYTES = 1_300_000
FIRST_BYTES = 512_000  # Claude Code compresses a larger picture to this
WIDTH, HEIGHT, GAP, LABEL = 1868, 1264, 12, 24
TILE_HEIGHT = HEIGHT - LABEL - GAP
WIDE, NARROW = 1440, 916  # widest an artboard is drawn: WIDE in a small design, NARROW in one that would need over two pictures
SLIDE = (916, 515)        # a slide's size in the viewer
OVERLAP = 40              # pixels that the parts of a long page share
WINDOW = {"width": 1500, "height": 1320}
SECONDS, TILE_SECONDS = 45, 20
MEASURE_SECONDS = 8       # measuring stops once it has taken this long in all; it does not count toward SECONDS
MEASURED = 'The "measured" lines in the report are a partial list, and some may be intended, so check them against the pictures. '
INDEXES = ("deck.json", "canvas.json")


def files_of(project):
    return {os.path.relpath(os.path.join(at, name), project) for at, _, names in os.walk(project) for name in names}


def read(project, name):
    with open(os.path.join(project, name), encoding="utf-8", errors="surrogateescape") as f:
        return f.read()


def pieces_of(project):
    """The listed slides or artboards that have a file, by its path; the index's settings that all depend on; and the paths that are only listed or only a file."""
    files = files_of(project)
    if "deck.json" in files:
        index = json.loads(read(project, "deck.json"))
        pieces = {f"slides/{name}.html": {"slide": name} for name in index["order"]}
        drawn = {name for name in files if name.startswith("slides/") and name.endswith(".html")}
    elif "canvas.json" in files and "compat.json" not in files:  # a moved project has no canvas view
        index = json.loads(read(project, "canvas.json"))
        pages = [page["id"] for page in index.get("pages") or []]
        page = lambda board: pages.index(board["page"]) if board.get("page") in pages else 0
        size = lambda value: min(max(round(value), 40), 8000)
        pieces = {name: {"board": name, "page": page(board), "size": [size(board["w"]), size(board["h"])],
                         "radius": round(board.get("radius") or 0), "scrolls": board.get("expand") == "fill"}
                  for name, board in sorted(index["boards"].items(), key=lambda each: page(each[1]))
                  if not board.get("frameless")}  # a loose element, which makes sense only where it lies
        drawn = {name for name in files if name.endswith(".dc.html") and not name.startswith("ds/") and (name in pieces or name not in index["boards"])}
    else:
        return {}, {}, set()
    shared = {key: value for key, value in index.items() if key not in ("title", "order", "sections", "boards", "notes", "pages", "launch")}
    return {name: piece for name, piece in pieces.items() if name in drawn}, shared, drawn ^ set(pieces)


def fingerprints(project, pieces, shared):
    """For each piece, a hash of all that decides how it looks: shared, its entry and file, what it imports, and every file that is no piece."""
    digest = lambda value: hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()
    texts = {name: read(project, name) for name in files_of(project) - set(INDEXES)}
    hashes = {name: digest(text) for name, text in texts.items()}
    common = digest([shared, {name: hashes[name] for name in texts if name not in pieces}])
    # Any mention of a component's name counts as an import of it.
    imports = {name: {other for other in texts if other.endswith(".dc.html") and os.path.basename(other).split(".")[0] in text}
               for name, text in texts.items() if "<dc-import" in text}
    found = {}
    for name, piece in pieces.items():
        uses = {name}
        while more := {other for each in uses for other in imports.get(each, ())} - uses:
            uses |= more
        found[name] = digest([common, piece, {each: hashes[each] for each in uses}])
    return found


def tiles_of(name, piece, number, widest):
    """One tile, or one for each part of a page that would be too small to read whole."""
    if "slide" in piece:
        return [{**piece, "file": name, "label": f"Slide {number}: {name}", "w": SLIDE[0], "h": SLIDE[1]}]
    w, h = piece["size"]
    scale = min(1, widest / w)
    if TILE_HEIGHT / h >= 0.5 * min(1, WIDE / w):  # kept whole down to half size
        scale = min(scale, TILE_HEIGHT / h)
    tall = max(round(h * scale), 1)
    parts = max(math.ceil((tall - OVERLAP) / (TILE_HEIGHT - OVERLAP)), 1)
    step = (tall - OVERLAP) / parts
    return [{**piece, "file": name, "label": name + (f", part {n + 1} of {parts}" if parts > 1 else ""), "scale": scale,
             "top": round(n * step), "w": max(round(w * scale), 1), "h": math.floor(step + OVERLAP)} for n in range(parts)]


def pack(tiles):
    """The tiles in order, in rows, as a list of pictures."""
    pictures, x, y, bottom = [[]], GAP, LABEL, 0
    for tile in tiles:
        room = max(tile["w"], 200)  # for its label
        if x + room + GAP > WIDTH:
            x, y = GAP, bottom + GAP + LABEL
        if y + tile["h"] + GAP > HEIGHT:
            pictures.append([])
            x, y, bottom = GAP, LABEL, 0
        pictures[-1].append({**tile, "x": x, "y": y, "room": room})
        x, bottom = x + room + GAP, max(bottom, y + tile["h"])
    return pictures


def plan(project, uploads, theme, record):
    """What the look script needs, or None. said[n] and left[n] are for a look that made n pictures. said is printed outside the fence, so it holds no file name.
    record is a file of the fingerprints that earlier looks showed. Those pieces are skipped, unless that is all of them."""
    try:
        pieces, shared, odd = pieces_of(project)
    except Exception:  # the viewer shows what is wrong with the index
        return None
    if not pieces:
        return None
    deck = "slide" in next(iter(pieces.values()))
    prints = fingerprints(project, pieces, [shared, theme, sorted(files_of(uploads))])
    with open(record, "a+", encoding="utf-8") as f:
        f.seek(0)
        seen = f.read().split()
        wanted = {name for name in pieces if prints[name] not in seen}
        if not wanted:
            f.truncate(0)
            wanted = set(pieces)
    for widest in (WIDE, NARROW):
        pictures = pack([tile for n, name in enumerate(pieces, 1) if name in wanted for tile in tiles_of(name, pieces[name], n, widest)])
        if len(pictures) <= 2:
            break
    kind = "slides" if deck else "artboards"
    note = lambda what, names: [f"{what}: " + ", ".join(name[:100] for name in names[:30]) + (", and more" if names[30:] else "")] if names else []
    mismatch = note("no close-up, since it is in the index with no file or is a file not in the index", sorted(odd))
    said, left, shown = [f"No close-ups could be taken, so the pictures may miss {kind} or small text. "], [mismatch], []
    for n in range(1, min(len(pictures), MAX_PICTURES) + 1):
        rest = list(dict.fromkeys(tile["file"] for picture in pictures[n:] for tile in picture))
        words = f"The close-ups show {len(wanted) - len(rest)} of {len(pieces) + len(odd)} {kind}. Their grey background and labels are not part of the artifact. "
        if len(wanted) < len(pieces):
            words += "Those that an earlier look showed, unchanged since, are skipped. "
        if rest:
            words += "The report names those left out: run the same command again to see them, or say which you did not check. "
        said.append(words)
        left.append(mismatch + note("left out of the close-ups", rest))
        shown.append("".join(prints[tile["file"]] + "\n" for tile in pictures[n - 1] if tile["file"] not in rest))
    code = read(HERE, "close_ups.js") + read(HERE, "measure.js")
    return {"pictures": pictures[:MAX_PICTURES], "said": said, "left": left, "window": None if deck else WINDOW,
            "shown": shown, "record": record, "measured": MEASURED, "measureSeconds": MEASURE_SECONDS,
            "bytes": MAX_BYTES, "firstBytes": FIRST_BYTES, "seconds": SECONDS, "tileSeconds": TILE_SECONDS,
            **{name: f"(given) => {{\n{code}\nreturn {name}(given);\n}}" for name in ("show", "join", "hideText", "showText", "measure")}}


# The same steps for each look script, put ahead of its clicks. Playwright's own time limits do not end a call into a frozen page, so a timer stops serve.
# The files are WebP under a .png name: Claude Code takes only that name, and goes by the content.
PY_AT = "        if CLICKS and not artifact:\n"
PY = """        import base64, signal, time
        plan = %r
        found, measured, spent = [], [], 0
        signal.signal(signal.SIGALRM, lambda *_: serve.terminate())
        try:
            signal.alarm(plan["tileSeconds"])
            end, room = time.monotonic() + plan["seconds"], plan["bytes"] - min(os.path.getsize(shots[0]), plan["firstBytes"])
            if plan["window"]:
                page.set_viewport_size(plan["window"])
            at = artifact.frame_element().bounding_box()
            for n, tiles in enumerate(plan["pictures"]):
                for tile in tiles:
                    if time.monotonic() > end + spent:
                        raise TimeoutError()
                    signal.alarm(plan["tileSeconds"])
                    x, y, w, h, tile["below"] = artifact.evaluate(plan["show"], tile)
                    clip = {"x": at["x"] + x, "y": at["y"] + y, "width": w, "height": h}
                    shoot = lambda: base64.b64encode(page.screenshot(clip=clip, type="jpeg", quality=95)).decode()
                    image = shoot()
                    if spent < plan["measureSeconds"]:
                        began = time.monotonic()
                        signal.alarm(plan["tileSeconds"])
                        try:
                            texts = artifact.evaluate(plan["hideText"], tile)
                            found = page.evaluate(plan["measure"], {"tile": tile, "texts": texts, "image": image, "bare": shoot(), "found": found})
                        except Exception:  # the close-up is still shown
                            pass
                        clicks, CLICKS = CLICKS, []  # no more pictures of any kind if the letters stay hidden
                        artifact.evaluate(plan["showText"])
                        CLICKS = clicks
                        spent += time.monotonic() - began
                    tile["image"] = image
                joined = base64.b64decode(page.evaluate(plan["join"], {"tiles": tiles, "bytes": room / (len(plan["pictures"]) - n)}))
                room -= len(joined)
                if room < 0:
                    raise OverflowError()
                with open(f"{out}/look-{n + 1}.png", "wb") as f:
                    f.write(joined)
                shots.append(f.name)
                CLICKS, measured = [], [each["line"] for each in found]
        except Exception:
            pass
        signal.alarm(0)
        with open(plan["record"], "a") as f:
            f.writelines(plan["shown"][:len(shots) - 1])
        notes += plan["left"][len(shots) - 1] + measured
        close_ups = plan["said"][len(shots) - 1] + (plan["measured"] if measured else "")
"""
JS_AT = "    if (CLICKS.length && !artifact) "
JS = """    const plan = %s;
    let found = [], measured = [], spent = 0;
    const alarm = setTimeout(() => serve.kill("SIGTERM"), plan.tileSeconds * 1000);
    try {
      const end = Date.now() + plan.seconds * 1000, call = (code) => new Function("given", "return (" + code + ")(given)");
      let room = plan.bytes - Math.min(fs.statSync(shots[0]).size, plan.firstBytes);
      if (plan.window) await page.setViewportSize(plan.window);
      const at = await (await artifact.frameElement()).boundingBox();
      for (const [n, tiles] of plan.pictures.entries()) {
        for (const tile of tiles) {
          if (Date.now() > end + spent) throw new Error("time");
          alarm.refresh();
          const [x, y, width, height, below] = await artifact.evaluate(call(plan.show), tile);
          const clip = { x: at.x + x, y: at.y + y, width, height };
          const shoot = async () => (await page.screenshot({ clip, type: "jpeg", quality: 95 })).toString("base64");
          const image = await shoot();
          if (spent < plan.measureSeconds * 1000) {
            const began = Date.now();
            alarm.refresh();
            try {
              const texts = await artifact.evaluate(call(plan.hideText), tile);
              found = await page.evaluate(call(plan.measure), { tile: { ...tile, below }, texts, image, bare: await shoot(), found });
            } catch {} // the close-up is still shown
            const clicks = CLICKS.splice(0); // no more pictures of any kind if the letters stay hidden
            await artifact.evaluate(call(plan.showText));
            CLICKS.push(...clicks);
            spent += Date.now() - began;
          }
          Object.assign(tile, { below, image });
        }
        const joined = Buffer.from(await page.evaluate(call(plan.join), { tiles, bytes: room / (plan.pictures.length - n) }), "base64");
        if ((room -= joined.length) < 0) throw new Error("bytes");
        const name = out + "/look-" + (n + 1) + ".png";
        fs.writeFileSync(name, joined);
        shots.push(name);
        CLICKS.length = 0;
        measured = found.map((each) => each.line);
      }
    } catch {}
    clearTimeout(alarm);
    fs.appendFileSync(plan.record, plan.shown.slice(0, shots.length - 1).join(""));
    notes.push(...plan.left[shots.length - 1], ...measured);
    const closeUps = plan.said[shots.length - 1] + (measured.length ? plan.measured : "");
"""


def change(planned, node):
    """The (old, new) pair that adds the close-ups to a look script."""
    return (JS_AT, JS % json.dumps(planned) + JS_AT) if node else (PY_AT, PY % (planned,) + PY_AT)
