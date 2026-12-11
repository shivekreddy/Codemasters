"""
Tests for the FRT plot captions in gcc_common.py (section 10): the caption
text per page and the run manifest lookup.

Run:  python -m pytest "Working Scripts/tests" -v
"""

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
import gcc_common as gcc                                  # noqa: E402

CASE = {"name": "FRT 3PH 0.05 Q0", "fault_type": "three_phase", "uret": 0.05,
        "t_fault": 1.0, "t_clear": 1.15, "psetp": 409.0, "qsetp": 0.0, "q_label": "Q0"}


def test_case_text_from_manifest():
    t = gcc.frt_case_text(CASE["name"], CASE, 409.0)
    assert t == ("Three-phase fault at the POC, retained voltage 0.05 pu for 150 ms "
                 "(fault at 1 s, cleared at 1.15 s); P = 409.0 MW (100 % Pmax), Q = 0 Mvar.")


def test_case_text_qmax_reduced_p():
    c = dict(CASE, name="FRT 1PH 0.5 Qmax", fault_type="single_phase_to_ground", uret=0.5,
             psetp=380.37, qsetp=134.97, q_label="Qmax")
    t = gcc.frt_case_text(c["name"], c, 409.0)
    assert t.startswith("Single-phase-to-ground fault at the POC, retained voltage 0.5 pu")
    assert "P = 380.4 MW (93 % Pmax), Q = +135.0 Mvar (Qmax)." in t


def test_case_text_without_manifest_reads_the_name():
    assert gcc.frt_case_text("FRT 2PH 0.3 Qmin") == (
        "Two-phase fault at the POC, retained voltage 0.3 pu; Qmin.")
    assert gcc.frt_case_text("Other case") == "Case Other case."


def test_page_captions():
    names = gcc.plot_label_names({"plot_labels": {"poc_busbar": "POC 150kV",
                                                  "gu_busbar2": "MV2", "inverter2": "PCS2"}})
    poc = gcc.frt_page_caption("POC", CASE["name"], CASE, 409.0, names)
    assert "Results at the POC (POC 150kV)" in poc and "export positive" in poc
    assert poc.endswith("Vertical lines: fault inception and clearance.")
    gu2 = gcc.frt_page_caption("GU Terminal 2", CASE["name"], CASE, 409.0, names)
    assert "Results at GU terminal 2 (MV2, PCS2)" in gu2 and "of the inverter" in gu2
    gu = gcc.frt_page_caption("GU Terminal", CASE["name"], CASE, 409.0, names)
    assert "Results at the GU terminal (GU 1, Inverter 1)" in gu
    other = gcc.frt_page_caption("Controller", CASE["name"], CASE, 409.0, names)
    assert other.endswith("Plot page 'Controller'.")
    for c in (poc, gu2, gu, other):
        assert chr(0x2014) not in c


def test_load_run_manifest_by_tag(tmp_path):
    cfg = {"paths": {"root": str(tmp_path)}}
    d = tmp_path / "Run Manifests"
    d.mkdir()
    (d / "FRT_2026-11-11_13-56-23_manifest.json").write_text(
        json.dumps({"plant": {"pmax_mw": 409.0}, "cases": [CASE]}), encoding="utf-8")
    man = gcc.load_run_manifest(cfg, "FRT_2026-11-11_13-56-23 (PPC Enabled)", "FRT")
    assert man["cases"][0]["name"] == CASE["name"]
    assert gcc.load_run_manifest(cfg, "FRT_2026-01-01_00-00-00", "FRT") == {}


def test_write_captions(tmp_path):
    p = gcc.write_captions(str(tmp_path), ["a.png: A", "", "b.png: B", ""])
    assert open(p, encoding="utf-8").read() == "a.png: A\n\nb.png: B\n"


def test_frt_exports_every_page():
    spec = gcc.PLOT_STUDIES["FRT"]
    assert spec["pages"][-1] == "*" and spec["captions"]
