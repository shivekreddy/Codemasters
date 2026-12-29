# PowerFactory 2025 Technical Reference: Static Var System (SVS) (ElmSvs, ElmSvsctrl)

Source: `TechRef_StaticVarSystem.pdf`, DIgSILENT PowerFactory 2025, 28 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Basic Data (p.5)
- 2 Load-Flow Analysis (p.7)
  - 2.1 Balanced Operation (p.7)
    - 2.1.1 No control (p.7)
    - 2.1.2 Reactive power control (p.7)
    - 2.1.3 Voltage control (p.8)
    - 2.1.4 Station controller (p.11)
  - 2.2 Unbalanced Operation (p.11)
    - 2.2.1 No Control (p.11)
    - 2.2.2 Reactive Power Control (p.11)
    - 2.2.3 Voltage Control (p.12)
    - 2.2.4 Station controller (p.13)
  - 2.3 SVS Range (p.13)
  - 2.4 Calculation Quantities (p.13)
    - 2.4.1 Balanced load flow (p.14)
    - 2.4.2 Unbalanced load flow (p.14)
- 3 Short-Circuit Calculations (p.15)
  - 3.1 VDE 0102 - IEC 60909 - IEC 62363- ANSI (p.15)
  - 3.2 Complete Short Circuit (p.15)
- 4 Harmonics (p.16)
- 5 RMS Simulation (p.17)
  - 5.1 Balanced RMS Simulation (p.17)
    - 5.1.1 Controlling the susceptance (p.17)
    - 5.1.2 Controlling the firing angle and the number of switched capacitors (p.17)
  - 5.2 Unbalanced RMS Simulation (p.19)
    - 5.2.1 Controlling the susceptance (p.19)
    - 5.2.2 Controlling the firing angle and the number of switched capacitors (p.19)
- 6 EMT Simulation (p.20)
- 7 SVS-Interface (p.21)
- 8 Input/Output Definition of Dynamic Models (p.23)
  - 8.1 Stability Model (RMS) (p.23)
  - 8.2 EMT-Model (p.25)
- 9 References (p.26)

---
<!-- p.5 -->

## 1 General Description

The static var compensator system is a combination of a shunt capacitor bank and a thyristor
controlled shunt reactance. The capacitors in the capacitor bank can be switched on and off
individually. It includes two types of configurations: A thyristor switched capacitor (TSC) and a
mechanically switched capacitor (MSC) (Figure 1.1) [1].

                                   Figure 1.1: Static var system model

The static var system is important for controlling the voltage at the directly connected busbars
or at a remote busbar. The capacitors may be switched on and off, depending on the load
situation, in response to changes in reactive power demands. In addition, a thyristor controlled
reactor (TCR) fine-tunes the reactive power delivered by the static var system.

A SVS can produce a part or all of the reactive power demand of nearby loads. This reduces the
line currents necessary to supply the loads, which in turn reduces the voltage drop in the line as
the power factor is improved. Because the static var systems lower the reactive requirements
from generators, more real power output will become available.

The capacitor banks and reactors are connected in delta configuration.

Reactive power can be used in the same context as susceptance for a voltage of 1 p.u..

### 1.1 Basic Data

The SVS element does not need any type. The Basic Data page contains the input data for the
reactor and the capacitor banks:

    • TCR Reactance and limit of the thyristor controlled reactance
         – Q of Reactance (>0) in Mvar (parameter name: qmax)
         – Maximum Limit in Mvar (parameter name: tcrmax)
    • TSC Number and reactance of thyristor switched capacitors.
         – Max. Number of Capacitors (parameter name: nxcap)
         – Q per Capacitor (<0) in Mvar (parameter name: qmin)

    • MSC Number and reactance of mechanically switched capacitors
<!-- p.6 -->

         – Number of Capacitors (parameter name: nf ixcap)
         – Q per Capacitor (<0) in Mvar (parameter name: Qf ixcap)
    • Balanced/Unbalanced Control Defines the kind of control desired.
<!-- p.7 -->

## 2 Load-Flow Analysis

In the following section, the different control combinations specify how the internal susceptance
of the SVS (ysvs) is calculated. For balanced load flow, only one susceptance value is calcu-
lated. For unbalanced load flow all three susceptances are calculated. The current for balanced
operation is then calculated according to the following equation:

                                               i1 = j · ysvs · u1                                (1)

When the option Balanced Control on the basic data page is enabled, all three susceptances are
equal. If the control is set to Unbalanced Control instead, then all susceptances are calculated
separately according to the selected control mode on the load flow page and the general settings
of the load flow command.

If the current of the SVS is displayed in per unit values, then the susceptance values are based
on 1 Mvar and the voltage of the connected bus.

### 2.1 Balanced Operation

If a balanced load flow is executed one of the following control options could be used:

    • No control (Section 2.1.1).
    • Reactive power control (Section 2.1.2).
    • Voltage control (Section 2.1.3).

#### 2.1.1 No control

If this control option is selected, the SVS will have a fixed susceptance, which is defined by the
input parameters Act. Value of Tcr tcrqact and the number of switched capacitor ntsc . The total
susceptance of the SVS is calculated as follows:

                          ysvs = qtsc · ntsc + tcrqact + qf ixcap · nf ixcap   p.u.              (2)

The susceptance is based on 1 MVA/U n2bus (U nbus is the nominal line-line voltage of the busbar
in kV).

#### 2.1.2 Reactive power control

Reactive power control can be done locally, i.e. the reactive power output of the SVS is con-
trolled to a constant value. It is also possible to control the reactive power flow on a remote
branch to the desired Q setpoint.

Note that capacitive reactive power hast to be inserted as a negative value. A warning will be
displayed in the output window if the setpoint for Q is out of range (Section 2.3) and if the option
Consider Reactive Power Limits is not used in the load flow command.
<!-- p.8 -->

In case when the reactive power is controlled at a remote cubicle or boundary, an automatic
topological check proofs if the reactive power could be controlled (e.g. not possible when the
breaker is opened) An information message is issued in the Output Window Reactive power
flow at the measurement location cannot be influenced by the SVS; control is disabled. if the
reactive power could not be controlled. Only the fixed capacitor will when be taken into account
for the load flow calculation.

#### 2.1.3 Voltage control

The SVS can be set to control the local voltage at its terminal or the voltage on a remote busbar
to a specified setpoint.

Droop Control Within the voltage control method, droop control can also be enabled. The
voltage at local or remote busbar is then controlled according Equation 3. The droop control is
also depicted in Figure 2.1. With droop control the setpoint is not reached in any case because
the setpoint is moved as more reactive power is needed to reach the original voltage setpoint
of the SVS. The advantage of the droop control is that more than one SVS at one busbar can
control the voltage.

                                         Figure 2.1: Droop control

                                                              Qmeas
                                         ubus = usetpoint +                                   (3)
                                                              Qdroop

Where:

    • ubus is the voltage in p.u. at measurement point.
    • usetpoint is the reference voltage in p.u.
    • Qmeas is the reactive power flow at Q-Measurement point. If no Q-Measurement point is
      select then Q is the reactive power output of the SVS.
    • Qdroop is an input parameter the unit is Mvar/p.u.

Alternatively also the rated apparent power (Srated ) and the droop (ddroop) in % could be en-
tered instead of Qdroop . Qdroop is then calculated as follows:
<!-- p.9 -->

                                                    Srated
                                         Qdroop =          · 100 %                             (4)
                                                    ddroop

If no Q-Measurement Point is selected, then the local reactive power flow in Mvar is used. If a Q-
Measurement Point is selected (cubicle) the reactive power flow in Mvar of the Q-Measurement
Point is used. The Q-flow direction of the Q-Measurement Point should be equal to the Q-flow
direction of the SVS. This is depicted in Figure 2.2.

                            Figure 2.2: Q-Measurement Point flow direction

Voltage Deadband An additional feature of the voltage control method, is the voltage dead-
band control, which can be seen in Figure 2.3.
<!-- p.10 -->

                                      Figure 2.3: Voltage Deadband

Where:

    • udeadbup is the upper limit in %

    • udeadblow is the lower limit in %

There are three internal control modes:

    • Voltage control (capacitive): The voltage setpoint is the following:

                                                          udeadblow   Qmea
                                    ubus = usetpoint +              +                       (5)
                                                            100%      Qdroop

    • Voltage control (inductive): The voltage setpoint is calculated as:

                                                          udeadbup   Qmea
                                     ubus = usetpoint +            +                        (6)
                                                            100%     Qdroop

    • Q control: The reactive power flow of the measurement point is controlled to the reactive
      power setpoint, using a constant reactive power control (const. Q).

    • ubus is the voltage in p.u. at measurement point.

    • usetpoint is the reference voltage in p.u.
    • udeadbup is the upper limit in %
    • udeadblow is the lower limit in %

    • Qmeas is the reactive power flow at Q-Measurement point. If no Q-Measurement point is
      select then Q is the reactive power output of the SVS.
    • Qdroop is an input parameter the unit is Mvar/p.u.
<!-- p.11 -->

#### 2.1.4 Station controller

The SVS can also be part of a station controller. The susceptance will then be calculated
according to the following equation:

                                       ysvs = Kq · qstationctrl   p.u.                     (7)

where:

    • Kq is the distribution factor in p.u. of the station controller.

    • qstationctrl is the reactive power input signal (from station controller).

### 2.2 Unbalanced Operation

For unbalanced load flow it is possible to choose between balanced and unbalanced control
on the Basic Data page. If an unbalanced load flow with unbalanced control is calculated three
different susceptances are calculated. With the option balanced control all three susceptances
are identical:

                            ysvs AB = ysvs BC = ysvs CA = ysvs p.u.                        (8)

If a balanced load flow is executed one of the following control options could be used:

    • No control (Section 2.2.1).
    • Reactive power control (Section 2.2.2).
    • Voltage control (Section 2.2.3).

#### 2.2.1 No Control

                            ysvs AB = ysvs BC = ysvs CA = ysvs p.u.                        (9)

The option balanced/unbalanced control has no influence.

#### 2.2.2 Reactive Power Control

If an unbalanced load flow is calculated with the options reactive power control and balanced,
then the susceptances are calculated as follows:

                                   qctrl = qctrl AB + qctrl BC + qctrl CA                 (10)

                                ysvs AB = ysvs BC = ysvs CA = ysvs                        (11)
<!-- p.12 -->

With the option unbalanced on the basic data page selected PowerFactory calculates each sus-
ceptance in the way that each phase delivers 1/3 of the selected reactive power. The resulting
susceptance depend then also on the phase voltages and currents. The control conditions from
equation (12) are used:

                                                                   Qsetpoint
                                qctrl AB = qctrl BC = qctrl CA =                             (12)
                                                                      3

#### 2.2.3 Voltage Control

If an unbalanced load flow is calculated with the option voltage control the controlled voltage is
set according to the selection in the drop down menu Controlled Phase:

    • If ’a-b’ is selected: uctrl = uAB
    • If ’b-c’ is selected: uctrl = uBC
    • If ’c-a’ is selected: uctrl = uCA
    • If ’average’ is selected: uctrl = (uAB + uBC + uCA )/3

    • If ’positive sequence’ is selected: uctrl = u1

With the option balanced selected on the basic data page the following is calculated:

    • Without droop: uctrl = usetpoint
    • With the option ’droop’ enabled: |uctrl | = usetpoint + Qdmeas /Qdroop

The susceptance are then calculated that either the voltage uctrl or a reactive power limit are
reached (2.3).

With the option unbalanced selected on the basic data page the following is calculated:

    • Without droop: uctrl AB = uctrl BC = uctrl CA = usetpoint
    • With the option ’droop’ enabled: uctrl AB = uctrl BC = uctrl CA = usetpoint + Qmeas /Qdroop

where Qmeas = total reactive power at measurement point.

Alternatively also the rated apparent power (Srated ) and the droop (ddroop) in % could be en-
tered instead of Qdroop . Qdroop is then calculated as follows:

                                      Qdroop = Srated · 100%/ddroop                          (13)

The susceptances are then calculated that either the voltage uctrl phase or a reactive power limit
are reached (refer to 2.3). With unbalanced control the three susceptances have not to be
equal.
<!-- p.13 -->

#### 2.2.4 Station controller

If a SVS is used with a station controller for unbalanced load flow the same equations are used
as for balanced load flow (Section 2.1.4). The susceptances are calculated as follows:

                                ysvs AB = ysvs BC = ysvs CA = ysvs                        (14)

### 2.3 SVS Range

The SVS can only operate in the given range. If the SVS is running into the lower or upper
range, the susceptance is set to the minimum or to the maximum value.

The minimum range is defined using the parameters from the TCR and MSC as:

                            ymin = −(tcrmax + Qf ixcap · nf ixcap)   p.u.                 (15)

and the maximum range is defined using the parameters from the TSC and MSC as:

                         ymax = −(qmin · nxcap + Qf ixcap · nf ixcap)   p.u.              (16)

where:

    • ymin is the minimum susceptance.

    • ymax is the maximum susceptance.
    • tcrmax is the maximum reactive power limit of the TCR.
    • Qf ixcap is the reactive power per capacitor of the MSC.

    • nf ixcap is the number of capacitors of the MSC.
    • qmin is the reactive power per thyristor switched capacitors of the TSC.
    • nxcap is the maximum number of thyristor switched capacitors of the TSC.

The p.u. base for the susceptances is 1 MVA/U n2bus (U nbus is the nominal line-line voltage of
the busbar in kV).

### 2.4 Calculation Quantities

The following quantities are available for balanced and unbalanced load flow:

    • Qmax: Qmax(C) in MVA, where Qmax = ymax · |u1|2 and u1 is the calculated positive
      sequence voltage of the busbar in p.u.

    • Qmin: Qmin(L) in MVA, where Qmin = ymin · |u1|2 and u1 is the calculated positive
      sequence voltage of the busbar in p.u.
    • qf ix: Q in MSC in MVA, it is > 0 and the reactive power in MVA of the MSC at 1 p.u.
      busbar voltage.
<!-- p.14 -->

#### 2.4.1 Balanced load flow

    • qtcr: TCR reactive power in Mvar, it is > 0 and the reactive power in MVA of the TCR at 1
      p.u. busbar voltage.

    • qtsc: TCS reactive power in Mvar, it is < 0 and the reactive power of the TCS in MVA at 1
      p.u. busbar voltage.
    • Qsparelead: Q Spare Lead in MVA and Qsparelead = −Q − Qmin, where Q is reactive
      power (m:Q:bus1, negative when the SVS act’s as capacitor)

    • Qsparelag: Q Spare Lag in MVA and Qsparelag = Qmax + Q

#### 2.4.2 Unbalanced load flow

    • qtcr AB: TCR reactive power, AB in Mvar, it is > 0 and the reactive power of the TCR at
      1 p.u. busbar voltage.

    • qtcr BC: TCR reactive power, BC in Mvar, it is > 0 and the reactive power of the TCR at
      1 p.u. busbar voltage.
    • qtcr CA: TCR reactive power, CA in Mvar, it is > 0 and the reactive power of the TCR at
      1 p.u. busbar voltage.
    • qtsc AB: TCS reactive power, AB in Mvar, it is < 0 and the reactive power of the TCS at 1
      p.u. busbar voltage.
    • qtsc BC: TCS reactive power, BA in Mvar, it is < 0 and the reactive power of the TCS at
      1 p.u. busbar voltage.
    • qtsc CA: TCS reactive power, CA in Mvar, it is < 0 and the reactive power of the TCS at
      1 p.u. busbar voltage.
    • Qsparelead: Q Spare Lead in MVA and Qsparelead = −Qsum − Qmin, where Q is the
      reactive power sum of all phases (m:Qsum:bus1, negative when the SVS act’s as capaci-
      tor)
    • Qsparelag: Q Spare Lag in MVA and Qsparelag = Qmax + Qsum
<!-- p.15 -->

## 3 Short-Circuit Calculations

### 3.1 VDE 0102 - IEC 60909 - IEC 62363- ANSI

The SVS-element is ignored for short circuit calculations according to the standards VDE 0102,
IEC 60909, IEC 61363 (std. method) and ANSI. The current is zero.

### 3.2 Complete Short Circuit

With load flow initialization

The complete short circuit can be calculated with or without load flow initialization. If load flow
initialization is used the SVS susceptance (ysvs ) is calculated according to the control settings
described in section 2. The short circuit contribution of the SVS is then for ’balanced’ control
settings calculated as follows:

                                          isvs shc = j · ysvs · ushc                          (17)

For unbalanced control settings depends then the short circuit current on the faulted phases
because susceptance is calculated differently per phase as described in Section 2.

The SVS is not considered for X/R calculation.

Without load flow initialization

If the complete short circuit is calculated without load flow initialization (advanced options page
of the short circuit command) then the short circuit current of the SVS is calculated as follows:

                                          isvs shc = j · ymsc · ushc                          (18)

This means that the thyristor switched capacitors and the thyristor controlled reactor are not
activated.
<!-- p.16 -->

## 4 Harmonics

The harmonics generated by the SVS are dominated by the TCR. If the option ’Ideal SVS’ is
selected, a maximum order can be entered. PowerFactory calculates only harmonics up to that
order according to Equation (20). The firing angle α ’ is defined according to Equation (19). The
definition of the original firing angle α is shown in Figure 5.1.

                                                            π
                                                 α′ = α −                                     (19)
                                                            2

                                        4     sin(α′ )cos(nα′ ) − ncos(α′ )sin(nα′ )
                          iabc =                                                              (20)
                                   π · ff und              n(n2 − 1)

where: n = 2k + 1, k = 1, 2, 3. . .

If the option ’Ideal SVS’ is not selected then the harmonic current will be calculated according to
the definition of a harmonic current source (TCR). Further information about harmonic current
source can be found in the corresponding chapter of the manual.
<!-- p.17 -->

## 5 RMS Simulation

For time domain simulation the needed reactive power can change over time. For that the
thyristor-switched capacitors and the thyristor-controlled reactor has to be controlled.

If there is no control implemented for the SVS (i.e. no signals are connected) then it will be kept
to the initial settings as calculated by the load flow command for the initial conditions prior to a
simulation. To make the SVS into an active var controller during simulations, a composite model
has to be used. The values for starting the simulation (initial load flow) are obtained from a load
flow using the settings from the load flow page of the SVS (see Section 2).

There are two ways of controlling the SVS element:

    • By controlling the susceptance

    • By controlling the firing angle and switched capacitors

When controlling the firing angle and switched capacitors, the SVS-Interface (ElmSvsctrl) can
also be used for balanced models (see Section 7).

### 5.1 Balanced RMS Simulation

#### 5.1.1 Controlling the susceptance

The model can be controlled by varying the susceptance input signal bsvs (in p.u.) . The total
susceptance of the model is the sum of the susceptance bsvs and the fix portion due to the
manually switched capacitors:

                                 ysvs = bsvs − Qf ixcap · nf ixcap p.u.                        (21)

where Qf ixcap (< 0) and nf ixcap are the input parameters of the MSC.

The value of ysvs is limited between ymin and ymax as defined in Section 2.3. The base value
of the susceptance input signal and the corresponding total susceptance is 1 MVA/U n2bus (U nbus
is the nominal line-line voltage of the busbar in kV) So e.g. bsvs = 10 p.u. are 10 Mvar capacitive
power at 1 p.u. voltage, a negative value is a reactive power from the reactor.

#### 5.1.2 Controlling the firing angle and the number of switched capacitors

The SVS element can also be controlled by using the two input signals:

    • gatea: Firing angle in deg.
    • nncap: Number of switched-on capacitors.

The firing angle is defined as shown in Figure 5.1. It may vary between 90◦ and 180◦ . The 90◦
correspond to full conduction of the thyristor controlled reactor and the 180◦ correspond to no
conduction.
<!-- p.18 -->

                        Figure 5.1: Definition of the Firing Angle α (EMT plot)

The susceptance of the thyristors controlled reactor (TCR) is calculated using the firing angle
input signal (gatea in deg) as follows:
                                                                   
                                        2           1
                   ytcr = −qmax · 2 − · alpha + · sin(2 · alpha)        p.u.               (22)
                                        π           π

where alpha = gatea · 180/π (in rad) and qmax is the element parameter Q of Reactor (>0)
of the TCR. The base value of the TCR susceptance is 1 MVA/U n2bus (U nbus is the nominal
line-line voltage of the busbar in kV). The TCR susceptance is always a negative value or zero.

The susceptance of the TSC calculated as:

                                       ytsc = −qmin · nncap   p.u.                           (23)

where qmin is the element parameter Q per Capacitor (<0) of the TSC and the base suscep-
tance of the TSC susceptance is 1 MVA/U n2bus (U nbus is the nominal line-line voltage of the
busbar in kV). TSC susceptance is always a positive value or zero.

The SVS susceptance is then calculated as follows:

                             ysvs = ytsc + ytcr + Qf ixcap · nf ixcap p.u.                   (24)

where Qf ixcap (< 0) and nf ixcap are the input parameters of the MSC and the base suscep-
tance is 1 MVA/U n2bus (U nbus is the nominal line-line voltage of the busbar in kV). When the SVS
susceptance is negative the SVS act’s as reactor, when positive the SVS act’s as capacitor.

The input signals are both initialised from the load flow. The firing angle gatea input signal is
iteratively calculated from Equation 22.
<!-- p.19 -->

### 5.2 Unbalanced RMS Simulation

For an unbalanced simulation, one input signal for all phases (balanced model) or a signal for
each phase (unbalanced model) could be used.

#### 5.2.1 Controlling the susceptance

The balanced model uses the input signal bsvs same as for the balanced simulation.

For the unbalanced model the following input signals need to be used:

    • bsvs AB: Susceptance AB in p.u.
    • bsvs BC: Susceptance BC in p.u.
    • bsvs CA: Susceptance CA in p.u.

The calculation of the susceptance is then done with the same scheme as the balanced simu-
lation but for all phases separately.

#### 5.2.2 Controlling the firing angle and the number of switched capacitors

The balanced model uses the input signals (gatea and nncap same as for the balanced simula-
tion.

For the unbalanced model the following input signals need to be used:

    • gatea AB: Firing angle AB in deg
    • gatea BC: Firing angle BC in deg
    • gatea CA: Firing angle CA in deg
    • nncap AB: Number of switched on capacitors, AB

    • nncap BC: Number of switched on capacitors, BC
    • nncap CA: Number of switched on capacitors, CA

The calculation of the susceptance is then done with the same scheme as the balanced simu-
lation but for all phases separately.
<!-- p.20 -->

## 6 EMT Simulation

For EMT simulation it is possible to choose between a TCR model as variable inductance or
more detailed modelled with thyristors. If Variable Inductance is selected the TCR is treated as
an ideally variable inductance. If the option Thyristors is used the phase control is simulated in
detail. Thus the current shape will be influenced from the thyristor firing.

For the EMT simulation, the firing angle and the number of switched capacitors can be con-
trolled. For balanced models the SVS-Interface (ElmSvsctrl) can be used (see Section 7).

With the option Thyristors, the thyristors are modelled as an inductance in a row with a switch
(Figure 6.1).

       Figure 6.1: ’Thyristor’ valve representation for EMT simulations (delta connection)

The SVS model includes an inbuilt frequency measurement, based on which the angles nec-
essary to perform the firing of thyristors are calculated. The inbuilt frequency measurement is
based on voltage zero crossing and may not be accurate during fast transients in the grid, with
high frequency harmonics in the line-line voltages. In such cases, it is recommended to connect
an external frequency measurement, Fmeas, from a PLL.

The line-line voltage zero crossing detection is used by the model to insert a new capacitor step
(TSC model) and to properly perform firing of thyristors (TCR model). The line-line voltage zero
crossing detection is by default performed internally in the model. Alternatively, the cosinus of
phase ”a” (signal cosphiref ) can be measured with a PLL and connected to the SVS model. In
the last case, the zero crossings of the line-line voltage are found internally under the assump-
tion of balanced voltages. This last option is not indicated for studies with unbalances in the
grid.
<!-- p.21 -->

## 7 SVS-Interface

In order to control a SVS, the SVS-Interface object (ElmSvsctrl) can be used in a composite
SVS model. The input signal usvs (susceptance in p.u.) is used for controlling the number of
switched capacitors of the TSC and the firing angle of the TCR. The SVS interface has two
additional input signals qmin and qmax from the SVS element. qmin is the reactive power per
capacitor for the TSC and qmax is the reactive power of the TCR.

A composite model frame for the SVS control can be found in the global library. A number of
standard controls are also available.

The option Rating of SVS-controller output is the base value of the controller output and is also
the base used for the input signal usvs of the interface:

    • Reactor: The base value is the susceptance qmax (Q of Reactance (>0) in Mvar) from
      the SVS. Normally this is the value that should be used as a base value.
    • Nominal voltage: The base value is the nominal voltage of the SVS element.
    • Enter value: The base value is a value defined by the user.

This base value is multiplied with usvs to get the input susceptance yisvs used in the model.

The TCR susceptance is limited between 0 and qmax and equal to:

                                               ytcr = yisvs + y0svs                         (25)

where yisvs is the input susceptance from the control and y0svs is susceptance offset which is
updated when the TSC is tapped and else is kept constant.

The firing angle output gatea is calculated iteratively form the following relationship:
                                                                       
                                         2            1
                   ytcr = qmax · 2 − · alpha + · sin(2 · alpha)             p.u.            (26)
                                         π            π

where alpha = gatea · 180/π (in rad).

The logic behind the switching of the TSC capacitors is based on the ytcr susceptance and is
shown in Figures 7.1 and 7.2 depending if the Capacitor switching Time Constant T vcap is used
or not.

                         Figure 7.1: SVS-Interface control logic without delay
<!-- p.22 -->

                       Figure 7.2: SVS-Interface control logic with Tvcap delay

If the susceptance ytcr is not between the normal operation limits (is at minimum or at maxi-
mum), the output signal nncap changes its value and the TSC will tap. The Capacitor switching
Time Constant T vcap delays the time point at which the tapping of the TSC is executed. If
during the waiting time of T vcap seconds the susceptance value ytcr changes so that the limit
condition is not satisfied any more, the switching of a capacitor is cancelled.

When a capacitor is switched (nncap changes), the value of the susceptance offset y0svs is
updated to the value of y0svs = ytcr − yisvs . Also, the ytcr is set to −qmin when tapping up and
to qmax + qmin when tapping down so that a smooth switching is ensured (the output of the
SVC remains the same at the point of tapping of the TSC).

If the option Neglect offset is used and the rating of the reactor is being used, then y0svs is
initialised to 0 and usvs to ytcr/qmax. This option is normally used since the offset is neglected
and it does not need to be considered in the controller. In the other cases usvs is initialised to 0
and y0svs to ytcr.
<!-- p.23 -->

## 8 Input/Output Definition of Dynamic Models

### 8.1 Stability Model (RMS)

The input combinations are shown in descending priority order. So the first found input combi-
nation is used. The highest priority is for the bsvs input:

Figure 8.1: Input/Output Definition of the SVS model for balanced RMS with susceptance input

Figure 8.2: Input/Output Definition of the SVS model for unbalanced RMS with susceptance
input

Figure 8.3: Input/Output Definition of the SVS model for balanced stability analysis (RMS-
simulation)
<!-- p.24 -->

     Figure 8.4: Input/Output Definition of the SVS model for unbalanced stability analysis

                             Table 8.1: Input Definition of the RMS-Model

        Parameter        Description                                                Unit
        bsvs             Susceptance (for all three phases)                         p.u.
        gatea            Firing Angle (for all three phases)                        deg
        nncap            Current Tap-Position (number of connected capacitors)      int
        bsvs AB          Susceptance (phase AB)                                     p.u.
        bsvs BC          Susceptance (phase BC)                                     p.u.
        bsvs CA          Susceptance (phase CA)                                     p.u.
        gatea AB         Firing angle (phase AB)                                    deg
        gatea BC         Firing angle (phase BC)                                    deg
        gatea CA         Firing angle (phase CA)                                    deg
        nncap AB         Current Tap-Position (number of connected capacitors) AB   int
        nncap BC         Current Tap-Position (number of connected capacitors) BC   int
        nncap CA         Current Tap-Position (number of connected capacitors) CA   int

                            Table 8.2: Output Definition of the RMS-Model

                 Parameter       Description                                 Unit
                 cur1            Positive-Sequence Current, Magnitude        p.u.
                 cur1r           Positive-Sequence Current, Real Part        p.u.
                 cur1r           Positive-Sequence Current, Real Part        p.u.
                 Q1              Positive-Sequence Current, Reactive Power   Mvar
<!-- p.25 -->

### 8.2 EMT-Model

                             Table 8.3: Input Definition of the RMS-Model

        Parameter        Description                                                 Unit
        gatea            Firing angle (for all three phases)                         deg
        nncap            Current tap-position (number of connected capacitors)       int
        gatea AB         Firing angle phase AB                                       deg
        gatea BC         Firing angle phase BC                                       deg
        gatea CA         Firing angle phase CA                                       deg
        nncap AB         Current tap-position (number of connected capacitors) AB    int
        nncap BC         Current tap-position (number of connected capacitors) BC    int
        nncap CA         Current tap-position (number of connected capacitors) CA    int
        Fmeas            Frequency                                                   Hz
        cosphiref        Reference angle (cos)

                            Table 8.4: Output Definition of the RMS-Model

                  Parameter       Description                                 Unit
                  cur1            Positive-sequence current, magnitude        p.u.
                  cur1r           Positive-sequence current, real part        p.u.
                  cur1r           Positive-sequence current, real part        p.u.
                  Q1              Positive-sequence current, reactive power   Mvar
                  iL AB           TCR current, phase AB                       p.u.
                  iL BC           TCR current, phase BC                       p.u.
                  iL CA           TCR current, phase CA                       p.u.
                  iC AB           TSC current, phase AB                       p.u.
                  iC BC           TSC current, phase BC                       p.u.
                  iC CA           TSC current, phase CA                       p.u.
                  iQ AB           MSC current, phase AB                       p.u.
                  iQ BC           MSC current, phase BC                       p.u.
                  iQ CA           MSC current, phase CA                       p.u.
                  Phi AB          Voltage angle, phase AB                     rad
                  Phi BC          Voltage angle, phase BC                     rad
                  Phi CA          Voltage angle, phase CA                     rad
<!-- p.26 -->

## 9 References

[1] L. Gyugyi N. G. Hingorani. Understanding FACTS: Concepts and Technology of Flexible
    AC Transmission Systems. IEEE Press, 2000.
