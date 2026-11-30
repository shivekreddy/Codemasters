# EON studies: reactive power capability

Load flow studies for the EON phase, before the dynamic studies in `Working Scripts`.
The folder is self-contained, with its own config, requirements file and helper module.
It doesn't use `Working Scripts\gcc_common.py`.

Basis: NBNL "RfG compliance verification Power generating modules type B, C and D" v2.0,
§4.2.8 *Reactive power capability simulations*, and Netcode elektriciteit Art. 3.19 sub 1-9
(PPM). Footnotes come from Art. 3.19 sub 3 and 7 and Art. 3.15 sub 9a.

## Files

```
EON\
  eon_config.yaml                      project: plant, elements, folders, study settings
  netherlands_RfG_reactive_power.yaml  requirements: case tables, U-Q / P-Q profiles, footnotes
  eon_common.py                        helpers (config, requirements, case list, folders)
  eon_1_reactive_power_cases.py        PowerFactory: create the cases, run the load flows, export
  eon_2_reactive_power_check.py        evaluation: Excel workbook, U-Q and P-Q diagrams, pass/fail
  tests\test_eon.py                    tests (no PowerFactory needed)
```

Copy the whole `EON` folder to the project. Leave `plant.pmax_mw` at null to determine Pmax. Both scripts read `eon_config.yaml` from their own folder.

## Cases

| Group | Cases | Purpose |
|---|---|---|
| RfG cases | 13 for a PPM type B, C, D < 300 kV (12 for a PPM type D ≥ 300 kV) | The case table of §4.2.8 "Additional simulations for PPM and OPPM". |
| Six-point | Low / medium / high P × max leading / lagging | The §4.2.8 procedure. Set the P values to the site test points (`six_point_p`). |
| Sweeps | P-Q at 1.0 pu, U-Q at Pmax | Information only, for the diagrams. Q is requested beyond the requirement, so the plant delivers its limit. |

- Q sign: positive is lagging (supplied), negative is leading (absorbed), as in the compliance document.
- "Max lagging / leading" is the required Q/Pmax: the smaller of the U-Q/Pmax profile (sub 1, 2) and the P-Q/Pmax profile (sub 5, 6). At 15 % P, for example, this is 0.2475.

## Step 1: Pmax (maximum capacity at the POC)

With `plant.pmax_mw: null`, eon_1 **finds Pmax**: the highest Pmax at which every RfG case passes.
P and the Q requirement (Q/Pmax 0.33) both scale with Pmax, so it bisects over Pmax. At each Pmax
it tries, it runs all RfG cases. A case passes when:

- the P asked is delivered (or reduced within the footnote's allowance);
- the required Q is reached;
- the POC voltage is on target;
- no generating unit is above `loading_max_pct`.

Search settings:

- **Bracket.** The upper end is `pmax_search.max_mw`; null uses the sum of the in-service unit ratings (sgn × ngnum). The lower end is `pmax_search.min_mw`; null uses half the upper end.
- **Step.** The search stops at `tol_mw`.
- **Where it runs.** In a scratch case, "EON Pmax search".

The result is printed with the **limiting case**: the first case that fails just above Pmax.
The workbook shows it too, plus a "Pmax search" sheet listing every Pmax tried. With a value in
`pmax_mw`, that value is used and checked.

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
   - the transformer tap positions.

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

It writes `<root>\EON Results\<EON run>\eon_reactive_power.xlsx`:
- Summary first, with fails in red.
- RfG cases, Six-point, Sweeps, Diagrams (U-Q/Pmax and P-Q/Pmax with the required profiles) and info.

Pass criteria for each case:

| Check | Criterion |
|---|---|
| Load flow | Converged. |
| U | On target. |
| P | As required (±0.5 % Pmax), or reduced within the footnote's allowance. |
| Q | Within the requirement (±1 % Pmax). Case 5: \|Q\| ≤ 10 % Pmax. Case 11: Q ≥ 20 % Pmax. |
| Unit loading | No generating unit above `loading_max_pct`. |

Terminal voltages outside `unit_u_range_pu` are flagged, not failed. The tolerances are project
values in `eon_config.yaml`.

## Tests

`python -m pytest EON/tests -q`. A fake plant with a converter current limit checks:
- the voltage iteration;
- the maximum-P search;
- the evaluation.
