# DECISIONS: GCC Toolbox

The user's decisions for the GCC Toolbox work, given on 2026-12-28 in answer to the questions in
`AUDIT.md` section 5. Where a decision differs from `CLAUDE_CODE_BRIEF.md`, `TENNET_PLOT_SPEC.md` or
`AUDIT.md`, **the decision here wins**.

Sections 1 to 6 are the user's message as given (copied from the session transcript,
`claude-code-export/transcripts/`). Section 7 lists decisions made later and the status of the work.

## 1. Main rule

The toolbox must be ready for deployment. No project value may be left in any script or config in
`GCC_Toolbox/`. Every project field in the shipped `project_config.yaml` is an ENTER placeholder that
says what to enter, for example:

    pmax_mw: "ENTER plant size: rated active power at the CP [MW]"

Every script checks the config at start, lists all fields still on ENTER (or not a number where a
number is needed) and stops, without touching the model. Never fall back to a stored value. The
layout is in `AUDIT.md` section 6.

## 2. Other rules

- Do not change the development scripts. Copy into `GCC_Toolbox/` and work on the copies.
- I run the scripts in PowerFactory 2025 SP6. You cannot: test with a fake `powerfactory` module and
  say plainly what was and was not verified. Never invent PowerFactory output.
- Keep scripts simple, settings at the top, `DRY_RUN = True` by default for anything that changes
  the model.
- No em dashes or en dashes anywhere (code comments included), and no " -- " or spaced hyphens used
  as dashes.
- Run the tests and pyflakes on every script you change. Small commits, one topic each.
- Push to branch `claude/peaceful-ptolemy-6ukrdb`.

## 3. Order of work and stop points

1. Write the read-only inspection script first (answer 14), so I can run it while you do Phase 1.
2. Phase 1. **Stop:** show the equality result, or say that it is still open.
3. Phase 2. **Stop:** I run one FRT case in PowerFactory.
4. Phase 3, including the ramp cases and their evaluation (answer 3).
5. Phase 4, using my inspection output. **Stop:** I check the plots in PowerFactory.
6. Phase 5, then Phase 6.

At each stop, give me: what changed, what was tested, what was not tested, and exactly what to run.

## 4. Answers to the `AUDIT.md` section 5 questions

1. **Ti,90 / Ts basis:** keep the additional current. It matches Figure 10 of the guideline, which
   comes from the compliance verification document. Plot 3 lines at I_pre + 0.9 dI and
   I_pre + 1.1 dI, for each sequence, from the same function that `frt_5` uses. State the definition
   in the caption, because Figure 9 of the guideline uses the total current. If dI is too small for a
   meaningful band, report "not evaluated" with the reason, not a pass or a fail.

2. **Additional 1 and 2:** the scripts prepare them, I finish them by hand. See "Manual cases" below.

3. **Ramps and LFSM-U-Storage:**
   - Ramps: build the cases in Phase 3; I connect the ramp by hand. See "Manual cases" below. The
     evaluation of the ramp results is automatic.
   - **Check the version of `freq_4` first.** `CLAUDE.md` and the audit say that ramps are not evaluated,
     but `freq_results.xlsx` of 19 November already holds evaluated ramps from `freq_4`. The repo copy may
     be older than the one I run. If so, stop and ask me for the newer file. Do not write it again.
     Check the other scripts for the same problem: compare the settings and column names in the
     workbooks with the code.
   - Use the timestamps in spec section 5, with 360 s for the FSM ramp from 49.7 to 49.8 Hz. The NNWZ
     draft report already ran it that way.
   - LFSM-U-Storage: later. If the config says the module type is ESM, `freq_1` must say clearly that
     LFSM-U-Storage is not included and that the study is incomplete without it.

4. **Standalone FRT:** leave out. It stays in the development area. Do not maintain it.

5. **Location text:** `CP`, on FRT and frequency plots, from one config field. Captions and the
   manual write "connection point (CP)" at first use.

6. **Two plants:** GU tables for each plant, as now. Within a plant, use the GU furthest from the CP.
   Add a config field for which GU that is, and state it in the workbook.

7. **Marker values:**
   - FRT Plot 1 and 2, frequency Plot 2 and 3: values shown.
   - FRT Plot 3 (zoom): x lines show the time only. The 90 % and 110 % lines carry their value label.
     This is how Figure 9 looks.
   - One setting to switch the values off.

8. **FRT P setpoint:** keep the reduced factor. We are allowed to run the Qmax and Qmin cases at a
   reduced P (93 % on NNWZ) to give priority to Q. Project field, placeholder "ENTER P factor for the
   Qmax and Qmin cases, e.g. 0.93; 1.0 for no reduction". No warning. State the factor and the
   resulting MW in the workbook. Q0 cases stay at 100 % Pmax. The 90 % P line and the recovery check
   use the pre-fault P of **each case**, never one value for all cases.

9. **Asterisk rule:** keep the DNV rule used in report 25-1670 Rev. 2 and in the NNWZ draft: the asterisk
   marks a k-factor reduced because the GU reached its maximum current. It is not a non-compliance.
   - Print the meaning below every table that has an asterisk. TenneT's guideline uses the asterisk
     the other way round, so the text must be explicit.
   - GU tables: k below the setting, outside the tolerance and **not** at the current limit is a
     possible non-compliance: red, and "REVIEW" in the Summary.
   - CP tables: k is lower than the setting because of the impedance between the GU and the CP. Do not
     mark this red. Print one explanatory line below the table.

10. **Frequency Ts limit:** 20 s for PPM, OPPM and ESM, for LFSM-O, LFSM-U and FSM. 30 s for SPGM only.
    Take it from the module type in the config and the limits in the grid code YAML.

11. **Frequency stop time:** per study, as the spec: steps 270 / 150 / 330 s, ramps 990 / 350 / 470 s
    for LFSM-O / LFSM-U / FSM. Keep the current stop time for the insensitivity case.

12. **Phase 1 equality test:** the exports exist and I will put them in the development area. Never copy
    them into `GCC_Toolbox/`.

    | Data | Use |
    |---|---|
    | `FRT_2026-11-16_12-23-03` (45 cases, exports and `frt_results.xlsx`) | **Main FRT reference.** Its tables equal the NNWZ draft report |
    | `FRT_2026-11-11_13-56-23 (PPC Enabled)` (45 cases) | Second test only. GU voltages were not recorded, so k, Ti,90 and Ts are n/a. Use it to test the handling of missing signals |
    | `FREQ_2026-11-12_16-50-24` (LFSM-O, LFSM-U, FSM; step and ramp) and `freq_results.xlsx` | **Main frequency reference** |

    Additional 1 and 2 are not in these exports. List them as not tested until I export them.

13. **DNV Word template:** not in the repo yet. Only Phase 6 needs it. Write the text in Markdown until
    it is there, and do not imitate the DNV layout.

14. **Inspection script:** agreed. Write it now, one script, read only, with one text output that I can
    paste back. Besides axis ticks, axis titles, legend position, y-constant lines and the ComWr EMF
    value, let it also report:
    - what `VisXvalue.show` values are in use, and what they display
    - the right axis assignment (`curveTableAxis`)
    - how the ramp is connected in a finished ramp case and a finished Additional 2 case (measurement
      file and composite model, see "Manual cases"), and how the dip is made in Additional 1
    - the transformer tap position variable (F10)
    - whether the page name shows in the exported picture

    Run it on two models if I can open both: the current NNWZ case, and the project behind report
    25-1670. The 25-1670 plots already have the right ticks, legends, 9 s line and `90% P` line, so
    their settings can be read instead of guessed.

    If something can only be found by exporting a file, say so and make that part optional.

15. **Study settings:** agreed, move them to the grid code YAML. One exception: an optional
    `frt_stop_time_s: null` in the project config, used only when it is **longer** than the YAML value,
    because the guideline says to simulate until a new steady state is reached. The plot end (15 s) is
    a separate plot setting.

16. **Tool settings:** agreed, keep the safe defaults in the blank config.

## 5. Manual cases: frequency ramps, Additional 1 and Additional 2

Same method for all of them. The script does everything except the ramp or dip itself.

1. `freq_1` and `frt_1` create the study case with everything a normal case has: setpoints, recorded
   variables, plot pages, stop time and marker lines. They add no ramp and no fault event.
2. The closing summary lists these cases under "MANUAL STEP NEEDED", with what to connect in each one,
   including times and values.
3. For the frequency ramps and Additional 2, also write the profile (time and value) to one text file
   per case, so nobody has to type it. See "How the ramp is connected" for the format.
4. These cases are **not** run together with the automatic cases. After connecting the ramp, the user
   sets one option at the top of the script and runs only the manual cases.
5. The check scripts must confirm that something happened: the frequency followed the profile, or the
   voltage at the GU dropped as required. If not, the result is "NOT CONNECTED", never a pass.
6. The user manual has a step by step section for each type, with `[SCREENSHOT: ...]` markers.

Targets:

| Case | What it must show | Plot window in the NNWZ draft |
|---|---|---|
| Additional 1 | 3-phase dip of 5000 ms from t = 10 s. Voltage drop at **all** GU terminals above 5 % and below 10 % | 9 to 16 s |
| Additional 2 | Slow 3-phase voltage ramp down at the CP until all GUs activate FFCI. No Ti,90 or Ts (N/A) | 0 to 21 s |

**How the ramp is connected.** I do this by hand with a measurement file (`ElmFile`) that reads the
profile from a text file, and a composite model (`ElmComp`) that I build myself to feed it to the
voltage source. The scripts do not build the composite model.

- The inspection script reports, from a finished ramp case and a finished Additional 2 case: the
  composite model, its frame and slots, what is in each slot, which signal goes to the source, and the
  settings and file path of the measurement file. Copy the first 5 lines of the text file into the
  output, so the file format, the unit (Hz or p.u.) and the decimal sign are known.
- Write the profile files in exactly that format. Do not assume one before you have seen it.
- Check whether the composite model can be built **once** in the base case and left out of service, so
  that in each manual case the user only puts it in service and selects the file. Tell me if this
  would work before you write the manual section.
- At start, `freq_1` and `frt_1` warn if a measurement file or its composite model is in service in the
  base case. It could drive the voltage source during the step and fault cases.
- The summary under "MANUAL STEP NEEDED" gives the full path of the profile file for each case.

Ramp evaluation, as defined in section 4.1 of the NNWZ draft report:

- Pref is the actual active power when the threshold is reached.
- Ti is the average lag of simulated P behind calculated P over the middle 50 % of the ramp, with the
  calculated P **starting at the simulated P just before the ramp**. No Ts.
  This last part matters. Without it, two FSM return ramps change: 50.3 to 50.2 Hz from 0.4 s to 3.0 s,
  and 49.7 to 49.8 Hz from 2.6 s to 0.4 s. Keep the definition and state it in full in the workbook,
  the captions and the manual.
- For steps: Ti is the time until P has changed by 2 % of the expected change; Ts is the time until P
  stays within +/- 5 % of the expected change around its final value.

Check whether `freq_4` uses the same step definitions, and tell me if it does not.

## 6. Points that have no question in the audit

A. **`frt_2` (audit 1.5):** the per-case loop is approved, with these conditions:
   - Correct each case on its own achieved voltage, at the CP, on the faulted phase for 1-phase and
     2-phase faults.
   - Use the settled value during the fault, not the first moments after fault inception.
   - Change only the cases that are off target, and list them so I rerun only those.
   - If a case does not get closer between passes, stop changing it and report it.
   - `DRY_RUN = True` by default. Log target, achieved, old and new impedance per case.

B. **EON has two conflicting rules:** "copy as it is" and "no project value in any config". Resolve it
   like this: do not touch the calculations or the script structure. Ship `eon_config.yaml` with ENTER
   placeholders, and add only the start check. Show me the diff.

C. **P recovery time:** the YAML says 2.0 s (line 331) and the check uses 10 s. Use 10 s in the toolbox
   YAML and let the check read it from there. If a comment or source explains the 2.0 s, tell me.

D. **k and k2 range:** put 0 to 6 in the toolbox YAML, with the source from spec section 7 and the
   comment "to be confirmed by the project engineer". Outside the range is a warning, not a stop.

E. **Changed verdicts:** after Phase 4, run the old and the new check on the same exports and list every
   case where a pass or fail, an asterisk or a colour changes, with the reason.

F. **Target look of the plots:** report 25-1670 Rev. 2, Appendix A and Figures 4-1 to 4-3, already close
   to the guideline. The newer NNWZ draft plots are further away from it. What to correct, seen in the
   draft:

   | Item | NNWZ draft | Wanted |
   |---|---|---|
   | FRT first marker line | 10 s, on the fault itself | 9 s |
   | FRT `90% P` line | missing | on the P/Q plot, from the pre-fault P of that case |
   | FRT legends | `POC Line-Ground Voltage A (p.u.)` | `CP: Phase Voltage, Magnitude A` |
   | Frequency legends | `TenneT HV Station: ...`, `POC Breaker: Total Active Power/Terminal j` | `CP: Electrical Frequency`, `CP: Total Active Power` |
   | Time ticks | 50 s, 20 s or 100 s | as the spec, e.g. 30 s for LFSM-O steps |
   | Frequency Plot 3 | extra line at the step, tick 2 s, frequency axis on auto | lines at step + 2 s and + 20 s, tick 5 s, frequency axis as Plot 1 |
   | GU currents in plots | 231 A base, while the tables use 247 A | same base as the tables |
   | Decimal sign | comma in the ramp plots, point in the step plots | the same everywhere |

G. **Three GU current values, do not mix them up** (NNWZ: 254 A rated in the datasheet, 231 A as p.u. base
   of the PowerFactory element, 247 A as fault current limit and report base). Give each its own clearly
   named field. Read the element base from the model if possible, instead of asking the user.

H. **CP current base:** the draft report says 1000 A, the check uses 995 A (189.6 MW at 110 kV). Calculate
   it from Pmax and the CP voltage, and print the value in the workbook, so report and tables agree.

## 7. Later decisions and status

### Later decisions

- **2026-12-28, frt_gu_current_247A removed from the package.** User: "the 247A was a unique
  situation which will not happen again so we can remove this script from the package". The script
  stays in `Working Scripts/FRT/` and is not copied into `GCC_Toolbox/`. Its calculated result curves
  are not moved into frt_1. By default the GU report base is the element base. Two optional fields,
  `inverter.element_rated_current_a` and `inverter.report_current_base_a` (both null), are kept so that
  the NNWZ equality test can reproduce the 231/247 A scale.
- **Answer 3, freq_4 version:** the repo copy of freq_4 already evaluates ramps (commit 206a3ae), so it
  is not older than the user's copy. The docs saying otherwise were corrected (commit 6122ded).
- **Point C, source of the 2.0 s P recovery time:** none found. The value has been in the code since
  the first commit, 2797cc1. The toolbox now reads 10 s from the grid code YAML.

### Status on 2026-12-29

| Step | Status |
|---|---|
| Inspection script (answer 14) | Done: `Working Scripts/tools/inspect_plot_settings.py` (73578fe). Waiting for the user to run it. |
| Phase 1 | Done except the equality test. Blank configs with ENTER placeholders and start checks (c1b537d, 222e40f); study settings in the grid code YAML; cleanup (ad9c805, 5ed7e82); user manual (6e99f13). Tested with a fake PowerFactory only. |
| Phase 1 equality test | Open: the reference exports (answer 12) are not in the repo. |
| Phase 2 to 6 | Not started. Phase 2 waits for one FRT case run in PowerFactory by the user. |
