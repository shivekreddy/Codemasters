# ==============================================================================
# FRT standalone: export the results of FRT study cases to CSV
# ==============================================================================
# For FRT studies set up and simulated by hand (any project). Writes exactly
# the files of Working Scripts\FRT\frt_3_export_raw_data.py, so the standalone
# check (frt_standalone_check.py) and the suite's frt_5 can read them:
#
#   <OUTPUT_DIR>\<EXPORT_NAME>\
#       FRT 1PH 0.05 Q0\POC.csv, GU Terminal.csv          (one plant)
#                       POC.csv, GU Terminal 1.csv, GU Terminal 2.csv  (two plants)
#       FRT 1PH 0.05 Qmax\...
#       export_manifest.json
#
# Each CSV: time_s + 10 signals (phase voltages A/B/C, U1, U2, P, Q, Ip1, Iq1,
# Iq2) of one busbar + one branch, read from the case's result file (ElmRes of
# its initial conditions command). Nothing is simulated or changed.
#
# Case folders are named "FRT <n>PH <Uret> <Q>" (the name the check expects),
# taken from the study case name and the names of the folders it sits in, e.g.
#   "FRT 2PH 0.05pu_420ms Q0"           -> FRT 2PH 0.05 Q0
#   "1P-60U-Qmax"                       -> FRT 1PH 0.6 Qmax
#   2PH\Q_0\"Uret 20%"                  -> FRT 2PH 0.2 Q0
# Names it cannot read are listed and skipped; map them in CASE_NAMES.
#
# Usage: fill in the SETTINGS, point a ComPython object at this script and run
# it from PowerFactory. No other files needed (no project config, no PyYAML).
# ==============================================================================

import csv
import fnmatch
import json
import os
import re
from datetime import datetime

import powerfactory


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Folder to write to (created if missing). The export goes into a subfolder
# EXPORT_NAME (None = the name of CASE_FOLDER, or "FRT export").
OUTPUT_DIR = r"C:\Users\SHIRED\OneDrive - DNV\Projects\10512392 - NNWZ - GCC PV type D\HVC\Simulation Results\FRT - Ramp Rate"
EXPORT_NAME = None

# Folder under Study Cases holding the FRT cases (searched in all subfolders),
# e.g. "FRT". None = every study case in the project.
CASE_FOLDER = "FRT"

# Only these cases (study case names, * and ? allowed). None = all.
CASES = None

# POC: busbar (ElmTerm, voltages) and the branch for P, Q and currents
# (ElmCoup breaker, or a line / transformer), exact loc_name.
POC_BUSBAR = "TenneT HV Station"
POC_BRANCH = "NAP_Anschluss"

# Generating unit terminals: one entry per plant, (GU busbar ElmTerm,
# representative inverter ElmGenstat / ElmPvsys / ElmSym). One plant ->
# "GU Terminal.csv", two plants -> "GU Terminal 1.csv" and "GU Terminal 2.csv".
PLANTS = [
    ("TS1-A 1", "TS1-A 1 PV 1"),
]

# Names in the CSV column headers (the check shows the plant name from these).
POC_NAME = "POC"
PLANT_NAMES = ["HVC"]          # one per plant, e.g. ["HVC", "Novar"]

# Study case name -> "FRT <n>PH <Uret> <Q>", for names the script cannot read,
# e.g. {"Case 7": "FRT 3PH 0.2 Qmax"}
CASE_NAMES = {}


# ==============================================================================

# Same variables and headers as the suite (gcc_common.FRT_RAW_* / VARIABLE_LABELS)
BUSBAR_VARS = ["m:u:A", "m:u:B", "m:u:C", "m:u1", "m:u2"]
SOURCE_VARS = ["m:Psum:bus1", "m:Qsum:bus1", "m:i1P:bus1", "m:i1Q:bus1", "m:i2Q:bus1"]
LABELS = {
    "m:u:A": ("Line-Ground Voltage A", "p.u."),
    "m:u:B": ("Line-Ground Voltage B", "p.u."),
    "m:u:C": ("Line-Ground Voltage C", "p.u."),
    "m:u1": ("Positive-Sequence Voltage", "p.u."),
    "m:u2": ("Negative-Sequence Voltage", "p.u."),
    "m:Psum:bus1": ("Total Active Power", "MW"),
    "m:Qsum:bus1": ("Total Reactive Power", "Mvar"),
    "m:i1P:bus1": ("Positive-Sequence Active Current", "p.u."),
    "m:i1Q:bus1": ("Positive-Sequence Reactive Current", "p.u."),
    "m:i2Q:bus1": ("Negative-Sequence Reactive Current", "p.u."),
}
BUSBAR_CLASSES = ("ElmTerm",)
POC_BRANCH_CLASSES = ("ElmCoup", "ElmLne", "ElmTr2", "ElmTr3", "StaSwitch")
INVERTER_CLASSES = ("ElmGenstat", "ElmPvsys", "ElmSym")
_BAD = re.compile(r'[<>:"/\\|?*\x00-\x1f]')


# ------------------------------------------------------------------------------
# Case names
# ------------------------------------------------------------------------------
def frt_case_name(case_name, parents=()):
    """
    'FRT <n>PH <Uret> <Q>' from the study case name, else from the names of
    the folders it sits in (nearest first). None if fault type, retained
    voltage or Q condition cannot be found.
    """
    if case_name in CASE_NAMES:
        return CASE_NAMES[case_name]
    texts = [case_name] + list(parents)

    def first(fn):
        for t in texts:
            v = fn(t)
            if v is not None:
                return v
        return None

    def fault(t):
        m = re.search(r"(?<![0-9.])([123])\s*-?\s*P(?:H|HASE)?(?![a-z])", t, re.I)
        return m.group(1) if m else None

    def uret(t):
        m = re.search(r"(?<![0-9])(0?\.\d+)\s*(?:pu|p\.u\.)?(?![0-9])", t, re.I)
        if m:
            return float(m.group(1))
        m = re.search(r"(?<![0-9.])(\d{1,2})\s*(?:U\b|%)", t, re.I)
        return int(m.group(1)) / 100.0 if m else None

    def q(t):
        m = re.search(r"Q[ _-]?(0|max|min)(?![a-z0-9])", t, re.I)
        return {"0": "Q0", "max": "Qmax", "min": "Qmin"}[m.group(1).lower()] if m else None

    f, u, qq = first(fault), first(uret), first(q)
    if f is None or u is None or qq is None:
        return None
    return f"FRT {f}PH {u:g} {qq}"


def parents_of(case, top):
    """Folder names from the case up to (not including) the top folder."""
    out, p = [], case.GetParent()
    while p is not None and p != top and p.GetClassName() == "IntFolder":
        out.append(p.loc_name)
        p = p.GetParent()
    return out


# ------------------------------------------------------------------------------
# Export
# ------------------------------------------------------------------------------
def header(name, var):
    desc, unit = LABELS[var]
    return f"{name} {desc} ({unit})"


def pages():
    if len(PLANT_NAMES) != len(PLANTS):
        raise RuntimeError("PLANT_NAMES needs one name per entry in PLANTS.")
    if not 1 <= len(PLANTS) <= 2:
        raise RuntimeError("PLANTS must hold one or two plants.")

    def page(bus, bus_name, src, src_classes, src_name):
        return ([(bus, BUSBAR_CLASSES, bus_name, v) for v in BUSBAR_VARS]
                + [(src, src_classes, src_name, v) for v in SOURCE_VARS])

    out = [("POC", page(POC_BUSBAR, POC_NAME, POC_BRANCH, POC_BRANCH_CLASSES, POC_NAME))]
    for n, ((gu, inv), name) in enumerate(zip(PLANTS, PLANT_NAMES), 1):
        pname = "GU Terminal" if len(PLANTS) == 1 else f"GU Terminal {n}"
        out.append((pname, page(gu, name, inv, INVERTER_CLASSES, name)))
    return out


def column_index(res):
    """{(LOC_NAME, class, variable): column} of every recorded variable."""
    index = {}
    for i in range(res.GetNumberOfColumns()):
        obj, var = res.GetObject(i), res.GetVariable(i)
        if obj is not None and var:
            index.setdefault((obj.loc_name.upper(), obj.GetClassName(), var), i)
    return index


def find_column(index, elm, classes, var):
    """(column, factor). A bus1 branch variable not recorded is taken from
    bus2 with the sign flipped (same orientation as the suite's export)."""
    for cls in classes:
        key = (elm.upper(), cls, var)
        if key in index:
            return index[key], 1.0
    if var.endswith(":bus1"):
        alt = var[:-1] + "2"
        for cls in classes:
            key = (elm.upper(), cls, alt)
            if key in index:
                return index[key], -1.0
    return None, 1.0


def export_case(app, case, case_dir, page_list):
    """One CSV per page. (n_rows, t_end, files, missing, notes); n_rows 0 = no results."""
    case.Activate()
    inc = app.GetFromStudyCase("ComInc")
    res = inc.p_resvar if inc is not None else None
    if res is None:
        return 0, None, [], [], []
    res.Load()
    try:
        n = res.GetNumberOfRows()
        if not n or n <= 0:
            return 0, None, [], [], []
        index = column_index(res)
        times = []
        for row in range(n):
            err, t = res.GetValue(row, -1)
            times.append(None if err else t)
        os.makedirs(case_dir, exist_ok=True)
        files, missing, notes = [], [], []
        for page_name, curves in page_list:
            cols, heads = [], []
            for elm, classes, legend, var in curves:
                col, fac = find_column(index, elm, classes, var)
                if col is None:
                    missing.append(f"{page_name}: {elm} {var}")
                elif fac < 0:
                    notes.append(f"{page_name}: {elm} {var} from bus2 x -1")
                cols.append((col, fac))
                heads.append(header(legend, var))
            fname = f"{page_name}.csv"
            with open(os.path.join(case_dir, fname), "w", newline="", encoding="utf-8") as f:
                w = csv.writer(f)
                w.writerow(["time_s"] + heads)
                for row, t in enumerate(times):
                    if t is None:
                        continue
                    vals = []
                    for col, fac in cols:
                        if col is None:
                            vals.append("")
                            continue
                        err, v = res.GetValue(row, col)
                        vals.append("" if err else repr(round(fac * v, 10)))
                    w.writerow([round(t, 6)] + vals)
            files.append({"page": page_name, "csv_file": fname, "columns": heads})
        t_end = next((t for t in reversed(times) if t is not None), None)
        return n, t_end, files, missing, notes
    finally:
        res.Release()


def main():
    app = powerfactory.GetApplication()
    app.ClearOutputWindow()
    app.PrintPlain("=" * 72)
    app.PrintPlain("  FRT standalone export")
    app.PrintPlain("=" * 72)
    study = app.GetProjectFolder("study")
    if study is None:
        app.PrintError("No project active.")
        return
    top = study
    if CASE_FOLDER:
        found = [f for f in study.GetContents("*.IntFolder", 1) if f.loc_name == CASE_FOLDER]
        if not found:
            app.PrintError(f"Folder '{CASE_FOLDER}' not found under Study Cases.")
            return
        top = found[0]
    cases = sorted(top.GetContents("*.IntCase", 1), key=lambda c: c.loc_name)
    if CASES:
        cases = [c for c in cases if any(fnmatch.fnmatchcase(c.loc_name.lower(), str(p).lower())
                                         for p in CASES)]
    page_list = pages()
    out_dir = os.path.join(OUTPUT_DIR, _BAD.sub("_", EXPORT_NAME or (CASE_FOLDER or "FRT export")))
    os.makedirs(out_dir, exist_ok=True)
    app.PrintPlain(f"  Cases from : Study Cases\\{CASE_FOLDER or ''}   ({len(cases)} case(s))")
    app.PrintPlain(f"  Pages      : {', '.join(p for p, _ in page_list)}")
    app.PrintPlain(f"  Output     : {out_dir}\n")

    named, unreadable, seen = [], [], {}
    for c in cases:
        name = frt_case_name(c.loc_name, parents_of(c, top))
        if name is None:
            unreadable.append(c.loc_name)
        elif name in seen:
            app.PrintWarn(f"  '{c.loc_name}' and '{seen[name]}' both read as '{name}': "
                          f"'{c.loc_name}' skipped (set CASE_NAMES)")
        else:
            seen[name] = c.loc_name
            named.append((c, name))

    entries, no_results, failed, all_missing = [], [], [], {}
    app.EchoOff()
    try:
        for case, name in named:
            try:
                n, t_end, files, missing, notes = export_case(
                    app, case, os.path.join(out_dir, name), page_list)
            except Exception as exc:
                failed.append((case.loc_name, str(exc)))
                continue
            if n == 0:
                no_results.append(case.loc_name)
                continue
            entries.append({"case": name, "folder": name, "study_case": case.loc_name,
                            "n_rows": n, "t_end_s": round(t_end, 6) if t_end is not None else None,
                            "files": files, "missing_variables": missing, "notes": notes})
            if missing:
                all_missing[name] = missing
            app.PrintPlain(f"  {case.loc_name:34s} -> {name:20s} {n} rows, t_end = {t_end:.3f} s"
                           + (f", {len(missing)} variable(s) missing" if missing else ""))
    finally:
        active = app.GetActiveStudyCase()
        if active is not None:
            active.Deactivate()
        app.EchoOn()

    manifest = {
        "study_case_folder": CASE_FOLDER, "exported": datetime.now().isoformat(timespec="seconds"),
        "exporter": "frt_standalone_export.py", "output_dir": out_dir,
        "pages": [p for p, _ in page_list],
        "time_base_note": "Time step may be non-uniform: interpolate on time_s.",
        "cases": sorted(entries, key=lambda e: e["case"]),
        "skipped_no_results": no_results, "unreadable_names": unreadable,
        "failed": [{"case": n, "error": e} for n, e in failed],
    }
    with open(os.path.join(out_dir, "export_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2)

    app.PrintPlain("")
    app.PrintPlain("=" * 72)
    app.PrintPlain(f"  {len(entries)} case(s) exported to {out_dir}")
    if no_results:
        app.PrintPlain(f"  Skipped, no simulation results ({len(no_results)}): " + ", ".join(no_results))
    if unreadable:
        app.PrintWarn(f"  Skipped, name not read as 'FRT <n>PH <Uret> <Q>' ({len(unreadable)}): "
                      + ", ".join(unreadable) + "   -> set CASE_NAMES")
    for name, missing in all_missing.items():
        app.PrintWarn(f"  Not in the result file of {name} (left blank): " + "; ".join(missing))
    for name, err in failed:
        app.PrintWarn(f"  FAILED  {name}: {err}")
    app.PrintPlain("  Next: frt_standalone_check.py with INPUT_DIR = the folder above")
    app.PrintPlain("=" * 72)


main()
