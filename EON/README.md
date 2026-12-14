# EON studies: reactive power capability

Load flow studies for the EON phase, before the dynamic studies in `Working Scripts`.
The folder is self-contained, with its own config, requirements file and helper module.
It doesn't use `Working Scripts\gcc_common.py`.

Basis: NBNL "RfG compliance verification Power generating modules type B, C and D" v2.0,
§4.2.8 *Reactive power capability simulations*, and Netcode elektriciteit Art. 3.19 sub 1-9
(PPM). Footnotes come from Art. 3.19 sub 3 and 7 and Art. 3.15 sub 9a.

## Electricity storage module (ESM) type D

Set `plant.module: "esm"` (the default in `eon_config.yaml`). Basis: NBNL "Electricity Storage
Modules compliance verification" (ESMCVD) v2.0.

- **Requirements:** an N-ESM (converter connected) meets the requirements of a power park
  module (ESMCVD §3.1). §4.2.8 applies to ESM type B, C and D (ESMCVD Table 1), so the PPM
  profiles and case tables are used.
- **ESM type:** set by the maximum capacity only: type D at Pmax ≥ 60 MW (ESMCVD §3.1,
  Figure 1.1). The PGM rule "type D when connected at 110 kV or above" does not apply to an
  ESM. eon_1 prints the type from the Pmax of the run and warns if it is not D, and the tables
  and draft text state the type by Pmax, never by voltage.
- **Charging:** the requirements apply in generation and in consumption mode (ESMCVD §4.1).
  Every case and point is therefore run a second time charging:
  - P = -P, with the same U, Q requirement and footnote (ids `C07-CH`, study cases `EON CH ...`);
  - a footnote reduction lowers |P|, e.g. to -94.4 % (footnote 1: not below -93 %);
  - before the cases, eon_1 checks that P at the POC follows a negative setpoint, and stops if
    the storage units cannot take negative P;
  - Pmax is searched on the **discharging** cases only; the charging cases are run at that
    Pmax and reported (pass or fail);
  - set `reactive_power.charging: false` to switch this off.
- **Output:** eon_2 lists both modes in one workbook. eon_4 and eon_5 write the discharging
  figures and tables as before, and the charging ones to a `Charging` subfolder:
  - figures show |P| and say "charging" in the captions;
  - tables keep P negative.
- **Footnote 3** (Art. 3.15 sub 9a, P down to 80 % at 0.85-0.90 pu) applies only to a
  connection **below 110 kV**. This also holds for an ESM (ESMCVD §3.6). At 110 kV or above,
  case 13 keeps P at 100 %.
- **Connection at 300 kV or above:** the 12-case table with the Art. 3.30 U-Q profile (supply
  0.33 from 0.90 to 1.00 pu, falling to 0 at 1.05 pu; absorb 0.33 from 0.95 to 1.05 pu).

## Checklist for a new plant

1. **Copy the whole `EON` folder** to the project: the six `eon_*` scripts, `eon_common.py`,
   `eon_config.yaml` and `netherlands_RfG_reactive_power.yaml`. All files must come from the
   same version.
2. **`eon_config.yaml`**
   - **Plant data:**
     - `plant.poc_voltage_kv` and `plant.module_type`;
     - `plant.installed_mw`, the upper end of the Pmax search;
     - `plant.pmax_mw: null`, so Pmax is determined;
     - `plant.contracted_pmax_mw`, the contracted Pmax to compare with (or null).
   - **Element names:** `poc_busbar` (PCC), `poc_breaker`, `external_grid`, `station_ctrl`, `pfc_ctrl`, `base_case`.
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
   - whether P at the PCC follows the setpoint;
   - the inverter terminal voltage at PCC 1.10 and 0.85 pu with no load.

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
   - the PCC busbar.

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

## Cases

| Group | Cases | Purpose |
|---|---|---|
| RfG cases | 13 for a PPM type B, C, D < 300 kV (12 for a PPM type D ≥ 300 kV) | The case table of §4.2.8 "Additional simulations for PPM and OPPM". |
| Points 1-4 | P 0.10 and 0.30 × Q ±0.33 (ids P1-P4) | The §4.2.8 six-point procedure (`six_point_p: [0.10, 0.30, null]`, `six_point_q: 0.33`). Points 5 and 6 (high P) are covered by cases 1 and 2. |
| Sweeps | P-Q at 1.0 pu, U-Q at Pmax | The capability line in the report figures: per point, the highest Q in each direction with every inverter limit held (bisection on the Q requested, up to `sweep_q_request`). |

- Q sign: positive is lagging (supplied), negative is leading (absorbed), as in the compliance document.
- "Max lagging / leading" is the required Q/Pmax: the smaller of the U-Q/Pmax profile (sub 1, 2) and the P-Q/Pmax profile (sub 5, 6). At 15 % P, for example, this is 0.2475.

## Method (as the DNV reactive power capability memos, e.g. Ridderkerk PV Rev D)

Per case, the script sets:
- the setpoints of the P and Q controllers at the PCC (Pinv, Qinv);
- the PCC voltage (Upcc), through the external grid.

The results recorded are:
- at the PCC: P and Q, in MW / Mvar and in pu of Pmax;
- at the inverters: the lowest and highest terminal voltage (Umin, Umax) and the highest current (Imax).

A case **fulfils the requirement** when:
- the PCC values meet the RfG requirement; **and**
- every inverter stays within its terminal voltage band (`inverter_u_range_pu`, e.g. 0.85-1.10 pu for the SUN2000-115KTL) and current limit (`inverter_imax_pu`).

The cases are:
- the reference case 00 (U 1.0, P 100 %, Q 0; id C00);
- the RfG case table;
- case 13 once, at Q = 0: it has no reactive power requirement (`split_case_13: false`; the
  old 13B at maximum lagging Q must not be used, it could set Pmax);
- cases 9 and 10 (0.95 pu) on footnote 1 (`footnote_095: "1"`): P may be reduced down to
  93 % Pmax only, not as far as technically necessary (footnote 2). Below 93 % the case fails,
  so it can set Pmax;
- case 11 (0.90 pu) at 100 % P (`case11_full_p: true`): no P reduction; the lagging Q is raised
  as far as it goes without a limit (up to the profile, 0.33 Pmax) and the case passes when that
  Q is at least 0.20 Pmax. If Q at 100 % P stays below 0.20 Pmax, footnote 2 applies: |P| is
  reduced (no floor; a warning below 0.50 Pmax) until Q = 0.20 Pmax is delivered with every
  converter at S and I <= 1.0 pu, and the case passes with P reported as reduced under
  footnote 2. Both modes. Case 11 therefore does not set Pmax.

Points 1-4 and the capability sweeps can be switched off (`six_point`, `sweeps`). Points 1-4
are not part of the Pmax search; they run at the Pmax found.

eon_2 also writes `results.json` next to the workbook: Pmax, the limiting case, whether every
case and point passes, and per mode (`dis`, `chg`) and case (`00`-`13`, `P1`-`P4`) the values at
the connection point (U, U_kV, P, Q, P_pct, Q_pct, Qreq, reduced, pass) and at the converters
(Vmax, Vmin, I, S).
With `case_capability: true`, each case also records the Q range reachable at its
voltage and P with every inverter limit held (about 16 extra load flows per case), shown
as the capability bar in the case plots.

Transformer taps are used as set in the base case, or set per case from `elements.tap_positions`, absolute or relative to neutral, e.g. `{"*2.5 MVA Tx": "+2"}`. Before any case, a check at PCC 1.10 / 0.85 pu with almost no P stops the run if the inverter terminals are already outside their band, because no Pmax can pass then. Set them there, for example +2 steps when the
LV terminal voltages are too high at nominal tap.

Units are read from PowerFactory (`GetAttributeUnit`), so projects set to kW / kvar / kVA work too.

## Step 1: Pmax (maximum capacity at the POC)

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

The search runs in a scratch case, "EON Pmax search". The reference case 00, Points 1-4 and the charging cases are not part of the search.

The search result is rounded **down** to `pmax_search.round_down_mw` (0.1 MW: 229.892 becomes
229.8) and every case is run at that value, so the tables, the report and `results.json` all
use the reported Pmax. The unrounded result is kept as `pmax_searched_mw` in `results.json`.

The result is printed with the **limiting case and limit**, for example
`C07 (U 1.100, P 100 %, zero): inverter Umax 1.101 pu > 1.1`. The workbook shows it too, plus a
"Pmax search" sheet listing every Pmax tried. With `contracted_pmax_mw` set, the result says
whether it is met. Below 50 % of the upper end, the result is labelled **voltage-limited**: check
the taps and where the inverter voltage is read. With a value in `pmax_mw`, that value is used and
checked.

## Step 2: what eon_1 does per case (at that Pmax)

1. It copies the base case into `Study Cases\EON_<timestamp>\`, with its own operational scenario copied from the base case's.
2. It sets the setpoints:
   - P at the POC with the power-frequency controller: `ElmSecctrl.psetp`;
   - Q at the POC with the station controller: `ElmStactrl.qsetp`;
   - U at the POC by adjusting the external grid voltage setpoint until the POC busbar is on target (±0.001 pu).
3. It runs the base case's load flow command (ComLdf).
4. **Maximum P search.** This only runs in cases whose footnote allows a P reduction.
   - If the case fails at its P (Q not reached, or a generating unit above 100 % loading), the script bisects between the lowest allowed P and the case P.
   - The lowest allowed P is 0.93 for footnote 1, 0.80 for footnote 3, and `p_search_min` for footnote 2, which has no fixed limit.
   - The case is left at the highest P that passes.
5. It records:
   - at the POC: U, P and Q (export positive; a load-oriented POC breaker is detected and flipped);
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
  any case where P at the POC misses the setpoint.
- **Consider reactive power limits**, so the units' Q capability (basic data / load flow tab)
  limits the result.
- **Automatic tap adjustment** of the transformers (OLTC).
- The station controller in **Q control** at the POC.

## eon_2 (the check)

Run it from PowerFactory (ComPython, no settings), or from the command line:
`python eon_2_reactive_power_check.py [<run folder>] [--out <xlsx>]`.

It writes `<root>\EON Results\<EON run>\eon_reactive_power.xlsx`: Summary first (fails in red),
then RfG cases, Six-point, Sweeps, Pmax search and info.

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
| `fig_pq_overview.png` | Main report: P-Q/Pmax at U = 1.0 pu, cases 1-5. |
| `fig_inverter_limits.png` | Main report: inverter terminal voltage per case (lowest to highest over all inverters) in the allowed band, and the highest current and apparent power per case against the limit. |
| `fig_inverter_pq.png` | Main report: the most loaded inverter in each case on the inverter P-Q diagram (datasheet curve from `inverter_pq_curve`, else the S circle). Cases at the same point share one label. |
| `case_<id>.png` | Appendix, four per page: one case with the required Q (diamond), the result (dot) and the capability at that point (blue bar). |
| `captions.txt` | One caption per figure, e.g. "Case 7: U 1.10 pu, P 100 %, Q 0. Fulfilled; limiting: inverter Umax, margin 0.0005 pu. This case limits Pmax." |

The figures have no title: the figure number and caption go in the report. The overviews are 16 cm
wide and the case plots 8 cm, with 8-9 pt text.

- **Capability line:** run eon_1 with `sweeps: true`. On the U-Q sweep, where full P falls short of
  the required Q and a footnote allows it, P is reduced as in the cases, so the line shows the
  allowed operation.
- **Capability bars:** run eon_1 with `case_capability: true`.
- **Inverter capability (red line)** in the P-Q overview only: all inverters together at
  their terminals, scaled to the POC axes with installed MVA / Pmax (installed MVA from the plant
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
- one column per case with the loading in %, and the maximum over all cases.

The output window gives the highest loading per case and the number of elements at or above 80 %.

## eon_5 (report tables and draft text)

Run it from PowerFactory (ComPython, no settings) or `python eon_5_report_tables.py [<run folder>]`.
It writes `<root>\EON Results\<EON run>\Report tables\`, laid out as in the report so the CSVs can
be pasted into Word:

| File | Content |
|---|---|
| `table_1_scenarios.csv` | Cases in % of Pmax: voltage, P (with footnote), Q, remark. |
| `table_2_targets.csv` | The same in MW / Mvar at this Pmax. |
| `table_3_results_poc.csv` | Target and simulated U (kV), P and Q at the POC; reduced P marked with its footnote, e.g. 62.03 ¹⁾. |
| `table_4_results_inverters.csv` | At the inverter terminals: max / min voltage (V), max current (A), max apparent power (MVA), and the same in pu. V, A and MVA only when every inverter has the same rating. |
| `table_5_taps.csv` | Tap position of every transformer per case. |
| `table_6_plant_data.csv` | Plant data for the model description: inverters, transformers, cables, limits, requirements. |
| `notes.txt` | Footnotes and inverter limits (pu and V / A) to put under the tables. |
| `draft_text.txt` | Draft summary / conclusion: compliance at Pmax, P reductions, inverter voltage / current / S extremes and the smallest margin, taps (OLTC range, fixed positions), elements above 100 % loading (from eon_3). Check and edit before use. |

## eon_6 (single line diagrams)

Run it from PowerFactory with the graphics window open. Set up the single line diagram once as it
should appear in the report (result boxes, colouring by loading, zoom), and name it in
`report.sld_diagram` (null = the first diagram). For each case of the newest run (or
`element_check.study_folder`) it activates the case, opens the diagram, runs the load flow and
exports it to `<root>\EON Results\<EON run>\Single line diagrams\sld_<case>.png` (format:
`report.sld_format`), with `captions.txt`. Export uses `ComWr.ExportGraphicTab`; on versions
without it, the open graphic is written as WMF.

## Tests

`python -m pytest EON/tests -q`. A fake plant with a converter current limit checks:
- the voltage iteration;
- the maximum-P search;
- the evaluation.
