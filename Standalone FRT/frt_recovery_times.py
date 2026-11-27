# ==============================================================================
# FRT: active power / active current recovery after fault clearance
# ==============================================================================
# For every FRT study case, straight from its result file (no export, no
# workbook), prints in the output window how fast the active power and the
# active current recover after the fault is cleared:
#
#   1P-5U-Q0      GU P   : rise 90 % 312 ms | settling 405 ms | 10-90 % 280 ms (8.1 MW/s)
#                 GU Ip1 : rise 90 % 298 ms | settling 390 ms | 10-90 % 265 ms
#
# For comparing the PowerFactory model against PSS/E and PSCAD (e.g. an
# instant recovery against a ramp).
#
# Definitions (all from t_c, the fault clearance):
#   from   value at the last sample before t_c (during the fault)
#   final  mean over the last FINAL_WINDOW_S of the run (recovered value)
#   rise 90 %   t_c to the moment the signal reaches from + 90 % x (final - from)
#               and stays there for HOLD_MS (spikes at the clearance ignored)
#   settling    t_c to the moment the signal enters final +/- SETTLE_BAND x
#               |final - from| and stays inside until the end of the run
#   10-90 %     time between reaching 10 % and 90 % of the change (ramp
#               duration) and the average ramp rate over it
#   pre-fault   value at the last sample before the fault; "recovered to"
#               = final as % of pre-fault
# Fault inception and clearance times are read from the case's short-circuit
# events (EvtShc; clearance = "clear short-circuit"), or set in T_FAULT / T_CLEAR.
#
# Usage: fill in the SETTINGS, point a ComPython object at this script and run
# it from PowerFactory. Works for the suite's FRT run folders and for cases
# set up by hand. No other files needed.
# ==============================================================================

import fnmatch
import re

import powerfactory


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Folder under Study Cases holding the FRT cases (all subfolders searched),
# e.g. "FRT" or "FRT_2026-11-11_13-56-23". None = every study case.
CASE_FOLDER = "FRT"

# Only these cases (study case names, * and ? allowed). None = all.
CASES = None

# Signals to assess: (label, element loc_name, variable). The element is
# found in the result file by name; it must have been recorded.
SIGNALS = [
    ("GU P",   "TS1-A 1 PV 1", "m:Psum:bus1"),   # active power [MW] at the GU terminal
    ("GU Ip1", "TS1-A 1 PV 1", "m:i1P:bus1"),    # positive-sequence active current [pu]
    # ("POC P", "POC Breaker",  "m:Psum:bus1"),  # POC active power, if wanted
]

# Event times [s]. None = from the case's short-circuit events
T_FAULT = None
T_CLEAR = None

RISE_FRAC = 0.90          # rise time: to 90 % of the change
LOW_FRAC = 0.10           # 10-90 % ramp duration
SETTLE_BAND = 0.05        # settling: within +/- 5 % of the change around the final value
HOLD_MS = 20.0            # a crossing must hold this long (spikes at clearance ignored)
FINAL_WINDOW_S = 1.0      # final value: mean over the last 1 s of the run
MIN_STEP_FRAC = 0.02      # change below 2 % of the pre-fault value: "no step"


# ==============================================================================
# Evaluation (pure functions, no PowerFactory)
# ==============================================================================

def index_before(t, t_ref):
    """Last sample at or before t_ref; with duplicate rows at t_ref the FIRST
    one (the state before the event)."""
    exact = [i for i, x in enumerate(t) if abs(x - t_ref) < 1e-9]
    if exact:
        return exact[0]
    before = [i for i, x in enumerate(t) if x < t_ref]
    if not before:
        raise ValueError(f"no sample before t = {t_ref} s")
    return before[-1]


def _first_lasting(t, ok, i0, hold_s):
    """First index >= i0 from which ok[] stays True for hold_s (or to the end)."""
    n = len(t)
    i = i0
    while i < n:
        if ok[i]:
            j = i
            while j + 1 < n and ok[j + 1]:
                j += 1
            if t[j] - t[i] >= hold_s or j == n - 1:
                return i
            i = j + 1
        else:
            i += 1
    return None


def _cross_time(t, x, i, level):
    """Time at which x reaches level between samples i-1 and i (interpolated)."""
    if i == 0 or x[i] == x[i - 1] or t[i] == t[i - 1]:
        return t[i]
    return t[i - 1] + (level - x[i - 1]) / (x[i] - x[i - 1]) * (t[i] - t[i - 1])


def recovery(t, x, t_f, t_c):
    """
    Rise, settling and ramp times of x after the clearance t_c (see header).
    Returns a dict; times in ms from t_c, None where not reached.
    """
    i_f, i_c = index_before(t, t_f), index_before(t, t_c)
    pre, frm = x[i_f], x[i_c]
    t_end = t[-1]
    win = [v for tt, v in zip(t, x) if tt >= t_end - FINAL_WINDOW_S]
    final = sum(win) / len(win)
    step = final - frm
    r = {"pre": pre, "from": frm, "final": final, "step": step,
         "recovered_pct": final / pre * 100.0 if pre else None,
         "rise_ms": None, "settle_ms": None, "ramp_ms": None, "ramp_rate": None,
         "no_step": abs(step) < MIN_STEP_FRAC * max(abs(pre), abs(final), 1e-9)}
    if r["no_step"]:
        return r
    s = 1.0 if step > 0 else -1.0
    hold = HOLD_MS / 1000.0
    rel = [(v - frm) * s / abs(step) for v in x]       # 0 at "from", 1 at "final"

    def reach(frac):
        i = _first_lasting(t, [tt > t_c and q >= frac for tt, q in zip(t, rel)], i_c + 1, hold)
        return None if i is None else _cross_time(t, rel, i, frac)

    t90, t10 = reach(RISE_FRAC), reach(LOW_FRAC)
    if t90 is not None:
        r["rise_ms"] = (t90 - t_c) * 1000.0
    if t90 is not None and t10 is not None:
        r["ramp_ms"] = (t90 - t10) * 1000.0
        if t90 > t10:
            r["ramp_rate"] = (RISE_FRAC - LOW_FRAC) * step / (t90 - t10)
    out = [tt > t_c and abs(q - 1.0) > SETTLE_BAND for tt, q in zip(t, rel)]
    last_out = max((k for k, o in enumerate(out) if o), default=None)
    if last_out is None:
        r["settle_ms"] = 0.0
    elif last_out < len(t) - 1:
        k = last_out + 1
        lvl = 1.0 + SETTLE_BAND if rel[last_out] > 1.0 else 1.0 - SETTLE_BAND
        r["settle_ms"] = (_cross_time(t, rel, k, lvl) - t_c) * 1000.0
    return r


def report_name(case_name, parents=()):
    """'1P-5U-Q0' from names like 'FRT 1PH 0.05 Q0', '1P-5U-Q0', or the folders; else the
    name. Sort key: 3P, 2P, 1P; by retained voltage; Q0, Qmax, Qmin (report order)."""
    texts = [case_name] + list(parents)

    def first(rx, conv):
        for txt in texts:
            m = re.search(rx, txt, re.I)
            if m:
                return conv(m)
        return None

    f = first(r"(?<![0-9.])([123])\s*-?\s*P(?:H|HASE)?(?![a-z])", lambda m: m.group(1))
    u = first(r"(?<![0-9])(0?\.\d+)\s*(?:pu|p\.u\.)?(?![0-9])", lambda m: float(m.group(1)))
    if u is None:
        u = first(r"(?<![0-9.])(\d{1,2})\s*(?:U\b|%)", lambda m: int(m.group(1)) / 100.0)
    q = first(r"Q[ _-]?(0|max|min)(?![a-z0-9])",
              lambda m: {"0": "Q0", "max": "Qmax", "min": "Qmin"}[m.group(1).lower()])
    if f is None or u is None or q is None:
        return case_name, None
    return f"{f}P-{int(round(u * 100))}U-{q}", (-int(f), u, {"Q0": 0, "Qmax": 1, "Qmin": 2}[q])


def fmt(r, unit):
    if r["no_step"]:
        return f"no step (pre {r['pre']:.3f}, during fault {r['from']:.3f}, final {r['final']:.3f} {unit})"
    ms = lambda v: "not reached" if v is None else f"{v:.0f} ms"
    txt = (f"rise {RISE_FRAC * 100:.0f} % {ms(r['rise_ms'])} | settling {ms(r['settle_ms'])} | "
           f"{LOW_FRAC * 100:.0f}-{RISE_FRAC * 100:.0f} % {ms(r['ramp_ms'])}")
    if r["ramp_rate"] is not None:
        txt += f" ({r['ramp_rate']:.2f} {unit}/s)"
    txt += (f" | {r['from']:.3f} -> {r['final']:.3f} {unit}"
            + (f" ({r['recovered_pct']:.1f} % of pre-fault)" if r["recovered_pct"] is not None else ""))
    return txt


# ==============================================================================
# PowerFactory
# ==============================================================================

def event_times(case):
    """(t_fault, t_clear) from the case's EvtShc events, or the settings."""
    tf, tc = T_FAULT, T_CLEAR
    if tf is None or tc is None:
        evts = case.GetContents("*.EvtShc", 1) or []
        app_t = sorted(e.time for e in evts if getattr(e, "i_shc", 0) != 4)
        clr_t = sorted(e.time for e in evts if getattr(e, "i_shc", 0) == 4)
        tf = tf if tf is not None else (app_t[0] if app_t else None)
        if tc is None and clr_t:
            tc = next((x for x in clr_t if tf is None or x > tf), clr_t[-1])
    return tf, tc


def read_signals(app, case):
    """{label: (t, x)} from the case's result file; missing signals left out."""
    inc = app.GetFromStudyCase("ComInc")
    res = inc.p_resvar if inc is not None else None
    if res is None:
        return None, []
    res.Load()
    try:
        n = res.GetNumberOfRows()
        if not n or n <= 0:
            return None, []
        cols = {}
        for i in range(res.GetNumberOfColumns()):
            obj, var = res.GetObject(i), res.GetVariable(i)
            if obj is not None and var:
                cols.setdefault((obj.loc_name.upper(), var), i)
        t = []
        for row in range(n):
            err, v = res.GetValue(row, -1)
            t.append(None if err else v)
        out, missing = {}, []
        for label, elm, var in SIGNALS:
            c = cols.get((elm.upper(), var))
            if c is None:
                missing.append(f"{elm} {var}")
                continue
            tt, xx = [], []
            for row, tv in enumerate(t):
                if tv is None:
                    continue
                err, v = res.GetValue(row, c)
                if not err:
                    tt.append(tv)
                    xx.append(v)
            out[label] = (tt, xx)
        return out, missing
    finally:
        res.Release()


def main():
    app = powerfactory.GetApplication()
    app.ClearOutputWindow()
    app.PrintPlain("=" * 100)
    app.PrintPlain("  FRT active power / active current recovery after fault clearance")
    app.PrintPlain(f"  rise = t_c to {RISE_FRAC * 100:.0f} % of the change (held {HOLD_MS:g} ms); "
                   f"settling = t_c to within +/-{SETTLE_BAND * 100:g} % of the change "
                   f"around the final value")
    app.PrintPlain("=" * 100)
    study = app.GetProjectFolder("study")
    top = study
    if CASE_FOLDER:
        found = [f for f in study.GetContents("*.IntFolder", 1) if f.loc_name == CASE_FOLDER]
        if not found:
            app.PrintError(f"Folder '{CASE_FOLDER}' not found under Study Cases.")
            return
        top = found[0]
    cases = top.GetContents("*.IntCase", 1) or []
    if CASES:
        cases = [c for c in cases if any(fnmatch.fnmatchcase(c.loc_name.lower(), str(p).lower())
                                         for p in CASES)]

    def parents(c):
        out, p = [], c.GetParent()
        while p is not None and p != top and p.GetClassName() == "IntFolder":
            out.append(p.loc_name)
            p = p.GetParent()
        return out

    named = []
    for c in cases:
        name, key = report_name(c.loc_name, parents(c))
        named.append(((0, key) if key else (1, (c.loc_name,)), name, c))
    named.sort(key=lambda x: x[0])
    width = max([len(n) for _, n, _ in named] + [10])
    lw = max(len(lbl) for lbl, _, _ in SIGNALS)
    units = {"m:Psum": "MW", "m:Qsum": "Mvar"}

    problems = []
    app.EchoOff()
    try:
        for _, name, case in named:
            case.Activate()
            tf, tc = event_times(case)
            if tf is None or tc is None:
                problems.append(f"{name}: fault / clearance event not found (set T_FAULT / T_CLEAR)")
                continue
            sig, missing = read_signals(app, case)
            if sig is None:
                problems.append(f"{name}: no simulation results")
                continue
            for m in missing:
                problems.append(f"{name}: not in the result file: {m}")
            first = True
            for label, elm, var in SIGNALS:
                if label not in sig:
                    continue
                t, x = sig[label]
                unit = next((u for k, u in units.items() if var.startswith(k)), "p.u.")
                try:
                    txt = fmt(recovery(t, x, tf, tc), unit)
                except Exception as exc:
                    txt = f"ERROR {exc}"
                head = f"{name:{width}s}  t_c {tc:7.3f} s"
                head = head if first else " " * len(head)
                app.PrintPlain(f"  {head}  {label:{lw}s} : {txt}")
                first = False
    finally:
        active = app.GetActiveStudyCase()
        if active is not None:
            active.Deactivate()
        app.EchoOn()
    if problems:
        app.PrintPlain("")
        for p in problems:
            app.PrintWarn(f"  {p}")
    app.PrintPlain("=" * 100)


main()
