# Blackstart / Network Restoration – EMT switching studies

Reusable PowerFactory automation for black-start energisation studies
(transformer and OHL energisation, closing-instant sweeps, TOV compliance screening).

Status: **design discussion**. No code yet.

- Background and lessons from the previous study (TenneT Central NL):
  [`docs/handover_central_NL.md`](docs/handover_central_NL.md)
- This folder is independent of `src/gcc_automation_tool` for now: that tool drives PF
  externally (`GetApplicationExt`), this one runs **inside the PF GUI** (`GetApplication`).

## Proposed layout (draft, under discussion)

```
blackstart/
├── README.md
├── docs/
│   └── handover_central_NL.md
├── studies/                     # one YAML per study (single source of truth)
│   └── example_study.yaml
├── entry/
│   └── run_blackstart.py        # thin ComPython entry script pasted/linked into PF
├── src/blackstart/
│   ├── config.py                # YAML load + validation (pure Python)
│   ├── naming.py                # closing-instant parsing, event<->result pairing (pure)
│   ├── peaks.py                 # peak / time-of-peak / envelope maths (pure)
│   ├── compliance.py            # 1.56 p.u. gate, p.u. base handling (pure)
│   ├── results.py               # incremental CSV writer, buffering, metadata, summary (pure)
│   ├── pf/                      # everything that touches the PowerFactory API
│   │   ├── model.py             # folder-aware case lookup, exact-object lookup
│   │   ├── flux.py              # clear / set / verify / report residual flux
│   │   ├── events.py            # EvtSwitch in/out of service, restore default
│   │   ├── sim.py               # ComInc / ComSim config + execution, fail-stop
│   │   ├── extract.py           # native ElmRes extraction (FindColumn on exact object)
│   │   └── preflight.py         # variable / pairing / writability checks
│   ├── runner.py                # run_case, run_sequence, resume, extract-only
│   └── plots.py                 # matplotlib, run OUTSIDE PF from exported data
└── tests/                       # pytest with a fake `app` / ElmRes, no PF needed
```
