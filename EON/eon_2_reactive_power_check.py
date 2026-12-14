"""
EON: reactive power capability, compliance check
================================================
Reads one run of eon_1_reactive_power_cases.py (eon_cases.csv +
eon_manifest.json) and writes freq-style results:

    <paths.root>\\EON Results\\<EON run>\\eon_reactive_power.xlsx
        Summary      every case and P-Q profile point, PASS / FAIL (fails red)
        Cases <mode> the case table of the grid code with the simulated values,
                     per mode (discharging; charging for an ESM)
        Points <mode>  Points 1-6 of the P-Q profile (page 72), per mode
        Sweeps       capability sweeps (information)
        info         basis, tolerances, assumptions
Report figures: eon_4_capability_figures.py. Report tables: eon_5_report_tables.py.

Requirements: NBNL PGMCVD 2.0 (ESMCVD 2.0 for an ESM), 4.2.8; Systeemcode
elektriciteit Art. 3.17, Art. 3.13 lid 9 (in the requirements file copied
into the manifest). Charging cases are evaluated as the discharging ones with
|P|. Tolerances: eon_config.yaml, reactive_power.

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
    pl = man.setdefault("plant", {})
    if "cp_voltage_kv" not in pl and "poc_voltage_kv" in pl:      # runs of earlier versions
        pl["cp_voltage_kv"] = pl["poc_voltage_kv"]
    rows = []
    with open(os.path.join(folder, "eon_cases.csv"), "r", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            for k in [k for k in r if k and "_poc" in k]:              # earlier versions: POC
                r.setdefault(k.replace("_poc", "_cp"), r.pop(k))
            for k in ("u_target", "p_target", "q_target_pu", "q_req_pu", "p_min_allowed", "u_cp",
                      "p_cp_mw", "q_cp_mvar", "p_setpoint_mw", "p_final_pu",
                      "unit_loading_max_pct", "unit_u_min_pu", "unit_u_max_pu", "unit_imax_pu",
                      "unit_smax_pu", "unit_smax_p_pu", "unit_smax_q_pu", "q_setpoint_mvar",
                      "cap_lead_mvar", "cap_lag_mvar", "unit_imax_a", "unit_imax_p_mw",
                      "unit_imax_q_mvar", "unit_imax_s_mva"):
                r[k] = _f(r.get(k))
            for k in [k for k in r if k and k.startswith(("tx_", "cab_"))]:
                r[k] = _f(r.get(k))
            r["at_search_bound"] = str(r.get("at_search_bound")).lower() == "true"
            if r.get("q_req_pu") is None:                    # runs of earlier versions
                r["q_req_pu"] = r["q_target_pu"]
            r["converged"] = str(r.get("converged")).lower() == "true"
            r["p_reduced"] = str(r.get("p_reduced")).lower() == "true"
            r["footnote"] = r.get("footnote") or None
            r["mode"] = ec.mode_of(r)
            rows.append(r)
    return rows, man


def q_requirement(r: dict, pmax: float, rp: dict) -> tuple[str, float | None, float | None]:
    """(text, lower bound, upper bound) of Q at the CP [Mvar] for one case."""
    tol = float(rp.get("q_tol_mvar", 0.01))          # solver accuracy, one-sided
    mode = r["q_mode"]
    qt = (r.get("q_req_pu", r["q_target_pu"]) or 0.0) * pmax         # required (Points: profile at P)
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
    One RfG or six-point case (NBNL 4.2.8): converged, CP voltage on target,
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
    checks["U"] = abs(r["u_cp"] - r["u_target"]) <= utol
    ptol = rp.get("p_tol_frac_pmax", 0.001) * pmax
    p, p_req = r["p_cp_mw"], r["p_target"] * pmax
    if r["footnote"] and r["p_reduced"]:
        pmin = r["p_min_allowed"]
        checks["P"] = pmin is None or abs(p) >= pmin * pmax - ptol     # charging: |P|
        flags.append(f"P reduced to {p / pmax * 100:.1f} % Pmax, allowed by footnote "
                     f"{r['footnote']}" + (f" (down to {pmin * 100:.0f} %)" if pmin else ""))
    else:
        checks["P"] = abs(p - p_req) <= ptol
    if r.get("p_setpoint_mw") is not None and abs(p - r["p_setpoint_mw"]) > ptol:
        flags.append(f"P at the CP {p:.2f} MW differs from the controller setpoint "
                     f"{r['p_setpoint_mw']:.2f} MW: check that the load flow has "
                     "'Active Power Control: According to Secondary Control'")
    text, lo, hi = q_requirement(r, pmax, rp)
    q = r["q_cp_mvar"]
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
            flags.append({"U": f"CP voltage {r['u_cp']:.4f} pu, target {r['u_target']:.3f} pu",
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
    Table 4-1 of the DNV memos: case | setpoints (Pinv, Qinv, U CP) | at the
    CP (P [MW], P [pu], Q [Mvar], Q [pu]) | at the inverters (Umin, Umax,
    Imax) | requirement fulfilled | notes. Values that break the requirement red.
    """
    head = ["Case", "Pinv [MW]", "Qinv [Mvar]", "U CP [pu]",
            "P CP [MW]", "P CP [pu]", "Q CP [Mvar]", "Q CP [pu]",
            "Umin [pu]", "Umax [pu]", "Imax [pu]", "Smax [pu]",
            "Limiting quantity", "Requirement fulfilled",
            "Requirement at the CP", "Notes"]
    body, fails = [], set()
    for i, (r, e) in enumerate(zip(rows, evals)):
        fn = f", footnote {r['footnote']}" if r["footnote"] else ""
        req = (f"U {r['u_target']:.2f} pu, P {r['p_target'] * 100:.0f} %{fn}; "
               f"Q {Q_TEXT.get(r['q_mode'], r['q_mode'])}: {e['q_text']}")
        p, q = r.get("p_cp_mw"), r.get("q_cp_mvar")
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
        txt = (f"{b}, P reduced to {r['p_cp_mw'] / float(man['plant']['pmax_mw']) * 100:.1f} % "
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
        tol, ff = pm.get("resolution_mw") or pm.get("tol_mw"), pm.get("first_fail_mw")
        txt = (f"Pmax {p:.3f} MW DETERMINED: the highest Pmax at which every case and point passes (discharging)"
               + (f" (search step {tol:.4g} MW)" if tol else "")
               + (f"; bracket: last pass {pm.get('last_pass_mw', p):.3f} MW, first fail {ff:.3f} MW"
                  if ff is not None else "")
               + (f"; limiting case just above: {lim}" if lim else f"; {pm.get('note')}"))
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
                  f"Pmax {pmax:g} MW, table '{man['case_table']}'").font = Font(bold=True, size=13)
    ws.cell(2, 1, f"{len(alle)} case(s): {len(alle) - n_fail} pass, {n_fail} fail. Failed cells are red.")
    ws.cell(3, 1, pmax_text(man))
    head, body, fails = case_rows(allr, alle, pmax, man)
    _table(ws, 4, "Setpoints and results of the simulation cases (setpoints | at the CP | "
                  "at the inverters)", head, body, fails,
           [7, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])
    ws.freeze_panes = "B6"

    notes = [f"{k}) {v.get('basis')}" for k, v in man["requirements"].get("p_reduction", {}).items()]
    modes = [m for m in ("discharging", "charging") if any(r["mode"] == m for r in allr)]
    for m in modes:
        sel = [(r, e) for r, e in zip(rfg, ev_rfg) if r["mode"] == m]
        ws = wb.create_sheet(f"Cases {m}")
        head, body, fails = case_rows([r for r, _ in sel], [e for _, e in sel], pmax, man)
        nxt = _table(ws, 1, f"Reactive power capability simulations, {m}, {man['case_table']} "
                            f"(NBNL PGMCVD 2.0, page 82)", head, body, fails,
                     [9, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])
        for i, n in enumerate(notes):
            ws.cell(nxt + i, 1, n)
        sel = [(r, e) for r, e in zip(six, ev_six) if r["mode"] == m]
        if sel:
            ws = wb.create_sheet(f"Points {m}")
            head, body, fails = case_rows([r for r, _ in sel], [e for _, e in sel], pmax, man)
            nxt = _table(ws, 1, f"Points 1-6 of the P-Q profile, {m} (NBNL PGMCVD 2.0, page 72)",
                         head, body, fails, [9, 10, 11, 10, 10, 10, 11, 10, 10, 10, 10, 10, 30, 13, 48, 70])
            for i, (pt, c) in enumerate(sorted((man.get("points_covered") or {}).items())):
                ws.cell(nxt + i, 1, f"Point {pt[1:]}: covered by case {c[1:].lstrip('0')}")

    ws = wb.create_sheet("Sweeps")
    body = [[r["id"], _r(r.get("u_target"), 3), _r(r.get("p_target"), 2), r["q_mode"],
             _r(r.get("u_cp"), 4), _r(r.get("p_cp_mw"), 2), _r(r.get("q_cp_mvar"), 2),
             _r(None if r.get("q_cp_mvar") is None else r["q_cp_mvar"] / pmax, 3),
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
            ("Pmax", pmax_text(man)), ("CP", f"{man['plant'].get('cp_voltage_kv')} kV"),
            ("Case table", man["case_table"]),
            ("Operating modes", "discharging and charging (the requirement applies in "
                                "discharging; charging shows operation in both directions)"
                                if any(r["mode"] == "charging" for r in rows) else "discharging"),
            ("Footnotes", "; ".join(f"{k}) {v.get('basis')}" for k, v in
                                    man["requirements"].get("p_reduction", {}).items())),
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
            ("P reduction", "only in cases with a footnote, and only as far as needed: the highest "
                            "|P| that meets Q without overloading a unit"),
            ("CP bus1 orientation", man.get("cp_bus1_orientation"))]
    for i, (k, v) in enumerate(info, 1):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, str(v))
    ws.column_dimensions["A"].width, ws.column_dimensions["B"].width = 22, 100

    wb.save(out)


# ==============================================================================
# RESULTS.JSON, RESULTS.XLSX AND SUMMARY
# ==============================================================================

def case_key(cid) -> str | None:
    """'C07' / 'C07-CH' / 'C07 (U 1.100 ...' -> '07'; 'P1' -> 'P1'."""
    t = str(cid or "").split()
    if not t:
        return None
    c = t[0].split(ec.CHARGING_SUFFIX)[0]
    return c[1:] if c.startswith("C") else c


def q_required_mvar(r: dict, pmax: float) -> float:
    """Q required at the CP [Mvar]: the target of max lagging / leading, 0.20 Pmax
    for case 11, 0 for the cases at Q = 0 (and case 5, simulated at Q = 0)."""
    m = r.get("q_mode")
    if m in ("max_lagging", "max_leading"):
        return (r.get("q_req_pu", r.get("q_target_pu")) or 0.0) * pmax
    if m == "min_0.2_lagging":
        return 0.2 * pmax
    return 0.0


def _n(x, d):
    return None if x is None else round(float(x), d)


def build_results(rows: list[dict], man: dict) -> dict:
    """The results.json structure (keys '00'..'13', 'P1'..'P4'; 'dis' / 'chg')."""
    pmax = float(man["plant"]["pmax_mw"])
    kv = ec.cp_kv(man)
    pm = man.get("pmax") or {}
    sens = man.get("pmax_no_reduction") or {}
    mc = man.get("model_checks") or {}
    res = {"pmax": round(pmax, 1), "confirmed": True,
           "limiting_case": pm.get("limiting_case_id") or case_key(pm.get("limiting_case")),
           "pmax_no_reduction": _n(sens.get("pmax_mw"), 1),
           "limiting_case_no_reduction": case_key(sens.get("limiting_case")),
           "cp": {"dis": {}, "chg": {}}, "conv": {"dis": {}, "chg": {}},
           "tx": {"dis": {}, "chg": {}}, "cab": {"dis": {}, "chg": {}},
           "model_checks": {"n_converters": mc.get("n_converters"),
                            "converter_ir_a": mc.get("converter_ir_a") or [],
                            "installed_mva": mc.get("installed_mva")},
           "warnings": list(man.get("warnings") or [])}
    tx_keys = sorted({k for r in rows for k in r if k and k.startswith("tx_") and k.endswith("_pct")})
    cab_keys = sorted({k for r in rows for k in r if k and k.startswith("cab_") and k.endswith("_pct")})
    for r in [r for r in rows if r["group"] in ("rfg", "six")]:
        e = evaluate(r, man)
        k, md = case_key(r["id"]), ("chg" if r["mode"] == "charging" else "dis")
        ok = e["result"] == "PASS"
        if not ok:
            res["confirmed"] = False
            res["warnings"].append(f"{r['id']} ({r['mode']}) does not pass: " + " | ".join(e["flags"]))
        p, q, u = r.get("p_cp_mw"), r.get("q_cp_mvar"), r.get("u_cp")
        res["cp"][md][k] = {"U": _n(None if u is None else u * kv, 3), "P": _n(p, 3), "Q": _n(q, 3),
                            "P_pct": _n(None if p is None else p / pmax * 100.0, 2),
                            "Qreq": _n(q_required_mvar(r, pmax), 3),
                            "reduced": bool(r.get("p_reduced")), "pass": ok}
        res["conv"][md][k] = {"Vmax": _n(r.get("unit_u_max_pu"), 4), "Vmin": _n(r.get("unit_u_min_pu"), 4),
                              "I": _n(r.get("unit_imax_a"), 1), "P": _n(r.get("unit_imax_p_mw"), 4),
                              "Q": _n(r.get("unit_imax_q_mvar"), 4), "S": _n(r.get("unit_imax_s_mva"), 4)}
        res["tx"][md][k] = {t[3:-4]: _n(r.get(t), 1) for t in tx_keys}
        res["cab"][md][k] = {t[4:-4]: _n(r.get(t), 1) for t in cab_keys}
    if not any(res["cp"]["dis"].values()):
        res["confirmed"] = False
    return res


def write_results(res: dict, out_dir: str) -> tuple[str, str]:
    """results.json and the same data in results.xlsx (one sheet per table)."""
    jpath = os.path.join(out_dir, "results.json")
    with open(jpath, "w", encoding="utf-8") as f:
        json.dump(res, f, indent=2)
    from openpyxl import Workbook
    from openpyxl.styles import Font
    wb = Workbook()
    ws = wb.active
    ws.title = "summary"
    for i, k in enumerate(("pmax", "confirmed", "limiting_case", "pmax_no_reduction",
                           "limiting_case_no_reduction"), 1):
        ws.cell(i, 1, k).font = Font(bold=True)
        ws.cell(i, 2, res[k])
    for sec in ("cp", "conv", "tx", "cab"):
        for md in ("dis", "chg"):
            data = res[sec][md]
            if not data:
                continue
            ws = wb.create_sheet(f"{sec}_{md}")
            cols = list(next(iter(data.values())).keys())
            ws.append(["case"] + cols)
            for c in ws[1]:
                c.font = Font(bold=True)
            for k, v in data.items():
                ws.append([k] + [v.get(c) for c in cols])
    ws = wb.create_sheet("model_checks")
    for k, v in res["model_checks"].items():
        ws.append([k, json.dumps(v) if isinstance(v, list) else v])
    ws = wb.create_sheet("warnings")
    for w in res["warnings"] or ["(none)"]:
        ws.append([w])
    xpath = os.path.join(out_dir, "results.xlsx")
    wb.save(xpath)
    return jpath, xpath


def summary_lines(res: dict) -> list[str]:
    """Pmax, limiting case, Pmax without reduction, every case per mode, warnings."""
    out = ["=" * 72, "  SUMMARY",
           f"  Pmax                  = {res['pmax']:.1f} MW   (limiting case: {res['limiting_case'] or '-'})",
           "  Pmax, no P reduction  = "
           + (f"{res['pmax_no_reduction']:.1f} MW   (limiting case: "
              f"{res['limiting_case_no_reduction'] or '-'}; information only)"
              if res.get("pmax_no_reduction") is not None else "not run"),
           f"  Confirmed (every case and point passes, both modes): "
           f"{'YES' if res['confirmed'] else 'NO'}",
           "", f"  {'Case':5s} {'discharging':>22s} {'charging':>22s}"]
    keys = list(res["cp"]["dis"]) + [k for k in res["cp"]["chg"] if k not in res["cp"]["dis"]]
    for k in keys:
        cells = []
        for md in ("dis", "chg"):
            v = res["cp"][md].get(k)
            cells.append("-" if v is None else
                         f"{(v['P_pct'] if v['P_pct'] is not None else float('nan')):7.1f} % "
                         f"{'PASS' if v['pass'] else 'FAIL'}{' red.' if v['reduced'] else '     '}")
        out.append(f"  {k:5s} {cells[0]:>22s} {cells[1]:>22s}")
    out += ["", f"  Warnings ({len(res['warnings'])}):"]
    out += [f"   - {w}" for w in res["warnings"]] or ["   (none)"]
    out.append("=" * 72)
    return out


def run(folder: str, out: str | None = None) -> int:
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _warn(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = load_run(folder)
    out = out or os.path.join(folder, "eon_reactive_power.xlsx")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    write_excel(rows, man, out)
    for r in [r for r in rows if r["group"] in ("rfg", "six")]:
        e = evaluate(r, man)
        _say(f"   {r['id']:7s} {e['result']:5s} " + " | ".join(e["flags"]))
    _say(pmax_text(man))
    _say(f"\nWritten: {out}")
    try:
        res = build_results(rows, man)
        jpath, xpath = write_results(res, os.path.dirname(os.path.abspath(out)))
        _say(f"Written: {jpath}\nWritten: {xpath}\n")
        for line in summary_lines(res):
            _say(line)
    except Exception as exc:
        _warn(f"results.json not written: {exc}")
        raise
    return 0


def default_folders(script_file: str | None = None) -> tuple[str, str]:
    cfg = ec.load_settings(script_file or __file__)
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
