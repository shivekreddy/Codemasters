"""
LFSM-O / LFSM-U / FSM compliance checker for PowerFactory RMS exports
=====================================================================
Type D PPM / ESM, TenneT NL. Project values from the project config.

Requirements: NBNL PGMCV 2.0 §4.2.1 (LFSM-O), §4.2.2 (LFSM-U), §4.2.3 (FSM);
Netcode elektriciteit Art. 3.13 sub 4, Art. 3.24 sub 2 and 3. Method as DNV
report 25-1670 Rev. 2, Tables 4-2 to 4-11 (accepted by TenneT).

Input: one run folder in "Freq Raw Data". The cases checked are the CSV files
in it, whatever model they came from (freq_2 in one model, freq_2b in another):
    LFSMO_Step.csv (+ LFSMO_Step.json), LFSMU_Ramp.csv, FSM_Step.csv, ...
    export_manifest.json   (optional)
Case details (step event times, psetp) come from the case's .json, else from
export_manifest.json; without either the step events are detected in the POC
frequency and the P0 cross-check is skipped (both flagged).
Ramp cases: the ramps are detected in the POC frequency (the ramp profile
comes from the external .txt file, not from the manifest); Ti is the response
lag over the middle of each ramp (Tables 4-4, 4-7, 4-10).

Folders: from the project config next to this script (paths.root). Input is
the latest run in <root>\\Freq Raw Data (or paths.freq_run); the workbook goes
to <root>\\Freq Results\\<run>\\freq_results.xlsx, plots next to it.

Usage, from PowerFactory (ComPython): point a ComPython object at this script
and execute it.

Usage, command line (also used by the tests):
    python freq_4_compliance_check.py [<run folder>] [--out freq_results.xlsx] [--plots]
    (no folder: the folders from the project config, as in PowerFactory)

Reference samples are taken by index (duplicate timestamps at the events):
the last sample before an event and the last sample before the next event,
i.e. the PowerFactory cursor readings. Every assumption that triggers is
reported as a flag. Nothing is rounded until the table sheets.

Self-contained on purpose: importing frt_5_compliance_check.py from inside PowerFactory
would start the FRT check (it runs itself when PowerFactory is present).
"""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from dataclasses import dataclass, field

try:
    import numpy as np
    import pandas as pd
    import openpyxl  # noqa: F401  (needed to write freq_results.xlsx)
except ImportError as _exc:
    raise ImportError(
        f"freq_4_compliance_check.py needs pandas, numpy and openpyxl ({_exc}). Install them "
        f"into the Python that runs this script:\n"
        f'  "{os.path.join(sys.prefix, "python.exe")}" -m pip install pandas '
        f"numpy openpyxl matplotlib\n"
        f"(Python in use: {sys.prefix})") from _exc


# ==============================================================================
# SETTINGS FOR RUNNING FROM POWERFACTORY (ComPython): edit before executing
# ==============================================================================
# Folders: none to set here (project config paths.root, see the docstring).

# True -> also write PNG plots (needs matplotlib) to a "plots" folder next to
# the workbook
PF_PLOTS = True


# ==============================================================================
# CONFIGURATION (all editable)
# ==============================================================================
# Evaluation settings only. Pmax, the FSM deadband, the minimum regulating
# level (project config) and the nominal frequency, thresholds, droop, ramp
# rate and limits (grid code file) are added by build_config().
CONFIG: dict = {
    "pref_basis": "relative",        # NBNL 4.2.1-4.2.3: PPM Pref = actual power
    "ts_limit_all_s": 20.0,          # also reported against 20 s for all modes
    # Ti and Ts are not defined in 25-1670: project proposal, keep editable
    "ti_threshold_frac": 0.02,       # Ti: |P - P-before| >= 2 % of |dP expected| ...
    "ti_threshold_min_MW": 0.05,     # ... but at least 0.05 MW ...
    "persist_s": 0.2,                # ... and staying there for 0.2 s
    "ts_band_frac": 0.05,            # Ts: within P-simulated +/- 5 % of |dP expected|
    "ts_ignore_s": 0.05,             # excursions shorter than this are ignored
    "hold_min_s": 10.0,
    "settle_window_s": 2.0,          # P-simulated settled check before the next event
    "settle_frac": 0.005,            # max-min below 0.5 % of Pref
    "threshold_resp_frac": 0.005,    # threshold step: |dP| below 0.5 % of Pref
    "droop_dp_tol_frac": 0.05,       # droop: |dP-sim - dP-expected| <= 5 % of P-calculated
    "osc_window_s": 1.0,
    "osc_abs_tol_MW": 0.02,          # noise floor for "peak-to-peak grows"
    # pre-event checks (NBNL operating point, project values)
    "pre_window_s": 5.0,
    "pre_psetp_frac": 0.005,         # measured P0 vs psetp
    "pre_Q_frac_pmax": 0.01,
    "pre_U_tol_pu": 0.01,
    "pre_flat_frac": 0.002,          # max-min P below 0.2 % of P0
    "setpoints": {"U_POC_pu": 1.0, "Q_POC_Mvar": 0.0},
    # frequency signal checks against the manifest sequence
    "f_level_tol_Hz": 0.002,
    "f_flat_tol_Hz": 0.001,
    "step_search_s": 0.1,
    "bus_check_tol_MW": 0.01,        # bus1 vs bus2 power cross-check
    # FSM insensitivity (NBNL 4.2.3: <= 10 mHz; FSM deadband 0 mHz)
    "insensitivity_limit_mHz": 10.0,
    "insens_no_resp_frac": 0.10,     # "no response": |dP| < 10 % of the droop value
    "insens_present_frac": 0.50,     # "present": >= 50 % of the droop value, right sign
    # ramp cases (DNV 25-1670 Rev. 2 Tables 4-4, 4-7, 4-10): ramps detected in
    # the POC frequency; Ti = response lag over the middle 50 % of the ramp
    # step detection when a CSV comes without step events (.json / manifest)
    "step_detect_Hz": 0.005,         # jump between two samples
    "step_cluster_s": 0.5,           # jumps this close are one step
    "step_settle_s": 0.5,            # level measured from this long after the jump
    "step_level_window_s": 2.0,      # ... over this window
    "ramp_grid_s": 0.05,             # resampling step for the ramp detection
    "ramp_detect_frac": 0.5,         # |df/dt| > 50 % of the nominal rate = ramp
    "ramp_min_s": 1.0,               # ... for at least this long
    "ramp_level_tol_Hz": 0.0005,     # start / end: f within 0.5 mHz of the hold level
    "ramp_rate_tol_frac": 0.02,      # measured f ramp rate vs nominal (flag)
    "ramp_p_rate_tol_frac": 0.05,    # P ramp rate vs expected (flag)
    "ramp_mid_frac": 0.5,            # Ti and rates over the middle 50 % of the ramp
}

def project_settings(pcfg: dict, gc: dict) -> dict:
    """
    The project and grid code values of the check: from the project config
    (pcfg, already checked: no ENTER left) and the grid code file (gc).
    One droop for all modes, as before: the LFSM droop of the grid code file
    (the FSM droop setting of the project config is compared with it).
    """
    pmax = float(pcfg["plant"]["pmax_mw"])
    ctl = pcfg["controls"]
    afr = ((gc.get("requirements_type_2") or {}).get("active_power_frequency_response") or {})
    lo, lu = afr.get("lfsm_o") or {}, afr.get("lfsm_u") or {}
    st = (gc.get("study_settings") or {}).get("frequency") or {}
    fn = (gc.get("assumptions") or {}).get("nominal_frequency_hz")
    need = {"assumptions.nominal_frequency_hz": fn,
            "lfsm_o.activation_threshold_hz": lo.get("activation_threshold_hz"),
            "lfsm_u.activation_threshold_hz": lu.get("activation_threshold_hz"),
            "lfsm_o.droop_percent": lo.get("droop_percent"),
            "study_settings.frequency.ramp_rate_hz_per_min": st.get("ramp_rate_hz_per_min"),
            "study_settings.frequency.error_limit_percent": st.get("error_limit_percent"),
            "study_settings.frequency.ti_justify_s": st.get("ti_justify_s"),
            "study_settings.frequency.ts_limit_s": st.get("ts_limit_s")}
    missing = [k for k, v in need.items() if v is None]
    if missing:
        raise RuntimeError("grid code file: missing " + ", ".join(missing))
    return {
        "fn_Hz": float(fn),
        "Pmax_MW": pmax,
        "P_avail_MW": pmax,                      # plant limit (limit_power)
        "droop": float(lo["droop_percent"]) / 100.0,
        "fsm_droop_setting": float(ctl["fsm_droop_percent"]) / 100.0,
        "lfsm_o_threshold_Hz": float(lo["activation_threshold_hz"]),
        "lfsm_u_threshold_Hz": float(lu["activation_threshold_hz"]),
        "fsm_deadband_mHz": float(ctl["fsm_deadband_mhz"]),
        "P_min_reg_MW": float(ctl["p_min_reg_mw"]),
        "ramp_rate_Hz_per_min": float(st["ramp_rate_hz_per_min"]),
        "error_limit_pct": float(st["error_limit_percent"]),
        "ti_justify_s": float(st["ti_justify_s"]),
        "ts_limit_s": {str(k): float(v) for k, v in st["ts_limit_s"].items()},
    }


def build_config(pcfg: dict, gc: dict) -> dict:
    """CONFIG (evaluation settings) plus the project and grid code values."""
    cfg = dict(CONFIG)
    cfg.update(project_settings(pcfg, gc))
    return cfg


def load_config(script_file: str | None = None, config_file: str | None = None):
    """(cfg, project config) from the project config next to this script (or
    config_file), checked first: stops with the list of fields to fill in."""
    gcc = _gcc(script_file)
    path = gcc.resolve_config_path(script_file or __file__, config_file)
    pcfg = gcc.load_yaml(path)                    # raises if not filled in
    return build_config(pcfg, gcc.load_yaml(gcc.grid_code_path(pcfg, path))), pcfg


def droop_warning(cfg: dict) -> str | None:
    """Warning when the FSM droop setting differs from the droop used."""
    if abs(cfg["fsm_droop_setting"] - cfg["droop"]) > 1e-9:
        return (f"FSM droop setting {cfg['fsm_droop_setting'] * 100:g} % differs from the "
                f"droop used for every mode ({cfg['droop'] * 100:g} %, LFSM droop of the grid "
                f"code file): the FSM results use {cfg['droop'] * 100:g} %")
    return None


def _gcc(script_file: str | None = None):
    """gcc_common.py from the folder above this script."""
    common = os.path.dirname(os.path.dirname(os.path.abspath(script_file or __file__)))
    if common not in sys.path:
        sys.path.insert(0, common)
    sys.modules.pop("gcc_common", None)          # always that folder's gcc_common.py
    import gcc_common as gcc
    return gcc


MODES = {"LFSMO": "LFSM-O", "LFSMU": "LFSM-U", "FSM": "FSM", "FSMINS": "FSM-INS"}
MODE_ORDER = ("LFSM-O", "LFSM-U", "FSM")
SOURCE = "NBNL PGMCV 2.0 §4.2.1-4.2.3; method as DNV 25-1670 Rev. 2"

# Column keywords (gcc_common.RECORD_VARS_FREQ labels)
KEYWORDS = {
    "f":     r"frequency",
    "U":     r"pos(itive)?-seq(uence)? voltage",
    "P_exp": r"(?<!re)active power, export positive",
    "Q_exp": r"reactive power, export positive",
    "P_load": r"(?<!re)active power(?!, export)",
    "Q_load": r"reactive power(?!, export)",
}


# ==============================================================================
# 1.  EXPECTED ACTIVE POWER
# ==============================================================================

def pref_values(P0: float, mode: str, cfg: dict = CONFIG) -> dict:
    """
    Pref per frequency region (NBNL 4.2.1-4.2.3, PPM: Pref = actual power when
    the threshold is reached). FSM band: P0. Beyond 50.2 / 49.8 Hz: the power
    at the threshold (P0 in the LFSM cases; 0.92 / 1.08 P0 in the FSM case).
    """
    k = cfg["fn_Hz"] * cfg["droop"]
    fo, fu, fn = cfg["lfsm_o_threshold_Hz"], cfg["lfsm_u_threshold_Hz"], cfg["fn_Hz"]
    if fsm_active(mode):
        return {"band": P0, "O": P0 * (1 - _fsm_df(fo, cfg) / k),
                "U": P0 * (1 - _fsm_df(fu, cfg) / k)}
    return {"band": P0, "O": P0, "U": P0}


def fsm_active(mode: str) -> bool:
    """LFSM-O/U are always active; FSM only in the FSM (and FSM-INS) cases."""
    return mode in ("FSM", "FSM-INS")


def _fsm_df(f: float, cfg: dict) -> float:
    """f - fn reduced by the FSM deadband (0 mHz for this project)."""
    db = cfg["fsm_deadband_mHz"] / 1000.0
    d = f - cfg["fn_Hz"]
    return math.copysign(max(abs(d) - db, 0.0), d)


def p_expected(f: float, mode: str, P0: float, cfg: dict = CONFIG) -> tuple[float, bool]:
    """
    P-calculated [MW] at frequency f and whether it was clipped to
    [P_min_reg, P_avail]. Droop dP/Pref = -(df/fn)/droop
    (NBNL 4.2.1-4.2.3; DNV 25-1670 Rev. 2 Tables 4-3, 4-6, 4-9).
    """
    k = cfg["fn_Hz"] * cfg["droop"]
    fo, fu = cfg["lfsm_o_threshold_Hz"], cfg["lfsm_u_threshold_Hz"]
    pr = pref_values(P0, mode, cfg)
    if f > fo:
        p = pr["O"] * (1 - (f - fo) / k)
    elif f < fu:
        p = pr["U"] * (1 + (fu - f) / k)
    elif fsm_active(mode):
        p = P0 * (1 - _fsm_df(f, cfg) / k)
    else:
        p = P0
    lo, hi = cfg["P_min_reg_MW"], cfg["P_avail_MW"]
    clipped = p < lo or p > hi
    return min(max(p, lo), hi), clipped


def step_pref(f_from: float, f_to: float, mode: str, P0: float,
              cfg: dict = CONFIG) -> float | None:
    """
    Pref for the effective droop of one step: the Pref of the region both
    frequencies lie in. None if the step crosses a threshold or lies in the
    band of an LFSM case (no droop response there).
    """
    fo, fu = cfg["lfsm_o_threshold_Hz"], cfg["lfsm_u_threshold_Hz"]
    pr = pref_values(P0, mode, cfg)
    lo, hi = min(f_from, f_to), max(f_from, f_to)
    if lo >= fo - 1e-9 and hi > fo:
        return pr["O"]
    if hi <= fu + 1e-9 and lo < fu:
        return pr["U"]
    if fu - 1e-9 <= lo and hi <= fo + 1e-9 and fsm_active(mode):
        return pr["band"]
    return None


# ==============================================================================
# 2.  DATA
# ==============================================================================

@dataclass
class CaseData:
    """One export CSV, P and Q export positive."""
    name: str
    mode: str
    t: np.ndarray
    f: np.ndarray
    U: np.ndarray
    P: np.ndarray
    Q: np.ndarray
    flags: list = field(default_factory=list)


def _find(headers: list[str], key: str) -> str | None:
    hits = [h for h in headers if re.search(KEYWORDS[key], h, re.I)]
    if len(hits) > 1:
        raise ValueError(f"Column keyword '{KEYWORDS[key]}' matches {hits}.")
    return hits[0] if hits else None


def load_case(path: str, name: str, mode: str, cfg: dict = CONFIG) -> CaseData:
    """
    Read one export CSV. P and Q from the export-positive (bus2) columns; the
    load-oriented bus1 columns are a cross-check, or flipped (with a flag)
    when bus2 is missing.
    """
    df = pd.read_csv(path)
    hdr = list(df.columns)
    if "time_s" not in hdr:
        raise ValueError(f"{os.path.basename(path)}: no 'time_s' column.")
    flags = []
    col = {k: _find(hdr, k) for k in KEYWORDS}
    num = lambda c: pd.to_numeric(df[c], errors="coerce").to_numpy(dtype=float)
    for k in ("f", "U"):
        if col[k] is None:
            raise ValueError(f"No column matching '{KEYWORDS[k]}' in {os.path.basename(path)}.")
    sig = {}
    for q in ("P", "Q"):
        ce, cl = col[f"{q}_exp"], col[f"{q}_load"]
        if ce is not None:
            sig[q] = num(ce)
            if cl is not None:
                d = np.nanmax(np.abs(sig[q] + num(cl)))
                if d > cfg["bus_check_tol_MW"]:
                    flags.append(f"{q}: bus2 and -bus1 differ by up to {d:.3f} "
                                 f"(export-positive column used)")
        elif cl is not None:
            sig[q] = -num(cl)
            flags.append(f"{q}: no export-positive column; load-oriented '{cl}' "
                         f"multiplied by -1")
        else:
            raise ValueError(f"No {q} column in {os.path.basename(path)}.")
    return CaseData(name, mode, num("time_s"), num(col["f"]), num(col["U"]),
                    sig["P"], sig["Q"], flags)


def index_at_time(t: np.ndarray, t_ref: float) -> int:
    """
    Reference sample for an event at t_ref: the FIRST row at exactly t_ref
    (with duplicate timestamps that is the pre-event state), else the last
    row before t_ref. Same rule as frt_5_compliance_check.py.
    """
    exact = np.nonzero(np.abs(t - t_ref) < 1e-9)[0]
    if exact.size:
        return int(exact[0])
    before = np.nonzero(t < t_ref)[0]
    if before.size == 0:
        raise ValueError(f"No sample at or before t = {t_ref} s.")
    return int(before[-1])


def window(t: np.ndarray, t0: float, t1: float) -> np.ndarray:
    """Boolean mask of samples with t0 <= t < t1."""
    return (t >= t0 - 1e-12) & (t < t1 - 1e-12)


# ==============================================================================
# 3.  TIMING (pure functions)
# ==============================================================================

def _runs(mask: np.ndarray) -> list[tuple[int, int]]:
    """(start, end) index pairs (inclusive) of True runs."""
    if mask.size == 0:
        return []
    d = np.diff(np.concatenate(([0], mask.astype(int), [0])))
    return list(zip(np.nonzero(d == 1)[0], np.nonzero(d == -1)[0] - 1))


def _cross(t0, x0, t1, x1, level):
    """Time where x reaches `level` between (t0, x0) and (t1, x1)."""
    if x1 == x0 or t1 == t0:
        return t1
    return t0 + (level - x0) / (x1 - x0) * (t1 - t0)


def initial_delay(t: np.ndarray, p: np.ndarray, i_e: int, i_end: int,
                  thr: float, persist_s: float) -> float | None:
    """
    Ti [s]: from t_e = t[i_e] to the first time |P - P-before| reaches `thr`
    and stays there for persist_s (interpolated). Project definition; not
    stated in DNV 25-1670 (Table 4-3 reports Ti).
    """
    tt, dp = t[i_e:i_end + 1], np.abs(p[i_e:i_end + 1] - p[i_e])
    for a, b in _runs(dp >= thr):
        if tt[b] - tt[a] >= persist_s or b == len(tt) - 1:
            tc = tt[a] if a == 0 else _cross(tt[a - 1], dp[a - 1], tt[a], dp[a], thr)
            return float(tc - tt[0])
    return None


def settling_time(t: np.ndarray, p: np.ndarray, i_e: int, i_end: int,
                  p_final: float, band: float, ignore_s: float) -> float | None:
    """
    Ts [s]: from t_e until P stays within p_final +/- band up to the next
    event. Excursions shorter than ignore_s are ignored. None if P is still
    outside the band at the end of the hold. Project definition.
    """
    tt, dev = t[i_e:i_end + 1], np.abs(p[i_e:i_end + 1] - p_final)
    long_runs = [(a, b) for a, b in _runs(dev > band)
                 if tt[b] - tt[a] >= ignore_s or b == len(tt) - 1]
    if not long_runs:
        return 0.0
    a, b = long_runs[-1]
    if b == len(tt) - 1:
        return None
    tc = _cross(tt[b], dev[b], tt[b + 1], dev[b + 1], band)
    return float(tc - tt[0])


def overshoot_pct(p: np.ndarray, p_final: float, dp_exp: float) -> float:
    """Max excursion beyond P-simulated in the direction of the change, % |dP expected|."""
    ex = np.max((p - p_final) * math.copysign(1.0, dp_exp))
    return float(max(ex, 0.0) / abs(dp_exp) * 100.0)


def oscillation_growing(t: np.ndarray, p: np.ndarray, t0: float, t1: float,
                        win_s: float, tol: float) -> tuple[bool, list[float]]:
    """
    Peak-to-peak of P in consecutive windows from t0 to t1: True if a later
    window exceeds the first by more than tol (possible undamped oscillation).
    """
    pp = []
    w = t0
    while w + win_s <= t1 + 1e-9:
        m = window(t, w, w + win_s)
        if m.sum() > 1:
            pp.append(float(np.ptp(p[m])))
        w += win_s
    grow = len(pp) >= 2 and max(pp[1:]) > pp[0] + tol
    return grow, pp


# ==============================================================================
# 4.  EVALUATION
# ==============================================================================

def manifest_events(entry: dict) -> list[tuple[float, float]]:
    """[(time_s, freq_hz), ...] from the manifest step_events, sorted."""
    ev = entry.get("step_events")
    if not ev:
        raise ValueError("No step_events for this case: re-export it with the "
                         "latest freq_2 / freq_2b (they read the events from the "
                         "study case when the run manifest is missing).")
    out = []
    for e in ev:
        if isinstance(e, dict):
            out.append((float(e["time_s"]), float(e["freq_hz"])))
        else:
            out.append((float(e[0]), float(e[1])))
    return sorted(out)


def pre_event_checks(cd: CaseData, i_first: int, psetp: float | None,
                     cfg: dict = CONFIG) -> tuple[float, dict, list[str]]:
    """
    P0 = mean P over the pre_window_s before the first event (Pref is the
    actual power at the POC), plus the operating-point checks.
    """
    t, flags = cd.t, []
    t1 = t[i_first]
    m = window(t, t1 - cfg["pre_window_s"], t1)
    m[i_first] = True
    if t[0] > t1 - cfg["pre_window_s"] + 1e-9:
        flags.append(f"pre-event window shorter than {cfg['pre_window_s']:g} s "
                     f"(data starts at {t[0]:g} s)")
    P0 = float(np.mean(cd.P[m]))
    info = {"P0_MW": P0, "psetp_MW": psetp, "pre_t0": float(t[m][0]), "pre_t1": float(t1),
            "pre_P_ptp_MW": float(np.ptp(cd.P[m])),
            "pre_Q_max_dev_Mvar": float(np.max(np.abs(cd.Q[m] - cfg["setpoints"]["Q_POC_Mvar"]))),
            "pre_U_max_dev_pu": float(np.max(np.abs(cd.U[m] - cfg["setpoints"]["U_POC_pu"])))}
    if psetp:
        d = (P0 - psetp) / psetp
        info["P0_vs_psetp_pct"] = d * 100
        if abs(d) > cfg["pre_psetp_frac"]:
            flags.append(f"pre-event operating point: P0 {P0:.2f} MW differs from "
                         f"psetp {psetp:.2f} MW by {d * 100:+.2f} %")
    else:
        flags.append("no psetp in the manifest: P0 not cross-checked")
    if info["pre_Q_max_dev_Mvar"] > cfg["pre_Q_frac_pmax"] * cfg["Pmax_MW"]:
        flags.append(f"pre-event operating point: Q deviates up to "
                     f"{info['pre_Q_max_dev_Mvar']:.2f} Mvar from the setpoint")
    if info["pre_U_max_dev_pu"] > cfg["pre_U_tol_pu"]:
        flags.append(f"pre-event operating point: U1 deviates up to "
                     f"{info['pre_U_max_dev_pu']:.4f} pu from "
                     f"{cfg['setpoints']['U_POC_pu']} pu")
    if info["pre_P_ptp_MW"] > cfg["pre_flat_frac"] * P0:
        flags.append(f"pre-event not flat: P max-min {info['pre_P_ptp_MW']:.3f} MW "
                     f"(> {cfg['pre_flat_frac'] * 100:g} % of P0)")
    return P0, info, flags


def frequency_checks(cd: CaseData, t_ev: float, t_next: float, i_e: int,
                     f_from: float, f_to: float, cfg: dict = CONFIG) -> tuple[float, list[str]]:
    """Measured POC frequency against the manifest sequence (level, step, hold)."""
    t, f, flags = cd.t, cd.f, []
    if abs(f[i_e] - f_from) > cfg["f_level_tol_Hz"]:
        flags.append(f"frequency before the event {f[i_e]:.4f} Hz, expected {f_from:g} Hz")
    m = window(t, t_next - cfg["settle_window_s"], t_next)
    f_set = float(np.median(f[m])) if m.any() else float(f[i_e])
    if abs(f_set - f_to) > cfg["f_level_tol_Hz"]:
        flags.append(f"settled frequency {f_set:.4f} Hz, expected {f_to:g} Hz")
    if m.any() and np.ptp(f[m]) > cfg["f_flat_tol_Hz"]:
        flags.append(f"frequency not flat at the end of the hold "
                     f"(max-min {np.ptp(f[m]) * 1000:.2f} mHz)")
    ms = window(t, t_ev, t_ev + cfg["step_search_s"])
    if not ms.any() or np.max(np.abs(f[ms] - f[i_e])) < 0.5 * abs(f_to - f_from):
        flags.append(f"no frequency step found within {cfg['step_search_s']:g} s "
                     f"after t = {t_ev:g} s")
    if t_next - t_ev < cfg["hold_min_s"]:
        flags.append(f"hold {t_next - t_ev:.1f} s shorter than {cfg['hold_min_s']:g} s "
                     f"(P may not have settled)")
    return f_set, flags


def evaluate_step(cd: CaseData, k: int, t_ev: float, t_next: float | None,
                  f_from: float, f_to: float, P0: float,
                  psetp: float | None, cfg: dict = CONFIG) -> dict:
    """
    One frequency step (NBNL 4.2.1-4.2.3; DNV 25-1670 Rev. 2 Tables 4-3, 4-6,
    4-9): P-calculated, P-simulated, error, effective droop, Ti, Ts,
    overshoot, oscillation; threshold steps checked for no response.
    """
    t, p, mode = cd.t, cd.P, cd.mode
    i_e = index_at_time(t, t_ev)
    i_n = index_at_time(t, t_next) if t_next is not None else len(t) - 1
    t_end = t_next if t_next is not None else float(t[-1])
    f_set, flags = frequency_checks(cd, t_ev, t_end, i_e, f_from, f_to, cfg)

    pc_from, c1 = p_expected(f_from, mode, P0, cfg)
    pc_to, c2 = p_expected(f_to, mode, P0, cfg)
    if c1 or c2:
        flags.append("P-calculated clipped to [P_min_reg, P_avail]")
    pb, ps = float(p[i_e]), float(p[i_n])
    dpe, dps = pc_to - pc_from, ps - pb
    err = (ps - pc_to) / pc_to * 100.0 if pc_to else None
    if err is not None and abs(err) > cfg["error_limit_pct"]:
        flags.append(f"error {err:+.3f} % beyond +/-{cfg['error_limit_pct']:g} %")

    m2 = window(t, t_end - cfg["settle_window_s"], t_end)
    m2[i_n] = True
    ptp2, mean2 = float(np.ptp(p[m2])), float(np.mean(p[m2]))
    if ptp2 > cfg["settle_frac"] * P0:
        flags.append(f"not settled: P max-min {ptp2:.3f} MW over the last "
                     f"{cfg['settle_window_s']:g} s (2 s mean {mean2:.3f} MW)")

    r = {"case": cd.name, "mode": mode, "event": k, "t_event_s": t_ev,
         "t_next_s": t_next, "i_e": i_e, "i_next": i_n,
         "t_e_sample_s": float(t[i_e]), "t_sim_sample_s": float(t[i_n]),
         "f_from": f_from, "f_to": f_to, "df_Hz": f_to - f_from, "f_settled": f_set,
         "P_calc_from": pc_from, "P_calc": pc_to, "dP_expected": dpe,
         "P_calc_psetp": p_expected(f_to, mode, psetp, cfg)[0] if psetp else None,
         "P_before": pb, "P_sim": ps, "dP_sim": dps, "error_pct": err,
         "P_2s_ptp": ptp2, "P_2s_mean": mean2,
         "threshold_step": abs(dpe) < 1e-9, "eff_droop_pct": None,
         "Ti_s": None, "Ts_s": None, "overshoot_pct": None,
         "osc_pp": [], "osc_growing": False}

    if r["threshold_step"]:
        lim = cfg["threshold_resp_frac"] * P0
        if abs(dps) >= lim:
            flags.append(f"response inside the deadband / threshold not respected "
                         f"({dps:+.3f} MW, limit {lim:.3f} MW)")
            if not fsm_active(mode):
                flags.append("FSM appears active")
        r["threshold_ok"] = abs(dps) < lim
    else:
        pref = step_pref(f_from, f_to, mode, P0, cfg)
        r["Pref_MW"] = pref
        r["dP_dev_MW"] = dps - dpe
        r["dP_dev_limit_MW"] = cfg["droop_dp_tol_frac"] * abs(pc_to)
        r["droop_ok"] = abs(dps - dpe) <= r["dP_dev_limit_MW"]
        if not r["droop_ok"]:
            flags.append(f"droop: dP-sim {dps:+.3f} MW vs dP-expected {dpe:+.3f} MW, "
                         f"deviation beyond {r['dP_dev_limit_MW']:.3f} MW "
                         f"({cfg['droop_dp_tol_frac'] * 100:g} % of P-calculated)")
        if pref is not None and dps != 0:
            r["eff_droop_pct"] = -((f_to - f_from) / cfg["fn_Hz"]) / (dps / pref) * 100.0
        else:
            flags.append("effective droop not evaluated (step crosses a threshold)")
        thr = max(cfg["ti_threshold_frac"] * abs(dpe), cfg["ti_threshold_min_MW"])
        r["Ti_s"] = initial_delay(t, p, i_e, i_n, thr, cfg["persist_s"])
        if r["Ti_s"] is None:
            flags.append("no response found for Ti")
        elif r["Ti_s"] > cfg["ti_justify_s"]:
            flags.append(f"Ti {r['Ti_s']:.2f} s > {cfg['ti_justify_s']:g} s: justification needed")
        band = cfg["ts_band_frac"] * abs(dpe)
        r["Ts_s"] = settling_time(t, p, i_e, i_n, ps, band, cfg["ts_ignore_s"])
        if r["Ts_s"] is None:
            flags.append("Ts: P not within the band at the end of the hold")
        r["overshoot_pct"] = overshoot_pct(p[i_e:i_n + 1], ps, dpe)
        t_osc = t[i_e] + (r["Ts_s"] if r["Ts_s"] is not None else 0.0)
        r["osc_growing"], r["osc_pp"] = oscillation_growing(
            t, p, t_osc, t_end, cfg["osc_window_s"], cfg["osc_abs_tol_MW"])
        if r["osc_growing"]:
            flags.append("possible undamped oscillation")
    r["flags"] = flags
    return r


def evaluate_insensitivity(steps: list[dict], P0: float, cfg: dict = CONFIG) -> list[dict]:
    """
    FSM insensitivity (NBNL 4.2.3: insensitivity <= 10 mHz, deadband 0 mHz).
    |f - fn| <= limit: no response allowed. |f - fn| > limit: response present
    (>= insens_present_frac of the droop value) and in the right direction.
    f = fn: back at P0. Not assessed with the +/-5 % error criterion.
    """
    lim = cfg["insensitivity_limit_mHz"] / 1000.0
    out = []
    for s in steps:
        d = s["f_to"] - cfg["fn_Hz"]
        p_full, _ = p_expected(s["f_to"], "FSM", P0, cfg)
        dp_full, dp = p_full - P0, s["P_sim"] - P0
        tol = max(cfg["ti_threshold_min_MW"], cfg["insens_no_resp_frac"] * abs(dp_full))
        if abs(d) < 1e-9:
            test, ok = "back at P0", abs(dp) < max(tol, cfg["ti_threshold_min_MW"])
        elif abs(d) <= lim + 1e-9:
            test, ok = "no response allowed", abs(dp) < tol
        else:
            test = "response present, right direction"
            ok = (math.copysign(1, dp) == math.copysign(1, dp_full)
                  and abs(dp) >= cfg["insens_present_frac"] * abs(dp_full))
        out.append({"f_from": s["f_from"], "f_to": s["f_to"], "df_from_fn_mHz": d * 1000,
                    "test": test, "P_full_droop": p_full, "P_sim": s["P_sim"],
                    "dP_sim_vs_P0": dp, "pct_of_full_droop": (dp / dp_full * 100) if dp_full else None,
                    "tolerance_MW": tol, "pass": bool(ok)})
    return out


def evaluate_case(path: str, entry: dict, manifest: dict, cfg: dict = CONFIG) -> dict:
    """Evaluate one Step case: pre-event checks and every step from the manifest."""
    name = entry["name"]
    ctype = entry.get("type") or name.split()[0]          # "LFSMO Step" -> LFSMO
    mode = MODES.get(str(ctype).upper())
    if mode is None:
        raise ValueError(f"Unknown case type '{ctype}'.")
    if entry.get("missing_columns"):
        raise ValueError(f"export has missing columns {entry['missing_columns']} "
                         f"(written as zeros): re-export before evaluating.")
    cd = load_case(path, name, mode, cfg)
    flags = list(cd.flags)
    if entry.get("complete") is False:
        flags.append(f"run incomplete: ends at {entry.get('t_end_s')} s, "
                     f"t_stop {entry.get('t_stop')} s")

    if entry.get("step_events"):
        ev = manifest_events(entry)
    else:
        ev = detect_steps(cd.t, cd.f, cfg)
        flags.append("step events detected in the POC frequency (no step events in "
                     "the case .json / export_manifest.json)")
    f_level, events = ev[0][1], []
    for j, (t_ev, f_ev) in enumerate(ev):
        if j == 0 or t_ev <= cd.t[0] + 1e-9 or abs(f_ev - f_level) < 1e-9:
            if j > 0 and t_ev > cd.t[0] + 1e-9:
                flags.append(f"manifest event at {t_ev:g} s does not change the frequency")
            f_level = f_ev
            continue
        events.append((t_ev, f_level, f_ev))
        f_level = f_ev
    if not events:
        raise ValueError("no frequency step found (step events / POC frequency).")

    i_first = index_at_time(cd.t, events[0][0])
    psetp = entry.get("psetp")
    P0, pre, pflags = pre_event_checks(cd, i_first, psetp, cfg)
    flags += pflags

    steps = []
    for k, (t_ev, f_from, f_to) in enumerate(events):
        t_next = events[k + 1][0] if k + 1 < len(events) else None
        steps.append(evaluate_step(cd, k + 1, t_ev, t_next, f_from, f_to,
                                   P0, psetp, cfg))
    res = {"name": name, "mode": mode, "variant": "Step", "csv": os.path.basename(path), "P0": P0,
           "pre": pre, "steps": steps, "flags": flags}
    if mode == "FSM-INS":
        res["insens"] = evaluate_insensitivity(steps, P0, cfg)
    return res


def csv_has_results(path: str) -> bool:
    """False for an export of a case without results (header plus one row of
    zeros, written by earlier exports) or an empty file."""
    try:
        df = pd.read_csv(path, nrows=3)
    except Exception:
        return False
    if len(df) == 0:
        return False
    return not (len(df) == 1 and (pd.to_numeric(df.iloc[0], errors="coerce").fillna(0) == 0).all())


def snap_level(f: float, cfg: dict = CONFIG) -> float:
    """A detected hold level: onto the 0.1 Hz grid when within f_level_tol_Hz
    of it (the POC frequency settles e.g. at 50.999 Hz for 51.0 Hz), else to
    1 mHz (insensitivity levels such as 50.012 Hz)."""
    g = round(f, 1)
    return g if abs(f - g) <= cfg["f_level_tol_Hz"] else round(f, 3)


def detect_steps(t: np.ndarray, f: np.ndarray, cfg: dict = CONFIG) -> list[tuple[float, float]]:
    """
    Step events from the POC frequency, for a CSV without step events in its
    .json / the manifest: a jump of more than step_detect_Hz between two
    samples; jumps within step_cluster_s count as one step. Event time = the
    last sample before the jump; new level = median frequency over
    step_level_window_s after the cluster (1 mHz), steps that end at the old
    level (spikes) are dropped. Returns [(t, f), ...] incl. the initial level.
    """
    d = np.abs(np.diff(f))
    idx = np.nonzero(d > cfg["step_detect_Hz"])[0]
    level = snap_level(float(np.median(f[t <= t[0] + 1.0])), cfg)
    events = [(float(t[0]), level)]
    k = 0
    while k < idx.size:
        a = b = idx[k]
        while k + 1 < idx.size and t[idx[k + 1]] - t[b] <= cfg["step_cluster_s"]:
            k += 1
            b = idx[k]
        k += 1
        t1 = t[b + 1] + cfg["step_settle_s"]
        m = window(t, t1, t1 + cfg["step_level_window_s"])
        if not m.any():
            m = np.zeros_like(t, dtype=bool); m[-1] = True
        new = snap_level(float(np.median(f[m])), cfg)
        if abs(new - level) >= cfg["step_detect_Hz"]:
            events.append((float(t[a]), new))
            level = new
    return events


# ------------------------------------------------------------------------------
# Ramp cases
# ------------------------------------------------------------------------------

def is_ramp(entry: dict) -> bool:
    return entry.get("variant") == "Ramp" or "ramp" in str(entry.get("name", "")).lower()


def detect_ramps(t: np.ndarray, f: np.ndarray, cfg: dict = CONFIG) -> list[dict]:
    """
    Frequency ramps in the POC frequency (the ramp profile comes from the
    external .txt file, not from the manifest): |df/dt| above
    ramp_detect_frac x the nominal rate for at least ramp_min_s. Per ramp the
    hold levels before and after (f_from, f_to, rounded to 1 mHz), the start
    (last sample still at f_from) and the end (first sample at f_to).
    """
    dt = cfg["ramp_grid_s"]
    tu, iu = np.unique(t, return_index=True)            # first of duplicate rows
    fu = f[iu]
    tg = np.arange(tu[0], tu[-1] + 1e-9, dt)
    fg = np.interp(tg, tu, fu)
    h = max(int(round(0.5 / dt)), 1)                     # slope over 1 s
    slope = np.zeros_like(fg)
    slope[h:-h] = (fg[2 * h:] - fg[:-2 * h]) / (tg[2 * h:] - tg[:-2 * h])
    rate = cfg["ramp_rate_Hz_per_min"] / 60.0
    mask = np.abs(slope) > cfg["ramp_detect_frac"] * rate
    runs = [(a, b) for a, b in _runs(mask) if tg[b] - tg[a] >= cfg["ramp_min_s"]]
    tol = cfg["ramp_level_tol_Hz"]
    ramps = []
    for k, (a, b) in enumerate(runs):
        lo = runs[k - 1][1] if k else 0
        hi = runs[k + 1][0] if k + 1 < len(runs) else len(tg) - 1
        pre = fg[max(lo, a - int(2.0 / dt)):max(a - h, lo + 1)]
        post = fg[min(b + h, hi - 1):min(hi, b + int(2.0 / dt)) + 1]
        f_from = snap_level(float(np.median(pre if pre.size else fg[a:a + 1])), cfg)
        f_to = snap_level(float(np.median(post if post.size else fg[b:b + 1])), cfg)
        t_mid = 0.5 * (tg[a] + tg[b])
        lv_from = float(np.median(pre)) if pre.size else f_from    # measured levels
        lv_to = float(np.median(post)) if post.size else f_to
        before = np.nonzero((t <= t_mid) & (np.abs(f - lv_from) <= tol))[0]
        after = np.nonzero((t >= t_mid) & (np.abs(f - lv_to) <= tol))[0]
        if before.size == 0 or after.size == 0:
            continue
        i_s, i_t = int(before[-1]), int(after[0])
        ramps.append({"f_from": f_from, "f_to": f_to, "i_start": i_s, "i_end": i_t,
                      "t_start": float(t[i_s]), "t_end": float(t[i_t])})
    return ramps


def _fit_slope(x: np.ndarray, y: np.ndarray) -> float:
    """Least-squares slope dy/dx."""
    if x.size < 2 or np.ptp(x) == 0:
        return float("nan")
    return float(np.polyfit(x, y, 1)[0])


def evaluate_ramp(cd: CaseData, k: int, rp: dict, i_next: int, P0: float,
                  cfg: dict = CONFIG) -> dict:
    """
    One frequency ramp (NBNL 4.2.1-4.2.3; DNV 25-1670 Rev. 2 Tables 4-4, 4-7,
    4-10): P-calculated, P-simulated (end of the hold after the ramp), error,
    effective droop, Ti as the response lag over the middle 50 % of the ramp
    (time shift between the expected and the simulated P), P ramp rate, and
    Ts after the end of the ramp (report only). Ramps with no expected
    response (to a threshold) are checked for no response.
    """
    t, p, f, mode = cd.t, cd.P, cd.f, cd.mode
    f_from, f_to = rp["f_from"], rp["f_to"]
    i_s, i_t = rp["i_start"], rp["i_end"]
    t_s, t_t = rp["t_start"], rp["t_end"]
    t_n = float(t[i_next])
    flags = []
    pc_from, c1 = p_expected(f_from, mode, P0, cfg)
    pc_to, c2 = p_expected(f_to, mode, P0, cfg)
    if c1 or c2:
        flags.append("P-calculated clipped to [P_min_reg, P_avail]")
    pb, ps = float(p[i_s]), float(p[i_next])
    dpe, dps = pc_to - pc_from, ps - pb
    err = (ps - pc_to) / pc_to * 100.0 if pc_to else None
    if err is not None and abs(err) > cfg["error_limit_pct"]:
        flags.append(f"error {err:+.3f} % beyond +/-{cfg['error_limit_pct']:g} %")

    # measured frequency ramp rate over the middle of the ramp
    dur = t_t - t_s
    q = (1.0 - cfg["ramp_mid_frac"]) / 2.0
    mid = window(t, t_s + q * dur, t_t - q * dur)
    f_rate = _fit_slope(t[mid], f[mid]) * 60.0
    nom = math.copysign(cfg["ramp_rate_Hz_per_min"], f_to - f_from)
    if not math.isfinite(f_rate) or abs(f_rate - nom) > cfg["ramp_rate_tol_frac"] * abs(nom):
        flags.append(f"frequency ramp rate {f_rate:+.4f} Hz/min, expected {nom:+.2f} Hz/min")
    if t_n - t_t < cfg["hold_min_s"]:
        flags.append(f"hold after the ramp {t_n - t_t:.1f} s shorter than "
                     f"{cfg['hold_min_s']:g} s (P may not have settled)")

    end = min(t_n, float(t[-1]))
    m2 = window(t, end - cfg["settle_window_s"], end)
    m2[i_next] = True
    ptp2, mean2 = float(np.ptp(p[m2])), float(np.mean(p[m2]))
    if ptp2 > cfg["settle_frac"] * P0:
        flags.append(f"not settled: P max-min {ptp2:.3f} MW over the last "
                     f"{cfg['settle_window_s']:g} s (2 s mean {mean2:.3f} MW)")

    r = {"case": cd.name, "mode": mode, "event": k, "variant": "Ramp",
         "t_event_s": t_s, "t_ramp_end_s": t_t, "t_next_s": t_n,
         "i_e": i_s, "i_ramp_end": i_t, "i_next": i_next,
         "t_e_sample_s": float(t[i_s]), "t_sim_sample_s": float(t[i_next]),
         "f_from": f_from, "f_to": f_to, "df_Hz": f_to - f_from,
         "f_rate_Hz_per_min": f_rate, "f_settled": float(f[i_next]),
         "P_calc_from": pc_from, "P_calc": pc_to, "dP_expected": dpe,
         "P_calc_psetp": None, "P_before": pb, "P_sim": ps, "dP_sim": dps,
         "error_pct": err, "P_2s_ptp": ptp2, "P_2s_mean": mean2,
         "threshold_step": abs(dpe) < 1e-9, "eff_droop_pct": None,
         "Ti_s": None, "Ts_s": None, "overshoot_pct": None,
         "P_rate_MW_per_min": None, "P_rate_exp_MW_per_min": None,
         "osc_pp": [], "osc_growing": False}

    if r["threshold_step"]:
        lim = cfg["threshold_resp_frac"] * P0
        if abs(dps) >= lim:
            flags.append(f"response inside the deadband / threshold not respected "
                         f"({dps:+.3f} MW, limit {lim:.3f} MW)")
            if not fsm_active(mode):
                flags.append("FSM appears active")
        r["threshold_ok"] = abs(dps) < lim
    else:
        pref = step_pref(f_from, f_to, mode, P0, cfg)
        r["Pref_MW"] = pref
        r["dP_dev_MW"] = dps - dpe
        r["dP_dev_limit_MW"] = cfg["droop_dp_tol_frac"] * abs(pc_to)
        r["droop_ok"] = abs(dps - dpe) <= r["dP_dev_limit_MW"]
        if not r["droop_ok"]:
            flags.append(f"droop: dP-sim {dps:+.3f} MW vs dP-expected {dpe:+.3f} MW, "
                         f"deviation beyond {r['dP_dev_limit_MW']:.3f} MW "
                         f"({cfg['droop_dp_tol_frac'] * 100:g} % of P-calculated)")
        if pref is not None and dps != 0:
            r["eff_droop_pct"] = -((f_to - f_from) / cfg["fn_Hz"]) / (dps / pref) * 100.0
        # expected P along the ramp, anchored at the simulated P before it
        pc_t = np.array([p_expected(x, mode, P0, cfg)[0] for x in f[mid]]) - pc_from + pb
        s_exp = _fit_slope(t[mid], pc_t)
        s_sim = _fit_slope(t[mid], p[mid])
        if math.isfinite(s_exp) and abs(s_exp) > 1e-9:
            r["Ti_s"] = float(np.mean(pc_t - p[mid]) / s_exp)
            r["P_rate_exp_MW_per_min"] = s_exp * 60.0
            r["P_rate_MW_per_min"] = s_sim * 60.0
            if abs(s_sim - s_exp) > cfg["ramp_p_rate_tol_frac"] * abs(s_exp):
                flags.append(f"P ramp rate {s_sim * 60:+.3f} MW/min, expected "
                             f"{s_exp * 60:+.3f} MW/min (beyond "
                             f"+/-{cfg['ramp_p_rate_tol_frac'] * 100:g} %)")
            if r["Ti_s"] > cfg["ti_justify_s"]:
                flags.append(f"Ti {r['Ti_s']:.2f} s > {cfg['ti_justify_s']:g} s: "
                             f"justification needed")
            elif r["Ti_s"] < 0:
                flags.append(f"Ti {r['Ti_s']:.2f} s negative: P ahead of the expected ramp")
        else:
            flags.append("no expected P change over the middle of the ramp: Ti not evaluated")
        band = cfg["ts_band_frac"] * abs(dpe)
        ts = settling_time(t, p, i_t, i_next, ps, band, cfg["ts_ignore_s"])
        r["Ts_s"] = ts
        if ts is None:
            flags.append("Ts: P not within the band at the end of the hold")
        r["overshoot_pct"] = overshoot_pct(p[i_t:i_next + 1], ps, dpe)
        t_osc = t_t + (ts if ts is not None else 0.0)
        r["osc_growing"], r["osc_pp"] = oscillation_growing(
            t, p, t_osc, end, cfg["osc_window_s"], cfg["osc_abs_tol_MW"])
        if r["osc_growing"]:
            flags.append("possible undamped oscillation")
    r["flags"] = flags
    return r


def evaluate_ramp_case(path: str, entry: dict, cfg: dict = CONFIG) -> dict:
    """Evaluate one Ramp case: ramps detected in the POC frequency."""
    name = entry["name"]
    ctype = entry.get("type") or name.split()[0]
    mode = MODES.get(str(ctype).upper())
    if mode is None:
        raise ValueError(f"Unknown case type '{ctype}'.")
    if mode == "FSM-INS":
        raise ValueError("FSM insensitivity ramps are not evaluated (use the Step case).")
    if entry.get("missing_columns"):
        raise ValueError(f"export has missing columns {entry['missing_columns']} "
                         f"(written as zeros): re-export before evaluating.")
    cd = load_case(path, name, mode, cfg)
    flags = list(cd.flags)
    if entry.get("complete") is False:
        flags.append(f"run incomplete: ends at {entry.get('t_end_s')} s, "
                     f"t_stop {entry.get('t_stop')} s")
    ramps = detect_ramps(cd.t, cd.f, cfg)
    if not ramps:
        raise ValueError("no frequency ramp found in the POC frequency "
                         f"(nominal {cfg['ramp_rate_Hz_per_min']:g} Hz/min).")
    psetp = entry.get("psetp")
    P0, pre, pflags = pre_event_checks(cd, ramps[0]["i_start"], psetp, cfg)
    flags += pflags
    for a, b in zip(ramps, ramps[1:]):
        if abs(a["f_to"] - b["f_from"]) > cfg["f_level_tol_Hz"]:
            flags.append(f"ramp sequence: {a['f_to']:g} Hz after one ramp, next starts "
                         f"at {b['f_from']:g} Hz")
    steps = []
    for k, rp in enumerate(ramps):
        i_next = ramps[k + 1]["i_start"] if k + 1 < len(ramps) else len(cd.t) - 1
        steps.append(evaluate_ramp(cd, k + 1, rp, i_next, P0, cfg))
    return {"name": name, "mode": mode, "variant": "Ramp", "csv": os.path.basename(path),
            "P0": P0, "pre": pre, "steps": steps, "flags": flags}


# ==============================================================================
# 5.  OUTPUT
# ==============================================================================

def _r(x, n):
    return "-" if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), n)


def overview_sheet(res: dict, cfg: dict = CONFIG) -> pd.DataFrame:
    """DNV 25-1670 Tables 4-2 / 4-5 / 4-8: no blank cells; From != To where a change is expected."""
    rows = []
    for s in res["steps"]:
        pref = s.get("Pref_MW") or res["P0"]
        rows.append({"From freq. [Hz]": _r(s["f_from"], 3), "To freq. [Hz]": _r(s["f_to"], 3),
                     "Delta freq. [mHz]": _r(s["df_Hz"] * 1000, 1),
                     "From power [MW]": _r(s["P_calc_from"], 2), "To power [MW]": _r(s["P_calc"], 2),
                     "Delta power [% Pref]": _r(s["dP_expected"] / pref * 100, 2)})
    return pd.DataFrame(rows)


def steps_sheet(res: dict) -> pd.DataFrame:
    """DNV 25-1670 Tables 4-3 / 4-6 / 4-9."""
    rows = []
    for s in res["steps"]:
        rows.append({"From freq. [Hz]": _r(s["f_from"], 3), "To freq. [Hz]": _r(s["f_to"], 3),
                     "P-Calculated [MW]": _r(s["P_calc"], 2), "P-Simulated [MW]": _r(s["P_sim"], 2),
                     "Error [%]": _r(s["error_pct"], 3),
                     "Ti [s]": _r(s["Ti_s"], 1), "Ts [s]": _r(s["Ts_s"], 1)})
    return pd.DataFrame(rows)


def insens_sheet(res: dict) -> pd.DataFrame:
    rows = []
    for s in res["insens"]:
        rows.append({"From freq. [Hz]": _r(s["f_from"], 3), "To freq. [Hz]": _r(s["f_to"], 3),
                     "f - fn [mHz]": _r(s["df_from_fn_mHz"], 1), "Test": s["test"],
                     "P full droop [MW]": _r(s["P_full_droop"], 2),
                     "P-Simulated [MW]": _r(s["P_sim"], 2),
                     "dP vs P0 [MW]": _r(s["dP_sim_vs_P0"], 3),
                     "% of full droop": _r(s["pct_of_full_droop"], 1),
                     "Result": "pass" if s["pass"] else "FAIL"})
    return pd.DataFrame(rows)


def _max(vals):
    vals = [v for v in vals if v is not None]
    return max(vals) if vals else None


FAIL_FILL = "FF9999"                         # summary: failed / error cells
PASS_FILL = "C6EFCE"                         # summary: passed result cell


def case_summary(res: dict, cfg: dict = CONFIG) -> dict:
    """
    One summary row per evaluated case: {column: (text, failed)}. A column is
    FAIL when its criterion is not met (NBNL 4.2.1-4.2.3, limits in CONFIG).
    Ti > 2 s is "justification needed", not a fail (NBNL: needs justification).
    """
    m, steps = res["mode"], res["steps"]
    resp = [s for s in steps if not s["threshold_step"]]
    row = {"Case": (res["name"], False), "Mode": (m, False)}
    if m == "FSM-INS":
        for col in ("Thresholds", "Droop", "Error", "Ti", "Ts", "Oscillation"):
            row[col] = ("-", False)
        ok = all(x["pass"] for x in res["insens"])
        bad = [f"{x['df_from_fn_mHz']:+.0f} mHz" for x in res["insens"] if not x["pass"]]
        row["Insensitivity"] = ("pass" if ok else "FAIL at " + ", ".join(bad), not ok)
    else:
        th = [s for s in steps if s["threshold_step"]]
        if fsm_active(m) or not th:
            row["Thresholds"] = ("n/a", False)
        else:
            bad = [s for s in th if not s.get("threshold_ok", True)]
            row["Thresholds"] = ("pass" if not bad else
                                 "FAIL: response at " + ", ".join(f"{s['f_to']:g} Hz" for s in bad),
                                 bool(bad))
        # NBNL droop response: per step dP-sim within dP-expected +/- 5 % of
        # P-calculated (same basis as the error criterion); the effective
        # droop range is shown for information
        d = [s["eff_droop_pct"] for s in resp if s["eff_droop_pct"] is not None]
        chk = [s for s in resp if "droop_ok" in s]
        if chk:
            ok = all(s["droop_ok"] for s in chk)
            rng = f", eff. {min(d):.2f}-{max(d):.2f} %" if d else ""
            row["Droop"] = (f"{'pass' if ok else 'FAIL'} (dP within "
                            f"{cfg['droop_dp_tol_frac'] * 100:g} %{rng})", not ok)
        else:
            row["Droop"] = ("-", False)
        e = _max([abs(s["error_pct"]) for s in steps if s["error_pct"] is not None])
        ok = e is None or e <= cfg["error_limit_pct"]
        row["Error"] = ("-" if e is None else f"{'pass' if ok else 'FAIL'} (max {e:.3f} %)", not ok)
        ti = _max([s["Ti_s"] for s in resp])
        row["Ti"] = ("-" if ti is None else
                     f"{'pass' if ti <= cfg['ti_justify_s'] else 'justification needed'} "
                     f"(max {ti:.1f} s)", False)
        tss = [s["Ts_s"] for s in resp]
        lim = cfg["ts_limit_s"].get(m, 30.0)
        if not resp:
            row["Ts"] = ("-", False)
        elif res.get("variant") == "Ramp":
            ok = [x for x in tss if x is not None]
            row["Ts"] = ((f"max {max(ok):.1f} s after ramp end" if ok else "not settled")
                         + " (report only)", False)
        elif any(x is None for x in tss):
            row["Ts"] = ("FAIL (not settled)", True)
        else:
            ok = max(tss) <= lim
            row["Ts"] = (f"{'pass' if ok else 'FAIL'} (max {max(tss):.1f} s, limit {lim:g} s)", not ok)
        n = sum(s["osc_growing"] for s in resp)
        row["Oscillation"] = ("none" if n == 0 else f"FAIL ({n} step(s))", n > 0)
        row["Insensitivity"] = ("-", False)
    failed = any(f for _, f in row.values())
    row["Result"] = ("FAIL" if failed else "PASS", failed)
    fl = res["flags"] + [f"{s['f_from']:g}->{s['f_to']:g} Hz: {f}" for s in steps for f in s["flags"]]
    row["Flags"] = (f"{len(fl)}: " + " | ".join(fl) if fl else "none", False)
    return row


SUMMARY_COLS = ["Case", "Mode", "Result", "Thresholds", "Droop", "Error", "Ti", "Ts",
                "Oscillation", "Insensitivity", "Flags"]


def summary_rows(results: list[dict], others: list[dict], cfg: dict = CONFIG) -> list[dict]:
    """Every case in the manifest: evaluated ones with their verdicts, then the rest."""
    rows = [case_summary(r, cfg) for r in results]
    for o in others:
        red = o["status"] != "not evaluated"
        row = {c: ("-", False) for c in SUMMARY_COLS}
        row.update({"Case": (o["name"], False), "Mode": (o["mode"] or "-", False),
                    "Result": (o["status"].upper() if red else o["status"], red),
                    "Flags": (o["reason"], False)})
        rows.append(row)
    return rows


def write_summary(ws, rows: list[dict], title: str, cols: list[str],
                  widths: dict) -> None:
    """Summary tab: title, one row per case, failed cells red, passed results green."""
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    thin = Side(style="thin", color="999999")
    ws.cell(1, 1, title).font = Font(bold=True, size=13)
    n_fail = sum(1 for r in rows if r["Result"][1])
    ws.cell(2, 1, f"{len(rows)} case(s): {sum(1 for r in rows if r['Result'][0] == 'PASS')} pass, "
                  f"{n_fail} fail / error. Failed cells are red.")
    for c, h in enumerate(cols, 1):
        cell = ws.cell(4, c, h)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=HEADER_FILL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
    for r, row in enumerate(rows, 5):
        for c, col in enumerate(cols, 1):
            text, failed = row.get(col, ("-", False))
            cell = ws.cell(r, c, text)
            cell.border = Border(top=thin, bottom=thin, left=thin, right=thin)
            cell.alignment = Alignment(vertical="top", wrap_text=True,
                                       horizontal="left" if col in ("Case", "Flags") else "center")
            if failed:
                cell.fill = PatternFill("solid", fgColor=FAIL_FILL)
                cell.font = Font(bold=True, color="9C0006")
            elif col == "Result" and text == "PASS":
                cell.fill = PatternFill("solid", fgColor=PASS_FILL)
                cell.font = Font(bold=True, color="006100")
    for c, col in enumerate(cols, 1):
        ws.column_dimensions[get_column_letter(c)].width = widths.get(col, 14)
    ws.freeze_panes = "B5"


def raw_sheet(results: list[dict]) -> pd.DataFrame:
    rows = []
    for r in results:
        for s in r["steps"]:
            d = {k: v for k, v in s.items() if k not in ("flags", "osc_pp")}
            d["osc_pp_MW"] = ", ".join(f"{x:.4f}" for x in s["osc_pp"])
            d["flags"] = " | ".join(s["flags"])
            rows.append(d)
    return pd.DataFrame(rows)


def info_sheet(results: list[dict], manifest: dict, skipped: list[str],
               cfg: dict = CONFIG) -> pd.DataFrame:
    rows = [("Tool", "freq_4_compliance_check.py"), ("Basis", SOURCE),
            ("Run", manifest.get("run_tag")), ("Exported", manifest.get("exported"))]
    for r in results:
        pre = r["pre"]
        rows.append((f"P0 {r['name']}", f"{r['P0']:.3f} MW measured "
                     f"({pre['pre_t0']:.2f}-{pre['pre_t1']:.2f} s); psetp {pre['psetp_MW']}"))
    rows += [("Pmax", f"{cfg['Pmax_MW']} MW"), ("Droop", f"{cfg['droop'] * 100:g} %"),
             ("Pref basis", "actual power at the threshold (PPM, NBNL 4.2.1-4.2.3)"),
             ("Ti definition", f"|P - P-before| >= max({cfg['ti_threshold_frac'] * 100:g} % |dP exp|, "
                               f"{cfg['ti_threshold_min_MW']} MW) for {cfg['persist_s']} s (project proposal)"),
             ("Ts definition", f"P within P-sim +/- {cfg['ts_band_frac'] * 100:g} % |dP exp|, "
                               f"excursions < {cfg['ts_ignore_s'] * 1000:g} ms ignored (project proposal)"),
             ("Ramp Ti definition", "response lag over the middle "
                                    f"{cfg['ramp_mid_frac'] * 100:g} % of the ramp: mean(P-calc(f(t)) - P-sim(t)) "
                                    "/ (dP-calc/dt), P-calc anchored at P before the ramp"),
             ("Ramp Ts", "after the end of the ramp, same band as for steps (report only)"),
             ("Ramp detection", f"|df/dt| > {cfg['ramp_detect_frac'] * 100:g} % of "
                                f"{cfg['ramp_rate_Hz_per_min']:g} Hz/min for >= {cfg['ramp_min_s']:g} s; "
                                "start / end where f leaves / reaches the hold level")]
    for s in skipped:
        rows.append(("Skipped", s))
    return pd.DataFrame(rows, columns=["Item", "Value"])


def flags_sheet(results: list[dict]) -> pd.DataFrame:
    rows = [(r["name"], "case", f) for r in results for f in r["flags"]]
    rows += [(r["name"], f"{s['f_from']:g} -> {s['f_to']:g} Hz", f)
             for r in results for s in r["steps"] for f in s["flags"]]
    return pd.DataFrame(rows, columns=["Case", "Event", "Flag"])


# ------------------------------------------------------------------------------
# Report-ready tables (DNV 25-1670 Rev. 2 layout). Units are in the cell number
# format, so a copy into Word shows "50.0 Hz", "43.71 MW (Pref, FSM)", "-4% Pref",
# "0.4 s" while the cells stay numbers. Values are rounded as in the report.
# ------------------------------------------------------------------------------
HEADER_FILL = "9BD7F0"                       # header colour of the report tables
OVERVIEW_HEAD = ["From freq.", "To freq.", "Delta freq.", "From power", "To power", "Delta power"]
RESULTS_HEAD = ["From freq.", "To freq.", "P-Calculated", "P-Simulated", "Error", "Ti", "Ts"]
RAMP_RESULTS_HEAD = ["From freq.", "To freq.", "P-Calculated", "P-Simulated", "Error", "Ti"]
INSENS_HEAD = ["From freq.", "To freq.", "f - fn", "Test", "P full droop", "P-Simulated",
               "dP vs P0", "% of full droop", "Result"]


def _rh(x: float, n: int = 0) -> float:
    """
    Round half up as Excel shows it: first to 12 significant digits (float
    noise such as 45.53499999999999 is 45.535), then half up (45.535 -> 45.54;
    Python's round gives 45.53).
    """
    from decimal import Decimal, ROUND_HALF_UP
    return float(Decimal(f"{float(x):.12g}").quantize(Decimal(1).scaleb(-n), rounding=ROUND_HALF_UP))


def _dec(x: float, n_max: int = 3) -> int:
    """Decimals needed to show x (1 at least, n_max at most): 50.0 -> 1, 50.012 -> 3."""
    for n in range(1, n_max + 1):
        if abs(x * 10 ** n - round(x * 10 ** n)) < 1e-6:
            return n
    return n_max


def _num(n: int) -> str:
    return "0" + ("." + "0" * n if n else "")


def _signed(n: int, unit: str, pct: bool = False) -> str:
    """Excel format '+0.0" Hz";-0.0" Hz";0.0" Hz"' (pct: value shown x 100 with %)."""
    b = _num(n) + ("%" if pct else "")
    u = f'" {unit}"' if unit else ""
    return f"+{b}{u};-{b}{u};{b}{u}"


def pref_regime(f_from: float, f_to: float, mode: str, cfg: dict = CONFIG) -> str | None:
    """Which Pref a step uses: 'LFSM-O' / 'LFSM-U' beyond the thresholds, 'FSM' in the band (FSM case only)."""
    if max(f_from, f_to) > cfg["lfsm_o_threshold_Hz"] + 1e-9:
        return "LFSM-O"
    if min(f_from, f_to) < cfg["lfsm_u_threshold_Hz"] - 1e-9:
        return "LFSM-U"
    return "FSM" if fsm_active(mode) else None


def overview_cells(res: dict, cfg: dict = CONFIG, ramp: bool = False) -> list[list]:
    """
    DNV 25-1670 Tables 4-2 / 4-5 / 4-8 as (value, number format) cells. From
    power carries "(Pref, ...)" where a new Pref applies; Delta power in % of
    that Pref (ramps: % Pref/min at the configured ramp rate).
    """
    rows, last = [], None
    pr = pref_values(res["P0"], res["mode"], cfg)
    rr = cfg.get("ramp_rate_Hz_per_min", 0.2)
    for s in res["steps"]:
        reg = pref_regime(s["f_from"], s["f_to"], res["mode"], cfg)
        pref = {"LFSM-O": pr["O"], "LFSM-U": pr["U"]}.get(reg, res["P0"])
        tag = f" (Pref, {reg})" if reg and reg != last else ""
        last = reg
        fd = max(_dec(s["f_from"]), _dec(s["f_to"]))
        if ramp:
            d_f = (math.copysign(rr, s["df_Hz"]), _signed(1, "Hz/min"))
            dp = 0.0 if s["threshold_step"] else -math.copysign(rr, s["df_Hz"]) / cfg["fn_Hz"] / cfg["droop"]
            d_p = (_rh(dp, 4), _signed(0 if abs(dp * 100 - _rh(dp * 100)) < 1e-6 else 1, "Pref/min", True))
        else:
            d_f = (_rh(s["df_Hz"], fd), _signed(_dec(s["df_Hz"]), "Hz"))
            dp = s["dP_expected"] / pref
            d_p = (_rh(dp, 4), _signed(0 if abs(dp * 100 - _rh(dp * 100)) < 1e-6 else 1, "Pref", True))
        rows.append([(s["f_from"], _num(fd) + '" Hz"'), (s["f_to"], _num(fd) + '" Hz"'), d_f,
                     (_rh(s["P_calc_from"], 2), '0.00" MW' + tag + '"'),
                     (_rh(s["P_calc"], 2), '0.00" MW"'), d_p])
    return rows


def results_cells(res: dict) -> list[list]:
    """DNV 25-1670 Tables 4-3 / 4-6 / 4-9 (steps) or 4-4 / 4-7 / 4-10 (ramps,
    no Ts column) as (value, number format) cells."""
    ramp = res.get("variant") == "Ramp"
    rows = []
    for s in res["steps"]:
        fd = max(_dec(s["f_from"]), _dec(s["f_to"]))

        def tt(x):
            if s["threshold_step"]:
                return ("-", None)
            return ("not settled", None) if x is None else (_rh(x, 1), '0.0" s"')
        err = ("-", None) if s["error_pct"] is None else (_rh(s["error_pct"], 3), '0.000" %"')
        row = [(s["f_from"], _num(fd) + '" Hz"'), (s["f_to"], _num(fd) + '" Hz"'),
               (_rh(s["P_calc"], 2), '0.00" MW"'), (_rh(s["P_sim"], 2), '0.00" MW"'),
               err, tt(s["Ti_s"])]
        rows.append(row if ramp else row + [tt(s["Ts_s"])])
    return rows


def insens_cells(res: dict) -> list[list]:
    rows = []
    for s in res["insens"]:
        pct = s["pct_of_full_droop"]
        rows.append([(s["f_from"], '0.000" Hz"'), (s["f_to"], '0.000" Hz"'),
                     (_rh(s["df_from_fn_mHz"], 1), _signed(0, "mHz")), (s["test"], None),
                     (_rh(s["P_full_droop"], 2), '0.00" MW"'), (_rh(s["P_sim"], 2), '0.00" MW"'),
                     (_rh(s["dP_sim_vs_P0"], 3), _signed(3, "MW")),
                     ("-", None) if pct is None else (_rh(pct, 1), '0.0" %"'),
                     ("pass" if s["pass"] else "FAIL", None)])
    return rows


def _write_table(ws, r0: int, title: str, head: list[str], body: list,
                 widths: dict | None = None) -> int:
    """Title, blue header row, body rows (cells or ('section', text)). Returns the next free row."""
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    thin = Side(style="thin", color="000000")
    ws.cell(r0, 1, title).font = Font(bold=True)
    r = r0 + 1
    for c, h in enumerate(head, 1):
        cell = ws.cell(r, c, h)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=HEADER_FILL)
        cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
        cell.border = Border(top=thin, bottom=thin)
    for row in body:
        r += 1
        if isinstance(row, tuple) and row[0] == "section":
            ws.cell(r, 1, row[1]).font = Font(bold=True)
            continue
        for c, (v, fmt) in enumerate(row, 1):
            cell = ws.cell(r, c, v)
            if fmt:
                cell.number_format = fmt
            cell.alignment = Alignment(horizontal="center")
    for c in range(1, len(head) + 1):
        ws.cell(r, c).border = Border(bottom=thin)
    return r + 2


def _plain_sheet(ws, df: pd.DataFrame, widths: dict | None = None) -> None:
    """A DataFrame with the blue bold header row, wrapped text, set column widths."""
    from openpyxl.styles import Alignment, Font, PatternFill
    from openpyxl.utils import get_column_letter
    for c, h in enumerate(df.columns, 1):
        cell = ws.cell(1, c, h)
        cell.font = Font(bold=True)
        cell.fill = PatternFill("solid", fgColor=HEADER_FILL)
        cell.alignment = Alignment(wrap_text=True, vertical="center")
    for r, row in enumerate(df.itertuples(index=False), 2):
        for c, v in enumerate(row, 1):
            if isinstance(v, float) and math.isnan(v):
                v = None
            ws.cell(r, c, v).alignment = Alignment(wrap_text=True, vertical="top")
    for c, h in enumerate(df.columns, 1):
        ws.column_dimensions[get_column_letter(c)].width = (widths or {}).get(h, 18)


def write_excel(results: list[dict], path: str, manifest: dict, skipped: list[str],
                cfg: dict = CONFIG, others: list[dict] | None = None) -> None:
    """
    First tab: Summary, every case with pass / FAIL (failed cells red). Then
    one sheet per mode with the report tables (overview, then results), the
    FSM insensitivity table, and info / flags / raw.
    others: cases not evaluated ({name, mode, status, reason}).
    """
    from openpyxl import Workbook
    from openpyxl.utils import get_column_letter
    others = others or []
    wb = Workbook()
    ws = wb.active
    ws.title = "Summary"
    write_summary(ws, summary_rows(results, others, cfg),
                  f"Frequency response compliance summary ({manifest.get('run_tag') or 'run'})",
                  SUMMARY_COLS, {"Case": 16, "Mode": 10, "Result": 10, "Thresholds": 18,
                                 "Droop": 18, "Error": 18, "Ti": 22, "Ts": 26,
                                 "Oscillation": 13, "Insensitivity": 16, "Flags": 60})
    by_mode: dict = {}
    for r in results:
        by_mode.setdefault(r["mode"], {})[r.get("variant", "Step")] = r
    for m in sorted(by_mode, key=lambda x: (MODE_ORDER + ("FSM-INS",)).index(x)):
        st, rp = by_mode[m].get("Step"), by_mode[m].get("Ramp")
        if m == "FSM-INS":
            ws = wb.create_sheet("FSM insensitivity")
            _write_table(ws, 1, "FSM insensitivity at the POC (controller insensitivity, "
                         "FSM deadband 0 mHz)", INSENS_HEAD, insens_cells(st))
            widths = [12, 12, 10, 30, 13, 13, 13, 15, 9]
        else:
            ws = wb.create_sheet(m)
            body = []
            if st:
                body += [("section", "Simulation of frequency steps")] + overview_cells(st, cfg)
            if rp:
                body += [("section", "Simulation of frequency ramps")] + overview_cells(rp, cfg, ramp=True)
            nxt = _write_table(ws, 1, f"List of frequency steps for {m} simulation",
                               OVERVIEW_HEAD, body)
            if st:
                nxt = _write_table(ws, nxt, f"{m} simulation results at the POC (frequency steps)",
                                   RESULTS_HEAD, results_cells(st))
            if rp:
                nxt = _write_table(ws, nxt, f"{m} simulation results at the POC (frequency ramps)",
                                   RAMP_RESULTS_HEAD, results_cells(rp))
            widths = [12, 12, 14, 24, 13, 16, 12]
        for c, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(c)].width = w
        ws.sheet_properties.pageSetUpPr.fitToPage = True   # print / PDF: one page wide
        ws.page_setup.fitToHeight = 0
    _plain_sheet(wb.create_sheet("info"), info_sheet(results, manifest, skipped, cfg),
                 {"Item": 22, "Value": 90})
    _plain_sheet(wb.create_sheet("flags"), flags_sheet(results),
                 {"Case": 16, "Event": 20, "Flag": 90})
    raw = wb.create_sheet("raw")
    _plain_sheet(raw, raw_sheet(results))
    wb.save(path)


def plot_case(res: dict, path: str, out_dir: str, cfg: dict = CONFIG) -> None:
    """Overview (f and P against P-calculated) and one zoom per step (Ti, Ts)."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    cd = load_case(path, res["name"], res["mode"], cfg)
    os.makedirs(out_dir, exist_ok=True)
    tag = res["name"].replace(" ", "_")
    # P-calculated along the simulated frequency (staircase for steps, ramps for ramps)
    tc = cd.t
    pc = np.array([p_expected(x, res["mode"], res["P0"], cfg)[0] for x in cd.f])
    ramp = res.get("variant") == "Ramp"
    fig, ax = plt.subplots(figsize=(11, 4.5))
    ax.plot(cd.t, cd.P, label="P simulated (POC)")
    ax.plot(tc, pc, "--", label="P calculated")
    ax.set_xlabel("time [s]"); ax.set_ylabel("P [MW]"); ax.grid(True, alpha=0.3)
    ax2 = ax.twinx(); ax2.plot(cd.t, cd.f, color="grey", lw=0.8, label="f (POC)")
    ax2.set_ylabel("f [Hz]")
    ax.set_title(f"{res['name']}: P and f"); ax.legend(loc="lower left")
    fig.tight_layout(); fig.savefig(os.path.join(out_dir, f"{tag}_overview.png"), dpi=150)
    plt.close(fig)
    for s in res["steps"]:
        if s["threshold_step"]:
            continue
        te = s["t_e_sample_s"]
        if ramp:
            t1 = s["t_ramp_end_s"] + max(10.0, (s["Ts_s"] or 0.0) + 5.0)
            m = window(cd.t, te - 5.0, min(t1, s["t_next_s"]))
            fig, ax = plt.subplots(figsize=(8, 4))
            ax.plot(cd.t[m] - te, cd.P[m], label="P simulated")
            ax.plot(cd.t[m] - te, pc[m] - s["P_calc_from"] + s["P_before"], "--", color="k",
                    lw=0.8, label="P calculated (from P before)")
            ax.axvline(s["t_ramp_end_s"] - te, ls=":", color="grey", label="ramp end")
            ti = "-" if s["Ti_s"] is None else f"{s['Ti_s']:.1f} s"
            ax.set_xlabel("time after ramp start [s]"); ax.set_ylabel("P [MW]")
            ax.grid(True, alpha=0.3); ax.legend()
            ax.set_title(f"{res['name']}: {s['f_from']:g} -> {s['f_to']:g} Hz, Ti (lag) {ti}")
            fig.tight_layout()
            fig.savefig(os.path.join(out_dir, f"{tag}_ramp{s['event']}.png"), dpi=150)
            plt.close(fig)
            continue
        m = window(cd.t, te - 1.0, te + 10.0)
        fig, ax = plt.subplots(figsize=(8, 4))
        ax.plot(cd.t[m] - te, cd.P[m], label="P simulated")
        ax.axhline(s["P_calc"], ls="--", color="k", lw=0.8, label="P calculated")
        band = cfg["ts_band_frac"] * abs(s["dP_expected"])
        for b in (-band, band):
            ax.axhline(s["P_sim"] + b, ls=":", color="grey", lw=0.8)
        if s["Ti_s"] is not None:
            ax.axvline(s["Ti_s"], ls="--", color="tab:red", label=f"Ti {s['Ti_s']:.1f} s")
        if s["Ts_s"] is not None:
            ax.axvline(s["Ts_s"], ls="--", color="tab:green", label=f"Ts {s['Ts_s']:.1f} s")
        ax.set_xlabel("time after t_e [s]"); ax.set_ylabel("P [MW]"); ax.grid(True, alpha=0.3)
        ax.set_title(f"{res['name']}: {s['f_from']:g} -> {s['f_to']:g} Hz"); ax.legend()
        fig.tight_layout()
        fig.savefig(os.path.join(out_dir, f"{tag}_step{s['event']}.png"), dpi=150)
        plt.close(fig)


def console_summary(res: dict) -> str:
    lines = [f"{res['name']}  ({res['mode']})  P0 {res['P0']:.2f} MW"]
    if res["mode"] == "FSM-INS":
        for s in res["insens"]:
            lines.append(f"   {s['f_from']:.3f} -> {s['f_to']:.3f} Hz  P-sim {s['P_sim']:.3f}  "
                         f"{s['test']}: {'pass' if s['pass'] else 'FAIL'}")
    else:
        for s in res["steps"]:
            ti = "-" if s["Ti_s"] is None else f"{s['Ti_s']:.1f}"
            ts = "-" if s["Ts_s"] is None else f"{s['Ts_s']:.1f}"
            e = "-" if s["error_pct"] is None else f"{s['error_pct']:+.3f}"
            lines.append(f"   {s['f_from']:.3f} -> {s['f_to']:.3f} Hz  P-calc {s['P_calc']:.2f}  "
                         f"P-sim {s['P_sim']:.2f}  err {e} %  Ti {ti} s  Ts {ts} s"
                         + (f"   [{len(s['flags'])} flag(s)]" if s["flags"] else ""))
    for f in res["flags"]:
        lines.append(f"   FLAG: {f}")
    for s in res["steps"]:
        for f in s["flags"]:
            lines.append(f"   FLAG {s['f_from']:g}->{s['f_to']:g} Hz: {f}")
    return "\n".join(lines)


# ==============================================================================
# 6.  RUNNERS
# ==============================================================================

_say = print
_warn = print


def collect_cases(folder: str) -> dict | None:
    """
    The cases to check are the CSV files in `folder` (whatever model they
    came from): "LFSMO_Ramp.csv" is case "LFSMO Ramp" (type LFSMO, variant
    Ramp). Details per case (step events, psetp, t_stop) come from its
    <case>.json if present, else from export_manifest.json, else none:
    step events are then detected in the POC frequency and the P0
    cross-check is skipped (both flagged). Manifest entries without a CSV
    are ignored. Returns {"run_tag", "exported", "cases"}, None if the
    folder has no CSV file.
    """
    manifest = {}
    mpath = os.path.join(folder, "export_manifest.json")
    if os.path.isfile(mpath):
        try:
            with open(mpath, "r", encoding="utf-8") as f:
                manifest = json.load(f)
        except Exception as exc:
            _warn(f"export_manifest.json not read ({exc}); case .json files only")
    by_csv = {}
    for e in manifest.get("cases", []):
        fn = e.get("csv_file") or str(e.get("name", "")).replace(" ", "_") + ".csv"
        by_csv[fn.lower()] = e
    csvs = sorted(fn for fn in os.listdir(folder) if fn.lower().endswith(".csv"))
    if not csvs:
        return None
    cases, other_runs = [], []
    for fn in csvs:
        stem = fn[:-4]
        entry, src = None, "none"
        jpath = os.path.join(folder, stem + ".json")
        if os.path.isfile(jpath):
            try:
                with open(jpath, "r", encoding="utf-8") as f:
                    entry, src = json.load(f), stem + ".json"
            except Exception as exc:
                _warn(f"{stem}.json not read ({exc})")
        if not isinstance(entry, dict):
            entry, src = by_csv.get(fn.lower()), "export_manifest.json"
        entry = dict(entry or {})
        if not entry:
            src = "none"
        entry["name"] = entry.get("name") or stem.replace("_", " ")
        entry["csv_file"] = fn
        entry["meta_file"] = src
        parts = entry["name"].split()
        entry.setdefault("type", parts[0].upper() if parts else "")
        if "variant" not in entry and len(parts) > 1 and parts[-1] in ("Ramp", "Step"):
            entry["variant"] = parts[-1]
        if entry.get("run_folder") and entry["run_folder"] != manifest.get("run_tag"):
            other_runs.append(f"{entry['name']} ({entry['run_folder']})")
        cases.append(entry)
    if other_runs:
        _say("Cases from other run folders: " + ", ".join(other_runs))
    return {"run_tag": manifest.get("run_tag") or os.path.basename(os.path.normpath(folder)),
            "exported": manifest.get("exported"), "cases": cases}


load_manifest = collect_cases          # name used by earlier versions / tests


def run(folder: str, out: str | None = None, plots: bool = False,
        cfg: dict = CONFIG) -> int:
    """Evaluate every Step and Ramp case CSV in `folder`, write `out`. Returns 0 / 1."""
    w = droop_warning(cfg)
    if w:
        _warn(f"WARNING: {w}")
    manifest = collect_cases(folder)
    if manifest is None:
        _warn(f"No case CSV files in {folder} (run freq_2_export_raw_data.py first).")
        return 1
    out = out or os.path.join(folder, "freq_results.xlsx")
    results, skipped, others = [], [], []

    def other(name, entry, status, reason):
        skipped.append(f"{name}: {reason}")
        others.append({"name": name, "mode": MODES.get(str(entry.get("type", "")).upper()),
                       "status": status, "reason": reason})

    for entry in manifest.get("cases", []):
        name = entry.get("name", "?")
        path = os.path.join(folder, entry["csv_file"])
        if not csv_has_results(path):
            other(name, entry, "no results", "CSV holds no simulation data (case not simulated)")
            _warn(f"{name}: skipped (no simulation data in {entry['csv_file']})")
            continue
        try:
            res = (evaluate_ramp_case(path, entry, cfg) if is_ramp(entry)
                   else evaluate_case(path, entry, manifest, cfg))
        except Exception as exc:                 # one case never stops the others
            other(name, entry, "error", f"ERROR {exc}")
            _warn(f"ERROR {name}: {exc}")
            continue
        results.append(res)
        _say(console_summary(res))
        if plots:
            try:
                plot_case(res, path, os.path.join(os.path.dirname(os.path.abspath(out)), "plots"), cfg)
            except Exception as exc:
                _warn(f"   plot failed: {exc}")
    if not results and not others:
        _warn("No case evaluated.")
        return 1
    write_excel(results, out, manifest, skipped, cfg, others)
    _say("\nSUMMARY")
    for row in summary_rows(results, others, cfg):
        _say(f"   {row['Case'][0]:16s} {row['Result'][0]}")
    _say(f"\nWritten: {out}  ({len(results)} case(s) evaluated)")
    return 0 if results else 1


def default_folders(script_file: str | None = None) -> tuple[str, str]:
    """
    Input run folder and output workbook from the project config in Working
    Scripts (one source for all folders, see gcc_common.py section 0):
        input : <paths.root>\\Freq Raw Data\\<run>
        output: <paths.root>\\Freq Results\\<run>\\freq_results.xlsx
    <run> is paths.freq_run if set, else the latest FREQ_* run folder.
    """
    script_file = script_file or __file__
    gcc = _gcc(script_file)
    cfg = gcc.load_yaml(gcc.resolve_config_path(script_file))
    raw = gcc.results_dir(cfg, "freq_raw", create=False)
    run_name = gcc.run_name_setting(cfg, "FREQ")
    data = os.path.join(raw, run_name) if run_name else gcc.latest_run_dir(raw, "FREQ")
    if not data or not os.path.isdir(data):
        raise RuntimeError(f"No FREQ raw data found in {raw}"
                           + (f" for paths.freq_run = '{run_name}'" if run_name else "")
                           + ". Run freq_2_export_raw_data.py first.")
    out_dir = gcc.results_dir(cfg, "freq_results", os.path.basename(data.rstrip("/\\")))
    return data, os.path.join(out_dir, "freq_results.xlsx")


def main(argv: list[str] | None = None) -> int:
    """Command line entry point."""
    ap = argparse.ArgumentParser(description="LFSM-O / LFSM-U / FSM compliance checker")
    ap.add_argument("folder", nargs="?", default=None,
                    help="run folder (CSV files + export_manifest.json); default: from the project config")
    ap.add_argument("--out", default=None, help="default: freq_results.xlsx (in Freq Results\\<run> "
                                                "with the config folders, else in the folder)")
    ap.add_argument("--plots", action="store_true")
    ap.add_argument("--config", default=None,
                    help="project config (default: the one next to the scripts)")
    a = ap.parse_args(argv)
    cfg, _ = load_config(config_file=a.config)
    if a.folder is None:
        folder, out = default_folders()
        return run(folder, a.out or out, a.plots, cfg)
    return run(a.folder, a.out, a.plots, cfg)


def powerfactory_app():
    """The PowerFactory application when running inside PowerFactory, else None."""
    try:
        import powerfactory
        return powerfactory.GetApplication()
    except Exception:
        return None


def run_in_powerfactory(app) -> None:
    """ComPython entry point: PF_ settings, output to the PF output window."""
    global _say, _warn
    _say, _warn = app.PrintPlain, app.PrintWarn
    app.ClearOutputWindow()
    app.PrintPlain("=" * 72)
    app.PrintPlain("  LFSM-O / LFSM-U / FSM compliance check")
    app.PrintPlain("=" * 72)
    try:
        cfg, _ = load_config()
        folder, out = default_folders()
    except Exception as exc:
        app.PrintError(f"Project config: {exc}")
        return
    app.PrintPlain(f"  Data   : {folder}")
    app.PrintPlain(f"  Output : {out}" + ("   (+ plots)" if PF_PLOTS else ""))
    app.PrintPlain(f"  Python : {sys.prefix}\n")
    try:
        run(folder, out, PF_PLOTS, cfg)
    except PermissionError as exc:
        app.PrintError(f"Could not write the output: is {os.path.basename(out)} "
                       f"open in Excel? ({exc})")
    except Exception as exc:
        app.PrintError(f"Frequency compliance check aborted: {exc}")
        raise


# Run from PowerFactory (ComPython) with the PF_ settings, or from the command
# line with arguments. Importing the module (e.g. from the tests) runs nothing.
_PF_APP = powerfactory_app()
if _PF_APP is not None:
    run_in_powerfactory(_PF_APP)
elif __name__ == "__main__":
    sys.exit(main())
