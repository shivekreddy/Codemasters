# Brief for Claude Code: build the ready-to-use GCC toolbox

## Goal

Create a new folder `GCC_Toolbox/` in this repo. Team members download it and run the scripts for the
study they need, without knowing the development history. It must be easy to use, follow the TenneT
plot guideline, and come with a full user manual.

Read first:

1. `CLAUDE.md` (how the scripts work now, and the working rules, including no em or en dashes)
2. `TENNET_PLOT_SPEC.md` (plot and result format, extracted from the TenneT guideline v1.1)
3. `Working Scripts/README.md`, mainly section 9 (known open points)

This brief was written from `CLAUDE.md` and the guideline, **without seeing the script code**. Where the
code shows that a proposal here is wrong, say so and propose something better.

## Findings from the code (added after review, 2026-12-28)

These were found by checking this brief against the scripts. They override the proposals below
where they disagree.

| No. | Finding | Where | Effect on this brief |
|---|---|---|---|
| F1 | `frt_5` targets 250 ms for the 5 % fault and 2190 ms for 60 %. The grid code YAML and the spec say 420 ms and 2200 ms; the NNWZ runs cleared at 10.42 s | `frt_5_compliance_check.py` line 100; YAML lines 338 to 342 | Phase 1: take the durations from the YAML. This changes a duration warning on purpose; list it |
| F2 | `frt_5` scales GU currents by `i_scale 0.93458` (1/1.07). The exact ratio 231/247 is 0.935223 (0.07 % apart), which the rescaled plots use | `frt_5` lines 80 to 81 | Phase 1: derive the scale from the GU rated current and the report base in the config. Third decimal of GU currents changes on purpose; list it |
| F3 | PowerFactory gives `m:i1P`, `m:i1Q`, `m:i2Q` in p.u. of the element's own rating. `frt_1` cannot plot them on another base without a Calculated Result | PF variable definition; `frt_gu_current_247A.py` | Phase 2: `frt_gu_current_247A` is not simply retired. Its `in1*Inom/Ireport` calc curves move into `frt_1`, added only when the two bases differ |
| F4 | `frt_1` builds 45 cases. Additional 1 and 2 are not in `frt_1` or the YAML; the 2 NNWZ cases were made by hand. Additional 2 is a voltage ramp, which needs an event other than `EvtShc` | `frt_1_create_and_run_cases.py`, `netherlands_NC-RfG-TypeD.yaml` | Phase 4: report with a proposal, as written; it is new modelling, not formatting |
| F5 | `frt_5` finds CSV columns by regex on the headers, and the headers come from the plot labels. A new legend format (`CP: <quantity> [unit]`) changes them | `frt_5` `map_columns`, line 209 | Phase 4: change labels, keywords and tests together. A fall back to "mapped by column position" counts as a failure in the tests |
| F6 | `frt_5` uses the **additional** reactive current: x = (I - I_pre) / (I_fault - I_pre), band 0.9 to 1.1 | `frt_5` `rise_and_settling`, line 402 | Decision 1 below starts from this. Plot 3 lines then sit at I_pre + 0.9 dI and I_pre + 1.1 dI |
| F7 | The FRT CSV export reads the recorded variables from the ElmRes, not the plot curves | `gcc_common.export_frt_raw`, line 1729 | Plot rescaling cannot scale the check values twice |
| F8 | `frt_1` sets voltage axes 0 to 1.4 and current axes -1 to 1.4; the spec wants 1.2 for both | `frt_1` lines 182 to 183 | Phase 4: check that the 247 A current base keeps Iq inside 1.2 (NNWZ HVC Iq reached 1.07 on the 231 A base) |
| F9 | The plot export passes the format straight to ComWr `iopt_rd`; the error text already suggests `wmf`. Whether `emf` is accepted is not known | `gcc_common.py` lines 1303 to 1314 | Phase 4: check EMF with the read-only inspection script before relying on it |
| F10 | The tap position and reactive compensation position (CP table columns, spec 2.5) are not recorded | `gcc_common.RECORD_VARS_FRT`, line 167 | Phase 4: `frt_1` records them (e.g. `c:nntap`), or the columns are listed as open |
| F11 | NNWZ has two plants (HVC and Novar). The spec's GU tables assume one GU | spec 2.5 | Decision 6 below |

## Rules

- **Do not change the development scripts.** Copy into `GCC_Toolbox/` and work on the copies.
- **EON:** copy as it is. Do not refactor. Report problems, do not fix them.
- **`blackstart/`:** out of scope.
- You cannot run PowerFactory. Test with a fake `powerfactory` module, and say plainly what was and was
  not verified. Never invent PowerFactory output.
- If you are not sure of a PowerFactory attribute (tick steps, EMF export, axis settings), look it up in
  the scripting reference or existing scripts. If it is still unclear, write a small read-only
  inspection script for the user to run. Do not guess.
- Keep these design rules: one project config edited per project; grid code YAML never edited per
  project; simulation scripts do not export CSVs; case metadata travels in the JSON manifests.
- Set the axis `rangeMax` before `rangeMin`, otherwise PowerFactory raises a range error.
- The fault clearance times come from the compliance verification document. Do not derive them again.
- Small commits, one topic each.

## Target structure

```
GCC_Toolbox/
  README.md                       which study, which scripts, in what order (one page)
  User Manual/
  Dynamic Studies/
    project_config.yaml           blank: every project field is an ENTER placeholder
    netherlands_NC-RfG-TypeD.yaml
    gcc_common.py
    FRT/
    Frequency/
  Reactive Power (EON)/           eon_1 to eon_6, own configs, eon_common.py
```

Tests stay outside the download folder. So do `main.py` and `src/gcc_automation_tool/`.
The FRT and Frequency scripts look for `gcc_common.py` and the configs one folder up; keep that working.

## Phase 0: audit, then stop

Change nothing. Write `AUDIT.md` with:

1. **Script inventory:** for each script, what it really does, what depends on it, and keep, merge,
   retire or archive, with the reason.
2. **Gap table against `TENNET_PLOT_SPEC.md`:** item, current value with file and line, required value,
   match or not. Cover every plot, axis range, tick, label, marker line, timestamp and table column.
3. **Hard-coded values:** every project-specific number, element name and path, with file and line.
4. **Duplicated logic** between scripts.
5. **Questions for the user.**

**Stop and wait for approval before Phase 1.**

## Phase 1: build the folder with identical results

- Create the structure and copy the scripts to keep.
- Move the hard-coded values to the config. Known so far: Pmax 189.6 MW and the 247 A current base in
  the check scripts' `CONFIG` dicts, the GU current scale (F2) and the target fault durations (F1).
- Ready for deployment: no project value in any script or config in `GCC_Toolbox/`. Project fields
  ship as ENTER placeholders that say what to enter (e.g. "ENTER plant size: rated active power at the
  CP [MW]"). At start, every script lists all fields still on ENTER (or not a number where a number is
  needed) and stops. Never fall back to a project value. Layout: AUDIT.md section 6.
- Keep the calculations unchanged here.

**Done when:** the new check scripts give the same results as the old ones on the same exported NNWZ
data, apart from the listed, intended differences from F1 and F2. If no export is in the repo, ask the user for one. Do not claim equality without running it.

## Phase 2: fold the one-off FRT scripts into the main ones

| Current script | Proposal |
|---|---|
| `frt_1`, `frt_3`, `frt_4`, `frt_5` | Keep |
| `frt_2_set_fault_impedance` | Keep, and make it a **standard step**. The guideline requires the residual voltage at the connection point to meet its target for the full fault duration. Check whether one pass is enough, and report target against achieved voltage per case |
| `frt_3b_export_selected_cases` | Merge into `frt_3` as `CASE_FILTER` (wildcards) and an output folder setting |
| `frt_6_reset_plot_scaling` | Merge into `frt_4` as an option, using the same axis settings as `frt_1` |
| `frt_plots_zoom` | Merge into `frt_4` as an option (guideline Plot 3) |
| `frt_gu_current_247A` | Retire as a separate step (see F3). `frt_1` adds the calc curves `in1*Inom/Ireport` for each GU when the inverter rated current and the report base in the config differ. `frt_5` uses the same two values. Legend labels stay as written (no "of 247 A" text) |
| `rename_poc_to_cp` | Retire. `frt_1` writes the label from the config |
| `frt_7_fix_poc_power_sign` | Archive. Only for runs made before `frt_1` v5.6 |
| `tools/inspect_calculated_result` | Stays in the development area |
| Standalone FRT (3 scripts) | Leave out for now. `frt_standalone_check` duplicates `frt_5`. The user decides |

Target: five FRT scripts, `frt_1` to `frt_5`. Changing the number in a file name is fine if the run
order becomes clearer; list old and new names in the README.

**User-friendly means:**

- The same settings block at the top of every script, with the same names and a one-line comment each.
- Safe defaults: `DRY_RUN = True` for anything that changes an existing model.
- A check at the start that all elements in the config exist in the project, listing all missing ones
  at once.
- A closing summary: what was done, what failed and why, where the files are, which script is next.
- Error messages that tell the user what to do.

## Phase 3: frequency scripts, light review

- `freq_2b`: merge into `freq_2` as an option, if cases pasted in from another model still work.
- Apply the same settings block, start check and closing summary.
- Check the sequences and timestamps in the grid code YAML against section 5 of the spec.
- Report, do not build yet: ramp cases are not evaluated (the guideline asks for a ramp table with the
  same columns, Ts excluded), and LFSM-U-Storage for ESM does not appear in `CLAUDE.md`.

## Phase 4: plot formatting

- Put all plot settings (ranges, ticks, labels, marker lines) in **one place** that the build, reset and
  export steps all read. No axis values spread over scripts.
- Implement the spec for FRT and frequency.
- **Connection point label:** one config field, `connection_point_label: "CP"`, used in legends, titles,
  axis text, captions and result tables. Internal page names stay `POC`, because other scripts find
  pages by that name. If the page name shows in the exported picture, tell the user.
- **Export:** EMF as well as PNG, chosen in the settings.
- **Marker values:** the current zoom script sets cursor labels to "Line Only", by the user's choice.
  The guideline's example figures show values. Make it a setting and ask the user for the default.
- **FRT stop time:** the known open points list 15 s; the guideline says 30 s. Make it a config value,
  default 30 s. A 15 s run does not cover the full 10 s recovery window for any case.
- **Result workbook:** red for non-compliant values, asterisk rule for the k-factor, base values stated,
  columns as in section 2.5 of the spec.
- **Additional cases 1 and 2:** check whether `frt_1` builds them (45 or 47 cases). If not, report it
  with a proposal. Do not build them without approval.
- **Code references:** keep the grid code name and article numbers in the YAML, not in the scripts.
  See section 7 of the spec. Do not map old to new article numbers yourself.
- **k and k2:** read from the config. Warn if outside the allowed range, which also belongs in the YAML.

Some changes here will alter results on purpose. List each one with the reason and the effect.

## Phase 5: tests

- Copy and extend the existing tests so they run against the toolbox.
- Add tests for: missing config values, case filters, axis settings against the spec, label text,
  and the red and asterisk rules.
- Run the full test suite and pyflakes, and show the output.
- Write `PF_TEST_CHECKLIST.md` for the user to run in PowerFactory: one FRT case, one frequency step
  case and one ramp case, with what to look at in each plot.

## Phase 6: user manual (DNV format)

Write it last, when the scripts are final.

- Use the **DNV Word template supplied by the user**. If it is not in the repo, ask for it. Do not
  imitate the DNV layout or logo from memory. You can write the text in Markdown meanwhile.
- The reader is an engineer who knows PowerFactory but has never seen these scripts.
- Every setting, file name and message in the manual must exist in the final code. Check this.
- Mark missing screenshots as `[SCREENSHOT: what to show]`. Do not invent any.

Contents:

1. Purpose, scope and limitations
2. Which scripts for which study (one-page overview)
3. Installation and first set-up (PowerFactory, Python, packages, ComPython objects)
4. Preparing the PowerFactory model
5. The project config, field by field, with units and sign conventions
6. FRT: step by step, with expected output after each step
7. Frequency response: step by step
8. Reactive power capability (EON): step by step
9. Reading the results: workbook, pass and fail rules, how each value is calculated
10. Plot format and how it follows the TenneT guideline
11. Common tasks: rerun one case, export selected cases, make zoomed plots, use a new project
12. Troubleshooting: message, cause, solution
13. Quality checks before results go into a report
14. Appendices: config reference, output files, change log, mapping from old to new scripts

## Decisions for the user

Collect the answers in Phase 0:

1. Are Ti,90 and Ts, and the 90 % and 110 % lines, based on the total or the **additional** reactive
   current? See 6.2 in the spec. `frt_5` uses the additional current now (F6): keep it?
2. Should Additional cases 1 and 2 be added now?
3. Should ramp evaluation and LFSM-U-Storage be added now or later?
4. Do the standalone FRT scripts go into the toolbox?
5. Is `CP` the right text, or "Connection Point" in full? Should it also apply to frequency plots?
   Assumption: `CP`, for both.
6. With two plants (e.g. HVC and Novar), one set of GU tables per plant, or only the plant whose GU
   is furthest from the CP? (F11)
7. Marker values on the plots: shown (guideline examples) or "Line Only" (current choice)?

## Finished when

- A colleague can run a study using only `GCC_Toolbox/` and the manual.
- No project value anywhere in `GCC_Toolbox/`: the shipped config holds only ENTER placeholders,
  grid code values and safe tool defaults.
- Every row in the Phase 0 gap table is fixed, or listed as open with a reason.
- Tests pass, and the user has completed the PowerFactory checklist.
- The development scripts are unchanged. After release, fixes are made only in `GCC_Toolbox/`.
