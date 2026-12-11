# Black-Start EMT Study Scripts: Development Record and Handover for Refactoring

**Project:** TenneT Central Netherlands Network Restoration (Black Start), EMT transient overvoltage assessment
**DNV document:** 00444077-PSP 25-2039
**Purpose of this file:** Describe how the PowerFactory automation scripts for this study were built, what they do, where they broke, and what should change so the next black-start study (e.g. TenneT Northern Netherlands / Magnum) starts from a reusable codebase instead of cloned per-case scripts.
**Audience:** Claude Code (refactoring and improvement), plus any DNV engineer picking up the scripts.

---

## 1. Study context the code must serve

- Source units: two black-start generators at ENGIE Maxima, Lelystad: **FL4** (21 kV, direct 21/380 kV path) and **FL5** (21 kV, 21/150 kV step-up then 150/380 kV).
- Seven 380 kV three-winding transformers (ElmTr3), energised one at a time:
  - LLS TR413, DIM TR405, OZN TR402, BVW TR413, VHZ TR412, BKK TR411: 380/150 kV
  - ENS TR413: **380/110 kV** (different winding mapping, see section 6.4)
- Two OHL energisation cases: LLS-DIM OHL (~26 km) and LLS-ENS OHL (~21 km).
- Each energisation is assessed with a **closing-instant sweep**: 21 runs, breaker close at 0, 1, 2 ... 20 ms (one full 50 Hz cycle).
- Compliance criterion: **1.56 p.u.** instantaneous peak (CIGRE TB 568), screened on **both** phase-to-ground and line-to-line channels, each on its own p.u. base, highest of the two taken.
- Residual flux: 70% bounding on the target transformer only; all other transformers with residual flux disabled.
- Results are cumulative: each case's network state includes all transformers energised in earlier steps. A result is not transferable to a different position in the sequence.

Terminology rule (applies to code comments, CSV headers and plot labels that may reach the client): do **not** use "POW" or "point-on-wave". No controlled switching device is modelled. Use **"closing instant"** or **"switching-instant sweep"**. Several existing scripts still have a `pow_ms` column; see section 10.

---

## 2. Environment and hard constraints

| Item | Value |
|---|---|
| Tool | DIgSILENT PowerFactory 2025 SP4 |
| Model | `BasisModel_2024_SP5A__Remodelled_Rev_1.4` |
| Language | Python 3.13 via **ComPython objects run inside the PowerFactory GUI** |
| Entry pattern | `import powerfactory; app = powerfactory.GetApplication()` (not `GetApplicationExt()`, no external terminal, no VS Code engine mode) |
| Output root | `C:\Projects\TenneT Blackstart Central Netherlands\Simulation Results` |
| Saving | Project does not auto-save; manual Ctrl+S after model changes |

Constraints Claude Code must respect when refactoring:

1. **Scripts run inside the GUI.** Anything that needs the external engine (multiprocessing, launching PF from a terminal) is out unless explicitly agreed.
2. **No nested script execution.** Calling `Execute()` on another ComPython object from a running ComPython script fails with "A Python Script is already executing". This is why sequential runs were built as single combined files. A refactor should solve this with **importable Python modules** (one ComPython entry script that imports a shared package from disk), not with nested ComPython objects.
3. **Long runtimes.** A 21-event sweep at 10 µs over a few seconds of simulated time can take ~6 hours. Any change must preserve the "do not lose completed work" behaviour (per-event CSV writes, extraction-only rerun capability).

---

## 3. Model objects the scripts depend on

### 3.1 Study cases

- Two folders under Study Cases: `Network Restoration (FL4)` and `Network Restoration (FL5)`.
- Case naming: `"<n>. <HVbus>/<MVbus> <TR name>"`, e.g. `1. LLS380/LLS150 TR413`, `7. BKK380/BKK150 TR411`.
- **FL4 and FL5 cases share identical `loc_name` values.** Every lookup must match on `loc_name` **and** parent folder name (`_parent_folder_name()` via `GetParent()`). Numbering also differs between folders for some cases (e.g. OZN is `3.` in FL5 and `4.` in FL4), so never derive identity from the leading number.
- Each case has a matching operational scenario.

### 3.2 Switch events (EvtSwitch)

- Each study case holds **21 EvtSwitch events**, created **manually** in the GUI (scripted creation was attempted early and abandoned due to API quirks with folder navigation and event object creation).
- Naming: `"<k>. <case name> <t>ms"` where `k` = 1..21 is the event index within the case and `t` = 0..20 is the closing instant. Example: `1. LLS380/LLS150 TR413 0ms` ... `21. LLS380/LLS150 TR413 20ms`.
- The leading number is the event index, **not** the study case number.
- Three-pole simultaneous closing. For OHL cases the sweep is referenced to the LLS-side breaker, phase A reference.

### 3.3 Result files (ElmRes)

- One ElmRes per event, **name identical to the event name**. Result object for event `... 13ms` is `... 13ms`.
- Result variables are **pre-defined in the ElmRes** (IntMon/variable selections set up in the GUI). Scripts read what is there; they do not add variables.
- Transformer cases, per target transformer:
  - `n:u:bushv:A/B/C`: phase-to-ground voltage, HV side (p.u.)
  - `n:ul:bushv:A/B/C`: line-to-line voltage, HV side (p.u.)
  - `m:i:bushv:A/B/C`: phase current, HV winding
  - Matching `busmv` channels for the 150 kV side (and `buslv` for ENS 110 kV, see 6.4)
- OHL cases, per busbar (sending and receiving end):
  - `m:u1` positive-sequence (context only, not a compliance number)
  - `m:u:A/B/C` phase-to-ground, `m:ul:A/B/C` line-to-line
- Measurement note for the report: `n:u:bushv` / `n:ul:bushv` are nodal quantities numerically equal to the HV busbar voltage at the connection point; `m:i:bushv` is branch current through that transformer's HV winding.

### 3.4 Residual flux attributes on ElmTr3

| Attribute | Meaning |
|---|---|
| `iResFlux` | Enable checkbox (0/1) |
| `PsiresA`, `PsiresB`, `cPsiresC` | Per-phase residual flux in p.u. (note the inconsistent `c` prefix on phase C) |

---

## 4. How the script family evolved

Listed in order so Claude Code understands why each feature exists.

| Stage | What was built | Why |
|---|---|---|
| 1 | Single-case runner for SC1 (LLS TR413): loop 21 events, run EMT, save to matching ElmRes | First working sweep; manual event setup proven before scripting |
| 2 | Peak extraction to CSV (9 HV channels, max abs) | Recreate the bar charts from Tam Mai's BKK TR411 precedent report |
| 3 | Residual flux **reporter** (read-only) for the 7 project transformers, with `<<< CHECK REQUIRED` flag | Catch a wrong flux state before burning simulation time |
| 4 | Cloned SC2-SC7 per-case scripts; only `CASE_NAME`, `TARGET_TRF_NAME`, `OUTPUT_FILENAME` change ("three-field identity rule") | Fast rollout to all cases |
| 5 | **Pre-flight variable check**: confirm every required result variable exists in the ElmRes before any simulation | A full day was lost to an undefined BVW TR413 variable |
| 6 | **Compliance scan**: max of phase-to-ground and line-to-line vs 1.56 p.u., printed per case | Pass/fail visible without opening plots |
| 7 | Per-event peak printing to the output window | Monitor long runs as they progress |
| 8 | **Per-event CSV writes** (header written before first sim; row appended after each event; locked-file buffering and timestamped `_BACKUP` file) | A late permission error (CSV open in Excel) had lost a whole sweep |
| 9 | FL5 scripts with **parent-folder disambiguation** and **residual flux writer** (target ON, all others OFF, read-back verification) | FL5 cases share names with FL4; flux state must be enforced, not trusted |
| 10 | Sequential **orchestrators / chain runners** (e.g. FL5 LLS to ENS, FL4 LLS-DIM-OZN, FL4 DIM-then-LLS) with deferred compliance halt | Run the energisation sequence unattended |
| 11 | Subset runners (e.g. DIM at 11-14 ms only) | Re-run worst instants at a finer timestep without the full sweep |
| 12 | **Exact-object column matching** and an **extraction-only** script | CSV peaks did not match plotted values; 6 hours of sims could not be rerun |
| 13 | OHL energisation scripts (busbar channels, topology check instead of flux reporter) | Line-charging cases have no transformer inrush |

---

## 5. Standard script architecture (as it stands)

Every runner follows the same six-section layout:

1. **Config block**: `CASE_FOLDER`, `CASE_NAME`, `TARGET_TRF_NAME`, `OUTPUT_FILENAME`, `T_START`, `T_STOP`, `DT`, `PROJECT_TR3_NAMES`, flux values, limit (1.56).
2. **Helpers**: logging (`info` / `warn` / `error` via `app.PrintPlain` etc.), filename sanitising, parent-folder lookup, closing-instant parsing from names.
2b. **Pre-flight checks**: required result variables present in each ElmRes; study case found in the correct folder; 21 events and 21 ElmRes found and paired by trailing `<t>ms` token; output CSV writable.
3. **Residual flux**: writer (runner scripts) or reporter (checker scripts). Convention: **runners modify flux, reporters never do.**
4. **Simulation loop** (section 6.1).
5. **Extraction** per event (section 7).
6. **Compliance scan and summary print**, then CSV close-out.

Hard errors are **fail-stop**: on any `ComInc` / `ComSim` failure the script stops immediately, leaves flux as-is and prints a flux read-back so the state is known.

---

## 6. Switch event handling

### 6.1 Loop logic (one event in service per run)

```
on start:
    put ALL 21 EvtSwitch events out of service
for each event in time order (0 ms, 1 ms, ... 20 ms):
    put all 21 out of service
    put only this event in service           # outserv = 0
    point ComInc / ComSim at the matching ElmRes (same name)
    ComInc.Execute()   # EMT initialisation, iopt_sim = "ins"
    ComSim.Execute()
    extract peaks from this ElmRes, print, append CSV row
on end:
    restore: only the 0 ms event in service (leaves the case in a known default state)
```

### 6.2 Pairing events to results

- Events and ElmRes are paired by the trailing `<t>ms` token parsed from `loc_name`. Sorting is by parsed closing instant, not alphabetically ("10ms" must not sort before "2ms").
- Option `ONE_RESULT_PER_EVENT` existed for a case where one ElmRes is reused; default is one ElmRes per event.

### 6.3 Simulation settings actually used

| Study set | Step | Stop | Notes |
|---|---|---|---|
| FL4 transformers (original sweep) | 1 ms | 90 s | Validated conservative on VHZ TR412 (finer step gave lower peaks). Does not transfer to FL5 |
| FL4 OHL | 1 ms | 10 s | Reflection peak not fully resolved; results are a lower bound |
| FL4/FL5 phase-1 and phase-2 rerun (Sep 2026) | 50 µs | 5 s | Project standard after review |
| FL5 chain | 0.1 ms | 10 s | Superseded for resonance cases |
| FL5 LLS / DIM / BKK resonance cases | 10 µs | 2.5 to 5 s | Required to resolve the FL5 resonance; 1 ms results were numerical artefacts |

All runs start at -0.1 s. **Improvement:** timestep and stop time are currently hard-coded per script and docstrings drifted out of sync with the actual config (OZN script docstring said 90 s / 1 ms while running 5 s / 50 µs). Single source of truth needed (section 10).

### 6.4 ENS TR413 special case

ENS is 380/110 kV. The 110 kV winding mapped to either `busmv` or `buslv` depending on cubicle wiring, so the ENS script scans **both** candidates and coalesces whichever is populated. A generic library should take the winding-to-bus mapping per transformer from config.

### 6.5 Residual flux sequencing

- Before each case: clear `iResFlux = 0` on **all** project transformers, then enable on the target only, write per-phase values, then **read back and verify** before simulating.
- Do this on **every case activation**; never rely on state left by a previous case.
- In chain runners: clear the outgoing transformer, enable the incoming one, verify.
- **Sign convention inconsistency to resolve:** the FL4 record states -0.70 / +0.35 / +0.35 p.u. (A/B/C); the FL5 and phase-2 scripts use +0.70 / -0.35 / -0.35 p.u. The worst-case peak across a full 0-20 ms sweep should be insensitive to the overall sign (the sweep covers both polarities over the cycle), but this must be one config value with a comment, not two silently different conventions.

### 6.6 Sequential runs and the compliance gate

- Chain order is defined in one `SEQUENCE` list of `(case_name, trf_name, output_csv)` tuples. This is the only place case identity lives in an orchestrator.
- **Deferred halt:** all 21 runs of a case always complete, the CSV is always written, and only then is the 1.56 p.u. gate applied. A violation stops the chain before the next case is activated. A violation at one closing instant never truncates the sweep.
- Gate covers HV and MV sides, phase-to-ground and line-to-line, each on its own base.
- Phase-2 logic (manual, not yet scripted): reorder the sequence until every step meets 1.56 p.u. This is a natural candidate for a scripted search (section 10).

---

## 7. Results extraction and the results files

### 7.1 Native ElmRes API (the approach that works)

```python
res.Load()                                   # returns None on success in PF 2024+ (not 0)
col = res.FindColumn(trf_obj, "n:u:bushv:A") # exact object + variable
rmax = res.FindMaxInColumn(col)              # [row, value] style return
rmin = res.FindMinInColumn(col)
peak = max(abs(vmax), abs(vmin))             # time of peak from the row index
res.Release()
```

- Resolve `trf_obj` as the **exact object in the active network** via `app.GetCalcRelevantObjects("*.ElmTr3")` filtered on `loc_name`, then match columns to that object. Print the resolved column index and full object path for every channel on the first result file, for traceability.
- `GetValue(row, col)` returns `[rc, value]` (value at index 1), which caught out early code.

### 7.2 Approaches that failed (do not reintroduce)

| Approach | Failure |
|---|---|
| Header-string discovery loop with per-row `GetValue` | Index offset from the time column; `break` on a blank header truncated discovery |
| `find_columns_for_transformer` substring match on full path | Could match a decoy or duplicate-named object earlier in the column list; produced peaks that did not match plots |
| Reading stale ElmRes files | Gave nonsense such as 120 p.u. line-to-line. Root cause was result files from before the FL5 runs, not a code bug |
| `GetNumberOfColumns` / `GetNumberOfRows` | Names vary across PF versions |
| Assuming `Activate()` rc = 0 | Returns 1 even on success; treat as warning and verify the active case instead |
| Scripted creation of EvtSwitch objects | Unreliable; events created manually |

A `ComRes` export route (PF writes the ElmRes to CSV with plot-legend variable names, then pandas computes peaks) was proposed as a fallback but not adopted. It is slower but gives full waveforms on disk; worth keeping as an optional export mode.

### 7.3 Results files produced

**Per-case peaks CSV** (one per study case, written incrementally):

```
run_index, event_name, closing_ms,          # currently "pow_ms" in older scripts
max_phase_voltage_pu, max_lineline_voltage_pu, max_phase_current,
peak_VphA, peak_VphB, peak_VphC,
peak_VllA, peak_VllB, peak_VllC,
peak_IphA, peak_IphB, peak_IphC
```

plus MV-side equivalents in the FL5 / chain scripts.

Behaviour:
- Header written before the first simulation (fails early on a locked or unwritable file).
- Row appended immediately after each event.
- If the file is locked mid-run (open in Excel), rows are buffered and flushed at the next successful write; anything still unwritten at the end goes to a timestamped `_BACKUP` CSV.
- CSV is always written, including when violations occur.

**Output window summary** per case: highest phase-to-ground and line-to-line peaks with closing instant, compliance verdict, flux read-back.

**Gaps in the results files (improvement targets):**
- No **time-of-peak** column in the older scripts (available from `FindMaxInColumn` row index).
- No **run metadata**: timestep, stop time, flux pattern, study case path, model version, script version, timestamp. Currently has to be inferred from file names and memory, which already caused confusion between 1 ms, 0.1 ms, 50 µs and 10 µs results.
- No **master summary** across cases. The study-level table (worst case per step, margin to 1.56) was compiled by hand for the report and deck.
- Per-unit base is implicit. The presented results are on a **380 kV** base (confirmed Nov 2026); the CSV should say so.
- Phase-to-ground and line-to-line must remain **separately labelled**; a line-to-line value must never be read downstream as the certified peak without its label.

---

## 8. Plots

### 8.1 What was produced and how

| Plot | Source | Built with |
|---|---|---|
| Closing-instant bar chart per case (21 bars, peak p.u., red line at 1.56) | Per-case peaks CSV | Excel, following Tam Mai's BKK TR411 report format |
| Sequence summary bar chart (worst case per step, 7 bars, 1.56 line, "all seven compliant, margins 4% to 26%") | Hand-compiled summary | pptxgenjs / direct PPTX XML |
| Switching waveforms at worst closing instant (phase-to-ground, line-to-line, current) | PowerFactory plot pages | Exported from PF as EMF, converted for the deck |
| FL4 / FL5 generator terminal voltage during energisation | PowerFactory plot pages | Same EMF route |
| FL5 diagnostics (Q at FL5 terminal, frequency sweeps, load sweeps, OHL in/out comparisons) | PowerFactory | Same EMF route |
| PSCAD cross-check (DIM TR405) | PSCAD, by Gustav | Separate |

### 8.2 Lessons

- Use the **0.75 s window** for switching waveform slides. At 90 s the voltage panels compress to solid blocks.
- Label the compliance panel **"Phase-Ground Voltage"** explicitly; do not leave line-to-line panels ambiguous.
- Remove cursor tooltips from exported plots; annotate peaks on the slide instead ("peak approx. X p.u. vs 1.56 limit").
- Do not draw the 1.56 p.u. line on **generator terminal** plots without a caveat: the machine limit is V/Hz capability, not CIGRE TB 568.
- PowerFactory plot pages can apply scaling; always check that the plotted value and the CSV value agree for one case before trusting a sweep (the 30-second sanity check: open one ElmRes, read the peak with the cursor, compare to the CSV row).
- EMF conversion: direct EMF to PNG rendered blank. Working route was LibreOffice headless EMF to PDF, then `pdftoppm` at 200 dpi, then crop with Pillow `ImageChops.difference` against white.

### 8.3 Planned but not built

- **Amplitude-duration envelope plots** for thin-margin cases (VHZ, BVW): per-cycle peak envelope at the worst instant against the CIGRE withstand curve. Needs full waveform export, not just peaks.
- FL4 terminal voltage bar chart across all 21 instants for every energisation.

**Improvement:** all of the above should be generated in Python (matplotlib) from exported data, with a consistent template, instead of a mix of Excel, PF exports and hand-built slides.

---

## 9. Results analysis workflow

1. Engineer runs a case or chain in PF and pastes the output-window summary or CSV into chat.
2. Results are logged case by case into a cumulative simulation record (e.g. `FL4_Simulation_Summary_for_Report.md`), with worst instant, peak, margin and network state.
3. Anomalies are investigated by **process of elimination**, one variable at a time:
   - residual flux on vs off
   - timestep sensitivity (1 ms vs 0.1 ms vs 50 µs vs 10 µs); rule from Huub: step smaller than the smallest model time constant, test at 10% and 1%
   - saturation curve swap (with vs without FAT-derived curves)
   - cable length sensitivity
   - OHL in vs out of service
   - load sweep at generator terminals / 150 kV
   - small-signal frequency sweep at the energised bus
4. Confirmed numbers feed the Word report (tracked changes, `[TO CONFIRM]` placeholders) and the progress-meeting deck.

Key analysis facts the tooling should support directly:
- Worst instants cluster where prospective flux adds to residual flux (around 7 ms and 10 to 15 ms depending on case). A 6-instant preliminary sweep missed them; the full 21-instant sweep is required.
- FL5 shows **sustained resonance** (voltage envelope grows while inrush current decays, oscillation to 5 s), not classical first-cycle inrush TOV. A single max-abs peak does not describe this; an envelope / decay metric would.
- Peaks are **not monotonic** along the sequence. Do not build trend logic that assumes the network "only gets stiffer".

---

## 10. Recommended improvements for Claude Code

Ordered by value for the next project.

### 10.1 Replace cloned scripts with one package plus config

- Problem: SC1-SC7 x FL4/FL5 x chain/subset/extraction variants were cloned with sed-style edits. This caused a real bug: `PROJECT_TR3_NAMES` ended up with "OZN TR402" duplicated and "ENS TR413" missing, plus stale docstrings.
- Target: a Python package on disk (e.g. `blackstart/`) imported by a thin ComPython entry script. Package modules:
  - `model.py`: case lookup (folder-aware), transformer lookup (exact object), event/result pairing
  - `flux.py`: clear, set, verify, report
  - `events.py`: event in/out of service, restore default
  - `sim.py`: ComInc / ComSim configuration and execution, fail-stop
  - `extract.py`: native ElmRes extraction, time of peak, optional full-waveform export
  - `results.py`: per-event CSV writer with buffering, run metadata, master summary
  - `compliance.py`: 1.56 p.u. gate, per-unit base handling
  - `plots.py`: bar charts, sequence summary, waveform plots, envelope plots
- Study definition in **YAML** (one file per study): source unit, case folder, sequence, per-transformer winding/bus mapping, flux pattern, timestep, stop time, limit, output paths. This also removes the hard-coded docstring drift problem. (The saturation-curve tool `mag_curve.py` + `transformers.yaml` already follows this pattern.)

### 10.2 Make sequencing a function, not a file

- Because nested `Execute()` is blocked, orchestration must happen inside one Python process. With a package, a chain is just `for case in config.sequence: run_case(case)`.
- Add **resume**: skip events whose ElmRes is already populated and whose CSV row exists (requires metadata to prove the result matches current settings).
- Add a scripted **phase-2 sequence search**: try orderings, stop at the first fully compliant one, log every attempt.

### 10.3 Results data model

- Write one **long-format results table** per study (case, transformer, step position, closing_ms, side, quantity, phase, peak, time_of_peak, timestep, flux pattern, model version, script git hash, timestamp) plus a wide per-case CSV for Excel users.
- Generate the **master summary** (worst case per step, margin) automatically.
- Rename `pow_ms` to `closing_ms` everywhere.
- Record the p.u. base explicitly.

### 10.4 Validation and safety

- Stale-result guard: check ElmRes timestamp / number of rows / final simulated time against the configured stop time before extracting.
- Automatic consistency check: for one event per case, compare script peak with a second independent method (`GetValue` scan or ComRes export).
- Unit tests that run **outside** PowerFactory with a mocked `app` / ElmRes (peak logic, pairing, CSV buffering, compliance gate, config validation).
- Single flux sign convention, documented.

### 10.5 Analysis additions

- Envelope and decay metrics (per-cycle peak, time above threshold, decay ratio) to distinguish first-cycle TOV from sustained resonance.
- Amplitude-duration plot against the CIGRE withstand curve.
- Optional full-waveform export (Parquet rather than CSV to manage size) for the worst instants only.
- Automated timestep convergence helper: rerun the worst N instants at step/10 and report delta.

### 10.6 Things to keep exactly as they are

- One event in service per run, all others out; restore 0 ms at the end.
- Pre-flight variable check before any simulation.
- Per-event CSV writes with locked-file buffering and backup.
- Deferred compliance gate; CSV always written.
- Folder-aware case lookup and exact-object column matching.
- Runners modify flux, reporters never do.
- Fail-stop with flux read-back on simulation errors.
- Run inside the PowerFactory GUI.

---

## 11. Open items relevant to the code

- [TO CONFIRM] Flux sign convention to standardise (-0.70/+0.35/+0.35 vs +0.70/-0.35/-0.35).
- [TO CONFIRM] Whether the DIM and combined sequential FL5 scripts were updated to exact-object column matching (the fix was first applied to the LLS FL5 script only).
- [TO CONFIRM] Final list of scripts and file names in the project repository, so Claude Code refactors the latest versions and not superseded clones.
- Per-unit base: 380 kV confirmed for presented results; make it explicit in code and outputs.
