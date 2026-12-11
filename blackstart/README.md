# Blackstart / Network Restoration – EMT switching studies (Magnum)

Reusable PowerFactory automation for black-start energisation studies
(transformer and OHL energisation, closing-instant sweeps, TOV compliance screening).
Completely separate from `src/gcc_automation_tool`. It runs **inside the PF GUI**
(`powerfactory.GetApplication()`).

Status: **design discussion**. No code yet.

## Agreed architecture

- **One engine file** (`blackstart_engine.py`). All logic lives here: study case,
  scenario, event and result creation, flux handling, simulation, extraction, results
  files, compliance and plots. Engineers do not edit it.
- **One small study config** (`magnum.yaml`): element names (breakers, lines,
  transformers, busbars), sequence, timestep, limits, output root.
- **One ComPython entry** in PF that points at the engine + config and selects a mode.
- Residual flux default: **+0.70 / −0.35 / −0.35 p.u.** (A/B/C) on the target transformer only.

## Proposed layout

```
blackstart/
├── README.md
├── blackstart_engine.py         # the engine (not edited by users)
├── magnum.yaml                  # study config (the only file users edit)
├── docs/
│   ├── handover_central_NL.md   # lessons from the previous study
│   └── naming_convention.md     # generated names for PF objects and files
├── legacy/                      # Central NL scripts, reference only
└── tests/                       # pytest against the engine with a fake PF app
```
