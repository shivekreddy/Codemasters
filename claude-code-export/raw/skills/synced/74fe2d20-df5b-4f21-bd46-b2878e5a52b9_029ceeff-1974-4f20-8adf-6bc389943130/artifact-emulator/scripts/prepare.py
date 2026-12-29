#!/usr/bin/env python3
"""Put in place what claude-code-server fetched for a look: `auto_look.py see --artifact <slug>` runs this. The server makes the
artifact service's tool calls just before that command runs, and saves a list of what they saved. Set-up, unpacking and every file
go through the same scripts and checks as when Claude runs them one by one. Prints one JSON line: what the look takes.
"""

import glob
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.realpath(__file__))
PYTHON = "/usr/bin/python3"
SLUG_RE = re.compile(r"[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}")
LIST_RE = re.compile(r"emulator-list-[0-9a-z-]{1,64}\.json")
MAX_LIST_BYTES = 1024 * 1024
MAX_LIST_AGE_S = 120
MAX_ROWS = 200
MAX_PARTS = 8  # of 4 MiB each: the most that an upload can be
MAX_TOTAL_BYTES = 64 * 1024 * 1024
TEXT_ENDINGS = (".svg", ".css", ".js", ".json")


def beside(name):
    spec = importlib.util.spec_from_file_location("artifact_emulator_" + name, os.path.join(HERE, name + ".py"))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def script(name, *args, stdin=""):
    """The JSON line that the script beside this one printed, or None."""
    done = subprocess.run([PYTHON, "-I", os.path.join(HERE, name), *args], input=stdin, stdout=subprocess.PIPE, text=True)
    lines = done.stdout.strip().splitlines()
    return json.loads(lines[-1]) if done.returncode == 0 and lines else None


def remove(run, folder):
    if os.path.dirname(folder) == run:
        shutil.rmtree(folder, ignore_errors=True)


def place_files(ds, run, rows, saved, before):
    """A new project folder holding each row's bytes, from a saved file or from the folder before; the rows it still needs; and whether any row was left out."""
    wanted, found, room = ds.wanted([(row["path"], row["sha256"]) for row in rows], ds.UNDER_ALL), {}, MAX_TOTAL_BYTES
    earlier = [os.path.join(at, name) for at, _, names in os.walk(before) for name in names] if before else []  # every file, as one may have been renamed
    uploads = beside("uploads")
    for data in [*(ds.read_saved(path, wanted) for path in saved), *(uploads.read_file(path, ds.MAX_FILE_BYTES) for path in earlier)]:
        sha256 = hashlib.sha256(data or b"").hexdigest()
        if data is not None and sha256 in wanted.values() and sha256 not in found and len(data) <= room:
            found[sha256], room = data, room - len(data)
    found.setdefault(hashlib.sha256(b"").hexdigest(), b"")
    project = tempfile.mkdtemp(prefix="tmp.", dir=run)
    os.chmod(project, 0o755)
    folder = ds.open_project(project)
    try:
        for path, sha256 in wanted.items():
            if sha256 in found:
                ds.put(folder, path[len(ds.UNDER_ALL):].encode("utf-8"), found[sha256])
    finally:
        os.close(folder)
    need = [n for n, row in enumerate(rows) if row["path"] in wanted and row["sha256"] not in found]
    return project, need, len(wanted) < len(rows)


def place_uploads(run, slug, project, rows, saved):
    """What uploads.py printed, given each row's bytes: a saved file with its hash, its text, or its saved parts."""
    ds, uploads, files = beside("ds_files"), beside("uploads"), []
    by_hash = {hashlib.sha256(ds.read_saved(path, {}) or b"").hexdigest(): path for path in saved} if rows else {}
    texts = tempfile.mkdtemp(prefix="texts-", dir=run)
    try:
        for n, row in enumerate(rows[:uploads.MAX_LISTED]):
            path = by_hash.get(row["sha256"])
            if row.get("ending") in TEXT_ENDINGS:
                path = os.path.join(texts, f"{n}{row['ending']}")
                with open(path, "w", encoding="utf-8", newline="") as f:
                    f.write(row["text"])
            elif row.get("parts"):  # uploads.py checks the joined file's hash
                path = os.path.join(texts, str(n))
                with open(path, "wb") as f:
                    f.writelines(ds.read_saved(part, {}) or b"" for part in row["parts"][:MAX_PARTS])
            if path:
                files.append({"id": row["id"], "from": path, "sha256": row["sha256"]})
        return script("uploads.py", stdin=json.dumps({"slug": slug, "source": project, "files": files}))
    finally:
        shutil.rmtree(texts, ignore_errors=True)


def keep(path, data):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fd, new = tempfile.mkstemp(prefix=".new-", dir=os.path.dirname(path))
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(new, path)


def read_ask(path):
    """The list at path, which must lie where saved_answers.py takes saved files from."""
    answers = beside("saved_answers")
    folder, name = os.path.split(path)
    if os.path.dirname(folder) != answers.RESULTS or not LIST_RE.fullmatch(name):
        raise ValueError("path")
    top = answers.open_folder(answers.RESULTS)
    session = answers.open_folder(os.path.basename(folder), top)
    try:
        with os.fdopen(os.open(name, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW, dir_fd=session), "rb") as f:
            return json.loads(f.read(MAX_LIST_BYTES))
    finally:
        os.close(session)
        os.close(top)


def just_saved(slug):
    """The path of the list that claude-code-server saved for this artifact ahead of this command."""
    answers, found = beside("saved_answers"), []
    if not SLUG_RE.fullmatch(slug):
        raise ValueError("input")
    for path in glob.glob(f"{answers.RESULTS}/*/emulator-list-{slug}-*.json"):
        found.append((os.lstat(path).st_mtime, path))
    written, path = max(found)
    if time.time() - written > MAX_LIST_AGE_S:  # an earlier look's list would show the artifact as it was then
        raise ValueError("old")
    return path


def slides_after_the_first(project):
    """How many more slides a deck has, for a look that shows them all; 0 for anything else."""
    try:
        with open(os.path.join(project, "deck.json"), encoding="utf-8") as f:
            return max(len(json.load(f)["order"]) - 1, 0)
    except (OSError, ValueError, KeyError, TypeError):
        return 0


def open_on(project, page):
    """Makes page the entry page in the look's copy of compat.json."""
    path = os.path.join(project, "compat.json")
    with open(path, encoding="utf-8") as f:
        pages = json.load(f)
    with open(path, "w", encoding="utf-8") as f:
        json.dump({**pages, "entry": page[len("project/"):]}, f)


def expire_on_a_new_font(ready, just_fetched, shown):
    """Fonts come in the zip of the type's files, which the server fetches again only once typeAt is old."""
    fonts = beside("fonts")
    linked = fonts.linked(ready["project"])
    if just_fetched:
        ready["fonts"] = linked
        if os.path.isfile(shown):  # lists the slides or artboards that a look skips as seen, though they may have lacked a font
            os.remove(shown)
    elif os.path.isfile(os.path.join(ready.get("typeFiles", ""), fonts.SHEET)) and set(linked) - set(ready.get("fonts", [])):
        ready.update(typeAt=0, fonts=linked)
        print("artifact-emulator: a newly added font may not show until you run this command again", file=sys.stderr)


def prepare(ask, name):
    """What a look at the artifact takes, after putting in place what ask names. A name that an earlier look took is
    refused: it would show the artifact as it was then."""
    slug, rows, saved = ask["slug"], ask["files"], ask["saved"]
    if not SLUG_RE.fullmatch(slug) or len(rows) > MAX_ROWS:
        raise ValueError("input")
    boot = beside("bootstrap")
    run = os.path.join(os.path.realpath(boot.ROOT), "run")
    record = os.path.join(run, "ready", slug + ".json")  # claude-code-server reads it and set-up.json beside it, to fetch only what is missing
    try:
        with open(boot.only_ours(record, "what set-up left"), encoding="utf-8") as f:
            ready = json.load(f)
    except (OSError, ValueError):
        ready = {}
    if ready.get("list") == name:
        raise ValueError("used")
    if ask.get("setUp"):
        if not script("bootstrap.py"):
            raise ValueError("set-up")
        keep(os.path.join(run, "ready", "set-up.json"), {"setUpAt": time.time()})
    with open(boot.only_ours(os.path.join(run, boot.ANSWER_FILE), "what set-up left"), encoding="utf-8") as f:
        shell_dir = json.load(f)["shellDir"]
    if ask.get("typeZip"):
        unpacked = script("type_files.py", "--", ask["typeZip"])
        remove(run, ready.get("typeFiles", ""))
        ready.update(typeFiles=unpacked["typeFiles"], contract=unpacked["contract"], typeAt=time.time())
    project, need, lacks = place_files(beside("ds_files"), run, rows, saved, ready.get("project", ""))
    if any(not rows[n]["path"].startswith(("project/ds/", "project/_ds/")) for n in need):  # such a page would look broken and is not
        remove(run, project)
        if any(rows[n]["sha256"] in ready.get("held", []) for n in need):
            keep(record, {**ready, "held": []})  # so that the server fetches every file for the next look
        raise ValueError("files")
    remove(run, ready.get("earlier", ""))  # the folder before stays until the next, for a look that is under way
    ready.update(project=project, earlier=ready.get("project", ""), list=name,
                 held=[row["sha256"] for n, row in enumerate(rows) if n not in need])
    if ask.get("page"):
        open_on(project, ask["page"])
        # The copy no longer matches its hash, so the next look must fetch it.
        ready["held"] = [row["sha256"] for n, row in enumerate(rows) if n not in need and row["path"] != "project/compat.json"]
    if boot.uploads_on(shell_dir):
        placed = place_uploads(run, slug, project, ask.get("uploads", []), saved) or {}
        ready["uploads"], lacks = placed.get("uploads", ""), lacks or not placed or bool(placed["missing"])
        ready["uploadsHeld"] = [os.path.splitext(n)[0] for n in os.listdir(ready["uploads"])] if placed else []
    try:
        expire_on_a_new_font(ready, ask.get("typeZip"), os.path.join(run, slug + ".shown"))
    except Exception:  # a look without a font is better than none
        pass
    ready["lacks"] = bool(lacks or need or ask.get("lacks"))
    keep(record, ready)
    return ready


def main():
    os.umask(0o022)  # the emulator refuses a file that others may not read
    try:
        path = just_saved(sys.argv[1])
        ready = prepare(read_ask(path), os.path.basename(path))
        print(json.dumps({"moreSlides": slides_after_the_first(ready["project"]),
                          **{key: ready.get(key, "") for key in ("typeFiles", "contract", "project", "uploads", "lacks")}}))
    except Exception as e:  # nothing from the list is printed: a stranger may have chosen it
        print(f"artifact-emulator: stopped: could not get ready ({type(e).__name__}). If the line held anything but this command, such as a grep, run the command alone. Else load the artifact-emulator skill and start at step 1", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
