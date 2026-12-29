# PowerFactory 2025 Technical Reference: HVDC LCC/CCC (ElmHvdclcc, TypHvdclcc)

Source: `TechRef_HVDClcc.pdf`, DIgSILENT PowerFactory 2025, 24 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow analysis (p.6)
  - 2.1 Commutation reactance (p.6)
  - 2.2 Converter Transformer (p.6)
  - 2.3 Calculation of converter parameters (p.7)
    - 2.3.1 LCC (p.7)
    - 2.3.2 CCC (p.9)
  - 2.4 Model for unbalanced analysis (p.9)
    - 2.4.1 Unbalanced Operation of LCC (p.9)
    - 2.4.2 Unbalanced Operation of CCC (p.10)
  - 2.5 Control and operating modes (p.11)
    - 2.5.1 Reverse power flow (p.12)
    - 2.5.2 Automatic tap changing (p.13)
  - 2.6 Active Power and DC Voltage Input (p.14)
- 3 Short-Circuit Analysis (p.15)
- 4 Harmonics (p.16)
- 5 RMS Simulation (p.17)
- 6 EMT Simulation (p.18)
- 7 Inputs/Outputs/State Variables of the Dynamic Model (p.19)
  - 7.1 RMS Model (p.19)
  - 7.2 EMT-Model (p.20)
- References (p.20)

---
<!-- p.4 -->

## 1 General Description

This document describes the HVDC LCC/CCC converter model in PowerFactory. It can repre-
sent both Line Commutated Converters (LCC) and Capacitor Commutated Converters (CCC).
The ElmHvdclcc uses the type TypHvdclcc.

The HVDC LCC/CCC model has several pre-defined configurations (Figure 1.1 shows these
configurations for the LCC case):

    • 6-pulse (single bridge) rectifier and inverter without internal transformer
    • 6-pulse (single bridge) rectifier and inverter with Y Y internal transformer
    • 12-pulse (two bridges) rectifier and inverter with one Y Y and one Y ∆ internal transformers
      having a phase shift of 0 and 30 degrees.
    • 24-pulse (four bridges) rectifier and inverter with one Y Y and three Y ∆ internal transform-
      ers having a phase shift of 0, 15, 30 and 45 degrees.

                              Figure 1.1: HVDC LCC configurations

The inductance Ldc (type parameter) shown in Figure 1.1 is used only in the dynamic simulation
<!-- p.5 -->

models. It represents the combined DC line and DC reactor inductance of the HVDC unit. This
parameter has a direct influence on the speed by which the current decays to zero.

The controlled 6-pulse converter bridge consists of six power thyristors, arranged as shown in
Figure 1.2.

                       Figure 1.2: Detailed thyristor bridge representation

A fundamental frequency (averaged) model is used for load flow calculations and stability anal-
ysis. For balanced analysis, the monopolar configurations shown in Figure 1.1 can be used to
also analyse bipolar configurations [2].

The detailed modelling of all six thyristors is only necessary for EMT simulations. For systems
with strong unbalance, the EMT model is the most appropriate model.

The capacitor commutated converter (CCC) can be defined by selecting the option in the Basic
Data page of TypHvdclcc type. The configurations for the CCC case are similar to the ones
shown in Figure 1.1 for an LCC converter. But in addition, capacitors are used between each
converter and its transformer as shown for the 6-pulse converter case in Figure 1.3. The capac-
itors result in an advance of the commutating voltage over the thyristors, allowing to operate the
converter with lower firing angle thus drawing lower reactive power from the grid. A capacitor-
commutated inverter is also less susceptible to commutation failure during grid faults.

                          1:t                   Rdc      Ldc             t:1
                          Υ   Y                                          Υ   Y

                          0°                                             0°

                                        6-pulse rectifier and inverter
                          Figure 1.3: HVDC CCC 6-pulse configuration
<!-- p.6 -->

## 2 Load Flow analysis

There are two different models for Load Flow analysis in PowerFactory, one for balanced and
another for unbalanced analysis.

### 2.1 Commutation reactance

The commutation resistances and reactances are entered per converter bridge. Specifying the
correct values of the commutation reactances is important to get realistic values for the commu-
tation (overlap) angles. The commutation reactances should be referred to the converter-side
voltage of the transformer.

The commutation reactance is the reactance between the commutating voltage and the con-
verter valves. The voltage where its waveform is reasonably sinusoidal (under normal operating
conditions) can be taken as the commutating voltage. This is normally the case where filtering
and phase-shifting is provided at the converter stations [1].

Typically, it is sufficient to take the voltage at the grid-side of the converter transformer as com-
mutation voltage. Therefore, as commutation reactances, the leakage reactances of the trans-
formers can be assumed (the transformer leakage reactance is usually the biggest part of the
total reactance from the Grid side). The commutation reactances Xc1 and Xc2 can be calculated
as:
                                                     2
                                               ukr Ur,conv
                                        Xc =       ·         [Ω]                                   (1)
                                               100   Sr
where:

    • ukr is the converter transformer short-circuit voltage in %,
    • Sr is the rated power,
    • Ur,conv is the rated voltage on the converter side of the transformer. If a built-in transformer
      is used, the converter-side transformer voltage can be calculated using the parameters
      U nom1 and turnsratio1 or U nom2 and turnsratio2 defined in the type (it is here assumed
      that the nominal rated AC voltage U nom is the same as the built-in transformer rated
      voltage on the grid side):
                                        Ur,conv = U nom · turnsratio                               (2)

For more detailed studies, the presence of local plant (e.g. synchronous compensators and
generators) needs to be taken into account for the commutation reactances since it has influ-
ence on the commutation process [1].In [1], two practical examples for the calculation of the
commutation reactances are presented. An external transformer needs to be modelled in this
case.

### 2.2 Converter Transformer

For the 6-pulse configuration for rectifier and inverter, an external or internal transformer can be
defined. If a configuration with 12-or 24-pulse bridges is selected, only internal transformers are
available in the model and the transformers are modelled as being identical.

The commutation reactance needs to be included in the voltage which is being considered for
calculating the ideal no-load dc voltages of the converters. Depending if the transformer is
modelled internally or externally, the voltage is calculated as follows:
<!-- p.7 -->

    • Internal (built-in) transformer
        The AC voltage drop due to the leakage (commutating) reactance is already considered
        in the model and only the tap position, nominal ratio and phase shift need to be taken into
        account:

                            U ac1 = U term1 · turnsratio1 · ntap1 · ej·phaseshif t
                                                                                                (3)
                            U ac2 = U term2 · turnsratio2 · ntap2 · ej·phaseshif t

        where:
          – U term1 and U term2 are the voltages where the element is connected (grid terminals),
          – turnsratio1 and turnsratio2 are the nominal turns ratio of the internal transformers
            (type parameters),
          – ntap1 and ntap2 are the tap positions of the internal transformers,
          – phaseshif t is the pre-defined phase shift of the internal transformers and depends
            on the number of bridges per converter (Figure 1.1).

        The built-in transformer tap-changer is located on the LV side and controls the converter-
        side voltage. The tap changer setting is specified with the actual tap position parameter,
        which must be between the maximum and minimum tap positions specified in the type.
    • External tranformer
        The AC voltage drop over the transformer is estimated using the commutation impedance
        entered in the model:
                               U ac1 = U term1 + (Rc1 + ȷ · Xc1 ) · I 1 /Bnum
                                                                                                (4)
                               U ac2 = U term2 + (Rc2 + ȷ · Xc2 ) · I 2 /Bnum

        where:
          – I 1 and I 2 are the currents flowing through the element,
          – Bnum is the number of bridges in series per converter (it is assumed that the rectifier
            and inverter have the same number of bridges),
          – Xc1 and Xc2 are the commutation reactances,
          – Rc1 and Rc2 are the commutation resistances.

### 2.3 Calculation of converter parameters

#### 2.3.1 LCC

The ideal no-load DC-voltages per bridge on connection side 1 (rectifier) and side 2 (inverter)
are calculated using the line to line voltage as [2] [4]:
                                               √
                                                  2·3
                                       Udci1 =         · |U ac1 |
                                               √π                                           (5)
                                                  2·3
                                       Udci2 =         · |U ac2 |
                                                  π
where:

    • U ac1 is side 1 AC voltage,
    • U ac2 is side 2 AC voltage.
<!-- p.8 -->

The DC voltages are calculated as the sum of the DC voltages per converter bridge:
                                                                                 
                                             3
          Udc1 = Bnum · U dci1 · cos(α1 ) − · Xc1 · Idc − 2 · Rc1 · Idc − Losses1
                                             π
                                                                                              (6)
                                            3
          Udc2 = Bnum · U dci2 · cos(γ2 ) − · Xc2 · Idc + 2 · Rc2 · Idc + Losses2
                                            π

where:

    • Bnum is the number of bridges in series per converter (it is assumed that the rectifier and
      inverter have the same number of bridges),
    • α1 and γ2 are the firing angle of the rectifier and extinction angle of the inverter (assumed
      equal for all bridges),
    • Xc1 and Xc2 are the commutation reactances,
    • Rc1 and Rc2 are the commutation resistances,
    • Losses1 and Losses2 are the losses per converter bridge and are calculated as follows:

                                Losses1 = resLossF actor · Idc + Vdrop1
                                                                                                (7)
                                Losses2 = resLossF actor · Idc + Vdrop2

      where:
        – the first term represents the resistive losses where the parameter resLossF actor in
          Ω is used,
         – the second term represents the voltage drop losses in the thyristors where the pa-
           rameter swtLossF actor in kW/A and the nominal DC-currents are used:
                                                                     I
                                                                           
                                                             −200· I dc
                             Vdrop1 = swtLossF actor · 1 − e        dcnom1                (8)
                                                                     I
                                                                           
                                                             −200· I dc
                             Vdrop2 = swtLossF actor · 1 − e        dcnom2                (9)

The overlap (commutation) angles are calculated as:

                                        µ1 = arccos (cos δ1 ) − α1
                                                                                              (10)
                                        µ2 = arccos (cos δ2 ) − γ2

where the cosinus of the extinction delay angles are calculated as:
                                                      6 · Xc1 Idc
                           cos δ1 = cos α1 − Bnum ·          ·
                                                          π    Udci1
                                                                                              (11)
                                                     6 · Xc2 Idc
                           cos δ2 = cos γ2 − Bnum ·          ·
                                                         π     Udci2

The active powers of the rectifier and inverter are calculated as:

                               P1 = Udc1 · Idc + DCP oleLosses1
                                                                                              (12)
                               P2 = −Udc2 · Idc + DCP oleLosses2

The DC pole losses are calculated as the sum of the no-load losses, the forward voltage drop
losses (specified with the input parameter swtLossF actor) and the resistive losses (specified
with the input parameter resLossF actor) as:
                                                                 2
     DCP oleLosses1 = P lossnld1 + Bnum · Idc · Vdrop1 + Bnum · Idc · resLossF actor
                                                                 2
                                                                                              (13)
     DCP oleLosses2 = P lossnld2 + Bnum · Idc · Vdrop2 + Bnum · Idc · resLossF actor
<!-- p.9 -->

where the no-load losses are calculated using the no-load losses parameter P nold in kW and
the nominal DC voltages:

                                                        Pnold   U2
                               P lossnld1 = Bnum ·            · 2 dc1
                                                        1000 Udcnom1
                                                                                            (14)
                                                        Pnold   U2
                               P lossnld2 = Bnum ·            · 2 dc2
                                                        1000 Udcnom2

If an internal transformer is defined, the losses due to the commutation resistances are consid-
ered into Equation 12 and are calculated using the fundamental current.

The reactive powers are obtained as:

                                        sin(2 · α1 ) − sin(2 · (α1 + µ1 )) + 2 · µ1
                     Q1 = Udci1 · Idc ·
                                             4 · (cos(α1 ) − cos(α1 + µ1 ))
                                                                                            (15)
                                        sin(2 · γ2 ) − sin(2 · (γ2 + µ2 )) + 2 · µ2
                     Q2 = Udci2 · Idc ·
                                             4 · (cos(γ2 ) − cos(γ2 + µ2 ))

The resistance of the DC-line is taken into account using the following equation:

                                        Udc1 = Udc2 + Rdc · Idc                             (16)

#### 2.3.2 CCC

The equations for the CCC model are developed under the assumption of balanced conditions
in the grid and are based on the models presented in [5] and [3]. For further information, please
see the ElmRec Tech. Ref.

The resistance of the DC-line is taken into account using equation 16.

Total losses

The total losses in MW and Mvar are obtained as:
                                          P loss = Pbusi + Pbusj
                                                                                            (17)
                                          Qloss = 0

where Pbusi and Pbusj are calculation parameters available for the branch element.

The load losses are calculated as the difference between the total losses and the no-load losses:
                                    P lossld = P loss − P lossnld
                                                                                            (18)
                                    Qlossld = 0

where the no-load losses are the sum of the no-load losses: P lossnld = P lossnld1 + P lossnld2 .

### 2.4 Model for unbalanced analysis

#### 2.4.1 Unbalanced Operation of LCC

When the network voltages are unsymmetrical, the periods for natural conduction of the valves
are not the same and the DC voltage will be made of six pulses with different duration and
amplitude.
<!-- p.10 -->

This model in PowerFactory calculates the ideal DC-voltages based on the equidistant phase
control where the conduction periods per phase are determined. This calculation is made per
bridge and at the end the sum of the variables for all bridges is calculated.

In addition to the active and reactive power equations, for the unbalanced Load Flow, also
equations for the zero and negative sequence currents must be satisfied. The zero sequence
current is set to zero and the negative sequence current is calculated from the currents flowing
in the converter [4].

#### 2.4.2 Unbalanced Operation of CCC

Under unbalanced conditions in the grid the CCC will not inject any negative and zero sequence
current. The CCC model is based solely on the positive sequence.
<!-- p.11 -->

### 2.5 Control and operating modes

The firing angle control in the rectifier enables two different control modes of DC variables:

    • I current
      The current is controlled to the setpoint value.
    • P active power
      In this control mode, the current is controlled to a different setpoint calculated from the
      active power setpoint.
      The active power can be controlled either on rectifier or inverter side if the inverter voltage
      is higher or equal to the minimum inverter voltage for power control (parameter U minp):
                                               P set
                                              
                                               U dc1
                                                           at rectifier
                                     Iset =                                                       (19)
                                               P set
                                              
                                              
                                                            at inverter
                                                U dc2

      If the option P-setpoint adaption is being used, the setpoint is modified for a value Pof f set :
                                          P set − P
                                                     of f set
                                                                at rectifier
                                                U dc1
                                         
                                         
                                Iset =                                                            (20)
                                          P set − Pof f set
                                         
                                         
                                                                 at inverter
                                                U dc2

      The active power setpoint can be adapted using one of the following options:
        – Angle-difference dependent P-droop

                                    Pof f set = Kpphi · (φu remote − φu local )                   (21)

           where Kpphi is the specified factor for the droop, φu remote and φu local are the positive-
           sequence voltage angles of the selected remote and local busbars.
        – Active power participation

                                          Pof f set = −Kpart · Pmeasured                          (22)

           where Kpart is the participation factor and Pmeas is the active power measured (as-
           sumed positive with load orientation) at a specified cubicle/boundary.
      The Angle-difference dependent P-droop and Active power participation options can be
      used to adapt the active power of the converter depending on the active power flow on
      a parallel AC line. When the Active power participation option is selected, the sign of
      the parameter Kpart depends on the orientation of the power flow at the point where the
      parameter Pmeas is measured.
      If the inverter voltage is lower then the minimum inverter voltage for power control (param-
      eter U minp), the active power will be controlled to:
                                    P set
                                
                                
                                            if inverter is in voltage control mode
                                 U set
                                
                        Iset =                                                                 (23)
                                   P set
                                             if inverter is in gamma control mode
                                
                                
                                
                                     Uγ

      where Uγ is calculated using the gamma setpoint.

The extinction angle control in the inverter enables two different control modes:
<!-- p.12 -->

    • U voltage
      The voltage is controlled to the setpoint value.
    • gamma extinction angle setpoint
      The extinction angle is controlled to the setpoint value. For a CCC inverter the commuta-
      tion margin gamma prime is controlled.

The voltage control droop (parameter Rdroop) can be used to control the voltage along the DC
line or even at the rectifier side if the value is set equal to the resistance of the DC line.

Steady-state control characteristic

Under normal conditions, the rectifier controls the current and the inverter controls the voltage to
the setpoint values. If the inverter side voltage cannot be controlled up to the setpoint value, the
inverter goes into γmin -control mode (the extinction angle has reached the minimum allowed
value gammamin). This avoids commutation failure in normal operating conditions (it does
not represent the limiting value for commutation failure). Figure 2.1 shows the steady state
characteristic of the converters with rectifier in Idc and inverter in U dc control mode (mode 1).

                    Figure 2.1: Converter steady-state control characteristics

If the rectifier cannot control the current to the setpoint value, the rectifier goes into αmin -control
mode (the firing angle has reached the minimum allowed value alphamin). In this case the
HVDC LCC will go to another mode of operation (mode 2) where the rectifier sets the direct
voltage depending on its natural voltage (NV) characteristic (alpha = alphamin) and the inverter
controls the current. In this mode of operation, the firing angle of the rectifier has the minimum
value and the extinction angle of the inverter is used to control the current to a new reduced
setpoint. The new setpoint is reduced by the value of the current margin Im in %. Figure 2.2
shows the characteristic of the converters for reduced AC voltage with rectifier in α and inverter
in Idc control mode (mode 2).

The same holds for a CCC converter, with the exception that the extinction angle gamma must
be replaced by the commutation margin gamma prime.

#### 2.5.1 Reverse power flow

Each converter can function as a rectifier and as an inverter. In order to define reverse power
flow in the PowerFactory model one of the following needs to be satisfied: Iset > 0 and U set < 0
<!-- p.13 -->

               Figure 2.2: Converter steady-state control characteristics (mode 2)

or P set < 0 and U set < 0 or P set < 0 in gamma control mode. Please note that Idc is always
positive and that a negative power flow cannot be defined by using a current Iset and gamma
control mode. Figure 2.3 shows the complete steady state characteristic of the converters
for positive and negative power flow. With positive power flow the rectifier settings apply to
converter 1 and the inverter settings to converter 2. With negative power flow the rectifier
settings apply to converter 2 and the inverter settings to converter 1.

#### 2.5.2 Automatic tap changing

The built-in transformer can be configured as:

    • Fixed Tap
    • Angle range control: control of firing angle (for rectifier), extinction angle (LCC inverter) or
      commutation margin (CCC converter) between min/max range
    • Angle setpoint control: control of firing angle (for rectifier), extinction angle (LCC inverter)
      or commutation margin (CCC converter) to specified value
    • Udc setpoint control: control of DC-voltage to specified value

In the Angle setpoint control and Udc setpoint control cases, the Relaxation Factor parameter
can be entered to speed up (set a factor of greater than 1.0) or slow down (set a factor of less
than 1.0) the tap controller action.

In the Angle range control the transformer automatically taps during the Load Flow iterations if
the firing/extinction angle hits the minimum or maximum allowed value and brings the angle into
the defined bounds:

    • If the firing angle hits its maximum allowed limit, the transformer from the rectifier side will
      tap down automatically.
    • If the extinction angle hits its maximum allowed limit, the transformer from the inverter side
      will tap down automatically.
    • If the firing angle hits its minimum allowed limit, the transformer from the rectifier side will
      tap up automatically.
<!-- p.14 -->

                    Figure 2.3: Complete steady-state control characteristics

    • If the extinction angle hits its minimum allowed limit, the transformer from the inverter side
      will tap up automatically.

### 2.6 Active Power and DC Voltage Input

It is possible to control the active power injection and the DC voltage of the converter through
an external QDSL model with the input pset and udcset.

To control the active power with the input pset the rectifier Control mode must be set to Pdc.

To control the DC voltage with the input udcset the inverter Control mode must be set to Vdc or
the tap-changer should be set to Udc setpoint control.

It is not possible to reverse the power power flow with a QDSL model as compared to the original
setting in the element.
<!-- p.15 -->

## 3 Short-Circuit Analysis

HVDC LCC/CCC converter models are not considered in any short-circuit calculation, except
short-circuit calculations using the complete method.

For the complete method, rectifiers and inverters will retain the current obtained from the pre-
fault load flow. If the complete short-circuit does not use load flow initialisation rectifiers and
inverters are neglected.

The option Consider undervoltage blocking allows for integrated protective controls to be con-
sidered automatically during the short-circuit calculation. The option can be enabled separately
for the rectifier and inverter.

If the threshold is enabled, the short-circuit calculation is carried out as follows:

    1. Calculate the subtransient short-circuit;
    2. Evaluate the AC side voltage against the threshold and activate the blocking if necessary;
    3. If the blocking is activated, the subtransient short-circuit is re-calculated.

The state of the blocking determined for the subtransient calculation is retained for the transient
calculation.

For unbalanced short-circuit calculations, it is sufficient for one phase to fall below the threshold
to trigger the blocking.
<!-- p.16 -->

## 4 Harmonics

The currents of a thyristor-controlled converter not only have a large fundamental component
but also cause a flow of harmonic currents of higher orders. Hence, the harmonic model used for
the HVDC LCC is a harmonic current source. The order of the harmonic currents is calculated
as:
                                          h=6·n±1                                         (24)

 where n = 1,2... is an integer value.
The polarity of the harmonics (angle) is 180◦ for the 5th , 11th , etc. harmonics (represented in
the negative sequence) and 0◦ for the 7th , 13th , etc. harmonics (represented in the positive
sequence).

The harmonic spectrum can be defined using three different models:

    • User defined
      This model can be used to represent the converter in a more realistic way where a har-
      monic current source TypHmccur can be defined. In the harmonic current source the
      amplitude and angle of the harmonic currents can be defined (more information for the
      harmonic sources is available in the Technical Reference).

    • Idealised converter
      A typical spectrum of the converter is assumed up to a specified maximum harmonic order
      [2].
    • Consider overlap angle
      In this model the harmonic currents are obtained same as in the Idealised converter model
      and then are multiplied with a reduction factor calculated using the overlap angle. In this
      case, under typical loading conditions the 11th and 13th harmonics are 30% to 40% of the
      harmonics calculated using the Idealised converter model [2].
<!-- p.17 -->

## 5 RMS Simulation

The stability model uses the same equations as described for the Load Flow calculations in
sections 2.2 to 2.4.

A separate minimum extinction angle for commutation failure gammamindyn can be specified
in the RMS page. This angle specifies the minimum extinction angle below which commutation
failure is assumed to take place. When the extinction angle reaches the specified gammamin-
dyn, a message warning for commutation failure is printed in the output window (gammamindyn
has a different meaning than the gammamin angle specified in the load flow page). In case of a
CCC converter, the minimum commutation margin gammaPrimemindyn is specified instead.

With the signals short dc1 and short dc2 is possible to short-circuit the DC sides of the rectifier
or inverter, in order to bypass the valves. With the signals block all1 and block all2 all thyristors
(rectifier and inverter) will be blocked.

The converter also blocks (without signals block all1 or block all2 being active) if the DC current
tries to change direction (i.e. crosses zero). An output window message is printed saying that
the converter is in blocking mode. The converter will switch back to normal operation if the
prospective DC voltage on the rectifier side is greater than the prospective DC voltage on the
inverter side (an output message will be printed in the output window that the converter is back
in operation).

It is possible to select the way the extinction angle is handled during commutation failure. The
extinction angle can either be set to zero or set to minimum (constant value).

The additional output signals gamma state1 and gamma state2 have the value 0 in normal
operation, 1 if the converter is blocked (AC side), 2 if the converter is in commutation failure or
shorted (DC side).
<!-- p.18 -->

## 6 EMT Simulation

For the electro-magnetic transient simulation the detailed modelling of all six thyristors per
bridge is necessary. The detailed discrete valve model is represented in Figure 6.1. It includes
the switch resistance in on-state Rthy , the switch conductance in off-state Gof f , the snubber
conductance Gs and the snubber capacitance Cs . These values can be defined on the EMT
page of the type TypHvdclcc.

                  Figure 6.1: Detailed valve representation for EMT-simulations

The valves are triggered by the built-in trigger-logic, which converts the firing angle supplied by
the converter controller to the firing signals of the discrete thyristors. For an exact triggering
of the valves, the times of zero-crossing of the AC voltages is internally measured. Since the
converter does not have a built-in phase measurement, a PLL element (ElmPhi pll) needs to
be provided for the rectifier and for the inverter side. This means that the output Fmeas of two
PLL elements is required by the converter for accurate operation.

With the signal short dc1 or short dc2 is possible to short-circuit the DC side of the rectifier or
the inverter, through a valve with resistance equal to Rthy . With the signal block all1 or block all2
all thyristors from the converter will be blocked. The AC and DC current are then both zero.

The converter transformer data and commutation reactance, are identical with the values spec-
ified on the load flow page of the element. The minimum extinction angle gammamindyn is not
used in EMT simulations.

Opposite to the RMS model, no messages are given for commutation failure and similar.

Note: Modelling the converter transformer externally can cause problems due to the exact value
of commutation reactance specified on the load flow page and the additional reactance inserted
by the transformer element. Small errors of this value affect the commutation angle and hence
the EMT simulation cannot calculate the right initial conditions. Here it is recommended to use
the built-in transformer of the converter element instead in order to get correct results in the
EMT-simulation.
<!-- p.19 -->

## 7 Inputs/Outputs/State Variables of the Dynamic Model

### 7.1 RMS Model

                                 Table 7.1: Inputs to the RMS-Model

      Input Signal   Symbol          Description                                      Unit
      alpha1         α1              Firing angle 1                                   rad
      alpha2         α2              Firing angle 2                                   rad
      ntap1          ntap1           Tap Position 1                                   p.u.
      ntap2          ntap2           Tap Position 2                                   p.u.
      fref1          fref 1          Reference frequency 1 (automatically assigned)   p.u.
      fref2          fref 2          Reference frequency 2 (automatically assigned)   p.u.
      dc bypass1     dc bypass1      DC bypass 1
      dc bypass2     dc bypass2      DC bypass 1
      block all1     block all1      AC blocking 1
      block all2     block all2      AC blocking 2

                       Table 7.2: State Variables used by the RMS-Model

                          Parameter      Symbol     Description    Unit
                          Idc            Idc        DC current     kA

                             Table 7.3: Outputs from the RMS-Model

      Parameter        Symbol       Description                                       Unit
      Idcout                        DC Current (equal to Idc)                         kA
      Udc1             Udc1         DC voltage 1                                      kV
      Udc2             Udc2         DC voltage 2                                      kV
      gamma1           γ1           Extinction angle 1                                rad
      gamma2           γ2           Extinction angle 2                                rad
      gamma min1       γmin1        Extinction angle gamma 1 (min. in one cycle)      rad
      gamma min2       γmin2        Extinction angle gamma 1 (min. in one cycle)      rad
      gamma state1     γstate1      Gamma state 1
      gamma state2     γstate2      Gamma state 2
<!-- p.20 -->

### 7.2 EMT-Model

## References

                               Table 7.4: Inputs to the EMT-Model

                       Input Signal      Symbol       Description      Unit
                       alpha1            α1           Firing angle 1   rad
                       alpha2            α2           Firing angle 2   rad
                       ntap1             ntap1        Tap Position 1   p.u.
                       ntap2             ntap2        Tap Position 2   p.u.
                       Fmeas1            Fmeas1       Frequency 1      Hz
                       Fmeas2            Fmeas2       Frequency 2      Hz
                       dc bypass1        dc bypass1   DC bypass 1
                       dc bypass2        dc bypass2   DC bypass 1
                       block all1        block all1   AC blocking 1
                       block all2        block all2   AC blocking 2

                       Table 7.5: State Variables used by the EMT-Model

                       Parameter        Symbol   Description           Unit
                       Idc              Idc      DC current            kA
                       phiref1                   Reference angle 1     rad
                       phiref2                   Reference angle 2     rad

In addition to the state variables listed in Table 7.5, additional three state variables per bridge
for the phase currents are defined.
<!-- p.21 -->

                             Table 7.6: Outputs from the EMT-Model

    Parameter      Symbol      Description                                                 Unit
    Idcout                     DC Current (equal to Idc)                                   kA
    Udc1           Udc1        DC voltage 1                                                kV
    Udc2           Udc2        DC voltage 2                                                kV
    U1b1 0         U1b1 0      Zero sequence voltage side 1 bridge 1                       kV
    U2b1 0         U2b1 0      Zero sequence voltage side 2 bridge 1                       kV
    gamma min1     γmin1       Extinction angle gamma 1 (min. in one cycle)                rad
    gamma min2     γmin2       Extinction angle gamma 1 (min. in one cycle)                rad
    I1p A                      Thyristor current side 1 bridge 1, positive, phase A        kA
    I1m C                      Thyristor current side 1 bridge 1, minus, phase C           kA
    I1p B                      Thyristor current side 1 bridge 1, positive, phase B        kA
    I1m A                      Thyristor current side 1 bridge 1, minus, phase A           kA
    I1p C                      Thyristor current side 1 bridge 1, positive, phase C        kA
    I1m B                      Thyristor current side 1 bridge 1, minus, phase B           kA
    I2p A                      Thyristor current side 2 bridge 1, positive, phase A        kA
    I2m C                      Thyristor current side 2 bridge 1, minus, phase C           kA
    I2p B                      Thyristor current side 2 bridge 1, positive, phase B        kA
    I2m A                      Thyristor current side 2 bridge 1, minus, phase A           kA
    I2p C                      Thyristor current side 2 bridge 1, positive, phase C        kA
    I2m B                      Thyristor current side 2 bridge 1, minus, phase B           kA
    U1pc A                     Capacitive voltage side 1 bridge 1, positive, phase A       kV
    U1mc C                     Capacitive voltage side 1 bridge 1, positive, phase C       kV
    U1pc B                     Capacitive voltage side 1 bridge 1, positive, phase B       kV
    U1mc A                     Capacitive voltage side 1 bridge 1, positive, phase A       kV
    U1pc C                     Capacitive voltage side 1 bridge 1, positive, phase C       kV
    U1mc B                     Capacitive voltage side 1 bridge 1, positive, phase B       kV
    U2pc A                     Capacitive voltage side 2 bridge 1, positive, phase A       kV
    U2mc C                     Capacitive voltage side 2 bridge 1, positive, phase C       kV
    U2pc B                     Capacitive voltage side 2 bridge 1, positive, phase B       kV
    U2mc A                     Capacitive voltage side 2 bridge 1, positive, phase A       kV
    U2pc C                     Capacitive voltage side 2 bridge 1, positive, phase C       kV
    U2mc B                     Capacitive voltage side 2 bridge 1, positive, phase B       kV

The thyristor currents and capacitive voltages listed in Table 7.5 are only for the first bridge of
both connection sides. If configuration with more then one bridge per converter is selected, the
needed currents and voltages are dynamically allocated internally in PowerFactory.
