# Blackstart / Network Restoration – EMT switching studies (Magnum)

Reusable PowerFactory automation for black-start energisation studies
(transformer and OHL energisation, closing-instant sweeps, TOV compliance screening).
Completely separate from `src/gcc_automation_tool`. It runs **inside the PF GUI**
(`powerfactory.GetApplication()`).

Status: **design agreed, engine not written yet**.

## Architecture

- **One engine file** (`blackstart_engine.py`). All logic lives here: study case,
  scenario, event and result creation, flux handling, simulation, extraction, results
  files, compliance and plots. Engineers do not edit it.
- **One small study config** (`magnum.yaml`): element names (breakers, lines,
  transformers, busbars), base case, sequence, timestep, limits, output root.
- **One ComPython entry** in PF that points at the engine and config and selects a mode:
  `preflight`, `build`, `run`, `extract`, `plots`.
- Naming of every generated object and file: [`docs/naming_convention.md`](docs/naming_convention.md).

## Decisions (2026-12-11)

| Topic | Decision |
|---|---|
| Study cases | Copied from one defined base case with all study elements de-energised |
| Steps | One step = one switching operation. Each step's case = base case + breakers closed by all earlier steps (closed in the initial state) + this step's swept breaker |
| Transformer step | Close the HV breaker only; MV and LV breakers open |
| Line steps | Two steps: `OHL-S` closes the sending end (receiving end open), then `OHL-R` closes the receiving end with the line already energised |
| Sweep | 21 closing instants, 0–20 ms in 1 ms steps, all three poles together, no options |
| Recording | Phase voltages (phase-to-ground and line-to-line) and phase currents at the HV and MV busbars for transformer steps, and at the sending- and receiving-end busbars for line steps |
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
├── blackstart_engine.py         # the engine (not edited by users)
├── magnum.yaml                  # study config (the only file users edit)
├── docs/
│   ├── handover_central_NL.md   # lessons from the previous study
│   └── naming_convention.md
├── legacy/                      # Central NL scripts, reference only
└── tests/                       # pytest against the engine with a fake PF app
```
