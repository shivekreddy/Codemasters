# PowerFactory 2025 Technical Reference: Series Capacitor (ElmScap)

Source: `TechRef_SeriesCapacitor.pdf`, DIgSILENT PowerFactory 2025, 27 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Input Parameter (p.6)
    - 1.1.1 Admittance (p.6)
    - 1.1.2 Zero Sequence Admittance (p.7)
    - 1.1.3 Input mode of the rating parameter (p.8)
    - 1.1.4 Susceptance Bcap <=> Capacitance Ccap <=> Reactance relation (p.8)
- 2 Load Flow Analysis (p.9)
  - 2.1 AC Model (p.9)
    - 2.1.1 Calculation Quantities (p.9)
  - 2.2 AC model for linear DC Load Flow (p.11)
    - 2.2.1 Calculation Quantities (p.11)
  - 2.3 DC Model (p.12)
    - 2.3.1 Calculation Quantities (p.13)
- 3 Short-Circuit Calculation (p.14)
  - 3.1 AC Model (p.14)
    - 3.1.1 VDE/IEC Short-Circuit (p.14)
    - 3.1.2 Complete Short-Circuit (p.14)
    - 3.1.3 ANSI Short-Circuit (p.16)
    - 3.1.4 IEC 61363 (p.16)
  - 3.2 DC Model (p.16)
- 4 RMS-Simulation (p.17)
  - 4.1 AC Model (p.17)
  - 4.2 DC Model (p.17)
- 5 EMT-Simulation (p.17)
  - 5.1 AC Model (p.17)
    - 5.1.1 Without Metal Oxide Varistor Protection (p.17)
    - 5.1.2 With Metal Oxide Varistor Protection (p.18)
    - 5.1.3 Spark Gap (p.19)
  - 5.2 DC Model (p.20)
- 6 Harmonics/Power Quality (p.20)
  - 6.1 Frequency-Dependent Characteristics (p.20)
- A Signals Definitions (p.22)
- B Parameter Definitions (p.23)
- C References (p.25)

---
<!-- p.5 -->

## 1 General Description

PowerFactoryprovides both an AC and a DC series capacitor model. The AC series capacitor
model may be used for various applications which require the connection of the series capaci-
tance to an AC terminal, such as:

    • Series compensation of transmission lines

    • Filter capacitance

The DC series capacitor model may be used for applications which require connection to a DC
terminal, such as:

    • Detailed voltage source converter modelling
    • FACTS controller modelling

Figure 1.1 shows the basic scheme of the series capacitor.

                                   Figure 1.1: Basic Scheme

In case of the option Bypassed is enabled the corresponding bypass switch is closed and the
series capacitor is isolated by opening the corresponding separators.

Losses are modelled as a conductance in parallel with the capacitor.

The model uses a nonlinear resistance in parallel with the capacitance for modelling protection
of series capacitances by a MOV-bypass. Under normal operating conditions, it is assumed that
the parallel resistance has no influence on the capacitance. It is therefore only considered in
EMT simulations.

The rated voltage and rated current (or rated power) can be specified, as well as a Thermal
Ratings. The System Type can be set to either AC or DC and the Phases to either 1 or 3.
The three-phase model is illustrated in Figure 1.2, and the single-phase model is illustrated in
Figure 1.3.
<!-- p.6 -->

                                               U12

              bus 1:A                                                     bus 2:A
                             i

              bus 1:B                                                     bus 2:B

              bus 1:C                                                     bus 2:C

                                 Figure 1.2: Three-phase model

                                               U12

              bus 1:A                                                     bus 2:A
                             i

                                 Figure 1.3: Single-phase model

### 1.1 Input Parameter

#### 1.1.1 Admittance

The series capacitor is modelled with a capacitance in parallel with a conductance, representing
the losses.

Capacitance The capacitance of the capacitor can be entered with different input options
(only for system type: AC and AC/BI):

    • Capacitance in F
    • Suscepteance in S
    • Reactance in Ω

When using the three-phase model in conjunction with the Unbalanced option on the Load Flow
tab of the series capacitor element dialog, the user may specify a susceptance on a per-phase
<!-- p.7 -->

basis. In this case, all balanced calculation methods are using the average capacitance of the
the three phase as positive sequence capacitance Ccap = 1/3(C ˙ a,cap + Cb,cap + Cc,cap ).

For a DC series capacitor, only the Capacitance C in F can be entered. Other input options are
not supported.

    Parameter                Description                             Unit       Symbol
    For Balanced option:
    ccap                 Capacitance, C                              F          Ccap
    bcap                 Susceptance, B                              S          Bcap
    xcap                 Reactance 1/B                               Ω          Xcap
    For Unbalanced option:
    ccap a               Capacitance, C, phase A                     F          Ca,cap
    ccap b               Capacitance, C, phase B                     F          Cb,cap
    ccap c               Capacitance, C, phase C                     F          Cc,cap
    bcap a               Susceptance, B, phase A                     S          Ba,cap
    bcap b               Susceptance, B, phase B                     S          Bb,cap
    bcap c               Susceptance, B, phase C                     S          Bc,cap
    xcap a               Reactance 1/B, phase A                      Ω          Xa,cap
    xcap b               Reactance 1/B, phase B                      Ω          Xb,cap
    xcap c               Reactance 1/B, phase C                      Ω          Xc,cap

                             Table 1.1: Suceptance, Capacitance parameter

Losses Losses in the series capacitor can be modelled as a conductance in parallel with the
capacitor. The conductance is defined directly (parameter gcap) if the system type is DC and
through the Loss factor, tan(delta) parameter (tandc) for system type AC and AC/BI. The
relation between conductance used in the calculations, susceptance and loss factor is:

                                            gcap = bcap · tandc

for Balanced option, and:

                                        gcap a = bcap a · tandc
                                           gcap b = bcap b · tandc
                                           gcap c = bcap c · tandc

for Unbalanced option.

#### 1.1.2 Zero Sequence Admittance

A zero sequence admittance can be defined through the parameters G0/G1 ratio and B0/B1
ratio. The zero sequence admittance is considered only in unbalanced calculations. The defini-
tion of the zero sequence admittance is supported only for the Balanced input mode option and
for system type AC. The zero sequence conductance and susceptance are given as:

                                        G0,cap = G0toG1 · Gcap
                                        B0,cap = B0toB1 · Bcap
<!-- p.8 -->

#### 1.1.3 Input mode of the rating parameter

For the definition of the rating parameter there are two different input modes available:

a) Rated Voltage in kV and Rated Power in MVA
b) Rated Voltage in kV and Rated Current in kA

For a three phase capacitor the rated current is calculated as:

                                                    Sr
                                           Ir = √               kA
                                                    3 · Ur

for an AC single phase capacitor:
                                                  √
                                                      3 · Sr
                                           Ir =                 kA
                                                      Ur

for an AC/BI single phase capacitor:
                                                  2 · Sr
                                           Ir =                kA
                                                   Ur

and for a DC single phase capacitor:

                                                      Sr
                                             Ir =              kA
                                                      Ur

where:

    Parameter                Description                             Unit          Symbol
    ucn                      Rated Voltage (Line-Line)               kV            Ur
    Sn                       Rated Power                             MVA           Sr
    Curn                     Rated Current                           kA            Ir
    systp                    System Type (AC, DC, AC/BI)

                                     Table 1.2: Rating parameter

The rated current Ir is the base for p.u. current quantities.

#### 1.1.4 Susceptance Bcap <=> Capacitance Ccap <=> Reactance relation

                                       Bcap = 2 · π · fnom · Ccap
                                       Xcap = 1/Bcap

where:
<!-- p.9 -->

    • Ccap : Capacitance in F

    • Bcap : Susceptance in S
    • Xcap : Reactance in Ω
    • fnom : Nominal frequency of the grid in Hz

## 2 Load Flow Analysis

### 2.1 AC Model

In all steady-state analysis functions the capacitance is modelled by its nominal frequency be-
haviour.

In case of a balanced load flow:

                                          I bus1 = (Gcap + jBcap ) · U 12                           (1)
                                 I bus1 + I bus2 = 0                                                (2)

In case of an unbalanced load flow and with the Balanced input option:

                                       I 1,bus1 = (Gcap + jBcap ) · U 1,12
                             I 1,bus1 + I 1,bus2 = 0
                                       I 2,bus1 = (Gcap + jBcap ) · U 2,12
                             I 2,bus1 + I 2,bus2 = 0
                                       I 0,bus1 = (G0,cap + jB0,cap ) · U 0,12
                             I 0,bus1 + I 0,bus2 = 0

where I 1,bus1 , I 2,bus1 and I 0,bus1 are the positive, negative and zero sequence current at bus 1;
I 1,bus2 , I 2,bus2 and I 0,bus2 are the positive, negative and zero sequence current at bus 2; U 1,12 ,
U 2,12 and U 0,12 are the positive, negative and zero sequence voltage difference between bus 1
and bus 2.

In case of an unbalanced load flow and with the Unbalanced input option:

                                       I a,bus1 = (Ga,cap + jBa,cap ) · U a,12
                                       I b,bus1 = (Gb,cap + jBb,cap ) · U b,12
                                       I c,bus1 = (Gc,cap + jBc,cap ) · U c,12
                             I a,bus1 + I a,bus2 = 0
                             I b,bus1 + I b,bus2 = 0
                             I c,bus1 + I c,bus2 = 0

#### 2.1.1 Calculation Quantities

Loading

The loading of the capacitor is calculated as follows:
<!-- p.10 -->

                                                                          
                                              |Ibus1 |         |Ibus2 |
                         loading = max                    ,                    · 100    %
                                             Inom(bus1)       Inom(bus2)

where:

    • Inom(bus1) is nominal current of the capacitor for terminal 1 in kA
    • Inom(bus2) is nominal current of the capacitor for terminal 2 in kA

    • Ibus1 is magnitude of the current at terminal 1
    • Ibus2 is magnitude of the current at terminal 2

If no thermal ratings object is defined, the nominal currents are equal to the rated current of the
capacitor Inom(bus1) = Inom(bus2) = Ir (see 1.1.3).

If a thermal ratings object is used, the nominal currents are calculated using the parameter
ContRating and Un(bus1) , Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:
         – 3-phase capacitor:
                                                                  √                   
                                 Inom(bus1) = ContRating/              3 · Un(bus1)          kA
                                                                  √                   
                                 Inom(bus2) = ContRating/              3 · Un(bus2)          kA

         – AC single phase capacitor:
                                                                    √
                                   Inom(bus1) = ContRating ·            3/Un(bus1)          kA
                                                                    √
                                   Inom(bus2) = ContRating ·            3/Un(bus2)          kA

         – AC/BI single phase capacitor:

                                    Inom(bus1) = ContRating · 2/Un(bus1)                kA
                                    Inom(bus2) = ContRating · 2/Un(bus2)                kA

    • if the continuous rating is entered in kA:

                                 Inom(bus1) = Inom(bus2) = ContRating                  kA

    • if the continuous rating is entered in %:

                             Inom(bus1) = Inom(bus2) = ContRating/100 · Ir                  kA

The nominal currents are generally the same (Inom(bus1) = Inom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

For an unbalanced load flow calculation the highest current of all phases is used.
<!-- p.11 -->

Losses

The losses are calculated as follows:

              Quantity       Unit         Description                   Value
                P loss       MW           Losses (total)           = Pbus1 + Pbus2
                Qloss        Mvar    Reactive-Losses (total)      = Qbus1 + Qbus2
              P lossld       MW           Losses (load)          = P loss − P lossnld
              Qlossld        Mvar    Reactive-Losses (load)      = Qloss − Qlossnld
              P lossnld      MW         Losses (no load)                 =0
              Qlossnld       Mvar   Reactive-Losses (no load)            =0

                               Table 2.1: Losses Quantities, AC-model

Voltage Drop

        Quantity     Unit                   Description               Value
           du        p.u.                  Voltage Drop               = |ubus1 | − |ubus2 |
          dupc        %                    Voltage Drop               = du · 100
         dphiu       deg                Voltage Drop Angle            = ϕu,bus1 − ϕu,bus2
          du1        p.u.       Positive Sequence Voltage Drop        = |u1bus1 | − |u1bus2 |
         du1pc        %         Positive Sequence Voltage Drop        = du1 · 100
         dphiu1      deg      Positive Sequence Voltage Drop Angle    = ϕu1,bus1 − ϕu1,bus2

                             Table 2.2: Voltage Drop Quantities, AC-model

where ubus1 and ubus2 are the amplitudes of the corresponding terminal voltage in p.u. based
on the rated voltage of the terminal. ϕu,bus1 and ϕu,bus2 the terminal voltage angle in deg. For
an unbalanced load flow du, dupc, and dphiu are available per phase (e.g. c : dupc : B).

### 2.2 AC model for linear DC Load Flow

Only the 3-phase series capacitor is considered for the DC Load Flow:

                                     (ϕbus1 − ϕbus2 )/Xcap = Pbus1
                                            Pbus1 + Pbus2 = 0

where Xcap = −1/Bcap and ϕbus1 is the voltage angle on terminal i, ϕbus1 angle on terminal j.

#### 2.2.1 Calculation Quantities

Loading

The loading of the reactor is calculated as follows:
<!-- p.12 -->

                                                                              
                                                  |Pbus1 |         |Pbus1 |
                             loading = max                    ,                    · 100 %
                                                 Pnom(bus1)       Pnom(bus2)
where:

    • Pbus1 : Active power at terminal 1
    • Pbus2 : Active power at terminal 2
    • Pnom(bus1) : Nominal power at terminal 1
    • Pnom(bus2) : Nominal power at terminal 2

The nominal power is determined as follow when no thermal ratings object is defined:

                     √
    • Pnom(bus1) =       3 · Un(bus1) · Ir
                     √
    • Pnom(bus2) =       3 · Un(bus2) · Ir

with the rated current of the capacitor Ir (see 1.1.3).
Un(bus1) , Un(bus2) is the nominal voltage in kV of the connected terminals.

If a thermal ratings object is used, the nominal power is calculated using the parameter ContRating
and Un(bus1) and Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:
                                 Pnom(bus1) = Pnom(bus2) = ContRating                 MW

    • if the continuous rating is entered in kA:
                                           √
                             Pnom(bus1) = 3 · Un(bus1) · ContRating                   MW
                                           √
                             Pnom(bus2) = 3 · Un(bus2) · ContRating                   MW

    • if the continuous rating is entered in %:
                                       √
                        Pnom(bus1) = 3 · Un(bus1) · ContRating/100 · Ir                      MW
                                       √
                        Pnom(bus2) = 3 · Un(bus2) · ContRating/100 · Ir                      MW

The nominal powers are generally the same (Pnom(bus1) = Pnom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

Losses

Losses are not calculated in the linear DC Load Flow.

### 2.3 DC Model

Under DC-conditions, a capacitance represents an open-circuit, hence:
                                             Ibus1 = Gcap · U12                                   (3)
<!-- p.13 -->

#### 2.3.1 Calculation Quantities

Loading

The loading of the capacitor is calculated as follows:

                                                                              
                                                  |Ibus1 |         |Ibus2 |
                             loading = max                    ,                    · 100 %
                                                 Inom(bus1)       Inom(bus2)

where:

    • Inom(bus1) is nominal current of the capacitor for terminal 1 in kA
    • Inom(bus2) is nominal current of the capacitor for terminal 2 in kA

    • Ibus1 is magnitude of the current at terminal 1
    • Ibus2 is magnitude of the current at terminal 2

If no thermal ratings object is defined, the nominal currents are equal to the rated current of the
capacitor Inom(bus1) = Inom(bus2) = Ir (see 1.1.3).

If a thermal ratings object is used, the nominal currents are calculated using the parameter
ContRating and Un(bus1) , Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:

                                   Inom(bus1) = ContRating/Un(bus1)                  kA
                                   Inom(bus2) = ContRating/Un(bus2)                  kA

    • if the continuous rating is entered in kA:

                                  Inom(bus1) = Inom(bus2) = ContRating                 kA

    • if the continuous rating is entered in %:

                              Inom(bus1) = Inom(bus2) = ContRating/100 · Ir                  kA

The nominal currents are generally the same (Inom(bus1) = Inom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

Losses

The losses are calculated according to Table 2.1.
<!-- p.14 -->

## 3 Short-Circuit Calculation

### 3.1 AC Model

In general, series capacitors configured as AC capacitor models are considered with their nom-
inal frequency behaviour as described in Section 2.1. Depending on the selected short-circuit
method, additional considerations apply as described below.

Please refer to the PowerFactory User Manual for detailed information about the different con-
figuration options of the short-circuit command.

#### 3.1.1 VDE/IEC Short-Circuit

Note: Series capacitors configured as single-phase models are not considered in any Power-
     Factory VDE/IEC short-circuit calculation.

Depending on the calculation method used for peak or decaying short-circuit current, the follow-
ing applies for the calculation of the corresponding R/X ratio:

Single-fed and multiple single-fed short-circuits Capacitors are considered when determin-
     ing the R/X ratio of the feeding branch;

Multiple-fed short-circuits Capacitors are considered if the selected method is “B”, but ne-
     glected (i.e. bypassed) otherwise.

#### 3.1.2 Complete Short-Circuit

Series capacitors are always neglected (i.e. bypassed) when calculating the R/X ratio for peak
or decaying short-circuit current.

The option Consider bypass circuit allows for integrated protective circuits (such as a spark
gap or metal oxide varistor) to be considered automatically during the short-circuit calculation.
Voltage and current thresholds for activating the bypass can be enabled separately or together.
The phase current is compared with the current threshold (e:shcIprot) and the voltage across
the series capacitor with the voltage threshold (e:shcVprot).

If at least one threshold is enabled, the short-circuit calculation is carried out as follows:

    1. Calculate the subtransient short-circuit without bypass;

    2. Evaluate current and/or voltage against the thresholds and activate the bypass if neces-
       sary;
    3. If the bypass is activated, the subtransient short-circuit is re-calculated.

The state of the bypass determined for the subtransient calculation is retained for the transient
calculation.

For unbalanced short-circuit calculations, it is sufficient for one phase to exceed the threshold
to trigger the bypass for the whole series capacitor.
<!-- p.15 -->

The option Consider Metal Oxide Varistor enables a linearised MOV model according to [1].
This model only has an effect if the short-circuit calculation has the Current Iteration option
enabled.

If the current through the capacitor exceeds the set value (I ≥ 0,98·Ipr ) the MOV is switched into
conducting mode. The factor of 0,98 is used to account for the fact that MOVs always conduct
a small current and can not be considered as discrete switches. If the MOV is conducting, the
following equations account for the voltage over the capacitor:

                                                ′           ′
                   I = Z lin · (U i − U j ) = (R − j · XC ) · (U i − U j )                                      (4)
                      ′
                                                    −0,243·ipr              −5·ipr               −1,4·ipr
                 R = XC ∗ (0,0745 + 0,49 · e                     − 35 · e            − 0,6 · e              )   (5)
                  ′
                                                                             −0,8566·ipr
                XC = XC ∗ (0,1010 − 0,005749 · ipr + 2,088 ∗ e                             )                    (6)

Where:

I is the complex current through the capacitor in kA
Z lin is the linearised impedance in Ω (c:Zlin)

U i , U j are the complex line-ground voltages at bus i and bus j respectively in kV
XC is the nominal reactance of the capacitor in Ω (see Section 1.1.1)
ipr is the current through the capacitor referred to the protective level current

                                                                 |I|
                                                       ipr =
                                                                 Ipr

Ipr is the protective level current input value in kA (e:shcMovIpr )

The equations for unbalanced short-circuit calculations are similar, but evaluated per phase.

Note: Due to the way the equations were derived, they can only be used if the capacitor is
     lossless (Gcap = 0) and has no inherent coupling (B0toB1 = 1).

Since the linearised impedance is current dependant, the short-circuit needs to be solved it-
eratively. The iteration converges if the current change between two steps is smaller than the
threshold set in the command (e:curerr ).

To improve the convergence behaviour, the following was implemented:

    • To avoid toggling between conducting and non-conducting states for currents close to
      the threshold a small hysteresis has been added. The MOV will switch to conducting if
      I ≥ 0,98 · Ipr , but will become non-conducting only if I < 0,97 · Ipr .
    • As the equations are prone to over- and under-shooting the target value during the it-
      eration, a relaxation factor has been added to the short-circuit command (e:iterRelax) to
      speed up the convergence. The relaxation factor allows to control the portion of the current
      change that is used to calculate the linearised impedance for the next iteration step.

                                           I N −1 + krelax · (|I N | − I N −1 )
                                   ipr =
                                                          Ipr
<!-- p.16 -->

#### 3.1.3 ANSI Short-Circuit

Note: Series capacitors configured as single-phase capacitor models are not considered in any
     PowerFactory ANSI short-circuit calculation.

If the short-circuit command setting Bypass Series Capacitor is configured to a value other than
“No Bypassing”, series capacitors will be neglected (i.e. bypassed) for the selected calculations.

Depending on the calculation method used for the X/R calculation, the following applies:

Separate R and X Series capacitors are always neglected (i.e. bypassed);

Complex Series capacitors are considered according to the selection made for Bypass Series
   Capacitor.

#### 3.1.4 IEC 61363

Series capacitors configured as 3-phase AC capacitor models are neglected (i.e. bypassed) in
the IEC 61363 short-circuit calculation.

Note: Series capacitors configured as single-phase models are not considered in any Power-
     Factory IEC 61363 short-circuit calculation.

### 3.2 DC Model

Series capacitors configured as DC capacitor models are not considered in any PowerFactory
short-circuit calculation.
<!-- p.17 -->

## 4 RMS-Simulation

### 4.1 AC Model

The RMS-simulation and the Load Flow calculation both use the same circuit model represen-
tation of the series capacitance. Please refer to Section 2.1.

### 4.2 DC Model

In DC circuits, network transients are taken into consideration. The series capacitance is there-
fore modelled by the differential equation of a capacitance and a conductance in parallel:
                                                             du12 (t)
                                  i(t) = G · u12 (t) + C ·                                    (7)
                                                               dt

where:
                                       u12 (t) = u1 (t) − u2 (t)

## 5 EMT-Simulation

### 5.1 AC Model

#### 5.1.1 Without Metal Oxide Varistor Protection

For EMT simulation, without any Metal Oxide Varistor (MOV) protection, the series capacitance
is modelled by the differential equation of a capacitance and a conductance in parallel:

                                                             du12 (t)
                                  i(t) = G · u12 (t) + C ·                                    (8)
                                                               dt
where:
                                       u12 (t) = u1 (t) − u2 (t)

For a 3 phase balanced model without option Variable capacitance and conductance via input
signals (see EMT page):
                                                                          
           ia (t)      Gs Gm Gm       u12,a (t)      Cs Cm Cm        du12,a (t)/dt
          ib (t)  = Gm Gs Gm  ·  u12,b (t)  + Cm Cs Cm  ·  du12,b (t)/dt     (9)
                                                                          

            ic (t)      Gm   Gm   Gs       u12,c (t)       Cm      Cm   Cs   du12,c (t)/dt

where:
                                   u12,a (t) = u1,a (t) − u2,a (t)
                                    u12,b (t) = u1,b (t) − u2,b (t)
                                    u12,c (t) = u1,c (t) − u2,c (t)
<!-- p.18 -->

and
                                      Gs = (G0,cap + 2 · Gcap )/3
                                     Gm = (G0,cap − Gcap )/3

and:
                                      Cs = (C0,cap + 2 · Ccap )/3
                                      Cm = (C0,cap − Ccap )/3

where C0,cap = B0toB1 · Ccap

When the model is unbalanced, no coupling between the phase are supported:
                                                                              
                 ia (t)       Gcap,a       u12,a (t)       Ccap,a       du12,a (t)/dt
                 ib (t)  =  Gcap,b  ·  u12,b (t)  +  Ccap,b  ·  du12,b (t)/dt         (10)
                                                                              

                  ic (t)       Gcap,c       u12,c (t)       Ccap,c       du12,c (t)/dt

The phase wise capacitance and conductance can be controlled via the corresponding input
signals when the option Variable capacitance and conductance via input signals is enabled
(see appendix A.2 and A.4). In addition the derivative of the capacitance input signals must be
considered:
                                                                                      
            ia (t)      Gcap,a + dCcap,a /dt       u12,a (t)       Ccap,a       du12,a (t)/dt
           ib (t)  =  Gcap,b + dCcap,b /dt  ·  u12,b (t)  +  Ccap,b  ·  du12,b (t)/dt  (11)
                                                                                      

            ic (t)       Gcap,c + dCcap,c /dt       u12,c (t)       Ccap,c       du12,c (t)/dt

Note: In case when the B0toB1 or the G0toG1 ratio is different when 1 and the option Variable
capacitance and conductance via input signals is enabled a warning message is issued ’The
B0/B1 ratio and G0/G1 ratio are set to 1 for models with variable capacitance and conductance
(no coupling between the phases).’. Also if the capacitance input signals are not constant at
the beginning of the simulation, this can lead to a transient, i.e. the model cannot be initialised
exactly.

#### 5.1.2 With Metal Oxide Varistor Protection

When the option Metal Oxide Varistor is selected, a non linear resistance can be defined which
represents the protection of series capacitances by the MOV. The nonlinear resistance is en-
tered by a voltage-current characteristic table. The entire characteristic is then approximated
using cubic splines or alternative with a piecewise linear interpolatio. The corresponding equiv-
alent circuit diagram is shown in Figure 5.1.

                                                  U12

                                       iMOV

                bus 1                                                             bus 2
                             i1          ic
Figure 5.1: Series capacitance with MOV protection. The parallel conductance, not shown in
the figure, is also included in the model
<!-- p.19 -->

The model equations of the series capacitance with MOV protection are:

                                     iM OV (t) = f (u12 (t))                               (12)

                                                            du12
                                   ic (t) = G · u12 + C ·                                  (13)
                                                             dt

                                        i1 = iM OV + ic                                    (14)

The dissipated MOV energy is calculated as follows:

                                PM OV (t) = iM OV (t) · uM OV (t)                          (15)

                                              Z t
                                EM OV (t) =             PM OV (τ )dτ                       (16)
                                               tstart

#### 5.1.3 Spark Gap

The series capacitor model for EMT simulations allows the definition of a protection spark gap,
via the selection of the Spark Gap option. Once this option is selected, the resistance and
reactance of the damping circuit can be defined. The spark gap model with optional parallel
MOV surge arrester is shown in Figure 5.2.

Figure 5.2: Spark gap model. The parallel conductance, not shown in the figure, is also included
in the model

External Tripping
  When the option Built-In Tripping Unit is deactivated, the spark gap can be triggered via the
use of input signals inSg A, inSg B and inSg C (defined in Table A.1) using either a param-
eter event (EvtParam) defined for the EMT simulation, or via an external DSL controller. The
surge arrester is described in detail in the PowerFactory Surge Arrester Technical Reference
document.
<!-- p.20 -->

Built-In Tripping Unit
  By activating the option Built-In Tripping Unit, it is possible to specify when to trigger the spark
gap, according to any of the following thresholds:

    • Trip when Current value is above the specified value in kA
    • Trip when Voltage value is above the specified value in kV. Available only for option Metal
      Oxide Varistor deactivated.
    • Trip when Energy value is above the specified value in MW. Available only for option Metal
      Oxide Varistor selected.
    • Trip when Power value is above the specified value in MW. Available only for option Metal
      Oxide Varistor selected.

Concurrent Tripping
  The triggering of the models can be done concurrently by the built-in tripping conditions as
well as by using the external signals.

### 5.2 DC Model

In DC systems, the EMT model is identical to the RMS model. The DC model does not consider
non linear resistance.

## 6 Harmonics/Power Quality

### 6.1 Frequency-Dependent Characteristics

If the Balanced input option is used, frequency-dependent characteristics may be defined for
the capacitance C (ccap), conductance G and zero sequence capacitance and conductance. If
the Unbalanced input option is used, frequency-dependent characteristics may be defined for
the capacitance C per-phase (ccap a, ccap b and ccap c) and conductance per-phase.

Note: For absolute characteristics, the values defined in the element (not in the characteristic)
will be used at the fundamental frequency. In addition, for an Unbalanced capacitor, only relative
characteristics may be defined (i.e. not characteristics which are set to use absolute values).

The Bcap and Gcap used in the harmonics studies are calculated depending on the defined
characteristic in case of Balanced input option as:

                              Bcap (ωn · h) = f (ccap, ωn · h)
                              Gcap (ωn · h) = f (bcap · tandc, ωn · h)
                             B0,cap (ωn · h) = f (Bcap (ωn ) · B0toB1, ωn · h)
                             G0,cap (ωn · h) = f (Gcap (ωn ) · G0toG1, ωn · h)
<!-- p.21 -->

and in case of Unbalanced input option as:

                               Ba,cap (ωn · h) = f (ccap a, ωn · h)
                               Ga,cap (ωn · h) = f (bcap a · tandc, ωn · h)
                               Bb,cap (ωn · h) = f (ccap b, ωn · h)
                               Gb,cap (ωn · h) = f (bcap b · tandc, ωn · h)
                               Bc,cap (ωn · h) = f (ccap c, ωn · h)
                               Gc,cap (ωn · h) = f (bcap c · tandc, ωn · h)

where ωn is the nominal fundamental frequency of the corresponding grid and h is the harmonic
order.

In case of Balanced input option, the equations are:

                               I 1,bus1 = (Gcap (ωn · h) + jBcap (ωn · h)) · U 1,12
                     I1,bus1 + I1,bus2 = 0
                               I 2,bus1 = (Gcap (ωn · h) + jBcap (ωn · h)) · U 2,12
                     I2,bus1 + I2,bus2 = 0
                               I 0,bus1 = (G0,cap (ωn · h) + jB0,cap (ωn · h)) · U 0,12
                     I0,bus1 + I0,bus2 = 0

In case of Unbalanced input option the equations are:

                               I a,bus1 = (Ga,cap (ωn · h) + jBa,cap (ωn · h)) · U a,12
                               I b,bus1 = (Gb,cap (ωn · h) + jBb,cap (ωn · h)) · U b,12
                               I c,bus1 = (Gc,cap (ωn · h) + jBc,cap (ωn · h)) · U c,12
                     I a,bus1 + I a,bus2 = 0
                     I b,bus1 + I b,bus2 = 0
                     I c,bus1 + I c,bus2 = 0
<!-- p.22 -->

## A Signals Definitions

                      Variable Unit        I/O     Description
                      Emov a      MWs STATE MOV absorbed energy, A
                      Emov b      MWs STATE MOV absorbed energy, B
                      Emov c      MWs STATE MOV absorbed energy, C
                      inSg A               IN      Spark Gap, A
                      inSg B               IN      Spark Gap, B
                      inSg C               IN      Spark Gap, C
                 Table A.1: Internal signals (EMT-Simulation) for a 3 phase model

When option Variable capacitance and conductance via input signals is enabled the following
additional input signals are available:

                         Variable Unit I/O Description
                         Cin A       F      IN   Capacitance (Input), A
                         Cin B       F      IN   Capacitance (Input), B
                         Cin C       F      IN   Capacitance (Input), C
                         Gin A       S      IN   Conductance (Input), A
                         Gin B       S      IN   Conductance (Input), B
                         Gin C       S      IN   Conductance (Input), C
               Table A.2: Additional signals (EMT-Simulation) for a 3 phase model

And for a single phase or DC model:

               Variable                    Unit   I/O        Description
               Emov                        MWs STATE MOV absorbed energy
               inSg (only for AC model)           IN         Spark Gap
             Table A.3: Internal signals (EMT-Simulation) for a 1 phase or DC model

When option Variable capacitance and conductance via input signals is enabled the following
additional input signals are available:

                          Variable Unit I/O Description
                          Cin         F      IN   Capacitance (Input)
                          Gin         S      IN   Conductance (Input)
            Table A.4: Additional signals (EMT-Simulation) for a 1 phase or DC model
<!-- p.23 -->

## B Parameter Definitions

    Parameter     Unit       Default    Description                 Range         Symbol
                             Value
    loc name                            Name
    bus1                                Terminal i (StaCubic)
    bus1 bar                            Terminal i
    bus2                                Terminal j (StaCubic)
    bus2 bar                            Terminal j
    iZoneBus                 0          Zone
    cpZone                              Zone
    iAreaBus                 0          Area
    cpArea                              Area
    outserv                  0          Out of Service              x≥0     and
                                                                    x≤1
    ucn           kV         1,         Ratings: Rated Voltage      x≥0
    Sn            MVA        1,732051   Ratings: Rated Power        x>0
    Curn          kA         1,         Ratings: Rated Current      x>0
    pRating                             Thermal Rating (IntThrat-
                                        ing)
    systp                    AC         System Type                 AC:DC
    nphases                  3          Phases                      1:3
    Inom          kA         1,         Rated Current
    i sym                    0          Balanced/Unbalanced         x=0 or x=1
    ccap          F          0,         Value: Capacitance, C       x≥0           C
    bcap          S          0,         Value: Susceptance, B       x≥0
    xcap          Ω          0,         Value: Reactance 1/B        x≥0
    tandc                    0,         Value:     Loss Factor,     x≥0
                                        tan(delta)
    gcap          S          0,         Value: Conductance, G       x≥0
    bcap a        S          0,         Value / Phase A: Suscep-    x≥0
                                        tance, B
    ccap a        F          0,         Value / Phase A: Capaci-    x≥0
                                        tance, C
    xcap a        Ω          #INF       Value / Phase A: Reac-      x≥0
                                        tance 1/B
    bcap b        S          0,         Value / Phase B: Suscep-    x≥0
                                        tance, B
    ccap b        F          0,         Value / Phase B: Capaci-    x≥0
                                        tance, C
    xcap b        Ω          #INF       Value / Phase B: Reac-      x≥0
                                        tance 1/B
    bcap c        S          0,         Value / Phase C: Suscep-    x≥0
                                        tance, B
    ccap c        F          0,         Value / Phase C: Capaci-    x≥0
                                        tance, C
    xcap c        Ω          #INF       Value / Phase C: Reac-      x≥0
                                        tance 1/B
<!-- p.24 -->

    B0toB1                   1,           Value: B0/B1 ratio            x≥0
    G0toG1                   1,           Value: G0/G1 ratio            x≥0
    maxload       %          100,         Thermal Loading Limit: x≥0
                                          Max. Loading
    iSparkGap              0              Spark Gap                     x=0 or x=1
    Rdamp         Ω        0,             Spark Gap Damping Cir- x≥0                 Rdamp
                                          cuit: Resistance
    Xdamp         Ω        0,             Spark Gap Damping Cir- x≥0                 Xdamp
                                          cuit: Reactance
    Gpdamp        S        0,             Spark Gap Damping Cir- x≥0                 Gpdamp
                                          cuit: Parallel- Conduc-
                                          tance
    i enter                0              Metal Oxide Varistor          x=0 or x=1
    Im            kA       0,             Current                                    IM OV
    Vm            kV       0,             Voltage
                     Table B.1: Input parameters for series capacitor element

    Parameter      Unit       Default        Description                 Range       Symbol
                              Value
    iInterPol                 0              Interpolation               spline:-
                                                                         piecewise
                                                                         linear
    smoothfac      %          10,            Smoothing Factor            x≥0.0 and
                                                                         x≤100.0
    gnrl modif                01.01.1970     Object modified
                              01:00:00
    gnrl modby                               Object modified by
    sernum                                   Serial Number
    manuf                                    Manufacturer
    constr                    0              Year of Construction
    iComDate                  01.01.1970     Commissioning Date
                              01:00:00
    chr name                                 Characteristic Name
    for name                                 Foreign Key
    dat src                   MAN            Data source
    doc id                                   Additional Data ()
    pOwner                                   Owner (ElmOwner)
    pOperator                                Operator (ElmOperator)
    desc                                     Description
    appr status               Not       Ap- Approval        Information:
                              proved         Status
    appr modif                01.01.1970     Approval       Information:
                              01:00:00       Modified
    appr modby                               Approval       Information:
                                             Modified by
    cimRdfId                                 RDF ID
                       Table B.2: Input parameters for series capacitor element
<!-- p.25 -->

## C References

[1] Daniel L. Goldsworthy. A linearized mode for mov-protected series capacitors. IEEE Trans-
    actions on Power Systems Vol PWRS-2, No. 4, 1987.
