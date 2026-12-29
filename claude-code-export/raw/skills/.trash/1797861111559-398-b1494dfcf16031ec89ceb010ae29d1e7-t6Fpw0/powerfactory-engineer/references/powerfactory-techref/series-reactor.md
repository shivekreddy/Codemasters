# PowerFactory 2025 Technical Reference: Series Reactor (ElmSind)

Source: `TechRef_SeriesReactor.pdf`, DIgSILENT PowerFactory 2025, 28 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Input Parameter (p.5)
    - 1.1.1 Input mode of the rating parameter (p.6)
    - 1.1.2 Base impedance Zbase (p.7)
    - 1.1.3 Short-circuit voltage uk <=> Impedance Zrea relation (p.7)
    - 1.1.4 Copper Losses Pcu <=> Short-circuit voltage ukr, real part relation (p.8)
    - 1.1.5 Reactance Xrea <=> Inductance Lrea relation (p.8)
    - 1.1.6 Resistance Rrea <=> Copper Losses Pcu , Short-circuit voltage ukr, real part relation (p.8)
    - 1.1.7 Reactance Xrea <=> short-circuit voltage, uk and ukr, Impedance Zrea (p.8)
- 2 Load flow Analysis (p.9)
  - 2.1 AC-Model (p.9)
    - 2.1.1 Calculation Quantities (p.10)
  - 2.2 AC model for linear DC Load Flow (p.11)
    - 2.2.1 Calculation Quantities (p.11)
  - 2.3 DC Model (p.12)
    - 2.3.1 Calculation Quantities (p.13)
- 3 Short-circuit Analysis (p.14)
- 4 RMS Simulation (p.14)
  - 4.1 AC-Model (p.14)
  - 4.2 DC-Model (p.14)
- 5 EMT Simulation (p.14)
  - 5.0.1 AC-Model without Saturation (p.14)
    - 5.0.2 AC-Model without Saturation and variable reactance/resistance input signals (Xin and Rin) (p.15)
    - 5.0.3 AC-Model without Saturation and variable phase wise inductance/resistance input signals (Lin_A,Lin_B,Lin_C and Rin_A,Rin_B,Rin_C) (p.16)
    - 5.0.4 AC-Model with Saturation (p.16)
    - 5.0.5 DC-Model (p.22)
- 6 Harmonics/Power Quality Model (p.22)
- A Parameter Definitions (p.24)
- B Signal Definitions (p.25)
  - B.1 AC-Model (p.25)
    - B.1.1 RMS simulation (p.25)
    - B.1.2 EMT simulation (p.25)
  - B.2 DC-Model (p.26)

---
<!-- p.5 -->

## 1 General Description

              Terminal i                                                  Terminal j
             Terminal i                                                  Terminal j
                                     Rrea                Xrea
                     A             Rrea                Xrea
                 A                                                                A
                                                                              A

                                     Rrea               Xrea
                                   Rrea               Xrea
                     B                                                            B
                 B                                                            B

                                     Rrea               Xrea
                                   Rrea               Xrea
                     C                                                            C
                 C                                                            C

                                 Figure 1.1: Three Phase Model

                Terminal i                                                    Terminal j
              Terminal i                                                    Terminal j
                        I:bus1        Rrea                Xrea          I:bus2
                     I:bus1         Rrea                Xrea         I:bus2

               U:bus2                                                           U:bus2
             U:bus2                                                           U:bus2

                                 Figure 1.2: Single Phase Model

The series reactor can be used to limit the short-circuit current.

A three phase and single phase model is available.

### 1.1 Input Parameter

The positive sequence resistance and the reactance of the reactor can be entered at different
input options (only for system type: AC and AC/BI):

    • Short-circuit voltage uk in % and copper losses in kW or real part of the short-circuit
      voltage in %
    • Impedance (magnitude) in Ω and copper losses in kW or real part of the short-circuit
      voltage in %
    • Reactance X and Resistance R in Ω
    • Inductance L in mH and Resistance in Ω

The negative sequence impedance is equal to the positive sequence one.

For the three-phase model, the zero sequence impedance can be defined through the R0toR1
and X0toX1 parameters.
<!-- p.6 -->

For a DC series reactor, only the Inductance L in mH and Resistance in Ω can be entered.
Other input options are not supported.

    Parameter              Description                              Unit           Symbol
    xrea                   Reactance, X                             Ω              Xrea
    lrea                   Inductance, L                            mH             Lrea
    rrea                   Resistance, R                            Ω              Rrea
    Zd                     Impedance (absolute) Zd                  Ω              Zrea
    uk                     Short-Circuit Voltage uk                 %              uk
    ukr                    Short-Circuit Voltage (Re(uk)) ukr       %              ukr
    Pcu                    Copper Losses                            kW             Pcu

                                  Table 1.1: Impedance parameter

#### 1.1.1 Input mode of the rating parameter

For the definition of the rating parameter they are two different input modes available:

a) Rated Voltage in kV and Rated Power in MVA
b) Rated Voltage in kV and Rated Current in kA

For a three phase reactor is the rated current calculated as:

                                                   Sr
                                          Ir = √               kA
                                                   3 · Ur

for an AC single phase reactor:
                                                 √
                                                     3 · Sr
                                          Ir =                 kA
                                                     Ur

for an AC/BI single phase reactor:

                                                  2 · Sr
                                           Ir =               kA
                                                   Ur

and for a DC single phase reactor:

                                                     Sr
                                            Ir =              kA
                                                     Ur

where:
<!-- p.7 -->

    Parameter              Description                                 Unit   Symbol
    ucn                    Rated Voltage (Line-Line)                   kV     Ur
    Sn                     Rated Power                                 MVA    Sr
    Curn                   Rated Current                               kA     Ir
    systp                  System Type (AC, DC, AC/BI)

                                    Table 1.2: Rating parameter

The rated current Ir is the base for p.u. current quantities.

#### 1.1.2 Base impedance Zbase

The base impedance for the short-circuit voltage is dependent on the system type and the no.
of phases of the model.

Zbase is for a three phase reactor:

                                                       Ur2
                                             Zbase =           Ω
                                                       Sr

for an AC single phase reactor:

                                                       Ur2
                                            Zbase =            Ω
                                                      3 · Sr

and for an AC/BI single phase reactor:

                                                       Ur2
                                            Zbase =            Ω
                                                      4 · Sr

where:

      • Ur : Rated Voltage (Line-Line) in kV
      • Sr : Rated Power in MVA

#### 1.1.3 Short-circuit voltage uk <=> Impedance Zrea relation

                                                    uk
                                          Zrea =        · Zbase    Ω
                                                   100%
where:

      • Zrea : Impedance magnitude in Ω

      • uk : Short-circuit voltage in %
      • Zbase : Base impedance in Ω, see 1.1.2
<!-- p.8 -->

#### 1.1.4 Copper Losses Pcu <=> Short-circuit voltage ukr, real part relation

                                                    Pcu
                                          ukr =             · 100 %
                                                  Sr · 1000
where:

    • ukr : Short-circuit voltage, real part in %
    • Pcu : Copper Losses in kW

    • Sr : Rated Power in MVA

#### 1.1.5 Reactance Xrea <=> Inductance Lrea relation

                                                  Xrea
                                    Lrea =                 · 1000     mH
                                              2 · π · fnom

where:

    • Lrea : Inductance in mH
    • Xrea : Reactance in Ω

    • fnom : Nominal frequency of the grid in Hz

#### 1.1.6 Resistance Rrea <=> Copper Losses Pcu , Short-circuit voltage ukr, real part relation

                                         ukr             Pcu
                             Rrea =          · Zbase =           · Zbase   Ω
                                        100%           Sr · 1000
where:

    • Rrea : Resistance of the reactor in Ω
    • Pcu : Copper Losses in kW
    • Sr : Rated Power of the reactor in MVA
    • ukr : Short-circuit voltage, real part in %

    • Zbase : Base impedance in Ω, see 1.1.2

#### 1.1.7 Reactance Xrea <=> short-circuit voltage, uk and ukr, Impedance Zrea

                                    √
                                        uk 2 − ukr2          p
                                                               2 − R2
                           Xrea =                   · Zbase = Zrea  rea        Ω
                                          100%
where:
<!-- p.9 -->

    • uk : Short-circuit voltage, magnitude in %

    • ukr : Short-circuit voltage, real part in %
    • Zrea : Impedance magnitude in Ω
    • Xrea : Reactance in Ω

    • Zbase : Base impedance in Ω, see 1.1.2

## 2 Load flow Analysis

The series reactor is completely considered in the Load Flow calculation. A warning message
will be printed on the output window if the rated voltage differs more than 10% as the nominal
voltage of the bus bars. An error message will be printed on the output window if the rated
voltages differs more than 50%.

### 2.1 AC-Model

For the Load Flow calculation the reactor is modelled by its nominal frequency behaviour:

                                 Ubus1 − Ubus2 = Ibus1 · (Rrea + j · Xrea)
                                     Ibus1 + Ibus2 = 0

For an unbalanced load flow calculation, the above equations refer to the positive and negative
sequence. Similar equations are valid for the zero sequence. The positive (negative) and zero
sequence models of the three-phase series reactor are shown in Figures 2.1 and 2.2.

                                                   Rrea          Xrea
                           U1,bus1                 Rrea          Xrea         U1,bus2
                           U1,bus1                                            U1,bus2
                                  I1,bus1
                                  I1,bus1
                           Figure 2.1: Positive and negative sequence model

                                                Rrea·R0toR1   Xrea·X0toX1
                           U0,bus1              Rrea·R0toR1   Xrea·X0toX1     U0,bus2
                           U0,bus1                                            U0,bus2
                                      I0,bus1
                                      I0,bus1

                                       Figure 2.2: Zero sequence model

The input signals Rin and Xin are available to be used with QDSL models. If these signals are
connected, their value will be used in the calculations instead of Rrea and Xrea.
<!-- p.10 -->

#### 2.1.1 Calculation Quantities

Loading

The loading of the reactor is calculated as follows:

                                                                            
                                                |Ibus1 |         |Ibus2 |
                           loading = max                    ,                    · 100    %
                                               Inom(bus1)       Inom(bus2)
where:

    • Inom(bus1) is nominal current of the reactor for terminal 1 in kA
    • Inom(bus2) is nominal current of the reactor for terminal 2 in kA
    • Ibus1 is magnitude of the current at terminal 1
    • Ibus2 is magnitude of the current at terminal 2

If no thermal ratings object is defined, the nominal currents are equal to the rated current of the
reactor Inom(bus1) = Inom(bus2) = Ir (see 1.1.1).

If a thermal ratings object is used, the nominal currents are calculated using the parameter
ContRating and Un(bus1) , Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:
         – 3-phase reactor:
                                                                    √                   
                                 Inom(bus1) = ContRating/                3 · Un(bus1)          kA
                                                                    √                   
                                 Inom(bus2) = ContRating/                3 · Un(bus2)          kA

         – AC single phase reactor:
                                                                      √
                                   Inom(bus1) = ContRating ·              3/Un(bus1)          kA
                                                                      √
                                   Inom(bus2) = ContRating ·              3/Un(bus2)          kA

         – AC/BI single phase reactor:
                                    Inom(bus1) = ContRating · 2/Un(bus1)                  kA
                                    Inom(bus2) = ContRating · 2/Un(bus2)                  kA

    • if the continuous rating is entered in kA:
                                 Inom(bus1) = Inom(bus2) = ContRating                    kA

    • if the continuous rating is entered in %:
                             Inom(bus1) = Inom(bus2) = ContRating/100 · Ir                    kA

The nominal currents are generally the same (Inom(bus1) = Inom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

For an unbalanced load flow calculation the highest current of all phases is used.
<!-- p.11 -->

Losses

The losses are calculated as follows:

              Quantity      Unit         Description                   Value
                P loss      MW           Losses (total)           = Pbus1 + Pbus2
                Qloss       Mvar    Reactive-Losses (total)      = Qbus1 + Qbus2
              P lossld      MW           Losses (load)          = P loss − P lossnld
              Qlossld       Mvar    Reactive-Losses (load)      = Qloss − Qlossnld
              P lossnld     MW         Losses (no load)                 =0
              Qlossnld      Mvar   Reactive-Losses (no load)            =0

                              Table 2.1: Losses Quantities, AC-model

Voltage Drop

        Quantity     Unit                  Description               Value
           du        p.u.                 Voltage Drop               = |ubus1 | − |ubus2 |
          dupc        %                   Voltage Drop               = du · 100
         dphiu       deg               Voltage Drop Angle            = ϕu,bus1 − ϕu,bus2
          du1        p.u.      Positive Sequence Voltage Drop        = |u1bus1 | − |u1bus2 |
         du1pc        %        Positive Sequence Voltage Drop        = du1 · 100
         dphiu1      deg     Positive Sequence Voltage Drop Angle    = ϕu1,bus1 − ϕu1,bus2

                            Table 2.2: Voltage Drop Quantities, AC-model

where ubus1 and ubus2 are the amplitudes of the corresponding terminal voltage in p.u. based
on the rated voltage of the terminal. ϕu,bus1 and ϕu,bus2 the terminal voltage angle in deg. For
an unbalanced load flow du, dupc, and dphiu are available per phase (e.g. c : dupc : B).

### 2.2 AC model for linear DC Load Flow

Only the 3-phase series reactor is considered for the DC Load Flow:

                                    (ϕbus1 − ϕbus2 )/Xrea = Pbus1
                                           Pbus1 + Pbus2 = 0

where ϕbus1 is the voltage angle on terminal 1, ϕbus2 angle on terminal 2.

#### 2.2.1 Calculation Quantities

Loading

The loading of the reactor is calculated as follows:
<!-- p.12 -->

                                                                                
                                                    |Pbus1 |         |Pbus1 |
                            loading = max                       ,                    · 100   %
                                                   Pnom(bus1)       Pnom(bus2)
where:

    • Pbus1 : Active power at terminal 1
    • Pbus2 : Active power at terminal 2
    • Pnom(bus1) : Nominal power at terminal 1
    • Pnom(bus2) : Nominal power at terminal 2

The nominal power is determined as follow when no thermal ratings object is defined:
                      √
    • Pnom(bus1) =         3 · Un(bus1) · Ir
                      √
    • Pnom(bus2) =         3 · Un(bus2) · Ir

with the rated current of the reactor Ir (see 1.1.1).
Un(bus1) , Un(bus2) is the nominal voltage in kV of the connected terminals.

If a thermal ratings object is used, the nominal power is calculated using the parameter ContRating
and Un(bus1) and Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:
                                   Pnom(bus1) = Pnom(bus2) = ContRating                  MW

    • if the continuous rating is entered in kA:
                                           √
                             Pnom(bus1) = 3 · Un(bus1) · ContRating                          MW
                                           √
                             Pnom(bus2) = 3 · Un(bus2) · ContRating                          MW

    • if the continuous rating is entered in %:
                                       √
                        Pnom(bus1) = 3 · Un(bus1) · ContRating/100 · Ir                          MW
                                       √
                        Pnom(bus2) = 3 · Un(bus2) · ContRating/100 · Ir                          MW

The nominal powers are generally the same (Pnom(bus1) = Pnom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

Losses

Losses are not calculated in the linear DC Load Flow.

### 2.3 DC Model

Under DC-conditions, a reactor is a closed circuit, hence only the resistance is considered:
                                          Ubus1 − Ubus2 = Ibus1 · Rrea                                (1)
                                           Ibus1 + Ibus1 = 0                                          (2)
<!-- p.13 -->

#### 2.3.1 Calculation Quantities

Loading

The loading of the reactor is calculated as follows:

                                                                            
                                                |Ibus1 |         |Ibus1 |
                           loading = max                    ,                    · 100    %
                                               Inom(bus1)       Inom(bus2)

    • Inom(bus1) is nominal current of the reactor for terminal 1 in kA
    • Inom(bus2) is nominal current of the reactor for terminal 2 in kA
    • Ibus1 : DC current at terminal 1
    • Ibus2 : DC current at terminal 2

If no thermal ratings object is defined, the nominal currents are equal to the rated current of the
reactor Inom(bus1) = Inom(bus2) = Ir (see 1.1.1).

If a thermal ratings object is used, the nominal currents are calculated using the parameter
ContRating and Un(bus1) ,Un(bus2) (nominal voltage in kV of the connected terminal 1 and 2) as:

    • if the continuous rating is entered in MVA:
                                    Inom(bus1) = ContRating/Un(bus1)                kA
                                    Inom(bus2) = ContRating/Un(bus2)                kA

    • if the continuous rating is entered in kA:
                                 Inom(bus1) = Inom(bus2) = ContRating                    kA

    • if the continuous rating is entered in %:
                             Inom(bus1) = Inom(bus2) = ContRating/100 · Ir                    kA

The nominal currents are generally the same (Inom(bus1) = Inom(bus2) ), but not if the reactor is
connected between different voltage levels (Un(bus1) ̸= Un(bus2) ).

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

Losses

              Quantity       Unit          Description                              Value
                P loss       MW            Losses (total)                      = Pbus1 + Pbus2
                Qloss        Mvar     Reactive-Losses (total)                        =0
              P lossld       MW            Losses (load)                     = P loss − P lossnld
              Qlossld        Mvar     Reactive-Losses (load)                         =0
              P lossnld      MW          Losses (no load)                            =0
              Qlossnld       Mvar    Reactive-Losses (no load)                       =0

                               Table 2.3: Losses Quantities, DC-model
<!-- p.14 -->

## 3 Short-circuit Analysis

The Short-Circuit model of the series capacitance is fully compatible to the load flow model.

## 4 RMS Simulation

### 4.1 AC-Model

The RMS-simulation model of the series reactor is fully compatible to the load flow model.

The calculation quantity Inom is set according to 2.1.1. The loading is calculated accordingly.
The rated current as base for the p.u. current is Ir (see 1.1.1).

### 4.2 DC-Model

In DC circuits, network transients are considered as well. The series reactor is hence modelled
by the differential equation of a resistance in series with a inductance:

                                                                           d(Ibus1 (t))
                       Ubus1 (t) − Ubus2 (t) = Rrea · Ibus1 (t) + Lrea ·
                                                                               dt
                              Ibus1 + Ibus2 = 0

## 5 EMT Simulation

### 5.0.1 AC-Model without Saturation

The series reactor is modelled by the differential equation of a resistance in series with an
inductance. However, since the positive sequence impedance is in general different than the
zero sequence impedance, a coupling between the three phases exists:

                                                                                                         
  Ubus1:A (t) − Ubus2:A (t)     Rs      Rm     Rm      Ibus1:A (t)     Ls        Lm       Lm      dIbus1:A (t)/dt
Ubus1:B (t) − Ubus2:B (t) = Rm              Rm  · Ibus1:B (t) + Lm                 Lm  · dIbus1:B (t)/dt
                                                                                                         
                                        Rs                                       Ls
  Ubus1:C (t) − Ubus2:C (t)    Rm       Rm     Rs      Ibus1:C (t)     Lm        Lm       Ls      dIbus1:C (t)/dt

                                       Ibus1:A (t) + Ibus2:A (t) = 0
                                       Ibus1:B (t) + Ibus2:B (t) = 0
                                       Ibus1:C (t) + Ibus2:C (t) = 0
<!-- p.15 -->

where:
                                       Rrea · R0toR1 + 2 · Rrea
                                  Rs =
                                                   3
                                       Rrea · R0toR1 − Rrea
                                 Rm =
                                                 3
                                       Lrea · L0toL1 + 2 · Lrea
                                  Ls =
                                                   3
                                       Lrea · L0toL1 − Lrea
                                 Lm =
                                                 3

The positive sequence resistance Rrea can be controlled via input signal Rin with Rrea = Rin.
See also appendix B table B.2.

#### 5.0.2 AC-Model without Saturation and variable reactance/resistance input signals (Xin and Rin)

The positive sequence inductance Lrea and resistance Rrea can be controlled via input signals
when the option Variable inductance/reactance via input signals (see EMT page) is enabled:

                                                    Xin
                                         Lrea =
                                                2 · π · fnom
                                         Rrea = Rin

See also appendix B table B.4.

The self and mutual inductances and resistances are then:
                                       Rrea · R0toR1 + 2 · Rrea
                                  Rs =
                                                   3
                                       Rrea · R0toR1 − Rrea
                                 Rm =
                                                 3
                                       Lrea · L0toL1 + 2 · Lrea
                                  Ls =
                                                   3
                                       Lrea · L0toL1 − Lrea
                                 Lm =
                                                 3

In addition the derivative of the reactance input signal must be considered, so the self and
mutual resistance term are adapted by the corresponding derivatives of the self and mutual
inductance:

                                         Rs′ = Rs + dLs /dt
                                        ′
                                       Rm = Rm + dLm /dt

                                                                                               
  Ubus1:A (t) − Ubus2:A (t)     Rs′    ′
                                      Rm     ′
                                            Rm        Ibus1:A (t)     Ls   Lm   Lm      dIbus1:A (t)/dt
                              ′
Ubus1:B (t) − Ubus2:B (t) = Rm     Rs′    ′  · Ibus1:B (t) + Lm         Lm  · dIbus1:B (t)/dt
                                                                                                  
                                            Rm                             Ls
                                 ′     ′
  Ubus1:C (t) − Ubus2:C (t)    Rm     Rm    Rs′       Ibus1:C (t)    Lm    Lm   Ls      dIbus1:C (t)/dt
<!-- p.16 -->

#### 5.0.3 AC-Model without Saturation and variable phase wise inductance/resistance input signals (Lin_A,Lin_B,Lin_C and Rin_A,Rin_B,Rin_C)

The phase wise inductance and resistance can be controlled via the input signals Rin A, Rin B,
Rin C and Lin A, Lin B, Lin C when the option Variable inductance/reactance via input sig-
nals (see EMT page) is enabled and the positive sequence input signals Xin and Rin are not
connected. Further the R0toR1 and X0toX1 ratios must be equal one. See also appendix B
table B.4.

                                                                                       
  Ubus1:A (t) − Ubus2:A (t)     Rin A + dLin A/dt     Ibus1:A (t)     Lin A     dIbus1:A (t)/dt
Ubus1:B (t) − Ubus2:B (t) = Rin B + dLin B/dt · Ibus1:B (t) + Lin B  · dIbus1:B (t)/dt
                                                                                       

  Ubus1:C (t) − Ubus2:C (t)     Rin C + dLin C/dt     Ibus1:C (t)     Lin C     dIbus1:C (t)/dt

#### 5.0.4 AC-Model with Saturation

The saturation of the reactance can be simulated in the EMT model.

The model supports the following options:

     • Linear: no saturation considered
     • Two slope: the saturation curve is approximated by a two linear slopes
     • Polynomial: the saturation curve is approximated by a polynom of user-defined order. The
       polynom fits asymptotically into the piecewise linear definition.
     • Current/Flux peak values: the user inputs current-flux peak values as a sequence of points
       and selects among a piecewise-linear or spline interpolation.
     • Current/Voltage RMS values: the user inputs current-voltage RMS values as a sequence
       of points. Piecewise-linear interpolation is always used.

Linear
  The input parameters are listed in Table 5.1.

    Parameter              Description                                Unit            Symbol
    xreapu                 Magnetizing reactance for unsaturated      p.u.            lunsat
                           conditions.
                           In p.u. values, the linear reactance is
                           equal to the reciprocal of the
                           magnetizing current (reactive part of
                           the exciting current).

                           Table 5.1: Basic data of the linear characteristic

No saturation is considered. In this case, the current is proportional to the flux:

                                                     ψM
                                             iM =
                                                    lunsat
<!-- p.17 -->

Where:

      • iM is the magnetizing current in p.u.
      • ψM is the magnetizing flux in p.u.

The p.u. values used for the definition of the saturation characteristic of the positive sequence
model are referred to the same base quantities mentioned in 5.0.4.

Two slope
  Figure 5.1 shows the magnetizing current-flux curves for the two slope and polynomial char-
acteristics. The input parameters of the two slope saturation characteristic are listed in Table
5.2.

                       Figure 5.1: Two slope and polynomial saturation curves

    Parameter              Description                               Unit             Symbol
    psi0                   Knee-point Flux of asymptotic             p.u.             ψknee
                           piece-wise linear characteristic.
                           Typical value around 1.1 to 1.2 times
                           the rated flux.
    xreapu                 Magnetizing reactance for unsaturated     p.u.             lunsat
                           conditions.
                           In p.u. values, the linear reactance is
                           equal to the reciprocal of the
                           magnetizing current (reactive part of
                           the exciting current).
    xmair                  Magnetizing reactance for saturated       p.u.             lsat
                           conditions.

                   Table 5.2: Basic data of the two-slope saturation characteristic
<!-- p.18 -->

In the case of the two slope curve, the series reactor saturation is approximated by two linear
slopes, which are separated by the value of the knee flux. The first slope is given by the linear
reactance, while the second is given by the saturated reactance. The saturated reactance value
is fairly low compared with the unsaturated reactance.

                            ψM
                    iM =                                             for ψM ≤ ψknee
                          lunsat
                           1
                    iM =       (ψM − ψknee ) + iknee                 for ψM > ψknee
                          lsat
                          ψknee
                  iknee =
                          lunsat

Where

      • iM is the magnetizing current in p.u.
      • ψM is the magnetizing flux in p.u.

The p.u. values used for the definition of the saturation characteristic of the positive sequence
model are referred to the same base quantities mentioned in 5.0.4.

Polynomial
  Figure 5.1 shows the magnetizing current-flux curves for the polynomial characteristic. The
input parameters are listed in Table 5.3.

    Parameter              Description                                Unit            Symbol
    psi0                   Knee-point Flux of asymptotic              p.u.            ψknee
                           piece-wise linear characteristic.
                           Typical value around 1.1 to 1.2 times
                           the rated flux.
    xreapu                 Magnetizing reactance for unsaturated      p.u.            lunsat
                           conditions.
                           In p.u. values, the linear reactance is
                           equal to the reciprocal of the
                           magnetizing current (reactive part of
                           the exciting current).
    xmair                  Magnetizing reactance for saturated        p.u.            lsat
                           conditions.
    ksat                   Saturation exponent of polynomial          -               ksat
                           representation. Typical values are
                           9,13,15. The higher the exponent the
                           sharper the saturation curve.

                  Table 5.3: Basic data of the polynomial saturation characteristic

In the polynomial type, the saturation is also represented by two linear slopes, but smoothed by
a polynomial function, in which the higher the exponent is, the sharper the saturation becomes.
<!-- p.19 -->

                                        (                ksat )
                            ψM                       ψM
                    iM =            ·       1+                      for ψM ≤ ψsat
                           lunsat                    ψ0
                           1
                    iM =       (ψM − ψsat ) + iknee                 for ψM > ψsat
                          lsat
                          ksat + 1
                   ψsat =          · ψknee
                            ksat
                          ψknee
                  iknee =
                          lunsat

Where

    • iM is the magnetizing current in p.u.
    • ψM is the magnetizing flux in p.u.
    • ψ0 is a parameter automatically calculated, so that the polynomial characteristic fits the
      saturated reactance in full saturation and transits steadily into the piece-wise linear char-
      acteristic at the knee flux point, in p.u.

This polynomial characteristic is always inside the corresponding linear representation. In full
saturation the polynomial characteristic is extended linearly. Compared to the two-slope curve,
it does not contain a singular point at the knee flux and therefore its derivative (magnetizing
voltage) is continuously defined.

The p.u. values used for the definition of the saturation characteristic of the positive sequence
model are referred to the same base quantities mentioned in 5.0.4.

Current/Flux peak values
  The user defines the saturation curve in terms of measured current-flux values and select
between a piecewise linear or spline interpolation.

The current-flux values in the table are peak values in p.u.

The p.u. values used for the definition of the saturation characteristic of the positive sequence
model are referred to the same base quantities mentioned in 5.0.4.

Current/Voltage RMS values
  The saturation curve can also be defined in terms of measured current-voltage RMS values.
With this option the user does not have to convert the RMS current values to peak values, as
required in the previous option. The conversion to peak current values is handled internally in
PowerFactory and a current-voltage peak values table is then used in the simulation.

The user can also specify a value for the final slope of the converted current-voltage peak
values used in the simulation, by defining the saturated reactance. If the final slope is not
defined, this is assumed to be equal to the slope of the last segment of the curve. Since the
conversion between RMS and peak current values is non-linear, the slope of the last segment
of the current-voltage (converted to peak values) curve is generally not known. The final slope
defined by the saturated reactance is not considered if higher than the slope of the last segment
of the current-voltage (converted to peak values) curve.

The current-voltage in the table are entered by the user as RMS values in p.u.
<!-- p.20 -->

Base Quantities
  The p.u. values used for the definition of the saturation characteristic of the positive sequence
model are referred to the following bases quantities:

    • Ubase in kV is the Rated Voltage of the series reactor
         – for 3-phase reactor Ubase = ucn
                                                   √
         – for AC single phase reactor Ubase = ucn/ 3
         – for AC/BI single phase reactor Ubase = ucn/2
    • Sbase is the Rated Power of the series reactor (Sn) in MVA
    • Ibase in A:
                                         √    Sbase
         – for 3-phase reactor Ibase =       2· √      · 1000
                                             3 · Ubase
                                                            √
                                               √ Sbase · 3
         – for AC single phase reactor Ibase = 2 ·               · 1000
                                                       Ubase
                                                    √ Sbase · 2
         – for AC/BI single phase reactor Ibase = 2 ·               · 1000
                                                           Ubase
    • Ψbase in V·s:
                                                 √
                                         √Ubase / 3
        – for 3-phase reactor Ψbase = 2 ·           · 1000
                                             2πf
                                              √ Ubase
        – for AC single phase reactor Ψbase = 2 ·        · 1000
                                                   2πf
                                                  √ Ubase
        – for AC/BI single phase reactor Ψbase = 2 ·          · 1000
                                                        2πf
                           2 
                           Ubase     1
    • Lbase in H: Lbase =         ·
                           Sbase    2πf

Ignoring the Saturation
  The saturation is ignored when any of the following conditions are met:

    • The reactance xrea is zero
    • It is a DC reactor
    • The option Variable inductance/reactance via input signals is enabled

Considerations for 3-Limb Core
  For a 3-limb core, the zero sequence flux follows a path in the air and the corresponding
reactance does not saturate. Therefore, the per-phase flux values to consider for saturation are
calculated solely from the α − β flux components (ψ0 is ignored in the transformation):

                                                               
                                         1         √0     1     
                                ψM :A                             ψα
                                       − 1           3
                                                            
                                                            1 × 
                                                             
                              ψM :B  = 
                                                                     
                                          2          2
                                                      √          ψβ 
                                          1            3
                                ψM :C                               0
                                                             
                                          −         −       1
                                            2          2
<!-- p.21 -->

To the phase currents calculated given the above fluxes, a zero-sequence current component is
added, given in p.u. by:

                                                         ψ0
                                     i0 =
                                             2πf · lrea,unsat · X0toX1

Considerations for 5-Limb Core
  For a 5-limb core, the zero sequence flux follows the same path in the iron core as the positive
sequence. Therefore, it is assumed that positive and zero sequence reactances saturate in the
same way. The per-phase per unit flux values are calculated from the α − β flux components:

                                                                   
                                            1          √0     1     
                                   ψM :A    
                                               1           3      ψd 
                                                                 
                                             −                  1 × ψq 
                                            
                                 ψM :B  = 
                                        
                                             2           2
                                                          √      
                                             1             3
                                   ψM :C                              ψ0
                                                                 
                                             −          −       1
                                               2           2

The zero-sequence current in p.u. is given by:

                                                    i0 = 0

Equations
  The magnetizing currents in p.u. are calculated according to the type of saturation selected:

                                             iM :A (t) = f (ψM :A )
                                             iM :B (t) = f (ψM :B )
                                             iM :C (t) = f (ψM :C )

The equations for voltage and current per phase in actual values are given by:

                                Ibus1:A (t) = (iM :A + i0 ) · Ibase
                                Ibus1:B (t) = (iM :B + i0 ) · Ibase
                                Ibus1:C (t) = (iM :C + i0 ) · Ibase
                                                                     1    d(Ψbus1:A (t))
                 Ubus1:A (t) − Ubus2:A (t) = Rrea:r · Ibus1:A (t) +     ·
                                                                    2πf        dt
                                                                     1    d(Ψbus1:B (t))
                 Ubus1:B (t) − Ubus2:B (t) = Rrea:s · Ibus1:B (t) +     ·
                                                                    2πf        dt
                                                                     1    d(Ψbus1:C (t))
                 Ubus1:C (t) − Ubus2:C (t) = Rrea:t · Ibus1:C (t) +     ·
                                                                    2πf        dt
                  Ibus1:A (t) + Ibus2:A (t) = 0
                  Ibus1:B (t) + Ibus2:B (t) = 0
                   Ibus1:C (t) + Ibus2:C (t) = 0
<!-- p.22 -->

The resistance for phase a,b,c can be controlled by the input signal Rin.

                                                 Rrea:r = Rin
                                                 Rrea:s = Rin
                                                  Rrea:t = Rin

See table B.2.

Hysteresis
   Hysteresis can also be modelled whenever saturation is modelled. Please, refer to the three-
phase 2-winding transformer model technical reference for further details related to modelling
of hysteresis.

#### 5.0.5 DC-Model

The series reactor is modelled by the differential equation of a resistance in series with an
inductance:

                                                                           d(Ibus1 (t))
                       Ubus1 (t) − Ubus2 (t) = Rrea · Ibus1 (t) + Lrea ·
                                                                               dt
                           Ibus1 (t) + Ibus2 (t) = 0

The resistance Rrea can be controlled via input signal Rin with Rrea = Rin. See table B.6.

When the option Variable inductance/reactance via input signals (see RMS and EMT page) is
enabled also the inductance can be controlled via input signal Lin with Lrea = Lin. See table
B.7.

## 6 Harmonics/Power Quality Model

Frequency-dependent characteristics may be defined for the following parameters (parameter
names follow in parentheses): R (rrea) and L (lrea), R0 and L0.

If the characteristic for the zero sequence parameter R0 is not defined, the parameter is consid-
ered equal to the corresponding positive sequence parameter R (as defined through its charac-
teristic) times R0toR1 parameter.

If the characteristic for the zero sequence parameter L0 is not defined, the parameter is consid-
ered equal to the corresponding positive sequence parameter L (as defined through its charac-
teristic) times X0toX1 parameter.

Note: For absolute characteristics, the values defined in the element (not in the characteristic)
will be used at the fundamental frequency.

where

                                            Rrea = f (rrea, ωn · h)
                                            Xrea = f (lrea, ωn · h)
<!-- p.23 -->

where ωn is the nominal fundamental frequency of the corresponding grid and h is the harmonic
order.

and

                           Ubus1 − Ubus2 = Ibus1 · (Rrea + j · Xrea)
                            Ibus1 + Ibus2 = 0
<!-- p.24 -->

## A Parameter Definitions

                           Parameter   Description                      Unit
                           loc name    Name
                           outserv     Out of Service
                           ucn         Rated voltage                    kV
                           Sn          Rated power                      MVA
                           Curn        Rated current                    kA
                           pRating     Thermal rating
                           systp       System type
                           nphases     Phases
                           uk          Short-circuit voltage            %
                           Zd          Absolute impedance               Ω
                           lrea        Inductance                       mH
                           xrea        Reactance                        Ω
                           Pcu         Copper losses                    kW
                           ukr         Short-circuit voltage            %
                           rrea        Resistance                       Ω
                           maxLoad     Thermal load limit               %
                           iAstabint   A-stable integration algorithm
                           psi0        Knee flux                        p.u.
                           xmair       Saturated reactance              p.u.
                           ksat        Saturation exponent
                           satcur      Current (peak)                   p.u.
                           satflux     Flux (peak)                      p.u.
                           iInterPol   Interpolation
                           smoothfac   Smoothing factor                 %
                           Inom        Rated current                    kA
                           xreapu      Linear reactance                 p.u.

                                Table A.1: Series Reactor Parameters
<!-- p.25 -->

## B Signal Definitions

### B.1 AC-Model

#### B.1.1 RMS simulation

                           Variable Unit I/O Description
                           Rin         Ω     IN    Resistance (Input)
                           Xin         Ω     IN    Reactance (Input)
               Table B.1: Signals for RMS simulation, 3 phase and 1 phase model

#### B.1.2 EMT simulation

For a model with saturation or the option Variable inductance/reactance via input signals is
disabled:

                         Variable Unit I/O            Description
                         psil d       p.u.  STATE Flux, d-axis
                         psil q       p.u.  STATE Flux, q-axis
                         psil 0       p.u.  STATE Flux, 0-Sequence
                         Rin          Ω     IN        Resistance (Input)
              Table B.2: Signals for EMT simulation, 3 phase model with saturation

                         Variable Unit I/O            Description
                         psi          p.u.  STATE Flux
                         Rin          Ω     IN        Resistance (Input)
              Table B.3: Signals for EMT simulation, 1 phase model with saturation

When option Variable inductance/reactance via input signals is enabled:

                           Variable Unit I/O Description
                           Rin        Ω        IN  Resistance (Input)
                           Xin        Ω        IN  Reactance (Input)
                           Rin A      Ω        IN  Resistance (Input), A
                           Rin B      Ω        IN  Resistance (Input), B
                           Rin C      Ω        IN  Resistance (Input), C
                           Lin A      H        IN  Inductance (Input), A
                           Lin B      H        IN  Inductance (Input), B
                           Lin C      H        IN  Inductance (Input), C
                       Table B.4: Signals for EMT simulation, 3 phase model
<!-- p.26 -->

                            Variable Unit I/O Description
                            Rin         Ω        IN  Resistance (Input)
                            Xin         Ω        IN  Reactance (Input)
                            Lin         H        IN  Inductance (Input)
                    Table B.5: Input signals for EMT simulation, 1 phase model

### B.2 DC-Model

When option Variable inductance/reactance via input signals is disabled (see RMS and EMT
page):

                            Variable Unit I/O Description
                            Rin       Ω       IN    Resistance (Input)
    Table B.6: Signals for EMT simulation, without variable inductance/reactance input signal

When option Variable inductance/reactance via input signals is enabled (see RMS and EMT
page):

                            Variable Unit I/O Description
                            Rin       Ω       IN    Resistance (Input)
                            Lin       H       IN    Inductance (Input)
      Table B.7: Signals for EMT simulation, with variable inductance/reactance input signal
