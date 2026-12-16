import builtins
import csv
import json
import math
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(Path(__file__).resolve().parent))

import blackstart as bs  # noqa: E402
from fake_pf import FakeApp, FakeObj, transient_amp, unwrap  # noqa: E402


@pytest.fixture(autouse=True)
def short_simulation(monkeypatch):
    """Real runs are 5 s at 50 µs; the fake uses 0.3 s at 200 µs to keep tests fast."""
    monkeypatch.setattr(bs, "T_STOP_S", 0.3)
    monkeypatch.setattr(bs, "STEP_S", 200e-6)
    monkeypatch.setattr(bs, "PLOT_WINDOW_MS", (-20.0, 150.0))


MOVED_TO_TOP = ("mode",)
MOVED_TO_ADVANCED = ("extract_revision", "plots_folder")


def raw_config(tmp_path, run="line", line=None, trf=None, advanced=None, **top):
    raw = {
        "run": run, "mode": "run", "output_root": str(tmp_path / "out"),
        "line": {"study_case": "Line energisation case", "name": "Line 1", "breaker": "CB_A",
                 "receiving_terminal": "LINEB_T"},
        "transformer": {"study_case": "Transformer energisation case", "name": "LLS TR413",
                        "breaker": "TR413_VS380"},
        "advanced": {"study_code": "MAG", "checks": {"line": {}, "transformer": {}}},
    }
    for study, extra in (("line", line), ("transformer", trf)):
        for k, v in (extra or {}).items():
            if k in MOVED_TO_TOP:
                raw[k] = v
            elif k in MOVED_TO_ADVANCED:
                raw["advanced"][k] = v
            elif k == "checks":
                raw["advanced"]["checks"][study] = v
            else:
                raw[study][k] = v
    raw["advanced"].update(advanced or {})
    raw.update(top)
    return raw


def cfg_for(tmp_path, run="line", **kw):
    return bs.parse_config(raw_config(tmp_path, run, **kw))


def log():
    return bs.Log(None)


def run(app, cfg, extract=False):
    return bs.sweep(app, cfg, log(), extract_only=extract)


def rows_of(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh))


# ================================================================ config / names

def test_names(tmp_path):
    cfg = cfg_for(tmp_path)
    assert cfg.event_name(7) == "MAG_OHL_Line-1_T07" and cfg.code == "Line-1"
    assert bs.code_from_name("VVL-EOS380 P") == "VVL-EOS380-P" and bs.code_from_name("VVL TR421") == "VVL-TR421"
    assert cfg.result_name(20, 3) == "MAG_OHL_Line-1_T20_r03"
    assert cfg.closing_time_s(13) == pytest.approx(0.013)
    t = cfg_for(tmp_path, "transformer")
    assert t.event_name(0) == "MAG_TRF_LLS-TR413_T00" and t.roles == ("HV", "MV")
    assert bs.format_step(50) == "050u" and bs.format_step(1000) == "1m"


def test_real_settings_are_the_agreed_ones():
    import importlib
    fresh = importlib.reload(bs)       # undo the fixture's monkeypatching for this check
    assert fresh.T_STOP_S == 5.0 and fresh.STEP_S == 50e-6 and fresh.T_START_S == -0.1
    assert fresh.LIMIT_PU == 1.56 and fresh.FLUX_PU == {"A": 0.70, "B": -0.35, "C": -0.35}
    settings = {(c, a): v for c, a, v, _, _ in fresh.emt_settings()}
    assert settings[("ComInc", "iopt_sim")] == "ins" and settings[("ComInc", "iopt_show")] == 1
    assert settings[("ComInc", "iopt_sync")] == 0 and settings[("ComInc", "ciopt_sample")] == 0
    assert settings[("ComInc", "dtemt")] == 50e-6 and settings[("ComSim", "tstop")] == 5.0


@pytest.mark.parametrize("kw, msg", [
    (dict(advanced={"study_code": "MAG 2"}), "may only contain"),
    (dict(run="cable"), "'run' must be"),
    (dict(mode="check2"), "mode 'check2' must be create"),
    (dict(line={"mode": "go"}), "mode"),
    (dict(line={"name": "X" * 40}), "too long"),
    (dict(line={"checks": {"open": ["CB_X"]}}), "Name.Class"),
    (dict(line={"checks": {"closed": ["Load X.ElmLod"]}}), "must be an ElmCoup"),
    (dict(line={"checks": {"open": ["CB_X.ElmCoup"], "closed": ["CB_X.ElmCoup"]}}), "both"),
    (dict(line={"checks": {"maybe": []}}), "checks keys"),
    (dict(line={"mode": "extract"}), "extract_revision"),
    (dict(line={"study_case": ""}), "study_case"),
    (dict(line={"breaker": ""}), "line.breaker is empty"),
    (dict(line={"receiving_terminal": ""}), "receiving_terminal"),
    (dict(line={"name": "  "}), "line.name"),
])
def test_config_rejects(tmp_path, kw, msg):
    run_ = kw.pop("run", "line")
    with pytest.raises(bs.StudyError, match=msg):
        bs.parse_config(raw_config(tmp_path, run_, **kw))


def test_only_selected_study_is_validated(tmp_path):
    raw = raw_config(tmp_path, "line")
    raw["transformer"]["name"] = ""
    bs.parse_config(raw)                                   # line run ignores the trf section
    with pytest.raises(bs.StudyError):
        bs.parse_config(raw, study_override="transformer")


def test_yaml_template_parses_for_both_studies():
    import yaml
    raw = yaml.safe_load((ROOT / "blackstart.yaml").read_text(encoding="utf-8"))
    line, trf_ = bs.parse_all(raw)
    assert (line.study, trf_.study) == ("line", "transformer")
    assert line.study == "line" and line.mode == "create" and line.study_code == "MAG"
    assert line.element.name == "VVL-EOS380 P" and line.code == "VVL-EOS380-P"
    assert line.breakers["breaker"].name == "RA6_VSA"
    assert line.terminals["LINE_B"].name == "Terminal(27)"
    trf = bs.parse_config(raw, study_override="transformer")
    assert trf.element.name == "VVL TR421" and trf.breakers["breaker"].name == "TR421_VS380"
    assert trf.code == "VVL-TR421" and trf.terminals == {}
    assert trf.variables["I_kA"] == "m:i"


def test_yaml_marks_every_user_field():
    text = (ROOT / "blackstart.yaml").read_text(encoding="utf-8")
    top = text.split("ADVANCED")[0]
    for key in ("run:", "mode:", "output_root:", "study_case:", "name:", "breaker:", "receiving_terminal:"):
        lines = [l for l in top.splitlines() if l.strip().startswith(key)]
        assert lines and all("<-- EDIT" in l for l in lines), key
    assert "parent" not in text


def test_peak_from_extremes():
    assert bs.peak_from_extremes(1.2, 0.1, -1.5, 0.2) == (1.5, -1.5, 0.2)
    assert bs.peak_from_extremes(1.6, 0.1, -1.5, 0.2) == (1.6, 1.6, 0.1)


def test_summarise_verdict_and_kv_check(tmp_path):
    cfg = cfg_for(tmp_path)
    term = FakeObj("T", "ElmTerm", uknom=380.0)
    chans = bs.voltage_channels(cfg, "LINE_B", term)
    peaks = []
    for c in chans:
        pu = 1.7 if (c.quantity == "Vll" and c.phase == "B") else 1.2
        v = pu if c.unit == "pu" else pu * bs.pu_peak_base_kv(380.0, c.quantity)
        peaks.append(bs.Peak(c, v, v, 0.01))
    s = bs.summarise(peaks, {"LINE_B": 380.0})
    assert s.max_vll_pu == pytest.approx(1.7) and s.max_vll_at == "LINE_B B"
    assert s.verdict == "FAIL" and s.kv_check == "OK" and s.max_i_ka is None
    peaks[-1].peak_abs *= 1.1
    assert bs.summarise(peaks, {"LINE_B": 380.0}).kv_check.startswith("MISMATCH")


def test_safe_csv_buffers_when_locked(tmp_path, monkeypatch):
    path = tmp_path / "p.csv"
    w = bs.SafeCsv(path, ["a"], log())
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
        bs.SafeCsv(path, ["a"], log())


def test_safe_csv_backup_when_still_locked(tmp_path, monkeypatch):
    path = tmp_path / "p.csv"
    w = bs.SafeCsv(path, ["a"], log())
    real_open = builtins.open

    def fake_open(p, mode="r", *a, **k):
        if Path(p) == path and mode == "a":
            raise PermissionError()
        return real_open(p, mode, *a, **k)

    monkeypatch.setattr(builtins, "open", fake_open)
    w.append([[1]])
    w.close()
    backups = list(tmp_path.glob("p_BACKUP_*.csv"))
    assert len(backups) == 1 and "1" in backups[0].read_text()


def test_next_revision_uses_disk_and_pf(tmp_path):
    cfg = cfg_for(tmp_path)
    assert bs.next_revision(cfg, []) == 1
    (cfg.element_folder / "r04_20261215-000000_dt050u").mkdir(parents=True)
    assert bs.next_revision(cfg, ["MAG_OHL_Line-1_T00_r06", "other_r09"]) == 7
    assert bs.next_revision(cfg, []) == 5


# ================================================================ EMT settings

def test_emt_settings_corrected_and_reported():
    app = FakeApp()
    lg = log()
    rows = bs.ensure_emt_settings(app, lg)
    inc = app.inc
    assert inc.GetAttribute("iopt_sim") == "ins" and inc.GetAttribute("iopt_show") == 1
    assert inc.GetAttribute("iopt_adapt") == 0 and inc.GetAttribute("iopt_sync") == 0
    assert inc.GetAttribute("ciopt_sample") == 0 and inc.GetAttribute("tstart") == -0.1
    assert inc.GetAttribute("dtemt") == pytest.approx(bs.STEP_S)
    assert app.sim.GetAttribute("tstop") == pytest.approx(bs.T_STOP_S)
    assert app.ldf.GetAttribute("iopt_at") == 0
    assert all(r["ok"] for r in rows)
    assert any("corrected" in l for l in lg.lines)


def test_emt_optional_setting_missing_warns_required_missing_stops():
    app = FakeApp()
    del app.inc._attrs["iopt_adapt"]
    rows = bs.ensure_emt_settings(app, log())
    assert [r["ok"] for r in rows if r["check"] == "ComInc.iopt_adapt"] == [None]
    del app.inc._attrs["iopt_show"]
    with pytest.raises(bs.StudyError, match="iopt_show"):
        bs.ensure_emt_settings(app, log())


# ================================================================ line study

def test_line_full_sweep(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path)
    folder = run(app, cfg)
    evts = app.events.GetContents("*.EvtSwitch")
    assert [e.loc_name for e in evts] == [cfg.event_name(ms) for ms in range(21)]
    for ms, e in zip(range(21), evts):
        assert unwrap(e.GetAttribute("p_target")) is app.cb_a
        assert e.GetAttribute("time") == pytest.approx(ms / 1000)
        assert e.GetAttribute("i_switch") == 1 and e.GetAttribute("i_allph") == 1
    assert [e.loc_name for e in evts if not e.GetAttribute("outserv")] == [cfg.event_name(0)]
    res = app.case.GetContents("*.ElmRes")
    assert [r.loc_name for r in res] == [cfg.result_name(ms, 1) for ms in range(21)]
    assert len(res[0].vars) == 2 * 4 * 3
    assert app.cb_a.GetAttribute("on_off") == 0
    assert app.calls == ["ComInc", "ComSim"] * 21

    assert folder.name.startswith("r01_") and folder.name.endswith("_dt200u")
    p = "MAG_OHL_Line-1_r01"
    rows = rows_of(folder / f"{p}_peaks.csv")
    assert [int(r["closing_ms"]) for r in rows] == list(range(21))
    assert all(r["kV_pu_check"] == "OK" for r in rows)
    assert len(rows_of(folder / f"{p}_peaks-long.csv")) == 21 * 24
    assert len(list((folder / "plots").glob("*.png"))) == 21
    assert len(list((folder / "waveforms").glob("*_window.csv"))) == 21
    assert (folder / f"{p}_closing-sweep.png").stat().st_size > 10_000
    assert (folder / f"{p}_closing-sweep-by-location.png").is_file()
    meta = json.loads((folder / f"{p}_run.json").read_text())
    assert meta["status"] == "complete" and meta["completed_instants_ms"] == list(range(21))
    assert set(meta["locations"]) == {"BUS_A", "LINE_B"}
    assert meta["locations"]["BUS_A"]["terminal"].endswith("BB1_T.ElmTerm")
    assert meta["locations"]["LINE_B"]["terminal"].endswith("LINEB_T.ElmTerm")
    assert meta["line_end_sending"].endswith("LINEA_T.ElmTerm")
    assert all(c["ok"] for c in meta["network_state_checks"])
    assert all(r["ok"] is not False for r in meta["emt_settings"])
    assert "Done in" in (folder / f"{p}_log.txt").read_text()


def test_line_peaks_match_waveforms(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path)
    folder = run(app, cfg)
    rows = {int(r["closing_ms"]): r for r in rows_of(folder / "MAG_OHL_Line-1_r01_peaks.csv")}
    names = {"m:u": "Vpg_{}_pu", "m:ul": "Vll_{}_pu", "m:U": "Vpg_{}_kV", "m:Ul": "Vll_{}_kV"}
    for ms in (0, 7, 10, 20):
        res = app.case.GetContents(f"{cfg.result_name(ms, 1)}.ElmRes")[0]
        for col, (obj, var) in enumerate(res.vars):
            base, ph = var.rsplit(":", 1)
            key = f"{app.role_of[obj.loc_name]}_" + names[base].format(ph)
            assert float(rows[ms][key]) == pytest.approx(max(abs(v) for v in res.data[col]), abs=1e-4)
    worst = max(rows.values(), key=lambda r: float(r["worst_pu"]))
    assert int(worst["closing_ms"]) == 10 and worst["verdict"] == "FAIL"
    assert rows[0]["verdict"] == "PASS"


def test_second_run_never_overwrites(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path)
    f1, f2 = run(app, cfg), run(app, cfg)
    assert f1 != f2 and f2.name.startswith("r02_")
    names = [r.loc_name for r in app.case.GetContents("*.ElmRes")]
    assert len(names) == 42 and cfg.result_name(5, 2) in names
    assert len(app.events.GetContents("*.EvtSwitch")) == 21


def test_extract_and_plots_modes(tmp_path):
    app = FakeApp()
    folder = run(app, cfg_for(tmp_path))
    calls = len(app.calls)
    f = run(app, cfg_for(tmp_path, line={"mode": "extract", "extract_revision": 1}), extract=True)
    assert f.name.startswith("r01_") and f.name.endswith("_extract") and len(app.calls) == calls
    out = bs.replot(cfg_for(tmp_path, line={"mode": "plots", "plots_folder": folder.name}), log())
    assert len(list(out.glob("*.png"))) == 23


def test_create_mode_sets_up_without_simulating(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path, line={"mode": "create"})
    assert bs.create(app, cfg, log()) == 1
    assert app.calls == []                                     # no ComInc, no ComSim
    res = app.case.GetContents("*.ElmRes")
    assert [r.loc_name for r in res] == [cfg.result_name(ms, 1) for ms in range(21)]
    assert all(len(r.vars) == 2 * 4 * 3 and r.time == [] for r in res)
    evts = app.events.GetContents("*.EvtSwitch")
    assert len(evts) == 21 and [e.loc_name for e in evts if not e.GetAttribute("outserv")] == [cfg.event_name(0)]
    assert app.inc.GetAttribute("iopt_sim") == "ins" and app.sim.GetAttribute("tstop") == pytest.approx(bs.T_STOP_S)
    assert app.cb_a.GetAttribute("on_off") == 0
    assert not cfg.element_folder.exists()                     # nothing written to disk


def test_create_twice_reuses_the_prepared_files(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path)
    assert bs.create(app, cfg, log()) == 1 and bs.create(app, cfg, log()) == 1
    assert len(app.case.GetContents("*.ElmRes")) == 21 and len(app.events.GetContents("*.EvtSwitch")) == 21


def test_run_uses_the_prepared_files_then_a_new_revision(tmp_path):
    app = FakeApp()
    cfg = cfg_for(tmp_path)
    bs.create(app, cfg, log())
    prepared = app.case.GetContents("*.ElmRes")
    f1 = run(app, cfg)
    assert f1.name.startswith("r01_") and [unwrap(r) for r in app.case.GetContents("*.ElmRes")] == [unwrap(r) for r in prepared]
    assert all(r.time for r in prepared)                       # the prepared files now hold the results
    assert bs.create(app, cfg, log()) == 2                     # r01 has data: never reused
    f2 = run(app, cfg)
    assert f2.name.startswith("r02_") and len(app.case.GetContents("*.ElmRes")) == 42


def test_run_activates_the_study_case_by_name(tmp_path):
    app = FakeApp()
    app.case = app.cases["Base Case"]
    bs.create(app, cfg_for(tmp_path), log())
    assert app.activations == ["Line energisation case"]
    assert app.cases["Base Case"].GetContents("*.ElmRes") == []


def test_missing_study_case_stops(tmp_path):
    app = FakeApp()
    with pytest.raises(bs.StudyError, match="'Other case' not found"):
        bs.create(app, cfg_for(tmp_path, line={"study_case": "Other case"}), log())


def test_missing_variable_is_reported(tmp_path):
    app = FakeApp()
    real = app.sim.Execute

    def drop_last_column():
        rc = real()
        res = app.inc.GetAttribute("p_resvar")
        res.data = res.data[:-1]
        return rc

    app.sim.Execute = drop_last_column
    with pytest.raises(bs.StudyError, match="Variables missing"):
        run(app, cfg_for(tmp_path))


def test_simulation_failure_stops_and_records(tmp_path):
    app = FakeApp()
    app.fail_sim = 1
    cfg = cfg_for(tmp_path)
    with pytest.raises(bs.StudyError, match="ComSim"):
        run(app, cfg)
    folder = next(cfg.element_folder.iterdir())
    assert json.loads(next(folder.glob("*_run.json")).read_text())["status"].startswith("stopped")


def test_foreign_event_blocks_run(tmp_path):
    app = FakeApp()
    app.events.CreateObject("EvtShc", "Fault 1")
    with pytest.raises(bs.StudyError, match="Other events"):
        run(app, cfg_for(tmp_path))


def test_duplicate_line_name_needs_parent(tmp_path):
    app = FakeApp(extra_line=True)
    with pytest.raises(bs.StudyError, match='name: "Line 1", parent: "Grid"'):
        run(app, cfg_for(tmp_path))
    run(app, cfg_for(tmp_path, line={"name": {"name": "Line 1", "parent": "Grid"}}))


def test_breaker_substation_from_yaml(tmp_path):
    app = FakeApp()
    sub = FakeObj("Eemshaven 220", "ElmSubstat", app.grid, sShort="EEM220")
    twin = FakeObj("CB_A", "ElmCoup", sub, on_off=1)
    app.connect(twin, "bus1", app.term("T220_1")); app.connect(twin, "bus2", app.term("T220_2"))
    app.network.append(twin)
    lg = log()
    bs.create(app, cfg_for(tmp_path, line={"substation": "Grid"}), lg)
    assert app.cb_a.GetAttribute("on_off") == 0 and twin.GetAttribute("on_off") == 1
    with pytest.raises(bs.StudyError, match="it does exist in: 'Grid', 'Eemshaven 220'"):
        bs.create(app, cfg_for(tmp_path, line={"substation": "Nowhere 380"}), log())
    with pytest.raises(bs.StudyError, match="does not lead to line"):  # short name matches the twin
        bs.create(app, cfg_for(tmp_path, line={"substation": "eem220"}), log())


def test_duplicate_breaker_message_suggests_substation(tmp_path):
    app = FakeApp()
    sub = FakeObj("Eemshaven 220", "ElmSubstat", app.grid)
    twin = FakeObj("CB_A", "ElmCoup", sub, on_off=1)
    na1, na2 = (next(o for o in app.network if o.loc_name == n) for n in ("NA1_T", "NA2_T"))
    app.connect(twin, "bus1", na1); app.connect(twin, "bus2", na2)  # both in the line bay: undecidable
    app.network.append(twin)
    with pytest.raises(bs.StudyError, match='substation: "Eemshaven 220"'):
        bs.create(app, cfg_for(tmp_path), log())


def test_duplicate_breaker_name_resolved_by_connection(tmp_path):
    app = FakeApp()
    elsewhere = FakeObj("Other 220", "ElmSubstat", app.grid)
    twin = FakeObj("CB_A", "ElmCoup", elsewhere, on_off=1)        # same name, another substation
    app.connect(twin, "bus1", app.term("T220_1")); app.connect(twin, "bus2", app.term("T220_2"))
    app.network.append(twin)
    lg = log()
    bs.create(app, cfg_for(tmp_path), lg)
    assert any("Breaker (swept)" in l and "Grid.ElmNet\\CB_A" in l for l in lg.lines)
    assert twin.GetAttribute("on_off") == 1                       # the other one is untouched


def test_terminal_override(tmp_path):
    app = FakeApp()
    app.sra._attrs["on_off"] = 0                      # breaker reaches no busbar through closed switches
    with pytest.raises(bs.StudyError, match="advanced.terminals.BUS_A"):
        run(app, cfg_for(tmp_path))
    folder = run(app, cfg_for(tmp_path, advanced={"terminals": {"BUS_A": "BB2_T"}}))
    meta = json.loads(next(folder.glob("*_run.json")).read_text())
    assert meta["locations"]["BUS_A"]["terminal"].endswith("BB2_T.ElmTerm")


def test_receiving_terminal_must_be_the_far_line_end(tmp_path):
    with pytest.raises(bs.StudyError, match="SENDING end"):
        bs.create(FakeApp(), cfg_for(tmp_path, line={"receiving_terminal": "LINEA_T"}), log())
    with pytest.raises(bs.StudyError, match="receiving end is 'LINEB_T'"):
        bs.create(FakeApp(), cfg_for(tmp_path, line={"receiving_terminal": "NB1_T"}), log())


def test_receiving_end_closed_onto_busbar_warns(tmp_path):
    app = FakeApp()
    lg = log()
    bs.create(app, cfg_for(tmp_path), lg)
    assert any("Receiving end" in l and "open (nothing live" in l for l in lg.lines)
    app.cb_b._attrs["on_off"] = 1
    lg = log()
    bs.create(app, cfg_for(tmp_path), lg)
    assert any("not open-ended" in l and "busbar BUSB_T" in l for l in lg.lines)
    assert app.cb_b.GetAttribute("on_off") == 1                   # the script never touches breaker B


def test_busbar_found_through_selector_disconnectors(tmp_path):
    app = FakeApp()
    app.sra._attrs["on_off"], app.srb._attrs["on_off"] = 0, 1   # bay now on busbar 2
    lg = log()
    bs.create(app, cfg_for(tmp_path), lg)
    assert any("BUS_A" in l and "BB2_T" in l for l in lg.lines)
    app.sra._attrs["on_off"] = 1                                # both: coupled, warn and take the first
    lg = log()
    bs.create(app, cfg_for(tmp_path), lg)
    assert any("several busbars" in l for l in lg.lines)


def test_line_disconnector_open_stops(tmp_path):
    app = FakeApp()
    app.sl_a._attrs["on_off"] = 0
    with pytest.raises(bs.StudyError, match="network state"):
        run(app, cfg_for(tmp_path))
    assert app.calls == []


def test_breaker_not_on_the_line_stops(tmp_path):
    app = FakeApp()
    app.network.append(app.branch("CB_Y", "ElmCoup", app.term("Y1_T"), app.term("Y2_T"), on_off=0))
    with pytest.raises(bs.StudyError, match="does not lead to line"):
        bs.create(app, cfg_for(tmp_path, line={"breaker": "CB_Y"}), log())


def test_config_state_checks(tmp_path):
    app = FakeApp()
    ok = cfg_for(tmp_path, line={"checks": {"open": ["CB_X.ElmCoup"], "out_of_service": ["Load X.ElmLod"],
                                            "in_service": ["BUSB_T.ElmTerm"]}})
    bs.create(app, ok, log())
    bad = cfg_for(tmp_path, line={"checks": {"closed": ["CB_X.ElmCoup"], "in_service": ["Load X.ElmLod"]}})
    app = FakeApp()
    with pytest.raises(bs.StudyError, match="2 network state check"):
        run(app, bad)
    assert app.calls == [] and app.case.GetContents("*.ElmRes") == []
    assert not bad.element_folder.exists()


def test_line_out_of_service_fails(tmp_path):
    app = FakeApp()
    app.line._attrs["outserv"] = 1
    with pytest.raises(bs.StudyError, match="Line 1 is out of service"):
        bs.create(app, cfg_for(tmp_path), log())


def test_unknown_check_object(tmp_path):
    with pytest.raises(bs.StudyError, match="not found"):
        bs.create(FakeApp(), cfg_for(tmp_path, line={"checks": {"open": ["NOPE.ElmCoup"]}}), log())


# ================================================================ transformer study

def test_trf_full_sweep(tmp_path):
    app = FakeApp("trf")
    cfg = cfg_for(tmp_path, "transformer")
    folder = run(app, cfg)
    evts = app.events.GetContents("*.EvtSwitch")
    assert len(evts) == 21 and all(unwrap(e.GetAttribute("p_target")) is app.cb for e in evts)
    assert app.cb.GetAttribute("on_off") == 0
    res = app.case.GetContents("*.ElmRes")[0]
    assert len(res.vars) == 2 * (12 + 3)               # HV, MV: 12 voltages + 3 currents each
    assert ("m:i:bushv:A" in [v for _, v in res.vars]) and ("m:i:busmv:C" in [v for _, v in res.vars])
    p = "MAG_TRF_LLS-TR413_r01"
    rows = rows_of(folder / f"{p}_peaks.csv")
    assert len(rows) == 21 and float(rows[10]["max_I_kA"]) > float(rows[0]["max_I_kA"])
    assert rows[10]["max_I_location"].startswith("HV")
    meta = json.loads((folder / f"{p}_run.json").read_text())
    assert meta["residual_flux"]["after"] == {"enable": 1, "A": 0.7, "B": -0.35, "C": -0.35}
    assert meta["taps"][0]["choice"] == 21
    assert meta["stray_capacitance"]["consider_capacitances"] == 1
    assert len(list((folder / "plots").glob("*.png"))) == 21


def test_trf_flux_target_on_others_off(tmp_path):
    app = FakeApp("trf")
    lg = log()
    bs.create(app, cfg_for(tmp_path, "transformer"), lg)
    t = app.trf
    assert t.GetAttribute("iResFlux") == 1
    assert (t.GetAttribute("PsiresA"), t.GetAttribute("PsiresB"), t.GetAttribute("cPsiresC")) == pytest.approx((0.70, -0.35, -0.35), abs=1e-6)
    assert t.GetAttribute("PsiresA") != 0.70                       # stored in single precision, like PowerFactory
    assert app.other_trf.GetAttribute("iResFlux") == 0
    assert any("switched OFF on 1 other" in l for l in lg.lines)


@pytest.mark.parametrize("du, expected", [(1.25, 21), (-1.25, 1)])
def test_trf_tap_lowest_mv_voltage(tmp_path, du, expected):
    app = FakeApp("trf", du=du)
    bs.create(app, cfg_for(tmp_path, "transformer"), log())
    assert app.trf.GetAttribute("n3tap_h") == expected
    assert app.cb.GetAttribute("on_off") == 0            # breaker re-opened after load flows
    assert app.ldf.GetAttribute("iopt_at") == 0          # automatic tap adjustment off
    assert app.calls.count("ComLdf") == 2


def test_trf_tap_type_data_used_when_loadflow_fails(tmp_path):
    app = FakeApp("trf")
    app.fail_ldf = 1
    lg = log()
    bs.create(app, cfg_for(tmp_path, "transformer"), lg)
    assert app.trf.GetAttribute("n3tap_h") == 21
    assert any("load flow test failed" in l for l in lg.lines)


def test_trf_tap_disagreement_stops(tmp_path):
    app = FakeApp("trf")
    app.invert_ldf = True
    with pytest.raises(bs.StudyError, match="type data says"):
        bs.create(app, cfg_for(tmp_path, "transformer"), log())
    assert app.trf.GetAttribute("n3tap_h") == 11        # left where it was


def test_trf_tap_attributes_unknown_stops(tmp_path):
    app = FakeApp("trf")
    del app.trf._attrs["n3tap_h"], app.trf._attrs["n3tap_m"], app.trf._attrs["n3tap_l"]
    with pytest.raises(bs.StudyError, match="Tap position attributes"):
        bs.create(app, cfg_for(tmp_path, "transformer"), log())


def test_trf_capacitance_off_warns(tmp_path):
    app = FakeApp("trf")
    app.trf._attrs["iopt_hf"] = 0
    lg = log()
    bs.create(app, cfg_for(tmp_path, "transformer"), lg)
    assert any("Consider Capacitances' is OFF" in l for l in lg.lines)
    assert any("Cg_h 0.005" in l for l in lg.lines)


def test_trf_mv_connection_warns(tmp_path):
    app = FakeApp("trf")
    app.cb_mv._attrs["on_off"] = 1
    lg = log()
    bs.create(app, cfg_for(tmp_path, "transformer"), lg)
    assert any("The MV side is not open" in l and "busbar BB220_T" in l for l in lg.lines)


def test_trf_breaker_not_leading_to_hv_terminal(tmp_path):
    app = FakeApp("trf")
    other = app.term("OTHER_T")
    app.cb._attrs["bus2"] = FakeObj("c99", "StaCubic", other, cterm=other, obj_id=app.cb)
    with pytest.raises(bs.StudyError, match="does not lead to the transformer HV terminal"):
        bs.create(app, cfg_for(tmp_path, "transformer"), log())


def test_trf_bay_disconnector_open_stops(tmp_path):
    app = FakeApp("trf")
    app.st._attrs["on_off"] = 0
    with pytest.raises(bs.StudyError, match="network state"):
        run(app, cfg_for(tmp_path, "transformer"))
    assert app.calls == []


def test_trf_bay_disconnector_not_reported_as_connection(tmp_path):
    lg = log()
    bs.create(FakeApp("trf"), cfg_for(tmp_path, "transformer"), lg)
    assert any("TR413_ST" in l and "HV terminal" in l for l in lg.lines)
    assert not any("HV terminal" in l and "WARN" in l for l in lg.lines)


# ================================================================ entry point

def write_yaml(tmp_path, raw):
    import yaml
    path = tmp_path / "blackstart.yaml"
    path.write_text(yaml.safe_dump(raw), encoding="utf-8")
    return path


def test_main_both_studies_create_then_run(tmp_path, monkeypatch):
    app = FakeApp("both")
    raw = raw_config(tmp_path, run="both", mode="create")
    monkeypatch.setattr(bs, "config_path", lambda a: write_yaml(tmp_path, raw))
    assert bs.main(app) == 0
    assert app.calls.count("ComSim") == 0
    assert app.activations == ["Line energisation case", "Transformer energisation case"]
    for name in ("Line energisation case", "Transformer energisation case"):
        assert len(app.cases[name].GetContents("*.ElmRes")) == 21
    assert app.cases["Base Case"].GetContents("*.ElmRes") == []
    raw["mode"] = "run"
    assert bs.main(app) == 0
    assert app.calls.count("ComSim") == 42
    root = tmp_path / "out" / "MAG"
    assert len(list((root / "OHL" / "Line-1").glob("r01_*"))) == 1
    assert len(list((root / "TRF" / "LLS-TR413").glob("r01_*"))) == 1
    trf_log = next((root / "TRF" / "LLS-TR413").glob("r01_*/*_log.txt")).read_text()
    assert "Line 1" not in trf_log                             # each study has its own log


def test_main_both_carries_on_after_a_failed_study(tmp_path, monkeypatch):
    app = FakeApp("both")
    raw = raw_config(tmp_path, run="both", mode="create", line={"breaker": "NOPE"})
    monkeypatch.setattr(bs, "config_path", lambda a: write_yaml(tmp_path, raw))
    assert bs.main(app) == 1
    assert len(app.cases["Transformer energisation case"].GetContents("*.ElmRes")) == 21
    assert any("line FAILED" in m for _, m in app.messages)


def test_main_reports_errors_without_traceback(tmp_path, monkeypatch):
    app = FakeApp()
    monkeypatch.setattr(bs, "config_path", lambda a: tmp_path / "missing.yaml")
    assert bs.main(app) == 1
    assert any(level == "error" and "not found" in m for level, m in app.messages)


def test_transient_shape_sanity():
    assert transient_amp(10) == pytest.approx(0.7)
    assert math.isclose(bs.pu_peak_base_kv(380, "Vll"), 380 * math.sqrt(2))


def test_trf_capacitance_switch_missing_warns(tmp_path):
    app = FakeApp("trf")
    del app.trf._attrs["iopt_hf"]
    lg = log()
    bs.create(app, cfg_for(tmp_path, "transformer"), lg)
    assert any("no 'iopt_hf' attribute" in l for l in lg.lines)



def test_search_stays_in_the_bay_of_a_big_substation(tmp_path):
    """A 380 kV substation with many bays on both busbars: the lookup must not walk through them."""
    app = FakeApp()
    bb1, bb2 = (next(o for o in app.network if o.loc_name == n) for n in ("BB1_T", "BB2_T"))
    for i in range(150):
        n1, n2, end = app.term(f"BAY{i}_1"), app.term(f"BAY{i}_2"), app.term(f"BAY{i}_E")
        app.network += [n1, n2, end]
        for nm, t1, t2 in ((f"BAY{i}_SRA", bb1, n1), (f"BAY{i}_SRB", bb2, n1),
                           (f"BAY{i}_VS", n1, n2), (f"BAY{i}_SL", n2, end)):
            app.network.append(app.branch(nm, "ElmCoup", t1, t2, on_off=1))
    twin = FakeObj("CB_A", "ElmCoup", FakeObj("Eemshaven 220", "ElmSubstat", app.grid), on_off=1)
    app.connect(twin, "bus1", app.term("FAR_1")); app.connect(twin, "bus2", app.term("FAR_2"))
    app.network.append(twin)                                      # same name, other substation
    bs.create(app, cfg_for(tmp_path), log())
    visited = [k for k in bs._TOPO if k[0] == "c"]
    assert len(visited) < 30, len(visited)
    assert app.cb_a.GetAttribute("on_off") == 0 and twin.GetAttribute("on_off") == 1
