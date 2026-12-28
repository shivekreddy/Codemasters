# TenneT plot and results specification (dynamic studies)

Source: TenneT TSO B.V., "Assessment and Reporting Guidelines for Dynamic Simulations", version 1.1,
1 October 2024 (44 pages). Table and figure numbers below refer to that document.

Use this file as the reference when writing or checking plot code. If it disagrees with the PDF, the
PDF wins. Section 6 lists places where the PDF contradicts itself and the reading to use.

Status words:

- **REQUIRED**: stated in the guideline.
- **EXAMPLE**: seen only in the guideline's example figures, which are "for demonstration purposes".
- **DNV**: our own choice, not in the guideline.

## 1. Rules for all plots

| Item | Rule | Status |
|---|---|---|
| Export format | EMF recommended, because image quality is not lost | Recommended |
| Legend text | `<location>: <quantity>`, e.g. `POC: Electrical Frequency` | EXAMPLE |
| Location label | `CP` (connection point) instead of the guideline's `POC`; set once in the config | DNV |
| Units | In square brackets on the axis: `[Hz]`, `[p.u.]`, `[MW]`, `[Mvar]`, `[s]` | EXAMPLE |
| Marker lines | Dashed. X-constant lines show the time, and the curve value where they cross | EXAMPLE |
| Legend position | Below each plot | EXAMPLE |
| Colours | Same colour for the same quantity on every page (P green, Q orange, negative sequence pink) | EXAMPLE |
| Per unit bases | State them for CP and GU terminals. CP: nominal voltage, and Pmax at the CP as power base | REQUIRED |

## 2. Fault response (FRT, FFCI, active power recovery)

### 2.1 Simulation settings (section 4.1, Tables 28 and 30)

| Item | Value |
|---|---|
| Start, fault, stop | t = 0 s, t = 10 s, t = 30 s |
| Run length | Until a new steady state in U, P and Q at the CP, back to pre-fault P setpoint and Q control mode |
| Initial conditions | U 1.0 p.u., f 50 Hz, P = 100 % Pmax, Q = 0 / Qmax / Qmin |
| Grid strength | Minimum short-circuit power at the CP |
| Fault impedance | Adjusted so the residual voltage at the CP (or faulted phase) meets its target for the full fault duration, including the effect of the reactive current injection |

Cases for a PPM or ESM at 110 kV and higher: 3 fault types x 5 voltages x 3 Q values = 45, plus 2
additional cases = **47**.

| Residual voltage | Duration | Clearance at |
|---|---|---|
| 5 % | 420 ms | 10.42 s |
| 20 % | 900 ms | 10.90 s |
| 40 % | 1550 ms | 11.55 s |
| 60 % | 2200 ms | 12.20 s |
| 85 % | 3000 ms | 13.00 s |

- **Additional 1**: 3-phase dip at the CP such that all GUs see a voltage drop slightly above 5 % and
  below 10 %, so that FFCI activates. Voltage returns to nominal 5000 ms after the start of the dip.
- **Additional 2**: slow ramp down of the 3-phase voltage at the CP until all GUs activate FFCI.

Case names: `3P-5U-Q0`, `2P-20U-Qmax`, `1P-40U-Qmin`.

### 2.2 Plot 1 (CP) and Plot 2 (GU terminals, low voltage): Tables 42 and 43

One page of four plots per location, for every case. Both pages have the same layout.

| Position | Curves | Y range | Major | Minor |
|---|---|---|---|---|
| Top left | Phase voltage A, B, C [p.u.] | 0 to 1.2 | 0.2 | 0.1 |
| Top right | Positive and negative sequence voltage [p.u.] | 0 to 1.2 | 0.2 | 0.1 |
| Bottom left | P [MW] and Q [Mvar] | Clear scale based on Pmax and Qmin, per location | free | free |
| Bottom right | Positive sequence active, positive sequence reactive, negative sequence reactive current [p.u.] | -1 to 1.2 | 0.2 | 0.2 |

| X axis | Value |
|---|---|
| Range | 9 to 15 s |
| Major, minor tick | 1 s, 1 s |
| Exception | Extend if signals take longer to stabilise, and for Additional 1 and 2 |

Marker lines:

- X-constant at t = 9 s and at t = fault clearance, on all four plots.
- Y-constant at 90 % of pre-fault active power, on the P/Q plot. Label as in Figure 7: `90% P = 27 MW`.

### 2.3 Plot 3 (zoomed reactive current at GU terminals): Tables 42 and 43, Figure 9

Needed for the simulation with the largest rise time and settling time, not for every case.

| Item | Value |
|---|---|
| Curves | Positive and negative sequence reactive current [p.u.]. Figure 9 also shows positive sequence active current |
| Layout | One single plot (see 6.1) |
| X range | 9.99 to 10.1 s |
| Major, minor tick | 0.01 s, 0.01 s |
| Y range | Free, must be clear |
| Y-constant lines | 90 % and 110 % of the reactive current (see 6.2), for each sequence. Label: `90% Iq = 0.5479 p.u.` |
| X-constant lines | At the rise time and at the settling time |

If the settling time falls after 10.1 s, extend the x range so the marker is visible.

### 2.4 Evaluation criteria (section 4.2)

| Criterion | Limit |
|---|---|
| Fault ride-through | According to the requirements |
| k-factor (PPM, ESM) | According to the controller setting |
| Active power recovery (PPM, ESM) | At least 90 % of pre-fault P within 10 s after clearance |
| Rise time Ti,90 | Not above 30 to 50 ms, including at most 20 ms for sequence calculation |
| Settling time Ts | Not above 60 to 80 ms, including at most 20 ms for sequence calculation |

The guideline's examples mark 55 ms rise and 85 ms settling as non-compliant, which fits limits of
50 ms and 80 ms with the 20 ms included.

### 2.5 Result tables (Tables 31 to 41)

| Location | Sequence | Columns after `Case` |
|---|---|---|
| CP | Positive | Upre-fault, Ufault, Iq,pre-fault, Iq,fault, k-factor, transformer tap position, reactive compensation position |
| GU | Positive | Upre-fault, Ufault, Iq,pre-fault, Iq,fault, k-factor, Ti,90 [ms], Ts [ms] |
| CP | Negative | U2pre-fault, U2fault, I2q,pre-fault, I2q,fault, k2-factor |
| GU | Negative | U2pre-fault, U2fault, I2q,pre-fault, I2q,fault, k2-factor, Ti,90 [ms], Ts [ms] |

- 3-phase faults: positive sequence tables only, with rows for Additional 1 and 2.
- 2-phase and 1-phase faults: positive and negative sequence tables. Ten tables in total.
- The GU is the one furthest from the CP, i.e. with the largest electrical impedance in between.
  With more than one plant (e.g. HVC and Novar) this is open: tables per plant, or only the furthest GU.
- Tap position and reactive compensation position need recorded variables; the scripts do not record
  them yet.
- Non-compliant values in **red**.
- k-factor below the setting for a reason other than the GU reaching maximum current: add an asterisk,
  do not change the colour.
- Values in the plots must match the values in the tables.
- Report: tables in the main text, plots in an appendix.

## 3. Frequency response: common rules

### 3.1 Initial conditions (Tables 9 and 10)

| | LFSM-O | LFSM-U (PPM) | LFSM-U-Storage (ESM) | FSM |
|---|---|---|---|---|
| Active power | 70 % Pmax | 70 % Pmax | -100 % Pmax | 70 % Pmax |
| Reactive power | 0 | 0 | 0 | 0 |
| Droop | 5 % | 5 % | 1 % | 5 % |
| Threshold | 50.2 Hz | 49.8 Hz | 49.8 Hz | none |

U = 1.0 p.u., f = 50 Hz, minimum short-circuit power. LFSM-O is not required for an ESM in charging mode.
Mixed PPM/ESM plants need extra cases, defined per project.

### 3.2 Plots (Table 14)

| Plot | Layout | Applies to |
|---|---|---|
| Plot 1, main results | 2 x 2: frequency [Hz], voltage [p.u.], P [MW], Q [Mvar] | Steps and ramps |
| Plot 2, active power with labels | One plot: frequency on the left axis, P on the right axis | Steps and ramps |
| Plot 3, zoom | Same layout as Plot 2 (see 6.1) | Steps only, for the step with the largest Ti and Ts |

Same for every study:

- Voltage axis 0.97 to 1.03, major 0.01, minor 0.01.
- P axis: clear scale based on Pref. Q axis: clear scale.
- Plot 2 and Plot 3 use the y settings of Plot 1.
- X-constant lines show both the frequency and the P value.

### 3.3 Evaluation criteria (section 3.2)

| Criterion | Limit |
|---|---|
| Frequency thresholds | Respected |
| Active power | According to droop |
| Error against expected P | At most +/- 5 % |
| Initial delay Ti | As short as possible; above 2 s needs a justification |
| Settling time Ts | 20 s (PPM, OPPM, ESM), 30 s (SPGM) |
| Oscillations | No undamped oscillations after the step |
| FSM insensitivity | At most 10 mHz; if exceeded, add a remark below the table |
| LFSM-U-Storage response time | 8 s (S-ESM), 0.5 s (N-ESM) |

### 3.4 Result tables (Tables 13, 18, 22, 26)

Columns: From freq., To freq., P-Calculated, P-Simulated, Error, Ti, Ts.
**Two tables per study: one for steps, one for ramps.** Ts applies to steps only.
LFSM-U-Storage reports Tresp (time to 90 % of the set value) instead of Ts. Non-compliant values in red.

## 4. Frequency response: axes per study

Frequency axis (Plot 1, Plot 2 left axis, Plot 3 left axis), steps and ramps:

| Study | Range [Hz] | Major | Minor |
|---|---|---|---|
| LFSM-O | 49.5 to 52.0 | 0.5 | 0.5 |
| LFSM-U | 49.0 to 50.5 | 0.5 | 0.5 |
| LFSM-U-Storage | 48.5 to 50.5 | 0.5 | 0.5 |
| FSM | 49.5 to 50.5 | 0.1 | 0.1 |

Time axis, steps (Plot 1 and Plot 2 the same):

| Study | Range [s] | Major | Minor | Plot 2 x-constant lines |
|---|---|---|---|---|
| LFSM-O | 0 to 270 | 30 | 10 | Timestamps minus 10 s |
| LFSM-U | 0 to 150 | 30 | 10 | Timestamps minus 10 s |
| LFSM-U-Storage | 0 to 180 | 30 | 10 | Timestamps **plus 0.5 s** |
| FSM | 0 to 330 | 30 | 10 | Timestamps minus 10 s |

Figure 3 also has a line at 260 s, i.e. the stopping time minus 10 s, which shows the final value (EXAMPLE).

Time axis, ramps:

| Study | Plot 1 range | Plot 1 major, minor | Plot 2 range | Plot 2 major, minor | Plot 2 x-constant lines |
|---|---|---|---|---|---|
| LFSM-O | 0 to 990 | 120, 120 | 0 to 990 | 60, 30 | Timestamps minus 5 s |
| LFSM-U | 0 to 350 | 60, 30 | 0 to 350 | 30, 30 | Timestamps minus 5 s |
| LFSM-U-Storage | 0 to 420 (see 6.3) | 60, 30 | 0 to 420 | 30, 30 | Timestamps minus 5 s |
| FSM | 0 to 470 | 60, 30 | 0 to 470 | 30, 30 | Timestamps minus 5 s |

Plot 3, steps only:

| Study | Window | Major, minor | Marker lines |
|---|---|---|---|
| LFSM-O, LFSM-U, FSM | 30 s total | 5, 1 | X-constant at timestamp + 2 s and timestamp + 20 s |
| LFSM-U-Storage | 20 s total | 5, 1 | Y-constant at 90 % of the set value, x-constant at the response time |

In Figure 4 the window starts 1 s before the step, 59 to 89 s for the step at 60 s (EXAMPLE).

## 5. Frequency response: timestamps

Steps (stop time last):

| Study | Sequence |
|---|---|
| LFSM-O | 50.0 > 50.2 at 30; > 50.5 at 60; > 51.0 at 90; > 51.5 at 120; > 51.0 at 150; > 50.5 at 180; > 50.2 at 210; > 50.0 at 240; stop 270 |
| LFSM-U | 50.0 > 49.8 at 30; > 49.5 at 60; > 49.8 at 90; > 50.0 at 120; stop 150 |
| LFSM-U-Storage | 50.0 > 49.8 at 30; > 49.5 at 60; > 49.3 at 90; > 49.1 at 120; > 48.8 at 150; stop 180 |
| FSM | 50.0 > 50.1 at 30; > 50.2 at 60; > 50.3 at 90; > 50.2 at 120; > 50.0 at 150; > 49.9 at 180; > 49.8 at 210; > 49.7 at 240; > 49.8 at 270; > 50.0 at 300; stop 330 |

Ramps, all at 0.2 Hz/min with 10 s between ramps (stop time last):

| Study | Sequence |
|---|---|
| LFSM-O | 50.0 > 50.2 at 10; > 50.5 at 80; > 51.0 at 180; > 51.5 at 340; > 51.0 at 500; > 50.5 at 660; > 50.2 at 820; > 50.0 at 920; stop 990 |
| LFSM-U | 50.0 > 49.8 at 10; > 49.5 at 80; > 49.8 at 180; > 50.0 at 280; stop 350 |
| LFSM-U-Storage | 50.0 > 49.8 at 10; > 49.5 at 80; > 49.3 at 180; > 49.1 at 250; > 48.8 at 320; stop 420 |
| FSM | 50.0 > 50.1 at 10; > 50.2 at 50; > 50.3 at 90; > 50.2 at 130; > 50.0 at 170; > 49.9 at 240; > 49.8 at 280; > 49.7 at 320; > 49.8 at **360 (PDF says 330, see 6.4)**; > 50.0 at 400; stop 470 |

The FSM insensitivity case has no plot format in the guideline. Keep the current format.

## 6. Contradictions in the guideline and the reading to use

| No. | Contradiction | Reading to use |
|---|---|---|
| 6.1 | Plot 3 layout. Frequency: Table 14 says as Plot 2, Tables 15, 19, 23 and 27 say as Plot 1. FRT: Table 42 lists only reactive currents, Table 43 says as Plot 1 and 2 | One single plot, as shown in Figures 4 and 9 |
| 6.2 | Table 43 puts the 90 % and 110 % lines at the **pre-fault** reactive current. Figure 9 uses the **steady-state fault** value (0.9 x 0.6088 = 0.548). Figure 10 defines the band on the **additional** reactive current | Not the pre-fault value. Total or additional current is **open: ask the user**. Plot lines and Ti,90 / Ts calculation must use the same definition. `frt_5` uses the additional current now (lines at I_pre + 0.9 dI and I_pre + 1.1 dI) |
| 6.3 | LFSM-U-Storage ramps: Plot 1 range is 0 to 450, but the simulation stops at 420 and Plot 2 uses 0 to 420 | 0 to 420 |
| 6.4 | FSM ramps: 49.7 > 49.8 starts at 330 s. The previous 0.1 Hz ramp starts at 320 s and takes 30 s, so the ramps overlap | 360 s. This fits the 10 s gap and the next timestamp of 400 s |
| 6.5 | FRT ticks: "Major minor tick step size" appears twice per axis | First value is major, second is minor |

## 7. Changes in the regulations since the guideline (check before release)

- The guideline refers to the "Netcode elektriciteit". ACM replaced it with the **Systeemcode
  elektriciteit 2026** under the Energiewet, in force since 1 January 2026. Article numbers may differ.
  Source: https://zoek.officielebekendmakingen.nl/stcrt-2026-4110.pdf
- ACM decision of 2 July 2026 (Staatscourant 2026, 24354) sets the setting range for k and k2 to
  **0 to 6** in Systeemcode articles 3.25 and 3.30. The proposal gives the old range as 2 to 6.
  Source: https://zoek.officielebekendmakingen.nl/stcrt-2026-24354.pdf

These come from a summary of the web pages, not a full legal reading. A person must confirm them.
