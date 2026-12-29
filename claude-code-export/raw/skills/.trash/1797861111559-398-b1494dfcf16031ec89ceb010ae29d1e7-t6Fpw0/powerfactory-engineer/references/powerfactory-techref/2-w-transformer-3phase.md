# PowerFactory 2025 Technical Reference: Two-Winding Transformer (3-Phase) (ElmTr2, TypTr2)

Source: `TechRef_2-W-Transformer_3Phase.pdf`, DIgSILENT PowerFactory 2025, 80 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.6)
  - 1.1 Model diagrams (p.6)
    - 1.1.1 Positive and negative sequence models (p.6)
    - 1.1.2 Zero sequence model (p.8)
  - 1.2 YN-YN transformer with internal delta winding (p.9)
    - 1.2.1 Dependent parameters (p.12)
  - 1.3 Short-circuit impedance (p.13)
    - 1.3.1 Positive sequence impedance (p.15)
    - 1.3.2 Zero sequence impedance (p.16)
  - 1.4 Nominal power and current (p.18)
    - 1.4.1 Nominal current (p.18)
    - 1.4.2 Nominal power (p.20)
- 2 Tap Changer Model (p.21)
  - 2.1 Description (p.21)
  - 2.2 Type data (p.23)
    - 2.2.1 Tap changer with two taps (p.23)
- 3 Load Flow Analysis (p.28)
  - 3.1 Operational limits for tap changer (p.28)
  - 3.2 Measurement report (p.28)
  - 3.3 Automatic tap changer control (p.29)
    - 3.3.1 Voltage Control (p.30)
    - 3.3.2 Reactive Power Control (p.35)
    - 3.3.3 Active Power Control (p.36)
    - 3.3.4 Controller Input Parameters (p.38)
    - 3.3.5 Tap Hunting Detection (p.40)
  - 3.4 Saturation characteristic (p.41)
  - 3.5 Calculation Quantities (p.41)
    - 3.5.1 Loading (p.41)
    - 3.5.2 Losses (p.42)
    - 3.5.3 Voltage Drop (p.42)
  - 3.6 Calculation parameters for linear DC Load Flow (p.43)
    - 3.6.1 Loading (p.43)
    - 3.6.2 Losses (p.44)
- 4 Short-Circuit Analysis (p.44)
  - 4.1 VDE/IEC Short-Circuit (p.44)
  - 4.2 Complete Short-Circuit (p.45)
  - 4.3 ANSI Short-Circuit (p.45)
  - 4.4 IEC61363 Short-Circuit (p.45)
- 5 RMS-Simulation (p.45)
- 6 EMT-Simulation (p.45)
  - 6.1 Element data (p.45)
    - 6.1.1 Stray capacitances (p.45)
  - 6.2 Type data (p.46)
    - 6.2.1 Saturation characteristic (p.46)
    - 6.2.2 Zero sequence magnetising reactance (p.52)
    - 6.2.3 Hysteresis modelling (p.53)
  - 6.3 Residual flux (p.56)
- 7 Harmonics/Power Quality (p.58)
  - 7.1 K-Factor, Factor-K and FHL (p.58)
    - 7.1.1 K-Factor (p.59)
    - 7.1.2 Factor-K (p.59)
    - 7.1.3 FHL (p.60)
    - 7.1.4 Input data (p.60)
  - 7.2 Frequency-dependent impedances (p.60)
- 8 Modelling Details and Application Tips (p.62)
  - 8.1 Reference values (p.62)
  - 8.2 Zero sequence models for common vector groups (p.62)
    - 8.2.1 Yd-transformer (p.62)
    - 8.2.2 YNyn/YNy/Yyn-transformer (p.62)
    - 8.2.3 Model of YNyn/YNy/Yyn-transformer with closed tertiary delta winding (p.63)
    - 8.2.4 Model of YNzn/YNz/Zyn-transformer (p.64)
  - 8.3 Auto transformer model (p.65)
- 9 Input/Output Definitions of Dynamic Models (p.67)
- 10 Input Parameter Definitions (p.68)
  - 10.1 2-winding transformer type (p.68)
  - 10.2 2-winding transformer element (p.71)
- References (p.71)

---
<!-- p.6 -->

## 1 General Description

The two-winding transformer model is a highly-detailed model for various kinds of three-phase,
two-winding transformers in power systems. It can be used to represent network transformers,
block transformers, phase-shifters, auto transformers or MV-voltage regulators.

The 2-winding transformer model in PowerFactory is comprised of the 2-winding transformer
element (ElmTr2), and the 2-winding transformer type (TypTr2). The transformer element allows
input of data relating to the control of the transformer under steady-state conditions, and the
transformer type allows input of the physical properties of the transformer. For simplicity, these
will simply be referred to hereafter as the element and the type, respectively.

The first section of this document describes the general model which is valid for all PowerFactory
calculation functions. Other aspects such as saturation or capacitive effects, which are only
relevant to specific calculation functions are described in later sections. Section 8 provides
useful tips for special applications of the 2-winding transformer model.

### 1.1 Model diagrams

#### 1.1.1 Positive and negative sequence models

The positive sequence (per-unit) equivalent circuit of the transformer is shown in Figure 1.1.
The leakage reactances and winding resistances are included on the HV and LV sides, and the
magnetising branch accounts for core losses. These losses are represented by the magnetising
reactance and a parallel resistance. The ideal transformer has a complex winding ratio with a
magnitude of 1:1 and models the phase shift representing the vector groups of the two windings.

      Figure 1.1: Positive sequence (per-unit) equivalent circuit of the 2-winding transformer

The relation between the mathematical parameters in the model and the parameters in the
transformer type and element dialogues are described below, and the corresponding nomen-
clature is provided in Table 1.1.

Rated impedances (Zr,HV , Zr,LV )

The rated impedances are given by:

                                                     Ur,HV 2
                                           Zr,HV =             Ω                                 (1)
                                                       Sr

                                                     Ur,LV 2
                                           Zr,LV =             Ω                                 (2)
                                                       Sr
<!-- p.7 -->

Rated currents

The rated currents (HV, LV) are:
                                                      Sr
                                        Ir,HV = √                         kA
                                                   3 · Ur,HV
                                                                                                     (3)
                                                      Sr
                                         Ir,LV = √                       kA
                                                   3 · Ur,LV

The relation between the mathematical parameters in the model and the parameters in the type
and element dialogs are described as follows:

The short-circuit impedance (zsc ), short-circuit resistance (rsc ), and short-circuit reactance (xsc )
are calculated as follows:
                                                 usc
                                          zsc =        p.u.                                        (4)
                                                 100
                                             PCu /1000
                                      rsc =               p.u.                                     (5)
                                                 Sr
                                            p
                                     xsc = zsc 2 − rsc 2 p.u.                                      (6)

The leakage impedance (HV and LV sides, respectively) is:

                             zshv = (rsc · γR,HV,1 ) + (xsc · γX,HV,1 )               p.u.           (7)

                       zslv = (rsc · (1 − γR,HV,1 )) + (xsc · (1 − γX,HV,1 ))                p.u.    (8)

The resistive losses in the windings (HV and LV sides, respectively) are represented by:

                                      rCu,HV = rsc · γR,HV,1                p.u.                     (9)

                                   rCu,LV = rsc · (1 − γR,HV,1 )               p.u.                 (10)

The leakage reactance (HV and LV sides, respectively) is calculated as follows:

                                       xσ,HV = xsc · γX,HV,1                p.u.                    (11)

                                    xσ,LV = xsc · (1 − γX,HV,1 )               p.u.                 (12)

The magnetising impedance is dependent on the no-load current, I0 , and is given by:
                                                         1
                                           zM =                      p.u.                           (13)
                                                     I0 /100

The resistive iron losses in the core are calculated as:
                                                        Sr
                                          rF e =                        p.u.                        (14)
                                                    PF e /1000
and the magnetising reactance is calculated as follows:
                                                         1
                                       xM = r                               p.u.                    (15)
                                                     1           1
                                                         2
                                                           −
                                                    zM         rF e 2
Table 1.1 provides a comprehensive list of the input- and calculation parameters described
above, and their associated symbols and descriptions.
<!-- p.8 -->

                             Table 1.1: Input- and calculation parameters

    Name          Symbol        Unit      Description
    Zr,HV                       Ω         Rated impedance, HV side
    Zr,LV                       Ω         Rated impedance, LV side
    utrnh         Ur,HV         kV        Rated voltage on HV side
    utrnl         Ur,LV         kV        Rated voltage on LV side
    strn          Sr            MVA       Rated apparent power
    pcutr         PCu           kW        Copper losses
    uktr          usc           %         Relative short-circuit voltage
    zs            zsc           p.u.      Short-circuit impedance
    rs            rsc           p.u.      Short-circuit resistance
    xs            xsc           p.u.      Short-circuit reactance
    itrdl         γX,HV,1       p.u.      Proportion of transformer short-circuit reactance on HV
                                          side in the positive sequence system
    itrdl lv      γX,LV,1       p.u.      Proportion of transformer short-circuit reactance on LV
                                          side in the positive sequence system
    itrdr         γR,HV,1       p.u.      Proportion of transformer short-circuit resistance on HV
                                          side in the positive sequence system
    itrdr lv      γR,LV,1       p.u.      Proportion of transformer short-circuit resistance on LV
                                          side in the positive sequence system
    rCu,HV                      p.u.      Resistance on HV side
    rCu,LV                      p.u.      Resistance on LV side
    zshv                        p.u.      Leakage impedance on HV side
    zshl                        p.u.      Leakage impedance on LV side
    xσ,HV                       p.u.      Leakage reactance on HV side
    xσ,LV                       p.u.      Leakage reactance on LV side
    curmg         I0            %         No-load current
    pf e          PF e          kW        No-load losses
    zM                          p.u.      Magnetising impedance
    xM                          p.u.      Magnetising reactance
    rF e                        p.u.      Shunt resistance

#### 1.1.2 Zero sequence model

The zero sequence equivalent model of a Yd-transformer including a tap changer at the HV
side is shown in Figure 1.2, where the resistances and reactances on the HV and LV sides are
calculated as:
                                rCu0,HV = r0pu · γR,HV,0 p.u.                           (16)
                                  rCu0,LV = r0pu · (1 − γR,HV,0 )   p.u.                       (17)
                                       xσ0,HV = x0pu · γX,HV,0   p.u.                          (18)
                                  xσ0,LV = x0pu · (1 − γX,HV,0 )    p.u.                       (19)

where r0pu and x0pu are defined in section 1.3.2 and

      • γR,HV,0 is the proportion of transformer short-circuit resitance on HV side in the zero
        sequence system, parameter itrdr0
<!-- p.9 -->

    • γX,HV,0 is the proportion of transformer short-circuit reactance on HV side in the zero
      sequence system, parameter itrdl0

Transformer models for a variety of configurations are provided in Section 8.2.

                                                    (a)

                                                    (b)

Figure 1.2: Zero sequence equivalent circuit of a Yd-transformer with HV side tap changer (a)
detailed representation (b) simplified representation

### 1.2 YN-YN transformer with internal delta winding

The transformer type provides the option Internal Delta Winding for transformers defined as
YN-YN. The internal zero sequence model of a YN-YN transformer is depicted in Figure 1.3.
<!-- p.10 -->

                Figure 1.3: Internal zero sequence model of a YN-YN transformer

From the transformer type data, the quantities z0H , z0L and z0T are calculated.

To determine the complex impedances in Figure 1.3, three measurements are required:

1. The zero sequence current injected at the HV terminal with the LV terminal short-circuited:
                                              q
                       z0HLs = ur0hls + j · uk02hls − ur02hls p.u.                          (20)

where uk0hls is the HV impedance (in p.u.) and ur0hls is the HV resistance (in p.u.), with the LV
terminal short-circuited in both cases.

2. The zero sequence current injected at the HV terminal with the LV terminal open-circuited:
                                              q
                       z0HLo = ur0hlo + j · uk02hlo − ur02hlo p.u.                         (21)

where uk0hlo is the HV impedance (in p.u.) and ur0hlo is the HV resistance (in p.u.), with the LV
terminal open-circuited in both cases.

3. The zero sequence current injected at the LV terminal with the HV terminal open-circuited:
                                              q
                       z0LHo = ur0lho + j · uk02lho − ur02lho p.u.                         (22)

where uk0lho is the LV impedance (in p.u.) and ur0lho is the LV resistance (in p.u.), with the HV
terminal open-circuited in both cases.

For the first measurement:
                                                    z0L · z0T
                                    z0HLs = z0H +               p.u.                        (23)
                                                    z0L + z0T

the second measurement:
                                        z0HLo = z0H + z0T   p.u.                            (24)

and the third measurement:
                                        z0LHo = z0L + z0T   p.u.                            (25)

Therefore, from (24) and (25):
                                        z0H = z0HLo − z0T   p.u.                            (26)
                                        z0L = z0LHo − z0T   p.u.                            (27)

Substituting (26) and (27) into (23), the tertiary impedances are obtained:
                                     p
                            z0T = ± z0LHo · (z0HLo − z0HLs ) p.u.                           (28)

Equation (28) leads to two solutions:
                                        p
                             z0T (1) = + z0LHo · (z0HLo − z0HLs )      p.u.                 (29)
<!-- p.11 -->

                                        p
                             z0T (2) = − z0LHo · (z0HLo − z0HLs )               p.u.            (30)

The HV and LV zero sequence impedances are calculated for both solutions (29) and (30).
                                    z0H (1) = z0HLo − z0T (1)           p.u.                    (31)
                                     z0L (1) = z0LHo − z0T (1)         p.u.                     (32)
                                    z0H (2) = z0HLo − z0T (2)           p.u.                    (33)
                                     z0L (2) = z0LHo − z0T (2)         p.u.                     (34)

For the first (1) and second (2) solutions, the following series reactances are calculated:
                     x0HL (1; 2) = x0H (1; 2) + x0L (1; 2)      p.u.           (HV − LV )       (35)
                      x0HT (1; 2) = x0H (1; 2) + x0T (1; 2)      p.u.           (HV − T )       (36)
                      x0LT (1; 2) = x0L (1; 2) + x0T (1; 2)      p.u.           (LV − T )       (37)

The criteria used to determine the solution are as follows:

    • If all reactances in solution (1) and solution (2) are positive, then the solution with the
      smallest HV-LV reactance is used;
    • If all reactances in solution (1) are positive (but not in solution (2)), then solution (1) is
      used;
    • If all reactances in solution (2) are positive (but not in solution (1)), then solution (2) is
      used;
    • If all reactances in solution (1) and solution (2) are negative, the solution with the smallest
      HV-LV reactance (absolute value) is used.

When the Internal Delta Winding option is ticked, the quantities uk0 and ur0 (parameters uk0tr
and ur0tr ) between the HV and LV windings are recalculated based on the new three zero-
sequence short-circuit impedance measurements entered by the user. uk0 and ur0 are recal-
culated according to:
                                 uk0 = |z0H + z0L | p.u.                                  (38)
and
                                   ur0 = | Re(z0H ) + Re(z0L )| p.u.                            (39)

where z0H and z0L are given by equations 31-34.

If a Measurement Report including the zero-sequence measurements is defined in the element,
the calculation of z0H , z0L and z0T is performed in a different way:

    • The zero sequence impedance of the delta (tertiary) winding z0T will be kept constant for
      each tap position to the value calculated in equation 29 or 30.
    • The zero sequence distribution factor will also be kept constant and is calculated as (with
      z0H and z0L given by equations 31-34):
                                                         Im(z0H )
                                     x0dist =                                  p.u.             (40)
                                                    Im(z0H ) + Im(z0L )
      and the distribution factor for the zero sequence resistance:
                                                         Re(z0H )
                                      r0dist =                                 p.u.             (41)
                                                    Re(z0H ) + Re(z0L )
      If the sum of the real parts equals zero, r0dist will be set to x0dist. If the sum of the
      imaginary parts also equals zero, the distribution factor, x0dist, will be set to 0.5.
<!-- p.12 -->

    • The zero sequence impedance for the HV and LV winding (which are now dependent on
      the tap position) are then calculated as follows:

                                         x0H = x0(tap) · x0dist p.u.                    (42)

                                      x0L = x0(tap) · (1 − x0dist)       p.u.           (43)
        and
                                          r0H = r0(tap) · r0dist p.u.                   (44)
                                       r0L = r0(tap) · (1 − r0dist)      p.u.           (45)
        with:                                 p
                                                uk0(tap)2 − ur0(tap)2
                                  x0(tap) =                                     p.u.    (46)
                                                       100
                                                     ur0(tap)
                                           r0(tap) =            p.u.                    (47)
                                                       100

where uk0(tap) and ur0(tap) are defined in the Measurement Report.

#### 1.2.1 Dependent parameters

When the Internal Delta Winding option in the transformer type is ticked, the six measured
parameters are calculated from existing parameters:

The HV zero sequence impedance is:
                                                    p
                             Im(z0H ) = zx0hlh ·     uk0tr2 − ur0tr2         p.u.       (48)

                                    Re(z0H ) = zx0hlh · ur0tr     p.u.                  (49)

The LV zero sequence impedance is:
                                                       p
                          Im(z0L ) = (1 − zx0hlh ) ·    uk0tr2 − ur0tr2          p.u.   (50)

                                 Re(z0L ) = (1 − zx0hlh ) · ur0tr       p.u.            (51)

The tertiary zero sequence impedance is:
                                                          uk0tr
                                 Im(z0T ) = zx0hln ·                    p.u.            (52)
                                                       1 + rtox0n 2
                                   Re(z0T ) = Im(z0T ) · rtox0n       p.u.              (53)

The HV impedance (LV side short-circuited) is:
                                                     z0L · z0T
                                    z0HLs = z0H +                     p.u.              (54)
                                                     z0L + z0T

                                         uk0hls = |z0HLs | p.u.                         (55)
                                        ur0hls = Re(z0HLs )    p.u.                     (56)

The HV impedance (LV side open-circuited) is:

                                        z0HLo = z0H + z0T      p.u.                     (57)

                                         uk0hlo = |z0HLo | p.u.                         (58)
<!-- p.13 -->

                                        ur0hlo = Re(z0HLo )        p.u.                     (59)

The LV impedance (HV side open-circuited) is:
                                        z0LHo = z0L + z0T          p.u.                     (60)
                                         uk0lho = |z0LHo | p.u.                             (61)
                                        ur0lho = Re(z0LHo )        p.u.                     (62)

If the Internal Delta Winding option is ticked and one of the six impedances is changed, z0H ,
z0L and z0T are calculated according to Section 1.2.1, and the parameters below are calculated
as follows:

Zero sequence impedance:
                                       uk0tr = |z0H + z0L | p.u.                            (63)
                                      ur0tr = Re(z0H + z0L )         p.u.                   (64)

The zero sequence magnetising impedance is:
                                                       |z0T |
                                      zx0hln =                      p.u.                    (65)
                                                    |z0H + z0L |
                                                     Re(z0T )
                                        rtox0n =                   p.u.                     (66)
                                                     Im(z0T )
It should be noted that rtox0n is only set when rtox0n ≥ 0.

The distribution of zero sequence leakage impedances is given by:
                                                       |z0H |
                                      zx0hlh =                      p.u.                    (67)
                                                    |z0H + z0L |
It should be noted that zx0hlh is only set when 0 ≤ zx0hlh ≤ 1.

### 1.3 Short-circuit impedance

The short-circuit impedance can be entered on the Basic Data page of the type, depending on
the user-selected Input option. These Input options are described in Table 1.2, Table 1.3 and
Table 1.4.

                     Table 1.2: Type Basic Data: Positive sequence impedance

    Positive sequence impedance                     Input                   Param.   Unit
    Short-Circuit Voltage uk and                    Short-Circuit Voltage   uktr     %
          Copper Losses                             uk
                                                    Copper Losses           pcutr    kW
    Short-Circuit Voltage uk and                    Short-Circuit Voltage   uktr     %
       SHC-Voltage Re(uk)                           uk
                                                    SHC-Voltage Re(uk)      uktrr    %
                                                    ukr
    Short-Circuit Voltage uk and                    Short-Circuit Voltage   uktr     %
             X/R Ratio                              uk
                                                    Ratio X/R               xtor     -
    Reactance in p.u. and                           Reactance x1            x1pu     p.u.
     Resistance in p.u.                             Resistance r1           r1pu     p.u.
<!-- p.14 -->

        Table 1.3: Type Basic Data: Zero sequence impedance (no internal delta winding)

    Zero sequence impedance                         Input                   Param.   Unit
    Short-Circuit Voltage uk0 and                   Short-Circuit Voltage   uk0tr    %
       SHC-Voltage Re(uk0)                          uk0
                                                    SHC-Voltage Re(uk0)     ur0tr    %
                                                    ukr0
    Short-Circuit Voltage uk0 and                   Short-Circuit Voltage   uk0tr    %
            X0/R0 Ratio                             uk0
                                                    Ratio X0/R0             x0tor0   -
    Reactance in p.u. and                           Reactance x0            x0pu     p.u.
     Resistance in p.u.                             Resistance r0           r0pu     p.u.
<!-- p.15 -->

    Table 1.4: Type Basic Data: Zero sequence impedance: YN-YN; with internal delta winding

                                                    Input                Param.    Unit
    Zero sequence impedance
                                                    HV-SHC-Voltage uk0   uk0hls    %
                                                    (LV short-circuit)
    Short-Circuit Voltage uk0 and                   HV-SHC-Voltage       ur0hls    %
       SHC-Voltage Re(uk0)                          Re(uk0)
                                                    (LV short-circuit)
                                                    HV-SHC-Voltage uk0   uk0hlo    %
                                                    (LV open)
                                                    HV-SHC-Voltage       ur0hlo    %
                                                    Re(uk0)
                                                    (LV open)
                                                    LV-SHC-Voltage uk0   uk0lho    %
                                                    (HV open)
                                                    LV-SHC-Voltage       ur0lho    %
                                                    Re(uk0)
                                                    (HV open)
                                                    HV-SHC-Voltage uk0   uk0hls    %
                                                    (LV short-circuit)
    Short-Circuit Voltage uk0 and                   HV-Ratio X0/R0       xtr0hls   %
             X0/R0 Ratio                            (LV short-circuit)
                                                    HV-SHC-Voltage uk0   uk0hlo    %
                                                    (LV open)
                                                    HV-Ratio X0/R0       xtr0hlo   %
                                                    (LV open)
                                                    LV-SHC-Voltage uk0   uk0lho    %
                                                    (HV open)
                                                    LV-Ratio X0/R0       xtr0lho   %
                                                    (HV open)
                                                    HV-Reactance x0      x0puhls   p.u.
                                                    (LV short-circuit)
    Reactance in p.u. and                           HV-Resistance r0     r0puhls   p.u.
      Resistance in p.u.                            (LV short-circuit)
                                                    HV-Reactance x0      x0puhlo   p.u.
                                                    (LV open)
                                                    HV-Resistance r0     r0puhlo   p.u.
                                                    (LV open)
                                                    LV-Reactance x0      x0pulho   p.u.
                                                    (HV open)
                                                    LV-Resistance r0     r0pulho   p.u.
                                                    (HV open)

#### 1.3.1 Positive sequence impedance

If r1pu and x1pu are available as inputs on the Basic Data page of the transformer type:
                                        p
                                uktr = r1pu2 + x1pu2 · 100 %                               (68)

                                         pcutr = r1pu · 1000 · Sr                          (69)
<!-- p.16 -->

Accordingly, if tap dependent, r1putmn, r1putmx and x1putmn, x1putmx are available as inputs
on the Load Flow page, Tap Changer tab of the type.

For the minimum tap:                     p
                              uktmn =     r1putmn2 + x1putmn2 · 100 %                      (70)
                                    pcutmn = r1putmn · 1000 · strn                         (71)

For the maximum tap:
                                         p
                              uktmx =     r1putmx2 + x1putmx2 · 100 %                      (72)

                                    pcutmx = r1putmx · 1000 · strn                         (73)

#### 1.3.2 Zero sequence impedance

The two additional input options for zero sequence impedance are available via the options page
in the type: Short-Circuit Voltage uk0 and X0/R0 Ratio and Reactance in p.u. and Resistance
in p.u. Based on the combination of selections of Internal Delta Winding and vector groups for
the HV and LV sides, there are two situations:

1. If Internal Delta Winding is not ticked or vector group is not YN-YN:

If uk0tr and x0tor0 are available as inputs on the Basic Data page of the transformer type:
                                                p
                             r0pu = uk0tr/100/ 1 + x0tor02 p.u.                             (74)
                                       s        2
                                           uk0tr
                               x0pu =               − r0pu2 p.u.                            (75)
                                            100

Accordingly, if tap dependent, uk0tmn, uk0tmx and x0tor0tmn, x0tor0tmx are available as
inputs on the Load Flow page, Tap Changer tab of the type.

For minimum tap:                               p
                          r0putmn = uk0tmn/100/ 1 + x0tor0tmn2 p.u.                        (76)
                                      s        2
                                         uk0tmn
                            x0putmn =              − r0putmn2 p.u.                         (77)
                                           100

For maximum tap:                               p
                          r0putmx = uk0tmx/100/ 1 + x0tor0tmx2 p.u.                        (78)
                                      s        2
                                         uk0tmx
                            x0putmx =              − r0putmx2 p.u.                         (79)
                                           100

If r0pu and x0pu are available as inputs on the Basic Data page of the transformer type:
                                        p
                               uk0tr = r0pu2 + x0pu2 · 100 %                               (80)

                                           ur0tr = r0pu · 100 %                            (81)
                                                     x0pu
                                          x0tor0 =          p.u.                           (82)
                                                     r0pu
Accordingly, if tap dependent, r0putmn, r0putmx and x0putmn, x0putmx are available as inputs
on the Load Flow page, Tap Changer tab of the type.
<!-- p.17 -->

For minimum tap:                          p
                             uk0tmn =         r0putmn2 + x0putmn2 · 100 %                        (83)
                                      uk0rtmn = r0putmn · 100 %                                  (84)
                                                      x0putmn
                                      x0tor0tmn =                p.u.                            (85)
                                                      r0putmn

For maximum tap:                          p
                              uk0tmx =        r0putmx2 + x0putmx2 · 100 %                        (86)
                                      uk0rtmx = r0putmx · 100 %                                  (87)
                                                  x0putmx
                                      x0tor0tmx =                p.u.                            (88)
                                                  r0putmx

2. If Internal Delta Winding is ticked and vector group is YN-YN:

If uk0(hls,hlo,lho) and xtr0(hls,hlo,lho) are available as inputs on the Basic Data page of the trans-
former type:                                            q
                               r0puhls = ur0hls /100/1 + xtr02hls p.u.                           (89)
                                                    q
                              r0puhlo = ur0hlo /100/ 1 + xtr02hlo p.u.                           (90)
                                                    q
                              r0pulho = ur0lho /100/ 1 + xtr02lho p.u.                           (91)
                                      p
                            x0puhls = (uk0hls /100)2 − (r0puhls )2 p.u.                          (92)
                                      p
                            x0puhlo = (uk0hlo /100)2 − (r0puhlo )2 p.u.                          (93)
                                      p
                            x0pulho = (uk0lho /100)2 − (r0pulho )2 p.u.                          (94)
                                         q
                                uk0hls = r0pu2hls + x0pu2hls · 100 %                             (95)
                                         q
                                uk0hlo = r0pu2hlo + x0pu2hlo · 100 %                             (96)
                                         q
                                uk0lho = r0pu2lho + x0pu2lho · 100 %                             (97)

                                         uk0hls = r0puhls · 100 %                                (98)
                                         uk0hlo = r0puhlo · 100 %                                (99)
                                         uk0lho = r0pulho · 100 %                               (100)
                                                     x0puhls
                                         xtr0hls =             p.u.                             (101)
                                                     r0puhls
                                                     x0puhlo
                                         xtr0hlo =             p.u.                             (102)
                                                     r0puhlo
                                                     x0pulho
                                         xtr0lho =             p.u.                             (103)
                                                     r0pulho
<!-- p.18 -->

### 1.4 Nominal power and current

The following PowerFactory parameter are available and displayed in the transformer dialogue
and can also be used in scripts or on the flexible data page:

    • Inom h, Inom l are the nominal currents in kA

    • Snom is the nominal power in MVA

When e.g. a characteristic is defined for the rating factor, the actual values (considers charac-
teristics) can be accessed as follow:

    • Inom h a and Inom l a are the actual nominal currents in kA

    • Snoma is the actual nominal power in MVA

It is noted that Inom h, Inom l, Inom h a and Inom l a do not take into account the actual tap
position, i.e. they are calculated assuming neutral tap position. The actual tap is instead taken
in consideration by the calculation parameters Inom HV and Inom LV , depending on the tap
dependent rating configuration, see section 1.4.1.

#### 1.4.1 Nominal current

The calculation of the nominal currents depends whether a thermal ratings object is selected
or not and are tap dependent, according with the selected tap configuration. The nominal
currents (calculation parameters) Inom HV and Inom LV are used to calculate the loading of
the transformer.

If a thermal ratings object is selected, the nominal currents are determined as follows:

    • if the continuous rating is entered in MVA:

                                                 ContRating · ntnum
                                      Inom HV =    √
                                                     3 · Un(bushv)
                                                 ContRating · ntnum
                                       Inom LV =    √
                                                      3 · Un(buslv)

    • if the continuous rating is entered in %:

                               Inom HV = ContRating/100 · Ir,HV · ntnum
                                Inom LV = ContRating/100 · Ir,LV · ntnum

where Un(bushv) and Un(buslv) are the busbar line-line nominal voltages in kV at the high and low
voltage side and the rated currents Ir,HV , Ir,LV (see equation (3)).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

If a thermal ratings object is not selected, the nominal currents are calculated as:
<!-- p.19 -->

                  Inom HV = ratf ac · AddRatF actM easT ab · Ir,HV,tap · ntnum
                                                                                           (104)
                   Inom LV = ratf ac · AddRatF actM easT ab · Ir,LV,tap · ntnum

where

    • ratf ac is the rating factor of the transformer, defined on the element Basic Data page
    • AddRatF actM easT ab is the additional rating factor (only if a measurement table for the
      tap changer is defined in the element Load flow advanced page, otherwise = 1)
    • ntnum is the number of parallel transformers, defined on the element Basic Data page

The tap dependent rated currents Ir,HV,tap and Ir,LV,tap are calculated depending on the type
parameter iTaploading (Tap dependent rating - Configuration):

    • No dependency (Constant current)
      The rated current is constant and independent of the tap position:
                                                      Sr
                                     Ir,HV,tap = √           = Ir,HV kA
                                                   3 · Ur,HV
                                                                                           (105)
                                                      Sr
                                     Ir,LV,tap = √           = Ir,LV kA
                                                   3 · Ur,LV

    • Full Capacity Below Normal (FCBN)
      The rated current is decreased for taps resulting in voltage above normal and increased
      for taps resulting in voltage below normal. If supplied with the voltage corresponding to
      the actual tap position, the transformer will supply full capacity (rated MVA) at each tap
      position:
                                                           Sr
                                      Ir,HV,tap = √                     kA
                                                    3 · Ur,HV · |tHV |
                                                                                           (106)
                                                          Sr
                                      Ir,LV,tap = √                    kA
                                                    3 · Ur,LV · |tLV |

    • Reduced Capacity Below Normal (RCBN)
      The rated current is decreased for taps resulting in voltage above normal. It is constant
      and equal to rated current for taps resulting in voltage below normal. If supplied with the
      voltage corresponding to the actual tap position, the transformer will supply full capacity
      (rated MVA) for taps resulting in voltage above normal, but reduced capacity for taps
      resulting in voltage below normal:
         – tap position above neutral tap position:

                                                            Sr
                                         Ir,HV,tap = √                     kA
                                                       3 · Ur,HV · |tHV |
                                                                                           (107)
                                                             Sr
                                         Ir,LV,tap = √                    kA
                                                       3 · Ur,LV · |tLV |
         – tap position below neutral tap position:

                                                         Sr
                                        Ir,HV,tap = √           = Ir,HV kA
                                                      3 · Ur,HV
                                                                                           (108)
                                                         Sr
                                        Ir,LV,tap = √           = Ir,LV kA
                                                      3 · Ur,LV
<!-- p.20 -->

where

                                                                                                !
                                      dutap HV
    tHV = 1 + (tap HV − nntap0 HV ) ·          ·          cos(phitr HV ) + j · sin(phitr HV )
                                         100
                                                                                                (109)
                                                                                            !
                                            dutap LV
    tLV = 1 + (tap LV − nntap0 LV ) ·                ·   cos(phitr LV ) + j · sin(phitr LV )    (110)
                                               100

and

     • nntap0 HV is the neutral tap position defined in the type for the HV side
     • dutap HV is the additional voltage per tap defined in the type for the HV side
     • phitr HV is the phase of dutap defined in the type for the HV side

     • tap HV is the actual HV tap position in the calculation or simulation
     • nntap0 LV is the neutral tap position defined in the type for the LV side
     • dutap LV is the additional voltage per tap defined in the type for the LV side

     • tap LV is the actual LV tap position in the calculation or simulation
     • phitr LV is the phase of dutap defined in the type for the LV side
     • Sr , Ur,HV and Ur,LV are defined in table 1.1

If the tap changer is not defined at one side, then the corresponding of equations 108 is always
used at that side.

#### 1.4.2 Nominal power

The nominal power (Snon) and also the corresponding actual value (Snon a) are defined as
follow:

When no thermal ratings object is selected:

                                      Snom = Sr · ntnum · ratf acn
                                   Snom a = Sr · ntnum · ratf acn a

where:

     • Sr is the rated apparent power, see also table 1.1

     • ntnum is the number of parallel transformers, defined on the element Basic Data page.
     • ratf acn is the rating factor at neutral tap position without consideration of possible defined
       characteristics.
     • ratf acn a is the actual rating factor incl. defined characteristics.
<!-- p.21 -->

In case of a thermal ratings object is selected:

                                              √
                                    Snom =        3 · Un(bushv) · Inom HV
                                 Snom a = Snom

where:

    • Inom HV is the nominal current at high voltage side, see section 1.4.1.

    • Un(bushv) is the busbar line-line nominal voltages in kV at the high voltage side.

## 2 Tap Changer Model

### 2.1 Description

The tap changer is represented by an additional, ideal transformer connected to either the HV
or LV side (see Figure 2.1 and Figure 2.2). For most applications, the winding ratio of this
transformer is real and is defined by the actual tap position (in number of steps) multiplied by
the additional voltage per step.

             Figure 2.1: Transformer model with tap changer modelled at the HV side

             Figure 2.2: Transformer model with tap changer modelled at the LV side

Phase-shifting transformers are modelled by a complex ratio using a complex value, du, which
is expressed as:
                            du = dutap (cos(phitr) + j · sin(phitr))                   (111)
This is illustrated for the asymmetrical tap changer model in Figure 2.3.
<!-- p.22 -->

             Figure 2.3: Complex tap changer model (asymmetrical) in PowerFactory

For the symmetrical phase shifter, as illustrated in Figure 2.4, du1 and du2 are expressed as:

                                                          dutap
                                              du1 = j ·                                    (112)
                                                            2
                                                          dutap
                                             du2 = −j ·                                    (113)
                                                            2

             Figure 2.4: Complex tap changer model (symmetrical) in PowerFactory

PowerFactory provides two ways of defining a phase-shifting transformer:

    1. In the type (Basic Data page): by entering the magnitude (dutap ) and angle (phitr) of the
       additional voltage per tap step; or
<!-- p.23 -->

    2. In the element (Load Flow page; option According to Measurement Report and associated
       table): by defining the magnitude (U + dutap ) and angle (ΦU ) at each individual tap step.
       Refer to Section 3.2 for further details.

### 2.2 Type data

The type data inputs available for the tap changer are listed in Table 2.1.

                                Table 2.1: Load Flow tap changer data

    Parameter              Description                                               Unit
    Type                   Type of phase shifter                                     -
    At side                Side at which the tap changer is modelled                 -
    Additional voltage     Additional voltage per tap                                %
    per tap
    Phase of du            Constant phase between fixed voltage and additional       deg
                           voltage of the winding (parameter phitr in Figure 2.3)
    Neutral/min./max.      Range of possible positions for the tap changer. At the   -
    position               neutral position, the winding ratio corresponds to the
                           ratio of the rated voltages.

#### 2.2.1 Tap changer with two taps

The transformer tap model supports the definition of two taps, which may have differing types:

     • Ratio/Asym. Phase Shifter

     • Ideal Phase Shifter
     • Symmetrical Phase Shifter

##### 2.2.1.1 Ideal phase shifter

If this option is selected for the tap changer type, the magnitude of the voltage will not be
changed, only the angle. The parameter dphitap or/and dphitap2 should not be set to 0◦ , 180◦
or −180◦ . This model is illustrated in Figure 2.5.

If the tap is on the HV side, the complex transformer ratio is calculated as follows:

                      thv = cos(nntapint · dphitap) + j · sin(nntapint · dphitap)           (114)

If the tap is on the LV side:

                      tlv = cos(nntapint · dphitap) + j · sin(nntapint · dphitap)           (115)
<!-- p.24 -->

                                     Figure 2.5: Ideal phase shifter

##### 2.2.1.2 Symmetrical phase shifter

If this option is selected for the tap changer type, the parameter dphitap will be automatically
set to 90◦ . A second tap definition is not available. The complex transformer ratio is calculated
as shown for the following cases:

    1. If tap changer 1 is modelled at the HV side:

                                                    du
                            thv = 1 + nntapint ·       · (cos(phitr) + j · sin(phitr))      (116)
                                                     2
       with phitr = 90◦
       and for the opposite tap at the LV side:

                                                    du
                            tlv = 1 − nntapint ·       · (cos(phitr) + j · sin(phitr))      (117)
                                                     2

    2. If tap changer 1 is modelled at the LV side:

                                                    du
                            tlv = 1 + nntapint ·       · (cos(phitr) + j · sin(phitr))      (118)
                                                     2

       with phitr = 90◦
       and for the opposite tap at the HV side:

                                                    du
                            thv = 1 − nntapint ·       · (cos(phitr) + j · sin(phitr))      (119)
                                                     2

This model is illustrated in Figure 2.6.
<!-- p.25 -->

                                 Figure 2.6: Symmetrical phase shifter

Example: symmetrical phase shifter

    • Tap changer 1 modelled at HV side
    • Type set to Sym. Phase Shifter
    • dutap > 0 and tap position > neutral position

The absolute angle change between the HV and LV sides is calculated as follows:
                                                                          
                                                          nntapint · dutap
                     phi(ulv ) − phi(uhv ) = 2 · arctan                                      (120)
                                                                 2

A positive tap position (tap > neutral) leads to a negative voltage angle at the LV side.

##### 2.2.1.3 Transformer with two tap changers

If two tap changers are defined, the complex transformer ratios are calculated as follows:

                                           du
                     ttap1 = 1 + nntapint ·     · (cos(phitr) + j · sin(phitr))              (121)
                                             2
                                             du2
                     ttap2 = 1 + nntap2int ·       · (cos(phitr2) + j · sin(phitr2))
                                               2

If the second tap changer is an ideal phase shifter, the corresponding tap (ttap2 ) is calculated
according to:

                  ttap2 = cos(nntap2int · dphitap2) + j · sin(nntap2int · dphitap2)          (122)

and with the relative tap positions:

                                      nntapint = nntap0 − nntap                              (123)
                                     nntap2int = nntap02 − nntap2

The transformer ratios for the HV and LV sides are calculated as follows:
<!-- p.26 -->

    1. If both tap changers are modelled at the HV side:

                                                thv = ttap1 · ttap2                            (124)
                                                    tlv = 1

    2. If both tap changers are modelled at the LV side:

                                                thv = 1                                        (125)
                                                    tlv = ttap1 · ttap2

    3. If tap changer 1 is at the HV side and tap changer 2 is at the LV side:

                                                       thv = ttap1                             (126)
                                                       tlv = ttap2

    4. If tap changer 1 is at the LV side and tap changer 2 is at the HV side:

                                                       thv = ttap2                             (127)
                                                       tlv = ttap1

The internal voltages and currents are transferred accordingly:
                                                       uhv
                                              u′ hv =                                          (128)
                                                        thv
                                               i′ hv = ihv · t∗hv

and for the LV-side voltage:
                                                       ulv
                                               u′ lv =                                         (129)
                                                        tlv
                                                i lv = ilv · t∗lv
                                                 ′

##### 2.2.1.4 Tap dependent impedance

Data relating to the tap dependent impedance can be entered when the Tap dependent impedance
option in the type has been selected. Parameters that can be considered to be tap dependent
are the short-circuit impedances and copper losses (short-circuit resistance) in the positive- and
zero sequence systems. For tap positions between minimum and neutral, and between neutral
and maximum, tap dependent parameters are interpolated using splines.

Transformer type Load Flow tap dependent impedance data is shown in Table 2.2.

                        Table 2.2: Load Flow Tap dependent impedance data

    Parameter           Description                                                     Unit
    Reactance x1        Positive sequence reactance (at min. and max. tap positions)    p.u.
    Resistance r1       Positive sequence resistance (at min. and max. tap positions)   p.u.
    Reactance x0        Zero sequence reactance (at min. and max. tap positions)        p.u.
    Resistance r0       Zero sequence resistance (at min. and max. tap positions)       p.u.
    Ratio X0/R0         Ratio X0/R0 (at min. and max. tap positions)                    p.u.
<!-- p.27 -->

##### 2.2.1.5 Zero sequence magnetising admittance calculation

The zero sequence magnetising admittance is always calculated from uk0 at the neutral position
of the transformer type (independent of the Measurement Report or whether the option Tap
dependent impedance is enabled). For a transformer with the option Internal Delta Winding
ticked, the zero sequence magnetising admittance is ignored. In such cases, the calculated
zero sequence impedance for the internal delta winding (tertiary winding) is used instead.
<!-- p.28 -->

## 3 Load Flow Analysis

The Load Flow Calculation in PowerFactory uses the detailed model of the transformer; i.e. all
shunt and branch impedances are considered appropriately in the positive- and zero sequence
systems.

As the tap changer is of particular interest in load flow calculations, data relating to the tap
changer is entered as follows:

    • On the Load Flow page of the transformer element: operational limits, control data and
      measurement report;
    • On the Load Flow page of the transformer type: tap changer positions and tap-dependent
      impedance.

The following controls are included:

According to Measurement Report If this option is enabled, then instead of using the type
    data for the tap-dependent transformer values, the Measurement Report defined in the
    element is used (see Section3.2) .

Tap Position Tap position used during the load flow calculation. If Automatic Tap Changing is
     ticked, this value corresponds to the initial tap position.

In addition, there are two tap changer controllers available (if they are also enabled in the type).
They can be set to simultaneously control active power and voltage, or active power and reactive
power (other combinations are not possible). Each controller has the option Automatic Tap
Changing, which activates automatic tap adjustment (see Section 3.3).

### 3.1 Operational limits for tap changer

Operational limits for the tap can be optionally defined in the transformer element Load Flow
page. A characteristic can be applied to the operational limits. The operational tap limits must
be within the minimum and maximum tap positions defined in the transformer type, otherwise a
warning message is printed in the output window.

Before running a load flow, it is checked that the actual tap position is within the minimum
and maximum tap positions defined in the type and within the operation limits. If the initial tap
position is outside the type limits, it is forced to the limit and a warning message is printed in the
output window. If the initial tap position is outside the operational limits a warning message is
printed in the output window, but the initial tap position is not changed as long as it is within the
type limits.

During the load flow calculation, the actual tap position is constrained within the operational
limits if defined, otherwise it is constrained within the type limits for the tap.

### 3.2 Measurement report

This can be used for the precise definition of a tap changer. It allows all tap-dependent param-
eters to be entered per tap step. If the option According to measurement report is ticked, the
<!-- p.29 -->

corresponding type parameters are overwritten by their respective element parameters. The
input parameters are described in Table 3.1.

                     Table 3.1: Measurement report data (transformer element)

    Parameter      Description                                                         Unit
    Voltage        Voltage at tap position i                                           kV
    Angle          Absolute tap angle (parameter ΦU in Figure 2.3)                     deg
    uk             Short-circuit voltage of the transformer                            %
    PCu            Copper losses                                                       kW
    Add. rating    Rating factor for consideration of tap-dependent transformer        p.u.
    Factor         rating. The additional rating factor is multiplied by the general
                   rating factor (Rating Factor on the Basic Data page)
    uk0            Short-circuit voltage of the transformer, zero sequence (Only       %
                   available if button Include Zero-Sequence Impedance has
                   been pressed)
    ur0            Short-circuit voltage of the transformer, zero sequence             %
                   (real part) (Only available if button Include Zero-Sequence
                   Impedance has been pressed)

The following points should be noted regarding the zero sequence impedance, uk0 and ur0, in
the Measurement report:

    1. If the transformer type options Internal Delta Winding and Tap dependent impedance are
       disabled:
           • The column uk0 is set to the value of uk0tr (absolute uk0) from the transformer type;
           • The column ur0 is set to the value of ur0tr (resistive part ukr0) from the transformer
             type.
    2. If the transformer type option Internal Delta Winding is disabled and Tap dependent impedance
       is enabled:
           • The column uk0 is set to the corresponding spline-interpolated value of uk0 (at tap)
             from the transformer type;
           • The column ur0 is set to the corresponding spline-interpolated value of ur0 (at tap)
             from the transformer type.
    3. If the transformer type option Internal Delta Winding is enabled and the option Tap depen-
       dent impedance is disabled:
           • The column uk0 is set to the value of the calculated uk0 (absolute uk0) from the
             transformer type;
           • The column uk0r is set to the value of the calculated ur0 (resistive part ukr0) from
             the transformer type.

### 3.3 Automatic tap changer control

This is activated by setting the corresponding option for both Controller 1 or Controller 2 on
the Load Flow page of the transformer element. Additionally, automatic tap adjustment can be
globally enabled or disabled via the Load Flow Calculation command (ComLdf ).

The following inputs are common for this option:
<!-- p.30 -->

Tap Changer It has the two following options:

          • continuous: An ideal, continuous tap changer is assumed. As a result, the tap con-
            troller can ideally comply with the specified control condition. This option is useful for
            voltage regulators in distribution systems having a very large number of tap steps or
            for thyristor-controlled tap changers. In this case, the corresponding voltage or power
            range settings are disregarded.
          • discrete: Standard option. Only integer tap positions are considered, as well as the
            corresponding voltage or power range settings.
Controlled Node is at This control has the following options:
          • HV : Tap controls the HV side.
          • LV : Tap controls the LV side.
          • EXT : Follower mode. The tap changer follows the tap position of the selected Master
            transformer.
Control Mode The type of control for the tap. It has the following options:

          • V : Voltage control. For unbalanced load flow analysis, the controlled phase needs to
            be additionally defined (see Section 3.3.1).
          • Q: Reactive power control (see Section 3.3.2).
          • P: Active power control (only applicable to phase-shifters) (see Section 3.3.3).

#### 3.3.1 Voltage Control

The following inputs are valid for the voltage control:

Phase For unbalanced load flow analysis, the controlled phase needs to be additionally de-
    fined.

Setpoint Specifies how to enter the voltage setpoint and its range.
          • local: The Voltage Setpoint and voltage range settings (Lower Bound and Upper
            Bound) must be entered in the transformer dialogue.
          • bus target voltage: The voltage setpoint and voltage range settings (max./min. volt-
            age) are taken from the controlled busbar (topological search).

Remote Control Allows for the selection of a busbar different to that at the transformer termi-
    nals.
Voltage Setpoint Voltage reference.
Lower/Upper Bound Lower and upper bound of the voltage. In the case of discrete tap chang-
    ers, the tap control can drive the voltage into a permitted band. In the case of continuous
    tap changers, the tap controller ideally regulates to the reference point.
Compensation Different types of compensation are supported:
          • none
          • internal (LDC) line drop compensation: See Section 3.3.1.1).
          • external (LDC) line drop compensation: Via a Line Drop Compensation (StaLdc)
            object.
          • current compounding: See Section 3.3.1.2).
<!-- p.31 -->

The controller logic for a voltage-controlled tap is depicted in Figure 3.1.

                                       Figure 3.1: Voltage Control

where:

     • um is the measured voltage in p.u.

          a) uHV : when ‘Controlled Node is at’ is ‘HV’
          c) uLV : when ‘Controlled Node is at’ is ‘LV’
          d) uremote : for the remote-controlled node
                                              Tctrl
     • T 1 is the time constant: T 1 =
                                         Tminctrl · krelax
     • K is the controller factor: K = 100 · tapdirection

If ‘Remote Control’ is selected, the ‘Controlled Node at’ should be configured accordingly de-
pending on whether the selected node is on the HV, MV or LV side.

and

     • Tminctrl : is the fastest controller time constant of all automatic adjusted tap-changers and
       shunts
     • krelax: is the minimum controller relaxation factor parameter in the Load Flow command
       (Advanced Options page)

The tapdirection depends on where the tap changer is located and how it is configured. The
direction is negative (−1) when:

    a) cos(phitap) ∗ dutap < 0 and the controlled node is on the same side as the tap

    b) cos(phitap) ∗ dutap > 0 and the controlled node is on the opposite side to the tap

where phitap is the ‘Phase of du’ in degrees (phitr) and dutap is the additional voltage per tap
in %.

##### 3.3.1.1 Line Drop Compensation

Voltage control includes optional line drop compensation (LDC). This function controls the volt-
age at a remote busbar without measuring the voltage at that busbar. Instead, the value is
estimated by measuring the voltage at the HV or LV side of the transformer and simulating the
voltage drop across the line.
<!-- p.32 -->

The principle of line drop compensation is shown in Figure 3.2 and the corresponding trans-
former element input parameters are provided in Table 3.2.

                                  Figure 3.2: Line drop compensation

                       Table 3.2: Line drop compensation (for voltage control)

    Parameter               Description                                              Unit
    Current                 Primary CT current rating                                A
    transformer rating
    Voltage                 Ratio of the voltage transformer                         -
    transformer ratio
    RSet, XSet              LDC impedance, defined as the voltage drop at rated      V
                            current. It corresponds to the LDC impedance in Ω
                            multiplied by the secondary CT current rating.

##### 3.3.1.2 Current Compounding

Voltage control also includes an optional current compounding method, which controls the trans-
former voltage within acceptable limits, by increasing the voltage setpoint as the load current
increases.
<!-- p.33 -->

                Table 3.3: Current compounding compensation (for voltage control)

    Parameter            Description                                                       Unit
                         apparent current: Control is based on the magnitude of the
                         measured apparent current (see Figure 3.3). Note: Disabled
                         when the active component of the current feeds back.
    Compounding          active current: Control is based on the active component          -
                         of the measured current (see Figure 3.3).
                         reactive current: Control is based on the reactive
                         component of the measured current (see Figure 3.3).
                         apparent power : Control is based on the magnitude of the
                         measured apparent power. Note: Disabled when the active
                         component of the current feeds back.
                         active power : Control is based on the active component of
                         the measured power (see Figure 3.4).
                         reactive power : Control is based on the reactive
                         component of the measured power.
    V-Control-Curve      Pointer to voltage control curve (IntVctrlcurve).                 -
    Tolerance (+/-)      In the case of discrete tap changers, the tap control can drive   %
                         the control variable into a permitted band. In the case of
                         continuous tap changers, the tap controller ideally regulates
                         to the reference point.

         Figure 3.3: Current compounding based on apparent, active or reactive current
<!-- p.34 -->

                      Figure 3.4: Current compounding based on active power

Note The control curve is the same whether the control node is at the HV side or at the LV side.
However, the active and reactive power and current flows measured in PowerFactory depend
on the measurement side, as it can be seen in Figure 3.5.

                                                    S:bushv= 72,8 MVA
                                                    P:bushv= 70,0 MW
                                                    Q:bushv= 20,0 Mvar

                                                    S:buslv= 72,0 MVA
                                                    P:buslv= -70,0 MW
                                                    Q:buslv= -17,0 Mvar

               Figure 3.5: Power flow reported in PowerFactory at HV and LV sides
<!-- p.35 -->

Therefore, the measured power flows and currents are always considered as the flows from HV
to LV side (or HV to MV side in the case of three-winding transformers), as follows:

               
               
               
                   P :bushv      if Controlled Node at HV side
               
               
               
               
    P meas =       −P :busmv      if Controlled Node at MV side for 3-winding transformers         (130)
               
               
               
               
               
               
                   −P :buslv      if Controlled Node at LV side
               

The same equation 130 applies for reactive power, and for active and reactive currents. For
unbalanced load flow and RMS simulation the active and reactive power is always the total
power of all phases (neutral wire is ignored).
                                                      nphase
                                                       X
                                             Psum =            Pi
                                                       i=1
                                                      nphase
                                                       X
                                             Qsum =            Qi
                                                       i=1

For current compounding based on currents is dependent on the controlled note at phase set-
ting:

     • a, b or c: the corresponding phase current is used e.g. Iactive = |I a )| · cos(ϕUa ,Ia )
     • a-b, b-c, c-a:
         – for non-BI phase systems the phase-phase current/voltage is used e.g.
           Iactive = |I a−b | · cos(ϕUa−b ,Ia−b ) with
                                 √                          √
           I a−b = (I a − I b )/ 3 and U a−b = (U a − U b )/ 3
         – for BI phase systems the positive sequence current/voltage is used e.g.
           Iactive = |I 1 | · cos(ϕU1 ,I1 ) with
           I 1 = (I a − I b )/2. and U 1 = (U a − U b )/2.

     • Pos.Seq (positive sequence), only possible for 3-phase transformers: the positive se-
       quence current/voltage is used e.g. Iactive = |I 1 | · cos(ϕU1 ,I1 )

#### 3.3.2 Reactive Power Control

The following inputs are valid for the reactive power control:

Remote Control The flow through any selected cubicle or a boundary can be controlled.
Reactive Power Setpoint Reactive power setpoint in Mvar (Qset ).
Lower/Upper Bound Lower and upper bound of the reactive power. In the case of discrete tap
    changers, the tap control can drive the reactive power into a permitted band. In the case
    of continuous tap changers, the tap controller ideally regulates to the reference point.

The controller logic for a reactive power controlled tap is depicted in Figure 3.6.
<!-- p.36 -->

                                  Figure 3.6: Reactive Power Control

where:

     • Qm is the measured reactive power in Mvar
         1. QHV : when ‘Controlled Node is at’ is ‘HV’
         2. QM V : when ‘Controlled Node is at’ is ‘MV’ (for a 3-winding transformer)
         3. QLV : when ‘Controlled Node is at’ is ‘LV’
         4. Qremote : for ‘Remote Control’
                                              Tctrl
     • T 1 is the time constant: T 1 =
                                         Tminctrl · krelax
     • K is the controller factor: K = Kqctrl · tapdirection

and

     • Tminctrl : is the fastest controller time constant of all automatic adjusted tap-changers and
       shunts
     • krelax: is the minimum controller relaxation factor parameter in the Load Flow command
       (Advanced Options page)
     • Qset: is the reactive power setpoint

The tapdirection depends on where the tap changer is located and how it is configured. The
direction is negative (−1) when:

    a) cos(phitap) · dutap > 0 and the controlled reactive power is on the same side as the tap
    b) cos(phitap) · dutap < 0 and the controlled reactive power is on the opposite side to the tap

where phitap is the ‘Phase of du’ in degrees and dutap is the additional voltage per tap in %.

#### 3.3.3 Active Power Control

The following inputs are valid for the active power control:

Remote Control The flow through any selected cubicle or boundary can be controlled.
Active Power Setpoint Active power setpoint in MW.
Lower/Upper Bound Lower and upper bound of the active power. In the case of discrete tap
    changers, the tap control can drive the active power into a permitted band. In the case of
    continuous tap changers, the tap controller ideally regulates to the reference point.
<!-- p.37 -->

Active Power Participation Allows the control of active power flow as a percentage of the
     power flow through a (parallel) user-defined boundary. See Section 3.3.3.1.
       Participation factor The participation factor of the measured power flow of the selected
            boundary.
       Tolerance In the case of discrete tap changers, the tap control can drive the active power
            into a permitted band. In the case of continuous tap changers, the tap controller
            ideally regulates to the reference point.
       P measured at The user-defined boundary.

The controller logic for an active power controlled tap is depicted in Figure 3.7.

                                    Figure 3.7: Active Power Control

where:

     • Pm is the measured reactive power in MW
         1. PHV : when ‘Controlled Node is at’ is ‘HV’
         2. PM V : when ‘Controlled Node is at’ is ‘MV’ (for a 3-winding transformer)
         3. PLV : when ‘Controlled Node is at’ is ‘LV’
         4. Premote : for ‘Remote Control’
                                              Tctrl
     • T 1 is the time constant: T 1 =
                                         Tminctrl · krelax
     • K is the controller factor: K = Kpctrl · tapdirection

and

     • Tminctrl : is the fastest controller time constant of all automatic adjusted tap-changers and
       shunts
     • krelax: is the minimum controller relaxation factor parameter in the Load Flow command
       (Advanced Options page)
     • Pset : is the active power setpoint

The tapdirection depends on where the tap changer is located and how it is configured. The
direction is negative (−1) when:

    a) sin(phitap) · dutap > 0 and the controlled active power is on the same side as the tap
    b) sin(phitap) · dutap < 0 and the controlled active power is on the opposite side to the tap

where phitap is the Phase of du in degrees (phitr) and dutap is the additional voltage per tap
in %. If configured to be an ideal phase shifter, phitap is the additional angle per tap in degrees
(dphitap)(dutap = 0.01).
<!-- p.38 -->

##### 3.3.3.1 Active Power Participation

Below there is an example of the use of active power participation control. The first figure 3.8
shows the load flow solution without any control, and the set tap position at zero. In the second
figure, 3.9, the transformer tap is set to carry 100% of the power measured at the Line on bus
T0. The solution brings the tap position of the transformer to 0.49.

                               Figure 3.8: No Active Power Participation

                     Figure 3.9: Tap control through active power participation

#### 3.3.4 Controller Input Parameters

There is usually more than one possible solution to a load flow problem considering automatic
tap changer control. In meshed networks in particular, several transformers can control the
<!-- p.39 -->

voltage in certain areas. In the case of parallel transformers, the problem can usually be solved
by operating the two parallel transformers in master-follower mode.

In a general configuration however, especially when parallel transformers have different short-
circuit impedances or different tap steps, the steady-state network solution cannot be easily
obtained. PowerFactory addresses this problem by allowing the user to enter a controller time
constant, specifying the speed of control actions and hence the participation of several trans-
formers regulating the voltage at the same busbar.

The approach is based on controller block diagrams according to Figure 3.10. In the case of
flow controllers (P-/Q-control), the controller sensitivity translating a power mismatch into an
equivalent turns-ratio percentage can be entered additionally.

In the load flow algorithm, which only considers steady-state conditions, controller time con-
stants and sensitivities are translated into equivalent participation factors.

                       (a)                                            (b)

                 Figure 3.10: Principle of simulated dynamic control for V and P/Q

The controller input parameters for the transformer element are described in Table 3.4.

                             Table 3.4: Dynamic and static control parameters

      Parameter                   Description                                    Unit
      Controller time             Time constant of the controller                s
      constant
      Controller                  Estimated sensitivity of active power flow     tap/MW
      sensitivity dtap/dP         towards tap changer variations
      Controller                  Estimated sensitivity of reactive power flow   tap/Mvar
      sensitivity dtap/dQ         towards tap changer variations

Hint: The controller sensitivities can be calculated directly from the Load Flow Sensitivities com-
mand (ComVstab). However, it must be noted, that the quantities calculated by this command
are the inverse of the controller sensitivities. Thus,

                                                        1
                                            Kpctrl =                                         (131)
                                                     dP dtap
                                                        1
                                            Kqctrl =
                                                     dQdtap

Where:
<!-- p.40 -->

    • Kpctrl is the Controller sensitivity dtap/dP in tap/MW

    • dP dtap is the Branch Sensitivity dPbranch/dtap in MW/tap calculated by the Load Flow
      Sensitivities command.
    • Kqctrl is the Controller sensitivity dtap/dQ in tap/Mvar
    • dQdtap is the Branch Sensitivity dQbranch/dtap in Mvar/tap calculated by the Load Flow
      Sensitivities command.

#### 3.3.5 Tap Hunting Detection

To improve the outer loop convergence, automatic tap hunting detection is available in the trans-
former models. For a discrete transformer tap, PowerFactory checks whether the control con-
dition can be fulfilled according to the setpoint (bounds). If for example, the upper and lower
bounds are too close, the transformer will not be able to maintain the control condition within
the bounds.

In the Load Flow Calculation command, Advanced Options page, the number of max. transitions
can be entered (default = 3).

A transition is defined according to the following criteria:

    • the voltage is above the upper bound of the setpoint and in the next iteration the voltage
      is below the lower bound (or vice versa)
    • the delta tap change is one

            Figure 3.11: PowerFactory Tap hunting detection for no. of transitions = 3

In addition the delta tap per load flow outer loop will be limited (if the load flow tap adjustment
method is set to stepped) e.g. in the case of large relaxation factors.
<!-- p.41 -->

                            Figure 3.12: PowerFactory Delta tap limitation

The delta tap per outer loop will be limited after the first transition.

### 3.4 Saturation characteristic

A saturation curve can be defined in the load flow page of the transformer type as current-
voltage RMS values. This same curve is also used for RMS simulations. It can also be used for
EMT simulations. This curve is often available from the manufacturer test report.

Note: Since the current waveform in saturated conditions is non-sinusoidal, the measured RMS
current value contains also harmonics. Therefore, the use of this saturation characteristic in
load flow and RMS simulations, which are based solely on fundamental frequency components,
has to be seen as an approximation.

### 3.5 Calculation Quantities

#### 3.5.1 Loading

The loading of the transformer is calculated as follows:

                                             Ibushv
                              loading h =            · 100 %
                                           Inom HV
                                             Ibuslv
                               loading l =          · 100 %
                                           Inom LV
                                 loading = max(loading h, loading l)       %

    • loading : Loading in %
    • loading h : Loading high voltage side in %
    • loading l : Loading low voltage side in %

    • Inom HV : Nominal current at the high voltage side in kA, see section 1.4.1
<!-- p.42 -->

    • Inom LV : Nominal current at the low voltage side in kA, see section 1.4.1

    • Ibushv : Magnitude of the current at high voltage terminal
    • Ibuslv : Magnitude of the current at low voltage terminal

For an unbalanced load flow calculation the highest current of all phases/neutral is used.

#### 3.5.2 Losses

The losses are calculated as follows:

                                      Table 3.5: Losses Quantities

              Quantity      Unit           Description                   Value
                P loss      MW             Losses (total)          = Pbushv + Pbuslv
                Qloss       Mvar      Reactive-Losses (total)      = Qbushv + Qbuslv
              P lossld      MW             Losses (load)          = P loss − P lossnld
              Qlossld       Mvar      Reactive-Losses (load)      = Qloss − Qlossnld
              P lossnld     MW           Losses (no load)            Gmload/1000
              Qlossnld      Mvar     Reactive-Losses (no load)      Xmload/1000

where Gmload and Xmload are calculated as:

                        Gmload = Re(umag · imag ∗ ) · Sr · ntnum · 1000   kW
                        Xmload = Im(umag · imag ∗ ) · Sr · ntnum · 1000   kvar

and

    • umag is the actual phasor voltage over the transformer magnetising branch in p.u.

    • imag is the actual phasor current over the transformer magnetising branch in p.u.

#### 3.5.3 Voltage Drop

                            Table 3.6: Voltage Drop Quantities, AC-model

        Quantity    Unit                  Description                 Value
           du       p.u.                 Voltage Drop                 = ubushv − ubuslv
          dupc       %                   Voltage Drop                 = du · 100
         dphiu      deg               Voltage Drop Angle              = ϕu,bushv − ϕu,buslv
          du1       p.u.      Positive Sequence Voltage Drop          = u1bushv − u1buslv
         du1pc       %        Positive Sequence Voltage Drop          = du1 · 100
         dphiu1     deg     Positive Sequence Voltage Drop Angle      = ϕu1,bushv − ϕu1,buslv
<!-- p.43 -->

ubushv and ubuslv are the corresponding terminal voltage in p.u. based on the rated voltage of
the terminal. ϕu,bushv and ϕu,buslv the terminal voltage angle in deg. For an unbalanced load
flow du, dupc, dphiu is per phase available, e.g. c : dupc : B.

### 3.6 Calculation parameters for linear DC Load Flow

#### 3.6.1 Loading

The loading of the transformer is calculated as follows:

                                           |Pbushv |
                               loading h =            · 100 %
                                           Pnomhv
                                           |Pbuslv |
                               loading l =           · 100 %
                                           Pnomlv
                                 loading = max(loading h, loading l)   %

where:

    • Pbushv : Active power at high voltage side
    • Pbuslv : Active power at low voltage side
    • Pnomhv : Nominal power at high voltage side
    • Pnomlv : Nominal power at low voltage side

The nominal power is determined as follow when no thermal ratings object is defined:

                  √
    • Pnomhv =        3 · Un(bushv) · Inomhv
                 √
    • Pnomlv =       3 · Un(buslv) · Inomlv

with the nominal currents of the transformer Inomhv and Inomlv (see equation (104)).
Un(bushv) and Un(buslv) are the busbar line-line nominal voltages in kV at the high and low voltage
side.

If a thermal ratings object is used, the nominal power is calculated using the parameter ContRating
and Un(bushv) and Un(buslv) as:

    • if the continuous rating is entered in MVA:

                               Pnomhv = Pnomlv = ContRating · ntnum        MW

    • if the continuous rating is entered in %:
                              √
                    Pnomhv = 3 · Un(bushv) · ContRating/100 · Ir,HV · ntnum MW
                              √
                    Pnomlv = 3 · Un(buslv) · ContRating/100 · Ir,LV · ntnum MW

where the rated currents Ir,HV and Ir,LV are defined in equation (3) at section 1.1.

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition
<!-- p.44 -->

#### 3.6.2 Losses

Losses are not calculated in the linear DC Load Flow.

## 4 Short-Circuit Analysis

Two-winding transformer are considered with their respective equivalent circuit diagrams as
described in Section 1. Depending on the short-circuit calculation method used, additional
considerations apply, as described below.

### 4.1 VDE/IEC Short-Circuit

For short-circuit calculations according to IEC60909, the shunt impedances (magnetising re-
actance and iron losses) in the positive- and negative-sequence systems are neglected. The
remaining impedances are modified by correction factors (b:Kf ). For short-circuit calculations
according to IEC60909-2016, the correction factors are used only for the calculation of “Max.
Short-Circuit Currents”. For IEC60909-2001, the correction factors are always used. Transform-
ers with tap changers use the neutral tap position.

Transformers are treated as network transformers unless they are detected as unit transformers
for power station units. Power station units can be formed with either synchronous generators
or converter based generation, such as DFIGs or full-size converters. Please refer to the Pow-
erFactory User Manual for the configuration of the power station unit detection or the Technical
Reference of the Static Generator or Asynchronous Machine for additional information.

Note: Equations numbers below are given for IEC60909-2016.

For network transformers, equation (12a) is used for the calculation of the correction factors.
For unit transformers of synchronous generators, equations (22) or (24) are used, depending
on whether the transformer has an “On-Load Tap Changer” (t:oltc). For power station units with
converter based generation, the correction factors is kept at Kf = 1.

Long-term Operating Conditions

If the Long-term operating conditions before short-circuit are known (e:ilt op) option is enabled,
equation (12b) is used for network transformers. For this option to become effective, the “Unit
Transformer” (e:iblock) option must be disabled and the transformer must not be detected as a
unit transformer.

For unit transformers with on-load tap changers, the modified version equation of (22) is used
when calculating “Min. Short-Circuit Currents”. For this option to become effective, the trans-
former must be explicitly marked as “Unit Transformer” and must be detected as a unit trans-
former for synchronous generators.

If conditions are not met, the standard equations for network or unit transformers are used.

Note: Long-term operating conditions for power station unit transformers with on-load tap chang-
     ers are only effective when calculating according to IEC60909-2001, due to the additional
<!-- p.45 -->

        requirements for the calculation of “Min. Short-Circuit Currents” using IEC60909-2016.

### 4.2 Complete Short-Circuit

Transformers use the full equivalent circuit when calculating a short-circuit using the complete
method. If the short-circuit is initialised with a load flow calculation, the tap position will is taken
from the load flow solution. If the short-circuit is initialised without load flow, the configured tap
position is used.

### 4.3 ANSI Short-Circuit

For short-circuit calculations according to ANSI, the shunt impedances (magnetising reactance
and iron losses) in the positive- and negative-sequence systems are neglected. If no leakage
resistance is given, the resistance will be determined based on ANSI-provided typical X/R ratios.

### 4.4 IEC61363 Short-Circuit

For short-circuit calculations according to IEC61363, transformers are treated as described in
the standard.

## 5 RMS-Simulation

The model used by the RMS simulation is identical to the load flow model. However, tap con-
troller definitions are not considered. For the simulation of tap controllers, a separate dynamic
model must be defined that can be interfaced with the transformer using the input variable
nntapin (tap-input).

## 6 EMT-Simulation

For simulating non-linear, electromagnetic transients such as transformer inrush currents or
ferro-resonance, core saturation needs to be included in the model of the transformer. The
saturation can be defined in the transformer type, as described in Section 6.2.1. In addition,
depending on the frequencies involved in the transient simulation, the transformer model has
to account for the stray capacitances between windings and winding to ground. These can be
defined in the transformer element, as described in Section 6.1.1

### 6.1 Element data

#### 6.1.1 Stray capacitances

In high frequency EMT applications, e.g. switching or lightning studies, transformer capaci-
tances should be considered.
<!-- p.46 -->

The stray capacitances of a transformer do not only depend on the physical characteristics of
the transformer (i.e. the length of the windings, insulating material, core dimensions, etc) but
also on the installation environment as well (indoor or outdoor transformer; proximity to other
grounded components, walls, etc).

The following capacitances can be defined after ticking the Consider Capacitances option on
the EMT-Simulation page of the transformer element:

Capacitance HV to ground : applies to the positive- and zero sequence
Capacitance LV to ground : applies to the positive- and zero sequence
Capacitance HV-LV, positive sequence
Capacitance HV-LV, zero sequence

For typical values please refer to [6].

### 6.2 Type data

#### 6.2.1 Saturation characteristic

Figure 6.1 shows the equivalent model of a 2-winding, 3-phase transformer for the positive se-
quence. For simplicity, the tap changer is not illustrated in the Figure, however it is considered in
the model according to Figure 2.1, Figure 2.2 and Figure 2.3 as described in previous sections.

The excitation current of a transformer (no-load test) consists of an imaginary part, which is the
magnetising current flowing through the non-linear reactance XM 1 in Figure 6.1, and a smaller
real part flowing through the resistance RF e , which accounts for the excitation losses.

The non-linear magnetising reactance XM 1 represents the saturation characteristic of the trans-
former and is defined in the transformer type (EMT-Simulation page). The model supports the
following options, which are explained in detail in the following sections:

Linear : no saturation considered.
Two slope : the saturation curve is approximated by two linear slopes.
Polynomial : the saturation curve is approximated by a polynomial of user-defined order. The
     polynomial fits asymptotically into the piecewise-linear definition.
Current/Flux peak values : the user inputs current-flux peak values as a sequence of points
     and selects either piecewise-linear or spline interpolation.
Current/Voltage RMS values : the user inputs current-voltage RMS values as a sequence of
     points and selects piecewise-linear interpolation, Frolich or Modified Frolich data fitting.

      Figure 6.1: Positive sequence equivalent circuit of the 2-winding, 3-phase transformer
<!-- p.47 -->

The position of the magnetising branch in the equivalent model of Figure 6.1 is defined in terms
of the distribution of the leakage reactance and resistance (in the type, on the EMT Simulation
page). The default value is 0.5, which means that the total leakage impedance of the transformer
(short-circuit impedance) is equally distributed between the HV and LV windings. The user can
change the position of the magnetising branch in the transformer model by modifying these
factors accordingly.

Further, hysteresis modelling is also supported as described in section 6.2.3.

##### 6.2.1.1 Two slope and polynomial characteristic

Figure 6.2 shows the magnetising current-flux plots for the two slope and polynomial charac-
teristics. The input parameters of both plots are the same except for the saturation exponent,
which only applies to the polynomial characteristic. The input parameters are listed in Table 6.1.

                      Figure 6.2: Two slope and polynomial saturation curves
<!-- p.48 -->

         Table 6.1: Two-slope and polynomial saturation characteristic input parameters

    Parameter         Description                                                          Unit
    Knee Flux         Knee-point of asymptotic piecewise-linear characteristic. Typical    p.u.
                      value around 1.1 to 1.2 times the rated flux.
    Linear            Magnetising reactance for unsaturated conditions Lunsat .            p.u.
    (unsaturated)     In p.u. values, the linear reactance is equal to the reciprocal of
    reactance         the magnetising current (reactive part of the exciting current).
    Saturated         Magnetising reactance for saturated conditions Lsat .                p.u.
    reactance
    Saturation        Exponent of polynomial representation (ksat ). Typical values are    -
    exponent          9, 13, 15. The higher the exponent the sharper the saturation
                      curve.

The reciprocal of the p.u. unsaturated reactance is equal to the p.u. magnetising current (i.e.
the imaginary part of the exciting current). Therefore, PowerFactory automatically adjusts the
unsaturated reactance based on the no-load current and no-load losses entered on the Load
Flow page of the type, and vice-versa:
                                         s      2         2
                                   1         IM         Pexc
                                      =            −                                     (132)
                                  XM          IR         Sr
where:

IM : magnitude of the exciting current in the no-load test. This can be entered on the Load
     Flow page of the transformer type, under Magnetising Impedance; No Load Current (in
     %);
Pexc : excitation losses in the no-load test;
Ir , Sr : rated current and apparent power of the transformer, respectively.

The saturated reactance is also referred as the air-core reactance; it is fairly low compared to
the unsaturated reactance. Typical values for two-winding transformers are 1 to 2 times the
short-circuit inductance and 3 to 4 times for auto transformers [1].

The polynomial characteristic uses (133) to fit the curve asymptotically into the piecewise-linear
definition. The higher the exponent, the sharper the saturation curve:
                                                           !
                                                        k
                                      ΨM           ΨM sat
                              iM X =      · 1+                 p.u.                         (133)
                                      lM            Ψ0

where:

iM X : Current in p.u. through the magnetising reactance (as shown in Figure 6.3). This is
     the current (in p.u.) entered by the user in the transformer type; EMT-Simulation page,
     Saturation tab, Saturation Table (EMT);
ΨM : Magnetising flux in p.u.;
lM : Linear reactance in p.u.;
Ψ0 : This parameter is automatically calculated so that the polynomial characteristic fits the
     saturated reactance in full saturation and transits steadily into the piecewise-linear char-
     acteristic at the knee flux point in p.u..;
<!-- p.49 -->

ksat : Saturation exponent, i.e. polynomial degree.

This polynomial characteristic always lies underneath the corresponding linear representation.
At full saturation the polynomial characteristic is extended linearly. Compared to the two-slope
curve, it does not contain a singular point at the knee flux and therefore its derivative (magnetis-
ing voltage) is continuously defined.

Figure 6.3: Equivalent (per-unit) circuit of the 2-winding, 3-phase transformer (magnetising cur-
rent)

The per-unit values used for the definition of the saturation characteristic of the positive se-
quence model are referred to the following reference quantities:

    • Ur in kV: rated voltage of the (energising) winding, i.e. the winding used for the no-load
      test;
    • Sr in MVA: rated power of the (energising) winding;
            Sr
    • Ir = √        · 1000 A
            3 · Ur
                √
           Ur / 3
    • Ψr =            · 1000 Vs
           2πfnom
            2
            Ur            1
    • Lr =         ·          H
            Sr        2πfnom

                                                                
                                                       bmsat
                                                              − 1
                                                       bm         
                                                − ln 
                                                      (ksat + 1) 
                                                                   

                             Ψ0 = ΨM knee · e            ksat                p.u.             (134)

                                                                      ksat !
                                 bm                          ΨM knee
                         iknee =    · ΨM knee ·     1+                           p.u.         (135)
                                 ω0                           Ψ0

For Ψ(a, b, c) > ΨM knee :
                                                bmsat
                      iM X (a,b,c) = iknee +          · (Ψ(a,b,c) − ΨM knee )       p.u.      (136)
                                                 ω0

For Ψ(a, b, c) < −ΨM knee :
                                                bmsat
                     iM X (a,b,c) = −iknee +          · (Ψ(a,b,c) + ΨM knee )       p.u.      (137)
                                                 ω0
<!-- p.50 -->

otherwise:                                                                    ksat !
                                   bm                             Ψ(a,b,c)
                    iM X (a,b,c) =    · Ψ(a,b,c) ·       1+                              p.u.   (138)
                                   ω0                               Ψ0

and:
                         iM (a,b,c) = uM (a,b,c) · gm(a,b,c) + iM X (a,b,c)          p.u.       (139)

where gm(a,b,c) are available as input signals for EMT simulations and are initialised using gm,
which is defined as:
                                  gm = pf e/1000/strn p.u.                                 (140)

and:
                                                      curmg
                                           ymag =                p.u.                           (141)
                                                       100

                                            q
                                     bm =       ymag 2 − gm2 · ω0       p.u.                    (142)
or
                                                      ω0
                                            bm =              p.u.                              (143)
                                                     xmlin

                                         ω0 = 2 · π · fnom       rad/s                          (144)

                                                      1
                                        bmsat =           · ω0     p.u.                         (145)
                                                    xmair

                                                    ksat + 1
                                     ΨM knee =               · psi0     p.u.                    (146)
                                                      ksat
and xmair is the saturated (air core) reactance in p.u., psi0 is the knee flux in p.u. defined
in the type, and ksat is the saturation exponent. Please note the difference between the type
parameter psi0 used in equation 146 and the internally calculated parameter Ψ0 , see equation
134.

##### 6.2.1.2 Current-flux peak values

The saturation curve can also be defined in terms of measured current-flux values, and a choice
of either piecewise linear or spline interpolation is available.

The current-flux values in the table are peak values in p.u. In a power transformer with im-
pressed voltage, the magnetising flux in p.u. is equal to the magnetising voltage in p.u., thus
flux and voltage are interchangeable and the p.u. current-flux curve also represents a p.u.
current-voltage curve. Furthermore, it can be assumed that the applied voltage remains fairly√
linear during no-load tests, hence the ratio of RMS to peak values of the voltage is given by 2.

The magnetising current, on the other hand, is distorted (i.e. non-sinusoidal) because of the
saturation
       √ curve. Consequently, the ratio of RMS to peak value of the magnetising current is no
longer 2 and the user is required to enter true peak values in the table.
<!-- p.51 -->

The reference quantities of the p.u. values in the current-flux table are also referred to the peak
values of the corresponding nominal variables:
                                             √          Sr
                                      Ir =       2· √          · 1000     A
                                                        3 · Ur

                                                        √
                                             √      Ur / 3
                                      Ψr =       2·        · 1000         Vs
                                                    2πfnom

##### 6.2.1.3 Current-voltage RMS values

The saturation curve can also be defined in terms of measured current-voltage RMS values,
often directly available from manufacturer test reports. With this option the user does not have to
convert the available RMS current values to peak values, as required in the previous option. The
conversion to peak current values is handled internally in PowerFactory and a current-voltage
peak values table is generated. The user can choose to use a piecewise linear interpolation
between the peak value points.

The user can also specify a value for the final slope of the converted current-voltage peak values
used in the simulation, by defining the saturated reactance (air core reactance). If the final slope
is not defined, this is assumed to be equal to the slope of the last segment of the curve when
piecewise-linear interpolation is selected. Since the conversion between RMS and peak current
values is non-linear, the slope of the last segment of the curve is generally not known. The final
slope defined by the saturated reactance is not considered if higher than the slope of the last
segment of the curve.

Alternatively to the piecewise-linear interpolation, a curve can be fitted to the converted flux-
current peak value points according to the Frolich or Modified Frolich equation, defining the
general relation between flux and current according to equations 147 and 148 respectively:

                                                            i
                                                 Ψ=                                           (147)
                                                        a + b · |i|

                                                            i
                                         Ψ=                       √                           (148)
                                                 a + b · |i| + c · i

Note that the Frolich equation originally defines the relation between the flux density B and the
magnetizing force H for a magnetic material, but parameters a and b can be scaled to represent
the relationship between flux linkage and current, as in 147 and 148.

The Frolich equation implies that as the current increase toward infinite, the flux linkage tends
to an asymptotic value. For fluxes above this value, the flux-current relationship is not defined
and the Frolich equation cannot be used as it is. Instead, it is strongly recommended to define
the saturated reactance. In this case, the Frolich and Modified Frolich equations are adapted as
in 149 and 150 respectively:

                                                     i
                                         Ψ=                  + xsat · i                       (149)
                                                 a + b · |i|

                                                    i
                                   Ψ=                     √ + xsat · i                        (150)
                                         a + b · |i| + c · i
<!-- p.52 -->

where xsat is equal to the minimum between the specified saturated reactance parameter xmair
and the slope of the last segment of the converted flux-current peak value curve.

At least two points of the magnetization curve are needed for fitting the Frolich equation and at
least three points are needed for the modified Frolich equation. The modified Frolich equation
allows a better fitting to the measured points around the knee flux [4]. Fitting of the Frolich
equation is performed automatically, and the equation coefficients and mean square error can
be observed in the Flexible data of the Type (c:aFrolich, c:bFrolich, c:cFrolich, c:xsatFrolich,
c:mseFrolich).

The current-voltage RMS values are entered in p.u. of transformer nominal voltage and current.

The RMS current-voltage saturation curve is the same curve that can be independently defined
also in load flow calculation and RMS simulation, see section 3.4.

#### 6.2.2 Zero sequence magnetising reactance

The zero sequence magnetising current depends largely on the physical characteristics of the
transformer core (three-legged, five-legged, shell-type, etc.) and its vector group. Figure 6.4
shows the zero sequence equivalent circuit for a YNyn transformer (grounding impedances are
not shown). The magnetizing reactance XM 0 is always linear if the transformer has a three-limb
core. If the transformer has a five-limb core, the magnetizing reactance XM 0 is considered
equal to the positive sequence magnetizing reactance. If the transformer has a delta winding,
the magnetising impedance is neglected since in reality it is effectively short circuited by the
delta winding impedance (this impedance is much lower than the magnetising impedance).

                           RCu0,HV Xσ0,HV           RM0             Xσ0,LV RCu0,LV
                        U0,HV                                                    U0,LV
                                                    XM0

                                                          w1 : w2
        Figure 6.4: Zero sequence equivalent circuit of the 2-winding, 3-phase transformer

##### 6.2.2.1 Transformer with delta-connected windings

If the transformer has delta-connected windings, then any zero sequence excitation approx-
imates a zero sequence short-circuit, as the delta-connected winding short-circuits the zero
sequence current. In such cases there is no need to represent zero sequence saturation.

For a Yd-transformer the zero sequence leakage impedance distribution factors are hidden
when no saturation is defined. In this case, the zero sequence leakage impedance is attributed
all to the Y-side and the magnetizing branch is then short-circuited by the delta winding. Trans-
former energization in the presence of saturation can give rise to a zero-sequence current, also
with a pure positive-sequence magnetizing voltage. In reality part of this zero-sequence cur-
rent can flow in the grid. To reproduce this behaviour, when modelling saturation it is possible
to define the zero sequence leakage impedance distribution factors. When the zero sequence
leakage impedance is attributed all to the Y-side, the zero sequence current originating from
saturation circulates only in the delta winding. Attributing part of the zero sequence leakage
impedance to the d-side will result in part of the zero sequence current flowing into the grid. It is
<!-- p.53 -->

recommended to define these factors so that the zero-sequence magnetizing branch is located
at the terminals of the winding closest to the core.

##### 6.2.2.2 Transformer without delta-connected windings

If the transformer does not have delta-connected windings, then the zero sequence excitation
current is generally higher than the positive sequence excitation current and largely depends on
the core type.

To account for the higher zero sequence linear exciting current when no delta-connected wind-
ing is available, PowerFactory allows for the definition of a linear (unsaturated) zero sequence
magnetising impedance. This zero sequence magnetising impedance and its R/X ratio are de-
fined in the type, on the Load Flow page. The input parameters are displayed in the dialog
depending on the vector group (and are therefore hidden in cases where a delta-connected
winding has been selected).

To account for the core type dependency of the zero sequence saturation characteristic, the
transformer model supports the following two options on the EMT-Simulation page of the type:

3-Limb core: this option should be used for three-legged core designs. In this core type, the
     fluxes are roughly equal in the three legs and must therefore return outside the core
     through the air-gap and the tank. Because of the fact that the air-gap and the tanks are
     non-magnetic, the zero sequence magnetising current is almost linear and therefore the
     model uses the linear zero sequence magnetising impedance defined on the Load Flow
     page. In other words, zero sequence saturation effects are not considered.
5-Limb core: this option should be used for five-legged and shell-type cores. As the zero
     sequence fluxes return inside the core, the model uses the saturation characteristic (of
     the positive sequence) in the zero sequence magnetising reactance as well.

#### 6.2.3 Hysteresis modelling

Including hysteresis in the transformer model can result in increased accuracy when performing
some transient simulation studies, such as inrush current studies taking into account a residual
flux in the transformer core or studies on ferroresonance phenomena [8]. In [5] it is mentioned
that iron core laminations in modern transformers have much reduced losses compared to older
constructions and the hysteresis loops are very narrow. As a result, a simple hysteresis model
that can correctly reproduce the associated losses and damping contribution can be sufficient
in most simulation studies.

Figure 6.5 shows the hysteresis major loop, minor loop and the saturation curve. The major
loop is the limit loop obtained when the flux varies from a very high positive value to a very high
negative value. All minor loops are constrained within the major loop. The width of the major
loop is a parameter than can be defined in the transformer type, as percent of the nominal
transformer current. All loops are traversed in counter-clockwise direction. For sufficiently high
flux, the two halves of the major loop (the one valid when flux is increasing and the one valid
when flux is decreasing) converge at a confluence point and are practically the same as the
saturation curve. The ascending part of a loop is its lower half, valid when the flux is increasing.

PowerFactorysupports a history independent hysteresis model. This means that the trajectory
of a new minor loop calculated during the simulation when a flux turning point is detected does
not depend on the past history, but only on the corresponding half of the major loop and the
opposite confluence point. A similar approach has been used in [7].
<!-- p.54 -->

                  Psim

                                                                             Confluence point

                                                                Loop width

                         Confluence point

                                                                                     Imag

     Figure 6.5: Hysteresis major loop (green), minor loop (blue) and saturation curve (red)

##### 6.2.3.1 Generation of major loop

The ascending and descending half of the major loop are defined based on the saturation char-
acteristic and the loop width entered by the user. The ascending curve is obtained by shifting
horizontally by half the loop width the saturation curve. The descending curve is obtained by
negating the ascending curve and by mirroring it around the flux axis. The curves are also
shifted vertically so that they converge at high fluxes. In case of two-slope or polynomial satu-
ration characteristic (i sat=1 or 2) the curves of the major loop are built as a polynomial char-
acteristic, with a default saturation exponent equal to 30 when i sat=1 or with the user defined
saturation exponent when i sat=2.

##### 6.2.3.2 Generation of minor loops

A minor loop trajectory (ascending or descending) is always generated when a flux turning point
is detected and it will be followed in the simulation until the next flux turning point is detected.
The minor loop trajectory is defined based on a few simple rules (given here for the ascending
trajectory calculated when the flux starts increasing):

    • The difference Dmax between the actual flux value at the turning point and the flux value
      (for the actual current) on the ascending curve is calculated
    • The difference Dmin between the upper confluence point flux value and the flux value on
      the ascending curve at the confluence point current is calculated. This difference Dmin is
      very small and close to zero
    • The new ascending trajectory is generated (and saved in memory) by the adding to the
      ascending major loop curve a linear contribution which decreases from Dmax to Dmin as
      the flux increases from the actual turning point value to the value at the upper confluence
      point

The ascending trajectory is described by the following equations:
<!-- p.55 -->

                             ψmin,asc (i) = ψmaj,asc (i) + f (ψmin,asc (i))                  (151)
                         f (ψmin,asc (i)) = a · ψmin,asc (i) + b                             (152)
                                            Dmin − Dmax
                                        a=                                                   (153)
                                               ψucp − ψltp
                                                      Dmin − Dmax
                                        b = Dmax −                    · ψltp                 (154)
                                                          ψucp − ψltp

where

    • ψ is the flux

    • i is the current
    • ψmaj,asc (i) is the ascending half of the major loop
    • ψmin,asc (i) is the ascending half of the new minor loop
    • ψucp is the flux value at the upper confluence point

    • ψltp is the flux value at the last turning point (actual value of the flux when the curve is
      generated)

The ascending minor loop trajectory equation can be rearranged as

                                                       ψmaj,asc (i) + b
                                      ψmin,asc (i) =                                         (155)
                                                           1−a

It may happen that the generated trajectory is beyond the major loops (above the descend-
ing curve or below the ascending curve). To avoid this, a check is performed and the actual
trajectory is constrained to be within the major loop. A minor loop trajectory is generated as
a piecewise linear curve with the smoothing factor entered by the used in the type saturation
page.

##### 6.2.3.3 Hysteresis losses

The area of a minor loop is associated with iron core losses. These losses are automatically
considered in the EMT simulation.

No load losses are also specified in the load flow or simulation pages of the transformer type.
These are compared with the iron core losses associated with the hysteresis loop calculated
given the area of the minor loop corresponding to nominal voltage and frequency at the trans-
former terminals and at no-load. If these losses associated with the hysteresis loop are greater
than the no load losses specified in the transformer type, then a warning message is printed in
the output window and only the losses associated with the hysteresis loop are considered in the
simulation. Otherwise a resistor in parallel with the magnetizing reactance is also considered,
representing the difference between the specified no load losses and the losses associated with
the hysteresis minor loop at nominal conditions. In this last case, the total iron core losses with
nominal voltage, frequency and at no-load will be equal to the specified no load losses.
<!-- p.56 -->

### 6.3 Residual flux

The residual flux is the magnetising flux that remains in the core after the transformer has been
switched off.1

Without modelling hysteresis a residual flux implies the circulation of a magnetising current (ΨM
= LM · IM ). Once the transformer has been switched off, this magnetising current circulates
through the no-load losses resistance, Rm , and de-magnetises the core. The flux then decays
exponentially with a time constant, Lm /Rm , where Lm is the linear magnetising inductance. To
simulate the decaying magnetising current, and hence the decaying residual flux, it is necessary
to define the no-load losses.

When modelling hysteresis a residual flux can exist in the core without the circulation of a
magnetising current. Iron core losses associated with the hysteresis loop are automatically
considered in EMT simulations.

The user has two options to define the residual flux in the EMT simulation:

    • via a parameter event. The residual flux is entered in αβγ-components using the following
      signals:

       psimd: residual flux (ψα ), α-component in p.u.
       psimq: residual flux (ψβ ), β-component in p.u.
       psim0: residual flux (ψγ ), γ-component in p.u.
    • on the element EMT Advanced page whenever saturation has been modelled in the type.
      The residual flux is entered in abc-components and it is considered only when the trans-
      former is initially non-supplied. If hysteresis is not modelled, the residual fluxes are con-
      sidered from the instant of first energization only. If hysteresis is modelled the residual
      fluxes are considered from the start of simulation and a check is performed that they are
      within the major hysteresis loop (if not, they are scaled and forced to be within the major
      hysteresis loop).

The αβγ-fluxes are transformed to abc-fluxes (phase or natural components) as follows:
                                        2    1      1
                                                     
                             
                                     3    −      −        
                             ψα              3      3      ψa
                                            1       1   
                                                     
                             ψβ  =  0 √       − √  ×  ψb 
                              
                                            3       3
                              ψγ     1     1      1       ψc
                                        3   3      3

The inverse transformation is given by:
                                                                        
                                                1          0       1     
                                        ψa                 √             ψα
                                          1                3
                                                                     
                                        ψb  = −                   1 × ψβ 
                                                                        
                                                 2          2
                                                             √        
                                         ψc     
                                                   1           3
                                                                          ψγ
                                                 −         −         1
                                                   2          2

The calculation parameters c:psim a, c:psim b and c:psim c give the resulting flux (as a result
of the simulation) in natural components for the phases a, b and c, respectively.

    1 The remnant flux is the flux at i=0 in the hysteresis major loop curve
<!-- p.57 -->

Generally speaking, it is difficult to reliably predict the residual flux of a transformer. However, as
the residual flux strongly influences the amplitude of inrush currents, it should be considered in
the model. If it is not known, typical maximum values between 0.8 and 0.9 p.u. can be assumed
for worst-case conditions.

The magnetising voltage is related to the flux as follows:

                                                                              dψα
                                                                                
                                         1          0     1
                              
                                                   √                         dt 
                          uma                                                   
                                 1                 3              1        dψβ 
                                                           
                          umb  = −                     1 ×            ·
                                                                                
                                    2              2
                                                    √        2 · π · fnom    dt 
                           umc
                                                                                  
                                      1               3
                                                                           dψ 
                                    −             −       1                      γ
                                      2              2                         dt
where fnom is the nominal frequency.

If the HV side is connected in delta, the flux, voltages and currents are calculated as follows:

                                  (ψa − ψb )
                          ψa′ =      √         p.u.
                                       3
                                  (ψb − ψc )
                            ψb′ =    √         p.u.
                                       3
                                  (ψc − ψa )
                            ψc′ =    √         p.u.
                                       3
                                  (uma − umb )
                         uma′ =        √          p.u.
                                         3
                                  (umb − umc )
                         umb′ =        √          p.u.
                                         3
                                  (umc − uma )
                         umc′ =        √          p.u.
                                         3
                                  (ima − imc )
                         ima′ =       √          p.u.
                                        3
                                  (imb − ima )
                          imb′ =      √          p.u.
                                        3
                                  (imc − imb )
                          imc′ =      √          p.u.
                                        3
                                  ima + imb + imc                  bm0
                           im0 =         √          +                      · psim0   p.u.
                                              3               2 · π · fnom
                                             3

Otherwise, the currents are calculated according to:

                         ima′ = ima      p.u.
                         imb′ = imb      p.u.
                         imc′ = imc p.u.
                                ima + imb + imc        bm0
                          im0 =                 +              · psim0               p.u.
                                       3          2 · π · fnom

where bm0 = 0 for 5-limb transformers.

Note: the variable psim0 is not considered when calculating the saturation effect for 3-limb
transformers. Instead, only the αβγ-component parameters are used. However, for the calcula-
tion of the variables ψ a, ψ b and ψ c, psim0 is considered for both 3- and 5-limb models.
<!-- p.58 -->

## 7 Harmonics/Power Quality

In order to accurately model the high frequency effects of transformers, additional capacitances
need to be considered, as shown in Figure 7.1. These capacitances are equivalent capaci-
tances of the model and do not represent the actual winding capacitances. In order to obtain
equivalent capacitances from winding capacitances, the winding connection (D/Y) must be ad-
ditionally considered. The high frequency model according to Figure 7.1 provides an accurate
frequency response with respect to voltages and currents at the transformer terminals. How-
ever, internal effects such as internal voltage stress cannot be simulated.

                                                    (a)

                                                    (b)

Figure 7.1: HF model for (a) external capacitances in the positive sequence system; and (b)
zero sequence system

### 7.1 K-Factor, Factor-K and FHL

Transformers experience increased losses in the presence of power system harmonic currents.
In the worst-case, excessive losses can lead to transformer overheating and subsequent failure.
To assist in the selection of an appropriate transformer, various factors are available:

    • K-factor (UL 1562); mainly used in the US

    • Factor-K (BS 7821); mainly used in Europe
    • Harmonic Loss Factor (FHL) (IEEE C.57.110-1998)
<!-- p.59 -->

These factors are indicators of the ability of a transformer to handle harmonic loads. Non-linear
loads in the power system produce harmonic currents which are capable of causing unwanted
side-effects, including increased transformer losses. Transformer losses are comprised of:

    • Stray magnetic losses in the transformer core; and
    • Eddy current and ohmic losses in the transformer windings.

In the presence of harmonic currents, eddy current losses can become large because they
increase with the square of the frequency. The winding eddy current losses (due to the skin
effect) at harmonic order h are given by:

                                         P e h = P e f 1 · Ih 2 · h2                                (156)

where P e f 1 represents the rated eddy current losses (based solely on data from the trans-
former type); P e h is the eddy current loss at harmonic order h; and Ih is the fraction of total
rms load current at harmonic order h. The calculation variable Po f1 represents the rated ohmic
losses (also based solely on data from the transformer type).

In terms of PowerFactory transformer type data, the rated eddy current losses, Pe f1, are cal-
culated in kW as follows:

                            P e f 1 = (zshv:r + zslv:r) · strn · 1000 · eddypc                      (157)

The total eddy current loss, P e tot, is given by the following summation:
                                                                   hX
                                                                    max

                                      P e tot = P e f 1 ·                 Ih 2 · h2                 (158)
                                                                   h=1

#### 7.1.1 K-Factor

The K-Factor accounts for the increased eddy current losses due to harmonic currents. Math-
ematically, it is the ratio of eddy current losses in the presence of non-linear and linear loads
[3]:
                                                    hX
                                                     max
                                          P e tot
                                     K=           =      Ih 2 · h2                          (159)
                                          Pe f1
                                                                  h=1

Following the calculation of the K-Factor, an appropriate K-transformer can then be selected
which has a higher K-rating.

#### 7.1.2 Factor-K

The factor-K was introduced in [2] and is described mathematically by:
                                  "                     2       hX
                                                                   max                  2 !#0.5
                                    e               I1                      q       Ih
                            K = 1+                            ·           h                         (160)
                                   1+e              I                               I1
                                                                  h=2

where e is the eddy current loss at the fundamental frequency divided by the loss due to a dc
current equal to the rms values of the sinusoidal current, both at reference temperature. The
harmonic order is represented by h, and the exponential constant, q, depends on the type of
winding and the frequency. Typical values are 1.7 for transformers utilising round/rectangular
cross-section conductors in both windings, and 1.5 for transformers which use foil-type low
<!-- p.60 -->

voltage windings. This value should be available from the transformer manufacturer. I is the
rms value of the sinusoidal current including all harmonics, and is given by:

                                     hX
                                                     !0.5          "h         2 #0.5
                                      max                            max 
                                                                     X     Ih
                              I=            (Ih )2          = I1                            (161)
                                                                           I1
                                      h=1                           h=1

#### 7.1.3 FHL

The FHL is described mathematically by [3]:

                                              Phmax Ih 2 2
                                                    
                                               h=1         ·h
                                                     I1
                                       F HL =         2                                   (162)
                                               Phmax Ih
                                                 h=1
                                                        I1

#### 7.1.4 Input data

For the calculation of any of these factors, the ratio of winding eddy current losses to copper
losses should be entered in the transformer type (Harmonics/Power Quality page) using input
parameter Ratio: winding eddy current-/copper losses.

Additionally, for the calculation of Factor-K, the exponent q (from (160)) must be entered in
the Harmonic Load Flow command (ComHldf ) via input parameter Calculation of Factor-K for
Transformers (Exponent).

By default, the value of the input parameter Ratio: winding eddy current-/copper losses is set to
0.1 (i.e. 10%).

### 7.2 Frequency-dependent impedances

On the Harmonics page of the transformer type, a frequency-dependent positive and zero se-
quence (short-circuit) impedance can be defined. If the characteristic is defined through a
Frequency Polynomial Characteristic (ChaPol) element, then it is automatically defined as rela-
tive to rated values. If the characteristic is defined through a Parameter Characteristic - Vector
(ChaVec) element, then it can be defined as relative (in p.u. or %) or in absolute p.u. values.
If the positive and zero sequence (short-circuit) impedance are defined in the Measurement
Report, the characteristic should be defined as relative otherwise the value in the Measurement
Report will be overwritten. A frequency-dependent positive sequence magnetizing admittance
can also be defined, by defining a characteristic for the imaginary and real part of the admit-
tance.

The distribution factor for the positive sequence resistance and reactance will be kept constant
and is obtained as follows:

    • From the transformer type, Distribution of Leakage Reactances (itrdl) for the reactance;
    • From the transformer type, Distribution of Leakage Resistances (itrdr) for the resistance.

The distribution factor for the zero sequence impedance will be kept constant and is obtained
as follows:
<!-- p.61 -->

    • From the transformer type, Distribution of Zero Sequ. Leakage-Impedances (zx0hl h) for
      a transformer with no Internal Delta Winding;
    • For a transformer with an Internal Delta Winding, the distribution factors are calculated as
      in Section 1.2.
<!-- p.62 -->

## 8 Modelling Details and Application Tips

### 8.1 Reference values

All transformer parameters entered in p.u. or % are referred to the transformer ratings. Trans-
former rated voltages different from nominal busbar voltages are correctly considered.

### 8.2 Zero sequence models for common vector groups

#### 8.2.1 Yd-transformer

This model is described in detail in Section 1.1.2 as a general example for zero sequence
system modelling.

If no accurate data is available from the manufacturer, the following estimations can be used for
the zero sequence impedance voltages as seen from the grounded side:

Core-type transformer (3-limb) : usc,0 = 0.85 · Usc,1 ;       uRr,0 = 0
Shell-type transformer (4/5-limb) : usc,0 = 1.0 · Usc,1 ;      uRr,0 = 0

where usc,0 is the positive sequence impedance voltage.

It should be taken into account that when modelling magnetic flux saturation characteristics,
transformer types with 3 or 4/5 limbs behave differently. In the 3-limb design, the zero sequence
flux defined by (163) is not guided via the transformer limbs but uses parallel paths (e.g. through
the transformer vessel, oil, ...) and can therefore be modelled linearly without saturation effects.

                                              1
                                       Ψ0 =     · (ΨA + ΨB + ΨC )                             (163)
                                              3

#### 8.2.2 YNyn/YNy/Yyn-transformer

The zero sequence equivalent circuit diagram of the YNyn transformers is depicted in Figure 8.1.
The equivalent circuit diagram of star connected transformers with isolated star point can be
derived from this equivalent circuit by assuming infinite grounding impedances at the respective
side.
<!-- p.63 -->

                       Figure 8.1: YNyn-transformer (zero sequence system)

Short-circuit impedance, HV-side zsc,0,HV = rCu,0,HV + xσ,0,HV
Short-circuit impedance, LV-side zsc,0,LV = rCu,0,LV + xσ,0,LV
Short-circuit impedance, both sides zsc,0 = zsc,0,HV + zsc,0,LV

The zero sequence magnetising impedance ratio heavily depends on the construction of the
magnetic circuit of the transformer. Typical ranges are:

Core-type transformer (3-limb) : zzsc,0
                                   M0
                                        = 3 . . . 10

Shell-type transformer (4/5-limb) : zzsc,0
                                      M0
                                           = 10 . . . 100 (or bank of 3 single-phase units)

#### 8.2.3 Model of YNyn/YNy/Yyn-transformer with closed tertiary delta winding

This transformer configuration can be modelled as described in section 1.2. An internal tertiary
delta winding can also be considered by either using the PowerFactory three-winding model or,
in a simplified way, by taking into account that the short-circuit impedance of the internal delta
winding can be modelled by using a special case of the YNyn/YNy/Yyn transformer equivalent
circuit shown in Figure 8.1. For this exception, an additional impedance representing the internal
delta winding zero sequence short-circuit impedance is modelled parallel to the zero sequence
magnetising impedance shown. Since the zero sequence short-circuit impedance of the delta
winding is usually smaller than the zero sequence magnetising reactance, this last one can be
neglected. Hence, if the option Internal Delta Winding is not used, an internal delta winding can
be modelled by simply entering its zero sequence short-circuit impedance value in the field for
the zero sequence magnetising impedance.
<!-- p.64 -->

Typical values to be entered for the ratio between zero sequence magnetizing and short-circuit
reactance are:
                                         zM 0
                                               = 1, . . . ,2.4
                                         zsc,0

The short-circuit resistance of the delta-tertiary winding can be entered as R/X ratio in the Mag.
R/X field available on the Load Flow page of the transformer type.

                                     Figure 8.2: YNYnd-transformer

#### 8.2.4 Model of YNzn/YNz/Zyn-transformer

A zig-zag winding completely decouples the primary and secondary sides of the zero sequence
system, as shown in Figure 8.3.

Figure 8.3: YNzn-transformer (zero sequence system) with HV side tap changer (detailed rep-
resentation)
<!-- p.65 -->

### 8.3 Auto transformer model

The PowerFactory model for the auto transformer is a special case of the 2-winding star/star
(Yy)-transformer. The option Auto Transformer can be ticked on the Basic Data page of the
element, however this option is only visible when the transformer has no assigned type, or
when the assigned type has its vector group set to YY.

The effect of this connection can be seen in Figure 8.4. Besides the additional connection
between the star points, only one grounding impedance can be entered.

Figure 8.4: Yy-transformer (zero sequence system) in auto transformer configuration (incl. tap
changer on the HV side)

For the Yy auto transformer the currents on the HV side and the LV side both flow through the
same grounding impedance ZE = RE + jXE . The voltage over this grounding impedance, ZE ,
therefore affects the zero sequence system voltages on both sides. This makes it necessary to
consider the absolute values of the impedances, currents and voltages and not the p.u. values.

An additional delta tertiary winding is often used to reduce the zero sequence impedance of
auto transformers. The approach for modelling this is equivalent to the internal delta tertiary
winding modelling of Yy transformers.
<!-- p.66 -->

     Figure 8.5: YYd-transformer (zero sequence system) in auto transformer configuration
<!-- p.67 -->

## 9 Input/Output Definitions of Dynamic Models

Figure 9.1: Input/output definition of 2-winding transformer model for RMS- and EMT-simulation

                  Table 9.1: Input variables of RMS and EMT transformer model

              Parameter                 Description                          Unit
              nntapin                   Tap position (input)                 -

                Table 9.2: State variables of transformer model for EMT-simulation

              Parameter                 Description                          Unit
              psimd                     Magnetising flux, d-component        p.u.
              psimq                     Magnetising flux, q-component        p.u.
              psim0                     Magnetising flux, 0-component        p.u.

Table 9.3: Additional parameters and signals for EMT transformer model (calculation parame-
ters)

              Parameter                 Description                          Unit
              psim a                    Magnetising flux, phase A            p.u.
              psim b                    Magnetising flux, phase B            p.u.
              psim c                    Magnetising flux, phase C            p.u.
              im a                      Magnetising current, phase A         p.u.
              im b                      Magnetising current, phase B         p.u.
              im c                      Magnetising current, phase C         p.u.
<!-- p.68 -->

## 10 Input Parameter Definitions

### 10.1 2-winding transformer type

                     Description                                                   Unit
     Parameter
     loc name        Name
     nt2ph           Technology
     strn            Rated Power                                                   MVA
     frnom           Nominal Frequency                                             Hz
     utrn h          Rated Voltage: HV-Side                                        kV
     utrn l          Rated Voltage: LV-Side                                        kV
     uktr            Positive Sequence Impedance: Short-Circuit Voltage uk         %
     pcutr           Positive Sequence Impedance: Copper Losses                    kW
     uktrr           Positive Sequence Impedance: SHC-Voltage (Re(uk)) ukr         %
     xtor            Positive Sequence Impedance: Ratio X/R
     tr2cn h         Vector Group: HV-Side
     tr2cn l         Vector Group: LV-Side
     iIntDelta       Vector Group: Internal Delta Winding
     nt2ag           Vector Group: Phase Shift                                     *30deg
     vecgrp          Vector Group: Name
     uk0tr           Zero Sequ. Impedance, Short-Circuit Voltage: Absolute uk0     %
     ur0tr           Zero Sequ. Impedance, Short-Circuit Voltage: Resistive Part   %
                     ukr0
     tap side        Tap Changer: at Side
     dutap           Tap Changer: Additional Voltage per Tap                       %
     phitr           Tap Changer: Phase of du                                      deg
     nntap0          Tap Changer: Neutral Position
     ntpmn           Tap Changer: Minimum Position
     ntpmx           Tap Changer: Maximum Position
     curmg           Magnetising Impedance: No Load Current                        %
     pfe             Magnetising Impedance: No Load Losses                         kW
     zx0hl n         Zero Sequence Magnetising Impedance:
                     Mag. Impedance / uk0
     rtox0 n         Zero Sequence Magnetising R/X ratio: Mag. R/X
     zx0hl h         Distribution of Zero Sequ. Leakage-Impedances: z, Zero
                     Sequ. HV-Side
     zx0hl l         Distribution of Zero Sequ. Leakage-Impedances: z, Zero
                     Sequ. LV-Side
     x0tor0          Zero Sequence Impedance: Ratio X0/R0
     x0pu            Zero Sequence Impedance: Reactance x0                         p.u.
     r0pu            Zero Sequence Impedance: Resistance r0                        p.u.
     uk0 hls         Zero Sequence Impedance: HV-SHC-Voltage uk0 (LV               %
                     short-circuit)
<!-- p.69 -->

     Parameter       Description                                             Unit
     ur0 hls         Zero Sequence Impedance: HV-SHC-Voltage Re(uk0) (LV     %
                     short-circuit)
     uk0 hlo         Zero Sequence Impedance: HV-SHC-Voltage uk0 (LV open)   %
     ur0 hlo         Zero Sequence Impedance: HV-SHC-Voltage Re(uk0) (LV     %
                     open)
     uk0 lho         Zero Sequence Impedance: LV-SHC-Voltage uk0 (HV open)   %
     ur0 lho         Zero Sequence Impedance: LV-SHC-Voltage Re(uk0) (HV     %
                     open)
     x0pu hls        Zero Sequence Impedance: HV-Reactance x0 (LV            p.u.
                     short-circuit)
     xtr0 hls        Zero Sequence Impedance: HV-Ratio X0/R0 (LV
                     short-circuit)
     r0pu hls        Zero Sequence Impedance: HV-Resistance r0 (LV           p.u.
                     short-circuit)
     x0pu hlo        Zero Sequence Impedance: HV-Reactance x0 (LV open)      p.u.
     xtr0 hlo        Zero Sequence Impedance: HV-Ratio X0/R0 (LV open)
     r0pu hlo        Zero Sequence Impedance: HV-Resistance r0 (LV open)     p.u.
     x0pu lho        Zero Sequence Impedance: LV-Reactance x0 (HV open)      p.u.
     xtr0 lho        Zero Sequence Impedance: LV-Ratio X0/R0 (HV open)
     r0pu lho        Zero Sequence Impedance: LV-Resistance r0 (HV open)     p.u.
     uk0delta        Delta Winding, uk0                                      %
     ur0delta        Delta Winding, Re(uk0)                                  %
     x0tor0delta     Delta Winding, X0/R0
     x0delta         Delta Winding, x0                                       p.u.
     r0delta         Delta Winding, r0                                       p.u.
     itapch          Tap Changer 1
     tapchtype       Tap Changer 1: Type
     tap side        Tap Changer 1: at Side
     dutap           Tap Changer 1: Additional Voltage per Tap               %
     dphitap         Tap Changer 1: Additional Angle per Tap                 deg
     itapch2         Tap Changer 2
     tapchtype2      Tap Changer 2: Type
     tap side2       Tap Changer 2: at Side
     dutap2          Tap Changer 2: Additional Voltage per Tap               %
     dphitap2        Tap Changer 2: Additional Angle per Tap                 deg
     phitr2          Tap Changer 2: Phase of du                              deg
     nntap02         Tap Changer 2: Neutral Position
     ntpmn2          Tap Changer 2: Minimum Position
     ntpmx2          Tap Changer 2: Maximum Position
     itapzdep        Tap dependent impedance
     uktr            Positive Sequence Impedance: Short-Circuit Voltage uk   %
     x1pu            Positive Sequence Impedance: Reactance x1               p.u.
     x1putmn         Tap dependent impedance: x1 (min. tap)                  p.u.
     x1putmx         Tap dependent impedance: x1 (max. tap)                  p.u.
     pcutr           Positive Sequence Impedance: Copper Losses              kW
<!-- p.70 -->

     Parameter       Description                                               Unit
     uktrr           Positive Sequence Impedance: SHC-Voltage (Re(uk)) ukr     %
     xtor            Positive Sequence Impedance: Ratio X/R
     r1pu            Positive Sequence Impedance: Resistance r1                p.u.
     r1putmn         Tap dependent impedance: r1 (min. tap)                    p.u.
     r1putmx         Tap dependent impedance: r1 (max. tap)                    p.u.
     uk0tr           Zero Sequence Impedance: Short-Circuit Voltage uk0        %
     x0pu            Zero Sequence Impedance: Reactance x0                     p.u.
     x0putmn         Tap dependent impedance: x0 (min. tap)                    p.u.
     x0putmx         Tap dependent impedance: x0 (max. tap)                    p.u.
     ur0tr           Zero Sequence Impedance: SHC-Voltage (Re(uk0)) uk0r       %
     x0tor0          Zero Sequence Impedance: Ratio X0/R0
     r0pu            Zero Sequence Impedance: Resistance r0                    p.u.
     x0tor0tmn       Tap dependent impedance: X0/R0 (min. tap)
     r0putmn         Tap dependent impedance: r0 (min. tap)                    p.u.
     x0tor0tmx       Tap dependent impedance: X0/R0 (max. tap)
     r0putmx         Tap dependent impedance: r0 (max. tap)                    p.u.
     itapzdep        Tap dependent impedance
     uktmn           Tap dependent impedance: uk (min. tap)                    %
     uktmx           Tap dependent impedance: uk (max. tap)                    %
     pcutmn          Tap dependent impedance: Pcu (min. tap)                   kW
     ukrtmn          Tap dependent impedance: Re(uk) (min. tap)                %
     xtortmn         Tap dependent impedance: X/R (min. tap)
     pcutmx          Tap dependent impedance: Pcu (max. tap)                   kW
     ukrtmx          Tap dependent impedance: Re(uk) (max. tap)                %
     xtortmx         Tap dependent impedance: X/R (max. tap)
     uk0tmn          Tap dependent impedance: uk0 (min. tap)                   %
     uk0tmx          Tap dependent impedance: uk0 (max. tap)                   %
     uk0rtmn         Tap dependent impedance: Re(uk0) (min. tap)               %
     uk0rtmx         Tap dependent impedance: Re(uk0) (max. tap)               %
     itrdl           Distribution of Leakage Reactances in p.u.: x,Pos.Seq.
                     HV-Side
     itrdl lv        Distribution of Leakage Reactances in p.u.: x,Pos.Seq.
                     LV-Side
     itrdr           Distribution of Leakage Resistances in p.u.: r,Pos.Seq.
                     HV-Side
     itrdr lv        Distribution of Leakage Resistances in p.u.: r,Pos.Seq.
                     LV-Side
     itrldf          Magnetising Reactance: Type
     satcue          Magnetising Reactance: Current                            %
     satvol          Magnetising Reactance: Voltage                            p.u.
     satflux         Magnetising Reactance: Flux (peak)                        p.u.
     iInterPol       Magnetising Reactance: Interpolation
     smoothfac       Magnetising Reactance: Smoothing Factor                   %
     iLimb           Magnetising Reactance: Core
<!-- p.71 -->

     Parameter       Description                                                Unit
     iHyster         Hysteresis model
     Lwidth          Hysteresis: Loop width                                     %
     itratioadpt     Transformer Ratio Adaptation
     pT              Tap Changer: Voltage Range                                 %
     ansiclass       Class
     pict1           Inrush Peak Current: Ratio Ip/In (1)                       p.u.
     pitt1           Inrush Peak Current: Max. Time (1)                         s
     itrtype         Transformer Type
     pict2           Inrush Peak Current: Ratio Ip/In                           p.u.
     pitt2           Inrush Peak Current: Max. Time                             s
     itrmt           Magnetising Reactance: Type
     psi0            Magnetising Reactance: Knee Flux                           p.u.
     xmlin           Magnetising Reactance: Linear Reactance                    p.u.
     xmair           Magnetising Reactance: Saturated Reactance                 p.u.
     ksat            Saturation Exponent
     it0mt           Zero Sequence Magnetising Reactance: Type Zero
                     Sequence
     pStoch          Stochastic model                                           StoTyptrf
     eddypc          Ratio: eddy current-/copper losses
     fcharr1         Frequency Dependencies of Pos.-Sequence Impedance:
                     r1(f)
     fcharl1         Frequency Dependencies of Pos.-Sequence Impedance: l1(f)
     fcharr0         Frequency Dependencies of Zero-Sequence Impedance:
                     r0(f)
     fcharl0         Frequency Dependencies of Zero-Sequence Impedance:
                     l0(f)
     strnfc          Rated Power (forced cooling)                               MVA
     oltc            On-load Tap Changer
     gnrl modif      Object modified
     gnrl modby      Object modified by
     manuf           Manufacturer
     chr name        Characteristic Name
     dat src         Data source
     for name        Foreign Key
     doc id          Additional Data ()
     desc            Description
     appr status     Approval Information: Status
     appr modif      Approval Information: Modified
     appr modby      Approval Information: Modified by

### 10.2 2-winding transformer element

## References

<!-- p.72 -->

                             Description                                         Unit
  Parameter
  loc name                   Name
  typ id                     Type (TypTr2)
  bushv                      HV-Side (StaCubic)
  bushv bar                  HV-Side
  buslv                      LV-Side (StaCubic)
  buslv bar                  LV-Side
  iZoneBus                   Zone
  outserv                    Out of Service
  ntnum                      Number of: parallel Transformers
  ratfac                     Rating Factor
  Snom                       Nominal Power                                       MVA
  i auto                     Connected Star Points (Auto Transformer)
  i eahv                     HV-side, phase 2 internally grounded
  ignd h                     Grounding Impedance, HV Side: Neutral Point
  re0tr h                    Grounding Impedance, HV Side: Re                    Ω
  xe0tr h                    Grounding Impedance, HV Side: Xe                    Ω
  i ealv                     LV-side, phase 2 internally grounded
  ignd l                     Grounding Impedance, LV Side: Neutral Point
  re0tr l                    Grounding Impedance, LV Side: Re                    Ω
  xe0tr l                    Grounding Impedance, LV Side: Xe                    Ω
  rSbasepu                   r (Sbase)                                           p.u./Sbase
  xSbasepu                   x (Sbase)                                           p.u./Sbase
  r0Sbasepu                  r0 (Sbase)                                          p.u./Sbase
  x0Sbasepu                  x0 (Sbase)                                          p.u./Sbase
  cpZone                     Zone
  iAreaBus                   Area
  cpArea                     Area
  pRating                    Thermal Rating (IntThrating)
  Snom a                     Nominal Power (act. )                               MVA
  cneutcon                   Neutral Conductor: N-Connection
  bushvn                     Neutral Conductor: HV-Neutral (StaCubic)
  bushvn bar                 Neutral Conductor: HV-Neutral
  buslvn                     Neutral Conductor: LV-Neutral (StaCubic)
  buslvn bar                 Neutral Conductor: LV-Neutral
  iintgnd                    Neutral Connection
  i hvcon                    HV-side, phase 2 connected
  cgnd h                     Internal Grounding Impedance, HV Side: Star Point
  cpeter h                   Internal Grounding Impedance, HV Side: Petersen
                             Coil
  i lvcon                    LV-side, phase 2 connected
  cgnd l                     Internal Grounding Impedance, LV Side: Star
  cpeter l                   Internal Grounding Impedance, LV Side: Petersen
                             Coil
<!-- p.73 -->

  Parameter                  Description                                       Unit
  bSbasepu            b (Sbase)                                                p.u.
  cpCtrlNode          Controller, Tap Changer 1: Target Node
  cpGrid              Grid
  cpOwner             Owner
  cpOperator          Operator
  cpBranch            Branch
  cpSubstat           Substation
  cpSite              Site
  cpMeteostat         Meteo Station
  cpHeadFold          Head Folder
  fold id             In Folder ()
  ciOutaged           Planned Outage
  ciEnergized         Energized
  ciEarthed           Earthed
  cDisplayName        Display Name
  cpSupplyTransformer Supplying Transformer
  cpSupplyTrfStation  Supplying Secondary Substation
  cpSupplySubstation Supplying Substation
  Inom h              HV-Side, Nominal Current                                 kA
  Inom l              LV-Side, Nominal Current                                 kA
  iTaps               According to Measurement Report
  nntap               Tap: Tap Position
  ntrcn               Tap: Automatic Tap Changing
  i cont              Tap: Tap Changer
  t2ldc               Tap: Controlled Node
  ilcph               Tap: Phase
  imldc               Tap: Control Mode
  uset mode           Controller, Tap Changer 1: Setpoint
  dutap               Additional Voltage per Tap                               %
  dphitap             Additional Angle per Tap                                 deg
  phitr               Phase of du                                              deg
  nntap               Tap Changer 1: Tap Position
  iTaps               Tap Changer 1: According to Measurement Report
  dutap2              Additional Voltage per Tap                               %
  dphitap2            Additional Angle per Tap                                 deg
  phitr2              Phase of du                                              deg
  nntap2              Tap Changer 2: Tap Position
  c ptapc             Controller, Tap Changer 1: External Tap Controller
  c pstac             Controller, Tap Changer 1: External Station Controller
  i rem               Tap: Remote Control
  p rem               Tap: Controlled Node (StaBar,ElmTerm)
  p cub               Tap: Controlled Branch (Cubicle) (StaCubic)
  usetp               Tap: Voltage Setpoint                                    p.u.
  usp low             Tap: Lower Voltage Bound                                 p.u.
<!-- p.74 -->

  Parameter                  Description                                              Unit
  usp up                     Tap: Upper Voltage Bound                                 p.u.
  psetp                      Tap: Active Power Setpoint                               MW
  psp low                    Tap: Lower Active Power Bound                            MW
  psp up                     Tap: Upper Active Power Bound                            MW
  qsetp                      Tap: Reactive Power Setpoint                             Mvar
  qsp low                    Tap: Lower Reactive Power Bound                          Mvar
  qsp up                     Tap: Upper Reactive Power Bound                          Mvar
  Tctrl                      Tap: Controller Time Constant                            s
  Kqctrl                     Controller, Tap Changer 1: Controller Sensitivity        %/Mvar
                             dv/dQ
  ildc                       Tap: Line Drop Compensation
  ldcct                      Tap: Current Transformer Rating                          A
  ldcpt                      Tap: Voltage Transformer Ratio
  ldcrs                      Tap: Rset V
  ldcxs                      Tap: Xset V
  tapctrl                    Tap Controller (ElmTr2)
  iMeasLoc                   Measured at
  mTaps                      Measurement Report
  iblock                     Unit Transformer
  ilt op                     Long-term operating condition before short-circuit are
                             known
  Ub lv                      Values for LV-Side: Highest Operating Voltage            kV
  Ib lv                      Values for LV-Side: Highest Operating Current            kA
  cosphib lv                 Values for LV-Side: Power factor
  Ubqmin hv                  Values for HV-Side (only for Unit Transformer):          kV
                             Minimum Operating Voltage
  ifrqft                     Frequent Fault ( >10(5)/lifetime, Category II(III) )
  iopt hf                    Consider HF-Parameter
  Cg h                       HF-Parameter: Capacitance HV-Ground                      uF
  Cg l                       HF-Parameter: Capacitance LV-Ground                      uF
  Cc1 hl                     HF-Parameter: Capacitance HV-LV, 1-Sequence              uF
  Cc0 hl                     HF-Parameter: Capacitance HV-LV, 0-Sequence              uF
  iOPFCload                  Optimal Power Flow Constraints: Max. Loading
  i uopt                     Optimal Power Flow Controls: Tap Position
  ionlyPre                   Optimal Power Flow Controls: Optimise
  i uoptCont                 Optimal Power Flow Controls: Control Mode
  cpFeed                     Feeder
  ciDist                     Distance from infeed in number of buses
  ciLater                    Lateral Index
  ciDistRoot                 Distance from first infeed in number of buses
  ciDistAll                  Distance from infeed in number of buses including
                             switches
  ciDistAllRoot              Distance from first infeed in number of buses
                             including switches
  FOR1                       Forced Outage Rate                                       1/a
<!-- p.75 -->

  Parameter                  Description                                               Unit
  FOE                        Forced Outage Expectancy                                  h/a
  FOD                        Forced Outage Duration                                    h
  iperfect                   Ideal component
  pTypStoch                  Type model
  pStoch                     Element model                                             StoTyptrf
  CCEarFr                    Failures Double Earth Fault: Frequency of single          1/a
                             earth faults
  CCEarProb                  Failures Double Earth Fault: Conditional probability of   %
                             a second earth fault
  CCEarRepMu                 Failures Double Earth Fault: Repair duration              h
  ifrqft                     Time-Overcurrent Plot: Frequent Fault (
                             >10(5)/lifetime, Category II(III) )
  iansish                    Time-Overcurrent Plot: ANSI Curve Shift
  drawInr                    Time-Overcurrent Plot: Draw Inrush Current
  fr coldload                Time-Overcurrent Plot: Cold load curve
  coldloadtab2               Values
  i uopt                     OPF-Controls: Tap Position
  maxload                    OPF-Constraints: Max. Loading                             %
  gnrl modif                 Object modified
  gnrl modby                 Object modified by
  sernum                     Serial Number
  constr                     Year of Construction
  iComDate                   Commissioning Date
  chr name                   Characteristic Name
  dat src                    Data source
  for name                   Foreign Key
  doc id                     Additional Data ()
  pOwner                     Owner (ElmOwner)
  pOperator                  Operator (ElmOperator)
  desc                       Description
  appr status                Approval Information: Status
  appr modif                 Approval Information: Modified
  appr modby                 Approval Information: Modified by
  ifc                        Forced Cooling Enabled
  sOpComment                 Operator Comment
  cimRdfId                   RDF ID
  dpl1                       dpl1
  dpl2                       dpl2
  dpl3                       dpl3
  dpl4                       dpl4
  dpl5                       dpl5
  iResFlux                   Residual flux
  PsiresA                    Residual flux, Phase A                                    p.u.
  PsiresB                    Residual flux, Phase B                                    p.u.
<!-- p.76 -->

  Parameter                  Description              Unit
  PsiresC                    Residual flux, Phase C   p.u.
