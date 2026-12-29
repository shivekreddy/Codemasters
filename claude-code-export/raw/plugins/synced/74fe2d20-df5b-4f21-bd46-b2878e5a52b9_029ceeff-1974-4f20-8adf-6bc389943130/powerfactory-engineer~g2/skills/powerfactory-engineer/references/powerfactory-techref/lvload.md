# PowerFactory 2025 Technical Reference: Low-Voltage Load and Partial LV-Load (ElmLodlv, ElmLodlvp)

Source: `TechRef_LVLoad.pdf`, DIgSILENT PowerFactory 2025, 32 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Load Flow Analysis (p.5)
  - 2.1 Partial Loads (p.6)
  - 2.2 Local Controller: Const. Q (p.7)
  - 2.3 Local Controller: Q(P)-Characteristic (p.8)
  - 2.4 Local Controller: Q(V)-Characteristic (p.8)
  - 2.5 Voltage dependency (p.8)
  - 2.6 Balanced Load-Flow (p.10)
  - 2.7 Unbalanced Load-Flow (p.10)
    - 2.7.1 3-phase loads (3PH PH-E, 3PH-'YN') (p.10)
    - 2.7.2 2-Phase Loads (2PH-'YN') (p.11)
    - 2.7.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E) (p.12)
  - 2.8 Input Signals (p.13)
    - 2.8.1 3-phase Load (p.13)
    - 2.8.2 2-phase Load (p.15)
    - 2.8.3 1-phase Load (p.15)
  - 2.9 Low Voltage Analysis in Load Flow Command (p.15)
    - 2.9.1 Low-Voltage Load Elements without Partial Loads (p.16)
    - 2.9.2 Low-Voltage Load Elements with a Type Assigned (p.16)
    - 2.9.3 Low-Voltage Load Elements with no Type Assigned (p.18)
    - 2.9.4 Low-Voltage Load Elements with E, cos(phi) mode (p.19)
    - 2.9.5 Fixed Power Scale Factor (p.20)
    - 2.9.6 Voltage Drop Analysis (p.21)
- 3 Short-Circuit Analysis (p.21)
- 4 Harmonic Analysis (p.22)
- 5 RMS Simulation (p.22)
- 6 EMT Simulation (p.23)
- 7 Reliability (p.23)
- 8 Parameters Definition (p.25)
  - 8.1 Low-Voltage Load Element (p.25)
  - 8.2 Partial LV-Load Element (p.28)
  - 8.3 Low-Voltage Load Type (p.30)

---
<!-- p.5 -->

## 1 General Description

The focus of load flow calculations in low-voltage systems is usually to determine maximum
branch currents as well as maximum voltage drop. In low-voltage systems the R/X ratio is
considerably greater than 1. The voltage drop therefore depends mainly on the active power
flow. Reactive power flow in low-voltage systems is of less interest.

The modelling of loads, as for distribution systems, represents a major challenge. In addition
to the time dependency, a stochastic component is introduced in low-voltage systems which is
usually expressed in the form of a coincidence factor. This takes into consideration that for two
connections it is highly unlikely that both will draw maximum load at the same time. With three
connections this is even more unlikely. Therefore, the maximum load current depends on the
number of connections supplied by a cable.

PowerFactory provides a special low-voltage load model which is defined by the number of
connections supplied. In addition, the load is assigned to a ‘load category’. For each cate-
gory, the maximum load of the connection and the coincidence factor are defined for an infinite
number of connections (hence the relationship between average and maximum load).

Considering the stochastic independent component of low-voltage loads, the maximum load
(dependent on the number of connections) can be described by:

                                       Smax (n) = n · g(n) · Smax (1)                         (1)

where

    • n is the number of connections
    • g(n) is the maximum coincidence

If a Gaussian (normal) distribution is assumed for the coincidence, then the coincidence function
is:

                                                            1 − g∞
                                           g(n) = g∞ +        √                               (2)
                                                                n

This function depends solely on the coincidence of an infinite number of connections.

For the calculation of maximum branch utilization as well as maximum voltage drop, Power-
Factory uses a probabilistic load flow calculation, which is able to calculate both maximum
and average currents as well as average losses. This probabilistic load flow calculation can
be applied to any system topology, including meshed low-voltage systems. Not only can the
low-voltage loads be attached to network nodes, but also arbitrarily to line sections, thereby
reducing clutter in the single line diagram.

## 2 Load Flow Analysis

Low-voltage loads and partial LV-loads (ElmLodlv and ElmLodvp, respectively) are modelled in
PowerFactory with fixed and variable (stochastic) components. The parameters which define
these fixed and variable components are set in both the load flow command dialog (i.e. globally),
and in the load types’ dialogs (i.e. locally).
<!-- p.6 -->

The selection of the phase technology (3-phase, 2-phase, etc) is made via the Basic Data page
of the low-voltage load element. The following phase technologies are supported:

    • 3PH PH-E
    • 3PH-’YN’

    • 2PH-’YN’
    • 1PH PH-PH
    • 1PH PH-N
    • 1PH PH-E

For load flow analysis, the data for the fixed portion of the load can be input according to one of
four modes. These modes are available for selection on the Basic Data page of the low-voltage
load (or partial LV-load) element dialog in the Load Type frame, and are the following:

    • S,cos(phi): Enter apparent power and power factor
    • P,cos(phi): Enter active power and power factor
    • U,I,cos(phi): Enter voltage, current and power factor

    • E,cos(phi): Enter yearly energy consumption, power factor, and consumption profile

For three-phase loads and 2PH-’YN’ loads, the fixed load component can also be defined as
unbalanced, by specifying the load data for each phase.

### 2.1 Partial Loads

The partial LV-load differs from the low-voltage load in that it is used to model line loads. This
kind of load can only be defined inside PowerFactory line elements (ElmLne) by clicking on
the Line Loads button on the Load Flow page, or within low-voltage load elements (ElmLodlv )
by clicking on the Add. Loads button on the Basic Data page. The partial LV-load has no
calculation results of its own and cannot be selected from the drawing toolbar, but is instead
automatically displayed on the single line graphic (as illustrated in Figure 2.1) after it has been
created.

A line load with total apparent power Stot defined at a position lnepos (in %) over a line is
considered in PowerFactory by splitting the load in two parts. The first part is connected at the
beginning of the line with apparent power Stot · (100 − lnepos). The second part is connected at
the end of the line with apparent power Stot · lnepos.
<!-- p.7 -->

                Figure 2.1: Partial LV-loads in single line diagram (indicated in red)

The following phase technologies are supported:

    • 3PH PH-E
    • 1PH PH-PH
    • 1PH PH-N
    • 1PH PH-E

Unbalanced load definition on a per-phase basis is supported for three-phase loads.

The Fixed Load frame is used to define the non-stochastic component of the load that is not sub-
ject to coincidence factors. Conversely, the Variable Load frame is used to define the stochastic
component of the load that is subject to coincidence factors.

The low-voltage load element and the partial LV-load element may optionally have a low-voltage
load type assigned. The following inputs are defined on Basic Data page: Maximum Load per
Customer (in kVA), Power Factor of the load, and Coincidence Factor (ginf), g∞ , as used in (1).

There are two different representations of the low-voltage load used by the load flow calculation:

    • model for balanced load-flow analysis
    • model for unbalanced load-flow analysis

These are described in Sections 2.6 and 2.7.

### 2.2 Local Controller: Const. Q

When the local controller is configured as Const. Q, the dispatched reactive power is kept
constant and dependents on the entered values or on the connect.
<!-- p.8 -->

### 2.3 Local Controller: Q(P)-Characteristic

There is the possibility to select a Q(P)-Curve (IntQpcurve) in the operational library of the
project or in a customer library to defined the dependency of the reactive power of the active
power.

Further details regarding using Q(P)-Curve object (IntQpcurve), see Technical Reference of the
Q(P)-Curve.

Note: it is recommend to define the Q(P)-Curve when used for a load as load oriented orienta-
tion.

If the curve is defined in p.u. the rated power (Strat) must be defined to convert the p.u. values
into kvar and kW values.

In case of the feeder load scaling is enabled, the active power is still adapted and the reactive
power follows according to the definition of the Q(P)-Curve. Also the voltage dependency is
considered, but only for the active power.

### 2.4 Local Controller: Q(V)-Characteristic

The reactive power could also dependent on the voltage. For that a Q(V)-Curve (IntQvcurve)
can be selected in the operational library of the project or in a customer library.

Further details regarding using Q(V)-Curve object (IntQvcurve), see Technical Reference of the
Q(V)-Curve.

Note: The Q(V)-Curve can be configured as generator or load oriented droop direction. In case
of the curve is defined in generation orient direction, the droop is rotated and in addition the
reactive power limits of the curve Qmin and Qmax .

The Q(V)-Curve can be

    • Horizontally shifted, when defined with voltage deadband by changing the Q reference
      parameter q0qvref in p.u. or Q0qvref in kvar, depending on the definition of the Q(V)-
      Curve)
    • Vertically shifted, when it is defined without voltage deadband by changing the reference
      voltage parameter (u0qvref ) in p.u..

Both parameters can be optional defined as scenario operational data (Scenario Configuration).

If the curve is defined in p.u. the rated power (Strat) in kVA must be entered.

In case of the feeder load scaling is enabled, the active power is still adapted and the reactive
power follows according to the definition of the Q(V)-Curve. Also the voltage dependency is
considered, but only for the active power.

### 2.5 Voltage dependency

On the Load Flow page in the low-voltage load type, it is possible to specify the voltage depen-
dency of low-voltage and partial low-voltage loads.
<!-- p.9 -->

Note: This dependency is only taken into account if the flag Consider Voltage Dependency of
     Loads in the Load Flow Calculation command dialog is selected.

Voltage dependency of low-voltage loads can be specified as Composite (ZIP) model or expo-
nent model.

For the Composite (ZIP) model, coefficient aP specifies the part of total active power load which
is constant power, coefficient bP specifies the part of total active power load which is constant
current and coefficient cP = 1 − aP − bP specifies the part of total active power load which is
constant impedance. For the Composite (ZIP) the voltage dependency of loads is given in (3)
and (4). The subscript ’0’ indicates the Operating Point values as defined on the Load Flow
page of the load element dialog.

                                                                                  2 !
                                                          u                     u
                               P = P0     aP + bP ·                + cP ·                         (3)
                                                          u0                    u0

                                                                                  2 !
                                                          u                     u
                              Q = Q0      aQ + bQ ·                + cQ ·                         (4)
                                                          u0                    u0

where u is the busbar voltage in p.u..
If the local controller setting is Q(P)- or Q(V)-Characteristic and the load is a 3-phase load, the
positive sequence voltage is used (u = |u1|) for the voltage dependence of the active power.
There is no voltage dependence (see equation (4) and (6)) on the reactive power if the Q(P)- or
Q(V)-Characteristic is used.

For the Exponent model, coefficients eP and eQ specify the voltage dependency of the load
according to (5) and (6):

                                                                  eP
                                                              u
                                             P = P0 ·                                             (5)
                                                              u0

                                                                  eQ
                                                              u
                                             Q = Q0 ·                                             (6)
                                                              u0

If the flag Consider Voltage Dependency of Loads in the Load Flow Calculation command dialog
is not selected, a low-voltage load or a partial low-voltage load are always considered to be
constant power loads in a load flow calculation.

Note: In PowerFactory versions before 2018, the partial low-voltage load (line load) was con-
     sidered as a constant current load if the flag Consider Voltage Dependency of Loads in
     the Load Flow Calculation command dialog was not selected. To achieve the same load
     flow results as in previous versions when the flag Consider Voltage Dependency of Loads
     was not selected, the following steps are necessary:

          • select the flag Consider Voltage Dependency of Loads in the Load Flow Calculation
            command dialog
          • assign a low-voltage load type to the partial low-voltage loads (line loads) with voltage
            dependency specified as constant current
          • specify the voltage dependency of all other loads in the system as constant power
<!-- p.10 -->

        The above steps are necessary starting from PowerFactory 2018 to achieve compatibility
        with previous versions.

### 2.6 Balanced Load-Flow

All load elements whose Technology is specified as 2-phase or 1-phase are ignored when a
balanced load flow is performed.

All three-phase load elements for which unbalanced per-phase load data has been defined, are
considered assuming that the total defined power is split equally in the three-phases.

Please refer to Section 2.9 for a description of how the fixed and variable components of the
load are taken into consideration.

For 3-phase loads and 1-phase loads (1PH PH-N or 1PH PH-E), a local controller can be defined
to configure a Q(P) or Q(V) Characteristic.

### 2.7 Unbalanced Load-Flow

When performing an unbalanced load flow (with a complete ABC-network representation), net-
work unbalances resulting from either unbalanced loads or unbalanced branch elements can
be considered.

As mentioned earlier, the low-voltage load and the partial the low-voltage load have their Tech-
nology specified on the Basic Data page of the element. Below are the diagrammatic represen-
tations of the various phase technology configurations.

See Section 2.9 for a description of how the fixed and variable components of the load are taken
into consideration.

#### 2.7.1 3-phase loads (3PH PH-E, 3PH-'YN')

The actual load per phase is entered on the Load Flow page of the load element dialog. The
user has the following choices:

    • Balanced load, only specifying the sum of all phases. In this case, it is assumed that the
      load is shared equally amongst the phases;
    • Unbalanced load, specifying the load on a per-phase basis

These configurations are illustrated in Figure 2.2 and Figure 2.3.
<!-- p.11 -->

                       Figure 2.2: 3-phase, Technology 3PH PH-E load model

                       Figure 2.3: 3-phase, Technology 3PH ’YN’ load model

If a Q(P)- or Q(V)-Characteristic is used, the 3-phase load is models as pure positive sequence
load, the negative and zero sequence current is forced to be zero. In case when the load has a
neutral wire, also the neutral wire current is forced to be zero.

#### 2.7.2 2-Phase Loads (2PH-'YN')

This load type can be used for modelling loads in two-phase or bi-phase systems as shown in
Figure 2.4.

The user has the following choices:

    • Balanced load, only specifying the sum of the two phases. In this case, it is assumed that
      the load is shared equally amongst the phases;

    • Unbalanced load, specifying the load on a per-phase basis
<!-- p.12 -->

                       Figure 2.4: 2-phase, Technology 2PH-’YN’ load model

#### 2.7.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E)

The 1PH PH-PH load model can be used for representing single-phase loads connected be-
tween two phases (see Figure 2.5).

                      Figure 2.5: 1-phase, Technology 1PH PH-PH load model

The 1PH PH-N load model can be used for a load connected between one phase and the neutral
phase (see Figure 2.6).

                       Figure 2.6: 1-phase, Technology 1PH PH-N load model

The 1PH PH-E load model can be used for a load connected between one phase and earth
(see Figure 2.7).
<!-- p.13 -->

                       Figure 2.7: 1-phase, Technology 1PH PH-E load model

If a Q(P)- or Q(V)-Characteristic is used (is only supported for 1PH PH-E and 1PH PH-N model),
the determined reactive power of the characteristic Q = f (P ) or Q = f (v) is when the reactive
power for the corresponding phase. The voltage v is the corresponding phase-earth or phase-
neutral voltage.

### 2.8 Input Signals

A load can be connected to a QDSL model in order to control its active and reactive power
during load flow calculations.

#### 2.8.1 3-phase Load

##### Balanced Load Flow

Balanced Load Flow For balanced load flow the input signals are pini set, qini set, scale and
scalephi. The output power P0 and Q0 are then calculated as following:

    • When feeder load scaling is enabled:

                                  P0 = pini set · scale · scalelf · scalezone
                                                                                              (7)
                                 Q0 = qini set · scalephi · scalelf · scalezone

        where scale and scalephi are determined by the feeder scaling.
    • When feeder load scaling is not enabled, first p0 and q0 are calculated according to:

                                    p0 = pini set · scale · scalelf · scalezone
                                                                                              (8)
                                    q0 = qini set · scale · scalelf · scalezone

        where scale is an input signal (initialized to scale0 from the element if not connected).
        Finally, P0 and Q0 are calculated depending if the scalephi input is connected or not:
          – scalephi input is connected:
                                                q
                                            P0 = p20 + q02 · cos(scalephi)
                                                q                                             (9)
                                            Q0 = p20 + q02 · sin(scalephi)
<!-- p.14 -->

##### Unbalanced Load Flow

         – scalephi input is not connected:
                                                            P0 = p0
                                                                                                 (10)
                                                            Q0 = q0

Unbalanced Load Flow For unbalanced load flow, the input signals to be used depend on
definition of the load as Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (7) - (10).

If the load is defined as Unbalanced the user can control the phase-wise power through the
input signals prini set, qrini set, psini set, qsini set, ptini set, qtini set, scale, scaler, scales,
scalet and scalephi.

Th phase-wise output power P0r , Q0r , P0s , Q0s ,P0t , Q0t are calculated as follows:

    • When feeder load scaling is enabled:
                                 P0r = prini set · scale · scalelf · scalezone
                                 P0s = psini set · scale · scalelf · scalezone
                                 P0t = ptini set · scale · scalelf · scalezone
                                                                                                 (11)
                                Q0r = qrini set · scalephi · scalelf · scalezone
                                Q0s = qsini set · scalephi · scalelf · scalezone
                                 Q0t = qtini set · scalephi · scalelf · scalezone

      where scale and scalephi are determined by the feeder scaling.
    • When feeder load scaling is not enabled, first p0r , q0r , p0s , q0s , p0t , q0t are calculated
      according to:
                              p0r = prini set · scale · scaler · scalelf · scalezone
                              p0s = psini set · scale · scales · scalelf · scalezone
                              p0t = ptini set · scale · scalet · scalelf · scalezone
                                                                                                 (12)
                              q0r = qrini set · scale · scaler · scalelf · scalezone
                              q0s = qsini set · scale · scales · scalelf · scalezone
                              q0t = qtini set · scale · scalet · scalelf · scalezone

      where scale, scaler, scales and scalet are input signal (scale is initialized to scale0 from
      the element if not connected. scaler, scales and scalet are initialized to 1). Finally, P0r ,
      Q0r , P0s , Q0s ,P0t , Q0t are calculated depending if the scalephi input is connected or not:
         – scalephi input is connected:
                                               q
                                           P0r =p20r + q0r
                                                        2 · cos(scalephi)
                                               q
                                          P0s = p20s + q0s
                                                        2 · cos(scalephi)
                                               q
                                          P0t = p20t + q0t
                                                        2 · cos(scalephi)
                                               q                                                 (13)
                                          Q0r = p20r + q0r
                                                        2 · sin(scalephi)
                                               q
                                          Q0s = p20s + q0s
                                                        2 · sin(scalephi)
                                               q
                                          Q0t = p20t + q0t
                                                        2 · sin(scalephi)
<!-- p.15 -->

         – scalephi input is not connected:

                                                        P0r = p0r
                                                        P0s = p0s
                                                        P0t = p0t
                                                                                              (14)
                                                        Q0r = q0r
                                                        Q0s = q0s
                                                        Q0t = q0t

#### 2.8.2 2-phase Load

The input signals to be used depend on definition of the load as Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (7) - (10).

If the load is defined as Unbalanced the user can control the phase-wise power through the input
signals prini set, qrini set, psini set, qsini set, scale, scaler, scales and scalephi according to
equations (11) - (14), where only the equations for the first two phases are considered.

#### 2.8.3 1-phase Load

The power can be controlled through the input pini set, qini set, scale and scalephi according
to equations (7) - (10).

### 2.9 Low Voltage Analysis in Load Flow Command

PowerFactory’s load flow command dialog offers two options for low-voltage analysis in addi-
tion to a dedicated dialog page. These are now described in detail.

The two options are available on the Basic Data page of the load flow command dialog in the
Load Options frame. The first of these options, Consider Coincidence of Low-Voltage Loads,
calculates a ‘low-voltage load flow’, where load coincidence factors are considered (for ElmLodlv
and ElmLodlvp objects), so as to produce maximum branch currents and maximum voltage
drops. Since coincidence factors are used, the result of this kind of low-voltage analysis will
not obey Kirchhoff’s current law. After the load flow has been successfully executed, maximum
currents (Imax), maximum voltage drops (dumax) and minimum voltages (umin, Umin) are
displayed on the single line diagram for every branch element and every busbar. The usual
currents and voltages calculated represent average values of voltages and currents. Losses are
calculated based on average values, and maximum circuit loading is calculated using maximum
currents.

The second of these options, Scaling Factor for Night Storage Heaters, is also available in the
Load Options frame, is the factor by which the night storage heater power (as defined in low-
voltage load elements) is multiplied for all low-voltage loads.

The load flow command in PowerFactory also has a Low Voltage Analysis page which allows
the user to define settings for the analysis of low-voltage systems. It should be noted that the
settings on this page are used if there is no type defined in the load element (ElmLodlv or
ElmLodlvp). Sections 2.9.2 and 2.9.3 describe the calculation of all relevant parameters.
<!-- p.16 -->

The Definition of Fixed Load per Customer frame, allows the input of the Fixed Load which is
the non-stochastic component of the load that is not subject to coincidence factors. The active
and reactive power (calculated from the Fixed Load and Power Factor defined in the fields in
the Load Flow page) are multiplied by the number of customers (defined in the load elements
themselves), and are added to the fixed load defined for each low voltage load (ElmLodlv or
ElmLodlvp).

The Definition of Variable Load per Customer frame allows the definition of the variable com-
ponent of low-voltage loads using the parameters available (average power, max. power per
customer, power factor of variable part, and coincidence factor), or by specifically defining LV-
load types for the target loads.

#### 2.9.1 Low-Voltage Load Elements without Partial Loads

As stated earlier, the settings on the Low Voltage Analysis page in the load flow command are
used if there is no type defined in the load element (ElmLodlv or ElmLodlvp). If the LV-load
element has no partial loads defined (see the Add. Loads button in the LV-load dialog), the
following applies1 :

                                 Table 2.1: Parameters used in LV analysis

                   Parameter Name            Description                         Obtained from
                   slini                     Fixed apparent power                Element
                   coslini                   Power factor of fixed load          Element

The calculation of relevant quantities in low-voltage analysis is described in Sections 2.9.2
and 2.9.3. The parameters used to calculate these quantities depends on whether or not the
low-voltage load elements have types assigned.

#### 2.9.2 Low-Voltage Load Elements with a Type Assigned

If the low-voltage load element (ElmLodlv, ElmLodlvp) has a type assigned, the variables used
for calculation are obtained as shown in Table 2.2.

        Table 2.2: Parameters used in LV analysis for LV-load elements with a type assigned

                   Parameter Name            Description                        Obtained from
                   Smax                      Max. Load per Customer             Type
                   NrCust                    No. of Customers                   Element
                   UtilFactor                Utilisation factor                 Element
                   ginf                      Coincidence factor                 Type
                   cosphi                    Power factor                       Type

The Average Power per customer is calculated as follows:

                                 Sav = Smax · U tilF actor · ginf · N rCust                                       (15)

where
    1 Variable names are italicized: These are the names that are visible when holding the mouse over the relevant field

in PowerFactory dialogs.
<!-- p.17 -->

    • Smax is the Max. Power per Customer (the independent maximum power per customer
      in kVA)

The fixed active power is calculated according to:

                                       P f ix = slini · coslini · scale                 (16)

where

    • slini is the user-defined apparent power (in kVA) in the element
    • coslini is the user-defined power factor in the element
    • scale is the scaling factor described in section 2.9.5

The fixed reactive power is calculated according to:
                                             p
                              Qf ix = slini · 1 − coslini2 · scale                      (17)

where

    • slini is the user-defined apparent power (in kVA) in the element
    • coslini is the user-defined power factor in the element
    • scale is the scaling factor described in section 2.9.5

The variable component of the load can be expressed as:

                                                                          √
                        Svariable = Smax · U tilF actor · (1 − ginf ) ·       N rCust   (18)

and the peak power is therefore:

                                         Speak = Svariable + Sav                        (19)

Finally, the active and reactive power consumed by a load are calculated as:

                     P = (Sav · cos(φ) + P f ix) · zonescale · scLoadF ac + pnight      (20)
                     Q = (Sav · sin(φ) + Qf ix) · zonescale · scLoadF ac                (21)

where

                 p
    • sin(φ) =       1 − cos(φ)2
    • zonescale is the Zone Scaling Factor (if zone and factor are available)
    • scLoadF ac is the Load Scaling Factor of the load flow command
    • pnight is the contribution from night storage heaters (if specified)
<!-- p.18 -->

If additional loads have been defined within an LV-load element, each load is calculated accord-
ing to that defined by (15), and the sum of these loads is then used in equations (20) and (21).

If the load flow command option Consider Voltage Dependency of Loads is enabled, the addi-
tional factors (obtained from the voltage dependency coefficients) are considered in (20) and
(21).

#### 2.9.3 Low-Voltage Load Elements with no Type Assigned

If the low-voltage load element (ElmLodlv, ElmLodlvp) has no type assigned, the variables used
for calculation are obtained as shown in Table 2.3.

     Table 2.3: Parameters used in LV analysis for LV-load elements with no type assigned

               Parameter Name          Description                    Obtained from
               Svar                    Max. Load per Customer         Load flow command
               NrCust                  No. of Customers               Element
               UtilFactor              Utilisation factor             Element
               ginf                    Coincidence factor             Load flow command
               cosvar                  Power factor                   Load flow command
               Sfix,cosfix             Fixed active power             Load flow command
               -                       Fixed reactive power           Load flow command

The average power is calculated as:

                                         Sav = Svar · U tilF actor                          (22)

The fixed active power is calculated according to:

                            P f ix = (slini · coslini + Sf ix · cosf ix) · scale            (23)

where

    • slini and coslini are obtained as described in Table 2.1

    • Sf ix and cosf ix are obtained as described in Table 2.3
    • scale is the scaling factor described in section 2.9.5

Likewise, the fixed reactive power is calculated according to:
                                  p                      p
                  Qf ix = (slini · 1 − coslini2 + Sf ix · 1 − cosf ix2 ) · scale            (24)

where

    • slini and coslini are obtained as described in Table 2.1
    • Sf ix and cosf ix are obtained as described in Table 2.3
    • scale is the scaling factor described in section 2.9.5
<!-- p.19 -->

The variable component of the load can be expressed as:
                                                                           √
                         Svariable = Svar · U tilF actor · (1 − ginf ) ·       N rCust        (25)

The peak power is calculated according to (19), and the active and reactive power consumed
by a load are calculated according to:

                      P = (Sav · cosvar + P f ix) · zonescale · scLoadF ac + pnight           (26)
                      Q = (Sav · sinvar + Qf ix) · zonescale · scLoadF ac                     (27)

where

                  √
    • sinvar =        1 − cosvar2
    • zonescale is the Zone Scaling Factor (if zone and factor are available)
    • scLoadF ac is the Load Scaling Factor of the load flow command
    • pnight is the contribution from night storage heaters (if specified)

If additional loads have been defined within an LV-load element, each load is calculated accord-
ing to (22), and the sum of these loads is then used in equations (26) and (27).

#### 2.9.4 Low-Voltage Load Elements with E, cos(phi) mode

If the low-voltage load element is specified as E, cos(phi), the variables used for calculation are
shown in Table 2.4.

     Table 2.4: Parameters used in LV analysis for LV-load elements with no type assigned

                      Parameter Name         Description              Obtained from
                      coslini                Power factor             Element
                      elini                  Yearly Energy            Element
                      pProfile               Consumption Profile      Element

A standard load profile specifies daily power values (in W) in minutes or hours intervals for
different days (Saturday, Sunday, and Weekdays) and for different seasons of the year (Summer,
Winter and Rest). These values are already normalized, such that when these values are
aggregated to a yearly-scale, the total energy consumed for the whole year is exactly 1000
kWh/a.

In PowerFactory, the Consumption Profile can point to a Season Profile or to a Time Charac-
teristic. The total energy consumed for the whole year in kWh/a can be specified by the user
through the Yearly Energy field.

The current active and reactive power values are calculated by:

                                                   elini
                                     P = p(ti ) ∗ P                                           (28)
                                                     p(ti )
                                         r
                                                P          P
                                     Q=              ·       −P ·P                            (29)
                                            coslini coslini
<!-- p.20 -->

Where

    • p(ti ) is the value of consumption profile at time ti .
      P
    •    p(ti ) is the integral of the season profile or time characteristic for the whole year. In this
      case, it is irrelevant whether the characteristic is marked as absolute or relative, since it is
      normalized by equation 28.

#### 2.9.5 Fixed Power Scale Factor

##### No Feeder Scaling

When there is no external scaling by the corresponding feeder, the value scale is simply:

                                               scale = scale0                                      (30)

where scale0 is the parameter Scaling Factor defined in the Load Flow page.

##### Feeder Scaling

In order to allow scaling by the corresponding feeder, the following conditions must apply:

    • Parameter Adjusted by Load Scaling must be selected
    • Parameter Feeder Load Scaling in the Load Flow command must be selected
    • Parameters Scaling Factor and Power Factor in the feeder dialog must be different from
      ”No Scaling”

##### Feeder Scaling with Scaling Factor Only

In the case of feeder scaling with the parameter Scaling Factor different from ”No Scaling” and
the parameter Power Factor equal to ”No Scaling”, the values scale is calculated by the feeder.

##### Feeder Scaling with Power Factor Scaling

In the case of feeder scaling with the parameter Power Factor different from ”No Scaling”, the
values of fixed power are recalculated according to the following:

                                                  p
                                        Sf ix =    P f ix2 + Qf ix2                                (31)
                                        P f ix = Sf ix · cos(phi)                                  (32)
                                        Qf ix = Sf ix · sin(phi)                                   (33)
                                                                                                   (34)

where phi is calculated by the feeder.
<!-- p.21 -->

#### 2.9.6 Voltage Drop Analysis

The Voltage Drop Analysis frame provides a selection of two calculation methods for the con-
sideration of the stochastic nature of loads:

    • Stochastic Evaluation

    • Maximum Current Estimation

The Stochastic Evaluation method is the more theoretical approach of the two and can also
be applied to meshed network topologies. The Maximum Current Estimation method applies
stochastic rules only for the estimation of maximum branch flows. Based on the maximum
current flow in each branch element, maximum voltage drops are calculated and added along
the feeder. This method has its limitations in cases of meshed LV networks.

## 3 Short-Circuit Analysis

Short-circuit calculations according to IEC 60909, VDE102/103 or ANSI C37 generally neglect
loads and only consider motor contributions. The IEC 61363 method ignores loads when calcu-
lating the short-circuit contribution, however if the calculation option Preload Condition (available
on the Advanced Options page in the Short-Circuit Calculation dialog) is set to use load flow
initialization, loads are considered in the load flow calculation to calculate pre-fault voltages
and currents. These pre-fault voltages and currents are then considered in the short-circuit
calculation.

The Complete short-circuit method utilises constant impedance (Z) or constant current (I0 )
models for consideration of the load flow current. Z and I0 are calculated from a preceding load
flow analysis.

The Low-Voltage Load is modelled as a constant impedance on the Complete Short-Circuit.
Depending on whether the load is purely capacitive or purely inductive, either the resistance
and inductance are calculated or the capacitance and conductance are calculated. The load
admittance is calculated as follows:

                                           Yload = I(ldf )/U (ldf )

where

    • I(ldf ) is the load flow current
    • U (ldf ) is the load flow voltage

The load current is set to zero:

                                                 Iload = 0

Figure 3.1 illustrates the constant impedance load in Y- configuration.
<!-- p.22 -->

Figure 3.1: 3-phase constant impedance model, in Y-connection, used by the Complete Short-
Circuit calculation method

## 4 Harmonic Analysis

In harmonic analysis, the Low-Voltage Load is modelled as an impedance, which is purely
inductive/capacitive. Figure 4.1 shows the single-phase representations of a purely inductive
and a purely capacitive load.

                                       Figure 22: Purely inductive/capacitive load models used for harmonic analysis
           Figure 4.1: Purely inductive/capacitive load models used for harmonic analysis
                                       The parameters R,L (G,C) are calculated from a preceding load-flow.

                                       Figure 23 shows the single-phase load model for mixed inductive/capacitive load models (e.g. cables), used
The parameters R,L (G,C) are calculated from a preceding load flow.
                          during harmonic analysis.

## 5 RMS Simulation

For RMS simulations, the low-voltage load and the partial low-voltage load are modelled as a
constant impedance.

When running an unbalanced RMS simulation initialized with a balanced load flow, the be-
haviour of a three-phase low-voltage load (or partial low-voltage load) with unbalanced power
definition depends on whether   it is23:initially
                            Figure                connected
                                          The single            or it is
                                                     phase equivalent forconnected    during the simulation.
                                                                         mixed inductive/capacitive load model

                                       NOTE: Figure 22 and Figure 23 are single phase representations of the passive load. The 3-phase presentation is
                                       similar to that shown in Figure 6 and Figure 5, and with either Y or D connections.
Low-Voltage Load and Partial LV-Load (ElmLodlv,ElmLodlvp)
                                  The inductive/capacitive portion of the load is specified by (7) and (8);

                                             Qc       QC           1
                                                  !           !                                                                             (7)
<!-- p.23 -->

The initially connected load will be assumed balanced (since a balanced load flow is used for
initialization), while the load connected during the simulation will be considered unbalanced
(according to the user definition).

## 6 EMT Simulation

In EMT simulations the low-voltage load and the partial low-voltage load are modelled as a
passive load, which is purely inductive/capacitive.

When running an EMT simulation initialized with a balanced load flow, the behaviour of a three-
phase low-voltage load (or partial low-voltage load) with unbalanced power definition depends
on whether it is initially connected or it is connected during the simulation. The initially connected
load will be assumed balanced (since a balanced load flow is used for initialization), while the
load connected during the simulation will be considered unbalanced (according to the user
definition).

## 7 Reliability

In reliability calculations, low-voltage loads are considered in exactly the same manner as gen-
eral loads. Partial LV-loads (ElmLodlvp) require no input of data for reliability calculations.
Please refer to the corresponding chapter of the PowerFactory manual for a detailed descrip-
tion of the calculated reliability indices.

To allow the consideration of load-shedding for transmission or distribution systems, the Network
option in the reliability command dialog is provided.

When option Distribution (Sectionalising, Switching actions) is selected, whole loads are dis-
connected by switching (according to each load’s assigned Priority ), and there are no shed-
ding steps involved. However, when option Transmission (Gen. Re-dispatch, Load-Transfer/-
Shedding) is selected, loads are shed in steps according to each load’s assigned Priority and
Shedding steps. Loads with the lowest Priority will be shed first, regardless of their active
power demand. The Shedding steps define how the aggregate load will be divided and shed.
The selection of an infinite number of shedding steps means that shedding will take place on an
‘as-required’ basis.

A percentage of any load may be defined as being Transferable, meaning that this percentage
of the load can be transferred to another load. An Alternative Supply may optionally then be
defined, which must be an existing general load (ElmLod) or LV-load element (ElmLodlv ). The
defined percentage of the load is then transferred to that supply, and overloading is checked.
If no Alternative Supply has been specified, the load will still be transferred, and it is assumed
by PowerFactory that the load has been shifted to a feeder which is not modelled. This is
functionally identical to load-shedding but with no associated costs.

The Interruption Costs frame is used for the definition of interruption costs via a Time dependent
rate, a Scaling factor and the Unit for the costs. The Time dependent rate is input using a
parameter characteristic, and the costs calculated from this rate are multiplied with the Scaling
factor to get the interruption costs. The calculation of the interruption costs is calculated by first
calculating the rate from the time dependent rate and the interruption duration (for a single load,
i, and a single case, c), as shown in (35). (It should be noted that in PowerFactory, a ‘load
point’ is defined as the load itself).
<!-- p.24 -->

                                               T ac,i = f (Tc,i )                              (35)

The load point interruption costs (LPIC) are calculated as follows if the selected units are in
$/kW:

                                     LP ICc,i = LP P N Sc,i · T ac · mi                        (36)

or as follows if the units are in $/customer:

                                     LP ICc,i = LP CN Sc,i · T ac · mi                         (37)

or as follows if the units are in $:

                                            LP ICc,i = T ac · mi                               (38)

where

    • i is the load index
    • c is the case index
    • Tc,i is the load interruption duration

    • mi is the cost scaling factor per load
    • LP P N Sc,i is the load point power not supplied (in MW)
    • LP CN Sc,i is the load point customers not supplied
    • T a is the tariff

    • LP ICc,i is the load point interruption cost (in $)

All general loads and low-voltage loads can be classified according to the Load Classification
as either Agricultural, Domestic, Commercial, Industrial, or another user-defined classification.
This classification has no bearing upon the reliability calculation, and is provided for categoriza-
tion purposes only.
<!-- p.25 -->

## 8 Parameters Definition

### 8.1 Low-Voltage Load Element

                  Table 8.1: Input parameters for low-voltage load element (ElmLodlv )

    Parameter       Unit       Default          Description                         Range
                               Value
    lodparts                                    Add. Loads
    loc name                                    Name
    typ id                                      Type (TypLodlv)
    bus1                                        Terminal (StaCubic)
    bus1 bar                                    Terminal
    cpZone                                      Zone
    cpArea                                      Area
    outserv                    0                Out of Service                      x≥0 and x≤1
    phtech                     3PH PH-E         Technology
    iopt inp                   0                Fixed Load: Load Type               x≥0 and x≤3
    ulini           kV         0,4              Fixed Load: Voltage, U(L-L)         x>0
    plini           kW         0,               Fixed Load: Active Power, P
    slini           kVA        0,               Fixed Load: Apparent Power, S       x≥0
    ilini           A          0,               Fixed Load: Current, I              x≥0
    coslini                    0,               Fixed Load:      Power Factor,      x≥-1 and x≤1
                                                cos(phi)
    pf recap                   ind.             Fixed Load: Power Factor            ind.:cap.
    elini           kWh        0                Yearly Energy                       x≥0
    pProfile                                    Consumption Profile
    scale0                     1,               Fixed Load: Scaling Factor
    i scale                    0                Fixed Load: Adjusted by Load        x=0 or x=1
                                                Scaling
    i sym                      0                Balanced/Unbalanced
    plinir          kW         0,               Fixed Load: Active Power, P
    slinir          kVA        0,               Fixed Load: Apparent Power, S       x≥0
    ilinir          A          0                Fixed Load: Current, I              x≥0
    coslinir                   1                Fixed Load:      Power Factor,      x≥-1 and x≤1
                                                cos(phi)
    pf recapr                  ind.             Fixed Load: Power Factor            ind.:cap.
    plinis          kW         0                Fixed Load: Active Power, P
    slinis          kVA        0                Fixed Load: Apparent Power, S       x≥0
    ilinis          A          0                Fixed Load: Current, I              x≥0
    coslinis                   1                Fixed Load:      Power Factor,      x≥-1 and x≤1
                                                cos(phi)
    pf recaps                  ind.             Fixed Load: Power Factor            ind.:cap.
    plinit          kW         0                Fixed Load: Active Power, P
    slinit          kVA        0,               Apparent Power, S                   x≥0
    ilinit          A          0                Fixed Load: Current, I              x≥0
    coslinit                   1                Fixed Load:      Power Factor,      x≥-1 and x≤1
                                                cos(phi)
    pf recapt                  ind.             Fixed Load: Factor                  ind.:cap.
    pnight          kW         0,               Night Storage Heater: P             x≥0
    NrCust                     0                Variable Load: Number of Cus-       x≥0
                                                tomers
    cPrCust         kW         0,               Variable Load: P/Customer
    UtilFactor                 1,               Variable Load: Utilisation Factor   x≥0
<!-- p.26 -->

    cSmax           kVA        0,               Variable Load: Max. Load
    cSav            kVA        0,               Variable Load: Average Load
    ccosphi                    0,95             Variable Load: Power Factor
    cHasPartLod                0                Partial Loads Present
    cPartLod                                    Partial Loads:
    ulini a         kV         0,4              U(L-L)(act.)
    plini a         kW         0,               P(act.)
    qlini a         kvar                        Q(act.)
    slini a         kVA        0,               S(act.)
    coslini a                  0,               cos(phi)(act.)
    ilini a         A          0,               I(act.)
    scale0 a                   1,               Scaling Factor(act.)
    pnight a        kW         0,               P(night)(act.)
    i prty                     0                Priority
    shed                       0                Load shedding/transfer (Trans-   infinite:1:2:3:4:5:6:-
                                                mission Option):      Shedding   7:8:9:10
                                                steps
    trans           %          0,               Load shedding/transfer (Trans-   x≥0.0            and
                                                mission Option): Transferable    x≤100.0
    cTrans          %          0,               Load shedding/transfer (Trans-
                                                mission Option): Resulting
<!-- p.27 -->

                  Table 8.2: Input parameters for low-voltage load element (ElmLodlv )

    Parameter        Unit     Default         Description                          Range
                              Value
    pTrans                                    Load shedding/transfer (Trans-
                                              mission Option):          Alterna-
                                              tive Supply (Load) (Elm-
                                              Lod,ElmLodlv)
    pSCDF                                     Interruption costs: Time depen-
                                              dent rate (ChaVec,ChaOut)
    fSCDF                     1,              Interruption costs: Scaling factor
    OptCost                   $/kW            Interruption costs: Unit
    classif                                   Load Classification                  Agricultural:-
                                                                                   Domestic:-
                                                                                   Commercial:-
                                                                                   Industrial
    gnrl modif                01.01.1970      Object modified
                              01:00:00
    gnrl modby                                Object modified by
    sernum                                    Serial Number
    constr                    0               Year of Construction
    iComDate                  01.01.1970      Commissioning Date
                              01:00:00
    chr name                                  Characteristic Name
    for name                                  Foreign Key
    dat src                   MAN             Data source
    doc id                                    Additional Data ()
    pOwner                                    Owner (ElmOwner)
    pOperator                                 Operator (ElmOperator)
    desc                                      Description
    appr status               Not    Ap-      Approval Information: Status
                              proved
    appr modif                01.01.1970      Approval Information: Modified
                              01:00:00
    appr modby                                Approval Information: Modified
                                              by
    cimRdfId                                  RDF ID
    dpl1                      0,              dpl1
    dpl2                      0,              dpl2
    dpl3                      0,              dpl3
    dpl4                      0,              dpl4
    dpl5                      0,              dpl5
<!-- p.28 -->

### 8.2 Partial LV-Load Element

                        Table 8.3: Input parameters for partial LV-load element (ElmLodlvp)

    Parameter      Unit       Default         Description                         Range                Symbol
                              Value
    loc name                                  Name
    typ id                                    Type (TypLodlv)
    outserv                   0               Out of Service                      x≥0 and x≤1
    lneposkm       km         0,              Position on Line
    lnepos         %          50,             Position on Line                    x≥0 and x≤100
    iopt inp                  0               Fixed Load: Load Type               x≥0 and x≤3
    ulini          kV         0,4             Fixed Load: Voltage, U(L-L)         x>0                  u0
    plini          kW         0               Fixed Load: Active Power, P                              P0
    slini          kVA        0               Fixed Load: Apparent Power, S       x≥0
    ilini          A          0               Fixed Load: Current, I              x≥0
    coslini                   1               Fixed Load:      Power Factor,      x≥-1 and x≤1
                                              cos(phi)
    pf recap                  ind.            Fixed Load: Power Factor            ind.:cap.
    i sym                     0               Balanced/Unbalanced
    plinir         kW         0,              Fixed Load: Active Power, P
    slinir         kVA        0,              Fixed Load: Apparent Power, S       x≥0
    ilinir         A          0               Fixed Load: Current, I              x≥0
    coslinir                  1               Fixed Load:      Power Factor,      x≥-1 and x≤1
                                              cos(phi)
    pf recapr                 ind.            Fixed Load: Power Factor            ind.:cap.
    plinis         kW         0               Fixed Load: Active Power, P
    slinis         kVA        0               Fixed Load: Apparent Power, S       x≥0
    ilinis         A          0               Fixed Load: Current, I              x≥0
    coslinis                  1               Fixed Load:      Power Factor,      x≥-1 and x≤1
                                              cos(phi)
    pf recaps                 ind.            Fixed Load: Power Factor            ind.:cap.
    plinit         kW         0               Fixed Load: Active Power, P
    slinit         kVA        0,              Apparent Power, S                   x≥0
    ilinit         A          0               Fixed Load: Current, I              x≥0
    coslinit                  1               Fixed Load:      Power Factor,      x≥-1 and x≤1
                                              cos(phi)
    pf recapt                 ind.            Fixed Load: Factor                  ind.:cap.
    pnight         kW         0,              Night Storage Heater: P             x≥0
    NrCust                    0               Variable Load: Number of Cus-       x≥0
                                              tomers
    cPrCust        kW         0,              Variable Load: P/Customer
    UtilFactor                1,              Variable Load: Utilisation Factor   x≥0
    cSmax          kVA        0               Variable Load: Max. Load
    cSav           kVA        0,              Variable Load: Average Load
    ccosphi                   0,95            Variable Load: Power Factor
    ulini a        kV         0,4             U(L-L)(act.)
    plini a        kW         0,              P(act.)
    qlini a        kvar                       Q(act.)
    slini a        kVA        0,              S(act.)
    coslini a                 0,              cos(phi)(act.)
    ilini a        A          0,              I(act.)
    pnight a       kW         0,              P(night)(act.)
    gnrl modif                01.01.1970      Object modified
                              01:00:00
    gnrl modby                                Object modified by
<!-- p.29 -->

    sernum                                    Serial Number
    constr                    0               Year of Construction
    iComDate                  01.01.1970      Commissioning Date
                              01:00:00
    chr name                                  Characteristic Name
    for name                                  Foreign Key
    dat src                   MAN             Data source
    doc id                                    Additional Data ()
    pOwner                                    Owner (ElmOwner)
    pOperator                                 Operator (ElmOperator)
    desc                                      Description
    appr status               Not    Ap-      Approval Information: Status
                              proved
    appr modif                01.01.1970      Approval Information: Modified
                              01:00:00
    appr modby                                Approval Information: Modified
                                              by
<!-- p.30 -->

### 8.3 Low-Voltage Load Type

                  Table 8.4: Input parameters for low-voltage load type (TypLodlv )

    Parameter      Unit    Default Value               Description                      Range
    loc name                                           Name
    Smax           kVA     12,                         Max. Load per Customer           x≥0
    cosphi                 0,95                        Power Factor                     x≥0
    ginf                   0,1                         Coincidence Factor ginf          x≥0
    iLodTyp                0                           Load model: ZIP/Exponent         x=0 or x=1
    eQ                     1                           Exponent eQ                      x≥0
    eP                     1                           Exponent eP                      x≥0
    aP                     0                           Coefficient aP                   x≥0 and x≤1
    bP                     1                           Coefficient bP                   x≥0 and x≤1
    cP                     0                           Coefficient cP                   x≥0 and x≤1
    aQ                     0                           Coefficient aQ                   x≥0 and x≤1
    bQ                     1                           Coefficient bQ                   x≥0 and x≤1
    cQ                     0                           Coefficient cQ                   x≥0 and x≤1
    gnrl modif             01.01.1970 01:00:00         Object modified
    gnrl modby                                         Object modified by
    manuf                                              Manufacturer
    chr name                                           Characteristic Name
    for name                                           Foreign Key
    dat src                MAN                         Data source
    doc id                                             Additional Data ()
    desc                                               Description
    appr status            Not Approved                Approval Information: Status
    appr modif             01.01.1970 01:00:00         Approval Information: Modified
    appr modby                                         Approval Information: Modified
                                                       by
