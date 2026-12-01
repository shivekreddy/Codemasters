# ==============================================================================
# EON: element loading per study case
# ==============================================================================
# For every study case of an EON run (Study Cases\EON_<timestamp>\, made by
# eon_1_reactive_power_cases.py) the script runs the case's load flow and
# lists the loading of every in-service element, grouped:
#     Transformers, Lines and cables, Generating units, Reactive power compensation
# Loadings are colour coded (bands in eon_config.yaml, element_check):
#     yellow  80-90 %     orange  90-100 %     red  100 % and above
#
# Output: <paths.root>\EON Results\<EON run>\eon_element_loading.xlsx
#     Overview      every element (rows) x every case (columns)
#     one sheet per case, ready to copy into the report
#
# Usage: point a ComPython object at this script and run it from PowerFactory.
# The scratch cases "EON Pmax search", "EON checks" and "EON sweeps" are skipped.
# ==============================================================================

import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.pop("eon_common", None)          # always load this folder's copy
import eon_common as ec                      # noqa: E402

# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Element groups, in the order of the tables (PowerFactory classes per group)
GROUPS = [
    ("Transformers", ["ElmTr2", "ElmTr3"]),
    ("Lines and cables", ["ElmLne"]),
    ("Generating units", ["ElmGenstat", "ElmPvsys", "ElmSym"]),
    ("Reactive power compensation", ["ElmSvs", "ElmShnt"]),
]
SKIP_CASES = ("EON Pmax search", "EON checks", "EON sweeps")
DEFAULT_BANDS = (80.0, 90.0, 100.0)        # yellow from, orange from, red from [%]

FILL = {"yellow": "FFE699", "orange": "F4B183", "red": "FF8B8B", "head": "D9D9D9",
        "group": "F2F2F2"}
Q_TEXT = {"max_lagging": "Q max lagging", "max_leading": "Q max leading", "zero": "Q 0",
          "small": "|Q| <= 10 % Pmax", "min_0.2_lagging": "Q >= 20 % Pmax",
          "none": "Q 0 (no requirement)", "none_lagging": "Q max lagging (no requirement)"}


# ==============================================================================
# TABLES (pure, no PowerFactory)
# ==============================================================================

def band(loading, bands):
    """'red' / 'orange' / 'yellow' / None for a loading in %."""
    if loading is None:
        return None
    y, o, r = bands
    if loading >= r - 1e-9:
        return "red"
    if loading >= o - 1e-9:
        return "orange"
    if loading >= y - 1e-9:
        return "yellow"
    return None


def natural(name):
    """Sort key: 'PV 2' before 'PV 10'."""
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(name))]


def case_title(sc_name, cases):
    """Readable title from the eon_1 case definition with this study case name."""
    c = next((c for c in cases if c.get("name") == sc_name), None)
    if c is None:
        return sc_name
    if c["id"] == "N":
        return "Reference case N: U 1.00 pu, P 100 % Pmax, Q 0"
    cid = c["id"][1:].lstrip("0") if c["id"].startswith("C") else c["id"]
    return (f"Case {cid}: U {c['u']:.2f} pu, P {c['p'] * 100:.0f} % Pmax, "
            f"{Q_TEXT.get(c['q_mode'], c['q_mode'])}")


def case_short(sc_name, cases):
    c = next((c for c in cases if c.get("name") == sc_name), None)
    if c is None:
        return sc_name[:28]
    return c["id"][1:].lstrip("0") if c["id"].startswith("C") else c["id"]


def write_workbook(results, path, bands=DEFAULT_BANDS, label=""):
    """
    results: [{"case": study case name, "title": str, "short": str,
               "converged": bool, "groups": [(group, [(name, type, loading %)])]}]
    """
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    thin = Side(style="thin", color="808080")
    box = Border(top=thin, bottom=thin, left=thin, right=thin)

    def put(ws, row, col, value, fill=None, bold=False, fmt=None, align="left"):
        c = ws.cell(row, col, value)
        c.border = box
        c.alignment = Alignment(horizontal=align, vertical="center")
        if fill:
            c.fill = PatternFill("solid", fgColor=FILL[fill])
        if bold:
            c.font = Font(bold=True)
        if fmt:
            c.number_format = fmt
        return c

    def legend(ws, row):
        y, o, r = bands
        for k, (f, t) in enumerate((("yellow", f"Loading {y:g} % to {o:g} %"),
                                    ("orange", f"Loading {o:g} % to {r:g} %"),
                                    ("red", f"Loading {r:g} % and above"))):
            c = ws.cell(row + k, 1, t)
            c.fill = PatternFill("solid", fgColor=FILL[f])
            c.border = box

    wb = Workbook()

    # Overview: elements x cases
    ws = wb.active
    ws.title = "Overview"
    ws.cell(1, 1, f"Element loading [%] per case {label}".strip()).font = Font(bold=True, size=12)
    put(ws, 3, 1, "Element", "head", True)
    put(ws, 3, 2, "Type", "head", True)
    for j, res in enumerate(results):
        put(ws, 3, 3 + j, res["short"], "head", True, align="center")
    put(ws, 3, 3 + len(results), "Max", "head", True, align="center")
    row = 4
    for gname, _ in GROUPS:
        names = {}
        for res in results:
            for g, items in res["groups"]:
                if g == gname:
                    for n, t, ld in items:
                        names.setdefault(n, t)
        if not names:
            continue
        ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3 + len(results))
        put(ws, row, 1, gname, "group", True)
        row += 1
        for n in sorted(names, key=natural):
            put(ws, row, 1, n)
            put(ws, row, 2, names[n])
            vals = []
            for j, res in enumerate(results):
                ld = next((x[2] for g, items in res["groups"] if g == gname
                           for x in items if x[0] == n), None)
                vals.append(ld)
                put(ws, row, 3 + j, ld if ld is not None else "-", band(ld, bands), fmt="0.0",
                    align="center")
            mx = max((v for v in vals if v is not None), default=None)
            put(ws, row, 3 + len(results), mx if mx is not None else "-", band(mx, bands),
                True, "0.0", "center")
            row += 1
    legend(ws, row + 1)
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 28, 22
    ws.freeze_panes = "C4"

    # One sheet per case
    used = set()
    for res in results:
        name = re.sub(r"[\\/*?:\[\]]", "", res["short"])[:28] or "case"
        while name in used:
            name += "_"
        used.add(name)
        ws = wb.create_sheet(name)
        ws.cell(1, 1, res["title"]).font = Font(bold=True, size=12)
        if not res["converged"]:
            ws.cell(3, 1, "Load flow did not converge: no loadings.")
            continue
        put(ws, 3, 1, "Element", "head", True)
        put(ws, 3, 2, "Type", "head", True)
        put(ws, 3, 3, "Loading [%]", "head", True, align="center")
        row = 4
        for gname, items in res["groups"]:
            if not items:
                continue
            ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=3)
            put(ws, row, 1, gname, "group", True)
            row += 1
            for n, t, ld in sorted(items, key=lambda x: natural(x[0])):
                put(ws, row, 1, n)
                put(ws, row, 2, t)
                put(ws, row, 3, ld, band(ld, bands), ld is not None and ld >= bands[2] - 1e-9,
                    "0.0", "center")
                row += 1
        legend(ws, row + 1)
        ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 28, 22
        ws.column_dimensions["C"].width = 12
    wb.save(path)


# ==============================================================================
# POWERFACTORY
# ==============================================================================

def _attr(obj, name):
    try:
        return obj.GetAttribute(name)
    except Exception:
        return None


def collect(app):
    """Loadings of every in-service element in the active study case after its load flow."""
    out = []
    for gname, classes in GROUPS:
        items = []
        for cls in classes:
            for o in app.GetCalcRelevantObjects(f"*.{cls}") or []:
                if getattr(o, "outserv", 0):
                    continue
                ld = _attr(o, "c:loading")
                if ld is None:
                    continue
                typ = getattr(o, "typ_id", None)
                items.append((o.loc_name, typ.loc_name if typ else cls, float(ld)))
        out.append((gname, items))
    return out


def run(app):
    cfg = ec.load_yaml(ec.config_path(__file__))
    ecfg = cfg.get("element_check") or {}
    bands = tuple(float(x) for x in ecfg.get("bands_pct") or DEFAULT_BANDS)

    study = app.GetProjectFolder("study")
    folders = study.GetContents("EON_*.IntFolder") or []
    want = ecfg.get("study_folder")
    if want:
        folders = [f for f in folders if f.loc_name == want]
    if not folders:
        raise RuntimeError("No EON run folder in Study Cases" + (f" named '{want}'" if want else "")
                           + ". Run eon_1_reactive_power_cases.py first.")
    folder = max(folders, key=lambda f: f.loc_name)        # EON_<timestamp>: newest last
    tag = folder.loc_name

    cases = []
    man = os.path.join(ec.results_dir(cfg, "raw", tag, create=False), "eon_manifest.json")
    if os.path.isfile(man):
        with open(man, "r", encoding="utf-8") as f:
            cases = json.load(f).get("cases", [])
    order = {c["name"]: i for i, c in enumerate(cases)}
    scs = [s for s in folder.GetContents("*.IntCase") or [] if s.loc_name not in SKIP_CASES]
    scs.sort(key=lambda s: (order.get(s.loc_name, 10 ** 6), natural(s.loc_name)))
    app.PrintPlain(f"  Study cases: Study Cases\\{tag} ({len(scs)} cases)\n")

    results = []
    for sc in scs:
        sc.Activate()
        try:
            err = app.GetFromStudyCase("ComLdf").Execute()
            groups = collect(app) if not err else []
        finally:
            sc.Deactivate()
        res = {"case": sc.loc_name, "title": case_title(sc.loc_name, cases),
               "short": case_short(sc.loc_name, cases), "converged": not err, "groups": groups}
        results.append(res)
        allv = [(ld, n) for _, items in groups for n, _, ld in items]
        if err:
            app.PrintWarn(f"  {res['short']:5s} load flow did not converge")
        elif allv:
            mx = max(allv)
            n_hi = sum(ld >= bands[0] for ld, _ in allv)
            app.PrintPlain(f"  {res['short']:5s} max {mx[0]:6.1f} % ({mx[1]}), "
                           f"{n_hi} element(s) at or above {bands[0]:g} %")

    out = os.path.join(ec.results_dir(cfg, "results", tag), "eon_element_loading.xlsx")
    write_workbook(results, out, bands, f"({tag})")
    app.PrintPlain(f"\n  Written: {out}")


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


_app = _powerfactory_app()
if _app is not None:
    _app.ClearOutputWindow()
    _app.PrintPlain("=" * 72 + "\n  EON: element loading per study case\n" + "=" * 72)
    try:
        run(_app)
    except Exception as _exc:
        _app.PrintError(f"EON element loading aborted: {_exc}")
        raise
