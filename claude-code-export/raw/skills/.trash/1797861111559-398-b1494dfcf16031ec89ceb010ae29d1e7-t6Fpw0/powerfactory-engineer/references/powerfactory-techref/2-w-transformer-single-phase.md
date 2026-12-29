# PowerFactory 2025 Technical Reference: Single Phase Two Winding Transformer (ElmTr2, TypTr2)

Source: `TechRef_2-W-Transformer_SinglePhase.pdf`, DIgSILENT PowerFactory 2025, 24 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Single Phase Transformer Models (p.4)
    - 1.1.1 D-D Connection (non - auto transformer) (p.8)
    - 1.1.2 D-D Connection (auto transformer) (p.9)
    - 1.1.3 YN - YN Connection (p.9)
    - 1.1.4 D - YN Connection (p.10)
    - 1.1.5 YN - D Connection (p.12)
  - 1.2 Single Wire Earth Return Model (p.14)
  - 1.3 Connection (p.16)
  - 1.4 Nominal power and current (p.16)
    - 1.4.1 Nominal current (p.17)
    - 1.4.2 Nominal power (p.19)
- 2 Load Flow Analysis (p.20)
  - 2.1 Operational limits for tap changer (p.20)
  - 2.2 Calculation Quantities (p.21)
    - 2.2.1 Loading (p.21)
    - 2.2.2 Losses (p.21)

---
<!-- p.4 -->

## 1 General Description

PowerFactory supports the following types of windings for the single-phase 2-winding trans-
former, YN (centre-tapped) and D (or Y ) windings.

For a D (or Y ) winding, the two endings are connected between two different phases. The D
(or Y ) winding is assumed to short-circuit the zero sequence through its impedance, i.e. it acts
at the zero sequence as a stabilizing winding (equivalent to a delta winding in a three-phase
transformer). Additionally, only the D winding can be grounded through an impedance at one
end, which may or may not be connected to a phase/neutral.

A YN winding represents a centre-tapped winding, can have neutral and can be grounded (both
at centre-tap).

These windings are often also referred to as ”IN” and ”I” windings respectively. The name
of the single-phase transformer vector group according to this nomenclature is displayed as a
comment in the vector group frame on the Type basic data page. For ex. a YNd (or YNy) vector
group is also referred to as INi0. The ”0” for the LV windings indicate that the voltage measured
between first and second phases are in phase with the voltage measured between first and
second phases on the HV side (zero phase shift). The vector group INi6 (180 degrees phase-
shift) is not explicitly supported, but can be achieved by swapping the phases at the terminal at
which the LV side is connected.

For the single phase transformer models saturation is represented in the same way as for the
three-phase 2-winding transformer model. Please refer to the three-phase 2-winding trans-
former technical reference for further details.

### 1.1 Single Phase Transformer Models

The following chapter described the models which can be setup dependent on the vector group
of both windings. The second phase of the delta winding can be optional grounded or not. The
rated voltage of the transformer for the HV - side and the LV - side is always the rated voltage
between phase 1 and phase 2. So if one phase is connected to neutral (ground) you should add
the rated phase - neutral (ground) voltage instead of the phase - phase voltage. The following
basic models are used for the single phase transformer:

              Figure 1.1: Transformer model with tap changer modelled at HV - side
<!-- p.5 -->

              Figure 1.2: Transformer model with tap changer modelled at LV - side

Rated impedances (Zr,HV , Zr,LV )

The rated impedances are defined as follow:

                                                     2
                                                    Ur,HV
                                            Zr,HV =         Ω
                                                     Sr
                                                     2
                                                    Ur,LV
                                            Zr,LV =         Ω
                                                     Sr

where:

    • Ur,HV : Rated HV side voltage in kV
    • Ur,LV : Rated LV-side voltage in kV
    • Sr : Rated Power in MVA

Rated currents

The rated currents (HV, LV) are:
                                                     Sr
                                           Ir,HV =          kA
                                                    Ur,HV
                                                     Sr
                                            Ir,LV =         kA
                                                    Ur,LV

The relation between the mathematical parameters in the model and the parameters in the type
and element dialogs are described as follows:
<!-- p.6 -->

The short-circuit impedances:

                                           zsc = usc /100
                                                Psc /1000
                                           rsc =
                                                    S
                                                p r
                                                   2     2
                                           xsc = zsc − rsc
                                       rcu,HV = γR,HV,1 · rsc
                                       rcu,LV = (1 − γR,HV,1 ) · rsc
                                        xσ,HV = γX,HV,1 · xsc
                                        xσ,LV = (1 − γX,HV,1 ) · xsc

and the magnetizing impedance:
                                                       1
                                            zM =
                                                   i0 /100
                                                        Sr
                                            rF e =
                                                   PF e /1000
                                                          1
                                            xM = r
                                                        1     1
                                                        2 − r2
                                                       zM     Fe

and:

                                       ∆uHV = uHV (1) − uHV (2)
                                        ∆uLV = uLV (1) − uLV (2)

where,
<!-- p.7 -->

                             Table 1.1: Input- and calculation parameters

                     Zr,HV                 Ω        Rated impedance, HV side
                     Zr,LV                 Ω        Rated impedance, LV side
                     Ur,HV , Ur,LV         kV       Rated voltages on HV/LV side
                     Sr                   MVA       Rated power
                     PCu                  kW        Copper losses
                     uSC                   %        Relative short-circuit voltage
                     zSC                  p.u.      Short-circuit impedance
                     rSC                  p.u.      Short-circuit resistance
                     xSC                  p.u.      Short-circuit reactance
                     γX,HV,1              p.u.      Share of transformer short-
                                                    circuit reactance on HV side in
                                                    the positive-sequence system
                     γR,HV,1               p.u.     Share of transformer short-
                                                    circuit resistance on HV side in
                                                    the positive-sequence system
                     rCu,HV , rCu,LV       p.u.     Resistances on HV/LV sides
                     xσ,HV , xσ,LV         p.u.     Leakage reactances on HV/LV
                                                    side
                     i0                     %       no-load current
                     PF e                  kW       No-load losses
                     xM                    p.u.     Magnetizing impedance
                     rF e                  p.u.     Shunt resistance

For the zero-sequence model are the following relation used:

                                                  r0Cu = rsc
                                                   x0σ = xsc
                                            r0Cu,HV = rCu,HV
                                             r0Cu,LV = rCu,LV
                                              x0σ,HV = xσ,HV
                                              x0σ,LV = xσ,LV
                                                  r0F e = rF e
                                                  x0M = xM

The equation used for transformer the phase voltages and current to the zero-sequence are the
following:

                                               uHV (1) + uHV (2)
                                       u0HV =
                                                       2
                                               iHV (1) + iHV (2)
                                        i0HV =
<!-- p.8 -->

                                                uLV (1) + uLV (2)
                                        u0LV =
                                                        2
                                                iLV (1) + iLV (2)
                                         i0LV =
                                                        2

#### 1.1.1 D-D Connection (non - auto transformer)

The connection D - D is for example used to create from a 3 - phase or 2 - phase system, a
single phase with neutral system or a two phase system. It can also be used for a single wire
earth return connection (the second phase of both sides must be set to not connected).
The grounding impedance can be insert with the option LV - side or/and HV - side phase 2
internally grounded in the element dialog. If the second phase is grounded it’s recommended to
connect the second phase to the neutral phase (N). Further is it possible if the second phase is
grounded to disconnect the second phase (HV-side or/and LV-side). For that the corresponding
option HV-side, phase 2 connected or/and LV-side, phase 2 connected must be disabled.

                                      Figure 1.3: D - D Transformer

                                  iHV = iHV (1)         and   iLV = iLV (1)

The following conditions for the zero-sequence system of the HV - and LV - side are used if the
second phase is grounded:

                                U HV (2) = 2 · (ReHV + jXeHV ) · I0HV )
                                U HV (2) = 2 · (ReLV + jXeLV ) · I0LV

For ungrounded second phase are the following equations used:
<!-- p.9 -->

                      I0HV = 0           (no zero − sequence current is f lowing)
                       I0LV = 0          (no zero − sequence current is f lowing)

#### 1.1.2 D-D Connection (auto transformer)

For a single phase auto transformer it’s necessary to setup in the transformer type, the vector
group to D - D, and to enable the option in the element dialog: Auto Transformer.
Further is it possible to disconnect the second phase of the LV-side (disable option LV-side,
phase 2 connected.

                                      Figure 1.4: Auto Transformer

                             IHV = IHV (1)              and   ILV = ILV (1)

The following equations are used for the auto transformer:

              U HV (2) = U HV (2)       (the secondphase voltages must be equal)
        I0HV + I0LV = 0         (the sum of the zero − sequence currents must be equal zero)

#### 1.1.3 YN - YN Connection

The connection YN - YN is used to couple or to transformer two BI - phase systems.
When the option External Star Point is enabled, the LV - side star point must be connected to
the neutral phase.
<!-- p.10 -->

                                    Figure 1.5: YN - YN Transformer

                     Figure 1.6: Zero-sequence model for YN - YN connection

                                                              ′
If the tap is modelled on the HV - side only the voltage u0HV − unHV is transfer by the trans-
                                                                            ′
former ratio (1 + t). If the tap is modelled on the LV - side the voltage u0LV − unLV is transfer
by the transformer ratio (1 + t).

If the transformer is ungrounded at one side, the corresponding YN winding is assumed to act as
a stabilizing winding at the zero sequence, hence it short-circuits the zero sequence: however
this winding’s zero sequence leakage impedance is not considered.

#### 1.1.4 D - YN Connection

The connection D - YN is for example used to create a BI - phase system from a e.g. 3 - phase
system or a 2 - phase system.
When the option External Star Point is enabled, the LV - side star point must be connected to
the neutral phase. The option HV-side, phase 2 internally grounded can be enabled to ground
the second phase. If the star-point of the HV-side is grounded it is possible to disconnect the
second phase with the disabled option: HV-side, phase 2 connected.
<!-- p.11 -->

                                      Figure 1.7: D - YN Transformer

                      iHV = iHV (1)           and        iLV = (iLV (1) − iLV (2))/2

The following conditions are used if the second phase of the HV - Side winding is grounded:

                                  U HV (2) = 2 · (ReHV + jXeHV ) · I0HV )

If the second phase of the HV - side winding is not grounded the following equation is used:

                                                  I0HV = 0

The zero-sequence model for the LV - side winding shows the following picture:

                            i0HV                        x0σ   r0Cu      i0LV

                                                                               u0LV
                           u0HV           2xeLV
                                                              unLV
                                          2reLV

                 Figure 1.8: LV - side zero-sequence model for D - YN connection
<!-- p.12 -->

#### 1.1.5 YN - D Connection

The connection YN - D is for example used to create from a BI - phase system a two phase
system.
When the option External Star Point is enabled, the HV - side star point must be connected to
the neutral phase. The option LV-side, phase 2 internally grounded can be enabled to ground
the second phase. If the star-point of the LV-side is grounded it is possible to disconnected the
second phase with the disabled option: LV-side, phase 2 connected.

                                     Figure 1.9: YN - D Transformer

                      iHV = (iHV (1) − iHV (2))/2            and    iLV = iLV (1)

The following conditions are used if the second phase of the LV - side winding is grounded:

                                 U LV (2) = 2 · (ReLV + jXeLV ) · I0LV )

If the second phase of the HV - side winding is not grounded the following equation is used:

                                                  I0LV = 0

The zero-sequence model for the HV - side winding shows the following picture:
<!-- p.13 -->
                                                         unLV
                                          2reLV

1   General Description

                            i0HV         r0Cu     x0σ             i0LV

                                                                         u0LV
                           u0HV                         2xeHV

                                                        2reHV

                Figure 1.10: HV - side zero-sequence model for YN - D connection
<!-- p.14 -->

### 1.2 Single Wire Earth Return Model

The following chapter described the models for a single wire earth return transformer. The rated
voltage of the transformer for the HV - side and the LV - side is always the rated line-line voltage.

The following basic models are used for the single wire earth return model:

             Figure 1.11: Transformer model with tap changer modelled at HV - side

              Figure 1.12: Transformer model with tap changer modelled at LV - side

Rated impedances (Zr,HV , Zr,LV )

The rated impedances are depending on the corresponding connected busbars of the trans-
former.

When connected to a three, two or single phase systems (no AC/BI):
                                                  √
                                          (Ur,HV / 3)2
                                Zr,HV =                  Ω
                                               Sr
                                                  √ 2
                                          (Ur,LV / 3)
                                 Zr,LV =                Ω
                                               Sr

When connected to AC/BI phase system:
                                                 (Ur,HV /2)2
                                         Zr,HV =               Ω
                                                     Sr
                                                 (Ur,LV /2)2
                                         Zr,LV =               Ω
                                                     Sr

where:

    • Ur,HV : Rated HV-side voltage (line-line) in kV
    • Ur,LV : Rated LV-side voltage (line-line) in kV
    • Sr : Rated Power in MVA
<!-- p.15 -->

Rated currents

The rated currents (HV, LV) also depends on the corresponding connected busbars of the trans-
former.

When connected to a three, two or single phase systems (no AC/BI):

                                                     Sr
                                         Ir,HV =        √  kA
                                                 Ur,HV / 3
                                                     Sr
                                         Ir,LV =        √  kA
                                                 Ur,LV / 3

When connected to AC/BI phase system:

                                                     Sr
                                          Ir,HV =          kA
                                                  Ur,HV /2
                                                     Sr
                                          Ir,LV =          kA
                                                  Ur,LV /2

The relation between the mathematical parameters in the model and the parameters in the type
and element dialogs are described as follows:

The short-circuit impedances:

                                           zsc = usc /100
                                                Psc /1000
                                           rsc =
                                                    S
                                                p r
                                                   2     2
                                           xsc = zsc − rsc
                                       rcu,HV = γR,HV,1 · rsc
                                       rcu,LV = (1 − γR,HV,1 ) · rsc
                                        xσ,HV = γX,HV,1 · xsc
                                        xσ,LV = (1 − γX,HV,1 ) · xsc

and the magnetizing impedance:
                                                       1
                                            zM =
                                                   i0 /100
                                                        Sr
                                            rF e =
                                                   PF e /1000
                                                          1
                                            xM = r
                                                        1     1
                                                        2 − r2
                                                       zM     Fe

where,
<!-- p.16 -->

                     Zr,HV                  Ω      Rated impedance, HV side
                     Zr,LV                  Ω      Rated impedance, LV side
                     Ur,HV , Ur,LV          kV     Rated voltages (line-line) on
                                                   HV/LV side
                     Sr                   MVA      Rated power
                     PCu                  kW       Copper losses
                     uSC                   %       Relative short-circuit voltage
                     zSC                  p.u.     Short-circuit impedance
                     rSC                  p.u.     Short-circuit resistance
                     xSC                  p.u.     Short-circuit reactance
                     γX,HV,1              p.u.     Share of transformer short-
                                                   circuit reactance on HV side in
                                                   the positive-sequence system
                     γR,HV,1               p.u.    Share of transformer short-
                                                   circuit resistance on HV side in
                                                   the positive-sequence system
                     rCu,HV , rCu,LV       p.u.    Resistances on HV/LV sides
                     xσ,HV , xσ,LV         p.u.    Leakage reactances on HV/LV
                                                   side
                     i0                     %      no-load current
                     PF e                  kW      No-load losses
                     xM                    p.u.    Magnetizing impedance
                     rF e                  p.u.    Shunt resistance

### 1.3 Connection

The single phase earth return transformer model is similar the single phase transformer in D-D
connection where the second phases of the HV side or LV side are grounded.

                                Figure 1.13: SWER Transformer Model

### 1.4 Nominal power and current

The following PowerFactory parameter are available and displayed in the transformer dialogue
and can also be used in scripts or on the flexible data page:
<!-- p.17 -->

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

The calculation of the nominal currents depends whether a thermal ratings object is selected or
not and are tap dependent, according with the selected tap configuration. The nominal currents
Inom HV and Inom LV are used to calculate the loading of the transformer.

If a thermal ratings object is selected, the nominal currents are determined as follows:

    • if the continuous rating is entered in MVA:

                                                 ContRating · ntnum
                                      Inom HV =
                                                      Ubushv
                                                 ContRating · ntnum
                                       Inom LV =
                                                      Ubuslv
        where Ubushv and Ubuslv are based on the following nominal busbar voltages:
          – for phase-phase connections (A-B, B-C, C-A) the corresponding busbar line-line
            nominal voltages in kV are used.

                                                   Ubushv = Un(bushv)
                                                   Ubuslv = Un(buslv)

          – for phase-neutral (A-N,B-N,C-N) or phase-earth connections (single wire earth return
            models) and not connected to AC/BI system:
                                                              √
                                          Ubushv = Un(bushv) / 3
                                                              √
                                          Ubuslv = Un(buslv) / 3

          – for phase-neutral (A-N,B-N,C-N) or phase-earth connections (single wire earth return
            models) and connected to AC/BI system:

                                                 Ubushv = Un(bushv) /2
                                                  Ubuslv = Un(buslv) /2
<!-- p.18 -->

    • if the continuous rating is entered in %:

                                Inom HV = ContRating/100 · Ir,HV · ntnum
                                Inom LV = ContRating/100 · Ir,LV · ntnum

where Un(bushv) and Un(buslv) are the busbar line-line nominal voltages in kV at the high and
low-voltage side and Ir,HV and Ir,LV are the rated currents of the corresponding transformer
models, see Rated currents (1.1 and 1.2).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

If a thermal ratings object is not selected, the nominal currents are calculated as:

                   Inom HV = ratf ac · AddRatF actM easT ab · Ir,HV,tap · ntnum
                                                                                                (1)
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

                                                Ir,HV,tap = Ir,HV
                                                                                                (2)
                                                 Ir,LV,tap = Ir,LV

    • Full Capacity Below Normal (FCBN)
      The rated current is decreased for taps resulting in voltage above normal and increased
      for taps resulting in voltage below normal. If supplied with the voltage corresponding to
      the actual tap position, the transformer will supply full capacity (rated MVA) at each tap
      position:
                                                          Ir,HV
                                             Ir,HV,tap =             kA
                                                          |tHV |
                                                                                                (3)
                                                          Ir,LV
                                              Ir,LV,tap =            kA
                                                          |tLV |

    • Reduced Capacity Below Normal (RCBN)
      The rated current is decreased for taps resulting in voltage above normal. It is constant
      and equal to rated current for taps resulting in voltage below normal. If supplied with the
      voltage corresponding to the actual tap position, the transformer will supply full capacity
      (rated MVA) for taps resulting in voltage above normal, but reduced capacity for taps
      resulting in voltage below normal:
<!-- p.19 -->

         – tap position above neutral tap position:

                                                            Ir,HV
                                                Ir,HV,tap =             kA
                                                            |tHV |
                                                                                                         (4)
                                                            Ir,LV
                                                Ir,LV,tap =             kA
                                                            |tLV |
         – tap position below neutral tap position:

                                                   Ir,HV,tap = Ir,HV
                                                                                                         (5)
                                                    Ir,LV,tap = Ir,LV

where

                                                                                                     !
                                      dutap HV
    tHV = 1 + (tap HV − nntap0 HV ) ·          ·              cos(phitr HV ) + j · sin(phitr HV )        (6)
                                         100
                                                                                                 !
                                      dutap LV
    tLV = 1 + (tap LV − nntap0 LV ) ·          ·           cos(phitr LV ) + j · sin(phitr LV )           (7)
                                         100

and

     • nntap0 HV is the neutral tap position defined in the type for the HV side
     • dutap HV is the additional voltage per tap defined in the type for the HV side
     • phitr HV is the phase of dutap defined in the type for the HV side
     • tap HV is the actual HV tap position in the calculation or simulation
     • nntap0 LV is the neutral tap position defined in the type for the LV side
     • dutap LV is the additional voltage per tap defined in the type for the LV side
     • phitr LV is the phase of dutap defined in the type for the LV side
     • tap LV is the actual LV tap position in the calculation or simulation
     • Ir,HV and Ir,LV are the rated currents of the corresponding transformer models, see para-
       graph (1.1 and 1.2).

If the tap changer is not defined at one side, then the corresponding of equations 5 is always
used at that side.

#### 1.4.2 Nominal power

The nominal power (Snon) and also the corresponding actual value (Snon a) are defined as
follow:

When no thermal ratings object is selected:
                                      Snom = Sr · ntnum · ratf acn
                                   Snom a = Sr · ntnum · ratf acn a

where:
<!-- p.20 -->

    • Sr is the rated apparent power, see also table 1.1.
    • ntnum is the number of parallel transformers, defined on the element Basic Data page.
    • ratf acn is the rating factor at neutral tap position without consideration of possible defined
      characteristics.
    • ratf acn a is the actual rating factor incl. defined characteristics.

In case of a thermal ratings object is selected:

                                        Snom = Ubushv · Inom HV
                                      Snom a = Snom

where:

    • Inom HV is the nominal current at high voltage side, see section 1.4.1.
    • Ubushv is based on the nominal busbar voltages in kV at the high voltage side.
         – for phase-phase connections (A-B, B-C, C-A) the corresponding busbar line-line
           nominal voltages in kV are used.

                                                   Ubushv = Un(bushv)

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections (single wire earth return
           models) and not connected to AC/BI system:
                                                             √
                                         Ubushv = Un(bushv) / 3

         – for phase-neutral (A-N,B-N,C-N) or phase-earth connections (single wire earth return
           models) and connected to AC/BI system:

                                                 Ubushv = Un(bushv) /2

    • Un(bushv) is the busbar line-line nominal voltages in kV at the high voltage side.

## 2 Load Flow Analysis

### 2.1 Operational limits for tap changer

Operational limits for the tap can be optionally defined in the transformer element Load Flow
page. A characteristic can be applied to the operational limits. The operational tap limits must
be within the minimum and maximum tap positions defined in the transformer type, otherwise a
warning message is printed in the output window.

Before running a load flow, it is checked that the actual tap position is within the minimum
and maximum tap positions defined in the type and within the operation limits. If the initial tap
<!-- p.21 -->

position is outside the type limits, it is forced to the limit and a warning message is printed in the
output window. If the initial tap position is outside the operational limits a warning message is
printed in the output window, but the initial tap position is not changed as long as it is within the
type limits.

During the load flow calculation, the actual tap position is constrained within the operational
limits if defined, otherwise it is constrained within the type limits for the tap.

### 2.2 Calculation Quantities

#### 2.2.1 Loading

The loading of the transformer is calculated as follows:

                                             Ibushv
                              loading h =            · 100 %
                                           Inom HV
                                             Ibuslv
                               loading l =          · 100 %
                                           Inom LV
                                 loading = max(loading h, loading l)   %

    • loading : Loading in %
    • loading h : Loading high voltage side in %
    • loading l : Loading low voltage side in %

    • Inom HV : Nominal current at the high voltage side in kA, see section 1.4.1.
    • Inom LV : Nominal current at the low voltage side in kA, see section 1.4.1.
    • Ibushv : Magnitude of the current at high voltage terminal
    • Ibuslv : Magnitude of the current at low voltage terminal

For an unbalanced load flow calculation the highest current of all phases/neutral is used.

#### 2.2.2 Losses

The losses are calculated as follows:

                                      Table 2.1: Losses Quantities

              Quantity      Unit            Description                  Value
                P loss      MW              Losses (total)         = Pbushv + Pbuslv
                Qloss       Mvar       Reactive-Losses (total)     = Qbushv + Qbuslv
              P lossld      MW              Losses (load)         = P loss − P lossnld
              Qlossld       Mvar       Reactive-Losses (load)     = Qloss − Qlossnld
              P lossnld     MW            Losses (no load)           Gmload/1000
              Qlossnld      Mvar      Reactive-Losses (no load)     Xmload/1000
<!-- p.22 -->

where Gmload and Xmload are calculated as:

                        Gmload = Re(umag · imag ∗ ) · Sr · ntnum · 1000   kW
                                                        ∗
                        Xmload = Im(umag · imag ) · Sr · ntnum · 1000     kvar

and

    • umag is the actual phasor voltage over the transformer magnetising branch in p.u.

    • imag is the actual phasor current over the transformer magnetising branch in p.u.
