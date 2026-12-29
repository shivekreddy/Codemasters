# PowerFactory 2025 Technical Reference: Synchronous Machine (ElmSym, TypSym)

Source: `TechRef_SynchronousMachine.pdf`, DIgSILENT PowerFactory 2025, 97 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.8)
- 2 Load Flow Analysis (p.9)
  - 2.1 Reactive Power/Voltage Control (p.9)
    - 2.1.1 Const. V (p.9)
    - 2.1.2 Voltage Q-Droop control (p.10)
    - 2.1.3 Voltage Iq-Droop (p.11)
    - 2.1.4 Const. Q (p.13)
    - 2.1.5 Q(P)-Characteristic (p.13)
    - 2.1.6 Const. cosphi (p.14)
  - 2.2 Reactive Power Limits (p.14)
    - 2.2.1 Fixed reactive power limits (p.15)
    - 2.2.2 Capability Curve (p.15)
  - 2.3 Active Power Control and Balancing (p.16)
    - 2.3.1 Fixed Active Power (p.16)
    - 2.3.2 Reference Machine (p.16)
    - 2.3.3 Primary Frequency Bias (p.17)
    - 2.3.4 External Secondary Controller (p.18)
    - 2.3.5 Inertial Power Flow (p.18)
    - 2.3.6 Active Power: Operational Limits, Ratings (p.18)
  - 2.4 Wind Speed Input for Wind Generators (p.19)
  - 2.5 Spinning if circuit breaker is open (p.19)
  - 2.6 Permanent magnet synchronous machine Load Flow model (p.20)
- 3 Short-Circuit Analysis (p.21)
  - 3.1 Calculation of transient and subtransient reactances (p.21)
  - 3.2 Short-Circuit According to IEC 60909 or VDE 102/103 (p.21)
  - 3.3 Complete Short Circuit Method (p.22)
    - 3.3.1 Single phase machine model (p.23)
  - 3.4 ANSI-C37 Short-Circuit (p.23)
  - 3.5 IEC 61363 Short-Circuit (p.23)
- 4 Optimal Power Flow (p.25)
  - 4.1 OPF Controls (p.25)
  - 4.2 Constraints: Active / Reactive Power Limits (p.25)
  - 4.3 Operating Cost (p.25)
- 5 Harmonic Analysis (p.26)
  - 5.1 Frequency dependency (p.26)
  - 5.2 Impedance calculation (p.27)
    - 5.2.1 Calculation using standard parameters (p.27)
    - 5.2.2 Calculation using frequency transfer functions (operational inductances) (p.27)
    - 5.2.3 Impedance calculation for the single-phase model (p.29)
    - 5.2.4 Flicker (p.30)
- 6 RMS/EMT Simulation (p.31)
  - 6.1 PowerFactory Standard Model (p.31)
    - 6.1.1 Input Parameters (p.32)
    - 6.1.2 Equations for the standard model in PowerFactory (p.35)
    - 6.1.3 Rotor angle definitions (p.44)
    - 6.1.4 Saturation (p.46)
    - 6.1.5 Excitation system interfacing (p.51)
    - 6.1.6 Delta Speed Input Signal (p.52)
    - 6.1.7 Integrated AVR for Motor Starting (p.53)
    - 6.1.8 Inputs/Outputs/State Variables of the Dynamic Model (p.54)
  - 6.2 GENQEC model (p.57)
    - 6.2.1 Input parameters and conversion (p.57)
    - 6.2.2 Model equations (p.59)
    - 6.2.3 Saturation (p.61)
    - 6.2.4 Excitation system interfacing (p.61)
    - 6.2.5 Integrated AVR for Motor Starting (p.62)
    - 6.2.6 Inputs/Outputs/State Variables of the Dynamic Model (p.62)
  - 6.3 Model 3.3 (p.64)
    - 6.3.1 Input parameters and conversion (p.64)
    - 6.3.2 Model equations (p.65)
    - 6.3.3 Saturation (p.68)
    - 6.3.4 Excitation system interfacing (p.68)
    - 6.3.5 Integrated AVR for Motor Starting (p.68)
    - 6.3.6 Inputs/Outputs/State Variables of the Dynamic Model (p.69)
  - 6.4 Permanent magnet model (p.71)
    - 6.4.1 Equations for the RMS model (p.71)
    - 6.4.2 Equations for the EMT model (p.71)
    - 6.4.3 Inputs/Outputs/State Variables of the Dynamic Model (p.72)
  - 6.5 Classical Model (p.74)
    - 6.5.1 Equations for the RMS model (p.74)
    - 6.5.2 Equations for the EMT model (p.75)
    - 6.5.3 Integrated AVR for Motor Starting (p.75)
    - 6.5.4 Inputs/Outputs/State Variables of the Dynamic Model (p.75)
  - 6.6 Asynchronous starting model (p.78)
    - 6.6.1 Input parameters (p.79)
    - 6.6.2 Model equations (p.79)
    - 6.6.3 Integrated AVR for Motor Starting (p.83)
    - 6.6.4 Inputs/Outputs/State Variables of the Dynamic Model (p.83)
  - 6.7 Single-phase model (p.86)
    - 6.7.1 Input Parameters (p.86)
    - 6.7.2 Model equations (p.86)
    - 6.7.3 Saturation (p.89)
    - 6.7.4 Excitation system interfacing (p.89)
    - 6.7.5 Inputs/Outputs/State Variables of the Dynamic Model (p.89)
- 7 References (p.91)
- Appendices (p.92)
- A Base values for single- and three-phase machines (p.92)
- B Additional calculation parameters (RMS/EMT simulation) (p.93)

---
<!-- p.8 -->

## 1 General Description

This document describes the PowerFactory synchronous machine models, as used for the var-
ious steady-state and dynamic power system analysis functions in PowerFactory.
<!-- p.9 -->

## 2 Load Flow Analysis

In the Load Flow Analysis we distinguish between a model where the reactive power can be
controlled and a model where the reactive power is a function of the active power. The first
model is described in the following subsections. The latter model is used to represent the
permanent magnet synchronous machine model and is described in subsection 2.6.

Typically, in load flow calculations, the controlled operation of a synchronous generator is mod-
elled. Figure 2.1 shows the basic concept of a controlled synchronous machine modelled for
load flow analysis.

                 Figure 2.1: Basic concept of a controlled synchronous machine

### 2.1 Reactive Power/Voltage Control

The PowerFactory model of the synchronous machine, offers the following options for defining
the Local Controller:

    • Const. V
    • Voltage Q-Droop
    • Voltage Iq-Droop
    • Const. Q
    • Q(P)-Characteristic
    • Const. cosphi

#### 2.1.1 Const. V

The Local Controller defined as “Const. V” is typically used for large synchronous generators at
large power stations which operate in voltage control mode (“PV” mode).

When enabling this option, the generator will control the voltage directly at its terminals. As
basis for the controlled p.u. value, the voltage of the connected terminal is used. For more
complex control schemes, i.e. controlling the voltage at a remote bus bar or controlling the
<!-- p.10 -->

voltage at one bus bar using more than one generator, a Station Controller model needs to be
defined.

In this case, the Station Controller adds an offset to the reactive power operating point specified
in the synchronous generator element:

                                       Q = Q0 + K · ∆QSCO                                       (1)

For more details about the Station Controller, refer to the Technical Reference of the Station
Controller.

#### 2.1.2 Voltage Q-Droop control

Figure 2.2 describe the voltage control and droop function.

The droop control corresponds to a proportional control. This means the amount of reactive
power is calculated in proportion to the deviation from the voltage set-point entered in the ele-
ment. The droop control can be used if several voltage controlling machines are placed close
together.

                                       dusetpoint

                                           +       dudroop              Q
                         usetpoint     +                     Qdroop
                                           -
                                               u
                               Figure 2.2: Voltage Q-Droop Control

When set to voltage q-droop control, a droop value can be entered. The voltage at the local
busbar is then controlled according to the equations below. The equation is shown graphically
in Figure 2.3. When the load option Consider reactive power limits is enabled, the voltage limits
uspmax and uspmin are considered.

It can be inferred that a droop value of 1% and a voltage deviation of 0.01 p.u. result in an
additional reactive power of 100% of the rated apparent power of the generator. Similarly, a
droop value of 2% and the same voltage deviation of 0.01 p.u. result in an additional reactive
power of 50% of the rated apparent power of the generator.

                          u′ = usetpoint + dusetpoint − ∆udroop                                 (2)
                               
                                                ′
                               uspmax if u > uspmax
                               
                          u = uspmin if u′ < uspmin                                             (3)
                                ′
                                            if u′ >= uspmin & us <= uspmax
                               
                                 u
                               Q − Qsetpoint
                    ∆udroop =                                                                   (4)
                                   Qdroop
                               Sr · 100
                      Qdroop =                                                                  (5)
                               ddroop

where:
<!-- p.11 -->

    • u is the actual voltage value at the terminal

    • usetpoint is the specified voltage setpoint
    • uspmax , uspmin is the max. and min. voltage setpoint
    • ∆udroop is the voltage deviation

    • dusetpoint is the voltage signal coming from the station controller, when the station con-
      troller is set to Voltage Setpoint Adaptation method, otherwise is zero by default. Please
      consult the Technical Reference of the Station Controller
    • Q is the actual reactive power output
    • Qsetpoint is the specified dispatch reactive power

    • Qdroop is the additional reactive power for the specified voltage droop
    • Sr is the rated apparent power
    • ddroop is the voltage droop value specified in percentage

                               Figure 2.3: Voltage Q-Droop Control

#### 2.1.3 Voltage Iq-Droop

The block diagram for this option is shown in Figure 2.4. When the load option Consider reactive
power limits is enabled, the voltage limits uspmax and uspmin are considered.

The Voltage Iq-Droop control corresponds to a reactive current controller, in which the reactive
current is calculated in proportion to the deviation from the voltage set point entered in the
element.

                                       dusetpoint

                                           +       dudroop             Iq
                         usetpoint     +                     Kdroop
                                           -
                                               u
                               Figure 2.4: Voltage Iq-Droop Control
<!-- p.12 -->

The voltage reactive current droop in p.u. is based on the rated active current of the machine
and calculated as follows:

                           u′ = usetpoint + dusetpoint − ∆udroop                             (6)
                                
                                                 ′
                                uspmax if u > uspmax
                                
                                                 ′
                           u = uspmin if u < uspmin                                          (7)
                                 ′
                                             if u′ >= uspmin & us <= uspmax
                                
                                  u
                               Iq − Iqsetpoint
                    ∆udroop =                                                                (8)
                                Kdroop · Ipr
                                 100
                      Kdroop =                                                               (9)
                               ddroop

with the reactive current setpoint:

                                                      qgini · ngnum
                                       Iqsetpoint =     √                                  (10)
                                                          3 · Unom

and with the rated active current:

                                               sgn · ngnum · cosn
                                       Ipr =         √                                     (11)
                                                       3 · Ur

Where:

    • u is the actual voltage value at the terminal
    • usetpoint is the specified voltage setpoint
    • uspmax , uspmin is the max. and min. voltage setpoint

    • ∆udroop is the voltage deviation
    • dusetpoint is the voltage signal coming from the station controller, when the station con-
      troller is set to Voltage Setpoint Adaptation method, otherwise is zero by default. Please
      consult the Technical Reference of the Station Controller

    • Iq is the reactive current output of the machine in kA
    • Iqsetpoint is the reactive current setpoint of the machine in kA
    • Kdroop is the gain
    • ddroop is the voltage droop value specified in percentage

    • qgini is the reactive power setpoint in MVA
    • ngnum is the number of parallel machines
    • Unom is the nominal voltage of the corresponding connected busbar in kV
    • Ur is the rated voltage of the machine in kV

    • Ipr is the rated active current in kA
<!-- p.13 -->

    • sgn is the rated apparent power in MVA

    • cosn is the rated power factor

                               Figure 2.5: Voltage Iq-Droop Control

The dispatched reactive current is calculated by using the nominal voltage of the connected
busbar instead of the rated voltage of the machine.

#### 2.1.4 Const. Q

The Local Controller defined as “Const. Q” is typically used for smaller synchronous generators,
like the ones embedded in distribution grids, where the power factor is keep constant (“PQ”
mode). With this type of control, the user can specify the active and reactive power dispatch
of the generator. These parameters can be specificated in different ways, depending on the
selected Input Mode.

The Voltage and Angle boxes are disabled for the “Const. Q” control option. Psum and Qsum will
be controlled in unbalanced load flow.

#### 2.1.5 Q(P)-Characteristic

The Q(P) characteristic is a reactive power control and follows e.g. an user-specified character-
istic as shown in Figure 2.6:
<!-- p.14 -->

                                 Figure 2.6: Q(P)-Characteristic

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine.

Further details regarding using Q(P)-Curve object (IntQpcurve), see Technical Reference of the
Q(P)-Curve

Note: the synchronous generator and condenser are generator oriented, the synchronous mo-
tor is load oriented, so it is recommend to define the Q(P)-Curve correspondingly in generator
or load orientation.
The Q(P)-Curve defines the reactive power for one machine, the reactive power is then multi-
plied accordingly by the number of parallel machines (ngnum) to obtain the total reactive power.
In case if the curve is defined in p.u. the rated apparent power (sgn) of the synchronous machine
type is used to convert the p.u. values into Mvar and MW values.

#### 2.1.6 Const. cosphi

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine, such that the specified power
factor is kept constant.

For most cases, the active power setpoint does not vary during the solution, and therefore this
mode acts as a constant reactive power control (see Section 2.1.4). However, for the cases
where the generator is a slack, or a secondary controller is activated, or the load flow balancing
is based on distributed slack by synchronous generators, then the active power output varies
during the solution and this control mode is employed.

### 2.2 Reactive Power Limits

There are several ways for specifying reactive power limits:

    • Fixed reactive power limits in the element
<!-- p.15 -->

    • Fixed reactive power limits in the type

    • Capability Curve

Generally, reactive power limits are only considered, if the synchronous machine is set to voltage
control (Const.V) and the load flow option Consider reactive power limits is enabled in the Load
Flow Calculation command. If this option is disabled and the specified reactive power limits are
exceeded, PowerFactory generates a warning message but doesn’t apply any actual limit to the
generator’s reactive power output.

In the case that it is difficult to achieve a well balanced load flow state, an additional scaling factor
can be applied to the reactive power limits. This scaling factor is more for “debugging reasons”
and doesn’t have any physical interpretation. The reactive scaling factor is only considered if
the load flow option Consider Reactive Power Limits Scaling Factor is enabled.

#### 2.2.1 Fixed reactive power limits

Fixed reactive power limits can either be specified at Element or Type level of the synchronous
machine. Type limits are used when the option Use Limits Specified in Type is enabled, oth-
erwise, the model takes the Element limits that can either be defined on a p.u.-basis or using
actual units (Mvar).

#### 2.2.2 Capability Curve

The capability curve allows specifying a complete, active power and voltage dependent capa-
bility diagram. User-defined capability diagrams are defined using the object IntQlim, which is
stored in the Operational Library. Refer to the User Manual for more information.

For assigning a capability diagram to a Synchronous Machine Element, the corresponding ref-
erence (pQlim) must be set. If this pointer is assigned, all other attributes relating to reactive
power limits are hidden and the local capability diagram of the Synchronous Machine Element
displays the reactive power limits defined by the Capability Curve object (C) at nominal voltage.

##### 2.2.2.1 Base capability curve

The base capability curve is informational only (not used for limiting of active and reactive power)
and is based on data of the synchronous machine type (TypSym). This P/Q capability curve is
calculated for 1[p.u.] voltage (Figure 2.7) and shows the following limits:

    • Stability limit defined for maximum angle of 70 degrees (a line with a slope of tan(70) start-
      ing at the coordinate [−1/xd ,0] where xd is the synchronous reactance of the machine).
    • Armature current limit shown (part of a unit circle with center at the coordinate [0,0]).

    • Field current limit (part of a circle with center at the coordinate [−1/xd√,0] and radius to
      coordinate [Qn,cosn], where cosn is the rated power factor and Qn = 1 − cosn2 is the
      rated reactive power of the synchronous machine).
<!-- p.16 -->

                 Figure 2.7: Base capability curve of the synchronous machine

### 2.3 Active Power Control and Balancing

#### 2.3.1 Fixed Active Power

Active power will be set to a fixed value if:

    • Option Reference Machine is disabled
    • No External Secondary Controller object is selected

    • No Primary Frequency Bias is defined

Besides these local settings, the corresponding options on the Active Power Control page of
the Load Flow Calculation command either activate or deactivate the influence of Secondary
Controller or Primary Frequency Bias.

#### 2.3.2 Reference Machine

The option Reference Machine has two consequences:

    • Voltage angle at the machine’s terminal is fixed

    • Machine balances active power if the Active Power Control option as Dispatched is se-
      lected and the Balancing option by Reference Machine is enabled, or the Active Power
      Control according to Secondary Control is selected and no Secondary Controller is spec-
      ified in the network.

When more than one machines is marked as reference machine and the machines are in the
same synchronous (separated) area, a warning message will be issued in the output window.
See further details in the user manual, chapter ’Reference Machine Selection’.
<!-- p.17 -->

##### 2.3.2.1 Force voltage angle control (const. phi)

the option can be found at Load Flow page, sub page Advanced, but only available when the
machine is marked as reference machine.

The voltage angle angle control is normally only for the reference machine supported, but can be
also forced by enabling this option. The behaviour of the machine is similar when two external
grid models are configured as bus type SL, so both machine will control the voltage angle of the
corresponding nodes.

The voltage angle can be entered at the Load Flow page, parameter phiini in deg. Via input
signal phiset in rad the angle can be also changed via Quasi-Dynamic Model (ElmQdsl). The
input signal is initialised to:

                                           phiset = phiini · π/180

The voltage angle of the node is then controlled by the following equation:

                                       ̸   u = phiset + phirelref                          (12)

where the attribute phirelref in rad is the relative angle difference between the reference node
and the corresponding machine, including transformer vector group phase shift angles. In case
of the machine is the reference machine, the angle is zero.

#### 2.3.3 Primary Frequency Bias

The primary frequency bias is considered if:

    • Parameter Kpf (in MW/Hz) is >0 and

    • Active Power Control option According to Primary Control is selected

In this case, PowerFactory considers in all isolated grids a common frequency deviation ∆F
and establishes an active power balance through this variable and the primary frequency bias
of the individual generators:
                                    P = P0 + Kpf · ∆F
where:

    • P: Actual active power in MW
    • P0: Active power setpoint in MW
    • Kpf: Primary frequency bias in MW/Hz
    • ∆F : Frequency deviation in Hz

The “Primary Controlled Load Flow” represents that state of a power system following an active
power disturbance, in which the primary governors have settled and the system finds a “quasi
steady-state” before the secondary controlled power plants take over the active power balancing
task.
<!-- p.18 -->

During the “primary frequency controlled” state, there is a deviation from nominal frequency.
The corresponding calculation quantities (signal) for the frequency deviation can be found in the
variable selection dialogue (s : dF in in Hz).

#### 2.3.4 External Secondary Controller

For bringing frequency back to nominal frequency and/or for re-establishing area exchange flows
of an interconnected power system, secondary controlled power plants take over the active
power balancing task from the primary control after a few minutes (typically five minutes).

For simulating the “Secondary Controlled” state, which is an (artificial) steady state following the
settling of the secondary control system:

    • A Power Frequency Controlled has to be specified and assigned to the machine

    • Active Power Control option according to Secondary Control has to be activated.

The actual active power of each generator is the defined by:

                                       P = P0 + K · ∆PSCO                                      (13)

where:

    • P: Actual active power of the machine in MW
    • P0: Active power setpoint in MW

    • K: Participation factor (to be specified in the power-frequency control object)
    • dPsco: Total active power deviation of all units controlled by the respective power fre-
      quency controller.

For more information related to the Power Frequency Controller object, refer to the correspond-
ing Technical Reference Manual.

#### 2.3.5 Inertial Power Flow

During the first seconds following an active power disturbance such as a loss of generation or
load, before the primary control takes over, the active power balance of the system is established
by releasing energy from the rotating masses of all electrical machines.

This situation can be modelled by enabling the Active Power Control option According to In-
ertias. In this case, the variable dF represents an equivalent frequency rate of change and
active power will be balanced according to the inertia of all generators (defined by the Acceler-
ation Time Constant, to be found on the RMS- and EMT-simulation pages of the generator type
TypSym).

#### 2.3.6 Active Power: Operational Limits, Ratings

The active power rating can be entered as a rating factor on basis of the rated active power,
which is calculated by the rated apparent power times the rated power factor (type-level). De-
rating of generators can be considered by entering a rating factor < 1.
<!-- p.19 -->

When considering active power limits in a load flow calculation, PowerFactory makes reference
to the Operational Limits (Min. and Max.).

These limits are considered when:

    • Generator participates in the active power balancing
    • Load Flow option Consider Active Power Limits is selected.

### 2.4 Wind Speed Input for Wind Generators

When the synchronous generator is a wind generator (Category = Wind) an additional option
on the load flow page is available to either enter the active power directly (Active power input)
or alternatively via wind speed (Wind speed input) and a corresponding wind power curve.

The active power in MW is then calculated as follow:

                                        P = f (windspeed)                                   (14)

In case of the wind power curve is defined in p.u., the base value is the rated active power
Pr = sgn · cosn in MW.

where:

    • windspeed is the wind speed in m/s
    • f (windspeed) is the corresponding calculated active power value from the wind power
      curve
    • sgn is the rated apparent power
    • cosn is the rated power factor

The max. active power (P max) is automatically limited by the max. possible active power for
the entered wind speed:

                            P max = M in( f (windspeed) or P maxuc )                        (15)

where P maxuc is the max. active power operational limit.

### 2.5 Spinning if circuit breaker is open

This option decides whether a synchronous machine can be used for driving an island-network.
Typical applications are:

    • Load flow set-up for a dynamic simulation of a synchronisation event.
    • Island around this generator shall form a supplied island-grid when disconnected from the
      main-grid (e.g. during Contingency Analysis).

In case of contingencies that split the system two of more isolated areas, PowerFactory re-
quires at least one synchronous generator with this option being enabled for assuming that the
corresponding island can continue operating after having been islanded. Otherwise, the load
flow calculation will assume a complete black out in the corresponding island (all loads and
generators unsupplied).
<!-- p.20 -->

### 2.6 Permanent magnet synchronous machine Load Flow model

For the permanent magnet only the active power is an input parameter for the Load Flow model
and the reactive power is a function of the defined active power.

For steady-state conditions with sinusoidal balanced voltages u and speed value of 1 p.u., the
current flowing in the machine i is defined as [10] [7]:

                     (1 − K.r) · i0 .r − K.i · i0 .i + ȷ · ((1 + K.r) · i0 .i − K.i · i0 .r)
                i=                                                                             (16)
                                          1 − (K.r)2 − (K.i)2

where:

                                1           (xd − xq ) · e(ȷ·angleEq)
                         K=       ·
                                2 rstr + ȷ · xq + (xd − xq )/2 · e(ȷ·angleEq)
                                                                                               (17)
                                         −u + ψm · e(ȷ·angleEq)
                          i0 =
                               rstr + ȷ · xq + (xd − xq )/2 · e(ȷ·angleEq)

and angleEq is a state variable representing the angle of the q-axis voltage.

As seen above, the input parameters rstr , xd , xq and ψm are used in the Load Flow equations.
For round-rotor machines it is valid that xd = xq and the above current equation gets a simplified
form:

                                            −u + ψm · e(ȷ·angleEq)
                                       i=                                                      (18)
                                                rstr + ȷ · xq
<!-- p.21 -->

## 3 Short-Circuit Analysis

For short-circuit analysis, depending on the considered time phase following a grid fault, syn-
chronous machines are represented by their:

    • Subtransient equivalent
    • Transient equivalent
    • Synchronous equivalent

The distinction of the time dependence is due to the effect of increased stator currents on the
induced currents in the damper windings, rotor mass and field winding. In the case of a fault
near to a generator the stator current can increase so that the resulting magnetic field weakens
the rotor field considerably. In steady state short circuit analysis, this field-weakening effect is
represented by the corresponding equivalent source voltage and reactance. The associated
positive sequence model of a synchronous machine is shown in Figure 3.1. The delayed effect
of the stator field on the excitation and damping field is modelled by using different reactances
depending on the time frame of the calculation.

Figure 3.1: Single-phase equivalent circuit diagrams of a generator for short-circuit current cal-
culations which include the modelling of the field attenuation

### 3.1 Calculation of transient and subtransient reactances

If only equivalent circuit data (please refer to section 6.1.1 for more information on dynamic data
for the synchronous machine) is provided the short circuit impedances are calculated as follows
[11]:
                            xad · (xf d + xrld )
                x′d = xl +
                            xad + xf d + xrld
                                                                                               (19)
                                x1d · xf d · xad + x1d · xrld · xad + xrld · xf d · xad
                x′′d = xl +
                            xad · xf d + xad · x1d + x1d · xf d + x1d · xrld + xrld · xf d
If the parameter xrld is not provided, the equation above becomes much simpler (xrld = 0).
The q-axis subtransient impedance is calculated as above, with using the q-axis instead of the
d-axis parameters.

### 3.2 Short-Circuit According to IEC 60909 or VDE 102/103

The IEC 60909 (equivalent to VDE 102/103) series of standards only calculates the subtransient
time phase. Short circuit currents of longer time phases are assessed based on empirical
methods by multiplying the subtransient fault current with corresponding factors.
<!-- p.22 -->

Figure 3.2 shows the basic IEC 60909 short circuit model of a synchronous machine.

                   Figure 3.2: Short-circuit model for a synchronous machine

When calculating initial symmetrical (sub-transient) short-circuit currents in systems fed directly
from generators without unit transformers, for example in industrial networks or in low-voltage
networks, the following sequence-impedances have to be used:

    • Positive sequence system:
                                              z ′′1 = rstr + ȷx′′d                                (20)

    • Negative sequence system:
                                               z 2 = r2 + ȷx2                                     (21)

      where normally it is assumed that x2 = x′′d . If x′′d and x′′q differ significantly the following
      can be used:
                                                  x′′ + x′′q
                                          x2 = d                                                   (22)
                                                      2
    • Zero sequence system:
                                               z 0 = r0 + ȷx0                                     (23)

For the sub-transient reactance, the saturated value x′′dsat has to be used leading to highest
possible fault currents.

IEC 60909 (VDE 102/103) makes no provision of the pre-fault state. It always considers a volt-
age factor cmax of 1.1 (or 1.05 in LV-networks). Because this approach would lead to overesti-
mated fault currents, the impedance is corrected by a correction factor. For power station units,
the correction factor calculation takes into account the Range of generator voltage Regulation
parameter pG which is located on the Short-Circuit VDE/IEC tab of ElmSym.

All short circuit indices are calculated precisely according to the IEC 60909 (VDE 102/103)
standard.

### 3.3 Complete Short Circuit Method

In the complete short circuit method, the internal voltage source can be initialised by a preceding
load flow calculation.
<!-- p.23 -->

The complete short circuit method calculates subtransient and transient fault currents using
subtransient and transient voltage sources and impedances. The subtransient impedances are
calculated as in section 3.2. The positive sequence transient impedance is calculated as:

                                         z ′1 = rstr + ȷx′d                                  (24)

Based on the calculated subtransient and transient (AC-) currents, PowerFactory derives other
relevant short-circuit indices, such as peak short circuit current, peak-break current, AC-break
current, equivalent thermal short circuit current by applying the relevant methods according to
IEC60909.

#### 3.3.1 Single phase machine model

The single phase machine is supported only by the complete short circuit method.

The transient and subtransient short circuit models for the single-phase machine are also mod-
elled as a single impedance and a voltage source. The transient and sub-transient impedances
used for the transient and sub-transient short circuit calculation are:
                                                          x′′d + x′′q
                                                                     
                                                      ′
                                                     xd +
                                                               2
                                 z ′ = rstr + ȷ ·
                                                           2                               (25)
                                                            ′′    ′′ 
                                                          x d + xq
                                                   
                                                      ′′
                                                     xd +
                                                               2
                                 z ′′ = rstr + ȷ ·
                                                           2

### 3.4 ANSI-C37 Short-Circuit

Besides IEC 60909, PowerFactory supports short circuit calculation according to ANSI C-37.
Similar to short circuit calculations according to IEC 60909, only subtransient fault currents are
actually calculated.

For further details related to ANSI C-37, refer to the original ANSI C-37 standard and corre-
sponding literature.

### 3.5 IEC 61363 Short-Circuit

The IEC 61363 standard describes procedures for calculating short-circuits currents in three-
phase ac radial electrical installations on ships and on mobile and fixed offshore units.

The calculation of the short-circuit current for a synchronous machine is based on evaluating
the envelope of the maximum values of the machine’s actual time-dependent short-circuit cur-
rent. The resulting envelope is a function of the basic machine parameters (power, impedance,
etc.) and the active voltages behind the machine’s subtransient, transient and steady-state
impedance. The impedance is dependent upon the machine operating conditions immediately
prior to the occurrence of the short-circuit condition.

When calculating the short-circuit current, only the highest values of the current are considered.
The highest values vary as a function of time along the top envelope of the complex time-
dependent function. The current defined by this top envelope is calculated from the equation:
                                            √
                                   iK (t) = 2 · Iac (t) + idc (t)                             (26)
<!-- p.24 -->

The a.c. component Iac (t) is calculated with:
                                                  ′′                        ′
                                 ′′    ′
                     Iac (t) = (Ikd − Ikd ) · e−t/Td + (Ikd
                                                         ′
                                                            − Ikd ) · e−t/Td + Ikd     (27)

The subtransient, transient and steady-state currents are evaluated using equations:
                              ′′
                             Ikd    ′′
                                 = Eq0 /Zd′′ with Z ′′d = (Rstr + ȷXd′′ )              (28)

and:
                               ′
                              Ikd    ′
                                  = Eq0 /Zd′ with Z ′d = (Rstr + ȷXd′ )                (29)

Internal voltages considering terminal voltage and pre-load conditions are calculated using
equations:                                    √
                                     ′′
                                   Eq0  = U 0 / 3 + I 0 · Z ′′d                        (30)

                                                 √
                                        ′
                                       Eq0 = U 0 / 3 + I 0 · Z ′d                      (31)

The d.c. component can be evaluated from equation:
                                   √      ′′
                          Idc (t) = 2 · (Ikd − I0 · sin ϕ0 ) · e−t/Tdc                 (32)
<!-- p.25 -->

## 4 Optimal Power Flow

The Optimal Power Flow (OPF) function in PowerFactory allows the user to calculate optimal
operational conditions, e.g. the minimisation of losses or production costs by adjusting the
active and reactive power dispatch of the generators.

To consider the synchronous machine in the OPF calculation the following options have to be
assigned on the Optimal Power Flow page of the synchronous machine element.

### 4.1 OPF Controls

It is possible to enable and disable the active and reactive power optimisation of the machine.
The active power flag allows the active power dispatch of the machine to be optimised in the
OPF calculation. On the other hand, the reactive power flag allows the voltage reference of the
machine to be adapted according to the OPF optimisation function.

When these options are disabled, the synchronous machine is treated as in a conventional load
flow calculation during the execution of the OPF.

### 4.2 Constraints: Active / Reactive Power Limits

For every machine a minimum and maximum active and reactive power limit can be defined. For
the reactive power limits there is also the possibility to use the limits which are specified in the
synchronous machine type (enable the flag Use limits specified in type) or include a capability
curve (see section 2.2.

The active and reactive power limits will be considered in the OPF if and only if the individual
constraint flag is checked in the synchronous machine element and the corresponding global
flag is enabled in the Optimal Power Flow command.

### 4.3 Operating Cost

The operating costs of the synchronous machine are defined on the Operating Cost The table
Operating Costs specifies the costs ($/h) for the produced active power (MW) of the units. The
representation of the data is shown automatically on the diagram below the table for checking
purposes. The cost curve of a synchronous machine is calculated as the interpolation of the
predefined cost points.
<!-- p.26 -->

## 5 Harmonic Analysis

For frequency sweep calculation the synchronous machine is represented by an Impedance
model. For harmonic load flow calculation, two additional models are available: Thevenin Equiv-
alent and Ideal Voltage Source. The harmonic voltages given in the harmonic voltage source
object are referred to the rated voltage of the synchronous machine.

The equivalent circuits of Impedance and the Thevenin Equivalent model for harmonics are
shown in Figures 5.1 and 5.2 (using absolute values).

      U
                        Figure 5.1: Harmonic load flow impedance model

                   Figure 5.2: Harmonic load flow thevenin equivalent model

### 5.1 Frequency dependency

The input parameters for the reactances in the model are valid at the fundamental frequency.
Therefore, the per-unit values of the inductances and reactances are equivalent for frequency f
equal to the base frequency fbase = fnom :
                    ω     L         Ω     2·π·f       L              Ω     f
              x=        ·             =             ·                  =      · l = l p.u.         (33)
                   ωbase Lbase      Ω   2 · π · fnom Lbase           Ω   fnom

The impedances in the harmonic analysis functions have frequency-dependent reactances due
to the change in frequency in the term ωnom · L. In addition, it is possible to consider the
frequency dependency of the inductances l(f ) and resistances r(f ):
                                                           f
                z(f ) = r(f ) + ȷ · x(f ) = r(f ) + ȷ ·          · l(f ) = r(f ) + ȷ · h · l(f )   (34)
                                                          fnom
where h = f /fnom is the harmonic order.
This frequency dependency of the inductances l(f ) and resistances r(f ) can be modelled using
characteristics.
Several types of characteristics can be applied to the resistances and reactances, as shown on
the Harmonics/Power Quality page of the synchronous machine type (TypSym) dialog:

    • Frequency Polynomial Characteristic (ChaPol)
<!-- p.27 -->

    • Vector Characteristic (ChaVec)

    • Matrix Characteristic (ChaMat)

For example, when using the vector characteristic, values for the resistance can be entered
for predefined frequencies (defined through a frequency scale). When using the frequency
polynomial characteristic, the stator resistance can be made frequency dependent using the
parameters a and b according to the functions:
                                                                                
                                                                               b
                     rstr (f ) = rstr · k(f ) = rstr · (1 − a) + a · (f /fnom )
                                                                                     (35)
                                                                               b
                     rstr (f ) = rstr · k(f ) = rstr · 1 + a · ((f /fnom ) − 1)

### 5.2 Impedance calculation

There are two methods available to calculate the impedance:

    • Using standard parameters

    • Using frequency transfer functions

#### 5.2.1 Calculation using standard parameters

In the presence of harmonic currents, the average inductance is approximated by:

                                                    l′′ + lq′′
                                              l′′ = d                                              (36)
                                                        2

If a characteristic is applied to l′′ , then the resulting value is l′′ (f ). The sequence and grounding
impedance are then calculated as:

                                    z1 (f ) = rstr (f ) + ȷ · h · l′′ (f )
                                    z2 (f ) = r2 (f ) + ȷ · h · l2 (f )
                                                                                                   (37)
                                    z0 (f ) = r0 (f ) + ȷ · h · l0 (f )
                                    ze (f ) = re + ȷ · h · le

where the internal grounding impedance per-unit values are calculated as (resy + ȷ · xesy )/zb =
re + ȷ · xe using the base impedance zb = ugn2 /sgn (ugn is the rated voltage of the machine
and sgn is the rated apparent power).

#### 5.2.2 Calculation using frequency transfer functions (operational inductances)

If the option Use frequency transfer functions is enabled, the harmonic inductance is calculated
using the input parameters provided on the RMS/EMT tabs of the TypSym dialog. Because of
the accurate representation around nominal frequency, this model can increase the accuracy
of sub-synchronous resonance studies based on frequency domain analysis. The effect of
the transient and synchronous reactance is visible only in a very narrow band around nominal
frequency (Figure 5.3).
<!-- p.28 -->

Figure 5.3: Frequency domain representation of synchronous machine using the option Use
frequency transfer functions

The positive and negative sequence impedances are calculated using the operational induc-
tances for the d and q axes as shown in Equation 38 (where s is the Laplace operator).

                                               (1 + s · t′d ) · (1 + s · t′′d )
                                ld (s) = ld ·
                                              (1 + s · t′d0 ) · (1 + s · t′′d0 )
                                                                                                (38)
                                               (1 + s · t′q ) · (1 + s · t′′q )
                                lq (s) = lq ·
                                              (1 + s · t′q0 ) · (1 + s · t′′q0 )

Equation 38 is valid for the standard round rotor synchronous machine model in PowerFactory.
For the standard salient pole machine model, the parameters t′q and t′q0 are zero and the terms
(1 + s · t′q ) and (1 + s · t′q0 ) are neglected (this is valid for all following equations based on
operational inductances).
Similarly, the operational inductances of the 3.3 model have an additional term in the numerator
and denominator, utilising the sub-subtransient short-circuit and open-loop time constants t′′′   d ,
t′′′
 d0  , t′′′
        q   and t′′′
                 q0  .

This option is not supported for the classical model and the model for asynchronous starting.

The frequency dependent inductances have the form:
                                            (1 + ȷ · ω · t′d ) · (1 + ȷ · ω · t′′d )
                            ld (f ) = ld ·
                                           (1 + ȷ · ω · t′d0 ) · (1 + ȷ · ω · t′′d0 )
                                                                                                (39)
                                            (1 + ȷ · ω · t′q ) · (1 + ȷ · ω · t′′q )
                            lq (f ) = lq ·
                                           (1 + ȷ · ω · t′q0 ) · (1 + ȷ · ω · t′′q0 )
where ω = ωnom · (h − 1) for the positive sequence and ω = ωnom · (−h − 1) for the negative
sequence inductances.
<!-- p.29 -->

The positive and negative sequence impedances are then calculated as:

                                                                ld1 (f ) + lq1 (f )
                                  z1 (f ) = rstr (f ) + ȷ · h ·
                                                                         2                                (40)
                                                                ld2 (f ) + lq2 (f )
                                  z2 (f ) = rstr (f ) + ȷ · h ·
                                                                         2

The zero sequence and grounding impedances are calculated as in Equation 37.

Depending on the input data available for the model, the time constants for the operational
inductances are taken directly or calculated from the input parameters:

    • Short-circuit input data - standard model
        The short-circuit time constants are taken directly from the input data and the open-loop
        time constants for the standard model are calculated as (using standard assumptions):

                                                                    ld
                                                      t′d0 = t′d · ′
                                                                    ld
                                                                     l′
                                                      t′′d0 = t′′d · ′′d
                                                                     ld
                                                                                                          (41)
                                                                    l q
                                                      t′q0 = t′q · ′
                                                                    lq
                                                                     lq′
                                                      t′′q0 = t′′q · ′′
                                                                     lq

        For the salient pole machine, the q-axis time constants are calculated as:

                                                      t′q0 = 0
                                                                     lq                                   (42)
                                                      t′′q0 = t′′q · ′′
                                                                     lq

    • Equivalent circuit parameters input data - standard and 3.3 models
        From the equivalent circuit parameters, the open-loop time constants and dynamic induc-
        tances are calculated according to [13] and [6]. The short-circuit time constants are then
        calculated according to Equation 41 and:
                                                                 ′′′
                                                           ′′′ ld
                                                     t′′′
                                                      d = td0 · ′′
                                                                ld
                                                                                                          (43)
                                                               lq′′′
                                                     t′′′  ′′′
                                                      q = tq0 · ′′
                                                                lq

    • Operational inductances as input data - 3.3 model
        In this case no calculation is possible since the data used in the operational reactances
        is available. The time constants t1d , t2d , t3d , t1q , t2q , t3q are the short-circuit time constants
        and t4d , t5d , t6d , t4q , t5q , t6q are the open-loop time constants.

#### 5.2.3 Impedance calculation for the single-phase model

The impedance for the single-phase machine is calculated similar as for the three phase ma-
chine model (equations 37 or equations 40). Depending on the calculation method we have the
following:
<!-- p.30 -->

    • Using standard parameters

                                         z(f ) = rstr (f ) + ȷ · h · l′′ (f )                 (44)

    • Using frequency transfer functions

                                                    ld1 (f ) + lq1 (f ) ld2 (f ) + lq2 (f )
                                                                       +                      (45)
                        z(f ) = rstr (f ) + ȷ · h ·          2                   2
                                                                       2

#### 5.2.4 Flicker

Independent of the selected Harmonic Model (Thevenin Equivalent, Ideal Voltage Source or
Impedance), the model is considered to be a constant current source in the positive sequence
system.

Note: The different representations of the synchronous machine (as a current source in the
flicker calculation and as a voltage source in harmonics) mean that some calculation results,
such as Pst20 cont, will not be able to be back-calculated from values displayed in the single-
line diagram.
<!-- p.31 -->

## 6 RMS/EMT Simulation

In the following subsections the available synchronous machine models together with the input
and output signals and state variables used for the RMS and EMT simulation are presented. In
the appendix B, the calculation of some additional parameters is presented.

### 6.1 PowerFactory Standard Model

The standard model in PowerFactory is a synchronous machine model implemented according
to [14], [15]. It is essentially using the complete second-order model equivalent circuit diagrams
for the d- and q-axis same as in [8] and [11].

The rotor d-axis is always modelled by two rotor loops representing the excitation (field) winding
and the 1d-damper winding. For the q-axis, PowerFactory supports two models, a salient-pole
rotor machine model having only the 1q-damper winding and a round-rotor machine model with
the 1q- and 2q-damper windings. According to the designation in the IEEE guide [8], these two
models can also be referred to as Model 2.1 and Model 2.2, respectively.

Figures 6.1 to 6.3 show the equivalent circuit diagrams of the standard PowerFactory syn-
chronous machine model, which are represented in a rotor reference system (Park coordinates,
dq-reference frame).

                               Figure 6.1: d-axis equivalent circuit

                        Figure 6.2: q-axis equivalent circuit - salient rotor
<!-- p.32 -->

                          Figure 6.3: q-axis equivalent circuit - round rotor

The equations presented in this section are valid for the round-rotor machine. The equations
for the salient-rotor machine can be obtained by ignoring the 2q-damper winding variables and
equations.

The standard PowerFactory model is written using subtransient variables. An overview of the
basic equations of the synchronous machine together with how the subtransient model is ob-
tained is given in Section 6.1.2.

#### 6.1.1 Input Parameters

The typical parameters available for a synchronous machine are the short-circuit parameters.
They can be entered directly into the standard PowerFactory synchronous machine model (Typ-
Sym) and are listed in Table 6.1.

                 Table 6.1: Standard input parameters of the synchronous machine

    Name in PF     Symbol      Unit      Description
    rstr           rstr        p.u.      Stator resistance
    xl             xl          p.u.      Stator leakage reactance
    xrl            xrld        p.u.      Coupling reactance between field and damper winding
    xrlq           xrlq        p.u.      Coupling reactance between q-axis damper windings
    xd             xd          p.u.      Synchronous reactance d-axis
    xq             xq          p.u.      Synchronous reactance q-axis
    xds            x′d         p.u.      Transient reactance d-axis
    xqs            x′q         p.u.      Transient reactance q-axis
    xdss           x′′d        p.u.      Subtransient reactance d-axis
    xqss           x′′q        p.u.      Subtransient reactance q-axis
    tds            t′d         s         Short-circuit transient time constant d-axis
    tqs            t′q         s         Short-circuit transient time constant q-axis
    tdss           t′′d        s         Short-circuit subtransient time constant d-axis
    tqss           t′′q        s         Short-circuit subtransient time constant q-axis

As shown in Table 6.1, the short-circuit and not the open-loop time constants are used by the
model. If open-loop time constants are selected as input (tdss0 (t′′do ), tqss0 (t′′qo ), tds0 (t′do ) and
tqs0 (t′qo )), the short circuit time constants are automatically calculated during the entering of
the open-loop constants in the synchronous machine type. The calculated values (values used
by the model) can be seen if the input mode is switched to short-circuit time constants. There
are two ways to calculate the short-circuit from the open-loop time constants:

     • Standard procedure (using simplifications)
<!-- p.33 -->

       The conversion in this case is carried out as follows:
                                                            x′′d
                                              t′′d = t′′do ·
                                                            x′d
                                                            x′′q
                                              t′′q = t′′qo · ′
                                                            xq
                                                                                              (46)
                                                           x′
                                              t′d = t′do · d
                                                           xd
                                                             ′
                                                           x q
                                              t′q = t′qo ·
                                                           xq

       In the case of a salient pole machine (the transient reactance x′q and the transient time
       constant t′q in the q-axis are not needed) the subtransient time constant t′′q is calculated
       using xq instead of x′q .
     • Exact procedure
       The exact procedure is based on [4] and requires solution of a quadratic equation which
       is obtained from the following equations:
                                                                 
                                              xd ′          xd xd
                                 tdo + tdo = ′ · td + 1 − ′ + ′′ · t′′d
                                  ′       ′′
                                              xd            xd xd
                                                                                          (47)
                                    ′     ′′  xd ′ ′′
                                   tdo · tdo = ′′ · td · td
                                              xd

       The option Exact conversion of time constants is available in the Advanced tab of the
       synchronous machine type.

                    Table 6.2: Model parameters of the synchronous machine

    Name in PF     Symbol     Unit     Description
    rstr           rstr       p.u.     Stator resistance
    xl             xl         p.u.     Stator leakage reactance
    xrl            xrld       p.u.     Coupling reactance between field and damper winding
    xrlq           xrlq       p.u.     Coupling reactance between q-axis damper windings
    xad            xad        p.u.     Mutual (magnetising) reactance, d-axis
    xaq            xaq        p.u.     Mutual (magnetising) reactance, q-axis
    xf d           xf d       p.u.     Reactance of excitation (field) winding (d-axis)
    x1d            x1d        p.u.     Reactance of 1d-damper winding (d-axis)
    x1q            x1q        p.u.     Reactance of 1q-damper winding (q-axis)
    x2q            x2q        p.u.     Reactance of 2q-damper winding (q-axis)
    rf d           rf d       p.u.     Resistance of excitation winding (d-axis)
    r1d            r1d        p.u.     Resistance of 1d-damper winding (d-axis)
    r1q            r1q        p.u.     Resistance of 1q-damper winding (q-axis)
    r2q            r2q        p.u.     Resistance of 2q-damper winding (q-axis)

The parameters used by the model internally are the parameters shown in the equivalent cir-
cuits (Figure 6.1 to Figure 6.3) and are listed in Table 6.2. If available, the equivalent circuit
parameters can be directly entered in the standard PowerFactory model.

                                                                                             ugn2
The impedance base is calculated using the rated voltage and rated apparent power as              .
                                                                                             sgn
The rotor variables are referred to the stator windings.
<!-- p.34 -->

##### 6.1.1.1 Conversion of Short-Circuit to Equivalent Circuit Parameters

From the short-circuit input parameters, the equivalent damper winding resistances and reac-
tances can be calculated. PowerFactory applies an exact parameter conversion method as
described in [18] and presented in [14] and [15]. Please note that the conversion is done when
the RMS/EMT simulation is being initialised and the equivalent circuit type parameters are not
being updated. The result parameters of the conversion process are available as calculation
parameters.

The mutual reactances can be obtained from the synchronous and leakage reactances as fol-
lows:
                                             xad = xd − xl
                                                                                             (48)
                                             xaq = xq − xl

Using the help variables x1 , x2 , x3 , T1 , T2 , a and b, the equivalent model parameters for the
d-axis are calculated as follows:
                                        x1 = xd − xl + xrld
                                                  (xd − xl )2
                                        x2 = x1 −
                                                        xd
                                                         x′′                                 (49)
                                             x2 − x1 · d
                                                         xd
                                        x3 =
                                                    x′′d
                                                1−
                                                    xd

                                                                
                                       xd ′           xd    xd
                                T1 =      · t +   1 −     +        · t′′d
                                       x′d d          x′d   x′′d                             (50)
                                T2 = t′d + t′′d

                                            x2 · T1 − x1 · T2
                                        a=
                                                 x1 − x2                                     (51)
                                               x3
                                         b=          · t′ · t′′
                                            x3 − x2 d d

                                                   r
                                               −a    a2
                                       Tσf d =    +     −b
                                                2    4
                                                   r                                         (52)
                                               −a    a2
                                       Tσ1d =     −     −b
                                                2    4

                                                Tσf d − Tσ1d
                                       xf d =
                                              T1 − T2     Tσ1d
                                                        +
                                              x1 − x2      x3
                                                Tσ1d − Tσf d
                                       x1d =
                                              T1 − T2     Tσf d
                                                        +                                    (53)
                                              x1 − x2      x3
                                                 xf d
                                       rf d =
                                              ωn · Tσf d
                                                 x1d
                                       r1d =
                                              ωn · Tσ1d
<!-- p.35 -->

where wn = 2 · π · F nom is the nominal angular frequency.

The q-axis model parameters can be calculated analogously to the d-axis parameters in case of
a round-rotor machine (two rotor-loops). For a salient pole machine (one rotor loop), the model
parameters can be calculated as follows:

                                               (xq − xl ) · (x′′q − xl )
                                       x1q =
                                                     xq − x′′q
                                                                                            (54)
                                             x′′q xq − xl + x1q
                                       r1q =     ·
                                             xq      ωn · t′′q

#### 6.1.2 Equations for the standard model in PowerFactory

The equations are written using the dq rotor reference frame in generator orientation.

The standard PowerFactory synchronous machine model for time domain simulations uses the
rotor fluxes, the speed n and the angle φ as state variables. The equations for both the RMS
and EMT model are written using subtransient variables.

In the case of balanced RMS simulation, the available simulated values are positive sequence
complex values. In the case of unbalanced RMS simulation, the available complex phase val-
ues for currents and voltages are first transformed into symmetrical components. For transform-
ing to the dq-reference frame, the variables are shifted by multiplying with the transformation
cos φ − ȷ · sin φ. The voltages and currents available from the EMT simulation are first trans-
formed from instantaneous values in the αβγ system using the Clarke transformation. The
same transformation as above is used for transforming to the dq rotating reference frame.

Based on the equivalent circuit diagrams according to Figure 6.1 to Figure 6.3, the differential
equations for the model can be derived.

The stator voltage equations can be described as follows:
                                                            1 dψd
                                ud = −rstr · id − n · ψq +    ·
                                                           ωn dt
                                                            1 dψq
                                uq = −rstr · iq + n · ψd +    ·                             (55)
                                                           ωn dt
                                                   1 dψ0
                                u0 = −rstr · i0 +     ·
                                                  ωn dt
where n is the speed of the rotor and ωn = 2 · π · fnom is the nominal angular frequency.

The stator flux linkage equations in the d- and q-axis have the following form:

                            ψd = −(xl + xad ) · id + xad · if d + xad · i1d
                                                                                            (56)
                            ψq = −(xl + xaq ) · iq + xaq · i2q + xaq · i1q

The stator flux equations can be also written in the following form:

                                           ψd = ψad − xl · id
                                                                                            (57)
                                           ψq = ψaq − xl · iq

where ψad and ψaq are the d- and q-axis components of the magnetising flux:

                                   ψad = xad · (−id + i1d + if d )
                                                                                            (58)
                                   ψaq = xaq · (−iq + i1q + i2q )
<!-- p.36 -->

The rotor flux linkage equations in the d- and q-axis have the following form:
                    ψf d = −xad · id + (xad + xrld + xf d ) · if d + (xad + xrld ) · i1d
                    ψ1d = −xad · id + (xad + xrld ) · if d + (xad + xrld + x1d ) · i1d
                                                                                                (59)
                    ψ1q = −xaq · iq + (xaq + xrlq ) · i2q + (xaq + xrlq + x1q ) · i1q
                    ψ2q = −xaq · iq + (xaq + xrlq + x2q ) · i2q + (xaq + xrlq ) · i1q

Introducing the subtransient fluxes:
                                       ψd′′ = kf d · ψf d + k1d · ψ1d
                                                                                                (60)
                                        ψq′′ = k1q · ψ1q + k2q · ψ2q
the stator fluxes can be expressed using subtransient values as:
                                              ψd = −x′′d · id + ψd′′
                                                                                                (61)
                                              ψq = −x′′q · iq + ψq′′

Using these definitions for the flux, the stator voltage equations can be rewritten as ([14], [15]):
                                                                      x′′d did
                              ud = u′′d − rstr · id + n · x′′q · iq −     ·
                                                                      ωn dt
                                                                      x′′q diq
                              uq = u′′q − rstr · iq − n · x′′d · id −     ·                     (62)
                                                                      ωn dt
                                                 x0 di0
                              u0 = −r0 · i0 −        ·
                                                 ωn dt
where the subtransient voltages are calculated using coupling factors:
                                                                                      
                                                            kf d dψf d     k1d dψ1d
                u′′d = −n · (k1q · ψ1q + k2q · ψ2q ) +           ·      +      ·
                                                            ωn      dt     ωn      dt
                                                                                              (63)
                                                          k 1q   dψ 1q   k2q   dψ 2q
                u′′q = n · (kf d · ψf d + k1d · ψ1d ) +        ·       +     ·
                                                          ωn       dt    ωn      dt

The coupling factors kf d and k1d and the subtransient reactance in the d-axis x′′d are defined as:
                                                   xad · x1d
                             kf d =
                                   (xad + xrld ) · (x1d + xf d ) + xf d · x1d
                                                   xad · xf d                                   (64)
                             k1d =
                                   (xad + xrld ) · (x1d + xf d ) + xf d · x1d
                              x′′d = xad + xl − (k1d + kf d ) · xad

The coupling factors k1q and k2q and the subtransient reactance in the q-axis x′′q are defined
depending on whether the machine has a round-rotor or salient-pole rotor. For the salient-pole
rotor machine:
                                              xaq
                                  k1q =
                                        xaq + xrlq + x1q
                                  k =0                                                     (65)
                                         2q
                                        x′′q = xaq + xl − k1q · xaq
and for the round-rotor machine (similar as for the d-axis) we have the following:
                                                 xaq · x2q
                          k1q =
                                 (xaq + xrlq ) · (x2q + x1q ) + x2q · x1q
                                                 xaq · x1q                                      (66)
                          k2q =
                                 (xaq + xrlq ) · (x2q + x1q ) + x2q · x1q
                              x′′q = xaq + xl − (k2q + k1q ) · xaq
<!-- p.37 -->

The electrical torque is calculated using the stator currents and stator fluxes and the rated power
factor cosn:
                                iq · ψd − id · ψq
                         te =                                              p.u.               (67)
                                      cosn

The rotor voltage equations for the d-axis and q-axis have the following form:

                                                          1 dψf d
                                       vf d = rf d · if d +  ·
                                                         ωn    dt
                                                          1 dψ1d
                                         0 = r1d · i1d +    ·
                                                         ωn    dt
                                                                                              (68)
                                                          1 dψ1q
                                         0 = r1q · i1q +    ·
                                                         ωn    dt
                                                          1 dψ2q
                                         0 = r2q · i2q +    ·
                                                         ωn    dt

The following expressions are valid for the rotor currents:

                                          x1d loop · ψf d − (xad + xrl ) · ψ1d
                         if d = kf d · id +
                                                          xdet d
                                          xf d loop · ψ1d − (xad + xrl ) · ψf d
                         i1d = k1d · id +
                                                          xdet d
                                                                                              (69)
                                          x2q loop · ψ1q − (xaq + xrlq ) · ψ2q
                         i1q = k1q · iq +
                                                          xdet q
                                          x1q loop · ψ2q − (xaq + xrlq ) · ψ1q
                         i2q = k2q · iq +
                                                          xdet q

where:
                          xdet d = (xad + xrld ) · (x1d + xf d ) + xf d · x1d
                                                                                              (70)
                           xdet q = (xaq + xrlq ) · (x2q + x1q ) + x2q · x1q

For a salient pole machine the current in the 2q-damper winding i2q is zero and the current in
the Q-damper winding has the following form:

                                                                ψ1q
                                         i1q = k1q · iq +                                     (71)
                                                              x1q loop

In the above equations the following reactances have been used (reactance sum per a winding
loop):

                                       xf d loop = xad + xrld + xf d
                                       x1d loop = xad + xrld + x1d
                                                                                              (72)
                                       x1q loop = xaq + xrlq + x1q
                                       x2q loop = xaq + xrlq + x2q

##### 6.1.2.1 Equations for the RMS model

The RMS model uses the equations presented in Section 6.1.2 where some simplifications
are being done. Normally, for large-scale stability studies the transformer voltage terms and
<!-- p.38 -->

the effect of speed variations are neglected in the stator voltage equations as discussed in
[11]. These simplifications are also discussed in [8] where it is noted that the speed variation
effect should not be neglected for frequency stability studies especially when studying islanding
conditions.

The stator dynamics are relatively fast for stability studies. Therefore, for RMS-simulations,
the derivatives of the stator quantities (transformer voltage terms) are not considered in the
equations. This allows also using bigger time steps compared to the EMT model. Taking into
account this simplification, the stator voltage Equations 62 and 63 can be written as:

                                  ud = u′′d − rstr · id + n · x′′q · iq
                                                                                            (73)
                                  uq = u′′q − rstr · iq − n · x′′d · id

where the subtransient voltages are calculated as:

                                            u′′d = −n · ψq′′
                                                                                            (74)
                                            u′′q = n · ψd′′

Additional simplification can be made to the model by modifying the effect of the speed variation
on the stator voltages (option available on the Advanced tab of the RMS-Simulation page of
the TypSym edit dialog). Depending on the option selected, Equation 73 and Equation 74 are
modified as follows:

    • Effect of speed variation considered
      The equations have the form as already presented and the speed is considered in the
      equations.

    • Effect of speed variation neglected
      The speed is set equal to the initial speed in both equations. It is assumed that the speed
      changes are small and they don’t have a big effect on the stator voltage [11]. The model
      is valid for speed deviations around initial speed.

    • Effect of speed variation partially neglected
      The speed n is set to initial speed when multiplying with the sub-transient reactances and
      stator currents (only in Equation 73). The speed variation is considered when multiplying
      the sub-transient fluxes.

The option Considered should not be used for direct motor starting applications since during
starting there is a big difference between the speed of the machine and the network frequency.
The simulated results without this option are similar to the results of the EMT model. For motor
starting applications including variable speed drives the speed effect variation option should be
considered.

For studies where the torque is of true interest, the EMT model is more appropriate.

Another available option is to select an extended model [9] (Advanced tab of the RMS-Simulation
page). This model provides an approximation of the rotor back-swing effect. It is using an iter-
ative time scale separation and is based on the singular perturbation theory. The difference to
the standard model is that in the extended model the electrical and mechanical state variables
need to be corrected for every time step of the RMS simulation. The following corrections are
<!-- p.39 -->

applied to the rotor fluxes and rotor speed:
           ∆ψfkd = −rf d /x′′d · ∆ψqk
             k
           ∆ψ1d = −r1d /x′′d · ∆ψqk
             k
           ∆ψ1q = r1q /x′′q · ∆ψdk
                                                                                                      (75)
             k
           ∆ψ2q = r2q /x′′q · ∆ψdk
                    ∆ψdk /x′′d · (kf d · ψf d + k1d · ψ1d ) + ∆ψqk /x′′q · (ψ1q · k1q + ψ2q · k2q )
            ∆nk =
                                               2 · π · fnom · tag · cosn
where the variation of the stator fluxes ψd and ψq over a time step is:
                                        ∆ψdk = ψdk − ψdk−1
                                                                                                      (76)
                                            ∆ψqk = ψqk − ψqk−1

The level of saturation depends on the magnetising fluxes ψad and ψaq :
                                 ψad = (uq + rstr · iq )/n + xl · id                                  (77)
                                 ψaq = −(ud + rstr · id ))/n + xl · iq                                (78)
                                       q
                                 ψm = ψad 2 + ψ2                                                      (79)
                                                 aq

where the nominal value of the speed is being used if the speed variation is not considered (with
n = 1 it is assumed that the magnetising flux is equal to the magnetising voltage).

In the case of unbalanced RMS simulation, additionally the negative sequence, the zero se-
quence and neutral equations (if neutral is connected) have to be satisfied.

The negative sequence equations take into account the negative sequence impedance of the
model as shown in Equation 80. Depending on the type of study, the studied phenomena of
interest can be strongly influenced by the value of the negative sequence impedance. Therefore,
it is worth noting that this value is not constant [11].
                                        u2 = −(r2sy + ȷ · x2sy ) · i2                                 (80)

If the machine has ’YN’ connection (type parameter nslty), the zero sequence impedance
r0sy + ȷ · x0sy can be entered in the model. The internal grounding impedance and neutral
connection information can be also defined (Grounding/Neutral Conductor tab of the Basic
Data page of ElmSym). The internal grounding impedance per unit values are calculated as
(resy + ȷ · xesy )/zb = re + ȷ · xe using the base impedance zb = ugn2 /sgn (ugn is the rated
voltage of the machine and sgn is the rated apparent power).

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
      In this case there is need only for zero sequence equations:
                             u0 = −(r0sy + ȷ · x0sy ) · i0 − 3 · (re + ȷ · xe ) · i0                  (81)

    • N-connection at terminal (ABC-N)
      When a neutral conductor is connected, zero sequence and equations for the neutral are
      required. Here two sub-cases are possible:
        – Internal grounding impedance not connected
                                           u0 = −(r0sy + ȷ · x0sy ) · i0 + un                         (82)
                                            0 = 3 · i0 + in                                           (83)
<!-- p.40 -->

          – Internal grounding impedance connected

                                            u0 = −(r0sy + ȷ · x0sy ) · i0 + un                                    (84)
                                            un = −(re + ȷ · xe ) · (3 · i0 + in )                                 (85)

    • N-connection at separate terminal (internal grounding impedance is never connected)

                                         u0 = −(r0sy + ȷ · x0sy ) · i0 + un                                       (86)
                                           0 = 3 · i0 + in                                                        (87)

For the unbalanced RMS simulation, a negative sequence torque is taken into the equation
of motion (Equation 100) if the option Consider negative sequence torque is selected. The
negative sequence torque is calculated as:

                                                   (r2sy − rstr ) · i22
                                           te2 =                                                                  (88)
                                                         cosn

The positive sequence torque te1 is calculated according to Equation 67. The total electrical
torque te is the sum of the positive and negative sequence torques

                                                 te = te1 + te2                                                   (89)

##### 6.1.2.2 Equations for the EMT model

For the EMT model, the stator voltage equations are rewritten ([14], [15]) to be based on the
stator αβ0 stationary reference frame.

The following equations are obtained for the stator voltage uαβ = uα + ȷ · uβ :
                                                                                                         ∗
                                                                      x′′ diαβ  x′′           diαβ
      uαβ = u′′αβ − rstr · iαβ − ȷ · 2 · n · x′′∆ · eȷ·2·φ · i∗αβ −      ·     − ∆ · eȷ·2·φ ·
                                                                      ωn   dt   ωn             dt
                                                                                                                  (90)
                            x0 di0
          u0 = −r0 · i0 −     ·
                            ωn dt
where the subtransient voltage is calculated by transforming the subtransient voltages in the dq
axis (from Equation 63) to the αβ0 stationary reference frame using the rotor position angle φ:

                                          u′′αβ = (u′′d + ȷ · u′′q ) · eȷ·φ                                       (91)

                                                                              x′′d − x′′q          x′′ + x′′q
In the above equations, x′′∆ and x′′ are calculated as: x′′∆ =                            and x′′ = d         .
                                                                                   2                   2
The level of saturation depends on the magnetising fluxes ψad and ψaq which are calculated
from Equation 57. The magnitude of the magnetisation flux is calculated as:
                                 q
                            ψm = (ψd + xl · id )2 + (ψq + xl · iq )2                  (92)

Same as for the RMS simulation, if the Connection is set to ’YN’ (type parameter nslty), the
zero sequence parameters can be entered and the internal grounding impedance and neutral
connection information can be defined.

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:
<!-- p.41 -->

    • No neutral connection and internal grounding impedance connected
      In this case there is need only for a zero sequence equation:
                                                                            1 di0
                            u0 = −(r0 + 3 · re ) · i0 − (x0 + 3 · xe ) ·      ·             (93)
                                                                           hpi dt
    • N-connection at terminal (ABC-N)
      When a neutral conductor is connected, a zero sequence and an equation for the neutral
      are required. Here two sub-cases are possible:
          – Internal grounding impedance not connected
                                                                1 di0
                                        u0 = −r0 · i0 − x0 ·      ·   + un                  (94)
                                                               hpi dt
                                         0 = 3 · i0 + in                                    (95)
          – Internal grounding impedance connected
                                                      1 di0
                                  u0 = −r0 · i0 − x0 ·    ·     + un                        (96)
                                                     hpi dt
                                                                              
                                                            xe       di0   din
                               un = −re · (3 · i0 + in ) −      · 3·     +                  (97)
                                                            hpi      dt     dt
    • N-connection at separate terminal (internal grounding impedance is never connected)
                                                             1 di0
                                     u0 = −r0 · i0 − x0 ·      ·   + un                     (98)
                                                            hpi dt
                                       0 = 3 · i0 + in                                      (99)

##### 6.1.2.3 Mechanical Equations

The speed derivative dn/dt of the machine is calculated using the following equation:
                  t −t −t
                      m     e     dkd − tdpe
                                             p.u./s for generator or condenser
                               t
                 
                 
           dn                   ag
               =                                                                           (100)
           dt    
                    −tm − te − tdkd − tdpe
                 
                                             p.u./s for motor
                               tag
where:

    • tm is the mechanical torque in p.u.;
    • te is the electrical torque in p.u. calculated according to Equation 67;
    • tdkd is damping torque in p.u.
    • tdpe is damping torque based on power in p.u.
    • tag is the acceleration time constant in s

From Equation 100 can be seen that, if there is a difference between the torques, the rotor will
be accelerated or decelerated. This equation represents the equation of motion.

In the case of a synchronous motor, if the speed falls under zero, the speed derivative dn
                                                                                        dt is set
to zero so that the motor can not get a negative speed.

The base torque is the ratio between the electrical active power and the nominal mechanical
angular frequency in mech. rad/s:
                                  sgn · cosn · 1e6
                        tbase =                                              Nm            (101)
                                     ωmech n
<!-- p.42 -->

##### 6.1.2.4 Mechanical Torque

The calculation of the mechanical torque tm (parameter xmt) depends on if the machine is
defined as a motor or as a generator/condenser:
               pt
            
            
                 − xmdm − dpu · n + addmt p.u. for generator or condenser
       tm =     n                                                                  (102)
            
                  xmdm + dpu · n + addmt        p.u. for motor
            

where:

    • xmdm is the Torque Input input signal in p.u.;
    • addmt is the Additional Torque parameter in p.u.. It can be used as an additional MDM
      torque for the motor or as an additional pt torque for the generator/condenser;
    • dpu · n is turbine shaft friction torque in p.u.;
    • pt is the Turbine Power input signal in p.u.;
    • n is the speed in p.u..

##### 6.1.2.5 Damping Torque

In PowerFactory, the damping torque can be considered in the swing equation by using one (or
more) of the three coefficients available in the synchronous machine type:

    • Turbine shaft friction torque coefficient (dpu);
    • Damping torque coefficient (dkd);
    • Damping torque coefficient based on power (dpe).

The coefficients are used to calculate the damping torques as follows:

    • dpu (in p.u. torque/p.u. speed) is multiplied by the speed to get the turbine shaft friction
      torque (dpu · n) in p.u.. It is being considered in Equation 102;
    • dkd (in p.u. torque/p.u. speed deviation) is used for calculating the Damping torque (pa-
      rameter c : xmdkd) as follows:

                                           tdkd = dkd · (n − nref )                         (103)

      where nref can be selected to be the nominal speed (1p.u.) of the machine or the speed
      of the local reference machine. The damping torque is being considered in Equation 100;
    • dpe (in p.u. power/p.u. speed deviation) is used for calculating the Damping torque based
      on power (parameter c : xmdpe) as follows:
                                                    dpe
                                           tdpe =       · (n − nref )                       (104)
                                                     n
      where nref can be selected to be the nominal speed (1 p.u.) of the machine or the speed
      of the local reference machine. The damping torque based on power is being considered
      in Equation 100;

If the speed deviation for the damping torque tdkd and tdpe is calculated based on the nominal
speed of the machine, it follows that:
<!-- p.43 -->

    • If the machine operates at nominal speed, the damping torque will be zero.
    • If the speed of the machine deviates from the nominal speed, the damping torque will tend
      to return the machines speed towards nominal speed.

If the calculated speed deviation is based on the local reference machine speed, it follows that:

    • If the machine is the reference machine, the damping torque will be zero.
    • If the speed of the machine deviates from the speed of the reference machine, the damp-
      ing torque will tend to return the machines speed towards the speed of the reference
      machine.

The damping torque based on power can be used to represents the change of electrical load
dependent on frequency, as seen from the machine. This effect is usually included in the load
model.

##### 6.1.2.6 Acceleration Time Constant

The acceleration time constant tag , which is also referred as the mechanical starting time ([11])
is equal to tag = 2 · H in s where H is the inertia constant. In PowerFactory, the inertia of the
machine can be entered using one of the following options:

    • Acceleration time constant T ag rated to P gn,
    • Acceleration time constant T ag rated to Sgn,
    • Inertia constant H rated to P gn,
    • Inertia constant H rated to Sgn,
    • Moment of inertia J.

The following equation is used for calculating tag from the moment of inertia J:
                                        2
                                   J · ωmech   n
                     tag = 2 · H =                                                 s        (105)
                                 sgn · cosn · 1e6
                             ωn         2 · π · F nom
                ωmech n =            =                                mech.rad/s            (106)
                          polepairs      polepairs
where:

    • J is the moment of inertia in kgm2 ;
    • sgn is the Rated Apparent Power type parameter;
    • cosn is the Rated Power Factor type parameter;
    • ωmech n is the rated mechanical angular frequency;
    • ωn is the rated electrical angular frequency;
    • F nom is the nominal frequency Hz;
    • polepairs is the number of pole-pairs.

The synchronous speed can be calculated as:
                               60 · F nom
                        Ns =                                     rev/min                    (107)
                               polepairs
<!-- p.44 -->

Mechanical load definition for synchronous motors In the case of a synchronous motor,
also a moment of inertia for a mechanical load can be entered (RMS- and EMT-Simulation
pages of ElmSym). The calculation of tme considers also the gear ratio (speed ratio) of a gear
train. The total acceleration time ttot for the motor is then:

                  ttot = tag + tme · gear ratio2
                                                                            2
                                      J                  ωn
                       = tag +                  ·                · gear ratio                (108)
                               sgn · cosn · 1e6     polepairs
                                      J                        2
                       = tag +                  · (ωn · gratio)                      s
                               sgn · cosn · 1e6

where gratio = gear ratio/polepairs is a parameter which can be entered for the mechanical
load (the number of pole-pairs has been introduced within gratio in order that the acceleration
time constants tag and tme have the same base).

##### 6.1.2.7 Initialisation of the mechanical parameters

The initialisation of the mechanical parameters depends on which input signals are connected
to the model:

    • Input signal pt is connected (if xmdm is not connected, then xmdm = 0):

                          pt = (te + dpu · n + xmdm) · n                      p.u.           (109)

    • Input signal xmdm is connected:

                             xmdm = −te − dpu · n                          p.u.              (110)

If both input signals pt and xmdm are not connected, then for a generator or condenser case
xmdm = 0 and pt is calculated according to Equation 109. For a motor case pt = 0 and xmdm
is calculated according to Equation 110.

The initialisation of the mechanical torque tm (xmt) depends on whether if the machine is de-
fined as a motor or as a generator/condenser:
                        pt
                     
                     
                          − (xmdm + dpu · n) p.u. for generator or condenser
               tm =      n                                                              (111)
                     
                           xmdm + dpu · n        p.u. for motor
                     

Per default, the speed n of the machine is initialised to n = 1 p.u.. When the circuit-breaker of a
synchronous motor is open and the motor is not spinning, the speed is initialised to zero. This
is useful for motor starting applications in both RMS- and EMT-simulation.

#### 6.1.3 Rotor angle definitions

PowerFactorydefines several rotor angles based on different references. The values of the
rotor angles are wrapped in the range between −π and π degrees. An example of a graphical
representation of the rotor angles is given in Figure 6.4.
<!-- p.45 -->

                           Figure 6.4: Rotor angle definitions example

The following variables are available:

    • f ipol (in deg): Internal rotor angle of the machine (also called load angle). It is referred to
      the terminal voltage (local bus voltage) of the generator and is calculated as:
                            f ipol = f i + 90◦ − phiu                        deg                (112)
      where phiu is the voltage angle of the machine terminal m:phiu (for unbalanced calcula-
      tion m:phiu1).
      An info message is displayed in the output window of PowerFactory if f ipol ≥ 85◦ and a
      warning message is printed if f ipol ≥ 90◦ ;
    • f irot (in deg): External rotor angle of the machine. It is referred to the reference voltage
      of the network (slack bus voltage) and is calculated as:
              f irot = f i + 90◦ − phiuref − (phiini − phiiniref ) · 180◦ /π        deg         (113)
      where phiuref is the voltage angle of the reference machine terminal m:phiu (or for un-
      balanced calculation m:phiu1), phiini and phiiniref represent the initial voltage angle of
      the generator and of the reference machine terminals.
      The basic data parameter b:phiini is available for terminals. It takes into account the initial
      dispatch angle of the reference machine and the vector group phase shift displacements of
      the transformers (e.g. if the initial dispatch angle of the reference machine is 0◦ and there
      is a Dyn5 transformer connected between the reference machine and the generator,the
      initial angle of the generator terminal will be phiini = −210◦ · π/180 = 150◦ · π/180◦ rad);
    • f irel (in deg): Rotor angle referred to that of the reference machine (slack machine). It is
      the angle between the q-axes (d-axes) of the reference machine and the generator. The
      angle f irel is being calculated according to the following equation:
                   f irel = f i − f iref − (phiini − phiiniref ) · 180◦ /π           deg        (114)
      where f iref is the f i angle of the reference machine;
<!-- p.46 -->

    • phi (in rad): The angle phi, also referenced to as φ, is the position of the rotor (d-axis)
      referred to the reference voltage of the network. The angle φ is a state variable in the
      model and its time derivative dφ/dt is calculated as follows:
                              
                                 ω · (n − fref ) rad in the RMS simulation
                        dφ  n
                            =                                                              (115)
                        dt
                                     ωn · n        rad in the EMT simulation
                              

        where fref is an input signal connected to the reference machine frequency automatically
        by PowerFactory.
        The state variable φ is initialised by the q-axis angle, and then it is shifted to the d-axis
        (−90◦ ):
                                                                  π
                       φ = arctan (ut + (rstr + ȷ · xq ) · it ) −                rad            (116)
                                                                  2
        where ut is the terminal voltage of the machine, rstr is the stator resistance, xq is the
        q-axis synchronous reactance of the machine and it is the current flowing through the
        machine.
        For the reference machine (slack), the reference frequency is equal to the speed (fref = n)
        and the derivative of the angle is zero ( dφ
                                                  dt = 0). When the reference systems of two sep-
        arated areas are merged using the pre-synchronising event (EvtPresync), the input signal
        fref of one reference machine is connected to the main reference machine automatically.
    • f i (in deg): The angle f i is equal to phi expressed in degrees.

##### 6.1.3.1 Out of step detection

The out of step detection (pole slip) is based on the angle f irel (rotor angle of the synchronous
machine in respect to the rotor angle of the local reference).

The parameter outofstepdet in deg is used for the out of step detection. This parameter can
be changed by the user (located in the calculation of the initial conditions ’Basic Options’ page)
and its default value is 360 degrees. There are two different options available depending on the
iopt outof step parameter:

    • Out of step is detected when the rotor angle f irel reaches the angle outof stepdet defined
      by the user.
    • Out of step is detected when the rotor angle f irel changes by outof stepdet degrees from
      its initial operating point.

When this happens, an out of step message is printed in the output window and the output
signal outof step is set to one. To reset the out of step signal, the value of the parameter
slipreset needs to be changed using a parameter event to slipreset = 1. Please note that the
loss of synchronism tool uses the outof step output signal.

If the machine is the local reference machine, then f irel remains zero and no out of step can
be detected.

The out of step detection is carried out only for RMS simulation.

#### 6.1.4 Saturation

The model described so far is a purely linear model not considering any saturation effects. Gen-
erally, there exists saturation for all reactances of the synchronous machine model. For the
<!-- p.47 -->

purpose of system analysis, main flux saturation can be considered in the model by considering
saturation of the mutual (magnetising) reactances xad and xaq . Saturation in subtransient reac-
tances is not considered since they are less susceptible to saturation effects. The saturation of
stator leakage reactance is a current-dependent saturation, i.e. high currents after short-circuits
will lead to a saturation effect of the leakage reactance. The saturation of the leakage reactance
is supported only in Model 3.3.

Figure 6.5 shows a main-flux saturation curve (full line). The linear line represents the air-gap
line indicating the excitation current required to overcome the reluctance of the air-gap. The
degree of saturation is the deviation of the open-circuit characteristic from the air-gap line. The
y-axis is the terminal voltage in p.u. and the x-axis is the excitation current in p.u..

                         Figure 6.5: Open-circuit saturation characteristic

The extent of main flux saturation is different in the d- and q-axis. The saturation data usually
provided is the open circuit saturation characteristic (Figure 6.5) which represents the saturation
in the d-axis. In power system studies this data is being used to calculate the main flux saturation
in the d-axis for salient-pole machines and the main flux saturation in the d- and q-axis in the
case of round-rotor machines [11].

Measurements of the saturation in the q-axis of a round-rotor machines [13], have shown that
the q-axis saturates in a greater extent compared to the d-axis (Figure 6.6). The model in
PowerFactory supports data for separate saturation in the d- and q-axis.

The saturation curve of the main-flux can be defined in PowerFactory by a:

    • Quadratic function using parameters SG10 and SG12 ;
    • Exponential function using parameters SG10 and SG12 ;
    • Smoothed curve with point-pairs of terminal voltage and the corresponding field current or
      SG(u) entered in a table (Tabular Input).

In all cases, a saturation coefficient csat is calculated which is used for the calculation of the sat-
uration factors in the d- and q-axis satd and satq . The saturated values of the mutual reactances
are then calculated as:
                                          xad = satd · xadu
                                                                                                 (117)
                                          xaq = satq · xaqu
<!-- p.48 -->

                       Figure 6.6: d- and q-axis saturation characteristics

When entering the saturation data in the table, the data has to be based on the non-reciprocal
system of the appropriate axis which yields a slope of the air-gap line equal to one. For example,
when entering d-axis saturation data a non-reciprocal system based on the unsaturated value
of the d-axis mutual reactance needs to be used. For the q-axis, a non-reciprocal system based
on the unsaturated value of the q-axis mutual reactance needs to be used. When using the
quadratic or the exponential function, the curve is automatically based on the corresponding
non-reciprocal p.u. system.

The saturation factor is calculated based on the magnetising flux ψm :
                                       ψm             1        1
                           satd =            =            =
                                    ψm + ∆ψm          ∆ψm   1 + csat                        (118)
                                                   1+
                                                       ψm
where ∆ψm is the flux difference between the air-gap line and the saturation characteristic for
the same field current (as in [11]), and csat is a saturation coefficient csat .

##### 6.1.4.1 Saturation curves definition and saturation coefficient csat calculation

The saturation curves can be defined using a quadratic function, by using an exponential func-
tion or by entering the curves in a table.

    • Quadratic function (SG10/SG12)
      The quadratic function can be defined by specifying the excitation currents i1.0p.u. and
      i1.2p.u. needed to obtain 1.0 p.u. and 1.2 p.u. of the rated generator voltage under no-
      load conditions (Figure 6.5). With these values the parameters SG10 and SG12 can be
      calculated as:
                                                    i1.0
                                        SG10 =           −1                              (119)
                                                     i0
                                                      i1.2
                                        SG12 =               −1                          (120)
                                                    1.2 · i0

      Based on the two parameters SG10 and SG12 , a quadratic approximation is applied and
      the csat coefficient is calculated as:
                                                  Bg · (ψm − Ag )2
                                       csat   =                                             (121)
                                                         ψm
<!-- p.49 -->

      where:
                                                              r
                                                                   SG12
                                                       1.2 − 1.2 ·
                                                                   SG10
                                       Ag     =             r                             (122)
                                                                  SG12
                                                        1 − 1.2 ·
                                                                  SG10
                                                         SG10
                                       Bg     =                                           (123)
                                                       (1 − Ag )2

      For ψm ≤ Ag , the csat is set to 0.

    • Exponential function (SG10/SG12)
      The exponential function can be defined by specifying the excitation currents i1.0p.u. and
      i1.2p.u. needed to obtain 1.0 p.u. and 1.2 p.u. of the rated generator voltage under no-
      load conditions (Figure 6.5). With these values the parameters SG10 and SG12 can be
      calculated as:
                                                              i1.0
                                            SG10       =           −1                     (124)
                                                               i0
                                                                i1.2
                                            SG12       =               −1                 (125)
                                                              1.2 · i0

      Based on the same parameters SG10 and SG12 , an exponential approximation is applied
      and the csat coefficient is calculated as:
                                                                     exp
                                                             SG10 · ψm
                                            csat       =                                  (126)
                                                                ψm
      where the exponent is defined as:
                                                                        
                                                                    SG12
                                                           ln 1.2 ·
                                                                    SG10
                                       exp         =                                      (127)
                                                               ln(1.2)

    • Tabular input
      A smoothed curve is being created from the entered point-pairs (using also the Smoothing
      Factor ). The terminal voltage needs to be entered in the first column. In the second
                                                                                    ∆ψm
      column, the ratio of flux difference and flux needs to be entered: SG(u) =          = csat
                                                                                     ψm
      (please refer to equation 118). Then, csat is obtained from the curve for a given value of
      ψm .
      Alternatively the excitation current ie in % can be entered in the table, from where the
      leading parameter is calculated as:
                                                             ie /100
                                            SG(u) =                  −1                   (128)
                                                               ψm

      If the excitation current is provided in the reciprocal system, please use the conversion
      from equation 133 to convert from if d to ie .

##### 6.1.4.2 Options for calculating the saturation factors satd and satq

One of the following saturation options can be selected for the synchronous machine type in
PowerFactory:
<!-- p.50 -->

    • d- and q-axis (flux magnitude) saturation
      This common saturation option is normally used for the round-rotor machine when only
      the open-circuit characteristic is available, which is normally the case (d-axis).
      Using the magnitude of the magnetisation flux (calculated according to Equation 79 or 92),
      the saturation coefficient csat is being determined. Then, the saturation factors are calcu-
      lated as follows:
                                                  1
                                        satd =
                                               1 + csat
                                                      1                                     (129)
                                        satq =     xaqu
                                               1+       · csat
                                                   xadu
      where the xadu and xaqu are the unsaturated values of the mutual reactances.

    • d- and q-axis equal (flux magnitude) saturation
      This saturation option is similar to the previous option. The difference is that the satq in
      this case is equal to satd (a multiplication factor is not being used):
                                                      1
                                            satd =
                                                   1 + csat
                                                                                            (130)
                                                      1
                                            satq =
                                                   1 + csat

    • d-axis only (flux magnitude) saturation
      This option is normally used for the salient-rotor machine when only the open-circuit char-
      acteristic is available. The saturation coefficient is calculated same as in the previous
      options and the saturation factors have the following form:
                                                      1
                                            satd =
                                                   1 + csat                                 (131)
                                            satq = 1

    • d- and q-axis (flux components) separate saturation
      When the characteristics for the d- and q-axis are available, a saturation coefficient is
      calculated from each characteristic. For this option, the magnitude of the magnetisation
      flux is not used, but its d- and q-axis components appropriately.
      The saturation factors are calculated as:
                                                      1
                                           satd =
                                                  1 + csatd
                                                                                            (132)
                                                     1
                                           satq =
                                                  1 + csatq

    • d-axis only (flux component, d-axis) separate saturation
      This case is analogue to the d-axis (flux magnitude) case, with the difference that here,
      instead of the flux magnitude, the d-axis component of the magnetising flux is being used.
      Since the d-axis component has a different form compared to the magnitude of the mag-
      netising flux, the saturation will be somewhat different.
      The saturation factors are calculated as in Equation 131.
<!-- p.51 -->

#### 6.1.5 Excitation system interfacing

All the quantities until now have been based on the standard “xadu” reciprocal p.u. system. The
excitation current in the reciprocal system is being initialised as if d = ((xad + xl ) · id + ψd )/xad .

For practicality reasons, another p.u. system is used for interfacing to the excitation system
models. These p.u. system is usually referred to a non-reciprocal p.u. system (for more infor-
mation refer to Chapter 8.6 in [11]).

The excitation current output signal ie and the excitation voltage input signal ve (both in the
non-reciprocal system) are used for interfacing with the excitation system.

One of the non-reciprocal p.u. systems widely used is the no load, no saturation p.u.-system.
In this system, excitation current of ie = 1 p.u. is required to produce 1 p.u. stator voltage on
the air-gap line under no-load, steady-state and rated speed conditions. Excitation voltage of
ve = 1 p.u. is the corresponding excitation voltage. The values are higher with saturation.

The excitation current ie (in the non-reciprocal p.u. system) is calculated from the excitation
current if d (in the reciprocal p.u. system) as:

                                              ie = xadu · if d                                     (133)

From the excitation voltage ve (in the non-reciprocal p.u. system), uf d (in the reciprocal p.u.
system) is calculated as:
                                                      rf d
                                             vf d =        · ve                                    (134)
                                                      xadu

The excitation voltage input signal is being initialised as:

                                                  ve = ie                                          (135)

##### 6.1.5.1 Excitation system base modes in PowerFactory

By modifying the base equations with the parameter if dBase and ef dBaseRatio (ratio between the
exciter rated voltage and the machine excitation rated voltage), additional non-reciprocal p.u.
systems can be defined. With these two parameters, the equations for the excitation current
and voltage (Equations 133 and 134) obtain a new form:

                                       ie = xadu · if d · (1/if dBase )                            (136)

                                       rf d
                              vf d =        · ve · (if dBase · ef dBaseRatio )                     (137)
                                       xadu
and similarily, for the initialisation of excitation voltage input signal the following is obtained:

                                        ve = ie · (1/ef dBaseRatio )                               (138)

The user can select between three different excitation system base modes in the RMS-Simulation
and EMT-Simulation pages of the ElmSym:

    • Air gap line mode (no load system without saturation)
        This mode is the default in PowerFactory and it has been described above. In this mode
        if dBase = 1. This is the standard excitation base used by the IEEE.
<!-- p.52 -->

    • No load system with saturation mode
        Under no-load, steady-state and rated speed conditions, excitation current of ie = 1 p.u.
        is required to produce 1 p.u. stator voltage for the machine with saturation. Excitation
        voltage of ve = 1 p.u. is the corresponding excitation voltage.
        In this mode if dBase = 1/satd where satd is being calculated for 1 p.u. magnetisation
        voltage.

    • Full load system with saturation mode
        Under full load, steady-state and rated speed conditions, excitation current of ie = 1 p.u.
        is required to produce 1 p.u. stator voltage for the machine with saturation. Excitation
        voltage of ve = 1 p.u. is the corresponding excitation voltage.
        In this mode if dBase corresponds to the excitation current calculated for full load conditions
        (equal to ve rated ).

The choice of the base system to be used should match with the system used by the excitation
system.

In older versions of PowerFactory the rotor currents and fluxes of the standard model were
based on the non-reciprocal p.u. system. For compatibility reasons, these quantities are still
available only for the standard model:

                                            iD = xadu · i1d
                                             iQ = xaqu · i1q                                     (139)
                                             ix = xaqu · i2q

                                                xadu
                                          ψe =            · ψf d
                                              xf d loop u
                                                xadu
                                         ψD =             · ψ1d
                                              x1d loop u
                                                xaqu                                             (140)
                                         ψQ =             · ψ1q
                                              x1q loop u
                                                xaqu
                                         ψx =             · ψ2q
                                              x2q loop u

where the reactance sums xf d loop u , x1d loop u , x1q loop u and x2q loop u are calculated as in
Equation 72 where xad is being replaced with its unsaturated value xadu and xaq with xaqu.

#### 6.1.6 Delta Speed Input Signal

The input signal dw (delta speed) can be used to calculated sub-synchronous oscillations be-
tween DC links and synchronous generators. See also IEEE 1204 (Guide for planning DC
links).

The speed can be modified with the additional input signal dw, e.g. connect to Fourier source.
With the new signal it is possible to calculate the damping of a generator connected on a DC
links over a frequency range.
<!-- p.53 -->

                        Figure 6.7: Application for Delta Speed input signal

If the dw input signal is connected, the parameter tag (Acceleration Time Constant) is internally
set to ∞.

The input signal dw is per default initialised to zero and modifies the speed as n′ = n + dw.

The dw input signal is available for the RMS- and the EMT-Simulation for all generator models
except the classical model.

#### 6.1.7 Integrated AVR for Motor Starting

When the synchronous machine is operating as a motor, the motor is starting, and the option
Use integrated AVR for motor starting is activated, then the simplified AVR model shown in
Figure 6.8 is used where:

    • rf st is the starting field resistance
    • ie is the excitation current
    • speed th is the speed threshold, at which the excitation will be triggered

    • ve const is the constant value of excitation voltage
    • ve is the excitation voltage
<!-- p.54 -->

                           Figure 6.8: Integrated AVR for motor starting

The motor is considered to be starting when the simulation is performed and the motor speed is
0, or a motor starting command is performed using the dynamic simulation type. If the simulation
is not considered a motor starting, then the corresponding input signal ve is used.

#### 6.1.8 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.1.8.1 Stability Model (RMS)

                            Table 6.3: Input Definition of the RMS-Model

        Input Signal    Symbol     Description                                        Unit
        ve              ve         Excitation voltage                                 p.u.
        pt                         Turbine power                                      p.u.
        xmdm                       Torque input                                       p.u.
        fref            fref       Reference frequency                                p.u.
        freflocal                  Reference frequency of local reference machine     p.u.
        dw                         Delta speed                                        p.u.

                       Table 6.4: State Variables Definition of the RMS-Model

           Parameter     Symbol     Description                                     Unit
           psifd         ψf d       Excitation flux                                 p.u.
           psi1d         ψ1d        Flux in 1d-damper winding, d-axis               p.u.
           psi1q         ψ1q        Flux in 1q-damper winding, q-axis               p.u.
           psi2q         ψ2q        Flux in 2q-damper winding, q-axis               p.u.
           speed         n          Speed                                           p.u.
           phi           φ          Rotor position angle                            rad
<!-- p.55 -->

                              Table 6.5: Output Definition of the RMS-Model

      Parameter       Symbol        Description                                              Unit
      ut              |ut |         Terminal Voltage, Magnitude                              p.u.
      utr                           Terminal Voltage, Real Part                              p.u
      uti                           Terminal Voltage, Imaginary Part                         p.u.
      pgt                           Electrical Power (based on rated active power)           p.u.
      ie              ie            Excitation Current (in non-reciprocal p.u. system)       p.u.
      xphi                          Rotor Angle (xphi = phi)                                 rad
      xspeed                        Speed (xspeed = speed)                                   p.u.
      xme             te            Electrical Torque                                        p.u.
      xmt             tm            Mechanical Torque                                        p.u.
      cur1            |it |         Positive-Sequence Current, Magnitude                     p.u.
      cur1r                         Positive-Sequence Current, Real Part                     p.u.
      cur1i                         Positive-Sequence Current, Imaginary Part                p.u.
      P1                            Positive-Sequence, Active Power                          MW
      Q1                            Positive-Sequence, Reactive Power                        Mvar
      fe                            Frequency Output (f e = xspeed)                          p.u.
      outofstep                     Out of step (pole slip) is “1” if generator is out of
                                    step and “0” otherwise

##### 6.1.8.2 EMT-Model

                               Table 6.6: Input Definition of the EMT-Model

                        Input Signal      Symbol      Description           Unit
                        ve                ve          Excitation Voltage    p.u.
                        pt                            Turbine Power         p.u.
                        xmdm                          Torque Input          p.u.
                        dw                            Delta speed           p.u.

                      Table 6.7: State Variables Definition of the EMT-Model

          Parameter        Symbol     Description                                           Unit
          psifd            ψf d       Excitation flux                                       p.u.
          psi1d            ψ1d        Flux in 1d-damper winding, d-axis                     p.u.
          psi1q            ψ1q        Flux in 1q-damper winding, q-axis                     p.u.
          psi2q            ψ2q        Flux in 2q-damper winding, q-axis                     p.u.
          psid             ψd         Stator flux, d-axis - only if saturation is used      p.u.
          psiq             ψq         Stator flux, q-axis - only if saturation is used      p.u.
          speed            n          Speed                                                 p.u.
          phi              φ          Rotor position angle                                  rad
<!-- p.56 -->

                             Table 6.8: Output Definition of the EMT-Model

      Parameter      Symbol        Description                                          Unit
      ussd           u′′d          Subtransient Voltage, d-axis                         p.u.
      ussq           u′′q          Subtransient Voltage, q-axis                         p.u.
      ut             |ut |         Terminal Voltage, Magnitude                          p.u.
      utr                          Terminal Voltage, Real Part                          p.u
      uti                          Terminal Voltage, Imaginary Part                     p.u.
      pgt                          Electrical Power (based on rated active power)       p.u.
      ie             ie            Excitation Current (in non-reciprocal p.u. system)   p.u.
      xphi                         Rotor Angle (xphi = phi)                             rad
      xspeed         n             Speed (xspeed = speed)                               p.u.
      xme            te            Electrical Torque                                    p.u.
      xmt            tm            Mechanical Torque                                    p.u.
      cur1           |it |         Positive-Sequence Current, Magnitude                 p.u.
      cur1r                        Positive-Sequence Current, Real Part                 p.u.
      cur1i                        Positive-Sequence Current, Imaginary Part            p.u.
      P1                           Positive-Sequence, Active Power                      MW
      Q1                           Positive-Sequence, Reactive Power                    Mvar
      fe                           Frequency Output (f e = xspeed)                      p.u.
<!-- p.57 -->

### 6.2 GENQEC model

The GENQEC model in PowerFactoryis a synchronous machine model implemented according
to the model description in [17]. This model is similar to the standard PowerFactory model and
the main differences between the two models are due to the difference in the:

     • Complete or ”standard” second-order representation
          – The PowerFactory standard model (same as in [8], [13] and [11]) is based on the
            complete second-order IEEE representation where a coupling reactance between
            the field and the d-axis damper winding is being used.
          – The GENQEC model is based on the classical ”standard” second-order IEEE rep-
            resentation (coupling reactance is not considered) where in addition a rotor current
            compensation factor kw has been added to the model. The classical ”standard”
            equations are used to calculate the model parameters.
     • Consideration of saturation

          – The saturation in the PowerFactory standard model is applied on the magnetizing
            reactance.
          – In the GENQEC model, the saturation is applied to the magnetizing reactance and to
            the the rotor reactances.

The GENQEC model block diagrams and how they are derived is given in [17].

#### 6.2.1 Input parameters and conversion

The GENQEC model uses as inputs the parameters given in Table 6.9.

        Table 6.9: Standard input parameters of the synchronous machine GENQEC model

    Name in PF    Symbol      Unit     Description
    rstr          rstr        p.u.     Stator resistance
    xl            xl          p.u.     Stator leakage reactance
    kw            kw          p.u.     rotor current compensation factor
    xd            xd          p.u.     Synchronous reactance d-axis
    xq            xq          p.u.     Synchronous reactance q-axis
    xds           x′d         p.u.     Transient reactance d-axis
    xqs           x′q         p.u.     Transient reactance q-axis
    xdss          x′′d        p.u.     Subtransient reactance d-axis
    xqss          x′′q        p.u.     Subtransient reactance q-axis
    tds0          t′d0        s        Open-loop transient time constant d-axis
    tqs0          t′q0        s        Open-loop transient time constant q-axis
    tdss0         t′′d0       s        Open-loop subtransient time constant d-axis
    tqss0         t′′q0       s        Open-loop subtransient time constant q-axis

                                                                                          ugn2
The impedance base is calculated using the rated voltage and rated apparent power as           .
                                                                                          sgn
The rotor variables are referred to the stator windings.
<!-- p.58 -->

##### 6.2.1.1 Conversion of Parameters

If instead of the open-loop time constants, the short circuit time constants are given, then they
can be also directly used in PowerFactory. The conversion can be executed according to the
”standard” or according to the exact procedure as described in Section 6.1.1.

Also equivalent circuit-data can be entered for the model (Table 6.10) from which the standard
input parameters can be calculated (Table) 6.9).

      Table 6.10: Alternative input parameters of the synchronous machine GENQEC model

    Name in PF    Symbol      Unit       Description
    rstr          rstr        p.u.       Stator resistance
    xl            xl          p.u.       Stator leakage reactance
    xad           xad         p.u.       Mutual (magnetising) reactance, d-axis
    xaq           xaq         p.u.       Mutual (magnetising) reactance, q-axis
    kw            kw          p.u.       rotor current compensation factor
    x1d           x1d         p.u.       Reactance of 1d-damper winding (d-axis)
    r1d           r1d         p.u.       Resistance of 1d-damper winding (d-axis)
    xf d          xf d        p.u.       Reactance of field winding (d-axis)
    rf d          rf d        p.u.       Resistance of field winding (d-axis)
    x1q           x1q         p.u.       Reactance of 1q-damper winding (q-axis)
    r1q           r1q         p.u.       Resistance of 1q-damper winding (q-axis)
    x2q           x2q         p.u.       Reactance of 2q-damper winding (q-axis)
    r2q           r2q         p.u.       Resistance of 2q-damper winding (q-axis)

The calculation is done according to the ”standard” classical conversion where the coupling
reactance between field and damper winding is not taken into account.

For the d-axis parameters the folowing is valid:

                            xd = xad + xl
                                         xad · xf d
                            x′d = xl +
                                         xad + xf d
                                                    xad · xf d · x1d
                           x′′d = xl +
                                         xad · xf d + xad · x1d + xf d · x1d               (141)
                                       xad + xf d
                           t′d0 =
                                  rf d · 2 · π · F nom
                                                        
                                              xad · xf d               1
                           t′′d0 = x1d +                   ·
                                             xad + xf d      r1d · 2 · π · F nom

The q-axis model parameters can be calculated analogously to the d-axis parameters in case
of a round-rotor machine (two rotor-loops) as:

                            xq = xaq + xl
                                         xaq · x1q
                            x′q = xl +
                                        xaq + x1q
                                                   xaq · x1q · x2q
                           x′′q = xl +
                                        xaq · x1q + xaq · x2q + x1q · x2q                  (142)
                                      x aq + x1q
                           t′q0 =
                                  r1q · 2 · π · F nom
                                                      
                             ′′              xaq · x1q                1
                           tq0 = x2q +                    ·
                                            xaq + x1q       r2q · 2 · π · F nom
<!-- p.59 -->

The q-axis parameters for salient machines are calculated as follows:
                                         xq = xaq + xl
                                         x′q = xq
                                                       xaq · x1q
                                         x′q = xl +
                                                       xaq + x1q                                            (143)
                                        t′q0 = 0
                                                      xaq + x1q
                                        t′′q0 =
                                                  r1q · 2 · π · F nom

#### 6.2.2 Model equations

The rotor variables are referred to the stator windings and the equations are written using the
rotor reference frame in generator orientation.

In the case of balanced RMS simulation, the available simulated values are positive sequence
complex values. In the case of unbalanced RMS simulation, the available complex phase val-
ues for currents and voltages are first transformed into symmetrical components. For transform-
ing to the dq-reference frame, the variables are shifted by multiplying with the transformation
cos φ − ȷ · sin φ. The voltages and currents available from the EMT simulation are first trans-
formed from instantaneous values in the αβγ system using the Clarke transformation. The
same transformation as above is used for transforming to the dq rotating reference frame.

The GENQEC synchronous machine model for RMS simulations uses the rotor fluxes, the
speed n and the angle φ as state variables. The EMT model uses two more state variables
(stator fluxes ψd and ψq ).

##### 6.2.2.1 Equations for the RMS model

As previously mentioned, the GENQEC model in PowerFactoryis implemented according to the
model description in [17] valid for RMS simulation.

The rotor voltage equations for the d-axis and q-axis have the following form:
    dψf d   ve − ie
          =
     dt       t′d0
    dψ1d    −ψ1d − (x′d − xl ) · id · satd + ψf d
          =
     dt                 satd · t′′d0
    dψ1q    −ψ1q − (x′q − xl ) · iq · satq + ψ2q                                                            (144)
          =
     dt                 satq · t′′q0
                                                   x′q − x′′q
               ψ2q + (xq − x′q ) · (iq · satq +                  · (ψ2q − ψ1q − (x′q − xl ) · iq · satq )
    dψ2q                                          (x′q − xl )2
         =−
     dt                                                satq · t′q0

                        dψ2q
For salient machines     dt is set to zero.

The subtransient fluxes are calculated as follows:
                                    x′′ − xl           x′ − x′′d
                              ψd′′ = d′        · ψf d + d′        · ψ1d
                                    xd − xl            xd − xl
                                                                                                            (145)
                                     x′′q − xl         x′q − x′′q
                              ψq′′ = ′          · ψ2q + ′         · ψ1q
                                     xq − xl            xq − xl
<!-- p.60 -->

The stator fluxes can be expressed using the subtransient values as:
                                  ψd = −((x′′d − xl ) · satd + xl ) · id + ψd′′
                                                                                                       (146)
                                  ψq = −((x′′q − xl ) · satq + xl ) · iq + ψq′′

The excitation current is calculated as:
                                               x′d − x′′d
            ψf d + (xd − x′d ) · (id · satd +              · (ψf d − ψ1d − (x′d − xl ) · id · satd )
                                              (x′d − xl )2                                             (147)
     ie =
                                             satd · (1 − kw · id )
where the kw · id term is limited between: −0.4 < kw · id < 0.4.

The stator voltage equation is:
                                           ud = −rstr · id − n · ψq
                                                                                                       (148)
                                           uq = −rstr · iq + n · ψd

Similar as in the standard PowerFactory RMS model, additional change can be made to the
model by modifying the effect of the speed variation on the stator voltages (option located on
the Advanced tab of the RMS-Simulation page of the TypSym edit dialog). Depending on the
option selected, Equation 148 is modified as follows:

    • Effect of speed variation considered
      The equations have the form as already presented and the speed is considered in the
      equations.
    • Effect of speed variation neglected
      The speed is set equal to the initial speed in both equations. It is assumed that the speed
      changes are small and they don’t have a big effect on the stator voltage [11]. The model
      is then valid for speed deviations around initial speed.

The option Considered should not be used for direct motor starting applications since during
starting there is a big difference between the speed of the machine and the network frequency.
The simulated results without this option are similar to the results of the EMT model. For motor
starting applications including variable speed drives the speed effect variation option should be
considered. For studies where the torque is of true interest, the EMT model is more appropriate.

The electrical torque is calculated using the stator currents and stator fluxes and the rated power
factor cosn:
                                  iq · ψd − id · ψq
                           te =                                                   p.u.                 (149)
                                        cosn

In the case of unbalanced RMS simulation the same neutral, zero and negative sequence equa-
tions have to be satisfied as in Section 6.1.2.1.

For the unbalanced RMS simulation, the model takes into account also a negative sequence
torque into the equation of motion (Equation 100). The negative sequence torque is calculated
as:
                                  (r2sy − rstr ) · i22
                          te2 =                                                   p.u.                 (150)
                                        cosn

The positive sequence torque te1 is calculated according to Equation 149. The total electrical
torque te is the sum of the positive and negative sequence torques:
                              te = te1 + te2                                 p.u.                      (151)
<!-- p.61 -->

##### 6.2.2.2 Equations for the EMT model

The GENQEC model described in [17] is an RMS model where the transformer voltage terms
in the stator voltage are neglected ([11], [8]). In order to obtain an EMT model, the transformer
voltage terms need to be added to the stator voltage equations.

The stator voltage equations for the GENQEC EMT model have the following form:
                                                            1 dψd
                                ud = −rstr · id − n · ψq +    ·
                                                           ωn dt
                                                            1 dψq
                                uq = −rstr · iq + n · ψd +    ·                             (152)
                                                           ωn dt
                                                   1 dψ0
                                u0 = −rstr · i0 +     ·
                                                  ωn dt
where n is the speed of the rotor and ωn = 2 · π · fnom is the nominal angular frequency.

The rest of the GENQEC model equations are equal as for the EMT model

For the EMT simulation, the neutral and zero sequence equations that have to be satisfied are
the same as in Section 6.1.2.2.

##### 6.2.2.3 Mechanical Equations, Rotor Angles and Delta Speed Input Signal

The mechanical equations, together with the definitions for mechanical torque, damping torque
and acceleration time constant is described in Section 6.1.2.3.

The rotor angle definitions are identical to the definitions presented in Section 6.1.3.

The functionality of the delta speed input signal dw is given in Section 6.1.6.

#### 6.2.3 Saturation

In the GENQEC model, the saturation is applied to the magnetizing reactance and to the rotor
reactances.

Internally a saturation factor csat is calculated (which corresponds to Sa in [17]) and from there
the saturation factors satd and satq are calculated. In [17], the same factor is used for the
saturation in the d- and q-axis. In PowerFactory this option is available, but also other options
can be used to apply the saturation.

The available options are described in Section 6.1.4. Please note that the saturation is not ap-
plied through xad and xaq , but the saturation is applied directly in the equations of the GENQEC
model. In the GENQEC model xad and xaq are the unsaturated values.

#### 6.2.4 Excitation system interfacing

The GENQEC excitation current output signal ie and the excitation voltage input signal ve are
already in the non-reciprocal system and therefore can be used directly for interfacing with the
excitation system.

Refer to Section 6.1.5 for more information. Please note that for the GENQEC model, the
current ie is calculated according to equation 147.
<!-- p.62 -->

#### 6.2.5 Integrated AVR for Motor Starting

Refer to Section 6.1.7.

#### 6.2.6 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.2.6.1 Stability Model (RMS)

                               Table 6.11: Input Definition of the RMS-Model

        Input Signal        Symbol     Description                                             Unit
        ve                  ve         Excitation voltage                                      p.u.
        pt                             Turbine power                                           p.u.
        xmdm                           Torque input                                            p.u.
        fref                fref       Reference frequency                                     p.u.
        freflocal                      Reference frequency of local reference machine          p.u.
        dw                             Delta speed                                             p.u.

                       Table 6.12: State Variables Definition of the RMS-Model

           Parameter        Symbol      Description                                          Unit
           psifd            ψf d        Excitation flux                                      p.u.
           psi1d            ψ1d         Flux in 1d-damper winding, d-axis                    p.u.
           psi1q            ψ1q         Flux in 1q-damper winding, q-axis                    p.u.
           psi2q            ψ2q         Flux in 2q-damper winding, q-axis                    p.u.
           speed            n           Speed                                                p.u.
           phi              φ           Rotor position angle                                 rad

                               Table 6.13: Output Definition of the RMS-Model

        Parameter      Symbol        Description                                              Unit
        ut             ut            Terminal Voltage                                         p.u.
        utr                          Terminal Voltage, Real Part                              p.u
        uti                          Terminal Voltage, Imaginary Part                         p.u.
        pgt                          Electrical Power (based on rated active power)           p.u.
        ie             ie            Excitation Current (in non-reciprocal p.u. system)       p.u.
        xphi                         Rotor Angle (xphi = phi)                                 rad
        xspeed                       Speed (xspeed = speed)                                   p.u.
        xme            te            Electrical Torque                                        p.u.
        xmt            tm            Mechanical Torque                                        p.u.
        cur1           |it |         Positive-Sequence Current, Magnitude                     p.u.
        cur1r                        Positive-Sequence Current, Real Part                     p.u.
        cur1i                        Positive-Sequence Current, Imaginary Part                p.u.
        P1                           Positive-Sequence, Active Power                          MW
        Q1                           Positive-Sequence, Reactive Power                        Mvar
        fe                           Frequency Output (f e = xspeed)                          p.u.
        outofstep                    Out of step (pole slip) is “1” if generator is out of
                                     step and “0” otherwise
<!-- p.63 -->

##### 6.2.6.2 EMT-Model

                              Table 6.14: Input Definition of the EMT-Model

                       Input Signal       Symbol      Description            Unit
                       ve                 ve          Excitation Voltage     p.u.
                       pt                             Turbine Power          p.u.
                       xmdm                           Torque Input           p.u.
                       dw                             Delta speed            p.u.

                      Table 6.15: State Variables Definition of the EMT-Model

          Parameter        Symbol      Description                                        Unit
          psifd            ψf d        Excitation flux                                    p.u.
          psi1d            ψ1d         Flux in 1d-damper winding, d-axis                  p.u.
          psi1q            ψ1q         Flux in 1q-damper winding, q-axis                  p.u.
          psi2q            ψ2q         Flux in 2q-damper winding, q-axis                  p.u.
          psid             ψd          Stator flux, d-axis - only if saturation is used   p.u.
          psiq             ψq          Stator flux, q-axis - only if saturation is used   p.u.
          speed            n           Speed                                              p.u.
          phi              φ           Rotor position angle                               rad

                              Table 6.16: Output Definition of the EMT-Model

      Parameter       Symbol        Description                                            Unit
      ut              ut            Terminal Voltage                                       p.u.
      utr                           Terminal Voltage, Real Part                            p.u
      uti                           Terminal Voltage, Imaginary Part                       p.u.
      pgt                           Electrical Power (based on rated active power)         p.u.
      ie              ie            Excitation Current (in non-reciprocal p.u. system)     p.u.
      xphi                          Rotor Angle (xphi = phi)                               rad
      xspeed          n             Speed (xspeed = speed)                                 p.u.
      xme             te            Electrical Torque                                      p.u.
      xmt             tm            Mechanical Torque                                      p.u.
      cur1            |it |         Positive-Sequence Current, Magnitude                   p.u.
      cur1r                         Positive-Sequence Current, Real Part                   p.u.
      cur1i                         Positive-Sequence Current, Imaginary Part              p.u.
      P1                            Positive-Sequence, Active Power                        MW
      Q1                            Positive-Sequence, Reactive Power                      Mvar
      fe                            Frequency Output (f e = xspeed)                        p.u.
<!-- p.64 -->

### 6.3 Model 3.3

The 3.3 model is a more detailed model compared to the PowerFactory standard model. It
requires more input data and can be used for more detailed studies. In this case, the EMT
model is to be preferred since there are no simplifications done as in the RMS model.

The rotor d-axis is modelled by three rotor loops representing the excitation and two damper
windings. The rotor q-axis is also modelled with three rotor loops. According to the designation
in [8], this model is referred to as 3.3 model. The model is based on [8] and [13]. Using high
values for the impedance of certain branches, models with varying degrees of complexity can
be simulated.

Figure 6.9 and Figure 6.10 show the equivalent circuit diagrams of the PowerFactory syn-
chronous machine model 3.3, which is represented in a rotor reference system (Park coordi-
nates, dq-reference frame).

                               Figure 6.9: d-axis equivalent circuit

                               Figure 6.10: q-axis equivalent circuit

#### 6.3.1 Input parameters and conversion

The 3.3 model can be used with operational reactances data as given in Table 6.17 or with
equivalent circuit data (model parameters) as given in Table 6.18. Internally the model works
with the equivalent circuit data. If operational reactances data is used, the data is converted to
equivalent circuit data according to the conversion presented in [8].
<!-- p.65 -->

                           Table 6.17: Input data from operational reactances

    Name in PF      Symbol       Unit    Description
    rstr            rstr         p.u.    Stator resistance
    xl              xl           p.u.    Stator leakage reactance
    xad             xad          p.u.    Mutual (magnetising) reactance, d-axis
    xaq             xaq          p.u.    Mutual (magnetising) reactance, q-axis
    t1d, t2d, t3d                s       Time constants d-axis
    t4d, t5d, t6d                s       Time constants d-axis
    t7d, t8d                     s       Time constants d-axis
    t1q, t2q, t3q                s       Time constants q-axis
    t4q, t5q, t6q                s       Time constants q-axis

               Table 6.18: Model parameters of the model 3.3 synchronous machine

    Name in PF      Symbol       Unit    Description
    rstr            rstr         p.u.    Stator resistance
    xl              xl           p.u.    Stator leakage reactance
    xad             xad          p.u.    Mutual (magnetising) reactance, d-axis
    xaq             xaq          p.u.    Mutual (magnetising) reactance, q-axis
    xrl             xrld         p.u.    Coupling reactance of all d-axis rotor circuits
    xrl2d           xrl2d        p.u.    Coupling reactance between field and 2d damper wind-
                                         ing
    x1d             x1d          p.u.    Reactance of 1d-damper winding (d-axis)
    r1d             r1d          p.u.    Resistance of 1d-damper winding (d-axis)
    x2d             x2d          p.u.    Reactance of 2d-damper winding (d-axis)
    r2d             r2d          p.u.    Resistance of 2d-damper winding (d-axis)
    xf d            xf d         p.u.    Reactance of field winding (d-axis)
    rf d            rf d         p.u.    Resistance of field winding (d-axis)
    x1q             x1q          p.u.    Reactance of 1q-damper winding (q-axis)
    r1q             r1q          p.u.    Resistance of 1q-damper winding (q-axis)
    x2q             x2q          p.u.    Reactance of 2q-damper winding (q-axis)
    r2q             r2q          p.u.    Resistance of 2q-damper winding (q-axis)
    x3q             x3q          p.u.    Reactance of 3q-damper winding (q-axis)
    r3q             r3q          p.u.    Resistance of 3q-damper winding (q-axis)

The synchronous reactances can be obtained as follows:

                                             xd = xl + xad
                                                                                         (153)
                                             xq = xl + xaq

#### 6.3.2 Model equations

The rotor variables are referred to the stator windings and the equations are written using the
rotor reference frame in generator orientation.

In the case of balanced RMS simulation, the available simulated values are positive sequence
complex values. In the case of unbalanced RMS simulation, the available complex phase val-
ues for currents and voltages are first transformed into symmetrical components. For transform-
ing to the dq-reference frame, the variables are shifted by multiplying with the transformation
cos φ − ȷ · sin φ. The voltages and currents available from the EMT simulation are first trans-
formed from instantaneous values in the αβγ system using the Clarke transformation. The
same transformation as above is used for transforming to the dq rotating reference frame.
<!-- p.66 -->

The differential equations can be derived based on the equivalent circuit diagrams according to
Figure 6.9 to Figure 6.10.

The PowerFactory synchronous machine model for RMS simulations uses the rotor currents,
magnetisation fluxes, the speed n and the angle φ as state variables. The EMT model uses two
more state variables (stator fluxes ψd and ψq ).

The stator voltage equations can be described as follows:
                                                             1 dψd
                                 ud = −rstr · id − n · ψq +    ·
                                                            ωn dt
                                                             1 dψq
                                 uq = −rstr · iq + n · ψd +    ·                                (154)
                                                            ωn dt
                                                    1 dψ0
                                 u0 = −rstr · i0 +     ·
                                                   ωn dt
where n is the speed of the rotor and ωn = 2 · π · fnom is the nominal angular frequency.

The rotor voltage equations for the d-axis and q-axis have the following form:
                                                             1 dψ1d
                                         0 = r1d · i1d +       ·
                                                            ωn    dt
                                                             1 dψ2d
                                          0 = r2d · i2d +      ·                                (155)
                                                            ωn    dt
                                                             1 dψf d
                                       vf d = if d · rf d +     ·
                                                            ωn    dt

                                                         1 dψ1q
                                        0 = r1q · i1q +    ·
                                                        ωn   dt
                                                         1 dψ2q
                                        0 = r2q · i2q +    ·                                    (156)
                                                        ωn   dt
                                                         1 dψ3q
                                        0 = r3q · i3q +    ·
                                                        ωn   dt

For completing the model, the stator and rotor flux linkage equations in the d- and q-axis are
required:
              ψd = −(xl + xad ) · id + xad · i1d + xad · i2d + xad · if d = ψad − xl · id
                                                                                                (157)
              ψq = −(xl + xaq ) · iq + xaq · i1q + xaq · i2q + xaq · i3q = ψaq − xl · iq

              ψ1d = ψad + (xrld + x1d ) · i1d + xrld · i2d + xrld · if d
              ψ2d = ψad + xrld · i1d + (xrld + xrl2d + x2d ) · i2d + (xrld + xrl2d ) · if d     (158)
              ψf d = ψad + xrld · i1d + (xrld + xrl2d ) · i2d + (xrld + xrl2d + xf d ) · if d

                                          ψ1q = ψaq + x1q · i1q
                                          ψ2q = ψaq + x2q · i2q                                 (159)
                                          ψ3q = ψaq + x3q · i3q

where ψad and ψaq are the d- and q-axis components of the magnetising flux:
                                  ψad = xad · (−id + i1d + i2d + if d )
                                                                                                (160)
                                  ψaq = xaq · (−iq + i1q + i2q + i3q )

The electrical torque is calculated using the stator currents and stator fluxes and the rated power
factor cosn:
                               iq · ψd − id · ψq
                          te =                                         p.u.                    (161)
                                     cosn
<!-- p.67 -->

##### 6.3.2.1 Equations for the RMS model

The equations from Section 6.3.2 are used for the RMS model where several simplifications
have been made for the stator voltage equations.

The stator dynamics are relatively fast for stability studies. Therefore, for RMS-simulations, the
derivatives of the stator quantities are not considered in the equations. Taking into account this
simplification, the stator voltage Equations 154 can be written as:
                                         ud = −rstr · id − n · ψq
                                                                                            (162)
                                         uq = −rstr · iq + n · ψd

Similar as in the standard PowerFactory RMS model, additional simplification can be made to
the model by modifying the effect of the speed variation on the stator voltages (option located
on the Advanced tab of the RMS-Simulation page of the TypSym edit dialog). Depending on
the option selected, Equation 162 is modified as follows:

    • Effect of speed variation considered
      The equations have the form as already presented and the speed is considered in the
      equations.
    • Effect of speed variation neglected
      The speed is set equal to the initial speed in both equations. It is assumed that the speed
      changes are small and they don’t have a big effect on the stator voltage [11]. The model
      is then valid for speed deviations around initial speed.

The option Considered should not be used for direct motor starting applications since during
starting there is a big difference between the speed of the machine and the network frequency.
The simulated results without this option are similar to the results of the EMT model. For motor
starting applications including variable speed drives the speed effect variation option should be
considered.

For studies where the torque is of true interest, the EMT model is more appropriate.

In the case of unbalanced RMS simulation the same neutral, zero and negative sequence equa-
tions have to be satisfied as in Section 6.1.2.1.

For the unbalanced RMS simulation, the model 3.3 takes into account also a negative sequence
torque into the equation of motion (Equation 100). The negative sequence torque is calculated
as:
                                (r2sy − rstr ) · i22
                        te2 =                                          p.u.                 (163)
                                      cosn

The positive sequence torque te1 is calculated according to Equation 161. The total electrical
torque te is the sum of the positive and negative sequence torques:
                           te = te1 + te2                           p.u.                    (164)

##### 6.3.2.2 Equations for the EMT model

For the EMT model, there are no changes made to the equations presented in Section 6.3.2.

For the EMT simulation, the neutral and zero sequence equations that have to be satisfied are
the same as in Section 6.1.2.2.
<!-- p.68 -->

##### 6.3.2.3 Mechanical Equations, Rotor Angles and Delta Speed Input Signal

The mechanical equations, together with the definitions for mechanical torque, damping torque
and acceleration time constant is described in Section 6.1.2.3.

The rotor angle definitions are identical to the definitions presented in Section 6.1.3.

The functionality of the delta speed input signal dw is given in Section 6.1.6.

#### 6.3.3 Saturation

The model described so far is a purely linear model not considering any saturation effects. Gen-
erally, there exists saturation for all reactances of the synchronous machine model. However,
for the purpose of system analysis, main flux saturation can be considered in the model by
considering saturation of the mutual (magnetising) reactances xad and xaq .

The main-flux saturation and the available options are identical to what is described in Sec-
tion 6.1.4.

The saturation of stator leakage reactance is a current-dependent saturation, i.e. high currents
after short-circuits will lead to a saturation effect of the leakage reactance. The modelling of the
current dependency of the stator leakage reactance is supported by the Model 3.3 synchronous
machine in PowerFactory. The data can be entered using tabular input of point-pairs of current
and reactance. The data is then transformed to a smoothed curve with a piece-wise linear
function using the dependency curve smoothing factor.

On every simulation step the stator reactance is determined from the curve for a specific value
of the magnitude of the dq-stator current (zero sequence current is neglected):
                                                  q           
                                   xl = xl curve     i2d + i2q                            (165)

#### 6.3.4 Excitation system interfacing

Refer to Section 6.1.5.

#### 6.3.5 Integrated AVR for Motor Starting

Refer to Section 6.1.7.
<!-- p.69 -->

#### 6.3.6 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.3.6.1 Stability Model (RMS)

                               Table 6.19: Input Definition of the RMS-Model

        Input Signal        Symbol     Description                                            Unit
        ve                  ve         Excitation voltage                                     p.u.
        pt                             Turbine power                                          p.u.
        xmdm                           Torque input                                           p.u.
        fref                fref       Reference frequency                                    p.u.
        freflocal                      Reference frequency of local reference machine         p.u.
        dw                             Delta speed                                            p.u.

                       Table 6.20: State Variables Definition of the RMS-Model

          Parameter         Symbol     Description                                           Unit
          i1d               i1d        Current in 1d-damper winding, d-axis                  p.u.
          i2d               i2d        Current in 2d-damper winding, d-axis                  p.u.
          ifd               if d       Current in field winding (excitation flux), d-axis    p.u.
          i1q               i1q        Current in 1q-damper winding, q-axis                  p.u.
          i2q               i2q        Current in 2q-damper winding, q-axis                  p.u.
          i3q               i3q        Current in 3q-damper winding, q-axis                  p.u.
          psiad             ψad        Magnetisation flux, d-axis                            p.u.
          psiaq             ψaq        Magnetisation flux, q-axis                            p.u.
          speed             n          Speed                                                 p.u.
          phi               φ          Rotor position angle                                  rad

                               Table 6.21: Output Definition of the RMS-Model

        Parameter      Symbol        Description                                              Unit
        ut             ut            Terminal Voltage                                         p.u.
        utr                          Terminal Voltage, Real Part                              p.u
        uti                          Terminal Voltage, Imaginary Part                         p.u.
        pgt                          Electrical Power (based on rated active power)           p.u.
        ie             ie            Excitation Current (in non-reciprocal p.u. system)       p.u.
        xphi                         Rotor Angle (xphi = phi)                                 rad
        xspeed                       Speed (xspeed = speed)                                   p.u.
        xme            te            Electrical Torque                                        p.u.
        xmt            tm            Mechanical Torque                                        p.u.
        cur1           |it |         Positive-Sequence Current, Magnitude                     p.u.
        cur1r                        Positive-Sequence Current, Real Part                     p.u.
        cur1i                        Positive-Sequence Current, Imaginary Part                p.u.
        P1                           Positive-Sequence, Active Power                          MW
        Q1                           Positive-Sequence, Reactive Power                        Mvar
        fe                           Frequency Output (f e = xspeed)                          p.u.
        outofstep                    Out of step (pole slip) is “1” if generator is out of
                                     step and “0” otherwise
<!-- p.70 -->

##### 6.3.6.2 EMT-Model

                              Table 6.22: Input Definition of the EMT-Model

                       Input Signal       Symbol      Description           Unit
                       ve                 ve          Excitation Voltage    p.u.
                       pt                             Turbine Power         p.u.
                       xmdm                           Torque Input          p.u.
                       dw                             Delta speed           p.u.

                      Table 6.23: State Variables Definition of the EMT-Model

          Parameter        Symbol     Description                                          Unit
          i1d              i1d        Current in 1d-damper winding, d-axis                 p.u.
          i2d              i2d        Current in 2d-damper winding, d-axis                 p.u.
          ifd              if d       Current in field winding (excitation flux), d-axis   p.u.
          i1q              i1q        Current in 1q-damper winding, q-axis                 p.u.
          i2q              i2q        Current in 2q-damper winding, q-axis                 p.u.
          i3q              i3q        Current in 3q-damper winding, q-axis                 p.u.
          psiad            ψad        Magnetisation flux, d-axis                           p.u.
          psiaq            ψaq        Magnetisation flux, q-axis                           p.u.
          psid             ψd         Stator flux, d-axis                                  p.u.
          psiq             ψq         Stator flux, q-axis                                  p.u.
          speed            n          Speed                                                p.u.
          phi              φ          Rotor position angle                                 rad

                              Table 6.24: Output Definition of the EMT-Model

      Parameter       Symbol        Description                                             Unit
      ut              ut            Terminal Voltage                                        p.u.
      utr                           Terminal Voltage, Real Part                             p.u
      uti                           Terminal Voltage, Imaginary Part                        p.u.
      pgt                           Electrical Power (based on rated active power)          p.u.
      ie              ie            Excitation Current (in non-reciprocal p.u. system)      p.u.
      xphi                          Rotor Angle (xphi = phi)                                rad
      xspeed          n             Speed (xspeed = speed)                                  p.u.
      xme             te            Electrical Torque                                       p.u.
      xmt             tm            Mechanical Torque                                       p.u.
      cur1            |it |         Positive-Sequence Current, Magnitude                    p.u.
      cur1r                         Positive-Sequence Current, Real Part                    p.u.
      cur1i                         Positive-Sequence Current, Imaginary Part               p.u.
      P1                            Positive-Sequence, Active Power                         MW
      Q1                            Positive-Sequence, Reactive Power                       Mvar
      fe                            Frequency Output (f e = xspeed)                         p.u.
<!-- p.71 -->

### 6.4 Permanent magnet model

The permanent magnet synchronous machine model in PowerFactory has been implemented
according to [10].

The model represents a three-phase permanent magnet machine having a sinusoidal flux dis-
tribution.

When modelling a machine with a round or with a salient rotor, both reactances Ld and Lq need
to be entered. In the case of the round rotor they are equal (Ld = Lq ). In addition to these
parameters also the amplitude of the magnetic flux linkage ψm of the permanent magnet needs
to be specified.

Please refer to appendix A for base values calculations. No other electrical parameters are
needed since the model does not require damper windings.

#### 6.4.1 Equations for the RMS model

The stator dynamics are relatively fast for stability studies. Therefore, for RMS-simulations, the
derivatives of the stator quantities are not considered in the equations:
                               ud = −rstr · id + n · xq · iq                                (166)
                               uq = −rstr · iq − n · xd · id + n · ψm                       (167)

In the case of unbalanced RMS simulation the same neutral, zero and negative sequence equa-
tions have to be satisfied as in Section 6.1.2.1.

The electrical torque is calculated using the rated power factor cosn as:
                            te = −(−ψm · iq + (xd − xq ) · id · iq )/cosn                   (168)

The other mechanical equations are identical to the equations of the detailed synchronous ma-
chine presented in Section 6.1.2.3. The model uses only two state variables:

    • the speed of the machine n in p.u.;
    • the angle φ in rad which is initialised as in Equation 116.

#### 6.4.2 Equations for the EMT model

In addition to the two state variables used in the RMS model, the EMT model uses two more
state variables for the currents. The following equations need to be satisfied:
                                                               1 did
                       ud = −rstr · id + n · xq · iq − xd ·      ·                          (169)
                                                              ωn dt
                                                                        1 diq
                       uq = −rstr · iq − n · xd · id + n · ψm − xq ·      ·                 (170)
                                                                       ωn dt

The electrical torque is calculated exactly same as for the RMS model.

The neutral and zero sequence sequence equations that need to be satisfied are the same as
in Section 6.1.2.2.

The mechanical equations are identical to the equations of the detailed synchronous machine
presented in Section 6.1.2.3.
<!-- p.72 -->

#### 6.4.3 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.4.3.1 Stability Model (RMS)

                                Table 6.25: Input Definition of the RMS-Model

        Input Signal     Symbol         Description                                           Unit
        pt                              Turbine power                                         p.u.
        xmdm                            Torque input                                          p.u.
        fref             fref           Reference frequency                                   p.u.
        freflocal                       Reference frequency of local reference machine        p.u.

                       Table 6.26: State Variables Definition of the RMS-Model

           Parameter     Symbol         Description                                         Unit
           speed         n              Speed                                               p.u.
           phi           φ              Rotor position angle                                rad

                           Table 6.27: Output Definition of the RMS-Model

          Parameter     Symbol         Description                                          Unit
          ut            |ut |          Terminal Voltage, Magnitude                          p.u.
          utr                          Terminal Voltage, Real Part                          p.u
          uti                          Terminal Voltage, Imaginary Part                     p.u.
          pgt                          Electrical Power (based on rated active power)       p.u.
          xphi                         Rotor Angle (xphi = phi)                             rad
          xspeed                       Speed (xspeed = speed)                               p.u.
          xme           te             Electrical Torque                                    p.u.
          xmt           tm             Mechanical Torque                                    p.u.
          cur1          |it |          Positive-Sequence Current, Magnitude                 p.u.
          cur1r                        Positive-Sequence Current, Real Part                 p.u.
          cur1i                        Positive-Sequence Current, Imaginary Part            p.u.
          P1                           Positive-Sequence, Active Power                      MW
          Q1                           Positive-Sequence, Reactive Power                    Mvar
          fe                           Frequency Output (f e = xspeed)                      p.u.
          outofstep                    Out of step (pole slip) is “1” if generator is out
                                       of step and “0” otherwise

##### 6.4.3.2 EMT-Model

                                Table 6.28: Input Definition of the EMT-Model

                          Input Signal        Symbol     Description        Unit
                          pt                             Turbine power      p.u.
                          xmdm                           Torque input       p.u.
<!-- p.73 -->

                     Table 6.29: State Variables Definition of the EMT-Model

         Parameter     Symbol      Description                                     Unit
         id            id          Stator current d-axis                           p.u.
         iq            iq          Stator current q-axis                           p.u.
         speed         n           Speed                                           p.u.
         phi           φ           Rotor position angle                            rad

                          Table 6.30: Output Definition of the EMT-Model

        Parameter     Symbol      Description                                      Unit
        ut            |ut |       Terminal Voltage, Magnitude                      p.u.
        utr                       Terminal Voltage, Real Part                      p.u
        uti                       Terminal Voltage, Imaginary Part                 p.u.
        pgt                       Electrical Power (based on rated active power)   p.u.
        xphi                      Rotor Angle (xphi = phi)                         rad
        xspeed        n           Speed (xspeed = speed)                           p.u.
        xme           te          Electrical Torque                                p.u.
        xmt           tm          Mechanical Torque                                p.u.
        cur1          |it |       Positive-Sequence Current, Magnitude             p.u.
        cur1r                     Positive-Sequence Current, Real Part             p.u.
        cur1i                     Positive-Sequence Current, Imaginary Part        p.u.
        P1                        Positive-Sequence, Active Power                  MW
        Q1                        Positive-Sequence, Reactive Power                Mvar
        fe                        Frequency Output (f e = xspeed)                  p.u.
<!-- p.74 -->

### 6.5 Classical Model

In comparison with the detailed model explained in Section 6.1, the classical model is a sim-
plified model represented by a voltage behind an impedance. The equivalent circuit diagram is
shown in Figure 6.11.

                           Figure 6.11: Classical model equivalent circuit

The classical synchronous machine model can be used for representing equivalents of parts of
a system that are not represented in detail or for not so important machines.

The classical model normally refers to a model with a constant voltage (constant emf) behind a
transient impedance. In the case of PowerFactory, the constant voltage is ve which is automati-
cally initialised and the transient impedance is z ′ = rstr + ȷ xstr . If rstr = 0, the model becomes
a lossless model.

If required, it is possible to vary the voltage ve by a DSL model.

The definitions of the rotor angles is the same as presented in Section 6.1.3.

Since it is a simplified model saturation is not taken into account.

#### 6.5.1 Equations for the RMS model

The voltage equation that needs to be satisfied for the RMS simulation is:
                                 ut = −(rstr + ȷ xstr ) · it + (ve · n)̸ φ                     (171)
where the amplitude of ve is initialised as:
                                       q
                                                                    2
                                  ve = (ut + (rstr + ȷ xstr ) · it )                           (172)

The stator flux is calculated as:
                                         ψ str = (ut + rstr · it )/ȷ n                         (173)

Similar as in the standard PowerFactory RMS model, there is an option to neglect the rotor
speed variation (n = 1p.u.) in the voltage equation and when calculating the stator flux (the
option is located on the Advanced tab of the RMS-Simulation page of the TypSym edit dialogue).

In the case of unbalanced RMS simulation the same neutral, zero and negative sequence equa-
tions have to be satisfied as in Section 6.1.2.1.

The electrical torque is calculated using the stator current and stator flux and the rated power
factor cosn:
                          ℑ(it ) · ℜ(ψ str ) − ℜ(it ) · ℑ(ψ str )
                   te =                                                      p.u.              (174)
                                          cosn
<!-- p.75 -->

The other mechanical equations are identical to the equations of the detailed synchronous ma-
chine presented in Section 6.1.2.3. The model uses only two state variables:

     • the speed of the machine n in p.u.;

     • the angle φ in rad which is initialised as in Equation 116 where xq is replaced by xstr .

#### 6.5.2 Equations for the EMT model

In addition to the two state variables used in the RMS model, the EMT model uses two more
state variables for the stator flux. The following equations need to be satisfied:

                                       ψd = ve ̸ φq − xstr · id
                                                                                              (175)
                                       ψq = −ve ̸ φd − xstr · iq

                                                          1 dψd
                                  ud = −rstr · id − ψq +    ·
                                                         ωn dt
                                                                                              (176)
                                                          1 dψq
                                  uq = −rstr · iq + ψd +    ·
                                                         ωn dt
where the amplitude of ve ̸ φd and ve ̸ φq are the d and q component of ve (calculated as in 172).

For the EMT model it is considered that the rotor speed variation is small and therefore it is
neglected (n = 1p.u. in equation 176).

In addition to the above, the neutral and zero sequence sequence equations that need to be
satisfied are the same as in Section 6.1.2.2.

The mechanical equations are identical to the equations of the detailed synchronous machine
presented in Section 6.1.2.3.

#### 6.5.3 Integrated AVR for Motor Starting

The classical model does not support the integrated AVR for motor starting.

#### 6.5.4 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.5.4.1 Stability Model (RMS)

                          Table 6.31: Input Definition of the RMS-Model

    Input Signal   Symbol     Description                                                    Unit
    ve             ve         Excitation voltage (const. voltage for the classical model)    p.u.
    pt                        Turbine power                                                  p.u.
    xmdm                      Torque input                                                   p.u.
    fref           fref       Reference frequency                                            p.u.
    freflocal                 Reference frequency of local reference machine                 p.u.
<!-- p.76 -->

                      Table 6.32: State Variables Definition of the RMS-Model

          Parameter     Symbol       Description                                         Unit
          speed         n            Speed                                               p.u.
          phi           φ            Rotor position angle                                rad

                          Table 6.33: Output Definition of the RMS-Model

          Parameter     Symbol      Description                                          Unit
          ut            |ut |       Terminal Voltage, Magnitude                          p.u.
          utr                       Terminal Voltage, Real Part                          p.u
          uti                       Terminal Voltage, Imaginary Part                     p.u.
          pgt                       Electrical Power (based on rated active              p.u.
                                    power)
          xphi                      Rotor Angle (xphi = phi)                             rad
          xspeed                    Speed (xspeed = speed)                               p.u.
          xme           te          Electrical Torque                                    p.u.
          xmt           tm          Mechanical Torque                                    p.u.
          cur1          |it |       Positive-Sequence Current, Magnitude                 p.u.
          cur1r                     Positive-Sequence Current, Real Part                 p.u.
          cur1i                     Positive-Sequence Current, Imaginary Part            p.u.
          P1                        Positive-Sequence, Active Power                      MW
          Q1                        Positive-Sequence, Reactive Power                    Mvar
          fe                        Frequency Output (f e = xspeed)                      p.u.
          outofstep                 Out of step (pole slip) is “1” if generator is out
                                    of step and “0” otherwise

##### 6.5.4.2 EMT-Model

                            Table 6.34: Input Definition of the EMT-Model

    Input Signal   Symbol       Description                                                     Unit
    ve             ve           Excitation voltage (const. voltage for the classical model)     p.u.
    pt                          Turbine power                                                   p.u.
    xmdm                        Torque input                                                    p.u.

                      Table 6.35: State Variables Definition of the EMT-Model

          Parameter     Symbol       Description                                         Unit
          psid          ψd           Stator flux d-axis                                  p.u.
          psiq          ψq           Stator flux q-axis                                  p.u.
          speed         n            Speed                                               p.u.
          phi           φ            Rotor position angle                                rad
<!-- p.77 -->

                          Table 6.36: Output Definition of the EMT-Model

        Parameter     Symbol      Description                                      Unit
        ut            |ut |       Terminal Voltage, Magnitude                      p.u.
        utr                       Terminal Voltage, Real Part                      p.u
        uti                       Terminal Voltage, Imaginary Part                 p.u.
        pgt                       Electrical Power (based on rated active power)   p.u.
        xphi                      Rotor Angle (xphi = phi)                         rad
        xspeed        n           Speed (xspeed = speed)                           p.u.
        xme           te          Electrical Torque                                p.u.
        xmt           tm          Mechanical Torque                                p.u.
        cur1          |it |       Positive-Sequence Current, Magnitude             p.u.
        cur1r                     Positive-Sequence Current, Real Part             p.u.
        cur1i                     Positive-Sequence Current, Imaginary Part        p.u.
        P1                        Positive-Sequence, Active Power                  MW
        Q1                        Positive-Sequence, Reactive Power                Mvar
        fe                        Frequency Output (f e = xspeed)                  p.u.
<!-- p.78 -->

### 6.6 Asynchronous starting model

Compared to the 2.1 model (standard salient machine model), this model requires more input
data because it contains additional impedance branches. The parameters of these branches
are dependent of the square root of the slip and represent eddy-current effects of solid rotor.
This model is suitable for motor starting simulations. For detailed analysis the EMT model is
to be preferred since there are no simplification done as in the RMS model. For example, in
studies where the torque is of true interest, the EMT model is more appropriate.

This model is based on [2]. More information can be found in [1], [3], [5]. In opposite to [2], where
α dictates the imaginary part components of the eddy-current resistances, in PowerFactory the
real and imaginary parts are to
                              √ be entered directly. The parameters x1de , r1de , xf de , rf de , x1qe
and r1qe are all dependent of slip.

Figure 6.12 and Figure 6.13 show the equivalent circuit diagrams of the PowerFactory syn-
chronous machine model representing eddy-current effects of solid rotor, written in a rotor ref-
erence system (Park coordinates, dq-reference frame).

                               Figure 6.12: d-axis equivalent circuit

                               Figure 6.13: q-axis equivalent circuit
<!-- p.79 -->

#### 6.6.1 Input parameters

The model representing eddy-current effects can be used only with with equivalent circuit data
(model parameters) as given in Table 6.37.

                Table 6.37: Model parameters of the model 3.3 synchronous machine

    Name in PF      Symbol     Unit    Description
    rstr            rstr       p.u.    Stator resistance
    xl              xl         p.u.    Stator leakage reactance
    xad             xad        p.u.    Mutual (magnetising) reactance, d-axis
    xaq             xaq        p.u.    Mutual (magnetising) reactance, q-axis
    xrl             xrld       p.u.    Coupling reactance of all d-axis rotor circuits
    x1dc            x1dc       p.u.    Coupling reactance between 1d-axis damper windings
    x1d             x1d        p.u.    Reactance of 1d-damper winding (d-axis)
    r1d             r1d        p.u.    Resistance of 1d-damper winding (d-axis)
    x1de            x1de       p.u.    Eddy-current reactance of 1d-damper winding for slip =
                                       1p.u. (d-axis)
    r1de            r1de       p.u.    Eddy-current resistance of 1d-damper winding for slip =
                                       1p.u. (d-axis)
    xf d            xf d       p.u.    Reactance of excitation (field) winding (d-axis)
    rf d            rf d       p.u.    Resistance of excitation (field) winding (d-axis)
    xf de           xf de      p.u.    Eddy-current reactance of excitation (field) winding for
                                       slip = 1p.u. (d-axis)
    rf de           rf de      p.u.    Eddy-current resistance of excitation (field) winding for
                                       slip = 1p.u. (d-axis)
    x1qc            x1qc       p.u.    Coupling reactance between 1q-axis damper windings
    x1q             x1q        p.u.    Reactance of 1q-damper winding (q-axis)
    r1q             r1q        p.u.    Resistance of 1q-damper winding (q-axis)
    x1qe            x1qe       p.u.    Eddy-current reactance of 1q-damper winding for slip =
                                       1p.u. (q-axis)
    r1qe            r1qe       p.u.    Eddy-current resistance of 1q-damper winding for slip =
                                       1p.u. (q-axis)

The synchronous reactances can be obtained as follows:

                                          xd = xl + xad
                                                                                            (177)
                                          xq = xl + xaq

#### 6.6.2 Model equations

The rotor variables are referred to the stator windings and the equations are written using the
rotor reference frame in generator orientation.

In the case of balanced RMS simulation, the available simulated values are positive sequence
complex values. In the case of unbalanced RMS simulation, the available complex phase val-
ues for currents and voltages are first transformed into symmetrical components. For transform-
ing to the dq-reference frame, the variables are shifted by multiplying with the transformation
cos φ − ȷ · sin φ. The voltages and currents available from the EMT simulation are first trans-
formed from instantaneous values in the αβγ system using the Clarke transformation. The
same transformation as above is used for transforming to the dq rotating reference frame.

Based on the equivalent circuit diagrams according to Figure 6.12 to Figure 6.13, the following
differential equations can be derived.
<!-- p.80 -->

The PowerFactory synchronous machine model for RMS simulations uses the rotor currents,
magnetisation fluxes, the speed n and the angle φ as state variables. The EMT model uses two
more state variables (stator fluxes ψd and ψq ).

The stator voltage equations can be described as follows:
                                                               1 dψd
                                   ud = −rstr · id − n · ψq +    ·
                                                              ωn dt
                                                               1 dψq
                                   uq = −rstr · iq + n · ψd +    ·                                  (178)
                                                              ωn dt
                                                      1 dψ0
                                   u0 = −rstr · i0 +     ·
                                                     ωn dt
where n is the speed of the rotor and ωn = 2 · π · fnom is the nominal angular frequency.

The rotor voltage equations for the d-axis and q-axis have the following form:
                                                            1 dψ1d
                                         0 = r1d · i1d +       ·
                                                           ωn        dt
                                                              1 dψ1de
                                         0 = r1de · i1de +        ·
                                                             ωn         dt
                                                                                                    (179)
                                                            1 dψf d
                                      vf d = if d · rf d +      ·
                                                           ωn        dt
                                                              1 dψf de
                                         0 = if de · rf de +       ·
                                                             ωn         dt

                                                         1 dψ1q
                                        0 = r1q · i1q +     ·
                                                        ωn      dt
                                                                                                    (180)
                                                           1 dψ1qe
                                        0 = r1qe · i1qe +     ·
                                                          ωn       dt

For completing the model, the stator and rotor flux linkage equations in the d- and q-axis are
required:
                                             ψd = ψad − xl · id
                                                                                                    (181)
                                             ψq = ψaq − xl · iq

       ψ1d = ψad + xrld · (if d + if de ) + (xrld + x1dc ) · i1de + (xrld + x1dc + x1d ) · i1d
      ψ1de = ψad + xrld · (if d + if de ) + (xrld + x1dc ) · i1d + (xrld + x1dc + x1de ) · i1de
                                                                                                    (182)
       ψf d = ψad + xrld · (i1d + i1de ) + (xrld + xf d ) · (if d + if de )
      ψf de = ψad + (xrld + xf d ) · if d + (xrld + xf d + xf d e) · if de + xrld · (i1d + i1de )

                               ψ1q = ψaq + x1qc · i1qe + (x1qc + x1q ) · i1q
                                                                                                    (183)
                              ψ1qe = ψaq + x1qc · i1q + (x1qc + x1qe ) · i1qe

where ψad and ψaq are the d- and q-axis components of the magnetising flux:
                              ψad = xad · (−id + i1d + i1de + if d + if de )
                                                                                                    (184)
                               ψaq = xaq · (−iq + i1q + i1qe )

The electrical torque is calculated using the stator currents and stator fluxes and the rated power
factor cosn:
                                  iq · ψd − id · ψq
                           te =                                                p.u.                 (185)
                                        cosn
<!-- p.81 -->

##### 6.6.2.1 Equations for the RMS model

The equations from Section 6.6.2 are used for the RMS model where several simplifications
have been made for the stator voltage equations.

The stator dynamics are relatively fast for stability studies. Therefore, for RMS-simulations, the
derivatives of the stator quantities are not considered in the equations. Taking into account this
simplification, the stator voltage Equations 178 can be written as:

                                         ud = −rstr · id − n · ψq
                                                                                            (186)
                                         uq = −rstr · iq + n · ψd

Similar as in the standard PowerFactory RMS model, additional modification can be made to
the model by enabling/disabling the effect of the speed variation on the stator voltages (option
i speedV ar on the Advanced tab of the RMS-Simulation page of TypSym). Depending on the
option selected, Equation 186 is modified as follows:

    • Effect of speed variation considered
      The equations have the form as already presented and the speed is considered in the
      equations.
    • Effect of speed variation neglected
      The speed is set equal to the initial speed in both equations.

The option Considered should not be used for direct motor starting applications since during
starting there is a big difference between the speed of the machine and the network frequency.
The simulated results without this option are similar to the results of the EMT model. For motor
starting applications including variable speed drives the speed effect variation option should be
considered.

For studies where the torque is of true interest, the EMT model is more appropriate.

In the case of unbalanced RMS simulation the same neutral, zero and negative sequence equa-
tions have to be satisfied as in Section 6.1.2.1.

For the unbalanced RMS simulation, the model for asynchronous starting takes into account
also a negative sequence torque into the equation of motion (Equation 100). The electrical
torque te is the sum of the positive and negative sequence torques. The positive sequence
torque te1 is calculated according to 185. The negative sequence torque is calculated as:

                                (r2sy − rstr ) · i22
                        te2 =                                          p.u.                 (187)
                                      cosn

##### 6.6.2.2 Equations for the EMT model

For the EMT model, there are no changes made to the equations presented in Section 6.6.2.

For the EMT simulation, the neutral and zero sequence sequence equations that have to be
satisfied are the same as in Section 6.1.2.2.

When simulating asynchronous starting of a synchronous motor, the rotor angle (see 6.6.2.3)
of the machine is initialised always with the same value when the circuit-breaker of the machine
is open. This yields one of many possible solutions. The DC components of the simulated
variables depend on the rotor position with respect to the terminal voltage where the machine
<!-- p.82 -->

will be connected. The DC components can be varied by changing the initial angle of the
reference (for example: synchronous machine, voltage source, external grid) or by modifying
the execution time of the circuit-breaker closing event.

##### 6.6.2.3 Mechanical Equations, Rotor Angles and Delta Speed Input Signal

The mechanical equations, together with the definitions for mechanical torque, damping torque
and acceleration time constant, are described in Section 6.1.2.3.

The rotor angle definitions are identical to the definitions presented in Section 6.1.3.

The functionality of the delta speed input signal dw is given in Section 6.1.6.

##### 6.6.2.4 Saturation and parameter dependency

The model described so far is a purely linear model not considering any saturation effects. Gen-
erally, there exists saturation for all reactances of the synchronous machine model. However,
for the purpose of system analysis, main flux saturation can be considered in the model by
considering saturation of the mutual (magnetising) reactances xad and xaq .

The main-flux saturation and the available options are as described in Section 6.1.4.

The saturation of stator leakage reactance is a current-dependent saturation, i.e. high currents
after short-circuits will lead to a saturation effect of the leakage reactance. The modelling of
the current dependency of the stator leakage reactance is supported by this model of the syn-
chronous machine in PowerFactory. The data can be entered using tabular input of point-pairs
of current and reactance. The data is then transformed to a smoothed curve with a piece-wise
linear function using the dependency curve smoothing factor.

On every simulation step the stator reactance is determined from the curve for a specific value
of the magnitude of the dq-stator current (zero sequence current is neglected):
                                                  q           
                                   xl = xl curve     i2d + i2q                            (188)

The additional impedance branches that are introduced to represent eddy-current effects, have
parameters (x1de , r1de , xf de , rf de , x1qe and r1qe ) that are multiplied with the square root of the slip
√
  slip. The values entered for this parameters in TypSym need to be for slip = 100%. Internally
the values are being kept and the dependent parameters are always updated according to:
                                                                   p
                                          x1de = x1de slip100% · slip
                                                                   p
                                           r1de = r1de slip100% · slip
                                                                   p
                                          xf de = xf de slip100% · slip
                                                                   p                                    (189)
                                           rf de = rf de slip100% · slip
                                                                   p
                                          x1qe = x1qe slip100% · slip
                                                                   p
                                           r1qe = r1qe slip100% · slip

A threshold for the minimum slip is defined by using the parameter slipmin . By setting this
parameter to 100%, the parameter dependency can be neglected.
<!-- p.83 -->

##### 6.6.2.5 Excitation system interfacing

Please refer to Section 6.1.5.

#### 6.6.3 Integrated AVR for Motor Starting

Refer to Section 6.1.7.

#### 6.6.4 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.6.4.1 Stability Model (RMS)

                           Table 6.38: Input Definition of the RMS-Model

        Input Signal     Symbol     Description                                             Unit
        ve               ve         Excitation voltage                                      p.u.
        pt                          Turbine power                                           p.u.
        xmdm                        Torque input                                            p.u.
        fref             fref       Reference frequency                                     p.u.
        freflocal                   Reference frequency of local reference machine          p.u.
        dw                          Delta speed                                             p.u.

                       Table 6.39: State Variables Definition of the RMS-Model

        Parameter      Symbol     Description                                               Unit
        i1d            i1d        Current in 1d-damper winding, d-axis                      p.u.
        i1de           i1de       Eddy-current in 1d-damper winding, d-axis                 p.u.
        ifd            if d       Current in field winding (excitation flux), d-axis        p.u.
        ifde           if de      Eddy-current in field winding (excitation flux), d-axis   p.u.
        i1q            i1q        Current in 1q-damper winding, q-axis                      p.u.
        i1qe           i1qe       Eddy-current in 1q-damper winding, q-axis                 p.u.
        psiad          ψad        Magnetisation flux, d-axis                                p.u.
        psiaq          ψaq        Magnetisation flux, q-axis                                p.u.
        speed          n          Speed                                                     p.u.
        phi            φ          Rotor position angle                                      rad
<!-- p.84 -->

                            Table 6.40: Output Definition of the RMS-Model

     Parameter      Symbol        Description                                                  Unit
     ut             ut            Terminal Voltage                                             p.u.
     utr                          Terminal Voltage, Real Part                                  p.u
     uti                          Terminal Voltage, Imaginary Part                             p.u.
     pgt                          Electrical Power (based on rated active power)               p.u.
     ie             ie            Excitation Current (in non-reciprocal p.u. system)           p.u.
     xphi                         Rotor Angle (xphi = phi)                                     rad
     xspeed                       Speed (xspeed = speed)                                       p.u.
     xme            te            Electrical Torque                                            p.u.
     xmt            tm            Mechanical Torque                                            p.u.
     cur1           |it |         Positive-Sequence Current, Magnitude                         p.u.
     cur1r                        Positive-Sequence Current, Real Part                         p.u.
     cur1i                        Positive-Sequence Current, Imaginary Part                    p.u.
     P1                           Positive-Sequence, Active Power                              MW
     Q1                           Positive-Sequence, Reactive Power                            Mvar
     fe                           Frequency Output (f e = xspeed)                              p.u.
     outofstep                    Out of step (pole slip) is “1” if generator is out of step
                                  and “0” otherwise

##### 6.6.4.2 EMT-Model

                             Table 6.41: Input Definition of the EMT-Model

                         Input Signal    Symbol       Description            Unit
                         ve              ve           Excitation Voltage     p.u.
                         pt                           Turbine Power          p.u.
                         xmdm                         Torque Input           p.u.
                         dw                           Delta speed            p.u.

                     Table 6.42: State Variables Definition of the EMT-Model

     Parameter      Symbol        Description                                                  Unit
     i1d            i1d           Current in 1d-damper winding, d-axis                         p.u.
     i1de           i1de          Eddy-current in 1d-damper winding, d-axis                    p.u.
     ifd            if d          Current in field winding (excitation flux), d-axis           p.u.
     ifde           if de         Eddy-current in field winding (excitation flux), d-axis      p.u.
     i1q            i1q           Current in 1q-damper winding, q-axis                         p.u.
     i1qe           i1qe          Eddy-current in 1q-damper winding, q-axis                    p.u.
     psiad          ψad           Magnetisation flux, d-axis                                   p.u.
     psiaq          ψaq           Magnetisation flux, q-axis                                   p.u.
     psid           ψd            Stator flux, d-axis                                          p.u.
     psiq           ψq            Stator flux, q-axis                                          p.u.
     speed          n             Speed                                                        p.u.
     phi            φ             Rotor position angle                                         rad
<!-- p.85 -->

                             Table 6.43: Output Definition of the EMT-Model

      Parameter      Symbol        Description                                          Unit
      ut             ut            Terminal Voltage                                     p.u.
      utr                          Terminal Voltage, Real Part                          p.u
      uti                          Terminal Voltage, Imaginary Part                     p.u.
      pgt                          Electrical Power (based on rated active power)       p.u.
      ie             ie            Excitation Current (in non-reciprocal p.u. system)   p.u.
      xphi                         Rotor Angle (xphi = phi)                             rad
      xspeed         n             Speed (xspeed = speed)                               p.u.
      xme            te            Electrical Torque                                    p.u.
      xmt            tm            Mechanical Torque                                    p.u.
      cur1           |it |         Positive-Sequence Current, Magnitude                 p.u.
      cur1r                        Positive-Sequence Current, Real Part                 p.u.
      cur1i                        Positive-Sequence Current, Imaginary Part            p.u.
      P1                           Positive-Sequence, Active Power                      MW
      Q1                           Positive-Sequence, Reactive Power                    Mvar
      fe                           Frequency Output (f e = xspeed)                      p.u.
<!-- p.86 -->

### 6.7 Single-phase model

Single-phase synchronous machines in the high-power range are mainly used as generators for
the railway power supply in some countries [12]. The development of the single-phase dynamic
models was supported by [16].

The rotor d-axis is modelled by two rotor loops representing the excitation (field) winding and
the 1d-damper winding. The q-axis is modelled using one 1q-damper winding.

#### 6.7.1 Input Parameters

The input parameters for the single-phase machine are the same as for the standard salient
machine model without the xrlq parameter. Please refer to subsection 6.1.1 of Section Power-
Factory Standard Model.

The input resistances and reactances of a single-phase machine have double the values of a
three-phase machines, whereas the time constants have the same values (please see Section
A).

Note on the determination of the mutual magnetizing reactances: While the definition for the
mutual magnetizing reactances for three-phase machines is xad = 3/2 · (lh + lh2) and xaq =
3/2 · (lh − lh2), for the single-phase machine is xad = 1/2 · (lh + lh2) and xaq = 1/2 · (lh − lh2).
For both machines lh is the mean value of the magnetizing inductance and lh2 is the amplitude
of the second harmonic of the magnetizing inductance for one stator phase. If measured the
inductance of a stator phase is in front of a rotor pole lh + lh2 + xl and in between rotor poles
lh − lh2 + xl.

#### 6.7.2 Model equations

The rotor variables are referred to the stator windings and the equations are written using the
rotor reference frame in generator orientation.

In the case of unbalanced RMS simulation, the available complex phase values for currents
and voltages are first transformed into symmetrical components. For transforming to the dq-
reference frame, the variables are shifted by multiplying with the transformation cos φ − ȷ · sin φ.
The voltages and currents available from the EMT simulation are first transformed from instan-
taneous values in the αβγ system using the Clarke transformation. The same transformation
as above is used for transforming to the dq rotating reference frame.

##### 6.7.2.1 Equations for the RMS model

The stator dynamics are relatively fast for stability studies. Therefore, for RMS-simulations, the
derivatives of the stator quantities are not considered in the equations. Taking into account this
simplification, the stator voltage equations can be written as:

                                       ud = −rstr · id − n · ψq
                                                                                              (190)
                                       uq = −rstr · iq + n · ψd

Similar as in the standard PowerFactory RMS model, additional simplification can be made to
the model by modifying the effect of the speed variation on the stator voltages (option located
on the Advanced tab of the RMS-Simulation page of the TypSym edit dialog). Depending on
the option selected, Equation 190 is modified as follows:
<!-- p.87 -->

    • Effect of speed variation considered
      The equations have the form as already presented and the speed is considered in the
      equations.
    • Effect of speed variation neglected
      The speed is set equal to the initial speed in both equations. It is assumed that the speed
      changes are small and they don’t have a big effect on the stator voltage [11]. The model
      is then valid for speed deviations around initial speed.

Using the reactance matrix:

                               x2                               x2ad
                                                                                                  
           xad + xrl + x1d − ad                   xad + xrl −                      0
          
                             2 · xd                           2 · xd                          
                                                                                               
                             2
                          x                                        x2                         
      X =  xad + xrl − ad                     xad + xrl + xf d − ad               0                   (191)
                                                                                              
                          2 · xd                                   2 · xd
                                                                                               
                                                                                              
                                                                                              
                                                                                            2 
                                                                                          xaq
                      0                                     0               xaq + x1q −
                                                                                          2 · xq

the following relationship between the fluxes and the rotor currents can be written:

                                         xad                
                                     ψ1d −      · ψd          i1d
                                        2 · xd              
                                 ψ − xad · ψ 
                                                            
                                                   d  = X · if d                                    (192)
                                                              
                                  fd 2 · x
                                             d              
                                         xaq                
                                   ψ1q −        · ψq          i1q
                                         2 · xq

where:

                                                           xad
                                                 xd = xl +
                                                            2                                          (193)
                                                           xaq
                                                 xq = xl +
                                                            2

The rotor currents can be now expressed using the inverse of the reactance matrix B = X−1
as:

                                                      xad         
                                     i1d                 ψ1d − · ψd
                                                     2 · xd       
                                               ψ − xad · ψ 
                                                                  
                                 if d  = B ·  f d 2 · x                                             (194)
                                  
                                                                   d
                                                          d       
                                                      xaq         
                                  i1q            ψ 1q −        · ψ q
                                                        2 · xq

The stator flux equations in the d- and q-axis have the following form:

                                 ψd = −xd · id + xad · (i1d + if d )
                                                                                                       (195)
                                 ψq = −xq · iq + xaq · iaq
<!-- p.88 -->

The rotor flux derivatives equations in the d- and q-axis have the following form:
                                     dψf d
                                           = (vf d − rf d · if d ) · ωn
                                      dt
                                     dψ1d
                                           = −r1d · i1d · ωn                                    (196)
                                      dt
                                     dψ1q
                                           = −r1q · i1q · ωn
                                      dt

The electrical torque is calculated using the stator currents and stator fluxes and the rated power
factor cosn:
                               iq · ψd − id · ψq
                          te =                                         p.u.                    (197)
                                     cosn

##### 6.7.2.2 Equations for the EMT model

The stator voltage equation used for the EMT model is the following:
                                                             1 dψs
                                       us = −rstr · is +       ·                                (198)
                                                            ωn dt
where ωn = 2 · π · fnom is the nominal angular frequency.

The rotor voltage equations for the d-axis and q-axis have the following form:
                                                dψad                  di1d          dif d
                        0 = r1d · i1d · ωn +         + (xrl + x1d ) ·      + xrl ·
                                                 dt                    dt            dt
                                                dψad         di1d                   dif d
                 vf d · ωn = rf d · if d · ωn +      + xrl ·      + (xrl + xf d ) ·             (199)
                                                 dt           dt                     dt
                                                dψaq         di1q
                         0 = r1q · i1q · ωn +        + x1q ·
                                                 dt           dt

The stator and rotor flux equations in the d- and q-axis are:
                                       ψs = ψd · cos φ − ψq · sin φ
                                        0 = ψd · sin φ + ψq · cos φ
                                                                                                (200)
                                       ψd = ψad − xl · id
                                       ψq = ψaq + xl · iq

                               ψ1d = ψad + (xrl + x1d ) · i1d + xrl · if d
                              ψf d = ψad + xrl · i1d + (xrl + xf d ) · if d                     (201)
                               ψ1q = ψaq + x1q · i1q

where ψad and ψaq are the d- and q-axis components of the magnetising flux:
                                    ψad = xad · (−id + i1d + if d )
                                                                                                (202)
                                    ψaq = xaq · (−iq + i1q )

The electrical torque is calculated as the sum of the partial derivatives of the flux equations
versus the angle times the current flowing in the winding:
           te = −2 · ((xad − xaq )/2 · sin(2φ + π) · i2s − xad · cos(φ + π/2) · is · if d
                                                                                                (203)
                       − xad · cos(φ + π/2) · is · i1d + xaq · sin(φ + π/2) · is · i1q )/cosn
where cosn is the rated power factor.
<!-- p.89 -->

##### 6.7.2.3 Mechanical Equations, Rotor Angles and Delta Speed Input Signal

The mechanical equations, together with the definitions for mechanical torque, damping torque
and acceleration time constant is described in Section 6.1.2.3.

#### 6.7.3 Saturation

Saturation is not supported by the single-phase machine model.

#### 6.7.4 Excitation system interfacing

Refer to Section 6.1.5.

#### 6.7.5 Inputs/Outputs/State Variables of the Dynamic Model

##### 6.7.5.1 Stability Model (RMS)

                           Table 6.44: Input Definition of the RMS-Model

        Input Signal     Symbol     Description                                      Unit
        ve               ve         Excitation voltage                               p.u.
        pt                          Turbine power                                    p.u.
        xmdm                        Torque input                                     p.u.
        fref             fref       Reference frequency                              p.u.
        freflocal                   Reference frequency of local reference machine   p.u.
        dw                          Delta speed                                      p.u.

                       Table 6.45: State Variables Definition of the RMS-Model

                   Parameter      Symbol     Description                   Unit
                   psifd          ψf d       Field (excitation) flux       p.u.
                   psi1d          ψ1d        Flux in 1d-damper winding     p.u.
                   psi1q          ψ1q        Flux in 1q-damper winding     p.u.
                   psid           ψd         Stator Flux, d-axis, d-axis   p.u.
                   psiq           ψq         Stator Flux, q-axis           p.u.
                   speed          n          Speed                         p.u.
                   phi            φ          Rotor position angle          rad
<!-- p.90 -->

                            Table 6.46: Output Definition of the RMS-Model

      Parameter       Symbol        Description                                              Unit
      pgt                           Electrical Power (based on rated active power)           p.u.
      ie              ie            Excitation Current (in non-reciprocal p.u. system)       p.u.
      xphi                          Rotor Angle (xphi = phi)                                 rad
      xspeed                        Speed (xspeed = speed)                                   p.u.
      xme             te            Electrical Torque                                        p.u.
      xmt             tm            Mechanical Torque                                        p.u.
      fe                            Frequency Output (f e = xspeed)                          p.u.
      outofstep                     Out of step (pole slip) is “1” if generator is out of
                                    step and “0” otherwise

##### 6.7.5.2 EMT-Model

                             Table 6.47: Input Definition of the EMT-Model

                       Input Signal       Symbol     Description            Unit
                       ve                 ve         Excitation Voltage     p.u.
                       pt                            Turbine Power          p.u.
                       xmdm                          Torque Input           p.u.
                       dw                            Delta speed            p.u.

                      Table 6.48: State Variables Definition of the EMT-Model

          Parameter        Symbol    Description                                            Unit
          i1d              i1d       Current in 1d-damper winding, d-axis                   p.u.
          ifd              if d      Current in field winding (excitation flux), d-axis     p.u.
          i1q              i1q       Current in 1q-damper winding, q-axis                   p.u.
          psiad            ψad       Magnetisation flux, d-axis                             p.u.
          psiaq            ψaq       Magnetisation flux, q-axis                             p.u.
          psid             ψd        Stator flux, d-axis                                    p.u.
          psiq             ψq        Stator flux, q-axis                                    p.u.
          psis             ψs        Stator flux                                            p.u.
          speed            n         Speed                                                  p.u.
          phi              φ         Rotor position angle                                   rad

                            Table 6.49: Output Definition of the EMT-Model

      Parameter       Symbol        Description                                              Unit
      pgt                           Electrical Power (based on rated active power)           p.u.
      ie              ie            Excitation Current (in non-reciprocal p.u. system)       p.u.
      xphi                          Rotor Angle (xphi = phi)                                 rad
      xspeed          n             Speed (xspeed = speed)                                   p.u.
      xme             te            Electrical Torque                                        p.u.
      xmt             tm            Mechanical Torque                                        p.u.
      fe                            Frequency Output (f e = xspeed)                          p.u.
<!-- p.91 -->

## 7 References

 [1] M. Canay. Equivalent Circuits of Synchronous Machines for Calculating Quantities of
     the Rotor during Transient Processes and Asynchronous Starting Part I. Turbogenerators.
     Brown Boveri Rev., 2, 1969.
 [2] M. Canay. Equivalent Circuits of Synchronous Machines for Calculating Quantities of the
     Rotor during Transient Processes and Asynchronous Starting Part II. Salient-Pole Ma-
     chines. Brown Boveri Rev., 3, 1970.
 [3] M. Canay. Asynchronous starting of synchronous machines with or without rectifiers in the
     field circuit. Proceedings IEE, 119(12), 1972.
 [4] M. Canay. Determination of model parameters of synchronous machines. IEE Proceedings
     B, 130(2), 1983.
 [5] M. Canay. Physical significance of sub-subtransient quantities in dynamic behaviour of
     synchronous machines. Proceedings IEE, 135(6), 1988.
 [6] P. Dandeno and J. Service. Experience with translation of turbogenerator operational test
     data and corresponding d and q axis stability models, into standard inductance and time
     constant forms. PSCC, 1990.
 [7] R. De Doncker, D. W.J. Pulle, and A. Veltman. Advanced Electrical Drives: Analysis, Mod-
     eling, Control. Springer, second edition, 2020.
 [8] IEEE. Guide for Synchronous Generator Modelling Practices and Applications in Power
     System Stability Analyses. Technical Report 1110-2002, IEEE, 2002.
 [9] I.Erlich and G.Rasulyar. Quasistationäre Synchronmaschinenmodelle zur Simulation elek-
     tromechanischer Ausgleichsvorgänge. Elektrie, Berlin, 47(9), 1993.
[10] P. Krause, O. Wasynczuk, S. Sudhoff, and S. Pekarek. Analysis of Electric Machinery and
     Drive Systems. Wiley, 2013.

[11] Prabha Kundur. Power System Stability and Control. McGraw-Hill, Inc, 1994.
[12] Germar Müller and Bernd Ponick. Theorie elektrischer Maschinen. WILEY-VCH, 2009.
[13] Ontario Hydro. Determination of Synchronous Machine Stability Study Constants, Volume
     2. Technical Report EL-1424-V2, EPRI, 1980.

[14] B. Oswald.          Netzberechnung 2:      Berechnung transienter         Vorgänge    in
     Elektroenergieversorgungs-netzen. VDE-Verlag, 1 edition, 1996.
[15] B. Oswald. Berechnung von Drehstromnetzen: Berechnung stationärer und nichtsta-
     tionärer Vorgänge mit Symmetrischen Komponenten und Raumzeigern. Springer Vieweg,
     2 edition, 2013.

[16] Schweizerische Bundesbahnen SBB AG.
[17] WECC. White Paper on GENQEC Model in Power System Studies. Technical report,
     WECC, August 12, 2021.
[18] M. Winkler and B. Oswald. Ermittlung und Dokumentation der Modellparameter für die
     Simulation des nichtstationären Betriebsverhaltens von Elektroenergiesystemen. Wis-
     senschaftliche Zeitschrift der Technischen Universität Dresden, 37(4), 1988.
<!-- p.92 -->

## Appendices

## A Base values for single- and three-phase machines

The impedance base is calculated using the rated voltage and rated apparent power as:
                                       ugn2
                           Zbase =                                [Ω]                     (204)
                                       sgn
where:

    • For three-phase machines:
        – sgn is the rated three-phase apparent power.
         – ugn is the rated line-line voltage.
    • For single-phase machines:
        – sgn is the rated single-phase apparent power.
         – ugn is the rated line-line voltage for phase to phase connections and the rated line-
           ground voltage for phase to neutral connections.
      According to [12], the behaviour of the single-phase machine can be derived from the
      single-phase operation of a three-phase machine. Impedances of a single-phase machine
      have double the values of the impedances of a three-phase machine loaded between two
      phases. So, if a three-phase machine with equal base voltage and apparent power is used
      in two phase mode, the resistances and reactances have to be set to half of the values of
      the single phase machine. The transient and subtransient time constants have the same
      value.

The rotor variables are referred to the stator side.

The base torque is the ratio between the electrical active power and the nominal mechanical
angular frequency:
                                  sgn · cosn · 1e6
                        tbase =                                         Nm                (205)
                                     ωmech n

                                     ωn
                      ωmech n =                                 mech.rad/s                (206)
                                  polepairs
where the nominal angular frequency ωn is calculated using the nominal frequency F nom:

                        ωn = 2π · F nom                        elec.rad/s                 (207)

The base flux is the ratio of the peak line-earth voltage and the nominal angular frequency:
                                  √        ugn · 1e3
                                      2·      √
                                                3
                        ψbase =                                         Wb                (208)
                                            ωn

When an inductance is given in H, the reactance in p.u. can be calculated as:
                                  ωn · L
                            x=                                   p.u.                     (209)
                                  Zbase
<!-- p.93 -->

## B Additional calculation parameters (RMS/EMT simulation)

In this appendix, the calculation of some additional parameters available for the RMS and EMT
models is presented:

    • P tspin is the Total Turbine Power of Area in MW and is calculated using all machines
      belonging to a synchronous area as:
                                           Synch.area
                                              X
                               P tspin =                (pt · sgn · cosn · ngnum)                (210)
                                            ElmSym

    • P nomspin is the Total Nominal Power of Spinning Machines in Area in MW and is calcu-
      lated using all machines belonging to a synchronous area as:
                                              Synch.area
                                                 X
                               P nomspin =                 (sgn · cosn · ngnum)                  (211)
                                               ElmSym

    • P maxspin is the Total Maximum Power of Spinning Machines in Area in MW and is calcu-
      lated using all machines belonging to a synchronous area as:
                                                         Synch.area
                                                            X
                                        P maxspin =                   P max                      (212)
                                                          ElmSym

      where P max is the smaller value between P max uc · ngnum and sgn · cosn · pmaxratf ·
      ngnum.
    • P resspin is the Spinning Reserve of Area in MW and is calculated using all machines
      belonging to a synchronous area as:

                                       P resspin = P maxspin − P tspin                           (213)

    • T agav is the System Inertia of Area in s and is calculated using all machines belonging to
      a synchronous area as:
                                                                    
                               Synch.area
                                   X

                    T agav =             (T ag · sgn · cosn · ngnum) P nomspin           (214)
                                  ElmSym

    • dorhz is the Speed Deviation in Hz and is calculated as:

                                       dorhz = (speed + dw − 1) · Fnom                           (215)

    • ve rated is the rated excitation voltage in p.u. (non-reciprocal system). It is calculated
                                                                                          √      in the
      same manner as ve but for 1p.u. rated voltage, rated load current of cosn − ȷ · 1 − cosn2 ,
      nominal speed and saturation.

Table B.1 lists the parameters used in the parameter calculation.
