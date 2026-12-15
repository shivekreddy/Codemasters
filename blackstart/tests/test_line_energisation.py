import builtins
import csv
import json
import math
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import line_energisation as le  # noqa: E402
from fake_pf import FakeApp, transient_amp  # noqa: E402


def raw_config(tmp_path, **over):
    raw = {
        "mode": "run",
        "study_code": "MAG",
        "line": {"code": "EEM-ZL1", "name": "Line 1"},
        "breaker_a": {"name": "CB_A"},
        "breaker_b": {"name": "CB_B"},
        "output_root": str(tmp_path / "out"),
        # coarse step and short run keep the tests fast
        "simulation": {"t_start_s": -0.1, "t_stop_s": 0.3, "step_us": 200},
        "plot": {"window_ms": [-20, 150]},
    }
    raw.update(over)
    return raw


@pytest.fixture
def cfg(tmp_path):
    return le.parse_config(raw_config(tmp_path))


def log():
    return le.Log(None)


# ---------------------------------------------------------------- config / names

def test_names_and_lengths(cfg):
    assert cfg.event_name(7) == "MAG_OHL_EEM-ZL1_T07"
    assert cfg.result_name(20, 3) == "MAG_OHL_EEM-ZL1_T20_r03"
    assert cfg.closing_time_s(13) == pytest.approx(0.013)
    assert le.format_step(50) == "050u"
    assert le.format_step(10) == "010u"
    assert le.format_step(1000) == "1m"
    assert cfg.variant_tag == "dt200u"


@pytest.mark.parametrize("over, msg", [
    ({"study_code": "MAG 2"}, "may only contain"),
    ({"mode": "go"}, "mode"),
    ({"line": {"code": "X" * 30, "name": "L"}}, "too long"),
    ({"simulation": {"t_stop_s": 0.01}}, "t_stop_s"),
    ({"terminals": {"FOO": "x"}}, "terminals"),
    ({"variables": {"Vxx_pu": "m:x"}}, "unknown variable"),
    ({"mode": "extract"}, "extract_revision"),
])
def test_config_rejects(tmp_path, over, msg):
    with pytest.raises(le.StudyError, match=msg):
        le.parse_config(raw_config(tmp_path, **over))


def test_yaml_template_parses(tmp_path):
    import yaml
    raw = yaml.safe_load((Path(le.__file__).parent / "line_energisation.yaml").read_text())
    cfg = le.parse_config(raw)
    assert cfg.mode == "check" and cfg.step_us == 50 and cfg.limit_pu == 1.56
    assert cfg.terminals == {}


# ---------------------------------------------------------------- pure logic

def test_peak_from_extremes():
    assert le.peak_from_extremes(1.2, 0.1, -1.5, 0.2) == (1.5, -1.5, 0.2)
    assert le.peak_from_extremes(1.6, 0.1, -1.5, 0.2) == (1.6, 1.6, 0.1)


def test_summarise_verdict_and_kv_check(cfg):
    chans = le.build_channels(cfg, ["LINE_A"])
    un = 380.0
    peaks = []
    for c in chans:
        pu = 1.7 if (c.quantity == "Vll" and c.phase == "B") else 1.2
        v = pu if c.unit == "pu" else pu * le.pu_peak_base_kv(un, c.quantity)
        peaks.append(le.Peak(c, v, v, 0.01))
    s = le.summarise(peaks, 1.56, {"LINE_A": un})
    assert s.max_vll_pu == pytest.approx(1.7) and s.max_vll_at == "LINE_A B"
    assert s.verdict == "FAIL" and s.kv_check == "OK"
    assert s.margin_pct == pytest.approx((1.56 - 1.7) / 1.56 * 100)
    peaks[-1].peak_abs *= 1.1          # break one kV channel
    assert le.summarise(peaks, 1.56, {"LINE_A": un}).kv_check.startswith("MISMATCH")


def test_safe_csv_buffers_when_locked(tmp_path, monkeypatch):
    path = tmp_path / "p.csv"
    w = le.SafeCsv(path, ["a"], log())
    real_open = builtins.open
    locked = {"on": True}

    def fake_open(p, mode="r", *a, **k):
        if Path(p) == path and mode == "a" and locked["on"]:
            raise PermissionError("locked")
        return real_open(p, mode, *a, **k)

    monkeypatch.setattr(builtins, "open", fake_open)
    w.append([[1]])
    w.append([[2]])
    assert w.pending == [[1], [2]]
    locked["on"] = False
    w.append([[3]])
    assert [r[0] for r in csv.reader(real_open(path))] == ["a", "1", "2", "3"]
    with pytest.raises(FileExistsError):
        le.SafeCsv(path, ["a"], log())


def test_safe_csv_backup_when_still_locked(tmp_path, monkeypatch):
    path = tmp_path / "p.csv"
    w = le.SafeCsv(path, ["a"], log())
    real_open = builtins.open
    monkeypatch.setattr(builtins, "open", lambda p, mode="r", *a, **k: (
        (_ for _ in ()).throw(PermissionError()) if Path(p) == path and mode == "a"
        else real_open(p, mode, *a, **k)))
    w.append([[1]])
    w.close()
    backups = list(tmp_path.glob("p_BACKUP_*.csv"))
    assert len(backups) == 1 and "1" in backups[0].read_text()


def test_next_revision_uses_disk_and_pf(cfg):
    assert le.next_revision(cfg, []) == 1
    (cfg.line_folder / "r04_20261215-000000_dt050u").mkdir(parents=True)
    assert le.next_revision(cfg, ["MAG_OHL_EEM-ZL1_T00_r06", "other_r09"]) == 7
    assert le.next_revision(cfg, []) == 5


# ---------------------------------------------------------------- full flow with fake PF

def run(app, cfg, extract=False):
    return le.sweep(app, cfg, log(), extract_only=extract)


def test_full_sweep(cfg):
    app = FakeApp()
    folder = run(app, cfg)

    # PowerFactory side: 21 events, 21 result files, one study case
    evts = app.events.GetContents("*.EvtSwitch")
    assert [e.loc_name for e in evts] == [cfg.event_name(ms) for ms in range(21)]
    for ms, e in zip(range(21), evts):
        assert e.GetAttribute("p_target") is app.cb_a
        assert e.GetAttribute("time") == pytest.approx(ms / 1000)
        assert e.GetAttribute("i_switch") == 1 and e.GetAttribute("i_allph") == 1
    assert [e.loc_name for e in evts if not e.GetAttribute("outserv")] == ["MAG_OHL_EEM-ZL1_T00"]
    res = app.case.GetContents("*.ElmRes")
    assert [r.loc_name for r in res] == [cfg.result_name(ms, 1) for ms in range(21)]
    assert len(res[0].vars) == 4 * 4 * 3          # 4 locations x 4 quantities x 3 phases
    assert app.cb_b.GetAttribute("on_off") == 1 and app.cb_a.GetAttribute("on_off") == 0
    assert app.calls == ["ComInc", "ComSim"] * 21
    assert app.inc.GetAttribute("dtemt") == pytest.approx(200e-6)
    assert app.sim.GetAttribute("tstop") == pytest.approx(0.3)

    # Disk side
    assert folder.name.startswith("r01_") and folder.name.endswith("_dt200u")
    rows = list(csv.DictReader(open(folder / "MAG_OHL_EEM-ZL1_r01_peaks.csv")))
    assert [int(r["closing_ms"]) for r in rows] == list(range(21))
    assert all(r["kV_pu_check"] == "OK" for r in rows)
    long_rows = list(csv.DictReader(open(folder / "MAG_OHL_EEM-ZL1_r01_peaks-long.csv")))
    assert len(long_rows) == 21 * 48
    assert len(list((folder / "plots").glob("*.png"))) == 21
    assert len(list((folder / "waveforms").glob("*_window.csv"))) == 21
    assert (folder / "MAG_OHL_EEM-ZL1_r01_closing-sweep.png").stat().st_size > 10_000
    assert (folder / "MAG_OHL_EEM-ZL1_r01_closing-sweep-by-location.png").is_file()
    meta = json.loads((folder / "MAG_OHL_EEM-ZL1_r01_run.json").read_text())
    assert meta["status"] == "complete" and meta["completed_instants_ms"] == list(range(21))
    assert meta["locations"]["BUS_B"]["name"] == "BUSB_T"
    assert meta["locations"]["LINE_A"]["name"] == "LINEA_T"
    assert all(c["ok"] for c in meta["network_state_checks"])
    assert "Done in" in (folder / "MAG_OHL_EEM-ZL1_r01_log.txt").read_text()


def test_peaks_match_waveforms(cfg):
    """The reported peak must equal the largest |sample| of the recorded column."""
    app = FakeApp()
    folder = run(app, cfg)
    rows = {int(r["closing_ms"]): r for r in csv.DictReader(open(folder / "MAG_OHL_EEM-ZL1_r01_peaks.csv"))}
    for ms in (0, 7, 10, 20):
        res = app.case.GetContents(f"{cfg.result_name(ms, 1)}.ElmRes")[0]
        for col, (obj, var) in enumerate(res.vars):
            role = app.role_of[obj.loc_name]
            q = {"m:u": "Vpg_{}_pu", "m:ul": "Vll_{}_pu", "m:U": "Vpg_{}_kV", "m:Ul": "Vll_{}_kV"}
            base, ph = var.rsplit(":", 1)
            key = f"{role}_" + q[base].format(ph)
            expect = max(abs(v) for v in res.data[col])
            assert float(rows[ms][key]) == pytest.approx(expect, abs=1e-4)
    # synthetic transient is largest at 10 ms and smallest at 0 / 20 ms
    worst = max(rows.values(), key=lambda r: float(r["worst_pu"]))
    assert int(worst["closing_ms"]) == 10
    assert float(worst["worst_pu"]) > 1.56 and worst["verdict"] == "FAIL"
    assert rows[0]["verdict"] == "PASS"


def test_second_run_never_overwrites(cfg):
    app = FakeApp()
    f1 = run(app, cfg)
    f2 = run(app, cfg)
    assert f1 != f2 and f2.name.startswith("r02_")
    names = [r.loc_name for r in app.case.GetContents("*.ElmRes")]
    assert len(names) == 42 and cfg.result_name(5, 2) in names
    assert len(app.events.GetContents("*.EvtSwitch")) == 21       # events reused


def test_extract_mode(tmp_path):
    app = FakeApp()
    run(app, le.parse_config(raw_config(tmp_path)))
    cfg2 = le.parse_config(raw_config(tmp_path, mode="extract", extract_revision=1))
    calls = len(app.calls)
    f = run(app, cfg2, extract=True)
    assert f.name.startswith("r01_") and f.name.endswith("_extract")
    assert len(app.calls) == calls                                # no simulation
    assert len(list(csv.DictReader(open(f / "MAG_OHL_EEM-ZL1_r01_peaks.csv")))) == 21


def test_plots_mode(tmp_path):
    app = FakeApp()
    folder = run(app, le.parse_config(raw_config(tmp_path)))
    cfg2 = le.parse_config(raw_config(tmp_path, mode="plots", plots_folder=folder.name))
    out = le.replot(cfg2, log())
    assert len(list(out.glob("*.png"))) == 23


def test_check_mode_leaves_no_results(cfg):
    app = FakeApp()
    le.check(app, cfg, log())
    assert app.case.GetContents("*.ElmRes") == []
    assert len(app.events.GetContents("*.EvtSwitch")) == 21


def test_missing_variable_is_reported(tmp_path):
    app = FakeApp()
    real = app.sim.Execute

    def drop_last_column():
        rc = real()
        res = app.inc.GetAttribute("p_resvar")
        res.data = res.data[:-1]
        return rc

    app.sim.Execute = drop_last_column
    cfg = le.parse_config(raw_config(tmp_path))
    with pytest.raises(le.StudyError, match="Variables missing"):
        run(app, cfg)


def test_simulation_failure_stops_and_records(cfg):
    app = FakeApp()
    app.fail_sim = 1
    with pytest.raises(le.StudyError, match="ComSim"):
        run(app, cfg)
    folder = next(cfg.line_folder.iterdir())
    meta = json.loads(next(folder.glob("*_run.json")).read_text())
    assert meta["status"].startswith("stopped")


def test_foreign_event_blocks_run(cfg):
    app = FakeApp()
    app.events.CreateObject("EvtShc", "Fault 1")
    with pytest.raises(le.StudyError, match="Other events"):
        run(app, cfg)


def test_duplicate_line_name_needs_parent(tmp_path):
    app = FakeApp(extra_line=True)
    with pytest.raises(le.StudyError, match="parent"):
        run(app, le.parse_config(raw_config(tmp_path)))
    cfg = le.parse_config(raw_config(tmp_path, line={"code": "EEM-ZL1", "name": "Line 1", "parent": "Grid"}))
    run(app, cfg)


def test_terminal_override_when_breaker_not_on_line_terminal(tmp_path):
    app = FakeApp()
    # put breaker A in a bay node so the line end cannot be found automatically
    bay = type(app.line)("BAY_T", "ElmTerm", app.grid, uknom=380.0)
    app.network.append(bay)
    app.role_of["BAY_T"] = "X"
    app.cb_a.SetAttribute("bus2", type(app.line)("c9", "StaCubic", bay, cterm=bay, obj_id=app.cb_a))
    with pytest.raises(le.StudyError, match="terminals.LINE_A"):
        run(app, le.parse_config(raw_config(tmp_path)))
    run(app, le.parse_config(raw_config(tmp_path, terminals={"LINE_A": "LINEA_T", "BUS_A": "BUSA_T"})))


# ---------------------------------------------------------------- network state checks

def test_initial_state_is_b_closed_a_open(cfg):
    app = FakeApp()                                   # fake starts with A closed, B open
    le.check(app, cfg, log())
    assert app.cb_a.GetAttribute("on_off") == 0 and app.cb_b.GetAttribute("on_off") == 1


def test_initial_state_not_changed_when_disabled(tmp_path):
    app = FakeApp()
    with pytest.raises(le.StudyError, match="set_initial_state"):
        le.check(app, le.parse_config(raw_config(tmp_path, set_initial_state=False)), log())
    assert app.cb_a.GetAttribute("on_off") == 1      # untouched


def test_config_state_checks_pass(tmp_path):
    app = FakeApp()
    cfg = le.parse_config(raw_config(tmp_path, checks={
        "open": ["CB_X.ElmCoup"], "out_of_service": ["Load X.ElmLod"],
        "in_service": ["BUSB_T.ElmTerm"]}))
    le.check(app, cfg, log())


def test_config_state_check_failure_stops_before_simulation(tmp_path):
    app = FakeApp()
    cfg = le.parse_config(raw_config(tmp_path, checks={"closed": ["CB_X.ElmCoup"],
                                                        "in_service": ["Load X.ElmLod"]}))
    with pytest.raises(le.StudyError, match="2 network state check"):
        run(app, cfg)
    assert app.calls == [] and app.case.GetContents("*.ElmRes") == []
    assert not cfg.line_folder.exists()


def test_line_out_of_service_fails(cfg):
    app = FakeApp()
    app.line.SetAttribute("outserv", 1)
    with pytest.raises(le.StudyError, match="Line 1 is out of service"):
        le.check(app, cfg, log())


def test_unknown_check_object(tmp_path):
    app = FakeApp()
    cfg = le.parse_config(raw_config(tmp_path, checks={"open": ["NOPE.ElmCoup"]}))
    with pytest.raises(le.StudyError, match="not found"):
        le.check(app, cfg, log())


@pytest.mark.parametrize("checks, msg", [
    ({"open": ["CB_X"]}, "Name.Class"),
    ({"closed": ["Load X.ElmLod"]}, "must be an ElmCoup"),
    ({"open": ["CB_X.ElmCoup"], "closed": ["CB_X.ElmCoup"]}, "both"),
    ({"maybe": []}, "checks keys"),
])
def test_check_config_validation(tmp_path, checks, msg):
    with pytest.raises(le.StudyError, match=msg):
        le.parse_config(raw_config(tmp_path, checks=checks))


def test_busbar_b_live_connection_warns(cfg):
    app = FakeApp()
    app.cb_x.SetAttribute("on_off", 1)
    lg = log()
    le.check(app, cfg, lg)
    assert any("CB_X.ElmCoup" in line and "WARN" in line for line in lg.lines)


def test_main_reports_errors_without_traceback(tmp_path, monkeypatch):
    app = FakeApp()
    monkeypatch.setattr(le, "config_path", lambda a: tmp_path / "missing.yaml")
    assert le.main(app) == 1
    assert any(level == "error" and "not found" in m for level, m in app.messages)


def test_transient_shape_sanity():
    assert transient_amp(10) == pytest.approx(0.7)
    assert transient_amp(0) == pytest.approx(0.0, abs=1e-12)
    assert math.isclose(le.pu_peak_base_kv(380, "Vll"), 380 * math.sqrt(2))
