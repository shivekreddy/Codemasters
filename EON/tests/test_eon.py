"""
Tests for the EON reactive power capability scripts (no PowerFactory needed).

  * requirements: U-Q/Pmax and P-Q/Pmax profiles (Netcode Art. 3.19)
  * case list: the 13 RfG cases for a PPM < 300 kV, six-point procedure, sweeps
  * eon_1 load flow loop on a fake plant with a converter current limit:
    CP voltage iteration, the maximum P search within the footnote allowance
  * eon_2 evaluation and workbook

Run:  python -m pytest EON/tests -q
"""

import ast
import csv
import json
import math
import os
import sys
import types

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
EON = os.path.dirname(HERE)
sys.path.insert(0, EON)
import eon_common as ec                                          # noqa: E402

REQ = ec.load_yaml(os.path.join(EON, "netherlands_RfG_reactive_power.yaml"))
PMAX = 189.6


def cfg(**rp):
    base = {"plant": {"pmax_mw": PMAX, "cp_voltage_kv": 110.0, "module": "ppm"},
            "requirements": {"file": "netherlands_RfG_reactive_power.yaml", "table": None},
            "elements": {"base_case": "Base", "cp_busbar": "CP", "cp_breaker": "BRK",
                         "external_grid": "Grid", "station_ctrl": "SC", "pfc_ctrl": "PFC",
                         "inverters": None},
            "paths": {"root": "/tmp/unused"},
            "reactive_power": {"reference_case": True, "split_case_13": True,
                               "six_point": True, "six_point_p": [0.15, 0.40, 0.80], "six_point_u": 1.0,
                               "sweeps": True, "sweep_pq_p": [0.0, 0.5, 1.0],
                               "sweep_uq_u": [0.9, 1.0, 1.1], "sweep_q_request": 0.45,
                               "u_tol_pu": 0.001, "u_max_iter": 15, "p_search_min": 0.5,
                               "p_search_iter": 8, "q_tol_mvar": 0.01,
                               "p_tol_frac_pmax": 0.001,
                               "inverter_u_range_pu": [0.85, 1.10], "inverter_imax_pu": 1.0}}
    base["reactive_power"].update(rp)
    return base


# ==============================================================================
# Requirements and case list
# ==============================================================================

@pytest.mark.parametrize("u,d,q", [
    (0.90, "supply", 0.33), (1.05, "supply", 0.33), (1.075, "supply", 0.165), (1.10, "supply", 0.0),
    (0.90, "absorb", 0.0), (0.925, "absorb", 0.165), (0.95, "absorb", 0.33), (1.10, "absorb", 0.33),
])
def test_uq_profile_art_3_19(u, d, q):
    assert ec.q_required(REQ, "ppm_lt_300kV", "ppm", u, 1.0, d) == pytest.approx(q)


@pytest.mark.parametrize("p,q", [(0.0, 0.0), (0.1, 0.165), (0.15, 0.2475), (0.2, 0.33), (1.0, 0.33)])
def test_pq_profile_art_3_19(p, q):
    for d in ("supply", "absorb"):
        assert ec.q_required(REQ, "ppm_lt_300kV", "ppm", 1.0, p, d) == pytest.approx(q)


def test_case_table_selection():
    c = cfg()
    assert ec.case_table_name(c, REQ) == "ppm_lt_300kV"
    c["plant"]["cp_voltage_kv"] = 380.0
    assert ec.case_table_name(c, REQ) == "ppm_ge_300kV"


def test_rfg_cases_reference_and_case_13_split():
    cases = ec.case_list(cfg(), REQ, "ppm_lt_300kV")
    rfg = [c for c in cases if c["group"] == "rfg"]
    t = {c["id"]: c for c in rfg}
    assert [c["id"] for c in rfg] == [f"C{k:02d}" for k in range(0, 13)] + ["C13A", "C13B"]
    assert t["C00"]["u"] == 1.0 and t["C00"]["p"] == 1.0 and t["C00"]["q_mode"] == "zero"
    assert ec.is_reference(t["C00"]) and ec.is_reference({"id": "N"})
    assert all(c["mode"] == "discharging" for c in cases)
    assert t["C01"]["q_target"] == pytest.approx(-0.33) and t["C01"]["p_min"] == 0.93
    assert t["C02"]["q_target"] == pytest.approx(0.33)
    assert t["C06"]["u"] == 1.10 and t["C06"]["q_target"] == pytest.approx(-0.33)
    assert t["C07"]["q_target"] == 0.0 and not t["C07"]["p_reduction_allowed"]
    assert t["C09"]["footnote"] == "2" and t["C09"]["p_min"] is None and t["C09"]["p_reduction_allowed"]
    assert t["C11"]["q_mode"] == "min_0.2_lagging" and t["C11"]["q_target"] == pytest.approx(0.33)
    # footnote 3 (Art. 3.13 lid 9) applies below 110 kV only: dropped at 110 kV
    assert t["C13A"]["footnote"] is None and not t["C13A"]["p_reduction_allowed"]
    assert t["C13A"]["q_target"] == 0.0
    c66 = cfg()
    c66["plant"]["cp_voltage_kv"] = 66.0
    t66 = {c["id"]: c for c in ec.case_list(c66, REQ, "ppm_lt_300kV")}
    assert t66["C13A"]["footnote"] == "3" and t66["C13A"]["p_min"] == 0.80
    assert t["C13B"]["q_mode"] == "none_lagging" and t["C13B"]["q_target"] == pytest.approx(0.33)
    assert t["C03"]["q_target"] == pytest.approx(-0.33) and t["C03"]["p"] == 0.2
    # the plain grid code table: 13 cases
    plain = ec.case_list(cfg(reference_case=False, split_case_13=False, six_point=False,
                             sweeps=False), REQ, "ppm_lt_300kV")
    assert len(plain) == 13


def test_six_points_and_range_check():
    six = [c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "six"]
    assert [(c["p"], c["q_mode"]) for c in six] == [
        (0.15, "max_leading"), (0.15, "max_lagging"), (0.40, "max_leading"),
        (0.40, "max_lagging"), (0.80, "max_leading"), (0.80, "max_lagging")]
    assert six[1]["q_target"] == pytest.approx(0.2475)      # P-Q profile at 15 % P
    with pytest.raises(RuntimeError):
        ec.case_list(cfg(six_point_p=[0.25, 0.40, 0.80]), REQ, "ppm_lt_300kV")


# ==============================================================================
# eon_1 on a fake plant
# ==============================================================================

SMAX = 1.06 * PMAX          # converter rating: P = 1.0 and Q = 0.33 do NOT fit (sqrt(1.1089) = 1.053)
X_GRID = 0.05               # dU [pu] per Pmax of Q at the CP
DU_TERM = 0.0               # inverter terminal voltage above the CP voltage [pu] ...
KU_P = 0.0                  # ... plus this per MW exported (voltage rise, as Ridderkerk)


class Obj:
    def __init__(self, name, **a):
        self.loc_name, self.outserv = name, 0
        self.__dict__.update(a)
        self.res = {}

    def GetAttribute(self, k):
        if k in self.res:
            return self.res[k]
        raise AttributeError(k)

    def GetClassName(self):
        return "ElmGenstat"

    def GetAttributeUnit(self, k):
        return getattr(self, "units", {}).get(k, "")


class FakePF:
    """Load flow: P and Q at the CP follow the setpoints within the converter
    rating (Q priority, P curtailed only by the setpoint); U at the CP =
    external grid setpoint + X_GRID x Q/Pmax."""

    def __init__(self, kw=False, q_sign=1, p_fixed=None):
        self.k = 1e-3 if kw else 1.0          # project in kW / kvar: setpoints and results
        self.q_sign = q_sign                  # -1: qsetp positive = Q absorbed (as Ridderkerk)
        self.printed = []
        self.p_fixed = p_fixed                # P at the dispatch, setpoint ignored (PFC not active)
        self.bb, self.brk = Obj("CP"), Obj("BRK")
        self.xnet = Obj("Grid", usetp=1.0)
        self.sc, self.pfc = Obj("SC", qsetp=0.0), Obj("PFC", psetp=0.0)
        self.inv = Obj("INV")
        if kw:
            self.pfc.units, self.sc.units = {"psetp": "kW"}, {"qsetp": "kvar"}
            self.brk.units = {"m:Psum:bus1": "kW", "m:Qsum:bus1": "kvar"}
        self.ldf = types.SimpleNamespace(Execute=self.solve)
        self.n_lf = 0

    def solve(self):
        self.n_lf += 1
        p, q = self.pfc.psetp * self.k, self.q_sign * self.sc.qsetp * self.k
        if self.p_fixed is not None:
            p = self.p_fixed
        q_cap = math.sqrt(max(SMAX ** 2 - p ** 2, 0.0))
        q = max(-q_cap, min(q_cap, q))
        s = math.hypot(p, q)
        self.bb.res["m:u"] = self.xnet.usetp + X_GRID * q / PMAX
        self.brk.res.update({"m:Psum:bus1": -p / self.k, "m:Qsum:bus1": -q / self.k})  # load oriented
        self.inv.res.update({"c:loading": s / SMAX * 100.0,
                             "m:Psum:bus1": p, "m:Qsum:bus1": q,
                             "m:u1:bus1": self.bb.res["m:u"] + DU_TERM + KU_P * p})
        return 0

    # PowerFactory application API used by eon_1 / eon_common
    def GetFromStudyCase(self, name):
        return self.ldf

    def GetCalcRelevantObjects(self, pat):
        return [self.inv] if pat == "*.ElmGenstat" else []

    def GetProjectFolder(self, key):
        return None

    def PrintPlain(self, t):
        self.printed.append(t)


def load_eon1():
    pf = types.ModuleType("powerfactory")
    pf.GetApplication = lambda: None
    sys.modules["powerfactory"] = pf
    path = os.path.join(EON, "eon_1_reactive_power_cases.py")
    tree = ast.parse(open(path, encoding="utf-8").read())
    tree.body = [n for n in tree.body if not (isinstance(n, ast.Expr) and isinstance(n.value, ast.Call))]
    ns = {"__file__": path, "__name__": "eon1"}
    exec(compile(tree, path, "exec"), ns)
    return ns


def plant(ns, app):
    pl = ns["Plant"].__new__(ns["Plant"])
    pl.app, pl.cfg, pl.rp, pl.pmax = app, cfg(), cfg()["reactive_power"], PMAX
    pl.cp_bb, pl.cp_brk, pl.xnet, pl.sc, pl.pfc = app.bb, app.brk, app.xnet, app.sc, app.pfc
    pl.patterns, pl.orientation = None, None
    pl.f_psetp = ns["to_mega"](app.pfc, "psetp")
    pl.f_qsetp = ns["to_mega"](app.sc, "qsetp")
    pl.f_p = ns["to_mega"](app.brk, "m:Psum:bus1")
    pl.f_q = ns["to_mega"](app.brk, "m:Qsum:bus1")
    pl.u_band, pl.imax = [0.85, 1.10], 1.0
    pl.qsign, pl.notes, pl.warnings = None, [], []
    return pl


def test_voltage_iteration_and_orientation():
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    case = {c["case"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"}[7]
    r = pl.run_case(case)                     # U 1.10, P 100 %, Q 0
    assert r["converged"] and r["u_cp"] == pytest.approx(1.10, abs=0.001)
    assert pl.orientation == -1 and r["p_cp_mw"] == pytest.approx(PMAX)
    assert not r["p_reduced"]


def test_max_p_search_within_footnote_1():
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    case = {c["case"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"}[2]
    r = pl.run_case(case)                     # U 1.0, P 100 %, max lagging, footnote 1
    p_exp = math.sqrt(SMAX ** 2 - (0.33 * PMAX) ** 2) / PMAX      # 1.0074 -> capped by P 100 %? no:
    # with SMAX = 1.06 Pmax, P = 1.0 and Q = 0.33 need 1.053 Pmax: it fits, no reduction
    assert r["p_final_pu"] == 1.0 and not r["p_reduced"]
    assert r["q_cp_mvar"] == pytest.approx(0.33 * PMAX)
    assert p_exp > 1.0


def test_max_p_search_reduces_p(monkeypatch):
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1.03 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    case = {c["case"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"}[2]
    r = pl.run_case(case)
    p_true = math.sqrt((1.03 * PMAX) ** 2 - (0.33 * PMAX - 0.01) ** 2) / PMAX   # Q within 0.01 Mvar
    assert r["p_reduced"] and 0.93 <= r["p_final_pu"] <= p_true + 1e-9
    assert r["p_final_pu"] == pytest.approx(p_true, abs=0.07 / 2 ** 8 + 1e-6)
    assert "P reduced" in r["flags"]


def test_requirement_not_met_at_footnote_floor(monkeypatch):
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 0.95 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    case = {c["case"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"}[2]
    r = pl.run_case(case)
    assert r["p_final_pu"] == pytest.approx(0.93) and "not met" in r["flags"]


# ==============================================================================
# eon_2 evaluation and workbook
# ==============================================================================

import eon_2_reactive_power_check as e2                          # noqa: E402


def write_run(folder, rows, cases):
    fields = load_eon1()["FIELDS"]
    with open(os.path.join(folder, "eon_cases.csv"), "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)
    c = cfg()
    man = {"run_tag": "EON_test", "plant": c["plant"], "case_table": "ppm_lt_300kV",
           "requirements": REQ, "reactive_power": c["reactive_power"], "cases": cases}
    with open(os.path.join(folder, "eon_manifest.json"), "w") as f:
        json.dump(man, f)


def simulated_rows(smax):
    """Every case run on the fake plant with converter rating smax."""
    global SMAX
    old, SMAX = SMAX, smax
    try:
        ns, app = load_eon1(), FakePF()
        pl = plant(ns, app)
        cases = ec.case_list(cfg(), REQ, "ppm_lt_300kV")
        rows = []
        for c in cases:
            r = pl.run_case(c) if c["group"] in ("rfg", "six") else pl.run_point(c, c["p"])
            r.setdefault("p_reduced", False)
            rows.append(ns["row_for"](c, r))
        return rows, cases
    finally:
        SMAX = old


def test_check_all_pass_with_sufficient_rating(tmp_path):
    rows, cases = simulated_rows(1.06 * PMAX)
    write_run(str(tmp_path), rows, cases)
    rr, man = e2.load_run(str(tmp_path))
    res = {r["id"]: e2.evaluate(r, man)["result"] for r in rr if r["group"] in ("rfg", "six")}
    assert set(res.values()) == {"PASS"}, res
    out = os.path.join(str(tmp_path), "out.xlsx")
    assert e2.run(str(tmp_path), out) == 0
    import openpyxl
    wb = openpyxl.load_workbook(out)
    assert wb.sheetnames[0] == "Summary" and "Cases discharging" in wb.sheetnames
    assert "Points discharging" in wb.sheetnames and "Cases charging" not in wb.sheetnames
    import eon_4_capability_figures as e4
    figs = os.path.join(str(tmp_path), "Report figures")
    assert e4.run(str(tmp_path), figs) == 0
    for f in ("fig_uq_overview.png", "fig_pq_overview.png", "case_C07.png", "case_C03.png",
              "captions.txt"):
        assert os.path.isfile(os.path.join(figs, f)), f
    cap = open(os.path.join(figs, "captions.txt"), encoding="utf-8").read()
    assert "case_C07.png: Case 7: U 1.10 pu, P 100 %, Q 0. Fulfilled" in cap


def test_check_fails_with_small_rating(tmp_path):
    rows, cases = simulated_rows(0.95 * PMAX)
    write_run(str(tmp_path), rows, cases)
    rr, man = e2.load_run(str(tmp_path))
    res = {r["id"]: e2.evaluate(r, man) for r in rr if r["group"] == "rfg"}
    assert res["C02"]["result"] == "FAIL" and not res["C02"]["checks"]["Q"]
    # full P alone overloads a 0.95 Pmax converter: fails on unit loading
    assert res["C07"]["result"] == "FAIL" and not res["C07"]["checks"]["Imax"]
    assert res["C03"]["result"] == "PASS"            # 20 % P with 0.33 Q fits


def test_p_not_at_setpoint_flagged():
    man = {"plant": {"pmax_mw": PMAX}, "reactive_power": cfg()["reactive_power"]}
    r = {"converged": True, "u_cp": 1.0, "u_target": 1.0, "p_cp_mw": 150.0, "p_target": 1.0,
         "p_setpoint_mw": PMAX, "q_cp_mvar": 0.0, "q_mode": "zero", "q_target_pu": 0.0,
         "footnote": None, "p_reduced": False, "p_min_allowed": None,
         "unit_loading_max_pct": 80.0}
    e = e2.evaluate(r, man)
    assert e["result"] == "FAIL" and any("Secondary Control" in f for f in e["flags"])


# ==============================================================================
# Pmax search
# ==============================================================================

def test_pmax_search_finds_highest_passing_pmax(monkeypatch):
    """Inverter rating 200 MVA. Case 7 (U 1.1 pu, P 100 %, Q 0) allows Pmax up to
    200 MW, but case 13B (U 0.85 pu, P down to 0.80 Pmax, max lagging Q) needs a
    current I = S / U: Pmax x sqrt(0.8^2 + q^2) / 0.85 <= 200, which binds
    first. So Pmax = that value within the search step, limited by Imax in 13B."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 200.0)
    ns, app = load_eon1(), FakePF()
    app.inv.sgn, app.inv.ngnum = 200.0, 1
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["pmax_search"] = {"min_mw": None, "max_mw": 250.0, "tol_mw": 0.1,
                             "scan_above_mw": 0}
    pl.pmax = None
    c66 = cfg()
    c66["plant"]["cp_voltage_kv"] = 66.0             # footnote 3 applies below 110 kV
    rfg = [c for c in ec.case_list(c66, REQ, "ppm_lt_300kV") if c["group"] == "rfg"]
    q13 = next(c["q_target"] for c in rfg if c["id"] == "C13B")
    expect = 200.0 * 0.85 / math.hypot(0.8, q13)
    lines = []
    pmax, limiting, log, note = pl.search_pmax(rfg, lines.append)
    assert expect - 0.2 <= pmax <= expect + 1e-6
    assert limiting.startswith("C13B") and "Imax" in limiting and note is None
    assert log[0][0] == 250.0 and not log[0][1]          # upper bound = pmax_search.max_mw
    assert log[1][0] == 12.5 and log[1][1]               # lower bound = 5 % of the upper
    assert all(ok == (p <= expect + 1e-6) for p, ok, _ in log)


def test_pmax_search_fails_below_bracket(monkeypatch):
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 50.0)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["pmax_search"] = {"min_mw": 100.0, "max_mw": 200.0}
    rfg = [c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"]
    with pytest.raises(RuntimeError, match="fail even at Pmax"):
        pl.search_pmax(rfg, lambda s: None)


def test_units_kw_project():
    """Project in kW / kvar: setpoints written and results read in MW / Mvar."""
    ns, app = load_eon1(), FakePF(kw=True)
    pl = plant(ns, app)
    case = {c["id"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV")}["C02"]
    r = pl.run_case(case)
    assert app.pfc.psetp == pytest.approx(PMAX * 1000)            # kW in the model
    assert r["p_cp_mw"] == pytest.approx(PMAX) and r["q_cp_mvar"] == pytest.approx(0.33 * PMAX)


def test_pmax_limited_by_inverter_terminal_voltage(monkeypatch):
    """As Ridderkerk PV (DNV memo Rev D): 2.99 MW installed, the inverter
    terminal voltage rises with the exported P; at U_CP = 1.10 pu it reaches
    the inverter limit 1.10 pu at 0.95 MW. Case 6 (footnote 1) may reduce P;
    case 7 (Q = 0, no reduction) sets Pmax = 0.95 MW."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 3.25)
    monkeypatch.setattr(sys.modules[__name__], "DU_TERM", -0.02)
    monkeypatch.setattr(sys.modules[__name__], "KU_P", 0.02 / 0.95)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["plant"]["installed_mw"] = 2.99
    pl.cfg["pmax_search"] = {"tol_mw": 0.001}
    pl.pmax = None
    pl.u_band = [0.80, 1.10]          # lower limit not binding in this fake
    rfg = [c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"]
    pmax, limiting, log, note = pl.search_pmax(rfg, lambda s: None)
    # 1.10 pu reached at 0.95 MW; the limit is applied with 0.5 mV tolerance
    # (1.10 shown as 1.10 passes) and U_CP within +/-0.001 pu: 0.95-0.975 MW
    assert 0.95 - 0.002 <= pmax <= 0.975
    assert limiting.startswith("C07") and "Umax" in limiting


def test_q_sign_detected_and_flipped():
    """Station controller with qsetp positive = Q absorbed (Ridderkerk model):
    the first load flow with a Q target shows a mirrored Q; the sign is
    flipped, reported, and the case reaches its target."""
    ns, app = load_eon1(), FakePF(q_sign=-1)
    pl = plant(ns, app)
    case = {c["id"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV")}["C01"]
    r = pl.run_case(case)
    assert pl.qsign == -1 and "ABSORBED" in pl.notes[0] and app.printed
    assert r["q_cp_mvar"] == pytest.approx(-0.33 * PMAX) and not r["p_reduced"]
    r2 = pl.run_case({c["id"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV")}["C02"])
    assert r2["q_cp_mvar"] == pytest.approx(0.33 * PMAX)


def test_lower_bound_search_stops(monkeypatch):
    """A plant that never passes: the lower bound is halved down to 1 % of the
    upper bound only, then the search stops with an error (no endless loop)."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1e-6)    # no capability at all
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["pmax_search"] = {"max_mw": 100.0}
    rfg = [c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"]
    lines = []
    with pytest.raises(RuntimeError, match="fail even at Pmax"):
        pl.search_pmax(rfg, lines.append)
    assert len(lines) <= 2 + 3                      # 100, 5, 2.5, 1.25 (>= 1 % = 1.0)


def test_check_controls_passes_on_working_model():
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    lines = []
    pl.check_controls(PMAX, lines.append)
    assert any("results read" in l for l in lines)


def test_check_controls_p_setpoint_ignored():
    """HVC run: P at the CP stayed at the inverter dispatch (58.8 MW) whatever
    the setpoint: the check stops with the load flow setting to change."""
    ns, app = load_eon1(), FakePF(p_fixed=58.8)
    pl = plant(ns, app)
    with pytest.raises(RuntimeError, match="According to Secondary Control"):
        pl.check_controls(71.456, lambda s: None)


def test_p_above_setpoint_fails_case():
    """P must follow the setpoint both ways: 58.6 MW in a 20 % case fails."""
    ns, app = load_eon1(), FakePF(p_fixed=58.6)
    pl = plant(ns, app)
    pl.pmax = 59.0
    case = {c["id"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV")}["C03"]
    r = pl.run_point(case, case["p"])
    assert not pl.acceptable(case, r)


def test_inverter_pattern_as_single_name():
    """elements.inverters given as one name (not a list) still matches."""
    app = FakePF()
    assert ec.generating_units(app, "inv") == [app.inv]
    assert ec.generating_units(app, "INV*") == [app.inv]
    assert ec.generating_units(app, "TS1-A PV1") == []


def test_check_stops_when_terminal_voltage_out_of_band_at_no_load(monkeypatch):
    """Ridderkerk at nominal tap: 1.10 pu at the CP gives 1.155 pu at the
    inverters even with no P: the check stops and points to the taps."""
    monkeypatch.setattr(sys.modules[__name__], "DU_TERM", 0.055)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    lines = []
    with pytest.raises(RuntimeError, match="taps"):
        pl.check_controls(PMAX, lines.append)
    assert any("CP 1.10 pu" in l and "1.155" in l for l in lines)


class Tr(Obj):
    def GetClassName(self):
        return "ElmTr2"


def test_apply_taps():
    ns, app = load_eon1(), FakePF()
    t1, t2 = Tr("Peterselieweg 2.5 MVA Tx", nntap=0), Tr("Bieslookweg 2.5 MVA Tx", nntap=0)
    app.GetCalcRelevantObjects = lambda pat: [t1, t2] if pat == "*.ElmTr2" else (
        [app.inv] if pat == "*.ElmGenstat" else [])
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["elements"]["tap_positions"] = {"*2.5 MVA Tx": 2}
    done = pl.apply_taps()
    assert t1.nntap == 2 and t2.nntap == 2 and len(done) == 2
    t1.typ_id = types.SimpleNamespace(nntap0=3)
    pl.cfg["elements"]["tap_positions"] = {"Peterselieweg*": "+2"}
    pl.apply_taps()
    assert t1.nntap == 5                       # neutral 3 + 2
    pl.cfg["elements"]["tap_positions"] = {"nothing*": 1}
    with pytest.raises(RuntimeError, match="no transformer"):
        pl.apply_taps()


def test_voltage_checked_at_busbars():
    """inverter_u_busbars: the limit is read at the LV station busbars."""
    ns, app = load_eon1(), FakePF()
    zvk = Obj("ZVK 3")
    zvk.res["m:u"] = 1.100
    app.GetCalcRelevantObjects = lambda pat: [zvk] if pat == "*.ElmTerm" else (
        [app.inv] if pat == "*.ElmGenstat" else [])
    pl = plant(ns, app)
    pl.rp = dict(pl.rp, inverter_u_busbars=["ZVK*"])
    case = {c["id"]: c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV")}["C07"]
    r = pl.run_point(case, 1.0)
    assert r["unit_u_max_pu"] == 1.100 and r["unit_u_max_name"] == "ZVK 3"


def test_inverter_s_from_model_rating_is_binding():
    """Rating in the model (sgn x ngnum) 0.9 Pmax: at U 1.0 pu, S and I are both
    1/0.9 pu of the rating (I = S / U), so both limits fail; c:loading (here the
    converter limit) is not used as the current."""
    ns, app = load_eon1(), FakePF()
    app.inv.sgn, app.inv.ngnum = 0.9 * PMAX / 2, 2
    pl = plant(ns, app)
    case = {"id": "C07", "name": "C07", "u": 1.0, "p": 1.0, "q_mode": "zero", "q_target": 0.0,
            "footnote": None, "p_reduction_allowed": False, "p_min": None, "group": "rfg"}
    r = pl.run_point(case, 1.0)
    assert r["unit_smax_pu"] == pytest.approx(1 / 0.9)
    assert r["unit_imax_pu"] == pytest.approx(1 / 0.9) and r["unit_imax_basis"] == "S / U"
    assert r["unit_loading_max_pct"] < 100.0
    assert "Imax" in (pl.inverter_violation(r) or "")
    man = {"plant": {"pmax_mw": PMAX}, "reactive_power": cfg()["reactive_power"]}
    row = ns["row_for"](case, dict(r, p_reduced=False))
    for k in ("u_cp", "u_target", "p_target", "p_cp_mw", "q_cp_mvar", "unit_u_min_pu",
              "unit_u_max_pu", "unit_imax_pu", "unit_smax_pu", "q_target_pu", "p_setpoint_mw"):
        row[k] = None if row.get(k) in (None, "") else float(row[k])
    row.update(converged=True, p_reduced=False)
    e = e2.evaluate(row, man)
    assert e["result"] == "FAIL" and not e["checks"]["Smax"] and not e["checks"]["Imax"]


def test_q_one_sided_at_solver_accuracy():
    man = {"plant": {"pmax_mw": PMAX}, "reactive_power": cfg()["reactive_power"]}
    base = {"converged": True, "u_cp": 1.0, "u_target": 1.0, "p_cp_mw": PMAX, "p_target": 1.0,
            "p_setpoint_mw": PMAX, "q_mode": "max_lagging", "q_target_pu": 0.33,
            "footnote": None, "p_reduced": False, "p_min_allowed": None}
    q = 0.33 * PMAX
    assert e2.evaluate(dict(base, q_cp_mvar=q - 0.005), man)["checks"]["Q"]
    assert not e2.evaluate(dict(base, q_cp_mvar=q - 0.05), man)["checks"]["Q"]
    assert e2.evaluate(dict(base, q_cp_mvar=q + 5.0), man)["checks"]["Q"]   # more is fine


def test_pmax_text_bracket_contracted_voltage_limited():
    man = {"plant": {"pmax_mw": 0.95},
           "pmax": {"mode": "determined", "tol_mw": 0.0015, "last_pass_mw": 0.95,
                    "first_fail_mw": 0.9515, "limiting_case": "C07: Umax", "contracted_mw": 1.0,
                    "voltage_limited": True, "upper_bound_mw": 2.99}}
    t = e2.pmax_text(man)
    assert "first fail 0.952" in t and "NOT met" in t and "VOLTAGE-LIMITED" in t


def test_capability_stops_at_inverter_limit():
    """Leading capability at full P: with the converter's own Q limit it is the
    plant Q limit; with an inverter current limit of 0.99 pu it stops at Imax."""
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.qsign = 1
    case = {"id": "C01", "name": "C01", "u": 1.0, "p": 1.0, "q_mode": "max_leading", "q_target": 0.0}
    q_cap = math.sqrt(SMAX ** 2 - PMAX ** 2)
    q, stop, r = pl.capability(case, 1.0, -1)
    assert q == pytest.approx(-q_cap, rel=1e-6) and stop.startswith("Q limit")
    pl.imax = 0.99
    q, stop, r = pl.capability(case, 1.0, -1)
    assert stop == "Imax" and r["unit_imax_pu"] <= 0.99 + 1e-6
    q_lim = math.sqrt((0.99 * SMAX) ** 2 - PMAX ** 2)
    assert q_lim - 0.45 * PMAX / 2 ** 7 <= -q <= q_lim + 1e-6


# ==============================================================================
# eon_3: element loading
# ==============================================================================

def test_element_loading_csv(tmp_path):
    import eon_3_element_loading as e3
    assert sorted(["PV 10", "PV 2"], key=e3.natural) == ["PV 2", "PV 10"]
    cases = [{"id": "C07", "name": "EON C07", "u": 1.1, "p": 1.0, "q_mode": "zero"}]
    assert e3.case_title("EON C07", cases) == "Case 07: U 1.10 pu, P 100 % Pmax, Q 0"
    assert e3.case_short("EON C07", cases) == "07"
    ch = [{"id": "C07-CH", "name": "EON CH C07", "mode": "charging", "u": 1.1, "p": -1.0,
           "q_mode": "zero"}]
    assert e3.case_short("EON CH C07", ch) == "07 ch"
    assert e3.case_title("EON CH C07", ch) == "Case 07: U 1.10 pu, P -100 % Pmax, Q 0, charging"
    res = [{"short": "7", "converged": True,
            "groups": [("Transformers", [("TR1", "150/33 kV", 95.04)]),
                       ("Generating units", [("PV 10", "SUN", 101.0), ("PV 2", "SUN", 85.0)])]},
           {"short": "8", "converged": False, "groups": []}]
    out = os.path.join(str(tmp_path), "el.csv")
    e3.write_csv(res, out)
    with open(out, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    assert rows[0] == ["Group", "Element", "Type", "7", "8", "Max"]
    assert rows[1] == ["Transformers", "TR1", "150/33 kV", "95.0", "", "95.0"]
    assert [r[1] for r in rows[2:]] == ["PV 2", "PV 10"]


def test_case_caption_reduced_and_limiting():
    import eon_4_capability_figures as e4
    man = {"plant": {"pmax_mw": PMAX}, "reactive_power": cfg()["reactive_power"],
           "pmax": {"limiting_case": "C07 (U 1.100): Umax"}}
    base = {"converged": True, "u_cp": 1.0, "u_target": 1.0, "p_target": 1.0,
            "p_setpoint_mw": 0.98 * PMAX, "footnote": "1", "p_min_allowed": 0.93,
            "unit_imax_pu": 1.0, "unit_u_min_pu": 1.0, "unit_u_max_pu": 1.02, "flags": ""}
    r = dict(base, id="C02", q_mode="max_lagging", q_target_pu=0.33, q_cp_mvar=0.331 * PMAX,
             p_cp_mw=0.98 * PMAX, p_reduced=True)
    assert e4.case_caption(r, man) == ("Case 2: U 1.00 pu, P 100 %, Q max lagging. Fulfilled with "
                                       "P reduced to 98.0 % (footnote 1); limiting: inverter current.")
    r = dict(base, id="C07", u_target=1.1, u_cp=1.1, footnote=None, q_mode="zero", q_target_pu=0.0,
             q_cp_mvar=0.0, p_cp_mw=PMAX, p_setpoint_mw=PMAX, p_reduced=False,
             unit_imax_pu=0.9, unit_u_max_pu=1.0995)
    assert e4.case_caption(r, man) == ("Case 7: U 1.10 pu, P 100 %, Q 0. Fulfilled; limiting: "
                                       "inverter Umax, margin 0.0005 pu. This case limits Pmax.")


def test_sweep_capability_reduces_p_where_footnote_allows(monkeypatch):
    """U-Q sweep at U 1.0 pu, lagging: at full P a 1.03 Pmax converter reaches
    only 0.247 Pmax < 0.33; case 2 (footnote 1) allows P down to 0.93, so P is
    reduced until 0.33 is met and the capability is taken there."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1.03 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.qsign = 1
    rfg = [c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["group"] == "rfg"]
    pt = {"id": "UQ1000lag", "group": "sweep_uq", "name": "s", "u": 1.0, "p": 1.0,
          "q_mode": "request_lag", "q_target": 0.45, "footnote": None,
          "p_reduction_allowed": False, "p_min": None}
    stop, r = pl.sweep_capability(pt, 1, 0.33, rfg)
    p_exp = math.sqrt((1.03 * PMAX) ** 2 - (0.33 * PMAX) ** 2) / PMAX
    assert "P reduced" in stop and 0.93 <= r["p_final_pu"] <= p_exp + 1e-9
    assert r["q_cp_mvar"] >= 0.33 * PMAX - 0.01
    stop, r = pl.sweep_capability(dict(pt, group="sweep_pq"), 1, 0.33, rfg)
    assert "P reduced" not in stop and r["q_cp_mvar"] < 0.25 * PMAX      # P-Q sweep: no reduction


# ==============================================================================
# Report tables (eon_5), inverter figures (eon_4), model data (eon_1), SLD (eon_6)
# ==============================================================================

MODEL = {"n_unit_objects": 14, "n_inverters": 203, "installed_mva": 203 * 0.352,
         "inverters": [{"type": "SG350HX", "count": 203, "s_mva": 0.352, "u_kv": 0.8,
                        "i_a": 0.352 / (math.sqrt(3) * 0.8) * 1000}],
         "transformers": [{"name": "TR HV", "class": "ElmTr2", "type": "110/33 kV", "s_mva": 80.0,
                           "u_kv": [110.0, 33.0]}]
                         + [{"name": f"TS{i}", "class": "ElmTr3", "type": "33/0.8/0.8",
                             "s_mva": 6.3, "u_kv": [33.0, 0.8, 0.8]} for i in range(1, 12)],
         "lines": {"LV": {"count": 28, "length_km": 5.1}, "MV/HV": {"count": 15, "length_km": 30.0}}}


def report_run(tmp_path):
    """A run of the fake plant with the inverter operating point, taps (OLTC
    moving, LV taps fixed) and the plant data in the manifest."""
    rows, cases = simulated_rows(1.06 * PMAX)
    for k, r in enumerate(rows):
        if r.get("p_cp_mw") is None:
            continue
        p, q = float(r["p_cp_mw"]) / SMAX, float(r["q_cp_mvar"]) / SMAX
        r.update(unit_smax_p_pu=p, unit_smax_q_pu=q, unit_smax_pu=math.hypot(p, q),
                 taps=json.dumps({"TR HV": k % 3, "TS1": 1, "TS10": 1}))
    write_run(str(tmp_path), rows, cases)
    mp = os.path.join(str(tmp_path), "eon_manifest.json")
    man = json.load(open(mp))
    man["model"] = MODEL
    man["plant"]["cp_voltage_kv"] = 110.0
    json.dump(man, open(mp, "w"))
    return str(tmp_path)


def test_report_tables(tmp_path):
    import eon_5_report_tables as e5
    folder = report_run(tmp_path)
    ld = os.path.join(folder, "load.csv")
    with open(ld, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["Group", "Element", "Type", "01", "02", "P1", "Max"])
        w.writerow(["Transformers", "TS10", "33/0.8/0.8", "104.1", "99.0", "50.0", "104.1"])
        w.writerow(["Transformers", "TS3", "33/0.8/0.8", "95.0", "", "", "95.0"])
        w.writerow(["Transformers", "TR HV", "110/33 kV", "90.0", "91.0", "", "91.0"])
        w.writerow(["Lines and cables", "MV1", "N2XS 240", "60.0", "61.0", "", "61.0"])
    out = os.path.join(folder, "Report tables")
    assert e5.run(folder, out, ld) == 0

    def tab(name):
        with open(os.path.join(out, name), encoding="utf-8-sig") as f:
            return list(csv.reader(f))
    t1 = tab("table_1_cases.csv")
    c1 = {r[0]: r for r in t1}
    assert c1["01"][1] == "1.00 pu (110.0 kV)"
    assert c1["01"][2] == f"100 % of Pmax¹⁾ ({PMAX:.1f} MW)"
    assert c1["01"][3] == f"-33 % of Pmax ({-0.33 * PMAX:+.2f} Mvar)"
    assert c1["05"][3].startswith("-10 % to +10 % of Pmax") and c1["00"][4] == "Reference case"
    assert "page 72" in " ".join(r[0] for r in t1)
    assert c1["2"][2].startswith("10-20 % of Pmax") or c1["2"][2].startswith("10-20")
    t2 = {r[0]: r for r in tab("table_2_results_cp_discharging.csv")}
    assert t2["07"][4] == "121.0" and t2["07"][7] == "Yes"
    assert t2["01"][2] == f"{0.93 * PMAX:.1f}-{PMAX:.1f}¹⁾"                 # range down to the floor
    assert t2["09"][2] == f"{PMAX:.1f}²⁾"                                    # no floor, not reduced
    t3 = tab("table_3_results_converters_discharging.csv")
    assert t3[0][:4] == ["Case", "Max. voltage [pu]", "Min. voltage [pu]", "Max. current [A]"]
    r7 = next(r for r in t3 if r[0] == "07")
    assert float(r7[6]) == pytest.approx(float(next(
        x for x in e2.load_run(folder)[0] if x["id"] == "C07")["unit_smax_pu"]) * 0.352, abs=0.01)
    t4 = tab("table_4_taps.csv")
    assert [r[0] for r in t4[1:]] == ["TR HV", "TS1", "TS10"] and t4[0][1] == "00"
    t5 = {r[0]: r[1] for r in tab("table_5_plant_data.csv")}
    assert t5["Inverters"].startswith("203 x SG350HX, 352 kVA, 800 V, 254.0 A")
    assert t5["Transformers, three-winding"] == "11 x 33/0.8/0.8, 6.3 MVA, 33/0.8/0.8 kV"
    assert "average 182 m" in t5["Cables / lines, LV"] and t5["Module"].endswith("PPM")
    t6 = tab("table_6_loading_transformers_discharging.csv")
    assert t6[0] == ["Case", "33/0.8/0.8", "110/33 kV"]
    assert t6[1] == ["01", "104.1", "90.0"] and len(t6) == 3            # points not in it
    t7 = tab("table_7_loading_cables_discharging.csv")
    assert t7[0] == ["Case", "N2XS 240"] and t7[2] == ["02", "61.0"]
    assert not os.path.isfile(os.path.join(out, "table_2_results_cp_charging.csv"))
    txt = open(os.path.join(out, "draft_text.txt"), encoding="utf-8").read()
    assert "is compliant with the requirements for reactive power capability" in txt
    assert "TS10 (104.1 % in case 01)" in txt and "TS3" not in txt
    assert "tap changer of TR HV" in txt and "2 transformer(s) at tap position 1" in txt
    assert chr(0x2014) not in txt and chr(0x2013) not in txt
    notes = open(os.path.join(out, "notes.txt"), encoding="utf-8").read()
    assert "(680-880 V of 800 V)" in notes and "laying conditions" in notes


def test_inverter_base_mixed_ratings_gives_pu_only():
    import eon_5_report_tables as e5
    man = {"model": {"inverters": [{"s_mva": 0.352, "u_kv": 0.8}, {"s_mva": 0.2, "u_kv": 0.8}]}}
    assert e5.inverter_base(man) is None
    assert e5.inverter_base({}) is None


def test_inverter_figures(tmp_path):
    import eon_4_capability_figures as e4
    folder = report_run(tmp_path)
    out = os.path.join(folder, "figs")
    assert e4.run(folder, out) == 0
    for f in ("conv_IS_discharging.png", "conv_V_discharging.png", "fig_inverter_pq.png",
              "uq_pq_discharging.png"):
        assert os.path.isfile(os.path.join(out, f)), f
    cap = open(os.path.join(out, "captions.txt"), encoding="utf-8").read()
    assert "fig_inverter_pq.png: Operating point" in cap and "datasheet curve not given" in cap
    rows, man = e2.load_run(folder)
    man["reactive_power"]["inverter_pq_curve"] = [[-0.6, 0], [-0.6, 0.8], [0, 1.0], [0.6, 0.8],
                                                  [0.6, 0]]
    assert e4.inverter_pq_figure(rows, man, out)[1] is True


def test_taps_and_model_summary_read_from_model():
    ns = load_eon1()

    class T(Obj):
        def __init__(self, name, cls, **a):
            super().__init__(name, **a)
            self.cls = cls

        def GetClassName(self):
            return self.cls
    term = lambda kv: types.SimpleNamespace(cterm=types.SimpleNamespace(uknom=kv))  # noqa: E731
    tr2 = T("TR HV", "ElmTr2", nntap=3, typ_id=types.SimpleNamespace(
        loc_name="110/33", strn=80.0, utrn_h=110.0, utrn_l=33.0))
    tr3 = T("TS1", "ElmTr3", n3tap_h=1, typ_id=types.SimpleNamespace(
        loc_name="33/0.8/0.8", strn3_h=6.3, utrn3_h=33.0, utrn3_m=0.8, utrn3_l=0.8))
    g = T("TS1 PV", "ElmGenstat", sgn=0.352, ngnum=15, bus1=term(0.8),
          typ_id=types.SimpleNamespace(loc_name="SG350HX"))
    lv = T("LV1", "ElmLne", dline=0.182, bus1=term(0.8))
    mv = T("MV1", "ElmLne", dline=3.0, bus1=term(33.0))
    objs = {"*.ElmTr2": [tr2], "*.ElmTr3": [tr3], "*.ElmGenstat": [g], "*.ElmLne": [lv, mv]}
    app = types.SimpleNamespace(GetCalcRelevantObjects=lambda p: objs.get(p, []))
    assert ns["tap_positions"](app) == {"TR HV": 3, "TS1": 1}
    m = ns["model_summary"](app)
    assert m["n_inverters"] == 15 and m["installed_mva"] == pytest.approx(15 * 0.352)
    assert m["inverters"][0]["i_a"] == pytest.approx(254.0, abs=0.1)
    assert [t["class"] for t in m["transformers"]] == ["ElmTr2", "ElmTr3"]
    assert m["lines"]["LV"] == {"count": 1, "length_km": 0.182}
    assert m["lines"]["MV/HV"]["count"] == 1


def test_sld_names_and_captions():
    import eon_6_sld_export as e6
    cases = [{"id": "C07", "name": "EON C07 U1.100 P100 zero", "u": 1.1, "p": 1.0, "q_mode": "zero"},
             {"id": "C00", "name": "EON C00", "u": 1.0, "p": 1.0, "q_mode": "zero"},
             {"id": "C07-CH", "name": "EON CH C07", "mode": "charging", "u": 1.1, "p": -1.0,
              "q_mode": "zero"}]
    assert e6.file_id("EON C07 U1.100 P100 zero", cases) == "lf_discharging_07"
    assert e6.file_id("EON CH C07", cases) == "lf_charging_07"
    assert e6.file_id("My case 1/2", cases) == "sld_My_case_1_2"
    assert e6.caption("EON C07 U1.100 P100 zero", cases) == (
        "Single line diagram with load flow results, case 07: U 1.10 pu, P 100 % Pmax, Q 0.")
    assert "reference case 00" in e6.caption("EON C00", cases)
    assert e6.caption("EON CH C07", cases).endswith("P -100 % Pmax, Q 0, charging.")


def test_draft_text_pmax_and_p_reduction(tmp_path):
    import eon_5_report_tables as e5
    rows, man = e2.load_run(report_run(tmp_path))
    man["pmax"] = {"mode": "determined", "tol_mw": 0.05, "limiting_case": "C07 (U 1.100): Umax",
                   "contracted_mw": 200.0}
    for r in rows:
        if r["id"] == "C02":
            r.update(p_reduced=True, p_cp_mw=0.93 * PMAX)
    txt = e5.draft_text(rows, man)
    assert ("Pmax is the highest value at which every case passes in discharging "
            "(search step 0.05 MW).") in txt
    assert "Just above it case 7 fails (Umax)." in txt
    assert "contracted Pmax of 200.00 MW is NOT met" in txt
    assert "case 2 to 93.0 % of Pmax (footnote 1: Art. 3.17 lid 7" in txt
    assert "Systeemcode elektriciteit" in txt and "for a calculated Pmax of 190 MW" in txt
    assert txt.rstrip().endswith("prescribed in the Dutch grid code for Type D PPM.")


def test_pmax_search_scan_finds_higher_pass_when_not_monotonic(monkeypatch):
    """408.0 MW fails (a tap step) but 408.8-409.05 MW passes: bisection alone
    stops near 407.5; the scan above finds 409.05 within the step."""
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.cfg = cfg()
    pl.cfg["pmax_search"] = {"min_mw": None, "max_mw": 450.0, "tol_mw": None}
    ok_at = lambda pm: pm <= 407.5 or 408.8 <= pm <= 409.05             # noqa: E731
    monkeypatch.setattr(pl, "rfg_passes", lambda cases, pm: (ok_at(pm), None if ok_at(pm) else
                                                              f"C07 at {pm:.3f}: Umax"))
    lines = []
    pmax, limiting, log, _ = pl.search_pmax([], lines.append)
    assert 409.04 <= pmax <= 409.05 + 1e-9
    assert pl.bracket[1] - pl.bracket[0] <= 0.01 + 1e-9
    assert pl.non_monotonic and all(407.5 < p < 408.8 for p in pl.non_monotonic)
    assert any("not monotonic" in ln for ln in lines)
    # monotonic plant: no higher pass, result within 0.01 MW of the limit
    monkeypatch.setattr(pl, "rfg_passes", lambda cases, pm: (pm <= 409.05, None if pm <= 409.05
                                                              else "C07: Umax"))
    pmax, *_ = pl.search_pmax([], lambda s: None)
    assert 409.04 <= pmax <= 409.05 + 1e-9 and pl.non_monotonic == []


def test_inverter_capability_lines():
    import eon_4_capability_figures as e4
    curve = [[-0.6, 0], [-0.6, 0.8], [0, 1.0], [0.6, 0.8], [0.6, 0]]
    assert float(e4.inverter_q({"inverter_pq_curve": curve}, 0.4, 1)) == pytest.approx(0.6)
    assert float(e4.inverter_q({"inverter_pq_curve": curve}, 0.9, -1)) == pytest.approx(0.3)
    assert float(e4.inverter_q({"inverter_smax_pu": 1.0}, 0.6, 1)) == pytest.approx(0.8)
    man = {"plant": {"pmax_mw": 66.7}, "model": {"installed_mva": 71.5}, "reactive_power": {}}
    assert e4.inverter_scale(man) == pytest.approx(71.5 / 66.7)
    assert e4.inverter_scale({"plant": {"pmax_mw": 66.7}}) is None
    plt = e4._mpl()
    fig, ax = plt.subplots()
    xs = e4._inverter_lines(ax, man, "uq")             # S circle at P = Pmax
    q = math.sqrt(1 - (66.7 / 71.5) ** 2) * 71.5 / 66.7
    assert max(xs) == pytest.approx(q) and min(xs) == pytest.approx(-q)
    assert e4._inverter_lines(ax, {"plant": {"pmax_mw": 66.7}}, "pq") == []
    plt.close(fig)
    uq, pq = e4.overview_captions(man, True, True)
    assert "Red line: capability of all inverters together (apparent power limit" in pq


def test_inverter_current_from_m_i_and_below_unity_voltage():
    """Reviewer case 13A: S 0.986 pu at 0.983 pu terminal voltage gives
    I = 1.003 pu (3861 A of 3849 A), over the limit although S is not."""
    ns, app = load_eon1(), FakePF()
    term = types.SimpleNamespace(cterm=types.SimpleNamespace(uknom=0.69))
    app.inv.sgn, app.inv.ngnum, app.inv.bus1 = 4.6, 1, term
    app.inv.units = {"m:I:bus1": "A"}
    pl = plant(ns, app)
    case = {"id": "C13A", "name": "C13A", "u": 0.85, "p": 1.0, "q_mode": "none", "q_target": 0.0,
            "footnote": "3", "p_reduction_allowed": True, "p_min": 0.8, "group": "rfg"}
    ir = 4.6 / (math.sqrt(3) * 0.69) * 1000                     # 3849 A
    solve = app.ldf.Execute

    def execute():
        err = solve()
        app.inv.res.update({"m:Psum:bus1": 0.986 * 4.6, "m:Qsum:bus1": 0.0,
                            "m:u1:bus1": 0.983, "m:I:bus1": 3861.0})
        return err
    app.ldf.Execute = execute
    r = pl.run_point(case, 1.0)
    assert r["unit_smax_pu"] == pytest.approx(0.986)
    assert r["unit_imax_pu"] == pytest.approx(3861.0 / ir) and r["unit_imax_pu"] > 1.0
    assert r["unit_imax_basis"] == "m:I:bus1 / Ir"
    assert "Imax" in pl.inverter_violation(r)


def test_figure_options_switch_capability_lines(tmp_path):
    import eon_4_capability_figures as e4
    assert e4.figure_options({}) == {"plant_capability": True, "inverter_capability": True,
                                     "case_capability": True}
    off = e4.figure_options({"figures": {"plant_capability": False, "inverter_capability": False,
                                         "case_capability": False}})
    folder = report_run(tmp_path)
    out = os.path.join(folder, "figs")
    assert e4.run(folder, out, off) == 0
    cap = open(os.path.join(out, "captions.txt"), encoding="utf-8").read()
    assert "plant capability" not in cap and "Red line" not in cap
    rows, man = e2.load_run(folder)
    plt = e4._mpl()
    _, has_cap = e4.overview(rows, man, out, "uq", off)
    assert not has_cap
    _, has_cap = e4.overview(rows, man, out, "uq", e4.figure_options({}))
    assert has_cap                                       # sweeps in the fake run
    plt.close("all")


def test_inverter_line_in_pq_overview_only(tmp_path):
    import eon_4_capability_figures as e4
    rows, man = e2.load_run(report_run(tmp_path))
    plt = e4._mpl()
    red = lambda: [ln for ln in plt.gcf().axes[0].get_lines() if ln.get_color() == e4.INV]  # noqa: E731
    orig = plt.close
    plt.close = lambda *a: None                      # keep the figure to inspect it
    try:
        e4.overview(rows, man, str(tmp_path), "uq", e4.figure_options({}))
        assert red() == []
        e4.overview(rows, man, str(tmp_path), "pq", e4.figure_options({}))
        assert len(red()) == 2
    finally:
        plt.close = orig
        plt.close("all")
    uq, pq = e4.overview_captions(man, True, True)
    assert "Red line" not in uq and "Red line" in pq


# ==============================================================================
# ESM: charging, Points 1-6, case 13 as one case, footnote at 0.95 pu
# ==============================================================================

def esm_cfg(**rp):
    c = cfg(split_case_13=False, six_point_p=[0.10, 0.30, None], **rp)
    c["plant"]["module"] = "esm"
    return c


def test_esm_case_list_charging_points_and_case_13():
    cases = ec.case_list(esm_cfg(sweeps=False), REQ, "ppm_lt_300kV")
    ids = [c["id"] for c in cases]
    disc = [c for c in cases if c["mode"] == "discharging"]
    ch = [c for c in cases if c["mode"] == "charging"]
    assert len(disc) == len(ch) == 14 + 4
    assert "C13" in ids and "C13A" not in ids and "P5" not in ids
    assert [c["id"] for c in disc if c["group"] == "six"] == ["P1", "P2", "P3", "P4"]
    t = {c["id"]: c for c in cases}
    assert t["C01-CH"]["p"] == -1.0 and t["C01-CH"]["q_target"] == pytest.approx(-0.33)
    assert t["C01-CH"]["p_min"] == 0.93 and t["C01-CH"]["footnote"] == "1"
    assert t["P2-CH"]["p"] == -0.10 and t["P2-CH"]["q_target"] == pytest.approx(0.165)
    assert t["C05-CH"]["p"] == 0.0 and "P-0" not in t["C05-CH"]["name"]
    assert t["C13"]["p_min"] is None and t["C13"]["q_target"] == 0.0     # 110 kV: no footnote 3
    assert len({c["name"] for c in cases}) == len(cases)            # study case names unique
    assert ec.points_covered(esm_cfg()) == {"P5": "C01", "P6": "C02"}
    assert ec.charging_on(esm_cfg()) and not ec.charging_on(cfg())
    assert ec.charging_on(cfg(charging=True)) and not ec.charging_on(esm_cfg(charging=False))
    # footnote 1 at 0.95 pu, as the Calypso report
    t = {c["id"]: c for c in ec.case_list(esm_cfg(footnote_095="1"), REQ, "ppm_lt_300kV")}
    assert t["C09"]["footnote"] == "1" and t["C09"]["p_min"] == 0.93
    assert t["C10-CH"]["footnote"] == "1" and t["C11"]["footnote"] == "2"
    assert ec.article(REQ, "reduced_p") == "Art. 3.17 lid 7"


def test_charging_case_reduces_p_magnitude(monkeypatch):
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1.03 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.run_point({"u": 1.0, "q_target": 0.0}, 0.5)             # orientation from discharging
    case = {c["id"]: c for c in ec.case_list(esm_cfg(), REQ, "ppm_lt_300kV")}["C02-CH"]
    r = pl.run_case(case)
    p_true = math.sqrt((1.03 * PMAX) ** 2 - (0.33 * PMAX - 0.01) ** 2) / PMAX
    assert r["p_reduced"] and -p_true - 1e-9 <= r["p_final_pu"] <= -0.93
    assert r["p_cp_mw"] == pytest.approx(r["p_final_pu"] * PMAX, abs=0.01)
    assert r["q_cp_mvar"] >= 0.33 * PMAX - 0.01
    row = ns["row_for"](case, r)
    assert row["mode"] == "charging"


def test_check_controls_charging_needs_negative_p():
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    lines = []
    pl.check_controls(PMAX, lines.append, charging=True)
    assert any("charging" in ln for ln in lines)
    solve = app.ldf.Execute

    def no_negative():
        app.pfc.psetp = max(app.pfc.psetp, 0.0)               # units refuse negative P
        return solve()
    app.ldf.Execute = no_negative
    with pytest.raises(RuntimeError, match="negative"):
        pl.check_controls(PMAX, lambda s: None, charging=True)


def esm_run(tmp_path):
    """Every ESM case run on the fake plant (discharging and charging)."""
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    c = esm_cfg(sweeps=False)
    cases = ec.case_list(c, REQ, "ppm_lt_300kV")
    rows = []
    for k, case in enumerate(cases):
        r = pl.run_case(case)
        p, q = r["p_cp_mw"] / SMAX, r["q_cp_mvar"] / SMAX
        r.update(unit_smax_p_pu=p, unit_smax_q_pu=q, unit_smax_pu=math.hypot(p, q),
                 unit_imax_pu=math.hypot(p, q), taps=json.dumps({"TR HV": k % 3}))
        rows.append(ns["row_for"](case, r))
    write_run(str(tmp_path), rows, cases)
    mp = os.path.join(str(tmp_path), "eon_manifest.json")
    man = json.load(open(mp))
    man.update(model=MODEL, charging=True, points_covered=ec.points_covered(c))
    man["plant"].update(module="esm", module_type="D")
    json.dump(man, open(mp, "w"))
    return str(tmp_path)


def test_esm_check_figures_and_tables(tmp_path):
    import openpyxl
    import eon_4_capability_figures as e4
    import eon_5_report_tables as e5
    folder = esm_run(tmp_path)
    rows, man = e2.load_run(folder)
    res = {r["id"]: e2.evaluate(r, man)["result"] for r in rows}
    assert res["C02-CH"] == "PASS" and res["C07-CH"] == "PASS" and res["P1-CH"] == "PASS"
    out = os.path.join(folder, "x.xlsx")
    assert e2.run(folder, out) == 0
    names = openpyxl.load_workbook(out).sheetnames
    assert {"Cases discharging", "Cases charging", "Points discharging", "Points charging"} <= set(names)
    figs = os.path.join(folder, "figs")
    assert e4.run(folder, figs) == 0
    for f in ("fig_uq_overview.png", "fig_pq_overview_charging.png", "fig_uq_overview_charging.png",
              "conv_IS_charging.png", "conv_V_charging.png", "uq_pq_charging.png",
              "fig_inverter_pq_charging.png", "case_C03-CH.png", "case_P1.png"):
        assert os.path.isfile(os.path.join(figs, f)), f
    cap = open(os.path.join(figs, "captions.txt"), encoding="utf-8").read()
    assert "case_C07-CH.png: Case 7: U 1.10 pu, P -100 %, Q 0. Fulfilled" in cap
    assert "case_P1.png: Point 1:" in cap
    assert "fig_pq_overview_charging.png:" in cap and "requirement applies in discharging" in cap
    assert "Art. 3.19" not in cap and "Art. 3.17 lid 7" in cap
    tabs = os.path.join(folder, "tables")
    assert e5.run(folder, tabs) == 0

    def tab(name):
        with open(os.path.join(tabs, name), encoding="utf-8-sig") as f:
            return list(csv.reader(f))
    t2 = tab("table_2_results_cp_charging.csv")
    r1 = next(r for r in t2 if r[0] == "01")
    assert r1[2] == f"{-0.93 * PMAX:.1f} to {-PMAX:.1f}¹⁾" and float(r1[5]) < 0
    assert ["5", "Covered by case 1"] == t2[-2][:2] and ["6", "Covered by case 2"] == t2[-1][:2]
    pts = [r for r in t2 if r[0] in ("1", "2", "3", "4")]
    assert len(pts) == 4 and pts[0][2] == f"{-0.10 * PMAX:.1f} to {-0.20 * PMAX:.1f}"
    t1 = {r[0]: r for r in tab("table_1_cases.csv")}
    assert t1["13"][3] == "No requirement" and "covered by case 01" in t1["5"][4]
    t4 = tab("table_4_taps.csv")
    assert "07 ch" in t4[0] and "P1" in t4[0]
    notes = open(os.path.join(tabs, "notes.txt"), encoding="utf-8").read()
    assert "specified for discharging only" in notes
    txt = open(os.path.join(tabs, "draft_text.txt"), encoding="utf-8").read()
    assert "Type D electricity storage module" in txt and "in discharging and in charging mode" in txt
    assert "Charging: all 17 cases and points fulfil the requirement." in txt
    assert txt.rstrip().endswith("prescribed in the Dutch grid code for Type D ESM.")
    for t in (txt, notes, cap):
        assert chr(0x2014) not in t and chr(0x2013) not in t


# ==============================================================================
# Beluga Rev 1: 220 kV CP, case 11 method, current-only P reduction, Pmax on a
# 0.1 MW grid with the no-reduction sensitivity, model checks, results.json
# ==============================================================================

def test_generic_config_case_list():
    """The shipped config: 4 short sections, rest from DEFAULTS; footnotes per the NBNL table."""
    c, req, table = ec.load_config(os.path.join(EON, "eon_config.yaml"))
    assert ec.cp_kv(c) == 220.0 and table == "ppm_lt_300kV" and ec.is_esm(c)
    assert c["elements"]["cp_breaker"] == "POC Breaker"
    cases = ec.case_list(c, req, table)
    t = {x["id"]: x for x in cases}
    assert len(cases) == 2 * (14 + 4)
    assert [k for k in ("C01", "C02", "C06", "C08") if t[k]["footnote"] == "1"] == ["C01", "C02", "C06", "C08"]
    assert t["C09"]["footnote"] == t["C10"]["footnote"] == "2"
    assert t["C11"]["footnote"] == t["C12"]["footnote"] == "2" and t["C11"]["p_min"] is None
    assert t["C13"]["footnote"] is None and not t["C13"]["p_reduction_allowed"]     # fn3 < 110 kV only
    assert t["C13-CH"]["p"] == -1.0 and not t["C13-CH"]["p_reduction_allowed"]
    assert [round(t[k]["q_target"], 3) for k in ("P1", "P2", "P3", "P4")] == [-0.33, 0.33, -0.33, 0.33]
    assert [round(t[k]["q_req"], 3) for k in ("P1", "P2", "P3", "P4")] == [-0.165, 0.165, -0.33, 0.33]
    assert [t[k]["p"] for k in ("P1", "P3")] == [0.10, 0.30] and "P5" not in t
    assert c["reactive_power"]["inverter_u_range_pu"] == [0.90, 1.10]
    assert c["pmax_search"]["resolution_mw"] == 0.1


def test_defaults_legacy_keys_and_checks():
    old = {"plant": {"poc_voltage_kv": 66.0, "converter_imax_pu": 1.1},
           "elements": {"base_case": "B", "poc_busbar": "CP", "poc_breaker": "BRK",
                        "external_grid": "Grid", "station_ctrl": "SC", "pfc_ctrl": "PFC"},
           "paths": {"root": "x"}}
    c = ec.with_defaults(old)
    assert ec.cp_kv(c) == 66.0 and c["elements"]["cp_source"] == "Grid"
    assert c["reactive_power"]["inverter_imax_pu"] == 1.1 and c["reactive_power"]["six_point"]
    ec.check_settings(c, "x")
    del old["elements"]["pfc_ctrl"]
    with pytest.raises(RuntimeError, match="pfc_ctrl"):
        ec.check_settings(ec.with_defaults(old), "x")
    assert ec.DEFAULTS["reactive_power"]["six_point_q"] == 0.33     # DEFAULTS untouched


def test_find_cp_source_vac_or_xnet():
    ns = load_eon1()

    class App:
        def __init__(self, objs):
            self.objs = objs

        def GetProjectFolder(self, k):
            return None

        def GetCalcRelevantObjects(self, pat):
            return [o for cls, o in self.objs if pat == f"*.{cls}"]
    vac = Obj("TenneT Network")
    assert ns["find_cp_source"](App([("ElmVac", vac)]), "tennet network") is vac
    with pytest.raises(RuntimeError, match="No AC voltage source"):
        ns["find_cp_source"](App([]), "TenneT Network")
    with pytest.raises(RuntimeError, match="Both"):
        ns["find_cp_source"](App([("ElmVac", vac), ("ElmXnet", Obj("TenneT Network"))]), "TenneT Network")
    vac.outserv = 1
    with pytest.raises(RuntimeError, match="out of service"):
        ns["find_cp_source"](App([("ElmVac", vac)]), "TenneT Network")


def test_uq_profile_ge_300kv():
    for u, sup, ab in ((0.90, 0.33, 0.0), (1.00, 0.33, 0.33), (1.025, 0.165, 0.33), (1.05, 0.0, 0.33)):
        assert ec.q_required(REQ, "ppm_ge_300kV", "ppm", u, 1.0, "supply") == pytest.approx(sup, abs=1e-3)
        assert ec.q_required(REQ, "ppm_ge_300kV", "ppm", u, 1.0, "absorb") == pytest.approx(ab, abs=1e-3)


def test_case_11_highest_q_at_full_p(monkeypatch):
    """SMAX 1.03 Pmax: at P 1.00 the plant reaches Q 0.247 Pmax (>= 0.20): passes, no reduction."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1.03 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    c11 = next(c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["id"] == "C11")
    r = pl.run_case(c11)
    assert r["p_final_pu"] == 1.0 and not r["p_reduced"]
    assert r["q_cp_mvar"] == pytest.approx(math.sqrt(1.03 ** 2 - 1) * PMAX, rel=1e-3)
    assert pl.acceptable(c11, r) and "highest lagging Q at full P" in r["flags"]


def test_case_11_reduces_p_only_below_020(monkeypatch):
    """SMAX 1.01 Pmax: Q at full P only 0.142 Pmax: P reduced until Q = 0.20 Pmax (P <= 0.99)."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 1.01 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    c11 = next(c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["id"] == "C11")
    r = pl.run_case(c11)
    assert r["p_reduced"] and 0.97 <= r["p_final_pu"] <= 0.99
    assert r["q_cp_mvar"] == pytest.approx(0.2 * PMAX, abs=0.02)
    assert "Q below 0.20 Pmax at full P" in r["flags"]


def test_no_p_reduction_for_a_voltage_limit(monkeypatch):
    """Converter Umax exceeded at full P (voltage rise with P): the footnote allows a
    reduction for the current limit only, so the case fails at full P."""
    monkeypatch.setattr(sys.modules[__name__], "KU_P", 0.105 / PMAX)    # 1.105 pu at P 1.00
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    c2 = next(c for c in ec.case_list(cfg(), REQ, "ppm_lt_300kV") if c["id"] == "C02")
    r = pl.run_case(c2)
    assert not r["p_reduced"] and "no P reduction" in r["flags"] and not pl.acceptable(c2, r)
    pl.rp = dict(pl.rp, reduce_p_for_current_only=False)
    r = pl.run_case(c2)
    assert r["p_reduced"] and pl.acceptable(c2, r)


def test_pmax_on_grid_rounded_down_and_no_reduction(monkeypatch):
    """Converter 200 MVA, I = S / U. With P reduction case 9 (0.95 pu, P 0.93,
    Q 0.33) binds: 200 x 0.95 / hypot(0.93, 0.33) = 192.54 -> 192.5 MW. Without
    reduction case 13 (0.85 pu, P 1.00) binds: 200 x 0.85 = 170.0 MW."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 200.0)
    ns, app = load_eon1(), FakePF()
    app.inv.sgn, app.inv.ngnum = 200.0, 1
    pl = plant(ns, app)
    c66 = cfg(split_case_13=False, six_point_p=[0.10, 0.30, None], six_point_q=0.33, sweeps=False,
              footnote_095="1")
    c66["plant"]["cp_voltage_kv"] = 66.0
    pl.cfg = c66
    pl.cfg["pmax_search"] = {"max_mw": 250.0, "resolution_mw": 0.1, "scan_above_mw": 0}
    pl.pmax = None
    cases = [c for c in ec.case_list(c66, REQ, "ppm_lt_300kV") if c["group"] in ("rfg", "six")]
    pmax, lim, log, _ = pl.search_pmax(cases, lambda t: None)
    assert pmax == 192.5 and lim.startswith("C09") and ns["case_key"](lim) == "09"
    assert any(p == 192.5 and ok for p, ok, _ in log)
    assert all(abs(p * 10 - round(p * 10)) < 1e-6 for p, _, _ in log[2:])     # grid
    pl.pmax = None
    pm0, lim0, _, _ = pl.search_pmax(cases, lambda t: None, no_reduction=True)
    assert pm0 == 170.0 and lim0.startswith("C13")


class Cub:
    def __init__(self, kv):
        self.cterm = types.SimpleNamespace(uknom=kv, loc_name=f"BB {kv:g} kV")


def test_converter_ir_check_and_model_checks():
    ns, app = load_eon1(), FakePF()
    app.inv.sgn, app.inv.ngnum, app.inv.bus1 = 4.6, 40, Cub(0.69)
    pl = plant(ns, app)
    pl.rp = dict(pl.rp, inverter_ir_a=3849)
    lines = []
    out = pl.check_model(lines.append)
    assert out == {"n_converters": 40, "converter_ir_a": [3849.0], "installed_mva": 184.0}
    assert "3849 A" in lines[0] and not pl.warnings
    app.inv.sgn = 4.5
    with pytest.raises(RuntimeError, match="not 3849 A"):
        pl.check_model(lambda t: None)


def test_branch_loading_per_type():
    ns, app = load_eon1(), FakePF()
    t1 = Obj("TR1", typ_id=types.SimpleNamespace(loc_name="143 MVA 220/33"))
    t2 = Obj("TR2", typ_id=t1.typ_id)
    t1.res["c:loading"], t2.res["c:loading"] = 50.0, 61.5
    ln = Obj("F1", typ_id=types.SimpleNamespace(loc_name="33kV 630"), bus1=Cub(33.0))
    ln.res["c:loading"] = 68.0
    lv = Obj("LV", typ_id=types.SimpleNamespace(loc_name="LV cable"), bus1=Cub(0.69))
    lv.res["c:loading"] = 99.0
    off = Obj("TR3", typ_id=t1.typ_id, outserv=1)
    off.res["c:loading"] = 120.0
    base = app.GetCalcRelevantObjects
    app.GetCalcRelevantObjects = lambda pat: ([t1, t2, off] if pat == "*.ElmTr2" else [ln, lv]
                                              if pat == "*.ElmLne" else base(pat))
    out = plant(ns, app).branch_loading()
    assert out == {"tx_143_MVA_220_33_pct": 61.5, "cab_33kV_630_pct": 68.0}


def test_results_json_structure_and_summary(tmp_path):
    folder = esm_run(tmp_path)
    mp = os.path.join(folder, "eon_manifest.json")
    man = json.load(open(mp))
    man.update(warnings=["the converters have different rated currents"],
               model_checks={"n_converters": 40, "converter_ir_a": [3849.0], "installed_mva": 184.0},
               pmax_no_reduction={"pmax_mw": 170.04, "limiting_case": "C13 (U 0.850 ...)"})
    man["pmax"] = {"mode": "determined", "limiting_case": "C07 (U 1.100, P 100 %, zero): x",
                   "limiting_case_id": "07"}
    json.dump(man, open(mp, "w"))
    said = []
    e2._say = said.append
    try:
        assert e2.run(folder, os.path.join(folder, "x.xlsx")) == 0
    finally:
        e2._say = print
    res = json.load(open(os.path.join(folder, "results.json")))
    assert set(res) == {"pmax", "confirmed", "limiting_case", "pmax_no_reduction",
                        "limiting_case_no_reduction", "cp", "conv", "tx", "cab",
                        "model_checks", "warnings"}
    assert res["pmax"] == round(PMAX, 1) and res["limiting_case"] == "07"
    assert res["pmax_no_reduction"] == 170.0 and res["limiting_case_no_reduction"] == "13"
    assert list(res["cp"]["dis"])[:2] == ["00", "01"] and "P4" in res["cp"]["chg"]
    c1 = res["cp"]["chg"]["01"]
    assert set(c1) == {"U", "P", "Q", "P_pct", "Qreq", "reduced", "pass"}
    assert isinstance(c1["U"], float) and c1["P"] < 0 and c1["Qreq"] == pytest.approx(-0.33 * PMAX, abs=1e-3)
    assert set(res["conv"]["dis"]["07"]) == {"Vmax", "Vmin", "I", "P", "Q", "S"}
    assert res["model_checks"] == {"n_converters": 40, "converter_ir_a": [3849.0], "installed_mva": 184.0}
    assert res["warnings"][0].startswith("the converters")
    import openpyxl
    names = openpyxl.load_workbook(os.path.join(folder, "results.xlsx")).sheetnames
    assert {"summary", "cp_dis", "cp_chg", "conv_dis", "model_checks", "warnings"} <= set(names)
    text = "\n".join(said)
    assert "Pmax                  = 189.6 MW   (limiting case: 07)" in text and "P1" in text


def test_point_passes_against_profile_at_its_p(monkeypatch):
    """Point 2 (P 10 %) is requested at Q 0.33 but must reach only the P-Q profile value
    0.165 at P 0.10. Converter 0.25 Pmax: highest Q = sqrt(0.25^2 - 0.10^2) = 0.229 Pmax."""
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 0.25 * PMAX)
    ns, app = load_eon1(), FakePF()
    pl = plant(ns, app)
    pl.orientation = -1                      # as found by check_controls (load oriented breaker)
    c = cfg(six_point_p=[0.10, 0.30, None], six_point_q=0.33)
    p2 = next(x for x in ec.case_list(c, REQ, "ppm_lt_300kV") if x["id"] == "P2")
    assert p2["q_target"] == pytest.approx(0.33) and p2["q_req"] == pytest.approx(0.165)
    r = pl.run_case(p2)
    assert not r["p_reduced"] and r["p_final_pu"] == pytest.approx(0.10)
    assert 0.165 * PMAX <= r["q_cp_mvar"] <= 0.23 * PMAX
    assert pl.acceptable(p2, r)
    monkeypatch.setattr(sys.modules[__name__], "SMAX", 0.15 * PMAX)    # Q max 0.112 < 0.165
    r = pl.run_case(p2)
    assert not pl.acceptable(p2, r)
