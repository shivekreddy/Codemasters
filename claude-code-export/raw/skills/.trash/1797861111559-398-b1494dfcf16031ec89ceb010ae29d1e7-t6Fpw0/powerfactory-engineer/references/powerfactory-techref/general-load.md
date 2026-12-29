# PowerFactory 2025 Technical Reference: General Load (ElmLod, TypLod)

Source: `TechRef_GeneralLoad.pdf`, DIgSILENT PowerFactory 2025, 42 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- General Description (p.5)
- 2 Load-Flow Analysis (p.6)
  - 2.1 Local Controller: Const. Q (p.6)
  - 2.2 Local Controller: Q(P)-Characteristic (p.6)
  - 2.3 Local Controller: Q(V)-Characteristic (p.6)
  - 2.4 Voltage dependency (p.7)
    - 2.4.1 Reference Voltage (p.8)
  - 2.5 Balanced Load-Flow (p.8)
  - 2.6 Unbalanced Load-Flow (p.8)
    - 2.6.1 3-phase loads (3PH-'D', 3PH PH-E, 3PH-'YN') (p.8)
    - 1.1.2.2 2-Phase Loads (2PH PH-E, 2PH-'YN') (p.9)
    - 2.6.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E) (p.10)
    - 1.1.3 DC loads (p.11)
    - 2.6.5 Consider load transformer option (p.12)
  - 2.7 Load Scaling Factors (p.12)
  - 2.8 Feeder Scaling (p.13)
  - 2.9 Input Signals (p.13)
    - 2.9.1 3-phase Load (p.13)
    - 2.9.2 2-phase Load (p.15)
    - 2.9.3 1-phase Load (p.15)
- 3 Short-Circuit Analysis (p.16)
  - 3.1 VDE/IEC Short-Circuit (p.16)
    - 3.1.1 Static Converter-Fed Drive (p.16)
    - 3.1.2 Equivalent synchronous machine (p.18)
  - 3.2 Complete Short-Circuit (p.20)
    - 3.2.1 Fault Contribution (p.21)
- 4 Harmonic Analysis (p.24)
  - 4.1 Load Model: Impedance, Model 1 (p.24)
  - 4.2 Load Model: Current Source (p.25)
  - 4.3 Load Model: Impedance, Model 2 (p.26)
  - 4.4 Fault Contribution (p.27)
  - 4.5 Harmonic Current Injections (p.27)
- 5 RMS Simulation (p.30)
  - 5.1 Static part of the load (p.30)
  - 5.2 Dynamic part of the load (p.30)
    - 5.2.1 Dynamic models (p.31)
    - 5.2.2 Voltage range of the models (p.35)
  - 5.3 Consider load transformer option (p.36)
  - 5.4 Load Events (p.36)
  - 5.5 Use of External Signals (p.37)
    - 5.5.1 Inputs/Outputs/State Variables of the Dynamic Model (p.37)
- 6 EMT Simulation (p.38)
  - 6.1 Input Variables of the Dynamic Model (p.39)
- References (p.39)

---
<!-- p.5 -->
1
    1General

## General Description

                        Description
1 In General     Description
     power systems, electrical load consists of various different types of electrical devices, from incandescent lamps
   and heaters to large arc furnaces and motors. It is often very difficult to identify the exact composition of static
   and dynamic
In power        loadselectrical
          systems,    in the network. This loadof
                                load consists   composition  can alsotypes
                                                  various different     vary depending    on factors
                                                                               of electrical         such
                                                                                              devices,     as the season,
                                                                                                        from
   time of day etc.
incandescent   lamps and heaters to large arc furnaces and motors. It is often very difficult to
identify the exact composition of static and dynamic loads in the network. The load composition
canAdditionally,
     also vary depending      oncan
                  the term load   factors such
                                     be used foras the MV-feeders
                                                 entire season, time   of day
                                                                   in case     etc.
                                                                           of an    Additionally,
                                                                                 HV-system        the termif an MV-
                                                                                            or LV-feeders
’load’ can  be  used   for entire MV  feeders
    system is in the centre of interest.       in case  of an HV  system,   or for LV feeders in  the case
of an MV system.
  The PowerFactory model “General Load” can therefore represent:
The PowerFactory General Load model can therefore represent:

    • A complete feeder
          A complete feeder

    • A combination of dynamic and static loads
             A combination of dynamic and static loads

A diagram of the
   The general loadgeneral load model
                    model diagram      is provided
                                  is shown  in Figurein1Figure
                                                         below. 1.1.

    Figure 1: DIgSILENT General Load Model
                        Figure 1.1: DIgSILENT general load model.

    1.1 Load-Flow Analysis
Note: The general load element in PowerFactory may be used in conjunction with the general
     load type. The load element contains all of the operational data associated with the par-
     ticular
  In the     load window
         element  being modelled,   and
                         for the load, thethe
                                           usertype   contains
                                                 is free        thewhether
                                                         to choose  non-specific  data
                                                                           the load     requiredorfor
                                                                                    is balanced       the
                                                                                                   unbalanced.
     modelling of that particular class of power system equipment. The terms ’element’ and
  Furthermore the user can specify the input parameters for the load using the Input Mode drop down menu as
     ’type’ used throughout this document refer to these PowerFactory objects.
    shown in Figure 2 below. Based on the available data, the user can select the relevant combination of parameters
    from S (apparent power), P (real power), Q (reactive power), cos(phi) (power factor) and I (current).

The option Consider Load Transformer has the following impact on the model:
    For load-flow analysis, it suffices to only specify the load's electrical consumption.
    • The rated power of the load transformer Strat is used.
    Other data characterizing a load, such as the number of phases or voltage dependency factors (see also 1.1.3)
     • Zero sequence impedance can be defined for 3PH PH-E and 3PH-’YN’ models.
    are defined in the Load Type. If no load type is specified, a balanced, three-phase load is assumed having default
    parameters  forinductance
     • Additional              is addedkpu
                    voltage dependency    to =1.6 and kqu=1.8
                                             the harmonics       (see also
                                                              model        section in
                                                                      described     1.1.4).
                                                                                      Section 4.3.

    General Load Model
<!-- p.6 -->

## 2 Load-Flow Analysis

The Load Flow tab available in the load element’s dialogue allows the user to specify whether
the load is balanced or unbalanced. Additionally, on the Load Flow tab the user can specify
the input parameters for the load by using the Input Mode drop-down menu. Based on the load
data available to the user, the appropriate combination of parameters can be selected from the
following: S (apparent power), P (real power), Q (reactive power), cos(phi) (power factor) and
I (current). For load flow analysis, it suffices to only specify the electrical consumption of the
load.

Other data characterizing a load, such as the number of phases and the voltage dependency
factors are defined in the general load type (i.e. the Type assigned to the load element). If no
Type is specified on the Basic Data tab of the load element, a balanced, three-phase, constant
impedance load is assumed.

Note: For a constant impedance load, the voltage dependency components are set to 2. For
     more detailed information see Section 2.4.

### 2.1 Local Controller: Const. Q

When the local controller is configured as Const. Q, the dispatched reactive power is kept
constant and dependents on the entered values or on the connect.

### 2.2 Local Controller: Q(P)-Characteristic

There is the possibility to select a Q(P)-Curve (IntQpcurve) in the operational library of the
project or in a customer library to defined the dependency of the reactive power of the active
power.

Further details regarding using Q(P)-Curve object (IntQpcurve), see Technical Reference of the
Q(P)-Curve.

Note: it is recommend to define the Q(P)-Curve when used for a load as load oriented orienta-
tion.

If the curve is defined in p.u. the rated power (Strat) must be defined to convert the p.u. values
into Mvar and MW values.

In case of the feeder load scaling is enabled, the active power is still adapted and the reactive
power follows according to the definition of the Q(P)-Curve. Also the voltage dependency is
considered, but only for the active power.

### 2.3 Local Controller: Q(V)-Characteristic

The reactive power could also dependent on the voltage. For that a Q(V)-Curve (IntQvcurve)
can be selected in the operational library of the project or in a customer library.

Further details regarding using Q(V)-Curve object (IntQvcurve), see Technical Reference of the
Q(V)-Curve.
<!-- p.7 -->

Note: The Q(V)-Curve can be configured as generator or load oriented droop direction. In case
of the curve is defined in generation orient direction, the droop is rotated and in addition the
reactive power limits of the curve Qmin and Qmax .

The Q(V)-Curve can be

    • Horizontally shifted, when defined with voltage deadband by changing the Q reference
      parameter q0qvref in p.u. or Q0qvref in Mvar, depending on the definition of the Q(V)-
      Curve)
    • Vertically shifted, when it is defined without voltage deadband by changing the reference
      voltage parameter (u0qvref ) in p.u..

Both parameters can be optional defined as scenario operational data (Scenario Configuration).

If the curve is defined in p.u. the rated power (Strat) in MVA must be entered.

In case of the feeder load scaling is enabled, the active power is still adapted and the reactive
power follows according to the definition of the Q(V)-Curve. Also the voltage dependency is
considered, but only for the active power.

### 2.4 Voltage dependency

The voltage dependency of loads is only considered if the parameter Consider Voltage Depen-
dency of Loads is checked in the Load Flow Calculation command dialogue.

The voltage dependency of loads in PowerFactory is modelled using three polynomial terms:

                       "                e aP                    e bP                                e cP #
                                    u                         u                                     u
            P = P0 · aP ·                        + bP ·                    + (1 − aP − bP ) ·                      (1)
                                    u0                        u0                                    u0

                       "                e aQ                    e bQ                                e cQ #
                                    u                         u                                     u
            Q = Q0 · aQ ·                        + bQ ·                    + (1 − aQ − bQ) ·                       (2)
                                    u0                        u0                                    u0

where aP , bP , cP , aQ, bQ and cQ are the proportional coefficients and e aP , e bP , e cP , e aQ,
e bQ and e cQ are the exponents. u0 is the voltage input parameter (see Load Flow page) and
u is the voltage magnitude where the load is connected.

If the local controller setting is Q(P)- or Q(V)-Characteristic and the load is a 3-phase load, the
positive sequence voltage is used (u = |u1|) for the voltage dependence of the active power.
There is no voltage dependence (see equation (2)) on the reactive power if the Q(P)- or Q(V)-
Characteristic is used.

By selecting certain values for the proportional and exponential coefficients, different exponen-
tial and polynomial models can be defined. If a load needs to be described by one polynomial
term, the coefficients aP , bP , aQ and bQ need to be set to zero. The relative proportion of each
coefficient can be freely defined and the following is valid 1−aP −bP = cP and 1−aQ−bQ = cQ.

Changing the load type to constant power, current or impedance can be accomplished by mod-
ifying the exponential coefficients of the load according to Table 2.1.
<!-- p.8 -->

            Table 2.1: Selection of exponent value for different load model behaviour

                          Load model type       Exponential coefficient
                           Constant power                 0
                          Constant current                1
                         Constant impedance               2

#### 2.4.1 Reference Voltage

The reference voltage u0 in equation (1) and (2) is the busbar voltage where P = P0 and
Q = Q0 , and is therefore referred to as the nominal voltage of the load model. However, in
contingency analysis, u0 may be selected to be the busbar voltage in the base case. When
executing a contingency analysis, this option can be enabled as follows:

    • Select the option Allow different settings on the Multiple Time Phases tab in the contin-
      gency analysis command dialogue

    • access the Contingency Load Flow on the same page, in order to select Consider Voltage
      Dependency of Loads in the Load Flow Calculation dialogue; and
    • Select the option Use Base Case voltage as reference on the Advanced Options page of
      the Load Flow Calculation dialogue.

### 2.5 Balanced Load-Flow

The user is required to specify two input parameters depending on the selected Input Mode.

All loads specified as 2-phase or 1-phase loads are only considered in unbalanced load flow
calculations. They are ignored when a balanced load flow is performed.

For 3-phase loads (balanced) and 1-phase loads (1PH PH-N or 1PH PH-E), a local controller
can be defined to configure a Q(P)- or Q(V)-Characteristic.

### 2.6 Unbalanced Load-Flow

When performing an unbalanced load flow (with a complete ABC-network representation), net-
work unbalances resulting from either unbalanced loads or unbalanced branch elements can
be considered. In this case, the additional data required to be specified for a general load is its
Technology. This is done on the Basic Data page of the Type assigned to the load element.

Depending on the selected system type and load technology, the following load types can be
defined:

#### 2.6.1 3-phase loads (3PH-'D', 3PH PH-E, 3PH-'YN')

The actual load per phase is entered on the Load Flow page of the load element dialogue. The
user has the following choices:

    • Balanced load, only specifying the sum of all phases. In this case, it is assumed that the
      load is shared equally amongst the phases; or
<!-- p.9 -->
                        Figure 4: General load type data input window

                        1.1.2.1 3-phase loads (3PH-‘D’, 3PH PH-E, 3PH-’YN’)

2   Load-Flow Analysis
                        The actual load per phase is entered in the input dialogue-box of the load element. The user has the choice
                        between:

    • Unbalanced load, specifying
                          Balanced the
                                    load,load
                                           only on a per-phase
                                                specifying the sum basis.
                                                                   of all phases. In this case, it is assumed that the load is shared
                                 equally amongst the phases.
These configurations are illustrated in Figure 2.1 - Figure 2.3.
                                 Unbalanced load, specifying the individual phase loads.

                        Figure 5: 3-phase, Technology 3PH ‘D’ load model diagram
                         Figure 2.1: 3-phase, Technology 3PH ’D’ load model

                        General Load Model

                        Figure 6: 3-phase, Technology 3PH PH-E load model diagram
                        Figure 2.2: 3-phase, Technology 3PH PH-E load model

                    Figure 6: 3-phase, Technology 3PH PH-E load model diagram

                        Figure 7: 3-phase, Technology 3PH ‘YN’ load model diagram
                    Figure 7: 3-phase, Technology 3PH ‘YN’ load model diagram
                        Figure 2.3: 3-phase, Technology 3PH ’YN’ load model

#### 1.1.2.2 2-Phase Loads (2PH PH-E, 2PH-'YN')

If a Q(P)- or Q(V)-Characteristic is used, the 3-phase load is models as positive sequence load,
                 1.1.2.2 2-Phase Loads (2PH PH-E, 2PH-’YN’)
the negative sequence current is forced to be zero.
                     Such a load
The zero-sequence current         type can
                               is also     be used
                                       forced       forzero,
                                                to be   modelling  loads
                                                              except   forin3PH-E
                                                                             two-phase
                                                                                     andor3PH-’YN’
                                                                                            bi-phase systems.
                                                                                                       if the option
                 Such a load type
consider load transformer         can be used
                              is enabled   andfor a
                                                  modelling loads in two-phase
                                                    zero-sequence               or bi-phase
                                                                        impedance           systems. see section
                                                                                        is entered,
2.6.5.
<!-- p.10 -->
2   Load-Flow Analysis           Figure 7: 3-phase, Technology 3PH ‘YN’ load model diagram

2.6.2    2-Phase Loads (2PH PH-E, 2PH-’YN’)
                                 1.1.2.2 2-Phase Loads (2PH PH-E, 2PH-’YN’)
This load type can be used for modelling loads in two-phase or bi-phase systems as shown in
Figure 2.4 and Figure 2.5.
                                 Such a load type can be used for modelling loads in two-phase or bi-phase systems.

                        Figure 2.4: 2-phase, Technology 2PH PH-E load model

                             Figure 8: 2-phase, Technology 2PH PH-E load model diagram
                                General Load Model

                             Figure 9: 2-phase, Technology 2PH-‘YN’ load model diagram
                         Figure 2.5: 2-phase, Technology 2PH-’YN’ load model

#### 2.6.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E)

                             1.1.2.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E)
The 1PH PH-PH load model can be used for representing single-phase loads connected be-
                               PH-PH” load model can be used for representing loads connected between two phases, which is in fact
                      The “1PH 2.6).
tween two phases (see Figure
                             a single-phase load between two phases (see Figure 10).

                             Figure 10: 1-phase, Technology 1PH PH-PH load model diagram
                       Figure 2.6: 1-phase, Technology 1PH PH-PH load model
                             The “1PH PH-N” load model can be used for a load connected between one phase and the neutral phase (see
                             Figure 11).

The 1PH PH-N load model can be used for a load connected between one phase and the neutral
phase (see Figure 2.7).
<!-- p.11 -->

                                         Figure 11: 1-phase, Technology 1PH PH-N load model diagram
                         Figure 2.7: 1-phase, Technology 1PH PH-N load model
                                         The “1PH PH-E” load model can be used for a load connected between one phase and earth (see Figure 12).

                                              Figure 11: 1-phase, Technology 1PH PH-N load model diagram
The 1PH PH-E load model can be used for a load connected between one phase and earth
(see Figure 2.8).             The “1PH PH-E” load model can be used for a load connected between one phase and earth (see Figure 12).

                                                 Figure 11: 1-phase, Technology 1PH PH-N load model diagram
                                         Figure 12: 1-phase, Technology 1PH PH-E load model diagram
                                                 The “1PH PH-E” load model can be used for a load connected between one phase and earth (see Figure

                                              Figure 12: 1-phase, Technology 1PH PH-E load model diagram

#### 1.1.3 DC loads

                         Figure 2.8: 1-phase,  Technology 1PH PH-E load model
                                         DC-loads are always “single-phase”, as shown in Figure 10. For load flow analysis, the load is characterized by
                                         the active power flow P. Inductive effects are only considered in transient simulations.
If a Q(P)- or Q(V)-Characteristic is used (is only supported for 1PH PH-E and 1PH PH-N model),
the determined reactive power of the    characteristic
                                      1.1.3  DC loads Q = f (P ) or Q = f (v) is when the reactive
power for the corresponding phase. The voltage v is the corresponding phase-earth or phase-
                                      DC-loads are always “single-phase”, as shown in Figure 10. For load flow analysis, the load is characterized by
neutral voltage.
                                              the active power flow P. Inductive effects are only considered in transient simulations.

                                                 Figure 12: 1-phase, Technology 1PH PH-E load model diagram
2.6.4    DC loads

DC loads are always single-phase,   as13:
                                Figure shown    inDCFigure
                                          1-phase            2.9.diagram
                                                      load model   For load flow analysis, the DC load
is characterized by the active power flow P. Inductive effects are only considered in dynamic
simulations.                           1.1.3 DC loads
Note: It is recommend to use for a DC-loads
                                        DC load     the explicit DC Load Model (ElmLoddc), see
                                               are always “single-phase”, as shown in Figure 10. For load flow analysis, the load is characteriz
Technical Reference of the DC Load. the active power flow P. Inductive effects are only considered in transient simulations.
                                         G e n eFigure
                                                 r a l L o a13:
                                                             d M1-phase
                                                                odel    DC load model diagram

                                              General Load Model

                                                 Figure 13: 1-phase DC load model diagram
                                            Figure 2.9: DC load model

In case of that one or more phases are not supplied, a constant admittance is assumed for the
unsupplied phases e.g. for phase b, ib = sb · ub . Where sb is the active and reactive power for
                                                 General Load Model
<!-- p.12 -->

the corresponding phase in MVA and ub is the corresponding voltage of the phase. ib is the
current of e.g. phase b based on 1 MVA and the nominal voltage of the node.

2.6.4.1    3-phase loads (3PH-D, 3PH-E, 3PH-’YN’)

For 3-phase loads the load is models as positive sequence load, the negative sequence current
is forced to be zero.

The zero-sequence current is also zero except when the option consider load transformer is
enabled (for 3PH-E or 3PH-’YN’ loads) and a zero-sequence impedance is entered, see section
2.6.5.

The voltage dependency is for the active power is also considered by using the positive se-
quence voltage v1. Further details for considering the voltage dependency, see also section
2.4.

#### 2.6.5 Consider load transformer option

When the option Consider Load Transformer is selected for 3PH PH-E and 3PH-’YN’ loads, a
zero sequence impedance can be defined for the load transformer which is take into account for
the zero sequence system:
                                                  r0 + ȷ · x0
                                           z0 =                                            (3)
                                                    Strat

The zero sequence will be then:

                                             u0 = i0 · z0

and in case when the load has a neutral wire:

                                       u0 − un = i0 · z0
                                              in = ia + ib + ic

where

    • u0 is the zero sequence voltage
    • i0 is the zero sequence current
    • z0 is the zero sequence impedance
    • un is the neutral wire voltage
    • in is the neutral wire current

### 2.7 Load Scaling Factors

The active and reactive power P0 and Q0 are defined as:

                                P0 = plini · scale · scalelf · scalezone
                                                                                           (4)
                                Q0 = qlini · scale · scalelf · scalezone
<!-- p.13 -->

where plini and qlini are the active and reactive power and scale is the scaling factor and scale0
of the load defined in ElmLod. The Scaling Factor (scale0 ) on the Load Flow page in the load
element can be used to scale a load individually.

The load scaling factor scalelf is applied to all loads and can be adjusted in the Load Flow
options (Load/Generation Scaling).

Using the zone scaling factor scalezone defined in the Zone element, all the loads belonging to
a zone can be scaled. In the Load Flow options it can be selected if all loads should be scaled
or only the loads that have the Adjusted by Load Scaling option enabled (defined in ElmLod).
scalezone = 1 if the load is not assigned to a zone.

### 2.8 Feeder Scaling

Loads in radial feeders can be scaled based on the total inflow into the feeder (option available in
the Feeder element) as shown in Figure 2.10. The feeder load scaling function can be enabled
or disabled globally using the corresponding Load Flow option Feeder Load Scaling. In addition,
the option Adjusted by Load Scaling (defined in ElmLod) has to be enabled. When the feeder
scaling is enabled, the scaling factor scale is determined by the feeder scaling.
            Figure 16: Scaling factor specification

            Figure 17: Diagram indicating load scaling (adjustment) in order to maintain the feeder settings
      Figurespecified
              2.10: Load
                      in thescaling to maintain feeder settings specified in the feeder definition
                             Feeder Definition

### 2.9 Input Signals

A load can be connected to a QDSL model in order to control its active and reactive power
during load flow calculations.

#### 2.9.1 3-phase Load

2.9.1.1    Balanced Load Flow

For balanced load flow the input signals are pini set, qini set, scale and scalephi. The output
power P0 and Q0 are then calculated as following:

    • When feeder load scaling is enabled:

                                  P0 = pini set · scale · scalelf · scalezone
                                                                                                       (5)
                                 Q0 = qini set · scalephi · scalelf · scalezone
<!-- p.14 -->

      where scale and scalephi are determined by the feeder scaling.
    • When feeder load scaling is not enabled, first p0 and q0 are calculated according to:
                                     p0 = pini set · scale · scalelf · scalezone
                                                                                                   (6)
                                     q0 = qini set · scale · scalelf · scalezone

      where scale is an input signal (initialized to scale0 from the element if not connected).
      Finally, P0 and Q0 are calculated depending if the scalephi input is connected or not:
          – scalephi input is connected:
                                                 q
                                             P0 = p20 + q02 · cos(scalephi)
                                                 q                                                 (7)
                                             Q0 = p20 + q02 · sin(scalephi)

          – scalephi input is not connected:
                                                         P0 = p0
                                                                                                   (8)
                                                         Q0 = q0

2.9.1.2   Unbalanced Load Flow

For unbalanced load flow, the input signals to be used depend on definition of the load as
Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (5) - (8).

If the load is defined as Unbalanced the user can control the phase-wise power through the
input signals prini set, qrini set, psini set, qsini set, ptini set, qtini set, scale, scaler, scales,
scalet and scalephi.

Th phase-wise output power P0r , Q0r , P0s , Q0s ,P0t , Q0t are calculated as follows:

    • When feeder load scaling is enabled:
                                  P0r = prini set · scale · scalelf · scalezone
                                  P0s = psini set · scale · scalelf · scalezone
                                  P0t = ptini set · scale · scalelf · scalezone
                                                                                                   (9)
                                  Q0r = qrini set · scalephi · scalelf · scalezone
                                  Q0s = qsini set · scalephi · scalelf · scalezone
                                  Q0t = qtini set · scalephi · scalelf · scalezone

      where scale and scalephi are determined by the feeder scaling.
    • When feeder load scaling is not enabled, first p0r , q0r , p0s , q0s , p0t , q0t are calculated
      according to:
                                p0r = prini set · scale · scaler · scalelf · scalezone
                                p0s = psini set · scale · scales · scalelf · scalezone
                                p0t = ptini set · scale · scalet · scalelf · scalezone
                                                                                                 (10)
                                q0r = qrini set · scale · scaler · scalelf · scalezone
                                q0s = qsini set · scale · scales · scalelf · scalezone
                                q0t = qtini set · scale · scalet · scalelf · scalezone
<!-- p.15 -->

        where scale, scaler, scales and scalet are input signal (scale is initialized to scale0 from
        the element if not connected. scaler, scales and scalet are initialized to 1). Finally, P0r ,
        Q0r , P0s , Q0s ,P0t , Q0t are calculated depending if the scalephi input is connected or not:
          – scalephi input is connected:
                                             q
                                        P0r =         2 · cos(scalephi)
                                              p20r + q0r
                                             q
                                        P0s = p20s + q0s
                                                      2 · cos(scalephi)
                                             q
                                                      2 · cos(scalephi)
                                        P0t = p20t + q0t
                                             q                                                   (11)
                                        Q0r = p20r + q0r
                                                      2 · sin(scalephi)
                                             q
                                                      2 · sin(scalephi)
                                        Q0s = p20s + q0s
                                             q
                                        Q0t = p20t + q0t
                                                      2 · sin(scalephi)

          – scalephi input is not connected:

                                                    P0r = p0r
                                                    P0s = p0s
                                                     P0t = p0t
                                                                                                 (12)
                                                    Q0r = q0r
                                                    Q0s = q0s
                                                    Q0t = q0t

#### 2.9.2 2-phase Load

The input signals to be used depend on definition of the load as Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (5) - (8).

If the load is defined as Unbalanced the user can control the phase-wise power through the input
signals prini set, qrini set, psini set, qsini set, scale, scaler, scales and scalephi according to
equations (9) - (12), where only the equations for the first two phases are considered.

#### 2.9.3 1-phase Load

The power can be controlled through the input pini set, qini set, scale and scalephi according
to equations (5) - (8).
<!-- p.16 -->

## 3 Short-Circuit Analysis

Short-circuit calculations according to IEC 60909, VDE102/103 or ANSI C37 generally neglect
loads and only consider motor contributions. The IEC 61363 method ignores loads when calcu-
lating the short-circuit contribution, however if the calculation option Preload Condition (available
on the Advanced Options page in the Short-Circuit Calculation dialogue) is set to use load flow
initialization, loads are considered in the load flow calculation to calculate pre-fault voltages
and currents. These pre-fault voltages and currents are then considered in the short-circuit
calculation.

### 3.1 VDE/IEC Short-Circuit

According to IEC 60909, VDE102/103 standard loads are neglected. To consider loads also for
the short-circuit calculation, the option fault contribution can be enabled.

The following two models are when supported:

    • Static converter-fed drive
    • Equivalent synchronous machine

The common equivalent circuit is shown in Figure 3.1.

Figure 3.1: Equivalent positive sequence circuit for use in the VDE/IEC short-circuit calculation

Alternative Input Modes

                                                           ′′    ′′         ′′   √               ′′
The subtransient short-circuit level can be entered as Sk or Ik , where Sk =         3 · Unom · Ik .

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R     .

#### 3.1.1 Static Converter-Fed Drive

Loads configured as a Static Converter-Fed Drive will only contribute to the maximum subtran-
sient and peak short-circuit currents.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.1, is calculated as follows:
<!-- p.17 -->

                                                             2
                                                            Unom
                                       |Z1 | = cf actor ·               Ω                   (13)
                                                            Sk ′′
                                                    |Z1|
                                        X1 = q                      Ω                       (14)
                                                       R 2
                                                  1 + (X )
                                               R
                                        R1 =     · X1        Ω                              (15)
                                               X

where:

    • Unom is the nominal voltage in kV (e:uknom of the connected bus).
    • Sk ′′ = Skss · |plini · scale0 · scalezone · scalelf | + Skssf ix.
      R
    • X = rtox: R to X” ratio.

    • cf actor : For maximum short-circuits, the cf actor = cmax is used. The voltage factor cmax
      depends on the voltage level of the busbar to which the load is connected.

and

    • Sk ′ is the transient short-circuit level in MVA/MW.
    • Sksf ix is the fixed transient short-circuit level in MVA.
    • plini is the active power operating point.

    • scale0 is the scaling factor of the load defined in ElmLod
    • scalezone is the zone scaling factor defined in the Zone element (scalezone = 1 if the load
      is not assigned to a zone).
    • scalelf is the load scaling factor defined in Load Flow options.

Steady-State and Breaking Current

As per IEC60909, static converter-fed drives do not contribute to breaking or steady-state cur-
rents.

Unbalanced Faults

As per IEC60909, static converter-fed drives are always neglected for unbalanced faults.

Minimum short-circuit calculation

As per IEC60909, static converter-fed drives are always neglected for minimum short-circuit
current calculation.
<!-- p.18 -->

#### 3.1.2 Equivalent synchronous machine

Loads configured using the option Equivalent Synchronous Machine allow input of an individual
contribution per load for the maximum short-circuit current calculation and the minimum short-
circuit current calculation.

Note: This model is not explicitly included in VDE/IEC standards and should be utilised at the
     user’s discretion.

The impedance for the maximum short-circuit current calculation Z 1 = R1 + j · X1 , as shown in
Figure 3.1, is calculated like for the static converter-fed drive model (see equation (13)).

The impedance Z1 for the minimum short-circuit calculation is calculated like for the maximum
short-circuit current but using the minimum values:

    • Sk ′′ = Skssf ixmin: the minimum subtransient short-circuit level is used (in MVA)
      R
    • X = rtoxmin R to X” ratio (minimum value).
    • cf actor : For minimum short-circuits, the cf actor = cmin is used. The voltage factor cmin
      depends on the voltage level of the busbar to which the load is connected.

When the parameter Skssfixmin is zero the load model has no contribution for the minimum
short-circuit calculation.

Breaking and Steady-State Current

For breaking and steady-state current calculations, the Equivalent Synchronous Machine is
treated like an external grid, i.e.:
                                                   ′′
                                       Ik = Ib = Ik                                  (16)

Unbalanced Faults

For unbalanced faults, the negative sequence models is the same as for the positive sequence
(Z 2 = Z 1 ).

The zero sequence impedance (Z 0 ) is assumed to be infinite (Z 0 = ∞), except when the load is
defined as 3PH PH-E or 3PH-’YN’ load and the option Consider Load Transformer is enabled.

The common equivalent circuit is shown in Figure 3.2.
<!-- p.19 -->

    Figure 3.2: Equivalent zero sequence circuit for use in the VDE/IEC short-circuit calculation

For that case the zero sequence impedance Z 0 = R0 + j · X0 can be defined for the load
transformer which is take into account for the zero sequence system:
                                                            2
                                                           Unom
                                   Z 0 = (r0 + j · x0) ·           Ω                          (17)
                                                           Strat
<!-- p.20 -->
      Short circuit calculations according to IEC 60909, VDE102/103 or ANSI C37 generally neglect loads. Only motor
      contributions are considered here.

     The COMPLETE short circuit method utilises constant impedance (Z) or constant current I0 models. Z and I0 are
     calculated from a preceding load-flow analysis. Figure 18 shows the type data window used to select whether the
     load is constant current or constant impedance. See notes on Harmonic Analysis for further explanation of the
3   Short-Circuit
     models.       Analysis

### 3.2 Complete Short-Circuit

The Complete short-circuit method utilises constant impedance (Z) or constant current (I) load
models for consideration of the load flow current. Z and I are calculated from a preceding
load flow analysis. There are three different load models that can be selected on the Complete
Short-Circuit tab of the load type TypLod:

    • Load Model: Impedance, Model 1
      For a Load Model selected as Impedance, Model 1, the load is modelled as an impedance.
      Depending on whether the load is capacitive or inductive, either the resistance and in-
      ductance or the capacitance and conductance are calculated. The load admittance is
      calculated as follows:

                                                             I(ldf )
                                                   Yload =                                                   (18)
                                                             U (ldf )
      Figure 18: Selection of load type of either constant current or constant impedance for consideration
      where
      in shortI(ldf ) is
               circuit   the load flow
                       calculations     current,
                                    using                 is the load flow voltage, and the load current
                                                 U (ldf )Method.
                                          the Complete
      is set to zero Iload = 0.
      Figure
      Figure193.3
               shows  a 3-phasethe
                  illustrates    representation of a Y connected
                                    constant impedance       loadconstant impedance
                                                                   in Y- and        and Figure 20 shows the 3-
                                                                              D-configurations.
      phase representation of the D connected constant current model.

      Figure 19: 3-phase constant impedance model, in Y and D connection, used for short circuit
Figure 3.3: 3-phase constant impedance model, in Y- and D-connection, used by the Complete
     calculations using the Complete method.
Short-Circuit calculation method

    • Load Model: Impedance, Model 2
      General Load Model
      This model is the same as the Impedance, Model 1 model regarding the complete short-
      circuit calculation.

    • Load Model: Current Source
      For a Load Model selected as Current Source, the load current is calculated as follows:

                                                   Iload = I(ldf )                                           (19)

      where I(ldf ) is the load flow current, and the load admittance is set to zero Yload = 0.
      Figure 3.4 illustrates the constant current load model in Y- and D-configurations.
<!-- p.21 -->

        Figure 20: 3-phase constant current load, in Y and D connection, used load for short circuit
Figurecalculations
        3.4: 3-Phase   constant
                   utilising     current load,
                             the Complete      in Y- and D-connection, used by the Complete Short-
                                           method
Circuit method

        1.3 Harmonic Analysis
When the option Consider Load Transformer is selected for 3PH PH-E and 3PH-’YN’ loads, a
zero sequence     impedance can be defined for the load transformer which is take into account for
      In the type data of the general load model, the harmonic load model can be specified as either constant
the zero  sequence    system:
      impedance or current source. Figure 21 shows the selection of the harmonic load model type.
                                                        r0 + ȷ · x0
                                                 z0 =                                                           (20)
                                                          Strat

#### 3.2.1 Fault Contribution

The scalable and fixed fault contribution of a load can be entered via the load element’s Com-
plete Short-Circuit page. For consideration by the complete short-circuit method, the load is
modelled as shown in Figure 3.5.

        Figure 21: Selection of the load model type for harmonic analysis

        1.3.1 Passive Load
        Passive loads canYload                               Zshc’’
                          be represented as purely inductive or capacitive or aZshc’
                                                                                mixture of inductive and capacitive. Figure
                                              Iload
        22 shows the single-phase representation of a purely inductive and capacitive load.

                                                                    U(ldf)          U(ldf)

                 Figure 3.5: Load model used by the Complete Short-Circuit method

The following naming convention is used in Figure 3.5:

    • Y load: Load admittance for Load Model selected as Impedance
      G e n e r a Load
    • Iload:      l L o a dcurrent
                            M o d e l for Load Model selected as Current Source

    • Zshc”: Subtransient short-circuit contribution
    • Zshc′ : Transient short-circuit contribution
<!-- p.22 -->

    • U (ldf ): Load flow voltage

The short-circuit contributions of a load are calculated as:

    • Total subtransient short-circuit contribution
                                                       U ′′ − U (ldf )
                  Ishc′′ = U ′′ · Y load + Iload +                     (Load-oriented equation)   (21)
                                                           Zshc′′

      where U ′′ is the subtransient short-circuit voltage.
      The calculation of the subtransient short-circuit contribution impedance is as follows:
                                                                 1
                           Zshc′′ =      ′′
                                      Sk · |plini · scale · scalezone · scalelf | + Skssf ix
                                              Zshc′′                                              (22)
                     Im(Zshc′′ ) = p
                                        1 + (R/X)2
                     Re(Zshc′′ ) = R/X · Im(Zshc′′ )

      where:
         – Sk ′′ is the subtransient short-circuit level in MVA/MW (only maximum value (Skss)).
         – Skssf ix is the fixed subtransient short-circuit level in MVA (maximum value (Skssf ix)
           or minimum value (Skssf ixmin)).
         – R/X is the R to X” ratio (maximum value (rtox), minimum value (rtoxmin)).
         – plini is the active power operating point.
         – scale is the scaling factor scale0 of the load defined in ElmLod or result from the
           feeder scaling (if feeder scaling is enabled).
         – scalezone is the zone scaling factor defined in the Zone element (scalezone = 1 if the
           load is not assigned to a zone).
         – scalelf is the load scaling factor defined in Load Flow options.
      For maximum short-circuit current calculation the maximum values are used, for minimum
      short-circuit current calculation the corresponding minimum values.
      If load feeder scaling is enabled from the load, then the scaling is a result of the load flow
      calculation.
    • Total transient short-circuit contribution

                                                       U ′ − U (ldf )
                  Ishc′ = U ′ · Y load + Iload +                      (Load-oriented equation)    (23)
                                                           Zshc′

      where U ′ is the transient short-circuit voltage.
      The calculation of the transient short-circuit contribution impedance is as follows:
                                                                  1
                            Zshc′ =
                                      Sk ′ · |plini · scale · scalezone · scalelf | + Sksf ix
                                            Zshc′′
                      Re(Zshc′ ) = R/X · p            = Re(Zshc′′ )                               (24)
                                          1 + (R/X)2
                                   q
                      Im(Zshc′ ) = Zshc′ · Zshc′ − Re(Zshc′ ) · Re(Zshc′ )

      where:
         – Sk ′ is the transient short-circuit level in MVA/MW (only maximum value (Sksf ix)).
<!-- p.23 -->

         – Sksf ix is the fixed transient short-circuit level in MVA (maximum value (Sksf ix) or
           minimum value (Sksf ixmin)).
         – R/X is the R to X” ratio (maximum value (rtox), minimum value (rtoxmin)).
         – plini is the active power operating point.
         – scale is the scaling factor scale0 of the load defined in ElmLod or result from the
           feeder scaling (if feeder scaling is enabled).
         – scalezone is the zone scaling factor defined in the Zone element (scalezone = 1 if the
           load is not assigned to a zone).
         – scalelf is the load scaling factor defined in Load Flow options.

For maximum short-circuit current calculation the maximum values are used, for minimum short-
circuit current calculation the corresponding minimum values.

Both contributions are considered as rotating contributions.

For the X/R ratio (X/R ratio break) calculation, only the short-circuit contribution is considered
and the load impedance and load current are ignored.

Unbalanced Faults

The zero sequence impedance (Z 0 ) is assumed to be infinite (Z 0 = ∞), except when the load is
defined as 3PH PH-E or 3PH-’YN’ load and the option Consider Load Transformer is enabled.

For unbalanced faults, the negative sequence models is the same as for the positive sequence
subtransient impedance (Z 2 = Zshc′′ ).
<!-- p.24 -->

## 4 Harmonic Analysis

In the general load model type (i.e. the Type assigned to the load element), the harmonic load
model can be specified as either an impedance or a current source. Three different models are
available.

When the option Consider Load Transformer is selected for 3PH PH-E and 3PH-’YN’ loads, a
zero sequence impedance can be defined for the load transformer which is take into account for
the zero sequence system:
                                                            r0 + ȷ · x0
                                                    z0 =                                                                    (25)
                                                              Strat

### 4.1 Load Model: Impedance, Model 1

The Impedance, Model 1 load model is used in the harmonics calculation essentially as it is
used in the short-circuit calculation, as described in Section 3.2.

In harmonics analysis however, the Impedance, Model 1 load model offers the user the possi-
bility of representing passive loads as Inductive or capacitive or Mixed inductive and capacitive.
In the former case, R and L or C and G are calculated. In the latter case, the proportions of ca-
pacitive and inductive reactive power can be specified as a percentage. The active and reactive
power is then recalculated into an admittance. Depending on the value of this admittance, the
model will be more capacitive or more inductive.

Figure 4.1 shows the single-phase representations of an inductive and a capacitive load.

                                    Figure 22: Purely inductive/capacitive load models used for harmonic analysis
            Figure 4.1: Inductive and capacitive load models used for harmonic analysis
                                    The parameters R,L (G,C) are calculated from a preceding load-flow.

                                    Figure 23 shows the single-phase load model for mixed inductive/capacitive load models (e.g. cables), used
The parameters R,L or G,C are  calculated from a preceding load flow.
                          during harmonic analysis.

Figure 4.2 shows the single-phase load model for mixed inductive and capacitive load models
(e.g. cables), used for harmonics analysis.

                                    Figure 23: The single phase equivalent for mixed inductive/capacitive load model

                                    NOTE: Figure 22 and Figure 23 are single phase representations of the passive load. The 3-phase presentation is
DIgSILENT PowerFactory 2025,similar to that Reference
                              Technical     shown in Figure 6 and Figure 5, and with either Y or D connections.               20
General Load (ElmLod, TypLod)
                                    The inductive/capacitive portion of the load is specified by (7) and (8);

                                          Qc        QC            1
<!-- p.25 -->
                                        Figure 22: Purely inductive/capacitive load models used for harmonic analysis

                                        The parameters R,L (G,C) are calculated from a preceding load-flow.
4   Harmonic Analysis
                                        Figure 23 shows the single-phase load model for mixed inductive/capacitive load models (e.g. cables), used
                                        during harmonic analysis.

                                        Figure 23: The single phase equivalent for mixed inductive/capacitive load model
       Figure 4.2: Mixed inductive and capacitive load model used for harmonics analysis
                                        NOTE: Figure 22 and Figure 23 are single phase representations of the passive load. The 3-phase presentation is
                                        similar to that shown in Figure 6 and Figure 5, and with either Y or D connections.

For inductive loads the parameters  are calculated as:
                              The inductive/capacitive portion of the load is specified by (7) and (8);

                                                               1
                                             QZ
                                              c load Q
                                                     =C ! 1
                                                !      Y Q                                                                                   (7)
                                             Q QL QC load   L
                                                                                                                              (26)
                                                               1
                                                   L = Im(Z
                                                          QCload )/wn
                                                    R = Re(Z load )
                                                          y
                                  # C!                                                                                                       (8)
For capacitive loads the parameters nare %calculated
                                              QL "   as:
                                                   ##1 "
                                                         QC !
                                                    $ Im(Y
                                                  C=               load )/wn
                                                                                                                              (27)
                                                  R = 1/Re(Y load )
                                        General Load Model

For mixed inductive and capacitive loads the parameters are calculated as:

                                   Q = QL − QC
                                 QC       QC             1
                                      =           =
                                  Q     QL − QC      Q  L
                                                          −1
                                                     QC
                                            Im(Y load )
                                   C=
                                                  QL
                                        wn · (1 −    /100)
                                                  QC
                                                                                                                              (28)
                                                           1
                               Z load =
                                                                      QL
                                                                         /100
                                                                      QC
                                        Re(Y load ) − ıIm(Y load ) ·
                                                                        QL
                                                                     1−    /100
                                                                        QC
                                    L = Im(Z load )/wn
                                   R = Re(Z load )

where QC is the capacitive reactive power, QL is the inductive reactive power, and Q is the total
reactive power. ωn is the nominal frequency, C is the capacitance and y is the admittance.
The ratio QC /Q (parameter: qcq) or QL /QC (parameter: pgrd) in % can be entered in the load
type (TypLod, Power Quality/Harmonics page).

### 4.2 Load Model: Current Source

The Current Source load model is considered in the harmonics calculation as it is used in the
short-circuit calculation. See Section 3.2 for details.
<!-- p.26 -->

### 4.3 Load Model: Impedance, Model 2

The Impedance, Model 2 load model is illustrated in Figure 4.3 and is an extension of the
Impedance, Model 1 model. It takes into consideration the impedance of the load transformer
(if specified) on the Basic Data page of the load element dialogue, and also has user-definable
static and dynamic portions on the Harmonics page of the load type.

                                           C               L        Zshc’’

                                        C_lv                   R             U(init)

                    Figure 4.3: Equivalent circuit of Impedance, Model 2 model

The quantities in Figure 4.3 are calculated as follows:
                                          1
               R=                                                  (p.u. based on 1MVA)         (29)
                    P rp/100 · plini · scale · scalezone · scalelf
where P rp is the user-defined static portion of the load (in %), plini is the user-defined active
power of the load, scale is the load scaling factor, scalezone is the zone scaling factor and scalelf
is the load scaling factor (specified via the load flow command, on the Load/Generation Scaling
page).

The LV capacitance is calculated as follows:
                 pf c/100 · plini · scale · scalezone · scalelf + Bc lv
         Clv =                                                          (p.u. based on 1MVA)    (30)
                                       2π · f nom
where pf c is the power factor correction (in %), Bc lv is the user-defined additional LV capaci-
tance, and f nom is the fundamental frequency.

The capacitance is calculated as:
                                       Bc hv
                                C=              (p.u. based on 1MVA)                            (31)
                                     2π · f nom
where Bc hv is the user-defined HV capacitance.

If the option Consider Load Transformer on the Basic Data tab of the load element dialogue is
enabled, the inductance is calculated as follows:
                                      xt/100
                            L=                      (p.u. based on 1MVA)                        (32)
                                 Strat · 2π · f nom
where xt is the user-defined reactance of the load transformer and Strat is the user-defined
rated apparent power of the load transformer. If the option Consider Load Transformer is dis-
abled, the inductance is set to zero L = 0.

The load flow voltage is initialized as:

                                               U (init) = u(ldf )                               (33)
<!-- p.27 -->

For Impedance, Model 2, an additional current source is modelled at the fundamental frequency
(50Hz) to compensate the difference between the load flow current and the current calculated
considering the load transformer. Depending on the size of this transformer, this difference
between the two currents can be large.

This additional current infeed is calculated as follows:

                                       icomp = i(ldf ) − u · y1                                   (34)

where y1 is the admittance of the C ∥ (L − (C lv ∥ R)) part of the circuit shown in Figure 4.3.

### 4.4 Fault Contribution

The fault contribution is definable for harmonics analysis. It is considered in the harmonics
calculation as it is in the short-circuit calculation. The harmonic current is calculated comprised
of three components:

    • the load voltage and impedance,
    • the current injected by the current source,

    • the current based on the short-circuit impedance.

Refer to Section 3.2.1 for further details regarding the calculation of the fault contribution.

### 4.5 Harmonic Current Injections

Non-linear loads are described by their harmonic current spectrum. A requirement for modelling
current-injecting loads is to set the corresponding parameter on the harmonics page of the load
type dialogue to current source.

Harmonic current injections in PowerFactory are defined via the use of the Harmonic Sources
object. For balanced loads, only characteristic harmonics can be specified. Figure 4.4 shows
the specification of the harmonic spectrum in the Harmonic Sources dialogue, for Balanced,
Phase Correct sources. The current spectrum shown in Figure 4.4 is that of an ideal 6-pulse
rectifier.

The angles of harmonic currents are defined with reference to the fundamental frequency phase
angle (cosine reference). This way of entering phase angles allows the definition of the current
waveform to be independent from the power factor at fundamental frequency.
<!-- p.28 -->

         Figure 4.4: Specification of the harmonic current spectrum for balanced loads

In the case of unbalanced loads, the frequency, phase angle and magnitude of harmonic cur-
rents can be entered individually for each phase.

For Balanced, Phase Correct and Unbalanced, Phase Correct sources, the user can select
whether the current magnitudes are to be calculated referred to fundamental or rated current.

For phase correct sources, if the harmonic injections are to be calculated referred to fundamen-
tal current, the harmonic current magnitudes are defined as:
                                         |If | = kf · |If n |                                 (35)
where kf is the user-defined harmonic current injection and |If n | is the current magnitude at the
nominal frequency. The phase angles of the harmonic currents are defined as:
                                                      f
                                       φ(f ) = φ +       · φ1                                 (36)
                                                      fn
where φ1 is the phase angle of the fundamental current.

If the harmonic injections are to be calculated referred to rated current, the harmonic current
magnitudes are defined as:
                                        |If | = kf · |Irated |                                (37)
where kf is the user-defined harmonic current injection and |Irated | is the rated current. The
phase angles of the harmonic currents are defined as:
                                           φ(f ) = φ(ldf )                                    (38)
where φ(ldf ) is the bus voltage angle calculated by the load flow.

A source may instead be defined as an IEC 61000 harmonic source, according to the IEC
61000-3-6 standard. The input for this type of harmonic source allows odd- and even-order
harmonics, as well as non-integer order harmonics. For this type of harmonic source, whether
performing a balanced or an unbalanced load flow, harmonic injections at zero sequence orders
and non-integer orders are considered in the positive sequence.
<!-- p.29 -->

Note: All current magnitudes for IEC 61000 harmonic sources are calculated referred to rated
     current.

IEC harmonic injections are always calculated referred to rated current (never referred to funda-
mental current); hence the harmonic current magnitudes are defined in Equation 37. The phase
angles of the harmonic currents in the case of IEC harmonic injections are defined as:

                                           φ(f ) = φ(ldf ini)                               (39)

where φ(ldf ini) is the initial bus voltage angle calculated by the load flow.
<!-- p.30 -->

## 5 RMS Simulation

For RMS simulations, a three-phase load can be modelled as a pure static or dynamic load or
as a combination of static and dynamic loads (as illustrated in Figure 5.1). To the static load
group belong ohmic, inductive or capacitive loads, and to the dynamic load group belong motor
loads (especially induction motors).

                                   Figure 26: Diagram indicating the mixture of static and dynamic loads used for stability studies.
Figure 5.1: Representation of the mixture of static and dynamic loads used for stability studies
                            The background of the dynamic, voltage- and frequency dependent load model according to Figure 24 and Figure
                            25 is a motor-load in parallel to a static, non-linear load. The parameters of the block diagrams in Figure 24 and
                            Figure 25 can either be calculated from such a configuration, but they are usually identified from load
The current flowing in the complex    load is the sum of the currents flowing in the static and
                            measurements.
dynamic parts:
                                   The model according
                                                    i =toisFigure 24 is a small signal approximation of the model according to Figure 25.
                                                             + idyn
                                   Parameters with equal names correspond to each other.
                                                   is = Y load · u
                                                                                                                    (40)
                                                       (S dyn )∗
                                                idyn =
                                                          u∗

Two-phase, single-phase and DC loads are generally modelled as constant impedance (admit-
tance).

### 5.1 Static part of the load

The static part of the load is initialised from the load flow results:
                                                        lodst I(ldf )
                                            Y load =         ·                                                      (41)
                                                         100 U (ldf )

### 5.2 Dynamic part of the load

The dynamic part of the load can be represented by one of the following dynamic loads depen-
                            Figure 27: Model used to approximate the behaviour of the linear dynamic load.
dent on voltage and frequency:

    • Linear,
    • Nonlinear voltage, linear frequency,
    • Nonlinear and
    • Nonlinear, regulated

Note: The voltage dependency coefficients and exponents of the dynamic part of the load are
     the same as used in the load flow model. The load flow model does not differentiate be-
     tween static and dynamic part.
                           General Load Model
<!-- p.31 -->

#### 5.2.1 Dynamic models

The frequency dependency is enabled in all models if the frequency dependence parameters
kpf and kqf are non-zero.

The structure of the Nonlinear, regulated load model cannot be further modified. However, the
voltage and frequency dependency of the other loads can be additionally modified depending if
the time constants are zero or not. If the following voltage dependence coefficients (calculated
from input parameters) are zero or not has also influence on the other loads:

                        kput = aP · e aP + bP · e bP + (1 − aP − bP ) · e cP
                                                                                             (42)
                        kqut = aQ · e aQ + bQ · e bQ + (1 − aQ − bQ) · e cQ

5.2.1.1    Linear voltage and linear frequency dependence model

The dynamic linear load model is represented by the block diagram shown in Figure 5.2 where
∆f = fe − 1 = Fe /Fnom − 1, ∆u = |u| − |uini |, |u| is the absolute value of the connected voltage
and |uini | is the absolute value of the initial voltage. This model is based on [1].

          Figure 5.2: Model used to approximate the behaviour of the linear dynamic load

From the model structure it can be seen that the effects of the voltage and frequency linear
dependence are summed and then multiplied by the initial load values.

If the frequency and voltage dependency disabled, the model becomes a constant power model.
<!-- p.32 -->

The frequency dependency is enabled if the factors kpf and/or kqf are not zero. The first-
order lead-lag (PD-T1) block is used if all time constants used in the block are not zero. If the
frequency time constant is zero, the lead-lag block becomes a first-order delay (PT1) block. If
the dynamic load time constant t1 is zero, the lead-lag block becomes a gain.

The voltage dependency is enabled if the factors kput and/or kqut are not zero. The first-order
lead-lag (PD-T1) block is used if the time constants used in the block are not zero. If the voltage
time constant is zero, the lead-lag block becomes a first-order delay (PT1) block. If the dynamic
load time constant t1 is zero, the lead-lag block becomes a gain.

In [1], the transfer functions parameters are estimated based on measured data. The delay time
constant is very small and is calculated using the slip and the acceleration time constant of a
machine as t1 = slip/100 · Tag (t1 = 0.1s for a machine with Tag = 5s and slip = 2%). The
identified parameters in [1] are as follows: (kpf + s · tpf )/(1 + s · t1 ) = (1.19 + s)/(1 + s · 0.1),
(kqf + s · tqf )/(1 + s · t1 ) = −(1.82 + s · 1.59)/(1 + s · 0.1), (kput + s · tpu )/(1 + s · t1 ) = (1.17 + s ·
0.14)/(1 + s · 0.1) and (kqut + s · tqu )/(1 + s · t1 ) = (1.92 + s · 0.18)/(1 + s · 0.1).

5.2.1.2   Nonlinear voltage and linear frequency dependance model

This dynamic load model is represented by the block diagram shown in Figure 5.3 where ∆f =
fe − 1 = Fe /Fnom − 1, ∆u = |u| − |uini |, |u| is the absolute value of the connected voltage and
|uini | is the absolute value of the initially connected voltage.

      Figure 5.3: Model used to approximate the behaviour of the non-linear dynamic load
<!-- p.33 -->

The model has a nonlinear voltage and a linear frequency dependence. Therefore, it is valid for
deviations close to nominal frequency.

The frequency dependency is enabled if the factors kpf and/or kqf are not zero. The first-
order lead-lag (PD-T1) block is used if all time constants used in the block are not zero. If the
frequency time constant is zero, the lead-lag block becomes a first-order delay (PT1) block. If
the dynamic load time constant t1 is zero, the lead-lag block becomes a gain.

The voltage dependency is enabled if the factors kput and/or kqut are not zero. The first-order
lead-lag (PD-T1) block is used if the time constants used in the block are not zero. If the voltage
time constant is zero, the lead-lag block becomes a first-order delay (PT1) block. If the dynamic
load time constant t1 is zero, the lead-lag block becomes a gain (having a value of 1). In this
case, the voltage dependency gets the same form (using three polynomial terms) as in Equation
44.

By putting all the time constants of the model to zero, e aP = e aQ = 2, e bP = e bQ = 1 and
e cP = e cQ = 0, we get a model that has exponential voltage dependency (ZIP) and frequency
dependency:
                           "              2                      #
                                     |u|                |u|
                  Pd = P0 · aP ·               + bP ·          + cP · (1 + kpf · ∆f )
                                   |uini |            |uini |
                           "               2                     #                     (43)
                                      |u|                |u|
                  Qd = Q0 · aQ ·               + bQ ·          + cQ · (1 + kqf · ∆f )
                                    |uini |            |uini |

5.2.1.3   Nonlinear voltage and nonlinear frequency model

The dynamic nonlinear voltage and nonlinear frequency load model is represented by the block
diagram shown in Figure 5.4.
<!-- p.34 -->

     Figure 5.4: Model used to approximate the behaviour of the non-linear dynamic load

The difference to the Nonlinear voltage and linear frequency dependance model is that this
model has also an exponential frequency dependency (the coefficients are now used as expo-
nents on the frequency).

By putting all the time constants and the voltage dependence coefficients aP , bP , aQ and bQ to
zero we get a model that has exponential voltage and exponential frequency dependency:
                                                  e cP  kpf
                                             |u|            fe
                                Pd = P0 ·                ·
                                           |uini |          1
                                                   e cQ  kqf                           (44)
                                              |u|           fe
                                Qd = Q0 ·                 ·
                                            |uini |          1

5.2.1.4   Nonlinear, regulated model

The dynamic, nonlinear regulated load model is represented by the block diagram is presented
in Figure 5.5 where fe = Fe /Fnom and |u| is the absolute value of the connected voltage.
<!-- p.35 -->

        Figure 5.5: Model used to approximate the behaviour of the non-linear dynamic load

This Nonlinear, regulated model without explicitly modelled transformer with tap changer can be
used to represent a LV tap changer effect on the HV side of the load. The parameter t1 in this
model represents the transformer dynamics time constant.

The following equation describes the model:
                                                    2  kpf
                                               |u|         fe
                               Pdyn = P0 ·              ·
                                             |udel |       1
                                                     2  kqf                              (45)
                                                |u|        fe
                              Qdyn = Q0 ·                ·
                                              |udel |       1
where the output of the first order delay block is limited to the minimum umin and maximum
umax defined voltage limits.

#### 5.2.2 Voltage range of the models

The behaviour of the dynamic models is different when the voltage gets outside the defined
range between umin and umax (parameters udmin and udmax) and so short-circuits and other
voltage collapses can be withstood.

The Nonlinear, regulated model has a quadratic voltage dependency where the delayed voltage
is limited within a voltage range. During a voltage collapse (for example due to a short circuit),
the quadratic term regulates the load so that there is also a strong reduction of the load which
then rises with the time constant t1 until the denominator voltage hits the lower limit udmin.
During the rest of the short-circuit duration, the power remains constant.

For the other dynamic models, the voltage dependency can be freely defined and therefore an
additional multiplier is defined so that the load can be adjusted when the voltage is not in the
defined range. The power is then adjusted according to the following equations:
                                          Pdyn = k · Pd
                                                                                             (46)
                                          Qdyn = k · Qd
<!-- p.36 -->

where:
                           
                           
                                       1                      umin < |u| < umax
                           
                           
                           
                                           2
                                     2 · |u|
                           
                           
                                                                      umin
                           
                                                              |u| <
                                      u2min                             2
                           
                           
                           
                      k=                                                                     (47)
                                                 2
                                       |u| − umin              umin
                           
                           
                               −   ·                                ≤ |u| ≤ umin
                           
                           
                            1   2
                           
                           
                           
                                         umin                  2
                           
                           
                           
                                                2
                               1 + (|u| − umax )               |u| ≥ umax
                           

This adjustment can be seen in Figure 5.6.

                                   Figure 5.6: Power adjustment

### 5.3 Consider load transformer option

When the option Consider Load Transformer is selected for 3PH PH-E and 3PH-’YN’ loads, a
zero sequence impedance can be defined for the load transformer which is taken into account
for the zero sequence system:
                                                   r0 + ı x0
                                            z0 =                                             (48)
                                                     Strat

### 5.4 Load Events

A value pertaining to a load can be changed throughout the course of an RMS or EMT simulation
via the use of load events. The user must specify a load element, and also a point in time in the
simulation for the event to occur. The value of the load can then be altered using the load event.
There are different ways to change the power of the selected load/s:

    • Step
      Changes the current value of the power (positive or negative) by the given value (in % of
      the nominal power of the load) at the time of the event;
<!-- p.37 -->

    • Ramp
      Changes the current value of the power by the given value (in % of the nominal power of
      the load), over the time specified by the Ramp Duration (in seconds). The load ramping
      starts at the time of the event.

In order for a load-ramp event to be simulated, the Allow Load-Ramp Event option in the load
element dialogue on the RMS-Simulation tab must be enabled. If only load-step events are to
be simulated, the Allow Load-Ramp Event option does not need to be enabled. Load events
must be defined using the Load Event object.

### 5.5 Use of External Signals

The signal inputs Pext and Qext of the load element can be used to change the load during
dynamic simulation. For 100% static loads, a PowerFactory measurement file can be used to
directly control the active and reactive power consumption of the load. However, if the load con-
sists of a dynamic and a static part, only the dynamic part can be controlled by external signals.
In this case, the static part remains at its initial value (and voltage dependent deviations).

For load types defined as 3-phase and as being 100% Dynamic (RMS-Simulation page of the
load type), the input signals correspond to the active and reactive power. For load types with
settings different to these, the input signals may correspond to another variable: for example,
for load types defined as single-phase, the signals Pext and Qext correspond to the admittance.

The single-phase, two-phase and DC-loads are constant impedance load models. No input or
output variables exist.

#### 5.5.1 Inputs/Outputs/State Variables of the Dynamic Model

                            Table 5.1: Input Definition of the RMS-Model

        Input Signal     Symbol     Description                                          Unit
        Pext                        Active Power Input                                   MW
        Qext                        Reactive Power Input                                 Mvar
        fref                        Reference frequency (automatically assigned)         p.u.

                       Table 5.2: State Variables Definition of the RMS-Model

         Parameter       Symbol     Description                                         Unit
         xu                         Delayed ∆u (delay with t1) or |udel | in the non-   p.u.
                                    linear regulated model
         xf                         Delayed ∆f (delay with t1), not available in        p.u.
                                    the nonlinear regulated model
         cosphiu                    Cosine of voltage angle
         sinphiu                    Sine of voltage angle
<!-- p.38 -->

## 6 EMT Simulation

The load model can be selected as Inductive or capacitive or as Mixed inductive and capacitive.
If the latter is selected, the user can also specify the ratio of capacitive/inductive reactive power
as a percentage. From this data, the resistance, inductance and capacitance for the load are
calculated.

Depending if the option Variable resistance, inductance and capacitance via input signals is
selected or not, the load can be modelled as a passive load or the resistances, inductances and
capacitances per phase can be controlled via external signals.

For the passive load the following equations are used for Y connection:
                                                           diLa
                                     ua = Rr · iLa + La ·
                                                            dt
                                                          diLb
                                     ub = Rs · iLb + Lb ·
                                                            dt
                                                          diLc
                                     uc = Rt · iLc + Lc ·
                                                           dt                                   (49)
                                                      dua
                                     ia = iLa + Ca ·
                                                       dt
                                                     dub
                                     ib = iLb + Cb ·
                                                      dt
                                                     duc
                                     ic = iLc + Cc ·
                                                      dt

For the passive load the following equations are used for D connection:
                                            diL ab
               ua − ub = Ra · iLab + La ·
                                              dt
                                           diL bc
               ub − uc = Rb · iLbc + Lb ·
                                             dt
                                           diL ca
               uc − ua = Rc · iLca + Lc ·
                                             dt
                                                                                                (50)
                                                                            
                                        dua      dub                  duc   dua
                    ia = iLab + Ca ·          −       − iLca + Cc ·       −
                                         dt       dt                   dt    dt
                                                                            
                                        dub     duc                   dua   dub
                     ib = iLbc + Cb ·        −        − iLab + Ca ·       −
                                         dt      dt                    dt    dt
                                                                            
                                        duc      dua                  dub   duc
                     ic = iLca + Cc ·        −        − iLbc + Cb ·       −
                                         dt       dt                   dt    dt

The resistances, inductances and capacitances used above are internal calculation parameters
of the model. See chapter 4.1.

If the option Variable resistance, inductance and capacitance via input signals is used, the
signals Rin A, Rin B, Rin C, Lin A, Lin B, Lin C, Cin A, Cin B and Cin C for controlling the
load are used. The equations for this model are similar to the model previously described
with the difference that there is an additional term due to the derivative of the inductance and
                           diL                         dL                            du
capacitance: for every L ·      there is an additional    · iL term and for each C ·    there is an
                            dt                         dt                            dt
           dC
additional      · u term.
            dt

Note: The use of negative active power in EMT simulations leads to unstable behaviour, since
     negative P is interpreted as negative resistance.
<!-- p.39 -->

### 6.1 Input Variables of the Dynamic Model

## References

Table 6.1: Input Definition of the EMT-Model (option Variable resistance, inductance and capac-
itance via input signals enabled)

                 Input Signal   Symbol    Description                    Unit
                 Rin A                    Resistance input, phase A      Ohm
                 Rin B                    Resistance input, phase B      Ohm
                 Rin C                    Resistance input, phase C      Ohm
                 Lin A                    Inductance input, phase A      mH
                 Lin B                    Inductance input, phase B      mH
                 Lin C                    Inductance input, phase C      mH
                 Cin A                    Capacitance input, phase A     µF
                 Cin B                    Capacitance input, phase B     µF
                 Cin C                    Capacitance input, phase C     µF
