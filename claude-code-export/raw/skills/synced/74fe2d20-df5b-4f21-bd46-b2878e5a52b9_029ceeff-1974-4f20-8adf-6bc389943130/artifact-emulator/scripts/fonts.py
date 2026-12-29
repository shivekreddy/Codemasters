"""Google Fonts for a look, in a session whose network refuses Google's font hosts.

The artifact service adds the font families that an artifact links to the zip of its type's files: SHEET, with one @font-face
rule a line, and the .woff2 files beside it. This file holds the lines that auto_look.py adds to the look script to answer the
page's requests from them. A request that they do not answer goes on to the emulator's network guard, like any other.
"""

import json
import os
import re

SHEET = "emulator-fonts/fonts.css"
FAMILY_RE = re.compile(rb"(?:family=|\|)([\w+% ]{1,100})")
MAX_REQUESTS = 1000  # a page that never stops requesting fonts would otherwise hang the look

# Runs in an empty tab. Google has more fonts and alphabets than the zip, so a session that can reach it keeps using it.
REACHES_GOOGLE = """(async () => {
  const signal = AbortSignal.timeout(1500);
  const sheet = await (await fetch("https://fonts.googleapis.com/css2?family=Inter", { signal })).text();
  return (await fetch(sheet.match(/https:..fonts.gstatic[^)]+/)[0], { signal })).ok;
})().catch(() => false)"""
# The emulator can log that request as refused, which Claude would take to mean that no font loaded.
NOTE = "not an error: only these Google Fonts load here, from local copies of their Latin letters: "
# Reading a width lays the page out, which starts loading the fonts that it uses.
LOADED = "(document.body?.offsetWidth, document.fonts.status === 'loaded')"

# The same steps for each look script. The first picture waits, up to 5 seconds, until the fonts have loaded and none was requested for 0.3.
PY = r"""import contextlib, time, urllib.parse
        fonts_dir, fonts_asked = os.path.join(TYPE_FILES, "emulator-fonts"), {}
        def answer_font(route):
            with contextlib.suppress(Exception):  # the frame has gone, or a worker asked
                fonts_asked[route.request.frame] = time.monotonic()
            address, headers = urllib.parse.urlsplit(route.request.url), {"access-control-allow-origin": "*"}
            names = {name.split(":")[0].lower() for name in "|".join(urllib.parse.parse_qs(address.query).get("family", [])).split("|")}
            rules = "\n".join(rule for rule, name in font_rules if name.lower() in names)
            with contextlib.suppress(Exception):  # the look has ended
                if address.path[1:] in font_files:
                    route.fulfill(path=fonts_dir + address.path, content_type="font/woff2", headers=headers)
                elif rules:
                    route.fulfill(body=rules.replace("url(", "url(https://fonts.gstatic.com/"), content_type="text/css", headers=headers)
                else:
                    route.continue_()
        def wait_for_fonts():
            end = time.monotonic() + 5
            while fonts_asked and (began := time.monotonic()) < end:
                for frame in list(fonts_asked):
                    with contextlib.suppress(Exception):
                        frame.wait_for_function(%(loaded)s, polling=50, timeout=max((end - time.monotonic()) * 1000, 1))
                if began - max(fonts_asked.values()) > 0.3:
                    break
                page.wait_for_timeout(50)
        with contextlib.suppress(Exception):  # a look without fonts is better than none
            with open(fonts_dir + "/fonts.css", encoding="utf-8") as sheet:
                font_rules = re.findall(r'(?m)^(@font-face\{font-family:"([^"]+)".*)', sheet.read())
            font_files = [name for name in os.listdir(fonts_dir) if name.endswith(".woff2")]
            with contextlib.closing(browser.contexts[0].new_page()) as tab:
                if not tab.evaluate(%(reaches)s):
                    page.route(re.compile(r"^https://fonts\.(googleapis|gstatic)\.com/"), answer_font, times=%(most)d)
                    notes.append(%(note)s + ", ".join(sorted({name for _, name in font_rules}))[:300])
        """
JS = r"""const fontsDir = path.join(TYPE_FILES, "emulator-fonts"), fontsAsked = new Map();
    const waitForFonts = async () => {
      for (let end = Date.now() + 5000, began; fontsAsked.size && (began = Date.now()) < end; await page.waitForTimeout(50)) {
        for (const frame of [...fontsAsked.keys()])
          await frame.waitForFunction(%(loaded)s, null, { polling: 50, timeout: Math.max(end - Date.now(), 1) }).catch(() => {});
        if (began - Math.max(...fontsAsked.values()) > 300) break;
      }
    };
    try {
      const fontRules = [...fs.readFileSync(fontsDir + "/fonts.css", "utf8").matchAll(/^@font-face\{font-family:"([^"]+)".*/gm)];
      const fontFiles = fs.readdirSync(fontsDir).filter((name) => name.endsWith(".woff2"));
      const answerFont = async (route) => {
        try { fontsAsked.set(route.request().frame(), Date.now()); } catch {}
        const address = new URL(route.request().url()), headers = { "access-control-allow-origin": "*" };
        const names = address.searchParams.getAll("family").join("|").split("|").map((name) => name.split(":")[0].toLowerCase());
        const rules = fontRules.filter(([, name]) => names.includes(name.toLowerCase())).map(([rule]) => rule).join("\n");
        if (fontFiles.includes(address.pathname.slice(1))) return route.fulfill({ path: fontsDir + address.pathname, contentType: "font/woff2", headers });
        return rules ? route.fulfill({ body: rules.replaceAll("url(", "url(https://fonts.gstatic.com/"), contentType: "text/css", headers }) : route.continue();
      };
      const tab = await browser.contexts()[0].newPage();
      if (!(await tab.evaluate(%(reaches)s).finally(() => tab.close()))) {
        await page.route(/^https:\/\/fonts\.(googleapis|gstatic)\.com\//, (route) => answerFont(route).catch(() => {}), { times: %(most)d });
        notes.push(%(note)s + cut([...new Set(fontRules.map(([, name]) => name))].sort().join(", "), 300));
      }
    } catch {}
    """


def changes(type_files, node):
    """The (old, new) pairs that add the fonts to a look script; none if the type's files came without fonts."""
    sheet = os.path.join(type_files, SHEET)
    if not (type_files and os.path.isfile(sheet) and os.path.getsize(sheet)):
        return []
    lines = (JS if node else PY) % {"reaches": json.dumps(REACHES_GOOGLE), "loaded": json.dumps(LOADED), "note": json.dumps(NOTE), "most": MAX_REQUESTS}
    opens, shoots, wait = (("await page.goto(url)", "await page.screenshot({ path: shots[0] })", "await waitForFonts(); ") if node
                           else ("page.goto(url)", "page.screenshot(path=shots[0])", "wait_for_fonts(); "))
    return [(opens, lines + opens), (shoots, wait + shoots)]


def linked(project):
    """The Google Fonts families that the files under project link, in lower case."""
    found = set()
    for at, _, names in os.walk(project):
        for name in names:
            with open(os.path.join(at, name), "rb") as f:
                for link in f.read().split(b"fonts.googleapis.com/css")[1:33]:
                    found.update(FAMILY_RE.findall(re.split(rb"[\"'`)>\n]| (?![A-Z0-9])", link[:1024])[0]))
    return sorted({re.sub(r"\+|%20", " ", name.decode()).lower() for name in found})[:100]
