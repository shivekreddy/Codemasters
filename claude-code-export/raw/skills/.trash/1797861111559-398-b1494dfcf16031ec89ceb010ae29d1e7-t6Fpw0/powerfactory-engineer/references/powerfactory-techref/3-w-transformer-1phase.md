# PowerFactory 2025 Technical Reference: Single Phase Three Winding Transformer (ElmTr3, TypTr3)

Source: `TechRef_3-W-Transformer_1Phase.pdf`, DIgSILENT PowerFactory 2025, 29 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Basic winding configurations (p.5)
    - 1.1.1 Positive sequence models (p.8)
    - 1.1.2 Positive sequence input parameters (p.9)
    - 1.1.3 Zero sequence models (p.15)
  - 1.2 Nominal power and current (p.20)
    - 1.2.1 Nominal current (p.20)
    - 1.2.2 Nominal power (p.23)
- 2 Load Flow Analysis (p.25)
  - 2.1 Calculation Quantities for AC Load Flow (p.25)
    - 2.1.1 Loading (p.25)
    - 2.1.2 Losses (p.25)
- Input/Output Definitions of Dynamic Models (p.25)

---
<!-- p.5 -->

## 1 General Description

PowerFactorysingle-phase 3-winding transformer supports two types of windings. For a D wind-
ing, the two endings are connected between two different phases. The D winding is assumed
to short-circuit the zero sequence through its impedance, i.e. it acts at the zero sequence as a
stabilizing winding (equivalent to a delta winding in a three-phase transformer). Additionally it
can be grounded through an impedance at one end, which may or may not be connected to a
phase/neutral. A YN winding represents a centre-tapped winding, can have neutral and can be
grounded (both at centre-tap).

The PowerFactory YN and D naming for the single-phase windings are often also referred to
as ”IN” and ”I” windings respectively. The name of the single-phase transformer vector group
according to this nomenclature is displayed as a comment in the vector group frame on the Type
basic data page. For ex. a ”YNdyn” vector group is also referred to as ”INi0in0”. The ”0” for the
MV and LV windings indicate that the voltage measured between first and second phases are in
phase with the voltage measured between first and second phases on the HV side (zero phase
shift). The vector group ”INi6in6” (180 deg phase-shift) is not explicitly supported, but can be
achieved by swapping the phases at the terminals at which the MV and LV side are connected.

The rated voltage of the transformer for the HV-, MV- and the LV-side is always the rated voltage
between phase 1 and phase 2. If one phase is connected to neutral (ground) the rated phase-
neutral (ground) voltage should be entered.

The single-phase three-winding transformer supports the automatic tap changer control with
the same features and options as for the three-phase 3-winding transformer. Please refer to the
three-phase 3-winding transformer technical reference for further details.

Saturation of the magnetizing reactance is represented in the same way as for the three-phase
2-winding transformer model. Please refer to the three-phase 2-winding transformer technical
reference for further details.

### 1.1 Basic winding configurations

Some of the basic winding configurations are reported in the following figures. Autotransformer
connection is only possible between two D windings. In this case, the third winding can be both
D or YN.
<!-- p.6 -->

                                        HV                                     MV

                                             Optional               Optional
                                                                                          HV

                                                   Ze,HV                    Ze,MV

                                                                               LV

                                                                                                    Ze,HV

                                                                    Optional

                                                                            Ze,LV

       Figure 1.1: D-D-D vector group. For each winding, phase 2 can be connected, grounded or
       both connected and grounded
                                        HV
                                                                               MV            HV

                                             Optional
                                                                                    N    N
                                                                       Ze,MV
                                                   Ze,HV
                                                                            Optional     Optional

                                                                           LV
                                                                       MV/LV
                      MV

                                                                 Optional
al         Optional                                                                 N
                                     HV                                Ze,LV

                                                                      Ze,MV/LV
                                                                         Optional
e,HV            Ze,MV

                      LV                                               LV/MV

                                                Ze,HV

           Optional

       Figure 1.2:
                Ze,LVD-D-D vector group (autotransformer between any two windings). For the two wind-
       ings of the autotransformer, phase 2 is always connected; the common grounding is defined
       in the dialog only for the higher voltage winding (if grounded, phase 2 should normally be con-
       nected to neutral)

                      MV                HV                                     MV

al
                           N        N                                               N
       DIgSILENT
              Ze,MVPowerFactory 2025, Technical Reference              Ze,MV                                2
e,HV   Single Phase Three Winding Transformer (ElmTr3,TypTr3)
                 Optional            Optional                               Optional
<!-- p.7 -->
                                                                              LV

                                                                                                  Ze,HV

                                                                   Optional
       1   General Description
                                                                           Ze,LV

                                        HV
                                                                              MV           HV

                                             Optional
                                                                                   N   N
                                                                      Ze,MV
                                                  Ze,HV
                                                                           Optional    Optional

                                                                          LV
                                                                      MV/LV
                      MV

                                                                Optional
al         Optional                                                                N
                                     HV
                                                                      Ze,LV

                                                                     Ze,MV/LV
e,HV            Ze,MV                                                   Optional

                      LV                                              LV/MV
       Figure 1.3: D-YN-YN vector group.  For the D winding, phase 2 can be connected, grounded or
                                      Ze,HV
       both connected and grounded. For the YN windings, the tapped midpoint can be connected to
       neutral, grounded or both connected and grounded
           Optional

                Ze,LV

                      MV                HV                                    MV

al
                           N        N                                              N
               Ze,MV                                                  Ze,MV
e,HV
                 Optional            Optional                              Optional

                      LV                                                      LV

                           N                                                       N
               Ze,LV                                                  Ze,LV

                 Optional                                                  Optional

       Figure 1.4: YN-YN-YN vector group. For each winding, the tapped midpoint can be connected
       to neutral, grounded or both connected and grounded
<!-- p.8 -->

#### 1.1.1 Positive sequence models

For single-phase elements the positive sequence voltage in p.u. is defined in PowerFactory as:

                                                     uL1 − uL2
                                              u1 =                                             (1)
                                                         k

where uL1 and uL2 are the phasor
                             √      voltages of the first and second phase, k = 2 if connected to
a BI-phase terminal or k = 3 if connected to a three-phase terminal. Hence the positive se-
quence voltage is closely linked to the voltage difference between the two phases of a winding.
A similar equation holds for the definition of the positive sequence current.

The positive sequence equivalent circuits for the single-phase 3-winding transformer is similar
to that of the three-phase 3-winding transformer and they are reported below. The voltage at the
terminals are the positive sequence voltages calculated according to 1. The detailed positive-
sequence models with impedances in per unit are shown in Figure 1.5 and Figure 1.6. The
positive sequence equivalent is the same for a single-phase YN winding or a D winding with-
out internal grounding (hence with phase 2 connected). Each of the HV, MV, and LV windings
has a resistance and a leakage reactance designated by rCu and Xσ together with the corre-
sponding winding initials. An ideal transformer with a 1:1 turns ratio links the three windings at
the magnetic star point. The models also include a magnetisation reactance and an iron loss
resistance designated respectively by xM and rF e . The magnetisation reactance and the iron
loss resistance can be modelled at different positions (star point, HV-Side, MV-Side or LV-Side).
Also the position of the taps can be changed from the star point (Figure 1.5) to the terminal
sides (Figure 1.6) with the default position being the star point.

Figure 1.5: PowerFactorypositive-sequence model of the single-phase 3-winding transformer,
taps modelled at star point
<!-- p.9 -->

Figure 1.6: PowerFactorypositive-sequence model of the single-phase 3-winding transformer,
taps modelled at terminals

If a D winding is grounded and its phase 2 is not connected, the above positive sequence
equivalent circuits are still valid, but the positive sequence voltage and current must be intended
as the voltage across the winding and the current through the winding. If re and xe are the
internal grounding resistance and reactance connected between winding ending 2 and ground,
then in p.u.:

                                         i1 = iL1                                                 (2)
                                        u1 = uL1 − (re + jxe) · i1                                (3)

#### 1.1.2 Positive sequence input parameters

    Ur,HV ,                 kV         Rated voltages on HV/MV/LV side
    Ur,M V ,
    Ur,LV
    Sr,HV ,                 MVA        Rated power for the windings on HV/MV/LV side
    Sr,M V ,
    Sr,LV
    usc,HV −M V ,           %          Relative short-circuit voltage of paths HV-MV, MV-LV,
    usc,M V −LV ,                      LV-HV
    usc,LV −HV
    PCu,HV −M V ,           kW         Copper losses of path HV-MV, MV-LV, LV-HV
    PCu,M V −LV ,
    PCu,LV −HV
    ur,sc,HV −M V ,         %          Relative short-circuit voltage, resistive part of paths
    ur,sc,M V −LV ,                    HV-MV, MV-LV, LV-HV
    ur,sc,LV −HV
    X/RHV −M V ,                       Relative short-circuit voltage, X/R ratio of path HV-MV,
    X/RM V −LV ,                       MV-LV, LV-HV
    X/RLV −HV
    i0                      %          No-load current, related to rated current at HV side
    PF e                    kW         No-load losses
<!-- p.10 -->

Rated currents

The rated currents (HV, MV, LV) are:
                                                    Sr,HV
                                           Ir,HV =             kA
                                                    Ur,HV
                                                    Sr,M V
                                           Ir,M V =             kA                          (4)
                                                    Ur,M V
                                                    Sr,LV
                                            Ir,LV =            kA
                                                    Ur,LV

The following sections briefly describe the measurements performed in order to determine the
parameters of a single-phase three-winding transformer. The equivalent circuits describing the
test measurements are conceptually similar to the ones for a three-phase three-winding trans-
former. In order to perform the positive sequence short-circuit tests for a single-phase trans-
former, a single-phase voltage source is connected between phase 1 and 2 of the supplied
side, while phase 1 and 2 are shorted on the relevant shorted winding.

##### 1.1.2.1 HV-MV Measurement

                    Figure 1.7: Short-circuit on MV-side, open-circuit on LV-side

The short-circuited winding (MV-side) should carry the current according to:
                                              M in(Sr,HV ,Sr,M V )
                                   Im,M V =                           kA
                                                    Ur,M V

The positive-sequence short-circuit voltage HV-MV can be calculated from the measured volt-
age on the HV-side:

                                                         Usc,HV
                                      usc,HV −M V =             · 100 %
                                                         Ur,HV

The real part of the short-circuit voltage can be specified in different ways:

    • Copper Losses in kW:
      The measured active power flow in kW can be directly entered into the corresponding
      input field
<!-- p.11 -->

    • Real part of short-circuit voltage in %:
                                                      PCu,HV −M V
                             ur,sc,HV −M V =                                · 100 %
                                                M in(Sr,HV ,Sr,M V ) · 1000
              with PCu in kW.
    • X/R ratio:
      Imaginary part of the short-circuit voltage HV-MV:
                                            q
                                                2            2
                             ui,HV −M V = Usc,HV     −M V − Ur,sc,HV −M V

      X/R ratio for HV-MV:
                                                              Ui,HV −M V
                                          X/RHV −M V =
                                                              Ur,HV −M V

The short-circuit voltage and impedance are referred to the minimum of the HV-side and MV-
side rated powers.
                                      ur,sc,HV −M V
                        rCu,HV −M V =                = rCu,HV + rCu,M V
                                          100 %
                                         ui,sc,HV −M V
                           xσ,HV −M V =                = xσ,HV + xσ,M V
                                             100 %

##### 1.1.2.2 MV-LV Measurement

                    Figure 1.8: Short-circuit on LV-side, open-circuit on HV-side

The short-circuited winding (LV-side) should carry the current calculated as:
                                              M in(Sr,M V ,Sr,LV )
                                   Im,LV =                             kA
                                                    Ur,LV

The positive-sequence short-circuit voltage MV-LV can be calculated from the measured voltage
on the MV-side as:

                                                         Usc,M V
                                      usc,M V −LV =              · 100 %
                                                         Ur,M V

The real part of the short-circuit voltage can be specified in different ways:
<!-- p.12 -->

    • Copper Losses in kW:
      The measured active power flow in kW can be directly entered into the corresponding
      input field
    • Real part of short-circuit voltage in %:

                                                      PCu,M V −LV
                              ur,sc,M V −LV =                               · 100 %
                                                M in(Sr,M V ,Sr,LV ) · 1000

              with PCu in kW.

    • X/R ratio:
      Imaginary part of the short-circuit voltage HV-MV:
                                            q
                                                 2           2
                              ui,M V −LV = Usc,M    V −LV − Ur,sc,M V −LV

      X/R ratio for HV-MV:
                                                           Ui,M V −LV
                                           X/RM V −LV =
                                                           Ur,M V −LV

The short-circuit voltage and impedance are referred to the minimum of the MV-side and LV-side
rated powers.
                                          ur,sc,M V −LV
                           rCu,M V −LV =                 = rCu,M V + rCu,LV
                                              100 %
                                             ui,sc,M V −LV
                               xσ,M V −LV =                = xσ,M V + xσ,LV
                                                 100 %

##### 1.1.2.3 LV-HV Measurement

                    Figure 1.9: Short-circuit on LV-side, open-circuit on MV-side

The short-circuited winding (LV-side) should carry the current calculated as:

                                              M in(Sr,HV ,Sr,LV )
                                    Im,LV =                         kA
                                                    Ur,LV

The positive-sequence short-circuit voltage LV-HV can be calculated from the measured voltage
on the HV-side as:
<!-- p.13 -->

                                                         Usc,HV
                                      usc,LV −HV =              · 100 %
                                                         Ur,HV

The real part of the short-circuit voltage can be specified in different ways:

    • Copper Losses in kW:
      The measured active power flow in kW can be directly entered into the corresponding
      input field
    • Real part of short-circuit voltage in %:
                                                      PCu,LV −HV
                              ur,sc,LV −HV =                               · 100 %
                                                M in(Sr,HV ,Sr,LV ) · 1000
              with PCu in kW.
    • X/R ratio:
      Imaginary part of the short-circuit voltage LV-HV:
                                             q
                                                 2          2
                              ui,LV −HV = Usc,LV     −HV − Ur,sc,LV −HV

      X/R ratio for LV-HV:
                                                              Ui,LV −HV
                                           X/RLV −HV =
                                                              Ur,LV −HV

The short-circuit voltage and impedance are referred to the minimum of the LV-side and HV-side
rated powers.
                                          ur,sc,LV −HV
                           rCu,LV −HV =                 = rCu,LV + rCu,HV
                                              100 %
                                             ui,sc,LV −HV
                                xσ,LV −HV =               = xσ,LV + xσ,HV
                                                 100 %

##### 1.1.2.4 Magnetizing impedance measurement

             Figure 1.10: Measurement of iron losses and no load current on LV-side
<!-- p.14 -->

The no-load current in % referred to the HV-side rated power (type parameter curm3) is calcu-
lated according to the following equation::

                               I0     S                                   S
                        i0 = Ir,LV · Sr,LV
                                       ref
                                           · 100 % with          Ir,LV = Ur,LV
                                                                          r,LV
                                                                                  kA

I0 measured no load current in kA
PF e measured iron losses in kW (type parameter pfe)

Sref = Sr,HV in MVA → reference power in PowerFactory is equal to HV-side rated power

The measured active power PF e in kW is entered directly into the corresponding PowerFactory
input field. The p.u. magnetizing impedance, reactance and iron loss resistance are related to
the measured no-load current and iron losses according to:

                                                           i0
                                                  yM =
                                                         100 %

                                       Sref
                           rF e =                   PF e in kW and Sref in MVA
                                    PF e · 1000

                                                           1
                                          xM = p     2 − (1/r )2 )
                                                   (yM       Fe

##### 1.1.2.5 Relation between input parameters and absolute impedances

The relation between the input parameters in the type and element dialogues and the absolute
impedances are described in the following:

Impedance ZHV −M V seen from the HV-side:

                                  M in(Sr,HV ,Sr,M V )
     usc,HV −M V = ZHV,M V ·              2
                                        Ur,HV
                                                       · 100 %   with ZHV −M V in Ω referred to Ur,HV

Impedance ZM V −LV seen from the MV-side:

                                 M in(Sr,M V ,Sr,LV )
     usc,M V −LV = ZM V,LV ·             2
                                       Ur,M
                                                      · 100 %    with ZM V −LV in Ω referred to Ur,M V
                                            V

Impedance ZLV −HV seen from the LV-side:

                                  M in(Sr,LV ,Sr,HV )
      usc,LV −HV = ZLV,HV ·               2
                                        Ur,LV
                                                      · 100 %    with ZLV −HV in Ω referred to Ur,LV
<!-- p.15 -->

#### 1.1.3 Zero sequence models

For single-phase elements the zero sequence voltage in p.u. is defined in PowerFactory as:

                                                       uL1 + uL2
                                                u0 =                                               (5)
                                                           k

where uL1 and uL2 are the phasor
                              √     voltages of the first and second phase, k = 2 if connected to
a BI-phase terminal or k = 3 if connected to a three-phase terminal. A similar equation holds
for the definition of the zero sequence current.

The zero sequence short-circuit impedances are assumed to be equal to the positive sequence
ones (usually zero sequence short-circuit tests are not available).

An ungrounded D winding (hence, with phase 2 connected) is seen from its terminals as an
open circuit at the zero sequence. For a grounded D winding with phase 2 connected a zero
sequence current can flow at its terminals. For a grounded D winding without connection of
phase 2 there is no need to treat the zero sequence (treating solely the positive sequence is
enough to determine its behaviour). In all cases, a D winding, when not part of an autotrans-
former, is assumed to be winded in such a way to act as a stabilizing winding, thus providing
a short-circuiting path for the zero sequence (analogously to a delta winding for a three-phase
transformer).

The zero-sequence model of a single-phase three-winding transformer depends on the vector
group of each winding. The following sections describe the different vector groups.

Note: If the transformer has a delta winding, the zero sequence magnetising impedance is ne-
glected since in reality it is effectively short circuited by the delta (stabilizing) winding impedance
(this impedance is lower than the magnetising impedance). If the transformer vector group is
YNynyn, the zero sequence magnetising impedance is assumed equal to the positive sequence
magnetising impedance.

In the following √
                 figures, k = 2 if the corresponding transformer side is connected to a BI-phase
terminal or k = 3 if connected to a three-phase terminal.

##### 1.1.3.1 Ungrounded D-d-d connection (Delta-delta-delta)

                                                       xσ0,LV rCu0,LV
                                                                                u0,LV

                               rCu0,HV xσ0,HV

                                                       xσ0,MV rCu0,MV
                                                                        u0,MV
                  u0,HV

                                                1:1

Figure 1.11: Zero-sequence model of single-phase D-d-d transformer. All d windings are un-
grounded
<!-- p.16 -->

According to Figure 1.11 the zero-sequence impedances have no influence on the zero-sequence
voltage. An ungrounded D winding with phase 2 connected is seen from its terminals as an open
circuit at the zero sequence.

##### 1.1.3.2 Grounded D-d-d connection (Delta-delta-delta)

                                                         xσ0,LV rCu0,LV                          iL1,LV
                                                                                                          uL1,LV
                                                                                                 iL2,LV
                                  rCu0,HV xσ0,HV                                 iL1,MV
                                                                                              k·i0,LV      uL2,LV
                   iL1,HV                                xσ0,MV rCu0,MV
          uL1,HV                                                                     uL1,MV   xE,LV

                   iL2,HV                                                       iL2,MV        rE,LV
                            k·i0,HV                1:1
                                                                      k·i0,MV
          uL2,HV                                                                     uL2,MV
                   xE,HV                                              xE,MV

                    rE,HV                                             rE,MV

Figure 1.12: Zero-sequence model of single-phase D-d-d transformer. All d windings are inter-
nally grounded and phase 2 is connected

According to Figure 1.12 a zero-sequence current can flow to ground from the d winding termi-
nals but no zero sequence voltage can be transformed from a d winding to another winding.

                                                            iL1 + iL2
                                                     i0 =                                                           (6)
                                                                k

                                uL2 = k · (re + jxe) · i0 = (re + jxe) · (iL1 + iL2 )                               (7)
<!-- p.17 -->

##### 1.1.3.3 YN-d-d connection (Grounded wye-delta-delta)

          rCu0,HV xσ0,HV                     xσ0,MV rCu0,MV
                                                                                                u0,MV

                                             xσ0,LV rCu0,LV
                                                                      u0,LV             uN,MV
u0,HV                k·xE,HV
             uN,HV
                     k·rE,HV
                                    1:1                       uN,LV

              Figure 1.13: Zero-sequence model of single-phase YN-d-d transformer

Figure 1.13 shows that the LV-side and the MV-side have no zero-sequence connection to the
terminals. Both delta windings are short-circuited in the zero-sequence system (they act as a
stabilizing winding). The zero-sequence magnetizing impedance is neglected.

##### 1.1.3.4 YN-yn-d connection (Grounded wye-grounded wye-delta)

          rCu0,HV xσ0,HV                     xσ0,MV rCu0,MV
                                                                                                u0,MV

                                             xσ0,LV rCu0,LV
                                                                      u0,LV             uN,MV
u0,HV                k·xE,HV                                                  k·xE,MV
             uN,HV
                     k·rE,HV                                                  k·rE,MV
                                    1:1                       uN,LV

                      Figure 1.14: Zero-sequence model of YN-yn-d transformer
<!-- p.18 -->
                                                xσ0,LV rCu0,LV
                                                                          u0,LV                uN,MV
u0,HV                kH·xE,HV                                                       kM·xE,MV
1   Generalu Description
              N,HV
                     kH·rE,HV                                                       kM·rE,MV
                                         1:1

##### 1.1.3.5 YN-yn-yn connection (Grounded wye-grounded wye-grounded wye)

          rCu0,HV xσ0,HV                        xσ0,MV rCu0,MV
                                                                                                       u0,MV
                           xM      rfe

                                                xσ0,LV rCu0,LV
                                                                          u0,LV                uN,MV
u0,HV
             uN,HV

                                         1:1
                                                                  uN,LV
                     kH·xE,HV                          kL·xE,LV                     kM·xE,MV

                     kH·rE,HV                          kL·rE,LV                     kM·rE,MV

                      Figure 1.15: Zero-sequence model of YN-yn-yn transformer

##### 1.1.3.6 D-d-d auto-transformer (Delta-Delta-delta auto transformer)

                                          1:1
                                                    xσ0,LV rCu0,LV
                                                                                                       u0,LV

          rCu0,HV xσ0,HV                            xσ0,MV rCu0,MV

                                                                                  u0,MV

                                   kH·i0,HV+kM·i0,MV
u0,HV                      xE,HV

                           rE,HV

            Figure 1.16: Zero-sequence model of single-phase D-d-d auto transformer
<!-- p.19 -->

For the two d windings of the autotransformer (HV and MV side in the shown case), the following
holds (all currents are in kA, all voltages in kV and all impedances in Ω):

                                                                     U L2,HV
                                      kH · I 0,HV + kM · I 0,M V =                                     (8)
                                                                 re,HV + jxe,HV
                                                                     U L2,HV
                       I L1,HV + I L2,HV + I L1,M V + I L2,M V =                                       (9)
                                                                 re,HV + jxe,HV

                                             U L2,HV = U L2,M V                                      (10)

                                                                           √
where kH = 2 if the HV side is connected to a BI-phase terminal or kH = 3 if the HV side is
connected√to a three-phase terminal, kM = 2 if the MV side is connected to a BI-phase terminal
or kM = 3 if the MV side is connected to a three-phase terminal. In case of an ungrounded
autotransformer, the equation 8 simplifies to:

                                       kH · I 0,HV + kM · I 0,M V = 0                                (11)

                               I L1,HV + I L2,HV + I L1,M V + I L2,M V = 0                           (12)

##### 1.1.3.7 D-d-yn auto-transformer (Delta-Delta-grounded wye auto transformer)

                                    1:1
                                              xσ0,LV rCu0,LV
                                                                                                   u0,LV

          rCu0,HV xσ0,HV                      xσ0,MV rCu0,MV                               uN,LV

                                                                        u0,MV

                               kH·i0,HV+kM·i0,MV
                                                                                kL·xE,LV
u0,HV                 xE,HV
                                                                                kL·rE,LV
                      rE,HV

                    Figure 1.17: Zero-sequence model of D-d-yn auto transformer

For the autotransformer, equations 8, 11 and 10 are still valid.
<!-- p.20 -->

### 1.2 Nominal power and current

The following PowerFactory parameter are available and displayed in the transformer dialogue
and can also be used in scripts or on the flexible data page:

    • Inom h, Inom m and Inom l are the nominal currents in kA

    • Snom h, Snom m and Snom l are the nominal powers in MVA

When e.g. a characteristic is defined for the rating factor, the actual values (considers charac-
teristics) can be accessed as follow:

    • Inom h a, Inom m a and Inom lv are the actual nominal currents

    • Snom h a, Snom m a and Snom l a are the actual nominal powers

It is noted that Inom h, Inom m, Inom l, Inom h a, Inom m a and Inom l a do not take into
account the actual tap position, i.e. they are calculated assuming neutral tap position. The
actual tap is instead taken in consideration by the calculation parameters Inom HV , Inom M V
and Inom LV , depending on the tap dependent rating configuration, see section 1.2.1.

#### 1.2.1 Nominal current

The calculation of the nominal currents depends whether a thermal ratings object is selected or
not and are tap dependent, according with the selected tap configuration. The nominal currents
(calculation parameters) Inom HV , Inom M V and Inom LV are used to calculate the loading
of the transformer.

If a thermal ratings object is selected for the corresponding side, the nominal currents are de-
termined as follows:

    • if the continuous rating is entered in MVA:

                                                ContRating · nt3num
                                      Inom HV =
                                                      Ubushv
                                                ContRating · nt3num
                                     Inom M V =
                                                     Ubusmv
                                                ContRating · nt3num
                                      Inom LV =
                                                      Ubuslv
        where Ubushv , Ubusmv and Ubuslv are based on the following nominal busbar voltages:
          – for phase-phase connections (A-B, B-C, C-A) the corresponding busbar line-line
            nominal voltages in kV are used.

                                                  Ubushv = Un(bushv)
                                                  Ubusmv = Un(busmv)
                                                   Ubuslv = Un(buslv)
<!-- p.21 -->

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections and not connected to
           AC/BI system:
                                                             √
                                        Ubushv = Un(bushv) / 3
                                                              √
                                        Ubusmv = Un(busmv) / 3
                                                             √
                                         Ubuslv = Un(buslv) / 3

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections and connected to AC/BI
           system:

                                                 Ubushv = Un(bushv) /2
                                                Ubusmv = Un(busmv) /2
                                                  Ubuslv = Un(buslv) /2

    • if the continuous rating is entered in kA:

                                       Inom HV = ContRating · nt3nm
                                      Inom M V = ContRating · nt3nm
                                       Inom LV = ContRating · nt3nm

    • if the continuous rating is entered in %:

                                Inom HV = ContRating/100 · Ir,HV · nt3nm
                               Inom M V = ContRating/100 · Ir,M V · nt3nm
                                Inom LV = ContRating/100 · Ir,LV · nt3nm

where Un(bushv) , Un(busmv) and Un(buslv) are the busbar line-line nominal voltages in kV at the
high, medium and low-voltage side.

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

If a thermal ratings object is not selected, the nominal currents (in kA) are calculated as:
                               Inom HV = ratf ac h · Ir,HV,tap · nt3nm
                              Inom M V = ratf ac m · Ir,M V,tap · nt3nm                        (13)
                                Inom LV = ratf ac l · Ir,LV,tap · nt3nm

where

    • ratf ac h, ratf ac m and ratf ac l are the rating factors for the transformer HV-, MV- and
      LV-side, defined on the element Basic Data page
    • nt3nm is the number of parallel transformers, defined on the element Basic Data page

The tap dependent rated currents Ir,HV,tap , Ir,M V,tap and Ir,LV,tap are calculated depending on
the type parameter iTaploading (Tap dependent rating - Configuration):

    • No dependency (Constant current)
      The rated current is constant and independent of the tap position:
                                                Ir,HV,tap = Ir,HV
                                                Ir,M V,tap = Ir,M V                            (14)
                                                 Ir,LV,tap = Ir,LV
<!-- p.22 -->

      • Full Capacity Below Normal (FCBN)
        The rated current is decreased for taps resulting in voltage above normal and increased
        for taps resulting in voltage below normal. If supplied with the voltage corresponding to
        the actual tap position, the transformer will supply full capacity (rated MVA) at each tap
        position:
                                                         Sr,HV
                                        Ir,HV,tap =                    kA
                                                     Ur,HV · |tHV |
                                                         Sr,M V
                                        Ir,M V,tap =                   kA                              (15)
                                                     Ur,M V · |tM V |
                                                        Sr,LV
                                         Ir,LV,tap =                  kA
                                                     Ur,LV · |tLV |

      • Reduced Capacity Below Normal (RCBN)
        The rated current is decreased for taps resulting in voltage above normal. It is constant
        and equal to rated current for taps resulting in voltage below normal. If supplied with the
        voltage corresponding to the actual tap position, the transformer will supply full capacity
        (rated MVA) for taps resulting in voltage above normal, but reduced capacity for taps
        resulting in voltage below normal:
          – tap position above neutral tap position:

                                                            Sr,HV
                                           Ir,HV,tap =                    kA
                                                        Ur,HV · |tHV |
                                                            Sr,M V
                                           Ir,M V,tap =                   kA                           (16)
                                                        Ur,M V · |tM V |
                                                           Sr,LV
                                            Ir,LV,tap =                  kA
                                                        Ur,LV · |tLV |

          – tap position below neutral tap position:

                                                       Sr,HV
                                          Ir,HV,tap =         = Ir,HV kA
                                                       Ur,HV
                                                       Sr,M V
                                          Ir,M V,tap =        = Ir,M V kA                              (17)
                                                       Ur,M V
                                                       Sr,LV
                                           Ir,LV,tap =        = Ir,LV kA
                                                       Ur,LV

where

                                                                                                   !
                                      dutap HV
    tHV = 1 + (tap HV − nntap0 HV ) ·          ·           cos(phitr HV ) + j · sin(phitr HV )         (18)
                                         100
                                                                                                       !
                                         dutap M V
    tM V = 1 + (tap M V − nntap0 M V ) ·           ·        cos(phitr M V ) + j · sin(phitr M V )
                                            100
                                                                                                       (19)
                                                                                               !
                                           dutap LV
    tLV = 1 + (tap LV − nntap0 LV ) ·               ·    cos(phitr LV ) + j · sin(phitr LV )           (20)
                                              100

and
<!-- p.23 -->

    • nntap0 HV is the neutral tap position defined in the type for the HV side
    • dutap HV is the additional voltage per tap defined in the type for the HV side
    • phitr HV is the phase of dutap defined in the type for the HV side
    • tap HV is the actual HV tap position in the calculation or simulation
    • nntap0 M V is the neutral tap position defined in the type for the MV side
    • dutap M V is the additional voltage per tap defined in the type for the MV side
    • phitr M V is the phase of dutap defined in the type for the MV side
    • tap M V is the actual MV tap position in the calculation or simulation
    • nntap0 LV is the neutral tap position defined in the type for the LV side
    • dutap LV is the additional voltage per tap defined in the type for the LV side
    • phitr LV is the phase of dutap defined in the type for the LV side
    • tap LV is the actual LV tap position in the calculation or simulation
    • Sr,HV , Sr,M V , Sr,LV , Ur,HV , Ur,M V and Ur,LV are defined in section 1.1.2

If the tap changer is not defined at one side, then the corresponding of equations 17 is always
used at that side.

#### 1.2.2 Nominal power

The nominal powers (Snom h, Snom m, Snom l) and also the corresponding actual value
(Snom h a, Snom m a, Snom l a) are defined as follow:

When no thermal ratings object is selected:

                                 Snom h = Sr,HV · nt3nm · ratf ac h
                                 Snom m = Sr,M V · nt3nm · ratf ac m
                                   Snom l = Sr,LV · nt3nm · ratf ac l

and for the actual nominal powers:

                               Snom h a = Sr,HV · nt3nm · ratf ac h a
                               Snom m a = Sr,M V · nt3nm · ratf ac m a
                                Snom l a = Sr,LV · nt3nm · ratf ac l a

where:

    • Sr,HV , Sr,M V , Sr,LV , are the rated apparent powers, see also in section 1.1.2
    • nt3nm is the number of parallel transformers, defined on the element Basic Data page
    • ratf ac h, ratf ac m and ratf ac l are the rating factors for the transformer HV-, MV- and
      LV-side, defined on the element Basic Data page
    • ratf ac h a, ratf ac m a and ratf ac l a are the actual rating factors incl. defined charac-
      teristics.
<!-- p.24 -->

In case of a thermal ratings object is selected:

                                     Snom h = Ubushv · Inom HV
                                     Snom m = Ubusmv · Inom M V
                                      Snom l = Ubuslv · Inom LV

and for the actual nominal powers:

                                          Snom h a = Snom h
                                          Snom m a = Snom m
                                           Snom l a = Snom l

where:

    • Inom HV , Inom M V , Inom LV are the nominal currents at high, medium and low- volt-
      age side, see section 1.2.1.
    • Ubushv , Ubusmv and Ubuslv are based on the following nominal busbar voltages:
         – for phase-phase connections (A-B, B-C, C-A) the corresponding busbar line-line
           nominal voltages in kV are used.

                                                  Ubushv = Un(bushv)
                                                  Ubusmv = Un(busmv)
                                                   Ubuslv = Un(buslv)

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections and not connected to
           AC/BI system:
                                                             √
                                        Ubushv = Un(bushv) / 3
                                                              √
                                        Ubusmv = Un(busmv) / 3
                                                             √
                                         Ubuslv = Un(buslv) / 3

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections and connected to AC/BI
           system:

                                                 Ubushv = Un(bushv) /2
                                                Ubusmv = Un(busmv) /2
                                                  Ubuslv = Un(buslv) /2
<!-- p.25 -->

## 2 Load Flow Analysis

The tap changer control is implemented as for the three-phase three-winding transformer, please
refer to ElmTr3 technical reference for further details.

### 2.1 Calculation Quantities for AC Load Flow

#### 2.1.1 Loading

The loading of the transformer is calculated as follows:

                                      Ibushv
                        loading h =           · 100 %
                                    Inom HV
                                      Ibusmv
                       loading m =             · 100 %
                                    Inom M V
                                      Ibuslv
                        loading l =          · 100 %
                                    Inom LV
                          loading = max(loading h, loading m, loading l)   %

    • loading : Maximum loading in %

    • loading h : Loading high voltage side in %
    • loading m : Loading medium voltage side in %
    • loading l : Loading low voltage side in %

    • Inom HV : Nominal current at the high voltage side in kA, see section 1.2.1.
    • Inom M V : Nominal current at the medium voltage side in kA, see section 1.2.1.
    • Inom LV : Nominal current at the low voltage side in kA, see section 1.2.1.
    • Ibushv : Magnitude of the current at high voltage terminal

    • Ibusmv : Magnitude of the current at medium voltage terminal
    • Ibuslv : Magnitude of the current at low voltage terminal

For an unbalanced load flow calculation the highest current of all phases/neutral is used.

#### 2.1.2 Losses

## Input/Output Definitions of Dynamic Models

The losses are calculated as follows:
<!-- p.26 -->

                                      Table 2.1: Losses Quantities

          Quantity      Unit           Description                     Value
            P loss      MW             Losses (total)        = Pbushv + Pbusmv + Pbuslv
            Qloss       Mvar      Reactive-Losses (total)    = Qbushv + Qbusmv + Qbuslv
          P lossld      MW             Losses (load)            = P loss − P lossnld
          Qlossld       Mvar      Reactive-Losses (load)        = Qloss − Qlossnld
          P lossnld     MW           Losses (no load)              Gmload/1000
          Qlossnld      Mvar     Reactive-Losses (no load)         Xmload/1000

where Gmload and Xmload are calculated as:

                       Gmload = Re(umag · i∗mag ) · Sr,HV · nt3nm · 1000   kW
                      Xmload = Im(umag · i∗mag ) · Sr,HV · nt3nm · 1000    kvar

and

    • umag is the actual phasor voltage over the transformer magnetising branch in p.u.
    • imag is the actual phasor current over the transformer magnetising branch in p.u.
