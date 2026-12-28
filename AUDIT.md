# Phase 0 audit: GCC toolbox

Date: 2026-12-28. Branch `claude/peaceful-ptolemy-6ukrdb`, after commit 450ef4a.
Scope: `Working Scripts/`, `Standalone FRT/`, `EON/` (light read only, as the brief asks), `main.py`,
`src/`. `blackstart/` is out of scope.

Nothing was changed for this audit. Line numbers are those of the files at that commit.

**Verified here:** the code was read; the existing tests ran (159 passed, 12 skipped, sample-data tests
skipped because no samples are in the repo); pyflakes ran.
**Not verified:** nothing was run in PowerFactory. Every statement about PowerFactory behaviour that
is not in the code is marked "unknown".

---

## 1. Script inventory

### 1.1 Dynamic studies, shared files

| File | What it really does | Used by | Verdict |
|---|---|---|---|
| `gcc_common.py` (1848 lines) | Config and grid code loading, folder and latest-run resolution, run and export manifests, element lookup, recorded variable lists (`RECORD_VARS_FRT` line 167, `RECORD_VARS_FREQ` line 209), plot helpers (`set_xrange` 520, `set_yrange` 545, `add_x_ref_line` 579, `curve_label` 623, `make_graph` 649), plot export with ComWr (1487), FRT raw export (1729) | every FRT and Frequency script except `frt_5`, `freq_4`, `frt_plots_zoom`, `frt_gu_current_247A`, `frt_7` and the tools | Keep. Becomes the one place for plot settings (Phase 4) |
| `project_config_update.yaml` | The project config, filled in for one project | all suite scripts | The toolbox gets a blank `project_config.yaml` with ENTER placeholders (section 6). The filled file stays in the development area, for the equality test only |
| `netherlands_NC-RfG-TypeD.yaml` | Grid code requirements, FRT scenarios (lines 338 to 342), frequency step sequences (lines 201 to 298), k range 2 to 6 (line 358) | `frt_1`, `freq_1`, `frt_5` (warning check) | Keep. Never edited per project |

### 1.2 FRT

| Script | What it really does | Depends on / depended on by | Verdict |
|---|---|---|---|
| `frt_1_create_and_run_cases` | Builds 45 cases (3 fault types × 5 Uret × 3 Q) from the YAML, estimated fault impedance (`compute_fault_impedance` line 357), events, recorded variables, POC and GU pages (`setup_plot_pages` line 458), ComTasks for parallel runs, run manifest | gcc_common, config, YAML. Read by frt_2, 3, 4, 6 (run folder), frt_5 (via the exports) | Keep |
| `frt_2_set_fault_impedance` | Writes one hand-entered (R_f, X_f) per Uret into every fault event of a run, the same for all fault types and Q values. Does not run anything, does not read achieved voltages | gcc_common | Keep and rework (see 1.5) |
| `frt_3_export_raw_data` | Calls `gcc.export_frt_raw`: reads the recorded variables from each ElmRes, writes one CSV per page plus `export_manifest.json` | gcc_common | Keep |
| `frt_3b_export_selected_cases` | The same call with `case_patterns` and an output folder | gcc_common | Merge into frt_3 (two settings) |
| `frt_4_export_plots` | Calls `gcc.export_plots`: every page of every case to PNG, `captions.txt` | gcc_common | Keep; absorbs frt_6 and the zoom option |
| `frt_5_compliance_check` | Full evaluation from the CSVs, Excel workbook, optional PNG plots. Own hard-coded `CONFIG` (line 71); does not import gcc_common | the exports only | Keep; config values moved out (Phase 1) |
| `frt_6_reset_plot_scaling` | Sets y ranges again on the POC and GU pages (its own copy of the ranges) | gcc_common | Merge into frt_4 as an option, reading the same plot settings |
| `frt_7_fix_poc_power_sign` | Adds ×(-1) calc curves on the POC page, for runs made before frt_1 v5.6 | standalone, own `vec`/`setvec` (82, 89) | Archive |
| `frt_plots_zoom` | Copies POC and GU pages to `*-zoomed`, sets the time axis, hides cursor values, exports PNG | standalone, own config loading (179) and run folder search (213) | Merge into frt_4 as the Plot 3 option |
| `frt_gu_current_247A` | Adds `in1*231/247` calc curves on the GU current graphs, verifies, JSON backup, RESTORE | standalone, own `vec`/`setvec` (107, 117), `match_cases` (190) | Retire as a step; its calc-curve logic moves into frt_1 (brief F3) |
| `tools/rename_poc_to_cp` | Replaces "POC" with "CP" in plot text | standalone | Retire; frt_1 writes the label from the config |
| `tools/inspect_calculated_result` | Read-only dump of one graph's calc curves | standalone | Stays in the development area |

### 1.3 Frequency

| Script | What it really does | Verdict |
|---|---|---|
| `freq_1_create_and_run_cases` | Builds LFSMO, LFSMU, FSM (Step, Ramp) and FSMINS (Step); one stop time for all (330 s from the YAML, line 203); Plot 1 to 3 pages | Keep |
| `freq_2_export_raw_data` | One CSV and `.json` per case, export manifest; keeps pasted-in results of cases with no results in this model | Keep |
| `freq_2b_export_selected_cases` | Same files for the cases switched on, into another folder, no export manifest | Merge into freq_2 as an option. freq_4 reads the per-case `.json` first, so pasted cases keep working |
| `freq_3_export_plots` | Calls `gcc.export_plots` | Keep |
| `freq_4_compliance_check` | Evaluation and workbook; own `CONFIG` (line 77) with Pmax 189.6 MW | Keep; config values moved out |

### 1.4 Other folders

| Item | Verdict |
|---|---|
| `Standalone FRT/` (3 scripts) | Decision 4. `frt_standalone_check` is a 1399-line copy of frt_5 that will drift from the toolbox version (see section 4) |
| `EON/` (6 scripts, `eon_common.py`, 2 YAML, tests) | Copy as it is. Light read found no blocking issue; its tests pass. One pyflakes note in the tests only (`EON/tests/test_eon.py` line 247, unused `global SMAX`) |
| `main.py`, `src/gcc_automation_tool/` | Not used by any study script. Stays outside the toolbox |
| `Working Scripts/tests/` | Copied and extended outside the toolbox (Phase 5) |

### 1.5 frt_2: one pass is not enough

The brief asks whether one pass of frt_2 is enough. From the code it is not:

- frt_2 writes **one** impedance per Uret for all 9 cases at that Uret (3 fault types × 3 Q values).
  The plant's reactive current differs between Q0, Qmax and Qmin and between fault types, so the
  achieved residual voltage differs too. One value cannot put all 9 on target.
- frt_1's estimate ignores the reactive current injection (its own comment, line 363).
- Nothing reports target against achieved voltage. frt_5 checks `retained_tol_pu` 0.02 (line 102).

**Proposal:** frt_2 becomes a per-case loop, run after a simulation pass:
read the achieved fault voltage per case from the results, correct that case's X_f (and R_f by the
fixed R/X), write it, and log target, achieved and new impedance per case. The user reruns the cases
and repeats until all are within the tolerance (usually 2 to 3 passes). It does not simulate itself,
to keep "simulation scripts do not export CSVs" and the run control in frt_1.

---

## 2. Gap table against `TENNET_PLOT_SPEC.md`

"Unknown" means the PowerFactory attribute is not in the code and must be checked with an inspection
script before it is built.

### 2.1 All plots (spec section 1)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| Export format | `FORMAT = "png"`, passed to ComWr `iopt_rd` | `frt_4` line 37; `gcc_common` 1308 | EMF recommended | No. EMF value for `iopt_rd` unknown |
| Legend text | `<name> <description> (<unit>)`, e.g. `POC Total Active Power (MW)` | `gcc_common.curve_label` 623 | `<location>: <quantity>` | No |
| Location label | `plot_labels.poc_busbar` / `poc_breaker`, default `POC` | `gcc_common` 630 to 645 | `CP`, one config field | No (field exists but is per element, default POC) |
| Units | In the legend, in round brackets; no axis titles set | `gcc_common` 596 to 616 | `[unit]` on the axis | No. Axis title attribute unknown |
| Marker lines | `VisXvalue`, style 2 (dashed), `show = 1` | `gcc_common.add_x_ref_line` 579 to 588 | Dashed, value shown | Partly. That `show = 1` shows the value is inferred from the zoom script (`show = 0` is "Line Only"), not checked |
| Legend position | Not set | none | Below each plot | No. Attribute unknown |
| Colours | Defined once: P teal, Q blue (FRT) or red (frequency), Iq orange, I2q `C_GREEN` = -5285188 (shows purple in the PF screenshots) | `gcc_common` 147 to 158; `frt_1` 497 to 509 | Same quantity same colour; P green, Q orange, negative sequence pink | Partly. Q colour differs between FRT and frequency; `C_GREEN` is misnamed |
| Per unit bases stated | Not in the workbook or captions | `frt_5`, `frt_4` captions | CP and GU bases stated | No |

### 2.2 FRT simulation (spec 2.1)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| Fault time | 10 s | config line 145 | 10 s | Yes |
| Stop time | 15 s | config line 144 | 30 s | No |
| Durations | 420, 900, 1550, 2200, 3000 ms | YAML 338 to 342 | same | Yes |
| Durations in the check | 250, 900, 1550, 2190, 3000 ms | `frt_5` line 100 | same as YAML | No (F1) |
| P setpoint | 93 % Pmax for Qmax and Qmin, 100 % for Q0 | config 150 to 151; `frt_1.frt_reduced_p` 222 | 100 % Pmax for all | No, DNV choice (question 8) |
| Case count | 45 | `frt_1.generate_study_cases` 235 | 47 | No (F4) |
| Residual voltage on target | Estimate plus manual table | `frt_1` 357; `frt_2` | On target for the full fault, per case | No (1.5) |
| Case names | `FRT 3PH 0.05 Q0`; report name `3P-5U-Q0` in frt_5 | `frt_1`; `frt_5` | `3P-5U-Q0` | Yes in the tables |

### 2.3 FRT Plot 1 and 2 (spec 2.2)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| Layout | 2 × 2 per page: phase U, sequence U, P/Q, currents | `frt_1` 493 to 509 | same | Yes |
| Phase and sequence voltage range | 0 to 1.4 | `frt_1` 182 | 0 to 1.2 | No |
| Current range | -1 to 1.4 | `frt_1` 183 | -1 to 1.2 | No (check Iq stays inside on the report base, F8) |
| P/Q range | POC: from setpoints, margin 10 MW, step 5 MW; GU: auto | `frt_1` 184 to 185, 422, 521 | Clear scale per location | Partly (GU on auto) |
| Y ticks | Not set | none | voltage 0.2 / 0.1; current 0.2 / 0.2 | No. Attribute unknown |
| X range | `t_fault - 1` to `t_stop` (9 to 15 s now; 9 to 30 s with a 30 s stop) | `frt_1` 475 to 476 | 9 to 15 s | Yes now, No after the stop time change: plot end must be its own setting |
| X ticks | Not set | none | 1 s / 1 s | No. Attribute unknown |
| X-constant lines | At `t_fault` and `t_clear` | `frt_1` 477 | At 9 s and at clearance | No (10 s instead of 9 s) |
| Y-constant 90 % P line | None | none | On P/Q, label `90% P = 27 MW` | No. Y-constant object (`VisYvalue`?) unknown |
| Pages | `POC`, `GU Terminal` or `GU Terminal 1/2` | `frt_1.gu_page_names` 451 | Plot 1 CP, Plot 2 GU | Yes (names internal) |

### 2.4 FRT Plot 3 (spec 2.3)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| Exists | Zoomed copies of all four graphs of every page, every case | `frt_plots_zoom` | One single plot, for the case with the largest Ti and Ts | No |
| Curves | Same as the page | `frt_plots_zoom` | Iq1, Iq2 (plus Ip1 as Figure 9) | No |
| X range | Zoom window setting in the script | `frt_plots_zoom` settings | 9.99 to 10.1 s, extended to show Ts | Partly |
| Ticks | Not set | none | 0.01 / 0.01 s | No |
| 90 % / 110 % lines | None (frt_5 draws them in its own matplotlib PNG only) | `frt_5` 1205 to 1226 | Per sequence, label `90% Iq = ...` | No |
| Lines at Ti and Ts | None in PF; in the frt_5 PNG | `frt_5` | X-constant at rise and settling time | No |
| Values on markers | Hidden (`show = 0`) | `frt_plots_zoom` 83 to 98 | Shown (examples) | No, by user choice (decision 7) |

### 2.5 FRT criteria and tables (spec 2.4, 2.5)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| Ti,90 limit | 30 ms, 50 ms incl. sequence | `frt_5` 92 to 93 | 30 to 50 ms incl. 20 ms | Yes |
| Ts limit | 60 ms, 80 ms incl. sequence | `frt_5` 94 to 95 | 60 to 80 ms incl. 20 ms | Yes |
| Ti,90 / Ts basis | Additional current, band 0.9 to 1.1 of dI | `frt_5` 402 to 413 | Open (spec 6.2) | Decision 1 |
| P recovery | 90 % within 10 s, held 1 s | `frt_5` 96 to 98 | 90 % within 10 s | Yes |
| P recovery in the YAML | `recovery_time_s: 2.0` | YAML 331 | 10 s | No: YAML and check disagree (the check wins today) |
| k setting | `k_set 5.0`, ±10 % | `frt_5` 89 to 90 | From the controller setting | Hard-coded (section 3) |
| k range check | YAML 2 to 6, not used by frt_5 | YAML 358 | Warn outside the allowed range | No (range itself see spec 7) |
| CP table columns | Case, Upre, Ufault, Iq,pre, Iq,fault, k | `frt_5` 884 to 885 | plus transformer tap and compensation position | No (F10) |
| GU table columns | plus Ti,90 [ms], Ts [ms] | `frt_5` 886 | same | Yes |
| Negative sequence tables | 2P and 1P | `frt_5.report_rows` | 2P and 1P | Yes |
| Additional 1 and 2 rows | None (no cases) | | In the 3P tables | No (F4) |
| Red for non-compliant | Summary tab only; report tables have no red | `frt_5` 1176; `write_report_tables` 943 | Red in the tables | No |
| Asterisk rule | Asterisk when the current **limit is reached** (`limited`) | `frt_5` 382 to 393, 920 | Asterisk when k is below the setting for a reason **other than** the current limit | **No: inverted** |
| GU in the tables | GU1 and GU2 tables (one per plant) | `frt_5.report_rows` | The GU furthest from the CP | Decision 6 |

### 2.6 Frequency (spec 3 to 5)

| Item | Current | File and line | Required | Match |
|---|---|---|---|---|
| P setpoint | 70 % Pmax | `freq_1` 104 | 70 % | Yes |
| LFSM-U-Storage | Not present | | -100 % Pmax, droop 1 % | No (report only) |
| Plot 1 layout | 2 × 2: f, U, P, Q | `freq_1` 354 to 361 | same | Yes |
| Plot 1 y ranges | Auto (x only set) | `freq_1` 363 to 364 | f per study; U 0.97 to 1.03; P, Q clear | No |
| Plot 2 | f left, P right axis (`curveTableAxis`, unverified in the code comment) | `freq_1` 119 to 125, 382 to 390 | same | Yes, if the right axis works |
| Frequency axis LFSM-O | 49.5 to 52.0 | `freq_1` 113 | 49.5 to 52.0 | Yes (Plot 2 only) |
| Frequency axis LFSM-U | 49.5 to 50.5 | `freq_1` 114 | 49.0 to 50.5 | No |
| Frequency axis FSM | 49.5 to 50.5 | `freq_1` 115 | 49.5 to 50.5 | Yes (Plot 2 only) |
| Ticks | Not set | none | per study | No |
| Time axis, steps | 0 to 330 s for every study | `freq_1` 340; YAML 203 | 270 / 150 / 330 s | No for LFSM-O and LFSM-U |
| Plot 2 x lines, steps | At the step times (0, 30, 60, ...) | YAML 229, 249, 276; `freq_1` 385 | Step times minus 10 s | No |
| Plot 3 | Plot 2 plus one extra line at 62 s or 242 s, auto scale, no window | `freq_1` 396 to 406; YAML 230, 250, 277 | 30 s window, lines at step + 2 s and + 20 s | No |
| Step sequences | LFSM-O, LFSM-U, FSM as the spec | YAML 219 to 276 | spec section 5 | Yes |
| Ramp sequences | None; ramp cases get no events | YAML 61 (rates only); `freq_1` | spec section 5 | No |
| Ts limit | LFSM-O 20 s, LFSM-U 30 s, FSM 30 s | `freq_4` 90 | 20 s for PPM, OPPM, ESM | No for LFSM-U and FSM |
| Error limit | 5 % | `freq_4` 88 | 5 % | Yes |
| Ti justification | 2 s | `freq_4` 89 | 2 s | Yes |
| Table columns, steps | From, To, P-Calculated, P-Simulated, Error, Ti, Ts | `freq_4` 1104 | same | Yes |
| Table columns, ramps | Without Ts | `freq_4` 1105 | same | Yes. Correction: the repo `freq_4` does evaluate ramps (`evaluate_ramp` line 733, commit 206a3ae) |
| Red in report tables | Summary only | `freq_4` 1043 | Red | No |
| FSM insensitivity | Own format | `freq_4` 1106 | Keep current format | Yes |

---

## 3. Hard-coded project values

The numbers below are project values. The values themselves do not matter: every one moves to the
project config as an ENTER placeholder (section 6), and no project value stays in a script.

| Value | File and line | Note |
|---|---|---|
| Pmax 189.6 MW | `frt_5` 72; `freq_4` 79, 85 (`P_avail_MW`) | Read from `plant.pmax_mw` in the config |
| POC 110 kV, current base 995 A | `frt_5` 74 to 76 | Derive from Pmax and U |
| GU 800 V, report base 247 A, scale 0.93458, Iq cap 1.07, current cap 1.08 | `frt_5` 79 to 83 | F2: derive from rated and report current |
| Setpoints 176.33 MW, ±62.57 Mvar | `frt_5` 103 to 104 | = 0.93 × 189.6 and 0.33 × 189.6; derive from Pmax and the config |
| k setting 5.0, tolerance 10 % | `frt_5` 89 to 90 | Controller setting: config |
| Fault durations 250 ... 2190 ms | `frt_5` 100 | F1: from the YAML |
| Inverter protection 1.25 pu / 100 ms, 0.80 / 2400, 0.30 / 800 | `frt_5` 108 to 110 | Inverter data: config |
| Plant text "NNWZ PV park, POC Westermeerdijk 110 kV" | `frt_5` 4; `freq_4` 4 | Docstrings |
| Plant names HVC / Novar | `frt_5` 11, 87; `frt_gu_current_247A` 70 | Comments and the retired script |
| Axis label "current [pu, 247 A base]" | `frt_5` 1234 | From the config |
| 231 A, 247 A, check case, page names | `frt_gu_current_247A` 63 to 83 | Retired |
| Run folder `FRT_2026-11-16_12-23-03` | `frt_plots_zoom` 51; `frt_gu_current_247A` 63 | Must default to None (latest) |
| Run folder `FRT_2026-11-11_13-56-23 (PPC Enabled)`, case, page, graph | `tools/inspect_calculated_result` 15 to 18 | Development tool only |
| Base case name `GCC_BaseCase` | `freq_1` 100; `frt_1` 803 (fallback) | Fallback; brief says stop instead |
| `FREQ_P_FACTOR_DEFAULT 0.70` | `freq_1` 104 | Grid code value: YAML |
| Frequency axis ranges | `freq_1` 112 to 117 | Plot settings (Phase 4) |
| FRT y ranges and P/Q margin | `frt_1` 182 to 185; `frt_6` (own copy) | Plot settings (Phase 4) |
| Q setpoint sign `QSETP_SIGN` | `frt_1` 177 | Model property: config |
| Element and folder names | `project_config_update.yaml` | Correct place; becomes the example config |

The NNWZ results root in the user's PowerFactory runs (an OneDrive path) is not in the repo files.

---

## 4. Duplicated logic

| Logic | Copies |
|---|---|
| FRT evaluation | `frt_5_compliance_check.py` and `Standalone FRT/frt_standalone_check.py` (whole file) |
| FRT raw export | `gcc_common.export_frt_raw` and `Standalone FRT/frt_standalone_export.py` |
| Curve table read/write (`vec`, `setvec`) | `frt_7` 82 to 92; `frt_gu_current_247A` 107 to 120 |
| Run folder search | `gcc_common.find_latest_run_folder` 477; `frt_2` 65; `frt_7` 93; `frt_plots_zoom` 213 |
| Config loading | `gcc_common`; `frt_plots_zoom` 179; `eon_common` 51 (EON is separate on purpose) |
| Element lookup | `gcc_common.find_element` 316; `eon_common.find_element` 323 |
| Case filter with wildcards | `gcc_common` (frt_3b); `frt_gu_current_247A.match_cases` 190; `frt_6` and `frt_plots_zoom` own versions |
| FRT y ranges | `frt_1` 182 to 185 and `frt_6` 38 to 47 (own voltage, current and power ranges) |
| Fault time detection | `frt_5` (from voltages, `PF_TF`/`PF_TC`), `frt_plots_zoom` and `frt_gu_current_247A` (from `EvtShc`) |

Also: 181 em dashes, en dashes and non-breaking hyphens in the scripts and YAML that go into the
toolbox (`frt_1` 57, `freq_1` 47, `gcc_common` 27, config 19, YAML 15, others 16). The copies will be
cleaned. pyflakes reports 10 unused variables or imports and empty f-strings in `frt_1`, `freq_1`,
`frt_5`, `freq_4` (no errors), and an invalid escape `\F` in the docstring of
`frt_standalone_check.py` line 4.

---

## 5. Questions for the user

1. **Ti,90 / Ts basis** (spec 6.2): frt_5 uses the additional current (I minus I_pre). Keep it, with
   the Plot 3 lines at I_pre + 0.9 dI and I_pre + 1.1 dI?
2. **Additional 1 and 2**: add them to frt_1 now? Additional 2 needs a voltage ramp event, which is
   new modelling.
3. **Ramps and LFSM-U-Storage**: add the ramp events and evaluation, and LFSM-U-Storage, now or later?
4. **Standalone FRT**: into the toolbox, or left out (it duplicates frt_5)?
5. **Location text**: `CP` on FRT and frequency plots?
6. **Two plants**: GU tables for both plants (as now), or only the GU furthest from the CP?
7. **Marker values**: shown (guideline examples) or "Line Only" (your choice last week)?
8. **FRT P setpoint**: the spec says 100 % Pmax for all cases; the config runs Qmax and Qmin at a
   reduced factor (`frt_reduced_p`). Keep the reduced factor as a project field (ENTER placeholder), or
   follow the spec and drop it?
9. **Asterisk rule**: frt_5 puts the asterisk on k when the current limit is reached; the spec puts
    it on k below the setting for any **other** reason. Follow the spec?
10. **Frequency Ts limit**: 30 s for LFSM-U and FSM in freq_4; the spec says 20 s for a PPM. Change to
    20 s?
11. **Frequency stop time**: one stop time (330 s) for all, or per study (270 / 150 / 330 s) as the spec?
12. **Phase 1 equality test**: please send one NNWZ FRT export (`FRT Raw Data\<run>`) and one
    frequency export (`Freq Raw Data\<run>`). Neither is in the repo, so "identical results" cannot be
    shown without them.
13. **DNV Word template** for the manual (Phase 6).
14. **Inspection script**: before Phase 4 I will write one read-only script to report the PowerFactory
    attributes for axis ticks, axis titles, legend position, y-constant lines and the ComWr EMF value.
    You run it once on one case. Agreed?
15. **Study settings** (section 6, group B): move the TenneT test settings (fault time, stop times,
    frequency P setpoint) out of the project config into the grid code YAML?
16. **Tool settings** (section 6, group C): keep their safe defaults in the blank config?

---

## 6. Deployment-ready config (your instruction of 2026-12-28)

The toolbox must be ready to use: no project value in any script or config. The blank config tells the
user what to enter, and the scripts refuse to run until it is filled in.

**Placeholder format.** The value itself says what to enter, so the user cannot miss it:

```yaml
plant:
  pmax_mw:        "ENTER plant size: rated active power at the CP [MW]"
  poc_voltage_kv: "ENTER nominal voltage at the CP [kV]"
elements:
  poc_busbar:     "ENTER loc_name of the CP busbar (ElmTerm)"
  gu_busbar2:     null    # second plant: loc_name of its GU busbar, or leave null for one plant
```

**Check at start.** Every script reads the config and, before it touches the model, lists **every**
field still starting with `ENTER`, plus every number field that is not a number, and stops:

```
Project config not filled in (project_config.yaml):
  plant.pmax_mw      : ENTER plant size: rated active power at the CP [MW]
  elements.poc_busbar: ENTER loc_name of the CP busbar (ElmTerm)
Fill in these fields and run again.
```

No fallback value is ever used. Optional fields are `null` with a comment, never ENTER.

**What goes where:**

| Group | Fields | Where | Value shipped |
|---|---|---|---|
| A. Project data | project name, number, client, author, date; technology, module type; Pmax, CP voltage, Q factor; all element `loc_name`s, base case name; legend names; results folder (`paths.root`); k setting; GU nominal voltage, rated current, report current base, Iq and total current limits; inverter protection settings (now in `frt_5` 108 to 110); reduced P factor (question 8) | `project_config.yaml` | ENTER placeholder |
| B. TenneT study settings | fault time 10 s, FRT stop time, frequency stop times, frequency P = 70 % Pmax, Ti,90 / Ts limits, P recovery | grid code YAML (question 15) | Filled, from the spec. Never edited per project |
| C. Tool settings | `setup_only: true`, `run_sim_only: false`, `sim_timeout_s`, integration step, `frt_run` / `freq_run: null` | `project_config.yaml` | Safe default (question 16) |
| D. Derived | POC current base (from Pmax and CP voltage), P and Q setpoints, GU current scale (rated / report current) | calculated in the scripts | none |

**Script settings at the top** (`RUN_FOLDER`, `CASE_FILTER`, `CHECK_CASE`, ...) ship as `None` = latest
run, all cases. `DRY_RUN = True` stays the default in every script that changes the model.

The `CONFIG` dicts in `frt_5` and `freq_4` keep only evaluation settings (tolerances, windows); every
project value in them is read from the project config instead.

