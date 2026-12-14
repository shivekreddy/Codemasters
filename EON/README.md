# EON studies: reactive power capability

Load flow studies of the reactive power capability of an electricity storage module (ESM) or
power park module (PPM) type B, C or D in the Netherlands, run in PowerFactory. The folder is
self-contained (own config, requirements file and helper module) and works for any plant: only
the plant data and the object names change.

## Basis

- NBNL "RfG compliance verification, Power generating modules type B, C and D" (PGMCVD) v2.0,
  §4.2.8 *Reactive power capability simulations*: the case table, the footnotes and the
  six-point procedure.
- NBNL ESMCVD 2.0 for an ESM: Table 1 applies §4.2.8 to ESM type B, C and D, and §4.1 makes the
  requirements apply in generation **and** consumption mode. The cases are therefore run
  discharging and charging, with the same Q requirement and footnotes at P = -P.
- Netcode elektriciteit Art. 3.19 (Systeemcode 2026 Art. 3.17) for the profiles:
  - U-Q/Pmax (lid 1-4), < 300 kV: supply 0.33 from 0.90 to 1.05 pu, falling to 0 at 1.10 pu;
    absorb 0 at 0.90 pu, rising to 0.33 at 0.95 pu, 0.33 up to 1.10 pu;
  - P-Q/Pmax (lid 5-8): 0.33 from P 0.2 to 1.0, linear from 0 at P 0 to 0.33 at P 0.2.
- Art. 3.30 for type D at 300 kV or above: supply 0.33 from 0.90 to 1.00 pu, falling to 0 at
  1.05 pu; absorb 0 at 0.90 pu, 0.33 from 0.95 to 1.05 pu. The 12-case table is used.
- Footnotes (NBNL case table):
  - **1**, Art. 3.19 lid 7 (cases 1, 2, 6, 8): P may be reduced to 93 % in favour of Q;
  - **2**, Art. 3.19 lid 3 (cases 9-12): P may be reduced in favour of Q below 0.95 pu;
  - **3**, Art. 3.15 lid 9a (case 13): P down to 80 % for 20 min. This applies only to
    connections **below 110 kV**, so at 110 kV and above case 13 keeps P at 100 %.

All requirement values sit in `netherlands_RfG_reactive_power.yaml`. The case table is chosen
from `plant.cp_voltage_kv` (below or at/above 300 kV).

## Quick start

1. **Copy the whole `EON` folder** to the project. All files must come from the same version.
2. **Fill in `eon_config.yaml`.** It has four short sections:

   | Section | What to fill in |
   |---|---|
   | `project` | name, number (for the report) |
   | `plant` | `cp_voltage_kv`; `pmax_mw` (null: determined); `installed_mw` (null: sum of the converter ratings); converter limits from the datasheet: `converter_u_range_pu`, `converter_imax_pu`, and optionally `converter_ir_a` to check the model |
   | `elements` | exact PowerFactory names: `base_case`, `cp_busbar` (ElmTerm), `cp_breaker` (ElmCoup), `cp_source` (ElmVac or ElmXnet), `station_ctrl` (ElmStactrl), `pfc_ctrl` (ElmSecctrl) |
   | `paths` | `root`: the output folder |

3. **Set up the base case** as the plant is operated (see "Load flow settings in the base case"):
   - load flow: "Active Power Control: **According to Secondary Control**", "Consider reactive
     power limits" and, with an OLTC, "Automatic tap adjustment of transformers";
   - the OLTC in automatic voltage control; fixed taps at their operating position.
   The scripts do not change taps or controllers; they record the tap positions per case.
4. **Run `eon_1_reactive_power_cases.py`** from PowerFactory, with the graphics window open.
   It checks the model, finds Pmax, runs every case and point (discharging and charging) and
   then runs eon_2, eon_4 and eon_6 itself. Read the SUMMARY at the end of the output window.
5. Optionally run **eon_3** (element loading) and **eon_5** (report tables and draft text).

The checks at the start stop the run with the reason when something is wrong: an object not
found, P at the CP not following the setpoint, unreadable converter results, the converter rated
current not equal to `converter_ir_a`, or converter terminals already outside their band at
CP 1.10 / 0.85 pu with no load (taps / OLTC). The station controller's Q sign is detected.

## What is run and how a case passes

- **Cases 00-13** (reference case 00 plus the NBNL table; 00-12 at 300 kV or above).
- **Points 1-4** of the six-point procedure: P 10 % and 30 %, each at maximum leading and
  lagging; Points 5 and 6 (high P) are covered by cases 1 and 2. Q is requested at ±0.33 Pmax
  (the NBNL simulation table) and a point passes when it reaches the profile value at its P
  (0.165 at P 10 %, 0.33 at P 30 %).
- **Charging** (ESM): every case and point again at P = -P.

A case passes when Q at the CP meets the requirement **and** every converter stays within its
terminal voltage band and current limit. Where a footnote allows it, P is reduced only as far as
needed, and only for the converter **current** limit (a voltage limit is a fail, not a reason to
reduce P). Case 11 is run at the highest lagging Q at full P and passes at 0.20 Pmax or more;
P is reduced only if Q is below 0.20 Pmax.

**Pmax** (with `pmax_mw: null`) is the highest value, on a 0.1 MW grid rounded down, at which
every discharging case and point passes. A second search **without any P reduction** is reported
as information (`pmax_no_reduction`). Reason: Art. 3.30 lid 5 permits the deviations of
Art. 3.19 lid 3 and 7 for a power park module connected at 110 kV or higher via a transformer
with an on-load tap changer only during the tap changer's control action. The lid sits in the
type D ≥ 300 kV article and the NBNL document does not say how far it reaches below 300 kV, so
agree with the network operator which Pmax is reported.

## Output

In `<root>\EON Results\<EON run>\`:
- `results.json` and `results.xlsx`: Pmax, limiting case, the no-reduction Pmax, per case and
  mode the CP values (U, P, Q, P %, Q required, reduced, pass), the converter values (Vmax, Vmin,
  I, P, Q, S), the highest loading per transformer type (`tx`) and per cable type (`cab`, from
  PowerFactory's `c:loading`; the converters' LV cables below 1 kV left out), the model checks
  and the warnings;
- `eon_reactive_power.xlsx`: the full workbook (Table 4-1 layout, Pmax search);
- `Report figures\`: U-Q / P-Q overviews, converter current and voltage per case, one plot per
  case, captions;
- `Load flow plots\`: the single line diagram with results per case (eon_6).

The raw load flow results are in `<root>\EON Reactive Power\<EON run>\` (`eon_cases.csv`,
`eon_manifest.json`).

## Advanced settings

Everything not in `eon_config.yaml` is fixed in `eon_common.DEFAULTS` and follows the NBNL
document. To change a value for one project, add the key under the same section in
`eon_config.yaml`; it overrides the default. Normally none of these is needed.

| Section.key | Default | Meaning |
|---|---|---|
| `plant.module` / `module_type` | `esm` / `D` | `ppm` for a power park module (no charging cases) |
| `plant.contracted_pmax_mw` | null | the result is compared with it |
| `plant.converter_smax_pu` | 1.0 | apparent power limit of the converters |
| `elements.inverters` | null | name patterns of the converters to check (null: all) |
| `elements.tap_positions` | `{}` | taps written per case, e.g. `{"*MVPS*": "+2"}` (relative to neutral) |
| `pmax_search.resolution_mw` | 0.1 | Pmax grid, rounded down |
| `pmax_search.max_mw` | null | upper bound (null: `installed_mw`) |
| `pmax_search.no_reduction_sensitivity` | true | the Pmax search without P reduction |
| `reactive_power.charging` | null | null: on for an ESM |
| `reactive_power.footnote_095` | null | `"1"`: cases 9 and 10 (0.95 pu) use footnote 1 (floor 0.93) instead of 2 |
| `reactive_power.six_point_p` | `[0.10, 0.30, null]` | P of Points 1-2, 3-4, 5-6 (null: covered by cases 1, 2) |
| `reactive_power.six_point_q` | 0.33 | Q requested at the points |
| `reactive_power.case_11_method` | `max_q` | `null`: case 11 at the profile Q like the other cases |
| `reactive_power.reduce_p_for_current_only` | true | false: P also reduced for a voltage limit |
| `reactive_power.p_search_min` | 0.50 | lowest P tried for footnote 2 (warning when reached) |
| `reactive_power.inverter_u_busbars` | null | check the voltage at these busbars instead of the converter terminals |
| `reactive_power.inverter_pq_curve` | null | datasheet P-Q curve for the converter figure |
| `reactive_power.sweeps` / `case_capability` | false | capability lines / bars in the figures (extra load flows) |
| `study.full` / `lf_plots` | true / true | eon_1 runs eon_2, eon_4 (and eon_6) at the end |
| `report.sld_diagram` | null | name of the single line diagram for eon_6 |

Keys of earlier versions (`poc_voltage_kv`, `poc_busbar`, `poc_breaker`, `external_grid`, and
the full `reactive_power` section) are still read.

## Files

```
EON\
  eon_config.yaml                      project: plant data, PowerFactory names, output folder
  netherlands_RfG_reactive_power.yaml  requirements: case tables, U-Q / P-Q profiles, footnotes
  eon_common.py                        helpers and DEFAULTS (config, requirements, case list)
  eon_1_reactive_power_cases.py        PowerFactory: checks, Pmax, cases, then eon_2 / 4 / 6
  eon_2_reactive_power_check.py        evaluation: results.json, workbooks, summary
  eon_3_element_loading.py             element loading per study case (CSV)
  eon_4_capability_figures.py          report figures and captions
  eon_5_report_tables.py               report tables (CSV) and draft summary text
  eon_6_sld_export.py                  PowerFactory: load flow plot per case
  tests\test_eon.py                    tests (no PowerFactory needed)
```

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
- the CP voltage (Ucp), through the CP source (ElmVac or ElmXnet).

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

**Footnotes.** The footnotes come from the NBNL case table in the requirements file (cases 9
and 10 at 0.95 pu: footnote 2). With `footnote_095: "1"` cases 9 and 10 use footnote 1 instead
(floor 0.93). P is reduced only as far as needed;
table 2 shows the allowed range, e.g. "176.3 to 189.6 ¹⁾".
With `case_capability: true`, each case also records the Q range reachable at its
voltage and P with every inverter limit held (about 16 extra load flows per case), shown
as the capability bar in the case plots.

Transformer taps and the OLTC work as set in the base case (optionally written per case from
`elements.tap_positions`). Before any case, a check at CP 1.10 / 0.85 pu with almost no P stops
the run if the converter terminals are already outside their band, because no Pmax can pass then.

Units are read from PowerFactory (`GetAttributeUnit`), so projects set to kW / kvar / kVA work too.

## Step 1: Pmax (maximum capacity at the CP)

With `plant.pmax_mw: null`, eon_1 **finds Pmax**: the highest Pmax at which every RfG case
fulfils the requirement. This is the dispatch raised until a limit is reached; at Ridderkerk that
was the inverter terminal voltage in case 7 (1.10 pu), giving 0.95 MW with 2.99 MW installed.

P and the Q requirement both scale with Pmax, so the script bisects:

- **Upper end:** `pmax_search.max_mw`, else `plant.installed_mw`, else the sum of the inverter ratings in the model.
- **Lower end:** `pmax_search.min_mw`, else 5 % of the upper end, halved while it fails.
- **Step:** `resolution_mw` (0.1 MW grid, rounded down). The bracket (last pass, first fail) is reported and the last pass is Pmax.
- **Scan above the result:** bisection assumes every Pmax below the limit passes. With tap steps
  (OLTC) or a load flow that just misses, a Pmax can fail while a higher one passes (e.g. 408.0 MW
  fails, 409.0 MW passes), and bisection then stops too low. After the bisection the script tries
  Pmax + `scan_step_mw` up to + `scan_above_mw` (default 0.1 MW steps up to 0.5 MW); a higher pass
  is kept on the grid. Failing values below the result are printed and noted in the workbook.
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
   - U at the CP by adjusting the voltage setpoint of the CP source (ElmVac or ElmXnet, `usetp`) until the CP busbar is on target (±0.001 pu).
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
