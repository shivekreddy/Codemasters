#!/usr/bin/env python3
"""Keep the folder of an artifact's uploads that the emulator's serve command takes as --uploads. Reads one JSON object on
standard input, puts each file that it names, if it has the hash given, in the folder under its id, and prints one JSON line: the folder, and the
ids that the page uses and the folder still lacks. Nothing in a file is run, and nothing from one is printed but ids.
"""

import errno
import hashlib
import importlib.util
import json
import os
import re
import stat
import sys

ROOT = "/opt/frame-emulator"  # as in bootstrap.py
ID_RE = re.compile(r"[0-9a-f]{32}([0-9a-f]{32})?")
USED_RE = re.compile(rb"_blob/([0-9a-f]{32,65})")  # one digit past the longest id, so that a longer run is not cut to an id
SLUG_RE = re.compile(r"[0-9A-Za-z_-]{1,64}")
READ_FOR_IDS = (".html", ".htm", ".css", ".js", ".jsx", ".json", ".md")
# serve takes these types from the extension, and every other type from the bytes
TEXT = {".css": ".css", ".js": ".js", ".mjs": ".js", ".cjs": ".js", ".json": ".json"}
MAX_INPUT_BYTES = 64 * 1024
MAX_ROWS = 64
MAX_LISTED = 20
MAX_FILE_BYTES = 32 * 1024 * 1024  # the most that an upload can be
MAX_READ_FOR_IDS = 64 * 1024 * 1024
MAX_VISITED = 10_000
CARRY_ON = "go on to step 3 without the uploads"
LINES = {
    "I1": "the input is not the JSON object that the skill's step 2 shows [{code}]. Write it again and try once more. If this "
          "happens again, " + CARRY_ON,
    "O1": "could not write the files ({detail}) [{code}]. " + CARRY_ON.capitalize(),
}


class Stop(Exception):
    def __init__(self, code, detail=""):
        super().__init__(LINES[code].format(code=code, detail=detail))


def module_beside(name):
    """As in ds_files.py: under python's -I a plain import would not find it."""
    path = os.path.join(os.path.dirname(os.path.realpath(__file__)), name + ".py")
    spec = importlib.util.spec_from_file_location("artifact_emulator_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_input(raw):
    """The slug, the source's path and the rows, as (id, path, sha256). A row with no hash matches no file."""
    try:
        top = json.loads(raw.decode("utf-8"))
        slug, source = top["slug"], top["source"]
        rows = [(row["id"], row["from"], row.get("sha256")) for row in top.get("files", [])]
        if (SLUG_RE.fullmatch(slug) and os.path.isabs(source) and os.path.exists(source) and len(rows) <= MAX_ROWS
                and all(ID_RE.fullmatch(upload) and type(path) is str for upload, path, _ in rows)):
            return slug, source, rows
    except Exception:
        pass
    raise Stop("I1")


def read_file(path, max_bytes, private_ok=True):
    """The bytes of a regular file, never a link, of 1 to max_bytes bytes (files under /proc say 0); or None."""
    try:
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)  # O_NONBLOCK: opening a pipe must not wait
    except (OSError, ValueError):
        return None
    try:
        with os.fdopen(fd, "rb") as f:
            st = os.fstat(fd)
            if not stat.S_ISREG(st.st_mode) or not 0 < st.st_size <= max_bytes or not (private_ok or st.st_mode & 0o004):
                return None
            data = f.read(max_bytes + 1)
            return data if len(data) <= max_bytes else None
    except OSError:
        return None


def read_upload(ds, upload, path):
    """The bytes to serve for this id, or None. The page can read what is served, so a file that Claude Code did not save
    from a tool's answer must have a mode that lets every user read it, and a path with no dot-name."""
    if not os.path.isabs(path):
        return None
    folder, name = os.path.split(path)
    saved = ds.SAVED_NAME_RE.fullmatch(name) or (ds.MOVED_TO_RE.fullmatch(folder + "/") and os.path.splitext(name)[0] == upload)
    try:
        if not saved and "/." in os.path.realpath(path):
            return None
    except ValueError:  # a NUL
        return None
    return read_file(path, MAX_FILE_BYTES, private_ok=bool(saved))


def files_under(source):
    """The paths to read for ids. Follows no link, and skips dot-names and a design system's folder, whose addresses are
    another artifact's."""
    if not os.path.isdir(source):
        yield source
        return
    visited = 0
    for folder, below, names in os.walk(source):
        visited += len(below) + len(names)
        if visited > MAX_VISITED:
            return
        below[:] = sorted(d for d in below if not d.startswith(".") and not (folder == source and d == "ds"))
        yield from (os.path.join(folder, n) for n in sorted(names) if not n.startswith(".") and n.lower().endswith(READ_FOR_IDS))


def used_ids(*sources):
    """The ids that the files use, in the order first met."""
    found, room = {}, MAX_READ_FOR_IDS
    for source in sources:
        for path in files_under(source):
            data = read_file(path, room) or b""
            room -= len(data)
            found.update((m.decode(), None) for m in USED_RE.findall(data) if len(m) in (32, 64))
    return list(found)


def main():
    os.umask(0o022)  # files come out 0644 and folders 0755: serve leaves out a file that others may not read
    try:
        raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
        if len(sys.argv) != 1 or len(raw) > MAX_INPUT_BYTES:
            raise Stop("I1")
        slug, source, rows = read_input(raw)
        ds = module_beside("ds_files")
        run = os.path.join(os.path.realpath(ROOT), "run")
        folder = os.path.join(run, "uploads", slug)
        try:
            os.stat(run)  # bootstrap.py makes it, at a mode that type_files.py checks
            os.makedirs(folder, exist_ok=True)
            at = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            try:
                for upload, path, sha256 in rows:
                    data = read_upload(ds, upload, path)
                    if not data or sha256 != hashlib.sha256(data).hexdigest():
                        continue
                    name = upload + TEXT.get(os.path.splitext(path)[1].lower(), "")
                    for old in {upload, *(upload + e for e in TEXT.values())} & set(os.listdir(at)) - {name}:
                        os.unlink(old, dir_fd=at)
                    ds.put(at, name.encode(), data)
                held = {os.path.splitext(name)[0] for name in os.listdir(at)}
            finally:
                os.close(at)
        except OSError as e:
            raise Stop("O1", errno.errorcode.get(e.errno, "unknown cause"))
        missing = [upload for upload in used_ids(source.rstrip("/") or "/", folder) if upload not in held]
    except Stop as e:
        print(f"artifact-emulator: stopped: {e}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"artifact-emulator: stopped: unexpected error ({type(e).__name__}). {CARRY_ON.capitalize()}", file=sys.stderr)
        return 1
    print(json.dumps({"uploads": folder, "missing": missing[:MAX_LISTED],
                      **({"moreMissing": len(missing) - MAX_LISTED} if len(missing) > MAX_LISTED else {})}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
