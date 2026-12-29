# PowerFactory 2025 Technical Reference: Four-Winding Transformer (ElmTr4, TypTr4)

Source: `TechRef_4-W-Transformer_3Phase.pdf`, DIgSILENT PowerFactory 2025, 31 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Model diagrams (p.6)
  - 2.1 Positive- and negative-sequence equivalent circuit (p.6)
  - 2.2 Zero-sequence equivalent circuit (p.6)
- 3 Input and equivalent circuit parameters (p.8)
  - 3.1 Input parameters and calculation of equivalent circuit impedances (p.8)
    - 3.1.1 Complete input data (p.8)
    - 3.1.2 Simplified input data (p.10)
  - 3.2 Equivalent circuit parameters (p.12)
  - 3.3 Relationship between per-unit and absolute values (p.16)
    - 3.3.1 Impedance between two connection sides (p.16)
    - 3.3.2 No-load current (p.16)
  - 3.4 Nominal power and current (p.16)
    - 3.4.1 Nominal current (p.17)
    - 3.4.2 Nominal power (p.20)
- 4 Load Flow Analysis (p.22)
  - 4.1 Operational limits for tap changer (p.22)
  - 4.2 Calculation Quantities for AC Load Flow (p.22)
    - 4.2.1 Loading (p.22)
    - 4.2.2 Losses (p.23)
  - 4.3 Calculation Quantities for linear DC Load Flow (p.23)
    - 4.3.1 Loading (p.23)
    - 4.3.2 Losses (p.25)
- 5 Harmonics/Power Quality (p.26)
- 6 Inputs/Outputs/State variables of the dynamic models (p.27)
  - 6.1 Stability Model (RMS) (p.27)
  - 6.2 EMT-Model (p.27)
- References (p.27)

---
<!-- p.5 -->

## 1 General Description

PowerFactory comes with a built-in model for four-winding transformers and the model is pre-
sented in this document.

A schematic representation of the four-winding transformer is shown in Figure 1.1.

                Figure 1.1: Schematic representation of a four-winding transformer

The four-winding transformer is a four-port element connecting four cubicles in the network. The
transformer model in PowerFactory consists of the four-winding transformer element (ElmTr4),
and the four-winding transformer type (TypTr4). The transformer element allows input of data
relating to the control of the transformer under steady-state conditions, and the transformer type
allows input of the physical properties of the transformer.

A neutral connection is not supported by the four-winding transformer model.

Saturation of the magnetizing reactance is represented in the same way as for the three-phase
2-winding transformer model. Please refer to the three-phase 2-winding transformer technical
reference for further details.
<!-- p.6 -->

## 2 Model diagrams

### 2.1 Positive- and negative-sequence equivalent circuit

The detailed positive- and negative-sequence model with impedances in per-unit are shown
in Figure 2.1. The user can select at which terminal the magnetizing impedance (comprising
the magnetising reactance and iron losses) is connected. The transformer taps are always
modelled at the terminals.

Figure 2.1: PowerFactory positive-sequence equivalent circuit of the four-winding transformer
with magnetising impedance modelled at the HV-side

If the simplified input data option is used or if the resulting equivalent circuit parameters z i and
z j are zero, the equivalent circuit has a simplified form as shown in Figure 2.2.

Figure 2.2: PowerFactory simplified form of the positive-sequence equivalent circuit of the four-
winding transformer with magnetising impedance modelled at the HV-side

### 2.2 Zero-sequence equivalent circuit

In Figure 2.3, the zero-sequence equivalent circuits in per-unit are shown for several different
combinations of connection groups.

Figure 2.3 does not show the location of the zero-sequence magnetising impedance and the
taps. The zero-sequence magnetising impedance is calculated at the same terminal where
<!-- p.7 -->

the positive-sequence magnetising impedance is calculated. As in the case of the positive-
sequence model, the taps are always modelled at the terminals.

Figure 2.3: PowerFactory zero-sequence equivalent circuit for different combinations of con-
nection groups (not showing zero-sequence magnetising impedance and taps)

It is not advised to model the magnetising impedance at a zigzag (ZN) winding, since the zero-
sequence flux in the core does not depend on the zero sequence voltage at the zigzag winding
terminals.

As in the positive-sequence case, if the simplified input data option is used or if the resulting
equivalent circuit parameters z 0i and z 0j are zero, the equivalent circuit has a simplified form.

An autotransformer can be defined if there are at least two Y N or Y connections available.
<!-- p.8 -->

## 3 Input and equivalent circuit parameters

The impedances for the four-winding transformer can be entered in two ways, using:

    • Complete input data
    • Simplified input data

Using these data, the impedances used by the four-winding transformer model are calculated.

In the following, the windings rated power and voltages are defined according to:

                           Table 3.1: Rated power and voltage parameters

                        Name      Symbol       Unit           Description
                        un h0      Ur hv        kV      HV-winding rated voltage
                        un l1      Ur lv1       kV      LV1-winding rated voltage
                        un l2      Ur lv2       kV      LV2-winding rated voltage
                        un l3      Ur lv3       kV      LV3-winding rated voltage
                        sn h0      Sr hv       MVA       HV-winding rated power
                        sn l1      Sr lv1      MVA       LV1-winding rated power
                        sn l2      Sr lv2      MVA       LV2-winding rated power
                        sn l3      Sr lv3      MVA       LV3-winding rated power

Rated currents

The rated currents (HV, LV1, LV2, LV3) are:

                                                       Sr hv
                                            Ir hv = √
                                                       3 · Ur hv
                                                       Sr lv1
                                            Ir lv1 = √
                                                       3 · Ur lv1
                                                                                            (1)
                                                       Sr lv2
                                            Ir lv2 = √
                                                       3 · Ur lv2
                                                       Sr lv3
                                            Ir lv3 = √
                                                       3 · Ur lv3

### 3.1 Input parameters and calculation of equivalent circuit impedances

Using the entered input data, intermediate impedances based on the HV side are calculated
internally in PowerFactory. From these intermediate impedances, the equivalent circuit param-
eters are obtained.

#### 3.1.1 Complete input data

If the complete input data option is selected, the impedances measured between connection
sides can be entered using the following combination of input data:

    • Short-circuit voltages and copper losses (not available for the zero-sequence data)
<!-- p.9 -->

    • Short-circuit voltages and real part of short circuit voltages
    • Short-circuit voltages and x/r ratios
    • Reactances and resistances in p.u.

When entering positive and zero sequence voltages for a four-winding transformer, one must
note that they are referred to the minimum rated apparent power of the two windings.

The short-circuit voltages (uk h0l1, uk h0l2, uk h0l3, uk l1l2, uk l1l3, uk l2l3) and copper
losses (pcu h0l1, pcu h0l2, pcu h0l3, pcu l1l2, pcu l1l3, pcu l2l3) are the leading parameters
for the positive and negative sequence impedances. The following conversions are used to
convert to uk l1l2 and pcu l1l2 values depending on the available input parameters:
                 pcu l1l2 = r1pu l1l2 · min {Sr lv1 , Sr lv2 } · 1000            kW               (2)
                            p
                  uk l1l2 = x1pu l1l22 + r1pu l1l22 · 100                         %               (3)
where:
                                   ukr l1l2
                    r1pu l1l2 =                                               p.u.                (4)
                                     100
                                   |uk l1l2| p
                     r1pu l1l2 =                1 + xtor l1l22                p.u.                (5)
                                      100
In the above equations, ukr l1l2 is the real part short circuit voltage between the LV1 and LV2
windings, xt0r l1l2 is the x to r ratio, x1pu l1l2 is the reactance, r1pu l1l2 is the resistance and
min {Sr lv1 , Sr lv2 } is the smaller rated apparent power of the two windings. The conversions for
the rest of the parameters are done in a similar manner.

The zero sequence short-circuit voltages (uk0 h0l1, uk0 h0l2, uk0 h0l3, uk0 l1l2, uk0 l1l3,
uk0 l2l3) and the real part of the zero sequence short-circuit voltages (ukr0 h0l1, ukr0 h0l2,
ukr0 h0l3, ukr0 l1l2, ukr0 l1l3, ukr0 l2l3) are the leading parameters for the zero sequence
impedances. The following conversions are used to convert to uk0 l1l2 and ukr0 l1l2 values
depending on the available input parameters:
                             |uk0 l1l2| p
                r0pu l1l2 =                1 + xtor0 l1l22                 p.u.            (6)
                                100
                ukr0 l1l2 = r0pu l1l2 · 100                                  %             (7)
                            p
                 uk0 l1l2 = x0pu l1l22 + r0pu l1l22 · 100                    %             (8)
where xtor0 l1l2 is the zero sequence x to r ratio between the LV1 and LV2 two connection
sides, x0pu l1l2 is the zero sequence reactance and r0pu l1l2 is the zero sequence resistance.
The conversions for the rest of the parameters are done in a similar manner.

3.1.1.1   Calculating of the intermediate impedances

In an intermediate step, the measured impedances are calculated from these input data and
then the equivalent circuit parameters are calculated.

Having the short-circuit voltages uk and copper losses pcu, the winding to winding impedances
(z h0l1, z h0l2, z h0l3, z l1l2, z l1l3, z l2l3) are be calculated and re-based on the HV-winding
apparent power. The following conversions apply for the LV1 to LV2 winding impedances:
                              uk l1l2          Sr hv
                     z l1l2 =         ·                                       p.u.                (9)
                                100      min {Sr lv1 , Sr lv2 }
                              pcu l1l2           Sr hv
                   z l1l2.r =           ·                       2             p.u.              (10)
                                1000      min {Sr lv1 , Sr lv2 }
                              p
                   z l1l2.i = z l1l22 − z l1l2.r2                             p.u.              (11)
<!-- p.10 -->

where Sr hv is the rated apparent power of the HV winding and min {Sr lv1 , Sr lv2 } is the smaller
rated apparent power of the two respective windings. The apparent power ratio in Equation 9 is
needed to re-base the short-circuit voltages which are based on the minimum apparent power
of both windings to the apparent power of the HV winding. The conversions for the rest of the
parameters are done in a similar manner.

Having the zero sequence short-circuit voltages uk0 and the zero sequence real part of the
short-circuit voltages ukr0, the winding to winding intermediate impedances (z0 h0l1, z0 h0l2,
z0 h0l3, z0 l1l2, z0 l1l3, z0 l2l3) can be calculated based on the HV winding apparent power.
For the impedance between the LV1 and LV2 windings we have:
                              uk0 l1l2           Sr hv
                    z0 l1l2 =           ·                                    p.u.             (12)
                                100        min {Sr lv1 , Sr lv2 }
                              ukr0 l1l2           Sr hv
                   z l1l2.r =             ·                                  p.u.             (13)
                                100         min {Sr lv1 , Sr lv2 }
                              p
                   z l1l2.i = z l1l2 − z l1l2.r2
                                      2                                      p.u.             (14)

where Sr hv is the rated apparent power of the HV winding and min {Sr lv1 , Sr lv2 } is the smaller
rated apparent power of the two respective windings. The apparent power ratio in Equation 12
is needed to re-base the short-circuit voltages which are based on the minimum apparent power
of both windings to the apparent power of the HV winding.The conversions for the rest of the
impedances are done in a similar manner.

3.1.1.2    Calculating of the equivalent circuit impedances

The positive sequence equivalent circuit impedances are obtained from the impedances calcu-
lated above according to [1]:

                                 k1 = z h0l2 + z l1l3 − z h0l1 − z l2l3                       (15)
                                 k2 = z h0l2 + z l1l3 − z h0l3 − z l1l2                       (16)
                                      √
                                  k = k1 · k2                                                 (17)

                                  zi = k1 + k                                                 (18)
                                  zj = k2 + k                                                 (19)
                                  zh = (z h0l1 + z h0l3 − z l1l3 − k)/2                       (20)
                                 zl1 = (z h0l1 + z l1l2 − z h0l2 − k)/2                       (21)
                                 zl2 = (z l1l2 + z l2l3 − z l1l3 − k)/2                       (22)
                                 zl3 = (z l2l3 + z h0l3 − z h0l2 − k)/2                       (23)

The zero sequence equivalent circuit impedances are obtained analogously to the positive se-
quence impedances.

With certain combination of the winding to winding impedances, the resulting value of the
impedances zi and zj can be obtained as zero (equivalent circuit shown in Figure 2.2).

#### 3.1.2 Simplified input data

If the simplified input data option is selected, the impedances of the transformer windings can
be entered using the following combination of input data:

    • Short-circuit voltages and copper losses (not available for the zero-sequence data)
<!-- p.11 -->

    • Short-circuit voltages and real part of short circuit voltages
    • Short-circuit voltages and x/r ratios
    • Reactances and resistances in p.u.

The short-circuit voltages (uk h0, uk l1, uk l2, uk l3) and copper losses (pcu h0, pcu l1, pcu l2,
pcu l3) are the leading parameters for the positive and negative sequence impedances. The
following conversions are used to convert to uk l1 and pcu l1 values depending on the available
input parameters:

                     pcu l1 = r1p l1u · Sr lv1 · 1000                           kW               (24)
                              p
                      uk l1 = x1pu l12 + r1pu l12 · 100                           %              (25)

where:
                                ukr l1
                      r1pu l1 =                                                p.u.              (26)
                                  100
                                |uk l1| p
                      r1pu l1 =            1 + xtor l12                        p.u.              (27)
                                  100
In the above equations ukr l1 is the real part short circuit voltage of the LV1 winding, xt0r l1 is
the x to r ratio, x1pu l1 is the reactance, r1pu l1 is the resistance and Sr lv1 is the rated apparent
power. The conversions for the rest of the parameters are done in a similar manner.

The zero sequence short-circuit voltages (uk0 h0, uk0 l1, uk0 l2, uk0 l3) and the real part of
the zero sequence short-circuit voltages (ukr0 h0, ukr0 l1, ukr0 l2, ukr0 l3) are the leading
parameters for the zero sequence impedances. The following conversions are used to convert
to uk0 l1 and ukr0 l1 values depending on the available input parameters:
                              |uk0 l1| p
                     r0pu l1 =            1 + xtor0 l12                         p.u.             (28)
                                100
                    ukr0 l1 = r0pu l1 · 100                                       %              (29)
                              p
                     uk0 l1 = x0pu l12 + r0pu l12 · 100                           %              (30)

where xtor0 l1 is the zero sequence x to r ratio of the LV1 winding, x0pu l1 is the zero sequence
reactance and r0pu l1 is the zero sequence resistance. The conversions for the rest of the
parameters are done in a similar manner.

3.1.2.1   Calculating of the equivalent circuit impedances

The intermediate step as in the case when the complete input data is selected, is here not
needed and the equivalent circuit impedances can be calculated directly.

Having the short-circuit voltages uk and copper losses pcu of the windings, equivalent circuit
impedances (zh , zl1 , zl2 , zl3 ) can be calculated and re-based on the HV-winding apparent power.
For the LV1 winding the following is valid:
                                    uk l1 Sr hv
                             zl1 =         ·                            p.u.                     (31)
                                     100 Sr lv1
                                    pcu Sr hv
                           zl1 .r =      ·                              p.u.                     (32)
                                    1000 Sr2 lv1
                                    q
                           zl1 .i = zl12 − z .r 2                       p.u.                     (33)
                                             l1

where Sr hv is the rated apparent power of the HV winding and Sr lv1 is the rated apparent power
of the LV1 winding. The Sr hv /Sr lv1 apparent power ratio is needed to rebase the short-circuit
<!-- p.12 -->

voltage which is based on the apparent power of the LV1 winding to the apparent power of the
HV winding. The conversions for the rest of the impedances are done in a similar manner.

Having the zero sequence short-circuit voltages uk0 and the zero sequence real part of the
short-circuit voltages ukr0 per winding, the impedances (z0h ,z0l1 , z0l2 , z0l3 ) can be calculated
and re-based on the HV winding apparent power. For the LV1 winding the following is valid:

                                    uk0 l1 Sr hv
                            z0l1 =         ·                            p.u.                   (34)
                                     100      Sr lv1
                                    ukr0 l1 Sr hv
                          z0l1 .r =          ·                          p.u.                   (35)
                                      100      Sr lv1
                                    q
                                       2
                          z0l1 .i = z0l1 − z0l1 .r2                     p.u.                   (36)

where Sr hv is the rated apparent power of the HV winding and Sr lv1 is the rated apparent power
of the LV1 winding. The Sr hv /Sr lv1 apparent power ratio is needed to rebase the short-circuit
voltage which is based on the apparent power of the winding to the apparent power of the HV
winding. The conversions for the rest of the impedances are done in a similar manner.

Using the simplified input mode, the impedances zi , zj , z0i and z0j are always set to zero
(equivalent circuit shown in Figure 2.2).

### 3.2 Equivalent circuit parameters

The calculation model of the four-winding transformer uses the equivalent circuit parameters as
presented in Table 3.2. For the EMT model, the parameters presented in Table 3.3 are used.

The magnetising admittance ym (parallel representation of conductance and susceptance) is
calculated as:
                                  curmag
                            ym =                                        p.u.                   (37)
                                    100
                                   pf e 
                          ym .r =        Sr hv                          p.u.                   (38)
                                  1000
                                    q
                                      2 − y .r 2
                           ym .i = − ym                                 p.u.                   (39)
                                           m

where pf e are the measured no-load losses in kW and curmag is the no-load current in %.

The zero sequence magnetising admittance ym0 is calculated using the zero sequence no-load
current cur0mag and the zero sequence r to x magnitude rtox0 n as:
                                 100 p
                      zm0 .i =                1 + rtox0 n2                 p.u.                (40)
                               cur0mag
                      zm0 .r = zm0 .i · rtox0 n                            p.u.                (41)
                        ym0 = 1/zm0                                        p.u.                (42)

If one of the transformer windings is connected in delta, the zero sequence admittance is set to
zero.

The earthing impedances are calculated using the internal grounding impedances and are all
based on the HV-winding apparent power. They are calculated using the winding rated voltages
<!-- p.13 -->

(Ur hv , Ur lv1 , Ur lv2 and Ur lv3 ) as:
                                                                  Sr hv
                                   ze0h = (re0hv0 + ȷ · xe0hv0) ·                              (43)
                                                                  Ur2 hv
                                                                 Sr hv
                                  ze0l1 = (re0lv1 + ȷ · xe0lv1) · 2                            (44)
                                                                 Ur lv1
                                                                 Sr hv
                                  ze0l2 = (re0lv2 + ȷ · xe0lv2) · 2                            (45)
                                                                 Ur lv2
                                                                 Sr hv
                                  ze0l3 = (re0lv3 + ȷ · xe0lv3) · 2                            (46)
                                                                 Ur lv3

The complex winding ratio of the HV-side is calculated according to Equation 47. The ratios of
the other sides are calculated in similar manner.

                                   th = (1 + tdutap h · tphit h ) · ttrangle h                 (47)

where:
                                                               dutap h0
                       tdutap h = (ntap h0 − ntapneu h0) ·                                     (48)
                                                               100           
                                        phitr h0 · π               phitr h0 · π
                       tphitr h = cos                  + ȷ · sin                               (49)
                                            180                        180
                                                                                 
                                        trangle h0 · π               trangle h0 · π
                     ttrangle h = cos                    − ȷ · sin                             (50)
                                              6                            6

The parameter ntap h0 is the actual tap position (element parameter), ntapneu h0 neutral tap
position (type parameter), dutap h0 additional voltage per tap (type parameter), phitr h0 phase
of du (type parameter) and trangle h0 is the phase shift (type parameter).

The resistances and inductances used for the EMT model are obtained from the complex
impedance values calculated above as follows:

                                               r = z.r                                         (51)
                                                       z.i
                                               l=                                              (52)
                                                  2 · π · fnom
                                                                                               (53)

The magnetising conductance and susceptance (in series for the EMT model) are calculated
using the no-load current curmag and no-load losses pf e as:
                            curmag
                       ym =                                                      p.u.          (54)
                              100
                             pf e 
                       gm =         Sr hv                                        p.u.          (55)
                            1000
                            p
                       bm = ym  2 − g 2 · (2 · π · f                                           (56)
                                       m            nom )                        p.u.

The zero sequence values are obtained as:
                                               100 p
                                    xm0 =               1 + rtox0 n2                           (57)
                                           cur0mag
                                     rm0 = rtox0 n · xm0                                       (58)
                                           2 · π · fnom
                                     bm0 =                                                     (59)
                                                xm0
If one of the windings is connected in delta, rm0 is set to infinite so that no current flows in the
magnetizing branch.
<!-- p.14 -->

                                Table 3.2: Equivalent circuit parameters

    Name in PF      Symbol       Unit      Description
    z h0            zh           p.u.      Short-circuit impedance HV-winding
    z l1            z l1         p.u.      Short-circuit impedance LV1-winding
    z l2            z l2         p.u.      Short-circuit impedance LV2-winding
    z l3            z l3         p.u.      Short-circuit impedance LV3-winding
    z i             zi           p.u.      Short-circuit impedance i
    z j             zj           p.u.      Short-circuit impedance j
    ym              ym           p.u.      Magnetising admittance
    z0 h0           z 0h         p.u.      Zero sequence short-circuit impedance HV-winding
    z0 l1           z 0l1        p.u.      Zero sequence short-circuit impedance LV1-winding
    z0 l2           z 0l2        p.u.      Zero sequence short-circuit impedance LV2-winding
    z0 l3           z 0l3        p.u.      Zero sequence short-circuit impedance LV3-winding
    z0 i            z 0i         p.u.      Zero sequence short-circuit impedance i
    z0 j            z 0j         p.u.      Zero sequence short-circuit impedance j
    ym0             y m0         p.u.      Zero sequence magnetising admittance
    ze0 h0          z e0h        p.u.      Earthing impedance HV-side
    ze0 l1          z e0l1       p.u.      Earthing impedance LV1-side
    ze0 l2          z e0l2       p.u.      Earthing impedance LV2-side
    ze0 l3          z e0l3       p.u.      Earthing impedance LV3-side
    t h0            th           p.u.      Complex winding ratio (Tap) HV-side
    t l1            tl1          p.u.      Complex winding ratio (Tap) LV1-side
    t l2            tl2          p.u.      Complex winding ratio (Tap) LV2-side
    t l3            tl3          p.u.      Complex winding ratio (Tap) LV3-side
<!-- p.15 -->

                             Table 3.3: Equivalent circuit parameters EMT

    Name in PF      Symbol       Unit      Description
    r h0            lh           p.u.      Short-circuit resistance HV-winding
    r l1            ll1          p.u.      Short-circuit resistance LV1-winding
    r l2            ll2          p.u.      Short-circuit resistance LV2-winding
    r l3            ll3          p.u.      Short-circuit resistance LV3-winding
    ri              li           p.u.      Short-circuit resistance i
    rj              lj           p.u.      Short-circuit resistance j
    l h0            lh           p.u.      Short-circuit inductance HV-winding
    l l1            ll1          p.u.      Short-circuit inductance LV1-winding
    l l2            ll2          p.u.      Short-circuit inductance LV2-winding
    l l3            ll3          p.u.      Short-circuit inductance LV3-winding
    li              li           p.u.      Short-circuit inductance i
    lj              lj           p.u.      Short-circuit inductance j
    bm              bm           p.u.      Magnetising inductance
    gm              gm           p.u.      Magnetising conductance
    r0 h0           l0h          p.u.      Zero sequence short-circuit resistance HV-winding
    r0 l1           l0l1         p.u.      Zero sequence short-circuit resistance LV1-winding
    r0 l2           l0l2         p.u.      Zero sequence short-circuit resistance LV2-winding
    r0 l3           l0l3         p.u.      Zero sequence short-circuit resistance LV3-winding
    r0 i            l0i          p.u.      Zero sequence short-circuit resistance i
    r0 j            l0j          p.u.      Zero sequence short-circuit resistance j
    l0 h0           l0h          p.u.      Zero sequence short-circuit inductance HV-winding
    l0 l1           l0l1         p.u.      Zero sequence short-circuit inductance LV1-winding
    l0 l2           l0l2         p.u.      Zero sequence short-circuit inductance LV2-winding
    l0 l3           l0l3         p.u.      Zero sequence short-circuit inductance LV3-winding
    l0 i            l0i          p.u.      Zero sequence short-circuit inductance i
    l0 j            l0j          p.u.      Zero sequence short-circuit inductance j
    bm0             bm0          p.u.      Zero sequence magnetising inductance
    gm0             gm0          p.u.      Zero sequence magnetising conductance
    re0 h0          re0h         p.u.      Earthing resistance HV-side
    re0 l1          re0l1        p.u.      Earthing resistance LV1-side
    re0 l2          re0l2        p.u.      Earthing resistance LV2-side
    re0 l3          re0l3        p.u.      Earthing resistance LV3-side
    le0 h0          le0h         p.u.      Earthing inductance HV-side
    le0 l1          le0l1        p.u.      Earthing inductance LV1-side
    le0 l2          le0l2        p.u.      Earthing inductance LV2-side
    le0 l3          le0l3        p.u.      Earthing inductance LV3-side
    t h0            th           p.u.      Complex winding ratio (Tap) HV-side
    t l1            tl1          p.u.      Complex winding ratio (Tap) LV1-side
    t l2            tl2          p.u.      Complex winding ratio (Tap) LV2-side
    t l3            tl3          p.u.      Complex winding ratio (Tap) LV3-side
<!-- p.16 -->

### 3.3 Relationship between per-unit and absolute values

#### 3.3.1 Impedance between two connection sides

An impedance in Ω as seen from one of the connection sides, referred to the voltage of that
connection side, needs to be divided by the reference impedance to get the p.u. value and then
multiplied with 100 to get the value in %:

                                      ZΩ
                              uk =       · 100                                 %                       (60)
                                      Zr
The reference (rated) impedance is calculated as:

                                           Ur2
                               Zr =                                            Ω                       (61)
                                      Sr min
where Ur is the rated voltage of the connection side in kV and Sr min is the minimum of the rated
power of the connection sides. In the case of the simplified input, the rated apparent power of
the referred winding is used.

For example, the following is valid for the ZHV −LV 1 impedance given in Ω referred to the rated
voltage of the HV side:

                                                 min(Sr hv ,Sr lv1 )
                  uk h0l1 = ZHV −LV 1 ·                              · 100                   %         (62)
                                                      Ur2 hv

#### 3.3.2 No-load current

If the no-load current is measured from a low voltage winding, e.g. LV1, the no-load current
curmag in %, based on the apparent power of the HV winding, is calculated from the measured
no-load current I0 in kA at the LV1 winding as:

                             I0    Sr lv1                                                 Sr lv1
              curmag =           ·        · 100                  where       Ir lv1 = √                (63)
                           Ir lv1 Sr hv                                                   3 · Ur lv1
where Sr lv1 is the rated apparent power in MVA of the LV1 winding, Sr hv is the rated apparent
power in MVA of the HV winding and Ur lv1 is the rated voltage in kV of the LV1 winding.

### 3.4 Nominal power and current

The following PowerFactory parameter are available and displayed in the transformer dialogue
and can also be used in scripts or on the flexible data page:

    • Inom h0, Inom l1, Inom l2 and Inom l3 are the nominal currents in kA

    • Snom h0, Snom 11, Snom 12 and Snom l3 are the nominal powers in MVA

When e.g. a characteristic is defined for the rating factor, the actual values (considers charac-
teristics) can be accessed as follow:

    • Inom h0 a, Inom l1 a, Inom l2 a and Inom l3 are the actual nominal currents
<!-- p.17 -->

    • Snom h0 a, Snom l1 a, Snom l2 a and Snom l3 a are the actual nominal powers

It is noted that Inom h0, Inom l1, Inom l2, Inom l3, Inom h0 a, Inom l1 a, Inom l2 a and
Inom l3 do not take into account the actual tap position, i.e. they are calculated assuming neu-
tral tap position. The actual tap is instead taken in consideration by the calculation parameters
Inom HV 0, Inom LV 1, Inom LV 2 and Inom LV 3, depending on the tap dependent rating
configuration, see section 3.4.1.

#### 3.4.1 Nominal current

The calculation of the nominal currents depends whether a thermal ratings object is selected
or not and are tap dependent, according with the selected tap configuration. The nominal
currents (calculation parameters)Inom HV 0, Inom LV 1, Inom LV 2 and Inom LV 3 are used
to calculate the loading of the transformer.

If a thermal ratings object is selected for the corresponding side, the nominal currents are de-
termined as follows:

    • if the continuous rating is entered in MVA:

                                                  ContRating · nt4nm
                                      Inom HV 0 =   √
                                                      3 · Un(bush0)
                                                  ContRating · nt4nm
                                      Inom LV 1 =    √
                                                       3 · Un(busl1)
                                                  ContRating · nt4nm
                                      Inom LV 2 =    √
                                                       3 · Un(busl2)
                                                  ContRating · nt4nm
                                      Inom LV 3 =    √
                                                       3 · Un(busl3)

    • if the continuous rating is entered in kA:

                                      Inom HV 0 = ContRating · nt4nm
                                       Inom LV 1 = ContRating · nt4nm
                                       Inom LV 2 = ContRating · nt4nm
                                       Inom LV 3 = ContRating · nt4nm

    • if the continuous rating is entered in %:

                               Inom HV 0 = ContRating/100 · Ir hv · nt4nm
                                Inom LV 1 = ContRating/100 · Ir lv1 · nt4nm
                                Inom LV 2 = ContRating/100 · Ir lv2 · nt4nm
                                Inom LV 3 = ContRating/100 · Ir lv3 · nt4nm

where Un(bush0) , Un(busl1) , Un(busl2) and Un(busl3) are the busbar line-line nominal voltages in kV
at the HV-, LV1-, LV2- and LV3-side.

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

If a thermal ratings object is not selected for the corresponding side, the nominal currents are
determined as follows:
<!-- p.18 -->

                              Inom HV 0 = ratf ac h0 · Ir hv,tap · nt4nm
                               Inom LV 1 = ratf ac l1 · Ir lv1,tap · nt4nm
                                                                                                 (64)
                               Inom LV 2 = ratf ac l2 · Ir lv2,tap · nt4nm
                               Inom LV 3 = ratf ac l3 · Ir lv3,tap · nt4nm

where

    • ratf ac h0, ratf ac lv1, ratf ac lv2 and ratf ac lv3 are the rating factors for the transformer
      HV-, LV1-, LV2- and LV3-side, defined on the element Basic Data page

    • nt4nm is the number of parallel transformers, defined on the element Basic Data page

The tap dependent rated currents Ir hv,tap , Ir lv1,tap , Ir lv2,tap and Ir lv3,tap are calculated de-
pending on the type parameter iTaploading (Tap dependent rating - Configuration):

    • No dependency (Constant current)
      The rated current is constant and independent of the tap position:
                                                     Sr hv
                                      Ir hv,tap = √             = Ir hv kA
                                                     3 · Ur hv
                                                     Sr lv1
                                      Ir lv1,tap = √            = Ir lv1 kA
                                                     3 · Ur lv1
                                                                                                 (65)
                                                     Sr lv2
                                      Ir lv2,tap = √            = Ir lv2 kA
                                                     3 · Ur lv2
                                                     Sr lv3
                                      Ir lv3,tap = √            = Ir lv3 kA
                                                     3 · Ur lv3

    • Full Capacity Below Normal (FCBN)
      The rated current is decreased for taps resulting in voltage above normal and increased
      for taps resulting in voltage below normal. If supplied with the voltage corresponding to
      the actual tap position, the transformer will supply full capacity (rated MVA) at each tap
      position:
                                                          Sr hv
                                       Ir hv,tap = √                       kA
                                                     3 · Ur hv · |tHV |
                                                          Sr lv1
                                      Ir lv1,tap = √                        kA
                                                     3 · Ur lv1 · |tLV 1 |
                                                                                                 (66)
                                                          Sr lv2
                                      Ir lv2,tap = √                        kA
                                                     3 · Ur lv2 · |tLV 2 |
                                                          Sr lv3
                                      Ir lv3,tap = √                        kA
                                                     3 · Ur lv3 · |tLV 3 |

    • Reduced Capacity Below Normal (RCBN)
      The rated current is decreased for taps resulting in voltage above normal. It is constant
      and equal to rated current for taps resulting in voltage below normal. If supplied with the
      voltage corresponding to the actual tap position, the transformer will supply full capacity
      (rated MVA) for taps resulting in voltage above normal, but reduced capacity for taps
      resulting in voltage below normal:
<!-- p.19 -->

         – tap position above neutral tap position:

                                                               Sr hv
                                           Ir hv,tap = √                        kA
                                                          3 · Ur hv · |tHV |
                                                               Sr lv1
                                           Ir lv1,tap = √                        kA
                                                          3 · Ur lv1 · |tLV 1 |
                                                                                                      (67)
                                                               Sr lv2
                                           Ir lv2,tap = √                        kA
                                                          3 · Ur lv2 · |tLV 2 |
                                                               Sr lv3
                                           Ir lv3,tap = √                        kA
                                                          3 · Ur lv3 · |tLV 3 |

         – tap position below neutral tap position:

                                                          Sr hv
                                           Ir hv,tap = √             = Ir hv kA
                                                          3 · Ur hv
                                                          Sr lv1
                                           Ir lv1,tap = √            = Ir lv1 kA
                                                          3 · Ur lv1
                                                                                                      (68)
                                                          Sr lv2
                                           Ir lv2,tap = √            = Ir lv2 kA
                                                          3 · Ur lv2
                                                          Sr lv3
                                           Ir lv3,tap = √            = Ir lv3 kA
                                                          3 · Ur lv3

where

                                                                                                  !
                                      dutap HV
    tHV = 1 + (tap HV − nntap0 HV ) ·          ·               cos(phitr HV ) + j · sin(phitr HV )    (69)
                                         100
                                                                                                      !
                                        dutap LV 1
 tLV 1 = 1 + (tap LV 1 − nntap0 LV 1) ·            ·             cos(phitr LV 1) + j · sin(phitr LV 1)
                                           100
                                                                                                      (70)
                                                                                                      !
                                                dutap LV 2
 tLV 2 = 1 + (tap LV 2 − nntap0 LV 2) ·                    ·     cos(phitr LV 2) + j · sin(phitr LV 2)
                                                   100
                                                                                                      (71)
                                                                                                      !
                                                dutap LV 3
 tLV 3 = 1 + (tap LV 3 − nntap0 LV 3) ·                    ·     cos(phitr LV 3) + j · sin(phitr LV 3)
                                                   100
                                                                                                      (72)

and

     • nntap0 HV is the neutral tap position defined in the type for the HV side
     • dutap HV is the additional voltage per tap defined in the type for the HV side
     • phitr HV is the phase of dutap defined in the type for the HV side
     • tap HV is the actual HV tap position in the calculation or simulation
     • nntap0 LV 1 is the neutral tap position defined in the type for the LV1 side
     • dutap LV 1 is the additional voltage per tap defined in the type for the LV1 side
<!-- p.20 -->

    • phitr LV 1 is the phase of dutap defined in the type for the LV1 side
    • tap LV 1 is the actual LV1 tap position in the calculation or simulation
    • nntap0 LV 2 is the neutral tap position defined in the type for the LV2 side
    • dutap LV 2 is the additional voltage per tap defined in the type for the LV2 side
    • phitr LV 2 is the phase of dutap defined in the type for the LV2 side
    • tap LV 2 is the actual LV2 tap position in the calculation or simulation
    • nntap0 LV 3 is the neutral tap position defined in the type for the LV3 side
    • dutap LV 3 is the additional voltage per tap defined in the type for the LV3 side
    • phitr LV 3 is the phase of dutap defined in the type for the LV3 side
    • tap LV 3 is the actual LV3 tap position in the calculation or simulation
    • Sr hv , Sr lv1 , Sr lv2 and Sr lv3 are the transformer rated power in MVA for the HV-, LV1-,
      LV2- and LV3-side, see in table 3.1
    • Ur hv , Ur lv1 , Ur lv2 and Ur lv3 are the transformer HV-, LV1-, LV2- and LV3-side rated
      voltages in kV, see in table 3.1

If the tap changer is not defined at one side, then the corresponding of equations 68 is always
used at that side.

#### 3.4.2 Nominal power

The nominal powers (Snom h0, Snom l1, Snom l2, Snom l3) and also the corresponding actual
value (Snom h0 a, Snom l1 a, Snom l2 a,, Snom l3 a) are defined as follow:

When no thermal ratings object is selected:

                                 Snom h0 = Sr hv · nt4nm · ratf ac h0
                                  Snom l1 = Sr lv1 · nt4nm · ratf ac l1
                                  Snom l2 = Sr lv2 · nt4nm · ratf ac l2
                                  Snom l3 = Sr lv3 · nt4nm · ratf ac l3

and for the actual nominal powers:

                              Snom h0 a = SrT,HV · nt4nm · ratf ac h0 a
                              Snom l1 a = SrT,M V · nt4nm · ratf ac l1 a
                              Snom l2 a = SrT,LV · nt4nm · ratf ac l2 a
                              Snom l3 a = SrT,LV · nt4nm · ratf ac l3 a

where:

    • Sr hv , Sr lv1 , Sr lv2 and Sr lv3 are the rated apparent powers in MVA, see in table 3.1
    • nt3nm is the number of parallel transformers, defined on the element Basic Data page
    • ratf ac h0, ratf ac lv1, ratf ac lv2 and ratf ac lv3 are the rating factors for the transformer
      HV-, LV1-, LV2- and LV3-side, defined on the element Basic Data page
<!-- p.21 -->

    • ratf ac h0 a, ratf ac lv1 a, ratf ac lv2 a and ratf ac lv3 a are the actual rating factors incl.
      defined characterists.

In case of a thermal ratings object is selected:

                                              √
                                Snom h0 =         3 · Un(bushv) · Inom HV 0
                                              √
                                 Snom l1 =        3 · Un(bushv) · Inom LV 1
                                              √
                                 Snom l2 =        3 · Un(bushv) · Inom LV 2
                                              √
                                 Snom l3 =        3 · Un(bushv) · Inom LV 3

and for the actual nominal powers:

                                           Snom h0 a = Snom h0
                                           Snom l1 a = Snom l1
                                           Snom l2 a = Snom l2
                                           Snom l3 a = Snom l3

where:

    • Inom HV 0, Inom LV 1, Inom LV 2 and Inom LV 3 are the nominal currents at high,
      medium and low- voltage side, see section 3.4.1.
    • Un(bush0) , Un(busl1) , Un(busl2) and Un(busl3) are the busbar line-line nominal voltages in kV
      at the HV-, LV1-, LV2- and LV3-side.
<!-- p.22 -->

## 4 Load Flow Analysis

### 4.1 Operational limits for tap changer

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

### 4.2 Calculation Quantities for AC Load Flow

#### 4.2.1 Loading

The loading of the transformer is calculated as follows:

                            Ibush0
           loading hv0 =             · 100 %
                          Inom HV 0
                            Ibusl1
            loading lv1 =           · 100 %
                          Inom LV 1
                            Ibusl2
            loading lv2 =           · 100 %
                          Inom LV 2
                            Ibusl3
            loading lv3 =           · 100 %
                          Inom LV 3
                loading = max(loading hv0, loading lv1, loading lv2, loading lv3)       %

    • loading : Maximum loading in %
    • loading hv0 : Loading HV-side in %
    • loading lv1 : Loading LV1-side in %
    • loading lv2 : Loading LV2-side in %
    • loading lv3 : Loading LV3-side in %
    • Inom HV 0 : Nominal current at HV-side in kA, see section 3.4.1.
    • Inom LV 1 : Nominal current at LV1-side in kA, see section 3.4.1.
    • Inom LV 2 : Nominal current at LV2-side in kA, see section 3.4.1.
    • Inom LV 3 : Nominal current at LV3-side in kA, see section 3.4.1.
    • Ibush0 : Magnitude of the current at h0 terminal
<!-- p.23 -->

    • Ibusl1 : Magnitude of the current at l1 terminal

    • Ibusl2 : Magnitude of the current at l2 terminal
    • Ibusl3 : Magnitude of the current at l3 terminal

For an unbalanced load flow calculation the highest current of all phases/neutral is used.

#### 4.2.2 Losses

The losses are calculated as follows:

                                      Table 4.1: Losses Quantities

      Quantity     Unit           Description                           Value
        P loss     MW             Losses (total)          = Pbushv + Pbusl1 + Pbusl2 + Pbusl3
        Qloss      Mvar      Reactive-Losses (total)      = Qbushv + Qbusl1 + Qbusl2 + Qbusl3
      P lossld     MW             Losses (load)                  = P loss − P lossnld
      Qlossld      Mvar      Reactive-Losses (load)              = Qloss − Qlossnld
      P lossnld    MW           Losses (no load)                    Gmload/1000
      Qlossnld     Mvar     Reactive-Losses (no load)               Xmload/1000

where Gmload and Xmload are calculated as:

                       Gmload = Re(umag · imag ∗ ) · Sr hv · nt4nm · 1000   kW
                      Xmload = Im(umag · imag ∗ ) · Sr hv · nt4nm · 1000    kvar

and

    • umag is the actual phasor voltage over the transformer magnetising branch in p.u.

    • imag is the actual phasor current over the transformer magnetising branch in p.u.

### 4.3 Calculation Quantities for linear DC Load Flow

#### 4.3.1 Loading

The loading of the transformer is calculated as follows:
<!-- p.24 -->

                          |Pbush0 |
           loading hv0 =            · 100 %
                          Pnomhv
                          |Pbusl1 |
            loading lv1 =           · 100 %
                          Pnomlv1
                          |Pbusl2 |
            loading lv2 =           · 100 %
                          Pnomlv2
                          |Pbusl3 |
            loading lv3 =           · 100 %
                          Pnomlv3
                loading = max(loading hv0, loading lv1, loading lv2, loading lv3)       %

where:

    • Pbush0 : Active power at h0 terminal
    • Pbusl1 : Active power at l1 terminal
    • Pbusl2 : Active power at l2 terminal
    • Pbusl3 : Active power at l3 terminal
    • Pnomhv : Nominal power at HV-side
    • Pnomlv1 : Nominal power at LV1-side
    • Pnomlv2 : Nominal power at LV2-side
    • Pnomlv3 : Nominal power at LV3-side

The calculation of the nominal powers depends whether a thermal ratings object for the cor-
responding side is selected or not. If it is not selected, the nominal currents are calculated
as:

                  √
    • Pnomhv =  3 · Un(bush0) · Inomhv
               √
    • Pnomlv1 = 3 · Un(busl1) · Inomlv1
               √
    • Pnomlv2 = 3 · Un(busl2) · Inomlv2
               √
    • Pnomlv3 = 3 · Un(busl3) · Inomlv3

with the nominal currents of the transformer Inomhv , Inomlv1 , Inomlv2 and Inomlv3 (see equation
64).
Un(bush0) , Un(busl1) , Un(busl2) and Un(busl3) are the busbar line-line nominal voltages in kV at the
HV-, LV1-, LV2- and LV3- side.

If a thermal ratings object is selected for the corresponding side, the nominal powers are deter-
mined as follows:

    • if the continuous rating is entered in MVA:

                                     Pnomhv = ContRating · nt4nm     MW
                                    Pnomlv1 = ContRating · nt4nm     MW
                                    Pnomlv2 = ContRating · nt4nm     MW
                                    Pnomlv3 = ContRating · nt4nm     MW
<!-- p.25 -->

    • if the continuous rating is entered in kA:
                                     √
                          Pnomhv = 3 · Un(bush0) · ContRating · nt4nm         MW
                                     √
                         Pnomlv1 = 3 · Un(busl1) · ContRating · nt4nm         MW
                                     √
                         Pnomlv2 = 3 · Un(busl2) · ContRating · nt4nm         MW
                                     √
                         Pnomlv3 = 3 · Un(busl3) · ContRating · nt4nm         MW

    • if the continuous rating is entered in %:
                               √
                    Pnomhv = 3 · Un(bush0) · ContRating/100 · Ir hv · nt4nm MW
                               √
                    Pnomlv1 = 3 · Un(busl1) · ContRating/100 · Ir lv1 · nt4nm MW
                               √
                    Pnomlv2 = 3 · Un(busl2) · ContRating/100 · Ir lv2 · nt4nm MW
                               √
                    Pnomlv3 = 3 · Un(busl3) · ContRating/100 · Ir lv3 · nt4nm MW

where the rated currents Ir hv , Ir lv1 , Ir lv2 and Ir lv3 are defined in equation (1) at chapter 3.

#### 4.3.2 Losses

Losses are not calculated in the linear DC Load Flow.
<!-- p.26 -->

## 5 Harmonics/Power Quality

On the Harmonics page of the transformer type, frequency-dependent positive and zero se-
quence (short-circuit) impedances can be defined. A frequency-dependent positive sequence
magnetizing admittance can also be defined, by defining a characteristic for the imaginary and
real part of the admittance. If the characteristic is defined through a Frequency Polynomial
Characteristic (ChaPol) element, then it is automatically defined as relative to rated values. If
the characteristic is defined through a Parameter Characteristic - Vector (ChaVec) element, then
it can be defined as relative (in p.u. or %) or in absolute p.u. values.
<!-- p.27 -->

## 6 Inputs/Outputs/State variables of the dynamic models

### 6.1 Stability Model (RMS)

                             Table 6.1: Input definition of the RMS-model

                Input Signal      Symbol     Description                          Unit
                nntapin h0                   Tap position HV, controller input
                nntapin l1                   Tap position LV1, controller input
                nntapin l2                   Tap position LV2, controller input
                nntapin l3                   Tap position LV3, controller input

                            Table 6.2: Output definition of the RMS-model

    Parameter       Symbol       Description                                                    Unit
    I0rDelta hv0                 Circulating current in HV-Delta-Winding, Real Part             kA
    I0rDelta lv1                 Circulating current in LV1-Delta-Winding, Real Part            kA
    I0rDelta lv2                 Circulating current in LV2-Delta-Winding, Real Part            kA
    I0rDelta lv3                 Circulating current in LV3-Delta-Winding, Real Part            kA
    I0iDelta hv0                 Circulating current in HV-Delta-Winding, Imaginary Part        kA
    I0iDelta lv1                 Circulating current in LV1-Delta-Winding, Imaginary Part       kA
    I0iDelta lv2                 Circulating current in LV2-Delta-Winding, Imaginary Part       kA
    I0iDelta lv3                 Circulating current in LV3-Delta-Winding, Imaginary Part       kA

### 6.2 EMT-Model

## References

                              Table 6.3: Input definition of the EMT-model

                Input Signal      Symbol     Description                          Unit
                nntapin h0                   Tap position HV, controller input
                nntapin l1                   Tap position LV1, controller input
                nntapin l2                   Tap position LV2, controller input
                nntapin l3                   Tap position LV3, controller input

                        Table 6.4: State variables definition of the EMT-model

         Parameter        Symbol      Description                                        Unit
         i0 h0                        Zero sequence current in Delta winding (HV)        p.u.
         i0 l1                        Zero sequence current in Delta winding (LV1)       p.u.
         i0 l2                        Zero sequence current in Delta winding (LV2)       p.u.
         i0 l3                        Zero sequence current in Delta winding (LV3)       p.u.
         psim r                       Magnetising flux alpha-component                   p.u.
         psim i                       Magnetising flux beta-component                    p.u.
         psim 0                       Magnetising flux gamma-component                   p.u.
<!-- p.28 -->

                            Table 6.5: Output definition of the EMT-model

     Parameter        Symbol       Description                                           Unit
     I0Delta hv0                   Circulating current in HV-Delta-Winding, Magnitude    kA
     I0Delta lv1                   Circulating current in LV1-Delta-Winding, Magnitude   kA
     I0Delta lv2                   Circulating current in LV2-Delta-Winding, Magnitude   kA
     I0Delta lv3                   Circulating current in LV3-Delta-Winding, Magnitude   kA
