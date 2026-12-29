# PowerFactory 2025 Technical Reference: Asynchronous Machine (ElmAsm, TypAsmo)

Source: `TechRef_InductionMachine.pdf`, DIgSILENT PowerFactory 2025, 76 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.6)
  - 1.1 Three phase machine (p.6)
    - 1.1.1 Equivalent circuit models (p.6)
    - 1.1.2 Motor data input (p.8)
  - 1.2 Single phase machine (p.18)
    - 1.2.1 Equivalent circuit models (p.18)
    - 1.2.2 Motor data input (p.19)
- 2 Load Flow Analysis (p.20)
  - 2.1 Three phase machine (p.20)
    - 2.1.1 Load Flow analysis when using Doubly Fed Induction Machine model (p.21)
  - 2.2 Single phase machine (p.27)
- 3 Short-Circuit Analysis (p.28)
  - 3.1 Three phase machine (p.28)
    - 3.1.1 VDE/IEC Short-Circuit (p.28)
    - 3.1.2 Complete Short-Circuit (p.33)
    - 3.1.3 ANSI Short-Circuit (p.42)
    - 3.1.4 IEC 61363 (p.43)
  - 3.2 Single phase machine (p.44)
    - 3.2.1 Complete Short-Circuit (p.44)
- 4 Harmonics and Flicker (p.45)
  - 4.1 Three-Phase Machine (p.45)
    - 4.1.1 Flicker (p.46)
  - 4.2 Doubly Fed Induction Machine (p.46)
    - 4.2.1 Flicker (p.47)
  - 4.3 Single-Phase Machine (p.48)
- 5 Stability/Electromagnetic Transients (RMS/EMT Simulation) (p.49)
  - 5.1 Three phase machine (p.49)
    - 5.1.1 General Equations (p.49)
    - 5.1.2 RMS Model (p.51)
    - 5.1.3 EMT Model (p.52)
    - 5.1.4 Mechanical Equations (p.53)
    - 5.1.5 Main Flux Saturation (p.56)
    - 5.1.6 Initialization (p.58)
    - 5.1.7 Additional functionality of the RMS and EMT simulations (p.58)
    - 5.1.8 DFIG model (p.59)
  - 5.2 Single phase machine (p.61)
    - 5.2.1 EMT Model (p.61)
    - 5.2.2 RMS Model (p.63)
    - 5.2.3 Mechanical Equations (p.65)
    - 5.2.4 Main Flux Saturation (p.66)
- 6 Motor starting (p.67)
  - 6.1 Three phase machine (p.67)
  - 6.2 Dynamic Motor Starting (p.67)
    - 6.2.1 Directly Online (p.67)
    - 6.2.2 Star-Delta Method (p.67)
    - 6.2.3 Variable Rotor Resistance (p.67)
    - 6.2.4 Reactor (p.68)
    - 6.2.5 Auto Transformer (p.68)
  - 6.3 Single phase machine (p.70)
  - 6.4 Dynamic Motor Starting (p.70)
- A Parameters for Dynamic Models (p.71)
- References (p.71)

---
<!-- p.6 -->

## 1 General Description

All resistances and reactances of the model need to be entered for slip = 0 in p.u. values.
Additionally, all rotor resistances and reactances need to be referred to the stator side. If the
rotor impedance referred to the stator is in absolute value, the base impedance for converting
to p.u. values is Zb = ugn2 /sgn where ugn is the rated voltage of the machine and sgn is the
rated apparent power.

### 1.1 Three phase machine

#### 1.1.1 Equivalent circuit models

The Asynchronous machine model in PowerFactory is represented as an asynchronous ma-
chine model with a slip dependent rotor impedance which allows the modelling over a wide
speed range.

The stator winding resistance Rs , the stator leakage reactance Xs , the magnetizing reactance
Xm and the rotor impedance characterise the model. The available models differ depending on
the detail and complexity of the rotor impedance representation and should be carefully selected
depending on the types of studies to be performed and the availability of input data.

The available models are described in the following sections.

##### 1.1.1.1 Single cage model

The single cage model is characterised by a single R-L branch with a slip dependent rotor
resistance (see Figure 1.1. The advantage of this model is its simplicity, particularly when
manufacturer data is incomplete or unavailable.

This model is adequate for describing wound rotor motors, however it is unsuitable for motor
starting studies with squirrel cage motors. This is because the single cage model cannot de-
scribe the torque-speed characteristics of a squirrel cage motor over the full range of slip values
(as a result of the current displacement effect). When applying the single cage model, either the
starting characteristics or the full-load characteristics are modelled accurately, but not both [5].

                                  Figure 1.1: Single cage model
<!-- p.7 -->

##### 1.1.1.2 Single cage model with current displacement - squirrel cage

Squirrel cage rotors exhibit current displacement on starting and at low speeds (i.e. at high slip)
due to the skin effect. The current displacement effect can be modelled by adding an additional
R-L branch in parallel to the single cage rotor (see Figure 1.2). The additional R-L branch is
modelled to represent the squirrel cage rotor on starting, where the rotor leakage reactance
predominates. As the speed increases, the influence of the additional R-L branch decreases.

An additional series R-L element (RrA0/s and XrA0 in Figure 1.2) represents a user-defined
rotor leakage impedance, which provides additional modelling flexibility. By default, the rotor
leakage impedance is set to zero.

                 Figure 1.2: Squirrel cage (current displacement effect) model

##### 1.1.1.3 Double cage model

The double cage rotor is modelled in a similar way to the squirrel cage rotor with two parallel R-L
branches representing the outer (A) and inner (B) cages (see Figure 1.3). The key difference is,
that in the double cage model, a rotor leakage reactance (Xrm) is included in lieu of RrA0/s
and XrA0.

                                 Figure 1.3: Double cage model

##### 1.1.1.4 Double cage model with current displacement

A deep bar double cage rotor, where the outer cage exhibits current displacement on starting,
can be modelled by applying a double cage model with current displacement. Altogether, the
frequency dependence of the rotor impedance can be approximated by up to three parallel R-L
branches (see Figure 1.4).
<!-- p.8 -->

                    Figure 1.4: Double cage model with current displacement

#### 1.1.2 Motor data input

There are several input modes for entering motor data for the asynchronous machine type
TypAsmo in PowerFactory:

    • Slip-torque/current characteristic option where the characteristic operating points on the
      torque-slip and current-slip curves of the machine needs to be specified,
    • Electrical parameter option where the resistances and reactances of the equivalent circuit
      diagrams are directly specified
    • Measurement curves where a set of measurement curves needs to be specified.

On the Plots tab of the Load Flow page, there are curves showing the torque-speed and current-
speed characteristics of the machine. These characteristics are always calculated using the
steady state equations of the equivalent circuit. Hence, they truly represent the machine char-
acteristics. The characteristics can be exported for a user defined supply voltage level by using
the Export Torque/current-speed characteristic to clipboard button. The exported data is avail-
able in the Windows Clipboard for further external processing.

##### 1.1.2.1 Slip-torque/current characteristic

If the input mode is set to Slip-torque/current characteristic, the parameters of the equivalent
circuit diagram are estimated (using an in-built parameter estimation tool) from the following set
of motor performance parameters:

    • Nominal operating point (Basic Data page parameters)
    • Torque at stalling point (maximum or breakdown torque)

    • Locked Rotor (Starting) torque (only for double cage or single cage with current displace-
      ment)
    • Locked Rotor (Starting) current (only for double cage or single cage with current displace-
      ment)

The rated mechanical power, the rated power factor, the efficiency at rated operation and the
rated speed of the machine specify the nominal operating point.

Pressing the Calculate button in the type dialog launches the parameter estimation tool which
can be used to convert the performance parameters to equivalent circuit electrical parameters.
<!-- p.9 -->

After configuring the parameter estimation settings in the tool dialog, the estimation is executed
by pressing the Execute button. Results of the estimation are shown in the tool dialog (orig-
inal and resulting performance parameters, torque-speed, current-speed, power factor-speed,
efficiency-speed plots, information about convergence, electrical parameters). By pressing the
OK button the user accepts the estimation results and the estimated parameters are automat-
ically copied into the type. By pressing the Cancel button the user disregards the estimation
results and the type remains unchanged.

The parameter estimation can also be called directly by a DPL or Python script using the Cal-
cElParams function, see the DPL and Python Function References for further details.

The following settings can be configured in the parameter estimation tool:

    • Solver
    • Linear constraints

    • Consider efficiency (only if Linear constraints flag is set)
    • kx (only if Linear constraints flag is set)
    • kr (only if Linear constraints flag is set and Consider efficiency is not set)

Four different solvers are available: LBFGS (Limited memory Broyden-Fletcher-Goldfarb-Shann),
Particle swarm optimization, Conjugate gradient descent, Newton (old PowerFactory method).

Since the number of unknown equivalent circuit parameters is higher than the number of avail-
able equations for the problem formulation, some parameters must be assumed as known (i.e.
the user enters a value). Alternatively additional equations can be added to the problem formu-
lation defining a linear relationship between circuit parameters. Depending on the configured
settings, the following equations can be added to the problem formulation:

    • Single cage model: XrA = kx · Xs , Rs = kr · RrA

    • Squirrel cage model: XrA2 = kx · Xs , Rs = kr · RrA1
    • Double cage model: XrB = kx · Xs , Rs = kr · RrA
    • Double cage model with current displacement: XrB = kx · Xs , Rs = kr · RrA1

where kx and kr are entered by the user if Linear constraints flag is set, in which case the
value of Xs specified in the type is ignored during the parameter estimation. The option Linear
constraints is not available for the old PowerFactory Newton method, which always requires the
user to enter the value of the stator reactance Xs .

In case of small motors with low efficiency, the estimation can be inaccurate due to the lack of
the iron losses in the TypAsmo model. As a result, too high stator and rotor resistances can be
estimated. In such cases, disregarding the efficiency during the estimation can result in better
parameter accuracy. The user can choose to disregards the efficiency in the problem formu-
lation by unselecting the flag Consider efficiency, available when using the Linear constraints.
When considering the efficiency in the problem formulation, the linear constraint for the rotor
and stator resistances is not used in order to leave the problem formulation well defined and
therefore a value for kr is not required.

When the option Consider efficiency is not selected, the efficiency resulting from the estimated
electrical parameters will be different than the one specified in the type. If the user presses
the OK button in the parameter estimation tool, the type efficiency originally specified will be
<!-- p.10 -->

overwritten with the new value of the efficiency and a warning message is printed in the out-
put window. The option Consider efficiency is not available for the old PowerFactory Newton
method, which always uses the efficiency in the problem formulation.

The default settings values are: LBFGS solver, Linear constraints is selected, Consider effi-
ciency is selected, kx = 0.5, kr = 1.

The parameter estimation algorithm solves a non-linear least squares problem using the se-
lected solver method. The algorithm aims to solve for the following parameters:

    • Single cage model: Rs , Xm , RrA , XrA
    • Squirrel cage model: Rs , Xm , RrA1 , XrA1 , RrA2 , XrA2
    • Double cage model: Rs , Xm , RrA , XrA , RrB , XrB
    • Double cage model with current displacement: Rs , Xm , RrA1 , XrA1 , RrB , XrB

The problem formulation is described depending on the selected settings in the next subsec-
tions, where the following definitions are used:

    • cos ϕs is the full load power factor (p.u.)
    • Ss is the motor complex power at slip s (p.u.)
    • sf is the full load slip (p.u.)
    • ηf l is the motor full load efficiency (p.u.)
    • Ss is the motor complex power at slip s (p.u.)
    • Tb is the motor breakdown torque (p.u.)
    • Tlr is the motor locked rotor torque (p.u.)
    • Ilr is the motor locked rotor current (p.u.)

Additionally, the following inequality restrictions are considered in the problem formulation:

    • Squirrel cage model: XrA1 > XrA2 , RrA2 > RrA1
    • Double cage model: XrA > XrB , RrB > RrA
    • Double cage model with current displacement: XrA1 > XrB , RrB > RrA1

Linear constraints, efficiency considered

Linear constraints is selected, Consider efficiency is selected. Not available for the old Power-
Factory Newton solver.

The value of the stator reactance Xs from the type is ignored. One linear constraint, described
below, is instead used. For single cage models, the problem formulation is as per the four
equations below:
                                  f1 (x) = cos ϕ − Re(S(sf )) = 0                                (1)
                                  f2 (x) = sin ϕ − Im(S(sf )) = 0                                (2)
                                        f3 (x) = Tb − T (smax ) = 0                              (3)
                                          f4 (x) = ηf l − η(sf ) = 0                             (4)
<!-- p.11 -->

For squirrel cage with current displacement and double cage models, the following two equa-
tions are added to the problem formulation:

                                 f5 (x) = Tlr − T (s = 1) = 0                                 (5)
                                   f6 (x) = Ilr − I(s = 1) = 0                                (6)

For all machine models one additional linear constraint is used:

    • Single cage model: XrA = kx · Xs
    • Squirrel cage model: XrA2 = kx · Xs
    • Double cage model: XrB = kx · Xs
    • Double cage model with current displacement: XrB = kx · Xs

where kx is entered by the user.

The following parameters are input parameters (in the type) and therefore assumed to be known:

    • Single cage model: none
    • Squirrel cage model: RrA0 , XrA0
    • Double cage model: Xrm
    • Double cage model with current displacement: RrA0 , XrA0 , RrA2 , XrA2

Linear constraints, efficiency not considered

Linear constraints is selected, Consider efficiency is not selected. Not available for the old
PowerFactory Newton solver.

The value of the stator reactance Xs and of the efficiency ef f ic from the type are ignored. Two
linear constraints, described below, are instead used. For single cage models, the problem
formulation is as per the three equations below:

                                f1 (x) = cos ϕ − Re(S(sf )) = 0                               (7)
                                f2 (x) = sin ϕ − Im(S(sf )) = 0                               (8)
                                    f3 (x) = Tb − T (smax ) = 0                               (9)

For squirrel cage with current displacement and double cage models, the following two equa-
tions are added to the problem formulation:

                                 f4 (x) = Tlr − T (s = 1) = 0                               (10)
                                   f5 (x) = Ilr − I(s = 1) = 0                              (11)

For all machine models two additional linear constraints are used:

    • Single cage model: XrA = kx · Xs , RsA = kr · Rr
    • Squirrel cage model: XrA2 = kx · Xs , Rs = kr · RrA1
    • Double cage model: XrB = kx · Xs , Rs = kr · RrA
<!-- p.12 -->

    • Double cage model with current displacement: XrB = kx · Xs , Rs = kr · RrA1

where kx and kr are entered by the user.

The following parameters are input parameters (in the type) and therefore assumed to be known:

    • Single cage model: none
    • Squirrel cage model: RrA0 , XrA0

    • Double cage model: Xrm
    • Double cage model with current displacement: RrA0 , XrA0 , RrA2 , XrA2

The number of equations plus the two linear constraints match the number of the unknown elec-
trical parameters. Since the efficiency is not included in the problem formulation, the efficiency
resulting from the estimation will be different than the one specified in the type.

This option could be useful for small motors with low efficiency and large iron losses. Since the
PowerFactory TypAsmo model does not include iron losses, the parameter estimation including
the efficiency would tend to over-estimate the stator and rotor resistances leading to inaccurate
parameter estimation.

Please note: By pressing the OK button in the type, the original efficiency will be modified by
the new value resulting from the estimation.

No linear constraints

Same problem formulation as for the old PowerFactory Newton solver. The value of the stator
reactance Xs from the type is assumed to be known. The efficiency from the type is also
included in the problem formulation. For single cage models, the problem formulation is as per
the four equations below:

                                f1 (x) = cos ϕ − Re(S(sf )) = 0                              (12)
                                f2 (x) = sin ϕ − Im(S(sf )) = 0                              (13)
                                    f3 (x) = Tb − T (smax ) = 0                              (14)
                                         f4 (x) = ηf l − η(sf ) = 0                          (15)

For squirrel cage with current displacement and double cage models, the following two equa-
tions are added to the problem formulation:

                                 f5 (x) = Tlr − T (s = 1) = 0                                (16)
                                  f6 (x) = Ilr − I(s = 1) = 0                                (17)

The following parameters are input parameters (in the type) and therefore assumed to be known:

    • Single cage model: Xs
    • Squirrel cage model: Xs , RrA0 , XrA0
    • Double cage model: Xs , Xrm
    • Double cage model with current displacement: Xs , RrA0 , XrA0 , RrA2 , XrA2
<!-- p.13 -->

Analysing the results of the parameter estimation

The squared error is shown on the estimation tool dialog. The squared error is calculated as:
                                             X
                                      err2 =     fn (x)2                                   (18)
                                                 n

where n depends on how many equations are formulated for the actual problem, according to
sections 1.1.2.1 - 1.1.2.1.

Please note that the squared error values for the Slip-torque/current characteristic and the Mea-
surement curves input modes are calculated differently and are not directly comparable. It has
been observed that the squared error for the Measurement curves input mode is typically higher.
This fact must be taken into account when executing the parameter estimation via DPL/Python
script.

The user can analyse the estimated electrical parameters, the torque-speed and current-speed
characteristics and the resulting performance parameters. If the estimation is still acceptable,
the calculated electrical parameters can be stored in the type by pressing the OK button.

If the estimation does not lead to acceptable results, other settings can be tested (different
solver, set or not the linear constraints, consider or not the efficiency, values for kx and kr). If
the parameter estimation is not capable of providing a satisfactory solution, first of all the data
entered on the basic data page of the type should be checked. The user should first try to find
a solution using the single cage model. Only if motor start-up simulations are required, it is
important to reproduce the speed-torque characteristic over the full range of slip values. For
many applications, the single cage representation will be sufficient. Otherwise, we recommend
to reduce the starting current, because measured starting currents are very often higher due to
saturation of leakage reactance, which is not represented in the model. For small motors with
low efficiency executing the parameter estimation without considering the entered efficiency can
result in convergence of the algorithm.

For the old PowerFactory Newton solver if the parameter estimation algorithm fails, one of two
corresponding error messages will appear:

    • Estimated parameter inconsistent. Check nominal operating point.
      This message means that at least one electrical parameter has been estimated having an
      inconsistent value. Default values have been used for the inconsistent parameters. Check
      the data entered on the basic data page of the type. Try to find a solution using the single
      cage model. Try to reduce the starting current.
    • No convergence in iteration, parameter estimation used.
      This message means that the Newton-Raphson algorithm failed to converge and thus
      the input data could not be fully matched during the parameter estimation iterations. An
      estimate approximating the entered data is used instead. By analysing the speed-torque
      and speed-current characteristics, the user can verify how close the estimated parameters
      match the entered performance data (e.g. torque at stalling point, locked rotor current,
      locked rotor torque, etc).

##### 1.1.2.2 Electrical parameters option

If motor electrical parameter data is available, then this data can be entered directly into the
asynchronous motor type (in the Load Flow tab) by selecting the Electrical Parameter input
mode.
<!-- p.14 -->

Sometimes motor manufacturers supply measured test values of the equivalent rotor impedance
at different motor speeds (or slip-values), typically at no-load (i.e. close to synchronous speed)
and at locked rotor / stand still. For such cases, PowerFactory offers a pocket calculator to con-
vert these test measurements into equivalent circuit parameters for two parallel R-L branches
(i.e. for rotors with current displacement). The pocket calculator can be accessed when the
input mode is Electrical Parameters and the Consider Current Displacement (Squirrel Cage
Rotor) options are selected.

The general formula that relates the equivalent rotor impedance to equivalent circuit parameters
of a rotor circuit approximated by two ladder circuits (as in Figure 1.2) is:
                        1                                       2           2
                                                                               
                          · RA1 · RA2 (RA1 + RA2 ) + s · RA1 · XA2 + RA2 · XA1
               Rr (s) = s                      2                    2                         (19)
                                   (RA1 + RA2 ) + s2 · (XA1 + XA2 )

                            2           2
                           RA1 · XA2 + RA2 · XA1 + s2 · (XA1 + XA2 ) · XA1 · XA2
                Xr (s) =                              2                          2            (20)
                                     (RA1 + RA2 ) + s2 · (XA1 + XA2 )

The additional series R-L element (RrA0/s and XrA0) is there to provide additional modelling
flexibility to the user and is not modified by the pocket calculator.

The values at stand-still (s=1) and synchronous speed (s=0) are:
                                                     RA1 · RA2
                                         Rr (0) =                                             (21)
                                                    (RA1 + RA2 )

                                              2           2
                                             RA1 · XA2 + RA2 · XA1
                                  Xr (0) =                         2                          (22)
                                                    (RA1 + RA2 )

                                                               2           2
                                                                                     
                             RA1 · RA2 · (RA1 + RA2 ) + RA1 · XA2 + RA2 · XA1
                 Rr (1) =                                 2                  2                (23)
                                         (RA1 + RA2 ) + (XA1 + XA2 )

                              2           2
                             RA1 · XA2 + RA2 · XA1 + (XA1 + XA2 ) · XA1 · XA2
                  Xr (1) =                                2                  2                (24)
                                         (RA1 + RA2 ) + (XA1 + XA2 )

This set of non-linear equations can be solved by an iterative procedure. In the pocket calculator,
these equations are solved using a Newton-Raphson algorithm.

The problem is simplified using the following substitutions:

                                                  RA1 · Rr (0)
                                         RA2 =                                                (25)
                                                 (RA1 − Rr (0))

                                                     XA1 · Xx
                                          XA2 =                                               (26)
                                                    (XA1 − Xx )

The auxiliary variable Xx can directly be calculated from the given values for Zrot and is defined
by:
                                                                         2
                                                     (Rr (1) − Rr (0))
                                  Xx = Xr (1) −                                               (27)
                                                      Xr (0) − Xr (1)
<!-- p.15 -->

##### 1.1.2.3 Measurement curves

If the input mode is set to Measurement curves, the parameters of the equivalent circuit diagram
are estimated (using an in-built parameter estimation tool) from the following set of measure-
ment curves entered in the Measurement curves tab:

    • Torque-speed
    • Current-speed

    • Power factor-speed
    • Efficiency-speed

At least one curve must be defined with at least two rows (right click on the Measurement
curves field and choose Append rows). If a measurement for the torque/current/power fac-
tor/efficiency is left equal to zero, it is not considered in the estimation. For example, if only one
point efficiency-speed is available (e.g. at normal operation), only this value is specified, leaving
all other values of the efficiency column equal to zero. If at a given speed only the value for
the torque (for example) is available, that row will have the value of current, power factor and
efficiency equal to zero. Note that one row of the curves can correspond to the rated operation.

The values for the current and torque can be entered either in S.I. or in p.u. of specified base
current and torque, typically equal to the rated current and torque from the manufacturer data
sheet. Note that the calculated rated current and torque after the estimation will be close the
specified base current and torque in case the estimation is sufficiently accurate (the calculated
rated current and torque after the estimation are shown on Plots page of the estimation tool).

On the Basic Data type the user has to specify the rated mechanical power, the nominal fre-
quency and the number of pole pairs. The power factor, the efficiency at rated operation and
the rated speed of the machine are calculated after the estimation.

Pressing the Calculate button in the type dialog launches the parameter estimation tool which
can be used to estimate the equivalent circuit electrical parameters. After configuring the param-
eter estimation settings in the tool dialog, the estimation is executed by pressing the Execute
button. Results of the estimation are shown in the tool dialog (resulting performance parameters,
electrical parameters, information about convergence, torque/current/power factor/efficiency-
speed plots, calculated rated current and torque). The measurement curves defined in the type
are shown as red points in the corresponding plots. By pressing the OK button the user accepts
the estimation results and the estimated parameters are automatically copied into the type. By
pressing the Cancel button the user disregards the estimation results and the type remains
unchanged.

The parameter estimation can also be called directly by a DPL or Python script CalcElParams,
see the DPL and Python Function References for further details.

The following settings can be configured in the parameter estimation tool:

    • Solver
    • Linear constraints
    • Consider efficiency (only if Linear constraints flag is set)
    • kx (only if Linear constraints flag is set)

    • kr (only if Linear constraints flag is set and Consider efficiency is not set)
<!-- p.16 -->

Three different solvers are available: LBFGS (Limited memory Broyden-Fletcher-Goldfarb-Shann),
Particle swarm optimization, Conjugate gradient descent. The Newton (old PowerFactory method)
solver is not supported.

Since one of the circuit parameters cannot be estimated independently [4], either the value of
Xs specified in the type is used or a linear constraint is considered. If the Linear constraints
flag is set, in which case the value of Xs specified in the type is ignored during the parameter
estimation, the following relations are considered:

    • Single cage model: XrA = kx · Xs
    • Squirrel cage model: XrA2 = kx · Xs
    • Double cage model: XrB = kx · Xs
    • Double cage model with current displacement: XrB = kx · Xs

where kx is entered by the user.

In case of small motors with low efficiency, the estimation can be inaccurate due to the lack of
the iron losses in the TypAsmo model. As a result, too high stator and rotor resistances can be
estimated. In such cases, disregarding the efficiency measurement curve during the estimation
can result in better parameter accuracy. The user can choose to disregards the efficiency in
the problem formulation by unselecting the flag Consider efficiency, available when using the
Linear constraints. When the efficiency is not considered in the problem formulation, another
linear constraint is used:

    • Single cage model: Rs = kr · RrA

    • Squirrel cage model: Rs = kr · RrA1
    • Double cage model: Rs = kr · RrA
    • Double cage model with current displacement: Rs = kr · RrA1

where kr is entered by the user.

The default settings values are: LBFGS solver, Linear constraints is selected, Consider effi-
ciency is selected, kx = 0.5, kr = 1.

The parameter estimation algorithm solves a non-linear least squares problem using the se-
lected solver method. The algorithm aims to solve for the following parameters:

    • Single cage model: Rs , Xm , RrA , XrA

    • Squirrel cage model: Rs , Xm , RrA1 , XrA1 , RrA2 , XrA2
    • Double cage model: Rs , Xm , RrA , XrA , RrB , XrB
    • Double cage model with current displacement: Rs , Xm , RrA1 , XrA1 , RrB , XrB

The problem formulation aims to minimize the error [4]:

                                     q
                             err =       errT2 + errI2 + errP2 F + errEf
                                                                      2
                                                                         f                 (28)
<!-- p.17 -->

where
                                       NT
                                   1 X    Tn,estim − Tn,meas
                           errT =    ·                                                       (29)
                                  NT n=1        Tn,meas
                                         NI
                                     1 X    In,estim − In,meas
                           errI =      ·                                                     (30)
                                     NI n=1       In,meas
                                           NPF
                                      1    X   P Fn,estim − P Fn,meas
                          errP F =       ·                                                   (31)
                                     NP F n=1         P Fn,meas
                                                 NEf f
                                       1         X Ef fn,estim − Ef fn,meas
                        errEf f =            ·                                               (32)
                                     NEf f       n=1
                                                          Ef fn,meas

    • NT , NI , NP F , NEf f are the number of non-zero entries in the torque / current / power
      factor / efficiency measurement columns (in the type) respectively
    • Tn,meas , In,meas , P Fn,meas , Ef fn,meas is the nth non-zero entry in the torque, current,
      power factor, efficiency measurement column (in the type) respectively
    • Tn,estim is the estimated torque, calculated at the speed corresponding to the nth entry
      Tn,meas
    • In,estim is the estimated current, calculated at the speed corresponding to the nth entry
      In,meas

    • P Fn,estim is the estimated power factor, calculated at the speed corresponding to the nth
      entry P Fn,meas
    • Ef fn,estim is the estimated efficiency, calculated at the speed corresponding to the nth
      entry Ef fn,meas

The square error shown in the estimation tool is equal to err2 .

Please note that the squared error values for the Slip-torque/current characteristic and the Mea-
surement curves input modes are calculated differently and are not directly comparable. It has
been observed that the squared error for the Measurement curves input mode is typically higher.
This fact must be taken into account when executing the parameter estimation via DPL/Python
script.

Analysing the results of the parameter estimation

The estimated performance and electrical parameters are shown on the General page of the
estimation tool, along with the resulting squared error. On the Plot page, the estimated (green)
and measured (red dots) curves are shown for the torque, current, power factor, efficiency. Also,
the resulting rated current and torque are shown.

If the estimation is acceptable, the calculated electrical parameters can be stored in the type by
pressing the OK button.

If the estimation does not lead to acceptable results, other settings can be tested (different
solver, set or not the linear constraints, consider or not the efficiency, values for kx and kr).
<!-- p.18 -->

### 1.2 Single phase machine

To use the single phase model, the parameter No. of phases (located in the basic data page of
the machine type TypAsmo) needs to be set to 1.

#### 1.2.1 Equivalent circuit models

The single phase asynchronous machine has a main and an auxiliary winding. The current in
the auxiliary winding is shifted in comparison to the main winding so that a starting torque is
produced.

Three different models are available for the single phase asynchronous machine:

    • Split-phase model, where the shift in the auxiliary winding is created by a higher ratio
      between resistance and reactance,
    • Capacitor-start model, where a starting capacitor is connected in series with the auxiliary
      winding in order to create the shift,
    • Capacitor start, capacitor run model, where a parallel branch of a starting and running
      capacitors are connected in series with the auxiliary winding in order to create the shift.

Once the machine has sped-up to a certain speed, the auxiliary winding is being disconnected
for the Split-phase and Capacitor-start models. For, the Capacitor start, capacitor run model
only the start capacitor is being disconnected and the auxiliary winding remains present together
with the running capacitor in series.

The steady state equivalent circuit, after a Split-phase or Capacitor-start machine has been
started (the auxiliary winding has been disconnected) is shown in Figure 1.5.

Figure 1.5: Steady state split-phase and capacitor-start single phase asynchronous machine
equivalent circuit

The steady state equivalent circuit, after a Capacitor start, capacitor run machine has been
started (the starting capacitor has been disconnected) is shown in Figure 1.6.
<!-- p.19 -->

 Figure 1.6: Steady state capacitor-run single phase asynchronous machine equivalent circuit

Please note that the auxiliary stator resistance and reactance are denoted with Rs aux , the
stator leakage reactance Xs aux and the parameter a represents the auxiliary to main winding
turn ratio.

#### 1.2.2 Motor data input

Motor data can be entered into the asynchronous machine type TypAsmo by directly specifying
the resistances and reactances of the equivalent circuit diagrams.

On the Plots tab of the Load Flow page, there are curves showing the torque-speed and current-
speed characteristics of the machine. These characteristics are always calculated using the
steady state equations of the equivalent circuit. The characteristics can be exported for a user
defined supply voltage level by using the Export Torque/Current-Speed Characteristic to Clip-
board button. The exported data is available in the Windows Clipboard for further external
processing.
<!-- p.20 -->

## 2 Load Flow Analysis

For representing asynchronous machines in load flow analysis, the user has the choice between
two representations (Bus type (bustp) parameter in ElmAsm):

    • AS - Slip Iteration
      For the AS method, active power, mechanical power or mechanical torque need to be
      entered by the user as input and the corresponding slip and reactive power are products
      from the Load Flow calculation.

    • P Q - Constant P-Q
      When the PQ method is selected, an additional shunt representing reactive power com-
      pensation is modelled parallel to the machine (as shown in Figure 4.2).
      When this method is used a reactive power has also to be entered (parameter qgini in the
      Load Flow), which represents the reactive power flow of both the machine and the com-
      pensation. The reactive power of the machine and slip are calculated from the entered
      active power (parameter pgini in the Load Flow page) same as in the AS method. The
      reactive power compensation value (parameter qcomp) is obtained as the difference be-
      tween the reactive power of the machine and the entered reactive power by the user qgini.
      Please note that if qgini is entered too high, the resulting reactive power compensation
      may be calculated as inductive.

### 2.1 Three phase machine

Both AS and PQ calculation methods are based on the equivalent circuit diagram according
to Figure 1.1 to Figure 1.4. The model equations are evaluated for steady state operating
conditions during the load flow iterations.

The unbalanced Load Flow calculation requires in addition a negative and zero sequence
model. The negative sequence model is based on the equivalent circuit diagrams already pre-
sented where the rotor resistances are divided by (2 − slip) instead of only s. The normalised
difference between the air-gap MMF and the rotor speed in the negative sequence system is
(2 − slip).

If the Connection of the machine is set to YN (type parameter nslty), the zero sequence pa-
rameters rzero and xzero can be entered. In this case, also the internal grounding impedance
and neutral connection information can be defined in the tab Grounding/Neutral Conductor of
the Basic Data page of the asynchronous machine ElmAsm dialog.

If the Machine Type (Basic Data page of ElmAsm) is set to with Variable Rotor Resistance, a
constant slip value can be set or a slip characteristic dependent on the active power can be
defined (Load Flow page). In this case an additional rotor resistance rradd is calculated so that
the defined slip is being reached. The signal rradd can be displayed in the results box of the
machine.

The load flow model supports main flux saturation, as described in section 5.1.5 for the sim-
ulation model. The only difference is that for the load flow model the main flux is calculated
according to:

                                     um = us − (rs + ı · xs ) · is                          (33)
                                    ψM = um                                                 (34)
<!-- p.21 -->

#### 2.1.1 Load Flow analysis when using Doubly Fed Induction Machine model

If the Machine Type is set to Doubly Fed Induction Machine, the Load Flow model is much
simpler and the machine dispatches the entered data from the parameters pgini and qgini.

##### 2.1.1.1 Reactive Power/Voltage Control

The PowerFactory model of the synchronous machine, offers the following options for defining
the Local Controller:

    • Const. V

    • Voltage Q-Droop
    • Voltage Iq-Droop
    • Const. Q
    • Q(P)-Characteristic

    • Const. cosphi

Const. V

The Local Controller defined as “Const. V” is typically used for large synchronous generators at
large power stations which operate in voltage control mode (“PV” mode).

When enabling this option, the generator will control the voltage directly at its terminals. As
basis for the controlled p.u. value, the voltage of the connected terminal is used. For more
complex control schemes, i.e. controlling the voltage at a remote bus bar or controlling the
voltage at one bus bar using more than one generator, a Station Controller model needs to be
defined.

In this case, the Station Controller adds an offset to the reactive power operating point specified
in the synchronous generator element:

                                         Q = Q0 + K · ∆QSCO                                   (35)

For more details about the Station Controller, refer to the Technical Reference of the Station
Controller.

Voltage Q-Droop control

Figure 2.1 describe the voltage control and droop function.

The droop control corresponds to a proportional control. This means the amount of reactive
power is calculated in proportion to the deviation from the voltage set-point entered in the ele-
ment. The droop control can be used if several voltage controlling machines are placed close
together.
<!-- p.22 -->

                                         dusetpoint

                                          +        dudroop             Q
                         usetpoint   +                       Qdroop
                                           -
                                               u
                               Figure 2.1: Voltage Q-Droop Control

When set to voltage q-droop control, a droop value can be entered. The voltage at the local
busbar is then controlled according to the equations below. The equation is shown graphically
in Figure 2.2. When the load option Consider reactive power limits is enabled, the voltage limits
uspmax and uspmin are considered.

It can be inferred that a droop value of 1% and a voltage deviation of 0.01 p.u. result in an
additional reactive power of 100% of the rated apparent power of the generator. Similarly, a
droop value of 2% and the same voltage deviation of 0.01 p.u. result in an additional reactive
power of 50% of the rated apparent power of the generator.

                           u′ = usetpoint + dusetpoint − ∆udroop                            (36)
                                
                                                 ′
                                uspmax if u > uspmax
                                
                                                 ′
                           u = uspmin if u < uspmin                                         (37)
                                 ′
                                             if u′ >= uspmin & us <= uspmax
                                
                                  u
                               Q − Qsetpoint
                    ∆udroop =                                                               (38)
                                   Qdroop
                               Sr · 100
                      Qdroop =                                                              (39)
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
<!-- p.23 -->

                               Figure 2.2: Voltage Q-Droop Control

Voltage Iq-Droop

The block diagram for this option is shown in Figure 2.3. When the load option Consider reactive
power limits is enabled, the voltage limits uspmax and uspmin are considered.

The Voltage Iq-Droop control corresponds to a reactive current controller, in which the reactive
current is calculated in proportion to the deviation from the voltage set point entered in the
element.

                                         dusetpoint

                                          +        dudroop            Iq
                         usetpoint    +                      Kdroop
                                           -
                                               u
                               Figure 2.3: Voltage Iq-Droop Control

The voltage reactive current droop in p.u. is based on the rated active current of the machine
and calculated as follows:

                          u′ = usetpoint + dusetpoint − ∆udroop                            (40)
                               
                                                ′
                               uspmax if u > uspmax
                               
                                                ′
                          u = uspmin if u < uspmin                                         (41)
                                ′
                                            if u′ >= uspmin & us <= uspmax
                               
                                 u
                              Iq − Iqsetpoint
                    ∆udroop =                                                              (42)
                               Kdroop · Ipr
                                100
                     Kdroop =                                                              (43)
                              ddroop

with the reactive current setpoint:
<!-- p.24 -->

                                                    qgini · ngnum
                                     Iqsetpoint =     √                                    (44)
                                                        3 · Unom

and with the rated active current:

                                              sgn · ngnum · cosn
                                     Ipr =          √                                      (45)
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
    • sgn is the rated apparent power in MVA
    • cosn is the rated power factor

                               Figure 2.4: Voltage Iq-Droop Control
<!-- p.25 -->

The dispatched reactive current is calculated by using the nominal voltage of the connected
busbar instead of the rated voltage of the machine.

Const. Q

The Local Controller defined as “Const. Q” is typically used for smaller synchronous generators,
like the ones embedded in distribution grids, where the power factor is keep constant (“PQ”
mode). With this type of control, the user can specify the active and reactive power dispatch
of the generator. These parameters can be specificated in different ways, depending on the
selected Input Mode.

The Voltage and Angle boxes are disabled for the “Const. Q” control option. Psum and Qsum will
be controlled in unbalanced load flow.

Q(P)-Characteristic

The Q(P) characteristic is a reactive power control and follows e.g. an user-specified character-
istic as shown in Figure 2.5:

                                 Figure 2.5: Q(P)-Characteristic

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine.

Further details regarding using Q(P)-Curve object (IntQvcurve), see Technical Reference of the
Q(P)-Curve

Note: The asynchronous motor model is load oriented, the asynchronous generator model is
generator oriented, so it is recommend to define the Q(P)-Curve correspondingly in load or
generator orientation.
The Q(P) curve defines the reactive power for one unit, the reactive power is then multiplied
accordingly by the number of parallel units (ngnum) to obtain the total reactive power. In case if
<!-- p.26 -->

the curve is defined in p.u. the rated apparent power (sgn) of the asynchronous machine type
is used to converter the p.u. values into Mvar and MW values.

Const. cosphi

The local controller acts as a reactive power controller in which the reactive power setpoint is
adapted according to the active power output of the machine, such that the specified power
factor is kept constant.

For most cases, the active power setpoint does not vary during the solution, and therefore this
mode acts as a constant reactive power control (see Section 2.1.1.1). However, for the cases
where the generator is a slack, or a secondary controller is activated, or the load flow balancing
is based on distributed slack by synchronous generators, then the active power output varies
during the solution and this control mode is employed.

##### 2.1.1.2 Wind Speed Input for Wind Generators

When the synchronous generator is a wind generator (Category = Wind) an additional option
on the load flow page is available to either enter the active power directly (Active power input)
or alternatively via wind speed (Wind speed input) and a corresponding wind power curve.

The active power in MW is then calculated as follow:

                                         P = f (windspeed)                                   (46)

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

                            P max = M in( f (windspeed) or P maxuc )                         (47)

where P maxuc is the max. active power operational limit.
<!-- p.27 -->

### 2.2 Single phase machine

The AS and PQ calculation methods are based on the equivalent circuit diagram according to
Figure 1.5 or to Figure 1.6 [1]. The model equations are evaluated for steady state operating
conditions during the load flow iterations.

The main flux saturation is not supported in the single phase asynchronous machine models.
<!-- p.28 -->

## 3 Short-Circuit Analysis

In the following subsections the different types of short-circuit calculation are described.

### 3.1 Three phase machine

#### 3.1.1 VDE/IEC Short-Circuit

Asynchronous machines can be considered as one of the following in any VDE/IEC short-circuit
calculation:

    • No short-circuit contribution
    • Static converter-fed drive
    • Asynchronous machine

Additionally, machines configured as a Doubly Fed Induction Generator (DFIG) use a dedicated
model for the short-circuit calculation according to IEC60909-2016 (see Section 3.1.1.4).

The common equivalent circuit is shown in Figure 3.1.

Figure 3.1: Equivalent positive sequence circuit for use in the VDE/IEC short-circuit calculation

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                  |Z1 |
                                         X1 = q                                                (48)
                                                        2
                                               1 + (R/X)
                                         R1 = R/X · X1                                         (49)

where:

    • |Z1 | is the magnitude of the impedance in Ω
    • R/X is the R/X ratio

Details of the different configurations and the calculation of the impedance are given in the
sections below. Asynchronous machines, as well as DFIGs, are only considered for the calcu-
lation of maximum short-circuit currents in the VDE/IEC short-circuit calculation and are always
neglected when calculating minimum short-circuit currents.
<!-- p.29 -->

##### 3.1.1.1 No Short-Circuit Contribution

In this configuration, the asynchronous machine will not contribute to VDE/IEC short-circuit
calculations.

##### 3.1.1.2 Static Converter-Fed Drive

Asynchronous machines configured as a Static Converter-Fed Drive will only contribute to the
subtransient and peak short-circuit currents.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.1, is calculated as follows:

                                               1 Ur 2 · 1000
                                         |Z1 | = ·                                           (50)
                                               3     Sr
                                         R/X = 0.1                                           (51)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)

Steady-State and Breaking Current

As per IEC60909, static converter-fed drives do not contribute to breaking or steady-state cur-
rents.

Unbalanced Faults

As per IEC60909, static converter-fed drives are always neglected for unbalanced faults.

##### 3.1.1.3 Asynchronous Machine

This is the default model for asynchronous machines. It is used for motors and generators.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.1, is calculated as follows:

                                           1       Ur 2 · 1000
                                     |Z1 | =     ·                                           (52)
                                         ILR /Ir       Sr
                                   R/X = R/X                                                 (53)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)
<!-- p.30 -->

    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)

    • R/X is the R/X ratio (t:rtoxshc)

If the option Consider Transient Parameter (t:i trans) is enabled, the locked rotor current and
R/X ratio are calculated using load flow parameters, under the assumption that the slip = 1.0.
The resulting values can be accessed via the parameters t:aiazn and t:rtox.

Steady-State and Breaking Current

As per IEC60909, asynchronous machines do not contribute to steady-state currents.

The breaking current contribution is calculated as follows:
                                                            ′′
                                            Ib = µ · q · Ik                               (54)

Please refer to the corresponding IEC60909 standard for detailed information regarding the
calculation of µ and q.

Unbalanced Faults

The equivalent circuits for the negative and zero sequence are shown in Figure 3.2.

                (a) Negative sequence                                 (b) Zero sequence

Figure 3.2: Equivalent negative and zero sequence circuits for use in the VDE/IEC short-circuit
calculation

The impedance Z 2 = R2 + j · X2 is calculated as follows:

                                               Z2 = Z1                                    (55)

If the asynchronous machine is not grounded the zero sequence is considered to be open,
otherwise the impedances Z 0 = R0 + j · X0 and Z e are calculated as follows:

                                                            Ur 2 · 1000
                                   Z 0 = (r0 + j · x0 ) ·                                 (56)
                                                                Sr
                                   Z e = Re + j · Xe                                      (57)

where:
<!-- p.31 -->

    • Ur is the rated voltage in kV (t:ugn)

    • Sr is the rated apparent power in kVA (t:sgn)
    • r0 is the rated zero sequence resistance in p.u. (t:rzero)
    • x0 is the rated zero sequence reactance in p.u. (t:xzero)

    • Re is the grounding resistance in Ω (e:Re)
    • Xe is the grounding reactance in Ω (e:Xe)

##### 3.1.1.4 Doubly Fed Induction Generator

Asynchronous machines configured as Generator (e:i mot) and Doubly Fed Induction Machine
(e:idfig) will be considered as Doubly Fed Induction Generator when calculating a short-circuit
according to IEC60909-2016. Older versions of the standard will use the Asynchronous Ma-
chine model.

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.1, is calculated as follows:

                                                 √
                                                   2 · κW D · Ur
                                         |Z1 | = √                                           (58)
                                                   3 · iW D,max
                                         R/X = R/X W D                                       (59)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • κW D is the factor for the calculation of the peak current contribution (e:kWD)

    • imax,W D is the maximum instantaneous current contribution in kA (e:iWDmax)
    • R/X W D is the R/X ratio of the doubly fed asynchronous generator (e:rxWD)

Note: The factor κW D may contain effects of the converter protection system and should not
     be confused with κ used in the calculation of the peak short-circuit current.

If the Externally Modelled Unit Transformer option is used, imax,W D is referred to the HV side
of the transformer. The resulting impedance, Z 1 , is distributed as described in Section 3.1.1.5.

Breaking and Steady-State Current

For breaking and steady-state calculations, the Doubly Fed Asynchronous Generator uses the
input value for the maximum steady-state contribution e:ikWDmax in kA.

If the Externally Modelled Unit Transformer option is used, Ik,W D is referred to the HV side of
the transformer.

                                           Ik = Ib = Ik,W D                                  (60)
<!-- p.32 -->

Note: Asynchronous machines will always be neglected for the calculation of minimum short-
     circuit currents, hence the input value for the minimum steady-state contribution will not
     be used.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.
However, dedicated sets of parameters for the negative sequence impedance and zero se-
quence impedance are used.

This changes the calculation of Z 2 = R2 + j · X2 and Z 0 = R0 + j · X0 as follows:

                                                              Ur 2 · 1000
                               Z 2 = (r2,iec + j · x2,iec ) ·                               (61)
                                                                   Sr
                                                                 2
                                                              Ur · 1000
                               Z 0 = (r0,iec + j · x0,iec ) ·                               (62)
                                                                   Sr
where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)
    • r2,iec is the rated negative sequence resistance for DFIGs in p.u. (e:r2iec)
    • x2,iec is the rated negative sequence reactance for DFIGs in p.u. (e:x2iec)

    • r0,iec is the rated zero sequence resistance for DFIGs in p.u. (e:r0iec)
    • x0,iec is the rated zero sequence reactance for DFIGs in p.u. (e:x0iec)

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer as described in Section 3.1.1.5. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the asynchronous machine.

##### 3.1.1.5 Externally Modelled Unit Transformer

Input values obtained from manufacturers for Doubly Fed Asynchronous Generators are typi-
cally referred to the HV side of the generator unit transformer. In most cases, the asynchronous
machine is assumed to model the whole unit; i.e. the rated voltage of the model is equal to the
HV side of the unit transformer. However, if the network model requires the unit transformer to
be modelled separately, this option can be used to facilitate this approach.

The following conditions must be met for a transformer to be considered a unit transformer:

    • there must be exactly one transformer connected to the asynchronous machine;

    • it must be a 2-winding transformer (ElmTr2);
<!-- p.33 -->

    • it must be a 3-phase transformer; and

    • it must be explicitly marked as a unit transformer (iblock on the Short-Circuit VDE/IEC
      page).

With this option enabled and a unit transformer present, relevant equations are referred to the
HV side of the transformer and assumed to be in the following form:
                                                         2
                                                  Ur,HV
                                   Z = ZT +                    · Z AM                        (63)
                                                  Ur,LV

where:

    • Z is the impedance of the whole unit seen from the HV side of the unit transformer in Ω
    • Z T is the impedance of the unit transformer referred to the HV side in Ω
    • Ur,HV is the rated voltage on the HV side of the unit transformer in kV (t:utrn h)

    • Ur,LV is the rated voltage on the LV side of the unit transformer in kV (t:utrn l)
    • Z AM is the impedance of the asynchronous machine in Ω

Note: The impedance correction factor kT for unit transformers of Doubly Fed Asynchronous
     Generators is ignored; i.e. kT = 1.0.

#### 3.1.2 Complete Short-Circuit

By default, asynchronous machines are considered as described in Section 3.1.2.1 in the com-
plete short-circuit calculation.

For machines configured as Generator (e:i mot) and Doubly Fed Induction Machine (e:idfig),
one of the following models can be configured:

    • Equivalent synchronous machine
    • Dynamic voltage support
    • Doubly fed asynchronous generator

The common equivalent circuit is shown in Figure 3.3.

Figure 3.3: Equivalent positive sequence circuit for use in the complete short-circuit calculation
<!-- p.34 -->

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                    |Z1 |
                                           X1 = q                                             (64)
                                                          2
                                                 1 + (R/X)
                                           R1 = R/X · X1                                      (65)

where:

    • |Z1 | is the magnitude of the impedance in Ω

    • R/X is the R/X ratio

The load flow admittance Y ldf = Gldf + j · Bldf and the internal voltage U i depend on the
initialisation of the complete short-circuit and the short-circuit model used. These are calculated
as follows:

    • With load flow initialisation:
          – Asynchronous Machine

                                   Y ldf = j · Bcomp,ldf                                      (66)
                                       U i = U 1,ldf − Z 1 · (I 1,ldf − Y ldf · U 1,ldf )     (67)

          – Doubly Fed Induction Generator
                                                                I 1,ldf
                                                      Y ldf =                                 (68)
                                                                U 1,ldf
                                                        U i = U 1,ldf                         (69)

    • Without load flow initialisation:

                                                   Y ldf = 0                                  (70)
                                                              Ur
                                                     Ui = c · √                               (71)
                                                                3

where:

    • U 1,ldf is the positive sequence pre-fault voltage in kV

    • I 1,ldf is the positive sequence pre-fault current in kA
    • Bcomp,ldf is the reactive power compensation from load flow in S
    • c is the pre-fault voltage factor (Short-Circuit command input)

    • Ur is the rated voltage in kV (t:ugn)

##### 3.1.2.1 Asynchronous Machine

This is the default model for asynchronous machines. It is used for motors and generators.
<!-- p.35 -->

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.3, is calculated as follows:

                                            1       Ur 2 · 1000
                                     |Z1 | =      ·                                           (72)
                                          ILR /Ir       Sr
                                    R/X = R/X                                                 (73)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)

    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)
    • R/X is the R/X ratio (t:rtoxshc)

If the option Consider Transient Parameter (t:i trans) is enabled, the locked rotor current ILR /Ir
and R/X ratio are calculated using load flow parameters, under the assumption that the slip =
1.0. The resulting values can be accessed via the parameters t:aiazn and t:rtox.

Transient Contribution

Asynchronous machines do not contribute to transient short-circuit currents. In complete short-
circuit calculations without load flow initialisation, asynchronous machines are therefore ne-
glected.

In complete short-circuit calculations with load flow initialisation, the parametrisation becomes
completely load flow dependant. The impedance Z 1 = R1 + j · X1 , the load flow admittance
Y ldf = Gldf + j · Bldf and the internal voltage U i are calculated as follows:

                                    Y ldf = j · Bcomp,ldf                                     (74)
                                                     U 1,ldf
                                     Z1 =                                                     (75)
                                            I 1,ldf − Y ldf · U 1,ldf
                                      Ui = 0                                                  (76)

where:

    • U 1,ldf is the positive sequence pre-fault voltage in kV
    • I 1,ldf is the positive sequence pre-fault current in kA
    • Bcomp,ldf is the reactive power compensation from the load flow in S

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 3.1.1.3 are
used. For the calculation of transient contributions, the negative sequence impedance is kept
                 ′     ′′    ′′
constant; i.e. Z 2 = Z 2 = Z 1 .
<!-- p.36 -->

##### 3.1.2.2 Equivalent Synchronous Machine

Doubly fed induction generators configured using the option Equivalent Synchronous Machine
allow input of an individual transient contribution per machine, while the subtransient contribu-
tion is derived from the machines characteristics. Both contributions, subtransient and transient,
are considered as rotating contributions.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.3, is calculated as follows:
                                         √
                                             3 · |U i |
                                    c=                                                        (77)
                                              UN
                                                  1       Ur 2 · 1000
                                 |Z1 | = c ·            ·                                     (78)
                                              ILR /Ir         Sr
                              R/X = R/X                                                       (79)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)
    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)
    • R/X is the R/X ratio (t:rtoxshc)

If the option Consider Transient Parameter (t:i trans) is enabled, the locked rotor current ILR /Ir
and R/X ratio are calculated using load flow parameters, under the assumption that the slip =
1.0. The resulting values can be accessed via the parameters t:aiazn and t:rtox.

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the asynchronous machine
will not contribute more than the specified subtransient short-circuit contribution, even with a
fault at the terminals. This models the power electronic nature of the machine.

Transient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.3, is calculated as follows:
                                         √
                                           3 · |U i |
                                      c=                                                      (80)
                                            UN
                                   ′′           1        Ur 2 · 1000
                               |Zk | = c ·             ·                                      (81)
                                            ILR /Ir          Sr
                                    ′          Ur
                                |Zk | = c · √        ′
                                                                                              (82)
                                               3 · Ik
                                                                 ′′
                                                           |Zk |
                                    R1 = R/X · q                                              (83)
                                                                      2
                                                         1 + (R/X)
                                           q
                                                    2
                                                        − R1 2
                                                ′
                                    X1 =       Zk                                             (84)

where:
<!-- p.37 -->

    • Ur is the rated voltage in kV (t:ugn)

    • Sr is the rated apparent power in kVA (t:sgn)
    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)
    • R/X is the R/X ratio (t:rtoxshc)
         ′
    • Ik is the transient short-circuit contribution in kA (e:Iks)

If the option Consider Transient Parameter (t:i trans) is enabled, the locked rotor current ILR /Ir
and R/X ratio are calculated using load flow parameters, under the assumption that the slip =
1.0. The resulting values can be accessed via the parameters t:aiazn and t:rtox.

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the asynchronous machine
will not contribute more than the specified subtransient short-circuit contribution, even with a
fault at the terminals. This models the power electronic nature of the machine.

The additional dependence on the subtransient short-circuit contribution is used to keep the
resistive part of the impedance constant, so that the change in short-circuit contribution is mod-
elled as a time-dependent reactance.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 3.1.1.3 are
used. For the calculation of transient contributions, the negative sequence impedance is kept
                 ′     ′′    ′′
constant, i.e. Z 2 = Z 2 = Z 1 .

##### 3.1.2.3 Dynamic Voltage Support

Doubly fed induction generators configured using the option Dynamic Voltage Support are sim-
ilar to an Equivalent Synchronous Machine, but the transient contribution is modelled as a con-
stant current injection. The subtransient contribution is considered as a rotating contribution.

Note: This model is deprecated and will be removed in future versions. A suitable alternative is
     the Doubly Fed Asynchronous Generator.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.3, is calculated as follows:
                                         √
                                             3 · |U i |
                                    c=                                                        (85)
                                              UN
                                                  1       Ur 2 · 1000
                                 |Z1 | = c ·            ·                                     (86)
                                              ILR /Ir         Sr
                              R/X = R/X                                                       (87)

where:

    • Ur is the rated voltage in kV (t:ugn)
<!-- p.38 -->

    • Sr is the rated apparent power in kVA (t:sgn)

    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)
    • R/X is the R/X ratio (t:rtoxshc)

If the option Consider Transient Parameter (t:i trans) is enabled, the locked rotor current ILR /Ir
and R/X ratio are calculated using load flow parameters, under the assumption that the slip =
1.0. The resulting values can be accessed via the parameters t:aiazn and t:rtox.

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the asynchronous machine
will not contribute more than the specified subtransient short-circuit contribution, even with a
fault at the terminals. This models the power electronic nature of the machine.

Transient Contribution

The transient contribution is modelled as a constant current injection, i.e. |Z1 | = ∞. For more
information, see Section 3.1.2.5.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 3.1.1.3 are
used. For the calculation of transient contributions, the negative sequence impedance is kept
                 ′     ′′    ′′
constant, i.e. Z 2 = Z 2 = Z 1 .

##### 3.1.2.4 Doubly Fed Asynchronous Generator

This is the dedicated model for doubly fed induction generators. The subtransient contribution
is considered as a rotating contribution and the transient contribution is modelled as a constant
current injection.

Subtransient Contribution

The impedance Z 1 = R1 + j · X1 , as shown in Figure 3.3, is calculated as follows:
                                             √
                                               2 · κW D · Ur
                                     |Z1 | = √                                                (88)
                                               3 · iW D,max
                                         R/X = R/X W D                                        (89)

where:

    • Ur is the rated voltage in kV (t:ugn)
    • κW D is the factor for the calculation of the peak current contribution (e:kWD)
    • imax,W D is the maximum instantaneous current contribution in kA (e:iWDmax)

    • R/X W D is the R/X ratio of the doubly fed asynchronous generator (e:rxWD)
<!-- p.39 -->

Note: The factor κW D may contain effects of the converter protection system and should not
     be confused with κ used in the calculation of the peak short-circuit current.

If the Externally Modelled Unit Transformer option is used, imax,W D is referred to the HV side
of the transformer. The resulting impedance Z 1 is distributed as described in Section 3.1.1.5.

Transient Contribution

The transient contribution is modelled as a constant current injection, i.e. |Z1 | = ∞. For more
information see Section 3.1.2.5.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 3.1.1.3 are
used. However, dedicated sets of parameters for the negative sequence impedance and zero
sequence are used.

This changes the calculation of Z 2 = R2 + j · X2 and Z 0 = R0 + j · X0 as follows:

                                                              Ur 2 · 1000
                               Z 2 = (r2,iec + j · x2,iec ) ·                              (90)
                                                                   Sr
                                                                 2
                                                              Ur · 1000
                               Z 0 = (r0,iec + j · x0,iec ) ·                              (91)
                                                                   Sr
where:

    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)
    • r2,iec is the rated negative sequence resistance for DFIGs in p.u. (e:r2iec)

    • x2,iec is the rated negative sequence reactance for DFIGs in p.u. (e:x2iec)
    • r0,iec is the rated zero sequence resistance for DFIGs in p.u. (e:r0iec)
    • x0,iec is the rated zero sequence reactance for DFIGs in p.u. (e:x0iec)

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of
the transformer and is distributed as described in Section 3.1.1.5. The zero sequence is not
distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the asynchronous machine.
<!-- p.40 -->

##### 3.1.2.5 Constant Current Injection

When modelled as constant current injections, asynchronous machines contribute an additional
fixed positive sequence current at their terminals. The magnitude of this current depends on the
voltage dip after the short-circuit calculation has been performed with only rotating machines
participating. The angle of the current is chosen so that the additional voltage at the fault
location, caused by the current injection, is in phase with the pre-fault voltage.

The corresponding equivalent circuit is shown in Figure 3.4.

Figure 3.4: Equivalent positive sequence circuit for constant current injections used in the com-
plete short-circuit calculation

The magnitude of the injected current, |∆I1 |, is calculated as follows:

                                       |U 1,ldf | − |U 1,rot |
                              ∆u1 =
                                                 Ur
                                       (
                                         K · ∆u1 · Ir if K · ∆u1 < imax
                             |∆I 1 | =                                                      (92)
                                         imax · Ir          if K · ∆u1 ≥ imax

where:

    • imax is the maximum current injection in p.u. (e:imax)
                                               √
    • Ir is the rated current in kA (Ir = Sr /( 3 · 1000 · Ur ))

    • Sr is the rated apparent power in kVA (t:sgn)
    • Ur is the rated voltage in kV (t:ugn)
    • U 1,ldf is the positive-sequence pre-fault voltage in kV
    • U 1,rot is the retained positive-sequence voltage from rotating machines in kV

    • K is a scaling factor (e:K )

Note: The voltages are always measured at the machine terminal, including when the Exter-
     nally Modelled Unit Transformer option is enabled.

The calculated voltage dip ∆u1 and the magnitude of the infeed ∆i1 = |∆I 1 |/Ir are also avail-
able as calculation parameters, as shown in Table 3.1.
<!-- p.41 -->

           Table 3.1: Additional calculation parameters for constant current injections

                Parameter       Description                                   Unit
                du1ss           Subtransient voltage dip, pos. sequence       p.u.
                du1s            Transient voltage dip, pos. sequence          p.u.
                di1ss           Subtransient current infeed, pos. sequence    p.u.
                di1s            Transient current infeed, pos. sequence       p.u.

Voltage Deadband

Additionally, a voltage deadband for the current injection can be enabled. This expands the
calculation of |∆I1 | to the following:

                                      Uref − |U 1,rot |
                              ∆u1 =
                                            Ur
                                      
                                      0
                                                         if ∆u1 ≤ 0
                             |∆I 1 | = K · ∆u1 · IN       if K · ∆u1 < imax                   (93)
                                      
                                       imax · IN          if K · ∆u1 ≥ imax
                                      

where:

    • Uref is the reference voltage for the deadband in kV
         – From pre-fault voltage: Uref = |U 1,ldf | − uDB · UN
         – From nominal voltage: Uref = (1 − uDB ) · UN
    • uDB is the voltage deadband in p.u. (e:uDeadband)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)

Note: The calculation parameters du1ss and du1s from Table 3.1 always show the voltage dip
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
circuit as described in Equation 93. Subsequent iterations adjust the magnitude of the injected
current |∆I 1 | so that the following two conditions are satisfied:
                                    0 ≤ |∆I 1 | ≤ ∆I1,max                                     (94)
                                 |I 1 | = U 1 · Y ldf + ∆I 1 ≤ imax · Ir                      (95)
where:
<!-- p.42 -->

     • ∆I1,max is the maximum current injection according to Equation 93
     • I 1 is the positive-sequence contribution of the static generator in kA
     • U 1 is the positive-sequence voltage in kV
     • Y ldf is the load flow admittance in S
     • imax is the maximum current injection in p.u. (e:imax)
                                                √
     • Ir is the rated current in kA (Ir = Sr /( 3 · 1000 · Ur ))
     • Sr is the rated apparent power in kVA (t:sgn)
     • Ur is the rated voltage in kV (t:ugn)

Note: The iterative process only adapts the magnitude of the injected current, |∆I 1 |, not the
     phase angle.

The calculated maximum injection ∆i1,max = |∆I 1,max |/IN and an indication whether the injec-
tion was limited are available as calculation parameters, as shown in Table 3.2.

Table 3.2: Additional calculation parameters for constant current injections for current iteration

            Parameter        Description                                            Unit
            di1ssmax         Maximum subtransient current infeed, pos. sequence     p.u.
            di1smax          Maximum transient current infeed, pos. sequence        p.u.
            icursslim        Subtransient current limited
            icurslim         Transient current limited

The possible values for the limiting parameters are as follows:

 −1: in lower limit, i.e. |I 1 | = U 1 · Y ldf
    0: not limited , i.e. |I 1 | = U 1 · Y ldf + ∆I 1,max
    1: in upper limit, i.e. |I 1 | = imax · Ir

#### 3.1.3 ANSI Short-Circuit

Asynchronous machines in any configuration are represented by the equivalent circuit shown in
Figure 3.5 in the ANSI short-circuit calculation.

    Figure 3.5: Equivalent positive sequence circuit for use in the ANSI short-circuit calculation
<!-- p.43 -->

The impedance Z 1 = R1 + j · X1 is calculated as follows:

                                                    1      Ur 2 · 1000
                                   |Z1 | = k ·           ·                                  (96)
                                                 ILR /Ir       Sr
                                                   |Z1 |
                                    X1 = q                                                  (97)
                                                   2
                                          1 + (R/X)
                                    R1 = R/X · X1                                           (98)

where:

    • k is a motor size dependent scaling factor
    • Ur is the rated voltage in kV (t:ugn)
    • Sr is the rated apparent power in kVA (t:sgn)

    • ILR /Ir is the locked rotor current in p.u. (t:aiaznshc)
    • R/X is the R/X ratio (t:rtoxshc)

For more information regarding the motor size dependent scaling factor, please refer to the
corresponding ANSI or IEEE standards.

Momentary Current Contribution

For the calculation of momentary currents, the model is considered as described above.

Interrupting Current Contribution

For the calculation of interrupting currents, the model is considered as described above.

30-Cycle Current Contribution

For the calculation of 30-cycle currents, the model is neglected.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models described in Section 3.1.1.3 are
used.

#### 3.1.4 IEC 61363

Asynchronous machines in any configuration are considered as Equivalent Motors in the IEC61363
short-circuit calculation. Please refer to the standard for further information.
<!-- p.44 -->

### 3.2 Single phase machine

The single phase machine is supported only in the complete short-circuit calculation.

#### 3.2.1 Complete Short-Circuit

The short circuit model for the single phase asynchronous machine is very similar to the model
used for the three phase calculation described in Section 3.1.2.1.
<!-- p.45 -->

## 4 Harmonics and Flicker

### 4.1 Three-Phase Machine

The asynchronous machine model for harmonic analysis can directly be derived from the equiv-
alent circuits according to Figures 1.1 to 1.4 if the option Consider Transient Parameter is se-
lected. Otherwise, the input data for the locked rotor current ratio and the R/X locked rotor ratio
are being used for calculating the impedances. In this case the effect of slip dependence is
neglected in the model. The impedance calculation is done analogue to what is described in
Section 3.1.2 and shown in Figure 4.1.

                        Figure 4.1: Harmonic load flow impedance model

The per unit values of the inductances and reactances are equivalent for frequency f equal to
the base frequency fbase = fnom :
                                                        
                 ω       L      Ω       2·π·f       L      Ω       f
           x=        ·              =             ·           =        · l = l p.u.     (99)
                ωbase Lbase     Ω     2 · π · fnom Lbase   Ω     fnom

The impedances in the harmonic analysis functions have frequency dependent reactances due
to the change in frequency in the term ωnom · L. It is additionally possible to consider the
frequency dependency of the inductances l(f ) and resistances r(f ):
                                                        f
              z(f ) = r(f ) + ȷ · x(f ) = r(f ) + ȷ ·      · l(f ) = r(f ) + ȷ · h · l(f ) (100)
                                                      fnom
where h = f /fnom is the harmonic order.
This frequency dependency of the impedance can be considered by using characteristics. Sev-
eral types of characteristics can be applied to the resistances and reactances shown in the
Harmonic calculation tab of TypAsmo:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)
    • Matrix Characteristic (ChaMat)

For example, when using the vector characteristic, values for the resistance can be entered
for predefined frequencies (defined through a frequency scale). When using the frequency
polynomial characteristic, the stator resistance can be made frequency dependent using the
parameters a and b according to the functions:
                                                                             
                                                                            b
                       r1 (f ) = r1 · k(f ) = r1 · (1 − a) + a · (f /fnom )
                                                                                    (101)
                                                                            b
                       r1 (f ) = r1 · k(f ) = r1 · 1 + a · ((f /fnom ) − 1)

If the constant P Q model has been used, then internally a parallel susceptance is connected to
the machine (Figure 4.2).
<!-- p.46 -->

                                Figure 4.2: DIgSILENT PQ model

The value of the susceptance is calculated from the reactive power compensation as follows:
                                                     qcomp
                                         bcomp =                                           (102)
                                                   |us |2 · Sr

where us is the positive sequence terminal voltage and Sr is the rated apparent power of the
machine in MVA. The susceptance is multiplied with the harmonic order when used in the har-
monic analysis.

For higher frequencies, the asynchronous machine impedance corresponds to the subtransient
value. Only for frequencies around fundamental frequency, the actual slip dependence is impor-
tant. The accurate representation is especially required for sub-synchronous resonance studies
or self-excitation studies of asynchronous machines.

#### 4.1.1 Flicker

If a Flicker Contribution is selected, the model is considered to be a constant current source in
the positive sequence system. For the negative and zero sequence system, the standard model
impedance is used (i.e. the z2,z0 model).

### 4.2 Doubly Fed Induction Machine

For frequency sweep calculation the DFIG machine is represented by an Impedance model.
This impedance is calculated according to Section 3.1.2.

In addition to the Impedance model (equivalent to the model described in 3.1.2), two additional
models are available for harmonic load flow calculation: Norton Equivalent and Ideal Current
Source.

The equivalent circuits of Impedance and the Norton Equivalent model for harmonics are shown
in Figures 4.1 and 4.3, respectively.

                    Figure 4.3: Harmonic load flow Norton equivalent model

For the two current source models, the harmonic currents can be defined in an Harmonic
Sources TypHmccur object. The spectrum of harmonic infeeds may be entered according to
<!-- p.47 -->

one of the options: balanced, unbalanced or according to IEC 61000. The harmonic currents
given in the harmonic voltage source object can be referred to the fundamental or rated current
of the asynchronous machine. If Rated Current is selected then the phase angle is used from
the initial bus voltage angle obtained from load flow. More information regarding the definition
of harmonic current sources can be found in the corresponding chapter of the User Manual.

#### 4.2.1 Flicker

Independent of the selected Harmonic Model (Current Source, Norton Equivalent), the model
is always considered to be a constant current source in the positive sequence system. For
the negative and zero sequence systems, the Norton Equivalent model is used without any
harmonic current injection (i.e. the z2,z0 model).
Note: The different representations of the asynchronous machine (as a current source in the
flicker calculation and as a voltage source in harmonics) mean that some calculation results,
such as Pst20 cont, will not be able to be back-calculated from values displayed in the single-
line diagram.
<!-- p.48 -->

### 4.3 Single-Phase Machine

The single-phase asynchronous machine model for harmonic analysis is the similar to the three
phase model described in Section 4.1, with the difference that if the option Consider Transient
Parameter is selected, the model is derived form the equivalent circuits according to Figure 1.5
or to 1.6.
<!-- p.49 -->

## 5 Stability/Electromagnetic Transients (RMS/EMT Simulation)

### 5.1 Three phase machine

#### 5.1.1 General Equations

The dynamic models for RMS (stability) and EMT-simulations can be derived from the equivalent
circuits according to Figure 1.1 to Figure 1.4.

The PowerFactory RMS model uses the rotor fluxes as state variables. The EMT model, in
addition to the rotor fluxes, uses the stator currents. This choice leads to the best decomposition
of time frames and has therefore the best numerical properties.

The voltage equations of an asynchronous machine model with a number of n R-L rotor-loops
expressed in an arbitrary rotating reference frame where ω is unspecified are the following:

                                             1 dψ S      ω
                            uS = rS · iS +     ·     +j    · ψS                              (103)
                                            ωn dt       ωn
                                             1 dΨR       ω − ωR
                             0 = rR · i R +     ·     +j        · ΨR                         (104)
                                            ωn    dt       ωn
where:
   • ΨR is a rotor flux vector of dimension equal to the number of rotor-loops n (refer to Section
     5.1.1.1-5.1.1.3);
    • iR is a rotor-current vector of dimension n; and
    • rR is a n×n resistance matrix;
    • uS , iS and ψ S are stator voltage, current and flux;

    • ωn = d dt
             phi
                 = 2 · π · f nom is nominal angular frequency;
    • ωR is rotor speed.

Note that a bold letter represents a vector or a matrix.

The flux linkage equations are the following:

                                     ψ S = xSS · iS + xTSR · iR                              (105)
                                     ΨR = xRS · iS + xRR · iR                                (106)

For formulating the asynchronous machine equations with stator current and rotor flux as state
variables, the flux linkage equations must be solved for the non-state variables, which are stator
flux and rotor currents.

Equation 106 can be expressed as:

                                 iR = −x−1               −1
                                        RR · xRS · iS + xRR · ΨR                             (107)

and when substituted into equation 105, the following is obtained for the stator flux:

                                   ψ S = x′′ · iS + xTSR x−1
                                                          RR · ΨR                            (108)
<!-- p.50 -->

where :

                                     x′′ = xSS − xTSR · x−1
                                                         RR · xRS                           (109)

If equation 108 is substituted into equation 103, the stator-voltage equation results in:
                                                                                ′′
                                    ω               x′′ diS    ω            1 dψ
                 uS = rS · iS + j      · x′′ · iS +    ·    +j    · ψ ′′ +    ·             (110)
                                    ωn              ωn dt      ωn          ωn dt

where the subtransient flux is defined as:

                                         ψ ′′ = xTSR · x−1
                                                        RR · ΨR                             (111)

Main flux saturation is not represented in the model.

##### 5.1.1.1 Single Cage Model

The flux-linkage and the resistance matrices of the single cage model according to Figure 1.1
can be expressed as follows:

                                           xSS = xS + xm                                    (112)
                                           xTSR = xm                                        (113)
                                           xRS = xm                                         (114)
                                           xRR = xrA + xm                                   (115)
                                            rR = RrA                                        (116)

where:
   • xm is the magnetising reactance in p.u.;
    • xs is stator reactance in p.u.;

    • xrA is rotor reactance in p.u..

##### 5.1.1.2 Squirrel Cage Model

The flux-linkage and the resistance matrices of the squirrel cage rotor model according to Figure
1.2 are the following:

                        xSS = xS + xm                                                       (117)
                        xTSR = xm
                                          
                                        xm                                                  (118)
                                
                                 x
                        xRS = m                                                             (119)
                                 xm
                                                                     
                                 xrA1 + xrA0 + xm       xrA0 + xm
                        xRR =                                                               (120)
                                    xrA0 + xm        xrA2 + xrA0 + xm
                                                            
                                 RrA0 + RrA1        RrA0
                          rR =                                                              (121)
                                    RrA0         RrA0 + RrA2
<!-- p.51 -->

##### 5.1.1.3 Double Cage Model

The flux-linkage and resistance matrices of the double cage model with three R-L-rotor loops
according to Figure 1.4 are the following:

    xSS = xS + xm                                                                               (122)
    xTSR = xm
                             
                     xm    xm                                                                   (123)
            
             xm
    xRS = xm                                                                                  (124)
             xm
                                                                                           
             xrA1 + xrA0 + xrm + xm       xrA0 + xrm + xm                       xrm + xm
    xRR =        xrA0 xrm + xm         xrA2 + xrA0 xrm + xm                    xrm + xm       (125)
                     xrm + xm                 xrm + xm                       xrB + xrm + xm
                                                
             RrA0 + RrA1         RrA0          0
      rR =     RrA0          RrA0 + RrA1      0                                               (126)
                   0               0         RrB

#### 5.1.2 RMS Model

The available currents and voltages from the RMS simulation are referred to the global reference
system ωref (fixed to the rotor of the reference machine). If the global reference system is
used, ω becomes ωref in Equations 103 and 104 and the ratio ωref /ωn is equal to the speed
(frequency) of the reference machine fref .

For the stability analysis, a reduced asynchronous machine model is used in which the stator
transients are neglected. This is done in accordance with the steady state models of some of
                                                                              dψ
the elements used in stability analysis. After neglecting the term containing dtS from equation
103, the following equation for the stator voltage is being obtained:
                                               ωref                ωref
                            uS = rS · iS + j        · x′′ · iS + j      · ψ ′′                  (127)
                                                ωn                  ωn
This is a voltage-behind-reactance representation of the equivalent circuit. The subtransient
voltage is here defined as:
                                                   ωref
                                         u′′ = j        · ψ ′′                                  (128)
                                                    ωn

The internal parallel shunt compensation susceptance bcomp (Figure 4.2) is defined as a signal
and its value can be regulated using a DSL model (it is initialised from the load flow calculation
according to equation 102).

In the case of unbalanced RMS simulation, additionally the negative sequence, the zero se-
quence and neutral equations (if neutral is connected) have to be satisfied.

The negative sequence equations take into account the negative sequence impedance z 2 which
is slip dependent and it is calculated according to the equivalent circuit diagrams in Figure 1.1 to
Figure 1.4 where the rotor resistance is divided by an equivalent slip of 2 − slip (the normalised
difference between the air-gap MMF and the rotor speed in the negative sequence system is
2 − slip (Chapter 9.3 of [2])). The negative sequence equation is given in Equation 129.
                                                       us2
                                               is2 =                                            (129)
                                                       z2
<!-- p.52 -->

If the Connection of the machine is set to YN (type parameter nslty), the zero sequence
impedance can be entered z0 = rzero + ȷ · xzero. For Y N connections, the internal grounding
impedance and neutral connection information can be defined in the Grounding/Neutral Con-
ductor tab of the Basic Data page of ElmAsm.

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
        In this case there is need only for zero sequence equations:
                                          us0 = z 0 · is0 + 3 · z e · is0                      (130)
                                                                                               (131)

    • N-connection at terminal (ABC-N)
        When a neutral conductor is connected, zero sequence and equations for the neutral are
        required. Here two sub-cases are possible:
          – Internal grounding impedance not connected
                                                 us0 = z 0 · is0 + un                          (132)
                                                   0 = 3 · is0 + in                            (133)

          – Internal grounding impedance connected
                                              us0 = z 0 · is0 + un                             (134)
                                               un = z e · (3 · is0 + in )                      (135)

    • N-connection at separate terminal (internal grounding impedance is never connected)
                                              us0 = z 0 · is0 + un                             (136)
                                                0 = 3 · is0 + in                               (137)

The complex value z e is the internal grounding impedance calculated from the absolute values
Re and Xe using the base impedance Zb as:
                         z e = (Re + ȷ · Xe)/Zb                             p.u.               (138)
where Zb = ugn2 /sgn (ugn is the rated voltage of the machine and sgn is the rated apparent
power).

#### 5.1.3 EMT Model

In the EMT model, PowerFactory uses a stationary reference frame (ω = 0) for expressing the
stator equation. The rotor variables are expressed in the synchronous reference frame rotating
with nominal frequency ωn . This means that the rotor terms in the stator voltage equation will
be referred to the stationary reference frame. For this transformation the angle phi is used. It is
initialised with 0 rad and is rotating with the nominal angular frequency ωn = d dt
                                                                                 phi
                                                                                     = 2 · π · f nom.

The stator voltage equation in the EMT case can be similarly deducted as for the RMS case
and has the following form:
                                                                          ′′
                                                                             !
                                 1 d(x′′ · iSαβ )     ωn           1   dψ
            uSαβ = rS · iSαβ +     ·              + j    · ψ ′′ +    ·         · ejphi (139)
                                ωn      dt            ωn          ωn dt
                                     1 d(x′′ · iSαβ )
                    = rS · iSαβ +      ·              + u′′αβ                                  (140)
                                    ωn      dt
<!-- p.53 -->

The last equation corresponds to a voltage-behind-reactance equivalent circuit, with the follow-
ing definition for the subtransient voltage:
                                                      ′′
                                                         !
                                  ′′         ′′  1 dψ
                                 uαβ = j · ψ +     ·       · ejphi                        (141)
                                                ωn dt

Same as for the RMS simulation, if the Connection is set to YN (type parameter nslty), the
zero sequence parameters can be entered and the internal grounding impedance and neutral
connection information can be defined. The internal grounding parameters are calculated using
the internal grounding impedance ze calculated in Equation 138. The resistance is obtained as
re z = ze .r and the inductance as le z = ze .i/(2 · π · fnom ).

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
        In this case there is need only for a zero sequence equation:
                                                                                      dis γ
                            us γ = (r0 z + 3 · re z ) · is γ + (l0 z + 3 · le z ) ·               (142)
                                                                                       dt

    • N-connection at terminal (ABC-N)
        When a neutral conductor is connected, a zero sequence and an equation for the neutral
        are required. Here two sub-cases are possible:
          – Internal grounding impedance not connected
                                                                       dis γ
                                         us γ = r0 z · is γ + l0 z ·         + un                 (143)
                                                                        dt
                                            0 = 3 · is γ + in                                     (144)

          – Internal grounding impedance connected
                                                            dis γ
                              us γ = r0 z · is γ + l0 z ·         + un                            (145)
                                                             dt                              
                                                                             dis γ   din
                                un = re z · (3 · is γ + in ) + le z · 3 ·          +              (146)
                                                                              dt      dt

    • N-connection at separate terminal (internal grounding impedance is never connected)
                                                                    dis γ
                                      us γ = r0 z · is γ + l0 z ·         + un                    (147)
                                                                     dt
                                         0 = 3 · is γ + in                                        (148)

For the case when a PQ Bustype is selected (Load Flow page), a capacitance is calculated
for the internal reactive power compensation as ccomp = bcomp /(2 · π · Fnom ) (based on Figure
4.2 and equation 102 where Fnom is the nominal frequency in Hz). The current flowing through
the machine is then equal to the current flowing through the element minus the current flowing
through the capacitance iccomp αβ = ccomp · d uSαβ /dt.

#### 5.1.4 Mechanical Equations

The model is completed by the mechanical equation:
                                                 d ωm
                                        Jtot ·        = Me − Mm                                   (149)
                                                  dt
where:
<!-- p.54 -->

    • Jtot is the total inertia in kgm2 ;

    • Me is the electrical torque in Nm;
    • Mm is the mechanical torque in Nm;
    • ωm is the angular frequency of the rotor in mechanical rad/s.

The rated mechanical torque is defined as:
                                pgn          pgn                        pgn
                      xmtn =        =                   =         ωn                      (150)
                                ωm    ω0m · (1 − slipn)                · (1 − slipn)
                                                                 nppol

where:
   • pgn is the rated mechanical power of the machine;

    • ω0m is the angular frequency of the rotor in mechanical rad/s based on synch. speed;
    • ωn is the nominal electrical frequency of the network in rad/s;
    • nppol is the number of pole-pairs;

    • slipn is the nominal slip.

The mechanical equation for motors gets the following form if the rated mechanical torque is
used as base:
                      Jtot   ωn   d speed            d speed
                           ·    ·         ≡ tagtot ·         = −xme − xmt                 (151)
                     xmtn nppol      dt                 dt

where:
   • tagtot is the total acceleration time constant in s;
    • xme is the electrical torque in p.u.;
    • xmt is the mechanical torque in p.u.;

    • speed is the speed in p.u.

The electrical torque is based on the rated mechanical power and is calculated as:

                         xme = (iS .r · ψ S .i − iS .i · ψ S .r)/(cosn · ef f ic/ωn )     (152)

where:
   • cosn is the rated power factor;
    • ef f ic is the efficiency at rated operation in p.u.

The total inertia Jtot consists of two parts: the inertia defined in the type and the mechanical
load defined in the machine, calculated as follows:
                                                             2
                                       Jtot = Jtype + Jme · gratio                        (153)

where:
   • Jtype is the inertia defined in the type;

    • Jme is the inertia of the mechanical load defined in the machine;
    • gratio is the gearbox ratio.
<!-- p.55 -->

It follows that the total acceleration time constant tagtot is:
                                                              2
                                   tagtot = tagtype + tagm · gratio                           (154)
where:
    • tagtype is the acceleration time constant from the type;
    • tagm is the acceleration time constant associated to the mechanical load in the machine

And the conversion between the type inertia and the type acceleration time constant is then:

                                                  tagtype · pgn
                                  Jtype =                         2                         (155)
                                                              ωn
                                            (1 − slipn) ·
                                                             nppol

The slip is calculated as follows (fe is the electrical frequency at the connection terminal):
                              
                               (1 − speed/fe ) · 100 % RMS simulation
                      slip =                                                                   (156)
                                  (1 − speed) · 100       % EMT simulation
                              

##### 5.1.4.1 Mechanical Torque

Mechanical loads can be defined in PowerFactory by connecting a so-called mdm model (motor-
driven machine) to the input xmdm of the asynchronous machine. Such an external mdm model
can either be defined by a DSL-model or by one of the already available models (MDM 1,
MDM 3 or MDM 5). If no separate mdm model is defined, the asynchronous machine uses the
speed-torque characteristic of the built-in mdm model.

When a generator is defined, the turbine power pt is being initialised using the initial value of
xmt (which is initialised as xmt = −xme). If no external pt is defined, then the mechanical
power remains constant during the simulation (the mechanical power remains constant and
the torque changes). During the simulation, the mechanical torque of the generator is being
updated from pt only if speed > 0.001p.u.. The turbine power pt is based on the active power
pgn and synchronous speed.

The calculation of the mechanical torque xmt depends on if the machine is defined as a motor
or as a generator and from the connected external signals:
                    pt
                         · speedn   p.u. for generators or pt connected
                  speed
           
           
           
           
           
     xmt =              xmdm         p.u. for motors with connected external mdm       (157)
           
           
           
           
           
               mdmlp · speedmdmex p.u. for motors with internal (build in) mdm
           

where mdmlp and mdmex are the proportional factor and the exponent of the built-in motor-
driven machine characteristic.

##### 5.1.4.2 Speed input

If the speed of the machine is provided through the speedIn input signal, the internal mechanical
equation (where speed is calculated) is ignored and the speed state variable is set to the value
of the input signal speed = speedIn).
<!-- p.56 -->

#### 5.1.5 Main Flux Saturation

Figure 5.1 shows a main flux saturation curve (full line). For the asynchronous machine this is
the no-load saturation curve measured at synchronous speed. The linear line represents the
air-gap line. The degree of saturation is the deviation of the no-load characteristic curve from
the air-gap line.

                                  Figure 5.1: No-load saturation

The saturation curve of the main flux for TypAsmo can be defined by a:

    • Quadratic function using parameters SG10 and SG12;
    • Exponential function using parameters SG10 and SG12;
    • smoothed curve with point-pairs of T erminal V oltage and N o Load Current using Tabular
      input.

In all cases, a saturation factor ksat is obtained with which the saturated magnetizing reactance
can be calculated:
                          xmsat = xm · ksat                                p.u.             (158)

There is no distinction made between the unsaturated magnetisation reactance xm , in d- and
q-axis (no saliency is considered for the rotor). Consequently, the no-load saturation function is
considered to be representative for the total main flux.

For the RMS simulation, the flux magnitude is calculated using the electrical frequency fe of the
connected terminal as:
                             um = us − (rs + ı · (xs + xstadd ) · fe ) · is                 (159)
                                    um
                             ψM =                                                           (160)
                                   ı · fe
In the EMT model, the flux magnitude is calculated from the magnetisation flux :
                              ψ m = ψ S − (xs + xstadd ) · is αβ · e−ı·φ                    (161)
                              ψM = ψ m                                                      (162)
<!-- p.57 -->

where ψ S is defined in equation 108.

##### 5.1.5.1 Quadratic and Exponential functions

The functions can be defined by specifying the currents i1.0p.u. and i1.2p.u. that are needed to
obtain values of 1 p.u. and 1.2 p.u. respectively, of the rated voltage under no-load conditions.
With these values the parameters SG10 and SG12 are calculated as follows:
                                                         i1.0
                                         SG10        =        −1                           (163)
                                                          i0
                                                           i1.2
                                         SG12        =            −1                       (164)
                                                         1.2 · i0

    • Quadratic:
      Based on the two parameters SG10 and SG12, a quadratic approximation is applied and
      the csat coefficient is calculated as:

                                     
                                       Bg (ψM − Ag )2
                                                                    if ψM > Ag
                                     
                                     
                                     
                              csat =        ψM                                             (165)
                                     
                                     
                                             0                      else
                                     

      where:
                                                            r
                                                                 SG12
                                                     1.2 − 1.2 ·
                                                                 SG10
                                         Ag    =          r                                (166)
                                                                SG12
                                                      1 − 1.2 ·
                                                                SG10
                                                       SG10
                                         Bg    =                                           (167)
                                                     (1 − Ag )2

    • Exponential:
      Based on the same parameters SG10/SG12, an exponential approximation is applied and
      the csat coefficient is calculated as:

                                                                  exp
                                              csat   =    SG10 · ψM                        (168)

      where:
                                                     ln(1.2 · SG10/SG12)
                                    exp        =                                           (169)
                                                             ln(1.2)

The saturation factor ksat is calculated using the csat coefficient as:
                                                            1
                                          ksat       =                                     (170)
                                                         1 + csat

##### 5.1.5.2 Tabular Input

The data from a no-load test measurement on the machine can be entered in a table using the
measured data for the Terminal Voltage and No Load Current.
<!-- p.58 -->

As in the case of the curves for the slip dependencies, a rounded curve, using the curve smooth-
ing factor satSmoothF ac in %, is created from the entered data. The curve is piecewise linear
where the corner points of the given intervals are rounded using a trigonometric function inter-
polation. The range around the corners which are rounded is defined by the percentage entered
in the curve smoothing factor.

For a certain amplitude of the magnetizing flux (approximated by using the magnetizing voltage),
a value for the current icurve = f (ψM ) is being read from the curve. The saturated value of the
magnetizing reactance is then calculated as:

                                      ψM
                           xmsat =                                     p.u.                 (171)
                                     icurve

The saturation factor can be calculated using Equation 158.

#### 5.1.6 Initialization

All state variables of the model are initialized from a preceding load flow calculation so that a
simulation starts from a steady state condition.

If the default orientation of the asynchronous machine is set to Motor, the mechanical load
torque xmdm is initialized. In case of Generator orientation, the turbine power pt is used for
establishing the active power balance of the model.

In case of a running machine, the proportional factor mdmlp of the built-in mdm or analogous
factors of separately modelled motor-driven machines are calculated during the initialization
process. In case of a disconnected machine, e.g. if a motor start-up is simulated, the user-
defined variable of the input dialog is used instead.

#### 5.1.7 Additional functionality of the RMS and EMT simulations

The functionality of the asynchronous machine models can be extended for the RMS and EMT
simulations by using several predefined parameters/signals that the user can change during the
simulation.

Here is a list and description of the additional parameters/signals:

    • The parameter addmt (in p.u.) is an additional mechanical torque which is added to the
      mechanical torque.

    • The parameter xstadd (in p.u.) is additional stator reactance added to the stator reactance.
      This parameter is used by the Motor Starting Command.
    • The parameter rradd (in p.u.) is additional rotor resistance added to the rotor resistance.
      This parameter is used by the Motor Starting Command. Also it is being used in the Load
      Flow calculation when with Variable Resistance machine type is defined (Basic Data page
      of the element).
    • The parameter xradd (in p.u.) is additional rotor reactance added to the total rotor reac-
      tance.

Initially these parameters are set to 0 so that they do not have any influence on the simula-
tion and can be changed by DSL parameter events. All these parameters can be plotted and
monitored during the RMS/EMT simulation.
<!-- p.59 -->

#### 5.1.8 DFIG model

In the doubly fed induction machine model, the model is mostly identical to what is described in
Section 5.1.1. The power converter injecting controllable voltage at slip frequency to the rotor
has been simplified. The configuration of the asynchronous machine with doubly fed induction
machine option is shown in Figure 5.2. The rotor voltages and the reactive current of the grid-
side converter can be controlled.

             Figure 5.2: Configuration of the DFIG with simplified power converter

Taking into account the controllable rotor voltage in Equation 104, the following rotor voltage
equation is obtained (Figure 5.3.):

                                               1 dΨR     ω − ωR
                           uvsc = rR · iR +      ·    +j        · ΨR                       (172)
                                              ωn   dt      ωn
where the rotor voltage uvsc is equal to the voltage source converter voltage uvsc = usr + ȷusi .
The voltages usr and usi are input signals which can be used to control the rotor voltage.

If the option Effect of frequency variation (available on the Advanced tab of the RMS-Simulation
page of the TypAsmo edit dialog) is disabled, it is assumed that the frequency changes are
small and don’t have a big effect on the stator voltage (the frequency is kept constant ωref = ωn
in Equations 127 and 128). Else, the effect of frequency variation on the stator voltage is taken
into account.

                   Figure 5.3: Asynchronous machine part of the DFIG model

The variables of the machine (currents, voltages,...) are expressed in a synchronous reference
frame rotating with the global system reference (usually fixed to the rotor of the reference ma-
chine). The variables can be expressed in the rotor reference frame by shifting them using the
rotating angle phim . This angle is initialised to zero, and its rotation depends on the speed of
the machine i.e. its derivative is initialised and calculated as:
                    d phim
                           = 2 · π · frnom · (speed − fref )                               (173)
                       dt
<!-- p.60 -->

The variables are shifted to this reference frame by multiplying them with the transformation
e−ȷ·phim . The output signals ird and irq are calculated using the internal rotor currents iR as:

                                     ird + ȷ irq = iR · e−ȷ·phim                            (174)

The calculation quantities urd and urq are similarly calculated as:

                              urd + ȷ urq = (usr + ȷ usi) · e−ȷ·phim                        (175)

The phase currents and voltages ira, irb, irc, ura, urb and urc are calculated from ird, irq, urd
and urq using the inverse Clarke transformation.

Neglecting the losses, the active power of the stator pS and rotor pR can be expressed as:
                                                 stotal .r
                                         pS =                                               (176)
                                              1 − slip/100
                                         pR = −pS · slip/100                                (177)

where stotal = ut · i∗t is the total apparent power expressed through the terminal voltage and
current.

Since the power converter model has been simplified, the active power flowing out of the grid-
side converter is equal to the rotor active power pgrid = pR . The apparent power of the grid-side
converter can be expressed as:

                                    sgrid = pgrid − ȷ iqgrid · |ut |                        (178)

where iqgrid is the input signal for controlling the reactive current of the grid-side converter
(initialised to zero). In the RMS simulation the current is multiplied with ut nom /ugn · sgn/1000
where ut nom is the nominal voltage of the terminal, ugn is the rated voltage of the machine and
sgn is the rated apparent power of the machine.

The DFIG model does not support neutral connections for both RMS and EMT simulations. The
zero sequence equations remain the same. For the unbalanced RMS simulation, the negative
sequence impedance z 2 is a fixed value calculated using a negative sequence slip of 2 p.u..

The DFIG model supports main flux saturation, as described in section 5.1.5.

##### 5.1.8.1 Rotor protection

For limiting the rotor current and for influencing the speed-torque characteristic of the machine,
the rotor additional resistance and reactance can be included. These can be inserted by chang-
ing the values of the input parameter rradd and calculation parameter xradd using Parameter-
Events.
<!-- p.61 -->

### 5.2 Single phase machine

For dynamic simulation related to motor starting or continuous run, dq-model equivalent circuits
are used depending on the model type selected:

    • Split-phase model

         – Motor starting model is presented using the q-axis and the d-axis model.
         – Continuous run model is presented only by the q-axis model (main winding).
    • Capacitor-start model
         – Motor starting model is presented using the q-axis and the d-axis in series with the
           capacitor-start extension model.
         – Continuous run model is presented only by the q-axis model (main winding).
    • Capacitor start, capacitor run model
         – Motor starting model is presented using the q-axis and the d-axis in series with the
           capacitor-start-capacitor-run extension model.
         – Continuous run model is presented using the q-axis and the d-axis in series with the
           capacitor-run extension model.

The equivalent circuits for the dq-models are presented in Figure 5.4, Figure 5.5 and in Figure
5.6.

           Figure 5.4: q-axis single phase asynchronous machine equivalent circuit

           Figure 5.5: d-axis single phase asynchronous machine equivalent circuit

#### 5.2.1 EMT Model

The dynamic model for the EMT simulations is based on [2].
<!-- p.62 -->

         Figure 5.6: d-axis extensions for capacitor-start and capacitor-start-capacitor-run

The general voltage equations of a single phase asynchronous machine model are the following:

                                             1 d ψS q
                         us q = Rs · is q +     ·                                                  (179)
                                            ωn       dt
                                                  1 d ψS d
                         us d = Rs aux · is d +      ·                                             (180)
                                                 ωn       dt
                                               1 d ψR q         ωR
                            0 = RrA · ir q +      ·          +         · ψR d                      (181)
                                              ωn       dt      a · ωn
                                                    1 d ψR d         ωR
                            0 = a2 · RrA · ir d +      ·        −          · ψR q                  (182)
                                                   ωn       dt      a · ωn
where:
   • us q , is q and ψS q are the q-axis components of the stator voltage, current and flux;
    • us d , is d and ψS d are the d-axis components of the stator voltage, current and flux;

    • ir q and ψR q are the q-axis components of the rotor current and flux;
    • ir d and ψR d are the d-axis components of the rotor current and flux;
    • Rs and Rs aux are the stator resistances of the main and auxiliary windings and RrA is the
      rotor resistance;

    • a is the auxiliary to main winding turn ratio.
    • ωn = d dt
             phi
                 = 2 · π · f nom is nominal angular frequency;
    • ωR is rotor speed.
    • speed = ωR /ωn is the machine speed in p.u..

The flux linkage equations are the following:

               Xs aux + a2 · Xm                              a2 · Xm
                                                                                            
    ψS d                                  0                                             0       is d
   ψS q             0            X  s +  Xm                   0                     Xm     is q 
                                                                                             · 
  ψR d  = 
         
                   a2 · Xm                0            a2 · XrA + a2 · Xm               0     ir d 
    ψR q               0                 Xm                      0                  XrA + Xm    ir q
                                                                                                   (183)

where:

    • Xs and Xs aux are the stator reactances of the main and auxiliary windings, XrA is the
      rotor reactance and Xm is the magnetizing reactance;

    • a is the auxiliary to main winding turn ratio.
<!-- p.63 -->

Depending on the selected model the following equations are being used:

    • Split-phase model
        – Motor starting model
          Equations are used as presented above.
        – Continuous run model:
          Is represented only by the q-axis model (main winding) and the d-axis voltage is set
          to:
                                                       Xm            d ψR d
                                         us d =                    ·                       (184)
                                                  (Xm + XrA ) · ωn     dt

    • Capacitor-start model
        – Motor starting model
          During motor starting, the voltage on the d-axis is reduced for the voltage drop of the
          starting extension ∆U :

                                           ∆U = Rstart · is d + Ustart                     (185)
                                                   1            d Ustart
                                           is d =    · Cstart ·                            (186)
                                                  ωn               dt

        – Continuous run model:
          Is represented only by the q-axis model (main winding) and the d-axis voltage is set
          to:
                                                       Xm            d ψR d
                                         us d =                    ·                       (187)
                                                  (Xm + XrA ) · ωn     dt

    • Capacitor start, capacitor run model
        – Motor starting model
          The voltage on the d-axis is reduced for the voltage drop of the start in parallel with
          the running extension ∆U :

                                                     ∆U = Rrun · irun + Urun               (188)
                                                             1             d Ustart
                                                   istart =     · Cstart ·                 (189)
                                                            ωn                dt
                                                             1            d Urun
                                                    irun =      · Crun ·                   (190)
                                                            ωn              dt
                                                     is d = istart + irun                  (191)
                                 Rrun · irun + Urun = Rstart · istart + Ustart             (192)

        – Continuous run model
          The voltage on the d-axis is reduced for the voltage drop of the running extension
          ∆U :

                                            ∆U = Rrun · is d + Urun                        (193)
                                                    1          d Urun
                                            is d =    · Crun ·                             (194)
                                                   ωn            dt

#### 5.2.2 RMS Model

For the stability analysis, a reduced single phase asynchronous machine model is used in which
the fast transients are neglected. This is done in accordance with the steady state models of
some of the elements used in stability analysis.
<!-- p.64 -->

The dynamic model for RMS simulations is based on [3] and is written using forward and back-
ward rotating fields. The main flux saturation is not supported in the PowerFactory model. The
RMS model uses a local synchronously rotating reference frame for the variables. The variables
are shifted (translated) to this reference frame using the angle φref . The voltage equations of a
single phase asynchronous machine model are the following:
                                                                             Xm
    us · e−jφref = (Rs + ȷ xds trans · fe ) · (isq r + ȷ isq i ) + ȷ                · fe · (ψRq r + ȷ ψRq i )
                                                                           Xm + XrA
                                                                                                                (195)
                                                                               a · Xm
    us · e−jφref = (Rs aux + ȷ xqs trans · fe ) · (isd r + ȷ isd i ) + ȷ               · fe · (ψRd r + ȷ ψRd i )
                                                                              Xm + XrA
                                                                                                           (196)
    is · e−jφref = (isd r + ȷ isd i ) + (isq r + ȷ isq i )                                                      (197)
                   Xm + XrA
              t0 =                                                                                              (198)
                     RrA · ωn
                                         2
                                       Xm
       xds trans = Xs + Xm −                                                                                    (199)
                                  Xm + XrA
                                              a2 · Xm
                                                    2
       xqs trans = Xs aux + a2 · Xm −                                                                           (200)
                                           Xm + XrA

                                                                                                 
                                                                        d ψRf r         d ψRf i
                                                             t0 ·               + jmath               =         (201)
                                                                           dt             dt
                = Xm · (isf r + ȷ isf i ) − (1 + ȷ (fe − speed) · ωn · t0 ) · (ψRf r + ȷ ψRf i )                (202)

                  (ψRb r + ȷ ψRb i ) · (1 + ȷ (fe + speed) · ωn · t0 ) = Xm · (isb r + ȷ isb i )                (203)

where:
   • us is the stator voltage,
      • φref is the angle (initialised with zero) that keeps track of the frequency changes at the
        local bus where the machine is connected compared to the global reference frame . Its
        derivative is calculated as follows:
                                  dφref
                                        = hpi · (fe − fref )                                                    (204)
                                   dt
        where fe is the frequency of the terminal the machine is connected to, fref is the reference
        machine frequency,
      • ψRd r , ψRq i , ψRq r , ψRq i are the dq-axis components of the rotor flux;
      • ψRf r , ψRf i , ψRb r , ψRb i are the forward and backward components of the rotor flux;
      • isd r , isd i , isq r , isq i are the dq-axis components of the stator current;
      • isf r , isf i , isb r , isb i are the forward and backward components of the stator current;
      • Rs and Rs aux are the stator resistances of the main and auxiliary windings and RrA is the
        rotor resistance and reactance;
      • Xs and Xs aux are the stator reactances of the main and auxiliary windings, XrA is the
        rotor reactance and Xm is the magnetizing reactance;
      • a is the auxiliary to main winding turn ratio.
      • ωn = d dt
               phi
                   = 2 · π · f nom is nominal angular frequency;
      • speed is the machine speed in p.u..
<!-- p.65 -->

Depending on the selected model the following equations are being used:

    • Split-phase model
         – Motor starting model
           Equations are used as presented above.
         – Continuous run model:
           The auxiliary stator voltage equation is rewritten as :
                                                   a · Xm
                               us · e−jφref = ȷ            · fe · (ψRd r + ȷ ψRd i )                 (205)
                                                  Xm + XrA
    • Capacitor-start model
         – Motor starting model
           During motor starting, the voltage on the d-axis is reduced for the voltage drop of the
           starting extension ∆U :
                                  ∆U = (Rstart + ȷ Xstart /fe ) · (isd r + ȷ isd i )                 (206)
                                                                                                     (207)
         – Continuous run model:
           The auxiliary stator voltage equation is rewritten as :
                                                   a · Xm
                               us · e−jφref = ȷ            · fe · (ψRd r + ȷ ψRd i )                 (208)
                                                  Xm + XrA
    • Capacitor start, capacitor run model
         – Motor starting model
           The voltage on the d-axis is reduced for the voltage drop of the start in parallel with
           the running extension ∆U :
                                  ∆U = (Rstart + ȷ Xstart /fe ) · (isd r + ȷ isd i )                 (209)
                                                                                                     (210)
         – Continuous run model
           The voltage on the d-axis is reduced for the voltage drop of the running extension
           ∆U :
                                   ∆U = (Rrun + ȷ Xrun /fe ) · (isd r + ȷ isd i )                    (211)
                                                                                                     (212)

#### 5.2.3 Mechanical Equations

The electrical torque for the EMT model is calculated as follows:
                      xme = 2 · (ir d · ψR q − ir q · ψR d /a)/(cosn · ef f ic/ωn )                  (213)

and the electrical torque for the RMS model:
             Xm
xme = −             · (isf i · ψRf r − isf r · ψRf i − isb i · ψRb r + isb r · ψRb i )/(cosn · ef f ic/ωn )
           Xm + XrA
                                                                                                      (214)
where:
    • cosn is the rated power factor;
    • ef f ic is the efficiency at rated operation in p.u.

The other mechanical equations for the single phase models are equal to the mechanical equa-
tions of the three phase model (Section 5.1.4).
<!-- p.66 -->

#### 5.2.4 Main Flux Saturation

The main flux saturation is not supported in the PowerFactory model.
<!-- p.67 -->

## 6 Motor starting

The Motor Starting command can be carried out by using a Dynamic or a Static simulation
type. The dynamic motor starting supports balanced and unbalanced RMS simulations (for
EMT simulation, the motor starting has to be configured manually).

### 6.1 Three phase machine

In this section the different types of dynamic motor starting are described. Additional information
is provided in the Motor Starting chapter of the User Manual.

### 6.2 Dynamic Motor Starting

The following starting methods are supported for the dynamic motor starting:

    • Directly Online
    • Star-Delta
    • Variable Rotor Resistance
    • Reactor
    • Auto Transformer

The motor starting method can be selected in the Motor Starting tab of the ElmAsm element
(RMS-Simulation page). If the option Use Motor Starting is not enabled, but anyway the Motor
Starting command is executed, then the Directly Online method is used.

#### 6.2.1 Directly Online

With the Directly Online method, the motor is turned on and connected directly to the network
by the Motor Starting command.

#### 6.2.2 Star-Delta Method

In the star-delta method, the motor is first connected in star configuration in order to reduce
the voltage across its windings. While connected in star√configuration, the input voltages and
currents that are being fed to the model are divided with 3.

After the time specified in Switch to D after (parameter T yd) or if the speed gets higher than the
speed specified in Switch to D at Speed >= (parameter speedyd), the configuration is changed
to Delta (input voltages and currents are not modified anymore).

#### 6.2.3 Variable Rotor Resistance

With this starting method, a user-specified table determines the additional rotor resistance at
different times or for different speed values in the motor starting simulation. The changes of
the additional rotor resistance can be monitored in the results of the simulation using the signal
rradd .
<!-- p.68 -->

#### 6.2.4 Reactor

With this method, the motor is connected initially to the network via a reactance xrea and the
by-pass switch is open (Figure 6.1).

                             Figure 6.1: Additional Stator Reactance

This is implemented in such a way that the value of the additional stator reactance parameter
xstadd is calculated from xrea and is considered by the equations of the motor. The additional
stator reactance is calculated as:
                                  xrea   sgn
                       xstadd =        ·                               p.u.                (215)
                                  100 ratedStr
where sgn is the type parameter Rated Apparent Power and ratedStr is the Rated Apparent
Power from the reactor. The parameter xstadd can be monitored in the results of the simulation.

Depending on the option Triggered by... (parameter iT rigg), the by-pass switch is closed, short-
circuiting the reactance xrea and setting xstadd = 0. This can be triggered using the time speci-
fied in Bypass after or after the motor speed has reached the value specified in Bypass at speed
>=.

#### 6.2.5 Auto Transformer

The starting scheme of a motor using an auto transformer is shown in Figure 6.2. Initially, the
star-contactor is closed and the by-pass switch is open.

                          Figure 6.2: Auto Transformer Starting Method

The input voltages and currents of the asynchronous machine are modified to take into account
the Tap (autotap) setting of the auto transformer by multiplying them with autotap/100. The
<!-- p.69 -->

additional stator reactance xstadd is calculated from xrea and is taken into the equations of the
motor. The additional stator reactance is calculated as:
                                                     2
                             xrea     sgn        T ap
                    xstadd =      ·          ·                            p.u.             (216)
                             100 ratedStr        100

After the specified time in Release Star Contactor after or when the speed is greater than the
value entered in Release Star Contactor at speed >=, the star contactor is opened. Since the
by-pass switch is still open, the auto transformer reactance becomes (same as in Equation 215):
                                  xrea   sgn
                       xstadd =        ·                              p.u.                 (217)
                                  100 ratedStr

After the specified time in Bypass after or when the speed is greater than the value in Bypass at
speed >=, the by-pass switch is closed, short-circuiting the additional reactance and therefore
setting xstadd = 0.
<!-- p.70 -->

### 6.3 Single phase machine

### 6.4 Dynamic Motor Starting

There are three start-up models available for the single phase asynchronous machine:

    • Split-phase model,
    • Capacitor-start model,
    • Capacitor start, capacitor run model.

Once the machine has sped-up to a certain speed (triggered by speed) or after a certain
time (triggered by time), the auxiliary winding is being disconnected for the Split-phase and
Capacitor-start models. For, the Capacitor start, capacitor run model only the start capaci-
tor is being disconnected and the auxiliary winding remains present together with the running
capacitor in series.

For more information on the models please see Section 5.2.
<!-- p.71 -->

## A Parameters for Dynamic Models

## References

Table A.1 describes the ratings and base values relevant for dynamic models (RMS and EMT)
of the Asynchronous Machine.

                  Table A.1: Asynchronous Machine Base Values and Ratings

 Symbol used       Parameter name          Description                                    S.I.
 in document       in PowerFactory                                                        Unit
 sgn               sgn                     Rated Apparent Power                           VA
 ugn               ugn                     Rated Voltage, RMS                             V
 Zb                -                       Base Impedance eq. 218                         Ohm
 Pen               -                       Rated Active Power, eq. 219                    W
 pgn               pgn                     Rated Mechanical Power, eq. 220                W
 xmtn              -                       Rated Mechanical Torque, eq. 223               Nm
 cosn              cosn                    Rated Power Factor                             -
 ηr                effic                   Efficiency at rated operation                  %
 f nom             frequ                   Nominal Electrical Frequency (synchronous)     Hz
 ωn                -                       Nominal Electrical Angular Frequency, eq.221   rad/s
 anend             anend                   Rated mechanical speed                         rpm
 sn                -                       Nominal Slip, eq. 222                          -
 nppol             nppol                   Number of pole pairs                           -

The following equations are used for computing various machine base values and ratings.

- Base Impedance:
                                                    ugn2
                                             Zb =                                           (218)
                                                    sgn

- Rated Active Power:
                                           Pen = sgn · cosn                                 (219)

- Rated Mechanical Power:
                                                    Pen · ηr
                                            pgn =                                           (220)
                                                      100

- Nominal electrical angular frequency:
                                           ωn = 2π · f nom                                  (221)

- Nominal Slip:
                                                  2π
                                           ωn −      · anend · nppol
                                 slipn =          60                                        (222)
                                                       ωn

- Rated Mechanical Torque:
                              pgn          pgn                        pgn
                     xmtn =       =                   =         ωn                          (223)
                              ωm    ω0m · (1 − slipn)                · (1 − slipn)
                                                               nppol
<!-- p.72 -->

Table A.2: Dynamic model signals (inputs, outputs and state variables) for Standard Asyn-
chronous Machine

 PowerFactory       Document       Unit   Base     Type    Description
 Parameter          Symbol                Value
 pt                 pt             p.u.   pgn      IN      Turbine power
 xmdm               xmt            p.u.   xmtn     IN      Mechanical load torque
 speedIn            speedIn        p.u.   ωn       IN      Speed input
 rradd                             p.u.   Zb       IN      Additional rotor resistance
 bcomp              bcomp          p.u.            IN      Compensation shunt susceptance
                                                           (RMS only)
 xspeed             speed          p.u.   ωn       OUT     Mechanical speed
 pgt                               p.u.   Pen      OUT     Active power
 xme                xme            p.u.   xmtn     OUT     Electrical torque
 irot                              p.u.            OUT     Rotor Current, magnitude
 phi                phi            rad    -        OUT     Rotating angle for transferring between
                                                           dq and αβ system (EMT only)
 speed              speed          p.u.   ωn       STATE   Mechanical speed
 psiA1 r                           p.u.            STATE   Flux of loop A1, real
 psiA1 i                           p.u.            STATE   Flux of loop A1, imaginary
 psiA2 r                           p.u.            STATE   Flux of loop A2, real
 psiA2 i                           p.u.            STATE   Flux of loop A2, imaginary
 psiB r                            p.u.            STATE   Flux of loop B, real
 psiB i                            p.u.            STATE   Flux of loop B, imaginary
<!-- p.73 -->

Table A.3: Dynamic model signals (inputs, outputs and state variables) - for Machine Type
Doubly Fed Induction Machine

 PowerFactory          Document     Unit   Base    Type      Description
 Parameter             Symbol              Value
 pt                    pt           p.u.   pgn     IN        Turbine power
 xmdm                  xmt          p.u.   xmtn    IN        Mechanical load torque
 speedIn               speedIn      p.u.   ωn      IN        Speed input
 rradd                              p.u.   Zb      IN        Additional rotor resistance
 usr                                p.u.           IN        Rotor voltage (voltage source converter)
 usi                                p.u.           IN        Rotor voltage (voltage source converter)
 iqgrid                             p.u.           IN        Reactive current of Grid-Side Converter
 xspeed                speed        p.u.   ωn      OUT       Mechanical speed
 pgt                                p.u.   Pen     OUT       Active power
 xme                   xme          p.u.   xmtn    OUT       Electrical torque
 phi                   phi          rad    -       OUT       Rotating angle for transferring between
                                                             dq and αβ system (EMT only)
 ird                   ird          p.u.           OUT       d-axis rotor current (referred to rotor angle)
 irq                   ird          p.u.           OUT       q-axis rotor current (referred to rotor angle)
 xphim                 phim         rad    -       OUT       Rotating angle with slip frequency
 psis r                             p.u.           OUT       Stator Flux, Real Part
 psis i                             p.u.           OUT       Stator Flux, Imaginary Part
 psir r                             p.u.           OUT       Rotor Flux, Real Part
 psir i                             p.u.           OUT       Rotor Flux, Imaginary Part
 cosphim                            -      -       OUT       cos(phim)
 sinphim                            -      -       OUT       sin(phim)
 cosphi                             -      -       OUT       cos(phi) (EMT only)
 sinphi                             -      -       OUT       sin(phi) (EMT only)
 phim                  phim         rad    -       STATE     Rotating angle with slip frequency
 speed                 speed        p.u.   ωn      STATE     Mechanical speed
 psiA1 r                            p.u.           STATE     Flux of loop A1, real
 psiA1 i                            p.u.           STATE     Flux of loop A1, imaginary
 psiA2 r                            p.u.           STATE     Flux of loop A2, real
 psiA2 i                            p.u.           STATE     Flux of loop A2, imaginary
 psiB r                             p.u.           STATE     Flux of loop B, real
 psiB i                             p.u.           STATE     Flux of loop B, imaginary

                   Table A.4: Additional parameters (calculation parameters)

 Parameter      Unit     Base       Description
                         Unit
 slip           %        sn · 100   Slip
 xmem           p.u.     xmtn       Electrical torque (inverted sign)
 xmt            p.u.     xmtn       Mechanical Torque
 xradd          p.u.                Additional rotor reactance
 addmt          p.u.     xmtn       Additional mechanical torque
 ccomp          p.u.                Internal capacitance for compensating reactive power mismatch in case
                                    of PQ-load flow model (Standard model only)
