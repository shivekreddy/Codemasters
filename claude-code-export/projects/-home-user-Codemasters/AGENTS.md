# AGENTS.md: GCC scripts (DIgSILENT PowerFactory)

Draft for Codex and other coding agents, made from the repo's CLAUDE.md on 2026-12-29. Review before committing.

This repo holds DIgSILENT PowerFactory 2025 (SP6) Python scripts for grid code compliance (GCC)
studies of Type D power park modules and storage modules (NBNL PGMCV / ESMCVD 2.0, Dutch RfG).
Report method and tables follow DNV report 25-1670 Rev. 2.
This file covers the GCC scripts only; the `blackstart/` folder is separate and not described here.

## How to work in this repo

- The PowerFactory scripts run **inside PowerFactory** as ComPython scripts (`import powerfactory`).
  The agent cannot run PowerFactory: test against a fake `powerfactory` module and say plainly what
  was and was not verified. Never invent PF output.
- The user runs the scripts and pastes the output window back. Keep scripts simple, with the
  settings at the top (`DRY_RUN`, `APPLY`, `RESTORE`, `CASE_FILTER` / `CASES`, `RUN_FOLDER`).
- Scripts that change the model start with `DRY_RUN = True` and log what they would do.
  Changes to plots should be reversible (backup or `UNDO` / `RESTORE`).
- Prefer adding a few lines to an existing script over rewriting it. When asked for a new
  standalone script, do not modify, import from or refactor existing scripts.
- Writing style: no em dashes or en dashes anywhere (code comments included), and no " -- " or
  spaced hyphens used as dashes.
- Tests: `python -m pytest "Working Scripts/tests" -v` and `python -m pytest EON/tests -v`
  (no PowerFactory needed). Run pyflakes on any script you change.

## Scripts per study

| Study | Scripts | Main run (in order) | Optional or utility |
|---|---|---|---|
| FRT / FFCI (NBNL 4.2.14, 4.2.16, 4.2.18) | 12 | frt_1, frt_3, frt_4, frt_5 | frt_2, frt_3b, frt_6, frt_7, frt_plots_zoom, frt_gu_current_247A, rename_poc_to_cp, inspect_calculated_result |
| Frequency (LFSM-O, LFSM-U, FSM, FSM insensitivity; NBNL 4.2.1 to 4.2.3) | 5 | freq_1, freq_2, freq_3, freq_4 | freq_2b |
| Standalone FRT (cases set up by hand) | 3 | export, check | recovery times |
| EON reactive power capability (NBNL §4.2.8, load flow) | 6 | eon_1 to eon_6 | none |

26 runnable scripts in all, plus shared code, configs and tests.

## 1. Working Scripts: the main suite (FRT and Frequency)

How it works:

- `project_config_update.yaml` is the project config and the only file edited per project:
  plant data, element `loc_name`s, `paths.root`, run settings (`setup_only`, `run_sim_only`).
- `netherlands_NC-RfG-TypeD.yaml` holds the grid code requirements and test sequences.
- `gcc_common.py` is the shared library (never run directly): folder and latest-run resolution,
  manifests, CSV export, recorded variable lists. The scripts in `FRT\` and `Frequency\` look for
  it, and the configs, one folder up.
- Each run is a `FRT_<timestamp>` or `FREQ_<timestamp>` folder under Study Cases (it may be renamed
  with text after the timestamp). Exports and checks use the latest run unless the config sets
  `paths.frt_run` / `paths.freq_run`.
- The number in a script name is its run order.
- FRT case names: `FRT <n>PH <Uret> <Q>`, e.g. `FRT 3PH 0.05 Q0`; report name `3P-5U-Q0`.
  Plot pages: `POC`, `GU Terminal 1` (HVC), `GU Terminal 2` (Novar) in the NNWZ project.

### FRT (10 in `FRT\`, 2 in `tools\`)

| Script | What it does |
|---|---|
| `frt_1_create_and_run_cases.py` | Builds every FRT case from the grid code (fault types × retained voltages × Q0/Qmax/Qmin): base case copy, fault and clearance events, recorded variables, POC and GU plot pages with fixed y-axes, P/Q setpoints. Runs them if `setup_only: false`. Writes the run manifest. |
| `frt_2_set_fault_impedance.py` | Optional. Writes R_f / X_f into the fault events so the retained voltage at the POC hits its target. Then rerun with `run_sim_only: true`. |
| `frt_3_export_raw_data.py` | One CSV per plot page per case (`POC.csv`, `GU Terminal 1.csv`, ...) plus `export_manifest.json`. |
| `frt_3b_export_selected_cases.py` | The same export, only for the listed cases (wildcards allowed), into a folder you choose. |
| `frt_4_export_plots.py` | PNG of every plot page per case, plus `captions.txt` with one caption per image. |
| `frt_5_compliance_check.py` | Evaluates every case (ride-through, k-factor, Ti,90, Ts, P recovery) and writes `frt_results.xlsx`: Summary tab plus the 3P/2P/1P report tables (DNV 25-1670 Tables 5-2 to 5-11). Also runs from the command line without PF. |
| `frt_6_reset_plot_scaling.py` | Utility. Puts the y-axes back to their fixed ranges after rescaling by hand; run before frt_4. |
| `frt_7_fix_poc_power_sign.py` | Runs made before frt_1 v5.6 only. Flips the POC P/Q and current curves with a ×(-1) Calculated Result and hides the original. Has `UNDO`. |
| `frt_plots_zoom.py` | Duplicates the POC and GU pages to `POC-zoomed`, `GU1-zoomed`, `GU2-zoomed`, sets the zoom window, exports PNGs to `FRT_ZOOM_<timestamp>`. Cursor value labels set to "Line Only" (VisXvalue `show` = 0). |
| `frt_gu_current_247A.py` | Rescales the GU current curves (m:i1P, m:i1Q, m:i2Q) on `GU Terminal 1` and `GU Terminal 2` from the 231 A base to 247 A with `in1*231/247` Calculated Results (or wraps an existing calc). Hides the originals, verifies against ElmRes at the last sample before clearance (HVC Iq 1.00 ± 0.01 in `CHECK_CASE`), JSON backup, `RESTORE`. `RELABEL = False` keeps the legend as "(p.u.)". Zoomed copies are not touched: re-run the zoom export after it. |
| `tools/rename_poc_to_cp.py` | Replaces the whole word "POC" with "CP" in plot labels and text (as per the CVD). Page tabs only with `RENAME_PAGES = True`, which other scripts would then not find. |
| `tools/inspect_calculated_result.py` | Read only. Prints every attribute of one graph's Calculated Results and data series. |

The user's PowerFactory copies of frt_plots_zoom, rename_poc_to_cp and frt_gu_current_247A are
named frt_8_plots_zoom, frt_9_rename_poc_to_cp and frt_10_rescale.

### Frequency (5 in `Frequency\`)

| Script | What it does |
|---|---|
| `freq_1_create_and_run_cases.py` | Builds LFSMO, LFSMU, FSM (Step and Ramp) and FSMINS (Step): base case copy, POC fed by the frequency voltage source, P = `freq_p_factor` × Pmax, Q = 0, frequency steps as `EvtParam` events, plot pages. Runs them if `setup_only: false`; writes the manifest. |
| `freq_2_export_raw_data.py` | One CSV and one `.json` per case plus `export_manifest.json`. |
| `freq_2b_export_selected_cases.py` | Only the cases switched on; for cases run in another model, pasted into the main run folder. |
| `freq_3_export_plots.py` | PNG of Plot 1 to 3 per case. |
| `freq_4_compliance_check.py` | Thresholds, droop, Ti, Ts, oscillation, insensitivity; writes `freq_results.xlsx` (Summary plus report tables 4-2 to 4-10). Ramp cases are evaluated (ramps detected in the CP frequency, Ti as the lag over the middle 50 % of the ramp). Also runs from the command line. |

Tests: `Working Scripts/tests/` (FRT check, frequency check, captions, paths).

Known open points (see `Working Scripts/README.md` section 9): NNWZ values still hard coded in the
check `CONFIG` dicts (Pmax 189.6 MW, 247 A base), FRT stop time 15 s. (Ramp cases are evaluated since commit 206a3ae; the README note is out of date.)

## 2. Standalone FRT: 3 single-file scripts

For FRT studies set up or simulated by hand. No `gcc_common`, no project config, no PyYAML;
settings at the top of each file.

| Script | What it does |
|---|---|
| `frt_standalone_export.py` | Same output as frt_3. Reads case names from study case and folder names (`1P-60U-Qmax` becomes `FRT 1PH 0.6 Qmax`); `CASE_NAMES` maps the rest. |
| `frt_standalone_check.py` | frt_5 in one file: same evaluation and workbook. NNWZ Novar values as defaults in `CONFIG`. |
| `frt_recovery_times.py` | Prints rise, settling and 10-90 % times of GU P and Ip1 after clearance, for comparison with PSS/E and PSCAD. |

## 3. EON: reactive power capability, 6 scripts

Load flow studies for NBNL §4.2.8 and Netcode Art. 3.19, done before the dynamic studies.
Self-contained: `eon_config.yaml`, `netherlands_RfG_reactive_power.yaml`, `eon_common.py`.
Covers PPM and ESM type D, including charging cases.

| Script | What it does |
|---|---|
| `eon_1_reactive_power_cases.py` | Checks first (inverters found, P follows setpoint, terminal voltages at PCC 1.10 / 0.85 pu). Finds Pmax by bisection plus a scan above, rounded down to 0.1 MW. Runs the 13 (or 12) RfG cases, Points 1 to 4 and the P-Q / U-Q sweeps, checking every inverter's voltage band and current limit. Exports. |
| `eon_2_reactive_power_check.py` | Pass/fail workbook (Summary, Table 4-1 layout, Pmax search) and `results.json`. |
| `eon_3_element_loading.py` | Element loading per case (CSV); run before eon_5. |
| `eon_4_capability_figures.py` | Report figures: U-Q / P-Q overviews, inverter limits, inverter P-Q diagram, one plot per case, captions. |
| `eon_5_report_tables.py` | Report tables (CSV) and draft summary text. |
| `eon_6_sld_export.py` | Single line diagram with results per case, for the appendix. |

Tests: `EON/tests/test_eon.py`.

## 4. Framework (not used by the studies yet)

`main.py` and `src/gcc_automation_tool/` (config loader, Project and requirement classes, PF
launcher, plot utilities) are the early start of a tool to drive everything from outside
PowerFactory. It currently only loads a config and lists the applicable requirements. None of
the study scripts use it.

## 5. GCC_Toolbox: the deployment package

`GCC_Toolbox/` holds deployment copies, built from the development scripts. Read
`GCC_Toolbox/USER_MANUAL.md` first.

- `Dynamic Studies/`: frt_1 to frt_5, freq_1 to freq_4, `gcc_common.py`, the grid code YAML and a
  **blank** `project_config.yaml`. `Reactive Power (EON)/`: eon_1 to eon_6, `eon_common.py`, blank
  `eon_config.yaml`.
- Main rule: no project value in any toolbox script or config. Every project field is an
  `ENTER <what to enter>` placeholder. Every script checks the config at start
  (`gcc_common.require_project_config`, `eon_common.check_config`), lists every field still on ENTER
  or not a number, and stops without touching the model. Never add a fallback value.
- TenneT study settings (fault time, stop times, P factor, limits) live in the grid code YAML
  `study_settings`, not in the scripts.
- Do not change the development scripts (`Working Scripts/`, `EON/`) for toolbox work; edit the copies.
- Testing: the shipped config is blank, so copy the toolbox and `Working Scripts/tests` to a scratch
  folder, write a filled test config there and a `conftest.py` that loads it into the checks' `CONFIG`
  via `project_settings`. Never commit a filled config into `GCC_Toolbox/`.
- Push to the branch the user names; small commits, one topic each.
- Open work and the agreed phase plan: `HANDOFF_PROMPT.md`, `AUDIT.md`, `CLAUDE_CODE_BRIEF.md`,
  `TENNET_PLOT_SPEC.md` in the repo root.
