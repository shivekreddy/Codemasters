"""
EON: reactive power capability, report tables and draft text
============================================================
Reads one run of eon_1_reactive_power_cases.py (eon_cases.csv +
eon_manifest.json) and writes the tables of the report as CSV, laid out as
in the report, to paste into Word:

    <paths.root>\\EON Results\\<EON run>\\Report tables\\
        table_1_scenarios.csv          cases in % of Pmax (U, P, Q, remark)
        table_2_targets.csv            the same in MW / Mvar at this Pmax
        table_3_results_poc.csv        target and simulated U [kV], P, Q at the POC
        table_4_results_inverters.csv  inverter terminals: max / min voltage [V],
                                       max current [A], max apparent power [MVA]
                                       (and the same in pu)
        table_5_taps.csv               tap position of every transformer per case
        table_6_plant_data.csv         plant data for the model description
        notes.txt                      footnotes and inverter limits under the tables
        draft_text.txt                 draft summary / conclusion text (edit before use)

P reduced under a footnote is marked with the footnote (e.g. 62.03 ¹⁾).
draft_text.txt also lists elements above 100 % loading when
eon_element_loading.csv (eon_3) is in the results folder.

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

_say = print

SUP = {"1": "¹⁾", "2": "²⁾", "3": "³⁾", "4": "⁴⁾"}
REMARK = {"max_lagging": "Maximum lagging (Q supplied)",
          "max_leading": "Maximum leading (Q absorbed)"}


# ==============================================================================
# HELPERS
# ==============================================================================

def case_no(cid):
    """'C07' -> '7', 'C13A' -> '13A', 'C00' -> '00', 'P1' unchanged."""
    if cid.startswith("C") and cid[1:2].isdigit():
        return cid[1:].lstrip("0") or "00"          # C00: reference case 00
    return cid


def natural(name):
    return [int(t) if t.isdigit() else t.lower() for t in re.split(r"(\d+)", str(name))]


def sup(fn):
    return SUP.get(str(fn), f"{fn})") if fn else ""


def _n(x, d):
    return "" if x is None else f"{x:.{d}f}"


def q_text_pu(r):
    """Reactive power requirement in % of Pmax, as Table 1 of the report."""
    q, m = r["q_target_pu"] or 0.0, r["q_mode"]
    if m == "max_lagging":
        return f"+{q * 100:.0f} % of Pmax"
    if m == "max_leading":
        return f"-{abs(q) * 100:.0f} % of Pmax"
    if m == "zero":
        return "0 % of Pmax"
    if m == "small":
        return "-10 % to +10 % of Pmax"
    if m == "min_0.2_lagging":
        return f"+20 % to +{q * 100:.0f} % of Pmax"
    if m == "none_lagging":
        return "No requirement (maximum lagging simulated)"
    return "No requirement (Q 0 simulated)"


def q_text_mvar(r, pmax):
    q, m = (r["q_target_pu"] or 0.0) * pmax, r["q_mode"]
    if m in ("max_lagging", "max_leading"):
        return f"{q:+.2f}"
    if m == "zero":
        return "0"
    if m == "small":
        return f"-{0.1 * pmax:.2f} to +{0.1 * pmax:.2f}"
    if m == "min_0.2_lagging":
        return f"+{0.2 * pmax:.2f} to +{q:.2f}"
    if m == "none_lagging":
        return f"No requirement ({q:+.2f} simulated)"
    return "No requirement"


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

def table_scenarios(rfg):
    head = ["Case", "Voltage [pu]", "Active power", "Reactive power", "Remark"]
    body = [[case_no(r["id"]), f"{r['u_target']:.2f}",
             f"{r['p_target'] * 100:.0f} % of Pmax{sup(r['footnote'])}",
             q_text_pu(r), REMARK.get(r["q_mode"], "-")] for r in rfg]
    return head, body


def table_targets(rfg, pmax):
    head = ["Case", "Voltage [pu]", "Active power [MW]", "Reactive power [Mvar]", "Remark"]
    body = [[case_no(r["id"]), f"{r['u_target']:.2f}",
             f"{r['p_target'] * pmax:.2f}{sup(r['footnote'])}",
             q_text_mvar(r, pmax), REMARK.get(r["q_mode"], "-")] for r in rfg]
    return head, body


def table_results_poc(rows, man):
    pmax = float(man["plant"]["pmax_mw"])
    kv = float(man["plant"].get("poc_voltage_kv") or 0.0)
    head = ["Case", "Target voltage [pu]", "Target active power [MW]",
            "Target reactive power [Mvar]", "Simulated voltage [kV]",
            "Simulated active power [MW]", "Simulated reactive power [Mvar]",
            "Requirement fulfilled"]
    body = []
    for r in rows:
        e = e2.evaluate(r, man)
        conv = r["converged"] and r.get("p_poc_mw") is not None
        p = (_n(r["p_poc_mw"], 2) + (sup(r["footnote"]) if r.get("p_reduced") else "")
             if conv else "not converged")
        body.append([case_no(r["id"]), f"{r['u_target']:.2f}",
                     f"{r['p_target'] * pmax:.2f}", q_text_mvar(r, pmax),
                     _n(r["u_poc"] * kv, 2) if conv and kv else _n(r.get("u_poc"), 4),
                     p, _n(r.get("q_poc_mvar"), 2) if conv else "",
                     "Yes" if e["result"] == "PASS" else "No"])
    return head, body


def table_results_inverters(rows, man):
    base = inverter_base(man)
    head = ["Case", "Active power [MW]", "Reactive power [Mvar]"]
    if base:
        head += ["Max. voltage [V]", "Min. voltage [V]", "Max. current [A]",
                 "Max. apparent power [MVA]"]
    head += ["Max. voltage [pu]", "Min. voltage [pu]", "Max. current [pu]",
             "Max. apparent power [pu]"]
    body = []
    for r in rows:
        conv = r["converged"] and r.get("p_poc_mw") is not None
        row = [case_no(r["id"]), _n(r.get("p_poc_mw"), 2) if conv else "not converged",
               _n(r.get("q_poc_mvar"), 2) if conv else ""]
        umax, umin, imax, smax = (r.get("unit_u_max_pu"), r.get("unit_u_min_pu"),
                                  r.get("unit_imax_pu"), r.get("unit_smax_pu"))
        if base:
            u_kv, i_a, s_mva = base
            row += [_n(None if umax is None else umax * u_kv * 1000, 0),
                    _n(None if umin is None else umin * u_kv * 1000, 0),
                    _n(None if imax is None else imax * i_a, 1),
                    _n(None if smax is None else smax * s_mva, 3)]
        row += [_n(umax, 3), _n(umin, 3), _n(imax, 3), _n(smax, 3)]
        body.append(row)
    return head, body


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
    head = ["Transformer"] + [case_no(r["id"]) for r in rows]
    body = [[n] + ["" if t.get(n) is None else f"{t[n]:g}" if isinstance(t[n], (int, float))
                   else str(t[n]) for t in taps] for n in names]
    return head, body


def table_plant(man):
    m = man.get("model") or {}
    rp = man.get("reactive_power", {})
    rows = [["Connection point voltage", f"{man['plant'].get('poc_voltage_kv')} kV"],
            (["Module and type",
              f"Electricity storage module (N-ESM, PPM requirements), type "
              f"{(man.get('pmax') or {}).get('esm_type') or man['plant'].get('module_type', '-')} "
              "by maximum capacity (ESMCVD 2.0 3.1: type D at Pmax of 60 MW or more)"]
             if str(man["plant"].get("module", "ppm")).lower() == "esm" else
             ["RfG type / module", f"Type {man['plant'].get('module_type', '-')}, "
                                   f"{str(man['plant'].get('module', 'ppm')).upper()}"]),
            ["Pmax at the connection point",
             f"{e2.ec.pmax_str(man)} MW ({'determined' if (man.get('pmax') or {}).get('mode') == 'determined' else 'given'})"]]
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
    rows.append(["Requirements", f"{man['requirements'].get('meta', {}).get('document', '')}, "
                                 f"case table {man['case_table']}"])
    return ["Item", "Value"], rows


def notes_text(man):
    lines = []
    for k, v in (man["requirements"].get("p_reduction") or {}).items():
        lines.append(f"{sup(k)} {v.get('basis')}")
    rp = man.get("reactive_power", {})
    band = rp.get("inverter_u_range_pu", [0.85, 1.10])
    base = inverter_base(man)
    lim = f"Inverter limits: terminal voltage {band[0]:g}-{band[1]:g} pu"
    if base:
        u_kv, i_a, _ = base
        lim += (f" ({band[0] * u_kv * 1000:.0f}-{band[1] * u_kv * 1000:.0f} V of "
                f"{u_kv * 1000:.0f} V)")
    lim += f", current {rp.get('inverter_imax_pu', 1.0):g} pu"
    if base:
        lim += f" ({rp.get('inverter_imax_pu', 1.0) * base[1]:.1f} A)"
    lines.append(lim + ".")
    lines.append("Positive reactive power: supplied (lagging); negative: absorbed (leading).")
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


def draft_text(rows, man, loading=None):
    pmax = float(man["plant"]["pmax_mw"])
    m = man.get("model") or {}
    rp = man.get("reactive_power", {})
    rfg = [r for r in rows if r["group"] == "rfg" and r["id"] != e2.ec.REFERENCE_ID]
    ev = {r["id"]: e2.evaluate(r, man) for r in rows}
    out = ["DRAFT TEXT generated from the simulation results: check and edit before use.", ""]

    name = (man.get("project") or {}).get("name")
    if str(man["plant"].get("module", "ppm")).lower() == "esm":
        t = (man.get("pmax") or {}).get("esm_type") or man["plant"].get("module_type", "D")
        mode = man.get("mode", "discharging")
        s = (f"The reactive power capability of the {name + ' ' if name else ''}"
             f"electricity storage module was simulated in PowerFactory in {mode} mode, "
             f"at the connection point ({man['plant'].get('poc_voltage_kv')} kV). The module is "
             f"a type {t} N-ESM by its maximum capacity (type D at a maximum capacity of 60 MW "
             "or more, NBNL ESMCVD 2.0 paragraph 3.1) and meets the requirements of a power park "
             "module (Netcode elektriciteit Art. 2.16); the reactive power capability "
             "(NBNL RfG compliance verification 4.2.8, Netcode elektriciteit Art. 3.19) applies "
             "in generation and in consumption mode (ESMCVD 2.0 paragraph 4.1).")
        if mode == "charging":
            s += (" In charging mode every case is simulated at the negative active power "
                  "(consumption) with the same voltage, reactive power requirement and footnotes.")
    else:
        s = (f"The reactive power capability of the {name + ' ' if name else ''}"
             f"power park module was simulated in PowerFactory against Netcode elektriciteit "
             f"Art. 3.19 and the NBNL compliance verification document "
             f"({man['requirements'].get('meta', {}).get('document', '')}), case table "
             f"{man['case_table']}, at the connection point "
             f"({man['plant'].get('poc_voltage_kv')} kV).")
    inv = m.get("inverters") or []
    if inv:
        s += (" The model represents " + " and ".join(
            f"{x['count']} {x['type']} inverters"
            + (f" of {x['s_mva'] * 1000:.0f} kVA" if x.get("s_mva") else "") for x in inv)
            + (f", {m['installed_mva']:.1f} MVA installed" if m.get("installed_mva") else "") + ".")
    out += [s, ""]

    fails = [r for r in rfg if ev[r["id"]]["result"] != "PASS"]
    if not fails:
        s = (f"All {len(rfg)} cases fulfil the requirement with Pmax = {e2.ec.pmax_str(man)} MW at the "
             "connection point, with every inverter within its voltage, current and apparent "
             "power limits.")
    else:
        s = (f"{len(fails)} of {len(rfg)} cases do not fulfil the requirement at Pmax = "
             f"{e2.ec.pmax_str(man)} MW: " + "; ".join(f"case {case_no(r['id'])} ("
                                             + ", ".join(ev[r["id"]]["flags"]) + ")" for r in fails)
             + ".")
    pm = man.get("pmax") or {}
    if pm.get("mode") == "determined":
        s += (" Pmax is the highest value at which every case passes"
              + (" in discharging mode (the charging cases are run at this Pmax)"
                 if man.get("charging") else "")
              + (f" (search step {pm['tol_mw']:.3g} MW)" if pm.get("tol_mw") else "")
              + (f", rounded down to {pm['round_down_mw']:g} MW" if pm.get("round_down_mw") else "")
              + ".")
        if pm.get("limiting_case"):
            lim = str(pm["limiting_case"])
            s += f" Just above it case {case_no(lim.split()[0])} fails ({lim.split(': ', 1)[-1]})."
        if pm.get("contracted_mw"):
            c = pm["contracted_mw"]
            s += (f" The contracted Pmax of {c:.2f} MW is "
                  + ("met." if pmax >= c - 1e-9 else f"NOT met ({pmax - c:+.2f} MW)."))
    out += [s, ""]

    red = [r for r in rfg if r.get("p_reduced") and r.get("p_poc_mw") is not None]
    if red:
        basis = man["requirements"].get("p_reduction") or {}
        fns = sorted({str(r["footnote"]) for r in red})
        s = ("Active power had to be reduced where the footnotes allow it: "
             + ", ".join(f"case {case_no(r['id'])} to {r['p_poc_mw'] / pmax * 100:.1f} % of Pmax"
                         for r in red)
             + " (" + "; ".join(f"footnote {k}: {basis.get(k, {}).get('basis', '')}" for k in fns)
             + ").")
    else:
        s = "No reduction of active power was needed in any case."
    q11 = [r for r in rfg if r.get("q_mode") == "min_0.2_lagging" and not r.get("p_reduced")
           and r.get("q_poc_mvar") is not None and "Q limited" in str(r.get("flags") or "")]
    for r in q11:
        s += (f" Case {case_no(r['id'])} is run at {abs(r['p_target']) * 100:.0f} % of Pmax "
              f"without a reduction of active power; the highest lagging reactive power "
              f"reached is {r['q_poc_mvar']:.1f} Mvar ({r['q_poc_mvar'] / pmax:.3f} Pmax), "
              f"above the required {0.2 * pmax:.1f} Mvar (0.20 Pmax).")
    out += [s, ""]

    conv = [r for r in rfg if r["converged"] and r.get("unit_u_max_pu") is not None]
    if conv:
        band = rp.get("inverter_u_range_pu", [0.85, 1.10])
        base = inverter_base(man)
        hi = max(conv, key=lambda r: r["unit_u_max_pu"])
        lo = min(conv, key=lambda r: r["unit_u_min_pu"] if r.get("unit_u_min_pu") is not None else 9)

        def v(pu, r):
            return (f"{pu:.3f} pu (" + (f"{pu * base[0] * 1000:.0f} V, " if base else "")
                    + f"case {case_no(r['id'])})")
        s = (f"The inverter terminal voltage stays between {v(lo['unit_u_min_pu'], lo)} and "
             f"{v(hi['unit_u_max_pu'], hi)}, within the {band[0]:.2f}-{band[1]:.2f} pu range.")
        ci = [r for r in conv if r.get("unit_imax_pu") is not None]
        if ci:
            im = max(ci, key=lambda r: r["unit_imax_pu"])
            s += (f" The highest inverter current is {im['unit_imax_pu']:.3f} pu"
                  + (f" ({im['unit_imax_pu'] * base[1]:.1f} A)" if base else "")
                  + f" in case {case_no(im['id'])}.")
        cs = [r for r in conv if r.get("unit_smax_pu") is not None]
        if cs:
            sm = max(cs, key=lambda r: r["unit_smax_pu"])
            s += (f" The highest inverter apparent power is {sm['unit_smax_pu']:.3f} pu"
                  + (f" ({sm['unit_smax_pu'] * base[2]:.3f} MVA)" if base else "")
                  + f" in case {case_no(sm['id'])}.")
        tight = [(ev[r["id"]]["margins"][ev[r["id"]]["binding"]], r) for r in conv
                 if ev[r["id"]].get("binding") and not r.get("p_reduced")]
        if tight:
            mg, r = min(tight, key=lambda x: x[0])
            s += (f" The smallest margin to an inverter limit is {mg:.4f} pu "
                  f"({ev[r['id']]['binding']}, case {case_no(r['id'])}).")
        out += [s, ""]

    taps = []
    for r in rfg:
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
            s = ("Elements above 100 % loading in at least one case: "
                 + ", ".join(f"{n} ({ld:.1f} % in case {c})" for n, ld, c in loading)
                 + ". This must be addressed or explained in the report.")
        else:
            s = "No transformer, cable or generating unit exceeds 100 % loading in any case."
        out += [s, ""]
    return "\n".join(out)


# ==============================================================================
# RUN
# ==============================================================================

def run(folder: str, out_dir: str, loading_csv: str | None = None) -> int:
    if not os.path.isfile(os.path.join(folder, "eon_cases.csv")):
        _say(f"No eon_cases.csv in {folder} (run eon_1_reactive_power_cases.py first).")
        return 1
    rows, man = e2.load_run(folder)
    loading = read_loading(loading_csv)
    for mode in ("discharging", "charging"):
        rm, mm = e2.mode_rows(rows, man, mode, mirror=False)
        if rm:
            _run_mode(rm, mm, out_dir if mode == "discharging"
                      else os.path.join(out_dir, "Charging"), loading)
    if loading is None:
        _say("No eon_element_loading.csv found: run eon_3 first to have the element "
             "loading in draft_text.txt.")
    return 0


def _run_mode(rows, man, out_dir, loading):
    """Tables, notes and draft text of one mode (charging: P negative, ids without -CH)."""
    pmax = float(man["plant"]["pmax_mw"])
    os.makedirs(out_dir, exist_ok=True)
    rfg = [r for r in rows if r["group"] == "rfg"]
    cases = [r for r in rows if r["group"] in ("rfg", "six")]
    written = []

    def put(name, head, body):
        if head:
            write_csv(os.path.join(out_dir, name), head, body)
            written.append(name)

    put("table_1_scenarios.csv", *table_scenarios(rfg))
    put("table_2_targets.csv", *table_targets(rfg, pmax))
    put("table_3_results_poc.csv", *table_results_poc(cases, man))
    put("table_4_results_inverters.csv", *table_results_inverters(cases, man))
    put("table_5_taps.csv", *table_taps(cases))
    put("table_6_plant_data.csv", *table_plant(man))
    with open(os.path.join(out_dir, "notes.txt"), "w", encoding="utf-8") as f:
        f.write(notes_text(man))
    with open(os.path.join(out_dir, "draft_text.txt"), "w", encoding="utf-8") as f:
        f.write(draft_text(rows, man, loading))
    written += ["notes.txt", "draft_text.txt"]
    if not man.get("model"):
        _say("No plant data in the manifest (run made with an older eon_1): table 6 is "
             "short and table 4 gives pu only.")
    _say(f"{len(written)} files written to:\n  {out_dir}")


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
