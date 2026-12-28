"""
EON: reactive power capability, report figures
==============================================
Reads one run of eon_1_reactive_power_cases.py (eon_cases.csv +
eon_manifest.json) and writes the figures for the report:

    <paths.root>\\EON Results\\<EON run>\\Report figures\\
        fig_uq_overview.png   U-Q/Pmax at maximum capacity: requirement, every
                              case and the plant capability (main report)
        fig_pq_overview.png   P-Q/Pmax at U = 1.0 pu (main report)
        fig_inverter_limits.png  inverter terminal voltage per case in its band,
                              highest current and apparent power per case
        fig_inverter_pq.png   most loaded inverter per case on the inverter
                              P-Q diagram (datasheet curve: inverter_pq_curve)
        case_<id>.png         one small plot per case (appendix, 4 per page)
        captions.txt          one caption per figure, to paste under it

The figures carry no title: the figure number and caption go in the report.
Sized for a 16 cm text width (overviews) and 8 cm (case plots).

Capability line: needs reactive_power.sweeps: true in eon_1 (with the P
reduction the footnotes allow). Capability bar in the case plots: needs
reactive_power.case_capability: true. Without them the figures show the
requirement and the results only.

Usage from PowerFactory: point a ComPython object at this script (no
settings). Command line:
    python eon_4_capability_figures.py [<run folder>] [--out <folder>]
"""

from __future__ import annotations

import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.pop("eon_common", None)
sys.modules.pop("eon_2_reactive_power_check", None)
import eon_2_reactive_power_check as e2      # noqa: E402

_say = print

INK, MUTED, GRID = "#1f2328", "#6e7781", "#dcdfe3"
REQ_FILL, REQ_LINE, CAP, LIM = "#e6e9ed", "#4d5560", "#2f6fdb", "#c2410c"
INV = "#c62828"                     # inverter capability (sum of the inverters)
# capability lines drawn (eon_config.yaml, figures; these are the defaults)
SHOW_DEFAULT = {"plant_capability": True, "inverter_capability": True, "case_capability": True}
CM = 1 / 2.54
LIMIT_TEXT = {"Umax": "inverter Umax", "Umin": "inverter Umin", "Imax": "inverter current",
              "Smax": "inverter apparent power"}
Q_CAPTION = {"max_lagging": "Q max lagging", "max_leading": "Q max leading", "zero": "Q 0",
             "small": "Q between -10 % and 10 % Pmax",
             "min_0.2_lagging": "Q at least 20 % Pmax lagging", "none": "no Q requirement (Q 0)",
             "none_lagging": "no Q requirement (Q max lagging)"}


# ==============================================================================
# HELPERS
# ==============================================================================

def _mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.size": 9, "font.family": "DejaVu Sans", "axes.linewidth": 0.8})
    return plt


def _style(ax):
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(MUTED)
    ax.tick_params(colors=INK, labelsize=8, length=3)
    ax.grid(True, color=GRID, lw=0.5)
    ax.set_axisbelow(True)


def _interp(pts, x):
    import numpy as np
    pts = sorted(pts)
    return np.interp(x, [a for a, _ in pts], [b for _, b in pts])


def _profiles(man):
    req, table = man["requirements"], man["case_table"]
    module = str(man["plant"].get("module", "ppm")).lower()
    return req["uq_profile"][table], req["pq_profile"]["oppm" if module == "oppm" else "ppm"]


def _uq_area(ax, uq):
    """Required U-Q/Pmax area (Art. 3.19 sub 1, 2: 0.90-1.10 pu; Art. 3.30 at
    300 kV or above: 0.90-1.05 pu), up to the highest voltage of the profile."""
    import numpy as np
    top = max(float(x[0]) for x in uq["supply"] + uq["absorb"])
    uu = np.linspace(0.90, top, 300)
    ax.fill_betweenx(uu, -_interp(uq["absorb"], uu), _interp(uq["supply"], uu), color=REQ_FILL, lw=0)
    ax.plot(_interp(uq["supply"], uu), uu, color=REQ_LINE, lw=1.2)
    ax.plot(-_interp(uq["absorb"], uu), uu, color=REQ_LINE, lw=1.2)
    for u in (0.90, top):                        # bottom and top of the voltage band
        ax.plot([-_interp(uq["absorb"], u), _interp(uq["supply"], u)], [u, u],
                color=REQ_LINE, lw=1.2)


def _pq_area(ax, pq):
    """Required P-Q/Pmax area (Art. 3.19 sub 5, 6)."""
    import numpy as np
    pp = np.linspace(0, 1, 200)
    ax.fill_betweenx(pp, -_interp(pq["absorb"], pp), _interp(pq["supply"], pp), color=REQ_FILL, lw=0)
    ax.plot(_interp(pq["supply"], pp), pp, color=REQ_LINE, lw=1.2)
    ax.plot(-_interp(pq["absorb"], pp), pp, color=REQ_LINE, lw=1.2)
    ax.plot([-_interp(pq["absorb"], 1.0), _interp(pq["supply"], 1.0)], [1.0, 1.0],
            color=REQ_LINE, lw=1.2)


def inverter_scale(man):
    """Installed inverter capacity / Pmax: the factor from pu of the inverter
    rating to pu of Pmax (manifest model.installed_mva, else plant.installed_mw),
    or None when unknown."""
    s = ((man.get("model") or {}).get("installed_mva")
         or (man.get("plant") or {}).get("installed_mw"))
    pmax = float(man["plant"]["pmax_mw"])
    return float(s) / pmax if s and pmax > 0 else None


def inverter_q(rp, p_inv, side):
    """|Q| [pu of the inverter rating] the inverter can give at P = p_inv on one
    side (+1 supply, -1 absorb): the datasheet curve (inverter_pq_curve,
    [[Q, P], ...]) interpolated in P, else the circle S = inverter_smax_pu."""
    import numpy as np
    p_inv = np.asarray(p_inv, dtype=float)
    curve = rp.get("inverter_pq_curve")
    if curve:
        pts = sorted((float(p), abs(float(q))) for q, p in curve
                     if (float(q) > 0 if side > 0 else float(q) < 0) or abs(float(q)) < 1e-12)
        if pts:
            return np.interp(p_inv, [p for p, _ in pts], [q for _, q in pts], right=0.0)
    smax = float(rp.get("inverter_smax_pu", 1.0))
    return np.sqrt(np.clip(smax ** 2 - p_inv ** 2, 0.0, None))


def _inverter_lines(ax, man, kind):
    """Red line on either side: the sum of the inverter capabilities scaled to
    the POC axes (pu of Pmax). U-Q: vertical, the Q at P = Pmax. P-Q: the curve.
    Returns the x values drawn (empty when the installed capacity is unknown)."""
    import numpy as np
    k = inverter_scale(man)
    if not k:
        return []
    rp = man.get("reactive_power", {})
    xs = []
    for side in (1, -1):
        if kind == "uq":
            q = float(inverter_q(rp, 1.0 / k, side)) * k
            x, y = [side * q, side * q], [0.85, 1.10]
        else:
            pp = np.linspace(0.0, 1.06, 200)               # P/Pmax on the axis
            x, y = side * inverter_q(rp, pp / k, side) * k, pp
        ax.plot(x, y, color=INV, lw=1.4, zorder=2)
        xs += [float(v) for v in np.atleast_1d(x)]
    return xs


def _p_label(man, text):
    """Axis label of active power; charging figures show |P| (P negative)."""
    return text + ("  (charging: |P|)" if (man or {}).get("mode") == "charging" else "")


def case_no(cid):
    """'C07' -> '7', 'C13A' -> '13A', 'C00' -> '00', others unchanged."""
    if cid.startswith("C") and cid[1:2].isdigit():
        return cid[1:].lstrip("0") or "00"          # C00: reference case 00
    return cid


def limiting_id(man):
    lim = str((man.get("pmax") or {}).get("limiting_case") or "")
    return lim.split()[0] if lim else None


def q_required_marker(r):
    """Required Q/Pmax of a case for the diamond, or None (range or no requirement)."""
    mode = r["q_mode"]
    if mode in ("max_lagging", "max_leading"):
        return r["q_target_pu"]
    if mode == "zero":
        return 0.0
    if mode == "min_0.2_lagging":
        return 0.2
    return None


def uses_pq(r):
    """Case plot on the P-Q/Pmax plane (low P cases) or the U-Q/Pmax plane."""
    return r["p_target"] < 0.99


def _xlim(ax, values):
    """Symmetric Q axis: +/-0.45 Pmax, wider when the capability reaches further."""
    m = max([0.40] + [abs(v) for v in values if v is not None])
    lim = min(0.8, max(0.45, round(m + 0.05, 1)))
    ax.set_xlim(-lim, lim)


def _label(ax, x, y, text):
    """Case number next to its dot, on the side towards the inside of the area."""
    if x > 0.05:
        ax.annotate(text, (x, y), xytext=(-5, 4), textcoords="offset points", fontsize=7.5,
                    color=INK, ha="right")
    else:
        ax.annotate(text, (x, y), xytext=(5, 4), textcoords="offset points", fontsize=7.5,
                    color=INK, ha="left")


# ==============================================================================
# FIGURES
# ==============================================================================

def overview(rows, man, out_dir, kind, show=None):
    """kind 'uq': U-Q/Pmax at maximum capacity; 'pq': P-Q/Pmax at U = 1.0 pu."""
    plt = _mpl()
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    uq, pq = _profiles(man)
    pmax = float(man["plant"]["pmax_mw"])
    ok = [r for r in rows if r["converged"] and r.get("q_poc_mvar") is not None]
    lim_id = limiting_id(man)

    fig, ax = plt.subplots(figsize=(16 * CM, 10.5 * CM))
    _style(ax)
    if kind == "uq":
        _uq_area(ax, uq)
        sel = [r for r in ok if r["group"] == "rfg" and r["id"] != e2.ec.REFERENCE_ID
               and r["p_target"] >= 0.99]
        y_of = lambda r: r["u_poc"]                                       # noqa: E731
        sweep, key = "sweep_uq", "u_target"
        ax.text(0, 0.873, "0.85-0.90 pu: no Q requirement", ha="center", fontsize=7.5, color=MUTED)
        ax.set_ylim(0.84, 1.115)
        ax.set_ylabel("Voltage at the POC [pu]")
    else:
        _pq_area(ax, pq)
        red = pq.get("reduced_p_line")         # Art. 3.19 sub 7: [[P, |Q|/Pmax], ...]
        if red:
            for side in (1, -1):
                ax.plot([side * q for _, q in red], [p for p, _ in red], color=REQ_LINE,
                        lw=1.0, ls=(0, (4, 2.5)), zorder=3)
        sel = [r for r in ok if r["group"] == "rfg" and r["id"] != e2.ec.REFERENCE_ID
               and abs(r["u_target"] - 1.0) < 1e-9]                     # cases 1-5
        y_of = lambda r: r["p_poc_mw"] / pmax                             # noqa: E731
        sweep, key = "sweep_pq", "p_target"
        ax.set_ylim(-0.03, 1.06)
        ax.set_ylabel(_p_label(man, "P/Pmax at the POC"))

    show = show or SHOW_DEFAULT
    has_cap, xs = False, []
    # red inverter line in the P-Q overview only (not in the U-Q overview)
    xs_inv = (_inverter_lines(ax, man, kind)
              if show["inverter_capability"] and kind == "pq" else [])
    sw = sorted([r for r in ok if r["group"] == sweep and show["plant_capability"]],
                key=lambda r: r[key])
    for d in ("lag", "lead"):
        pts = [r for r in sw if r["q_mode"].endswith(d)]
        if pts:
            ax.plot([r["q_poc_mvar"] / pmax for r in pts], [y_of(r) for r in pts], color=CAP, lw=1.8)
            xs += [r["q_poc_mvar"] / pmax for r in pts]
            has_cap = True

    any_fail = False
    for r in sel:
        x, y = r["q_poc_mvar"] / pmax, y_of(r)
        passed = e2.evaluate(r, man)["result"] == "PASS"
        any_fail |= not passed
        if passed:
            ax.plot(x, y, "o", ms=4.5, color=INK, zorder=4)
        else:
            ax.plot(x, y, "x", ms=7, mew=1.8, color=INK, zorder=4)
        _label(ax, x, y, case_no(r["id"]))
        if r["id"] == lim_id and kind == "uq":
            ax.plot(x, y, "o", ms=11, mfc="none", mec=LIM, mew=1.4, zorder=5)

    _xlim(ax, xs + xs_inv + [r["q_poc_mvar"] / pmax for r in sel])
    ax.set_xlabel("Q/Pmax at the POC  (+ supply / lagging)")
    h = [Patch(color=REQ_FILL, label="Requirement (Art. 3.19)"),
         Line2D([], [], marker="o", ms=4.5, color=INK, ls="none", label="Simulated case")]
    if kind == "pq" and pq.get("reduced_p_line"):
        h.insert(1, Line2D([], [], color=REQ_LINE, lw=1.0, ls=(0, (4, 2.5)),
                           label="Allowed P reduction (sub 7)"))
    if any_fail:
        h.append(Line2D([], [], marker="x", ms=6, mew=1.8, color=INK, ls="none",
                        label="Case not fulfilled"))
    if xs_inv:
        h.append(Line2D([], [], color=INV, lw=1.4, label="Inverter capability"))
    if has_cap:
        h.append(Line2D([], [], color=CAP, lw=1.8, label="Plant capability"))
    if kind == "uq" and lim_id and any(r["id"] == lim_id for r in sel):
        h.append(Line2D([], [], marker="o", ms=9, mfc="none", mec=LIM, mew=1.4, ls="none",
                        label="Case that limits Pmax"))
    rows2 = len(h) > 4                           # five or more entries: two rows
    fig.legend(handles=h, loc="lower center", ncol=3 if rows2 else len(h), frameon=False,
               fontsize=8, handlelength=1.6, columnspacing=1.4)
    fig.tight_layout(rect=(0, 0.11 if rows2 else 0.06, 1, 1))
    path = os.path.join(out_dir, f"fig_{kind}_overview.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path, has_cap


def case_figure(r, man, out_dir, show=None):
    """One case (appendix): requirement, required Q, result and the capability at
    that point (U-Q/Pmax plane, or P-Q/Pmax for the low P cases)."""
    plt = _mpl()
    from matplotlib.lines import Line2D
    uq, pq = _profiles(man)
    pmax = float(man["plant"]["pmax_mw"])
    conv = r["converged"] and r.get("q_poc_mvar") is not None
    passed = e2.evaluate(r, man)["result"] == "PASS"
    pqp = uses_pq(r)

    fig, ax = plt.subplots(figsize=(8 * CM, 7 * CM))
    _style(ax)
    if pqp:
        _pq_area(ax, pq)
        y_req = r["p_target"]
        y_res = r["p_poc_mw"] / pmax if conv else y_req
        ax.set_ylim(-0.03, 1.06)
        ax.set_ylabel(_p_label(man, "P/Pmax at the POC"), fontsize=8)
    else:
        _uq_area(ax, uq)
        y_req = r["u_target"]
        y_res = r["u_poc"] if conv else y_req
        ax.set_ylim(0.84, 1.115)
        ax.set_ylabel("Voltage at the POC [pu]", fontsize=8)

    h = []
    lead, lag = r.get("cap_lead_mvar"), r.get("cap_lag_mvar")
    if not (show or SHOW_DEFAULT)["case_capability"]:
        lead = lag = None
    if lead is not None and lag is not None:
        ax.plot([lead / pmax, lag / pmax], [y_res, y_res], color=CAP, lw=4, solid_capstyle="butt",
                alpha=0.9)
        h.append(Line2D([], [], color=CAP, lw=4, label="Capability"))
    qr = q_required_marker(r)
    if qr is not None:
        ax.plot(qr, y_req, marker="D", ms=7, mfc="white", mec=REQ_LINE, mew=1.2, ls="none", zorder=3)
        h.insert(0, Line2D([], [], marker="D", ms=6, mfc="white", mec=REQ_LINE, ls="none",
                           label="Required"))
    elif r["q_mode"] == "small":
        ax.plot([-0.1, 0.1], [y_req, y_req], color=REQ_LINE, lw=2.5, solid_capstyle="butt", zorder=3)
        h.insert(0, Line2D([], [], color=REQ_LINE, lw=2.5, label="Required range"))
    if conv:
        q = r["q_poc_mvar"] / pmax
        if passed:
            ax.plot(q, y_res, "o", ms=4.5, color=INK, zorder=4)
        else:
            ax.plot(q, y_res, "x", ms=7, mew=1.8, color=INK, zorder=4)
        h.insert(1 if len(h) and h[0].get_label().startswith("Required") else 0,
                 Line2D([], [], marker="o" if passed else "x", ms=4.5, mew=1.8, color=INK, ls="none",
                        label="Result" if passed else "Result (not fulfilled)"))
    _xlim(ax, [None if v is None else v / pmax for v in (lead, lag)]
          + ([r["q_poc_mvar"] / pmax] if conv else []))
    ax.set_xlabel("Q/Pmax at the POC", fontsize=8)
    ax.tick_params(labelsize=7)
    fig.legend(handles=h, loc="lower center", ncol=len(h), frameon=False, fontsize=7,
               columnspacing=1.0, handlelength=1.4)
    fig.tight_layout(rect=(0, 0.08, 1, 1))
    path = os.path.join(out_dir, f"case_{r['id']}.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def inverter_limits_figure(rows, man, out_dir):
    """Inverter terminal voltage (min to max over all inverters) per case inside
    the allowed band (left), highest current and apparent power per case
    against the limit (right). Returns the path, or None without results."""
    cases = [r for r in rows if r["group"] == "rfg" and r["converged"]
             and r.get("unit_u_max_pu") is not None]
    if not cases:
        return None
    plt = _mpl()
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    rp = man.get("reactive_power", {})
    lo, hi = rp.get("inverter_u_range_pu", [0.85, 1.10])
    ilim, slim = rp.get("inverter_imax_pu", 1.0), rp.get("inverter_smax_pu", 1.0)
    x = list(range(len(cases)))
    labels = [case_no(r["id"]) for r in cases]

    # one above the other, full text width each: room for every case label (13A, 13B)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(16 * CM, 11 * CM), sharex=True)
    for ax in (a1, a2):
        _style(ax)
        ax.set_xticks(x)
        ax.set_xlim(-0.6, len(cases) - 0.4)
    a2.set_xticklabels(labels, fontsize=7.5)
    a1.tick_params(labelbottom=False)
    a2.set_xlabel("Case", fontsize=8)
    a1.axhspan(lo, hi, color=REQ_FILL, lw=0)
    for y in (lo, hi):
        a1.axhline(y, color=REQ_LINE, lw=1.0)
    for i, r in enumerate(cases):
        umin = r.get("unit_u_min_pu", r["unit_u_max_pu"])
        a1.plot([i, i], [umin, r["unit_u_max_pu"]], color=INK, lw=1.4)
        a1.plot([i, i], [umin, r["unit_u_max_pu"]], "o", ms=3.2, color=INK)
    a1.set_ylim(min(lo, min(r.get("unit_u_min_pu") or lo for r in cases)) - 0.03,
                max(hi, max(r["unit_u_max_pu"] for r in cases)) + 0.03)
    a1.set_ylabel("Terminal voltage [pu]", fontsize=8)

    a2.axhline(ilim, color=REQ_LINE, lw=1.0)
    if abs(slim - ilim) > 1e-9:
        a2.axhline(slim, color=REQ_LINE, lw=1.0, ls="--")
    xi = [i for i, r in enumerate(cases) if r.get("unit_imax_pu") is not None]
    xs = [i for i, r in enumerate(cases) if r.get("unit_smax_pu") is not None]
    a2.plot(xi, [cases[i]["unit_imax_pu"] for i in xi], "o", ms=4, color=INK, ls="none")
    a2.plot(xs, [cases[i]["unit_smax_pu"] for i in xs], "o", ms=7, mfc="none", mec=CAP,
            mew=1.2, ls="none")
    top = max([ilim, slim] + [cases[i]["unit_imax_pu"] for i in xi]
              + [cases[i]["unit_smax_pu"] for i in xs])
    a2.set_ylim(0, top * 1.1)
    a2.set_ylabel("Current, apparent power [pu]", fontsize=8)

    h = [Patch(color=REQ_FILL, label=f"Allowed voltage {lo:.2f}-{hi:.2f} pu"),
         Line2D([], [], marker="o", ms=3.2, color=INK, lw=1.4, label="Min. to max. voltage"),
         Line2D([], [], marker="o", ms=4, color=INK, ls="none", label="Current"),
         Line2D([], [], marker="o", ms=7, mfc="none", mec=CAP, mew=1.2, ls="none",
                label="Apparent power"),
         Line2D([], [], color=REQ_LINE, lw=1.0, label="Limit")]
    fig.legend(handles=h, loc="lower center", ncol=len(h), frameon=False, fontsize=7.5,
               handlelength=1.6, columnspacing=1.2)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    path = os.path.join(out_dir, "fig_inverter_limits.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path


def inverter_pq_figure(rows, man, out_dir):
    """Operating point of the most loaded inverter per case on the inverter
    P-Q diagram (pu of its rating): the datasheet curve
    (reactive_power.inverter_pq_curve, [[Q, P], ...]) or, without it, the
    apparent power limit. Returns (path, from datasheet) or (None, False)."""
    cases = [r for r in rows if r["group"] == "rfg" and r["converged"]
             and r.get("unit_smax_p_pu") is not None and r.get("unit_smax_q_pu") is not None]
    if not cases:
        return None, False
    plt = _mpl()
    import numpy as np
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch
    rp = man.get("reactive_power", {})
    curve = rp.get("inverter_pq_curve")
    smax = rp.get("inverter_smax_pu", 1.0)

    fig, ax = plt.subplots(figsize=(14 * CM, 8.5 * CM))
    _style(ax)
    if curve:
        pts = sorted(([float(q), float(p)] for q, p in curve), key=lambda v: v[1])
        lag = [(q, p) for q, p in pts if q >= 0]
        lead = [(q, p) for q, p in pts if q <= 0]
        qq = [q for q, _ in lead[::-1]] + [q for q, _ in lag]
        pp = [p for _, p in lead[::-1]] + [p for _, p in lag]
        ax.fill(qq, pp, color=REQ_FILL, lw=0)
        ax.plot(qq, pp, color=REQ_LINE, lw=1.2)
        area = "Inverter capability (datasheet)"
    else:
        t = np.linspace(-np.pi / 2, np.pi / 2, 200)
        ax.fill(np.r_[smax * np.sin(t), 0], np.r_[smax * np.cos(t), 0], color=REQ_FILL, lw=0)
        ax.plot(smax * np.sin(t), smax * np.cos(t), color=REQ_LINE, lw=1.2)
        area = f"S = {smax:g} pu of the rating"
    # cases at (almost) the same point share one dot and one label "1, 6, 12"
    groups = []
    for r in cases:
        q, p = r["unit_smax_q_pu"], r["unit_smax_p_pu"]
        g = next((g for g in groups if abs(g[0] - q) < 0.02 and abs(g[1] - p) < 0.02), None)
        if g is None:
            groups.append([q, p, [case_no(r["id"])]])
        else:
            g[2].append(case_no(r["id"]))
    placed = []
    for q, p, ids in sorted(groups):
        ax.plot(q, p, "o", ms=4.5, color=INK, zorder=4)
        if p > 0.6:                      # near the curve: label below, inside the area,
            off = -11                    # one line lower where a neighbour's label is
            while any(abs(q - q2) < 0.12 * (len(ids) + n2) / 2 and abs(p - p2) < 0.1
                      and o2 == off for q2, p2, n2, o2 in placed):
                off -= 10
            placed.append((q, p, len(ids), off))
            ax.annotate(", ".join(ids), (q, p), xytext=(0, off), textcoords="offset points",
                        fontsize=7.5, color=INK, ha="center")
        else:
            _label(ax, q, p, ", ".join(ids))
    ax.set_xlim(-1.1, 1.1)
    ax.set_ylim(-0.03, 1.12)              # figure size keeps the circle round
    ax.set_xlabel("Q / Srated at the inverter  (+ supply / lagging)", fontsize=8)
    ax.set_ylabel(_p_label(man, "P / Srated at the inverter"), fontsize=8)
    h = [Patch(color=REQ_FILL, label=area),
         Line2D([], [], marker="o", ms=4.5, color=INK, ls="none",
                label="Most loaded inverter per case")]
    fig.legend(handles=h, loc="lower center", ncol=2, frameon=False, fontsize=8)
    fig.tight_layout(rect=(0, 0.07, 1, 1))
    path = os.path.join(out_dir, "fig_inverter_pq.png")
    fig.savefig(path, dpi=300)
    plt.close(fig)
    return path, bool(curve)


# ==============================================================================
# CAPTIONS
# ==============================================================================

def case_caption(r, man):
    """'Case 7: U 1.10 pu, P 100 %, Q 0. Fulfilled; limiting: inverter Umax,
    margin 0.0005 pu. This case limits Pmax.'"""
    e = e2.evaluate(r, man)
    pmax = float(man["plant"]["pmax_mw"])
    ch = r.get("mode") == "charging"             # rows from e2.mode_rows: P given as |P|
    head = (f"Case {case_no(r['id'])}{', charging' if ch else ''}: U {r['u_target']:.2f} pu, "
            f"P {'-' if ch and r['p_target'] else ''}{r['p_target'] * 100:.0f} %, "
            f"{Q_CAPTION.get(r['q_mode'], r['q_mode'])}.")
    if not r["converged"]:
        return head + " Not fulfilled: load flow not converged."
    if e["result"] != "PASS":
        why = [f for f in e["flags"] if not f.startswith("P reduced")]
        return head + " Not fulfilled: " + "; ".join(why) + "."
    b = e.get("binding")
    lim = LIMIT_TEXT.get(b, b)
    if r.get("p_reduced"):
        txt = (f" Fulfilled with {'|P|' if ch else 'P'} reduced to {r['p_poc_mw'] / pmax * 100:.1f} % "
               f"(footnote {r['footnote']})" + (f"; limiting: {lim}." if b else "."))
    else:
        txt = " Fulfilled" + (f"; limiting: {lim}, margin {e['margins'][b]:.4f} pu." if b else ".")
    if r["id"] == limiting_id(man):
        txt += " This case limits Pmax."
    return head + txt


def overview_captions(man, has_cap_uq, has_cap_pq, has_inv=True):
    pmax = float(man["plant"]["pmax_mw"])
    cap = " and plant capability with every inverter limit held" if has_cap_uq else ""
    uq = (f"U-Q/Pmax at maximum capacity (Pmax = {e2.ec.pmax_str(man)} MW): requirement, simulated cases{cap}. "
          "Cases with a footnote are shown at the reduced P they reached.")
    pq = ("P-Q/Pmax at U = 1.00 pu: requirement, simulated cases 1-5"
          + (" and plant capability." if has_cap_pq else ".")
          + " Dashed line: at high P and Q, P may be reduced along this line to 0.93 Pmax "
            "at Q = 0.33 Pmax (Art. 3.19 sub 7), so a case on it fulfils the requirement.")
    k = inverter_scale(man)
    if k and has_inv:
        src = ("datasheet curve" if (man.get("reactive_power") or {}).get("inverter_pq_curve")
               else "apparent power limit")
        inv = (f" Red line: capability of all inverters together ({src}, {k * pmax:.1f} MVA "
               "installed) at their terminals; the gap to the plant capability is the reactive "
               "power consumption and losses of the cables and transformers.")
        pq += inv
    return uq, pq


# ==============================================================================
# RUN
# ==============================================================================

def figure_options(cfg: dict | None = None) -> dict:
    """Which capability lines to draw: eon_config.yaml, figures (read when eon_4
    runs, so they can be switched without running eon_1 again)."""
    if cfg is None:
        try:
            cfg = e2.ec.load_yaml(e2.ec.config_path(__file__))
        except Exception:
            cfg = {}
    f = (cfg or {}).get("figures") or {}
    return {k: bool(f.get(k, v)) for k, v in SHOW_DEFAULT.items()}


def run(folder: str, out_dir: str, show: dict | None = None) -> int:
    """Figures of the discharging cases in out_dir and, when the run has
    charging cases (ESM), the same figures for charging in out_dir\\Charging."""
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _say(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = e2.load_run(folder)
    show = show or figure_options()
    rc = 0
    for mode in ("discharging", "charging"):
        rm, mm = e2.mode_rows(rows, man, mode)
        if not rm:
            continue
        if mode == "charging":
            # the capability sweeps are run discharging only
            rm = [r for r in rm if not r["group"].startswith("sweep")]
        rc |= _run_mode(rm, mm, out_dir if mode == "discharging"
                        else os.path.join(out_dir, "Charging"), show)
    return rc


def _run_mode(rows, man, out_dir, show):
    charging = man.get("mode") == "charging"
    os.makedirs(out_dir, exist_ok=True)
    f_uq, cap_uq = overview(rows, man, out_dir, "uq", show)
    f_pq, cap_pq = overview(rows, man, out_dir, "pq", show)
    c_uq, c_pq = overview_captions(man, cap_uq, cap_pq, show["inverter_capability"])
    if charging:
        c_uq = "Charging (P negative, shown as |P|). " + c_uq
        c_pq = "Charging (P negative, shown as |P|). " + c_pq
    lines = [f"{os.path.basename(f_uq)}: {c_uq}", f"{os.path.basename(f_pq)}: {c_pq}", ""]
    rp = man.get("reactive_power", {})
    band = rp.get("inverter_u_range_pu", [0.85, 1.10])
    f_lim = inverter_limits_figure(rows, man, out_dir)
    if f_lim:
        lines.insert(2, f"{os.path.basename(f_lim)}: " + ("Charging. " if charging else "")
                        + "Inverter terminal voltage, lowest to "
                        f"highest over all inverters, against the allowed range "
                        f"{band[0]:.2f}-{band[1]:.2f} pu (top), and the highest inverter current "
                        f"and apparent power in pu of the inverter rating against the limit "
                        f"(bottom), per case. Below 1.0 pu terminal voltage the current is "
                        f"higher than the apparent power (I = S / U).")
    f_ipq, sheet = inverter_pq_figure(rows, man, out_dir)
    if f_ipq:
        lines.insert(2, f"{os.path.basename(f_ipq)}: " + ("Charging. " if charging else "")
                        + "Operating point of the most loaded "
                        "inverter in each case on the inverter P-Q diagram"
                        + (" (capability from the datasheet)." if sheet else
                           " (apparent power limit; datasheet curve not given)."))
    cases = [r for r in rows if r["group"] in ("rfg", "six") and r["id"] != e2.ec.REFERENCE_ID]
    for r in cases:
        p = case_figure(r, man, out_dir, show)
        lines.append(f"{os.path.basename(p)}: {case_caption(r, man)}")
    with open(os.path.join(out_dir, "captions.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    if show["plant_capability"] and not cap_uq:
        _say("No capability line: run eon_1 with reactive_power.sweeps: true.")
    if show["case_capability"] and not any(r.get("cap_lead_mvar") is not None for r in cases):
        _say("No capability bars in the case plots: run eon_1 with "
             "reactive_power.case_capability: true.")
    _say(f"{2 + bool(f_lim) + bool(f_ipq) + len(cases)} figures and captions.txt "
         f"written to:\n  {out_dir}")
    return 0


def default_folders(script_file: str | None = None) -> tuple[str, str]:
    data, xlsx = e2.default_folders(script_file or __file__)
    return data, os.path.join(os.path.dirname(xlsx), "Report figures")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="EON reactive power capability report figures")
    ap.add_argument("folder", nargs="?", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args(argv)
    if a.folder is None:
        folder, out = default_folders()
        return run(folder, a.out or out)
    return run(a.folder, a.out or os.path.join(a.folder, "Report figures"))


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


if __name__ == "__main__" or (_powerfactory_app() is not None
                               and __name__ != "eon_4_capability_figures"):
    _app = _powerfactory_app()
    if _app is not None:
        _say = _app.PrintPlain
        e2._say, e2._warn = _app.PrintPlain, _app.PrintWarn
        _app.ClearOutputWindow()
        try:
            _folder, _out = default_folders()
            _app.PrintPlain(f"  Data   : {_folder}\n  Output : {_out}\n")
            run(_folder, _out)
        except Exception as _exc:
            _app.PrintError(f"EON capability figures aborted: {_exc}")
            raise
    else:
        sys.exit(main())
