"""
EON: reactive power capability, report tables and draft text
============================================================
Reads one run of eon_1_reactive_power_cases.py (eon_cases.csv +
eon_manifest.json) and writes the tables of the report as CSV, laid out as
in the accepted Calypso ESM report, to paste into Word:

    <paths.root>\\EON Results\\<EON run>\\Report tables\\
        table_1_cases.csv                    Cases 00-13 (page 82) and Points 1-6
                                             (page 72): U [pu (kV)], P [% (MW)],
                                             Q [% (Mvar)], remark
        table_2_results_poc_<mode>.csv       target and simulated U [kV], P [MW],
                                             Q [Mvar] at the CP; the target P is a
                                             range where a footnote allows a
                                             reduction (e.g. 380.4-409.0 ¹⁾)
        table_3_results_converters_<mode>.csv  converter terminals: max / min
                                             voltage [pu], max current [A], P, Q, S
                                             of the most loaded converter
        table_4_taps.csv                     tap position of every transformer per case
        table_5_plant_data.csv               plant data for the model description
        table_6_loading_transformers_<mode>.csv  highest loading per transformer
                                             type per case (needs eon_3)
        table_7_loading_cables_<mode>.csv    highest loading per cable type per case
        notes.txt                            footnotes, limits, assumptions under the tables
        draft_text.txt                       draft executive summary, chapter 4 text and
                                             conclusion (edit before use)
<mode> is discharging, and charging for an ESM run with charging cases.

Usage from PowerFactory: point a ComPython object at this script (no
settings). Command line:
    python eon_5_report_tables.py [<run folder>] [--out <folder>]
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
sys.modules.pop("eon_2_reactive_power_check", None)
import eon_2_reactive_power_check as e2      # noqa: E402

ec = e2.ec
_say = print

SUP = {"1": "¹⁾", "2": "²⁾", "3": "³⁾", "4": "⁴⁾"}
REMARK = {"max_lagging": "Maximum lagging (Q supplied)",
          "max_leading": "Maximum leading (Q absorbed)",
          "zero": "0 %", "small": "Between -10 % and 10 % of Pmax",
          "min_0.2_lagging": "Between 20 % and maximum lagging",
          "none": "No requirement", "none_lagging": "No requirement"}
MODULE_TEXT = {"ppm": ("PPM", "power park module"), "oppm": ("OPPM", "offshore power park module"),
               "esm": ("ESM", "electricity storage module")}
LOADING_NOTES = [
    "Transformer loading: PowerFactory loading (c:loading), the current in % of the rated "
    "current of the winding, the highest of the windings.",
    "Cable loading in % of the rated current of the cable type in the model (datasheet "
    "rating); the actual rating may differ with the laying conditions and the cable layout."]


# ==============================================================================
# HELPERS
# ==============================================================================

def case_no(cid):
    """'C07' -> '7', 'C07-CH' -> '7', 'C13A' -> '13A', 'C00' -> '0', 'P1' -> 'P1'."""
    cid = str(cid).split(ec.CHARGING_SUFFIX)[0]
    if cid.startswith("C") and cid[1:2].isdigit():
        return cid[1:].lstrip("0") or "0"
    return cid


def label(cid):
    """Case label in the tables, as the Calypso report: 'C07' -> '07', 'C13A' ->
    '13A', 'C00' -> '00', 'P1' -> '1' (in the Points rows)."""
    cid = str(cid).split(ec.CHARGING_SUFFIX)[0]
    if cid.startswith("C") and cid[1:2].isdigit():
        return cid[1:]
    return cid[1:] if cid.startswith("P") else cid


def natural(name):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(name))]


def sup(fn):
    return SUP.get(str(fn), f"{fn})") if fn else ""


def _n(x, d):
    return "" if x is None else f"{x:.{d}f}"


def module_words(man):
    """('ESM', 'electricity storage module', 'D')."""
    pl = man.get("plant") or {}
    short, long_ = MODULE_TEXT.get(str(pl.get("module", "ppm")).lower(), MODULE_TEXT["ppm"])
    return short, long_, str(pl.get("module_type", "D"))


def modes_of(rows):
    return [m for m in ("discharging", "charging")
            if any(ec.mode_of(r) == m and r["group"] in ("rfg", "six") for r in rows)]


def q_text_pu(r, pmax=None):
    """Reactive power requirement in % of Pmax (and Mvar with pmax), as Table 4-1."""
    q, m = r["q_target_pu"] or 0.0, r["q_mode"]
    mv = (lambda x: f" ({x * pmax:+.2f} Mvar)") if pmax else (lambda x: "")   # noqa: E731
    if m == "max_lagging":
        return f"+{q * 100:.0f} % of Pmax" + mv(q)
    if m == "max_leading":
        return f"-{abs(q) * 100:.0f} % of Pmax" + mv(q)
    if m == "zero":
        return "0 % of Pmax" + (" (0 Mvar)" if pmax else "")
    if m == "small":
        return "-10 % to +10 % of Pmax" + (f" ({-0.1 * pmax:.1f} to {0.1 * pmax:.1f} Mvar)"
                                           if pmax else "")
    if m == "min_0.2_lagging":
        return (f"+20 % to +{q * 100:.0f} % of Pmax"
                + (f" ({0.2 * pmax:+.1f} to {q * pmax:+.2f} Mvar)" if pmax else ""))
    if m == "none_lagging":
        return "No requirement (maximum lagging simulated)"
    return "No requirement"


def q_text_mvar(r, pmax):
    q, m = (r["q_target_pu"] or 0.0) * pmax, r["q_mode"]
    if m in ("max_lagging", "max_leading"):
        return f"{q:.1f}"
    if m in ("zero", "none"):
        return "0.0"
    if m == "small":
        return f"{-0.1 * pmax:.1f} to {0.1 * pmax:.1f}"
    if m == "min_0.2_lagging":
        return f"{0.2 * pmax:.1f}"
    return f"{q:.1f}"


def _range(a, b, sgn):
    """'380.4-409.0' (discharging) or '-380.4 to -409.0' (charging)."""
    return f"{a:.1f}-{b:.1f}" if sgn > 0 else f"{-a:.1f} to {-b:.1f}"


def target_p(r, pmax, req):
    """Target P [MW] of a case: a range down to the footnote floor where a
    reduction is permitted, as the Calypso results tables ('380.4-409.0 ¹⁾');
    footnote without a floor (as much as technically necessary): the P
    reached when it was reduced."""
    pt = abs(r["p_target"]) * pmax
    sgn = -1 if r["p_target"] < 0 else 1
    fn = r.get("footnote")
    if not fn:
        return f"{sgn * pt:.1f}" if pt else "0.0"
    floor = r.get("p_min_allowed")
    if floor:
        return _range(floor * pmax, pt, sgn) + sup(fn)
    if r.get("p_reduced") and r.get("p_poc_mw") is not None:
        return _range(abs(r["p_poc_mw"]), pt, sgn) + sup(fn)
    return f"{sgn * pt:.1f}" + sup(fn)


def point_range(r, req, pmax):
    """P range of a point (page 72): '40.9 to 81.8' or '>245.4'."""
    rng = (req.get("six_point_ranges") or {})
    key = ("low", "medium", "high")[(int(str(label(r["id"]))) - 1) // 2]
    lo, hi = rng.get(key, [None, None])
    sgn = -1 if r["p_target"] < 0 else 1
    if lo is None:
        return ""
    if hi is not None and hi < 0.999:
        return f"{sgn * lo * pmax:.1f} to {sgn * hi * pmax:.1f}"
    return (">" if sgn > 0 else "<") + f"{sgn * lo * pmax:.1f}"


def inverter_base(man):
    """(U [kV], I [A], S [MVA]) of one inverter when every inverter in the model
    has the same rating and voltage, else None (the tables then give pu only)."""
    inv = ((man.get("model") or {}).get("inverters")) or []
    keys = {(x.get("s_mva"), x.get("u_kv")) for x in inv}
    if len(keys) != 1:
        return None
    x = inv[0]
    if not x.get("s_mva") or not x.get("u_kv"):
        return None
    return x["u_kv"], x.get("i_a") or x["s_mva"] / (math.sqrt(3) * x["u_kv"]) * 1000.0, x["s_mva"]


def write_csv(path, head, body):
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(head)
        w.writerows(body)


# ==============================================================================
# TABLES
# ==============================================================================

def table_cases(rows, man):
    """Table 4-1: Cases 00-13 (NBNL PGMCVD 2.0 page 82) and Points 1-6 (page 72)
    in pu / % and in kV / MW / Mvar, one table (the discharging definitions;
    in charging P is negative)."""
    pmax = float(man["plant"]["pmax_mw"])
    kv = float(man["plant"].get("poc_voltage_kv") or 0.0)
    req = man.get("requirements") or {}
    disc = [r for r in rows if ec.mode_of(r) == "discharging"]
    head = ["Case", "Voltage", "Active power", "Reactive power", "Remark"]
    body = [["Requirement for reactive power capability compliance (NBNL PGMCVD 2.0 page 82)",
             "", "", "", ""]]
    for r in [r for r in disc if r["group"] == "rfg"]:
        u = f"{r['u_target']:.2f} pu" + (f" ({r['u_target'] * kv:.1f} kV)" if kv else "")
        p = (f"{r['p_target'] * 100:.0f} % of Pmax{sup(r['footnote'])} "
             f"({r['p_target'] * pmax:.1f} MW)")
        rem = "Reference case" if ec.is_reference(r) else REMARK.get(r["q_mode"], "-")
        body.append([label(r["id"]), u, p, q_text_pu(r, pmax), rem])
    pts = [r for r in disc if r["group"] == "six"]
    cov = man.get("points_covered") or {}
    if pts or cov:
        body.append(["Requirement for reactive power capability compliance (NBNL PGMCVD 2.0 "
                     "page 72)", "", "", "", ""])
        body.append(["Point", "Voltage", "Active power", "Reactive power", "Remark"])
        ids = sorted({r["id"] for r in pts} | set(cov), key=natural)
        by = {r["id"]: r for r in pts}
        rng = req.get("six_point_ranges") or {}
        for pid in ids:
            k = (int(pid[1:]) - 1) // 2
            lo, hi = rng.get(("low", "medium", "high")[k], [0, 1])
            lag = int(pid[1:]) % 2 == 0
            ptxt = (f"{lo * 100:.0f}-{hi * 100:.0f} % of Pmax ({lo * pmax:.1f} to {hi * pmax:.1f} MW)"
                    if hi < 0.999 else f"More than {lo * 100:.0f} % of Pmax (>{lo * pmax:.1f} MW)")
            r = by.get(pid) or {"q_target_pu": 0.33 if lag else -0.33,
                                "q_mode": "max_lagging" if lag else "max_leading"}
            rem = REMARK[r["q_mode"]] + (f" (covered by case {label(cov[pid])})"
                                         if pid in cov else "")
            body.append([pid[1:], "-", ptxt, q_text_pu(r, pmax), rem])
    return head, body


def table_results_poc(rows, man, mode="discharging"):
    """Table 4-2 / 4-3: target and simulated U [kV], P [MW], Q [Mvar] at the CP
    per mode; Points below the cases."""
    pmax = float(man["plant"]["pmax_mw"])
    kv = float(man["plant"].get("poc_voltage_kv") or 0.0)
    req = man.get("requirements") or {}
    sel = [r for r in rows if ec.mode_of(r) == mode and r["group"] in ("rfg", "six")]
    head = ["Case", "Target voltage [kV]", "Target active power [MW]",
            "Target reactive power [Mvar]", "Simulated voltage [kV]",
            "Simulated active power [MW]", "Simulated reactive power [Mvar]",
            "Requirement fulfilled"]
    body = []
    pts_started = False
    for r in sel:
        if r["group"] == "six" and not pts_started:
            body.append(["Points"] + [""] * 7)
            pts_started = True
        e = e2.evaluate(r, man)
        conv = r["converged"] and r.get("p_poc_mw") is not None
        p = (_n(r["p_poc_mw"], 1) + (sup(r["footnote"]) if r.get("p_reduced") else "")
             if conv else "not converged")
        tgt_p = point_range(r, req, pmax) if r["group"] == "six" else target_p(r, pmax, req)
        body.append([label(r["id"]), _n(r["u_target"] * kv, 1) if kv else _n(r["u_target"], 2),
                     tgt_p, q_text_mvar(r, pmax),
                     (_n(r["u_poc"] * kv, 1) if kv else _n(r.get("u_poc"), 4)) if conv else "",
                     p, _n(r.get("q_poc_mvar"), 1) if conv else "",
                     "Yes" if e["result"] == "PASS" else "No"])
    cov = man.get("points_covered") or {}
    if cov:
        if not pts_started:
            body.append(["Points"] + [""] * 7)
        for pid in sorted(cov, key=natural):
            body.append([pid[1:], f"Covered by case {case_no(cov[pid])}"] + [""] * 6)
    return head, body


def table_results_inverters(rows, man, mode="discharging"):
    """Table 4-4 / 4-5: converter terminals per case: max / min voltage [pu],
    max current [A], P, Q, S of the most loaded converter [MW, Mvar, MVA]
    (pu only when the converters differ in rating)."""
    base = inverter_base(man)
    sel = [r for r in rows if ec.mode_of(r) == mode and r["group"] == "rfg"]
    if base:
        head = ["Case", "Max. voltage [pu]", "Min. voltage [pu]", "Max. current [A]",
                "Active power [MW]", "Reactive power [Mvar]", "Apparent power [MVA]",
                "Max. current [pu]"]
    else:
        head = ["Case", "Max. voltage [pu]", "Min. voltage [pu]", "Max. current [pu]",
                "Active power [pu]", "Reactive power [pu]", "Apparent power [pu]"]
    body = []
    for r in sel:
        conv = r["converged"] and r.get("unit_u_max_pu") is not None
        if not conv:
            body.append([label(r["id"]), "not converged"] + [""] * (len(head) - 2))
            continue
        umax, umin, imax = r.get("unit_u_max_pu"), r.get("unit_u_min_pu"), r.get("unit_imax_pu")
        pp, qq, ss = r.get("unit_smax_p_pu"), r.get("unit_smax_q_pu"), r.get("unit_smax_pu")
        row = [label(r["id"]), _n(umax, 2), _n(umin, 2)]
        if base:
            _, i_a, s_mva = base
            mw = lambda x: None if x is None else x * s_mva        # noqa: E731
            row += [_n(None if imax is None else imax * i_a, 0), _n(mw(pp), 2), _n(mw(qq), 2),
                    _n(mw(ss), 2), _n(imax, 3)]
        else:
            row += [_n(imax, 3), _n(pp, 3), _n(qq, 3), _n(ss, 3)]
        body.append(row)
    return head, body


def loading_by_type(path, group, mode="discharging"):
    """Highest loading per element type per case from eon_element_loading.csv
    (eon_3), for one group ('Transformers' or 'Lines and cables') and mode:
    (head, body) as Calypso Tables 4-6 to 4-9, or (None, None)."""
    if not path or not os.path.isfile(path):
        return None, None
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    if not rows:
        return None, None
    head = rows[0]
    ch = " ch"
    cols = [i for i, h in enumerate(head[3:-1], 3)
            if re.fullmatch(r"\d+[A-Z]?( ch)?", h) and h.endswith(ch) == (mode == "charging")]
    types = []
    for r in rows[1:]:
        if r[0] == group and r[2] not in types:
            types.append(r[2])
    if not cols or not types:
        return None, None
    body = []
    for i in cols:
        vals = []
        for t in types:
            v = [float(r[i]) for r in rows[1:] if r[0] == group and r[2] == t and r[i] not in ("", None)]
            vals.append(f"{max(v):.1f}" if v else "")
        body.append([head[i].replace(ch, "")] + vals)
    return ["Case"] + types, body


def column_name(r):
    """Column of a case in the per-case tables: '07', 'P1', with ' ch' in charging."""
    cid = str(r["id"]).split(ec.CHARGING_SUFFIX)[0]
    return (label(cid) if cid.startswith("C") else cid) + (" ch" if ec.mode_of(r) == "charging" else "")


def table_taps(rows):
    taps = []
    for r in rows:
        try:
            taps.append(json.loads(r.get("taps") or "{}"))
        except ValueError:
            taps.append({})
    names = sorted({n for t in taps for n in t}, key=natural)
    if not names:
        return None, None
    head = ["Transformer"] + [column_name(r) for r in rows]
    body = [[n] + ["" if t.get(n) is None else f"{t[n]:g}" if isinstance(t[n], (int, float))
                   else str(t[n]) for t in taps] for n in names]
    return head, body


def table_plant(man):
    m = man.get("model") or {}
    pm = float(man["plant"]["pmax_mw"])
    rp = man.get("reactive_power", {})
    rows = [["Connection point voltage", f"{man['plant'].get('poc_voltage_kv')} kV"],
            ["Module", f"Type {man['plant'].get('module_type', '-')} {module_words(man)[0]}"],
            ["Pmax at the connection point",
             f"{pm:.2f} MW ({'determined' if (man.get('pmax') or {}).get('mode') == 'determined' else 'given'})"]]
    if m.get("installed_mva"):
        rows.append(["Installed inverter capacity", f"{m['installed_mva']:.2f} MVA"])
    for x in m.get("inverters") or []:
        d = [f"{x['count']} x {x['type']}"]
        if x.get("s_mva"):
            d.append(f"{x['s_mva'] * 1000:.0f} kVA")
        if x.get("u_kv"):
            d.append(f"{x['u_kv'] * 1000:.0f} V")
        if x.get("i_a"):
            d.append(f"{x['i_a']:.1f} A rated")
        rows.append(["Inverters", ", ".join(d)])
    if m.get("n_unit_objects"):
        rows.append(["Generating unit objects in the model",
                     f"{m['n_unit_objects']} (inverters grouped in parallel per unit)"])
    groups = {}
    for t in m.get("transformers") or []:
        k = (t["class"], t["type"], t.get("s_mva"), tuple(t.get("u_kv") or []))
        groups[k] = groups.get(k, 0) + 1
    for (cls, typ, s, uu), n in sorted(groups.items(), key=lambda x: (x[0][0], -x[1])):
        d = f"{n} x {typ}"
        if s:
            d += f", {s:g} MVA"
        if uu:
            d += ", " + "/".join(f"{u:g}" for u in uu) + " kV"
        rows.append(["Transformers, " + ("two-winding" if cls == "ElmTr2" else "three-winding"), d])
    for k, v in (m.get("lines") or {}).items():
        if v["count"]:
            d = f"{v['count']} sections, {v['length_km']:.2f} km in total"
            if k == "LV":
                d += f" (average {v['length_km'] / v['count'] * 1000:.0f} m)"
            rows.append([f"Cables / lines, {k}", d])
    rows.append(["Inverter limits checked",
                 f"terminal voltage {rp.get('inverter_u_range_pu', [0.85, 1.10])} pu, current "
                 f"{rp.get('inverter_imax_pu', 1.0)} pu, apparent power {rp.get('inverter_smax_pu', 1.0)} pu"])
    tp = (man.get("elements") or {}).get("tap_positions") or {}
    if tp:
        rows.append(["Tap positions set", ", ".join(f"{k}: {v}" for k, v in tp.items())])
    meta = man["requirements"].get("meta", {})
    rows.append(["Grid code", meta.get("code", "")])
    rows.append(["Requirements", f"{meta.get('document', '')}, case table {man['case_table']}"])
    rows.append(["Operating modes", "discharging and charging" if man.get("charging")
                 else "discharging"])
    return ["Item", "Value"], rows


def notes_text(man):
    lines = []
    for k, v in (man["requirements"].get("p_reduction") or {}).items():
        lines.append(f"{sup(k)} {v.get('basis')}")
    lines.append("Active power in a case with a footnote is reduced only as far as needed to "
                 "meet the reactive power requirement; the target is shown as the permitted range.")
    rp = man.get("reactive_power", {})
    band = rp.get("inverter_u_range_pu", [0.85, 1.10])
    base = inverter_base(man)
    lim = f"Converter limits: terminal voltage {band[0]:.2f}-{band[1]:.2f} pu"
    if base:
        u_kv, i_a, _ = base
        lim += (f" ({band[0] * u_kv * 1000:.0f}-{band[1] * u_kv * 1000:.0f} V of "
                f"{u_kv * 1000:.0f} V)")
    lim += f", current {rp.get('inverter_imax_pu', 1.0):.2f} pu"
    if base:
        lim += f" ({rp.get('inverter_imax_pu', 1.0) * base[1]:.0f} A)"
    lines.append(lim + ".")
    lines.append("Converter P, Q and S: the most loaded converter (highest apparent power) "
                 "of each case; voltage and current: the highest / lowest of all converters.")
    lines.append("Positive reactive power: supplied (lagging); negative: absorbed (leading).")
    if man.get("charging"):
        lines.append("The requirement is specified for discharging only. The simulations are "
                     "performed for discharging (positive, supply of active power) and charging "
                     "(negative, absorption of active power) to show adequate operation in both "
                     "power flow directions; the same footnotes apply in charging.")
    lines += LOADING_NOTES
    return "\n".join(lines) + "\n"


# ==============================================================================
# DRAFT TEXT
# ==============================================================================

def read_loading(path, above=100.0):
    """[(element, max loading %, case)] above the threshold from eon_element_loading.csv."""
    if not path or not os.path.isfile(path):
        return None
    out = []
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    head = rows[0]
    for r in rows[1:]:
        vals = [(float(v), head[i]) for i, v in enumerate(r[3:-1], 3) if v not in ("", None)]
        if vals:
            mx = max(vals)
            if mx[0] > above:
                out.append((r[1], mx[0], mx[1]))
    return sorted(out, key=lambda x: -x[1])


def _mode_summary(rows, man, mode):
    """(cases, failing cases, reduced cases) of one mode, reference case left out."""
    ev = {r["id"]: e2.evaluate(r, man) for r in rows}
    sel = [r for r in rows if r["group"] in ("rfg", "six") and not ec.is_reference(r)
           and ec.mode_of(r) == mode]
    fails = [r for r in sel if ev[r["id"]]["result"] != "PASS"]
    red = [r for r in sel if r.get("p_reduced") and r.get("p_poc_mw") is not None]
    return sel, fails, red, ev


def draft_text(rows, man, loading=None):
    """Executive summary (two paragraphs), chapter 4 notes and the conclusion,
    in the form of the accepted Calypso report."""
    pmax = float(man["plant"]["pmax_mw"])
    rp = man.get("reactive_power", {})
    req = man.get("requirements") or {}
    meta = req.get("meta", {})
    short, long_, typ = module_words(man)
    name = (man.get("project") or {}).get("name")
    plant = f"{name + ' ' if name else ''}{short}"
    modes = modes_of(rows)
    kv = man["plant"].get("poc_voltage_kv")
    out = ["DRAFT TEXT generated from the simulation results: check and edit before use.", "",
           "EXECUTIVE SUMMARY", ""]

    s = (f"The reactive power capability of the {plant} (Type {typ} {long_}) was assessed at the "
         f"connection point ({kv} kV) against the requirements of the {meta.get('code', 'grid code')} "
         f"({ec.article(req, 'requirement')}) and the compliance verification documents "
         f"({meta.get('document', '')}). The load flow simulations were performed in DIgSILENT "
         "PowerFactory with a detailed model of the internal network"
         + (", in discharging and in charging mode." if "charging" in modes else "."))
    out += [s, ""]
    sel, fails, _, ev = _mode_summary(rows, man, "discharging")
    pm = man.get("pmax") or {}
    calc = "calculated " if pm.get("mode") == "determined" else ""
    if not fails:
        s = (f"The outcome of the simulations indicates that the {plant} is compliant with the "
             f"requirements for reactive power capability for a {calc}Pmax of {pmax:.0f} MW at "
             "the connection point.")
    else:
        s = (f"{len(fails)} of {len(sel)} cases do not fulfil the requirement at a {calc}Pmax of "
             f"{pmax:.1f} MW: " + "; ".join(f"case {case_no(r['id'])} ("
                                           + ", ".join(ev[r["id"]]["flags"]) + ")" for r in fails)
             + ".")
    out += [s, ""]

    out += ["CHAPTER 4 NOTES (results)", ""]
    if pm.get("mode") == "determined":
        s = ("Pmax is the highest value at which every case passes in discharging"
             + (f" (search step {pm['tol_mw']:.3g} MW)" if pm.get("tol_mw") else "") + ".")
        if pm.get("limiting_case"):
            lim = str(pm["limiting_case"])
            s += f" Just above it case {case_no(lim.split()[0])} fails ({lim.split(': ', 1)[-1]})."
        if pm.get("contracted_mw"):
            c = pm["contracted_mw"]
            s += (f" The contracted Pmax of {c:.2f} MW is "
                  + ("met." if pmax >= c - 1e-9 else f"NOT met ({pmax - c:+.2f} MW)."))
        out += [s, ""]
    basis = req.get("p_reduction") or {}
    for mode in modes:
        sel, fails, red, ev = _mode_summary(rows, man, mode)
        tag = f" ({mode})" if len(modes) > 1 else ""
        if mode != "discharging":
            out += ["Charging: "
                    + (f"all {len(sel)} cases and points fulfil the requirement." if not fails else
                       f"{len(fails)} of {len(sel)} do not: "
                       + "; ".join(f"case {case_no(r['id'])} (" + ", ".join(ev[r["id"]]["flags"])
                                   + ")" for r in fails) + "."), ""]
        if red:
            fns = sorted({str(r["footnote"]) for r in red})
            s = (f"Active power had to be reduced where the footnotes allow it{tag}: "
                 + ", ".join(f"case {case_no(r['id'])} to {abs(r['p_poc_mw']) / pmax * 100:.1f} % "
                             "of Pmax" for r in red)
                 + " (" + "; ".join(f"footnote {k}: {basis.get(k, {}).get('basis', '')}" for k in fns)
                 + ").")
        else:
            s = f"No reduction of active power was needed in any case{tag}."
        out += [s, ""]

        conv = [r for r in sel if r["group"] == "rfg" and r["converged"]
                and r.get("unit_u_max_pu") is not None]
        if conv:
            band = rp.get("inverter_u_range_pu", [0.85, 1.10])
            base = inverter_base(man)
            hi = max(conv, key=lambda r: r["unit_u_max_pu"])
            lo = min(conv, key=lambda r: r["unit_u_min_pu"] if r.get("unit_u_min_pu") is not None else 9)

            def v(pu, r):
                return (f"{pu:.3f} pu (" + (f"{pu * base[0] * 1000:.0f} V, " if base else "")
                        + f"case {case_no(r['id'])})")
            s = (f"The converter terminal voltage{tag} stays between {v(lo['unit_u_min_pu'], lo)} "
                 f"and {v(hi['unit_u_max_pu'], hi)}, within the {band[0]:.2f}-{band[1]:.2f} pu range.")
            ci = [r for r in conv if r.get("unit_imax_pu") is not None]
            if ci:
                im = max(ci, key=lambda r: r["unit_imax_pu"])
                s += (f" The highest converter current is {im['unit_imax_pu']:.3f} pu"
                      + (f" ({im['unit_imax_pu'] * base[1]:.0f} A)" if base else "")
                      + f" in case {case_no(im['id'])}.")
            cs = [r for r in conv if r.get("unit_smax_pu") is not None]
            if cs:
                sm = max(cs, key=lambda r: r["unit_smax_pu"])
                s += (f" The highest converter apparent power is {sm['unit_smax_pu']:.3f} pu"
                      + (f" ({sm['unit_smax_pu'] * base[2]:.2f} MVA)" if base else "")
                      + f" in case {case_no(sm['id'])}.")
            tight = [(ev[r["id"]]["margins"][ev[r["id"]]["binding"]], r) for r in conv
                     if ev[r["id"]].get("binding") and not r.get("p_reduced")]
            if tight:
                mg, r = min(tight, key=lambda x: x[0])
                s += (f" The smallest margin to a converter limit is {mg:.4f} pu "
                      f"({ev[r['id']]['binding']}, case {case_no(r['id'])}).")
            out += [s, ""]

    taps = []
    for r in [r for r in rows if r["group"] == "rfg"]:
        try:
            taps.append(json.loads(r.get("taps") or "{}"))
        except ValueError:
            pass
    if taps:
        names = sorted({n for t in taps for n in t}, key=natural)
        moving = [n for n in names if len({t.get(n) for t in taps if t.get(n) is not None}) > 1]
        fixed = {}
        for n in names:
            if n not in moving:
                fixed.setdefault(next((t[n] for t in taps if t.get(n) is not None), None), []).append(n)
        parts = []
        if moving:
            parts.append("the tap changer of " + ", ".join(
                f"{n} (positions {min(t[n] for t in taps if t.get(n) is not None):g}-"
                f"{max(t[n] for t in taps if t.get(n) is not None):g})" for n in moving)
                + " regulated between the cases")
        for pos, ns in fixed.items():
            if pos is not None:
                parts.append(f"{len(ns)} transformer(s) at tap position {pos:g}")
        if parts:
            out += ["Transformer taps: " + "; ".join(parts) + ".", ""]

    if loading is not None:
        if loading:
            s = ("Elements above 100 % of their rating in the model in at least one case: "
                 + ", ".join(f"{n} ({ld:.1f} % in case {c})" for n, ld, c in loading) + ".")
        else:
            s = "No transformer, cable or generating unit exceeds 100 % loading in any case."
        out += [s, ""]

    out += ["CONCLUSION", ""]
    sel, fails, _, _ = _mode_summary(rows, man, "discharging")
    if not fails:
        out.append(f"The outcome of the reactive power capability simulations based on the "
                   f"available information at this stage indicates that the {plant} with a Pmax "
                   f"of {pmax:.0f} MW at the connection point has the capability to meet the "
                   "reactive power capability requirements prescribed in the Dutch grid code for "
                   f"Type {typ} {short}.")
    else:
        out.append(f"At a Pmax of {pmax:.1f} MW the {plant} does not meet every reactive power "
                   "capability requirement (see above).")
    return "\n".join(out) + "\n"


# ==============================================================================
# RUN
# ==============================================================================

def run(folder: str, out_dir: str, loading_csv: str | None = None) -> int:
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _say(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = e2.load_run(folder)
    os.makedirs(out_dir, exist_ok=True)
    cases = [r for r in rows if r["group"] in ("rfg", "six")]
    written = []

    def put(name, head, body):
        if head:
            write_csv(os.path.join(out_dir, name), head, body)
            written.append(name)

    put("table_1_cases.csv", *table_cases(rows, man))
    for mode in modes_of(rows):
        put(f"table_2_results_poc_{mode}.csv", *table_results_poc(cases, man, mode))
        put(f"table_3_results_converters_{mode}.csv", *table_results_inverters(cases, man, mode))
        put(f"table_6_loading_transformers_{mode}.csv",
            *loading_by_type(loading_csv, "Transformers", mode))
        put(f"table_7_loading_cables_{mode}.csv",
            *loading_by_type(loading_csv, "Lines and cables", mode))
    put("table_4_taps.csv", *table_taps(cases))
    put("table_5_plant_data.csv", *table_plant(man))
    with open(os.path.join(out_dir, "notes.txt"), "w", encoding="utf-8") as f:
        f.write(notes_text(man))
    loading = read_loading(loading_csv)
    with open(os.path.join(out_dir, "draft_text.txt"), "w", encoding="utf-8") as f:
        f.write(draft_text(rows, man, loading))
    written += ["notes.txt", "draft_text.txt"]
    if not man.get("model"):
        _say("No plant data in the manifest (run made with an older eon_1): table 5 is "
             "short and table 3 gives pu only.")
    if loading is None:
        _say("No eon_element_loading.csv found: run eon_3 first for the loading tables 6 and 7 "
             "and the element loading in draft_text.txt.")
    _say(f"{len(written)} files written to:\n  {out_dir}")
    return 0


def default_folders(script_file: str | None = None) -> tuple[str, str, str]:
    data, xlsx = e2.default_folders(script_file or __file__)
    res = os.path.dirname(xlsx)
    return data, os.path.join(res, "Report tables"), os.path.join(res, "eon_element_loading.csv")


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="EON reactive power capability report tables")
    ap.add_argument("folder", nargs="?", default=None)
    ap.add_argument("--out", default=None)
    ap.add_argument("--loading", default=None, help="eon_element_loading.csv (eon_3)")
    a = ap.parse_args(argv)
    if a.folder is None:
        folder, out, ld = default_folders()
        return run(folder, a.out or out, a.loading or ld)
    return run(a.folder, a.out or os.path.join(a.folder, "Report tables"), a.loading)


def _powerfactory_app():
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


if __name__ == "__main__" or (_powerfactory_app() is not None
                               and __name__ != "eon_5_report_tables"):
    _app = _powerfactory_app()
    if _app is not None:
        _say = _app.PrintPlain
        e2._say, e2._warn = _app.PrintPlain, _app.PrintWarn
        _app.ClearOutputWindow()
        try:
            _folder, _out, _ld = default_folders()
            _app.PrintPlain(f"  Data   : {_folder}\n  Output : {_out}\n")
            run(_folder, _out, _ld)
        except Exception as _exc:
            _app.PrintError(f"EON report tables aborted: {_exc}")
            raise
    else:
        sys.exit(main())
