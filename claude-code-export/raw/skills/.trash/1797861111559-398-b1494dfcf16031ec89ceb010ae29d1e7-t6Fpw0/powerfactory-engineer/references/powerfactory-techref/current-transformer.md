# PowerFactory 2025 Technical Reference: Current Transformer (StaCt, StaCtcore, TypCt, TypCtcore)

Source: `TechRef_StaCt.pdf`, DIgSILENT PowerFactory 2025, 29 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Current Transformer Type (p.4)
  - 1.2 Current Transformer Core Type (p.5)
  - 1.3 Current Transformer (p.5)
  - 1.4 Current Transformer Core (p.6)
- 2 Calculation Models (p.7)
  - 2.1 Calculation of Primary Input (p.7)
  - 2.2 Ideal 2- or 3-Phase Current Transformer (p.8)
    - 2.2.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.8)
    - 2.2.2 EMT Simulation (p.10)
  - 2.3 Detailed 2- or 3-Phase Current Transformer (p.12)
    - 2.3.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.12)
    - 2.3.2 EMT Simulation (p.14)
  - 2.4 Ideal Single-Phase Current Transformer (p.18)
    - 2.4.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.18)
    - 2.4.2 EMT Simulation (p.20)
  - 2.5 Detailed Single-Phase Current Transformer (p.22)
    - 2.5.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.22)
    - 2.5.2 EMT Simulation (p.24)
  - 2.6 Saturation Characteristic (p.26)
    - 2.6.1 Piecewise linear saturation (p.26)
    - 2.6.2 Polynomial saturation (p.26)

---
<!-- p.4 -->

## 1 General Description

This document describes the PowerFactory current transformers and their calculation models.

### 1.1 Current Transformer Type

The current transformer type (TypCt) facilitates the input of data for generic current transformers
or from a specific data sheet.

The Basic Data page allows the input of one or more primary and secondary ratings for the
current transformer.

The Advanced Data page is used to specify the accuracy class and the thermal rating. Based
on the selected accuracy input option, either the rated apparent power, Sr , the rated burden,
Zr , or the voltage at accuracy limit, Vmax , can be entered. The remaining values are calculated
as follows:

Note: The list entries provided in the dialogue are only intended as a guide. Any non-zero value
     can be directly entered.

IEC - Apparent Power
                                                        Sr
                                                    Zr = 2
                                                                                                (1)
                                                        Ir,s
                                                        Sr · ALF
                                                 Vmax =                                         (2)
                                                            Ir,s

ANSI (C) - Burden
                                                            2
                                                 Sr = Zr · Ir,s                                 (3)
                                              Vmax = Zr · ALF · Ir,s                            (4)

ANSI (C) - Voltage
                                                      Vmax · Ir,s
                                                  Sr =                                          (5)
                                                        ALF
                                                        Vmax
                                                 Zr =                                           (6)
                                                      ALF · Ir,s

where:

Sr is the rated apparent power in VA (Snom)
Ir,s is the rated secondary current in A
Zr is the rated burden in Ω (Zb)
Vmax is the voltage at the accuracy limit in V (Vmax)
ALF is the accuracy limit factor (aclimit)

As the type itself does not specify a singular rated secondary current, the equations above will
always use the first entry in the secondary tap list from the Basic Data page.
<!-- p.5 -->

### 1.2 Current Transformer Core Type

The current transformer core type (TypCtcore) can be used to model a detailed current trans-
former core. In contrast to the TypCt, only one primary and secondary rating can be entered.
However, it is possible to enter multiple ratios to model cores with more than one tap. The
accuracy class input on the Advanced Data page is available per ratio and uses the equations
described in Section 1.1.

### 1.3 Current Transformer

A current transformer (StaCt) can be defined without a type, with a TypCt or with a TypCtcore.
Current transformers without a type are always considered as an ideal transformer with a 1 : 1
ratio.

Measurement Location:
Typically, a current transformer is placed inside a cubicle (StaCubic) within the network model
to indicate the measurement location. For advanced applications, it is also possible to specify
the measurement location directly via the “Reference (pReference)” selection.

The following measurement locations can be selected:

    • Cubicle (StaCubic): measure the current at the given cubicle
    • Switch (StaSwitch): measure the current at the cubicle the given switch is stored in
    • Breaker (ElmCoup): measure the current at Bus i of the given breaker
    • 3-Winding Transformer (ElmTr3) or 4-Winding Transformer (ElmTr4): measure the circu-
      lating current in the delta winding; the current transformer must be stored in the cubicle
      associated with the delta winding
    • Current Transformer (StaCt): measure as an auxiliary current transformer to the given
      current transformer

Note: It is also possible to measure currents of DC equipment. In this case, the current trans-
     former will always be considered as an ideal single-phase transformer.

Tap Selection:
If the selected type defines multiple primary taps, secondary taps or ratios, the selection can
be made here. If multiple primary taps or ratios are available, it is possible to let the current
transformer search for the primary tap or ratio which is close to, but higher than, the nominal
current of the connected element by pressing the “Detect primary tap” button.

Connection:
The current transformer can be configured to measure 1-3 phases. In the case of a 3-phase
current transformer, the vector group and phase rotation for the connection of the secondary
side can be configured. The wye (“Y”) and delta (“D”) connections are shown in Figures 1.1a
and 1.1b, respectively.

For 2-phase current transformers, the two measured phases (which are always wye connected)
can be selected. For single-phase transformers, two additional phases can be selected: ‘I0’ and
‘N’. Both will either calculate the zero sequence current from the phase currents or, if present,
measure the current in the neutral wire (see Section 2.4). For certain measurement locations,
such as 3W-transformer delta windings, the phase selection is fixed and cannot be changed.
<!-- p.6 -->

                  (a) Wye connection (Y)                       (b) Delta connection (D)

                         Figure 1.1: 3-phase current transformer connections

The Orientation determines which direction of current flow is considered “positive”. If the cur-
rent transformer is used to measure inside a substation, the orientation is relative to the bay,
regardless of the location of the transformer within the bay.

Note: This setting is inversely correlated to the grounding input commonly found in relay set-
     tings (for example). A current transformer oriented towards the connected branch (−− >
     Branch) is grounded on the busbar side and vice versa.

Additional Cores:
It is possible to group several cores (see Section 1.4) under one current transformer. They can
be created and accessed using the buttons “Add Core” and “Edit Cores”. The contained cores
are listed with their nameplate.

Additional Data:
The Additional Data page can be used to enable and configure saturation for the model. For de-
tailed information, please see Section 2.3 for 2- or 3-phase current transformers and Section 2.5
for single-phase current transformers.

### 1.4 Current Transformer Core

A current transformer core (StaCtcore) can be placed either inside a current transformer (see
Section 1.3) or a combined instrument transformer (StaCombi). The configuration options are
similar to those used for current transformers (see Section 1.3). Only the measurement location
can not be changed, as it is derived from the parent transformer.

Note: Apart from sharing the same measurement location with their parent transformer, current
     transformer cores are completely separate models. During calculations, there is no influ-
     ence of a core on its parent (or vice versa) or on any other cores in the same transformer.
<!-- p.7 -->

## 2 Calculation Models

This section describes the calculation models.

### 2.1 Calculation of Primary Input

Typically the input signals for primary current are automatically connected to the corresponding
measurement location. The per-unit values obtained in this manner are subsequently converted
into primary quantities using the nominal current of the measurement location. In contrast to
most PowerFactory models, current transformers always provide an unbalanced output, even
in balanced calculations. The following equations are used to generate the necessary primary
phase currents from balanced calculations:

                 I p,A = I p                  I p,B = a · I p      I p,C = a2 · I p          (7)

where:

I p is the symmetrical primary current in A
I p,X is the generated primary current, phase X in A

a is the phasor rotation operator a = ej120°
<!-- p.8 -->

### 2.2 Ideal 2- or 3-Phase Current Transformer

#### 2.2.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Wye-connected current transformer:

                                                     1
                                         I s,A =         ·I                                   (8)
                                                  ratio p,A
                                                     1
                                          I s,B =        ·I                                   (9)
                                                  ratio p,B
                                                     1
                                          I s,C =        ·I                                 (10)
                                                  ratio p,C
                                         3I s,0 = I s,A + I s,B + I s,C                     (11)

Delta-connected current transformer:

                                                  1
                                        I s,A =       · (I p,A − I p,B )                    (12)
                                                ratio
                                                  1
                                        I s,B =       · (I p,B − I p,C )                    (13)
                                                ratio
                                                  1
                                        I s,C =       · (I p,C − I p,A )                    (14)
                                                ratio
                                       3I s,0 = 0                                           (15)

where:

I p,X is the primary current, phase X in A (see Section 2.1)
I s,X is the secondary current, phase X in A (s:I2r X + j · s:I2i X)
3I s,0 is the secondary zero sequence current in A (s:I0x3r + j · s:I0x3i)
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:
        Itap,p is the selected primary current in A (e:ptapset)
        Itap,s is the selected secondary current in A (e:stapset)

For 2-phase, wye-connected current transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

Table 2.1: Signals, ideal 2- or 3-phase CT, balanced load flow, short-circuit calculation and RMS
simulation

                 Signal      Description                                   Unit   Type
                 Ir p        Primary Current, Real Part                    p.u.   IN
                 Ii p        Primary Current, Imaginary Part               p.u.   IN
                 I2r A       Secondary Current, Real Part A                A      OUT
                 I2i A       Secondary Current, Imaginary Part A           A      OUT
                 I2r B       Secondary Current, Real Part B                A      OUT
                 I2i B       Secondary Current, Imaginary Part B           A      OUT
                 I2r C       Secondary Current, Real Part C                A      OUT
                 I2i C       Secondary Current, Imaginary Part C           A      OUT
                 I0x3r       3*I0 Secondary Current, Real Part             A      OUT
                 I0x3i       3*I0 Secondary Current, Imaginary Part        A      OUT
<!-- p.9 -->

Table 2.2: Signals, ideal 2- or 3-phase CT, unbalanced load flow, short-circuit calculation and
RMS simulation

                 Signal      Description                                      Unit    Type
                 Ir A        Primary Current, Real Part A                     p.u.    IN
                 Ii A        Primary Current, Imaginary Part A                p.u.    IN
                 Ir B        Primary Current, Real Part B                     p.u.    IN
                 Ii B        Primary Current, Imaginary Part B                p.u.    IN
                 Ir C        Primary Current, Real Part C                     p.u.    IN
                 Ii C        Primary Current, Imaginary Part C                p.u.    IN
                 I2r A       Secondary Current, Real Part A                   A       OUT
                 I2i A       Secondary Current, Imaginary Part A              A       OUT
                 I2r B       Secondary Current, Real Part B                   A       OUT
                 I2i B       Secondary Current, Imaginary Part B              A       OUT
                 I2r C       Secondary Current, Real Part C                   A       OUT
                 I2i C       Secondary Current, Imaginary Part C              A       OUT
                 I0x3r       3*I0 Secondary Current, Real Part                A       OUT
                 I0x3i       3*I0 Secondary Current, Imaginary Part           A       OUT

Table 2.3: Calculation parameters, ideal 2- or 3-phase CT, load flow, short-circuit calculation
and RMS simulation

                Parameter       Description                                            Unit
                ratio           Ratio
                seccon          Connection, secondary
                Isec:A          Secondary current                                      A
                Isec:B          Secondary current                                      A
                Isec:C          Secondary current                                      A
                I0x3            3*I0 Secondary current                                 A
                loading         Loading                                                %
                Ithr            Rated Short-Time Current (1s)                          A
                Ithrtk          Rated Short-Time Current (Tk)                          A
                Ithmax          Max. Thermal equivalent Short-Circuit Current          A

The calculation parameters c:Isec:A, c:Isec:B, c:Isec:C and c:I0x3 show the magnitudes of the
corresponding complex secondary currents.

In load flow and RMS simulation, the loading (c:loading) is calculated as follows:
                            loading = max(|I p,A |, |I p,B |, |I p,C |)/Ir,p ∗ 100%              (16)
where:

I p,X is the primary current, phase X in A
Ir,p is the rated primary current in A

In short-circuit calculation, the loading (c:loading) is calculated as follows:
                                     loading = Ith,max /Ithrtk ∗ 100%                            (17)
where:

Ith,max is the largest thermal equivalent current from the short-circuit calculation in A
Ithrtk is rated thermal equivalent current (t:Ithr ) adapted to the short-circuit duration T k in A]
<!-- p.10 -->

#### 2.2.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation.

Wye-connected current transformer:
                                                    1
                                          Is,A =       · Ip,A                          (18)
                                                 ratio
                                                    1
                                          Is,B =       · Ip,B                          (19)
                                                 ratio
                                                    1
                                          Is,C =       · Ip,C                          (20)
                                                 ratio
                                         3Is,0 = Is,A + Is,B + Is,C                    (21)

Delta-connected current transformer:
                                                 1
                                        Is,A =       · (Ip,A − Ip,B )                  (22)
                                               ratio
                                                 1
                                        Is,B =       · (Ip,B − Ip,C )                  (23)
                                               ratio
                                                 1
                                        Is,C =       · (Ip,C − Ip,A )                  (24)
                                               ratio
                                       3Is,0 = 0                                       (25)

where:

Ip,X is the primary current, phase X in A (see Section 2.1)
Is,X is the secondary current, phase X in A (s:I2r X )
3Is,0 is the secondary zero sequence current in A s:I0x3r

ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:
        Itap,p is the selected primary current in A (e:ptapset)
        Itap,s is the selected secondary current in A (e:stapset)

For 2-phase, wye-connected current transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

                     Table 2.4: Signals, ideal 2- or 3-phase CT, EMT simulation

                           Signal     Description                  Unit    Type
                           IA         Primary Current A            p.u.    IN
                           IB         Primary Current B            p.u.    IN
                           IC         Primary Current C            p.u.    IN
                           I2r A      Secondary Current A          A       OUT
                           I2r B      Secondary Current B          A       OUT
                           I2r C      Secondary Current C          A       OUT
                           I0x3r      3*I0 Secondary Current       A       OUT
<!-- p.11 -->

            Table 2.5: Calculation parameters, ideal 2- or 3-phase CT, EMT simulation

                             Parameter        Description              Unit
                             ratio            Ratio
                             seccon           Connection, secondary
                             Isec:A           Secondary current        A
                             Isec:B           Secondary current        A
                             Isec:C           Secondary current        A
                             I0x3             3*I0 Secondary current   A
<!-- p.12 -->

### 2.3 Detailed 2- or 3-Phase Current Transformer

#### 2.3.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Saturation is considered with a steady state equivalent. The equivalent circuit is shown in
Figure 2.1.

    Figure 2.1: Equivalent circuit used in load flow, short-circuit calculation and RMS simulation

The complex magnetising admittance Y m and burden Z b are calculated as follows:
                                      ie
                         Y m = −j ·                                                            (26)
                                      Zr
                                                                    p
                          Z b = Rb + j · Xb = Zb · (cos φb + j ·        1 − (cos φb )2 )       (27)
where:

ie is the excitation to rated current ratio (e:curmg)
Zr is the rated burden in Ω (t:Zb; see also Section 1.1)
Zb is the magnitude of the actual burden in Ω (e:Zburd)
cos φb is the power factor of the actual burden (e:cosburd)

Wye-connected current transformer:

Secondary currents:
                                            1                       1
                                 I s,A =        ·I      ·                                      (28)
                                         ratio p,A 1 + Y m · (Rs + Z b )
                                            1                       1
                                 I s,B =        ·I      ·                                      (29)
                                         ratio p,B 1 + Y m · (Rs + Z b )
                                            1                       1
                                 I s,C =        · I p,C ·                                      (30)
                                         ratio            1 + Y m · (Rs + Z b )
                                3I s,0 = I s,A + I s,B + I s,C                                 (31)
Excitation voltages:
                                U e,A = I s,A · (Rs + Z b )                                    (32)
                                U e,B = I s,B · (Rs + Z b )                                    (33)
                                U e,C = I s,C · (Rs + Z b )                                    (34)
<!-- p.13 -->

Delta-connected current transformer:

Secondary currents:
                                      1
                          I D0 =             · (I p,A + I p,B + I p,C )
                                  3 · ratio
                                    1                                    1
                          I s,A =        · (I p,A − I p,B ) ·                                (35)
                                  ratio                       1 + Y m · (Rs + 3 · Z b )
                                    1                                    1
                          I s,B =        · (I p,B − I p,C ) ·                                (36)
                                  ratio                       1 + Y m · (Rs + 3 · Z b )
                          I s,C = −(I s,A + I s,B )                                          (37)
                         3I s,0 = 0                                                          (38)

Excitation voltages:

                                                                      Rs
                         U e,A = I s,A · (Rs + 3 · Z b ) + I D0 ·                            (39)
                                                                  1 + Y m · Rs
                                                                       Rs
                         U e,B = I s,B · (Rs + 3 · Z b ) + I D0 ·                            (40)
                                                                  1 + Y m · Rs
                                                                       Rs
                         U e,C = I s,C · (Rs + 3 · Z b ) + I D0 ·                            (41)
                                                                  1 + Y m · Rs

where:

I p,X is the primary current, phase X in A (see Section 2.1)
I s,X is the secondary current, phase X in A (s:I2r X + j · s:I2i X)
3I s,0 is the secondary zero sequence current in A (s:I0x3r + j · s:I0x3i)
U e,X is the excitation voltage, phase X in V

Y m is the complex magnetising admittance in S
Rs is the secondary winding resistance in Ω (e:Rs)
Z b is the complex burden in Ω
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:

      Itap,p is the selected primary current in A (e:ptapset)
      Itap,s is the selected secondary current in A (e:stapset)

For 2-phase, wye-connected current transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

Signal connections are identical to the ideal current transformer. See Tables 2.1 and 2.2.
<!-- p.14 -->

Table 2.6: Calculation parameters, detailed 2- or 3-phase CT, load flow, short-circuit calculation
and RMS simulation

                Parameter       Description                                           Unit
                ratio           Ratio
                seccon          Connection, secondary
                Isec:A          Secondary current A                                   A
                Isec:B          Secondary current B                                   A
                Isec:C          Secondary current C                                   A
                I0x3            3*I0 Secondary current                                A
                loading         Loading                                               %
                Zb:r            Burden, Impedance, Real Part                          Ω
                Zb:i            Burden, Impedance, Imaginary Part                     Ω
                Zb:phi          Burden, Impedance, Angle                              °
                Zb:mag          Burden, Impedance, Magnitude                          Ω
                Zb:phirad       Burden, Impedance, Angle                              rad
                Vmax            Voltage at Accuracy Limit                             V
                loadsat         Saturation Loading                                    %
                Ve:A            Excitation Voltage A                                  V
                Ve:B            Excitation Voltage B                                  V
                Ve:C            Excitation Voltage C                                  V
                Ithr            Rated Short-Time Current (1s)                         A
                Ithrtk          Rated Short-Time Current (Tk)                         A
                Ithmax          Max. Thermal equivalent Short-Circuit Current         A

Only the additional calculation parameters for the detailed model are explained here. Please
refer to the explanations below Table 2.3 for the calculation of the loading and the secondary
currents.

The calculation parameters c:Ve:A, c:Ve:B and c:Ve:C show the magnitudes of the correspond-
ing complex excitation voltages.

The saturation loading loading sat (c:loadsat) is calculated as follows:

                        loading sat = max(|U e,A |, |U e,B |, |U e,C |)/Vmax ∗ 100%          (42)

where:

U e,X is the excitation voltage, phase X in V

Vmax is the voltage at the accuracy limit in V (t:Vmax; see also Section 1.1)

#### 2.3.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation. The saturation is considered with a
non-linear magnetising admittance. The equivalent circuit is shown in Figure 2.2.

The unsaturated magnetising admittance Bm , saturated magnetising admittance Bm,sat , burden
<!-- p.15 -->

                        Figure 2.2: Equivalent circuit used in EMT simulation

resistance Rb and burden inductance Lb are calculated as follows:
                                         ie
                                  Bm =                                          (43)
                                        Zr
                                        ysat
                               Bm,sat =                                         (44)
                                         Zr
                                  Rb = Zb · cos φb                              (45)
                                             p
                                        Zb · 1 − (cos φb )2 )
                                   Lb =                                         (46)
                                              2 · π · fN
where:

ie is the excitation to rated current ratio in p.u. (e:curmg)
Zr is the rated burden in Ω (t:Zb; see also Section 1.1)
ysat is the saturated admittance in p.u. (e:Bmsat)
Zb is the magnitude of the actual burden in Ω (e:Zburd)
cos φb is the power factor of the actual burden (e:cosburd)
fN is the nominal frequency of the network in Hz

Wye-connected current transformer:

Secondary currents:
                                              1
                                    Is,A =       · Ip,A − Ie,A                  (47)
                                           ratio
                                              1
                                    Is,B =       · Ip,A − Ie,B                  (48)
                                           ratio
                                              1
                                    Is,C =       · Ip,C − Ie,C                  (49)
                                           ratio
                                   3Is,0 = Is,A + Is,B + Is,C                   (50)
Excitation voltages:
                                                             d
                                   Ue,A = Is,A · (Rs + Rb ) +   Is,A · Lb       (51)
                                                             dt
                                                             d
                                   Ue,B = Is,B · (Rs + Rb ) + Is,B · Lb         (52)
                                                             dt
                                                             d
                                   Ue,C = Is,C · (Rs + Rb ) + Is,C · Lb         (53)
                                                             dt
<!-- p.16 -->

Magnetic flux:

                                  d
                                     ΨA = Ue,A                                             (54)
                                  dt
                                  d
                                     ΨB = Ue,B                                             (55)
                                  dt
                                  d
                                     ΨC = Ue,C                                             (56)
                                  dt

Delta-connected current transformer:

Secondary currents:
                                 1
                       ID0 =            · (Ip,A + Ip,B + Ip,C ) − (Ie,A + Ie,B + Ie,C )
                             3 · ratio
                               1
                      Is,A =        · Ip,A − Ie,A − ID0 + Is,B                             (57)
                             ratio
                               1
                      Is,B =        · Ip,B − Ie,B − ID0 + Is,C                             (58)
                             ratio
                      Is,C = −(Is,A + Is,B )                                               (59)
                      3Is,0 = 0                                                            (60)

Excitation voltages:

                                                              d
                      Ue,A = (Is,A − Is,B ) · (Rs + 3 · Rb ) +   (Is,A − Is,B ) · 3 · Lb   (61)
                                                              dt
                                                              d
                      Ue,B = (Is,B − Is,C ) · (Rs + 3 · Rb ) + (Is,B − Is,C ) · 3 · Lb     (62)
                                                              dt
                                                              d
                      Ue,B = (Is,B − Is,C ) · (Rs + 3 · Rb ) + (Is,B − Is,C ) · 3 · Lb     (63)
                                                              dt
Magnetic flux:

                    d
                       ΨA = Ue,A                                                           (64)
                    dt
                    d
                       ΨB = Ue,B                                                           (65)
                    dt
                    d
                       ΨC = Ue,C                                                           (66)
                    dt

where:

Ip,X is the primary current, phase X in A (see Section 2.1)
Is,X is the secondary current, phase X in A (s:I2r X )
3Is,0 is the secondary zero sequence current in A s:I0x3r
Ue,X is the excitation voltage, phase X in V
Ie,X is the excitation current, phase X in A (c:Ie X ; see also Section 2.6)
ΨX is the magnetic flux, phase X in Vs (s:psim X )
Rs is the secondary winding resistance in Ω (e:Rs)
Rb is the burden resistance in Ω
<!-- p.17 -->

Lb is the burden inductance in H

ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:
      Itap,p is the selected primary current in A (e:ptapset)
      Itap,s is the selected secondary current in A (e:stapset)

For a detailed description of the saturation characteristic, please refer to Section 2.6

For 2-phase, wye-connected current transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

             Table 2.7: Signals and states, detailed 2- or 3-phase CT, EMT simulation

                   Signal         Description                        Unit   Type
                   IA             Primary Current A                  p.u.   IN
                   IB             Primary Current B                  p.u.   IN
                   IC             Primary Current C                  p.u.   IN
                   I2r A          Secondary Current A                A      OUT
                   I2r B          Secondary Current B                A      OUT
                   I2r C          Secondary Current C                A      OUT
                   I0x3r          3*I0                               A      OUT
                   I2r A:dt       Secondary Current, derivative A    A/s    OUT
                   I2r B:dt       Secondary Current, derivative B    A/s    OUT
                   I2r C:dt       Secondary Current, derivative C    A/s    OUT
                   I0x3r:dt       3*I0 , derivative                  A/s    OUT
                   psim A         Mag. Flux                          Vs     STATE
                   psim B         Mag. Flux                          Vs     STATE
                   psim C         Mag. Flux                          Vs     STATE
                   psim A:dt      Mag. Flux, derivative              Vs/s   d/dt
                   psim B:dt      Mag. Flux, derivative              Vs/s   d/dt
                   psim C:dt      Mag. Flux, derivative              Vs/s   d/dt

          Table 2.8: Calculation parameters, detailed 2- or 3-phase CT, EMT simulation

                     Parameter       Description                            Unit
                     ratio           Ratio
                     seccon          Connection, secondary
                     Isec:A          Secondary current A                    A
                     Isec:B          Secondary current B                    A
                     Isec:C          Secondary current C                    A
                     I0x3            3*I0 Secondary current                 A
                     Rs              Secondary Winding-Resistance           Ω
                     Lb              Burden, Inductance                     H
                     Rb              Burden, Resistance                     Ω
                     Bm              Mag. Inductance (1/Lm)                 1/H
                     Bmsat           Saturated Mag. Inductance (1/Lmsat)    1/H
                     ksat            Saturation Exponent
                     Ie A            Excitation Current A                   A
                     Ie B            Excitation Current B                   A
                     Ie C            Excitation Current C                   A
<!-- p.18 -->

### 2.4 Ideal Single-Phase Current Transformer

For compatibility reasons, single-phase current transformers also provide a set of output signals
with phase designation (s:I2r A and s:I2i A). These identical to the default signal (s:I2r and s:I2i)
and are therefore not listed in the equations below.

#### 2.4.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Connected to A, B or C:
                                                          1
                                                  Is =       ·I                                 (67)
                                                        ratio p,X
                                               3I s,0 = 0                                       (68)

Connected to I0:
                         
                         (I p,A + I p,B + I p,C )/3
                                                          meas. location without phase ’N’
                 I p,0 = I p,N /3                          meas. location with phase ’N’
                         
                                                           3-W or 4-W transformer
                         
                            I 0,Delta,X
                            1
                   Is =          ·I                                                             (69)
                         ratio p,0
                3I s,0 = 3 · I s                                                                (70)

Connected to N:
                             (
                                 I p,A + I p,B + I p,C   meas. location without phase ’N’
                  3I p,0 =
                                 I p,N                   meas. location with phase ’N’
                                1
                      Is =        · 3I p,0                                                      (71)
                            ratio
                   3I s,0 = I s                                                                 (72)

where:

I p,X is the primary current, phase X in A (see Section 2.1)

I s is the secondary current in A (s:I2r + j · s:I2i)
3I s,0 is the secondary zero sequence current in A (s:I0x3r + j · s:I0x3i)
I 0,Delta,X is the circulating current, side X in A (ElmTr3/ElmTr4; s:I0rDelta X + j · s:I0iDelta X)
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:

        Itap,p is the selected primary current in A (e:ptapset)
        Itap,s is the selected secondary current in A (e:stapset)
<!-- p.19 -->

Table 2.9: Signals, single-phase CT, balanced load flow, short-circuit calculation and RMS sim-
ulation

                    Signal      Description                         Unit   Type
                    Ir p        Primary Current, Real Part          p.u.   IN
                    Ii p        Primary Current, Imaginary Part     p.u.   IN
                    I2r         Secondary Current, Real Part        A      OUT
                    I2i         Secondary Current, Imaginary Part   A      OUT
                    I2r A       Secondary Current, Real Part        A      OUT
                    I2i A       Secondary Current, Imaginary Part   A      OUT
                    I0x3r       3*I0, Real Part                     A      OUT
                    I0x3i       3*I0, Imaginary Part                A      OUT

Table 2.10: Signals, ideal single-phase CT, unbalanced load flow, short-circuit calculation and
RMS simulation

                    Signal      Description                         Unit   Type
                    Ir A        Primary Current, Real Part A        p.u.   IN
                    Ii A        Primary Current, Imaginary Part A   p.u.   IN
                    Ir B        Primary Current, Real Part B        p.u.   IN
                    Ii B        Primary Current, Imaginary Part B   p.u.   IN
                    Ir C        Primary Current, Real Part C        p.u.   IN
                    Ii C        Primary Current, Imaginary Part C   p.u.   IN
                    I2r         Secondary Current, Real Part        A      OUT
                    I2i         Secondary Current, Imaginary Part   A      OUT
                    I2r A       Secondary Current, Real Part        A      OUT
                    I2i A       Secondary Current, Imaginary Part   A      OUT
                    I0x3r       3*I0, Real Part                     A      OUT
                    I0x3i       3*I0, Imaginary Part                A      OUT

Table 2.11: Calculation parameters, ideal single-phase CT, load flow, short-circuit calculation
and RMS simulation

                Parameter       Description                                     Unit
                ratio           Ratio
                seccon          Connection, secondary
                Isec            Secondary current                               A
                I0x3            3*I0 Secondary current                          A
                loading         Loading                                         %
                Ithr            Rated Short-Time Current (1s)                   A
                Ithrtk          Rated Short-Time Current (Tk)                   A
                Ithmax          Max. Thermal equivalent Short-Circuit Current   A

The calculation parameters c:Isec and c:I0x3 show the magnitudes of the corresponding com-
plex secondary currents.

In load flow and RMS simulation, the loading (c:loading) is calculated as follows (only if con-
nected to A, B or C):
                               loading = |I p,X |/Ir,p ∗ 100%                              (73)
where:

I p,X is the primary current, phase X in A
<!-- p.20 -->

Ir,p is the rated primary current in A

In short-circuit calculation, the loading (c:loading) is calculated as follows:

                                     loading = Ith,max /Ithrtk ∗ 100%                            (74)

where:

Ith,max is the largest thermal equivalent current from the short-circuit calculation in A
Ithrtk is rated thermal equivalent current (t:Ithr ) adapted to the short-circuit duration T k in A

#### 2.4.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation.

Connected to A, B or C:
                                                      1
                                                Is =      · Ip,X                                 (75)
                                                    ratio
                                            3Is,0 = 0                                            (76)

Connected to I0:
                        
                        (Ip,A + Ip,B + Ip,C )/3
                                                         meas. location without phase ’N’
                 Ip,0 = Ip,N /3                           meas. location with phase ’N’
                        
                           I0,Delta,X                     3-W or 4-W transformer
                        
                           1
                   Is =        · Ip,0                                                            (77)
                        ratio
                3Is,0 = 3 · Is                                                                   (78)

Connected to N:
                             (
                              Ip,A + Ip,B + Ip,C        meas. location without phase ’N’
                   3Ip,0 =
                              Ip,N                      meas. location with phase ’N’
                              1
                      Is =       · 3Ip,0                                                         (79)
                           ratio
                   3Is,0 = Is                                                                    (80)

where:

Ip,X is the primary current, phase X in A (see Section 2.1)
Is is the secondary current in A (s:I2r )
3Is,0 is the secondary zero sequence current in A (s:I0x3r )
I0,Delta,X is the circulating current, side X in A (ElmTr3/ElmTr4; s:I0Delta X )
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:
        Itap,p is the selected primary current in A (e:ptapset)
<!-- p.21 -->

      Itap,s is the selected secondary current in A (e:stapset)

                     Table 2.12: Signals, ideal single-phase CT, EMT simulation

                              Signal     Description          Unit     Type
                              IA         Primary Current, A   p.u.     IN
                              IB         Primary Current, B   p.u.     IN
                              IC         Primary Current, C   p.u.     IN
                              I2r        Secondary Current    A        OUT
                              I2r A      Secondary Current    A        OUT
                              I0x3r      3*I0                 A        OUT

           Table 2.13: Calculation parameters, ideal single-phase CT, EMT simulation

                             Parameter        Description              Unit
                             ratio            Ratio
                             seccon           Connection, secondary
                             Isec             Secondary current        A
                             I0x3             3*I0 Secondary current   A
<!-- p.22 -->

### 2.5 Detailed Single-Phase Current Transformer

#### 2.5.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Saturation is considered with a steady state equivalent. The equivalent circuit is identical to the
2- or 3-phase current transformer. Please refer to Figure 2.1.

Connected to A, B or C:

Secondary currents:
                                             1                 1
                                         Is =   ·I  ·                                         (81)
                                           ratio p,X 1 + Y m · (Rs + Z b )
                                  3I s,0 = 0                                                  (82)

Excitation voltage:

                                     U e = I s · (Rs + Z b )                                  (83)

Connected to I0:

Secondary currents:
                         
                         (I p,A + I p,B + I p,C )/3 meas. location without phase ’N’
                         
                 I p,0 = I p,N /3                    meas. location with phase ’N’
                         
                                                     3-W or 4-W transformer
                         
                            I 0,Delta,X
                            1                     1
                   Is =          ·I ·                                                         (84)
                         ratio p,0 1 + Y m · (Rs + Z b )
                3I s,0 = 3 · I s                                                              (85)

Excitation voltage:

                  U e = 3 · I s · (Rs + Z b )                                                 (86)

Connected to N:

Secondary currents:
                             (
                                 I p,A + I p,B + I p,C   meas. location without phase ’N’
                  3I p,0 =
                                 I p,N                   meas. location with phase ’N’
                                1                      1
                      Is =        · 3I p,0 ·                                                  (87)
                            ratio            1 + Y m · (Rs + Z b )
                   3I s,0 = I s                                                               (88)

Excitation voltage:

                     U e = I s · (Rs + Z b )                                                  (89)

where:

I p,X is the primary current, phase X in A (see Section 2.1)
<!-- p.23 -->

I s is the secondary current in A (s:I2r + j · s:I2i)

3I s,0 is the secondary zero sequence current in A (s:I0x3r + j · s:I0x3i)
I 0,Delta,X is the circulating current, side X in A (ElmTr3/ElmTr4; s:I0rDelta X + j · s:I0iDelta X)
U e is the excitation voltage in V

Y m is the complex magnetising admittance in [S]
Rs is the secondary winding resistance in Ω (e:Rs)
Z b is the complex burden in Ω
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:

      Itap,p is the selected primary current in A (e:ptapset)
      Itap,s is the selected secondary current in A (e:stapset)

Signal connections are identical to the ideal current transformer. See Tables 2.9 and 2.10.

Table 2.14: Calculation parameters, detailed single-phase CT, load flow, short-circuit calculation
and RMS simulation

                Parameter       Description                                      Unit
                ratio           Ratio
                seccon          Connection, secondary
                Isec            Secondary current                                A
                I0x3            3*I0 Secondary current                           A
                loading         Loading                                          %
                Zb:r            Burden, Impedance, Real Part                     Ω
                Zb:i            Burden, Impedance, Imaginary Part                Ω
                Zb:phi          Burden, Impedance, Angle                         °
                Zb:mag          Burden, Impedance, Magnitude                     Ω
                Zb:phirad       Burden, Impedance, Angle                         rad
                Vmax            Voltage at Accuracy Limit                        V
                loadsat         Saturation Loading                               %
                Ve              Excitation Voltage                               V
                Ithr            Rated Short-Time Current (1s)                    A
                Ithrtk          Rated Short-Time Current (Tk)                    A
                Ithmax          Max. Thermal equivalent Short-Circuit Current    A

Only the additional calculation parameters for the detailed model are explained here. Please
refer to the explanations below Table 2.11 for the calculation of the loading and the secondary
currents.

The calculation parameter c:Ve shows the magnitude of the complex excitation voltage.

The saturation loading loading sat (c:loadsat) is calculated as follows:

                                     loading sat = |U e |/Vmax ∗ 100%                           (90)

where:

U e is the excitation voltage in V
Vmax is the voltage at the accuracy limit in V (t:Vmax; see also Section 1.1)
<!-- p.24 -->

#### 2.5.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation. The saturation is considered with
a non-linear magnetising admittance. The equivalent circuit is identical to the 2- or 3-phase
current transformer. Please refer to Figure 2.2.

Connected to A, B or C:

Secondary currents:
                                               1
                                        Is =       · Ip,X − Ie                                (91)
                                             ratio
                                     3Is,0 = 0                                                (92)

Excitation voltage:
                                                                 d
                                       Ue = Is · (Rs + Rb ) +       Is · Lb                   (93)
                                                                 dt
Magnetic flux:
                                     d
                                        Ψ = Ue                                                (94)
                                     dt

Connected to I0:

Secondary currents:
                         
                         (Ip,A + Ip,B + Ip,C )/3
                                                         meas. location without phase ’N’
                  Ip,0 = Ip,N /3                          meas. location with phase ’N’
                         
                            I0,Delta,X                    3-W or 4-W transformer
                         
                            1            Ie
                    Is =        · Ip,0 −                                                      (95)
                         ratio           3
                 3Is,0 = 3 · Is                                                               (96)

Excitation voltage:
                                                d
                   Ue = 3Is,0 · (Rs + Rb ) +       3Is,0 · Lb                                 (97)
                                                dt
Magnetic flux:
                 d
                    Ψ = Ue                                                                    (98)
                 dt

Connected to N:
                             (
                              Ip,A + Ip,B + Ip,C        meas. location without phase ’N’
                   3Ip,0 =
                              Ip,N                      meas. location with phase ’N’
                              1
                      Is =       · 3Ip,0                                                      (99)
                           ratio
                   3Is,0 = Is                                                                (100)

Excitation voltage:
                                               d
                      Ue = Is · (Rs + Rb ) +      Is · Lb                                    (101)
                                               dt
<!-- p.25 -->

Magnetic flux:
                    d
                       Ψ = Ue                                                           (102)
                    dt

where:

Ip,X is the primary current, phase X in A (see Section 2.1)
Is is the secondary current in A (s:I2r )
3Is,0 is the secondary zero sequence current in A (s:I0x3r )
I0,Delta,X is the circulating current, side X in A (ElmTr3/ElmTr4; s:I0Delta X )
Ue is the excitation voltage in V
Ie is the excitation current in A (c:Ie; see also Section 2.6)
Ψ is the magnetic flux, phase X in Vs (s:psim)
Rs is the secondary winding resistance in Ω (e:Rs)
Rb is the burden resistance in Ω
Lb is the burden inductance in H
ratio is the transmission ratio ratio = Itap,p /Itap,s (c:ratio), where:
      Itap,p is the selected primary current in A (e:ptapset)
      Itap,s is the selected secondary current in A (e:stapset)

                   Table 2.15: Signals, detailed single-phase CT, EMT simulation

                      Signal      Description                      Unit    Type
                      IA          Primary Current, A               p.u.    IN
                      IB          Primary Current, B               p.u.    IN
                      IC          Primary Current, C               p.u.    IN
                      I2r         Secondary Current                A       OUT
                      I2r A       Secondary Current                A       OUT
                      I0x3r       3*I0                             A       OUT
                      I2r:dt      Secondary Current, derivative    A/s     OUT
                      I2r A:dt    Secondary Current, derivative    A/s     OUT
                      I0x3r:dt    3*I0, derivative                 A/s     OUT
                      psim        Mag. Flux                        Vs      STATE
                      psim:dt     Mag. Flux, derivative            Vs/s    d/dt

         Table 2.16: Calculation parameters, detailed single-phase CT, EMT simulation

                     Parameter       Description                             Unit
                     ratio           Ratio
                     seccon          Connection, secondary
                     Isec            Secondary current                       A
                     I0x3            3*I0 Secondary current                  A
                     Rs              Secondary Winding-Resistance            Ω
                     Lb              Burden, Inductance                      H
                     Rb              Burden, Resistance                      Ω
                     Bm              Mag. Inductance (1/Lm)                  1/H
                     Bmsat           Saturated Mag. Inductance (1/Lmsat)     1/H
                     ksat            Saturation Exponent
                     Ie              Excitation Current                      A
<!-- p.26 -->

### 2.6 Saturation Characteristic

This section describes the saturation characteristics available for EMT simulation. Please refer
to Figure 2.2 and corresponding the equations for the calculation of Bm and Bm,sat .

#### 2.6.1 Piecewise linear saturation

                     
                     Iknee + Bm,sat · (ΨX − Ψknee )
                                                     if ΨX > Ψknee
               Ie,X = Bm · ΨX                         if − Ψknee ≤ ΨX ≤ Ψknee             (103)
                     
                      −Iknee + Bm,sat · (ΨX + Ψknee ) if ΨX < −Ψknee
                     

where:

Ie,X is the excitation current, phase X in A
ΨX is the magnetic flux, phase X in Vs
Ψknee is the knee-point flux in Vs
Iknee is the knee-point current in A
Bm is the unsaturated magnetising admittance in 1/H
Bm,sat is the saturated magnetising admittance in 1/H

The relevant parameters at knee-point are calculated as follows:
                                               √
                                                  2 · Vs
                                    Ψknee =                                               (104)
                                              2 · π · fN
                                     Iknee = Bm · Ψknee                                   (105)

where:

Vs is the saturation voltage in V (e:Vs)
fN is the nominal frequency of the network in Hz
Bm is the unsaturated magnetising admittance in 1/H

#### 2.6.2 Polynomial saturation

                     
                     
                     Iknee + Bm,sat · (ΨX − Ψknee )  if ΨX > Ψknee
                                               !
                                          ksat
                                       ΨX
               Ie,X = Bm · ΨX · 1 +                   if − Ψknee ≤ ΨX ≤ Ψknee             (106)
                     
                                       Ψ0
                     
                     
                      −Iknee + Bm,sat · (ΨX + Ψknee ) if ΨX < −Ψknee
                     

where:

Ie,X is the excitation current, phase X in A
ΨX is the magnetic flux, phase X in Vs
<!-- p.27 -->

Ψknee is the knee-point flux in Vs

Ψ0 is the nominal flux in Vs
Iknee is the knee-point current in A
ksat is the saturation exponent (e:ksat)

Bm is the unsaturated magnetising admittance in 1/H
Bm,sat is the saturated magnetising admittance in 1/H

The relevant parameters at knee-point and the nominal flux are calculated as follows:
                                    √
                                       2 · Vs ksat + 1
                           Ψknee =            ·                                         (107)
                                   2 · π · fN     ksat
                                                   
                                              Bm,sat
                                                          
                                                       − 1
                                               Bm
                                   − ln                  
                                              ksat + 1   

                                    k0 =
                                                        ksat
                                                     k0
                                    Ψ0 = Ψknee · e                                      (108)
                                                                                   !
                                                                            ksat
                                                                    Ψknee
                                 Iknee = Bm · Ψknee ·          1+                       (109)
                                                                     Ψ0

where:

Vs is the saturation voltage in V (e:Vs)
fN is the nominal frequency of the network in Hz

Bm is the unsaturated magnetising admittance in 1/H
Bm,sat is the saturated magnetising admittance in 1/H
