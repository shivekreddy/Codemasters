# PowerFactory 2025 Technical Reference: Static Generator (ElmGenstat)

Source: `TechRef_StaticGenerator.pdf`, DIgSILENT PowerFactory 2025, 64 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.7)
- 2 Basic Data (p.8)
  - 2.1 General (p.8)
  - 2.2 Zero/Negative Sequence Model / Neutral Conductor (p.8)
- 3 Load Flow Analysis (p.10)
  - 3.1 Local Controller Options (p.10)
    - 3.1.1 Const. V (p.10)
    - 3.1.2 Voltage Q-Droop control (p.11)
    - 3.1.3 Voltage Iq-Droop (p.12)
    - 3.1.4 Const. Q (p.14)
    - 3.1.5 Q(P)-Characteristic (p.15)
    - 3.1.6 Q(V)-Characteristic (p.15)
    - 3.1.7 Const. cosphi (p.17)
    - 3.1.8 cosphi(P)-Characteristic (p.17)
  - 3.2 Static Generator as Slack (p.18)
    - 3.2.1 Grid-following and grid-forming static generator (p.18)
    - 3.2.2 Force voltage angle control (const. phi) (p.19)
  - 3.3 External Station Controller (p.19)
  - 3.4 Wind Speed Input for Wind Generators (p.19)
  - 3.5 Primary frequency bias (p.20)
  - 3.6 Reactive Power Limits (p.21)
    - 3.6.1 Applying Mvar Limits Curve from Operational Library (p.21)
  - 3.7 Active Power Limits (p.21)
  - 3.8 Automatic Dispatch (p.22)
  - 3.9 Negative Sequence (p.22)
- 4 Short-Circuit Analysis (p.23)
  - 4.1 VDE/IEC Short-Circuit (p.23)
    - 4.1.1 No Short-Circuit Contribution (p.24)
    - 4.1.2 Static Converter-Fed Drive (p.24)
    - 4.1.3 Equivalent Synchronous Machine (p.24)
    - 4.1.4 Doubly Fed Asynchronous Generator (p.25)
    - 4.1.5 Full Size Converter (p.27)
    - 4.1.6 Externally Modelled Unit Transformer (p.28)
  - 4.2 Complete Short-Circuit (p.29)
    - 4.2.1 Equivalent Synchronous Machine (p.30)
    - 4.2.2 Dynamic Voltage Support (p.32)
    - 4.2.3 Doubly Fed Asynchronous Generator (p.33)
    - 4.2.4 Full Size Converter (p.34)
    - 4.2.5 Constant Current Injection (p.35)
  - 4.3 ANSI Short-Circuit (p.38)
    - 4.3.1 No Short-Circuit Contribution (p.38)
    - 4.3.2 Equivalent Synchronous Machine (p.39)
  - 4.4 IEC 61363 (p.40)
- 5 Harmonics and Frequency Sweep Analysis (p.41)
  - 5.1 Harmonic Load Flow (p.41)
  - 5.2 Norton Equivalent Current Source (const.I) (p.41)
    - 5.2.1 Operational Dependent Harmonic Sources (TypHmcopcur) (p.42)
  - 5.3 Thevenin Equivalent Voltage Source (const.V) (p.42)
    - 5.3.1 Operational Dependent Harmonic Voltages (TypHmcopvolt) (p.43)
  - 5.4 Flicker Contribution (p.43)
  - 5.5 Frequency Dependencies (p.43)
    - 5.5.1 Operational Dependent Frequency Characteristic (p.45)
- 6 RMS Simulation (p.46)
  - 6.1 Behaviour when part of an isolated area (p.46)
    - 6.1.1 Constant impedance or Constant power model (p.46)
    - 6.1.2 Current or Voltage source model (p.47)
  - 6.2 Current source model (p.47)
    - 6.2.1 Negative sequence (p.48)
  - 6.3 Voltage source model (p.49)
    - 6.3.1 Negative sequence (p.50)
    - 6.3.2 Zero sequence (p.50)
    - 6.3.3 Reference element model (p.51)
  - 6.4 Constant impedance model (p.51)
    - 6.4.1 Negative sequence (p.51)
    - 6.4.2 Zero sequence (p.52)
  - 6.5 Constant power model (p.52)
    - 6.5.1 Negative sequence (p.52)
- 7 EMT Simulation (p.53)
  - 7.1 Behaviour when part of an isolated area (p.53)
  - 7.2 Current controlled voltage source model (p.54)
  - 7.3 Current source model (p.55)
  - 7.4 Phase current source model (p.55)
  - 7.5 Voltage source model (p.56)
    - 7.5.1 Reference element model (p.56)
- 8 Minimum operation voltage in the RMS/EMT models (p.58)
- 9 Input/output definition of dynamic models (p.59)
  - 9.1 Stability model (RMS) (p.59)
    - 9.1.1 Current source model (p.59)
    - 9.1.2 Voltage source model (p.59)
    - 9.1.3 Constant impedance model (p.60)
    - 9.1.4 Constant power model (p.60)
  - 9.2 EMT model (p.61)
    - 9.2.1 Current source model - current controlled voltage source (p.61)
    - 9.2.2 Current source model for positive and negative sequence (p.61)
    - Pure current source Model (when iin_a is connected) (p.61)
    - Voltage source model (p.61)

---
<!-- p.7 -->

## 1 General Description

The ElmGenstat is an easy-to-use model of any kind of three- or single-phase static generator.
Applications are:

    • Photovoltaic Generators
    • Fuel Cells
    • Storage devices

    • HVDC Terminals
    • Reactive Power Compensators
    • Wind Generators

Wind generators, which are connected through a full-size converter to the grid, can also be
modelled as static generators, because the behaviour of the plant (from the view of the grid
side) is determined by the converter.

Note: There is a dedicated photovoltaic element (ElmPvsys) available in PowerFactory. This
     element can calculate its active power for the load flow via the geographic location, date,
     time and used technique (tracking, material..).
<!-- p.8 -->

## 2 Basic Data

The Basic Data page is split up into the General input tab and the tab for the Zero Sequence/Neutral
Conductor data.

### 2.1 General

On the general tab the connection technology (3Ph, 3Ph-E, 1Ph Ph-E, 1Ph Ph-N) can be se-
lected. The options shown on the second tab depend on the technology selection.

The number of parallel units can be entered, as well as the MVA rating of a single generator. In
general, the total MW and Mvar outputs of the static generator will be the dispatch of a single
generator multiplied by the number of parallel units. In the specific case of the Wind Generator
category, the output will additionally be affected by the Wind Generation Scaling Factor of the
zone to which it belongs.

The Control strategy can be selected as Grid-forming or Grid-following. A Grid-forming static
generator is considered as a slack candidate in load flow and simulations.

### 2.2 Zero/Negative Sequence Model / Neutral Conductor

The input options for the neutral connection as well as for the zero sequence impedance are
depending on the selected technology on the General tab.

For the technologies 3Ph-E, 1Ph Ph-E, 1Ph Ph-N it is possible to select how the neutral con-
ductor should be connected. The options are:

    • None
    • At terminal (ABC-N)
    • Separate terminal

The zero sequence is only considered for the technology 3Ph-E. For all other technology options
the zero-sequence current is set to zero.

Input Parameter:

    • r0: Zero-sequence Resistance in p.u.
    • x0: Zero-sequence Reactance in p.u.

The negative sequence is only considered for technologies 3Ph and 3Ph-E. For all other tech-
nology options the negative-sequence current is set to zero. If the available input to control the
negative sequence current are not connected, a constant impedance model is considered. The
input parameters for the negative sequence impedance is located on the Load Flow/Advanced
page. The default value is 99999 p.u. (i.e. negative sequence current equal to 0). For fur-
ther details on how to control the negative sequence currents, refer to section 3.9 for load flow
calculation and to each model subsubsection in RMS calculation.

Input Parameter:

    • r2: Negative-sequence Resistance in p.u.
<!-- p.9 -->

    • x2: Negative-sequence Reactance in p.u.

               Figure 2.1: Negative-Sequence Model for 3Ph and 3Ph-E technology

                       Figure 2.2: Zero-Sequence Model for technology 3Ph-E
<!-- p.10 -->

## 3 Load Flow Analysis

The dispatch of the static generator can be entered directly as active and reactive power or by
changing the input mode as combination of two parameters P, Q, S or cos(phi).

The active power can be limited as described in Section 3.7.

### 3.1 Local Controller Options

The local controller can be set to one of the following different modes (which are described in
the following sub-chapters):

    • Const. V
    • Voltage Q-Droop
    • Voltage Iq-Droop

    • Const. Q
    • Q(P)-Characteristic
    • Q(V)-Characteristic

    • Const. cosphi
    • cosphi(P)-Characteristic

#### 3.1.1 Const. V

This option corresponds to a PV bus type and its block diagram is shown in Figure 3.1 (second
option P,U) where P and U are controlled.

Voltage control is done locally, i.e. the reactive power output of the generator is controlled to
achieve the specified local voltage at its terminal. The dispatched active power output is kept
constant. The reactive power will be increased or decreased till either the voltage set point or
the reactive power limit (if the option Consider Reactive Power Limits in the Load Flow command
is enabled) is reached.

When this option is selected, the voltage set-point box is enabled and its value must be entered.
<!-- p.11 -->

                                Figure 3.1: Local Controller - Options

#### 3.1.2 Voltage Q-Droop control

Figures 3.1 and 3.2 describe the possibilities for this option. Figure 3.1 includes the alternative
to control U and droop function.

The droop control corresponds to a proportional control. This means the amount of reactive
power is calculated in proportion to the deviation from the voltage set-point entered in the ele-
ment. The droop control can be used if several voltage controlling machines are placed close
together.

                                       dusetpoint

                                           +       dudroop               Q
                           usetpoint   +                     Qdroop
                                           -
                                               u
                                 Figure 3.2: Voltage Q-Droop Control

When set to voltage q-droop control, a droop value can be entered. The voltage at the local
busbar is then controlled according to the equations below. The equation is shown graphically
in Figure 3.3. When the load option Consider reactive power limits is enabled, the voltage limits
uspmax and uspmin are considered.

It can be inferred that a droop value of 1% and a voltage deviation of 0.01 p.u. result in an
additional reactive power of 100% of the rated apparent power of the generator. Similarly, a
droop value of 2% and the same voltage deviation of 0.01 p.u. result in an additional reactive
power of 50% of the rated apparent power of the generator.
<!-- p.12 -->

                                u′ = usetpoint + dusetpoint − ∆udroop                        (1)
                                     
                                                      ′
                                     uspmax if u > uspmax
                                     
                                u = uspmin if u′ < uspmin                                    (2)
                                      ′
                                                  if u′ >= uspmin & us <= uspmax
                                     
                                       u
                                 Q − Qsetpoint
                       ∆udroop =                                                             (3)
                                     Qdroop
                                 Sr · 100
                        Qdroop =                                                             (4)
                                 ddroop

where:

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

                                   Figure 3.3: Voltage Q-Droop Control

#### 3.1.3 Voltage Iq-Droop

The block diagram for this option is shown in Figure 3.4. When the load option Consider reactive
power limits is enabled, the voltage limits uspmax and uspmin are considered.
<!-- p.13 -->

The Voltage Iq-Droop control corresponds to a reactive current controller, in which the reactive
current is calculated in proportion to the deviation from the voltage set point entered in the
element.

                                          dusetpoint

                                             +          dudroop             Iq
                           usetpoint     +                         Kdroop
                                             -
                                                 u
                                   Figure 3.4: Voltage Iq-Droop Control

The voltage reactive current droop in p.u. is based on the rated active current of the machine
and calculated as follows:

                                u′ = usetpoint + dusetpoint − ∆udroop                        (5)
                                     
                                                      ′
                                     uspmax if u > uspmax
                                     
                                u = uspmin if u′ < uspmin                                    (6)
                                      ′
                                                  if u′ >= uspmin & us <= uspmax
                                     
                                       u
                                 Iq − Iqsetpoint
                       ∆udroop =                                                             (7)
                                  Kdroop · Ipr
                                   100
                        Kdroop =                                                             (8)
                                 ddroop

with the reactive current setpoint:

                                                         qgini · ngnum
                                        Iqsetpoint =       √                                 (9)
                                                             3 · Unom

and with the rated active current:

                                                     sgn · ngnum · cosn
                                         Ipr =             √                               (10)
                                                             3 · Ur

Where:

    • u is the actual voltage value at the terminal
    • usetpoint is the specified voltage setpoint
    • uspmax , uspmin is the max. and min. voltage setpoint
    • ∆udroop is the voltage deviation

    • dusetpoint is the voltage signal coming from the station controller, when the station con-
      troller is set to Voltage Setpoint Adaptation method, otherwise is zero by default. Please
      consult the Technical Reference of the Station Controller
<!-- p.14 -->

    • Iq is the reactive current output of the machine in kA

    • Iqsetpoint is the reactive current setpoint of the machine in kA
    • Kdroop is the gain
    • ddroop is the voltage droop value specified in percentage

    • qgini is the reactive power setpoint in MVA
    • ngnum is the number of parallel units
    • Unom is the nominal voltage of the corresponding connected busbar in kV
    • Ur is the rated voltage of the machine in kV (Ur = Unom )

    • Ipr is the rated active current in kA
    • sgn is the rated apparent power in MVA
    • cosn is the rated power factor

                                Figure 3.5: Voltage Iq-Droop Control

The dispatched reactive current is calculated by using the nominal voltage of the connected
busbar instead of the rated voltage of the machine.

#### 3.1.4 Const. Q

This option corresponds to a PQ bus type and its block diagram is shown in Figure 3.1 (first
option P,cos(phi)) where P, cos(phi), U and droop are controlled.

With this type of control, the user can specify active and reactive power outputs at which the
static generator will be operated. The way to specify these values will depend on the Input Mode
selected for the dispatch.

The voltage and droop value boxes are disabled for the Power Factor control option. Psum and
Qsum will be controlled in unbalanced load flow.
<!-- p.15 -->

#### 3.1.5 Q(P)-Characteristic

The Q(P) characteristic is a reactive power control and follows e.g. an user-specified character-
istic as shown in Figure 3.6:

                                 Figure 3.6: Q(P)-Characteristic

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine.

Further details regarding using Q(P)-Curve object (IntQpcurve), see Technical Reference of the
Q(P)-Curve

Note: the static generator model is generator oriented, so it is recommend to define the Q(P)-
Curve also in generator oriented orientation.
The Q(P)-Curve defines the reactive power for one unit, the reactive power is then multiplied
accordingly by the number of parallel units (ngnum) to obtain the total reactive power. In case
if the curve is defined in p.u. the rated apparent power (sgn) of the static generator is used to
convert the p.u. values into Mvar and MW values.

#### 3.1.6 Q(V)-Characteristic

The Q(V) characteristic is a reactive power control and follows a specified characteristic.

The local controller acts as a reactive power controller with a variable setpoint. While the refer-
ence voltage is within the deadband, the entered reactive power setpoint is kept. If the reference
voltage leaves the deadband, the reactive power setpoint is adapted according to the droop en-
tered by the user and the voltage deviation from the respective end of the deadband.

##### 3.1.6.1 Q(V)-Curve selection

The characteristic can be defined by using a separate Q(V)-Curve (IntQvcurve) in the opera-
tional library of the project or in a customer library. The characteristic is when specified in the
<!-- p.16 -->

Q(V)-Curve object.

Further details regarding using Q(V)-Curve object (IntQvcurve), see Technical Reference of the
Q(V)-Curve

Note: The Q(V)-Curve can be configured as generator or load oriented droop direction. In case
of the curve is defined in load orient direction, the droop is rotated and in addition the reactive
power limits of the curve Qmin and Qmax .

The Q(V)-Curve is defined for one machine, the reactive power is then multiplied accordingly by
the number of parallel units (ngnum) to obtain the total reactive power.

The Q(V)-Curve can be shifted horizontally when defined with voltage deadband by changing
the dispatched reactive power and shifted vertically when defined without voltage deadband by
changing the reference voltage parameter (u0qvref, internally mapped to the voltage setpoint
parameter usetp).

In case of the min. or max. reactive power limit of the Q(V)-Curve is smaller or greater than the
machine limits, the characteristic is limited by the machine limits.

##### 3.1.6.2 Without Q(V)-Curve selection

The definition of the Q(V)-characteristic is specified in the static generator and is always in
generator oriented direction.

Figure 3.7 shows an example. Umin and Umax correspond to the lower and upper voltage
deadband limit.

                                 Figure 3.7: Q(V)-Characteristic

The characteristic is defined with the following parameter:

    • ddroop is the droop in %

    • ddroopoe is the droop for overexcited operation in %, only if option use different droop
      values for over-/underexcited operation is enabled.
    • ddroopue is the droop for underexcited operation in %, only if option use different droop
      values for over-/underexcited operation is enabled.
<!-- p.17 -->

    • Qfumax and Qfumin is the min. and max. reactive power limit of the Q(V)-characteristic.

    • udeadblow and udeadbup is lower and upper voltage limit of the deadband.

The characteristic is shifted horizontally when the dispatched reactive power is modified. When
the upper and lower voltage limit is set to the same value, the characteristic is defined without
voltage deadband, and the lower/upper voltage limits defines the pointer where Q = 0 Mvar.

The option Use different droop values for over-/underexcited operation allows specifying two
different droop values, one for the overexcited (inductive) side, and another for the underexcited
(capacitive) side.

In case of the min. or max. reactive power limit of the Q(V)-characteristic is small or greater
than the machine limits, the characteristic is limited by the machine limits.

#### 3.1.7 Const. cosphi

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine, such that the specified power
factor is kept constant.

For most cases, the active power setpoint does not vary during the solution, and therefore this
mode acts as a constant reactive power control (see Section 3.1.4). However, for the cases
where the generator is a slack, or a secondary controller is activated, or the load flow balancing
is based on distributed slack by synchronous generators and static generators, then the active
power output varies during the solution and this control mode is employed.

#### 3.1.8 cosphi(P)-Characteristic

The cosphi(P) characteristic is a power factor control and follows a specified characteristic as
shown in Figure 3.8 and Figure 3.9. The local controller acts as a power factor controller, where
the power factor is determined from the characteristic for the input active power flow.

The user needs to define the characteristic with two limits. The overexcited limit is defined with
the parameters p over and pf over, and the under-excited limit is defined with the parameters
p under and pf under. PowerFactory detects which type of curve to use, according to the values
pf over and pf under.
<!-- p.18 -->

                       Figure 3.8: cosphi(P)-Characteristic: pf over <pf under

                       Figure 3.9: cosphi(P)-Characteristic: pf over >pf under

### 3.2 Static Generator as Slack

The static generator can be configured as a Reference Machine. The option Reference Machine
has two consequences:

    • Voltage angle at the machine’s terminal is fixed
    • Machine balances active power if the Active Power Control option as Dispatched is se-
      lected and the Balancing option by Reference Machine is enabled, or the Active Power
      Control according to Secondary Control is selected and no Secondary Controller is spec-
      ified in the network.

#### 3.2.1 Grid-following and grid-forming static generator

The Control strategy of the static generator can be selected on the Basic Data page. If it is
marked as Grid-forming, the static generator is considered as a slack candidate even if the
Reference Machine option is not selected. This means that the static generator will be the
<!-- p.19 -->

reference machine if a slack is not defined and no other slack candidate with higher priority is
found in the area.

A Grid-following static generator is never considered as a slack candidate.

Notice that if the Reference Machine flag on the Load Flow page is selected, the static generator
will be considered as slack machine, independently of the selected Control strategy.

#### 3.2.2 Force voltage angle control (const. phi)

The option can be found at Load Flow page, sub page Advanced, but only available when the
machine is marked as reference machine.

The voltage angle control is normally supported only for the reference machine, but can be also
forced by enabling this option. The behaviour of the machine is similar when two external grid
models are configured as bus type SL, so both machine will control the voltage angle of the
corresponding nodes.

The voltage angle can be entered at the Load Flow page, parameter phiini in deg. Via input
signal phiset in rad the angle can be also changed via Quasi-Dynamic Model (ElmQdsl). The
input signal is initialised to:

                                      phiset = phiini · π/180

The voltage angle of the node is then controlled by the following equation:

                                     ∠u = phiset + phirelref                                     (11)

where the attribute phirelref in rad is the relative angle difference between the reference node
and the corresponding machine, including transformer vector group phase shift angles. In case
of the machine is the reference machine, the angle is zero.

### 3.3 External Station Controller

The static generator can also be part of a station controller. In such a case, the external station
controller has priority over the local voltage controller of the static generator. The reactive power
set point of the single static generator will be considered as offset.

The way the station controller dispatches the static generators depends on the settings of the
station controller. See Technical Reference of the Station Controller for more details.

### 3.4 Wind Speed Input for Wind Generators

When the static generator is a wind generator (Category = Wind) an additional option on the load
flow page is available to either enter the active power directly (Active power input) or alternatively
via wind speed (Wind speed input) and a corresponding wind power curve.

The active power in MW is then calculated as follow:
                                    P = f (windspeed) · scale0                                   (12)
<!-- p.20 -->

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

                                P max = M in( f (windspeed) or P maxuc )                     (13)

where P maxuc is the max. active power operational limit.

### 3.5 Primary frequency bias

Shortly following a disturbance, the governors of the units participating in primary control will
increase/decrease their turbine power and drive the frequency close to its nominal value. The
change in the generator power is proportional to the frequency deviation and is shared among
participating units according to the gain (Kpf ) of their primary controllers, this is depicted in
Figure 3.10. If the Active Power Control According to Primary Control option is selected in
PowerFactory’s Load Flow command, the power balance is established by all generators having
a primary controller gain (parameter Prim. Frequency Bias from the Load Flow tab of the static
generator), according to the corresponding frequency droop. This parameter is only available if
a three phase technology (either 3Ph or 3Ph-E) static generator is selected.

                                  Figure 3.10: Primary Frequency Bias

The actual dispatched real power of the generator is calculated as:

                                           P = Pdispatch + ∆P                                (14)
                                         ∆P = ∆f · Kpf                                       (15)
<!-- p.21 -->

where:

    • ∆P is the change in generator output
    • ∆f is the change in frequency
    • Kpf is the primary frequency bias parameter of the generator

The corresponding calculation quantities (signal) for the frequency deviation can be found in the
variable selection dialogue (s : dF in in Hz).

### 3.6 Reactive Power Limits

The reactive power limits can be either specified as constant limits or via a capability curve. In
both cases the reactive power output will be limited if the option Consider Reactive Power Limits
on the Load Flow command is activated.

The given limits can be further scaled via the Scaling Factor (min.)/(max.) input parameters.
These scaling values are used if the option Consider Reactive Power Limits Scaling Factor in
the Basic Options of the Load Flow calculation dialog is activated.

Minimum/maximum constant limits
These values are used if no capability curve is selected. The input is available as absolute
values cQ min and cQ max or as per unit values (q min, q max). In the case of the mini-
mum/maximum limits, these are originally set equal to the minimum and maximum value of the
rated apparent power.

Note: The reactive power limits are treated as operational data and will be saved to the opera-
     tion scenario if active.

Capability Curve objects (IntQlim)
The capability curve allows the consideration of distinct voltage dependent minimum / maximum
values of the reactive power at different levels of active power injection. Capability curves are
stored inside the Mvar Limits Curves folder in the Operational Library.

How to create a new capability curve object is explained in the help of PowerFactory.

#### 3.6.1 Applying Mvar Limits Curve from Operational Library

To apply an existing generator capability curve to a generator:

    • Locate the “Reactive Power Limit” section in the Load Flow page of the static generator
      dialog.
    • Press       next to “Capability Curve”.
    • Choose “Select. . . ” to look for a suitable curve in the “Mvar Limit Curves” folder in the
      “Operational library” folder.

### 3.7 Active Power Limits

There are two ways to set a limit for the active power. If one of the two limits is exceeded during
a Load Flow calculation a warning massage will be displayed in the output window. The active
<!-- p.22 -->

power will be limited if the option Consider Active Power Limits is activated in the Load Flow
command on the Active Power Control page.

The Active Power Operational Limits are the minimum and maximum MW output limits of the
generator from an operational perspective. The default value is 9999 MW.

The Active Power: Rating is the maximum active power output of the generator. The default
value is calculated by multiplying the generator nameplate MVA rating by the power factor and
the rating factor.

### 3.8 Automatic Dispatch

The three phase static generator can be part of a virtual power plant (ElmBmu) which can
manage the active power dispatch. For this a virtual power plant (ElmBmu) has to be selected
on the Automatic Dispatch tab and the Generator Dispatch has to be set to Dispatchable.

### 3.9 Negative Sequence

In load flow it is possible to control the injected negative sequence current through the input
i2r set and i2i set, using a Quasi-Dynamic Simulation Model (ElmQdsl).

If these input are not connected, a constant impedance model is considered.
<!-- p.23 -->

## 4 Short-Circuit Analysis

### 4.1 VDE/IEC Short-Circuit

Static generators with three-phase technology can be configured as one of the following in any
VDE/IEC short-circuit calculation:

    • No short-circuit contribution
    • Static converter-fed drive
    • Equivalent synchronous machine

The following additional configurations are available for the short-circuit calculation according to
IEC60909-2016:

    • Doubly fed asynchronous generator
    • Full size converter

The common equivalent circuit is shown in Figure 4.1.

Figure 4.1: Equivalent positive sequence circuit for use in the VDE/IEC short-circuit calculation

The impedance Z 1 = R1 + j · X1 is calculated as follows:
                                                |Z1 |
                                       X1 = q                                                  (16)
                                                      2
                                             1 + (R/X)
                                       R1 = R/X · X1                                           (17)

where:

    • |Z1 | is the magnitude of the impedance in Ω
    • R/X is the R/X ratio

Details of the different configurations and the calculation of the impedance are given in the sec-
tions below. Static generators are only considered for the calculation of maximum short-circuit
currents in the VDE/IEC short-circuit calculation and are always neglected when calculating
minimum short-circuit currents.
<!-- p.24 -->

Note: Static generators with single-phase technology are not considered in any PowerFactory
     VDE/IEC short-circuit calculation.

#### 4.1.1 No Short-Circuit Contribution

In this configuration, the static generator will not contribute to VDE/IEC short-circuit calculations.

#### 4.1.2 Static Converter-Fed Drive

Static generators configured as a Static Converter-Fed Drive will only contribute to the subtran-
sient and peak short-circuit currents.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 4.1, is calculated as follows:

                                                1 UN 2
                                           |Z1 | =·                                              (18)
                                                3 SN
                                          R/X = 0.1                                              (19)

where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
    • SN is the nominal apparent power in MVA (e:sgn)

Steady-State and Breaking Current

As per IEC60909, static converter-fed drives do not contribute to breaking or steady-state cur-
rents.

Unbalanced Faults

As per IEC60909, static converter-fed drives are always neglected for unbalanced faults.

#### 4.1.3 Equivalent Synchronous Machine

Static generators configured using the option Equivalent Synchronous Machine allow input of
an individual contribution per generator.

Note: This model is not explicitly included in VDE/IEC standards and should be utilised at the
     user’s discretion.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 4.1, is calculated as follows:
<!-- p.25 -->

                                                        UN 2
                                          |Z1 | = c ·     ′′                                       (20)
                                                        Sk
                                                         ′′
                                         R/X = R/X                                                 (21)

where:

    • c is the VDE/IEC voltage factor

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
         ′′
    • Sk is the subtransient short-circuit level in MVA (e:Skss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the static generator will
not contribute more than the specified subtransient short-circuit level, even with a fault at the
terminals. This models the power electronic nature of the generator.

Alternative Input Modes

                                                               ′′   ′′     ′′   √             ′′
The subtransient short-circuit level can be entered as Sk or Ik , where Sk =        3 · UN · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

Breaking and Steady-State Current

For breaking and steady-state current calculations, the Equivalent Synchronous Machine is
treated like an external grid, i.e.:
                                                   ′′
                                       Ik = Ib = Ik                                  (22)

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, due to potentially different negative sequence control strategies during short-
circuits, a dedicated set of parameters for the negative sequence impedance is used (e:r2shc
and e:x2shc).

#### 4.1.4 Doubly Fed Asynchronous Generator

Static generators configured using the option Doubly Fed Asynchronous Generator represent
an asynchronous generator with converter controlled rotor voltage, also known as DFIG. This
type is typically found in wind power plants. This model is only available for the short-circuit
calculation according to IEC60909-2016.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 4.1, is calculated as follows:
<!-- p.26 -->

                                              √
                                                2 · κW D · UN
                                      |Z1 | = √                                             (23)
                                                 3 · iW D,max
                                     R/X = R/X W D                                          (24)

where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
    • κW D is the factor for the calculation of the peak current contribution (e:kWD)
    • imax,W D is the maximum instantaneous current contribution in kA (e:iWDmax)
    • R/X W D is the R/X ratio of the doubly fed asynchronous generator (e:rxWD)

Note: The factor κW D may contain effects of the converter protection system and should not
     be confused with κ used in the calculation of the peak short-circuit current.

If the Externally Modelled Unit Transformer option is used, imax,W D is referred to the HV side
of the transformer. The resulting impedance, Z 1 , is distributed as described in Section 4.1.6.

Breaking and Steady-State Current

For breaking and steady-state calculations, the Doubly Fed Asynchronous Generator uses the
input value for the maximum steady-state contribution e:ikWDmax in kA.

If the Externally Modelled Unit Transformer option is used, Ik,W D is referred to the HV side of
the transformer.

                                        Ik = Ib = Ik,W D                                    (25)

Note: Static generators will always be neglected for the calculation of minimum short-circuit
     currents, hence the input value for the minimum steady-state contribution will not be used.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, dedicated sets of parameters for the negative sequence impedance (e:r2iec
and e:x2iec) and zero sequence impedance (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 4.1.6. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the static generator.
<!-- p.27 -->

#### 4.1.5 Full Size Converter

Static generators configured using the option Full Size Converter model a type of wind or pho-
tovoltaic generation which is connected to the network via power electronics. This model is only
available for the short-circuit calculation according to IEC60909-2016.

Due to the unique characteristics of power electronics, Full Size Converters are treated as ideal
current sources and do not use the equivalent impedance shown in Figure 4.1; i.e. |Z1| = ∞.
Instead, they inject the specified currents as positive sequence current, based on the fault type:

        ′′
    • Ik3,P F for 3-phase faults; in kA (e:Ikss3PF )
        ′′
    • Ik2,P F for 2-phase or 2-phase-to-ground faults; in kA (e:Ikss2PF )
        ′′
    • Ik1,P F for 1-phase-to-ground faults; in kA (e:Ikss1PF )

                                                               ′′      ′′          ′′
If the Externally Modelled Unit Transformer option is used, Ik3,P F , Ik2,P F and Ik1,P F are referred
to the HV side of the transformer.

Breaking and Steady-State Current

For breaking and steady-state calculations of radially-fed short-circuits, the Full Size Converter
uses the input value for the maximum steady-state contribution e:ikPFmax in kA.

If the Externally Modelled Unit Transformer option is used, Ik,P F is referred to the HV side of
the transformer.

                                          Ik = Ib = Ik,P F                                       (26)

Note: Static generators will always be neglected for the calculation of minimum short-circuit
     currents, hence the input value for the minimum steady-state contribution will not be used.

For breaking and steady-state calculations of meshed short-circuits, the Full Size Converter
uses the calculated subtransient current.

                                                        ′′
                                            Ik = Ib = Ik                                         (27)

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, dedicated sets of parameters for the negative sequence impedance (e:r2iec
and e:x2iec) and zero sequence (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 4.1.6. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the static generator.
<!-- p.28 -->

#### 4.1.6 Externally Modelled Unit Transformer

Input values obtained from manufacturers for Doubly Fed Asynchronous Generators or Full Size
Converters are typically referred to the HV side of the generator unit transformer. In most cases,
the static generator is assumed to model the whole unit; i.e. the nominal voltage of the model
is equal to the HV side of the unit transformer. However, if the network model requires the unit
transformer to be modelled separately, this option can be used to facilitate this approach.

The following conditions must be met for a transformer to be considered a unit transformer:

    • there must be exactly one transformer connected to the static generator;
    • it must be a 2-winding transformer (ElmTr2);
    • it must be a 3-phase transformer; and

    • it must be explicitly marked as a unit transformer (iblock on the Short-Circuit VDE/IEC
      page)

With the option enabled and a unit transformer present, relevant equations are referred to the
HV side of the transformer and assumed to be in the following form:
                                                         2
                                                  Ur,HV
                                   Z = ZT +                    · Z SG                        (28)
                                                  Ur,LV

where:

    • Z is the impedance of the whole unit seen from the HV side of the unit transformer in Ω
    • Z T is the impedance of the unit transformer referred to the HV side in Ω
    • Ur,HV is the rated voltage on the HV side of the unit transformer in kV (t:utrn h)

    • Ur,LV is the rated voltage on the LV side of the unit transformer in kV (t:utrn l)
    • Z SG is impedance of the static generator in Ω

Note: The impedance correction factor kT for unit transformers of Doubly Fed Asynchronous
     Generators or Full Size Converters is ignored, i.e. kT = 1.0

.
<!-- p.29 -->

### 4.2 Complete Short-Circuit

Static generators with three-phase technology can be configured as one of the following in the
complete short-circuit calculation:

    • Equivalent synchronous machine
    • Dynamic voltage support
    • Doubly fed asynchronous generator
    • Full size converter

Static generators with single-phase technology can be configured as one of the following in a
complete short-circuit calculation for unbalanced faults:

    • Equivalent synchronous machine
    • Dynamic voltage support

The common equivalent circuit is shown in Figure 4.2.

Figure 4.2: Equivalent positive sequence circuit for use in the complete short-circuit calculation

The impedance Z 1 = R1 + j · X1 is calculated as follows:
                                                |Z1 |
                                       X1 = q                                                (29)
                                                      2
                                             1 + (R/X)
                                       R1 = R/X · X1                                         (30)
where:

    • |Z1 | is the magnitude of the impedance in Ω
    • R/X is the R/X ratio

The load flow admittance Y ldf = Gldf + j · Bldf and the internal voltage U i depend on the
initialisation of the complete short-circuit.

    • With load flow initialisation:
                                                      I 1,ldf
                                            Y ldf =                                          (31)
                                                      U 1,ldf
                                              U i = U 1,ldf                                  (32)
<!-- p.30 -->

    • Without load flow initialisation:

                                              Y ldf = 0                                       (33)
                                                         UN
                                                Ui = c · √                                    (34)
                                                           3

where:

    • U 1,ldf is the positive sequence pre-fault voltage in kV

    • I 1,ldf is the positive sequence pre-fault current in kA
    • c is the pre-fault voltage factor (Short-Circuit command input)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)

#### 4.2.1 Equivalent Synchronous Machine

Static generators configured using the option Equivalent Synchronous Machine allow input of
an individual subtransient and transient contribution per generator. Both contributions are con-
sidered as rotating contributions.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 4.2, is calculated as follows:
                                               √
                                                  3 · |U i |
                                          c=                                                  (35)
                                                   UN
                                                   UN 2
                                       |Z1 | = c · ′′                                         (36)
                                                    Sk
                                                          ′′
                                          R/X = R/X                                           (37)

where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
         ′′
    • Sk is the subtransient short-circuit level in MVA (e:Skss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the static generator will
not contribute more than the specified subtransient short-circuit level, even with a fault at the
terminals. This models the power electronic nature of the generator.

Transient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 4.2, is calculated as follows (depending
on whether a subtransient contribution has been specified):
<!-- p.31 -->

                   ′′
    • With Sk > 0
                                                 √
                                                3 · |U i |
                                            c=                                                      (38)
                                                 UN
                                       ′′        UN 2
                                     |Zk | = c · ′′                                                 (39)
                                                  Sk
                                        ′            UN 2
                                      |Zk | = c ·      ′                                            (40)
                                                      Sk
                                                                            ′′
                                                      ′′                  |Zk |
                                       R1 = R/X · q                                                 (41)
                                                                                  2
                                                                   1 + (R/X ′′ )
                                                 q
                                                           2
                                                               − R1 2
                                                      ′
                                       X1 =          Zk                                             (42)
                   ′′
    • With Sk = 0
                                                               √
                                                            3 · |U i |
                                                     c=                                             (43)
                                                             UN
                                                             UN 2
                                                 |Z1 | = c · ′                                      (44)
                                                              Sk
                                                                     ′′
                                                 R/X = R/X                                          (45)

where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
         ′′
    • Sk is the subtransient short-circuit level in MVA (e:Skss)
         ′
    • Sk is the transient short-circuit level in MVA (e:Sks)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the static generator will not
contribute more than the specified transient short-circuit level, even with a fault at the terminals.
This models the power electronic nature of the generator.

The additional dependence on the subtransient short-circuit level is used to keep the resistive
part of the impedance constant, so that the change in short-circuit level is modelled as a time-
dependent reactance.

Alternative Input Modes

                                                                                      ′′   ′   ′′     ′
The subtransient
           √ and transient    short-circuit
                                 √          levels can be entered as Sk and Sk or Ik and Ik ,
       ′′            ′′     ′                 ′
where Sk = 3 · UN · Ik and Sk = 3 · UN · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, due to potentially different negative sequence control strategies during short-
<!-- p.32 -->

circuits, a dedicated set of parameters for the negative sequence impedance is used (e:r2shc
and e:x2shc).

#### 4.2.2 Dynamic Voltage Support

Static generators configured using the option Dynamic Voltage Support are similar to an Equiv-
alent Synchronous Machine, but the transient contribution is modelled as a constant current
injection. The subtransient contribution is considered as a rotating contribution.

Note: This model is deprecated and will be removed in future versions. A suitable alternative is
     the Doubly Fed Asynchronous Generator.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 shown in Figure 4.2 is calculated as follows:
                                             √
                                                3 · |U i |
                                        c=                                                    (46)
                                                 UN
                                                 UN 2
                                     |Z1 | = c · ′′                                           (47)
                                                  Sk
                                                      ′′
                                        R/X = R/X                                             (48)

where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
         ′′
    • Sk is the subtransient short-circuit level in MVA (e:Skss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the static generator will
not contribute more than the specified subtransient short-circuit level, even with a fault at the
terminals. This models the power electronic nature of the generator.

Transient Contribution

For static generators with three-phase technology, the transient contribution is modelled as a
constant current source, i.e. |Z1 | = ∞. For more information about the injection, see Sec-
tion 4.2.5.

For static generators with single-phase technology, the following simplified rotating contribution
is used:
                                                 2
                                       (
                                          1
                                            · UN      if K < imax
                                |Z1 | = K1 SNUN 2                                             (49)
                                         imax  · SN   if K ≥ imax
                                R/X = 0                                                       (50)

where:
<!-- p.33 -->

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
    • SN is the nominal apparent power in MVA (e:sgn)
    • K is a scaling factor (e:K )
    • imax is the maximum current in p.u. (e:imax)

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, due to potentially different negative sequence control strategies during short-
circuits, a dedicated set of parameters for the negative sequence impedance is used (e:r2shc
and e:x2shc).

#### 4.2.3 Doubly Fed Asynchronous Generator

Static generators configured using the option Doubly Fed Asynchronous Generator represent
an asynchronous generator with converter controlled rotor voltage, also known as DFIG. This
type is typically found in wind power plants. The subtransient contribution is considered as
rotating and the transient contribution is modelled as a constant current injection. This model is
only available for static generators with three-phase technology.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 shown in Figure 4.2 is calculated as follows:
                                           √
                                             2 · κW D · UN
                                   |Z1 | = √                                                 (51)
                                              3 · iW D,max
                                     R/X = R/X W D                                           (52)
where:

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
    • κW D is the factor for the calculation of the peak current contribution (e:kWD)
    • imax,W D is the maximum instantaneous current contribution in kA (e:iWDmax)
    • R/X W D is the R/X ratio of the doubly fed asynchronous generator (e:rxWD)

Note: The factor κW D may contain effects of the converter protection system and should not
     be confused with κ used in the calculation of the peak short-circuit current.

If the Externally Modelled Unit Transformer option is used, imax,W D is referred to the HV side
of the transformer. The resulting impedance Z 1 is distributed as described in Section 4.1.6.

Transient Contribution

The transient contribution is modelled as a constant current injection, i.e. |Z1 | = ∞. For more
information about the injection, see Section 4.2.5.
<!-- p.34 -->

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, dedicated sets of parameters for the negative sequence impedance (e:r2iec
and e:x2iec) and zero sequence (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 4.1.6. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the static generator.

#### 4.2.4 Full Size Converter

Static generators configured using the option Full Size Converter represent generation which
is connected to the network via power electronics. This type is typically found in wind power
or photovoltaic plants. Both contributions, subtransient and transient, are modelled as constant
current injections. This model is only available for static generators with three-phase technology.

Subtransient Contribution

The subtransient contribution is modelled as a constant current injection; i.e. |Z1 | = ∞. For
more information, see Section 4.2.5.

Transient Contribution

The transient contribution is modelled as a constant current injection; i.e. |Z1 | = ∞. For more
information, see Section 4.2.5.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, dedicated sets of parameters for the negative sequence impedance (e:r2iec
and e:x2iec) and zero sequence (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 4.1.6. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the static generator.
<!-- p.35 -->

#### 4.2.5 Constant Current Injection

When modelled as constant current injections, static generators contribute an additional fixed
positive sequence current at their terminals. The magnitude of this current depends on the
voltage dip after the short-circuit calculation has been performed with only rotating machines
participating. The angle of the current is chosen so that the additional positive sequence volt-
age at the fault location, caused by the current injection, is in phase with the pre-fault positive
sequence voltage.

The corresponding equivalent circuit is shown in Figure 4.3.

Figure 4.3: Equivalent positive sequence circuit for constant current injections used in the com-
plete short-circuit calculation

The magnitude of the injected current, |∆I 1 |, is calculated as follows:

                                          |U 1,ldf | − |U 1,rot |
                                 ∆u1 =
                                                    UN
                                          (
                                            K · ∆u1 · IN if K · ∆u1 < imax
                                |∆I 1 | =                                                     (53)
                                            imax · IN            if K · ∆u1 ≥ imax

where:

    • imax is the maximum current injection in p.u. (e:imax)
                                                 √
    • IN is the nominal current in kA (IN = SN /( 3 · UN ))
    • SN is the nominal apparent power in MVA (e:sgn)

    • UN is the nominal voltage in kV (e:uknom of the connected bus)
    • U 1,ldf is the positive-sequence pre-fault voltage in kV
    • U 1,rot is the retained positive-sequence voltage from rotating machines in kV
    • K is a scaling factor (e:K )

Note: The voltages are always measured at the generator terminal, including when the Exter-
     nally Modelled Unit Transformer option is enabled.

The calculated voltage dip ∆u1 and the magnitude of the infeed ∆i1 = |∆I 1 |/IN are also
available as calculation parameters, as shown in Table 4.1.
<!-- p.36 -->

            Table 4.1: Additional calculation parameters for constant current injections

                  Parameter        Description                                   Unit
                  du1ss            Subtransient voltage dip, pos. sequence       p.u.
                  du1s             Transient voltage dip, pos. sequence          p.u.
                  di1ss            Subtransient current infeed, pos. sequence    p.u.
                  di1s             Transient current infeed, pos. sequence       p.u.

Voltage Deadband

Additionally, a voltage deadband for the current injection can be enabled. This expands the
calculation of |∆I1 | to the following:

                                         Uref − |U 1,rot |
                                 ∆u1 =
                                              UN
                                         
                                         0
                                                            if ∆u1 ≤ 0
                                |∆I 1 | = K · ∆u1 · IN       if K · ∆u1 < imax                (54)
                                         
                                          imax · IN          if K · ∆u1 ≥ imax
                                         

where:

    • Uref is the reference voltage for the deadband in kV
         – From pre-fault voltage: Uref = |U 1,ldf | − uDB · UN
         – From nominal voltage: Uref = (1 − uDB ) · UN

    • uDB is the voltage deadband in p.u. (e:uDeadband)

Note: The calculation parameters du1ss and du1s from Table 4.1 always show the voltage dip
     relative to the pre-fault voltage U 1,ldf , including when the Voltage Deadband is enabled.

Current Iteration

The standard model for the constant current injection, as described above, is likely to result
in a contribution higher than the specified maximum current when using load flow initialisation
and the fault is neither electrically close nor far away. While an exact replication of the real
world behaviour is hard to achieve due to the vast variety of different dynamic control strategies,
a good approximation can be achieved with the Current iteration enabled in the short-circuit
command.

After the first half of the iteration has converged so that the voltage drop from rotating machine
contributions can be determined, static generators are enabled and contribute to the short-
circuit as described in Equation 54. Subsequent iterations adjust the magnitude of the injected
current |∆I 1 | so that the following two conditions are satisfied:

                                      0 ≤ |∆I 1 | ≤ ∆I1,max                                   (55)
                                    |I 1 | = U 1 · Y ldf − ∆I 1 ≤ imax · IN                   (56)

where:
<!-- p.37 -->

     • ∆I1,max is the maximum current injection according to Equation 54

     • I 1 is the positive-sequence contribution of the static generator in kA
     • U 1 is the positive-sequence voltage in kV
     • Y ldf is the load flow admittance in S

     • imax is the maximum current injection in p.u. (e:imax)
                                                  √
     • IN is the nominal current in kA (IN = SN /( 3 · UN ))
     • SN is the nominal apparent power in MVA (e:sgn)
     • UN is the nominal voltage in kV (e:uknom of the connected bus)

Note: The iterative process only adapts the magnitude of the injected current, |∆I 1 |, not the
     phase angle.

The calculated maximum injection ∆i1,max = |∆I 1,max |/IN and an indication whether the injec-
tion was limited are available as calculation parameters, as shown in Table 4.2.

Table 4.2: Additional calculation parameters for constant current injections for current iteration

            Parameter       Description                                            Unit
            di1ssmax        Maximum subtransient current infeed, pos. sequence     p.u.
            di1smax         Maximum transient current infeed, pos. sequence        p.u.
            icursslim       Subtransient current limited
            icurslim        Transient current limited

The possible values for the limiting parameters are as follows:

 −1: in lower limit, i.e. |I 1 | = U 1 · Y ldf

    0: not limited , i.e. |I 1 | = U 1 · Y ldf − ∆I 1,max

    1: in upper limit, i.e. |I 1 | = imax · IN
<!-- p.38 -->

### 4.3 ANSI Short-Circuit

Static generators with three-phase technology can be configured as one of the following in the
ANSI short-circuit calculation:

     • No short-circuit contribution
     • Equivalent synchronous machine

The common equivalent circuit is shown in Figure 4.4.

    Figure 4.4: Equivalent positive sequence circuit for use in the ANSI short-circuit calculation

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                 |Z1 |
                                        X1 = q                                                   (57)
                                                       2
                                              1 + (R/X)
                                        R1 = R/X · X1                                            (58)

where:

     • |Z1 | is the magnitude of the impedance in Ω

     • R/X is the R/X ratio

Details of the different configurations and the calculation of the impedance are given in the
sections below.

Note: Static generators with single-phase technology are not considered in any PowerFactory
     ANSI short-circuit calculation.

#### 4.3.1 No Short-Circuit Contribution

In this configuration, the static generator will not contribute to ANSI short-circuit calculations.
<!-- p.39 -->

#### 4.3.2 Equivalent Synchronous Machine

Static generators not configured using the option No Short-Circuit Contribution allow input of an
individual contribution per generator.

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                               UN 2
                                        |Z1 | = upref ault ·     ′′                                (59)
                                                               Sk
                                                      ′′
                                       R/X = R/X                                                   (60)

where:

    • upref ault is the pre-fault voltage factor (short-circuit command input)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)
         ′′
    • Sk is the subtransient short-circuit level in MVA (e:Skss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, upref ault , is used in the calculation of |Z1 | to ensure that the static generator
will not contribute more than the specified short-circuit level, even with a fault at the terminals.
This models the power electronic nature of the generator.

Momentary Current Contribution

For the calculation of momentary currents, the model is considered as described above.

Interrupting Current Contribution

For the calculation of interrupting currents, the model is considered as described above and
always considered as a “remote contribution”.

30-Cycle Current Contribution

For the calculation of 30-cycle currents, the model is neglected.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 2.2 are
used. However, due to potentially different negative sequence control strategies during short-
circuits, a dedicated set of parameters for the negative sequence impedance is used (e:r2shc
and e:x2shc).
<!-- p.40 -->

Alternative Input Modes

                                                       ′′    ′′         ′′     √             ′′
The subtransient short-circuit level can be entered as Sk or Ik , where Sk =       3 · UN · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

### 4.4 IEC 61363

Static generators with three-phase technology are considered as Equivalent Generators in the
IEC61363 short-circuit calculation. Please refer to the standard for further information.

Note: Static generators with single-phase technology are not considered in any PowerFactory
     IEC61363 short-circuit calculation.
<!-- p.41 -->

## 5 Harmonics and Frequency Sweep Analysis

The per unit values of the inductances and reactances are equivalent for frequency f equal to
the base frequency fbase = fn :
                        ω       L  Ω    2·π·f       L    Ω   f
                  x=        ·         =           ·        =    · l = l p.u.            (61)
                      ωbase Lbase Ω     2 · π · fn Lbase Ω   fn

The impedances in the harmonic analysis functions have frequency dependent reactances due
to the change in frequency in the term ωn · L. It is additionally possible to consider the frequency
dependency of the inductances l(f ) and resistances r(f ):
                                                          f
                  z(f ) = r(f ) + ȷ · x(f ) = r(f ) + ȷ ·    · l(f ) = r(f ) + ȷ · h · l(f )     (62)
                                                          fn

where h = f /fn is the harmonic order.

The frequency dependent impedances are calculated from the input parameters as:
                              z1h (f ) = r1h (f ) + h · l1h (f )
                                        z2h (f ) = r2h (f ) + h · l2h (f )                      (63)
                                        z0h (f ) = r0h (f ) + h · l0h (f )

See detailed description in section 5.5 for the definition of frequency dependent reactance,
inductances and resistances.

The static generator can be represented by a Norton Equivalent current source model (const.I)
or a Norton Equivalant voltage source model (const.I).

### 5.1 Harmonic Load Flow

### 5.2 Norton Equivalent Current Source (const.I)

The equivalent circuits of the Norton Equivalent model for harmonics analysis are shown in
Figure 5.1 (zero sequence model is available if the static generator Technology is set to 3PH-
E).

                                Figure 5.1: Norton Equivalent current source

The harmonic currents can be defined in an Harmonic Sources TypHmccur object. The spec-
trum of harmonic infeeds may be entered according to one of the options: balanced, unbalanced
or according to IEC61000. The harmonic currents given in the harmonic source object can be
referred to the fundamental or rated current of the static generator. If Rated Current is selected
then the phase angle is used from the initial bus voltage angle obtained from load flow. More in-
formation about the definition of harmonic current sources could be found in the corresponding
chapter of the handbook.

The single phase static generator supports only unbalanced current sources.
<!-- p.42 -->

#### 5.2.1 Operational Dependent Harmonic Sources (TypHmcopcur)

In case of a operational dependent harmonic sources (TypHmcopcur ) is selected. The used in-
ternal harmonic current sources depends on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic current sources characteristic is then used during the
harmonic load flow calculation.

### 5.3 Thevenin Equivalent Voltage Source (const.V)

The equivalent circuits of the Thevenin equivalent voltage source model for harmonics analysis
are shown in Figure 5.2 (zero sequence model is available if the static generator Technology is
set to 3PH-E).

                        Figure 5.2: Thevenin Equivalent voltage source model

When a harmonic voltages (TypHmcvolt) is selected the internal harmonic voltages are taken
from the corresponding selected harmonic voltages object.

The angle of the internal positive, negative and zero sequence voltage is rotated by the load
flow voltage angle of phase A (phiunode,A ) of the connected node multiplied by the harmonic
order h = f /fn .

                                u1 (f ) = u1 mag(f ) · eȷ(u1 phase(f )+h·phiunode,A )
                                u2 (f ) = u2 mag(f ) · eȷ(u2 phase(f )+h·phiunode,A )
                                u0 (f ) = u0 mag(f ) · eȷ(u0 phase(f )+h·phiunode,A )

The zero sequence system (inclusive internal voltage) is only considered when the Technology
is set to 3PH-E. Otherwise the zero sequence current will be zero (i0 = 0).

The single phase static generator supports only unbalanced voltage sources.
<!-- p.43 -->

            Table 5.1: Consideration of Sequence Components of Harmonic Voltages

    Harmonic        Setting          Sequence Components of Harmonic Injections
    Load Flow       (TypHmcvolt)
     Balanced
                    Phase Correct
                                         • Parameter: u1 mag(f) and u1 phase(f)
                                         • Positive (i.e. 4, 7, 10, ...), negative (i.e. 2, 5, 8, ...)

                                         • Non-integer harmonic orders (i.e. 5.5, 6.2, 8.35,
                                           ...) are considered in the positive sequence
                                         • Zero sequence orders are ignored (with warning)

                    IEC 61000
                                         • Positive, negative
                                         • Zero sequence orders (i.e. 3, 6, 9, ...) and non-
                                           integer harmonics are in the positive sequence
    Unbalanced
                    Phase Correct
                                         • Parameter: u1 mag(f), u1 phase(f) and u2 mag(f),
                                           u2 phase(f) and u0 mag(f), u0 phase(f)

                                         • Positive, negative
                                         • Zero sequence orders are ignored (with warning),
                                           when Technology is 3PH
                                         • Non-integer harmonics are considered

                    IEC 61000
                                         • As for balanced harmonic load flow

#### 5.3.1 Operational Dependent Harmonic Voltages (TypHmcopvolt)

In case of a operational dependent harmonic voltages (TypHmcopvolt) is selected. The used
internal harmonic voltages depends on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic voltages characteristic is then used during the har-
monic load flow calculation.

### 5.4 Flicker Contribution

The model for flicker contribution is always a constant current source in the positive sequence
system. For the negative and zero sequence system, the model of the Norton Equivalent is
used, but without harmonic current injection.

### 5.5 Frequency Dependencies

Frequency dependent characteristics of the reactances and resistances (in p.u.) can be define
for the static generator, see at ‘Harmonics/Power Quality’ page and ’Frequency Dependencies’
<!-- p.44 -->

tab.

Several types of characteristics can be applied to the resistances and reactances:

       • Frequency Polynomial Characteristic (ChaPol)
       • Vector Characteristic (ChaVec)

       • Matrix Characteristic (ChaMat)
       • Operational Dependent Frequency Characteristic (ChaOpfreq), see section 5.5.1

For example, when using the vector characteristic, values for the resistance can be entered for
predefined frequencies (defined through a frequency scale). When using the frequency polyno-
mial characteristic, the resistance can be made frequency dependent using the parameters a
and b according to the functions:
                                                                            
                                                                           b
                          r(f ) = r · k(f ) = r · (1 − a) + a · (f /fnom )
                                                                                        (64)
                                                                           b
                          r(f ) = r · k(f ) = r · 1 + a · ((f /fnom ) − 1)

The internal reactances and resistances are then:

       • relative:

                                          r1 (f ) = r1h(fn ) · fcharr1(f)
                                          x1 (f ) = x1h(fn ) · fcharx1(f)
                                          r2 (f ) = r2h(fn ) · fcharr2(f)
                                          x2 (f ) = x2h(fn ) · fcharx2(f)
                                          r0 (f ) = r0h(fn ) · fcharr0(f)
                                          x0 (f ) = x0h(fn ) · fcharx0(f)

       • relative %:

                                     r1 (f ) = r1h(fn ) · fcharr1(f)/100
                                    x1 (f ) = x1h(fn ) · fcharx1(f)/100
                                     r2 (f ) = r2h(fn ) · fcharr2(f)/100
                                    x2 (f ) = x2h(fn ) · fcharx2(f)/100
                                     r0 (f ) = r0h(fn ) · fcharr0(f)/100
                                    x0 (f ) = x0h(fn ) · fcharx0(f)/100

       • absolute:

                                               r1 (f ) = fcharr1(f)
                                               x1 (f ) = fcharx1(f)
                                               r2 (f ) = fcharr2(f)
                                               x2 (f ) = fcharx2(f)
                                               r0 (f ) = fcharr0(f)
                                               x0 (f ) = fcharx0(f)

where for a current source model (const.I) the norton equivalent input parameter are used:
<!-- p.45 -->

                                       r1h(fn ) = r1hmc
                                      x1h(fn ) = x1hmc
                                       r2h(fn ) = r2hmc
                                      x2h(fn ) = x2hmc
                                       r0h(fn ) = r0hmc
                                      x0h(fn ) = x0hmc

and in case of a voltage source model (const.V ) the thevenin positive sequence parameter are
used:

                                      r1h(fn ) = r1hthev
                                      x1h(fn ) = x1hthev

and for the negative and zero sequence parameter the common parameter also e.g. used for
the load flow calculation:

                                         r2h(fn ) = r2
                                         x2h(fn ) = x2
                                         r0h(fn ) = r0
                                         x0h(fn ) = x0

Note: The zero sequence parameter can only be entered when a the technology is 3PH-E, see
     also section 2.2.

#### 5.5.1 Operational Dependent Frequency Characteristic

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results or for the frequency sweep calculation
without load flow initialisation on the corresponding entered operation points:

    • Active power, parameter P1hrm
    • Reactive power, parameter Q1hrm

    • Positive sequence voltage, parameter u1hrm

When the calculation is initialised from load flow the positive sequence active, reactive power
and voltage are used for the operational points.

The corresponding characteristic value is evaluated, by using a Trilinear interpolation of the
characteristics and corresponding actual frequency f in Hz.
<!-- p.46 -->

## 6 RMS Simulation

The static generator supports several models which can be selected directly using the Model
parameter (e:iSimModel) on the RMS page. If According to connected input signals is selected,
it is checked which signals are connected and the corresponding model is being used. In case
no signals are connected, the static generator behaves like a constant current source (load flow
values are used). In case both current and voltage signals are connected, the static generator
behaves like a current source (current input signal values are used). If the static generator is
the reference machine, then it is automatically set to a constant voltage source model.

If the Model parameter (e:iSimModel) on the RMS page is set to According to connected input
signals and additionally:

    • only voltage input signals are connected (voltage source model) and
    • the short-circuit impedance of the series reactor is set to zero

then the reactance of the series reactor is internally set to a small value (1e-6 p.u.).

Additionally, by connecting the input signal simModel it is possible to switch the used model
during the simulation. If the value of the input simModel is 0, then a current source model
is used. If the value of the input simModel is 1, then a voltage source model is used. In
order to use the functionality of the input signal simModel, the Model parameter on the RMS
page must be set to According to connected input signals or Voltage source. The input signal
simModel is not supported when the Model parameter on the RMS page is set to Constant
source, Constant impedance and Constant power models. Both current and voltage reference
input signals should be connected, real and imaginary part (or d- and q- components). The
input simModel is initialized backwards based on the settings of the static generator and the
connected signals: assuming both current and voltage signals are connected, the input signal
simModel is initializer to 0 when According to connected input signals is selected; it is initialized
to 1 if Voltage source is selected. The typical application for using the input signal simModel is to
switch from current control to voltage control after an islanding switch event, having connected
both current and voltage reference input signals.

For all models except the constant impedance model, the user can specify a minimum operation
voltage threshold.

If the negative sequence current is controlled in load flow as described in section 3.9, correct
initialization in RMS simulations cannot be achieved with a constant impedance model. Instead,
a controlled voltage source (input u2r in and u2i in) or current source model (input i2d ref and
i2q ref ) is needed in RMS for correct initialization.

### 6.1 Behaviour when part of an isolated area

The static generator can become part of an isolated area during the simulation, for example due
to a switching event. In this case, its behaviour is determined based on the criteria described
below.

#### 6.1.1 Constant impedance or Constant power model

If the static generator is modelled as Constant impedance or Constant power, it is ignored when
becoming isolated during the simulation. Its currents are forced to zero.
<!-- p.47 -->

#### 6.1.2 Current or Voltage source model

If the static generator is modelled as Current source or Voltage source model, its behaviour is
determined based on the following criteria:

      • The static generator was the reference machine in the load flow. In this case the static
        generator continues operation in the area and it is the reference machine also during the
        simulation, independently of other options.

      • RMS page option Enable operation if part of an isolated area is selected, parameter
        islandOperRMS = 1. The static generator continues operation in the isolated area. If
        the Control strategy on the Basic Data page was set to Grid-forming, the static generator
        becomes the reference machine in the isolated area. The frequency in the isolated area
        can be changed via the input f0 or F0Hz. By default, a Grid-forming static generator
        becoming the reference machine in an isolated area is modelled as a Voltage source
        model. A Grid-following static generator cannot become reference machine in an isolated
        area, and it continues operation according to its original Model parameter setting.
      • RMS page option Enable operation if part of an isolated area is not selected, pa-
        rameter islandOperRMS = 0. The static generator is ignored for the remainder of the
        simulation, its currents are forced to zero (except if the static generator was the reference
        machine in the load flow).

By connecting the input signal simModel it is possible to switch during the simulation the control
model for the static generator. This can be particularly useful after a switching event resulting in
the formation of an isolated area, e.g. in order to switch from current control to voltage control.
Both current and voltage reference input signals should be connected. As another example,
when the input simModel is connected and its value is 0, a Grid-forming static generator which
becomes the reference machine in an isolated area is modelled as a current source (recall that
if the input simModel is not connected, by default the static generator would be modelled as a
Voltage source after it becomes the reference machine). Thus, using the input signal simModel
the user can switch to a voltage source model only a certain time delay after the islanding switch
event.

Note 1: Enabling the operation if part of an isolated area can cause non-convergence issues
depending on the control mode and the configuration of the system.

Note 2: The options Enable operation if part of an isolated area are separate for RMS and EMT
simulation and they can be set independently for the two simulations.

            Table 6.1: Behaviour when part of an isolated area during RMS simulation

                                                               Ignored         Reference        ma-
                                              Considered
                                                               (I=0)           chine
    Reference machine in the load flow        ✓                ×               ✓
                                                                               ✓, if Grid-forming
    islandOperRMS = 1                         ✓                ×
                                                                               ×, if Grid-following
    islandOperRMS = 0                         ×                ✓               ×

### 6.2 Current source model

The current source model used in the RMS-simulation is shown in Figure 6.1
<!-- p.48 -->

                                 Figure 6.1: Current Source Model

Input Signals:

    • id ref : d-axis current reference in p.u.
    • iq ref : q-axis current reference in p.u.
    • cosref : cos(dq-reference angle)
    • sinref : sin(dq-reference angle)

If the input signals cosref and sinref are connected (from a PLL), then the following transfor-
mation for the current is used:

          i1 = (id ref · cosref − iq ref · sinref ) + ȷ · (id ref · sinref + iq ref · cosref )   (65)

If the input signals cosref and sinref are not connected:

               i1 = (id ref · cosu − iq ref · sinu) + ȷ · (id ref · sinu + iq ref · cosu)        (66)

where sinu and cosu are internally calculated variables by using the positive sequence of the
terminal voltage as follows:

                                                  Re(u1 )
                                            cosu =                                               (67)
                                                   |u1 |
                                                  Im(u1 )
                                           sinu =                                                (68)
                                                   |u1 |

If the option dq-reference angle delay is used, the internally calculated sinu and cosu are passed
through a first order lag using the time constant T delay and then used in equation 66.

#### 6.2.1 Negative sequence

The negative sequence current source model used in the RMS-simulation is similar to the pos-
itive sequence model. Please note that the positive sequence reference angle is used in the
transformation.

Input Signals:

    • i2d ref : Negative sequence current, d-axis reference in p.u.
    • i2q ref : Negative sequence current, q-axis reference in p.u.
    • cos2ref : cos(negative sequence dq-reference angle)
    • sin2ref : sin(negative sequence dq-reference angle)
<!-- p.49 -->

If the negative sequence current input signals are not connected, the model used is described
in 2.2.

In order to use a negative sequence angle for the transformation from dq to phasor values,
the option Use negative sequence angle for negative sequence current source needs to be
selected. If the input signals cos2ref and sin2ref are connected, then i2set is calculated as:

    i2set = i2d ref · cos2ref + i2q ref · sin2ref + ȷ · (i2d ref · sin2ref − i2q ref · cos2ref ) (69)

If the input signals cos2ref and sin2ref are not connected, then i2set is calculated as:

          i2set = i2d ref · cosu2 + i2q ref · sinu2 + ȷ · (i2d ref · sinu2 − i2q ref · cosu2)   (70)

where the quantities cosu2 and sinu2 are calculated by using the negative sequence of the
terminal voltage:

                                                   Re(u2 )
                                           cosu2 =                                              (71)
                                                    |u2 |
                                                   Im(u2 )
                                           sinu2 =                                              (72)
                                                    |u2 |

If the option Use negative sequence angle for negative sequence current source is not selected,
the positive sequence angle is used:

       i2 = i2d ref · cosref + i2q ref · sinref + ȷ · (i2d ref · sinref − i2q ref · cosref )    (73)

or if the input signals cosref and sinref are not connected:

              i2 = i2d ref · cosu + i2q ref · sinu + ȷ · (i2d ref · sinu − i2q ref · cosu)      (74)

If the option dq-reference angle delay is used, the internally calculated sinu and cosu and sinu2
and cosu2 are passed through a first order lag using the time constant T delay and then used in
equation 70 or 74.

### 6.3 Voltage source model

The voltage source model used in the RMS-simulation is shown in Figure 6.2.

                                  Figure 6.2: Voltage Source Model

Input Signals:

     • u1r in : Voltage input, pos. sequence real part in p.u.
     • u1i in : Voltage input, pos. sequence imaginary part in p.u.
<!-- p.50 -->

Input Parameter:

    • uk : Series reactor, short-circuit impedance in %
    • P cu : Series reactor, copper losses in kW

The following equations are used:

                                u1r in + ȷ · u1i in = u1 + z 1 /sgn · i1                (75)

where z 1 is calculated using the input parameters uk, P cu and sgn:

                                        z1 = uk/100                                     (76)
                                       r1 = P cu/(1000 · sgn)                           (77)
                                            q
                                       x1 = z12 − r12                                   (78)
                                        z 1 = r1 + ȷ · x1                               (79)

#### 6.3.1 Negative sequence

Input Signals:

    • u2r in : Negative sequence voltage input, real part in p.u.
    • u2i in : Negative sequence voltage input, imaginary Part in p.u.

The following equation is used:

                                  u2r in + ȷ · u2i in = u2 + z 2 · i2                   (80)

The negative sequence impedance z 2 can be defined as the series reactor impedance (by
selecting the check box ”Use series reactor impedance, if negative sequence voltage signals
are connected”) on the Simulation RMS page. In this case the negative sequence impedance
is equal to the positive sequence impedance defined in section 6.3. Otherwise the negative
sequence impedance described in section 2.2 is used.

Note: Generally the negative sequence impedance of the static generator is equal to the pos-
     itive sequence impedance (the series reactor impedance is recommended to be used as
     negative sequence impedance).

#### 6.3.2 Zero sequence

Input Signals:

    • u0r in : Zero sequence voltage input, real part in p.u.
    • u0i in : Zero sequence voltage input, imaginary Part in p.u.

The following equation is used:

                                 u0r in + ȷ · u0i in = u0 + z sr0 · i0                  (81)
<!-- p.51 -->

where u0 is the zero sequence voltage at the terminal. The zero-sequence impedance z sr0 of
the series reactor is defined as:

                                z sr0 = Re(z 1 ) · R0toR1 + j · Im(z 1 ) · X0toX1           (82)

where R0toR1 and X0toX1 can be defined in the RMS and EMT data page (only for 3PH-E
technology).

#### 6.3.3 Reference element model

If the static generator is the reference element in the system, it can be only used as a voltage
source model.

If the voltage inputs are not connected when the static generator is the reference element in the
system, then they are initialised from the load flow calculation.

The reference frequency of the system can be controlled by using the frequency input signals
f 0 or F 0Hz.

### 6.4 Constant impedance model

The constant impedance model is shown in Figure 6.3.

                                   Figure 6.3: Constant impedance model

No input parameters and signals are required since the admittance used in the model is calcu-
lated from the load flow results as:
                                                           i1 ldf
                                                 y gen =                                    (83)
                                                           u1 ldf

If the element is not connected then ygen is calculated from the entered dispatch active and
reactive power.

The equation that needs to be satisfied is:

                                                 i1 = y gen · u1                            (84)

#### 6.4.1 Negative sequence

The model is described in 2.2.
<!-- p.52 -->

#### 6.4.2 Zero sequence

The model is described in 2.2.

### 6.5 Constant power model

The constant power model is shown in Figure 6.4.

                                 Figure 6.4: Constant power model

Input Signals:

    • P ext : Active power input
    • Qext : Reactive power input

    • scale : Scale factor

The equation that needs to be satisfied is:

                                   u1 · i∗1 = (P ext + ȷ · Qext) · scale           (85)

where it can be defined if the input signals are in absolute or per unit values.

#### 6.5.1 Negative sequence

The model is described in 2.2.
<!-- p.53 -->

## 7 EMT Simulation

Three different current source and one voltage source model are available for the EMT Simu-
lation. The voltage source model is used if the static generator is the reference element in the
system.

The input signal simModel is available also for the EMT simulation and it can be used in the
same way as already described for the RMS simulation.

In EMT simulation the static generator is represented at the zero sequence either as a constant
impedance, as described in section 2.2, or as a voltage source, see section 7.5.

The single phase static generator provides only one phase quantities. In the model implemen-
tation for the EMT-simulation, the imaginary voltage and current are generated using a PLL.
Please refer to the PLL technical reference for more details.

### 7.1 Behaviour when part of an isolated area

The static generator can become part of an isolated area during the simulation, for example due
to a switching event. In this case, its behaviour is determined based on the following criteria:

      • The static generator was the reference machine in the load flow. In this case the static
        generator continues operation in the area and it is the reference machine also during the
        simulation, independently of other options.
      • EMT page option Enable operation if part of an isolated area is selected, parameter
        islandOperEMT = 1. The static generator continues operation in the isolated area. If
        the Control strategy on the Basic Data page was set to Grid-forming, the static generator
        becomes the reference machine in the isolated area. By default, a Grid-forming static
        generator becoming the reference machine in an isolated area is modelled as a Voltage
        source model. A Grid-following static generator cannot become reference machine in an
        isolated area, and it continues operation according to its original control model.
      • EMT page option Enable operation if part of an isolated area is not selected, is-
        landOperEMT = 0. The static generator is ignored for the remainder of the simulation, its
        currents are forced to zero (except if the static generator was the reference machine in the
        load flow).

By connecting the input signal simModel it is possible to switch during the simulation the control
model for the static generator, see section 6.1.

Note 1: Enabling the operation if part of an isolated area can cause non-convergence issues
depending on the control mode and the configuration of the system.

Note 2: The options Enable operation if part of an isolated area are separate for RMS and EMT
simulation and they can be set independently for the two simulations.

            Table 7.1: Behaviour when part of an isolated area during EMT simulation

                                                              Ignored         Reference        ma-
                                              Considered
                                                              (I=0)           chine
    Reference machine in the load flow        ✓               ×               ✓
                                                                              ✓, if Grid-forming
    islandOperEMT = 1                         ✓               ×
                                                                              ×, if Grid-following
    islandOperEMT = 0                         ×               ✓               ×
<!-- p.54 -->

### 7.2 Current controlled voltage source model

The current source model is shown in Figure 7.1.

                            Figure 7.1: Model used for EMT-current source

Input Signals:

    • id ref : d-Axis Current Reference in p.u.
    • iq ref : q-Axis Current Reference in p.u.
    • cosref : cos(dq-Reference Angle)
    • sinref : sin(dq-Reference Angle)

The current source model is implemented as a voltage source with a controlled current. The
current is controlled with a built-in current controller, which is defined as in Figure 7.2 where:

    • Kd is the d-axis proportional gain
    • Td is the d-axis integration time constant in s
    • Kq is the q-axis proportional gain
    • Tq is the q-axis integration time constant in s

                                 Figure 7.2: Built-in current controller

The voltage of the internal voltage source is calculated in the d-q-frame as follows:

                                    u1d = idu − 2 · π · fnom · l1 · iq                       (86)
                                    u1q = iqu + 2 · π · fnom · l1 · id                       (87)

where the inductance l1 in p.u. is calculated as:
                                               p
                                                  z12 − r12
                                         l1 =                                                (88)
                                              2 · π · fnom
<!-- p.55 -->

The voltage is transformed back to the system coordinates and applied to the voltage source
using cosu and sinu (see Equations 67 and 68) as:
                                         u1r = cosu · u1d − sinu · u1q                       (89)
                                         u1i = sinu · u1d + cosu · u1q                       (90)

### 7.3 Current source model

By putting one of the time constants Td and Tq equal to zero, the built-in current controller can
be disabled and the input signals i2d ref and i2q ref can be used. The model represents an
ideal current source where the positive and negative sequence current can be controlled (Figure
7.3).

               Figure 7.3: Current source model for positive and negative sequence

Input Signals:

    • id ref : d-Axis Current Reference in p.u.
    • iq ref : q-Axis Current Reference in p.u.
    • i2d ref : Negative sequence d-Axis Current Reference in p.u.
    • i2q ref : Negative sequence q-Axis Current Reference in p.u.
    • cosref : cos(dq-Reference Angle)
    • sinref : sin(dq-Reference Angle)

The resulting d-q current from the static generator are obtained as (based on cosu and sinu see
Equations 67 and 68):
                                id = id ref + (i2d ref · cos2u + i2q ref · sin2u)            (91)
                                iq = iq ref + (−i2d ref · sin2u + i2q ref · cos2u)           (92)
                                              2
                        cos2u = 2 · (cosu) − 1                                               (93)
                        sin2u = 2 · sinu · cosu                                              (94)
where the following transformation between the d-q and positive sequence current is valid:
                                         id = cosu · i1r + sinu · i1i                        (95)
                                         iq = −sinu · i1r + cosu · i1i                       (96)

### 7.4 Phase current source model

Current source model when iin a is connected If the input signal iin a is connected, the model
used is a pure current source as shown in Figure 7.4.
<!-- p.56 -->

                 Figure 7.4: Current source model using phase currents as inputs

This model is available only for the three phase static generator.

### 7.5 Voltage source model

The voltage source model of the EMT Simulation is using the input signals u1r in, u1i in and
u0 in and is shown in Figures 7.5 and 7.6.

                            Figure 7.5: Voltage source model (alpha-beta)

                          Figure 7.6: Voltage source model (zero sequence)

The zero sequence resistance and inductance are defined as:

                                          r0 = r1 · R0toR1                                  (97)
                                          l0 = l1 · X0toX1                                  (98)

where R0toR1 and X0toX1 can be defined in the RMS and EMT data page (only for 3PH-E
technology).

This model is equivalent as the voltage source model for the RMS-simulation.

#### 7.5.1 Reference element model

If the static generator is the reference element in the system, it can be only used as a voltage
source model. The static generator has then the full controllability of the voltage magnitude and
frequency through the voltage inputs.
<!-- p.57 -->

If the voltage inputs are not connected when the static generator is the reference element in the
system, then only the frequency of the voltage outputs can be controlled. The voltage outputs
are constructed by using the amplitude of the voltages (initialised from the load flow calculation)
and a rotating angle with 2 · π · F nom · f 0 or 2 · π · F 0Hz. If one of the two frequency input signals
are not connected, then the angle rotates constantly with 2 · π · F nom.
<!-- p.58 -->

## 8 Minimum operation voltage in the RMS/EMT models

This feature can be used to block (switch-off) the static generator if the voltage drops under the
given minimum voltage (Switch-off threshold). The static generator is unblocked (switched-on)
if the voltage rises above the Switch-on threshold. This is done immediately or after a given
delay Switch-on delay.

During the blocked state of the element the current is set to zero. The absolute value of the
positive sequence voltage is used to detect if a threshold has been reached. In the single phase
EMT model, the absolute voltage of the internal PLL is used.

This feature is not supported by the constant impedance RMS model.
<!-- p.59 -->

## 9 Input/output definition of dynamic models

### 9.1 Stability model (RMS)

#### 9.1.1 Current source model

                                Table 9.1: Input definition of the RMS model

           Parameter       Description                                                Unit
           id ref          d-Axis Current Reference                                   p.u.
           iq ref          q-Axis Current Reference                                   p.u.
           cosref          cos(dq-reference angle)
           sinref          sin(dq-reference angle)
           i2d ref         Negative Sequence Current, d-Axis Current Reference        p.u.
           i2q ref         Negative Sequence Current, q-Axis Current Reference        p.u.
           cos2ref         cos(negative sequence dq-reference angle)
           sin2ref         sin(negative sequence dq-reference angle)
           simModel        0 - Current source model, 1 - Voltage source model

                                Table 9.2: Output definition of the RMS model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.

#### 9.1.2 Voltage source model

                                Table 9.3: Input definition of the RMS model

             Parameter          Description                                          Unit
             u1r in             Voltage input, real part                             p.u.
             u1i in             Voltage input, imaginary part                        p.u.
             u2r in             Negative Sequence Voltage input, real part           p.u.
             u2i in             Negative Sequence Voltage input, imaginary part      p.u.
             u0r in             Zero Sequence Voltage input, real part               p.u.
             u0i in             Zero Sequence Voltage input, imaginary part          p.u.
             f0                 Frequency-Input (only if reference element)          p.u.
             F0Hz               Frequency-Input (only if reference element)          Hz
             simModel           0 - Current source model, 1 - Voltage source model

                                Table 9.4: Output definition of the RMS model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.
<!-- p.60 -->

#### 9.1.3 Constant impedance model

                                Table 9.5: Output definition of the RMS model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.

#### 9.1.4 Constant power model

                                Table 9.6: Input definition of the RMS model

                            Parameter       Description             Unit
                            Pext            Active Power Input      p.u./MW
                            Qext            Reactive Power Input    p.u./Mvar
                            scale           Scale Factor

                                Table 9.7: Output definition of the RMS model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.
<!-- p.61 -->

### 9.2 EMT model

#### 9.2.1 Current source model - current controlled voltage source

                                Table 9.8: Input definition of the EMT model

           Parameter       Description                                           Unit
           id ref          d-Axis Current Reference                              p.u.
           iq ref          q-Axis Current Reference                              p.u.
           cosref          Cos(dq-Reference-Angle)
           sinref          Sin(dq-Reference-Angle)
           simModel        0 - Current source model, 1 - Voltage source model

                                Table 9.9: Output definition of the EMT model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.

#### 9.2.2 Current source model for positive and negative sequence

#### Voltage source model

#### Pure current source Model (when iin_a is connected)

                                Table 9.10: Input definition of the EMT model

           Parameter       Description                                           Unit
           id ref          d-Axis Current Reference                              p.u.
           iq ref          q-Axis Current Reference                              p.u.
           cosref          Cos(dq-Reference-Angle)
           sinref          Sin(dq-Reference-Angle)
           i2d ref         Negative Sequence Current, d-Axis Current Reference   p.u.
                           (if internal current controller is disabled)
           i2q ref         Negative Sequence Current, q-Axis Current Reference   p.u.
                           (if internal current controller is disabled)
           simModel        0 - Current source model, 1 - Voltage source model

                            Table 9.11: Output definition of the EMT model

                                    Parameter     Description       Unit
                                    xspeed        Frequency         p.u.
                                    id            Current, d-Axis   p.u.
                                    iq            Current, q-Axis   p.u.
