# ==============================================================================
# GCC FRT: zoomed plot export (standalone)
# ==============================================================================
# Writes ZOOMED copies of the FRT plot pages from results that already exist.
# Nothing is simulated. The original pages and the full plots
# (frt_4_export_plots.py) are not touched.
#
# Per case, every POC and GU page is DUPLICATED in the case's graphics board
# ("POC" -> "POC-zoomed", "GU Terminal 1" -> "GU1-zoomed", ...), the time axis
# of every graph on the copy is set to the zoom window, and the copy is
# exported with the "Write graphic" command (ComWr), as frt_4_export_plots.py
# does (same format, size and resolution: the ComWr defaults):
#
#   <paths.root>\PowerFactory Plots\FRT\FRT_ZOOM_<timestamp>\
#       <study case>\POC-zoomed.png, GU1-zoomed.png, GU2-zoomed.png
#                    (one plant: GU-zoomed.png; SPLIT_LONG_FAULTS: -zoomed-inc
#                    and -zoomed-clr)
#       zoom_log.txt   every case, page, window and file, cases or pages
#                      skipped and why, and the object classes on the pages
#                      (which class holds the cursor value labels)
#
# The zoomed pages stay in the study case (KEEP_COPIES), so they can be looked
# at in PowerFactory; a run again replaces them. KEEP_COPIES = False removes
# them after the export.
#
# Run it with DRY_RUN = True first: nothing is changed or written except the log.
#
# Config: the project config (project_config.yaml or project_config_update.yaml)
# in this folder or one folder up (Working Scripts), as the other FRT scripts.
# Used: paths.root (output) and paths.frt_run (run folder when RUN_FOLDER is
# None). PyYAML must be installed in PowerFactory's Python, as for the suite.
#
# Usage: point a ComPython object at this script and run it from PowerFactory
# (2025 SP6) after the simulations have finished.
# ==============================================================================

import fnmatch
import os
import re
from datetime import datetime

import powerfactory


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Study case folder with the FRT cases (under Study Cases, any depth), e.g.
# "FRT_2026-11-16_12-23-03". None = paths.frt_run from the project config,
# else the latest FRT_* folder.
RUN_FOLDER = "FRT_2026-11-16_12-23-03"

# Only these cases (study case names, * and ? allowed; upper / lower case and
# extra spaces ignored), e.g. "FRT 3PH 0.05 Q0" or ["FRT 3PH 0.05 *",
# "Additional 1"]. None = every case in RUN_FOLDER.
CASES = None

# True: only print and log case, page, window and output path (no change to
# the project, no images). False: export the zoomed images.
DRY_RUN = True

# True: for 0.6 and 0.85 pu two zooms instead of one, inception and clearance
# (see ZOOM_WINDOWS["split"]).
SPLIT_LONG_FAULTS = False

# Plot pages exported per case (* = wildcard): the POC page and every GU page
# ("GU Terminal" with one plant, "GU Terminal 1" and "GU Terminal 2" with two).
PAGES = ["POC", "GU Terminal*"]

# Name of the zoomed copy per page ("-inc" / "-clr" added with SPLIT_LONG_FAULTS).
COPY_NAMES = {
    "POC": "POC-zoomed",
    "GU Terminal": "GU-zoomed",          # one plant
    "GU Terminal 1": "GU1-zoomed",
    "GU Terminal 2": "GU2-zoomed",
}

# True: the zoomed pages stay in the study cases (replaced on the next run).
# False: they are removed again after the export.
KEEP_COPIES = True

# Cursor value labels: the vertical cursors (constant x-value lines, class
# VisXvalue) show the curve values where they cross the curves. On the zoomed
# copy these labels are switched off before the export (the cursor lines stay)
# and stay off on the kept copies (RESTORE_COPY_LABELS = True switches them
# back on after the export); the original pages are never changed.
#   LABEL_ATTR       : the VisXvalue attribute that shows / hides the labels.
#                      "show" (the Show list in the cursor dialog):
#                      0 Line Only, 1 Line with Intersections,
#                      2 Intersections Only, 3/5 Short Line Only (bottom/top),
#                      4/6 Short Line/Intersections (bottom/top).
#                      None = found automatically from the attribute list.
#   LABEL_HIDE_VALUE : value of LABEL_ATTR set on the zoomed copies (0 = Line Only).
# Nothing is ever deleted: if the labels cannot be switched off by an
# attribute, the script stops before any export and reports what it found.
HIDE_CURSOR_LABELS = True
CURSOR_CLASS = "VisXvalue"
LABEL_ATTR = "show"
LABEL_HIDE_VALUE = 0
RESTORE_COPY_LABELS = False

# Output folder. None = <paths.root>\PowerFactory Plots\FRT (project config).
# The images go into a new subfolder FRT_ZOOM_<timestamp> there.
OUTPUT_DIR = None

# Project config file or folder. None = next to this script or one folder up.
CONFIG_FILE = None

# Image format of the "Write graphic" command (ComWr), as frt_4_export_plots.py.
FORMAT = "png"

# Fault inception [s] (all FRT cases).
FAULT_START_S = 10.0

# Fault duration [s] by retained voltage [pu]: clearance = FAULT_START_S + duration.
FAULT_DURATION_S = {0.05: 0.42, 0.2: 0.90, 0.4: 1.55, 0.6: 2.20, 0.85: 3.00}

# ------------------------------------------------------------------------------
# ZOOM WINDOWS (x-axis, seconds). Edit here.
#   "uret"       : retained voltage [pu] -> (x_min, x_max), one zoomed page
#   "additional" : case name -> (x_min, x_max) or None (case skipped)
#   "split"      : SPLIT_LONG_FAULTS = True, retained voltages split in two:
#                  suffix -> (x_min, x_max) relative to the fault inception
#                  ("inc") or the fault clearance ("clr")
# Every window is clipped to the end of the simulation results.
# ------------------------------------------------------------------------------
ZOOM_WINDOWS = {
    "uret": {
        0.05: (9.0, 11.5),
        0.2:  (9.0, 12.0),
        0.4:  (9.0, 12.6),
        0.6:  (9.0, 13.2),
        0.85: (9.0, 14.0),
    },
    "additional": {
        "Additional 1": (9.0, 16.0),      # voltage restored at 15.0 s
        "Additional 2": None,             # slow ramp, no clearance: skipped
    },
    "split": {
        "uret": [0.6, 0.85],
        "windows": {
            "-inc": ("inc", -0.1, 0.3),        # 9.9 to 10.3 s
            "-clr": ("clr", -0.1, 0.5),        # t_clear - 0.1 to t_clear + 0.5 s
        },
    },
}


# ==============================================================================

CONFIG_NAMES = ("project_config.yaml", "project_config_update.yaml")
PLOT_FOLDER = ("PowerFactory Plots", "FRT")
# Classes of an FRT plot page that are not value labels
KNOWN_PAGE_CLASSES = {"PltLinebarplot": "graph", "PltAxis": "axis", "PltDataseries": "curves",
                      "PltLegend": "legend", "PltTitle": "title", "SetGrfpage": "drawing format",
                      "VisXvalue": "constant x-value line (e.g. fault times)"}
_BAD = re.compile(r'[<>:"/\\|?*\x00-\x1f]')
_CASE_RE = re.compile(r"^FRT\s+([123])PH\s+([0-9.]+)\s+(Q0|Qmax|Qmin)\s*$", re.I)


# ------------------------------------------------------------------------------
# Config and folders
# ------------------------------------------------------------------------------
def config_path(script_file):
    """CONFIG_FILE, else the project config next to the script or one folder up."""
    if CONFIG_FILE and not os.path.isdir(CONFIG_FILE):
        return CONFIG_FILE
    here = os.path.dirname(os.path.abspath(script_file))
    folders = [CONFIG_FILE] if CONFIG_FILE else [here, os.path.dirname(here)]
    for folder in folders:
        for name in CONFIG_NAMES:
            path = os.path.join(folder, name)
            if os.path.isfile(path):
                return path
    raise FileNotFoundError("Project config not found (" + " / ".join(CONFIG_NAMES)
                            + ") in: " + "; ".join(folders))


def load_config(path):
    try:
        import yaml
    except ImportError:
        raise ImportError('PyYAML is not installed. Run:  "<PF Python>\\python.exe" -m pip '
                          "install pyyaml  then restart PowerFactory.")
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def safe_name(name):
    return _BAD.sub("_", name).strip().rstrip(".")


def output_root(cfg):
    if OUTPUT_DIR:
        return OUTPUT_DIR
    root = ((cfg or {}).get("paths") or {}).get("root")
    if not root:
        raise RuntimeError("No 'paths: root:' in the project config (or set OUTPUT_DIR).")
    return os.path.join(root, *PLOT_FOLDER)


def run_tag_time(name):
    """'FRT_2026-11-16_12-23-03 (...)' -> datetime, or None."""
    m = re.match(r"FRT_(\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2})", name)
    if m:
        return datetime.strptime(m.group(1), "%Y-%m-%d_%H-%M-%S")
    m = re.match(r"FRT_(\d{2}-\d{2}-\d{4}_\d{2}-\d{2}-\d{2})", name)
    if m:
        return datetime.strptime(m.group(1), "%d-%m-%Y_%H-%M-%S")
    return None


def find_run_folder(app, cfg):
    study = app.GetProjectFolder("study")
    if study is None:
        raise RuntimeError("No Study Cases folder: activate the project first.")
    name = RUN_FOLDER or ((cfg or {}).get("paths") or {}).get("frt_run")
    folders = study.GetContents("*.IntFolder", 1) or []
    if name:
        hit = [f for f in folders if f.loc_name == name]
        if not hit:
            raise RuntimeError(f"Study case folder '{name}' not found under Study Cases.")
        return hit[0]
    runs = [(t, f) for f in folders if (t := run_tag_time(f.loc_name)) is not None]
    if not runs:
        raise RuntimeError("No FRT_* folder under Study Cases (set RUN_FOLDER).")
    return max(runs, key=lambda x: x[0])[1]


# ------------------------------------------------------------------------------
# Cases and windows
# ------------------------------------------------------------------------------
def uret_key(value):
    """The ZOOM_WINDOWS / FAULT_DURATION_S key of a retained voltage, or None."""
    for k in ZOOM_WINDOWS["uret"]:
        if abs(float(k) - value) < 1e-9:
            return k
    return None


def windows_for(case_name):
    """
    ([(suffix, x_min, x_max), ...], None) for a case, or (None, reason) when
    it is skipped or its name cannot be read.
    """
    name = case_name.strip()
    for add, win in ZOOM_WINDOWS["additional"].items():
        if name.lower() == add.lower():
            if win is None:
                return None, "skipped (no zoom window set)"
            return [("", float(win[0]), float(win[1]))], None
    m = _CASE_RE.match(name)
    if not m:
        return None, "name not read as 'FRT <n>PH <Uret> <Q>' or an additional case"
    k = uret_key(float(m.group(2)))
    if k is None:
        return None, f"no zoom window for retained voltage {m.group(2)} pu"
    split = ZOOM_WINDOWS["split"]
    if SPLIT_LONG_FAULTS and any(abs(float(u) - float(k)) < 1e-9 for u in split["uret"]):
        dur = FAULT_DURATION_S.get(k)
        if dur is None:
            return None, f"no fault duration for {k} pu (FAULT_DURATION_S)"
        t_clr = FAULT_START_S + float(dur)
        out = []
        for suffix, (ref, d0, d1) in split["windows"].items():
            t0 = FAULT_START_S if ref == "inc" else t_clr
            out.append((suffix, round(t0 + d0, 6), round(t0 + d1, 6)))
        return out, None
    lo, hi = ZOOM_WINDOWS["uret"][k]
    return [("", float(lo), float(hi))], None


def result_span(app):
    """(rows, t_end) of the active case's result file; (0, None) without results."""
    inc = app.GetFromStudyCase("ComInc")
    res = inc.p_resvar if inc is not None else None
    if res is None:
        return 0, None
    res.Load()
    try:
        n = res.GetNumberOfRows()
        if not n or n <= 0:
            return 0, None
        err, t = res.GetValue(n - 1, -1)
        return n, (None if err else float(t))
    finally:
        res.Release()


# ------------------------------------------------------------------------------
# Pages
# ------------------------------------------------------------------------------
def find_pages(app):
    board = app.GetGraphicsBoard()
    pages = (board.GetContents("*.GrpPage") or []) if board is not None else []
    out = {}
    for pat in PAGES:
        hits = sorted((p for p in pages if fnmatch.fnmatchcase(p.loc_name, pat)),
                      key=lambda p: p.loc_name)
        out[pat] = hits or None
    return board, out


def page_classes(page, found):
    """Count the object classes on a page (any depth) into found {class: [n, example]}."""
    try:
        objs = page.GetContents("*", 1) or []
    except Exception:
        objs = []
    for o in objs:
        cls = o.GetClassName()
        entry = found.setdefault(cls, [0, f"{page.loc_name}\\{o.loc_name}"])
        entry[0] += 1


def copy_name(page_name, suffix):
    base = COPY_NAMES.get(page_name) or f"{page_name}-zoomed"
    return base + suffix


def export_page(app, board, page, path):
    """Show the page and write it with ComWr (as frt_4). Error text or None."""
    board.Show(page)
    if os.path.isfile(path):
        os.remove(path)
    com = app.GetFromStudyCase("ComWr")
    com.iopt_rd = FORMAT
    com.iopt_savas = 0
    com.f = path
    if com.Execute():
        return "export command failed"
    if not os.path.isfile(path):
        return "no file written"
    return None


def set_x(copy, lo, hi):
    """Time axis of every graph on the copied page to lo..hi (own axis, autoscale off)."""
    problems = []
    for plot in copy.GetContents("*.PltLinebarplot") or []:
        try:
            plot.SetAxisSharingLevelX(0)
            plot.SetAutoScaleModeX(0)
            plot.SetScaleX(float(lo), float(hi))
        except Exception as exc:
            problems.append(f"{plot.loc_name}: {exc}")
    try:                                        # every x-axis on the page as well
        copy.SetAutoScaleModeX(0)
        copy.SetScaleX(float(lo), float(hi))
    except Exception as exc:
        problems.append(f"page: {exc}")
    return problems


def make_copy(board, page, name):
    """
    Copy of the page in the case's graphics board, named name. PowerFactory
    does not add objects to a graphics board that is open on screen, so the
    board is closed first and the page copied (AddCopy); if that fails, the
    board's own AddPage (adds a copy of a plot page) is tried. A result that
    is not a new page (e.g. the original itself) is never used.
    Returns (copy or None, how / why).
    """
    before = set(board.GetContents("*.GrpPage") or [])
    try:
        board.Close()
    except Exception:
        pass
    try:
        copy = board.AddCopy(page, name)
    except Exception:
        copy = None
    if copy is not None and copy not in before and copy != page:
        return copy, "board closed, page copied"
    try:
        copy = board.AddPage(page)
    except Exception as exc:
        return None, f"AddCopy and AddPage failed: {exc}"
    if copy is None or copy == page or copy in before:
        return None, "AddCopy failed and AddPage returned no new page"
    try:
        copy.loc_name = name
    except Exception:
        pass
    return copy, "AddPage"


# ------------------------------------------------------------------------------
# Cursor value labels
# ------------------------------------------------------------------------------
# Names tried besides those Python lists for the object (dir), in case dir()
# does not show the PowerFactory attributes.
_LABEL_CANDIDATES = (
    "show", "iShowIntersect", "iShowIntersections", "iIntersect", "iIntersections", "showIntersections",
    "iShowValues", "iShowValue", "iShowVal", "showValues", "iValues", "iLabel", "ilabel",
    "iShowLabel", "showLabel", "iLabelMode", "labelMode", "iopt_lab", "iopt_label", "iLab",
    "iDispVal", "dispVal", "iShowCrossings", "showCrossings", "iMarker", "iShow", "label")


def cursors(page):
    try:
        return page.GetContents(f"*.{CURSOR_CLASS}", 1) or []
    except Exception:
        return []


def attr_report(app, obj):
    """[(name, value, description)] of the plain (number / text) attributes of obj."""
    names = []
    try:
        names = [n for n in dir(obj) if not n.startswith("_")]
    except Exception:
        pass
    out, seen = [], set()
    for n in list(names) + list(_LABEL_CANDIDATES):
        if n in seen:
            continue
        seen.add(n)
        try:
            if not obj.HasAttribute(n):
                continue
            v = obj.GetAttribute(n)
        except Exception:
            continue
        if not isinstance(v, (int, float, str)):
            continue
        desc = None
        try:
            desc = app.GetAttributeDescription(obj.GetClassName(), n)
        except Exception:
            pass
        out.append((n, v, desc or ""))
    return out


def find_label_attr(report):
    """(attribute, how) or (None, why): LABEL_ATTR, else the one 'intersect' attribute."""
    names = {n: (v, d) for n, v, d in report}
    if LABEL_ATTR:
        if LABEL_ATTR in names:
            return LABEL_ATTR, "LABEL_ATTR"
        return None, f"LABEL_ATTR '{LABEL_ATTR}' is not an attribute of {CURSOR_CLASS}"
    hits = [n for n, v, d in report if "intersect" in f"{n} {d}".lower()
            and isinstance(v, int)]
    if len(hits) == 1:
        return hits[0], "found ('intersect' in its name or description)"
    if len(hits) > 1:
        return None, ("more than one attribute mentions 'intersect' (" + ", ".join(hits)
                      + "): set LABEL_ATTR")
    return None, (f"no attribute of {CURSOR_CLASS} mentions 'intersect': set LABEL_ATTR "
                  "from the attribute list in the log")


class LabelSetting:
    """The label attribute, found once on the first page with cursors."""
    attr = None
    checked = False


def check_labels(app, page, log):
    """
    Once, on the first page with cursors: list the cursor class and its
    attributes (in the log; also in the output window in DRY_RUN) and find
    the label attribute. Raises (stops the run, nothing exported) when the
    labels cannot be switched off by an attribute.
    """
    if not HIDE_CURSOR_LABELS or LabelSetting.checked:
        return
    cs = cursors(page)
    if not cs:
        return
    LabelSetting.checked = True
    report = attr_report(app, cs[0])
    attr, how = find_label_attr(report)
    say = log.line if DRY_RUN else log.detail
    say(f"    Cursor labels: {len(cs)} cursor(s) ({CURSOR_CLASS}) on '{page.loc_name}'; "
        f"attributes of '{cs[0].loc_name}':")
    for n, v, d in report:
        say(f"      {n:22s} = {v!r:12}  {d}")
    if attr is None:
        log.warn(f"    Cursor labels: {how}. Labels NOT switched off; nothing deleted.")
        if not DRY_RUN:
            raise RuntimeError("cursor labels cannot be switched off by an attribute ("
                               + how + "). Stopped before any export; see the attribute list "
                               "in the log. Set LABEL_ATTR, or HIDE_CURSOR_LABELS = False.")
        return
    LabelSetting.attr = attr
    log.line(f"    Cursor labels: class {CURSOR_CLASS}, attribute '{attr}' ({how}), "
             f"set to {LABEL_HIDE_VALUE!r} to hide")


def cursor_values(page):
    attr = LabelSetting.attr
    out = []
    for c in cursors(page):
        try:
            out.append((c, c.GetAttribute(attr)))
        except Exception:
            out.append((c, None))
    return out


def hide_labels(page):
    """Switch the labels off on every cursor of the page. (stored, n_hidden, n_already)."""
    stored = cursor_values(page)
    hidden = already = 0
    for c, v in stored:
        if v is None:
            continue
        if v == LABEL_HIDE_VALUE:
            already += 1
            continue
        c.SetAttribute(LabelSetting.attr, LABEL_HIDE_VALUE)
        if c.GetAttribute(LabelSetting.attr) == LABEL_HIDE_VALUE:
            hidden += 1
    return stored, hidden, already


def restore_labels(stored):
    """Original label setting back on every cursor; True if all read back equal."""
    ok = True
    for c, v in stored:
        if v is None:
            continue
        try:
            if c.GetAttribute(LabelSetting.attr) != v:
                c.SetAttribute(LabelSetting.attr, v)
            ok = ok and c.GetAttribute(LabelSetting.attr) == v
        except Exception:
            ok = False
    return ok


def zoom_page(app, board, page, windows, case_dir, log):
    """
    One zoomed copy of the page per window: copy, zoom, export (and remove
    again unless KEEP_COPIES). The original page is not changed. Returns the
    number of files written.
    """
    n = 0
    check_labels(app, page, log)
    labels = HIDE_CURSOR_LABELS and LabelSetting.attr is not None
    original = [(c, v) for c, v in cursor_values(page)] if labels else []
    for suffix, lo, hi in windows:
        name = copy_name(page.loc_name, suffix)
        path = os.path.join(case_dir, f"{safe_name(name)}.{FORMAT}")
        if DRY_RUN:
            lab = f"   [cursors {len(original)}]" if labels else ""
            log.line(f"    {page.loc_name:14s} -> {name:16s} {lo:6.2f} to {hi:6.2f} s -> {path}  (dry run){lab}")
            continue
        for old in board.GetContents(f"{name}.GrpPage") or []:
            old.RemovePage()                    # zoomed copy of an earlier run
        copy, how = make_copy(board, page, name)
        if copy is None:
            log.warn(f"    {page.loc_name}: copy '{name}' could not be made ({how})")
            continue
        if how not in log.copy_methods:
            log.copy_methods.append(how)
        stored, n_hid = [], 0
        try:
            copy.Show()
            for p in set_x(copy, lo, hi):
                log.warn(f"    {name}: time axis not set on {p}")
            if labels:
                stored, n_hid, n_already = hide_labels(copy)
                log.detail(f"      {name}: {len(stored)} cursor(s), {n_hid} label set(s) hidden"
                           + (f", {n_already} already hidden" if n_already else ""))
                if n_hid + n_already < len(stored):
                    log.warn(f"    {name}: labels of {len(stored) - n_hid - n_already} cursor(s) "
                             "could not be switched off")
            os.makedirs(case_dir, exist_ok=True)
            try:
                err = export_page(app, board, copy, path)
            except Exception as exc:
                err = f"error: {exc}"
            if err:
                log.warn(f"    {page.loc_name:14s} -> {name:16s} {lo:6.2f} to {hi:6.2f} s -> FAILED: {err}")
            else:
                n += 1
                lab = f"   [cursors {len(stored)}, labels hidden {n_hid}]" if labels else ""
                log.line(f"    {page.loc_name:14s} -> {name:16s} {lo:6.2f} to {hi:6.2f} s -> {path}{lab}")
        finally:
            if stored and RESTORE_COPY_LABELS:
                ok = restore_labels(stored)
                log.detail(f"      {name}: label setting restored: {'yes' if ok else 'NO'}")
                if not ok:
                    log.warn(f"    {name}: cursor label setting NOT fully restored on the copy")
            elif stored:
                log.detail(f"      {name}: copy left at {LabelSetting.attr} = {LABEL_HIDE_VALUE!r} (Line Only)")
            if not KEEP_COPIES:
                try:
                    copy.RemovePage()
                except Exception as exc:
                    log.warn(f"    {name}: copy not removed: {exc}")
    if labels and not DRY_RUN:
        after = cursor_values(page)
        same = len(after) == len(original) and all(a[1] == b[1] for a, b in zip(original, after))
        log.detail(f"      {page.loc_name}: original page cursors {len(original)}, "
                   f"unchanged: {'yes' if same else 'NO'}")
        if not same:
            log.warn(f"    {page.loc_name}: cursor label setting of the ORIGINAL page changed")
    return n


# ------------------------------------------------------------------------------
# Log
# ------------------------------------------------------------------------------
class Log:
    def __init__(self, app):
        self.app, self.lines, self.warnings = app, [], 0
        self.copy_methods = []

    def line(self, text=""):
        self.lines.append(text)
        self.app.PrintPlain(text)

    def detail(self, text):
        """Log file only (not the output window)."""
        self.lines.append(text)

    def warn(self, text):
        self.lines.append("WARNING " + text.strip())
        self.warnings += 1
        self.app.PrintWarn(text)

    def write(self, path):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")


# ------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------
def run(app, log):
    cfg_file = config_path(__file__)
    cfg = load_config(cfg_file)
    folder = find_run_folder(app, cfg)
    tag = "FRT_ZOOM_" + datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    out_dir = os.path.join(output_root(cfg), tag)
    cases = sorted(folder.GetContents("*.IntCase", 1) or [], key=lambda c: c.loc_name)
    all_cases = cases
    if CASES:
        pats = [CASES] if isinstance(CASES, str) else list(CASES)    # "name" or ["name", ...]
        norm = lambda t: " ".join(str(t).split()).lower()             # case and spaces ignored
        cases = [c for c in cases if any(fnmatch.fnmatchcase(norm(c.loc_name), norm(p))
                                         for p in pats)]
        if not cases:
            log.warn(f"  CASES {pats} matches none of the {len(all_cases)} case(s) in "
                     f"{folder.loc_name}, e.g. " + ", ".join(c.loc_name for c in all_cases[:5]))
    log.line("=" * 72)
    log.line("  GCC FRT: zoomed plot export" + ("   DRY RUN (nothing changed or exported)"
                                                if DRY_RUN else ""))
    log.line("=" * 72)
    log.line(f"  Config      : {cfg_file}")
    log.line(f"  Case folder : {folder.loc_name}   ({len(cases)} case(s))")
    log.line(f"  Pages       : {', '.join(PAGES)}")
    log.line(f"  Split long  : {SPLIT_LONG_FAULTS}")
    log.line("  Copies      : " + ("kept in the study cases" if KEEP_COPIES else "removed after export"))
    log.line(f"  Output      : {out_dir}")
    log.line("")

    skipped, no_results, missing_pages, classes, seen = [], [], [], {}, set()
    n_files = 0
    for case in cases:
        if safe_name(case.loc_name).lower() in seen:
            skipped.append(f"{case.loc_name}: a case of the same name was done already "
                           "(same output folder)")
            log.warn(f"  {case.loc_name}: name used twice in {folder.loc_name}: second one skipped")
            continue
        seen.add(safe_name(case.loc_name).lower())
        windows, reason = windows_for(case.loc_name)
        if windows is None:
            skipped.append(f"{case.loc_name}: {reason}")
            log.line(f"  {case.loc_name:28s} SKIPPED: {reason}")
            continue
        case.Activate()
        rows, t_end = result_span(app)
        if not rows:
            no_results.append(case.loc_name)
            log.line(f"  {case.loc_name:28s} SKIPPED: no simulation results")
            continue
        clipped = []
        for suffix, lo, hi in windows:
            if t_end is not None and hi > t_end:
                hi = t_end
            if hi <= lo:
                log.warn(f"  {case.loc_name}: window {suffix} {lo:g} s starts after the end "
                         f"of the results ({t_end:g} s): skipped")
                continue
            clipped.append((suffix, lo, hi))
        log.line(f"  {case.loc_name}   (results to {t_end:.3f} s)" if t_end is not None
                 else f"  {case.loc_name}")
        board, pages = find_pages(app)
        case_dir = os.path.join(out_dir, safe_name(case.loc_name))
        for name, hits in pages.items():
            if not hits:
                missing_pages.append(f"{case.loc_name}: {name}")
                log.warn(f"    page '{name}' not found")
                continue
            for page in hits:
                page_classes(page, classes)
                n_files += zoom_page(app, board, page, clipped, case_dir, log)

    log.line("")
    log.line("=" * 72)
    log.line("  SUMMARY")
    log.line(f"  {n_files} image(s) written" + (" (dry run: none)" if DRY_RUN else ""))
    for s in skipped:
        log.line(f"  Skipped / name not read: {s}")
    if no_results:
        log.line(f"  No simulation results ({len(no_results)}): " + ", ".join(no_results))
    for m in missing_pages:
        log.line(f"  Page not found: {m}")
    log.line("")
    if HIDE_CURSOR_LABELS:
        log.line("  Cursor labels: " + (f"class {CURSOR_CLASS}, attribute '{LabelSetting.attr}'"
                                         if LabelSetting.attr else "NOT switched off (see above)"))
    if log.copy_methods:
        log.line(f"  Copies made by: {', '.join(log.copy_methods)}")
    log.line("  Object classes on the plot pages (count, what, example). A class marked")
    log.line("  CHECK may hold the cursor value labels; none = not stored on the pages:")
    for cls, (n, ex) in sorted(classes.items()):
        mark = KNOWN_PAGE_CLASSES.get(cls, "CHECK (label?)")
        log.line(f"    {cls:22s} {n:5d}   {mark:42s} e.g. {ex}")
    log.line("=" * 72)
    return out_dir


def main():
    app = powerfactory.GetApplication()
    app.ClearOutputWindow()
    log = Log(app)
    original = app.GetActiveStudyCase()
    out_dir = None
    app.EchoOff()
    try:
        out_dir = run(app, log)
    except Exception as exc:
        log.warn(f"  ABORTED: {exc}")
    finally:
        try:
            if original is not None:
                original.Activate()
            else:
                active = app.GetActiveStudyCase()
                if active is not None:
                    active.Deactivate()
        except Exception as exc:
            log.warn(f"  Original study case not re-activated: {exc}")
        app.EchoOn()
    if out_dir:
        path = os.path.join(out_dir, "zoom_log_dry_run.txt" if DRY_RUN else "zoom_log.txt")
        try:
            log.write(path)
            app.PrintPlain(f"  Log: {path}")
        except Exception as exc:
            app.PrintWarn(f"  Log not written: {exc}")


main()
