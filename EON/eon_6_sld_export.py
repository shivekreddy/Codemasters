# ==============================================================================
# EON: single line diagram with load flow results, one per study case
# ==============================================================================
# For every study case of an EON run (Study Cases\EON_<timestamp>\, made by
# eon_1_reactive_power_cases.py) the script activates the case, opens the
# single line diagram, runs the case's load flow and exports the diagram with
# its result boxes (the report appendix "graphical results per case").
#
# Output: <paths.root>\EON Results\<EON run>\Load flow plots\
#     lf_<mode>_<case>.png  one per case and point, mode discharging / charging,
#                           case 00-13 or P1-P4 (format: report.sld_format)
#     captions.txt          one caption per file
#
# Settings in eon_config.yaml:
#     report.sld_diagram    name of the diagram (IntGrfnet); null = the first
#                           diagram in the project's Diagrams folder
#     report.sld_format     png | pdf | svg | emf
#     element_check.study_folder   the EON run (null = newest)
# Set up the diagram once (result boxes, colouring by loading, zoom) as it
# should appear in the report; the script does not change it.
#
# Usage: point a ComPython object at this script and run it from PowerFactory
# with the graphics window open (exporting needs the user interface).
# ==============================================================================

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.pop("eon_common", None)          # always load this folder's copy
import eon_common as ec                      # noqa: E402

Q_TEXT = {"max_lagging": "Q max lagging", "max_leading": "Q max leading", "zero": "Q 0",
          "small": "Q between -10 % and 10 % Pmax", "min_0.2_lagging": "Q at least 20 % Pmax",
          "none": "no Q requirement (Q 0)", "none_lagging": "no Q requirement (Q max lagging)"}


# ==============================================================================
# NAMES AND CAPTIONS (pure)
# ==============================================================================

def case_of(sc_name, cases):
    return next((c for c in cases if c.get("name") == sc_name), None)


def file_id(sc_name, cases):
    """'C07' -> 'lf_discharging_07', 'P1-CH' -> 'lf_charging_P1'; unknown
    cases: 'sld_' + the study case name made file-safe."""
    c = case_of(sc_name, cases)
    if c is not None:
        cid = str(c["id"]).split(ec.CHARGING_SUFFIX)[0]
        return f"lf_{ec.mode_of(c)}_{cid[1:] if cid.startswith('C') else cid}"
    return "sld_" + "".join(ch if ch.isalnum() or ch in "-_" else "_" for ch in sc_name)[:40]


def caption(sc_name, cases):
    c = case_of(sc_name, cases)
    if c is None:
        return f"Single line diagram with load flow results, study case {sc_name}."
    mode = ", charging" if ec.mode_of(c) == "charging" else ""
    cid = str(c["id"]).split(ec.CHARGING_SUFFIX)[0]
    if ec.is_reference(c):
        what = f"reference case 00: U 1.00 pu, P {c['p'] * 100:.0f} % Pmax, Q 0"
    else:
        what = (f"point {cid[1:]}" if cid.startswith("P") else f"case {cid[1:]}")
        what += (f": U {c['u']:.2f} pu, P {c['p'] * 100:.0f} % Pmax, "
                 f"{Q_TEXT.get(c['q_mode'], c['q_mode'])}")
    return f"Single line diagram with load flow results, {what}{mode}."


# ==============================================================================
# POWERFACTORY
# ==============================================================================

def find_diagram(app, name):
    dia = app.GetProjectFolder("dia")
    allg = (dia.GetContents("*.IntGrfnet", 1) if dia else []) or []
    if name:
        hit = [g for g in allg if g.loc_name.upper() == str(name).upper()]
        if not hit:
            raise RuntimeError(f"Diagram '{name}' not found. Diagrams in the project: "
                               + ", ".join(g.loc_name for g in allg))
        return hit[0]
    if not allg:
        raise RuntimeError("No single line diagram (IntGrfnet) in the project's Diagrams folder.")
    if len(allg) > 1:
        app.PrintWarn(f"  {len(allg)} diagrams found, exporting '{allg[0].loc_name}'. Set "
                      "report.sld_diagram in eon_config.yaml to choose ("
                      + ", ".join(g.loc_name for g in allg) + ").")
    return allg[0]


def export(app, diagram, path):
    """Diagram to file: ComWr.ExportGraphicTab (where the PowerFactory version has it),
    else the open graphic as WMF (SetDesktop.WriteWMF). Returns the file written."""
    wr = app.GetFromStudyCase("ComWr")
    if wr is not None and hasattr(wr, "ExportGraphicTab"):
        if wr.ExportGraphicTab(diagram, path) == 0:
            return path
        raise RuntimeError(f"ComWr.ExportGraphicTab failed for {path}")
    desk = app.GetDesktop() if hasattr(app, "GetDesktop") else app.GetGraphicsBoard()
    stem = os.path.splitext(path)[0]
    if desk is None or not desk.WriteWMF(stem):
        raise RuntimeError(f"Export failed for {stem}.wmf (graphics window open?)")
    return stem + ".wmf"


def run(app, want=None):
    cfg = ec.load_yaml(ec.config_path(__file__))
    rcfg = cfg.get("report") or {}
    fmt = str(rcfg.get("sld_format") or "png").lower().lstrip(".")
    tag, cases, scs = ec.eon_study_cases(app, cfg, want or (cfg.get("element_check") or {}).get("study_folder"))
    app.PrintPlain("  The diagram shows what its result boxes are set to: set them once to P [MW], "
                   "Q [Mvar] and loading [%] on branches and U [kV] and [p.u.] on busbars.")
    out_dir = os.path.join(ec.results_dir(cfg, "results", tag), "Load flow plots")
    os.makedirs(out_dir, exist_ok=True)
    app.PrintPlain(f"  Study cases: Study Cases\\{tag} ({len(scs)} cases)")
    app.PrintPlain(f"  Output     : {out_dir}\n")

    lines, diagram = [], None
    for sc in scs:
        sc.Activate()
        try:
            if diagram is None:                   # diagrams are project data: found once
                diagram = find_diagram(app, rcfg.get("sld_diagram"))
            diagram.Show()
            err = app.GetFromStudyCase("ComLdf").Execute()
            if err:
                app.PrintWarn(f"  {sc.loc_name}: load flow did not converge, not exported")
                continue
            f = export(app, diagram, os.path.join(out_dir, f"{file_id(sc.loc_name, cases)}.{fmt}"))
            lines.append(f"{os.path.basename(f)}: {caption(sc.loc_name, cases)}")
            app.PrintPlain(f"  {sc.loc_name}: {os.path.basename(f)}")
        finally:
            sc.Deactivate()
    with open(os.path.join(out_dir, "captions.txt"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")
    app.PrintPlain(f"\n  {len(lines)} diagram(s) written to {out_dir}")


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


_app = _powerfactory_app() if __name__ != "eon_6_sld_export" else None
if _app is not None:
    _app.ClearOutputWindow()
    _app.PrintPlain("=" * 72 + "\n  EON: single line diagrams per study case\n" + "=" * 72)
    try:
        run(_app)
    except Exception as _exc:
        _app.PrintError(f"EON single line diagram export aborted: {_exc}")
        raise
