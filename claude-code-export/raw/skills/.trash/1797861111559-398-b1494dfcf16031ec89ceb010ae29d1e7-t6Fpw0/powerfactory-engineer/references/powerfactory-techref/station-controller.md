# PowerFactory 2025 Technical Reference: Station Controller (ElmStactrl)

Source: `TechRef_StationController.pdf`, DIgSILENT PowerFactory 2025, 33 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Definition (p.5)
- 2 Load Flow Analysis (p.5)
  - 2.1 Control Mode Options (p.5)
    - 2.1.1 Voltage Control Mode Options (p.6)
    - 2.1.2 Reactive Power Control Mode Options (p.7)
    - 2.1.3 Power Factor Control Mode Options (p.11)
    - 2.1.4 tan(phi) Control Mode Options (p.15)
  - 2.2 Reactive Power Distribution (p.15)
    - 2.2.1 Calculation of Contributions (Dispatched Active Power, Rated Power and Individual Reactive Power) (p.16)
    - 2.2.2 Calculation of Contributions (Maximise Reactive Reserves) (p.19)
    - 2.2.3 Calculation of Contributions (Voltage Setpoint Adaptation) (p.19)
  - 2.3 Topology Methods (p.20)
    - 2.3.1 Voltage Level Busbar Detection (p.20)
    - 2.3.2 Busbar Detection / Bus Target Voltage Detection (p.21)
    - 2.3.3 Step-up Transformer Detection (p.21)
    - 2.3.4 Controlled "HV-Node" (p.22)
    - 2.3.5 "LV-Node" (p.22)
  - 2.4 Step-up Transformer Control (p.22)
    - 2.4.1 HV Controlling Logic (p.22)
    - 2.4.2 LV Controlling Logic (p.26)
    - 2.4.3 3-Winding Transformer as step-up transformer (p.26)
  - 2.5 Shunt/Filter Control (p.27)
  - 2.6 Usage Hints (p.28)
    - 2.6.1 Individual Machines' Reactive Power Limits (p.28)
    - 2.6.2 PWM-Converter Restrictions (p.28)
- Input Parameter Definitions (p.29)

---
<!-- p.5 -->

## 1 General Description

The Station Control object (or station controller) is used in Load Flow calculations to simulate
the behaviour of automatic control devices and/or operator action. It acts on sources of reactive
power and, optionally, on transformers with tap changers, to achieve a target voltage at a certain
bus or a target reactive power flow through a cubicle/boundary, or a target power factor at a
cubicle/boundary.

The Station Control object has numerous options. For example, the user may select whether
voltage control should include reactive power droop, whether the target voltage should be de-
rived from the busbar properties by considering the switching arrangement, whether the con-
troller may act on the tap changers of step-up transformers, and what the relative contribution
of reactive power of the individual sources should be.

### 1.1 Definition

In order to define a station controller, multi-select the reactive power sources and the bus whose
voltage is to be controlled. Valid reactive power sources include synchronous and asynchronous
machines, static generators, static var systems (SVS), and PWM-Converter models with certain
restrictions (see Section 2.6.2). Then enter the desired name in the Basic Data tab of the dialog.

A multi-selection is made as follows:

    • Left-clicking the first element (e.g. the bus) and, while keeping the Control key pressed,
      left-click the remaining elements (e.g. the reactive power sources).
    • right-click on any of the selected elements, and select Define → Station Control from
      the pop-up menu.
       The station controller acts on the selected machines (or static generators or SVSs). It
       does not act on elements that are in a separated area, or that are out of service.

## 2 Load Flow Analysis

### 2.1 Control Mode Options

Four different control modes are available:

    • Voltage control

    • Reactive power control
    • Power factor control
    • tan(phi) control.

Voltage control is done at a certain busbar/ terminal, whereas reactive power, power factor and
tan(phi) control is done at a cubicle or boundary.
<!-- p.6 -->

#### 2.1.1 Voltage Control Mode Options

Controlled Phases
The voltage value to be controlled can be the positive sequence voltage value, the average of
the three phases voltage, or a specific phase voltage value. This option has relevance only in
the unbalanced load flow.

Controlled Node
This is the busbar or the terminal where the voltage will be controlled by adapting the reactive
power. The busbar can either be user or automatically selected.

User Selection of Node
The user selects the controlled terminal. The controller uses the voltage set-point specified
within the station controller or within the controlled terminal according the option Station Con-
troller/ Bus target voltage.

Automatic Selection of Node
If the Automatic Selection option is selected, the controller finds the busbar at which the voltage
is to be controlled, starting at the machines (or static generators of SVSs), and using the nominal
voltage as a criteria. Depending on the switching arrangement of the “upstream” busbars, the
controller forms one or more controlling groups. A controlling group defines the voltage set-point
and the network elements that can be used to achieve the set-point. If no busbar is found at the
corresponding voltage level, the station control will control the voltage of the connected terminal
by using the local voltage set point of the machine.

For example, the upstream busbar may be a single busbar system with a section breaker having
a group of generators connected to each of the terminals. With the option Automatic Selection
enabled, the controller defines either one controlling group or two controlling groups, depending
on whether the section breaker is closed or open. If the breaker is closed, the busbar section
with the lowest priority determines the target voltage. If the breaker is open, each busbar section
determines a target voltage.

Enable Droop
This option is only available if the controller mode is set to Voltage Control and the controlled
busbar is user selected. A cubicle or a boundary can be selected as Q-measurement point
(pQmeas). The voltage set point is modified depending on the reactive power flow at the Q-
measurement point as follows:

                                   u′setp = usetp + Qmeas /Qdroop

where:

usetp Voltage set point in p.u. of the busbar
u′setp Voltage set point in p.u., including the droop characteristic.
Qmeas Measured reactive power in Mvar
Qdroop Droop in Mvar/p.u.

The droop can be entered alternatively as percent value of the rated reactive power:

                                   Qdroop = Srated ∗ 100/ddroop

where:
<!-- p.7 -->

Srated Rated reactive power in Mvar
ddroop Droop in %

The third alternative is to enter the droop value defined by a delta(V) value:

                                     Qdroop = Srated /deltaV

where:

Srated Rated reactive power in Mvar
deltaV Droop in p.u.

If no Q-Measurement Point is selected, the measured reactive power is set to zero. The Q-
flow direction of the Q-Measurement Point should be equal to the Q-flow direction of the select
machines.

#### 2.1.2 Reactive Power Control Mode Options

There are three modes of reactive power control:

    • Const. Q
    • Q(V)-Characteristic

    • Q(P)-Characteristic.

In case when the reactive power is controlled at a remote cubicle or boundary (Control Q at),
an automatic topological check proofs if the reactive power could be controlled by at least one
selected machine (e.g. not possible when the breaker is opened) An information message
is issued in the Output Window Reactive power flow at the measurement location cannot be
influenced by the Station Controller; reverting to local control of individual machines. if the
reactive power could not be controlled. The machine will then be infeed the corresponding
entered dispatched reactive power.

##### 2.1.2.1 Const. Q

This mode controls the reactive power flow to keep it constant at the specified target value Q
Setpoint.

Control Q at
A cubicle or a boundary can be selected, at which the reactive power flow is controlled by the
station controller. The value entered at Q Setpoint is used as the target reactive power value.

Example:
<!-- p.8 -->

                                  Figure 2.1: Q change response setting

Q change response
The parameter Q change response is used only when the ”Consider reactive power limits” Load
Flow option is used and only in the case when the controlled element is in the limit and can
be released from the limit. It defines the reactive power response at the controlled cubicle
or boundary interchange point related to the generator in-feed. This parameter needs to be
set as same, if a positive reactive power change at the controlled element (always seen as
a generator), produces a positive reactive power change at the control point (red example in
Figure 2.1). The same setting is valid, if for a negative reactive power change, a negative
reactive power response is obtained. If the response is opposite, then this parameter needs to
be set as opposite (blue example in Figure 2.1).

##### 2.1.2.2 Q(V)-Characteristic with Q(V)-Curve selection

The characteristic can be defined by using a separate Q(V)-Curve (IntQvcurve) in the opera-
tional library of the project or in a customer library. The characteristic is when specified in the
Q(V)-Curve object.

Further details regarding using Q(V)-Curve object (IntQvcurve), see Technical Reference of the
Q(V)-Curve

Further are the following parameter required:

    • Control Q at:
      A cubicle or a boundary can be selected, at which the reactive power flow is controlled by
      the station controller.
    • Q change response:
      The parameter Q change response is used only when the ”Consider reactive power limits”
      Load Flow option is used and only in the case when the controlled element is in the limit
      and can be released from the limit. It defines the reactive power response at the controlled
      cubicle or boundary interchange point related to the generator in-feed. This parameter
      needs to be set as same, if a positive reactive power change at the controlled element
<!-- p.9 -->

       (always seen as a generator), produces a positive reactive power change at the control
       point (red example in Figure 2.1). The same setting is valid, if for a negative reactive power
       change, a negative reactive power response is obtained. If the response is opposite, then
       this parameter needs to be set as opposite (blue example in Figure 2.1).
       Note: The Q(V)-Curve can be configured with a generator or with a load droop orienta-
       tion. In case if the Q change response is “same”, it is expected that the Q(V)-Curve is in
       generator oriented droop orientation, when the orientation is “opposite” it is expected that
       the Q(V)-Curve is in load oriented droop orientation. If this is not the case, the charac-
       teristic is automatically rotated and in addition the reactive power limits of the curve Qmin
       and Qmax .
    • Reference Node:
      This is the busbar or the terminal where the voltage will be measured.
    • Rated reactive power:
      In case if the droop of Q(V)-Curve is defined in p.u. the rated reactive power is required to
      re-calculate the droop in Mvar/p.u. (Qdroop = Srated·100
                                                        ddroop ).

    • Reference voltage:
      The characteristic can be shifted vertically when it is defined without voltage deadband
      by changing the reference voltage parameter (u0qvref, internally mapped to the voltage
      setpoint parameter usetp).
    • Q setpoint:
      The characteristic can be shifted horizontally when it is defined with voltage deadband by
      changing the reactive power setpoint (Q Setpoint).

##### 2.1.2.3 Q(V)-Characteristic without Q(V)-Curve selection

The Q(V)-Characteristic follows a specified characteristic as shown in the picture below.

                 Figure 2.2: Q(V)-Characteristic for Droop orientation as ”generator”

The station controller acts as a reactive power controller with a variable setpoint, Q Setpoint.
While the reference voltage is within the deadband, the entered reactive power setpoint is kept.
<!-- p.10 -->

If the reference voltage leaves the deadband, the reactive power setpoint is adapted accord-
ing to the droop entered by the user and the voltage deviation from the respective end of the
deadband.

Additionally, the option Different droop values allows specifying two different droop values, one
for the overexcited side (Qdroopoe), and another for the underexcited side (Qdroopue). In case
when the option is not enabled then Qdroopoe = Qdroopue = Qdroop.

Further are the following parameter required:

    • Control Q at
      A cubicle or a boundary can be selected, at which the reactive power flow is controlled by
      the station controller.
    • Q change response:
      The parameter Q change response is used only when the ”Consider reactive power limits”
      Load Flow option is used and only in the case when the controlled element is in the limit
      and can be released from the limit. It defines the reactive power response at the controlled
      cubicle or boundary interchange point related to the generator in-feed. This parameter
      needs to be set as same, if a positive reactive power change at the controlled element
      (always seen as a generator), produces a positive reactive power change at the control
      point (red example in Figure 2.1). The same setting is valid, if for a negative reactive power
      change, a negative reactive power response is obtained. If the response is opposite, then
      this parameter needs to be set as opposite (blue example in Figure 2.1).
       Note: For Q change response “same” (generator oriented), the droop must be entered as
       negative value, to get a corresponding characteristic like in figure 2.2.
    • Reference Node:
      This is the busbar or the terminal where the voltage will be measured.
    • Qmin, Qmax:
      The lower and upper limits of the Q(V)-Characteristic.
    • Droop:
      The droop value can be entered in Mvar/p.u.. The droop can be entered alternatively as
      percent value of the rated reactive power:

                                      Qdroop = Srated · 100/ddroop

       where:
       Srated is the rated reactive power in Mvar and ddroop is the droop in %.
       The third alternative is to enter the droop value defined by a delta(V) value:

                                         Qdroop = Srated /deltaV

       where:
       Srated is the rated reactive power in Mvar and deltaV is the droop in p.u..
       See also note of item Q change response.
    • Voltage Deadband
      The parameters Lower Voltage Limit (Umin) and Upper Voltage Limit (Umax) define the
      deadband.

##### 2.1.2.4 Q(P)-Characteristic

The Q(P)-Characteristic follows the user-specified characteristic entered in the object pointed
by Q(P)-Curve.
<!-- p.11 -->

In the characteristic, the reactive power values can be defined for positive and negative active
power (useful for example for a pump storage). For active power points outside the defined
characteristic a linear approximation of the values is used (for active power values outside the
definition the characteristic is not mirrored). The parameters Qmin and Qmax are used to limit
the minimum and maximum controllable values of the reactive power independent if the option
consider reactive power limit is enabled or not in the load flow command.

                                  Figure 2.3: Example of a Q(P)-Characteristic

Further details regarding using Q(P)-Curve object (IntQvcurve), see Technical Reference of the
Q(P)-Curve

Control Q at
A cubicle or a boundary can be selected, at which the reactive power flow is controlled by the
station controller, and at which the active power is measured.

Q change response
The parameter Q change response is used only when the ”Consider reactive power limits” Load
Flow option is used and only in the case when the controlled element is in the limit and can
be released from the limit. It defines the reactive power response at the controlled cubicle
or boundary interchange point related to the generator in-feed. This parameter needs to be
set as same, if a positive reactive power change at the controlled element (always seen as
a generator), produces a positive reactive power change at the control point (red example in
Figure 2.1). The same setting is valid, if for a negative reactive power change, a negative
reactive power response is obtained. If the response is opposite, then this parameter needs to
be set as opposite (blue example in Figure 2.1).

When the “same” is set, the Q(P)-Curve should be defined as generator oriented and for “oppo-
site” the curve should be defined as load oriented. In case when the orientation is different the
characteristic is then rotated. For further details see technical reference of the Q(P)-Curve.

#### 2.1.3 Power Factor Control Mode Options

There are two modes of power factor control:
<!-- p.12 -->

    • Const. PF

    • cosphi(P)-Characteristic

##### 2.1.3.1 Const. PF

This mode controls the power factor to keep it constant at the specified target value Power
Factor.

Control Q at
A cubicle or a boundary can be selected at which the power factor is controlled by the station
controller. The value entered for Power Factor and the option cap./ind. determine the target
power factor.

Q change response
The parameter Q change response is used only when the ”Consider reactive power limits” Load
Flow option is used and only in the case when the controlled element is in the limit and can
be released from the limit. It defines the reactive power response at the controlled cubicle
or boundary interchange point related to the generator in-feed. This parameter needs to be
set as same, if a positive reactive power change at the controlled element (always seen as
a generator), produces a positive reactive power change at the control point (red example in
Figure 2.1). The same setting is valid, if for a negative reactive power change, a negative
reactive power response is obtained. If the response is opposite, then this parameter needs to
be set as opposite (blue example in Figure 2.1).

In case when the power factor is controlled at a remote cubicle or boundary (Control Q at),
an automatic topological check proofs if the power factor could be controlled by at least one
selected machine (e.g. not possible when the breaker is opened) An information message
is issued in the Output Window Reactive power flow at the measurement location cannot be
influenced by the Station Controller; reverting to local control of individual machines. if the
power factor could not be controlled. The machine will then be infeed the corresponding entered
dispatched reactive power.

##### 2.1.3.2 cosphi(P)-Characteristic

The cosphi(P)-Characteristic will follow a specified characteristic as shown in the pictures below,
depending on how the limits are specified.
<!-- p.13 -->

                         Figure 2.4: cosphi(P)-Characteristic: pf under >pf over

                         Figure 2.5: cosphi(P)-Characteristic: pf under <pf over

The station controller acts as a power factor controller at the control point. The controlled power
factor is determined from the characteristic for a specific active power flow.

The user needs to define the cosphi(P)-Characteristic with two points (limits). The overexcited
limit is defined with the parameters p over and pf over, and the underexcited limit is defined
with the parameters p under and pf under. The characteristic can be defined only for positive
active power. For negative active power values, the characteristic is mirrored.
<!-- p.14 -->

##### 2.1.3.3 cosphi(V)-Characteristic

The cosphi(V)-Characteristic will follow a specified characteristic as shown in the pictures below,
depending on how the limits are specified.

                         Figure 2.6: cosphi(V)-Characteristic: pf under >pf over

                         Figure 2.7: cosphi(V)-Characteristic: pf under <pf over

The station controller acts as a power factor controller at the control point. The controlled power
factor is determined from the characteristic for a specific voltage value.

The user needs to define the cosphi(V)-Characteristic with two points (limits). The overexcited
<!-- p.15 -->

limit is defined with the parameters u over and pf over, and the underexcited limit is defined
with the parameters u under and pf under.

#### 2.1.4 tan(phi) Control Mode Options

The tan(phi) control mode is nearly identical to the “Power Factor” control mode. The internal
reactive power set-point is the product of the tan(phi) value and the measured active power:

                                        setq = tansetp ∗ pctrl

Control Q at
A cubicle or a boundary can be selected at which the tan(phi) value is controlled by the station
controller.

Q change response
The parameter Q change response is used only when the ”Consider reactive power limits” Load
Flow option is used and only in the case when the controlled element is in the limit and can
be released from the limit. It defines the reactive power response at the controlled cubicle
or boundary interchange point related to the generator in-feed. This parameter needs to be
set as same, if a positive reactive power change at the controlled element (always seen as
a generator), produces a positive reactive power change at the control point (red example in
Figure 2.1). The same setting is valid, if for a negative reactive power change, a negative
reactive power response is obtained. If the response is opposite, then this parameter needs to
be set as opposite (blue example in Figure 2.1).

In case when the tan(phi) is controlled at a remote cubicle or boundary (Control Q at), an
automatic topological check proofs if the tan(phi) could be controlled by at least one selected
machine (e.g. not possible when the breaker is opened) An information message is issued in
the Output Window Reactive power flow at the measurement location cannot be influenced by
the Station Controller; reverting to local control of individual machines. if the tan(phi) could not
be controlled. The machine will then be infeed the corresponding entered dispatched reactive
power.

### 2.2 Reactive Power Distribution

Contribution of the different reactive power sources to the control of the voltage is specified in
this part of the dialog.

Every source is assigned a contribution factor (Kp ) that indicates the percentage to feed an
actual value, in addition to its set point. This factor is calculated according to five different
options:

    • Dispatched Active Power
      The contribution Kp factor is proportional to the dispatch active power specified for the
      source. In this case, the higher the active power infeed of a source, the higher will be its
      contribution in controlling the reactive power.
        The entered value of the dispatched active power is used (pgini), inclusive characteristics,
        wind zone scaling factor and the scaling factor of the generator (only for static generators
        available) (scale0).
<!-- p.16 -->

        Note: the following adaption of the active power are not taken for the calculation of the
        contribution factor Kp :
          – the load flow scaling factor for generation
          – when the active power is adapted by a secondary controller, by primary controlled
            load flow or according to inertias
          – when the active power of the machines/sources is adapted by one of the balancing
            option of the load flow command.
    • Rated Power
      The contribution Kp factor is proportional to the rated apparent power (MVA) of the device.
    • Individual Reactive Power
      The percentage of each contribution can be set individually. The Kp factors for each
      source will be normalized, so that their sum always will be 100%.
    • Maximise Reactive Reserve
      The contribution Kp factor is calculated to optimize the reactive power reserve of the
      sources.

    • Voltage Setpoint Adaptation
      The reactive power will be automatically distributed by modifying the local voltage setpoint
      of each generator.

#### 2.2.1 Calculation of Contributions (Dispatched Active Power, Rated Power and Individual Reactive Power)

The relationships between the station controller and the belonging sources are as follows:

Selection of Controlled Busbar: User Selection

One single busbar example:
<!-- p.17 -->

The actual reactive power of each source is given by:

    • If option Consider reactive power dispatch is enabled:

                                        Qi = Qdispatch i + dQi

    • if disabled:
                                               Qi = dQi

where:

                                        dQi = Kqi · dqsco

Qi is the source actual reactive power output
Qdispatch i is the specified dispatch reactive power for the source
dQ is the change of reactive power of the source
Kqi is the factor assigned for the source
dqsco is the additional reactive power needed to keep the voltage at the specified setpoint of the
controlled node

Selection of Controlled Busbar: Automatic Selection

One single busbar system with a section breaker example:
<!-- p.18 -->

The actual reactive power of each source is given by:

    • If option Consider reactive power dispatch is enabled:

                                       Qij = Qdispatch ij + dQij

    • if disabled:
                                              Qij = dQij

where:

                                      dQij = Kqij · dqscoi

Qij is the source actual reactive power output
Qdispatch ij is the specified dispatch reactive power for the source
dQ is the change of reactive power of the source
Kqij is the factor assigned for the source. This factor is normalized for the controlling group of
<!-- p.19 -->

sources
dqscoi is the additional reactive power needed to keep the voltage at the specified setpoint of
the controlled node

#### 2.2.2 Calculation of Contributions (Maximise Reactive Reserves)

The relationships between the station controller and the belonging sources are as follows:

For both User Selection and Automatic Selection:

The actual reactive power of each source is given by:

                                           Qi = Qstati

where:

Qi is the actual reactive power output of the source
Qstat i is the reactive power of the source calculated by the station controller

If the load flow option Consider Reactive Power Limits is enabled and a machine runs in his
limits (Qmin,Qmax), the machine is ignored for the reactive power participation calculation.

#### 2.2.3 Calculation of Contributions (Voltage Setpoint Adaptation)

With this option, the reactive power is automatically distributed by modifying the local voltage
setpoint of each generator. For each generator local terminal voltage will be controlled by the
generators using the local voltage setpoint (usetp) and the delta u signal (du) of the station
controller.
<!-- p.20 -->

                                  Figure 2.8: Voltage Setpoint Adaptation

Limitations:

    • Only possible for one generator per local terminal (fails if more than one generator controls
      the same local voltage)
    • Not supported for SVS (error message is printed)

Generator limits:

    • Generator check if the actual voltage setpoint (usetp + du) is within the voltage control
      limits (usp min, usp max), if not the parameter i ulim is set and the voltage is kept fixed
      (u = uspmin or u = uspmax ).

    • In addition the generator checks if the actual Q is within the reactive power limits (Qmin,
      Qmax)

### 2.3 Topology Methods

#### 2.3.1 Voltage Level Busbar Detection

The search routine starts from the terminal of the machines and stops at the following criteria:

    • Open switch (breakers, isolators, fuses)

    • Transformers (step-down, e.g. from MV or LV voltage level)
    • After first voltage level terminal was passed (nominal voltage of terminal >= “Busbar
      Search Criteria >=”), the automatic “Busbar detection” is used to find the next busbar
      with the lowest voltage priority (see chapter 2.3.2).

If no voltage level busbar was found (e.g. open breaker), the machine is controlling the local
busbar voltage and the voltage set point parameter in the machine model is used as target
voltage.
<!-- p.21 -->

#### 2.3.2 Busbar Detection / Bus Target Voltage Detection

The search routing starts from the selected terminal and stops at the following criteria:

    • Open switch (breakers, isolators, fuses)
    • Transformers
    • If in the equipotential area of the terminal is a busbar

The busbar with the lowest voltage priority (>=0) number is used for the controlled busbar and
the corresponding target voltage.

If more than one equipotential with busbars is found, the busbar detection stops and no control-
ling busbar is used.

For example:

     Figure 2.9: HV busbar will not be found           Figure 2.10: BB3 or BB4 will be found

#### 2.3.3 Step-up Transformer Detection

The step-up transformer detection is required when the option “Step-up transformer control” is
enabled. The search routine starts from all “In-service” machines/svs of the station controller.
The stop criteria is the following:
<!-- p.22 -->

    • Open switches (breakers, isolators, fuses)

    • Step-down transformer (from LV/MV voltage level to HV or EHV voltage level)

If no step-up transformer is found, the machines/svs controls the local busbar voltage (the volt-
age setpoint parameter in the machine/svs model is used as target voltage). If the option “Spin-
ning if circuit-breaker is open” is enabled in the generator model, a warning message is printed
in the output window.

#### 2.3.4 Controlled "HV-Node"

The search routine starts from the internal HV-node of the step-up transformer. The stop criteria
is as follows:

    • Open switch (breakers, isolators, fuses)
    • Transformer (3-Winding, 2-Winding)
    • After first busbar was passed, all elements except closed switches (switch devices) are
      stop criteria too.

The busbar with the lowest voltage priority (>=0) number is used for the controlled busbar and
the corresponding target voltage. If no HV busbar was found (e.g. open HV breaker), the
generator controls the local busbar voltage (the voltage setpoint parameter in the generator
model is used as target voltage).

#### 2.3.5 "LV-Node"

The node of the connected generator is used for the controlled busbar. As target voltage the
voltage setpoint parameter of the generator is used.

### 2.4 Step-up Transformer Control

#### 2.4.1 HV Controlling Logic

For generators with connected step-up transformer and found HV-node, the topologically con-
nected HV busbar is used for the voltage controlled HV node. See also chapter 2.3.4.

For generators without step-up transformer (with open breaker between generator and trans-
former) or open HV-circuit breaker (no HV-node found), the node of the connected generator is
used for the voltage controlled node. See also chapter 2.3.5.

##### 2.4.1.1 Flat Start Mode

The “Flat start” mode is used only if the “Automatic Tap Adjustment” in the Load Flow command
is enabled and at least for one transformer is the “Automatic Tap Changing” is enabled. If the
option is disabled or the “Automatic Tap Changing” is for all transformer disabled the station
controllers is using directly the “Non-flat start” mode (see chapter 2.4.1.2).
<!-- p.23 -->

The target voltage of the HV-busbar is controlled by the generators and the LV-busbar is con-
trolled by the transformers.

If the “Automatic Tap Changing” option in the step-up transformer is enabled, the transformer
is controlling the corresponding LV-busbar. The upper and lower limit of the target voltage is
depending on the “Additional Voltage per Tap” parameter (dutap in %) of the transformer type.

                                      uupper = usetp + (dutap/100)
                                      ulower = usetp − (dutap/100)

Where usetp is the voltage setpoint of generator.

The taps are changed in the “outer loop” of the Load Flow calculation if the calculated voltage
(uLV −busbar ) is outside the upper and lower voltage limit. The tap changes for the transformers
are calculated as follows:

                            deltaT ap = abs((uLV −busbar − usetp)/(dutap/100))

Depending on if the tap is modelled on HV-side or LV-side, the tap is decreased or increased.
For a transformer with a tap on the HV-Side:

    • the tap is decreased by deltaT ap: if the calculated voltage uLV −busbar < ulower

    • the tap is increased by deltaT ap: if the calculated voltage uLV −busbar > uupper

The tap position is limited according to the minimum and maximum tap position of the trans-
former. A “pcl” (protocol) message is printed in the PowerFactory output window if the tap
position is reaching the minimum or maximum position.

All “Automatic Tap Changing” settings in the step-up transformer dialog are not considered,
except the “Automatic Tap Changing” option.

If no step-up transformer is connected, each generator is controlling the local busbar voltage.

##### 2.4.1.2 Non-Flat Start Mode

The non-flat start mode is used for “non flat” Load Flow calculation (e.g. contingency analysis), if
the “Automatic Tap Adjustment” option in the Load Flow command is disabled or if the “Automatic
Tap Changing” is for all transformer disabled and also after the “flat start” mode is successfully
solved.

In the “non-flat start mode” each generator controls the local voltage (LV-busbar), the voltage
setpoint in the generator model is used. For details see chapter 2.4.1.3.

Step 1:

The step-up transformers are controlling the HV-busbar voltage. If the voltage is outside the
voltage band (lower and upper bound) and the corresponding generator is not reaching the
reactive power limit, the new tap for the transformer is calculated as follows:
<!-- p.24 -->

                         deltaT ap = abs((uHV −busbar − usettarget )/(dutap/100))

Where usettarget is the target voltage of HV-busbar.

Depending on whether the tap is modelled on HV-side or LV-side, the transformer tap is de-
creased or increased. For a transformer with a tap on HV-Side:

    • the tap is increased by deltaT ap: if the calculated voltage uHV −busbar < ulower , then
      ulower = usettarget + dvmin/100

    • the tap is decreased by deltaT ap: if the calculated voltage uHV −busbar > uupper , then
      uupper = usettarget + dvmax/100

Where dvmin is the “Delta V min” of HV-busbar and dvmax is the “Delta V max” of HV-busbar.

The tap position is limited according to the minimum and maximum tap position of the trans-
former. A “pcl” (protocol) message is printed in the PowerFactory output window if the tap
position is reaching the minimum or maximum position.

Step 2 (only for option: “Maximise Reactive Reserve”):

If more than one transformer (generator) is in a group, the reactive power contribution of all
generators not reaching the reactive power limit is controlled by the step-up transformer tap as
follows:

                                            Gen
                                            P               Gen
                                                            P
                                                  Qm(i) −         Qmin(i)
                                           i=0              i=0
                                    Ktot = Gen                Gen
                                           P                   P
                                                  Qmax(i) −         Qm(i)
                                            i=0               i=0

Where:

    • Gen is the number of generators in the controlling logic group not reaching the reactive
      power limits
    • Qm(i) is the measured reactive power output of the generator “i”.

                                            Ktot · Qmax(i) + Qmin(i)
                                   K(i) =
                                                     1 + Ktot

Where:

    • K(i) is the reactive power participation for generator “i”.

To check if the reactive power participation of the generators can be modified by the step-up
transformer the reactive power changes per tap is calculated for each step-up transformer:
<!-- p.25 -->

                                                     dutap(i)
                                       dQtap(i) =
                                                    100 · xpu(i)

Where:

    • dutap(i) is the additional voltage per tap (in %) for step-up transformer “i”
    • xpu(i) is the transformer reactance in p.u. based on 1 MVA for step-up transformer “i”

The tap is changed if the reactive power limits are not reached for the corresponding generator
and:

    • the tap is increased (+1) for step-up transformer “i” if Qm(i) < K(i) − dQtap(i)/2
    • the tap is decreased (-1) for step-up transformer “i” if Qm(i) > K(i) + dQtap(i)/2

##### 2.4.1.3 LV Generator control

If the generator control the local voltage and more than one generator is connected on the same
LV busbar (equipotential area).

Example:

                                  Figure 2.11: LV Generator Control

The voltage setpoint of the first listed generator (in the station controller) is used to control the
LV busbar. The reactive power contribution is calculated according to the “Maximise Reactive
Reserve” criteria.
<!-- p.26 -->

#### 2.4.2 LV Controlling Logic

For generators with step-up transformer, the topologically connected HV busbar is used for the
voltage controlled HV node. See also chapter 2.3.4.

For generators without step-up transformer (with open breaker between generator and trans-
former) or open HV-circuit breaker (no HV-node found), the node of the connected generator is
used for the voltage controlled node. See also chapter 2.3.5. The transformer LV controlling
logic is disabled.

The generator voltage setpoint in the generator model is used for controlling the voltage of the
LV-busbar by the transformers, the HV-busbar is controlled by the generators.

If the “Automatic Tap Changing” option in the step-up transformer is enabled, the transformer
is controlling the corresponding LV-busbar. The upper and lower limit of the target voltage is
depending on the “Additional Voltage per Tap” parameter (dutap in %) of the transformer type.

                                       uupper = usetp + (dutap/100)
                                    u(lower) = usetp − (dutap/100)

Where usetp is the voltage setpoint of the generator.

The taps are changed in the “outer loop” of the Load Flow calculation if the calculated voltage
(uLV −busbar ) is outside the upper and lower voltage limit. The tap changes for the transformers
are calculated as follows:

                         deltaT ap = abs((uLV −busbar − usettarget )/(dutap/100))

Depending on if the tap is modelled on HV-side or LV-side the tap is decreased or increased.
For a transformer with tap on HV-Side:

    • the tap is decreased by deltaT ap: if the calculated voltage uLV −busbar < ulower
    • the tap is increased by deltaT ap: if the calculated voltage uLV −busbar > ulower

The tap position is limited according to the minimum and maximum tap position of the trans-
former. A “pcl” (protocol) message is printed in the PowerFactory output window if the tap
position is reaching the minimum or maximum position.

All “Automatic Tap Changing” settings in the step-up transformer dialog are not considered,
except the “Automatic Tap Changing” option.

If no step-up transformer is connected, each generator is controlling the local busbar voltage.

#### 2.4.3 3-Winding Transformer as step-up transformer

If only on the secondary or tertiary side a generator is connected, the 3-Winding transformer
works like a 2-Winding transformer.

If on the secondary and tertiary side a generator is connected (see picture below), the trans-
former tap and the tap controller must be modelled on the HV side.
<!-- p.27 -->

If the transformer controls the LV busbar, the voltage setpoint and the busbar of the first listed
generator in the station controller is used.

Example:

                                  Figure 2.12: 3-Winding Transformer

### 2.5 Shunt/Filter Control

The additional shunt/filter control can be used if the reactive power infeed should to be covered
primarily by shunts/filters instead of the machines.

The integrated shunt/filter controlling is only active when in the load flow command the options
Automatic tap adjustment of shunts and for the corresponding shunts/filters the Switchable are
enabled.

The amount of the shared reactive power infeed covered by the shunts/filters can be configured
via the Reactive power percentage (parameter Kqshnt).

The Controller Time Constant ((parameter Tctrlshnt), is used to disable the shunt stepping
when running contingency calculation with different time phases. So the shunt/filter control will
only be enabled when the time constant is smaller than the post contingency time.

The initial load flow kept the shunt steps constant, so the whole reactive power or voltage control
will be covered by the selected machines. The total reactive power infeed of the machines and
shunts/filters are calculated then:

                                               X              X
                                    Qtotal =       Qi,gen −       Qk,shunt
<!-- p.28 -->

where

    • Qi,gen is the reactive power infeed of the machine i (generator oriented)
    • Qk,shunt is the reactive power consumption of the shunt/filter k (load oriented e.g. for R-L
      shunts Q is positive)

The amount of the reactive power infeed (generator oriented) for the shunts/filters is then calcu-
lated by using the reactive power percentage (Kqshnt) factor:
                                                        X
                             ∆Q = Qtotal · Kqshnt/100 +    Qk,shunt

The shunts/filters are changed depending on the order of the selected shunt/filter. It is recom-
mended, that first all capacitive shunts are selected and then all inductive shunts.

    • if ∆Q > 0, the shunt/filter list starts from the first selected shunt/filter to the last selected
      and increase the shunt step until the ∆Q is zero or no other shunt can provide the reactive
      power.
    • if ∆Q < 0, the shunt/filter list starts from the last selected shunt/filter to the first selected
      and increase the shunt step (when it is a inductive shunt/filter) until the ∆Q is zero or no
      other shunt can provide the reactive power.

If any shunt/filter steps has been changed, the next load flow iteration will still ignores the reac-
tive power limit option of the machines until no shunt/filter step has been changed.

In case of a topological search of the controlled busbar, the shunts are also grouped depending
on the found controlled busbars.

### 2.6 Usage Hints

The station control object is not displayed graphically. However it is a specific calculation ele-
ment, which is also listed in the Network Model Manager (see Load Flow Controller Model). If
you experience problems with the station control, please check that you did not define multiple
station controls for the same bus, as these may result in conflicts during the calculation.

#### 2.6.1 Individual Machines' Reactive Power Limits

It is important to mention that when the load flow is executed taking into account the reac-
tive power limits (option Consider Reactive Power Limits), if the controlled machines hit their
respective reactive power limits, then the station controller is switched off.

#### 2.6.2 PWM-Converter Restrictions

PWM-Converter models (ElmVsc, ElmVscmono) can be selected for the station controller. How-
ever, the following restrictions apply:

    • Control mode must not be “PWM-Phi” or “Vdc-Phi”
    • Converter Modulation must not be “No Modulation”
<!-- p.29 -->

## Input Parameter Definitions

    • If the station controller contains a PWM-Converter without dispatchable active power (i.e.
      control mode is not “Vac-P” or “P-Q”) the reactive power contribution mode “Acc. to Dis-
      patched Active Power” is not available
