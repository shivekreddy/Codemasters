# ==============================================================================
# EON: element loading per study case
# ==============================================================================
# For every study case of an EON run (Study Cases\EON_<timestamp>\, made by
# eon_1_reactive_power_cases.py) the script runs the case's load flow and
# lists the loading of every in-service element, grouped:
#     Transformers, Lines and cables, Generating units, Reactive power compensation
#
# Output: <paths.root>\EON Results\<EON run>\eon_element_loading.csv
#     one row per element, one column per case (loading in %), and the maximum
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
REPORT_FROM = 80.0          # output window: elements at or above this loading are counted
Q_TEXT = {"max_lagging": "Q max lagging", "max_leading": "Q max leading", "zero": "Q 0",
          "small": "|Q| <= 10 % Pmax", "min_0.2_lagging": "Q >= 20 % Pmax",
          "none": "Q 0 (no requirement)", "none_lagging": "Q max lagging (no requirement)"}


# ==============================================================================
# TABLES (pure, no PowerFactory)
# ==============================================================================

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


def write_csv(results, path):
    """
    One table: Group | Element | Type | loading [%] per case | Max.
    results: [{"short": column name, "converged": bool,
               "groups": [(group, [(name, type, loading %)])]}]
    A case whose load flow did not converge has an empty column.
    """
    import csv
    cols = [r["short"] for r in results]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Group", "Element", "Type"] + cols + ["Max"])
        for gname, _ in GROUPS:
            names = {}
            for res in results:
                for g, items in res["groups"]:
                    if g == gname:
                        for n, t, _ld in items:
                            names.setdefault(n, t)
            for n in sorted(names, key=natural):
                vals = []
                for res in results:
                    ld = next((x[2] for g, items in res["groups"] if g == gname
                               for x in items if x[0] == n), None)
                    vals.append(ld)
                mx = max((v for v in vals if v is not None), default=None)
                w.writerow([gname, n, names[n]]
                           + ["" if v is None else f"{v:.1f}" for v in vals]
                           + ["" if mx is None else f"{mx:.1f}"])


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
            n_hi = sum(ld >= REPORT_FROM for ld, _ in allv)
            app.PrintPlain(f"  {res['short']:5s} max {mx[0]:6.1f} % ({mx[1]}), "
                           f"{n_hi} element(s) at or above {REPORT_FROM:g} %")

    out = os.path.join(ec.results_dir(cfg, "results", tag), "eon_element_loading.csv")
    write_csv(results, out)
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
