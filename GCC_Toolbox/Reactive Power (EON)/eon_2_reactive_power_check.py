"""
EON: reactive power capability, compliance check
================================================
Reads one run of eon_1_reactive_power_cases.py (eon_cases.csv +
eon_manifest.json) and writes freq-style results:

    <paths.root>\\EON Results\\<EON run>\\eon_reactive_power.xlsx
        Summary      every RfG case and six-point case, PASS / FAIL (fails red)
        RfG cases    the case table of the grid code with the simulated values
        Six-point    the six-point procedure
        Sweeps       capability sweeps (information)
        info         basis, tolerances, assumptions
Report figures: eon_4_capability_figures.py. Report tables: eon_5_report_tables.py.

Requirements: NBNL RfG compliance verification v2.0, 4.2.8; Netcode
elektriciteit Art. 3.19 sub 1-9, Art. 3.15 sub 9a (in the requirements file
copied into the manifest). Tolerances: eon_config.yaml, reactive_power.

Usage from PowerFactory: point a ComPython object at this script (no
settings). Command line:
    python eon_2_reactive_power_check.py [<run folder>] [--out <xlsx>]
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.pop("eon_common", None)
import eon_common as ec                      # noqa: E402

_say = print
_warn = print

FAIL_FILL, PASS_FILL, HEADER_FILL = "FF9999", "C6EFCE", "9BD7F0"
Q_TEXT = {"max_lagging": "max lagging", "max_leading": "max leading", "zero": "0",
          "small": "between -10 % and 10 % Pmax",
          "min_0.2_lagging": "between 20 % Pmax and max lagging", "none": "no requirement",
          "none_lagging": "no requirement (max lagging set)"}


# ==============================================================================
# EVALUATION (pure)
# ==============================================================================

def _f(x):
    try:
        v = float(x)
        return None if math.isnan(v) else v
    except (TypeError, ValueError):
        return None


def load_run(folder: str) -> tuple[list[dict], dict]:
    with open(os.path.join(folder, "eon_manifest.json"), "r", encoding="utf-8") as f:
        man = json.load(f)
    rows = []
    with open(os.path.join(folder, "eon_cases.csv"), "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in ("u_target", "p_target", "q_target_pu", "p_min_allowed", "u_poc",
                      "p_poc_mw", "q_poc_mvar", "p_setpoint_mw", "p_final_pu",
                      "unit_loading_max_pct", "unit_u_min_pu", "unit_u_max_pu", "unit_imax_pu",
                      "unit_smax_pu", "unit_smax_p_pu", "unit_smax_q_pu", "q_setpoint_mvar",
                      "cap_lead_mvar", "cap_lag_mvar"):
                r[k] = _f(r.get(k))
            r["converged"] = str(r.get("converged")).lower() == "true"
            r["p_reduced"] = str(r.get("p_reduced")).lower() == "true"
            r["footnote"] = r.get("footnote") or None
            r["mode"] = r.get("mode") or ec.mode_of(r)
            rows.append(r)
    return rows, man


_P_KEYS = ("p_target", "p_poc_mw", "p_setpoint_mw", "p_final_pu", "p_min_allowed",
           "unit_smax_p_pu")


def mode_rows(rows: list[dict], man: dict, mode: str, mirror: bool = True) -> tuple[list[dict], dict]:
    """
    The rows of one mode for the report figures and tables (eon_4, eon_5).
    Charging rows are given as the discharging layout: id without '-CH' and
    every active power as |P| (the Q requirement is the same at |P|); each row
    keeps mode = 'charging' for the captions. mirror=False keeps P negative
    (report tables). The manifest copy gets
    'mode' and the limiting case of that mode only.
    """
    out = []
    for r in rows:
        if r.get("mode", "discharging") != mode:
            continue
        r = dict(r)
        if mode == "charging":
            r["id"] = r["id"][:-len(ec.CHARGING_SUFFIX)] if r["id"].endswith(ec.CHARGING_SUFFIX) else r["id"]
            for k in (_P_KEYS if mirror else ()):
                if r.get(k) is not None:
                    r[k] = -r[k]
        out.append(r)
    m = dict(man, mode=mode)
    pm = dict(man.get("pmax") or {})
    lim = str(pm.get("limiting_case") or "")
    lid = lim.split()[0] if lim else ""
    if mode == "charging":
        pm["limiting_case"] = (lim.replace(lid, lid[:-len(ec.CHARGING_SUFFIX)], 1)
                               if lid.endswith(ec.CHARGING_SUFFIX) else None)
    elif lid.endswith(ec.CHARGING_SUFFIX):
        pm["limiting_case"] = None
    m["pmax"] = pm
    return out, m


def q_requirement(r: dict, pmax: float, rp: dict) -> tuple[str, float | None, float | None]:
    """(text, lower bound, upper bound) of Q at the POC [Mvar] for one case."""
    tol = float(rp.get("q_tol_mvar", 0.01))          # solver accuracy, one-sided
    mode, qt = r["q_mode"], (r["q_target_pu"] or 0.0) * pmax
    if mode == "max_lagging":
        return f">= {qt:.2f} Mvar ({qt / pmax:+.3f} Pmax)", qt - tol, None
    if mode == "max_leading":
        return f"<= {qt:.2f} Mvar ({qt / pmax:+.3f} Pmax)", None, qt + tol
    if mode == "min_0.2_lagging":
        return f">= {0.2 * pmax:.2f} Mvar (+0.200 Pmax)", 0.2 * pmax - tol, None
    if mode == "zero":
        return f"0 +/- {tol:.2f} Mvar", -tol, tol
    if mode == "small":
        return f"|Q| <= {0.1 * pmax:.2f} Mvar (10 % Pmax)", -0.1 * pmax, 0.1 * pmax
    return "no requirement", None, None


def evaluate(r: dict, man: dict) -> dict:
    """
    One RfG or six-point case (NBNL 4.2.8): converged, POC voltage on target,
    P as required (or reduced within the footnote's allowance), Q within the
    requirement, and at the inverters every terminal voltage within the
    inverter band (inverter_u_range_pu) and no current above the limit
    (inverter_imax_pu), as "requirement fulfilled" in the DNV memos. A P that
    misses the controller setpoint is flagged.
    """
    pmax = float(man["plant"]["pmax_mw"])
    rp = man.get("reactive_power", {})
    checks, flags = {}, [f for f in (r.get("flags") or "").split(" | ")
                         if f and not f.startswith("P reduced to")]
    if not r["converged"]:
        return {"result": "FAIL", "checks": {"converged": False},
                "flags": flags or ["load flow not converged"], "q_text": q_requirement(r, pmax, rp)[0],
                "margins": {}, "binding": None}
    utol = 2 * rp.get("u_tol_pu", 0.001)
    checks["U"] = abs(r["u_poc"] - r["u_target"]) <= utol
    ptol = rp.get("p_tol_frac_pmax", 0.001) * pmax
    p, p_req = r["p_poc_mw"], r["p_target"] * pmax
    if r["footnote"] and r["p_reduced"]:
        pmin = r["p_min_allowed"]
        # |P| (charging: P and the floor are negative); never above the case P
        checks["P"] = ((pmin is None or abs(p) >= abs(pmin) * pmax - ptol)
                       and abs(p) <= abs(p_req) + ptol)
        flags.append(f"P reduced to {p / pmax * 100:.1f} % Pmax, allowed by footnote "
                     f"{r['footnote']}" + (f" (down to {pmin * 100:.0f} %)" if pmin else ""))
        if "below 50 % Pmax" in str(r.get("flags") or ""):
            flags.append("WARNING: |P| below 50 % Pmax (footnote 2, no floor)")
    else:
        checks["P"] = abs(p - p_req) <= ptol
    if r.get("p_setpoint_mw") is not None and abs(p - r["p_setpoint_mw"]) > ptol:
        flags.append(f"P at the POC {p:.2f} MW differs from the controller setpoint "
                     f"{r['p_setpoint_mw']:.2f} MW: check that the load flow has "
                     "'Active Power Control: According to Secondary Control'")
    text, lo, hi = q_requirement(r, pmax, rp)
    q = r["q_poc_mvar"]
    checks["Q"] = (lo is None or q >= lo) and (hi is None or q <= hi)
    band = rp.get("inverter_u_range_pu", [0.85, 1.10])
    imax = rp.get("inverter_imax_pu", 1.0)
    eps = 0.5 * 10 ** -int(rp.get("inverter_u_decimals", 3))
    if r.get("unit_u_min_pu") is not None:
        checks["Umin"] = r["unit_u_min_pu"] >= band[0] - eps
    if r.get("unit_u_max_pu") is not None:
        checks["Umax"] = r["unit_u_max_pu"] <= band[1] + eps
    smax = rp.get("inverter_smax_pu", 1.0)
    if r.get("unit_imax_pu") is not None:
        checks["Imax"] = r["unit_imax_pu"] <= imax + 1e-6
    if r.get("unit_smax_pu") is not None:
        checks["Smax"] = r["unit_smax_pu"] <= smax + 1e-6
    # margin to each inverter limit [pu]; the smallest is the binding limit
    margins = {}
    if r.get("unit_u_max_pu") is not None:
        margins["Umax"] = band[1] - r["unit_u_max_pu"]
    if r.get("unit_u_min_pu") is not None:
        margins["Umin"] = r["unit_u_min_pu"] - band[0]
    if r.get("unit_imax_pu") is not None:
        margins["Imax"] = imax - r["unit_imax_pu"]
    if r.get("unit_smax_pu") is not None:
        margins["Smax"] = smax - r["unit_smax_pu"]
    binding = min(margins, key=margins.get) if margins else None
    for k, ok in checks.items():
        if not ok:
            flags.append({"U": f"POC voltage {r['u_poc']:.4f} pu, target {r['u_target']:.3f} pu",
                          "P": f"P {p:.3f} MW, required {p_req:.3f} MW",
                          "Q": f"Q {q:.3f} Mvar, required {text}",
                          "Umin": f"inverter Umin {r.get('unit_u_min_pu') or 0:.3f} pu below {band[0]} pu "
                                  f"({r.get('unit_u_min_name')})",
                          "Umax": f"inverter Umax {r.get('unit_u_max_pu') or 0:.3f} pu above {band[1]} pu "
                                  f"({r.get('unit_u_max_name')})",
                          "Imax": f"inverter Imax {r.get('unit_imax_pu') or 0:.3f} pu above {imax} pu "
                                  f"({r.get('unit_imax_name') or r.get('unit_loading_max_name')})",
                          "Smax": f"inverter S {r.get('unit_smax_pu') or 0:.3f} pu above {smax} pu "
                                  f"({r.get('unit_smax_name')})"}[k])
    return {"result": "PASS" if all(checks.values()) else "FAIL", "checks": checks,
            "flags": flags, "q_text": text, "margins": margins, "binding": binding}


# ==============================================================================
# OUTPUT
# ==============================================================================

def _table(ws, r0, title, head, body, fails=None, widths=None):
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    thin = Side(style="thin", color="999999")
    ws.cell(r0, 1, title).font = Font(bold=True, size=12)
    for c, h in enumerate(head, 1):
        cell = ws.cell(r0 + 1, c, h)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=HEADER_FILL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
    for i, row in enumerate(body):
        for c, v in enumerate(row, 1):
            cell = ws.cell(r0 + 2 + i, c, v)
            cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            cell.alignment = Alignment(vertical="top", wrap_text=True,
                                       horizontal="left" if isinstance(v, str) and len(v) > 12 else "center")
            if fails and (i, c - 1) in fails:
                cell.fill = PatternFill("solid", fgColor=FAIL_FILL)
                cell.font = Font(bold=True, color="9C0006")
            elif v in ("PASS", "Yes"):
                cell.fill = PatternFill("solid", fgColor=PASS_FILL)
                cell.font = Font(bold=True, color="006100")
    for c, w in enumerate(widths or [], 1):
        ws.column_dimensions[get_column_letter(c)].width = w
    return r0 + 3 + len(body)


def _r(x, n):
    return "-" if x is None else round(float(x), n)


def case_rows(rows, evals, pmax, man=None):
    """
    Table 4-1 of the DNV memos: case | setpoints (Pinv, Qinv, Upcc) | at the
    PCC (P [MW], P [pu], Q [Mvar], Q [pu]) | at the inverters (Umin, Umax,
    Imax) | requirement fulfilled | notes. Values that break the requirement red.
    """
    head = ["Case", "Pinv [MW]", "Qinv [Mvar]", "Upcc [pu]",
            "Ppcc [MW]", "Ppcc [pu]", "Qpcc [Mvar]", "Qpcc [pu]",
            "Umin [pu]", "Umax [pu]", "Imax [pu]", "Smax [pu]",
            "Limiting quantity", "Requirement fulfilled",
            "Requirement at the PCC", "Notes"]
    body, fails = [], set()
    for i, (r, e) in enumerate(zip(rows, evals)):
        fn = f", footnote {r['footnote']}" if r["footnote"] else ""
        req = (f"U {r['u_target']:.2f} pu, P {r['p_target'] * 100:.0f} %{fn}; "
               f"Q {Q_TEXT.get(r['q_mode'], r['q_mode'])}: {e['q_text']}")
        p, q = r.get("p_poc_mw"), r.get("q_poc_mvar")
        body.append([r["id"], _r(r.get("p_setpoint_mw"), 3), _r(r.get("q_setpoint_mvar"), 3),
                     _r(r.get("u_target"), 2), _r(p, 3), _r(None if p is None else p / pmax, 2),
                     _r(q, 3), _r(None if q is None else q / pmax, 2),
                     _r(r.get("unit_u_min_pu"), 2), _r(r.get("unit_u_max_pu"), 2),
                     _r(r.get("unit_imax_pu"), 2), _r(r.get("unit_smax_pu"), 2),
                     limiting_quantity(r, e, man or {"plant": {"pmax_mw": pmax}}),
                     "Yes" if e["result"] == "PASS" else "No", req, " | ".join(e["flags"])])
        col = {"U": 3, "P": 4, "Q": 6, "Umin": 8, "Umax": 9, "Imax": 10, "Smax": 11,
               "converged": 13}
        for k, ok in e["checks"].items():
            if not ok:
                fails.add((i, col[k]))
                if k == "P":
                    fails.add((i, 5))
                if k == "Q":
                    fails.add((i, 7))
        if r.get("p_reduced"):
            fails.add((i, 4))                    # curtailed P shown red, as in the memo
        if e["result"] == "FAIL":
            fails.add((i, 13))
    return head, body, fails


def limiting_quantity(r, e, man) -> str:
    """'Limiting quantity' column: the closest inverter limit and its margin,
    or the P reached where the footnote allowed a reduction."""
    b = e.get("binding")
    if not b:
        return "-"
    if r.get("p_reduced"):
        txt = (f"{b}, P reduced to {r['p_poc_mw'] / float(man['plant']['pmax_mw']) * 100:.1f} % "
               f"(footnote {r['footnote']})")
    else:
        txt = f"{b}, margin {e['margins'][b]:.4f} pu"
    lim = str((man.get("pmax") or {}).get("limiting_case") or "")
    if lim and lim.split()[0] == r["id"]:
        txt += " (sets Pmax)"
    return txt


def pmax_text(man: dict) -> str:
    pm = man.get("pmax") or {}
    p = float(man["plant"]["pmax_mw"])
    if pm.get("mode") == "determined":
        lim = pm.get("limiting_case")
        tol, ff = pm.get("tol_mw"), pm.get("first_fail_mw")
        rd = pm.get("round_down_mw")
        txt = (f"Pmax {ec.pmax_str(man)} MW DETERMINED: the highest Pmax at which every RfG case passes"
               + (" (discharging; the charging cases are run at this Pmax)"
                  if man.get("charging") else "")
               + (f" (search step {tol:.4g} MW)" if tol else "")
               + (f"; bracket: last pass {pm.get('last_pass_mw', p):.3f} MW, first fail {ff:.3f} MW"
                  if ff is not None else "")
               + (f"; limiting case just above: {lim}" if lim else f"; {pm.get('note')}")
               + (f"; search result {pm.get('searched_mw', p):.3f} MW rounded down to "
                  f"{rd:g} MW, the cases are run at {ec.pmax_str(man)} MW" if rd else ""))
        c = pm.get("contracted_mw")
        if c:
            txt += (f". Contracted Pmax {c:.3f} MW: "
                    + ("met" if p >= c - 1e-9 else f"NOT met ({p - c:+.3f} MW)"))
        nm = pm.get("non_monotonic_fails_mw")
        if nm:
            txt += (". NOTE: Pmax " + ", ".join(f"{x:.3f}" for x in nm) + " MW failed although "
                    f"{p:.3f} MW passes (pass / fail not monotonic: taps, convergence)")
        if pm.get("voltage_limited"):
            txt += (f". VOLTAGE-LIMITED: below 50 % of the upper bound "
                    f"{pm.get('upper_bound_mw', 0):.3f} MW (check the taps and where the "
                    "inverter voltage is read)")
        return txt
    return f"Pmax {p:g} MW as given in eon_config.yaml"


def write_excel(rows: list[dict], man: dict, out: str) -> None:
    from openpyxl import Workbook
    pmax = float(man["plant"]["pmax_mw"])
    rfg = [r for r in rows if r["group"] == "rfg"]
    six = [r for r in rows if r["group"] == "six"]
    sweeps = [r for r in rows if r["group"].startswith("sweep")]
    ev_rfg, ev_six = [evaluate(r, man) for r in rfg], [evaluate(r, man) for r in six]

    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    allr, alle = rfg + six, ev_rfg + ev_six
    n_fail = sum(e["result"] == "FAIL" for e in alle)
    from openpyxl.styles import Font
    ws.cell(1, 1, f"Reactive power capability ({man.get('run_tag', '')}), "
                  f"Pmax {ec.pmax_str(man)} MW, table '{man['case_table']}'").font = Font(bold=True, size=13)
    ws.cell(2, 1, f"{len(alle)} case(s): {len(alle) - n_fail} pass, {n_fail} fail. Failed cells are red.")
    ws.cell(3, 1, pmax_text(man))
    head, body, fails = case_rows(allr, alle, pmax, man)
    _table(ws, 4, "Setpoints and results of the simulation cases (setpoints | at the PCC | "
                  "at the inverters)", head, body, fails,
           [7, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])
    ws.freeze_panes = "B6"

    ws = wb.create_sheet("RfG cases")
    head, body, fails = case_rows(rfg, ev_rfg, pmax, man)
    nxt = _table(ws, 1, f"Reactive power capability simulations, {man['case_table']} "
                        f"(NBNL 4.2.8)", head, body, fails,
                 [7, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])
    notes = [f"{k}) {v.get('basis')}" for k, v in man["requirements"].get("p_reduction", {}).items()]
    for i, n in enumerate(notes):
        ws.cell(nxt + i, 1, n)

    ws = wb.create_sheet("Six-point")
    head, body, fails = case_rows(six, ev_six, pmax, man)
    _table(ws, 1, "Six-point procedure (low / medium / high P, maximum leading / lagging)",
           head, body, fails, [7, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])

    ws = wb.create_sheet("Sweeps")
    body = [[r["id"], _r(r.get("u_target"), 3), _r(r.get("p_target"), 2), r["q_mode"],
             _r(r.get("u_poc"), 4), _r(r.get("p_poc_mw"), 2), _r(r.get("q_poc_mvar"), 2),
             _r(None if r.get("q_poc_mvar") is None else r["q_poc_mvar"] / pmax, 3),
             _r(r.get("unit_imax_pu"), 2), "yes" if r["converged"] else "NO"]
            for r in sweeps]
    _table(ws, 1, "Capability sweeps (Q requested beyond the requirement; information only)",
           ["Point", "U target", "P target", "Request", "U sim", "P sim [MW]", "Q sim [Mvar]",
            "Q/Pmax", "Imax [pu]", "Converged"], body, None,
           [12, 9, 9, 13, 9, 10, 10, 9, 12, 10])

    log = (man.get("pmax") or {}).get("log")
    if log:
        ws = wb.create_sheet("Pmax search")
        _table(ws, 1, "Pmax search: every RfG case at each Pmax tried (bisection)",
               ["Pmax tried [MW]", "All RfG cases", "First failing case"],
               [[round(e["pmax_mw"], 2), "PASS" if e["pass"] else "FAIL", e.get("fail") or ""]
                for e in log], {(i, 1) for i, e in enumerate(log) if not e["pass"]}, [16, 14, 110])

    ws = wb.create_sheet("info")
    rp = man.get("reactive_power", {})
    info = [("Basis", man["requirements"].get("meta", {}).get("document")),
            ("Run", man.get("run_tag")), ("Created", man.get("created")),
            ("Pmax", pmax_text(man)), ("POC", f"{man['plant'].get('poc_voltage_kv')} kV"),
            ("Case table", man["case_table"]),
            ("Module", (f"ESM (N-ESM, PPM requirements; ESMCVD 2.0 3.1), type "
                        f"{(man.get('pmax') or {}).get('esm_type') or man['plant'].get('module_type')} "
                        "by Pmax (type D: Pmax >= 60 MW; the connection voltage does not set the "
                        "ESM type)") if str(man["plant"].get("module")).lower() == "esm"
             else man["plant"].get("module")),
            ("Modes", "discharging and charging (P = -P, same U, Q requirement and footnote; "
                      "ESMCVD 2.0 4.1: generation and consumption mode); ids ending -CH are "
                      "charging" if man.get("charging") else "discharging only"),
            ("Q sign", "positive = lagging (supply / export), negative = leading (absorb)"),
            ("Q tolerance", f"{rp.get('q_tol_mvar', 0.01):g} Mvar, one-sided (solver accuracy): "
                            "max lagging Q >= Qreq - tol, max leading Q <= -Qreq + tol, "
                            "zero |Q| <= tol"),
            ("Case 5 basis", "|Q| <= 10 % of Pmax (the Pmax of this run)"),
            ("Case 11 basis", "Q >= 20 % of Pmax - tol"),
            ("P tolerance", f"{rp.get('p_tol_frac_pmax', 0.001) * 100:g} % Pmax (project value)"),
            ("Inverter current", "m:I:bus1 / Ir with Ir = Sr / (sqrt(3) x Un) of each unit "
                                 "(Sr = sgn x ngnum, Un = terminal nominal voltage), else S / U; "
                                 "not c:loading, which is the apparent power loading"),
            ("Inverter limits", f"terminal voltage {rp.get('inverter_u_range_pu', [0.85, 1.10])} pu, "
                                f"current <= {rp.get('inverter_imax_pu', 1.0)} pu, apparent power "
                                f"<= {rp.get('inverter_smax_pu', 1.0)} pu of the rating in the "
                                "model (sgn x ngnum)"),
            ("Voltage precision", f"{int(rp.get('inverter_u_decimals', 3))} decimals: a voltage "
                                  f"passes up to {0.5 * 10 ** -int(rp.get('inverter_u_decimals', 3)):g} pu "
                                  "beyond the band (rounding)"),
            ("Voltage measured at", ("busbars " + ", ".join(rp["inverter_u_busbars"])
                                     if isinstance(rp.get("inverter_u_busbars"), list) else
                                     f"busbars {rp['inverter_u_busbars']}"
                                     if rp.get("inverter_u_busbars") else
                                     "the inverter terminals")),
            ("Limiting quantity", "the inverter quantity closest to its limit per case "
                                  "(Umax, Umin, Imax, Smax) and its margin in pu; where the "
                                  "footnote allowed a P reduction, the P reached instead (the "
                                  "case then runs at its limit by design)"),
            ("P reduction", "only in cases with a footnote; highest P that meets Q without overloading a unit"),
            ("POC bus1 orientation", man.get("poc_bus1_orientation"))]
    for i, (k, v) in enumerate(info, 1):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, str(v))
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 22, 100

    wb.save(out)


def result_key(cid: str) -> str:
    """Key in results.json: 'C07' / 'C07-CH' -> '07', 'C00' -> '00', 'P1' -> 'P1'."""
    cid = str(cid)
    if cid.endswith(ec.CHARGING_SUFFIX):
        cid = cid[:-len(ec.CHARGING_SUFFIX)]
    m = re.match(r"C(\d+)(.*)$", cid)
    return f"{int(m.group(1)):02d}{m.group(2)}" if m else cid


def _rnd(x, n):
    return None if x is None else round(float(x), n)


def build_results(rows: list[dict], man: dict) -> dict:
    """
    results.json: Pmax, the limiting case, whether every case and point passes
    (both modes), and per mode ('dis' discharging, 'chg' charging) and case:
      cp   at the connection point: U [pu], U_kV, P [MW], Q [Mvar], P_pct and
           Q_pct [% of Pmax], Qreq (the requirement as text), reduced (P
           reduced under a footnote), pass
      conv at the converters: Vmax, Vmin [pu], I, S [pu of the rating], the
           converter with the highest current, and the flags of the case
    """
    pmax = float(man["plant"]["pmax_mw"])
    kv = man["plant"].get("poc_voltage_kv")
    pm = man.get("pmax") or {}
    lim = str(pm.get("limiting_case") or "")
    out = {"pmax_mw": round(pmax, 3), "pmax_mode": pm.get("mode", "given"),
           "pmax_searched_mw": _rnd(pm.get("searched_mw"), 3),
           "limiting_case": result_key(lim.split()[0]) if lim else None,
           "limiting_text": lim or None, "esm_type": pm.get("esm_type"),
           "poc_voltage_kv": kv, "case_table": man.get("case_table"),
           "confirmed": True, "cp": {"dis": {}, "chg": {}}, "conv": {"dis": {}, "chg": {}}}
    for r in [r for r in rows if r["group"] in ("rfg", "six")]:
        e = evaluate(r, man)
        md = "chg" if r.get("mode") == "charging" else "dis"
        k = result_key(r["id"])
        conv = r["converged"] and r.get("p_poc_mw") is not None
        if e["result"] != "PASS":
            out["confirmed"] = False
        out["cp"][md][k] = {
            "U": _rnd(r.get("u_poc"), 4) if conv else None,
            "U_kV": _rnd(r["u_poc"] * float(kv), 2) if conv and kv else None,
            "P": _rnd(r.get("p_poc_mw"), 3) if conv else None,
            "Q": _rnd(r.get("q_poc_mvar"), 3) if conv else None,
            "P_pct": _rnd(r["p_poc_mw"] / pmax * 100, 2) if conv else None,
            "Q_pct": _rnd(r["q_poc_mvar"] / pmax * 100, 2) if conv else None,
            "Qreq": e["q_text"], "reduced": bool(r.get("p_reduced")),
            "pass": e["result"] == "PASS"}
        out["conv"][md][k] = {
            "Vmax": _rnd(r.get("unit_u_max_pu"), 4), "Vmin": _rnd(r.get("unit_u_min_pu"), 4),
            "I": _rnd(r.get("unit_imax_pu"), 4), "S": _rnd(r.get("unit_smax_pu"), 4),
            "I_unit": r.get("unit_imax_name") or None, "flags": e["flags"]}
    return out


def run(folder: str, out: str | None = None) -> int:
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _warn(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = load_run(folder)
    out = out or os.path.join(folder, "eon_reactive_power.xlsx")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    write_excel(rows, man, out)
    res = build_results(rows, man)
    js = os.path.join(os.path.dirname(os.path.abspath(out)), "results.json")
    with open(js, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    for r in [r for r in rows if r["group"] in ("rfg", "six")]:
        e = evaluate(r, man)
        _say(f"   {r['id']:7s} {e['result']:5s} " + " | ".join(e["flags"]))
    _say(pmax_text(man))
    _say(f"\nWritten: {out}\nWritten: {js}")
    return 0


def default_folders(script_file: str | None = None) -> tuple[str, str]:
    cfg = ec.load_yaml(ec.config_path(script_file or __file__))
    raw = ec.results_dir(cfg, "raw", create=False)
    name = (cfg.get("paths") or {}).get("eon_run")
    data = os.path.join(raw, name) if name else ec.latest_run_dir(raw)
    if not data or not os.path.isdir(data):
        raise RuntimeError(f"No EON run found in {raw}. Run eon_1_reactive_power_cases.py first.")
    out_dir = ec.results_dir(cfg, "results", os.path.basename(data.rstrip("/\\")))
    return data, os.path.join(out_dir, "eon_reactive_power.xlsx")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="EON reactive power capability check")
    ap.add_argument("folder", nargs="?", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    if a.folder is None:
        folder, out = default_folders()
        return run(folder, a.out or out)
    return run(a.folder, a.out)


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


if __name__ == "__main__" or (_powerfactory_app() is not None
                               and __name__ != "eon_2_reactive_power_check"):
    _app = _powerfactory_app()
    if _app is not None:
        _say, _warn = _app.PrintPlain, _app.PrintWarn
        _app.ClearOutputWindow()
        try:
            _folder, _out = default_folders()
            _app.PrintPlain(f"  Data   : {_folder}\n  Output : {_out}\n")
            run(_folder, _out)
        except Exception as _exc:
            _app.PrintError(f"EON reactive power check aborted: {_exc}")
            raise
    else:
        sys.exit(main())
