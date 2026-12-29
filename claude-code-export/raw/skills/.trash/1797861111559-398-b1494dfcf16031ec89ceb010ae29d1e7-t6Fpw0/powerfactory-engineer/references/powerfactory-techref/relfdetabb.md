# PowerFactory 2025 Technical Reference: ABB Starting (RelFdetabb, TypFdetabb)

Source: `TechRef_RelFdetabb.pdf`, DIgSILENT PowerFactory 2025, 37 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Element and Type Configuration (p.5)
- 2 REL 100 (p.6)
- 3 REL 316 (p.7)
  - 3.1 Overcurrent Starting (p.7)
  - 3.2 Impedance Starting (p.8)
  - 3.3 Phase Selection (p.10)
  - 3.4 Impedance Characteristic (p.11)
- 4 REL 511 (p.12)
  - 4.1 Overcurrent Starting (p.12)
  - 4.2 Impedance Starting (p.13)
  - 4.3 Phase Selection (p.15)
  - 4.4 Impedance Characteristic (p.17)
- 5 REL 670 (p.20)
  - 5.1 Overcurrent Starting (p.20)
  - 5.2 Impedance Starting (p.21)
  - 5.3 Phase Selection (p.23)
  - 5.4 Impedance Characteristic (p.25)
- 6 REX 640 (p.27)
  - 6.1 Overcurrent Starting (p.27)
  - 6.2 Voltage Dependent Overcurrent Starting (p.28)
  - 6.3 Impedance Starting (p.29)
  - 6.4 Phase Selection (p.30)
  - 6.5 Impedance Characteristic (p.32)
- 7 Calculation Models (p.34)
- 8 References (p.35)

---
<!-- p.5 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the ABB Starting unit for protection devices in PowerFactory.

The main purpose of the ABB Starting (RelFdetabb) within a PowerFactory protection device
model is to detect fault conditions and subsequently release the connected distance protection
elements. ABB protection devices typically have two functions which can be classified as start-
ing unit, the General Fault Criteria and the Phase Selection. The former is closer in functionality
to typical starting units. The latter is commonly used as an add-on to apply additional constraints
for close faults. The ABB Starting (RelFdetabb) model in PowerFactory focuses on the General
Fault Criteria functionality.

Note: In later device models the naming convention changed to Phase Selection and Phase
     Preference Logic.

### 1.1 Element and Type Configuration

The main setting within the ABB Starting Type (TypFdetabb) is the Model (e:model) selection.
It controls the available starting methods and settings, as well as how settings are interpreted.
Detailed explanations for each model are given in the following sections.

For each range available in the type, a corresponding setting is available in the element. The
element may provide additional settings, such as the phase preference, which depend on the
selected model and can not be configured further. In general, all ranges/settings are considered
mandatory for the correct function of the model.
<!-- p.6 -->

## 2 REL 100

The “REL 100” model does not require additional input. This model is provided for compatibility
reasons only. According to [2] the zones only require a minimum current.

This is modelled as overcurrent starting, where the three phase-earth loops are started with the
following condition:
                                          Ii ≥ 0.2 · Inom
where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

The phase-phase loops are started if both associated phase-earth loops are started.
<!-- p.7 -->

## 3 REL 316

The “REL 316” model provides overcurrent and impedance starting [7]. Only one method can
be active at the same time.

### 3.1 Overcurrent Starting

The overcurrent starting determines the start conditions for the individual phases as follows:

                                         Imax ≥ Istart · Inom
                                             Ii ≥ 0.8 · Imax
                                             Ii ≥ Imin · Inom

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
Imax is the maximum phase current in sec. A
Istart is the starting threshold in p.u. (e:Istart)

Imin is the minimum current threshold in p.u. (e:Imin)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

In a second step, the phase-wise starting is transformed into loop information. With earth fault
indication present (see Section 3.3), the corresponding phase-earth loops are started. Without
earth fault indication, the phase-phase loops are started if both associated phases started.
<!-- p.8 -->

### 3.2 Impedance Starting

The impedance starting will evaluate either phase-earth or phase-phase impedances, depend-
ing on the earth fault indication (see Section 3.3).

Phase-earth loops are evaluated if an earth fault indication is present. The process is separated
into two parts. The first part evaluates a minimum current criterion for each phase and evaluates
                    ′
if the impedance Z i is inside the impedance characteristic (see Figure 3.1).

Minimum current:

                                            Ii ≥ Imin · Inom

Initial impedance:

                                             ′     Ui
                                           Zi =
                                                  2 · Ii

where:

    ′
Z i is the complex impedance for phase i (A,B,C) in sec. Ω

U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)
Imin is the minimum current threshold in p.u. (e:Imin)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

After determining the temporary starting, the phase preference is applied and the impedance(s)
Z i for the resulting loop(s) are again evaluated against the impedance characteristic. Depending
on the phase preference, the impedance(s) can be either phase-earth or phase-phase. The
resulting impedances are calculated as follows:

Phase-earth loops:

                                                         Ui
                                             Zi =
                                                     I i + 3I 0

Phase-phase loops:

                                                     Ui − Uj
                                            Z ij =
                                                     Ii − Ij

where:

Z i is the complex impedance for phase i (A,B,C) in sec. Ω (c:R:i + j · c:X:i)

Z ij is the complex impedance between phases ij (AB, BC, CA) in sec. Ω (c:Rl:i + j · c:Xl:i)
U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
<!-- p.9 -->

I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)

I j is the complex current for phase j (B,C,A) in sec. A (s:Ir j + j · s:Ii j)
3I 0 is the complex neutral current in sec. A (s:I0x3r + j · s:I0x3i)

Phase-phase loops are evaluated if no earth fault indication is present. In contrast to the phase-
earth loops, only the minimum current criterion for each loop and whether the impedance Z ij is
inside the impedance characteristic (see Figure 3.1) are evaluated.

Minimum current:

                                            Ii ≥ Imin · Inom
                                            Ij ≥ Imin · Inom

Impedance:

                                                    Ui − Uj
                                           Z ij =
                                                    Ii − Ij

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
Ij is the phase current magnitude for phase j (B,C,A) in sec. A (s:I j)

Imin is the minimum current threshold in p.u. (e:Imin)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Z ij is the complex impedance between phases ij (AB, BC, CA) in sec. Ω (c:Rl:i + j · c:Xl:i)

U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)
I j is the complex current for phase j (B,C,A) in sec. A (s:Ir j + j · s:Ii j)
<!-- p.10 -->

### 3.3 Phase Selection

The “Earth fault detection” controls whether phase-phase or phase-earth loops are started.
Depending on the selected mode (e:GndFmode), either the 3I0 and/or 3U0 must satisfy the
following conditions to indicate an earth fault:

I0:

                                        3I0 ≥ 3I0,min · Inom
                                        3I0 ≥ 0.25 · Imax

U0:

                                        3U0 ≥ 3U0,min · Unom

where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)
3I0,min is the zero sequence current threshold in p.u. (e:I0x3min)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Imax is the maximum phase current in sec. A
3U0 is the magnitude of the residual voltage in sec. V (s:U0x3)

3u0,min is the zero sequence voltage threshold in p.u. (e:U0x3min)
Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)

The “Cross-country fault detection” defines the phase preference for 2-phase-to-ground faults
in compensated or isolated networks. Please refer to [7] for more information.
<!-- p.11 -->

### 3.4 Impedance Characteristic

The impedance characteristic used for phase-phase and phase-earth measurement loops is
shown in Figure 3.1.

                     Figure 3.1: Impedance starting characteristic for REL 316

Note: In contrast to other impedance characteristics described in this document, the “REL 316”
     model expects the reverse impedances as negative values.

The points indicated in Figure 3.1 are defined as follows:

Xf wd Reactive reach in forward direction (e:X1FwPP)
Xrev Reactive reach in reverse direction (e:X1RvPP)
Rf wd Resistive reach in forward direction (e:RFPP)
Rrev Resistive reach in reverse direction (e:RRvPP)

Rld Load resistance (e:RLd)
φld Load angle (e:ARGLd)
<!-- p.12 -->

## 4 REL 511

The “REL 511” model provides overcurrent and impedance starting, which can be used inde-
pendently [4], [5].

### 4.1 Overcurrent Starting

The overcurrent starting determines the starting conditions for the individual phases and the
neutral starting condition as follows:

                                              IP
                                         Ii ≥     · Inom
                                              100
                                              IN
                                        3I0 ≥     · Inom
                                              100
where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
3I0 is the neutral current magnitude in sec. A (s:I0x3)
IP is the phase current threshold in % (e:IPM)

IN is the neutral current threshold in % (e:INM)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

For a phase-earth loop to start, the condition for the phase current threshold and the neutral
current threshold must be satisfied. For a phase-phase loop to start, both phase current criteria
must be satisfied. In addition, the corresponding measurement system must be released by the
phase selection (see Section 4.3).
<!-- p.13 -->

### 4.2 Impedance Starting

The impedance starting will evaluate phase-earth and/or phase-phase impedances, depending
on the phase selection (see Section 4.3).

Phase-earth loops are calculated with two separate compensation factors, one for forward and
one for reverse direction, and checked against the impedance characteristic (see Figure 4.1).
For a loop to start, both impedances must be inside the characteristic, the minimum current
criterion must be satisfied and the phase-earth measurement must be released by the phase
selection (see Section 4.3). The impedances and the minimum current criterion are calculated
as follows:

Minimum current:

                                                          Imin
                                             Ii ≥ 0.5 ·        · Inom
                                                           100

Impedances:

                                                           Ui
                                        Z i,f wd =
                                                  I i · (1 + KN F )
                                                           Ui
                                        Z i,rev =
                                                  I i · (1 + KN R )

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
Imin is the minimum current threshold in % (e:IMinOp)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)
KN F is the compensation factor in forward direction (see Section 4.4)

KN F is the compensation factor in reverse direction (see Section 4.4)

Note: The calculation quantities c:R:i and c:X:i show the resistive and reactive parts of Z i,f wd
     if the resistive part is greater or equal to zero; otherwise the resistive and reactive parts of
     Z i,rev are shown.
<!-- p.14 -->

Phase-phase loops only use one calculated impedance. For a loop to start, the impedance
must be inside the impedance characteristic (see Figure 4.1), the minimum current criterion
must be satisfied and the phase-phase measurement must be released by the phase selection
(see Section 4.3). The impedance and the minimum current criterion are calculated as follows:

Minimum current:

                                                         Imin
                                        |I i − I j | ≥        · Inom
                                                          100

Impedance:

                                                         Ui − Uj
                                              Z ij =
                                                         Ii − Ij

where:

I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)
I j is the complex current for phase j (B,C,A) in sec. A (s:Ir j + j · s:Ii j)

Imin is the minimum operating current threshold in p.u. (e:IminOp)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Z ij is the complex impedance between phases ij (AB, BC, CA) in sec. Ω (c:Rl:i + j · c:Xl:i)

U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
<!-- p.15 -->

### 4.3 Phase Selection

The phase selection releases the phase-earth and phase-phase measurement systems as fol-
lows:

Phase-earth:

                                        Imin                        IP E
                        3I0 ≥ 0.5 ·          · Inom   AND   3I0 ≥        · Imax
                                         100                        100

Phase-phase:

                                                                    IP P
                                 3I0 < 0.2 · Inom     OR    3I0 <        · Imax
                                                                    100
where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)
Imin is the minimum operating current threshold in %. (e:IminOp)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Imax is the maximum phase current in sec. A

IP E is the minimum current for phase-earth release in % (e:INReleasePE)
IP P is the minimum current for phase-phase blocking in % (e:INBlockPP)

The “Cross-country fault detection” determines the presence of 2-phase-to-ground faults, also
called double earth faults, and applies the phase preference as configured. A 2-phase-to-ground
fault is present if either of the following conditions is satisfied:

              IN
    • 3I0 ≥       · Inom for more than 150 ms;
              100
              IN                   UN Unom
    • 3I0 ≥       · Inom and 3U0 ≥     · √ for more than 100ms;
              100                  100    3
            IN
    • 3I0 ≥     · Inom and either any phase-phase voltage or any two phase-earth voltages fall
            100
      below the respective thresholds.

where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)

IN is the zero sequence current threshold in % (e:INmM)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
3U0 is the magnitude of the residual voltage in sec. B (s:U0x3)
UN is residual voltage threshold in % (e:U0x3M)

Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)
<!-- p.16 -->

Note: For steady-state calculations, such as load flow or short-circuit, only the zero sequence
     current criterion is evaluated, but without the time component.

The phase preference is applied as described in [4], [5]. The phase preference only applies to
the loop signal (s:yloop), not to the phase-wise starting signals.

The “Time delayed trip” generates a dedicated tripping signal directly from the starting unit.
The two separate timers for phase-earth (e:tPE) and (e:tPP) are started if either impedance
or overcurrent starting detect a fault for a corresponding loop. The tripping output (s:yout)
corresponds to whichever timer expires first.
<!-- p.17 -->

### 4.4 Impedance Characteristic

The impedance characteristic used for phase-phase and phase-earth measurement loops is
shown in Figure 4.1. While the general shape is identical, different parameters are used to
determine the characteristic.

                     Figure 4.1: Impedance starting characteristic for REL 511
<!-- p.18 -->

The points indicated in Figure 4.1 are calculated as follows for the phase-phase characteristic:

Xf wd Reactive reach in forward direction (e:X1FwPP)

Xrev Reactive reach in reverse direction (e:X1RvPP)
Rf wd , Rrev Resistive reach in forward and reverse direction

                                                            RP P
                                         Rf wd = −Rrev =
                                                             2
      where RP P is the resistive reach for phase-phase loops (e:RFPP)
Rld,f wd , Rld,rev Load resistance in forward and reverse direction

                                                                  RL
                                        Rld,f wd = −Rld,rev =
                                                                   2
      where RL is the Load resistance (e:RLd)
φld Load angle (e:ARGLd)

The points indicated in Figure 4.1 are calculated as follows for the phase-earth characteristic:

Xf wd Reactive reach in forward direction (e:X1FwPE)
Xrev Reactive reach in reverse direction (e:X1RvPE)
Rf wd Resistive reach in forward direction

                                                        RP E
                                            Rf wd =
                                                      1 + KN F
      where RP E is the resistive reach for phase-earth loops (e:RFPE)
Rrev Resistive reach in reverse direction
                                                         RP E
                                            Rrev = −
                                                       1 + KN R
      where RP E is the resistive reach for phase-earth loops (e:RFPE)
Rld,f wd Load resistance in forward direction

                                                          RL
                                          Rld,f wd =
                                                       1 + KN F
      where RL is the load resistance (e:RLd)
Rld,rev Load resistance in reverse direction

                                                           RL
                                          Rld,rev = −
                                                        1 + KN R
      where RL is the load resistance (e:RLd)
φld Load angle (e:ARGLd)
<!-- p.19 -->

The compensation factors KN F and KN R are calculated as follows:
                                               X0,f wd − X1,f wd
                                        KN F =
                                                  3 · X1,f wd
                                               X0,rev − X1,rev
                                        KN R =
                                                  3 · X1,rev

where:

X0,f wd is the zero sequence reactance in forward direction (e:X0FwPE)
X1,f wd is the positive sequence reactance in forward direction (e:X1FwPE)
X0,rev is the zero sequence reactance in reverse direction (e:X0RvPE)

X1,rev is the positive sequence reactance in reverse direction (e:X1RvPE)
<!-- p.20 -->

## 5 REL 670

The “REL 670” model provides overcurrent and impedance starting, which can be used inde-
pendently [3], [6].

### 5.1 Overcurrent Starting

The overcurrent starting determines the starting conditions for the individual phases and the
neutral starting condition as follows:

                                              IP
                                         Ii ≥     · Inom
                                              100
                                              IN
                                        3I0 ≥     · Inom
                                              100
where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
3I0 is the neutral current magnitude in sec. A (s:I0x3)
IP is the phase current threshold in % (e:IPM)

IN is the neutral current threshold in % (e:INM)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

For a phase-earth loop to start, the condition for the phase current threshold and the neutral
current threshold must be satisfied. For a phase-phase loop to start, both phase current criteria
must be satisfied. In addition, the corresponding measurement system must be released by the
phase selection (see Section 5.3).
<!-- p.21 -->

### 5.2 Impedance Starting

The impedance starting evaluates phase-earth and/or phase-phase impedances, depending on
the phase selection (see Section 5.3).

Phase-earth loops are calculated as described below and checked against the impedance char-
acteristic (see Figure 5.1). For a loop to start, the impedance must be inside the characteristic,
the minimum current criterion must be satisfied and the phase-earth measurement must be re-
leased by the phase selection (see Section 5.3). The impedances and the minimum current
criterion are calculated as follows:

Minimum current:

                                                  Imin
                                           Ii ≥        · Inom
                                                   100

Impedance:

                                                  Ui
                                           Zi =
                                                  Ii

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)

Imin is the phase-earth operating current threshold in % (e:IMinOpPE)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Z i is the complex impedance for phase i (A,B,C) in sec. Ω (c:R:i + j · c:X:i)
U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)

I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)

Phase-phase loops are calculated as described below and checked against the impedance
characteristic (see Figure 5.1). For a loop to start, the impedance must be inside the char-
acteristic, the minimum current criterion must be satisfied and the phase-phase measurement
must be released by the phase selection (see Section 5.3). The impedances and the minimum
current criterion are calculated as follows:

Minimum current:

                                                       Imin
                                         Ij ≥ 0.5 ·         · Inom
                                                        100

Impedance:

                                                 Ui − Uj
                                        Z ij =
                                                 −2 · I j
<!-- p.22 -->

where:

Ij is the phase current magnitude for phase j (B,C,A) in sec. A (s:I j)

Imin is the phase-phase operating current threshold in % (e:IMinOpPP)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Z ij is the complex impedance between phases ij (AB, BC, CA) in sec. Ω (c:Rl:i + j · c:Xl:i)
I j is the complex current for phase j (B,C,A) in sec. A (s:Ir j + j · s:Ii j)

U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)

Note: Due to the way the phase-phase impedances are calculated     √       the effective impedance
     characteristic for 3-phase faults is larger (by a factor of 2/ 3) and rotated counter-clockwise
     by 30° [6].
<!-- p.23 -->

### 5.3 Phase Selection

The phase selection releases the phase-earth and phase-phase measurement systems as fol-
lows:

Phase-earth:

                                        Imin                         IP E
                        3I0 ≥ 0.5 ·          · Inom    AND   3I0 ≥        · Imax
                                         100                         100

Phase-phase:

                                         Imin                        IP P
                               3I0 <          · Inom   OR    3I0 <        · Imax
                                          100                        100
where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)
Imin is the phase-earth operating current threshold in % (e:IminOpPE)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Imax is the maximum phase current in sec. A

IP E is the minimum current for phase-earth release in % (e:INReleasePE)
IP P is the minimum current for phase-phase blocking in % (e:INBlockPP)

The “Cross-country fault detection” determines the presence of 2-phase-to-ground faults, also
called double earth faults, and applies the phase preference as configured. A 2-phase-to-ground
fault is present if either of the following conditions is satisfied:

              IN
    • 3I0 ≥       · Inom for more than 100 ms;
              100
              IN                   UN Unom
    • 3I0 ≥       · Inom and 3U0 ≥     · √ for more than 100ms;
              100                  100    3
            IN
    • 3I0 ≥     · Inom and either any phase-phase voltage or any two phase-earth voltages fall
            100
      below the respective thresholds.

where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)

IN is the zero sequence current threshold in % (e:INmM)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
3U0 is the magnitude of the residual voltage in sec. B (s:U0x3)
UN is residual voltage threshold in % (e:U0x3M)

Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)
<!-- p.24 -->

Note: For steady-state calculations, such as load flow or short-circuit, only the zero sequence
     current criterion is evaluated, but without the time component.

The phase preference is applied as described in [3], [6]. The phase preference only applies to
the loop signal (s:yloop), not to the phase-wise starting signals.

The “Time delayed trip” generates a dedicated tripping signal directly from the starting unit.
The two separate timers for phase-earth (e:tPE) and (e:tPP) are started if either impedance
or overcurrent starting detect a fault for a corresponding loop. The tripping output (s:yout)
corresponds to whichever timer expires first.
<!-- p.25 -->

### 5.4 Impedance Characteristic

The impedance characteristic used for phase-phase and phase-earth measurement loops is
shown in Figure 5.1. While the general shape is identical, different parameters are used to
determine the characteristic.

                     Figure 5.1: Impedance starting characteristic for REL 670

The points indicated in Figure 5.1 are calculated as follows for the phase-phase characteristic:

X Reactive reach in forward and reverse direction (e:X1PP)
Rf wd Resistive reach in forward direction

                                                        RP P
                                              Rf wd =
                                                         2
      where RP P is the resistive reach for phase-phase loops (e:RFPP)
Rrev Resistive reach in reverse direction
                                                      RP P,rev
                                             Rrev =
                                                         2
      where RP P,rev is the reverse resistive reach for phase-phase loops (e:RFRvPP)

φ Fixed zone inclination angle φ = 60°
<!-- p.26 -->

The points indicated in Figure 5.1 are calculated as follows for the phase-earth characteristic:

X Reactive reach in forward and reverse direction
                                             2 · X1,P P + X0,P E
                                        X=
                                                       3
      where:
      X1,P P is the reactive reach for phase-phase loops (e:X1PP)
      X0,P E is the zero sequence reactance for phase-earth loops (e:X0PE)

Rf wd Resistive reach in forward direction for phase-earth loops (e:RFPE)
Rrev Resistive reach in reverse direction for phase-earth loops (e:RFRvPE)
φ Fixed zone inclination angle φ = 60°

Note: The phase-earth characteristic of the “REL 670” is shown in the per-loop domain by
     default. To facilitate comparison with devices from other manufacturers in R-X plots, a
     dedicated option “Force Positive Sequence Representation” can be enabled. Please see
     the PowerFactory User Manual for more information.
<!-- p.27 -->

## 6 REX 640

The “REX 640” model provides overcurrent, voltage dependent overcurrent, impedance or a
combination of overcurrent and impedance starting [1]. Only one method can be active at the
same time.

### 6.1 Overcurrent Starting

The overcurrent starting determines the start conditions for the individual phases as follows:

                                           Ii ≥ Istart · Inom

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
Istart is the starting threshold in p.u. (e:Istart)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)

In a second step, the phase-wise starting is transformed into loop information. With earth fault
indication present (see Section 6.4), the corresponding phase-earth loops are started. The
phase-phase loops are started if both associated phases started.
<!-- p.28 -->

### 6.2 Voltage Dependent Overcurrent Starting

In principle the voltage dependent overcurrent starting works like the overcurrent starting, but
with an additional sensitive stage which is activated if the voltage drops below a threshold.

Phase-earth loops:

      Ii ≥ Istart · Inom
      Ii ≥ Istart,U < · Inom     AND       Ui ≤ UP E · Unom

Phase-phase loops:

      Ii ≥ Istart · Inom       AND      Ij ≥ Istart · Inom
      Ii ≥ Istart,U < · Inom     AND       Ij ≥ Istart,U < · Inom    AND    Uij ≤ UP P · Unom

where:

Ii is the phase current magnitude for phase i (A,B,C) in sec. A (s:I i)
Ij is the phase current magnitude for phase j (B,C,A) in sec. A (s:I j)
Istart is the starting threshold in p.u. (e:Istart)

Istart,U < is the voltage dependent starting threshold in p.u. (e:IstartVDep)
Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Ui is the phase voltage magnitude for phase i (A,B,C) in sec. V (s:I i)

Uij is the phase-phase voltage magnitude between phase ij (AB,BC,CA) in sec. V

                                                Uij = |U i − U j |

      where:
      U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
      U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
UP E is the phase-earth voltage threshold in p.u. (e:UPEVDep)
UP P is the phase-phase voltage threshold in p.u. (e:UPPVDep)

Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)
<!-- p.29 -->

### 6.3 Impedance Starting

The impedance starting evaluates phase-earth and/or phase-phase impedances, depending on
the phase selection (see Section 6.4).

Phase-earth and phase-phase loops are calculated as described below and checked against
the configured impedance characteristic (see Figure 6.1 or Figure 6.2). For a loop to start,
the impedance must be inside the characteristic and the corresponding measurement must be
released by the phase selection (see Section 6.4). The impedances are calculated as follows:
                                                   Ui
                                             Zi =
                                                   Ii
                                                   Ui − Uj
                                            Z ij =
                                                   Ii − Ij

where:

Z i is the complex impedance for phase i (A,B,C) in sec. Ω (c:R:i + j · c:X:i)
Z ij is the complex impedance between phase ij (AB,BC,CA) in sec. Ω (c:Rl:i + j · c:Xl:i)

U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
I i is the complex current for phase i (A,B,C) in sec. A (s:Ir i + j · s:Ii i)
I j is the complex current for phase j (B,C,A) in sec. A (s:Ir j + j · s:Ii j)
<!-- p.30 -->

### 6.4 Phase Selection

The “Earth fault detection” controls whether phase-phase or phase-earth loops are started.
Depending on the selected mode (e:GndFmode), either the 3I0 and/or 3U0 must satisfy the
following conditions to indicate an earth fault:

I0:

                                        3I0 ≥ 3I0,min · Inom
                                        3I0 ≥ 0.25 · Imax

U0:

                                        3U0 ≥ 3U0,min · Unom

where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)
3I0,min is the zero sequence current threshold in p.u. (e:I0x3min)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Imax is the maximum phase current in sec. A
3U0 is the magnitude of the residual voltage in sec. V (s:U0x3)

3u0,min is the zero sequence voltage threshold in p.u. (e:U0x3min)
Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)
<!-- p.31 -->

The “Cross-country fault detection” determines the presence of 2-phase-to-ground faults, also
called double earth faults, and applies the phase preference as configured. Depending on the
configured system grounding (e:isysstar ) the following applies:

With “High impedance” grounding, a 2-phase-to-ground fault is present if an earth fault indication
is present and either of the following conditions is satisfied:

    • 3I0 ≥ IN XC · Inom for more than 100 ms;
    • Uij ≤ UP P,XC · Unom

where:

3I0 is the magnitude of the neutral current in sec. A (s:I0x3)
IN XC is the residual current threshold for cross-country faults in p.u. (e:INXC)

Inom is the nominal secondary current in sec. A (e:Inom of the connected measurement)
Uij is the phase-phase voltage magnitude between phase ij (AB,BC,CA) in sec. V

                                             Uij = |U i − U j |

      where:

      U i is the complex voltage for phase i (A,B,C) in sec. V (s:Ur i + j · s:Ui i)
      U j is the complex voltage for phase j (B,C,A) in sec. V (s:Ur j + j · s:Ui j)
UP P,XC is the phase-phase voltage threshold for cross-country faults in p.u. (e:UPPXC)
Unom is the nominal secondary voltage in sec. V (e:Unom of the connected measurement)

The phase preference is applied as described in [3], [6]. The phase preference only applies to
the loop signal (s:yloop), not to the phase-wise starting signals.

With “Low impedance” grounding, the configured phase preference (e:iPhPhE) is applied to the
loop signal (s:yloop) if two phase-to-ground loops are started. If only one or all three phase-to-
ground loops are started, no action is taken.

The “Time delayed trip” generates a dedicated tripping signal directly from the starting unit. The
timer is started if at least one starting loop is detected.
<!-- p.32 -->

### 6.5 Impedance Characteristic

The impedance characteristic used for phase-phase and phase-earth measurement loops can
be either rectangular (see Figure 6.1) or circular (see Figure 6.2)). While the general shape
is identical, different parameters are used to determine the characteristic for phase-phase and
phase-earth characteristics.

              Figure 6.1: Rectangular impedance starting characteristic for REX 640

The points indicated in Figure 6.1 are calculated as follows for the phase-phase characteristic:

Xf wd Reactive reach in forward direction for phase-phase loops (e:X1FwPP)
Xrev Reactive reach in reverse direction for phase-phase loops (e:X1RvPP)

Rf wd Resistive reach in forward direction for phase-phase loops (e:RFPP)
Rrev Resistive reach in reverse direction for phase-phase loops (e:RFRvPP)

The points indicated in Figure 6.1 are calculated as follows for the phase-earth characteristic:

Xf wd Reactive reach in forward direction for phase-earth loops (e:X1FwPE)
Xrev Reactive reach in reverse direction for phase-earth loops (e:X1RvPE)
Rf wd Resistive reach in forward direction for phase-earth loops (e:RFPE)

Rrev Resistive reach in reverse direction for phase-earth loops (e:RFRvPE)
<!-- p.33 -->

                Figure 6.2: Circular impedance starting characteristic for REX 640

The points indicated in Figure 6.2 are calculated as follows for the phase-phase characteristic:

Xf wd Reactive reach in forward direction for phase-phase loops (e:X1FwPP)
Xrev Reactive reach in reverse direction for phase-phase loops (e:X1RvPP)

The points indicated in Figure 6.2 are calculated as follows for the phase-earth characteristic:

Xf wd Reactive reach in forward direction for phase-earth loops (e:X1FwPE)
Xrev Reactive reach in reverse direction for phase-earth loops (e:X1RvPE)
<!-- p.34 -->

## 7 Calculation Models

This section provides a brief explanation for the calculation models, specifically the interpretation
of some of the output signals.

The starting signals (s:ystart, s:ys A, s:ys B, s:ys C and s:ysall) indicate fault detection on
any phase, a particular phase or all three phases respectively. The overcurrent (s:yistart) and
impedance starting (s:yzstart) indicate the fault detection by the overcurrent or impedance start-
ing respectively. For “REX 640” the overcurrent starting signal also covers the voltage depen-
dent overcurrent starting.

The fault loop signal (s:yloop) provides the detailed fault loop information.

                                 Bit      0 1 2         3      4     5
                                 Loop A B C AB BC CA
                              Table 7.1: Bit-wise layout of the loop signal

The numerical value of the loop signal can then be calculated as:
                                                  5
                                                  X
                                         loop =       (bit(n) · 2n )
                                                  n=0

For example, a combination of the A, B and AB loops can be expressed as 001011 (binary is
written from right to left) and therefore results in a loop value of:

                          1 · 20 + 1 · 21 + 0 · 22 + 1 · 23 + 0 · 24 + 0 · 25 = 11

Note: This calculation can also be performed by the Microsoft Windows calculator application
     when it is set to Programmer.

Notable values of the loop signal:

0: None
7: A, B, C
56: AB, BC, CA

63: A, B, C, AB, BC, CA

The tripping signal (s:yout) indicates the expiration of the tripping timer. This signal is unused
for “REL 316”.
<!-- p.35 -->

## 8 References

[1] ABB Distribution Solutions. RELION® PROTECTION AND CONTROL REX640 Technical
    Manual Revision E, December 2020. 1MRS759142.
[2] ABB Network Control & Protection. User’s Guide REL 100. Ver. 3.0. 1MDU06028-EN.
[3] ABB Power Grids Sweden AB. Relion® 670 SERIES Line distance protection REL670
    Version 2.2 IEC Application manual Revision K, June 2021. 1MRK 506 369-UEN.

[4] ABB Power Technologies AB. Application manual ProtectIT Line distance protection terminal
    REL 511*2.5 Revision B, December 2006. 1MRK 506 168-UEN.
[5] ABB Power Technologies AB. Technical reference manual ProtectIT Line distance protection
    terminal REL 511*2.5 Revision C, December 2006. 1MRK 506 166-UEN.

[6] ABB Power Technologies AB. Relion® 670 SERIES Line distance protection REL670 Ver-
    sion 2.2 IEC Technical manual Revision N, June 2021. 1MRK 506 370-UEN.
[7] ABB Switzerland Ltd. RE.316*4 Numerical Protection and Control Devices Operating In-
    structions, October 2004. 1KHA000835-UEN.
