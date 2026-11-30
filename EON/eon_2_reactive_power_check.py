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
        Diagrams     U-Q/Pmax and P-Q/Pmax with the required profiles
        info         basis, tolerances, assumptions
    <...>\\fig_uq_overview.png, fig_pq_overview.png   report figures
    <...>\\case plots\\case_<id>.png                    one per case (appendices)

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
                      "unit_smax_pu", "q_setpoint_mvar", "cap_lead_mvar", "cap_lag_mvar"):
                r[k] = _f(r.get(k))
            r["converged"] = str(r.get("converged")).lower() == "true"
            r["p_reduced"] = str(r.get("p_reduced")).lower() == "true"
            r["footnote"] = r.get("footnote") or None
            rows.append(r)
    return rows, man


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
        checks["P"] = pmin is None or p >= pmin * pmax - ptol
        flags.append(f"P reduced to {p / pmax * 100:.1f} % Pmax, allowed by footnote "
                     f"{r['footnote']}" + (f" (down to {pmin * 100:.0f} %)" if pmin else ""))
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
                                  f"({r.get('unit_loading_max_name')})",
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


# ---- figures (report style) -------------------------------------------------
INK, MUTED, GRID = "#1f2328", "#6e7781", "#d0d7de"
REQ_FILL, REQ_LINE, CAP = "#eaeef2", "#57606a", "#2f6fdb"
LIM_NAME = {"Umax": "Umax", "Umin": "Umin", "Imax": "Imax", "Smax": "Smax"}


def _style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.grid(True, color=GRID, lw=0.6)
    ax.set_axisbelow(True)


def _interp(pts, x):
    import numpy as np
    pts = sorted(pts)
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def _uq_area(ax, uq):
    """Required U-Q/Pmax area (Art. 3.19 sub 1, 2), 0.90-1.10 pu."""
    import numpy as np
    uu = np.linspace(0.90, 1.10, 300)
    ax.fill_betweenx(uu, -_interp(uq["absorb"], uu), _interp(uq["supply"], uu), color=REQ_FILL, lw=0)
    ax.plot(_interp(uq["supply"], uu), uu, color=REQ_LINE, lw=1.5)
    ax.plot(-_interp(uq["absorb"], uu), uu, color=REQ_LINE, lw=1.5)
    ax.plot([-_interp(uq["absorb"], 0.90), _interp(uq["supply"], 0.90)], [0.90, 0.90],
            color=REQ_LINE, lw=1.5)


def _pq_area(ax, pq):
    """Required P-Q/Pmax area (Art. 3.19 sub 5, 6) and the sub 7 reduction line."""
    import numpy as np
    pp = np.linspace(0, 1, 200)
    ax.fill_betweenx(pp, -_interp(pq["absorb"], pp), _interp(pq["supply"], pp), color=REQ_FILL, lw=0)
    ax.plot(_interp(pq["supply"], pp), pp, color=REQ_LINE, lw=1.5)
    ax.plot(-_interp(pq["absorb"], pp), pp, color=REQ_LINE, lw=1.5)
    ax.plot([-_interp(pq["absorb"], 1.0), _interp(pq["supply"], 1.0)], [1.0, 1.0], color=REQ_LINE, lw=1.5)
    if "reduced_p_line" in pq:
        ln = sorted(pq["reduced_p_line"])
        ax.plot([q for _, q in ln], [p for p, _ in ln], color=REQ_LINE, lw=1, ls=":")
        ax.plot([-q for _, q in ln], [p for p, _ in ln], color=REQ_LINE, lw=1, ls=":")


def _q_req_marker(r):
    """Required Q/Pmax of a case for the diamond marker, or None (range / no requirement)."""
    mode = r["q_mode"]
    if mode in ("max_lagging", "max_leading"):
        return r["q_target_pu"]
    if mode == "zero":
        return 0.0
    if mode == "min_0.2_lagging":
        return 0.2
    return None


def _point(ax, x, y, ok):
    if ok:
        ax.plot(x, y, "o", ms=5.5, color=INK, zorder=4)
    else:
        ax.plot(x, y, "x", ms=8, mew=2, color=INK, zorder=4)


def _legend_handles(extra_cap=True, fail=False):
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    h = [Patch(color=REQ_FILL, label="required area (Art. 3.19)"),
         Line2D([], [], marker="D", ms=8, mfc="white", mec=REQ_LINE, ls="none", label="required Q per case"),
         Line2D([], [], marker="o", ms=5.5, color=INK, ls="none", label="result, requirement fulfilled")]
    if fail:
        h.append(Line2D([], [], marker="x", ms=8, mew=2, color=INK, ls="none",
                        label="result, requirement NOT fulfilled"))
    if extra_cap:
        h.append(Line2D([], [], color=CAP, lw=2, label="plant capability at the P shown, inverter limits held"))
    return h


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


def diagrams(rows, man, out_dir):
    """Figure 1 U-Q/Pmax and figure 2 P-Q/Pmax overviews: required area, every
    case (required Q and result) and the capability line from the sweeps."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    req, table, pmax = man["requirements"], man["case_table"], float(man["plant"]["pmax_mw"])
    module = str(man["plant"].get("module", "ppm")).lower()
    uq = req["uq_profile"][table]
    pq = req["pq_profile"]["oppm" if module == "oppm" else "ppm"]
    ok = [r for r in rows if r["converged"] and r.get("q_poc_mvar") is not None]
    rfg = [r for r in ok if r["group"] == "rfg"]
    passed = {r["id"]: evaluate(r, man)["result"] == "PASS" for r in rfg}
    paths = []
    note = (f"Pmax {pmax:.3f} MW. Cases with a footnote are shown at the reduced P "
            "where it was used (see the case table).")

    def cap_line(ax, group, x_of, y_of, key):
        sw = sorted([r for r in ok if r["group"] == group], key=lambda r: r[key])
        drawn = False
        for d in ("lag", "lead"):
            pts = [r for r in sw if r["q_mode"].endswith(d)]
            if pts:
                ax.plot([x_of(r) for r in pts], [y_of(r) for r in pts], color=CAP, lw=2)
                drawn = True
        return drawn

    # Figure 1: U-Q/Pmax at maximum capacity
    fig, ax = plt.subplots(figsize=(8.6, 6.4))
    _style(ax)
    _uq_area(ax, uq)
    ax.text(0.0, 0.87, "0.85-0.90 pu: no Q requirement (Art. 3.15 sub 9a)",
            ha="center", fontsize=8, color=MUTED)
    has_cap = cap_line(ax, "sweep_uq", lambda r: r["q_poc_mvar"] / pmax, lambda r: r["u_poc"], "u_target")
    if has_cap:
        note += " Capability line at P = Pmax, without the P reduction the footnotes allow."
    for r in rfg:
        if r["p_target"] < 0.99:
            continue
        qr = _q_req_marker(r)
        if qr is not None:
            ax.plot(qr, r["u_target"], marker="D", ms=8, mfc="white", mec=REQ_LINE, mew=1.4,
                    ls="none", zorder=3)
        _point(ax, r["q_poc_mvar"] / pmax, r["u_poc"], passed[r["id"]])
        ax.annotate(_case_no(r["id"]), (r["q_poc_mvar"] / pmax, r["u_poc"]),
                    xytext=(6, 5), textcoords="offset points", fontsize=9, color=INK,
                    fontweight="bold")
    ax.set_xlim(-0.45, 0.45); ax.set_ylim(0.84, 1.115)
    ax.set_xlabel("Q/Pmax at the POC   (+ lagging / supply,  - leading / absorb)", color=INK)
    ax.set_ylabel("Voltage at the POC [pu]", color=INK)
    ax.set_title("U-Q/Pmax at maximum capacity: requirement, cases and capability",
                 loc="left", color=INK, fontsize=11.5)
    ax.legend(handles=_legend_handles(has_cap, not all(passed.values())), loc="upper center",
              bbox_to_anchor=(0.5, -0.11), ncol=2, frameon=False, fontsize=9)
    fig.text(0.01, 0.005, note, fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    p = os.path.join(out_dir, "fig_uq_overview.png"); fig.savefig(p, dpi=200); plt.close(fig)
    paths.append(p)

    # Figure 2: P-Q/Pmax at U = 1.0 pu
    fig, ax = plt.subplots(figsize=(8.6, 6.4))
    _style(ax)
    _pq_area(ax, pq)
    has_cap = cap_line(ax, "sweep_pq", lambda r: r["q_poc_mvar"] / pmax,
                       lambda r: r["p_poc_mw"] / pmax, "p_target")
    for r in rfg:
        if abs(r["u_target"] - 1.0) > 1e-9:
            continue
        qr = _q_req_marker(r)
        if qr is not None:
            ax.plot(qr, r["p_target"], marker="D", ms=8, mfc="white", mec=REQ_LINE, mew=1.4,
                    ls="none", zorder=3)
        if r["q_mode"] == "small":
            ax.plot([-0.1, 0.1], [r["p_target"]] * 2, color=REQ_LINE, lw=3, alpha=0.5)
        _point(ax, r["q_poc_mvar"] / pmax, r["p_poc_mw"] / pmax, passed[r["id"]])
        ax.annotate(_case_no(r["id"]), (r["q_poc_mvar"] / pmax, r["p_poc_mw"] / pmax),
                    xytext=(6, 5), textcoords="offset points", fontsize=9, color=INK,
                    fontweight="bold")
    ax.set_xlim(-0.45, 0.45); ax.set_ylim(-0.03, 1.08)
    ax.set_xlabel("Q/Pmax at the POC   (+ lagging / supply,  - leading / absorb)", color=INK)
    ax.set_ylabel("P/Pmax at the POC", color=INK)
    ax.set_title("P-Q/Pmax at U = 1.0 pu: requirement, cases and capability",
                 loc="left", color=INK, fontsize=11.5)
    ax.legend(handles=_legend_handles(has_cap, not all(passed.values())), loc="upper center",
              bbox_to_anchor=(0.5, -0.11), ncol=2, frameon=False, fontsize=9)
    fig.text(0.01, 0.005, note + " Dotted: P reduction allowed (sub 7).", fontsize=8, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    p = os.path.join(out_dir, "fig_pq_overview.png"); fig.savefig(p, dpi=200); plt.close(fig)
    paths.append(p)
    return paths


def _short(limit):
    return "plant Q limit" if str(limit).startswith("Q limit") else str(limit)


def _case_no(cid):
    return cid[1:].lstrip("0") if cid.startswith("C") and cid[1:2].isdigit() else cid


def case_plot(r, e, man, out_dir):
    """One case: U-Q/Pmax at the case voltage, P-Q/Pmax at the case P, and the
    inverter results against their limits. For the appendices."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    req, table, pmax = man["requirements"], man["case_table"], float(man["plant"]["pmax_mw"])
    module = str(man["plant"].get("module", "ppm")).lower()
    uq = req["uq_profile"][table]
    pq = req["pq_profile"]["oppm" if module == "oppm" else "ppm"]
    rp = man.get("reactive_power", {})
    conv = r["converged"] and r.get("q_poc_mvar") is not None
    q = r["q_poc_mvar"] / pmax if conv else None
    p = r["p_poc_mw"] / pmax if conv else None
    qr = _q_req_marker(r)
    lead, lag = r.get("cap_lead_mvar"), r.get("cap_lag_mvar")
    has_cap = lead is not None and lag is not None
    ok = e["result"] == "PASS"

    fig, axs = plt.subplots(1, 3, figsize=(15, 5.2), gridspec_kw={"width_ratios": [1, 1, 0.85]})
    for ax, area, y_case, y_res, ylab, ylim, title in (
            (axs[0], "uq", r["u_target"], r.get("u_poc"), "Voltage at the POC [pu]", (0.84, 1.12),
             "U-Q/Pmax at the case voltage"),
            (axs[1], "pq", r["p_target"], p, "P/Pmax at the POC", (-0.03, 1.08),
             "P-Q/Pmax at the case P")):
        _style(ax)
        (_uq_area if area == "uq" else _pq_area)(ax, uq if area == "uq" else pq)
        ax.axhline(y_case, color=MUTED, lw=0.8, ls="--")
        y_cap = y_case if area == "uq" else (p if p is not None else y_case)
        if has_cap:
            ax.plot([lead / pmax, lag / pmax], [y_cap, y_cap], color=CAP, lw=6,
                    solid_capstyle="butt", alpha=0.85)
        if r["q_mode"] == "small":
            ax.plot([-0.1, 0.1], [y_case] * 2, color=REQ_LINE, lw=3, alpha=0.5)
        if qr is not None:
            ax.plot(qr, y_case, marker="D", ms=9, mfc="white", mec=REQ_LINE, mew=1.5, ls="none", zorder=3)
        if conv:
            _point(ax, q, y_res, ok)
        ax.set_xlim(-0.45, 0.45); ax.set_ylim(*ylim)
        ax.set_xlabel("Q/Pmax at the POC  (+ lagging / supply)", color=INK, fontsize=9.5)
        ax.set_ylabel(ylab, color=INK, fontsize=9.5)
        ax.set_title(title, color=INK, fontsize=11, loc="left")

    # inverter results against their limits, as a table
    ax = axs[2]
    ax.axis("off")
    band = rp.get("inverter_u_range_pu", [0.85, 1.10])
    lims = {"Umax": (r.get("unit_u_max_pu"), f"<= {band[1]:.2f}", r.get("unit_u_max_name")),
            "Umin": (r.get("unit_u_min_pu"), f">= {band[0]:.2f}", r.get("unit_u_min_name")),
            "Imax": (r.get("unit_imax_pu"), f"<= {rp.get('inverter_imax_pu', 1.0):.2f}",
                     r.get("unit_loading_max_name")),
            "Smax": (r.get("unit_smax_pu"), f"<= {rp.get('inverter_smax_pu', 1.0):.2f}",
                     r.get("unit_smax_name"))}
    cells, bold = [], None
    for i, (k, (v, lim, who)) in enumerate(lims.items()):
        m = e.get("margins", {}).get(k)
        cells.append([k, "-" if v is None else f"{v:.4f}", lim, "-" if m is None else f"{m:.4f}",
                      str(who or "-")[:18]])
        if k == e.get("binding"):
            bold = i
    tb = ax.table(cellText=cells, colLabels=["Quantity", "Result [pu]", "Limit [pu]", "Margin [pu]",
                                             "Inverter"],
                  loc="upper center", cellLoc="center", colLoc="center",
                  bbox=[0.0, 0.42, 1.0, 0.5])
    tb.auto_set_font_size(False)
    tb.set_fontsize(9)
    for (i, j), c in tb.get_celld().items():
        c.set_edgecolor(GRID)
        if i == 0:
            c.set_facecolor(REQ_FILL)
            c.set_text_props(weight="bold", color=INK)
        elif bold is not None and i == bold + 1:
            c.set_text_props(weight="bold", color=INK)
    ax.set_title("Inverter results (worst inverter)", color=INK, fontsize=11, loc="left")
    lq = limiting_quantity(r, e, man)
    lines = [f"Requirement fulfilled: {'Yes' if ok else 'No'}", f"Limiting quantity: {lq}",
             f"P {r['p_poc_mw']:.3f} MW, Q {r['q_poc_mvar']:.3f} Mvar, U {r['u_poc']:.4f} pu at the POC"
             if conv else "Load flow not converged"]
    if has_cap:
        lines.append(f"Capability: {lead / pmax:+.3f} to {lag / pmax:+.3f} Pmax "
                     f"(lead: {_short(r.get('cap_lead_limit'))}, lag: {_short(r.get('cap_lag_limit'))})")
    ax.text(0.0, 0.33, "\n".join(lines), fontsize=9, color=INK, va="top", transform=ax.transAxes,
            linespacing=1.6)
    if not ok:
        ax.text(0.0, 0.1, "\n".join(e["flags"])[:300], fontsize=8, color=INK, va="top",
                transform=ax.transAxes, wrap=True)

    fn = f", footnote {r['footnote']}" if r["footnote"] else ""
    fig.suptitle(f"Case {_case_no(r['id'])}: U {r['u_target']:.2f} pu, P {r['p_target'] * 100:.0f} % Pmax, "
                 f"Q {Q_TEXT.get(r['q_mode'], r['q_mode'])}{fn}",
                 x=0.01, ha="left", color=INK, fontsize=12.5, fontweight="bold")
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    h = [Patch(color=REQ_FILL, label="required area (Art. 3.19)"),
         Line2D([], [], marker="D", ms=8, mfc="white", mec=REQ_LINE, ls="none", label="required Q"),
         Line2D([], [], marker="o" if ok else "x", ms=6, mew=2, color=INK, ls="none",
                label="result" + ("" if ok else ", requirement NOT fulfilled"))]
    if has_cap:
        h.append(Line2D([], [], color=CAP, lw=6, alpha=0.85,
                        label="capability at the case point, inverter limits held"))
    fig.legend(handles=h, loc="lower center", ncol=4, frameon=False, fontsize=9)
    fig.tight_layout(rect=(0, 0.07, 1, 0.94))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, f"case_{r['id']}.png")
    fig.savefig(path, dpi=200)
    plt.close(fig)
    return path


def pmax_text(man: dict) -> str:
    pm = man.get("pmax") or {}
    p = float(man["plant"]["pmax_mw"])
    if pm.get("mode") == "determined":
        lim = pm.get("limiting_case")
        tol, ff = pm.get("tol_mw"), pm.get("first_fail_mw")
        txt = (f"Pmax {p:.3f} MW DETERMINED: the highest Pmax at which every RfG case passes"
               + (f" (search step {tol:.4g} MW)" if tol else "")
               + (f"; bracket: last pass {pm.get('last_pass_mw', p):.3f} MW, first fail {ff:.3f} MW"
                  if ff is not None else "")
               + (f"; limiting case just above: {lim}" if lim else f"; {pm.get('note')}"))
        c = pm.get("contracted_mw")
        if c:
            txt += (f". Contracted Pmax {c:.3f} MW: "
                    + ("met" if p >= c - 1e-9 else f"NOT met ({p - c:+.3f} MW)"))
        if pm.get("voltage_limited"):
            txt += (f". VOLTAGE-LIMITED: below 50 % of the upper bound "
                    f"{pm.get('upper_bound_mw', 0):.3f} MW (check the taps and where the "
                    "inverter voltage is read)")
        return txt
    return f"Pmax {p:g} MW as given in eon_config.yaml"


def write_excel(rows: list[dict], man: dict, out: str, plots: bool = True) -> None:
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
            ("Q sign", "positive = lagging (supply / export), negative = leading (absorb)"),
            ("Q tolerance", f"{rp.get('q_tol_mvar', 0.01):g} Mvar, one-sided (solver accuracy): "
                            "max lagging Q >= Qreq - tol, max leading Q <= -Qreq + tol, "
                            "zero |Q| <= tol"),
            ("Case 5 basis", "|Q| <= 10 % of Pmax (the Pmax of this run)"),
            ("Case 11 basis", "Q >= 20 % of Pmax - tol"),
            ("P tolerance", f"{rp.get('p_tol_frac_pmax', 0.001) * 100:g} % Pmax (project value)"),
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

    if plots:
        out_dir = os.path.dirname(os.path.abspath(out))
        try:
            pngs = diagrams(rows, man, out_dir)
            _images(wb.create_sheet("Diagrams", 1), pngs, 688, 512, 28)
        except Exception as exc:
            _warn(f"Diagrams not written: {exc}")
        try:
            case_dir = os.path.join(out_dir, "case plots")
            pngs = [case_plot(r, e, man, case_dir) for r, e in zip(allr, alle)]
            _images(wb.create_sheet("Case plots", 2), pngs, 1050, 364, 20)
            _say(f"Case plots: {case_dir}")
        except Exception as exc:
            _warn(f"Case plots not written: {exc}")
    wb.save(out)


def _images(ws, pngs, w, h, step):
    """PNGs one below the other on a sheet (names listed if Pillow is missing)."""
    try:
        from openpyxl.drawing.image import Image
        for k, p in enumerate(pngs):
            img = Image(p)
            img.width, img.height = w, h
            ws.add_image(img, f"A{1 + k * step}")
    except Exception as exc:
        ws.cell(1, 1, f"Figures saved next to the workbook ({exc}): "
                      + ", ".join(os.path.basename(p) for p in pngs))


def run(folder: str, out: str | None = None, plots: bool = True) -> int:
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _warn(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = load_run(folder)
    out = out or os.path.join(folder, "eon_reactive_power.xlsx")
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    write_excel(rows, man, out, plots)
    for r in [r for r in rows if r["group"] in ("rfg", "six")]:
        e = evaluate(r, man)
        _say(f"   {r['id']:4s} {e['result']:5s} " + " | ".join(e["flags"]))
    _say(pmax_text(man))
    _say(f"\nWritten: {out}")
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
    ap.add_argument("--no-plots", action="store_true")
    a = ap.parse_args(argv)
    if a.folder is None:
        folder, out = default_folders()
        return run(folder, a.out or out, not a.no_plots)
    return run(a.folder, a.out, not a.no_plots)


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


if __name__ == "__main__" or _powerfactory_app() is not None:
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
