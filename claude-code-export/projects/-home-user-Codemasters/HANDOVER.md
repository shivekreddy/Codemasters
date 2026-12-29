# HANDOVER: Codemasters (GCC scripts for DIgSILENT PowerFactory)

Repository: `github.com/shivekreddy/Codemasters`, checked out at `/home/user/Codemasters` in a Claude Code
cloud session. One Claude Code session (`e8850c13-fe53-57d1-9e3d-5bbc037c80c5`, 2026-11-30 to
2026-12-29) covers all the work below. Written 2026-12-29 from the session transcript (all user messages,
all 11 context summaries) and the repository.

## 1. Purpose

Python scripts that run **inside DIgSILENT PowerFactory 2025 SP6** (ComPython, `import powerfactory`) to
do grid code compliance (GCC) studies for Type D power park modules (PPM) and electricity storage modules
(ESM) in the Netherlands (NBNL PGMCVD / ESMCVD 2.0, Dutch RfG, Systeemcode elektriciteit). Report method
and tables follow DNV report 25-1670 Rev. 2. Three studies:

- **FRT / FFCI** (fault ride through, fast fault current injection; NBNL 4.2.14, 4.2.16, 4.2.18): RMS
  simulations.
- **Frequency** (LFSM-O, LFSM-U, FSM, FSM insensitivity; NBNL 4.2.1 to 4.2.3): RMS simulations.
- **EON reactive power capability** (NBNL 4.2.8, Netcode / Systeemcode art. 3.19 / 3.17): load flows.

Projects that used it during the session: NNWZ Novar / HVC PV (DNV project 10512392), Beluga BESS
(220 kV Meeden, ESM type D), Calypso (reference report), Ridderkerk PV (validation of EON).

The `blackstart/` folder (line and transformer energisation studies) is a separate tool in the same repo.

## 2. Architecture

```
Working Scripts/          development suite (FRT + frequency), the reference implementation
  gcc_common.py           shared library: folders, latest-run lookup, manifests, CSV export, captions
  project_config_update.yaml   per-project config (development copy, holds NNWZ values)
  netherlands_NC-RfG-TypeD.yaml grid code requirements and test sequences
  FRT/  frt_1..frt_7, frt_3b, frt_plots_zoom, frt_gu_current_247A
  Frequency/  freq_1..freq_4, freq_2b
  tools/  rename_poc_to_cp, inspect_calculated_result, inspect_plot_settings (read only)
  tests/  pytest, no PowerFactory needed
GCC_Toolbox/              deployment package built in December (see section 5)
  USER_MANUAL.md, README.md
  Dynamic Studies/        copies of frt_1..5, freq_1..4, gcc_common, blank project_config.yaml
  Reactive Power (EON)/   copies of eon_1..6, eon_common, blank eon_config.yaml
EON/                      development EON suite: eon_1..eon_6, eon_common, eon_config.yaml, tests/
Standalone FRT/           3 single-file scripts for hand-built FRT studies (not maintained)
blackstart/               separate tool: blackstart.py + blackstart.yaml + tests (fake PF)
main.py, src/gcc_automation_tool/, config/   early framework (config loader, requirement classes);
                          not used by any study script
```

Data flow per study: script 1 builds the study cases in a timestamped folder under Study Cases
(`FRT_<ts>`, `FREQ_<ts>`, `EON_<ts>`) and writes a run manifest; script 2/3 export CSV and plot PNGs
(with `captions.txt`) under `paths.root`; the check script reads the CSVs and writes an xlsx workbook
with a Summary tab and the report tables. Checks also run from the command line without PowerFactory.

## 3. Setup and run commands

PowerFactory side (user's Windows PC): install packages in PowerFactory's Python:

```
"<PF Python>\python.exe" -m pip install pyyaml numpy pandas openpyxl matplotlib
```

Create a ComPython object per script pointing at the `.py` file; execute it. Settings at the top of each
script (`DRY_RUN`, `APPLY`, `RESTORE`, `CASE_FILTER`, `FORMAT`, ...) and in the YAML config
(`setup_only`, `run_sim_only`, `paths.root`, `frt_run`, `freq_run`).

Run order: FRT `frt_1 -> (frt_2) -> frt_3 -> frt_4 -> frt_5`; frequency `freq_1 -> freq_2 -> freq_3 ->
freq_4`; EON `eon_1 -> eon_2 -> eon_3 -> eon_4 -> eon_5 -> eon_6`. Full step by step guide:
`GCC_Toolbox/USER_MANUAL.md`.

Tests and lint (Linux or Windows, no PowerFactory):

```
python -m pytest "Working Scripts/tests" -v      # 82 passed, 12 skipped (acceptance tests need sample CSVs)
python -m pytest EON/tests -v                    # 77 passed
python -m pytest blackstart/tests -v
python -m pyflakes <changed script>
```

The toolbox has no tests folder. It was tested by copying it plus `Working Scripts/tests` to a scratch
folder with a filled-in test config and a `conftest.py` that loads the config into the checks' `CONFIG`
(see section 7, "Testing the toolbox").

Command-line checks: `python frt_5_compliance_check.py [<folder>] [--out x.xlsx] [--config ...]`, same for
`freq_4_compliance_check.py`, `eon_2/4/5`.

## 4. Dependencies

Python 3.13 (pyproject; PowerFactory's own Python on the user's PC), PyYAML, numpy, pandas, openpyxl,
matplotlib, pytest and pyflakes for development. `uv.lock` exists for the framework. No network services.

## 5. Decisions and reasons (chronological, main ones)

EON (Nov 30 to Dec 16):
- Pmax found by bisection plus a scan above the result, rounded down to 0.1 MW: bisection alone landed
  1 to 2 MW low (407 vs 409 MW manual) because pass/fail is not monotonic.
- Q sign of the station controller auto-detected (Ridderkerk had qsetp positive = absorb).
- Inverter current read separately from S loading: `c:loading` is apparent power; I = S/U can exceed
  1.0 pu at low voltage (case 13A). Projects HVC and Beluga needed a rerun after this fix.
- Element loading output as CSV (user pastes it into the report), not a coloured xlsx.
- Report figures kept simple: "margin bars" figure dropped ("looks very AI"), replaced by a Limiting
  quantity column; red inverter-capability lines only on the P-Q plot, with a show/hide option.
- ESM type D (Beluga Rev 1): charging mode added for every case; Pmax search on discharging cases only,
  charging rerun at that Pmax; case 13 run once at Q = 0 (13B removed); reference case named 00; Points
  1 to 4 on; footnote 1 floor 0.93 for cases 01, 02, 06, 08, 09, 10 (`footnote_095 = "1"`); case 11 at
  100 % P with max Q, reduce P (footnote 2, no floor, warn below 0.50) only if Q < 0.20 Pmax; footnote 3
  removed (applies below 110 kV only).
- A generic "any ESM" rewrite of the EON config was abandoned (too complicated); the user chose to go back
  to the original scripts and add lines.

FRT / frequency (Dec 11 to 21):
- Plot exports write `captions.txt` like EON.
- `frt_plots_zoom`: duplicate pages to `POC-zoomed`, `GU1-zoomed`, ..., zoom the copy, export; originals
  untouched. Cursor value labels hidden with `VisXvalue.show = 0` ("Line Only").
- `frt_gu_current_247A`: GU currents rescaled from 231 A to 247 A base with `in1*231/247` calculated
  results, originals hidden, JSON backup and RESTORE; labels kept "(p.u.)". Later the user said the
  247 A case was unique and the script is **not** in the toolbox.
- `rename_poc_to_cp`: "POC" -> "CP" in plot text as per the CVD.

Toolbox (Dec 28 to 29), from `CLAUDE_CODE_BRIEF.md`, `TENNET_PLOT_SPEC.md`, `AUDIT.md` and the user's 16
answers (in the transcript and `HANDOFF_PROMPT.md`):
- Development scripts are not changed; work happens on copies in `GCC_Toolbox/`.
- No project values anywhere: every project field is an `ENTER ...` placeholder; every script checks the
  config at start (`gcc_common.require_project_config`, `eon_common.check_config`), lists all problems and
  stops without touching the model. No fallback to stored values.
- TenneT study settings (fault start 10 s, FRT stop 15 s, frequency P factor 0.70, ramp rate, limits) moved
  into the grid code YAML (`study_settings`); optional `frt_stop_time_s` only if longer.
- P recovery time 10 s in the YAML (the old 2.0 s had no source); k range 0 to 6 as a warning.
- CP current base calculated from Pmax and CP voltage; GU report base = element base unless
  `element_rated_current_a` and `report_current_base_a` are both set; a "basis" sheet in the FRT workbook.
- Location text "CP" (plot labels); page and file names still "POC".
- Standalone FRT, frt_3b/6/7, zoom, 247A and tools are not in the toolbox (zoom, frt_3b and frt_6 to be
  merged later).

## 6. Failed approaches

- First zoom approach (rescale the original pages and restore) did not work in PF; replaced by page copies.
- `AddCopy` on a page shown in an open graphic fails ("Object is shown in an open graphic, therefore
  objects must not be added"); fixed by closing the board first.
- Generic ESM rewrite of the EON config with pattern-based OLTC control (`elements.oltc.pattern`) failed on
  the Beluga model and was too complex; reverted.
- Including charging cases in the Pmax search (user overruled).
- Splitting case 13 into 13A/13B (13B at Q 0.33 wrongly set Pmax).

## 7. Bugs found and fixed (selection)

EON: kVA vs MW rating units (`GetAttributeUnit`), reversed Q sign, endless lower-bound loop, PFC inactive
(P stuck), single string iterated per character (`inverters: "TS1-A PV1"`), current = S loading assumption,
None in f-string flags, charging case names "P100", `case_short` turning C00-CH into "-CH", reference case
taken as limiting case, POC->CP sed also renamed the model name "POC Breaker" (restored).

FRT: CASES filter string iterated per character (0 cases matched), wrong CHECK_CASE name silently skipping
the 1.00 pu check, DRY_RUN creating backup entries, fault durations 250/2190 ms in frt_5 vs 420/2200 ms in
the grid code (toolbox now reads the YAML).

Testing the toolbox: the shipped config is blank, so tests need a filled copy. Method used: copy
`GCC_Toolbox/Dynamic Studies` and `Working Scripts/tests` to a scratch folder, write a filled
`project_config.yaml`, add a `conftest.py` that calls `fc.project_settings(...)` / `fq.project_settings(...)`
into `CONFIG`, and make `tests/test_paths.py::_config` write the full filled config. Result 82 passed,
12 skipped. Old vs new check on synthetic cases: freq_4 identical cell for cell; frt_5 same verdicts, only
intended differences.

## 8. Current git state (2026-12-29)

- Branch `claude/peaceful-ptolemy-6ukrdb`, up to date with origin, **working tree clean, no stashes, no
  uncommitted work**. Head `6e99f13 GCC_Toolbox: user manual and README`.
- 164 commits ahead of `main`, 0 behind. Not merged; no pull request was created in this session.
- Other branches: `claude/clever-newton-e99rjp` (5 commits not in peaceful), remote
  `claude/claude-code-usage-xghk0z`, `claude/focused-newton-jwzrmn`.
- Toolbox commits this session: c1b537d, 222e40f, ad9c805, 5ed7e82, 6e99f13 (plus earlier 73578fe
  inspection script, 6122ded docs).
- Not in the repo (by design, `.gitignore` excludes xlsx/csv): the NNWZ reference exports needed for the
  equality test.

## 9. Next steps (from the agreed plan in HANDOFF_PROMPT.md and AUDIT.md)

1. User runs `Working Scripts/tools/inspect_plot_settings.py` (fill `CASES` names) and pastes the text file.
2. User runs one FRT case from the toolbox with a filled config (frt_1 setup_only, then run, frt_3, frt_5)
   and pastes the output. Nothing in the toolbox has run in PowerFactory yet.
3. User places the reference exports (`FRT_2026-11-16_12-23-03`, `FRT_2026-11-11_13-56-23 (PPC Enabled)`,
   `FREQ_2026-11-12_16-50-24`) in the development area (never in `GCC_Toolbox/`); then run the Phase 1
   equality test.
4. Phase 2: frt_2 per-case impedance loop (DRY_RUN, settled faulted-phase voltage); merge frt_3b, frt_6,
   zoom; Additional 1/2 prepared as manual cases ("MANUAL STEP NEEDED", profile text files).
5. Phase 3: frequency ramp manual cases and profiles, per-study stop times (steps 270/150/330 s, ramps
   990/350/470 s), Ts limit by module kind (20 s PPM/OPPM/ESM, 30 s SPGM), ESM note that LFSM-U storage is
   missing, freq_2b merge, droop per mode. Note: `freq_4` still has `cfg["ts_limit_s"].get(m, 30.0)`.
6. Phase 4: plots per the TenneT spec (CP legends, ticks, 9 s line, 90 % P line, asterisk and red rules,
   k range warning, list of changed verdicts old vs new). Stop for the user's plot check.
7. Phases 5 (tests) and 6 (manual: per-type manual steps with screenshots).
8. Open technical points: CP current base for the old breaker pu scale (~1000 A vs 995 A calculated);
   OLTC clause interpretation (TenneT email); Beluga model assumptions (aux load, feeder lengths).

## 10. Working rules the user set (carry over to the next agent)

No em or en dashes or spaced hyphens as dashes anywhere; settings at the top of scripts; `DRY_RUN = True`
for model changes; reversible plot changes; prefer adding lines over rewrites; never invent PowerFactory
output, test with a fake `powerfactory` module and say what was and was not verified; small commits per
topic; run pytest and pyflakes; "make no mistakes, QA everything"; answer questions without code when only
a question is asked.
