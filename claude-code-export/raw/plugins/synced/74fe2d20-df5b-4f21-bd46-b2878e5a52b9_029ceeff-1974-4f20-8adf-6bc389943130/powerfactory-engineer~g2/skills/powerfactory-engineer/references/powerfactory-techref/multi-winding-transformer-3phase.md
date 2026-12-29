# PowerFactory 2025 Technical Reference: Multi-Winding Transformer (ElmTrmult, TypTrmult)

Source: `TechRef_MultiWinding-Transformer_3Phase.pdf`, DIgSILENT PowerFactory 2025, 21 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Modelling (p.6)
  - 2.1 Fundamental frequency calculations (p.6)
    - 2.1.1 Positive- and negative-sequence model (p.6)
    - 2.1.2 Zero-sequence model (p.7)
  - 2.2 EMT simulation model (p.9)
- 3 Parameter description (p.9)
  - 3.1 Access to winding parameters (p.9)
  - 3.2 Relationship between per-unit and absolute values (p.9)
    - 3.2.1 Reactance between two windings (p.9)
    - 3.2.2 Reactance of a winding (p.10)
    - 3.2.3 Resistance of a winding (p.10)
  - 3.3 No-load current (p.10)
  - 3.4 Nominal power and current (p.11)
    - 3.4.1 Nominal current (p.11)
- 4 Load Flow Analysis (p.13)
  - 4.1 Operational limits for tap changer (p.13)
  - 4.2 Calculation Quantities for AC Load Flow (p.13)
    - 4.2.1 Loading (p.13)
    - 4.2.2 Losses (p.13)
  - 4.3 Calculation Quantities for linear DC Load Flow (p.14)
    - 4.3.1 Loading (p.14)
    - 4.3.2 Losses (p.15)
- 5 Harmonics/Power Quality (p.16)
- 6 Inputs variables of the load flow model (p.17)
- 7 Inputs/Outputs/State variables of the dynamic models (p.18)
  - 7.1 Stability Model (RMS) (p.18)
  - 7.2 EMT-Model (p.18)
- References (p.18)

---
<!-- p.5 -->

## 1 General Description

The multi-winding transformer model in PowerFactory allows to model transformers with 5 up to
15 windings. The multi-winding transformer model is presented in this document.

A schematic representation of the multi-winding transformer is shown in Figure 1.1.

                                                       W1

                                                       ……………...

                                     W2           W3              WN

Figure 1.1: Schematic representation of a multi-winding transformer. The number of windings
N can be between 5 and 15.

The multi-winding transformer with N windings is an N-port element connecting N cubicles in
the network. The number of windings (N) can be between 5 and 15. The transformer model
in PowerFactory consists of the multi-winding transformer element (ElmTrmult) and the multi-
winding transformer type (TypTrmult).

The N windings are referred to as winding W1, W2, ..., WN.

The multi-winding transformer model supports D, Y, YN, Z and ZN vector groups. Grounding
of the star-points can be defined in the element. Neutral connection is not supported by the
multi-winding transformer model.

The multi-winding transformer model supports only one tap changer, which can be located
at any of the windings. The tap model is equivalent to the tap model of the three-phase 2-
winding transformer model. However, the multi-winding transformer model does not support the
definition of the external tap controller, the external substation controller and the internal (LDC)
line drop compensation.

Saturation of the magnetizing reactance is represented in the same way as for the three-phase
2-winding transformer model. The magnetizing impedance can be located at the terminals
connection of any of the N windings.

Please refer to the three-phase 2-winding transformer technical reference for further details
about the tap and saturation modelling.

When drawing the multi-winding transformer element in the grid, the number of winding is au-
tomatically requested in order to draw the correct symbol. The number of windings defined for
the element must be the same as the number of windings defined in the type.
<!-- p.6 -->

## 2 Modelling

Modelling of the multi-winding transformer is based on the theory presented in [1], which rep-
resents the transformer by an admittance matrix formulation. It is noted that the multi-winding
transformer model is not based on an explicit equivalent circuit, as done for the four-winding
transformer. The magnetizing impedance is always modelled at a terminal and it is not included
in the admittance matrix.

### 2.1 Fundamental frequency calculations

#### 2.1.1 Positive- and negative-sequence model

At the positive- and negative-sequence, the N-winding transformer is represented by an NxN
admittance matrix. The user can select at which terminal the magnetizing impedance (compris-
ing the magnetising reactance and iron losses) is connected. The transformer taps are always
modelled at the terminals of the selected winding.

                                                                        WN
                              W1
                                                   Y matrix
                                         ym       (size NxN)            W3
                                                                        W2

Figure 2.1: Positive-sequence representation of the N-winding transformer with both tap and
magnetizing impedance modelled at winding W1.
                                                               WN
                                                         zN
                            W1
                                          z1        z3
Input data for the positive- and negative-sequence model   are
                                                            W3
                                                               the winding resistances and leak-
                                  ym
age reactances. The admittance matrix is built starting from the winding resistances and leak-
age reactances data, according to the theory presented      W2
                                                         in [1].
                                                    z     2

If the complete input data option is selected, it is possible to enter the leakage reactance for
each pair of windings. Totally, N · (N − 1)/2 leakage reactance values must be entered in p.u.
based on the minimum rated power of the two considered windings.

If all detailed measurements between each pair of windings are not available, it is possible to
enter the leakage reactance data in a simplified way, i.e. the user can select the simplified
input data option and define one reactance value for each winding (totally N values). Each
reactance must be entered in p.u. based on the rated power of the corresponding winding. If
the simplified input data option is selected, the admittance matrix is built under
                                                                                WN     the assumption
that the short-circuit reactance between any pair of windings isz0given        by  the sum  of the two
                           W1                                           N
reactances of the two windings. In this case, it is possible to draw an equivalent star circuit for
the multi-winding transformer. Thisy0is                              z04
                                       m a simplification
                                                  Y0 matrix
                                                            and this circuit is not able in general to
                                                                             x W4
reproduce all short-circuit impedance measurements        between each pair
                                                (size N0xN0)                    of windings.
                                                                             x   W3

                                                                    x        x   W2
<!-- p.7 -->
                                                                               WN
                              W1
                                                        Y matrix
                                            ym         (size NxN)              W3
                                                                               W2
2   Modelling

                                                                      WN
                                                              zN
                            W1
                                                  z1          z3
                                       ym                             W3
                                                                      W2
                                                              z2

Figure 2.2: Positive-sequence simplified equivalent circuit of the N-winding transformer with
both tap and magnetizing impedance modelled at winding W1.

Note that the winding resistances (copper losses) are entered per each winding also when
the complete input data option has been selected. Therefore, always N resistance values are
required.
                                                                                       WN
The magnetising admittance ym (parallel representation of conductance
                                                             z0N      and susceptance) is
                       W1
calculated as:
                                 y0m
                            curmag                           z04
                      ym =                  Y0 matrix            p.u.
                                                                   x W4               (1)
                              100         (size N0xN0)
                             pf e                                 x W3
                    ym .r =        Sr W 1                        p.u.                 (2)
                            1000
                                                                                      x W2
                              q
                                      2 − y .r 2                           x
                           ym .i = − ym    m                                        p.u.      (3)

where pf e are the measured no-load losses in kW and curmag is the no-load current in %.

If the tap is located at winding k, the complex winding ratio is calculated according to Equation
4:

                                     tk = (1 + tdutap · tphit ) · ttrangle k                  (4)

where:
                                                         dutap
                           tdutap = (ntap − ntapneu) ·                                        (5)
                                                         100             
                                          phitr · π               phitr · π
                           tphitr = cos               + ȷ · sin                               (6)
                                            180                      180
                                                                                  
                                          trangle k · π                trangle k · π
                       ttrangle k = cos                    − ȷ · sin                          (7)
                                                6                            6
The parameter ntap is the actual tap position (element parameter), ntapneu neutral tap position
(type parameter), dutap additional voltage per tap (type parameter), phitr phase of du (type
parameter) and trangle k is the phase shift of winding Wk (type parameter). It is noted that
trangle k is the element in the kth row of the Phase shift column in the Winding configuration
table on the Basic Data page of the type.

#### 2.1.2 Zero-sequence model

At the zero-sequence, the N-winding transformer is represented by an N 0xN 0 admittance ma-
trix, where N 0 is equal to the number of windings with vector group different than Z or ZN.
YN, Y and D windings are included in the admittance matrix. Ungrounded Y windings are
treated internally as if grounded through very large impedance. D windings are considered as
short-circuited windings (at the zero-sequence). Z and ZN windings are modelled with sepa-
rate equations as grounded impedances. Additionally, for each D winding, the zero-sequence
grid current is set to zero. The zero-sequence representation of the multi-winding transformer
is shown in Figure 2.3.
<!-- p.8 -->
                                                                 W2
                                                         z2

2   Modelling

                                                                                    WN
                                                                          z0N
                             W1

                                       y0m                                z04
                                                    Y0 matrix                   x   W4
                                                  (size N0xN0)
                                                                                x   W3

                                                                      x         x   W2

Figure 2.3: Zero-sequence representation of the N-winding transformer with both tap and mag-
netizing impedance modelled at winding W1. N0 is the number of windings with vector group
different than Z and ZN. The figure shows how each vector group is treated internally at the
zero-sequence. Any vector group can be assigned at each winding.

The zero-sequence magnetizing impedance is located at the same location as the positive-
sequence magnetizing impedance. The zero-sequence magnetizing impedance is always mod-
elled at a terminal and it is not included in the admittance matrix. If the magnetization is located
at a ZN winding or if there is at least one D winding, the zero-sequence magnetization is ig-
nored.

The zero-sequence magnetising admittance ym0 is calculated using the zero-sequence no-load
current cur0mag and the zero-sequence r to x magnitude rtox0 n as:
                                 100 p
                       zm0 .i =               1 + rtox0 n2                               p.u.    (8)
                               cur0mag
                      zm0 .r = zm0 .i · rtox0 n                                          p.u.    (9)
                        ym0 = 1/zm0                                                      p.u.   (10)

Input data for the zero-sequence model are the winding zero-sequence resistances and leakage
reactances.

If the complete input data option is selected, it is possible to enter the leakage reactance for
each pair of windings. Totally, N · (N − 1)/2 leakage reactance values must be entered in p.u.
based on the minimum rated power of the two considered windings.

If all detailed measurements between each pair of windings are not available, it is possible to
enter the leakage impedance data in a simplified way, i.e. the user can select the simplified input
data option and define one reactance value for each winding (totally N values). Each reactance
must be entered in p.u. based on the rated power of the corresponding winding. If the simplified
input data option is selected, the admittance matrix is built under the assumption that the short-
circuit reactance between any pair of windings is given by the sum of two reactances of the two
windings.

If at least one Z or ZN winding is defined, only the simplified input data mode for the zero-
sequence reactances is supported.

Note that the winding resistances (copper losses) are entered per each winding also when
the complete input data option has been selected. Therefore, always N resistance values are
required.
<!-- p.9 -->

### 2.2 EMT simulation model

The EMT multi-winding transformer model is based on the reduced impedance matrix approach
presented in [1]. Modelling is performed in the alpha-beta-gamma components. At the gamma
components, Z and ZN windings are modelled with separate equations, D windings are consid-
ered internally as short-circuited windings (as already described in 2.1.2).

Modelling of saturation, including hysteresis, is supported for the magnetizing reactance in the
same way as for the two-winding transformer.

The magnetising conductance and susceptance (in series for the EMT model) are calculated
using the no-load current curmag and no-load losses pf e as:

                             curmag
                        ym =                                                    p.u.         (11)
                               100
                              pf e 
                        gm =         Sr W 1                                     p.u.         (12)
                             1000
                             p
                        bm = ym  2 − g 2 · (2 · π · f                                        (13)
                                        m            nom )                      p.u.

The zero-sequence values are obtained as:
                                                 100 p
                                     xm0 =                1 + rtox0 n2                       (14)
                                             cur0mag
                                       rm0 = rtox0 n · xm0                                   (15)
                                             2 · π · fnom
                                       bm0 =                                                 (16)
                                                  xm0

## 3 Parameter description

### 3.1 Access to winding parameters

There are a number of array parameters of length N which refer to each winding. Access to the
kth value, referring to winding k, is possible in the Attribute selection IntMon by choosing the
corresponding subindex or directly in the Attribute selection editor by adding :k to the name of
the parameter (where k is between 0 and 14). Examples of such array parameters are the load-
ing loading w, the nominal current Inom w, the rating factor ratfac, the star-point voltage Ustar,
the star-point current Istar, the zero-sequence circulating current in a delta-winding i0Delta and
I0Delta.

### 3.2 Relationship between per-unit and absolute values

#### 3.2.1 Reactance between two windings

A leakage reactance in Ω between a pair of windings i and j, as seen from winding j and referred
to the voltage of winding j, needs to be divided by the reference impedance between the two
windings to get the p.u. value:

                                       XΩ,ij
                               xij =                                     p.u.                (17)
                                       Zref,ij
<!-- p.10 -->

The reference impedance is calculated as:
                                                2
                                              Ur,j
                              Zref,ij =                                       Ω                      (18)
                                             Sr min
where Ur,j is the rated voltage of winding j in kV and Sr min is the minimum of the rated powers
between the two windings.

For example, the following is valid for the XΩ,W 1−W 2 impedance given in Ω referred to the rated
voltage of the W2 winding:
                                                    min(Sr,W 1 ,Sr,W 2 )
                   xW 1−W 2 = XΩ,W 1−W 2 ·                 2                            p.u.         (19)
                                                         Ur,W  2

#### 3.2.2 Reactance of a winding

In the case of the simplified input mode, the p.u. reactance of winding i, given its value in Ω
referred to the winding nominal voltage, is calculated as:
                                         XΩ,i
                                  xi =                                     p.u.                      (20)
                                         Zref,i
The reference impedance is calculated as:
                                              2
                                             Ur,i
                                  Zref,i =                                   Ω                       (21)
                                             Sr,i
where Ur,i and Sr,i are the rated voltage and power of winding i in kV and MVA respectively.

For example, the following is valid for the XΩ,W 2 impedance given in Ω referred to the rated
voltage of the W2 winding:
                                                  Sr,W 2
                           xW 2 = XΩ,W 2 ·         2                             p.u.                (22)
                                                  Ur,W 2

#### 3.2.3 Resistance of a winding

The p.u. resistance of winding i, given its value in Ω referred to the winding nominal voltage, is
calculated as:
                                 RΩ,i
                          ri =                                      p.u.                     (23)
                                Zref,i
where Zref,i is given in equation 21.

For example, the following is valid for the RΩ,W 2 impedance given in Ω referred to the rated
voltage of the W2 winding:
                                                  Sr,W 2
                           rW 2 = RΩ,W 2 ·         2                           p.u.                  (24)
                                                  Ur,W 2

### 3.3 No-load current

If the no-load current is measured from e.g. the second winding W2, the no-load current curmag
in %, based on the apparent power of the first winding W1, is calculated from the measured no-
load current I0 in kA at the W2 winding as:
                             I0         Sr,W 2                                          Sr,W 2
              curmag =              ·          · 100             where     Ir,W 2 = √                (25)
                           Ir,W 2       Sr,W 1                                          3 · Ur,W 2
<!-- p.11 -->

where Sr,W 2 is the rated apparent power in MVA of the W2 winding, Sr,W 1 is the rated apparent
power in MVA of the first winding W1 and Ur,W 2 is the rated voltage in kV of the W2 winding.
Similar formulas apply if the magnetization current is measured from a different winding than
W2.

### 3.4 Nominal power and current

The multi-winding transformer model in PowerFactory does not support the definition of a char-
acteristic for the rating factor, nor it supports the definition of a thermal rating object.

The calculation parameter Inom w (array of length N) takes into consideration the actual tap
position, depending on the tap dependent rating configuration, see section 3.4.1.

#### 3.4.1 Nominal current

The calculation of the nominal current of a winding with a tap defined is tap dependent, ac-
cording with the selected tap configuration. The nominal currents of all other windings is not
tap dependent. The winding nominal currents are available in the array calculation parameter
Inom w.

The nominal current for winding k is determined as follows:

                                  Inom wk = ratf ack · Ir,k,tap · ntnum                     (26)

where

    • ratf ack is the rating factor for winding k, defined on the element Basic Data page

    • ntnum is the number of parallel transformers, defined on the element Basic Data page
    • Ir,k,tap is described below

The tap dependent rated current Ir,k,tap is calculated, only for the winding with a tap defined,
depending on the type parameter iTaploading (Tap dependent rating - Configuration):

    • No dependency (Constant current)
      The rated current is constant and independent of the tap position:
                                                         Sr,k
                                          Ir,k,tap = √            = Ir,k   kA               (27)
                                                         3 · Ur,k

    • Full Capacity Below Normal (FCBN)
      The rated current is decreased for taps resulting in voltage above normal and increased
      for taps resulting in voltage below normal. If supplied with the voltage corresponding to
      the actual tap position, the transformer will supply full capacity (rated MVA) at each tap
      position:
                                                             Sr,k
                                      Ir,k,tap = √                           kA             (28)
                                                     3 · Ur,k · |tapRatio|
<!-- p.12 -->

    • Reduced Capacity Below Normal (RCBN)
      The rated current is decreased for taps resulting in voltage above normal. It is constant
      and equal to rated current for taps resulting in voltage below normal. If supplied with the
      voltage corresponding to the actual tap position, the transformer will supply full capacity
      (rated MVA) for taps resulting in voltage above normal, but reduced capacity for taps
      resulting in voltage below normal:

         – tap position above neutral tap position:

                                                                Sr,k
                                         Ir,k,tap = √                           kA                 (29)
                                                        3 · Ur,k · |tapRatio|

         – tap position below neutral tap position:

                                                            Sr,k
                                             Ir,k,tap = √            = Ir,k   kA                   (30)
                                                            3 · Ur,k

where

                                                                                               !
                                               dutap
               tapRatio = 1 + (tap − nntap0) ·       ·           cos(phitr) + j · sin(phitr)       (31)
                                                100

and

    • nntap is the neutral tap position defined in the type
    • dutap is the additional voltage per tap defined in the type

    • phitr is the phase of dutap defined in the type
    • tap is the actual tap position in the calculation or simulation
    • Sr,k is the rated power in MVA for the k-side

    • Ur,k is the k-winding rated voltage in kV
    • Ir,k is the k-winding rated current in kA

For all other winding without a tap, then the corresponding of equations 30 is always used at
that side.
<!-- p.13 -->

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

                                    Ik
                   loading wk =           · 100 %
                                 Inom wk
                       loading = max(loading w1 , loading w2 , ..., loading wN )   %

    • loading : Maximum loading in %

    • loading wk : Loading of winding k in %
    • Inom wk : Nominal current of winding k in kA, see section 3.4.1
    • Ik : Magnitude of the current at winding k in kA

For an unbalanced load flow calculation the highest current of all phases/neutral is used.

#### 4.2.2 Losses

For an N winding transformer, the losses are calculated as follows:
<!-- p.14 -->

                                       Table 4.1: Losses Quantities

               Quantity      Unit            Description                  Value
                                                                          PN
                 P loss      MW              Losses (total)            = n=1 Pk
                                                                          PN
                 Qloss       Mvar       Reactive-Losses (total)        = n=1 Qk
               P lossld      MW              Losses (load)         = P loss − P lossnld
               Qlossld       Mvar       Reactive-Losses (load)     = Qloss − Qlossnld
               P lossnld     MW            Losses (no load)          Gmload/1000
               Qlossnld      Mvar      Reactive-Losses (no load)     Xmload/1000

where Gmload and Xmload are calculated as:

                         Gmload = Re(umag · imag ∗ ) · Sr,1 · ntnum · 1000   kW
                         Xmload = Im(umag · imag ∗ ) · Sr,1 · ntnum · 1000   kvar

and

    • umag is the actual phasor voltage over the transformer magnetising branch in p.u.
    • imag is the actual phasor current over the transformer magnetising branch in p.u.
    • Sr,1 is the rated power of winding W1
    • Pk is the total active power at winding k in MW
    • Qk is the total reactive power at winding k in Mvar
    • ntnum is the number of parallel transformers

### 4.3 Calculation Quantities for linear DC Load Flow

#### 4.3.1 Loading

For an N winding transformer, the loading of the transformer is calculated as follows:

                                    |Pk |
                   loading wk =           · 100 %
                                  P nomk
                        loading = max(loading w1 , loading w2 , ..., loading wN )   %

where:

    • Pk : Active power at terminal k
    • P nomk : Nominal power at side k

The the nominal power is calculated as:
                   √
    • P nomk =         3 · Un,k · Inom wk

with the nominal current Inom wk calculated according to equations 26 and 30. Un,k is the
busbar line-line nominal voltage in kV at the side k.
<!-- p.15 -->

#### 4.3.2 Losses

Losses are not calculated in the linear DC Load Flow.
<!-- p.16 -->

## 5 Harmonics/Power Quality

On the Harmonics page of the transformer type, frequency-dependent characteristics can be
defined for the positive-sequence resistances and reactances. The characteristic defined for
r1(f ) is applied to all positive-sequence winding resistances. The characteristic defined for
l1(f ) is applied to all positive-sequence winding inductances.

Frequency-dependent characteristics can be defined also for the zero-sequence resistances
and reactances. The characteristic defined for r0(f ) is applied to all zero-sequence winding
resistances. The characteristic defined for l0(f ) is applied to all zero-sequence winding induc-
tances.

Therefore, all positive-sequence resistances are assumed to have the same frequency depen-
dency (according to r1(f )). The same is true for the positive-sequence inductances (according
to l1(f )), zero-sequence resistances (according to r0(f )) and inductances (according to l0(f )).

A frequency-dependent positive-sequence magnetizing admittance can also be defined, by
defining a characteristic for the imaginary and real part of the admittance.

If the characteristic is defined through a Frequency Polynomial Characteristic (ChaPol) element,
then it is automatically defined as relative to rated values. If the characteristic is defined through
a Parameter Characteristic - Vector (ChaVec) element, then it can be defined as relative (in p.u.
or %) or in absolute p.u. values.
<!-- p.17 -->

## 6 Inputs variables of the load flow model

                            Table 6.1: Input definition of the load flow model

                   Input Signal       Symbol      Description                      Unit
                   nt in                          Tap position, controller input
<!-- p.18 -->

## 7 Inputs/Outputs/State variables of the dynamic models

### 7.1 Stability Model (RMS)

                              Table 7.1: Input definition of the RMS-model

                   Input Signal       Symbol      Description                      Unit
                   nntapin                        Tap position, controller input

                             Table 7.2: Output definition of the RMS-model

      Parameter       Symbol        Description                                              Unit
      I0rDelta                      Circulating current in Delta-Winding, Real Part          kA
      I0iDelta                      Circulating current in Delta-Winding, Imaginary Part     kA

### 7.2 EMT-Model

## References

                              Table 7.3: Input definition of the EMT-model

                   Input Signal       Symbol      Description                      Unit
                   nntapin                        Tap position, controller input

                        Table 7.4: State variables definition of the EMT-model

          Parameter        Symbol       Description                                       Unit
          i0Delta                       Zero sequence current in Delta winding (HV)       p.u.
          psim r                        Magnetising flux alpha-component                  p.u.
          psim i                        Magnetising flux beta-component                   p.u.
          psim 0                        Magnetising flux gamma-component                  p.u.

                             Table 7.5: Output definition of the EMT-model

              Parameter        Symbol       Description                               Unit
              psim a                        Magnetising flux—Mag. flux, phase a       p.u.
              psim b                        Magnetising flux—Mag. flux, phase b       p.u.
              psim c                        Magnetising flux—Mag. flux, phase c       p.u.
