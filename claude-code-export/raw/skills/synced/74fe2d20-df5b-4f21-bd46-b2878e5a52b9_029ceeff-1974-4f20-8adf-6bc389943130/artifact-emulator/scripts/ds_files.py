#!/usr/bin/env python3
"""Put a design system's files under ds/ in a project folder, each at its published path. Claude Code saved them from an
answer of the artifact service's read_file tool, and each goes to the path whose SHA-256 hash its bytes have.
With --all it also takes the artifact's other files under project/, for an artifact whose files Claude does not hold,
and never replaces a file outside ds/.
Reads one JSON object on standard input and prints one JSON line: how many files it put there. Nothing in a file is run
or printed.
"""

import errno
import hashlib
import importlib.util
import json
import os
import re
import stat
import sys

# Where Claude Code leaves a file of an answer of the MCP server named claude-artifacts: under one of these two names (the
# second where it could not move the file; claude-code-server adds the first one's eight closing hex digits), or moved to
# the file's published path in such a folder, named by the artifact's slug. No other file on the machine is opened.
SAVED_NAME_RE = re.compile(r"(mcp-claude-artifacts-blob-[0-9]{1,20}-[A-Za-z0-9]{1,6}(-[0-9a-f]{8})?"
                           r"|artifact-([0-9a-f]{8}|unknown)-mcp-file-[0-9a-f]{32})\.[A-Za-z0-9]{1,16}")
MOVED_TO_RE = re.compile(r"/(.*/)?artifact-files/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}/")
UNDER = "project/ds/"  # a path anywhere else is left out, so that no answer can replace Claude's own files
UNDER_ALL = "project/"  # with --all
ROOT = "/opt/frame-emulator"  # as in bootstrap.py; --all writes only under its run folder, never in a folder Claude works in
INSTRUCTIONS = ("claude.md", "claude.local.md", "agents.md")  # an agent may load these by name, and no page draws them
MAX_INPUT_BYTES = 64 * 1024
MAX_ROWS = 64  # of paths, and of saved files: twice what one answer of the tool holds
MAX_FILE_BYTES = 4 * 1024 * 1024  # the most that the tool returns, as one file or in one answer
MAX_TOTAL_BYTES = 2 * MAX_FILE_BYTES  # twice what one answer holds, as for MAX_ROWS
CARRY_ON = "stop fetching the design system's files, and go on as the skill's step 2 says to after a stop"
# What Claude is told, keyed by the short code (such as P1) of the check that refused. A line holds that code, and O1's
# line the name of an errno too. It never holds anything from the input, a file's bytes or an exception's text: a stranger
# may have chosen those.
LINES = {
    "I1": "the input is not the JSON object that the skill's step 2 shows [{code}]. Write it again and try once more. If this "
          "happens again, " + CARRY_ON,
    "I2": f"the input holds no path, no saved file, or over {MAX_ROWS} of either [{{code}}]. Give one answer's files at a time, "
          "and try once more. If this happens again, " + CARRY_ON,
    "P1": "\"project\" is not the absolute path of a folder [{code}]. Give your own project/ folder, not a link to it, and try "
          "once more. If this happens again, " + CARRY_ON,
    "P2": "with --all, \"project\" must be a folder that mktemp made under workDir [{code}]. Make one as the skill's step 2 "
          "shows, and try once more. If this happens again, " + CARRY_ON,
    "O1": "could not write the files ({detail}) [{code}]. " + CARRY_ON.capitalize(),
}


class Stop(Exception):
    def __init__(self, code, detail=""):
        super().__init__(LINES[code].format(code=code, detail=detail))


def say(msg):
    print(msg, file=sys.stderr, flush=True)


def module_beside(name):
    """The module in the file name.py beside this script. SKILL.md runs this script with python's -I, under which the
    script's own folder is not on sys.path, so a plain import would not find it."""
    path = os.path.join(os.path.dirname(os.path.realpath(__file__)), name + ".py")
    spec = importlib.util.spec_from_file_location("artifact_emulator_" + name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def read_input(raw):
    """The project folder's path, the rows as (path, sha256) pairs and the saved files' paths, from the input's bytes.
    Stops unless they are one JSON object with exactly the keys project, files and saved, each once: a string, a list of
    objects and a list of strings, with 1 to MAX_ROWS in each list. A row may hold the tool's other keys too. One without
    a string at path or at sha256 comes back as a pair of empty strings, which wanted() leaves out."""
    try:
        # An object becomes a tuple of its pairs, which keeps a key that is there twice. Nothing else in JSON becomes one.
        top = json.loads(raw.decode("utf-8"), object_pairs_hook=tuple)
        ok = type(top) is tuple and sorted(key for key, _ in top) == ["files", "project", "saved"]
        project, rows, saved = (dict(top)[key] for key in ("project", "files", "saved")) if ok else ("", [], [])
        ok = (ok and type(project) is str and type(rows) is list and type(saved) is list
              and all(type(row) is tuple and len(dict(row)) == len(row) for row in rows)
              and all(type(path) is str for path in saved))
    except Exception:
        ok = False
    if not ok:
        raise Stop("I1")
    if not 0 < len(rows) <= MAX_ROWS or not 0 < len(saved) <= MAX_ROWS:
        raise Stop("I2")
    pairs = [(dict(row).get("path"), dict(row).get("sha256")) for row in rows]
    return project, [pair if all(type(value) is str for value in pair) else ("", "") for pair in pairs], saved


def wanted(pairs, under=UNDER):
    """The rows to put in place, as {path: sha256}. Leaves out a path that str.isprintable() refuses, that
    type_files.good_name refuses (the emulator would skip or refuse such a file), that does not begin with under, that
    is there twice, that is also a folder in another path or that is named as in INSTRUCTIONS."""
    good_name = module_beside("type_files").good_name
    paths = [path for path, _ in pairs]
    folders = {path[:at] for path in paths for at in range(len(path)) if path[at] == "/"}
    return {path: sha256 for path, sha256 in pairs
            if path.isprintable() and good_name(path) and path.startswith(under) and paths.count(path) == 1
            and path not in folders and path.rsplit("/")[-1].lower() not in INSTRUCTIONS}


def read_saved(path, rows):
    """The bytes of the saved file at path, read once, so nothing that happens to the file afterwards matters. None unless
    path is absolute, is one where Claude Code leaves such a file (if moved, then to a path in rows), and names a regular
    file, not a link, of at most MAX_FILE_BYTES bytes."""
    try:
        if not os.path.isabs(path) or not (SAVED_NAME_RE.fullmatch(os.path.basename(path)) or any(
                path.endswith("/" + row) and MOVED_TO_RE.fullmatch(path[:-len(row)]) for row in rows)):
            return None
        fd = os.open(path, os.O_RDONLY | os.O_NONBLOCK | os.O_NOFOLLOW)  # O_NONBLOCK: opening a pipe must not wait
    except (OSError, ValueError):  # ValueError: a NUL, or half of a surrogate pair
        return None
    try:
        st, data = os.fstat(fd), b""
        if not stat.S_ISREG(st.st_mode) or st.st_size > MAX_FILE_BYTES:
            return None
        while block := os.read(fd, st.st_size + 1 - len(data)):  # one byte past that size and no further
            data += block
    except OSError:
        return None
    finally:
        os.close(fd)
    return data


def open_project(path):
    """A descriptor for the project folder. Stops unless path is absolute and its last part is a real directory, not a
    link. Neither its owner nor the folders above it are checked: put() cannot be led out of it, and the emulator judges
    for itself what it serves."""
    try:
        if os.path.isabs(path):
            return os.open(path.rstrip("/") or "/", os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
    except (OSError, ValueError):  # as in read_saved
        pass
    raise Stop("P1")


def put(project, name, data, replace=True):
    """Writes data at name, a path in bytes relative to the folder that the descriptor project is open on, with no empty,
    . or .. part, as wanted() ensures. Goes down one folder at a time and follows no link, so it writes nowhere else. Takes
    the place of a file or link already there, or without replace leaves it and returns False."""
    *folders, last = name.split(b"/")
    at = os.dup(project)
    try:
        for folder in folders:
            try:
                os.mkdir(folder, 0o755, dir_fd=at)
            except FileExistsError:
                pass
            below = os.open(folder, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=at)
            os.close(at)
            at = below
        new = b".new-" + os.urandom(8).hex().encode()  # the emulator skips a dot-file, should one be left behind
        try:
            with os.fdopen(os.open(new, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644, dir_fd=at), "wb") as f:
                f.write(data)
            if replace:
                os.replace(new, last, src_dir_fd=at, dst_dir_fd=at)
                return True
            try:  # a link fails where the name is taken, which a look before a rename could miss
                os.link(new, last, src_dir_fd=at, dst_dir_fd=at)
                return True
            except FileExistsError:
                return False
            finally:
                os.unlink(new, dir_fd=at)
        except BaseException:
            try:
                os.unlink(new, dir_fd=at)
            except OSError:
                pass
            raise
    finally:
        os.close(at)


def main():
    os.umask(0o022)  # files come out 0644 and folders 0755: the emulator refuses a file that others may not read
    try:
        raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
        if sys.argv[1:] not in ([], ["--all"]) or len(raw) > MAX_INPUT_BYTES:
            raise Stop("I1")
        project, pairs, saved = read_input(raw)
        rows, found, room = wanted(pairs, UNDER_ALL if sys.argv[1:] else UNDER), {}, MAX_TOTAL_BYTES
        for path in saved:  # only bytes that a row asks for are kept, and MAX_TOTAL_BYTES of them at most
            data = read_saved(path, rows)
            sha256 = hashlib.sha256(data or b"").hexdigest()
            if data is not None and sha256 in rows.values() and sha256 not in found and len(data) <= room:
                found[sha256], room = data, room - len(data)
        if sys.argv[1:] and not re.fullmatch(re.escape(os.path.realpath(ROOT)) + r"/run/tmp\.\w+", os.path.realpath(project)):
            raise Stop("P2")
        folder = open_project(project)
        try:
            files = [(path, found[sha256]) for path, sha256 in rows.items() if sha256 in found]
            files = [path for path, data in files
                     if put(folder, path[len(UNDER_ALL):].encode("utf-8"), data, replace=path.startswith(UNDER))]
        except OSError as e:
            raise Stop("O1", errno.errorcode.get(e.errno, "unknown cause"))
        finally:
            os.close(folder)
    except Stop as e:
        say(f"artifact-emulator: stopped: {e}")
        return 1
    except Exception as e:
        say(f"artifact-emulator: stopped: unexpected error ({type(e).__name__}). {CARRY_ON.capitalize()}")
        return 1
    print(json.dumps({"dsFiles": len(files)}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
