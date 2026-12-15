# Blackstart / Network Restoration – EMT switching studies (Magnum)

Reusable PowerFactory automation for black-start energisation studies
(transformer and OHL energisation, closing-instant sweeps, TOV compliance screening).
Completely separate from `src/gcc_automation_tool`. It runs **inside the PF GUI**
(`powerfactory.GetApplication()`).

Status: **line energisation script written and tested against a simulated PowerFactory; not yet run in real PowerFactory**. Transformer energisation is next.

## Architecture

Two kinds of script, each a pair of files:

| Study | Code (not edited) | Config (the only file to edit) |
|---|---|---|
| Overhead line energisation | `line_energisation.py` | `line_energisation.yaml` |
| Transformer energisation | `trf_energisation.py` (next) | `trf_energisation.yaml` (next) |

Each script runs inside one study case, as a ComPython object pointing at the `.py` file.
Naming of every generated object and file: [`docs/naming_convention.md`](docs/naming_convention.md).

## Decisions (2026-12-11)

| Topic | Decision |
|---|---|
| Study cases | Copied from one defined base case with all study elements de-energised |
| Steps | One step = one switching operation. Each step's case = base case + breakers closed by all earlier steps (closed in the initial state) + this step's swept breaker |
| Transformer step | Close the HV breaker only; MV and LV breakers open |
| Line energisation | Breaker B (far end, busbar with nothing connected) closed from the start; breaker A (source side) is swept and energises the line and busbar B together |
| Sweep | 21 closing instants, 0–20 ms in 1 ms steps, all three poles together, no options |
| Recording | Phase voltages (phase-to-ground and line-to-line) and phase currents at the HV and MV busbars for transformer steps, and at both line ends and both busbars (LINE_A, LINE_B, BUS_A, BUS_B) for lines; lines record voltages only |
| Limit | 1.56 p.u. on every voltage channel (HV and MV, phase-to-ground and line-to-line) |
| Simulation | 50 µs, −0.1 s to 5 s by default; per-step override in config |
| Residual flux | +0.70 / −0.35 / −0.35 p.u. (A/B/C) on the target transformer only; all others off |
| Violations | Recorded and reported; nothing is ever stopped because of a violation |
| Overwriting | Never. New ElmRes revision and new disk folder for every batch |
| Plots | Made at the end of each step in PF, plus a `plots` mode that rebuilds them from CSV |
| Scope | One source unit and one target element per step |

## Layout

```
blackstart/
├── README.md
├── line_energisation.py         # line script (not edited by users)
├── line_energisation.yaml       # line config
├── docs/
│   ├── handover_central_NL.md   # lessons from the previous study
│   └── naming_convention.md
├── legacy/                      # Central NL scripts, reference only (to be added)
└── tests/                       # pytest against a fake PowerFactory
```

## Line energisation script (`line_energisation.py` + `line_energisation.yaml`)

Closing-instant sweep of breaker A for one overhead line, all inside one study case.

```
source busbar (BUS_A) --[breaker A]-- LINE_A ===== line ===== LINE_B --[breaker B]-- BUS_B
                          swept 0-20 ms                              closed first    no load
```
Example (DIM-LLS380 W): breaker A = `LLSW_VS` (LLS, FL4 source side), breaker B = `DIMW_VS`
(DIM380 busbar, nothing connected).

### How to run it
1. In PowerFactory create the study case (e.g. "Line energisation case") and activate it.
2. Create a ComPython object in that study case pointing at `line_energisation.py`.
   The config is read from `line_energisation.yaml` in the same folder (or from a
   ComPython string input parameter `config_file`).
3. Fill in the YAML: line name and short code, breakers A and B (ElmCoup), output folder,
   and under `checks` anything else that must be in or out of service, closed or open.
4. Run with `mode: check`. It finds the objects, prints the four locations it will record,
   runs the network state check, lists what else is connected to busbar B, creates the 21
   events and runs a few EMT steps to prove every result variable exists. Nothing is
   written to the output folder.
5. Set `mode: run` and run again. Save the project (Ctrl+S) afterwards.

### What ends up in the study case
- Breaker B closed and breaker A open (the initial state; the script changes only these two).
- 21 switch events `MAG_OHL_<line>_T00` … `_T20`, which close breaker A at 0–20 ms with
  all three poles together. Only `T00` is left in service at the end.
- 21 result files per run `MAG_OHL_<line>_T00_r01` … `_T20_r01`. A second run adds `_r02`;
  nothing is ever overwritten.
- Recorded at LINE_A and LINE_B (both line terminals), BUS_A (source busbar) and BUS_B
  (far-end busbar): phase-to-ground and line-to-line voltage, phases A/B/C, in p.u. and kV
  (48 channels).

### Output folder structure
```
<output_root>/
└── MAG/                                         study
    └── OHL/                                     energisation type (TRF/ next)
        └── DIM-LLS-W/                             element
            └── r01_20261215-143005_dt050u/      revision, start time, timestep
                ├── MAG_OHL_DIM-LLS-W_r01_peaks.csv                one row per closing instant
                ├── MAG_OHL_DIM-LLS-W_r01_peaks-long.csv           every channel, with time of peak
                ├── MAG_OHL_DIM-LLS-W_r01_closing-sweep.png        summary bar chart vs 1.56 p.u.
                ├── MAG_OHL_DIM-LLS-W_r01_closing-sweep-by-location.png
                ├── MAG_OHL_DIM-LLS-W_r01_run.json                 settings, objects, status
                ├── MAG_OHL_DIM-LLS-W_r01_log.txt                  copy of the output window
                ├── plots/MAG_OHL_DIM-LLS-W_T07_r01.png            one waveform plot per event
                └── waveforms/MAG_OHL_DIM-LLS-W_T07_r01_window.csv  data behind each plot
```
After each event the CSV rows, waveform window, plot and `run.json` are written straight
away, and the output window shows the peaks, that case's time, the total time and an
estimate of the time remaining.

### Checks built in
- Network state, before anything is simulated: the line, both breakers and the four
  terminals in service; A open, B closed; plus every entry in the config `checks`
  (`in_service`, `out_of_service`, `closed`, `open`, written as `Name.Class`). The result
  is printed as an OK/FAIL table and stored in `run.json`. Any FAIL stops the script.
- Busbar B: everything else connected to it is listed, with a warning if something is
  closed or in service.
- Objects matched on exact name (plus parent if the name repeats); stops if ambiguous.
- Stops if any other event in the study case is in service.
- Every result column matched to the exact terminal object; stops if one is missing.
- The kV peak converted to p.u. must agree with the p.u. peak within 2 % (`kV_pu_check`).
- Warns if a result file ends before the configured stop time.
- If the CSV is open in Excel, rows are held and written later, or saved to a `_BACKUP` file.
- Violations are recorded and reported; they never stop the sweep. Simulation errors do.

### Modes
`check`, `run`, `extract` (re-read an existing revision without simulating,
`extract_revision: 1`) and `plots` (rebuild plots from a run folder, `plots_folder: r01_...`).

### Tests
```
pip install pyyaml matplotlib pytest
pytest blackstart/tests
```
The tests run the whole flow against a fake PowerFactory (`tests/fake_pf.py`).
