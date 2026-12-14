# ==============================================================================
# EON: Reactive Power Capability, create and run the load flow cases
# ==============================================================================
# NBNL PGMCVD 2.0 (and ESMCVD 2.0 for an ESM), 4.2.8 "Reactive power
# capability simulations"; Systeemcode elektriciteit Art. 3.17. Requirements
# and case tables: netherlands_RfG_reactive_power.yaml. Project: eon_config.yaml.
#
# Method as the DNV reactive power capability memos (e.g. Ridderkerk PV,
# Rev D, Table 4-1): setpoints of the P and Q controllers at the CP and the
# CP voltage per case; results at the CP (P, Q in MW / Mvar and pu of Pmax)
# and at the inverters (Umin, Umax, Imax); a case fulfils the requirement
# when the CP values meet it AND every inverter stays within its terminal
# voltage band (inverter_u_range_pu, e.g. 0.85-1.10 pu) and current limit.
#
# STEP 1, Pmax (plant.pmax_mw: null): the maximum capacity at the CP is the
# HIGHEST Pmax at which every case fulfils the requirement (the dispatch
# raised until a limit is reached, e.g. the inverter terminal voltage in case
# 7). P and Q both scale with Pmax: bisection between pmax_search.min_mw and
# max_mw (default: 5 % of / the installed capacity), run in a scratch case
# "EON Pmax search"; the limiting case and limit are printed. With a value in
# plant.pmax_mw that value is used and checked.
#
# The requirement applies in discharging (generation); for an ESM the cases
# are also run in charging (P negative, the same Q requirement and footnotes)
# to show operation in both directions. Pmax is searched on the discharging
# cases; the charging cases run at that Pmax.
#
# STEP 2, at that Pmax, per case (reference case 00, the RfG case table,
# Points 1-6 of the P-Q profile, each in discharging and, for an ESM,
# charging; optional capability sweeps) the script
#   * copies the base case into Study Cases\EON_<timestamp>\ with its own
#     operational scenario (a copy of the base case's), so every case can be
#     opened and checked in PowerFactory;
#   * sets P at the CP with the power-frequency controller (ElmSecctrl.psetp)
#     and Q with the station controller (ElmStactrl.qsetp), in the units of
#     the project (kW / MW read from PowerFactory);
#   * sets U at the CP by adjusting the external grid voltage setpoint until
#     the CP busbar is on target;
#   * runs the load flow with the base case's ComLdf settings and the
#     transformer taps as set in the base case (e.g. +2 steps when the LV
#     terminal voltages are too high at nominal tap);
#   * where the case's footnote allows it (Art. 3.17 lid 3 and 7, Art. 3.13
#     lid 9), reduces |P| only as far as needed to fulfil the requirement;
#   * records U, P, Q at the CP, inverter Umin / Umax / Imax / Smax (and the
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
# supplied (lagging) at the CP, -1 = the opposite. None = detected from the
# first load flow with a Q setpoint (if Q comes out mirrored, the sign is
# flipped and reported).
QSETP_SIGN = None

# True = only create the study cases (setpoints written), run no load flow
SETUP_ONLY = False


# ==============================================================================

FIELDS = ["id", "group", "mode", "case", "name", "u_target", "p_target", "q_mode",
          "q_target_pu", "footnote", "p_min_allowed", "converged", "u_cp",
          "p_cp_mw", "q_cp_mvar", "p_setpoint_mw", "q_setpoint_mvar",
          "xnet_usetp", "p_final_pu", "p_reduced", "p_search_steps",
          "unit_imax_pu", "unit_imax_name", "unit_imax_basis", "unit_imax_a", "unit_imax_p_mw",
          "unit_imax_q_mvar", "unit_imax_s_mva", "unit_smax_pu", "unit_smax_name", "unit_smax_p_pu",
          "unit_smax_q_pu", "unit_loading_max_pct", "unit_loading_max_name", "unit_u_min_pu",
          "unit_u_max_pu", "unit_u_min_name", "unit_u_max_name", "n_units",
          "cap_lead_mvar", "cap_lag_mvar", "cap_lead_limit", "cap_lag_limit",
          "at_search_bound", "taps", "flags"]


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


def _pats(p):
    """A name / pattern or a list of them -> list (empty for null)."""
    if not p:
        return []
    return [p] if isinstance(p, str) else list(p)


def _match(objs, pats):
    return [o for o in objs if not getattr(o, "outserv", 0)
            and any(fnmatch.fnmatchcase(o.loc_name.lower(), str(p).lower()) for p in pats)]


def ensure_cp_source(app, cfg, say):
    """
    elements.cp_source_class "ElmVac": the CP is held by an AC voltage source.
    If no ElmVac named elements.cp_source exists and elements.replace_xnet is
    true, one is created at the terminal of the external grid (same grid,
    new cubicle, Unom = terminal nominal voltage, usetp = the external grid
    setpoint) and the external grid is put out of service. This changes the
    network model (or the active variation): printed. Without replace_xnet
    the run stops with what to do.
    """
    el = cfg["elements"]
    if (el.get("cp_source_class") or "ElmXnet") != "ElmVac":
        return None
    name = el.get("cp_source") or "CP voltage source"
    vac = ec.find_element(app, "ElmVac", name, required=False)
    if vac is not None:
        if getattr(vac, "outserv", 0):
            raise RuntimeError(f"ElmVac '{name}' at the CP is out of service.")
        xnet = ec.find_element(app, "ElmXnet", el.get("external_grid") or "", required=False)
        if xnet is not None and not getattr(xnet, "outserv", 0):
            raise RuntimeError(f"Both the ElmVac '{name}' and the external grid "
                               f"'{xnet.loc_name}' are in service at the CP: put the ElmXnet "
                               "out of service.")
        return f"CP source: ElmVac '{name}'"
    if not el.get("replace_xnet", False):
        raise RuntimeError(f"ElmVac '{name}' not found. Replace the external grid at the CP by an "
                           "AC voltage source (ElmVac) with this name, or set "
                           "elements.replace_xnet: true to let eon_1 do it.")
    xnet = ec.find_element(app, "ElmXnet", el["external_grid"])
    term = xnet.bus1.cterm
    grid = xnet.GetParent()
    vac = grid.CreateObject("ElmVac", name)
    cub = term.CreateObject("StaCubic", f"Cub {name}")
    vac.bus1 = cub
    vac.Unom = float(term.uknom)
    vac.usetp = float(getattr(xnet, "usetp", 1.0) or 1.0)
    xnet.outserv = 1
    txt = (f"CP source: ElmVac '{name}' CREATED at '{term.loc_name}' ({float(term.uknom):g} kV) "
           f"in '{grid.loc_name}'; external grid '{xnet.loc_name}' put OUT OF SERVICE "
           "(model change)")
    say("  " + txt)
    return txt


class Plant:
    """The PowerFactory objects and the load flow loop of one run."""

    def __init__(self, app, cfg):
        el, self.app, self.cfg = cfg["elements"], app, cfg
        self.rp = cfg["reactive_power"]
        pm = cfg["plant"].get("pmax_mw")
        self.pmax = float(pm) if pm not in (None, "", 0) else None   # None: searched
        self.cp_bb = ec.find_element(app, "ElmTerm", el["cp_busbar"])
        self.cp_brk = ec.find_element(app, "ElmCoup", el["cp_breaker"])
        # the voltage source at the CP: ElmXnet (external grid) or ElmVac (AC
        # voltage source); its voltage setpoint usetp sets U at the CP
        self.src_class = el.get("cp_source_class") or "ElmXnet"
        self.xnet = ec.find_element(app, self.src_class,
                                    el.get("cp_source") or el["external_grid"])
        self.sc = ec.find_element(app, "ElmStactrl", el["station_ctrl"])
        self.pfc = ec.find_element(app, "ElmSecctrl", el["pfc_ctrl"])
        self.patterns = el.get("inverters")
        self.orientation = None          # +1: bus1 P is export positive, -1: load oriented
        # unit factors (MW / Mvar) of the setpoints and the CP results
        self.f_psetp = to_mega(self.pfc, "psetp")
        self.f_qsetp = to_mega(self.sc, "qsetp")
        self.f_p = to_mega(self.cp_brk, "m:Psum:bus1")
        self.f_q = to_mega(self.cp_brk, "m:Qsum:bus1")
        self.qsign = QSETP_SIGN            # None: detected from the first load flow
        self.notes = []
        self.warnings = []
        self.u_band = [float(x) for x in self.rp.get("inverter_u_range_pu", [0.85, 1.10])]
        self.imax = float(self.rp.get("inverter_imax_pu", 1.0))

    def ldf(self):
        return self.app.GetFromStudyCase("ComLdf")

    def solve(self, u_target):
        """Load flow with the external grid setpoint adjusted until U at the CP is on target."""
        ldf = self.ldf()
        tol, n_max = float(self.rp.get("u_tol_pu", 0.001)), int(self.rp.get("u_max_iter", 15))
        for k in range(n_max):
            if ldf.Execute():
                return False, k + 1
            u = attr(self.cp_bb, "m:u")
            if u is None:
                return False, k + 1
            if abs(u - u_target) <= tol:
                return True, k + 1
            self.xnet.usetp = float(self.xnet.usetp) + (u_target - u)
        return abs(attr(self.cp_bb, "m:u", 0.0) - u_target) <= tol, n_max

    def run_point(self, case, p_pu):
        """One load flow at P = p_pu x Pmax and the case's Q target; the recorded values."""
        r = self._run_point(case, p_pu)
        if self.qsign is None and r.get("converged") and r.get("q_cp_mvar") is not None:
            qt = case["q_target"] * self.pmax
            if abs(qt) > 1e-6 and abs(r["q_cp_mvar"]) > 0.2 * abs(qt):
                if (r["q_cp_mvar"] > 0) != (qt > 0):
                    self.qsign = -1
                    self.notes.append("Station controller Q sign detected: qsetp positive = "
                                      "reactive power ABSORBED at the CP (qsetp written x -1)")
                    self.app.PrintPlain("    " + self.notes[-1])
                    r = self._run_point(case, p_pu)
                else:
                    self.qsign = 1
                    self.notes.append("Station controller Q sign detected: qsetp positive = "
                                      "reactive power supplied at the CP")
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
        p1 = attr(self.cp_brk, "m:Psum:bus1", 0.0) * self.f_p
        q1 = attr(self.cp_brk, "m:Qsum:bus1", 0.0) * self.f_q
        if self.orientation is None and p_pu >= 0.5 and abs(p1) > 0.1 * p_pu * self.pmax:
            self.orientation = 1 if p1 > 0 else -1
        s = self.orientation or 1
        r.update(u_cp=attr(self.cp_bb, "m:u"), p_cp_mw=s * p1, q_cp_mvar=s * q1)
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
                n = float(getattr(g, "ngnum", 1) or 1)        # parallel converters in the element
                pc, qc = pg * to_mega(g, "m:Psum:bus1") / n, qg * to_mega(g, "m:Qsum:bus1") / n
                if i_ka is not None and un:
                    ika = float(i_ka) * to_kilo(g, "m:I:bus1")
                    ii.append((ika / (sn / (math.sqrt(3) * un)), g.loc_name, "m:I:bus1 / Ir",
                               ika * 1000.0 / n, pc, qc))
                elif ug:
                    ii.append((math.hypot(pp, qq) / float(ug), g.loc_name, "S / U", None, pc, qc))
        if ii:
            top = max(ii, key=lambda x: x[0])
            (r["unit_imax_pu"], r["unit_imax_name"], r["unit_imax_basis"], r["unit_imax_a"],
             r["unit_imax_p_mw"], r["unit_imax_q_mvar"]) = top
            r["unit_imax_s_mva"] = math.hypot(top[4], top[5])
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
        """Converged, CP voltage on target, the P asked delivered, Q requirement
        met, every inverter terminal voltage within the inverter band and no
        inverter current above its limit (used by the P search and the Pmax
        search; as the "requirement fulfilled" of the DNV memos)."""
        if not r.get("converged") or r.get("p_cp_mw") is None:
            return False
        if abs(r["u_cp"] - case["u"]) > 2 * float(self.rp.get("u_tol_pu", 0.001)):
            return False
        ptol = float(self.rp.get("p_tol_frac_pmax", 0.001)) * self.pmax
        if abs(r["p_cp_mw"] - r["p_final_pu"] * self.pmax) > ptol:
            return False                     # P must follow the setpoint (both ways)
        tol = float(self.rp.get("q_tol_mvar", 0.01))   # one-sided, solver accuracy
        q, mode = r["q_cp_mvar"], case["q_mode"]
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
        if not r.get("converged") or r.get("p_cp_mw") is None:
            return "not converged"
        if abs(r["u_cp"] - case["u"]) > 2 * float(self.rp.get("u_tol_pu", 0.001)):
            return "U at the CP not reached"
        if abs(r["p_cp_mw"] - p_pu * self.pmax) > float(self.rp.get("p_tol_frac_pmax", 0.001)) * self.pmax:
            return "P not held"
        v = self.inverter_violation(r)
        if v:
            return v.split()[1]                      # "inverter Umax ..." -> "Umax"
        return None

    def capability(self, case, p_pu, sign, qmax=None):
        """
        Highest Q in one direction (sign +1 lagging, -1 leading) at the case
        voltage and P = p_pu, with every inverter limit held: bisection on the
        Q requested, from 0 to qmax (default sweep_q_request) x Pmax,
        capability_iter steps.
        Returns (Q reached [Mvar] or None, what stops it, results there).
        """
        qmax = float(self.rp.get("sweep_q_request", 0.60) if qmax is None else qmax)
        trial = lambda q: self.run_point(dict(case, q_target=sign * q), p_pu)
        r = trial(qmax)
        lim = self.limit_reached(case, p_pu, r)
        if lim is None:
            return r["q_cp_mvar"], "Q limit of the plant / request", r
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
        return (best["q_cp_mvar"] if best else None), stop, best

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

    def warn(self, text, say=None):
        """A warning: printed (PrintWarn) and kept for the manifest / results.json."""
        if text not in self.warnings:
            self.warnings.append(text)
        (say or getattr(self.app, "PrintWarn", None) or self.app.PrintPlain)("    WARNING: " + text)

    def run_case(self, case):
        """
        One case. Case 11 (Q at least 0.20 Pmax lagging): see run_case_11.
        With a footnote that allows a P reduction: if the case does not pass at
        its P, |P| is reduced only as far as needed (bisection between the
        floor of the footnote, or p_search_min where it has none, and the case
        P); the case is left at the highest |P| that passes. With
        reduce_p_for_current_only (default) P is NOT reduced when the case
        fails on the converter terminal VOLTAGE at full P: the footnotes allow
        a reduction for the current limit (I and S of the converters) only.
        """
        if case["q_mode"] == "min_0.2_lagging" and self.rp.get("case_11_method", "max_q") == "max_q":
            return self.run_case_11(case)
        r = self.run_point(case, case["p"])
        flags, steps = [], 0
        if case["p_reduction_allowed"] and not self.acceptable(case, r):
            why = self.limit_reached(case, case["p"], r)
            if why in ("Umax", "Umin") and self.rp.get("reduce_p_for_current_only", True):
                flags.append(f"converter {why} at full P: no P reduction (the footnote allows "
                             "it for the converter current limit only)")
            else:
                r, steps = self._reduce_p(case, r, flags)
        return self._finish(case, r, flags, steps)

    def _finish(self, case, r, flags, steps):
        r["p_reduced"] = abs(r.get("p_final_pu", case["p"])) < abs(case["p"]) - 1e-9
        r["p_search_steps"] = steps
        if not r.get("converged"):
            flags.append("load flow did not converge / CP voltage not reached")
        r["flags"] = " | ".join(flags)
        return r

    def _reduce_p(self, case, r, flags):
        """Bisection on |P| between the footnote floor and the case P for the
        highest |P| that passes. Returns (results there, load flows run)."""
        steps = 0
        sgn = -1.0 if case["p"] < 0 else 1.0            # charging: P negative, |P| reduced
        floor = case["p_min"] if case["p_min"] is not None else float(self.rp.get("p_search_min", 0.5))
        lo = sgn * floor
        hi, best = case["p"], None
        r_lo = self.run_point(case, lo)
        steps += 1
        if not self.acceptable(case, r_lo):
            r_lo["at_search_bound"] = case["p_min"] is None
            flags.append(f"requirement not met even at the lowest P tried ({lo * 100:.1f} % Pmax)")
            return r_lo, steps
        best = (lo, r_lo)
        for _ in range(int(self.rp.get("p_search_iter", 8))):
            mid = 0.5 * (lo + hi)
            r_mid = self.run_point(case, mid)
            steps += 1
            if self.acceptable(case, r_mid):
                lo, best = mid, (mid, r_mid)
            else:
                hi = mid
        r = self.run_point(case, best[0])               # leave the case at the result
        steps += 1
        r["at_search_bound"] = case["p_min"] is None and abs(best[0] - sgn * floor) < 1e-9
        flags.append(f"P reduced to {best[0] * 100:.1f} % Pmax (footnote {case['footnote']})"
                     + (" at the search bound p_search_min" if r["at_search_bound"] else ""))
        return r, steps

    def run_case_11(self, case):
        """
        Case 11 (U 0.90 pu, Q at least 0.20 Pmax lagging): at |P| = 1.00 the
        highest lagging Q up to the case's maximum lagging Q (0.33 Pmax) with
        every converter limit held (bisection on the Q requested). It passes
        when that Q is at least 0.20 Pmax; the case is left there. Only if Q
        stays below 0.20 Pmax at full P, |P| is reduced (footnote 2) until
        Q = 0.20 Pmax is reached.
        """
        flags, steps = [], 0
        tol = float(self.rp.get("q_tol_mvar", 0.01))
        q, stop, best = self.capability(case, case["p"], 1, qmax=abs(case["q_target"]))
        if best is not None and q is not None and q >= 0.2 * self.pmax - tol:
            c2 = dict(case, q_target=best["q_setpoint_mvar"] / self.pmax)
            r = self.run_point(c2, case["p"])
            flags.append(f"highest lagging Q at full P {q:.2f} Mvar ({q / self.pmax:.3f} Pmax"
                         + ("" if stop.startswith("Q limit") else f", limited by {stop}") + ")")
            return self._finish(case, r, flags, steps)
        c2 = dict(case, q_target=0.2)
        r = self.run_point(c2, case["p"])
        flags.append("Q below 0.20 Pmax at full P"
                     + (f" ({q:.2f} Mvar, limited by {stop})" if q is not None else ""))
        if case["p_reduction_allowed"] and not self.acceptable(c2, r):
            r, steps = self._reduce_p(c2, r, flags)
        return self._finish(case, r, flags, steps)


    def check_controls(self, p_ref, say, charging=False):
        """
        Before any case: the generating units are found and their results
        read, and P at the CP follows the power-frequency controller setpoint
        (load flow "Active Power Control: According to Secondary Control").
        Two load flows at U 1.0 pu, Q 0: P = 50 % and 25 % of p_ref; with
        charging a third at -25 %: P must follow a negative setpoint.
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
        dp = r1["p_cp_mw"] - r2["p_cp_mw"]
        say(f"    Check: P setpoint {0.5 * p_ref:.3f} / {0.25 * p_ref:.3f} MW -> P at the CP "
            f"{r1['p_cp_mw']:.3f} / {r2['p_cp_mw']:.3f} MW")
        if abs(dp - dset) > 0.1 * dset:
            raise RuntimeError(
                f"P at the CP does not follow the P setpoint of the power-frequency "
                f"controller '{self.pfc.loc_name}' (setpoint {0.5 * p_ref:.3f} -> "
                f"{0.25 * p_ref:.3f} MW, P at the CP {r1['p_cp_mw']:.3f} -> "
                f"{r2['p_cp_mw']:.3f} MW). In the base case's load flow command set "
                "'Active Power Control: According to Secondary Control' and check that the "
                "power-frequency controller holds the inverters (elements.pfc_ctrl).")
        if charging:
            self.pmax = p_ref
            try:
                r3 = self._run_point(probe, -0.25)
            finally:
                self.pmax = save
            ok3 = r3.get("converged") and r3.get("p_cp_mw") is not None
            say(f"    Check: charging, P setpoint {-0.25 * p_ref:.3f} MW -> P at the CP "
                + (f"{r3['p_cp_mw']:.3f} MW" if ok3 else "not converged"))
            if not ok3 or abs(r3["p_cp_mw"] + 0.25 * p_ref) > 0.1 * dset:
                raise RuntimeError(
                    "Charging: P at the CP does not follow a negative P setpoint of "
                    f"'{self.pfc.loc_name}' ({-0.25 * p_ref:.3f} MW). Allow negative active "
                    "power in the generating units (the P limits / minimum active power of "
                    "the static generators or their capability) or set "
                    "reactive_power.charging: false in eon_config.yaml.")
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
        # The highest and lowest CP voltage of the cases at almost no P and Q:
        # if the inverter terminals are already outside their band, no Pmax
        # can pass (transformer ratio / tap position, e.g. 23/0.42 kV at
        # nominal tap with 0.4 kV inverters: 1.10 pu at the CP -> 1.155 pu)
        self.pmax = p_ref
        try:
            for u_cp in (1.10, 0.85):
                rr = self._run_point({"u": u_cp, "q_target": 0.0}, 0.01)
                if not rr.get("converged") or rr.get("unit_u_max_pu") is None:
                    continue
                v = self.inverter_violation(dict(rr, unit_imax_pu=None))
                say(f"    Check: CP {u_cp:.2f} pu, P ~0, Q 0 -> inverter terminal voltage "
                    f"{rr['unit_u_min_pu']:.3f}-{rr['unit_u_max_pu']:.3f} pu")
                if v:
                    raise RuntimeError(
                        f"At a CP voltage of {u_cp:.2f} pu with almost no P and Q, {v}: "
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

    def _trafos(self, pats, key):
        hits = _match([t for cls in ("ElmTr2", "ElmTr3")
                       for t in self.app.GetCalcRelevantObjects(f"*.{cls}") or []], pats)
        if pats and not hits:
            raise RuntimeError(f"elements.{key}: no transformer matches {pats!r}.")
        return hits

    def apply_tap_control(self, say=None):
        """
        elements.oltc (main transformers): automatic tap changing (ntrcn = 1),
        controlled node (t2ldc, 1 = LV side), control mode (imldc, 0 =
        voltage) and setpoint usetp [pu]; the load flow gets automatic tap
        adjustment (ComLdf.iopt_at = 1). elements.fixed_neutral (MVPS
        transformers): automatic tap changing off and the tap at the neutral
        position of the type. Written into the active case.
        """
        el, done = self.cfg["elements"], []
        oltc = el.get("oltc") or {}
        for t in self._trafos(_pats(oltc.get("pattern")), "oltc.pattern"):
            t.ntrcn = 1
            for a, k in (("t2ldc", "controlled_side"), ("imldc", "control_mode")):
                if oltc.get(k) is not None:
                    setattr(t, a, int(oltc[k]))
            t.usetp = float(oltc.get("usetp_pu", 1.0))
            done.append(f"{t.loc_name} OLTC on, U setpoint {float(oltc.get('usetp_pu', 1.0)):.2f} pu")
        if done:
            ldf = self.ldf()
            try:
                ldf.iopt_at = 1                       # automatic tap adjustment of transformers
            except Exception:
                pass
        for t in self._trafos(_pats(el.get("fixed_neutral")), "fixed_neutral"):
            try:
                t.ntrcn = 0
            except Exception:
                pass
            typ = getattr(t, "typ_id", None)
            tr2 = t.GetClassName() == "ElmTr2"
            neutral = getattr(typ, "nntap0" if tr2 else "n3tp0_h", None) if typ is not None else None
            if neutral is None:
                raise RuntimeError(f"elements.fixed_neutral: neutral tap of {t.loc_name} not found.")
            if tr2:
                t.nntap = int(neutral)
            else:
                t.n3tap_h = int(neutral)
            done.append(f"{t.loc_name} fixed at neutral tap {int(neutral)}")
        if done and say:
            say("    Tap control: " + "; ".join(done[:4])
                + (f" (+{len(done) - 4} more)" if len(done) > 4 else ""))
        return done

    def check_model(self, say):
        """
        Model checks before the cases (printed, in the manifest and results.json):
          * converter rated current Ir = Sr / (sqrt(3) x Un) per converter (sgn,
            terminal nominal voltage): stops if it differs from
            reactive_power.inverter_ir_a by more than 1 A;
          * feeder cable lengths of model_checks.feeder_sections against
            feeder_lengths_m (and sections 5-8 not a copy of 1-4);
          * auxiliary load P and Q at each board of model_checks.aux_board_kv;
          * whether the 33 kV cables between the MVPS inside each battery
            package (model_checks.inter_mvps_cables) are modelled.
        Mismatches are warnings (nothing is changed in the model).
        """
        mc = self.cfg.get("model_checks") or {}
        out = {}
        ir_req = self.rp.get("inverter_ir_a")
        irs = []
        for g in ec.generating_units(self.app, self.patterns):
            try:
                sr = float(getattr(g, "sgn")) * to_mega(g, "sgn")
            except Exception:
                continue
            un = _terminal_kv(g)
            if un:
                irs.append((sr / (math.sqrt(3) * un) * 1000.0, g.loc_name, sr, un))
        if irs:
            vals = sorted({round(i, 1) for i, *_ in irs})
            out["converter_ir_a"] = vals
            say(f"    Check: converter rated current Ir = {', '.join(f'{v:g}' for v in vals)} A "
                f"({len(irs)} unit object(s), e.g. {irs[0][2]:g} MVA at {irs[0][3] * 1000:g} V)")
            if ir_req:
                bad = [(n, i) for i, n, *_ in irs if abs(i - float(ir_req)) > 1.0]
                if bad:
                    raise RuntimeError(
                        f"Converter rated current is not {float(ir_req):g} A: "
                        + ", ".join(f"{n} {i:.1f} A" for n, i in bad[:10])
                        + (f" (+{len(bad) - 10} more)" if len(bad) > 10 else "")
                        + ". Check the rating (sgn) and the terminal nominal voltage of the "
                          "converters in the model.")
        lines = [l for l in self.app.GetCalcRelevantObjects("*.ElmLne") or []
                 if not getattr(l, "outserv", 0)]
        secs, want = _pats(mc.get("feeder_sections")), list(mc.get("feeder_lengths_m") or [])
        lens = []
        for k, pat in enumerate(secs):
            hits = _match(lines, [pat])
            if not hits:
                self.warn(f"feeder section {k + 1}: no cable matches '{pat}'", say)
                lens.append(None)
                continue
            try:
                f = 1.0 if (hits[0].GetAttributeUnit("dline") or "").strip() == "m" else 1000.0
            except Exception:
                f = 1000.0                                  # dline in km
            ls = [float(getattr(h, "dline", 0.0) or 0.0) * f for h in hits]
            if max(ls) - min(ls) > 0.5:
                self.warn(f"feeder section {k + 1} ('{pat}'): cable lengths differ "
                          f"({min(ls):.0f}-{max(ls):.0f} m)", say)
            lens.append(round(max(ls), 1))
        if secs:
            out["feeder_lengths_m"] = lens
            say("    Check: feeder section lengths "
                + ", ".join("-" if x is None else f"{x:g}" for x in lens) + " m"
                + (f" (required {', '.join(f'{x:g}' for x in want)} m)" if want else ""))
            bad = [k + 1 for k, (a, b) in enumerate(zip(lens, want))
                   if a is None or abs(a - float(b)) > 0.5]
            if want and bad:
                self.warn("feeder section length(s) differ from the required values in section(s) "
                          + ", ".join(map(str, bad)), say)
            if len(lens) >= 8 and lens[4:8] == lens[0:4]:
                self.warn("feeder sections 5-8 have the same lengths as sections 1-4 "
                          "(still copies?)", say)
        kv = float(mc.get("aux_board_kv", 33.0) or 33.0)
        boards = {}
        for ld in _match(self.app.GetCalcRelevantObjects("*.ElmLod") or [],
                         _pats(mc.get("aux_loads")) or ["*"]):
            u = _terminal_kv(ld)
            if u is None or abs(u - kv) > 0.1 * kv:
                continue
            b = ld.bus1.cterm.loc_name
            pq = boards.setdefault(b, [0.0, 0.0])
            pq[0] += float(getattr(ld, "plini", 0.0) or 0.0) * to_mega(ld, "plini")
            pq[1] += float(getattr(ld, "qlini", 0.0) or 0.0) * to_mega(ld, "qlini")
        if boards:
            txt = {f"{p:.3f} MW, {q:.3f} Mvar" for p, q in boards.values()}
            out["aux_load_per_board"] = (txt.pop() if len(txt) == 1 else
                                         "; ".join(f"{b}: {p:.3f} MW, {q:.3f} Mvar"
                                                   for b, (p, q) in sorted(boards.items())))
            say(f"    Check: auxiliary load at {len(boards)} board(s) of {kv:g} kV: "
                f"{out['aux_load_per_board']}")
        else:
            out["aux_load_per_board"] = None
            self.warn(f"no auxiliary load (ElmLod) found at the {kv:g} kV boards", say)
        pat = _pats(mc.get("inter_mvps_cables"))
        found = bool(_match(lines, pat)) if pat else False
        out["inter_mvps_cables_modelled"] = found
        say("    Check: 33 kV cables between the MVPS inside the battery packages "
            + ("modelled" if found else "NOT found"))
        if not found:
            self.warn("the 33 kV cables between the MVPS inside each battery package are not "
                      "modelled" + (f" (no cable matches {pat!r})" if pat else
                                    " (model_checks.inter_mvps_cables not set)")
                      + ": not added", say)
        self.model_checks = out
        return out

    def branch_loading(self):
        """
        Highest loading per transformer and cable type in the active load flow
        (loading: transformers / cables in eon_config.yaml), [%]:
          transformer: current at the side given (lv / hv / mv) against the
                       rated current of s_mva at the terminal nominal voltage
          cable:       current per circuit (m:I / nlnum) against i_a [A]; with
                       i_a null the PowerFactory loading c:loading
        Fields tx_<name>_pct and cab_<name>_pct (None where nothing matches).
        """
        cfgl = self.cfg.get("loading") or {}
        out = {}
        trafos = [t for cls in ("ElmTr2", "ElmTr3")
                  for t in self.app.GetCalcRelevantObjects(f"*.{cls}") or []]
        lines = self.app.GetCalcRelevantObjects("*.ElmLne") or []
        for name, g in (cfgl.get("transformers") or {}).items():
            vals = []
            side = str(g.get("side", "lv")).lower()
            for t in _match(trafos, _pats(g.get("pattern"))):
                i = attr(t, f"m:I:bus{side}")
                ukv = _terminal_kv(t, f"bus{side}")
                if i is None or not ukv or not g.get("s_mva"):
                    continue
                ir = float(g["s_mva"]) / (math.sqrt(3) * ukv)          # kA
                vals.append(float(i) * to_kilo(t, f"m:I:bus{side}") / ir * 100.0)
            out[f"tx_{name}_pct"] = max(vals) if vals else None
        for name, g in (cfgl.get("cables") or {}).items():
            vals = []
            for ln in _match(lines, _pats(g.get("pattern"))):
                if g.get("i_a"):
                    ii = [attr(ln, f"m:I:bus{k}") for k in (1, 2)]
                    ii = [float(x) * to_kilo(ln, "m:I:bus1") for x in ii if x is not None]
                    if ii:
                        n = float(getattr(ln, "nlnum", 1) or 1)
                        vals.append(max(ii) * 1000.0 / n / float(g["i_a"]) * 100.0)
                else:
                    c = attr(ln, "c:loading")
                    if c is not None:
                        vals.append(float(c))
            out[f"cab_{name}_pct"] = max(vals) if vals else None
        return out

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
                if r.get("converged") and r.get("p_cp_mw") is not None:
                    v = self.inverter_violation(r)
                    why += (f": {v}" if v else
                            f": P {r['p_cp_mw']:.3f} MW (set {r['p_final_pu'] * pmax:.3f}), "
                            f"Q {r['q_cp_mvar']:.3f} Mvar (required "
                            f"{case['q_target'] * pmax:+.3f}), U {r['u_cp']:.4f} pu")
                else:
                    why += ": load flow not converged"
                return False, why
        return True, None

    def search_pmax(self, rfg_cases, say, no_reduction=False):
        """
        Highest Pmax at which every RfG case passes (as the DNV memos: the
        dispatch raised until a limit is reached, e.g. the inverter terminal
        voltage in case 7). Upper bound: pmax_search.max_mw, else the
        installed capacity. Lower bound: pmax_search.min_mw, else 5 % of the
        upper bound, halved until it passes (down to 1 % of the upper bound).
        Bisection to tol_mw (default 0.01 MW), or with resolution_mw on that
        grid, the result rounded down to it, then a scan of scan_above_mw
        (default 2 MW) above the result in steps of scan_step_mw (0.25 MW)
        for a higher Pmax that passes (pass / fail not monotonic, e.g. taps).
        The bracket (last pass, first fail) is kept in self.bracket; the last
        pass is Pmax.
        """
        ps = self.cfg.get("pmax_search") or {}
        # reference case: not an RfG case; the requirement is for discharging
        rfg_cases = [c for c in rfg_cases if not ec.is_reference(c)
                     and ec.mode_of(c) == "discharging"]
        res = float(ps.get("resolution_mw") or 0.0)    # grid of the result, rounded down
        if no_reduction:
            # sensitivity: no active power reduction allowed anywhere (floors 1.00)
            rfg_cases = [dict(c, p_reduction_allowed=False, p_min=None) for c in rfg_cases]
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
            if res > 0:
                # on the grid of resolution_mw: the result is a multiple of it,
                # rounded down (lo passes; values below it are taken to pass)
                i_lo = math.floor(lo / res + 1e-9)
                i_hi = math.ceil(hi / res - 1e-9)
                while i_hi - i_lo > 1:
                    mid = (i_lo + i_hi) // 2
                    ok, why = trial(round(mid * res, 6))
                    if ok:
                        i_lo = mid
                    else:
                        i_hi, limiting = mid, why
                return round(i_lo * res, 6), round(i_hi * res, 6), limiting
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
                trial(round(lo + k * step, 6))
                k += 1
            best = max(p for p, ok, _ in log if ok)
            if best > lo + 1e-9:
                fails = [(p, w) for p, ok, w in log if not ok and p > best]
                hi2, lim2 = min(fails) if fails else (top, limiting)
                say(f"    A higher Pmax passes ({best:.4f} MW): refined up to {hi2:.4f} MW")
                lo, hi, limiting = bisect(best, hi2, lim2)
        if res > 0:
            lo = round(math.floor(lo / res + 1e-9) * res, 6)
        below = sorted(p for p, ok, _ in log if not ok and p < lo)
        self.non_monotonic = below
        if below:
            say(f"    NOTE: Pmax {', '.join(f'{p:.4f}' for p in below)} MW failed although "
                f"{lo:.4f} MW passes: pass / fail is not monotonic near the limit (taps, "
                "convergence). Check these in the 'Pmax search' sheet of eon_2.")
        self.bracket = (lo, hi)
        return lo, limiting, log, None


def case_key(c_or_text):
    """Case key of results.json: 'C07' / 'C07-CH' / 'C07 (U 1.100 ...' -> '07', 'P1' -> 'P1'."""
    t = (c_or_text.get("id") if isinstance(c_or_text, dict) else str(c_or_text or "")).split()
    if not t:
        return None
    cid = t[0].split(ec.CHARGING_SUFFIX)[0]
    return cid[1:] if cid.startswith("C") else cid


def row_for(case, r):
    row = {"id": case["id"], "group": case["group"], "mode": ec.mode_of(case),
           "case": case.get("case"),
           "name": case["name"], "u_target": case["u"], "p_target": case["p"],
           "q_mode": case["q_mode"], "q_target_pu": case["q_target"],
           "footnote": case["footnote"], "p_min_allowed": case["p_min"]}
    row.update({k: r.get(k) for k in FIELDS if k not in row})
    row.update({k: v for k, v in r.items() if k.startswith(("tx_", "cab_"))})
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
    n_rfg = sum(c["group"] == "rfg" for c in cases)
    n_six = sum(c["group"] == "six" for c in cases)
    n_sw = len(cases) - n_rfg - n_six
    charging = ec.charging_on(cfg)
    app.PrintPlain(f"  CP {ec.cp_kv(cfg):g} kV, case table '{table}', "
                   f"module {str(cfg['plant'].get('module', 'ppm')).upper()}")
    app.PrintPlain(f"  Cases: {n_rfg} RfG, {n_six} P-Q profile points, {n_sw} sweep points"
                   + (" (discharging and charging)" if charging else " (discharging)") + "\n")

    study = app.GetProjectFolder("study")
    scen_root = app.GetProjectFolder("scen")
    base_name = cfg["elements"]["base_case"]
    base = study.GetContents(f"{base_name}.IntCase")
    if not base:
        raise RuntimeError(f"Base case '{base_name}' not found in Study Cases.")
    base = base[0]
    base.Activate()
    base_scen = app.GetActiveScenario()
    try:
        src_note = ensure_cp_source(app, cfg, app.PrintPlain)
    finally:
        base.Deactivate()
    pl = Plant(app, cfg)
    if src_note:
        pl.notes.append(src_note)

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
        say = app.PrintPlain if name.startswith("EON Pmax") or name == "EON checks" else None
        pl.apply_taps(say)
        pl.apply_tap_control(say)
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
    model, sens = None, None
    if SETUP_ONLY and pl.pmax is None:
        raise RuntimeError("SETUP_ONLY needs a value in plant.pmax_mw (no search).")
    if not SETUP_ONLY:
        sc, scen = new_case("EON Pmax search" if pl.pmax is None else "EON checks")
        try:
            p_ref = pl.pmax or pl.unit_rating_mw() or 1.0
            app.PrintPlain("  Checks (P control, generating unit results)")
            pl.check_controls(p_ref, app.PrintPlain, charging)
            pl.check_model(app.PrintPlain)
            try:
                model = model_summary(app, pl.patterns)
                model["taps_base"] = tap_positions(app)
            except Exception as exc:
                app.PrintWarn(f"    model summary not read: {exc}")
            search_cases = [c for c in cases if c["group"] in ("rfg", "six")]
            if pl.pmax is None:
                app.PrintPlain("\n  Step 1: Pmax search (highest Pmax at which every case and "
                               "point passes, discharging)")
                pmax, limiting, log, note = pl.search_pmax(search_cases, app.PrintPlain)
            saved = {k: getattr(pl, k, None) for k in
                     ("bracket", "search_tol", "search_hi", "non_monotonic")}
            if (pl.cfg.get("pmax_search") or {}).get("no_reduction_sensitivity", False):
                app.PrintPlain("\n  Sensitivity: Pmax search with NO active power reduction "
                               "(all footnote floors 1.00; information only)")
                keep = pl.pmax
                try:
                    pm0, lim0, _, _ = pl.search_pmax(search_cases, app.PrintPlain, no_reduction=True)
                    sens = {"pmax_mw": pm0, "limiting_case": lim0}
                    app.PrintPlain(f"  Pmax without P reduction = {pm0:.3f} MW"
                                   + (f"   (limiting: {lim0})" if lim0 else ""))
                except RuntimeError as exc:
                    sens = {"pmax_mw": None, "limiting_case": None, "error": str(exc)}
                    pl.warn(f"no-reduction sensitivity: {exc}")
                finally:
                    pl.pmax = keep
                    for k, v in saved.items():
                        setattr(pl, k, v)
        finally:
            close_case(sc, scen)
    if pmax_info["pmax_mw"] is None:
        pl.pmax = pmax
        last_pass, first_fail = getattr(pl, "bracket", (pmax, None))
        installed = getattr(pl, "search_hi", None)
        contracted = cfg["plant"].get("contracted_pmax_mw")
        pmax_info = {"mode": "determined", "pmax_mw": pmax, "limiting_case": limiting,
                     "limiting_case_id": case_key(limiting) if limiting else None,
                     "resolution_mw": (cfg.get("pmax_search") or {}).get("resolution_mw"),
                     "note": note, "tol_mw": getattr(pl, "search_tol", None),
                     "last_pass_mw": last_pass, "first_fail_mw": first_fail,
                     "upper_bound_mw": installed,
                     "contracted_mw": float(contracted) if contracted else None,
                     "voltage_limited": bool(installed and pmax < 0.5 * installed),
                     "non_monotonic_fails_mw": getattr(pl, "non_monotonic", []),
                     "log": [{"pmax_mw": p, "pass": ok, "fail": w} for p, ok, w in log]}
        app.PrintPlain(f"\n  Pmax = {pmax:.3f} MW" + (f"   (limiting: {limiting})" if limiting else
                                                       f"   ({note})"))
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
    app.PrintPlain(f"  Step 2: cases at Pmax = {pl.pmax:.3f} MW")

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
                if r.get("converged"):
                    r.update(pl.branch_loading())
                tag_c = f"{case['id']} ({ec.mode_of(case)})"
                if r.get("p_reduced") and case["q_target"] < 0:
                    pl.warn(f"{tag_c}: P reduced to {abs(r['p_final_pu']) * 100:.1f} % Pmax in an "
                            "absorption case (Q leading)")
                if r.get("at_search_bound"):
                    pl.warn(f"{tag_c}: P reduction reached the search bound p_search_min "
                            f"({float(pl.rp.get('p_search_min', 0.5)) * 100:.0f} % Pmax)")
        except Exception as exc:
            r = {"converged": False, "flags": f"ERROR {exc}"}
        finally:
            close_case(sc, scen)
        rows.append(row_for(case, r))
        q = r.get("q_cp_mvar")
        app.PrintPlain(f"  {case['id']:7s} U {case['u']:.3f}  P {case['p'] * 100:6.1f} %  "
                       f"{case['q_mode']:16s} -> "
                       + ("not converged" if not r.get("converged") else
                          f"U {r['u_cp']:.4f}  P {r['p_cp_mw']:.3f} MW  Q {q:.3f} Mvar  "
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
        extra = sorted({k for r in rows for k in r if k.startswith(("tx_", "cab_"))})
        w = csv.DictWriter(f, fieldnames=FIELDS + extra)
        w.writeheader()
        w.writerows(rows)
    manifest = {
        "run_tag": tag, "created": datetime.now().isoformat(timespec="seconds"),
        "project": cfg.get("project"), "plant": dict(cfg["plant"], pmax_mw=pl.pmax),
        "pmax": pmax_info,
        "requirements_file": cfg["requirements"]["file"], "case_table": table,
        "requirements": req, "reactive_power": cfg["reactive_power"],
        "elements": cfg["elements"], "qsetp_sign": pl.qsign, "notes": pl.notes,
        "cp_bus1_orientation": pl.orientation, "setup_only": SETUP_ONLY,
        "model": model, "charging": charging,
        "points_covered": ec.points_covered(cfg),
        "warnings": pl.warnings, "model_checks": getattr(pl, "model_checks", None),
        "pmax_no_reduction": sens, "loading": cfg.get("loading"),
        "cases": cases,
    }
    with open(os.path.join(out_dir, "eon_manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, default=str)
    app.PrintPlain("")
    app.PrintPlain("=" * 72)
    app.PrintPlain(f"  {len(rows)} case(s) written: {csv_path}")
    if charging:
        bad = [r["id"] for r in rows if r.get("mode") == "charging" and r["group"] in ("rfg", "six")
               and (not r.get("converged") or "not met" in str(r.get("flags"))
                    or "ERROR" in str(r.get("flags")))]
        if bad:
            app.PrintPlain("  Charging cases with a flag or not converged (no effect on Pmax, "
                           "the requirement is for discharging): " + ", ".join(bad))
    if pl.orientation == -1:
        app.PrintPlain("  CP breaker bus1 is load oriented: P and Q multiplied by -1 "
                       "(export positive).")
    if pl.warnings:
        app.PrintPlain(f"  {len(pl.warnings)} warning(s): see the summary below / results.json")
    app.PrintPlain("=" * 72)
    if not SETUP_ONLY and (cfg.get("study") or {}).get("full", True):
        full_study(app, cfg, out_dir, tag)
    else:
        app.PrintPlain("  Next: eon_2_reactive_power_check.py")


def full_study(app, cfg, out_dir, tag):
    """
    After the cases (study.full: true): eon_2 (workbook, results.json,
    results.xlsx and the summary), eon_4 (report figures) and, with
    study.lf_plots, eon_6 (PowerFactory load flow plot per case and point).
    Each step is reported; a failing step does not stop the others.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    res_dir = ec.results_dir(cfg, "results", tag)
    st = cfg.get("study") or {}
    steps = [("check, results.json / results.xlsx and summary", "eon_2_reactive_power_check",
              lambda m: m.run(out_dir, os.path.join(res_dir, "eon_reactive_power.xlsx"))),
             ("report figures", "eon_4_capability_figures",
              lambda m: m.run(out_dir, os.path.join(res_dir, "Report figures")))]
    if st.get("lf_plots", True):
        steps.append(("load flow plots per case (graphics window must be open)", "eon_6_sld_export",
                      lambda m: m.run(app, tag)))
    for what, mod, fn in steps:
        app.PrintPlain(f"\n  Full study: {what}")
        try:
            sys.modules.pop(mod, None)
            sys.path.insert(0, here)
            m = __import__(mod)
            if hasattr(m, "_say"):
                m._say = app.PrintPlain
            if hasattr(m, "_warn"):
                m._warn = app.PrintWarn
            if hasattr(m, "e2"):
                m.e2._say, m.e2._warn = app.PrintPlain, app.PrintWarn
            fn(m)
        except Exception as exc:
            app.PrintWarn(f"  {what}: not completed ({exc}). Run {mod}.py on its own.")


main()
