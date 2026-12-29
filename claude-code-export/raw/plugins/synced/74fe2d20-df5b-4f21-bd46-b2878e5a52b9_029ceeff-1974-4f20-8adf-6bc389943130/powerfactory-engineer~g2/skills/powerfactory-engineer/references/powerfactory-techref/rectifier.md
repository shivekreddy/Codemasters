# PowerFactory 2025 Technical Reference: Rectifier / Inverter (ElmRec, ElmRecmono, TypRec)

Source: `TechRef_Rectifier.pdf`, DIgSILENT PowerFactory 2025, 38 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Fundamental Frequency Model (p.6)
    - 1.1.1 Line-commutated converter (p.6)
    - 1.1.2 Capacitor-commutated converter (p.11)
    - 1.1.3 Commutation reactance (p.14)
    - 1.1.4 Converter Transformer (p.15)
    - 1.1.5 Losses (p.16)
    - 1.1.6 Unbalanced Operation of LCC (p.17)
    - 1.1.7 Unbalanced Operation of CCC (p.19)
- 2 Load Flow Analysis (p.20)
  - 2.1 P-setpoint Adaption (p.22)
  - 2.2 Active Power and DC Voltage Input (p.23)
  - 2.3 HVDC LCC system (p.24)
- 3 Short-Circuit Analysis (p.25)
  - 3.1 VDE/IEC Short-Circuit (p.25)
  - 3.2 Complete Short-Circuit (p.26)
  - 3.3 ANSI Short-Circuit (p.26)
  - 3.4 IEC 61363 (p.26)
  - 3.5 DC Short-Circuit (p.26)
- 4 Harmonics (p.27)
- 5 Dynamic Simulation (p.29)
  - 5.1 RMS Simulation (p.29)
    - 5.1.1 High DC current mode, LCC (p.29)
  - 5.2 EMT Simulation (p.31)
- A Parameter Definitions (p.33)
- B Signal Definitions (p.35)
- References (p.35)

---
<!-- p.5 -->
1    General Description                                                                                                                 General Description
                                                                                                                      General Description

## 1 General Description

                11General
                   General   Description
                          Description

                              Figure 1: HVDC Converter including Built-In Transformer
                        Figure 1.1: HVDC LCC converter including built-in transformer
                                Figure 1: HVDC Converter including Built-In Transformer

                              Figure 2: Detailed Circuit with Commutation Reactance and DC Reactance (not part of the model)

                              This converter model basically represents two different three-phase converters:

                                   •   the three-phase diode rectifier
                                Figure
                                   • the2: Detailedline-commutated
                                         three-phase Circuit with rectifier/inverter
                                                                   Commutation Reactance and DC Reactance (not part of the model)
Figure 1.2: Detailed LCC circuit with commutation reactance and DC reactance (not part of the
model)              The diode rectifier is a full-bridge diode rectifier, which is rectifying the three-phase AC voltage to a 6-pulse DC
                      This converter model basically represents two different three-phase converters:
                              voltage. Due to the usage of diodes, which can neither be turned-on nor turned-off externally, the DC voltage or
                              DC current of the rectifier can not be controlled.
                       • the three-phase diode rectifier
The model can be configured  as:
                              The controlled
                                      • the  converter  model consists
                                               three-phase             of six power rectifier/inverter
                                                               line-commutated       thyristors, arranged as shown in Figure 2. These valves can
                              be turned-on by an external control signal (one dash), but only turns-off, when the current flowing through them
                              becomes
     • Three-phase diode rectifier     negative.
                                The diode        This converter
                                             rectifier           can operate
                                                       is a full-bridge  diodeas rectifier
                                                                                 rectifier,or which
                                                                                              as inverter, dependingthe
                                                                                                     is rectifying   on the control signals
                                                                                                                        three-phase     AC applied.
                                                                                                                                            voltage to a 6-pulse DC
                                voltage. Due to the usage of diodes, which can neither be turned-on nor turned-off externally, the DC voltage or
                    The fundamental frequency representation of this model is used for load-flow calculations and stability analysis.
     • Three-phase line-commutated             rectifier/inverter
                      DC current of the rectifier  can not be controlled.
                              and is described in section 1.1. The detailed modelling of all six thyristors is only necessary for EMT simulations,
                              where the converters are modelled as shown in Figure 2.
     • Three-phase capacitor-commutated           rectifier/inverter
                     The controlled converter model consists of six power thyristors, arranged as shown in Figure 2. These valves can
                                be turned-on by an external control signal (one dash), but only turns-off, when the current flowing through them
The orientation of thebecomes
                        element  negative.
                                     hasThis
                                           to converter can operate
                                              be specified          as rectifier
                                                               to allow          or as inverter, depending
                                                                             representation                on theacontrol
                                                                                                    of either             signals
                                                                                                                    rectifier  orapplied.
                     6-Pulse Bridge                                                                             -4-
an inverter.
                        The fundamental frequency representation of this model is used for load-flow calculations and stability analysis.
                        and is described in section 1.1. The detailed modelling of all six thyristors is only necessary for EMT simulations,
The diode rectifier is awhere
                          full-bridge    diode
                               the converters      rectifier,
                                              are modelled  as which
                                                               shown inis rectifying
                                                                        Figure  2.         the three-phase AC voltage to
a 6-pulse DC voltage. Due to the usage of diodes, which can neither be turned-on or turned-off
externally, the DC voltage or DC current of the rectifier cannot be controlled.

The controlled line-commutated
                       6-Pulse Bridge
                                      converter (LCC) consists of six power thyristors, arranged as - 4 -
shown in Figure 1.2. These valves can be turned-on by an external control signal, but only
turn-off when the current flowing through them becomes negative. This converter can operate
as rectifier or as inverter, depending on the timing of the gate signal relative to the AC voltage
wave.

The controlled capacitor-commutated converter (CCC) uses capacitors between the thyristors
and the converter transformer. The capacitors result in an advance of the commutating volt-
age over the thyristors, allowing to operate the converter with lower firing angle thus drawing
lower reactive power from the grid. A capacitor-commutated inverter is also less susceptible to
commutation failure during grid faults. The CCC configuration is shown in Figure 1.3 and the
detailed circuit in Figure 1.4. The built-in transformer is optional.

Fundamental frequency model are used for load flow calculations and stability analysis, and
are described in sections 1.1.1 and 1.1.2. The detailed modelling of all six thyristors is only
<!-- p.6 -->

                  Figure 1.3: HVDC CCC converter including built-in transformer)

                                                      1        3    5
                                         + - Uc_A
                 Ua
                                         + - Uc_B
                 Ub                           1         3      5
                                   + - Uc_A
                 Ua                      + - Uc_C
                 Uc                + - Uc_B
                 Ub
                                         Ccap
                                   + - Uc_C           2        6    4
                 Uc
                                  Ccap          2       6      4

Figure 1.4: Detailed CCC circuit with commutation reactance and DC reactance (not part of the
model)

necessary for EMT simulations, where the converters are modelled as shown in Figures 1.2
and 1.4.

### 1.1 Fundamental Frequency Model

The models for load flow calculation and RMS-simulation are based on a fundamental frequency
approach.

#### 1.1.1 Line-commutated converter

The equations of the thyristor converter and the diode rectifier are identical if the diode rectifier
is assumed as an uncontrolled thyristor converter (hence the firing angle α is set to zero).

During steady-state operation the converter can be modelled as a load with constant active and
reactive power P and Q. The following equations describe the converter in a detailed way and
give hints for the layout of an HVDC system.

The transmitted DC power of the high-voltage DC system is given by:

                                                    P d = Ud · Id                                 (1)

The DC voltage of the ideal and uncontrolled converter, without load, is called the “ideal no-load
direct voltage” Ud0 , which is defined as follows:
<!-- p.7 -->

                                                            √
                                           s0 · q          π    2
                                     Ud0 =        · sin      · √ · ULL                         (2)
                                             π             q    3

where s0 defines the number of commutation groups, q is the number of branches in a commu-
tation group and ULL is the AC voltage supplied to the converter station. In case the converter is
connected to an external transformer ULL is calculated according to Equation 32. For a 6-pulse
converter there are two commutation groups (s0 = 2) and q is equal to 3, hence the Ud0 is

                                                 √
                                               3· 2
                                       Ud0 =        ULL ≈ 1.35 · ULL                           (3)
                                                π

This equation is valid for the uncontrolled thyristor converter (α = 0) as well as for the diode
bridge. The gate control of the thyristors can be used to delay the ignition of the valves. The
time delay due to the turn-on signal applied is defined to be ωt = α. Then the DC voltage
depends on the ignition angle α

                                             Udα = Ud0 · cos(α)                                (4)

The effect of the ignition angle α is shown in Figure 1.5, where the AC voltage, the phase
currents and the DC voltage can be seen for an idealized operation with the DC current Id
assumed to be constant. The ignition angle is also indicated in the figure. Here the time between
the transfer of the current from one valve to the next is assumed to be zero, i.e the leakage
reactance of the transformer is neglected and the commutation angle µ is zero.

To study more realistic converters the current commutation from one valve to the next must be
considered. The commutation leads to a drop in the DC voltage ∆Ud :

                                         Ud = Ud0 · cos(α) − ∆Ud                               (5)

∆Ud is defined as a function of Id and the commutation reactance Xc according to equation 6,
where Rcr is the “equivalent commutating resistance”. Rcr does not represent a real resistance
and thus has no associated power losses. ∆Ud is defined as:

                                                    3                  3
                           ∆Ud = −Rcr · Id = −        · ω · Lc · Id = − · Xc · Id              (6)
                                                    π                  π

Combining equations 5 and 6, the DC voltage can be expressed as:

                                                             3
                                      Ud = Ud0 · cos(α) +      · Xc · Id                       (7)
                                                             π

Figure 1.6 shows the equivalent circuit for the rectifier including the effects of commutation.
Note in the figure and in the equations above, that the DC current is negative for the rectifier
operation due to the representation with load-orientation.
<!-- p.8 -->
                                                                                                   General Description

                                                                                                                                          DIgSILENT
      1.50

      1.00

      0.50

      -0.00

      -0.50

      -1.00

      -1.50
          0.000                 0.004                         0.008             0.012                0.016         [s]            0.020
                    Rectifier: Phase Voltage A/Terminal AC in p.u.
                    Rectifier: Phase Voltage B/Terminal AC in p.u.
                    Rectifier: Phase Voltage C/Terminal AC in p.u.

      1.50                         α
      1.00

      0.50

      0.00

      -0.50

      -1.00

      -1.50
          0.000                 0.004                         0.008             0.012                0.016         [s]            0.020
                    Rectifier: Phase Current A/Terminal AC in p.u.
                    Rectifier: Phase Current B/Terminal AC in p.u.
                    Rectifier: Phase Current C/Terminal AC in p.u.

      1.25

      1.00

      0.75

      0.50

      0.25

      0.00
          0.000                 0.004                         0.008             0.012                0.016         [s]            0.020
                    Cub_1\Ud_R Measurement: Output Voltage, Real Part in p.u.

                                                     Three-Phase Thyristor Rectifier                   TechRef   Date: 4/7/2004
    DIgSILENT                    alpha = 30°, overlap angle u = 0°                                               Annex: 1 /1

 Figure 1.5:
Figure  3: Phase voltages,
             Phase         phase
                    voltages,     currents
                              phase        and DC
                                      currents    voltage
                                                and       of a three-phase
                                                    DC voltage             rectifier rectifier
                                                                 of a three-phase    operating  with
                                                                                               operating
 α=α
with 30°
       =and
          30◦ zero
               and overlap angle μ
                   zero commutation    angle µ

 Here the time between the transfer of the current from valve i to the next valve is assumed to be zero, i.e the
 leakage reactance of the transformer is neglected and the commutation angle μ is zero.

                                                                         Rcr
                                                                                        Id

                                   Udo cos α                                                 Udr

 6-Pulse Bridge                                                                                                                   -6-

        Figure 1.6: Rectifier equivalent circuit      Rloss Vdrop
                                            Rcr with equivalent commutating resistance Rcr

                                                                        Id

                                   U cos α
                          do Technical Reference                                             Udr
DIgSILENT PowerFactory 2025,                                                                                                                      4
Rectifier / Inverter (ElmRec, ElmRecmono, TypRec)
<!-- p.9 -->

With the DC current being equal to its rated value Id , the DC voltage can be written in a different
form as:

                                         Ud = Ud0 · (cos(α) − dxr )                              (8)

with

                                                        1 ukr
                                                dxr =    ·                                       (9)
                                                        2 100

The term dxr has been calculated from the following relationship:

                                                     3        |Id |
                                             dxr =     · Xc ·                                  (10)
                                                     π        Ud0

assuming the converter transformer rated current Ir is equal to sqrt(2)/sqrt(3) · Id (see section
1.1.4) and expressing Udo according to equation 3.

The phase voltages and currents, as well as the DC voltage of a thyristor rectifier, including
effects of commutation can be seen in Figure 1.7. The ignition angle α and the commutation
angle µ are indicated in the figure.

Using these two angles two other angles can be defined. The extinction angle γ, which is
normally used in the control on the inverter side of the HVDC, is defined as:

                                                γ =π−α−µ                                       (11)

The ignition advance angle β is defined as

                                                    β =π−α                                     (12)

β is often used in the HVDC controllers for both the rectifier and inverter side.

Using these different angles the DC voltage can be calculated differently for the rectifier and for
the inverter respectively:

                                                    cos(α) + cos(α + µ)
                                     Udr = Ud0 ·                                               (13)
                                                             2

and

                                                      cos(β) + cos(γ)
                                        Udi = Ud0 ·                                            (14)
<!-- p.10 -->

                                                                                           General Description

                                                                                                                                  DIgSILENT
       1.50

       1.00

       0.50

      -0.00

      -0.50

      -1.00

      -1.50
          0.000                    0.004                         0.008             0.012     0.016         [s]            0.020
                       Rectifier: Phase Voltage A/Terminal AC in p.u.
                       Rectifier: Phase Voltage B/Terminal AC in p.u.
                       Rectifier: Phase Voltage C/Terminal AC in p.u.

       1.50                           α         μ

       1.00

       0.50

       0.00

      -0.50

      -1.00

      -1.50
          0.000                    0.004                         0.008             0.012     0.016         [s]            0.020
                       Rectifier: Phase Current A/Terminal AC in p.u.
                       Rectifier: Phase Current B/Terminal AC in p.u.
                       Rectifier: Phase Current C/Terminal AC in p.u.

       1.25

       1.00

       0.75

       0.50

       0.25

       0.00
           0.000                   0.004                         0.008             0.012     0.016         [s]            0.020
                       Cub_1\Ud_R Measurement: Output Voltage, Real Part in p.u.

                                                        Three-Phase Thyristor Rectifier        TechRef   Date: 4/7/2004
    DIgSILENT                       alpha = 30°, overlap angle u = 20°                                   Annex: 1 /1

 Figure 1.7:
Figure  5: Phase voltages,
             Phase         phase
                    voltages,    currents
                              phase       and DC
                                     currents andvoltage of a three-phase
                                                   DC voltage             rectifierrectifier
                                                                of a three-phase    operating  with
                                                                                             operating
             ◦                                ◦
 α = 30° and an overlap angle of μ = 20°
with α =  30   and an overlap angle  of µ = 20

 Using these two angles two other angles can be defined, used in the HVDC theory. γ is called the extinction
 angle, which is normally used to control the inverter side of the HVDC.

       0 = π −α − μ −γ

 The ignition advance angle β is specified as

Rectifier
 6 - P u l s e/ Inverter
                B r i d g e (ElmRec, ElmRecmono, TypRec)                                                                  -8-
<!-- p.11 -->

The DC voltage for the inverter case is considered positive in equation 14. Using equations 13
and 8, the term dxr can be expressed as:

                                                cos(α) − cos(α + µ)
                                        dxr =                                                (15)
                                                         2

The phase currents of the 6-pulse bridge are shown in Figure 1.5 and Figure 1.7. In the liter-
ature the AC current is often calculated approximately from the ideal rectifier current with the
commutation angle neglected. In PowerFactory the amplitude of the fundamental frequency
current IL1 is calculated using the Fourier analysis of the phase current waveform, so the effect
of the commutation is taken into account. This leads to the following relationship between the
RMS value of the fundamental frequency component and the direct current:
                                                   √
                                                     6
                                         IL1 = k ·     · Id                                 (16)
                                                    π
where k is equal to
                       p
                        [cos(2α) − cos 2(α + µ)]2 + [2µ + sin(2α) − sin 2(α + µ)]2
                    k=                                                                       (17)
                                        4 · [cos(α) − cos(α + µ)]

This factor is close to unity for small values of µ, but if the angle becomes larger, the error
increases up to 4% at µ = 60◦ . For unsymmetrical operation the phase currents have to be
calculated differently, which is described in section 1.1.6.

The power factor cos(φ) can then be calculated, given the power equivalence on the AC and
DC side and using equations 3, 14 and 17:

                                                       √
               √                                      3 2         cos(α) + cos(α + µ)
                   3 · ULL · IL1 · cos(φ) = Ud · Id =     · ULL ·                     · Id   (18)
                                                       π                   2

                                                1
                                   cos(φ) =       · [cos(α) + cos(α + µ)]                    (19)
                                               2k

#### 1.1.2 Capacitor-commutated converter

The capacitor commutated converter uses series capacitors between the converter transformer
and the valves. It can be defined by selecting the option in the Basic Data page of TypRec type.

The operating voltage and current of a CCC rectifier are shown in Figure 1.8. At the moment
when commutation between valve 1 and 3 is started, it can be seen that the effect of the ca-
pacitors is to advance the voltage Uv3 − Uv1 over the valves in comparison to the line-line
commutating voltage Ub − Ua . The firing angle α is the angle corresponding to the time between
the Ub − Ua voltage zero crossing and the gate triggering of valve 3. Since the voltage over the
valves Uv3 − Uv1 is positive before the line-line commutating voltage Ub − Ua becomes positive,
the firing angle α can be reduced to zero or even be negative without compromising the com-
mutation process. As a result the reactive power requirement of the CCC is lower than an LCC.
For negative firing angles, the CCC produces reactive power. Notice that the valve voltage Uv1
is ideally zero when valve 1 is conducting.

The firing margin α′ for a CCC rectifier is defined as the angle corresponding to the time between
valve voltage zero crossing and valve gate triggering.
<!-- p.12 -->

                                             α’

                                               α

Figure 1.8: Capacitor voltages U c A and U c B, commutating voltage Ub − Ua , valve voltage
Uv3 − Uv1 and valve currents Iv1 and Iv3 for a CCC rectifier.

Analogously, for a CCC inverter the extinction angle γ can be reduced (or even be negative)
compared to an LCC. With reference to the commutation process between valve 1 and valve 3,
the commutation margin γ ′ is defined as the angle corresponding to the time between the instant
when the outgoing valve current is extinguished and the valves voltage Uv1 − Uv3 negative zero
crossing, see Figure 1.9. In order to avoid commutation failure, the commutation margin must
be positive. A CCC inverter typically controls the commutation margin.

The equations for the CCC are developed under the assumption of balanced conditions in the
grid and are based on the models presented in [4] and [3].

        √
       3 2                                3                               3                         Xc
Udi0 =      · Uc,LL                 dxl =   · Xc                 dxc =                        Lc =
       rπ                                π                             π·ω·C                         ω
         dxc                                1                                              Id
 ωo =                        K=                                 E = −K · Udi0 · cos(α) −
         dxl                       2 · (dxc − dxl )                                         2
       r                           √                                             √
           1                          2 · Uc,LL · ω · cos(α)                   − 2 · Uc,LL · ω · sin(α)
 ωn =                         B=                                         D=
         Lc · C                        2 · Lc · (ωn2 − ω 2 )                       2 · Lc · (ωn2 − ω 2 )
                                 π · ωo             3 · ωo
    F = K · ωo · Udi0 · sin(α) +         · Id −              · ∆V1
                                   3             2 · π · dxc
                                                                       p
    λ = atan2(D, B)              β = atan2(F, E)                   Y = E2 + F 2

The average DC voltage is calculated as:

                                                               
                                cos(α + µ) + cos(α)       3
                  Ud = Udi0 ·                       + 1−     · µ · (∆V1 − ∆V2 )                     (20)
                                         2               4·π
<!-- p.13 -->

                                                          ɤ’

                                                      ɤ

Figure 1.9: Capacitor voltages U c A and U c B, commutating voltage Ub − Ua , valve voltage
Uv3 − Uv1 and valve currents Iv1 and Iv3 for a CCC inverter.

and ∆V1 and the overlap angle µ are calculated solving iteratively the following equations:

                                  
                2 · π · dxc           µ
    ∆V1 =                       · Id · − K · Udi0 · sin(α + µ)+
          3 · [1 + cos(ωo · µ)]       2
                                                         
                             1                         Id
                                 · K · Udi0 · cos(α) +      · sin(ωo · µ)+
                             ωo                        2
                               K · Udi0 · sin(α) · cos(ωo · µ)+
                                                        
                              π
                                · Id · (cos(ωo · µ) − 1)                                      (21)
                              3

                         Id
                            − |K · Udi0 | · cos(µ − λ) − Y · cos(ωo · µ − β) = 0              (22)
                          2

∆V2 is then calculated as:

                                                π
                                       ∆V2 =      · Id · µ · dxc − ∆V1                        (23)
                                                3

If no internal transformer is defined, the line-line commutation voltage Uc,LL is calculated as:
<!-- p.14 -->

                                                 √       U
                                      Uc,LL =        3 · √LL + j · Xc · I L1                                    (24)
                                                           3

and if the internal transformer is defined:

                                                  Uc,LL = |U LL |                                               (25)

For unbalanced fundamental frequency calculations, Uc,LL is calculated using only the positive
sequence voltages and currents. ULL is the line-line terminal voltage.

The reactive power is calculated as:

                                                      √
                                               Q=         3 · U c,LL · I ∗1                                     (26)

where

           √
             6 · e−j·α                            K · Udio  e−j·α
                           
                             Id
                                · (1 + e−j·µ ) +                       · (1 − e−j·2µ ) + j · µ · ej·α +
                                                                                                      
    I1 =                 ·                                  ·
                π            2                       2           2
                                                                                                            
               Y          −j·µ
                                                                                                           
                     ·  e       · [cos(ω o · µ − β) + jω o · sin(ω o ·  µ −  β)] − cos(β)  +  jω o · sin(β)     (27)
            ωo2 − 1

#### 1.1.3 Commutation reactance

Specifying the correct values of the commutation reactances is important to get realistic values
for the commutation (overlap) angles. The commutation reactances should be referred to the
converter-side voltage of the transformer.

The commutation reactance is the reactance between the commutating voltage and the con-
verter valves. The voltage where its waveform is reasonably sinusoidal (under normal operating
conditions) can be taken as the commutating voltage. This is normally the case where filtering
and phase-shifting is provided at the converter stations [1].

Typically, it is sufficient to take the voltage at the grid-side of the converter transformer as com-
mutation voltage. Therefore, as commutation reactance, the leakage reactance of the trans-
former can be assumed (the transformer leakage reactance is usually the biggest part of the
total reactance from the Grid side). The commutation reactance can be calculated as:
                                                         2
                                                   ukr Ur,conv
                                           Xc =        ·                      [Ω]                               (28)
                                                   100   Sr
where:

     • ukr is the converter transformer short-circuit voltage in %,
     • Sr is the rated power,
     • Ur,conv is the rated voltage on the converter side of the transformer. If a built-in transformer
       is used, the converter-side transformer voltage can be calculated using the parameters
<!-- p.15 -->

        U nom and tapnom defined in the type (it is here assumed that the nominal rated AC
        voltage U nom is the same as the built-in transformer rated voltage on the grid side):

                                            Ur,conv = U nom · tapnom                           (29)

        If the rated DC voltage of the converter is known, the rated voltage of the converter-side
        of the transformer can be calculated using the following equation:
                                                        π       Ud
                                         Ur,conv =      √ ·                                    (30)
                                                     3 · 2 cos(α) − dxr

For more detailed studies, the presence of local plant (e.g. synchronous compensators and
generators) needs to be taken into account for the commutation reactances since it has influ-
ence on the commutation process [1]. In [1], two practical examples for the calculation of the
commutation reactances are presented. An external transformer needs to be modelled in this
case.

#### 1.1.4 Converter Transformer

The converter transformer can be modelled internally in the model or externally. The commuta-
tion reactance needs to be included in the voltage which is being considered for calculating the
ideal no-load dc voltages of the converters. Depending if the transformer is modelled internally
or externally, the voltage is calculated as follows:

    • Internal (built-in) transformer
        The AC voltage drop due to the leakage (commutating) reactance is already considered
        in the model and only the tap position, nominal ratio and phase shift need to be taken into
        account:
                                                                                     π
                                                                          j·nt2ag·
                                U ac,conv = U term · tapnom · nntap · e              6         (31)

        where nt2ag is the built-in transformer phase shift and U term is the voltage where the
        element is connected (grid terminal).
        The built-in transformer has a tap-changer on the LV side to control the converter-side
        voltage. The tap changer setting is specified with the actual winding ratio nntap parameter,
        which must be between the maximum and minimum turns-ratio specified in the type. The
        actual winding ratio nntap is given in per unit of the nominal turns-ratio tapnom of the
        converter transformer, also specified in the type.
        The built-in transformer can be configured as:
          – Fixed Tap
          – alpha setpoint control: control of firing angle to specified value
          – gamma setpoint control: control of extinction angle (LCC) or commutation margin
            (CCC) to specified value
          – alpha range control: control of firing angle between min/max range
          – gamma range control: control of extinction angle (LCC) or commutation margin (CCC)
            between min/max range
          – Vdc setpoint control: control of DC-voltage to specified value
        In the alpha setpoint control, gamma setpoint control and Vdc setpoint control cases, the
        Relaxation Factor (krelax) parameter can be entered to speed up (set a factor of greater
        than 1.0) or slow down (set a factor of less than 1.0) the tap controller action.
<!-- p.16 -->

    • External transformer
        If an external transformer is used for the converter model, the AC voltage drop over the
        transformer is calculated using the commutation reactance specified in the converter dia-
        logue window:

                                           U ac,conv = U term + ȷ · Xc · I                   (32)

        where I is the current flowing through the element,and Xc is the commutation reactance.

The rated AC current on the converter side of the transformer equals the RMS value of the total
AC current which, neglecting commutation effects, consists of rectangular pulses with amplitude
equal to the rated DC current Id and duration of 120◦ . The rated AC current on the LCC
converter side of the transformer is found as:
                                                  r
                                                    2
                                        Ir,conv =     · Id                                  (33)
                                                    3
Note that this current is the RMS value of the total AC current, and not only of its fundamental
frequency component, which is calculated instead as in equation 16. Hence the rated power for
a LCC converter transformer can be calculated as
                        √                       √                  π      Pd
                    Sr = 3 · Ir,conv · Ur,conv = 2 · Id · Ur,conv = ·                        (34)
                                                                   3 cos(α) − dxr

#### 1.1.5 Losses

The model of the HVDC does not include the effects of losses so far. The losses in the converter
bridge are caused due to the different components, i.e. the resistances of valves, transformers,
smoothing reactances.

An exact representation of the losses associated with the converter station is very sophisticated,
so it is common practice to model the losses in the Load Flow analysis as an equivalent series
resistance on the DC side. Two more terms accounting respectively for the forward voltage
drop in the thyristors and no-load losses depending on the DC voltage are also considered. In
PowerFactory, rectifier/inverter losses are specified in fundamental frequency models as:

    • No-load losses: specified with the input parameter P nold in [kW].
    • Forward voltage drop losses: specified with the input parameter swtLossF actor in [KW/A].
    • Resistive losses: specified with the input parameter resLossF actor in [Ohm].

The converter losses in [MW] are calculated as:

                  DCP oleLosses = Gnoload · Ud2 + resLossF actor · Id2 + Vdrop · Id          (35)

with:

                        Pnold
    • Gnoload =            2      where UDCnom is expressed in kV
                   1000 · Unom,DC

    • Vdrop = sign(Id ) · swtLossF actor · (1 − exp−200·|Id | )
<!-- p.17 -->

To take into account the losses, equation 7 must be modified, both for LCC rectifier and inverter,
as:

                                              3
                      Ud = Ud0 · cos(α) +       Xc · Id + resLossF actor · Id + Vdrop           (36)
                                              π

For a CCC, losses are accounted for by modifying equation 20 as:

                                              
              cos(α + µ) + cos(α)       3
Ud = Udi0 ·                       + 1−     · µRcr · (∆V1 − I∆V2 ) + resLossF actor · Id + Vdrop
                       2               4·π                  d
                                                                                            (37)

                           Udo cos
The representation of station   losses                              Udr
                                   α of a rectifier for load flow calculations is shown in Figure
1.10. Note in the figure and in the equation above, that the DC current is negative for the rectifier
operation due to the representation with load-orientation.

                                                Rcr        Rloss   Vdrop
                                                      Id

                              Udo cos α                                    Udr

              Figure 1.10: Simplified modelling of losses for a 6-pulse LCC converter

The total losses for the element in MW and Mvar are obtained as:
                               P loss = Pbusac + Pbusdc = DCP oleLosses
                                                                                                (38)
                               Qloss = 0

where Pbusac and Pbusdc are calculation parameters available for the element.

The load losses are calculated as the difference between the total losses and the no-load losses:
                                       P lossld = P loss − P lossnld
                                                                                                (39)
                                       Qlossld = 0

where the no-load losses are P lossnld = Gnoload · Ud2 .

#### 1.1.6 Unbalanced Operation of LCC

When the network voltages are unsymmetrical, the periods for natural conduction of the valves
are not the same and the DC voltage will in general be made of six pulses with different duration
and amplitude. The ideal no-load DC voltage can be calculated by taking the average of the
pulses over half a period. As an example, with reference to Figure 1.11, at ωt = θca + π the DC
current starts flowing in phase a and returns back through phase b until ωt = θbc .

For a thyristor converter, these angles can be delayed by αa and αc respectively. During this pe-
riod, the DC voltage is equal to the line-line voltage Uab . In PowerFactory, the thyristor converter
implements the Equidistant Pulse Control, igniting the valves at equal time intervals [2].
<!-- p.18 -->

The angles θab , θbc and θca , at which the corresponding line-line voltages cross zero and become
positive, are calculated internally in the model, given the terminal voltage phasors. This holds
only for load flow and RMS simulations.

                                                                                                         Uab

                                                                                                         Ubc

                                                                                                         Uca

                                                                                                         Ud

                                                                                                         Ua

                                                                                                         Ub

                                                                                                         Uc

                                                                                                         Ia

                                                                                                         Ib

                                                                                                         Ic

        θca            θbc-π   θab                  θbc   θab+π
                                  θca+π                        θca+2π

Figure 1.11: Currents and voltages for diode bridge rectifier with unbalanced network voltages
and smoothing reactor on the DC side

By taking the average of the resulting three pulses over half a period, the ideal no-load DC
voltage is calculated in load flow and RMS simulations as:

           1 
    Ud =     · Uab · [cos(θca + π + αa − θab ) − cos(θbc + αc − θab )]+
           π
                         Ubc · [cos(θab + π + αb − θbc ) − cos(θca + αa − θbc )]+
                                               Uca · [cos(θbc + π + αc − θca ) − cos(θab + αb − θca )]   (40)

In unsymmetrical load flow and RMS simulations, a PLL will measure the angle θ1 of the positive
zero-crossing of the positive sequence line-line voltage. The firing angles of the valves are then
calculated in order to obtain an interval between the firing pulses of 60◦ . Therefore, the firing
angles αa , αb and αc will not be identical but differ according to the phase-shift of the phase
voltages. The firing angles of the three phases are calculated internally in the model as (the
negative sign is due to the fact that negative angles imply a lagging phase in equation 40):

                                          αa = −[α + (θca − (θ1 − 4π/3))]                                (41)
                                          αb = −[α + (θab − θ1 )]                                        (42)
                                          αc = −[α + (θbc − (θ1 − 2π/3))]                                (43)
<!-- p.19 -->

In general it is not possible to obtain a 60◦ interval between the firing pulses, since this would
require leading firing angles. As a consequence, for very large unbalances the pulses will still
have different length even after applying different firing pulses for each phase.

The AC currents are affected by the different length of the pulses. Assuming a constant DC
current, the amplitude of the fundamental frequency component of the phase currents is in
general no longer equal because the conduction periods for each phase are different, as can
be seen in Figure 1.11. Let θIi represent the conducting time of phase i. The RMS value of the
fundamental frequency component of each phase current is easily calculated by Fourier series
expansion as:

                                                      4 Id        θIi
                                         IL1i = k ·     · √ · sin( )                         (44)
                                                      π    2       2

The DC power is then calculated as the sum of the real power of all phases on the secondary
side of the transformer:

                                            Pdc = Pa + Pb + Pc                               (45)

#### 1.1.7 Unbalanced Operation of CCC

Under unbalanced conditions in the grid the CCC will not inject any negative and zero sequence
current. The CCC model is based solely on the positive sequence, according to the equations
presented in section 1.1.2.
<!-- p.20 -->

## 2 Load Flow Analysis

In load flow analysis, it is common practice not to specify control variables directly but to define
the controlled variables instead. The control variable (the firing angle α) is then resulting from
the Load Flow calculation.

In the Load Flow command, several common control characteristics are supported by the HVDC
converter model. Meaning and typical application of the various control modes are the following:

    • Vdc: The firing angle is adjusted to obtain a predefined value for the DC voltage of the
      converter. This control mode is typically used at the inverter side of an HVDC transmission
      system.

    • Vac: Specifies the magnitude of the AC voltage at the converter terminals, when the DC
      voltage is controlled externally. No typical application.
    • Pdc: The transmitted DC power is held constant. Typically used for rectifier side in HVDC
      systems.

    • P: The transmitted AC power is held constant. Typically used for rectifier side in HVDC
      systems.
    • Q: Specifies the amount of reactive power absorbed by the converter. No typical applica-
      tion.
    • I: The DC current of the converter is held constant. Typically used for rectifier control of an
      HVDC transmission system.
    • Gamma: The extinction angle γ (LCC) or commutation margin γ ′ is specified. Normally
      the inverter side of an HVDC system is controlled to a minimum γ ( γ ′ ).
    • EXT: The firing angle α is specified as an input to the model, provided by a Controller
      which must be specified with the parameter pctrl. The Controller is a line-commutated
      rectifier/inverter element (ElmRec or ElmRecmono) as well. The EXT control mode is
      useful in a 12-pulse arrangement with two converters: one converter is the Controller
      performing one of the other control modes, while the second converter is in EXT control
      mode.

These control modes are enabled if the flag Automatic Firing Angle Control is selected. Oth-
erwise, the firing angle α is set equal to the Actual Firing Angle, specified with the parameter
alpha set.

Minimum and maximum firing angle limits can be specified. If the converter reaches one of
these limits, the firing angle will remain constant at the limit and the converter cannot perform
the chosen control function.

A minimum value of the extinction angle, gammamin, can also be entered. The angle gam-
mamin represents a safe value of γ in order to avoid commutation failure in normal operating
conditions; it does not represent the limiting value for commutation failure. If the inverter extinc-
tion angle γ reaches this limit, a warning is printed in the output window. For inverters in Vdc
(EXT) control mode, the option Consider minimum extinction angle (gammamin) for control is
available. If the option is selected, the inverter will no longer control the DC side voltage but will
switch to a gamma-control mode with gammamin as setpoint if gammamin is reached. For a
CCC converter a minimum value of the commutation margin gammaPrimemin is specified.

In load flow calculations, commutation failure for an LCC is assumed to take place only when
the sum of the firing angle α and of the overlap angle µ would be higher than 180◦ (negative
<!-- p.21 -->

γ). A warning for commutation failure is printed in the output window. In this case, the load flow
is still calculated assuming the overlap angle equal to zero. However, this may not represent
a feasible operating point. Commutation failure for a CCC is assumed to take place when the
commutation margin is negative.

During load flow calculation, if the thyristor converter current is very low, the converter current
is set to zero. The thyristor converter voltage is set to zero with the firing angle equal to 90◦ . A
message is sent to the output window warning about zero current flowing in the converter.

Furthermore the control of the tap-changers of the converter transformer can be chosen be-
tween:

    • Fixed Tap: The position of the tap-changers is fixed to a given winding ratio.
    • alpha setpoint control: The secondary voltage is adjusted by the tap-changers to obtain
      a specified setpoint of the firing angle. This is typically used at the rectifier station of the
      HVDC.
    • gamma setpoint control: The tap-changers are controlled to obtain a specified setpoint
      of the extinction angle (LCC) or commutation margin (CCC). This is typically used at the
      inverter station of the HVDC.

    • alpha range control: The secondary voltage is adjusted by the tap-changers to control the
      firing angle between alphamin and alphamax range. This is typically used at the rectifier
      station of the HVDC.
    • gamma range control: The secondary voltage is adjusted by the tap-changer to control
      the extinction angle (LCC) between gammamin and gammamax range. For a CCC con-
      verter the tap-changer controls the commutation margin between gammaPrimemin and
      gammaPrimemax range. This is typically used at the inverter station of the HVDC.
    • Vdc setpoint control: the tap is adjusted to control the DC-voltage to a specified value.
      This can be used at the inverter station of a CCC HVDC system while the firing angle
      controls the AC voltage.

Besides the firing angle control modes, the load flow page of the converter also comprises
additional information for the converter transformer. Here the commutation reactance Xc is
specified as the leakage reactance of the transformer, which is important for the calculation
of the commutation angle. Also the phase-shift of the converter transformer can be entered
here. This information is needed, when designing 12-pulse thyristor bridges with 30◦ phase-
shift between two converters in series to reduce harmonic currents fed into the network.

Note: This information is also needed, when no built-in transformer is selected in the converter
type! The value of the commutation reactance is specified as the reactance of the converter
transformer, modelled externally. The value of the commutation reactance is used to estimate
the voltage on the transformer primary side, given the converter terminal voltage and current.
The estimated voltage is used to calculate the ideal no-load DC voltage. Specifying the correct
value of the commutation reactance is also important to get realistic values for the commutation
angle.

Note: It is advised not to connect the converter to a DC terminal (possibly grounded) with
extremely low nominal voltage, e.g. < 1 V. This may result in numerical issues possibly causing
wrong results.
<!-- p.22 -->

### 2.1 P-setpoint Adaption

When the converter is in P or Pdc control mode, usually the rectifier side in an HVDC system,
the active power setpoint can be modified by the following controllers if selected:

    • Angle-difference dependent P-droop
    • Active power participation

When the Angle-difference dependent P-droop option is selected, the active power setpoint is
modified. If the option Consider active power setpoint is selected, the new active power setpoint
for the rectifier and inverter case is given according to:

                             Pr = Pr,set + Kpphi · (phiulocal − phiuremote )
                             Pi = Pi,set − Kpphi · (phiulocal − phiuremote )

If the option Consider active power setpoint is not selected, the new active power setpoint for
the rectifier and inverter case is given according to:

                                 Pr = +Kpphi · (phiulocal − phiuremote )
                                 Pi = −Kpphi · (phiulocal − phiuremote )

When the Active power participation option is selected, the active power setpoint is modified.
If the option Consider active power setpoint is selected, the new active power setpoint for the
rectifier and inverter case is given according to:

                                        Pr = Pr,set + Kpart · Pmeas
                                        Pi = Pi,set − Kpart · Pmeas

If the option Consider active power setpoint is not selected, the new active power setpoint for
the rectifier and inverter case is given according to:

                                            Pr = +Kpart · Pmeas
                                            Pi = −Kpart · Pmeas

where:

    • Pr,set is the active power setpoint, rectifier case.
    • Pi,set is the active power setpoint, inverter case.
    • Pr is the modified active power setpoint, rectifier case.
    • Pi is the modified active power setpoint, inverter case.
    • Kpphi is the specified factor for Angle-difference dependent P-droop.
<!-- p.23 -->

    • Kpart is the specified factor for Active power participation.

    • phiuremote is the positive-sequence voltage angle of the remote busbar.
    • phiulocal is the positive-sequence voltage angle of the local busbar.
    • Pmeas is the active power measured (assumed positive with load orientation) at a specified
      cubicle/boundary.

The Angle-difference dependent P-droop and Active power participation options can be used
to adapt the active power of the converter depending on the active power flow on a parallel
AC line. When the Active power participation option is selected, the sign of the parameter
Kpart depends on the orientation of the power flow at the point where the parameter Pmeas
is measured. Figure 2.1 shows how to correctly define the sign of Kpart. In the example, the
converter INV is performing the active power control and has the Active power participation
option selected.

Figure 2.1: Active power participation example for converter INV. Active power setpoint is
P=10MW.

### 2.2 Active Power and DC Voltage Input

It is possible to control the active power injection and the DC voltage of the converter through
an external QDSL model with the input pset and udcset. The Automatic Firing Angle Control or
the HVDC LCC Control must be activated.

To control the active power with the input pset the Control-Characteristic must be set to ”Pdc”
or ”P”.

To control the DC voltage with the input udcset the Control-Characteristic must be set to ”Vdc”.

It is not possible to reverse the power power flow with a QDSL model as compared to the original
setting in the element.
<!-- p.24 -->

### 2.3 HVDC LCC system

If a HVDC LCC system has been defined, the LoadFlow model is equivalent to the LoadFlow
model used by the ElmHvdclcc element. Please refer to the Technical Reference of the ElmHvd-
clcc for more information. This control mode is also available for the CCC converter.
<!-- p.25 -->

## 3 Short-Circuit Analysis

### 3.1 VDE/IEC Short-Circuit

By default, rectifiers and inverters are not considered in any VDE/IEC short-circuit calculation.
With the option Static converter-fed drive enabled, the element can be used to represent re-
versible static converter-fed drives. In this configuration, the equivalent circuit shown in Fig-
ure 3.1 applies.

Figure 3.1: Equivalent positive sequence circuit for use in the VDE/IEC short-circuit calculation

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                        1        UN 2
                                         X1 =       p        ·                               (46)
                                              3 · 1 + 0.12       PN
                                         R1 = 0.1 · X1                                       (47)

where:

    • UN is the rated AC voltage in kV (t:Unom)
    • PN is the rated active power in MW (t:Pnom)

Steady-State and Breaking Current

As per IEC60909, static converter-fed drives do not contribute to breaking or steady-state cur-
rents.

Unbalanced Faults

As per IEC60909, static converter-fed drives are always neglected for unbalanced faults.
<!-- p.26 -->

### 3.2 Complete Short-Circuit

Rectifiers and inverters will retain the current obtained from the pre-fault load flow during com-
plete short-circuit calculations. If the complete short-circuit does not use load flow initialisation
rectifiers and inverters are neglected.

The option Consider undervoltage blocking allows for integrated protective controls to be con-
sidered automatically during the short-circuit calculation.

If the threshold is enabled, the short-circuit calculation is carried out as follows:

    1. Calculate the subtransient short-circuit;

    2. Evaluate the AC side voltage against the threshold and activate the blocking if necessary;
    3. If the blocking is activated, the subtransient short-circuit is re-calculated.

The state of the blocking determined for the subtransient calculation is retained for the transient
calculation.

For unbalanced short-circuit calculations, it is sufficient for one phase to fall below the threshold
to trigger the blocking.

### 3.3 ANSI Short-Circuit

Rectifiers are not considered in any ANSI short-circuit calculation. Inverters are considered if
the option Short-Circuit Contribution is enabled.

Inverters are considered with the equivalent circuit shown in Figure 3.1 for the calculation of
momentary current contributions. Inverters are neglected for the calculation of interrupting and
30-cycle current contributions.

Unbalanced Faults

For unbalanced faults, Z 2 = Z 1 and Z 0 = ∞ are assumed.

### 3.4 IEC 61363

Rectifiers and Inverters are not considered in the IEC 61363 short-circuit calculation.

### 3.5 DC Short-Circuit

Only the ElmRecmono is considered in the calculation of DC short-circuits according to IEC
61660 and ANSI/IEEE 946. Additional parameters required to perform DC short-circuit calcu-
lations according to the standards can be entered in the DC Short-Circuit page of the element
ElmRecmono and of the type TypRec. In these pages, data about the commutation resistance,
AC side impedance, DC side resistance and inductance, converter connection type and voltage
factor are specified.
<!-- p.27 -->

## 4 Harmonics

The currents of the 6-pulse thyristor-controlled converter, which are shown in Figure 1.5 with
the commutation effect neglected and in Figure 1.7 including commutation, are characteristic
waveforms. From these curves it can easily be seen, that the currents not only have a large
50-Hz-component but also cause a flow of harmonic currents of higher orders. Hence the most
accurate harmonic model of the HVDC converter is a harmonic current source. The order of the
harmonic currents is calculated as

                                                    h=6·n±1                                 (48)

where n = 1,2... is an integer value.

The injected harmonic current component can be calculated as:

                                                           IL1
                                                    Ih =                                    (49)
                                                            h

The polarity of the harmonics (angle) is 180◦ for the 5th , 11th , etc. harmonics (represented in
the negative sequence) and 0◦ for the 7th , 13th , etc. harmonics (represented in the positive
sequence).

The harmonic spectrum can be defined using three different models:

    • Idealised 6-pulse-bridge
      The typical spectrum of the converter is assumed up to a specified number (normally 31)
      using the above two equations with the commutation reactance neglected. This assump-
      tion usually causes the harmonic currents to be larger than in reality, but gives a good
      approximation.

    • Consider overlap angle
      In this model the harmonic currents are obtained same as in the Idealised 6-pulse-bridge
      model and then are multiplied with a reduction factor calculated using the overlap angle.
      In this case, under typical loading conditions the 11th and 13th harmonics are 30% to 40%
      of the harmonics calculated using the Idealised 6-pulse-bridge model [2].

    • User defined
      To represent the converter in a more realistic way, a harmonic current source can be de-
      fined and the amplitude and angle of the harmonic currents can be defined as shown in
      Figure 4.1. A balanced and unbalanced representation can be chosen. More information
      can be derived from the Technical Reference of the type “Harmonic Sources” (TypHmc-
      cur ).
<!-- p.28 -->

         Figure 4.1: Example for a converter representation as harmonic current source
<!-- p.29 -->

## 5 Dynamic Simulation

### 5.1 RMS Simulation

The stability model uses the same equations as described in section 2 (Load Flow analysis).

The converter transformer data, commutation reactance and phase shift, are identical with the
values specified on the load flow page of the element.

A separate minimum extinction angle for commutation failure gammamindyn can be specified
in the RMS page. This angle specifies the minimum extinction angle below which commutation
failure is assumed to take place. When the extinction angle γ reaches the specified gammamin-
dyn, a message warning for commutation failure is printed in the output window, the DC side is
short-circuited and the converter current is assumed equal to zero. Notice that the gammamin-
dyn angle has a different meaning than the gammamin angle specified for control purposes in
the load flow page. For a CCC converter a separate minimum commutation margin for commu-
tation failure gammaPrimemindyn can be specified.

With the signal short dc is possible to short-circuit the DC side of the element, in order to bypass
the valves. The DC voltage and the AC current go to zero during active short dc. With the signal
block all all thyristors will be blocked. The AC and DC current are then both zero.

It is possible to select the way the extinction angle γ is handled when the converter is blocked
through the parameter gammaMode: The angle can either be set to zero or kept constant. An
additional output signal gamma state is available. The value of gamma state is 0 in normal
operation, 1 if the converter is blocked (AC side), 2 if the converter is shorted (DC side) or if
in commutation failure. For a CCC converter it is possible to select the way the commutation
margin γ ′ is handled when the converter is blocked through the parameter gammaPrimeMode.

The zero sequence current is always zero in RMS simulations.

                      alpha
                      Simulati                                             gamma
                      tap
                          on
                      fref                            RMS              gamma_min
                      short_dc                      Simulation       gamma_state
                      block_all

Figure 5.1: Input/Output definition of the HVDC converter model for stability analysis (RMS-
simulation)

Note: It is advised not to connect the converter to a DC terminal (possibly grounded) with
extremely low nominal voltage, e.g. < 1 V. This may result in numerical issues possibly causing
wrong results.

#### 5.1.1 High DC current mode, LCC

The high DC current mode can be optionally selected on the element RMS page for an LCC. In
PowerFactory versions previous to 2022, the high DC current mode was always modelled. This
option is not available for a CCC.
<!-- p.30 -->

In RMS simulations, the behaviour of an LCC during low DC voltage / high DC current conditions
is represented in PowerFactory by using a different model than the one used during normal
operation and presented in section 1.1.1. This allows a more accurate prediction of the DC
current during faulted conditions. The condition for switching between the normal operating
condition and the high DC current mode is specified in this section.

The equivalent circuit of the converter when in high DC current mode is shown in Figure 5.2.

                                                                              IDC
                                                                                      +

                                                      Rcf
                                       IDCmax
                                                                                      UDC
                                                                                      -

                 Figure 5.2: Equivalent DC circuit diagram, high DC current mode

The DC side of the LCC is represented through a Norton equivalent, with:

                                                      √ 3
                                            Rcf = 2 · 2 · · Xc                              (50)
                                                  √         π
                                                     2 · |U c,LL |
                                         IDCmax = √                                         (51)
                                                        3 · Xc

and the line-line commutating AC voltage is calculated as:

                                                √              √
                                  U c,LL =          3 · (U LL / 3 + j · Xc · I L1 )         (52)

where Xc is the commutation reactance, U LL is the terminal AC line-line voltage and I L1 is the
fundamental frequency component of the AC current.

The DC-current is thus given as:

                                                                    UDC
                                           IDC = IDCmax −                                   (53)
                                                                    Rcf

The transition from normal operation to high DC current mode is done if the DC current calcu-
lated assuming the model presented in section 1.1.1 is higher than the DC current calculated
for the high current diode mode according to Equation 54.
<!-- p.31 -->
                           1.6 RMS Simulation
                           The stability model uses the same equations as described in section 1.3 of the load-flow analysis. Ther
                           further information needed.

5   Dynamic SimulationThe commutation reactance and its angle are identical with the values specified on the load-flow page
                           element.

### 5.2 EMT Simulation

                           1.7 EMT Simulation
For the electro-magnetic transient simulation the detailed modelling of all six thyristors or diodes
is necessary. Here theForconverters   are modelled
                            the electro-magnetic      as shown
                                                  transient       in Figure
                                                            simulation        1.2. This
                                                                       the detailed      detailed
                                                                                    modelling   of allmodel
                                                                                                       six thyristors is necessary. H
represents the discrete converters
                        valves including   on- and   off-resistances  of the  switches  (R
                                   are modelled as shown in Figure 2. This detailed model    ,  G of f ) and
                                                                                           on is representing    the discrete valves i
the elements of the snubber-circuits     in parallel (shown in Figure 5.3). These values can be
                        on- and off-resistances of the switches (Ron, Goff) and the elements of the snubber-circuits in parallel (s
defined in the EMT page of the type TypRec.
                           Figure 10).

                           Figure 10: Detailed Valve Representation for EMT-Simulations
                   Figure 5.3: Detailed valve representation for EMT-simulations
                           For triggering the valves the built-in trigger-circuit is used, which converts the firing angle supplied by
For triggering the valves the built-in trigger-circuit can be used, which converts the firing angle
                        converter controller to the six correct firing signals of the discrete thyristors.
supplied by the converter controller to the six correct firing signals of the discrete thyristors.

For an exact triggering For an exact
                        of the       triggering
                               valves,          of the
                                         the times  of valves,  the timesofofthe
                                                       zero-crossing           zero-crossing
                                                                                   AC voltagesof the  AC to
                                                                                                   have   voltages
                                                                                                             be have to be measure
                        the 6-pulse
measured. Since the 6-pulse         converter
                                converter      doesnot
                                            does    nothave
                                                        have aa built-in
                                                                  built-inphase
                                                                           phase   measurement,
                                                                                     measurement,  a PLLa element
                                                                                                           PLL (*.ElmPhi__pll) has
element (ElmPhi pll) hasprovided. This meansThis
                           to be provided.     the means
                                                   output ofthe
                                                              a PLL  “Fmeas
                                                                 output   of a” PLL
                                                                                is required
                                                                                      Fmeas byisthe converter
                                                                                                  required   byfor accurate operation
the converter for accurate operation.

With the signal short dc is possible to short-circuit the DC side of the element, through a valve
with resistance equal to Ron . With the signal block all all thyristors will be blocked. The AC and
                        Attention: Modelling the converter transformer externally (i.e. the “Built-In Transformer” is not used)
DC current are then both zero.
                                   problems due to the exact value of commutation reactance specified on the load-flow pag
                                   additional reactance
The converter transformer data, commutation              inserted
                                                 reactance    and by the transformer
                                                                  phase               element. with
                                                                          shift, are identical Only the
                                                                                                     small errors of this value a
                                   commutation
values specified on the load flow page            angle andThe
                                          of the element.    hence the EMT extinction
                                                                 minimum     simulation angle
                                                                                        can notgamma-
                                                                                                calculate the right initial condit
                                   it is recommended to use the built-in transformer of the converter element instead to get
mindyn is not used in EMT simulations.
                                   results in the EMT-simulation!
If the built in transformer is used the zero sequence current is always zero.

Note: Modelling the converter transformer externally (i.e. the flag Built-In Transformer in TypRec
is not selected) can cause problems due to the exact value of commutation reactance speci-
fied on the load flow page and the additional reactance inserted by the transformer element.
Small errors for the commutation reactance value affect the commutation angle and the EMT
simulation may not calculate the right initial conditions with sufficient accuracy. Hence, it is
recommended to accurately define the commutation reactance if the transformer is modelled
externally. Using the built-in transformer of the converter element instead (whenever possible),
allows to get correct results in the EMT-simulation.
                           6-Pulse Bridge
Note: If the converter is initially connected, the voltage angle is correctly initialized from the
load flow solution. In case the converter is initially disconnected, the voltage angle is initialized
to zero. To properly account for the angle shift of the external transformer, a parameter event
must be defined for the signal s:phiref of each single converter before it is connected to the grid
during EMT simulation. The value of must be set according to:

                                                    π
                                      phiref =        − P haseShif t rad                                 (54)
<!-- p.32 -->
                    short_dc
                    block_all

5   Dynamic Simulation

where
                                              P haseShif t rad
is the external transformer phase shift (due to its vector group). For ex., for a Yd1 transformer,
set a value of PI/3-1*PI/6 = PI/6. For a Yy0, set a value of 0.

                                                                       gamma

                    alpha                                          gamma_min
                    tap                                               Ip_A/B/C
                    Fmeas                             EMT            Im_A/B/C
                                                    Simulation      Upc_A/B/C
                    short_dc
                    block_all                                       Umc_A/B/C
                                                                            U0

Figure 5.4: Input/Output definition of the HVDC converter model for stability analysis (EMT-
simulation)
<!-- p.33 -->

## A Parameter Definitions

                          Table A.1: Parameters of the HVDC converter element

 Parameter                    Description                                                   Unit
 loc name                     Name
 typ id                       Type (Typrec)
 busac                        Terminal AC (StaCubic)
 busac bar                    Terminal AC
 busdp                        Terminal DC+ (StaCubic)
 busdm                        Terminal DC- (StaCubic)
 busdc                        Terminal DC (StaCubic)
 busdc bar                    Terminal DC
 outserv                      Out of Service
 mode                         Orientation (Rectifier/Inverter)
 bstp                         Firing Angle (alpha-)Control: Control-Characteristic
 uset                         Firing Angle (alpha-)Control: Voltage Setpoint                p.u.
 Pset                         Firing Angle (alpha-)Control: Power-Setpoint                  MW
 Qset                         Firing Angle (alpha-)Control: Reactive Power-Setpoint         Mvar
 Iset                         Firing Angle (alpha-)Control: Current Setpoint                kA
 gamma set                    Firing Angle (alpha-)Control: Extinction Angle (gamma)        deg
                              Setpoint
 pctrl                        Firing Angle (alpha-)Control: Controller
 alphacn                      Firing Angle (alpha-)Control: Automatic Firing Angle Con-
                              trol
 alpha set                    Firing Angle (alpha-)Control: Actual Firing-Angle             deg
 alphamin                     Firing Angle (alpha-)Control: Minimum Firing Angle            deg
 alphamax                     Firing Angle (alpha-)Control: Maximum Firing Angle            deg
 gammamin                     Firing Angle (alpha-)Control: Minimum Extinction Angle        deg
 gammaminCtrl                 Consider minimum extinction angle (gammamin) control
 ntrcn                        Converter Transformer: Tap-Changer
 nntap                        Converter Transformer: Actual Winding Ratio                   p.u.
 Xd 1                         Converter Transformer: Commutation Reactance                  Ohm
 nt2ag                        Converter Transformer: Phase Shift                            *30deg
 iPphidrp                     Angle difference dependent P-Droop
 Kpphi                        Kpphi                                                         MW/degree
 p b1phiu                     Remote AC busbar (ElmTerm*)
 p b2phiu                     Local AC busbar (ElmTerm*)
 iPpart                       Active power participation
 Kpart                        Participation factor
 p pmeas                      P(AC) measured at (StaCubic*,ElmBoundary)
 iconfed                      Static converter-fed drive
 i int                        Ideal Rectifier
 maxorder                     Maximum Harmonic Order
 phmc                         Harmonic Currents (TypHmccur)
 cTypHmc                      Type of Harmonic Sources
 icurref                      Harmonic Current Injections referred to
 Inom                         Rated Harmonic Current Injection                              kA
 iAstabint                    A-stable integration algorithm
 gammamindyn                  Min. extinction angle for commutation failure
 gammaMode                    Handling of extinction angle if rectifier is blocked
 comres                       Commutation resistance (Only ElmRecmono)                      Ohm
 Racmax                       Max. values: AC resistance (Only ElmRecmono)                  Ohm

    1 The parameter Xd corresponds to the commutation reactance Xc defined in equation 28
<!-- p.34 -->

 Xacmax                      Max. values: AC reactance (Only ElmRecmono)              Ohm
 Racmin                      Min. values: AC resistance (Only ElmRecmono)             Ohm
 Xacmin                      Min. values: AC reactance (Only ElmRecmono)              Ohm
 volfac                      IEC parameters: Voltage factor, c (Only ElmRecmono)
 gammaPrimeset               Commutation margin setpoint                              deg
 gammaPrimemin               Minimum commutation margin                               deg
 gammaPrimemax               Maximum commutation margin                               deg
 gammaPrimeminCtrl           Consider       minimum         commutation      margin
                             (gammaPrimemin)
 gammaPrimeMode              Handling of commutation margin (gamma prime) during
                             commutation failure
 gammaPrimemindyn            Min. commutation margin for commutation failure          deg
 udctapset                   Vdc setpoint                                             p.u.
 iHighDCCur                  Consider ”High DC current mode”

                         Table A.2: Parameters of the HVDC Converter Type

            Parameter            Description                                   Unit
            loc name             Name
            Unom                 Rated AC Voltage                              kV
            Unomdc               Rated DC-Voltage (DC)                         kV
            Pnom                 Rated Active Power                            MW
            Imax                 Rated DC-Current                              kA
            tapnom               Nominal Turns-Ratio (t2/t1)
            alphanom             Nominal Firing Angle                          deg
            i diode              Diode-/Thyristor Converter
            i trf                Converter Transformer: Built-In Transformer
            tapmin               Converter Transformer: Minimum Turns-Ratio    p.u.
            tapmax               Converter Transformer: Maximum Turns-Ratio    p.u.
            Pnold                Losses: No-load losses                        kW
            swtLossFactor        Losses: Switching loss factor                 kW/A
            resLossFactor        Losses: Resistive loss factor                 Ohm
            Rthy                 Thyristor-Resistance (at On)                  Ohm
            Goff                 Thyristor-Conductance (at Off)                S
            Gs                   Snubber-Conductance                           S
            Cs                   Snubber-Capacity                              uF
            rres                 Rectifier resistance (DC-side)                mOhm
            rind                 Rectifier inductance (DC-side)                uH
            fr way               ANSI/IEEE Parameters
            CCCconv              Capacitor commutated converter (CCC)
            Ccap                 Capacitance (CCC)                             uF
            frame mov            Metal Oxide Varistor (only for CCC)
<!-- p.35 -->

## B Signal Definitions

## References

                                      Table B.1: Input/Output signals

 Name               Description                                         Unit   Type   Model
 alpha              Firing Angle                                        rad    IN     RMS, EMT
 tap                Tap-Position                                               IN     RMS, EMT
 short dc           DC Bypass                                                  IN     RMS, EMT
 block all          AC Blocking                                                IN     RMS, EMT
 fref               Reference Frequency                                 p.u.   IN     RMS
 Fmeas              Frequency                                           Hz     IN     EMT
 gamma              Extinction Angle                                    rad    OUT    RMS, EMT
 gamma min          Extinction Angle (Min. in one cycle)                rad    OUT    RMS, EMT
 gamma state        Gamma State                                                OUT    RMS
 Ip A               Thyristor Current (pos Thyristor, Phase A)          kA     OUT    EMT
 Ip B               Thyristor Current (pos Thyristor, Phase B)          kA     OUT    EMT
 Ip C               Thyristor Current (pos Thyristor, Phase C)          kA     OUT    EMT
 Im A               Thyristor Current (neg Thyristor, Phase A)          kA     OUT    EMT
 Im B               Thyristor Current (neg Thyristor, Phase B)          kA     OUT    EMT
 Im C               Thyristor Current (neg Thyristor, Phase C)          kA     OUT    EMT
 Upc A              Capacitive Voltage (pos Snubber Capacity,           kV     OUT    EMT
                    Phase A)
 Upc B              Capacitive Voltage (pos Snubber Capacity,           kV     OUT    EMT
                    Phase B)
 Upc C              Capacitive Voltage (pos Snubber Capacity,           kV     OUT    EMT
                    Phase C)
 Umc A              Capacitive Voltage (neg Snubber Capacity,           KV     OUT    EMT
                    Phase A)
 Umc B              Capacitive Voltage (neg Snubber Capacity,           kV     OUT    EMT
                    Phase B)
 Umc C              Capacitive Voltage (neg Snubber Capacity,           kV     OUT    EMT
                    Phase C)
 U0                 Zero Sequence Voltage                               kV     OUT    EMT
 Uc A               Capacitor voltage (CCC), phase A                    kV     XI     EMT
 Uc B               Capacitor voltage (CCC), phase B                    kV     XI     EMT
 Uc C               Capacitor voltage (CCC), phase C                    kV     XI     EMT
