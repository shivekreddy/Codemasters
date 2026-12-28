# ==============================================================================
# EON: Reactive Power Capability, create and run the load flow cases
# ==============================================================================
# NBNL RfG compliance verification v2.0, 4.2.8 "Reactive power capability
# simulations"; Netcode elektriciteit Art. 3.19 (PPM). Requirements and case
# tables: netherlands_RfG_reactive_power.yaml. Project: eon_config.yaml.
#
# ELECTRICITY STORAGE MODULE (plant.module: esm), NBNL ESMCVD v2.0: an N-ESM
# meets the PPM requirements (3.1) and 4.2.8 applies to type B, C and D
# (Table 1), in generation AND consumption mode (4.1). Every case and point is
# therefore also run CHARGING (P = -P, same U, same Q requirement and
# footnote; ids C07-CH, study cases "EON CH ..."). Pmax is searched on the
# discharging cases; the charging cases are run at that Pmax and reported.
# The ESM type follows from Pmax only (type D: Pmax >= 60 MW), not from the
# connection voltage.
#
# Method as the DNV reactive power capability memos (e.g. Ridderkerk PV,
# Rev D, Table 4-1): setpoints of the P and Q controllers at the POC and the
# POC voltage per case; results at the POC (P, Q in MW / Mvar and pu of Pmax)
# and at the inverters (Umin, Umax, Imax); a case fulfils the requirement
# when the POC values meet it AND every inverter stays within its terminal
# voltage band (inverter_u_range_pu, e.g. 0.85-1.10 pu) and current limit.
#
# STEP 1, Pmax (plant.pmax_mw: null): the maximum capacity at the POC is the
# HIGHEST Pmax at which every case fulfils the requirement (the dispatch
# raised until a limit is reached, e.g. the inverter terminal voltage in case
# 7). P and Q both scale with Pmax: bisection between pmax_search.min_mw and
# max_mw (default: 5 % of / the installed capacity), run in a scratch case
# "EON Pmax search"; the limiting case and limit are printed. With a value in
# plant.pmax_mw that value is used and checked.
#
# STEP 2, at that Pmax, per case (reference case 00, the RfG case table,
# case 13 once at Q = 0 (no Q requirement; split_case_13: true gives the old
# 13A / 13B), Points 1-4 of the six-point procedure, optional capability
# sweeps) the script
#   * copies the base case into Study Cases\EON_<timestamp>\ with its own
#     operational scenario (a copy of the base case's), so every case can be
#     opened and checked in PowerFactory;
#   * sets P at the POC with the power-frequency controller (ElmSecctrl.psetp)
#     and Q with the station controller (ElmStactrl.qsetp), in the units of
#     the project (kW / MW read from PowerFactory);
#   * sets U at the POC by adjusting the external grid voltage setpoint until
#     the POC busbar is on target;
#   * runs the load flow with the base case's ComLdf settings and the
#     transformer taps as set in the base case (e.g. +2 steps when the LV
#     terminal voltages are too high at nominal tap);
#   * where the case's footnote allows it (Art. 3.19 sub 3 and 7, Art. 3.15
#     sub 9a), reduces P to the highest P that fulfils the requirement;
#   * records U, P, Q at the POC, inverter Umin / Umax / Imax / Smax (and the
#     P and Q of the most loaded inverter), transformer taps (2W and 3W).
# The plant data for the report (inverters, transformers, cables) is read once
# into the manifest ("model").
# The capability sweeps run in one extra case ("EON sweeps").
#
# Output:  <paths.root>\EON Reactive Power\<EON run>\
#            eon_cases.csv          one row per load flow case
#            eon_manifest.json      settings, Pmax, elements, case definitions
# Then: eon_2 (workbook, pass / fail), eon_3 (element loading), eon_4 (report
# figures), eon_5 (report tables and draft text), eon_6 (single line diagrams).
#
# Usage: edit eon_config.yaml in this folder, point a ComPython object at this
# script and run it from PowerFactory. Needs PyYAML in PowerFactory's Python.
# ==============================================================================

import csv
import fnmatch
import json
import math
import os
import sys
from datetime import datetime

import powerfactory

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.modules.pop("eon_common", None)          # always load this folder's copy
import eon_common as ec                      # noqa: E402


# ------------------------------------------------------------------------------
# SETTINGS
# ------------------------------------------------------------------------------
# Station controller Q setpoint sign: +1 = qsetp positive is reactive power
# supplied (lagging) at the POC, -1 = the opposite. None = detected from the
# first load flow with a Q setpoint (if Q comes out mirrored, the sign is
# flipped and reported).
QSETP_SIGN = None

# True = only create the study cases (setpoints written), run no load flow
SETUP_ONLY = False


# ==============================================================================

FIELDS = ["id", "group", "case", "name", "u_target", "p_target", "q_mode",
          "q_target_pu", "mode", "footnote", "p_min_allowed", "converged", "u_poc",
          "p_poc_mw", "q_poc_mvar", "p_setpoint_mw", "q_setpoint_mvar",
          "xnet_usetp", "p_final_pu", "p_reduced", "p_search_steps",
          "unit_imax_pu", "unit_imax_name", "unit_imax_basis", "unit_smax_pu", "unit_smax_name", "unit_smax_p_pu",
          "unit_smax_q_pu", "unit_loading_max_pct", "unit_loading_max_name", "unit_u_min_pu",
          "unit_u_max_pu", "unit_u_min_name", "unit_u_max_name", "n_units",
          "cap_lead_mvar", "cap_lag_mvar", "cap_lead_limit", "cap_lag_limit",
          "taps", "flags"]


_PREFIX = {"G": 1e3, "M": 1.0, "k": 1e-3, "m": 1e-9}


def to_mega(obj, name):
    """Factor from the attribute's unit to MW / Mvar / MVA (projects may be
    set to kW / kvar / kVA): DataObject.GetAttributeUnit. 1.0 if unknown."""
    try:
        unit = (obj.GetAttributeUnit(name) or "").strip()
    except Exception:
        return 1.0
    if not unit:
        return 1.0
    if unit[0] in _PREFIX and len(unit) > 1 and unit[1:].lower() in ("w", "var", "va"):
        return _PREFIX[unit[0]]
    if unit.lower() in ("w", "var", "va"):
        return 1e-6
    return 1.0


def to_kilo(obj, name):
    """Factor from the attribute's current unit to kA (A or kA). 1.0 if unknown."""
    try:
        unit = (obj.GetAttributeUnit(name) or "").strip()
    except Exception:
        return 1.0
    return 1e-3 if unit == "A" else 1.0


def attr(obj, name, default=None):
    try:
        v = obj.GetAttribute(name)
        return default if v is None else v
    except Exception:
        return default


def tap_positions(app):
    """{transformer: tap position} of every in-service ElmTr2 / ElmTr3 after the
    load flow (OLTC included; ElmTr3: the HV winding tap)."""
    taps = {}
    for cls, a in (("ElmTr2", "nntap"), ("ElmTr3", "n3tap_h")):
        for t in app.GetCalcRelevantObjects(f"*.{cls}") or []:
            if not getattr(t, "outserv", 0):
                taps[t.loc_name] = attr(t, "c:" + a, getattr(t, a, None))
    return taps


def _terminal_kv(obj, cub="bus1"):
    """Nominal voltage [kV] of the terminal at a cubicle of obj, or None."""
    try:
        return float(getattr(getattr(obj, cub), "cterm").uknom)
    except Exception:
        return None


def model_summary(app, patterns=None):
    """
    Plant data for the report (model description): generating units (number of
    inverters = sum of ngnum, rating, nominal voltage, rated current),
    transformers (2W / 3W, type, rating, tap) and cables / lines (number and
    length, LV below 1 kV and MV / HV). Read from the active study case.
    """
    units = ec.generating_units(app, patterns)
    inv, kinds = 0, {}
    for g in units:
        n = int(getattr(g, "ngnum", 1) or 1)
        inv += n
        try:
            s = float(getattr(g, "sgn")) * to_mega(g, "sgn")
        except Exception:
            s = None
        u = _terminal_kv(g)
        typ = getattr(g, "typ_id", None)
        key = (typ.loc_name if typ else g.GetClassName(), s, u)
        kinds[key] = kinds.get(key, 0) + n
    inverters = []
    for (typ, s, u), n in sorted(kinds.items(), key=lambda x: -x[1]):
        i_a = (s / (math.sqrt(3) * u) * 1000.0) if s and u else None
        inverters.append({"type": typ, "count": n, "s_mva": s, "u_kv": u, "i_a": i_a})
    trafos = []
    for cls in ("ElmTr2", "ElmTr3"):
        for t in app.GetCalcRelevantObjects(f"*.{cls}") or []:
            if getattr(t, "outserv", 0):
                continue
            typ = getattr(t, "typ_id", None)
            if cls == "ElmTr2":
                s = getattr(typ, "strn", None) if typ else None
                uu = [getattr(typ, "utrn_h", None), getattr(typ, "utrn_l", None)] if typ else []
            else:
                s = getattr(typ, "strn3_h", None) if typ else None
                uu = ([getattr(typ, "utrn3_h", None), getattr(typ, "utrn3_m", None),
                       getattr(typ, "utrn3_l", None)] if typ else [])
            trafos.append({"name": t.loc_name, "class": cls,
                           "type": typ.loc_name if typ else "",
                           "s_mva": s, "u_kv": [x for x in uu if x is not None]})
    lines = {"LV": [0, 0.0], "MV/HV": [0, 0.0]}
    for ln in app.GetCalcRelevantObjects("*.ElmLne") or []:
        if getattr(ln, "outserv", 0):
            continue
        u = _terminal_kv(ln)
        key = "LV" if u is not None and u < 1.0 else "MV/HV"
        lines[key][0] += 1
        lines[key][1] += float(getattr(ln, "dline", 0.0) or 0.0)
    return {"n_unit_objects": len(units), "n_inverters": inv, "inverters": inverters,
            "installed_mva": sum((x["s_mva"] or 0.0) * x["count"] for x in inverters),
            "transformers": trafos,
            "lines": {k: {"count": n, "length_km": L} for k, (n, L) in lines.items()}}


class Plant:
    """The PowerFactory objects and the load flow loop of one run."""

    def __init__(self, app, cfg):
        el, self.app, self.cfg = cfg["elements"], app, cfg
        self.rp = cfg["reactive_power"]
        pm = cfg["plant"].get("pmax_mw")
        self.pmax = float(pm) if pm not in (None, "", 0) else None   # None: searched
        self.poc_bb = ec.find_element(app, "ElmTerm", el["poc_busbar"])
        self.poc_brk = ec.find_element(app, "ElmCoup", el["poc_breaker"])
        self.xnet = ec.find_element(app, "ElmXnet", el["external_grid"])
        self.sc = ec.find_element(app, "ElmStactrl", el["station_ctrl"])
        self.pfc = ec.find_element(app, "ElmSecctrl", el["pfc_ctrl"])
        self.patterns = el.get("inverters")
        self.orientation = None          # +1: bus1 P is export positive, -1: load oriented
        # unit factors (MW / Mvar) of the setpoints and the POC results
        self.f_psetp = to_mega(self.pfc, "psetp")
        self.f_qsetp = to_mega(self.sc, "qsetp")
        self.f_p = to_mega(self.poc_brk, "m:Psum:bus1")
        self.f_q = to_mega(self.poc_brk, "m:Qsum:bus1")
        self.qsign = QSETP_SIGN            # None: detected from the first load flow
        self.notes = []
        self.u_band = [float(x) for x in self.rp.get("inverter_u_range_pu", [0.85, 1.10])]
        self.imax = float(self.rp.get("inverter_imax_pu", 1.0))

    def ldf(self):
        return self.app.GetFromStudyCase("ComLdf")

    def solve(self, u_target):
        """Load flow with the external grid setpoint adjusted until U at the POC is on target."""
        ldf = self.ldf()
        tol, n_max = float(self.rp.get("u_tol_pu", 0.001)), int(self.rp.get("u_max_iter", 15))
        for k in range(n_max):
            if ldf.Execute():
                return False, k + 1
            u = attr(self.poc_bb, "m:u")
            if u is None:
                return False, k + 1
            if abs(u - u_target) <= tol:
                return True, k + 1
            self.xnet.usetp = float(self.xnet.usetp) + (u_target - u)
        return abs(attr(self.poc_bb, "m:u", 0.0) - u_target) <= tol, n_max

    def run_point(self, case, p_pu):
        """One load flow at P = p_pu x Pmax and the case's Q target; the recorded values."""
        r = self._run_point(case, p_pu)
        if self.qsign is None and r.get("converged") and r.get("q_poc_mvar") is not None:
            qt = case["q_target"] * self.pmax
            if abs(qt) > 1e-6 and abs(r["q_poc_mvar"]) > 0.2 * abs(qt):
                if (r["q_poc_mvar"] > 0) != (qt > 0):
                    self.qsign = -1
                    self.notes.append("Station controller Q sign detected: qsetp positive = "
                                      "reactive power ABSORBED at the POC (qsetp written x -1)")
                    self.app.PrintPlain("    " + self.notes[-1])
                    r = self._run_point(case, p_pu)
                else:
                    self.qsign = 1
                    self.notes.append("Station controller Q sign detected: qsetp positive = "
                                      "reactive power supplied at the POC")
                    self.app.PrintPlain("    " + self.notes[-1])
        return r

    def _run_point(self, case, p_pu):
        self.pfc.psetp = p_pu * self.pmax / self.f_psetp
        self.sc.qsetp = (self.qsign or 1) * case["q_target"] * self.pmax / self.f_qsetp
        ok, n_it = self.solve(case["u"])
        r = {"converged": ok, "u_iter": n_it, "p_setpoint_mw": p_pu * self.pmax,
             "q_setpoint_mvar": case["q_target"] * self.pmax,
             "xnet_usetp": float(self.xnet.usetp), "p_final_pu": p_pu}
        if not ok:
            return r
        p1 = attr(self.poc_brk, "m:Psum:bus1", 0.0) * self.f_p
        q1 = attr(self.poc_brk, "m:Qsum:bus1", 0.0) * self.f_q
        if self.orientation is None and p_pu >= 0.5 and abs(p1) > 0.1 * p_pu * self.pmax:
            self.orientation = 1 if p1 > 0 else -1
        s = self.orientation or 1
        r.update(u_poc=attr(self.poc_bb, "m:u"), p_poc_mw=s * p1, q_poc_mvar=s * q1)
        units = ec.generating_units(self.app, self.patterns)
        load = [(attr(g, "c:loading", 0.0), g.loc_name) for g in units]
        bb = self.rp.get("inverter_u_busbars")
        if bb:
            # voltage checked at these LV busbars (e.g. the station busbars
            # "ZVK*") instead of at the inverter terminals
            pats = [bb] if isinstance(bb, str) else list(bb)
            terms = [t for t in self.app.GetCalcRelevantObjects("*.ElmTerm") or []
                     if any(fnmatch.fnmatchcase(t.loc_name.lower(), str(p).lower()) for p in pats)]
            uu = [(attr(t, "m:u"), t.loc_name) for t in terms]
        else:
            uu = [(attr(g, "m:u1:bus1", attr(g, "m:u:bus1")), g.loc_name) for g in units]
        uu = [x for x in uu if x[0] is not None]
        r["n_units"] = len(units)
        if load:
            # c:loading of a static generator is its apparent power loading
            # (S / Sr), kept for reference; NOT the current (see below)
            r["unit_loading_max_pct"], r["unit_loading_max_name"] = max(load)
        # apparent power per unit against its rating in the model (sgn x ngnum),
        # and the current against the rated current Ir = Sr / (sqrt(3) x Un):
        # m:I:bus1 / Ir, else S / U (I = S / U in pu); at a terminal voltage
        # below 1.0 pu the current is above the apparent power loading
        ss, ii = [], []
        for g in units:
            try:
                sn = (float(getattr(g, "sgn")) * to_mega(g, "sgn")
                      * float(getattr(g, "ngnum", 1) or 1))
            except Exception:
                continue
            pg = attr(g, "m:Psum:bus1")
            qg = attr(g, "m:Qsum:bus1")
            if sn > 0 and pg is not None and qg is not None:
                pp = pg * to_mega(g, "m:Psum:bus1") / sn
                qq = qg * to_mega(g, "m:Qsum:bus1") / sn
                ss.append((math.hypot(pp, qq), g.loc_name, pp, qq))
                i_ka, un = attr(g, "m:I:bus1"), _terminal_kv(g)
                ug = attr(g, "m:u1:bus1", attr(g, "m:u:bus1"))
                if i_ka is not None and un:
                    ii.append((float(i_ka) * to_kilo(g, "m:I:bus1")
                               / (sn / (math.sqrt(3) * un)), g.loc_name, "m:I:bus1 / Ir"))
                elif ug:
                    ii.append((math.hypot(pp, qq) / float(ug), g.loc_name, "S / U"))
        if ii:
            r["unit_imax_pu"], r["unit_imax_name"], r["unit_imax_basis"] = max(ii)
        elif load:
            # no rating in the model: apparent power loading as before (flagged)
            r["unit_imax_pu"] = r["unit_loading_max_pct"] / 100.0
            r["unit_imax_name"] = r["unit_loading_max_name"]
            r["unit_imax_basis"] = "c:loading (S / Sr, not the current)"
        if ss:
            # the most loaded unit; its P and Q [pu of its rating] for the
            # inverter PQ diagram (eon_4)
            (r["unit_smax_pu"], r["unit_smax_name"],
             r["unit_smax_p_pu"], r["unit_smax_q_pu"]) = max(ss)
        if uu:
            r["unit_u_min_pu"], r["unit_u_min_name"] = min(uu)
            r["unit_u_max_pu"], r["unit_u_max_name"] = max(uu)
        r["taps"] = json.dumps(tap_positions(self.app))
        return r

    def acceptable(self, case, r):
        """Converged, POC voltage on target, the P asked delivered, Q requirement
        met, every inverter terminal voltage within the inverter band and no
        inverter current above its limit (used by the P search and the Pmax
        search; as the "requirement fulfilled" of the DNV memos)."""
        if not r.get("converged") or r.get("p_poc_mw") is None:
            return False
        if abs(r["u_poc"] - case["u"]) > 2 * float(self.rp.get("u_tol_pu", 0.001)):
            return False
        ptol = float(self.rp.get("p_tol_frac_pmax", 0.001)) * self.pmax
        if abs(r["p_poc_mw"] - r["p_final_pu"] * self.pmax) > ptol:
            return False                     # P must follow the setpoint (both ways)
        tol = float(self.rp.get("q_tol_mvar", 0.01))   # one-sided, solver accuracy
        q, mode = r["q_poc_mvar"], case["q_mode"]
        if mode == "max_lagging":
            q_ok = q >= case["q_target"] * self.pmax - tol
        elif mode == "max_leading":
            q_ok = q <= case["q_target"] * self.pmax + tol
        elif mode == "min_0.2_lagging":
            q_ok = q >= 0.2 * self.pmax - tol
        elif mode in ("zero",):
            q_ok = abs(q) <= tol
        elif mode == "small":
            q_ok = abs(q) <= 0.1 * self.pmax
        else:
            q_ok = True                              # none / none_lagging: no requirement
        return q_ok and not self.inverter_violation(r)

    def inverter_violation(self, r):
        """Text of the first inverter limit exceeded, or None."""
        # terminal voltage compared at inverter_u_decimals (3: 1.1004 passes,
        # 1.1006 fails; 2: as reported in the memos, anything shown as 1.10 passes)
        eps = 0.5 * 10 ** -int(self.rp.get("inverter_u_decimals", 3))
        lo, hi = self.u_band
        if r.get("unit_u_max_pu") is not None and r["unit_u_max_pu"] > hi + eps:
            return f"inverter Umax {r['unit_u_max_pu']:.3f} pu > {hi:g} ({r.get('unit_u_max_name')})"
        if r.get("unit_u_min_pu") is not None and r["unit_u_min_pu"] < lo - eps:
            return f"inverter Umin {r['unit_u_min_pu']:.3f} pu < {lo:g} ({r.get('unit_u_min_name')})"
        if r.get("unit_imax_pu") is not None and r["unit_imax_pu"] > self.imax + 1e-6:
            return (f"inverter Imax {r['unit_imax_pu']:.3f} pu > {self.imax:g} "
                    f"({r.get('unit_imax_name') or r.get('unit_loading_max_name')})")
        smax = float(self.rp.get("inverter_smax_pu", 1.0))
        if r.get("unit_smax_pu") is not None and r["unit_smax_pu"] > smax + 1e-6:
            return f"inverter Smax {r['unit_smax_pu']:.3f} pu > {smax:g} ({r.get('unit_smax_name')})"
        return None

    def limit_reached(self, case, p_pu, r):
        """Short name of the first limit reached at this point, or None:
        Umax / Umin / Imax / Smax at the inverters, P not held, U not reached."""
        if not r.get("converged") or r.get("p_poc_mw") is None:
            return "not converged"
        if abs(r["u_poc"] - case["u"]) > 2 * float(self.rp.get("u_tol_pu", 0.001)):
            return "U at the POC not reached"
        if abs(r["p_poc_mw"] - p_pu * self.pmax) > float(self.rp.get("p_tol_frac_pmax", 0.001)) * self.pmax:
            return "P not held"
        v = self.inverter_violation(r)
        if v:
            return v.split()[1]                      # "inverter Umax ..." -> "Umax"
        return None

    def capability(self, case, p_pu, sign):
        """
        Highest Q in one direction (sign +1 lagging, -1 leading) at the case
        voltage and P = p_pu, with every inverter limit held: bisection on the
        Q requested, from 0 to sweep_q_request x Pmax, capability_iter steps.
        Returns (Q reached [Mvar] or None, what stops it, results there).
        """
        qmax = float(self.rp.get("sweep_q_request", 0.60))
        trial = lambda q: self.run_point(dict(case, q_target=sign * q), p_pu)
        r = trial(qmax)
        lim = self.limit_reached(case, p_pu, r)
        if lim is None:
            return r["q_poc_mvar"], "Q limit of the plant / request", r
        lo, hi, best, stop = 0.0, qmax, None, lim
        for _ in range(int(self.rp.get("capability_iter", 7))):
            mid = 0.5 * (lo + hi)
            r = trial(mid)
            lim = self.limit_reached(case, p_pu, r)
            if lim is None:
                lo, best = mid, r
            else:
                hi, stop = mid, lim
        if best is None:
            r0 = trial(0.0)
            if self.limit_reached(case, p_pu, r0) is None:
                best = r0
        return (best["q_poc_mvar"] if best else None), stop, best

    def case_capability(self, case, r):
        """Q range reachable at the case point (U and the P reached), inverter
        limits held; added to r. The case is then run again at its result."""
        p_pu = r["p_final_pu"]
        for sign, key in ((-1, "lead"), (1, "lag")):
            q, stop, _ = self.capability(case, p_pu, sign)
            r[f"cap_{key}_mvar"], r[f"cap_{key}_limit"] = q, stop
        r.update({k: v for k, v in self.run_point(case, p_pu).items()
                  if k not in ("p_final_pu",)})
        return r

    def sweep_capability(self, case, sign, q_req, rfg_cases):
        """
        Capability at one sweep point, as drawn in the report figures. U-Q sweep
        (P = Pmax): where the Q reached at full P falls short of the required Q
        q_req [pu of Pmax] and an RfG case at that voltage allows a P reduction
        (footnote), P is reduced to the highest P that meets q_req (as the
        cases) and the capability is taken there. Returns (stop reason, results).
        """
        q, stop, r = self.capability(case, case["p"], sign)
        if case["group"] != "sweep_uq" or q_req is None:
            return stop, r
        tol = float(self.rp.get("q_tol_mvar", 0.01))
        if q is not None and abs(q) >= q_req * self.pmax - tol:
            return stop, r
        cand = [c for c in rfg_cases if c["p"] >= 0.99 and c["p_reduction_allowed"]
                and (c["q_target"] > 0) == (sign > 0) and abs(c["q_target"]) > 1e-9]
        if not cand:
            return stop, r
        near = min(cand, key=lambda c: abs(c["u"] - case["u"]))
        floor = near["p_min"] if near["p_min"] is not None else float(self.rp.get("p_search_min", 0.5))
        c2 = dict(case, q_mode="max_lagging" if sign > 0 else "max_leading",
                  q_target=sign * q_req, footnote=near["footnote"],
                  p_reduction_allowed=True, p_min=floor)
        rr = self.run_case(c2)
        if not self.acceptable(c2, rr):
            return stop, r
        p_red = rr["p_final_pu"]
        q2, stop2, r2 = self.capability(case, p_red, sign)
        if r2 is None:
            return stop, r
        r2["p_final_pu"] = p_red
        return f"{stop2}; P reduced to {p_red * 100:.1f} % (footnote {near['footnote']})", r2

    def max_q_full_p(self, case):
        """Case 11 at its P (no reduction): bisection on the lagging Q
        requested between 0.20 Pmax and the case Q target for the highest Q
        with no limit reached. Returns (results, load flows, flag text)."""
        p = case["p"]
        q_lo, q_hi = 0.2, abs(case["q_target"])
        trial = lambda q: self.run_point(dict(case, q_target=q), p)
        r_lo, steps = trial(q_lo), 1
        if self.limit_reached(case, p, r_lo) is not None:
            return r_lo, steps, (f"Q 0.20 Pmax not reached at {p * 100:.0f} % P "
                                 f"({self.limit_reached(case, p, r_lo)})")
        best_q = q_lo
        for _ in range(int(self.rp.get("p_search_iter", 8)) + 2):
            mid = 0.5 * (q_lo + q_hi)
            r_mid = trial(mid)
            steps += 1
            if self.limit_reached(case, p, r_mid) is None:
                q_lo = best_q = mid
            else:
                q_hi = mid
        r = trial(best_q)                             # leave the case at the result
        steps += 1
        r["p_final_pu"] = p
        return r, steps, (f"Q limited to {r.get('q_poc_mvar', 0.0):.3f} Mvar "
                          f"({best_q:.3f} Pmax) at {p * 100:.0f} % P, no P reduction "
                          f"(required >= 0.20 Pmax)")

    def reduce_p_footnote2(self, case):
        """Case 11 when Q at 100 % P stays below 0.20 Pmax: footnote 2 (Art.
        3.19 sub 3, P reduced as much as technically necessary, no floor).
        Bisection on |P| between 0 and the case P for the highest P at which
        Q = 0.20 Pmax is delivered with every converter within its limits
        (S, I, terminal voltage). Returns (results, load flows, flag text)."""
        c2 = dict(case, q_mode="max_lagging", q_target=0.2)
        lo, hi = 0.0, case["p"]
        r_lo, steps = self.run_point(c2, lo), 1
        if not self.acceptable(c2, r_lo):
            return r_lo, steps, ("Q 0.20 Pmax not reached even at P 0 (footnote 2)")
        best = lo
        for _ in range(max(int(self.rp.get("p_search_iter", 8)), 10)):
            mid = 0.5 * (lo + hi)
            r_mid = self.run_point(c2, mid)
            steps += 1
            if self.acceptable(c2, r_mid):
                lo = best = mid
            else:
                hi = mid
        r = self.run_point(c2, best)                  # leave the case at the result
        steps += 1
        flag = f"P reduced to {best * 100:.1f} % Pmax at Q 0.20 Pmax (footnote 2)"
        if abs(best) < 0.5:
            flag += " WARNING: |P| below 50 % Pmax"
            getattr(self.app, "PrintWarn", self.app.PrintPlain)(f"    {case['id']}: {flag}")
        return r, steps, flag

    def run_case(self, case):
        """
        One case. With a footnote that allows a P reduction: if the case does
        not pass at its P, bisection between the lowest allowed P and the
        case P for the highest P that passes; the case is left at that P.
        """
        r = self.run_point(case, case["p"])
        flags, steps = [], 0
        if case["q_mode"] == "min_0.2_lagging" and not case["p_reduction_allowed"]:
            # case11_full_p: P at 100 % first, with the highest lagging Q between
            # 0.20 Pmax and the profile Q at which no converter limit is reached
            q_flag = None
            if self.limit_reached(case, case["p"], r) is not None:
                r, steps, q_flag = self.max_q_full_p(case)
            elif (r.get("converged") and r.get("q_poc_mvar") is not None
                  and r["q_poc_mvar"] < case["q_target"] * self.pmax
                  - float(self.rp.get("q_tol_mvar", 0.01))):
                # Q held below the request by the plant itself (no limit reached)
                q_flag = (f"Q limited to {r['q_poc_mvar']:.3f} Mvar "
                          f"({r['q_poc_mvar'] / self.pmax:.3f} Pmax) at {case['p'] * 100:.0f} % P, "
                          "no P reduction (required >= 0.20 Pmax)")
            if not self.acceptable(case, r):
                # Q < 0.20 Pmax at 100 % P: footnote 2, |P| reduced until Q = 0.20 Pmax
                r, n, fn_flag = self.reduce_p_footnote2(case)
                steps += n
                flags.append(fn_flag)
            elif q_flag:
                flags.append(q_flag)
        if case["p_reduction_allowed"] and not self.acceptable(case, r):
            sgn = -1.0 if case["p"] < 0 else 1.0          # charging: P negative, |P| reduced
            lo = (case["p_min"] if case["p_min"] is not None
                  else sgn * float(self.rp.get("p_search_min", 0.5)))
            hi, best = case["p"], None
            r_lo = self.run_point(case, lo)
            steps += 1
            if self.acceptable(case, r_lo):
                best = (lo, r_lo)
                for _ in range(int(self.rp.get("p_search_iter", 8))):
                    mid = 0.5 * (lo + hi)
                    r_mid = self.run_point(case, mid)
                    steps += 1
                    if self.acceptable(case, r_mid):
                        lo, best = mid, (mid, r_mid)
                    else:
                        hi = mid
                r = self.run_point(case, best[0])         # leave the case at the result
                steps += 1
                flags.append(f"P reduced to {best[0] * 100:.1f} % Pmax (footnote {case['footnote']})")
                # (charging: e.g. -96.5 % Pmax, |P| reduced)
            else:
                r = r_lo
                flags.append(f"requirement not met even at the lowest P tried "
                             f"({lo * 100:.1f} % Pmax)")
        r["p_reduced"] = abs(r["p_final_pu"]) < abs(case["p"]) - 1e-9
        r["p_search_steps"] = steps
        if not r.get("converged"):
            flags.append("load flow did not converge / POC voltage not reached")
        r["flags"] = " | ".join(flags)
        return r


    def check_controls(self, p_ref, say, charging=False):
        """
        Before any case: the generating units are found and their results
        read, and P at the POC follows the power-frequency controller setpoint
        (load flow "Active Power Control: According to Secondary Control").
        Two load flows at U 1.0 pu, Q 0: P = 50 % and 25 % of p_ref.
        """
        units = ec.generating_units(self.app, self.patterns)
        if not units:
            found = ec.all_generating_units(self.app)
            names = ", ".join(sorted(u.loc_name for u in found)[:15])
            raise RuntimeError(
                "No in-service generating units (ElmGenstat / ElmPvsys / ElmSym) found"
                + (f" matching elements.inverters {self.patterns!r}" if self.patterns else "")
                + f". In the model: {len(found)} unit(s)"
                + (f", e.g. {names}" if names else "")
                + ". Set elements.inverters to null (all units) or to names / patterns "
                  "of these, e.g. [\"TS1-A*\"].")
        say(f"    Check: {len(units)} generating unit(s) found "
            f"({', '.join(sorted({u.GetClassName() for u in units}))})")
        probe = {"u": 1.0, "q_target": 0.0}
        save = self.pmax
        self.pmax = p_ref
        try:
            r1 = self._run_point(probe, 0.5)
            r2 = self._run_point(probe, 0.25)
        finally:
            self.pmax = save
        if not (r1.get("converged") and r2.get("converged")):
            raise RuntimeError("Check load flows (U 1.0 pu, Q 0, P 50 % / 25 % of "
                               f"{p_ref:.3f} MW) did not converge.")
        dset = 0.25 * p_ref
        dp = r1["p_poc_mw"] - r2["p_poc_mw"]
        say(f"    Check: P setpoint {0.5 * p_ref:.3f} / {0.25 * p_ref:.3f} MW -> P at the POC "
            f"{r1['p_poc_mw']:.3f} / {r2['p_poc_mw']:.3f} MW")
        if abs(dp - dset) > 0.1 * dset:
            raise RuntimeError(
                f"P at the POC does not follow the P setpoint of the power-frequency "
                f"controller '{self.pfc.loc_name}' (setpoint {0.5 * p_ref:.3f} -> "
                f"{0.25 * p_ref:.3f} MW, P at the POC {r1['p_poc_mw']:.3f} -> "
                f"{r2['p_poc_mw']:.3f} MW). In the base case's load flow command set "
                "'Active Power Control: According to Secondary Control' and check that the "
                "power-frequency controller holds the inverters (elements.pfc_ctrl).")
        if charging:
            # ESM: P at the POC must also follow a NEGATIVE setpoint (charging)
            self.pmax = p_ref
            try:
                r3 = self._run_point(probe, -0.25)
            finally:
                self.pmax = save
            ok3 = r3.get("converged") and r3.get("p_poc_mw") is not None
            say(f"    Check: charging, P setpoint {-0.25 * p_ref:.3f} MW -> P at the POC "
                + (f"{r3['p_poc_mw']:.3f} MW" if ok3 else "not converged"))
            if not ok3 or abs(r3["p_poc_mw"] + 0.25 * p_ref) > 0.1 * dset:
                raise RuntimeError(
                    "Charging: P at the POC does not follow a negative P setpoint of "
                    f"'{self.pfc.loc_name}' ({-0.25 * p_ref:.3f} MW). Allow negative active "
                    "power for the storage units (P limits / capability of the static "
                    "generators) or set reactive_power.charging: false in eon_config.yaml.")
        if self.rp.get("inverter_u_busbars") and r1.get("unit_u_max_pu") is None:
            raise RuntimeError(f"No busbar matches inverter_u_busbars "
                               f"{self.rp.get('inverter_u_busbars')!r}.")
        if self.rp.get("inverter_u_busbars"):
            say(f"    Check: voltage limit checked at the busbars "
                f"{self.rp.get('inverter_u_busbars')!r}, NOT at the inverter terminals")
        if r1.get("unit_u_max_pu") is None or r1.get("unit_imax_pu") is None:
            raise RuntimeError(
                "The generating unit results (terminal voltage m:u1:bus1 / m:u:bus1, current "
                "m:I:bus1 or loading c:loading) could not be read: the inverter limits cannot be checked. "
                "Check elements.inverters in eon_config.yaml.")
        say(f"    Check: inverter terminal voltage {r1['unit_u_min_pu']:.3f}-"
            f"{r1['unit_u_max_pu']:.3f} pu, Imax {r1['unit_imax_pu']:.2f} pu at "
            f"{0.5 * p_ref:.3f} MW: results read")
        # The highest and lowest PCC voltage of the cases at almost no P and Q:
        # if the inverter terminals are already outside their band, no Pmax
        # can pass (transformer ratio / tap position, e.g. 23/0.42 kV at
        # nominal tap with 0.4 kV inverters: 1.10 pu at the PCC -> 1.155 pu)
        self.pmax = p_ref
        try:
            for u_pcc in (1.10, 0.85):
                rr = self._run_point({"u": u_pcc, "q_target": 0.0}, 0.01)
                if not rr.get("converged") or rr.get("unit_u_max_pu") is None:
                    continue
                v = self.inverter_violation(dict(rr, unit_imax_pu=None))
                say(f"    Check: PCC {u_pcc:.2f} pu, P ~0, Q 0 -> inverter terminal voltage "
                    f"{rr['unit_u_min_pu']:.3f}-{rr['unit_u_max_pu']:.3f} pu")
                if v:
                    raise RuntimeError(
                        f"At a PCC voltage of {u_pcc:.2f} pu with almost no P and Q, {v}: "
                        "no Pmax can pass the cases at this voltage. The transformer taps put "
                        "the inverter terminals outside their band (e.g. a 23/0.42 kV "
                        "transformer at nominal tap with 0.4 kV inverters). Set the taps in "
                        "the base case or in eon_config.yaml (elements.tap_positions), e.g. "
                        "two positions above nominal as in the Ridderkerk memo.")
        finally:
            self.pmax = save

    def apply_taps(self, say=None):
        """elements.tap_positions {transformer name or pattern: tap position}:
        written into the active case (its scenario). Returns the transformers set."""
        tp = self.cfg["elements"].get("tap_positions") or {}
        done = []
        for pat, pos in tp.items():
            hits = [t for cls in ("ElmTr2", "ElmTr3")
                    for t in self.app.GetCalcRelevantObjects(f"*.{cls}") or []
                    if fnmatch.fnmatchcase(t.loc_name.lower(), str(pat).lower())]
            if not hits:
                raise RuntimeError(f"elements.tap_positions: no transformer matches '{pat}'.")
            for t in hits:
                val = pos
                if isinstance(pos, str) and pos.strip()[:1] in "+-":
                    # relative to the neutral tap of the type (TypTr2.nntap0 / TypTr3.n3tp0_h)
                    typ = getattr(t, "typ_id", None)
                    neutral = getattr(typ, "nntap0" if t.GetClassName() == "ElmTr2"
                                      else "n3tp0_h", None) if typ is not None else None
                    if neutral is None:
                        raise RuntimeError(f"tap_positions '{pat}': neutral tap of "
                                           f"{t.loc_name} not found; give an absolute position.")
                    val = int(neutral) + int(pos)
                if t.GetClassName() == "ElmTr2":
                    t.nntap = int(val)
                else:
                    t.n3tap_h = int(val)
                done.append(f"{t.loc_name} = {int(val)}")
        if done and say:
            say("    Taps set: " + ", ".join(done))
        return done

    def unit_rating_mw(self):
        """Installed capacity: plant.installed_mw, else the sum of the in-service
        generating unit ratings (sgn x ngnum) converted to MVA, or None."""
        inst = self.cfg["plant"].get("installed_mw")
        if inst:
            return float(inst)
        tot = 0.0
        for g in ec.generating_units(self.app, self.patterns):
            try:
                tot += (float(getattr(g, "sgn")) * to_mega(g, "sgn")
                        * float(getattr(g, "ngnum", 1) or 1))
            except Exception:
                return None
        return tot or None

    def rfg_passes(self, rfg_cases, pmax):
        """(True, None) if every RfG case passes at this Pmax, else (False, why)."""
        self.pmax = pmax
        for case in rfg_cases:
            r = self.run_case(case)
            if not self.acceptable(case, r):
                why = (f"{case['id']} (U {case['u']:.3f}, P {case['p'] * 100:.0f} %, "
                       f"{case['q_mode']})")
                if r.get("converged") and r.get("p_poc_mw") is not None:
                    v = self.inverter_violation(r)
                    why += (f": {v}" if v else
                            f": P {r['p_poc_mw']:.3f} MW (set {r['p_final_pu'] * pmax:.3f}), "
                            f"Q {r['q_poc_mvar']:.3f} Mvar (required "
                            + (f">= {0.2 * pmax:+.3f}" if case["q_mode"] == "min_0.2_lagging"
                               else f"{case['q_target'] * pmax:+.3f}")
                            + f"), U {r['u_poc']:.4f} pu")
                else:
                    why += ": load flow not converged"
                return False, why
        return True, None

    def search_pmax(self, rfg_cases, say):
        """
        Highest Pmax at which every RfG case passes (as the DNV memos: the
        dispatch raised until a limit is reached, e.g. the inverter terminal
        voltage in case 7). Upper bound: pmax_search.max_mw, else the
        installed capacity. Lower bound: pmax_search.min_mw, else 5 % of the
        upper bound, halved until it passes (down to 1 % of the upper bound).
        Bisection to tol_mw (default 0.01 MW), then a scan of scan_above_mw
        (default 2 MW) above the result in steps of scan_step_mw (0.25 MW)
        for a higher Pmax that passes (pass / fail not monotonic, e.g. taps).
        The bracket (last pass, first fail) is kept in self.bracket; the last
        pass is Pmax.
        """
        ps = self.cfg.get("pmax_search") or {}
        # discharging RfG cases only: the reference case 00 is not an RfG case,
        # and the charging cases are run at the Pmax found (not searched)
        rfg_cases = [c for c in rfg_cases if c["id"] != ec.REFERENCE_ID
                     and ec.mode_of(c) == "discharging"]
        hi = ps.get("max_mw") or self.unit_rating_mw()
        if not hi:
            raise RuntimeError("Upper bound for the Pmax search unknown: set "
                               "pmax_search.max_mw or plant.installed_mw in eon_config.yaml.")
        hi = float(hi)
        lo = float(ps.get("min_mw") or 0.05 * hi)
        tol = float(ps.get("tol_mw") or 0.01)
        self.search_tol, self.search_hi = tol, hi
        log = []

        def trial(pm):
            ok, why = self.rfg_passes(rfg_cases, pm)
            log.append((pm, ok, why))
            say(f"    Pmax {pm:10.4f} MW : {'pass' if ok else 'FAIL at ' + why}")
            return ok, why

        ok, why = trial(hi)
        if ok:
            self.bracket = (hi, None)
            return hi, None, log, "the upper bound of the search passes (installed capacity / pmax_search.max_mw)"
        limiting = why
        floor = 0.01 * hi                    # lowest lower bound tried: 1 % of the upper
        ok, why_lo = trial(lo)
        while not ok and lo / 2.0 >= floor - 1e-12 and not ps.get("min_mw"):
            hi, limiting, lo = lo, why_lo, lo / 2.0
            ok, why_lo = trial(lo)
        if not ok:
            raise RuntimeError(f"The RfG cases fail even at Pmax = {lo:.4f} MW "
                               f"({why_lo}). Check the model (taps, setpoints) or "
                               f"lower pmax_search.min_mw.")
        def bisect(lo, hi, limiting):
            while hi - lo > tol:
                mid = 0.5 * (lo + hi)
                ok, why = trial(mid)
                if ok:
                    lo = mid
                else:
                    hi, limiting = mid, why
            return lo, hi, limiting

        lo, hi, limiting = bisect(lo, hi, limiting)
        # Scan above the result: bisection assumes that every Pmax below the
        # limit passes. With discrete taps (OLTC steps) or a load flow that
        # just misses, a Pmax can fail while a higher one passes (e.g. 408.0
        # fails, 409.0 passes). Pmax + scan_step ... + scan_above are tried; a
        # higher pass is refined by bisection up to the next failing value.
        scan = float(ps.get("scan_above_mw", 2.0) or 0.0)
        step = float(ps.get("scan_step_mw") or 0.25)
        top = self.search_hi
        if scan > 0:
            say(f"    Scan above {lo:.4f} MW (step {step:g} MW, up to +{scan:g} MW)")
            k = 1
            while k * step <= scan + 1e-9 and lo + k * step < top:
                trial(lo + k * step)
                k += 1
            best = max(p for p, ok, _ in log if ok)
            if best > lo + 1e-9:
                fails = [(p, w) for p, ok, w in log if not ok and p > best]
                hi2, lim2 = min(fails) if fails else (top, limiting)
                say(f"    A higher Pmax passes ({best:.4f} MW): refined up to {hi2:.4f} MW")
                lo, hi, limiting = bisect(best, hi2, lim2)
        below = sorted(p for p, ok, _ in log if not ok and p < lo)
        self.non_monotonic = below
        if below:
            say(f"    NOTE: Pmax {', '.join(f'{p:.4f}' for p in below)} MW failed although "
                f"{lo:.4f} MW passes: pass / fail is not monotonic near the limit (taps, "
                "convergence). Check these in the 'Pmax search' sheet of eon_2.")
        self.bracket = (lo, hi)
        return lo, limiting, log, None


def row_for(case, r):
    row = {"id": case["id"], "group": case["group"], "case": case.get("case"),
           "name": case["name"], "u_target": case["u"], "p_target": case["p"],
           "q_mode": case["q_mode"], "q_target_pu": case["q_target"], "mode": ec.mode_of(case),
           "footnote": case["footnote"], "p_min_allowed": case["p_min"]}
    row.update({k: r.get(k) for k in FIELDS if k not in row})
    return row


def main():
    app = powerfactory.GetApplication()
    with ec.pf_session(app):
        try:
            _run(app)
        except Exception as exc:
            app.PrintError(f"EON reactive power cases aborted: {exc}")
            raise


def _run(app):
    app.PrintPlain("=" * 72)
    app.PrintPlain("  EON: reactive power capability (load flow cases)")
    app.PrintPlain("=" * 72)
    cfg, req, table = ec.load_config(__file__)
    cases = ec.case_list(cfg, req, table)
    pl = Plant(app, cfg)
    n_rfg = sum(c["group"] == "rfg" for c in cases)
    n_six = sum(c["group"] == "six" for c in cases)
    n_sw = len(cases) - n_rfg - n_six
    charging = ec.charging_on(cfg)
    app.PrintPlain(f"  POC {cfg['plant']['poc_voltage_kv']:g} kV, case table '{table}', module "
                   f"{str(cfg['plant'].get('module', 'ppm')).upper()}")
    app.PrintPlain(f"  Cases: {n_rfg} RfG, {n_six} six-point, {n_sw} sweep points"
                   + (" (discharging and charging)" if charging else "") + "\n")

    study = app.GetProjectFolder("study")
    scen_root = app.GetProjectFolder("scen")
    base_name = cfg["elements"]["base_case"]
    base = study.GetContents(f"{base_name}.IntCase")
    if not base:
        raise RuntimeError(f"Base case '{base_name}' not found in Study Cases.")
    base = base[0]
    base.Activate()
    base_scen = app.GetActiveScenario()
    base.Deactivate()

    tag = ec.make_run_tag()
    sc_folder = study.CreateObject("IntFolder", tag)
    scen_folder = scen_root.CreateObject("IntFolder", tag) if scen_root else None
    out_dir = ec.results_dir(cfg, "raw", tag)
    app.PrintPlain(f"  Run folder : Study Cases\\{tag}")
    app.PrintPlain(f"  Output     : {out_dir}\n")

    def new_case(name):
        sc = sc_folder.AddCopy(base)
        sc.loc_name = name
        scen = None
        if scen_folder is not None:
            scen = (scen_folder.AddCopy(base_scen, name) if base_scen is not None
                    else scen_folder.CreateObject("IntScenario", name))
        sc.Activate()
        if scen is not None:
            scen.Activate()
        pl.apply_taps(app.PrintPlain if name.startswith("EON Pmax") or name == "EON checks"
                      else None)
        return sc, scen

    def close_case(sc, scen):
        if scen is not None:
            try:
                scen.Save()
            except Exception as exc:
                app.PrintWarn(f"    scenario not saved: {exc}")
        sc.Deactivate()

    # --- Step 1: Pmax --------------------------------------------------------
    pmax_info = {"mode": "given", "pmax_mw": pl.pmax}
    step = 0.0
    model = None
    if SETUP_ONLY and pl.pmax is None:
        raise RuntimeError("SETUP_ONLY needs a value in plant.pmax_mw (no search).")
    if not SETUP_ONLY:
        sc, scen = new_case("EON Pmax search" if pl.pmax is None else "EON checks")
        try:
            p_ref = pl.pmax or pl.unit_rating_mw() or 1.0
            app.PrintPlain("  Checks (P control, generating unit results)")
            pl.check_controls(p_ref, app.PrintPlain, charging)
            try:
                model = model_summary(app, pl.patterns)
                model["taps_base"] = tap_positions(app)
            except Exception as exc:
                app.PrintWarn(f"    model summary not read: {exc}")
            if pl.pmax is None:
                app.PrintPlain("\n  Step 1: Pmax search (highest Pmax at which every RfG case passes"
                               + (", discharging; charging is run at that Pmax)" if charging else ")"))
                pmax, limiting, log, note = pl.search_pmax(
                    [c for c in cases if c["group"] == "rfg"], app.PrintPlain)
        finally:
            close_case(sc, scen)
    if pmax_info["pmax_mw"] is None:
        last_pass, first_fail = getattr(pl, "bracket", (pmax, None))
        step = float((cfg.get("pmax_search") or {}).get("round_down_mw") or 0.0)
        searched = pmax
        if step > 0:
            # reported Pmax: rounded DOWN (229.892 -> 229.8); the cases are run there
            pmax = round(math.floor(pmax / step + 1e-9) * step, 6)
        pl.pmax = pmax
        installed = getattr(pl, "search_hi", None)
        contracted = cfg["plant"].get("contracted_pmax_mw")
        pmax_info = {"mode": "determined", "pmax_mw": pmax, "limiting_case": limiting,
                     "note": note, "tol_mw": getattr(pl, "search_tol", None),
                     "last_pass_mw": last_pass, "first_fail_mw": first_fail,
                     "upper_bound_mw": installed,
                     "contracted_mw": float(contracted) if contracted else None,
                     "voltage_limited": bool(installed and pmax < 0.5 * installed),
                     "searched_mw": searched, "round_down_mw": step or None,
                     "non_monotonic_fails_mw": getattr(pl, "non_monotonic", []),
                     "log": [{"pmax_mw": p, "pass": ok, "fail": w} for p, ok, w in log]}
        if step > 0:
            app.PrintPlain(f"\n  Search result {searched:.3f} MW, rounded down to {step:g} MW")
        app.PrintPlain(f"\n  Pmax = {ec.fmt_pmax(pmax, step)} MW"
                       + (f"   (limiting: {limiting})" if limiting else f"   ({note})"))
        if first_fail is not None:
            app.PrintPlain(f"  Bracket: last pass {last_pass:.3f} MW, first fail {first_fail:.3f} MW")
        if contracted:
            app.PrintPlain(f"  Contracted Pmax {float(contracted):.3f} MW: "
                           + ("met" if pmax >= float(contracted) - 1e-9 else
                              f"NOT met ({pmax - float(contracted):+.3f} MW)"))
        if pmax_info["voltage_limited"]:
            app.PrintPlain(f"  Pmax is below 50 % of {installed:.3f} MW: voltage-limited "
                           "(check the taps and where the inverter voltage is read)")
        app.PrintPlain("")
    else:
        app.PrintPlain(f"  Pmax = {pl.pmax:g} MW (given in eon_config.yaml, checked)\n")
    if ec.is_esm(cfg):
        t = ec.esm_type(pl.pmax)
        pmax_info["esm_type"] = t
        msg = (f"  ESM type {t} by Pmax = {ec.fmt_pmax(pl.pmax, step)} MW (ESMCVD 2.0 3.1: type D at "
               "Pmax >= 60 MW; the connection voltage does not set the ESM type)")
        if t != "D" or str(cfg["plant"].get("module_type", "D")).upper() != "D":
            app.PrintWarn(msg + f"; plant.module_type is '{cfg['plant'].get('module_type')}': check")
        else:
            app.PrintPlain(msg)
    app.PrintPlain(f"  Step 2: cases at Pmax = {ec.fmt_pmax(pl.pmax, step)} MW")

    rows = []
    for case in [c for c in cases if c["group"] in ("rfg", "six")]:
        sc, scen = new_case(case["name"])
        try:
            if SETUP_ONLY:
                pl.pfc.psetp = case["p"] * pl.pmax / pl.f_psetp
                pl.sc.qsetp = (pl.qsign or 1) * case["q_target"] * pl.pmax / pl.f_qsetp
                r = {"flags": "setup only"}
            else:
                r = pl.run_case(case)
                if pl.rp.get("case_capability", False) and r.get("converged"):
                    pl.case_capability(case, r)
        except Exception as exc:
            r = {"converged": False, "flags": f"ERROR {exc}"}
        finally:
            close_case(sc, scen)
        rows.append(row_for(case, r))
        q = r.get("q_poc_mvar")
        app.PrintPlain(f"  {case['id']:7s} U {case['u']:.3f}  P {case['p'] * 100:6.1f} %  "
                       f"{case['q_mode']:16s} -> "
                       + ("not converged" if not r.get("converged") else
                          f"U {r['u_poc']:.4f}  P {r['p_poc_mw']:.3f} MW  Q {q:.3f} Mvar  "
                          f"inverter U {r.get('unit_u_min_pu', 0):.3f}-{r.get('unit_u_max_pu', 0):.3f} pu  "
                          f"Imax {r.get('unit_imax_pu', 0):.2f} pu")
                       + (f"   [{r['flags']}]" if r.get("flags") else ""))

    sweeps = [c for c in cases if c["group"].startswith("sweep")]
    if sweeps and not SETUP_ONLY:
        app.PrintPlain(f"\n  Capability sweeps ({len(sweeps)} points, inverter limits held) in 'EON sweeps'")
        module = str(cfg["plant"].get("module", "ppm")).lower()
        rfg_cases = [c for c in cases if c["group"] == "rfg"]
        sc, scen = new_case("EON sweeps")
        try:
            for case in sweeps:
                # capability with the inverter limits held: the highest Q in the
                # sweep direction at which no inverter limit is exceeded
                try:
                    sign = 1 if case["q_target"] > 0 else -1
                    q_req = (ec.q_required(req, table, module, case["u"], 1.0,
                                           "supply" if sign > 0 else "absorb")
                             if case["u"] >= 0.90 - 1e-9 else None)   # no Q requirement below 0.90 pu
                    stop, r = pl.sweep_capability(case, sign, q_req, rfg_cases)
                    if r is None:
                        r = {"converged": False}
                    r.update(p_reduced="P reduced" in str(stop), p_search_steps=0,
                             flags=f"stopped by: {stop}")
                except Exception as exc:
                    r = {"converged": False, "flags": f"ERROR {exc}"}
                rows.append(row_for(case, r))
        finally:
            close_case(sc, scen)

    csv_path = os.path.join(out_dir, "eon_cases.csv")
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)
    manifest = {
        "run_tag": tag, "created": datetime.now().isoformat(timespec="seconds"),
        "project": cfg.get("project"), "plant": dict(cfg["plant"], pmax_mw=pl.pmax),
        "pmax": pmax_info,
        "requirements_file": cfg["requirements"]["file"], "case_table": table,
        "requirements": req, "reactive_power": cfg["reactive_power"],
        "elements": cfg["elements"], "qsetp_sign": pl.qsign, "notes": pl.notes,
        "poc_bus1_orientation": pl.orientation, "setup_only": SETUP_ONLY,
        "charging": charging,
        "model": model,
        "cases": cases,
    }
    with open(os.path.join(out_dir, "eon_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, default=str)
    app.PrintPlain("")
    app.PrintPlain("=" * 72)
    app.PrintPlain(f"  {len(rows)} case(s) written: {csv_path}")
    if pl.orientation == -1:
        app.PrintPlain("  POC breaker bus1 is load oriented: P and Q multiplied by -1 "
                       "(export positive).")
    app.PrintPlain("  Next: eon_2_reactive_power_check.py")
    app.PrintPlain("=" * 72)


main()
