# ==============================================================================
# EON: Reactive Power Capability, create and run the load flow cases
# ==============================================================================
# NBNL RfG compliance verification v2.0, 4.2.8 "Reactive power capability
# simulations"; Netcode elektriciteit Art. 3.19 (PPM). Requirements and case
# tables: netherlands_RfG_reactive_power.yaml. Project: eon_config.yaml.
#
# Per case (13 RfG cases for a PPM < 300 kV, the six-point procedure, and the
# capability sweeps for the diagrams) the script
#   * copies the base case into Study Cases\EON_<timestamp>\ with its own
#     operational scenario (a copy of the base case's), so every case can be
#     opened and checked in PowerFactory;
#   * sets P at the POC with the power-frequency controller (ElmSecctrl.psetp)
#     and Q with the station controller (ElmStactrl.qsetp);
#   * sets U at the POC by adjusting the external grid voltage setpoint until
#     the POC busbar is on target;
#   * runs the load flow (the base case's ComLdf settings: OLTC, reactive
#     power limits of the units, "Active Power Control: According to
#     Secondary Control" so the power-frequency controller acts);
#   * where the case's footnote allows it (Art. 3.19 sub 3 and 7, Art. 3.15
#     sub 9a), searches the HIGHEST P at which the required Q is delivered
#     without overloading a generating unit;
#   * records U, P, Q at the POC, unit loading and terminal voltage,
#     transformer taps.
# The capability sweeps run in one extra case ("EON sweeps").
#
# Output:  <paths.root>\EON Reactive Power\<EON run>\
#            eon_cases.csv          one row per load flow case
#            eon_manifest.json      settings, Pmax, elements, case definitions
# Then run eon_2_reactive_power_check.py (Excel, U-Q / P-Q diagrams, pass/fail).
#
# Usage: edit eon_config.yaml in this folder, point a ComPython object at this
# script and run it from PowerFactory. Needs PyYAML in PowerFactory's Python.
# ==============================================================================

import csv
import json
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
# supplied (lagging) at the POC, as in the FRT scripts. -1 for a controller
# with the opposite sign.
QSETP_SIGN = +1

# True = only create the study cases (setpoints written), run no load flow
SETUP_ONLY = False


# ==============================================================================

FIELDS = ["id", "group", "case", "name", "u_target", "p_target", "q_mode",
          "q_target_pu", "footnote", "p_min_allowed", "converged", "u_poc",
          "p_poc_mw", "q_poc_mvar", "p_setpoint_mw", "q_setpoint_mvar",
          "xnet_usetp", "p_final_pu", "p_reduced", "p_search_steps",
          "unit_loading_max_pct", "unit_loading_max_name", "unit_u_min_pu",
          "unit_u_max_pu", "unit_u_min_name", "unit_u_max_name", "n_units",
          "taps", "flags"]


def attr(obj, name, default=None):
    try:
        v = obj.GetAttribute(name)
        return default if v is None else v
    except Exception:
        return default


class Plant:
    """The PowerFactory objects and the load flow loop of one run."""

    def __init__(self, app, cfg):
        el, self.app, self.cfg = cfg["elements"], app, cfg
        self.rp = cfg["reactive_power"]
        self.pmax = float(cfg["plant"]["pmax_mw"])
        self.poc_bb = ec.find_element(app, "ElmTerm", el["poc_busbar"])
        self.poc_brk = ec.find_element(app, "ElmCoup", el["poc_breaker"])
        self.xnet = ec.find_element(app, "ElmXnet", el["external_grid"])
        self.sc = ec.find_element(app, "ElmStactrl", el["station_ctrl"])
        self.pfc = ec.find_element(app, "ElmSecctrl", el["pfc_ctrl"])
        self.patterns = el.get("inverters")
        self.orientation = None          # +1: bus1 P is export positive, -1: load oriented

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
        self.pfc.psetp = p_pu * self.pmax
        self.sc.qsetp = QSETP_SIGN * case["q_target"] * self.pmax
        ok, n_it = self.solve(case["u"])
        r = {"converged": ok, "u_iter": n_it, "p_setpoint_mw": p_pu * self.pmax,
             "q_setpoint_mvar": case["q_target"] * self.pmax,
             "xnet_usetp": float(self.xnet.usetp), "p_final_pu": p_pu}
        if not ok:
            return r
        p1, q1 = attr(self.poc_brk, "m:Psum:bus1", 0.0), attr(self.poc_brk, "m:Qsum:bus1", 0.0)
        if self.orientation is None and p_pu >= 0.5 and abs(p1) > 0.1 * p_pu * self.pmax:
            self.orientation = 1 if p1 > 0 else -1
        s = self.orientation or 1
        r.update(u_poc=attr(self.poc_bb, "m:u"), p_poc_mw=s * p1, q_poc_mvar=s * q1)
        units = ec.generating_units(self.app, self.patterns)
        load = [(attr(g, "c:loading", 0.0), g.loc_name) for g in units]
        uu = [(attr(g, "m:u1:bus1", attr(g, "m:u:bus1")), g.loc_name) for g in units]
        uu = [x for x in uu if x[0] is not None]
        r["n_units"] = len(units)
        if load:
            r["unit_loading_max_pct"], r["unit_loading_max_name"] = max(load)
        if uu:
            r["unit_u_min_pu"], r["unit_u_min_name"] = min(uu)
            r["unit_u_max_pu"], r["unit_u_max_name"] = max(uu)
        taps = {}
        for t in self.app.GetCalcRelevantObjects("*.ElmTr2") or []:
            if not getattr(t, "outserv", 0):
                taps[t.loc_name] = attr(t, "c:nntap", getattr(t, "nntap", None))
        r["taps"] = json.dumps(taps)
        return r

    def acceptable(self, case, r):
        """Converged, Q requirement met, no unit overloaded (used by the P search)."""
        if not r.get("converged"):
            return False
        tol = float(self.rp.get("q_tol_frac_pmax", 0.01)) * self.pmax
        q, mode = r["q_poc_mvar"], case["q_mode"]
        if mode == "max_lagging":
            q_ok = q >= case["q_target"] * self.pmax - tol
        elif mode == "max_leading":
            q_ok = q <= case["q_target"] * self.pmax + tol
        elif mode == "min_0.2_lagging":
            q_ok = q >= 0.2 * self.pmax - tol
        elif mode in ("zero",):
            q_ok = abs(q) <= tol
        else:
            q_ok = True
        load_ok = r.get("unit_loading_max_pct", 0.0) <= float(self.rp.get("loading_max_pct", 100.0)) + 1e-6
        return q_ok and load_ok

    def run_case(self, case):
        """
        One case. With a footnote that allows a P reduction: if the case does
        not pass at its P, bisection between the lowest allowed P and the
        case P for the highest P that passes; the case is left at that P.
        """
        r = self.run_point(case, case["p"])
        flags, steps = [], 0
        if case["p_reduction_allowed"] and not self.acceptable(case, r):
            lo = case["p_min"] if case["p_min"] is not None else float(self.rp.get("p_search_min", 0.5))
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
            else:
                r = r_lo
                flags.append(f"requirement not met even at the lowest P tried "
                             f"({lo * 100:.1f} % Pmax)")
        r["p_reduced"] = r["p_final_pu"] < case["p"] - 1e-9
        r["p_search_steps"] = steps
        if not r.get("converged"):
            flags.append("load flow did not converge / POC voltage not reached")
        r["flags"] = " | ".join(flags)
        return r


def row_for(case, r):
    row = {"id": case["id"], "group": case["group"], "case": case.get("case"),
           "name": case["name"], "u_target": case["u"], "p_target": case["p"],
           "q_mode": case["q_mode"], "q_target_pu": case["q_target"],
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
    app.PrintPlain(f"  Pmax {pl.pmax:g} MW, POC {cfg['plant']['poc_voltage_kv']:g} kV, "
                   f"case table '{table}'")
    app.PrintPlain(f"  Cases: {n_rfg} RfG, {n_six} six-point, {n_sw} sweep points\n")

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
        return sc, scen

    def close_case(sc, scen):
        if scen is not None:
            try:
                scen.Save()
            except Exception as exc:
                app.PrintWarn(f"    scenario not saved: {exc}")
        sc.Deactivate()

    rows = []
    for case in [c for c in cases if c["group"] in ("rfg", "six")]:
        sc, scen = new_case(case["name"])
        try:
            if SETUP_ONLY:
                pl.pfc.psetp = case["p"] * pl.pmax
                pl.sc.qsetp = QSETP_SIGN * case["q_target"] * pl.pmax
                r = {"flags": "setup only"}
            else:
                r = pl.run_case(case)
        except Exception as exc:
            r = {"converged": False, "flags": f"ERROR {exc}"}
        finally:
            close_case(sc, scen)
        rows.append(row_for(case, r))
        q = r.get("q_poc_mvar")
        app.PrintPlain(f"  {case['id']:4s} U {case['u']:.3f}  P {case['p'] * 100:5.1f} %  "
                       f"{case['q_mode']:16s} -> "
                       + ("not converged" if not r.get("converged") else
                          f"U {r['u_poc']:.4f}  P {r['p_poc_mw']:.2f} MW  Q {q:.2f} Mvar  "
                          f"load {r.get('unit_loading_max_pct', 0):.1f} %")
                       + (f"   [{r['flags']}]" if r.get("flags") else ""))

    sweeps = [c for c in cases if c["group"].startswith("sweep")]
    if sweeps and not SETUP_ONLY:
        app.PrintPlain(f"\n  Capability sweeps ({len(sweeps)} load flows) in 'EON sweeps'")
        sc, scen = new_case("EON sweeps")
        try:
            for case in sweeps:
                try:
                    r = pl.run_point(case, case["p"])
                    r.update(p_reduced=False, p_search_steps=0,
                             flags="" if r.get("converged") else "not converged")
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
        "project": cfg.get("project"), "plant": cfg["plant"],
        "requirements_file": cfg["requirements"]["file"], "case_table": table,
        "requirements": req, "reactive_power": cfg["reactive_power"],
        "elements": cfg["elements"], "qsetp_sign": QSETP_SIGN,
        "poc_bus1_orientation": pl.orientation, "setup_only": SETUP_ONLY,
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
