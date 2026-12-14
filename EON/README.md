# EON studies: reactive power capability

Load flow studies for the EON phase, before the dynamic studies in `Working Scripts`.
The folder is self-contained, with its own config, requirements file and helper module.
It doesn't use `Working Scripts\gcc_common.py`.

Basis: NBNL "RfG compliance verification Power generating modules type B, C and D" v2.0,
§4.2.8 *Reactive power capability simulations* (and NBNL ESMCVD 2.0 for an electricity storage
module), and the Systeemcode elektriciteit 2026 Art. 3.17 (PPM and ESM; was Netcode Art. 3.19).
Footnotes come from Art. 3.17 sub 3 and 7 and Art. 3.13 sub 9a (was 3.15 sub 9a). The article
labels in figures and text come from `articles:` in `netherlands_RfG_reactive_power.yaml`.

## Checklist for a new plant

1. **Copy the whole `EON` folder** to the project: the six `eon_*` scripts, `eon_common.py`,
   `eon_config.yaml` and `netherlands_RfG_reactive_power.yaml`. All files must come from the
   same version.
2. **`eon_config.yaml`**
   - **Plant data:**
     - `plant.cp_voltage_kv` and `plant.module_type`;
     - `plant.installed_mw`, the upper end of the Pmax search;
     - `plant.pmax_mw: null`, so Pmax is determined;
     - `plant.contracted_pmax_mw`, the contracted Pmax to compare with (or null).
   - **Element names:** `cp_busbar` (CP), `cp_breaker`, `external_grid`, `station_ctrl`, `pfc_ctrl`, `base_case`.
   - **Inverters:** `inverters: null` checks all of them. The limits must hold at every inverter.
   - **Taps:** `tap_positions`. Use `{}` to keep the base case taps, or e.g. `{"*Tx*": "+2"}`, relative to the neutral tap.
   - **Inverter limits** from the datasheet:
     - `inverter_u_range_pu`, e.g. `[0.85, 1.10]`;
     - `inverter_imax_pu`, normally `1.0`;
     - `inverter_smax_pu`, normally `1.0`, of the rating in the model (`sgn` x `ngnum`);
     - `inverter_pq_curve`, the P-Q curve from the datasheet / type test for the inverter P-Q
       diagram (or null for the S circle).
   - `inverter_u_decimals: 3` (strict) and `inverter_u_busbars: null`: the voltage is checked at the inverter terminals.
3. **Base case** (load flow command): "Active Power Control: **According to Secondary Control**",
   so the power-frequency controller sets P. Also turn on "Consider reactive power limits" and
   automatic tap adjustment for OLTCs.
4. **Run eon_1.** The checks at the start show:
   - the number of inverters found;
   - whether P at the CP follows the setpoint;
   - the inverter terminal voltage at CP 1.10 and 0.85 pu with no load.

   If one fails, the run stops with the reason, for example the load flow setting or the taps.
   The station controller's Q sign is detected automatically.
5. **Run the reporting scripts**, in this order:
   - **eon_2**: workbook (Summary, the Table 4-1 layout, the Pmax search);
   - **eon_3**: element loading CSV (run before eon_5 so its draft text lists overloads);
   - **eon_4**: report figures;
   - **eon_5**: report tables and draft text;
   - **eon_6**: single line diagram per case for the appendix (set up the diagram first).
6. **Compare with a reference report.** If the Pmax differs, compare the check lines, the first
   search lines and the report's results table. Things to check:
   - where the report read the inverter voltage: at the terminals, or at the LV station busbar (`inverter_u_busbars`);
   - the tap positions;
   - the CP busbar.

   Typical results:
   - **HVC:** 66.95 MW from the script, 66.7 MW in report 23-0725.
   - **Ridderkerk Rev D:** 0.95 MW in the memo, read at the ZVK busbars. The inverter terminals are 0.01 pu higher, so the strict check gives about 0.10 MW with +2 taps.

## Files

```
EON\
  eon_config.yaml                      project: plant, elements, folders, study settings
  netherlands_RfG_reactive_power.yaml  requirements: case tables, U-Q / P-Q profiles, footnotes
  eon_common.py                        helpers (config, requirements, case list, folders)
  eon_1_reactive_power_cases.py        PowerFactory: create the cases, run the load flows, export
  eon_2_reactive_power_check.py        evaluation: Excel workbook, pass/fail
  eon_3_element_loading.py             element loading per study case (CSV)
  eon_4_capability_figures.py          report figures: U-Q / P-Q overviews, inverter limits, inverter
                                       P-Q diagram, one plot per case, captions
  eon_5_report_tables.py               report tables (CSV) and draft summary text
  eon_6_sld_export.py                  PowerFactory: single line diagram with results per case
  tests\test_eon.py                    tests (no PowerFactory needed)
```

Copy the whole `EON` folder to the project. Leave `plant.pmax_mw` at null to determine Pmax. Every script reads `eon_config.yaml` from its own folder.

## Full study in one run (Beluga ESM Rev 1)

Run `eon_1_reactive_power_cases.py` from PowerFactory with the graphics window open. With
`study.full: true` it does everything in one go:

1. **Model set-up per case:**
   - **CP source** (`cp_source_class: ElmVac`): the CP is held by an AC voltage source, set
     per case. If the ElmVac `cp_source` is missing and `replace_xnet: true`, eon_1 creates it at
     the external grid's terminal and puts the ElmXnet out of service. This changes the network
     model and is printed.
   - **Main transformers** (`elements.oltc`): OLTC in automatic control of the 33 kV busbar,
     setpoint 1.00 pu (`ntrcn`, `t2ldc`, `imldc`, `usetp`; load flow `iopt_at`).
   - **MVPS transformers** (`elements.fixed_neutral`): fixed at the neutral tap.
2. **Model checks** (`model_checks`, printed, warnings only):
   - converter Ir against `inverter_ir_a` (3849 A); the run **stops** if any converter differs
     by more than 1 A;
   - feeder section lengths 1-8 (and sections 5-8 not copies of 1-4);
   - auxiliary load per 33 kV board;
   - whether the cables between the MVPS in each battery package are modelled.
3. **Pmax search:**
   - runs on the discharging cases 01-13 and Points 1-4;
   - uses a 0.1 MW grid, rounded down (`resolution_mw`);
   - reports the limiting case (the first that fails above Pmax).
4. **Sensitivity** (`no_reduction_sensitivity`): the same search with no P reduction anywhere,
   reported as `pmax_no_reduction` (information only).
5. **All cases and points** run at Pmax, discharging and charging, with the loading per
   transformer and cable type (`loading`).
6. **eon_2:** writes `results.json` and `results.xlsx` and prints the summary (Pmax, limiting
   case, every case per mode, warnings).
7. **eon_4:** writes the figures.
8. **eon_6:** writes the load flow plots.

| Rule | Setting |
|---|---|
| Footnote 1 (Art. 3.17 lid 7, floor 0.93) on cases 01, 02, 06, 08, 09, 10 | `footnote_095: "1"` |
| Footnote 2 (lid 3) on 11 and 12, search bound 0.50 Pmax, WARNING when reached | `p_search_min` |
| Footnote 3 (Art. 3.13 lid 9) only below 110 kV: case 13 keeps P 1.00 at 220 kV | `applies_below_kv` in the requirements file |
| P reduced only for the converter current (I, S), never for a voltage limit | `reduce_p_for_current_only` |
| WARNING when P is reduced in an absorption case (01, 06, 10) | always |
| Case 11: highest lagging Q at full P (up to 0.33), pass if >= 0.20; P reduced only below that | `case_11_method: max_q` |
| Points 1-4 at Q ±0.33 (NBNL test table, Calypso) | `six_point_q: 0.33` |
| Converter band 0.90-1.10 pu | `inverter_u_range_pu` |

**Check the name patterns** in `elements.oltc`, `fixed_neutral`, `model_checks` and `loading`
against the Beluga model before the run. A pattern that matches nothing stops the run (taps) or
gives an empty value (loading).

## Cases

| Group | Cases | Purpose |
|---|---|---|
| Cases 00-13 | Reference case 00 plus 13 cases for a PPM / ESM type B, C, D < 300 kV (12 for type D ≥ 300 kV) | The case table of §4.2.8 "Additional simulations for PPM and OPPM". |
| Points 1-6 | Low / medium / high P × max leading / lagging | The §4.2.8 procedure. Set the P values in `six_point_p`; `null` means the point is covered by a case (default: Points 5 and 6 by cases 1 and 2, so only Points 1-4 run). |
| Sweeps | P-Q at 1.0 pu, U-Q at Pmax | The capability line in the report figures: per point, the highest Q in each direction with every inverter limit held (bisection on the Q requested, up to `sweep_q_request`). |

- Q sign: positive is lagging (supplied), negative is leading (absorbed), as in the compliance document.
- "Max lagging / leading" is the required Q/Pmax: the smaller of the U-Q/Pmax profile (sub 1, 2) and the P-Q/Pmax profile (sub 5, 6). At 15 % P, for example, this is 0.2475.

## Method (as the DNV reactive power capability memos, e.g. Ridderkerk PV Rev D)

Per case, the script sets:
- the setpoints of the P and Q controllers at the CP (Pinv, Qinv);
- the CP voltage (Ucp), through the external grid.

The results recorded are:
- at the CP: P and Q, in MW / Mvar and in pu of Pmax;
- at the inverters: the lowest and highest terminal voltage (Umin, Umax) and the highest current (Imax).

A case **fulfils the requirement** when:
- the CP values meet the RfG requirement; **and**
- every inverter stays within its terminal voltage band (`inverter_u_range_pu`, e.g. 0.85-1.10 pu for the SUN2000-115KTL) and current limit (`inverter_imax_pu`).

The cases are:
- the reference case 00 (U 1.0, P 100 %, Q 0);
- the case table 01-13 (case 13 once, at Q = 0; `split_case_13: true` gives the old 13A / 13B);
- Points 1-4 (5 and 6 are covered by cases 1 and 2).

The points and the capability sweeps are optional (`six_point`, `sweeps`).

**Charging mode (ESM).** With `plant.module: esm` (or `charging: true`), every case and point is
run a second time in charging mode: the same U and Q at P = -P (ids `C07-CH`, `P1-CH`, study cases
"EON CH ..."). The Q requirement and the footnote limits use |P|. Before the cases, eon_1 checks
that the plant follows a negative P setpoint; it stops if the units cannot charge (for example a
static generator with Pmin = 0). Pmax is searched in discharging mode only.

**Footnotes.** Cases at U < 0.95 pu get their footnotes from the requirements file. With
`footnote_095: "1"`, cases at exactly 0.95 pu also get footnote 1 (P may be reduced in favour of
providing reactive power), as in the accepted Calypso report. P is reduced only as far as needed;
table 2 shows the allowed range, e.g. "176.3 to 189.6 ¹⁾".
With `case_capability: true`, each case also records the Q range reachable at its
voltage and P with every inverter limit held (about 16 extra load flows per case), shown
as the capability bar in the case plots.

Transformer taps are used as set in the base case, or set per case from `elements.tap_positions`, absolute or relative to neutral, e.g. `{"*2.5 MVA Tx": "+2"}`. Before any case, a check at CP 1.10 / 0.85 pu with almost no P stops the run if the inverter terminals are already outside their band, because no Pmax can pass then. Set them there, for example +2 steps when the
LV terminal voltages are too high at nominal tap.

Units are read from PowerFactory (`GetAttributeUnit`), so projects set to kW / kvar / kVA work too.

## Step 1: Pmax (maximum capacity at the CP)

With `plant.pmax_mw: null`, eon_1 **finds Pmax**: the highest Pmax at which every RfG case
fulfils the requirement. This is the dispatch raised until a limit is reached; at Ridderkerk that
was the inverter terminal voltage in case 7 (1.10 pu), giving 0.95 MW with 2.99 MW installed.

P and the Q requirement both scale with Pmax, so the script bisects:

- **Upper end:** `pmax_search.max_mw`, else `plant.installed_mw`, else the sum of the inverter ratings in the model.
- **Lower end:** `pmax_search.min_mw`, else 5 % of the upper end, halved while it fails.
- **Step:** `tol_mw`, else 0.01 MW. The bracket (last pass, first fail) is reported and the last pass is Pmax.
- **Scan above the result:** bisection assumes every Pmax below the limit passes. With tap steps
  (OLTC) or a load flow that just misses, a Pmax can fail while a higher one passes (e.g. 408.0 MW
  fails, 409.0 MW passes), and bisection then stops too low. After the bisection the script tries
  Pmax + `scan_step_mw` up to + `scan_above_mw` (default 0.25 MW steps up to 2 MW); a higher pass
  is refined to `tol_mw`. Failing values below the result are printed and noted in the workbook.
  `scan_above_mw: 0` switches the scan off (each step is one run of every RfG case).

The search runs in a scratch case, "EON Pmax search". The reference case 00 and the charging cases are not part of the search.

The result is printed with the **limiting case and limit**, for example
`C07 (U 1.100, P 100 %, zero): inverter Umax 1.101 pu > 1.1`. The workbook shows it too, plus a
"Pmax search" sheet listing every Pmax tried. With `contracted_pmax_mw` set, the result says
whether it is met. Below 50 % of the upper end, the result is labelled **voltage-limited**: check
the taps and where the inverter voltage is read. With a value in `pmax_mw`, that value is used and
checked.

## Step 2: what eon_1 does per case (at that Pmax)

1. It copies the base case into `Study Cases\EON_<timestamp>\`, with its own operational scenario copied from the base case's.
2. It sets the setpoints:
   - P at the CP with the power-frequency controller: `ElmSecctrl.psetp`;
   - Q at the CP with the station controller: `ElmStactrl.qsetp`;
   - U at the CP by adjusting the external grid voltage setpoint until the CP busbar is on target (±0.001 pu).
3. It runs the base case's load flow command (ComLdf).
4. **Maximum P search.** This only runs in cases whose footnote allows a P reduction.
   - If the case fails at its P (Q not reached, or a generating unit above 100 % loading), the script bisects between the lowest allowed P and the case P.
   - The lowest allowed P is 0.93 for footnote 1, 0.80 for footnote 3, and `p_search_min` for footnote 2, which has no fixed limit.
   - The case is left at the highest P that passes.
5. It records:
   - at the CP: U, P and Q (export positive; a load-oriented CP breaker is detected and flipped);
   - for the generating units: maximum loading, and minimum and maximum terminal voltage;
   - the transformer tap positions (two- and three-winding);
   - the P and Q of the most loaded inverter, for the inverter P-Q diagram.

Once per run it also reads the plant data into the manifest (`model`): inverters (number, type,
rating, voltage, rated current), transformers (type, rating) and cables (LV and MV/HV, number and
length), plus the base case taps.

Output: `<root>\EON Reactive Power\<EON run>\eon_cases.csv` and `eon_manifest.json`.

## Load flow settings in the base case

Set these in the base case's ComLdf before you run the script:

- **Active Power Control: According to Secondary Control.** Without it the power-frequency
  controller does not act in the load flow (PF TechRef, Power Frequency Controller, §1). eon_2 flags
  any case where P at the CP misses the setpoint.
- **Consider reactive power limits**, so the units' Q capability (basic data / load flow tab)
  limits the result.
- **Automatic tap adjustment** of the transformers (OLTC).
- The station controller in **Q control** at the CP.

## eon_2 (the check)

Run it from PowerFactory (ComPython, no settings), or from the command line:
`python eon_2_reactive_power_check.py [<run folder>] [--out <xlsx>]`.

It writes `<root>\EON Results\<EON run>\eon_reactive_power.xlsx`: Summary first (fails in red),
then Cases discharging, Points discharging, Cases charging, Points charging (ESM), Sweeps,
Pmax search and info.

The case table has a **Limiting quantity** column: the inverter quantity closest to its limit and
its margin, e.g. "Umax, margin 0.0005 pu (sets Pmax)". Where a footnote allowed a P reduction it
gives the P reached instead, because those cases run at their limit by design.

Pass criteria for each case:

| Check | Criterion |
|---|---|
| Load flow | Converged. |
| U | On target. |
| P | As required (±0.1 % Pmax), or reduced within the footnote's allowance. |
| Q | One-sided at solver accuracy (`q_tol_mvar`, 0.01 Mvar): max lagging Q ≥ Qreq - 0.01, max leading Q ≤ -Qreq + 0.01, zero \|Q\| ≤ 0.01. Case 5: \|Q\| ≤ 10 % Pmax. Case 11: Q ≥ 20 % Pmax - 0.01. |
| Inverters | Umin / Umax within `inverter_u_range_pu`, Imax ≤ `inverter_imax_pu`, S ≤ `inverter_smax_pu` of the model rating (Table 4-1 "at inverter"). The current is `m:I:bus1` / Ir with Ir = Sr / (√3 × Un) (Sr = `sgn` × `ngnum`, Un = terminal nominal voltage), else S / U. It is not `c:loading`, which for a static generator is the apparent power loading: below 1.0 pu terminal voltage the current is higher than S. |

Each case also shows the **binding limit**: the inverter limit (U high, U low, I or S) with the
smallest margin, and that margin in pu. The info sheet states the tolerances, the voltage
precision, where the inverter voltage is read and the case 5 basis.

The tolerances are project values in `eon_config.yaml`.

## eon_4 (report figures)

Run it from PowerFactory (ComPython, no settings) or `python eon_4_capability_figures.py [<run folder>]`.
It writes `<root>\EON Results\<EON run>\Report figures\`:

| File | Use |
|---|---|
| `fig_uq_overview.png` | Main report: U-Q/Pmax at maximum capacity. Requirement (grey), every case (numbered dot), plant capability (blue line), the case that limits Pmax (orange ring). |
| `fig_pq_overview.png` | Main report: P-Q/Pmax at U = 1.0 pu, cases 1-5 and Points 1-4. |
| `uq_pq_<mode>.png` | Main report: U-Q/Pmax (top) and P-Q/Pmax (bottom) at the CP, all cases and points, lid 3 and lid 7 lines dashed, axes in p.u. |
| `conv_IS_<mode>.png` | Main report: highest converter current and apparent power per case against the 1.00 p.u. limit. |
| `conv_V_<mode>.png` | Main report: converter terminal voltage per case (lowest to highest) against the 0.90 and 1.10 p.u. limits. |
| `fig_inverter_pq.png` | Main report: the most loaded inverter in each case on the inverter P-Q diagram (datasheet curve from `inverter_pq_curve`, else the S circle). Cases at the same point share one label. |
| `*_charging.png` | The overview and P-Q figures for charging mode (negative P), when charging was run. |
| `case_<id>.png` | Appendix, four per page: one case with the required Q (diamond), the result (dot) and the capability at that point (blue bar). |
| `captions.txt` | One caption per figure, e.g. "Case 7: U 1.10 pu, P 100 %, Q 0. Fulfilled; limiting: inverter Umax, margin 0.0005 pu. This case limits Pmax." |

The figures have no title: the figure number and caption go in the report. The overviews are 16 cm
wide and the case plots 8 cm, with 8-9 pt text.

- **Capability line:** run eon_1 with `sweeps: true`. On the U-Q sweep, where full P falls short of
  the required Q and a footnote allows it, P is reduced as in the cases, so the line shows the
  allowed operation.
- **Capability bars:** run eon_1 with `case_capability: true`.
- **Inverter capability (red line)** in the P-Q overview only: all inverters together at
  their terminals, scaled to the CP axes with installed MVA / Pmax (installed MVA from the plant
  data of eon_1, else `plant.installed_mw`). From `inverter_pq_curve` (datasheet), else the S
  circle. The gap to the blue plant capability is the reactive power consumption and losses of
  the cables and transformers. The U-Q overview has no red line.
- Without these options, the figures show the requirement and the results only.
- **Switching the lines on or off:** `figures` in `eon_config.yaml` (`plant_capability`, `inverter_capability`, `case_capability`, all `true` by default). eon_4 reads them when it runs, so switch one and run eon_4 again; no new eon_1 run is needed. The captions follow.

## eon_3 (element loading)

Run it from PowerFactory (ComPython, no settings) after eon_1. For every study case of the newest
`EON_<timestamp>` run (or `element_check.study_folder`), it runs the case's load flow and reads the
loading of every in-service element. The scratch cases (Pmax search, checks, sweeps) are skipped.

It writes `<root>\EON Results\<EON run>\eon_element_loading.csv`:
- one row per element, grouped (transformers, lines and cables, generating units, reactive power
  compensation) and sorted by name;
- one column per case with the loading in % ("07", "P1", charging "07 ch"), and the maximum over all cases.

The output window gives the highest loading per case and the number of elements at or above 80 %.

## eon_5 (report tables and draft text)

Run it from PowerFactory (ComPython, no settings) or `python eon_5_report_tables.py [<run folder>]`.
It writes `<root>\EON Results\<EON run>\Report tables\`, laid out as in the report so the CSVs can
be pasted into Word:

| File | Content |
|---|---|
| `table_1_cases.csv` | One table: cases 00-13 and Points 1-6 in pu / % of Pmax: voltage, P (with footnote), Q, remark. |
| `table_2_results_cp_<mode>.csv` | Per mode (discharging, charging): target and simulated U (kV), P and Q at the CP. Where a footnote allows a reduction the target P is the range, e.g. "176.3 to 189.6 ¹⁾"; covered points say "Covered by case n". |
| `table_3_results_converters_<mode>.csv` | Per mode, at the converter terminals: max / min voltage (pu), max current (A), and P, Q, S of the most loaded unit. |
| `table_4_taps.csv` | Tap position of every transformer per case (columns "07", "P1", "07 ch"). |
| `table_5_plant_data.csv` | Plant data for the model description: module, grid code, operating modes, inverters, transformers, cables, limits. |
| `table_6_loading_transformers_<mode>.csv` | Per mode: highest loading per transformer type per case (from eon_3). |
| `table_7_loading_cables_<mode>.csv` | Per mode: highest loading per cable type per case (from eon_3). |
| `notes.txt` | Footnotes, operating modes, inverter limits (pu and V / A) and the loading assumptions to put under the tables. |
| `draft_text.txt` | Executive summary, chapter 4 notes per mode and conclusion (in the Calypso form): compliance at Pmax, P reductions, inverter voltage / current / S extremes and the smallest margin, taps (OLTC range, fixed positions), elements above 100 % loading (from eon_3). Check and edit before use. |

## eon_6 (load flow plots)

Run it from PowerFactory with the graphics window open. Set up the single line diagram once as it
should appear in the report (result boxes, colouring by loading, zoom), and name it in
`report.sld_diagram` (null = the first diagram). For each case of the newest run (or
`element_check.study_folder`) it activates the case, opens the diagram, runs the load flow and
exports it to `<root>\EON Results\<EON run>\Load flow plots\lf_<mode>_<case>.png` (format:
`report.sld_format`), with `captions.txt`. Export uses `ComWr.ExportGraphicTab`; on versions
without it, the open graphic is written as WMF.

## Tests

`python -m pytest EON/tests -q`. A fake plant with a converter current limit checks:
- the voltage iteration;
- the maximum-P search;
- the evaluation.
