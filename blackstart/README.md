# Blackstart / Network Restoration – EMT switching studies (Magnum)

PowerFactory automation for black-start energisation studies: closing-instant sweeps for
overhead line and transformer energisation, screened against 1.56 p.u. (CIGRE TB 568).
Runs **inside the PowerFactory GUI**. Separate from `src/gcc_automation_tool`.

Status: line and transformer studies written and tested against a simulated PowerFactory
(`tests/`); **not yet run in real PowerFactory**.

## Files

| File | What it is |
|---|---|
| `blackstart.py` | All the code, for both studies. Do not edit. |
| `blackstart.yaml` | The only file you edit. Lines marked `<-- EDIT` are yours. |
| `docs/` | Central NL handover and the naming convention |
| `tests/` | Tests against a fake PowerFactory (`pytest blackstart/tests`) |

## How to run

1. In PowerFactory, create and activate the study case (one per study: e.g.
   "Line energisation case", "Transformer energisation case").
2. Create a ComPython object in it pointing at `blackstart.py`.
3. In `blackstart.yaml` set `run: line` or `run: transformer` and fill in every `<-- EDIT`
   line of that study's section. (Alternatively give the ComPython object a string input
   parameter `study` = `line` / `transformer`; it overrides `run:`.)
4. Run with `mode: check`. Everything is set up and checked, and a short EMT run proves
   the result variables exist. Nothing is simulated for real and nothing is written to disk.
   Read the output window.
5. Save the project (Ctrl+S), set `mode: run`, run again.

## Fixed in the code (agreed, not in the YAML)

| Setting | Value |
|---|---|
| Simulation | EMT, start −0.1 s, stop 5 s, fixed step 50 µs |
| ComInc checked and corrected | `iopt_sim` = ins, `iopt_net` = rst, `iopt_show` = 1 (verify initial conditions), `iopt_adapt` = 0 (no step adaptation), `dtemt` = 50 µs, `tstart` = −0.1 s, `iopt_sync` = 0, `ciopt_sample` = 0 (record every step) |
| ComSim / ComLdf | `tstop` = 5 s; `iopt_at` = 0 (no automatic tap adjustment) |
| Closing instants | 0–20 ms, 1 ms steps, three poles together |
| Limit | 1.56 p.u. on every voltage channel |
| Residual flux | +0.70 / −0.35 / −0.35 p.u. on the energised transformer; off on all others |

Every EMT setting is printed as a before/after table and stored in `run.json`.
`iopt_net`, `iopt_adapt` and `iopt_at` are names not yet confirmed in your model: if one
is missing the script warns and asks you to check it by hand.

## Line energisation (`run: line`)

```
busbar A (BUS_A) -[selector disc.]-[breaker A]-[line disc.]- line end A ===== line ===== LINE_B -[breaker B]- busbar B
                                    swept 0-20 ms                                    (junction node)  stays OPEN
```
- Breaker A energises the line; breaker B stays open for the whole run (it closes in a
  later step). Sets both breakers open before the sweep (the only model changes besides
  events/results).
- Records phase-to-ground and line-to-line voltages, p.u. and kV, at busbar A (BUS_A)
  and at the receiving-end junction node of the line (LINE_B): 24 channels.
- Finds both terminals by itself by walking the substation switches (ElmCoup) from each
  breaker: BUS_A is the nearest terminal with usage "Busbar" reached through closed
  switches; LINE_B is the line end on breaker B's side. If both busbars are coupled the
  first is used, with a warning. Override with `advanced.terminals` if needed, as a name
  or as `{name, parent}` (terminal names such as `Terminal(27)` repeat across substations);
  the log says whether the override matches what was found automatically.
- Stops if a switch between breaker A and the line is open (closing A would not
  energise the line), or if breaker B is not on the receiving end of the line.

## Transformer energisation (`run: transformer`)

```
source busbar --[breaker]-- HV terminal ==[transformer]== MV terminal (nothing connected)
                swept 0-20 ms
```
Before the sweep:
1. **Residual flux**: sets `iResFlux` = 1 and `PsiresA/PsiresB/cPsiresC` = +0.70/−0.35/−0.35
   on this transformer, switches `iResFlux` off on every other ElmTr2/ElmTr3, reads back.
2. **Stray capacitance** (element, Load Flow > Advanced): prints `Cg_h … Cc0_lh` and the
   "Consider Capacitances" state (`iopt_hf`); warns if it is off or all values are zero.
3. **Tap**: reads the tap range from the type (whatever it is: 1–21, 1–18, …). For each
   tapped winding it closes the breaker briefly, runs a load flow at both ends of the range,
   reads the MV voltage, picks the end with the lowest MV voltage, reopens the breaker and
   sets the tap. The same choice is worked out from the type data (tap side and % per step);
   if the two disagree the script stops. If the load flow fails, the type data is used with
   a warning.
4. Checks that the breaker leads to the transformer HV terminal, directly or through bay
   disconnectors (e.g. `TR421_ST`), and stops if one of those is open. Lists what else is
   connected to the HV, MV and LV terminals.

Records phase-to-ground and line-to-line voltages (p.u. and kV) at the HV and MV terminals
and the HV and MV winding currents (kA, `m:i:bushv` / `m:i:busmv`).

## Both studies

- **Network state check** before anything is simulated: the element, breakers and
  recording terminals in service, breaker states as required, plus everything in the
  YAML `checks` (`in_service`, `out_of_service`, `closed`, `open`, as `Name.Class`).
  Printed as an OK/FAIL table; any FAIL stops the script.
- The active study case must have the name given in `study_case`.
- 21 events `MAG_<OHL|TRF>_<code>_T00…T20` (created once, verified on later runs);
  21 result files per run `…_T00_r01…`; a second run adds `_r02`. Nothing is overwritten.
- After each event: CSV rows, waveform window, event plot and `run.json` written straight
  away; output window shows the peaks, that case's time, total time and time remaining.
- Violations are recorded and reported; they never stop the sweep. Simulation errors do.
- The kV peak converted to p.u. must agree with the p.u. peak within 2 % (`kV_pu_check`).
- Modes: `check`, `run`, `extract` (re-read revision `extract_revision`), `plots`
  (rebuild plots from `plots_folder`).

## Output folder structure

```
<output_root>/
└── MAG/
    ├── OHL/DIM-LLS-W/r01_20261215-143005_dt050u/
    └── TRF/LLS-TR413/r01_20261215-160210_dt050u/
        ├── MAG_TRF_LLS-TR413_r01_peaks.csv                one row per closing instant
        ├── MAG_TRF_LLS-TR413_r01_peaks-long.csv           every channel, with time of peak
        ├── MAG_TRF_LLS-TR413_r01_closing-sweep.png        summary bar chart vs 1.56 p.u.
        ├── MAG_TRF_LLS-TR413_r01_closing-sweep-by-location.png
        ├── MAG_TRF_LLS-TR413_r01_run.json                 settings, checks, flux, tap, status
        ├── MAG_TRF_LLS-TR413_r01_log.txt                  copy of the output window
        ├── plots/MAG_TRF_LLS-TR413_T07_r01.png            one waveform plot per event
        └── waveforms/MAG_TRF_LLS-TR413_T07_r01_window.csv  data behind each plot
```

## Decisions (2026-12-11)

| Topic | Decision |
|---|---|
| Study cases | Copied from one defined base case with all study elements de-energised |
| Steps | One step = one switching operation. One study case per study; all 21 events and result files live in it |
| Transformer step | Close the HV breaker only; MV and LV breakers open |
| Line energisation | Breaker A (sending end, source side) is swept and energises the line; breaker B (receiving end) stays open (closed in a later step) |
| Sweep | 21 closing instants, 0–20 ms in 1 ms steps, all three poles together, no options |
| Recording | Phase voltages (phase-to-ground and line-to-line) and phase currents at the HV and MV busbars for transformer steps, and at busbar A and the receiving-end junction node of the line (BUS_A, LINE_B) for lines; lines record voltages only |
| Limit | 1.56 p.u. on every voltage channel (HV and MV, phase-to-ground and line-to-line) |
| Simulation | 50 µs, −0.1 s to 5 s by default; per-step override in config |
| Residual flux | +0.70 / −0.35 / −0.35 p.u. (A/B/C) on the target transformer only; all others off |
| Violations | Recorded and reported; nothing is ever stopped because of a violation |
| Overwriting | Never. New ElmRes revision and new disk folder for every batch |
| Plots | Made at the end of each step in PF, plus a `plots` mode that rebuilds them from CSV |
| Scope | One source unit and one target element per step |

