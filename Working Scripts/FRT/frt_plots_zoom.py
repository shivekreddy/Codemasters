# ==============================================================================
# GCC FRT: zoomed plot export (standalone)
# ==============================================================================
# Writes ZOOMED copies of the FRT plot pages from results that already exist.
# Nothing is simulated. The full plots (frt_4_export_plots.py) are not touched.
#
#   <paths.root>\PowerFactory Plots\FRT\FRT_ZOOM_<timestamp>\
#       <study case>\POC_zoom.png, GU Terminal 1_zoom.png, GU Terminal 2_zoom.png
#                    (one plant: GU Terminal_zoom.png)
#                    (_zoom_inc.png / _zoom_clr.png with SPLIT_LONG_FAULTS)
#       zoom_log.txt   every case, page, window and file, cases or pages
#                      skipped and why, and the object classes on the pages
#                      (which class holds the cursor value labels)
#
# For every plot page of every case in RUN_FOLDER, each graph (PltLinebarplot)
# gets its own x-axis (sharing level 0), autoscale off and the zoom window;
# the page is written with the "Write graphic" command (ComWr), as
# frt_4_export_plots.py does (same format, size and resolution: the ComWr
# defaults); then every graph is put back as it was (x-axis sharing level,
# autoscale mode and x-range), also when an export fails. The restored state
# is read back and compared; any difference is listed in the log.
#
# Run it with DRY_RUN = True first: nothing is changed or written except the
# log. The log then shows, per graph, the x-axis state found (sharing level,
# autoscale mode, range) so you can see that it can be restored.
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

# Only these cases (study case names, * and ? allowed), e.g.
# ["FRT 3PH 0.05 *", "Additional 1"]. None = every case in RUN_FOLDER.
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
#   "uret"       : retained voltage [pu] -> (x_min, x_max), one image "_zoom"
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
            "_zoom_inc": ("inc", -0.1, 0.3),   # 9.9 to 10.3 s
            "_zoom_clr": ("clr", -0.1, 0.5),   # t_clear - 0.1 to t_clear + 0.5 s
        },
    },
}


# ==============================================================================

CONFIG_NAMES = ("project_config.yaml", "project_config_update.yaml")
PLOT_FOLDER = ("PowerFactory Plots", "FRT")
SHARING_TEXT = {0: "local", 1: "page", 2: "desktop"}
# Classes of an FRT plot page that are not value labels
KNOWN_PAGE_CLASSES = {"PltLinebarplot", "PltAxis", "PltDataseries", "PltLegend", "PltTitle"}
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
            return [("_zoom", float(win[0]), float(win[1]))], None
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
    return [("_zoom", float(lo), float(hi))], None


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
# X-axis state of a graph: read, set, restore
# ------------------------------------------------------------------------------
def _get(obj, attr):
    try:
        if obj is not None and obj.HasAttribute(attr):
            return obj.GetAttribute(attr)
    except Exception:
        pass
    return None


def local_x_axis(plot):
    """The graph's own x-axis (child 'x-Axis' PltAxis), or None."""
    try:
        axes = plot.GetContents("x-Axis.PltAxis") or []
    except Exception:
        axes = []
    return axes[0] if axes else None


def axis_values(ax):
    if ax is None:
        return None
    return {"min": _get(ax, "rangeMin"), "max": _get(ax, "rangeMax"),
            "auto": _get(ax, "iAutoScale")}


def read_state(plot):
    """
    X-axis state of one graph: sharing level (from where the axis in use
    sits: the graph 0, the page 1, the desktop 2), autoscale mode and range
    of the axis in use, and the values of the graph's own x-axis.
    """
    used = plot.GetAxisX()
    parent = used.GetParent() if used is not None else None
    cls = parent.GetClassName() if parent is not None else ""
    level = {"PltLinebarplot": 0, "GrpPage": 1, "SetDesktop": 2}.get(cls)
    return {"level": level, "axis_parent": cls or "none", "used": axis_values(used),
            "local": axis_values(local_x_axis(plot))}


def state_text(st):
    u = st["used"] or {}
    lvl = st["level"]
    lvl_txt = f"{lvl} ({SHARING_TEXT[lvl]})" if lvl is not None else f"unknown (axis in {st['axis_parent']})"
    return (f"sharing {lvl_txt}, autoscale {u.get('auto')}, "
            f"x {u.get('min')} to {u.get('max')} s")


def can_restore(st):
    """Sharing level and the own axis' range and autoscale must be known."""
    loc = st["local"] or {}
    return (st["level"] is not None and loc.get("min") is not None
            and loc.get("max") is not None and loc.get("auto") is not None)


def zoom(plot, x_min, x_max):
    plot.SetAxisSharingLevelX(0)
    plot.SetAutoScaleModeX(0)
    plot.SetScaleX(float(x_min), float(x_max))


def restore(plot, st):
    """Own axis range and autoscale back (while local), then the sharing level."""
    loc = st["local"]
    plot.SetAxisSharingLevelX(0)
    plot.SetScaleX(float(loc["min"]), float(loc["max"]))
    plot.SetAutoScaleModeX(int(loc["auto"]))
    plot.SetAxisSharingLevelX(int(st["level"]))


def same(a, b):
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(float(a) - float(b)) <= 1e-9
    return a == b


def compare(before, after):
    """Differences between two read_state results (texts)."""
    out = []
    if before["level"] != after["level"]:
        out.append(f"sharing {before['level']} -> {after['level']}")
    for part in ("used", "local"):
        b, a = before[part] or {}, after[part] or {}
        for k in ("min", "max", "auto"):
            if not same(b.get(k), a.get(k)):
                out.append(f"{part} axis {k} {b.get(k)} -> {a.get(k)}")
    return out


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


def zoom_page(app, board, page, windows, case_dir, log):
    """
    Zoom every graph of one page to each window and export it; every graph
    is restored in the finally block. Returns the number of files written.
    """
    plots = sorted(page.GetContents("*.PltLinebarplot") or [], key=lambda p: p.loc_name)
    if not plots:
        log.warn(f"    {page.loc_name}: no graphs (PltLinebarplot) on the page")
        return 0
    states = [(p, read_state(p)) for p in plots]
    for p, st in states:
        log.detail(f"      {page.loc_name} / {p.loc_name}: {state_text(st)}")
    bad = [p.loc_name for p, st in states if not can_restore(st)]
    if bad:
        log.warn(f"    {page.loc_name}: x-axis state of {', '.join(bad)} cannot be read, "
                 "so it could not be restored: page NOT exported (nothing changed)")
        return 0
    if DRY_RUN:
        for suffix, lo, hi in windows:
            path = os.path.join(case_dir, f"{safe_name(page.loc_name)}{suffix}.{FORMAT}")
            log.line(f"    {page.loc_name:14s} {lo:6.2f} to {hi:6.2f} s -> {path}  (dry run)")
        return 0
    os.makedirs(case_dir, exist_ok=True)
    board.Show(page)
    n, changed = 0, []
    try:
        for suffix, lo, hi in windows:
            path = os.path.join(case_dir, f"{safe_name(page.loc_name)}{suffix}.{FORMAT}")
            for p, st in states:
                if p not in changed:
                    changed.append(p)
                zoom(p, lo, hi)
            try:
                err = export_page(app, board, page, path)
            except Exception as exc:                  # log it, restore, go on
                err = f"error: {exc}"
            if err:
                log.warn(f"    {page.loc_name:14s} {lo:6.2f} to {hi:6.2f} s -> FAILED: {err}")
            else:
                n += 1
                log.line(f"    {page.loc_name:14s} {lo:6.2f} to {hi:6.2f} s -> {path}")
    finally:
        for p, st in states:
            if p not in changed:
                continue
            try:
                restore(p, st)
            except Exception as exc:
                log.warn(f"    {page.loc_name} / {p.loc_name}: restore FAILED: {exc}")
                continue
            diff = compare(st, read_state(p))
            if diff:
                log.warn(f"    {page.loc_name} / {p.loc_name}: not as before after restore: "
                         + "; ".join(diff))
    return n


# ------------------------------------------------------------------------------
# Log
# ------------------------------------------------------------------------------
class Log:
    def __init__(self, app):
        self.app, self.lines, self.warnings = app, [], 0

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
    if CASES:
        cases = [c for c in cases if any(fnmatch.fnmatchcase(c.loc_name.lower(), str(p).lower())
                                         for p in CASES)]
    log.line("=" * 72)
    log.line("  GCC FRT: zoomed plot export" + ("   DRY RUN (nothing changed or exported)"
                                                if DRY_RUN else ""))
    log.line("=" * 72)
    log.line(f"  Config      : {cfg_file}")
    log.line(f"  Case folder : {folder.loc_name}   ({len(cases)} case(s))")
    log.line(f"  Pages       : {', '.join(PAGES)}")
    log.line(f"  Split long  : {SPLIT_LONG_FAULTS}")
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
    log.line("  Object classes on the plot pages (count, example). Cursor value labels")
    log.line("  are among the classes not marked 'graph':")
    for cls, (n, ex) in sorted(classes.items()):
        mark = "graph" if cls in KNOWN_PAGE_CLASSES else "CHECK (label?)"
        log.line(f"    {cls:22s} {n:5d}   {mark:15s} e.g. {ex}")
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
