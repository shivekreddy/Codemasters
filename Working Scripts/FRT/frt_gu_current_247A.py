# ==============================================================================
# GCC FRT: GU currents in the plots on the 247 A base (inverter current limit)
# ==============================================================================
# The FRT report tables give the GU currents in p.u. of 247 A (inverter
# current limit); the GU plots show them in p.u. of 231 A (inverter nominal
# current). A fault current at the limit is 1.07 p.u. in the plots and
# 1.00 p.u. in the tables. This script rescales the GU current curves in the
# plots to the 247 A base, straight from the existing results (no simulation,
# no plot export).
#
# Scope: pages "GU Terminal 1" (HVC) and "GU Terminal 2" (Novar), current
# graph only (curves of m:i1P, m:i1Q, m:i2Q: positive-sequence active and
# reactive current, negative-sequence reactive current). The POC (CP) page and
# the voltage, P and Q curves are not touched.
#
# Per current curve (APPLY = True):
#   * direct result: a Calculated Result (IntCalcres) is added to the same data
#     series with the same results object, operand in1 = the same element and
#     p.u. variable, formula in1*231/247, unit p.u., description and legend
#     label unchanged (set RELABEL = True for "(p.u. of 247 A)"), the same colour, line
#     style and line width. The original curve stays in the curve table,
#     unticked, so the visible curves keep their order;
#   * Calculated Result already (e.g. from frt_7): its formula is wrapped,
#     (existing formula)*231/247, unless it already holds 231/247 (skipped).
# Before a graph is changed its curve table and the old formulas are saved in
# the backup JSON; RESTORE = True puts everything back from it and checks the
# curve table is exactly as before.
#
# Verification (after APPLY): per case and GU page, the reactive current
# (m:i1Q) at the last sample before fault clearance. PowerFactory's Python
# API cannot read the values of a Calculated Result curve, so the script
# evaluates the formula now stored in PowerFactory with the operand values
# from the results object, and checks rescaled = original x 231/247 within
# 0.1 %. For "FRT 3PH 0.05pu_420ms Q0" the HVC value must also be
# 1.00 +/- 0.01 p.u. (magnitude). PASS / FAIL per case and page.
#
# Flags: DRY_RUN = True lists the audit and what would change, nothing else.
# DRY_RUN = False with APPLY = True changes the plots; with RESTORE = True
# undoes them. Neither: audit only. Test on one case first (CASE_FILTER).
#
# Standalone: imports no other script of this repository.
# Usage: point a ComPython object at this script and run it from PowerFactory.
# ==============================================================================

import ast
import datetime
import fnmatch
import json
import os
import re

import powerfactory


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
DRY_RUN = True      # True = audit and list what would change, change nothing
APPLY   = False     # True (with DRY_RUN = False) = rescale the GU current curves
RESTORE = False     # True (with DRY_RUN = False) = put the curves back as they were

# Study case folder under Study Cases
RUN_FOLDER = "FRT_2026-11-16_12-23-03"

# Cases: None = every case in RUN_FOLDER; or a name / list of names,
# wildcards ok, e.g. "FRT 3PH 0.05pu_420ms Q0" or ["FRT 3PH*", "Additional 1"]
CASE_FILTER = None

# GU pages (page name: plant)
PAGES = {"GU Terminal 1": "HVC", "GU Terminal 2": "Novar"}

I_NOM_A   = 231     # base the plots use now (inverter nominal current)
I_LIMIT_A = 247     # base of the report tables (inverter current limit)

# Legend labels: False = keep "(p.u.)"; True = "(p.u. of 247 A)".
# With False, curves already rescaled with "(p.u. of 247 A)" are set back to "(p.u.)".
RELABEL = False

# Verification
RATIO_TOL   = 0.001                       # 0.1 %
CHECK_CASE  = "FRT 3PH 0.05 Q0"            # plus: HVC reactive current at the limit
CHECK_PAGE  = "GU Terminal 1"
CHECK_VALUE = 1.00                        # p.u. of 247 A (magnitude)
CHECK_TOL   = 0.01

# Folder for the log and the backup JSON. None = "FRT_GU_247A" next to this script.
OUTPUT_DIR = None
# ==============================================================================

FACTOR = f"{I_NOM_A}/{I_LIMIT_A}"                 # "231/247", as written in the formulas
RATIO = I_NOM_A / I_LIMIT_A
CURRENT_RE = re.compile(r"^m:(i1P|i1Q|i2Q):")
REACTIVE_RE = re.compile(r"^m:i1Q:")
SHORT = {"i1P": "Ip1", "i1Q": "Iq1", "i2Q": "Iq2"}
PU_OLD, PU_NEW = "(p.u.)", f"(p.u. of {I_LIMIT_A} A)"
# per-curve columns copied from the original curve to its rescaled curve
STYLE = ("curveTableColor", "curveTableLineStyle", "curveTableLineWidth",
         "curveTableNormalise", "curveTableNormValue")
CURVE_TABLE_FALLBACK = ("curveTableElement", "curveTableVariable", "curveTableColor",
                        "curveTableLineStyle", "curveTableLineWidth", "curveTableLabel",
                        "curveTableVisible", "curveTableNormalise", "curveTableNormValue")


# ------------------------------------------------------------------------------
# Small helpers
# ------------------------------------------------------------------------------
def vec(obj, attr):
    try:
        v = obj.GetAttribute(attr)
    except Exception:
        return []
    if v is None:
        return []
    return list(v) if isinstance(v, (list, tuple)) else [v]


def setvec(obj, attr, values):
    obj.SetAttribute(attr, list(values))


def full(obj):
    if obj is None:
        return None
    try:
        return obj.GetFullName()
    except Exception:
        return getattr(obj, "loc_name", str(obj))


def is_obj(v):
    return hasattr(v, "GetClassName")


def jsonable(v):
    if is_obj(v):
        return {"obj": full(v)}
    if isinstance(v, (list, tuple)):
        return [jsonable(x) for x in v]
    if isinstance(v, (int, float, str)) or v is None:
        return v
    return str(v)


def is_calc(elm):
    return is_obj(elm) and elm.GetClassName() == "IntCalcres"


def joined(formula):
    """IntCalcres formula (list of lines or text) as one string."""
    if isinstance(formula, (list, tuple)):
        return "".join(str(x) for x in formula).strip()
    return str(formula or "").strip()


def relabel(text):
    text = str(text or "")
    if not RELABEL:
        return text.replace(PU_NEW, PU_OLD)
    return text.replace(PU_OLD, PU_NEW) if PU_OLD in text else text


def fix_labels(ds, skip, log):
    """Already rescaled curves: bring legend label and resdesc in line with RELABEL."""
    n = len(vec(ds, "curveTableElement"))
    labels = ([str(x) if x is not None else "" for x in vec(ds, "curveTableLabel")] + [""] * n)[:n]
    elms = vec(ds, "curveTableElement")
    count = 0
    for r in skip:
        i = r["index"]
        new = relabel(labels[i])
        desc = str(elms[i].GetAttribute("resdesc") or "")
        new_desc = relabel(desc)
        if new == labels[i] and new_desc == desc:
            continue
        count += 1
        if DRY_RUN:
            log.line(f"      [{i}] '{r['calc']}': would set label {labels[i]!r} -> {new!r}")
            continue
        labels[i] = new
        elms[i].SetAttribute("resdesc", new_desc)
        log.line(f"      [{i}] '{r['calc']}': label set to {new!r}")
    if count and not DRY_RUN:
        try:
            setvec(ds, "curveTableLabel", labels)
        except Exception as exc:
            log.warn(f"      legend labels not set: {exc}")
    return count


def match_cases(cases, filt):
    if not filt:
        return cases, []
    pats = [filt] if isinstance(filt, str) else list(filt)
    pats = [p.strip().lower() for p in pats if str(p).strip()]
    keep = [c for c in cases if any(fnmatch.fnmatchcase(c.loc_name.strip().lower(), p) for p in pats)]
    unmatched = [p for p in pats
                 if not any(fnmatch.fnmatchcase(c.loc_name.strip().lower(), p) for c in cases)]
    return keep, unmatched


# ------------------------------------------------------------------------------
# Formula evaluation (numbers, in1..inN, + - * / **, parentheses, abs, sqrt)
# ------------------------------------------------------------------------------
_FUNCS = {"abs": abs, "sqrt": lambda x: x ** 0.5}


def evaluate(formula, values):
    """Value of an IntCalcres formula for operand values {1: v1, 2: v2, ...}."""
    def ev(n):
        if isinstance(n, ast.Expression):
            return ev(n.body)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.Name):
            m = re.fullmatch(r"in(\d+)", n.id)
            if m and int(m.group(1)) in values:
                return values[int(m.group(1))]
            raise ValueError(f"unknown name '{n.id}'")
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, (ast.USub, ast.UAdd)):
            v = ev(n.operand)
            return -v if isinstance(n.op, ast.USub) else v
        if isinstance(n, ast.BinOp):
            a, b = ev(n.left), ev(n.right)
            ops = {ast.Add: lambda: a + b, ast.Sub: lambda: a - b, ast.Mult: lambda: a * b,
                   ast.Div: lambda: a / b, ast.Pow: lambda: a ** b}
            for k, f in ops.items():
                if isinstance(n.op, k):
                    return f()
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id in _FUNCS \
                and len(n.args) == 1:
            return _FUNCS[n.func.id](ev(n.args[0]))
        raise ValueError(f"cannot evaluate '{ast.dump(n)[:40]}'")
    return ev(ast.parse(formula.replace("^", "**"), mode="eval"))


def original_formula(new):
    """The formula before this script: 'in1*F' -> 'in1', '(old)*F' -> 'old'."""
    s = new.replace(" ", "")
    if s == f"in1*{FACTOR}":
        return "in1"
    if s.startswith("(") and s.endswith(f")*{FACTOR}"):
        return s[1:-len(f")*{FACTOR}")]
    return None


# ------------------------------------------------------------------------------
# Log
# ------------------------------------------------------------------------------
class Log:
    def __init__(self, app):
        self.app, self.lines, self.warnings = app, [], []

    def line(self, text=""):
        self.lines.append(text)
        self.app.PrintPlain(text)

    def warn(self, text):
        self.lines.append("WARN  " + text)
        self.warnings.append(text)
        self.app.PrintWarn(text)

    def write(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write("\n".join(self.lines) + "\n")


# ------------------------------------------------------------------------------
# Curve table
# ------------------------------------------------------------------------------
_TABLE_ATTRS = []


def table_attrs(app):
    """Names of the PltDataseries curve-table columns (curveTable*)."""
    if not _TABLE_ATTRS:
        names = []
        try:
            got = app.GetAvailableAttributes("PltDataseries", "", 1, "e")
            if isinstance(got, str):
                got = got.splitlines()
            names = [str(n).strip() for n in got or [] if str(n).strip().startswith("curveTable")]
        except Exception:
            names = []
        _TABLE_ATTRS.extend(names or CURVE_TABLE_FALLBACK)
    return _TABLE_ATTRS


def snapshot(app, ds):
    snap = {}
    for a in table_attrs(app):
        try:
            if ds.HasAttribute(a):
                snap[a] = jsonable(vec(ds, a))
        except Exception:
            pass
    return snap


def series(app, ds, i, elms, vars_):
    """Audit record of curve i."""
    elm, var = elms[i], str(vars_[i]) if i < len(vars_) else ""
    row = lambda a: (vec(ds, a) + [None] * (i + 1))[i]
    rec = {"index": i, "variable": var, "colour": row("curveTableColor"),
           "style": row("curveTableLineStyle"), "width": row("curveTableLineWidth"),
           "label": row("curveTableLabel"), "visible": row("curveTableVisible")}
    try:
        rec["source"] = full(ds.GetDataSource(i))
    except Exception:
        rec["source"] = None
    if is_calc(elm):
        ops = vec(elm, "element")
        rec.update(kind="IntCalcres", calc=elm.loc_name, formula=joined(vec(elm, "formula")),
                   unit=str(elm.GetAttribute("resunit") or ""),
                   desc=str(elm.GetAttribute("resdesc") or ""),
                   element="; ".join(full(o) for o in ops if o is not None),
                   operands=[str(v) for v in vec(elm, "inpvar")])
    else:
        unit = desc = ""
        try:
            unit = elm.GetAttributeUnit(var) or ""
        except Exception:
            pass
        try:
            desc = elm.GetAttributeDescription(var) or ""
        except Exception:
            pass
        rec.update(kind="direct", calc=None, formula="", unit=str(unit), desc=str(desc),
                   element=full(elm), operands=[var])
    return rec


def is_current(rec):
    return any(CURRENT_RE.match(v) for v in rec["operands"])


def visible(rec):
    return rec["visible"] is None or float(rec["visible"]) != 0.0


def current_series(app, ds):
    elms, vars_ = vec(ds, "curveTableElement"), vec(ds, "curveTableVariable")
    out = []
    for i, elm in enumerate(elms):
        if elm is None:
            continue
        rec = series(app, ds, i, elms, vars_)
        if is_current(rec):
            out.append(rec)
    return out


def audit_line(rec):
    vis = "shown" if visible(rec) else "hidden"
    what = (f"IntCalcres '{rec['calc']}' formula {rec['formula']!r} operands "
            f"{rec['element']} {', '.join(rec['operands'])}" if rec["kind"] == "IntCalcres"
            else f"direct {rec['element']} {rec['variable']}")
    return (f"      [{rec['index']}] {what} | unit {rec['unit']!r} | desc {rec['desc']!r} | "
            f"label {rec['label']!r} | colour {rec['colour']} style {rec['style']} "
            f"width {rec['width']} | {vis} | results {rec['source']}")


# ------------------------------------------------------------------------------
# APPLY
# ------------------------------------------------------------------------------
def new_calc_name(ds, var):
    m = CURRENT_RE.match(var)
    base = f"{SHORT[m.group(1)]} {I_LIMIT_A}A"
    taken = {c.loc_name for c in ds.GetIntCalcres() or []}
    name, k = base, 2
    while name in taken:
        name, k = f"{base} ({k})", k + 1
    return name


def apply_graph(app, ds, recs, backup, key, log):
    """Rescale the shown current curves of one data series. Returns changes."""
    todo = [r for r in recs if visible(r)]
    skip = [r for r in todo if r["kind"] == "IntCalcres" and FACTOR in r["formula"].replace(" ", "")]
    for r in skip:
        log.line(f"      [{r['index']}] '{r['calc']}' already holds {FACTOR}: skipped")
    todo = [r for r in todo if r not in skip]
    n_fixed = fix_labels(ds, skip, log) if skip else 0
    if not todo:
        return n_fixed
    if DRY_RUN:
        for r in todo:
            if r["kind"] == "direct":
                log.line(f"      [{r['index']}] would add IntCalcres: in1*{FACTOR} on "
                         f"{r['element']} {r['variable']}, label {relabel(r['label'])!r}")
            else:
                log.line(f"      [{r['index']}] would wrap '{r['calc']}': {r['formula']!r} -> "
                         f"'({r['formula']})*{FACTOR}'")
        return len(todo)
    n0 = len(vec(ds, "curveTableElement"))
    entry = backup.get(key)
    if entry is None:
        entry = backup[key] = {"n_curves": n0, "snapshot": snapshot(app, ds),
                               "added": [], "wrapped": []}
    else:
        n0 = entry["n_curves"]
    save_backup(backup)                                    # saved before anything changes

    elms = vec(ds, "curveTableElement")
    added = []                                             # (orig index, calc name)
    descs = {}
    for r in todo:
        i = r["index"]
        if r["kind"] == "direct":
            name = new_calc_name(ds, r["variable"])
            desc = relabel(r["label"]) or f"{elms[i].loc_name} {r['variable']} {PU_NEW if RELABEL else PU_OLD}"
            calc = ds.CreateObject("IntCalcres", name)
            calc.SetAttribute("resname", name)
            calc.SetAttribute("resunit", "p.u.")
            calc.SetAttribute("resdesc", desc)
            calc.SetAttribute("formula", [f"in1*{FACTOR}"])
            try:
                calc.SetAttribute("element", [elms[i]])
            except Exception:                              # fixed operand rows in1..in3
                calc.SetAttribute("element", [elms[i], None, None])
            calc.SetAttribute("inpvar", [r["variable"]])
            src = None
            try:
                src = ds.GetDataSource(i)
            except Exception:
                pass
            if src is not None:
                ds.AddCurve(calc, name, src)
            else:
                ds.AddCurve(calc, name)
            added.append((i, name))
            descs[i] = desc
            entry["added"].append({"calc": name, "orig_index": i, "orig_label": r["label"],
                                   "formula": f"in1*{FACTOR}"})
            log.line(f"      [{i}] {r['element']} {r['variable']}: added IntCalcres '{name}', "
                     f"formula in1*{FACTOR}, label {desc!r}")
        else:
            calc = elms[i]
            old = vec(calc, "formula")
            new = [f"({joined(old)})*{FACTOR}"]
            entry["wrapped"].append({"calc": calc.loc_name, "index": i, "formula": jsonable(old),
                                     "resunit": str(calc.GetAttribute("resunit") or ""),
                                     "resdesc": str(calc.GetAttribute("resdesc") or "")})
            save_backup(backup)
            calc.SetAttribute("formula", new)
            calc.SetAttribute("resunit", "p.u.")
            calc.SetAttribute("resdesc", relabel(calc.GetAttribute("resdesc")))
            got = joined(vec(calc, "formula"))
            log.line(f"      [{i}] '{calc.loc_name}': formula {joined(old)!r} -> {got!r}")
            if got.replace(" ", "") != new[0].replace(" ", ""):
                log.warn(f"      '{calc.loc_name}': formula read back {got!r}, expected {new[0]!r}")

    # styles, labels and ticks of the whole table
    n = len(vec(ds, "curveTableElement"))
    vars_now = [str(v) for v in vec(ds, "curveTableVariable")]
    elms_now = vec(ds, "curveTableElement")
    new_row = {}
    for i, name in added:
        rows = [k for k in range(n0, n) if vars_now[k] == name and is_calc(elms_now[k])
                and elms_now[k].loc_name == name]
        if len(rows) != 1:
            log.warn(f"      curve of '{name}' not found in the curve table ({rows})")
            continue
        new_row[i] = rows[0]
    for attr in STYLE:
        cur = vec(ds, attr)
        if not cur:
            continue
        cur = (cur + [None] * n)[:n]
        for i, k in new_row.items():
            cur[k] = cur[i]
        if all(c is not None for c in cur):
            try:
                setvec(ds, attr, cur)
            except Exception as exc:
                log.warn(f"      {attr} not copied: {exc}")
    labels = ([str(x) if x is not None else "" for x in vec(ds, "curveTableLabel")] + [""] * n)[:n]
    for r in todo:
        i = r["index"]
        if i in new_row:
            labels[new_row[i]] = relabel(r["label"]) or descs[i]
        elif r["kind"] == "IntCalcres":
            labels[i] = relabel(labels[i])
    try:
        setvec(ds, "curveTableLabel", labels)
    except Exception as exc:
        log.warn(f"      legend labels not set: {exc}")
    shown = (vec(ds, "curveTableVisible") + [1.0] * n)[:n]
    for i, k in new_row.items():
        shown[i], shown[k] = 0.0, 1.0
    setvec(ds, "curveTableVisible", shown)
    save_backup(backup)
    return len(todo) + n_fixed


# ------------------------------------------------------------------------------
# RESTORE
# ------------------------------------------------------------------------------
def restore_graph(app, ds, entry, log):
    """Undo one data series from its backup entry. Returns True if exactly restored."""
    n0 = entry["n_curves"]
    ours = {a["calc"] for a in entry["added"]}
    elms = vec(ds, "curveTableElement")
    extra = [k for k in range(n0, len(elms))]
    foreign = [k for k in extra if not (is_calc(elms[k]) and elms[k].loc_name in ours)]
    if foreign:
        log.warn(f"      curves {foreign} were added after this script ran: left as they are, "
                 "restore the rest by hand")
        return False
    if DRY_RUN:
        log.line(f"      would remove {len(extra)} curve(s) {sorted(ours)}, unwrap "
                 f"{[w['calc'] for w in entry['wrapped']]}, reset the curve table")
        return True
    for k in sorted(extra, reverse=True):
        ds.RemoveCurve(k)
    for c in ds.GetIntCalcres() or []:
        if c.loc_name in ours:
            c.Delete()
    calcs = {c.loc_name: c for c in ds.GetIntCalcres() or []}
    for w in entry["wrapped"]:
        c = calcs.get(w["calc"])
        if c is None:
            log.warn(f"      '{w['calc']}' not found: formula not put back")
            continue
        c.SetAttribute("formula", list(w["formula"]))
        c.SetAttribute("resunit", w["resunit"])
        c.SetAttribute("resdesc", w["resdesc"])
    saved = entry["snapshot"]
    for attr, values in saved.items():
        if any(isinstance(v, dict) for v in values):
            continue                                       # object columns are not changed
        try:
            if jsonable(vec(ds, attr)) != values:
                setvec(ds, attr, values)
        except Exception as exc:
            log.warn(f"      {attr} not put back: {exc}")
    now = snapshot(app, ds)
    diff = [a for a in saved if now.get(a) != saved[a]]
    log.line(f"      removed {len(extra)} curve(s), unwrapped {len(entry['wrapped'])}; "
             f"curve table exactly as before: {'yes' if not diff else 'NO ' + str(diff)}")
    return not diff


# ------------------------------------------------------------------------------
# Verification
# ------------------------------------------------------------------------------
def clear_time(case, plot):
    """(t_clear, source): EvtShc clear event of the case, else the 2nd cursor."""
    try:
        evts = case.GetContents("*.EvtShc", 1) or []
        faults = sorted(float(e.GetAttribute("time")) for e in evts if int(e.GetAttribute("i_shc")) != 4)
        clears = sorted(float(e.GetAttribute("time")) for e in evts if int(e.GetAttribute("i_shc")) == 4)
        if faults:
            after = [t for t in clears if t > faults[0]]
            if after:
                return after[0], "clear event (EvtShc)"
    except Exception:
        pass
    try:
        xs = sorted(float(c.GetAttribute("xis")) for c in plot.GetContents("*.VisXvalue", 1) or [])
        if len(xs) >= 2:
            return xs[1], "second cursor of the graph"
    except Exception:
        pass
    return None, "no clear event or cursor found"


def read_at(res, elm, var, t_clear):
    """(t, value) at the last sample before t_clear."""
    col = res.FindColumn(elm, var)
    if col is None or col < 0:
        raise ValueError(f"{full(elm)} {var} not in {res.loc_name}")
    n = res.GetNumberOfRows()
    row = None
    for i in range(n):
        err, t = res.GetValue(i, -1)
        if err:
            continue
        if t < t_clear - 1e-9:
            row = (i, t)
        else:
            break
    if row is None:
        raise ValueError(f"no sample before {t_clear} s")
    err, v = res.GetValue(row[0], col)
    if err:
        raise ValueError(f"no value at row {row[0]}")
    return row[1], float(v)


def verify_graph(app, case, page, plot, ds, log):
    """PASS / FAIL lines of the reactive current curves of one graph."""
    out = []
    t_clear, how = clear_time(case, plot)
    elms, vars_ = vec(ds, "curveTableElement"), vec(ds, "curveTableVariable")
    recs = [series(app, ds, i, elms, vars_) for i in range(len(elms)) if elms[i] is not None]
    recs = [r for r in recs if r["kind"] == "IntCalcres" and visible(r)
            and any(REACTIVE_RE.match(v) for v in r["operands"]) and FACTOR in r["formula"].replace(" ", "")]
    if not recs:
        return [("FAIL", "no rescaled reactive current curve found")]
    if t_clear is None:
        return [("FAIL", f"fault clearance time unknown ({how})")]
    for r in recs:
        calc = elms[r["index"]]
        old = original_formula(r["formula"])
        if old is None:
            out.append(("FAIL", f"'{r['calc']}': formula {r['formula']!r} not written by this script"))
            continue
        res = None
        try:
            res = ds.GetDataSource(r["index"])
        except Exception:
            pass
        if res is None or res.GetClassName() != "ElmRes":
            inc = app.GetFromStudyCase("ComInc")
            res = inc.p_resvar if inc is not None else None
        if res is None:
            out.append(("FAIL", f"'{r['calc']}': no results object"))
            continue
        res.Load()
        try:
            values, t = {}, None
            for k, (o, v) in enumerate(zip(vec(calc, "element"), vec(calc, "inpvar")), start=1):
                if o is None or not str(v):
                    continue
                if is_calc(o):
                    raise ValueError(f"operand in{k} is a Calculated Result")
                t, values[k] = read_at(res, o, str(v), t_clear)
            orig = evaluate(old, values)
            resc = evaluate(r["formula"], values)
        except Exception as exc:
            out.append(("FAIL", f"'{r['calc']}': {exc}"))
            continue
        finally:
            res.Release()
        want = orig * RATIO
        ok = abs(resc - want) <= max(RATIO_TOL * abs(want), 1e-9)
        msg = (f"'{r['calc']}' t = {t:.4f} s (clear {t_clear:.4f} s, {how}): original {orig:.4f}, "
               f"rescaled {resc:.4f}, original x {FACTOR} = {want:.4f}")
        if case.loc_name.strip().lower() == CHECK_CASE.lower() and page.loc_name == CHECK_PAGE:
            ok_lim = abs(abs(resc) - CHECK_VALUE) <= CHECK_TOL
            msg += (f"; |rescaled| {abs(resc):.4f} vs {CHECK_VALUE:.2f} +/- {CHECK_TOL}: "
                    f"{'ok' if ok_lim else 'OUT'}")
            ok = ok and ok_lim
        out.append(("PASS" if ok else "FAIL", msg))
    return out


# ------------------------------------------------------------------------------
# Files
# ------------------------------------------------------------------------------
def out_dir():
    if OUTPUT_DIR:
        d = OUTPUT_DIR
    else:
        try:
            here = os.path.dirname(os.path.abspath(__file__))
        except NameError:
            here = os.getcwd()
        d = os.path.join(here, "FRT_GU_247A")
    os.makedirs(d, exist_ok=True)
    return d


def backup_path():
    safe = re.sub(r'[\\/:*?"<>|]', "_", RUN_FOLDER)
    return os.path.join(out_dir(), f"backup_{safe}.json")


def load_backup():
    p = backup_path()
    if os.path.isfile(p):
        with open(p, encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_backup(backup):
    if DRY_RUN:
        return
    p = backup_path()
    tmp = p + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(backup, f, indent=1)
    os.replace(tmp, p)


# ------------------------------------------------------------------------------
# Main
# ------------------------------------------------------------------------------
def run(app, log):
    if APPLY and RESTORE:
        raise RuntimeError("APPLY and RESTORE are both True: set one of them.")
    mode = ("APPLY" if APPLY else "RESTORE" if RESTORE else "AUDIT only")
    log.line("=" * 72)
    log.line(f"  GCC FRT: GU currents on the {I_LIMIT_A} A base ({mode}"
             f"{', DRY RUN: nothing changed' if DRY_RUN else ''})")
    log.line(f"  {datetime.datetime.now():%Y-%m-%d %H:%M:%S}   formula factor {FACTOR} = {RATIO:.6f}")
    log.line("=" * 72)

    study = app.GetProjectFolder("study")
    if study is None:
        raise RuntimeError("No active project.")
    found = [f for f in study.GetContents("*.IntFolder", 1) if f.loc_name == RUN_FOLDER]
    if not found:
        raise RuntimeError(f"Study case folder '{RUN_FOLDER}' not found under Study Cases.")
    cases = sorted(found[0].GetContents("*.IntCase", 1) or [], key=lambda c: c.loc_name)
    cases, unmatched = match_cases(cases, CASE_FILTER)
    for p in unmatched:
        log.warn(f"No case matches '{p}'")
    log.line(f"  Folder : {RUN_FOLDER} ({len(cases)} case(s))")
    log.line("  Pages  : " + ", ".join(f"{p} ({n})" for p, n in PAGES.items()))
    log.line(f"  Backup : {backup_path()}")
    backup = load_backup()
    if RESTORE and not backup:
        log.warn("RESTORE: the backup JSON is missing or empty, nothing to restore.")
        return

    results, n_changed = [], 0
    for case in cases:
        case.Activate()
        board = app.GetGraphicsBoard()
        pages = {p.loc_name: p for p in (board.GetContents("*.GrpPage") if board else [])}
        log.line("")
        log.line(f"  {case.loc_name}")
        for pname, plant in PAGES.items():
            page = pages.get(pname)
            if page is None:
                log.warn(f"    {case.loc_name}: no page '{pname}'")
                results.append((case.loc_name, pname, "FAIL", "page not found"))
                continue
            graphs = []
            for plot in page.GetContents("*.PltLinebarplot", 1) or []:
                ds = plot.GetDataSeries()
                recs = current_series(app, ds) if ds is not None else []
                if recs:
                    graphs.append((plot, ds, recs))
            if not graphs:
                log.warn(f"    {case.loc_name} / {pname}: no current curves found")
                results.append((case.loc_name, pname, "FAIL", "no current graph"))
                continue
            for plot, ds, recs in graphs:
                key = f"{case.loc_name}|{pname}|{plot.loc_name}"
                log.line(f"    {pname} ({plant}), {plot.loc_name}: {len(recs)} current curve(s)")
                for r in recs:
                    log.line(audit_line(r))
                if APPLY:
                    n_changed += apply_graph(app, ds, recs, backup, key, log)
                elif RESTORE:
                    entry = backup.get(key)
                    if entry is None:
                        log.line("      nothing to restore (not in the backup)")
                        continue
                    ok = restore_graph(app, ds, entry, log)
                    if DRY_RUN:
                        results.append((case.loc_name, pname, "PASS" if ok else "FAIL",
                                        "would be restored" if ok else "cannot be restored"))
                    else:
                        results.append((case.loc_name, pname, "PASS" if ok else "FAIL",
                                        "restored" if ok else "not fully restored"))
                    if ok and not DRY_RUN:
                        backup.pop(key)
                        save_backup(backup)
                    n_changed += 1
                if APPLY and not DRY_RUN:
                    for status, msg in verify_graph(app, case, page, plot, ds, log):
                        log.line(f"      VERIFY {status}: {msg}")
                        results.append((case.loc_name, pname, status, msg))

    log.line("")
    log.line("=" * 72)
    verb = "would change" if DRY_RUN else "changed"
    log.line(f"  {n_changed} curve(s)/graph(s) {verb}")
    if results:
        log.line("  Per case and page:")
        for c, p, s, m in results:
            log.line(f"    {s:4s}  {c} / {p}: {m}")
        n_fail = sum(1 for r in results if r[2] != "PASS")
        log.line(f"  {len(results) - n_fail} PASS, {n_fail} FAIL")
    if APPLY and not DRY_RUN and not any(c.strip().lower() == CHECK_CASE.lower() for c, *_ in results):
        log.warn(f"CHECK_CASE '{CHECK_CASE}' was not verified (name not found or filtered out)")
    for w in log.warnings:
        log.line(f"  WARN {w}")
    log.line("=" * 72)


def main():
    app = powerfactory.GetApplication()
    log = Log(app)
    active = app.GetActiveStudyCase()
    app.EchoOff()
    try:
        run(app, log)
    except Exception as exc:
        log.warn(f"STOPPED: {exc}")
        raise
    finally:
        app.EchoOn()
        try:
            if active is not None:
                active.Activate()
            else:
                cur = app.GetActiveStudyCase()
                if cur is not None:
                    cur.Deactivate()
        except Exception as exc:
            log.warn(f"original study case not activated again: {exc}")
        name = f"log_{datetime.datetime.now():%Y-%m-%d_%H-%M-%S}{'_dry_run' if DRY_RUN else ''}.txt"
        try:
            path = os.path.join(out_dir(), name)
            log.write(path)
            app.PrintPlain(f"Log: {path}")
        except Exception as exc:
            app.PrintWarn(f"Log not written: {exc}")


main()
