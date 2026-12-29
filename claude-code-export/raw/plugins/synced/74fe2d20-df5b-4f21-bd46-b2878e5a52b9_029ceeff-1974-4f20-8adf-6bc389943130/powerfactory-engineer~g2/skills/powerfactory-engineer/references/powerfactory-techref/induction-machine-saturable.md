# PowerFactory 2025 Technical Reference: Saturable Asynchronous Machine (ElmAsm, TypAsm1)

Source: `TechRef_InductionMachineTypAsm1.pdf`, DIgSILENT PowerFactory 2025, 32 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Slip and Current Parameter Dependency (p.6)
- 3 Load Flow Analysis (p.8)
  - 3.1 Signals (p.9)
  - 3.2 Calculation parameters (p.10)
- 4 Short-Circuit Analysis (p.11)
  - 4.1 Short-Circuit According to IEC 60909 or VDE 102/103 (p.11)
  - 4.2 Complete Short-Circuit Method (p.12)
  - 4.3 ANSI-C37 Short-Circuit (p.13)
  - 4.4 Calculation parameters (p.13)
- 5 Harmonic Analysis (p.14)
  - 5.1 Calculation parameters (p.14)
- 6 RMS and EMT Simulation (p.15)
  - 6.1 RMS Electrical Equations (p.15)
  - 6.2 EMT Electrical Equations (p.17)
  - 6.3 Mechanical Equations and Torque (p.18)
    - 6.3.1 Electrical Torque (p.19)
    - 6.3.2 Mechanical Torque (p.19)
    - 6.3.3 Moment of Inertia (p.20)
    - 6.3.4 Speed input (p.21)
  - 6.4 Main Flux Saturation (p.21)
    - 6.4.1 Quadratic and Exponential functions (p.22)
    - 6.4.2 Tabular Input (p.23)
  - 6.5 Signals (p.23)
  - 6.6 Calculation parameters (p.23)
- 7 Motor starting (p.26)
  - 7.1 Dynamic Motor Starting (p.26)
    - 7.1.1 Directly Online (p.26)
    - 7.1.2 Star-Delta Method (p.26)
    - 7.1.3 Variable Rotor Resistance (p.26)
    - 7.1.4 Reactor (p.27)
    - 7.1.5 Auto Transformer (p.27)
- 8 Additional functionality of the RMS and EMT simulations (p.29)
- A References (p.30)

---
<!-- p.5 -->

## 1 General Description

This document describes the Asynchronous Machine model using the asynchronous machine
type TypAsm1 of DIgSILENT PowerFactory.

The TypAsm1 model offers the following features:

    • Stator iron losses can be modelled using the resistance rf e ;
    • Main Flux Saturation can be defined;
    • Stator reactance can be varied in dependence of slip and current (leakage saturation);

    • Rotor reactance can be varied in dependence of slip and current (leakage saturation);
    • Rotor resistance can be varied in dependence of slip.

The model supports only single-cage rotors and the DFIG option is not supported. No parameter
estimation is available and therefore only electrical parameters can be used as input to the
model. The resistance rf e is modelled in parallel with the magnetizing branch and can be used
only for representing the stator iron losses (rotor iron losses cannot be correctly represented by
this resistance and thus are neglected in this model).

Although the model is not strictly a double cage rotor model, the flexibility in the modelling of
the slip dependence of the rotor leakage reactance and rotor resistance offers some possibility
to cater for deep bar effects in the rotor.

All resistances and reactances of the model need to be entered for slip = 0 in p.u. values (if
dependency tables are not used). Additionally, all rotor resistances and reactances need to be
referred to the stator side. If the rotor impedance referred to the stator is in absolute value, the
base impedance for converting to p.u. values is Zb = ugn2 /sgn where ugn is the rated voltage
of the machine and sgn is the rated apparent power.

The equations and parameters of the Asynchronous Machine using TypAsm1 are documented
in the following sections.
<!-- p.6 -->

## 2 Slip and Current Parameter Dependency

The following slip and current parameter dependencies have been implemented for all calcula-
tion models (except for the short-circuit model):

    • Stator reactance xstr can vary with slip and current;
    • Rotor reactance xrtr can vary with slip and current;
    • Rotor resistance rrtr can vary with slip.

The leakage saturation effects can be modelled by using the current dependency.

The total stator reactance xstr tot depends on the type of dependency selected:
              
              
                                    xstr                        no dependency
              
              
              
                                             
              
                                         is
                  xstr · 1 + (cs − 1) ·          − slip · xstr s current and simple slip dep.
              
   xstr tot =                           islim                                                      (1)
              
              
              
                                               
              
                                            is
               xstr · 1 + (cs − 1) ·              − xstr tab    current and slip dependency
              
              
                                           islim

where:

    • xstr is type parameter for slip = 0;
    • cs is stator reactance current dependency factor;
    • is is the magnitude of the stator current;
    • islim is the magnitude of the stator current for s = 100 % and stator voltage value of 1 p.u.;
    • slip is the slip of the machine;
    • xstr s is slip dependent part of the stator reactance (type parameter);
    • xstr tab is slip dependent part of the stator reactance taken from the table for a certain slip;

From the above equation it is obvious that for cs = 1, the current dependency is ignored, and
that for xstr s = 0 the speed dependency is ignored.

Similar to the total stator reactance, the total rotor reactance xrtr tot depends on the type of
dependency selected:
                 
                 
                                      xrtr                    no dependency
                 
                 
                 
                                                    
                 
                                                 ir
                          xrtr · 1 + (cr − 1) ·                current dependency
                 
      xrtr tot =                                irlim                                        (2)
                 
                 
                 
                                                           
                 
                                                        ir
                  (xrtr − xrtr tab ) · 1 + (cr − 1) ·         current and slip dependency
                 
                 
                                                       irlim

where:

    • xrtr is type parameter for slip = 0;
    • cr is rotor reactance current dependency factor;
    • ir is the magnitude of the rotor current;
<!-- p.7 -->

    • irlim is the magnitude of the rotor current for slip = 100 % and stator voltage value of 1
      p.u.;
    • slip is the slip of the machine;
    • xrtr speed is slip dependent part of the rotor reactance (type parameter);
    • xrtr tab is slip dependent part of the rotor reactance taken from the table for a certain slip;

Please note that when the current and slip dependency for the rotor reactance is selected,
the reactance and slip given in the table need to be in rising order so that the overall result
xrtr − xrtr tab is in falling (the reactance reduces when the slip is rising).

The rotor resistance can be only defined as slip dependent:
                                    
                                     rrtr      no dependency
                             rrtr =                                                               (3)
                                       rrtr tab slip dependency.
                                    

where:

    • rrtr is type parameter for slip = 0;
    • slip is the slip of the machine;
    • rrtr tab is slip dependent rotor resistance taken from the table for a certain slip;

When calculating the magnitude of stator and rotor currents for the purpose of leakage satu-
ration, the positive sequence current is used. Only in the case of the EMT simulation, the dq
current is being used (without the zero component).

By selecting the option Limit the Current for Calculating Stator and Rotor Current Dependency
(i curlim) in the RMS/EMT tab of TypAsm1, the currents is and ir are limited to islim and irlim ,
respectively, when calculating xstr tot and xrtr tot (only for simulations).

When the parameter slip dependency is being used, a curve is created from the entered point-
pairs data in the table which is rounded using the curve smoothing factor depSmoothF ac in %.
The curve is piecewise linear where the corner points of the given intervals are rounded using a
trigonometric function interpolation. The range around the corners which are rounded is defined
by the percentage entered in the curve smoothing factor.

The main flux saturation is described in section 6.4.
<!-- p.8 -->

## 3 Load Flow Analysis

The TypAsm1 model is being considered for AC balanced, AC unbalanced and DC Load Flow
calculations.

For representing asynchronous machines in load flow analysis, the user has the choice between
two representations (bustp parameter ElmAsm):

    • AS - Slip Iteration
      For the AS method, active power, mechanical power or mechanical torque need to be
      entered by the user as input and the corresponding slip and reactive power are products
      from the Load Flow calculation.
    • P Q - Constant P-Q
      When the PQ method is selected, an additional shunt representing reactive power com-
      pensation is modelled parallel to the machine (as shown in Figure 5.1).
      When this method is used a reactive power has also to be entered (parameter qgini in the
      Load Flow), which represents the reactive power flow of both the machine and the com-
      pensation. The reactive power of the machine and slip are calculated from the entered
      active power (parameter pgini in the Load Flow page) same as in the AS method. The
      reactive power compensation value (parameter qcomp) is obtained as the difference be-
      tween the reactive power of the machine and the entered reactive power by the user qgini.
      Please note that if qgini is entered too high, the resulting reactive power compensation
      may be calculated as inductive.

Both calculation methods are based on the equivalent circuit diagram according to Figure 3.1
for the positive sequence model. The model equations are evaluated for steady state operating
conditions during the load flow iterations.

          Figure 3.1: DIgSILENT asynchronous Machine TypAsm1 Load-Flow Model

If the Connection of the machine is set to YN (type parameter nslty), the zero sequence pa-
rameters rzero and xzero can be entered. In this case, also the internal grounding impedance
and neutral connection information can be defined in the tab Grounding/Neutral Conductor of
the Basic Data page of ElmAsm.

The unbalanced Load Flow calculation requires also a negative and zero sequence model.
The negative sequence model is based on the equivalent circuit diagram according to Figure
3.2. The normalised difference between the air-gap MMF and the rotor speed in the negative
sequence system is 2 − slip (Chapter 9.3 of [1]), and therefore the rotor resistance is divided by
2 − slip. The calculation of the leakage saturation and the slip dependence of the parameters,
for the usage in the negative sequence circuit, is carried out same as in the case of the positive
sequence model (using positive sequence current and using slip).
<!-- p.9 -->

           Figure 3.2: DIgSILENT TypAsm1 Negative - Sequence Load-Flow Model

The zero sequence model is built by using the zero sequence impedance z 0 = rzero + ı · xzero).
As in the positive sequence case, the model equations are evaluated in steady state operating
conditions during the load flow iterations.

The Load Flow model takes into account the slip and current dependency of the stator and rotor
reactances and the slip dependence of the rotor resistance as described in the Slip and Current
Parameter Dependency Section. The main flux saturation is also included in the Load Flow
model. For more information how the saturation is calculated please refer to section 6.4. The
only difference is that for the load flow model the main flux is calculated according to:

                                   um = us − (rstr + ı · xstr tot ) · is                      (4)
                                   ψM = um                                                    (5)

If the Machine Type (Basic Data page of ElmAsm) is set to with Variable Rotor Resistance, a
constant slip value can be set or a slip characteristic dependent on the active power can be
defined (Load Flow page). In this case an additional rotor resistance is calculated rradd so that
the defined slip is being reached. The signal rradd can be displayed in the results box of the
machine.

The loading for the balanced case is calculated according to Equation 6 (positive sequence)
and for the unbalanced case according to Equation 7 (symmetrical components) where ngnum
is number of parallel machines parameter and sgn is the rated apparent power.
                                |us · i∗s |
               loading =                          · 100                             %         (6)
                         ngnum · sgn/1000
                         |(us1 · i∗s1 + us2 · i∗s2 + us0 · i∗s0 )/3|
               loading =                                             · 100          %         (7)
                                    ngnum · sgn/1000

The slip at maximum (breakdown) torque slipk is being calculated using the Thevenin’s equiv-
alent impedance of the machine excluding the rotor circuit (maximum torque occurs when the
power transferred to rrtr /s is maximum):
                                    rrtr
                   slipk = p 2                       · 100                    %               (8)
                            zth.r + (zth.i + xrtr )2
                     z th = (rf e ||jxm )||(rstr + jxstr )                   p.u.             (9)

For the DC Load Flow, only the active power is being taken into account.

### 3.1 Signals

The signals used in the Load Flow Analysis are presented in Table 3.1.
<!-- p.10 -->

                                Table 3.1: Signals (Load Flow Analysis)

    Name         Symbol        Unit    Type        Description
    slip                       %       OUT         Slip
    rradd        rradd         p.u.    OUT         Additional Rotor Resistance

### 3.2 Calculation parameters

The calculation parameters used in the Load Flow Analysis are presented in Table 3.2.

                         Table 3.2: Calculation parameters (Load Flow Analysis)

    Name           Symbol       Unit     Description
    p                           MW       Active Power (Electrical)
    q                           Mvar     Reactive Power
    pm                          MW       Mechanical Power
    qcomp                       Mvar     Reactive Power for Compensation
    ksat           ksat                  Saturation Factor
    xmsat          xmsat        p.u.     Saturated Magnetising Reactance
    rrtr           rrtr         p.u.     Rotor Resistance (including slip dependency if enabled)
    xstr tot       xstr tot     p.u.     Total Stator reactance (including dependencies)
    xrtr tot       xrtr tot     p.u.     Total Rotor reactance (including dependencies)
    islim          islim        p.u.     Stator Current for Locked-Rotor and Nominal Voltage
    irlim          irlim        p.u.     Rotor Current for Locked-Rotor and Nominal Voltage
    irtr           irtr         p.u.     Rotor Current (Complex value)
    f rnom                      Hz       Nominal Frequency
    loading                     %        Loading of the Machine
    slipn                       %        Nominal Slip
    slipk                       %        Slip at Breakdown (Stalling) point
    speed                       p.u.     Speed
    zasm                        p.u.     Positive Sequence Impedance (Complex value)
    zasm2                       p.u.     Negative Sequence Impedance (Complex value)
    z0                          p.u.     Zero Sequence Impedance (Complex value)
    ze                          p.u.     Grounding Impedance (Complex value)
    xme                         p.u.     Electrical Torque
    xme1                        p.u.     Electrical Torque, Positive Sequence
    xme2                        p.u.     Electrical Torque, Negative Sequence
    zonewscale                           Wind generation zone scaling factor
<!-- p.11 -->

## 4 Short-Circuit Analysis

In this section the short-circuit models of the asynchronous machine are described.

### 4.1 Short-Circuit According to IEC 60909 or VDE 102/103

The IEC 60909 standard (equivalent to VDE 102/103) only calculates the subtransient time
phase. For calculating DC time constants, transient or permanent short-circuit currents, the
rules defined in the individual short-circuit standards are applied. Figure 4.1 shows the IEC
60909 short-circuit model of an asynchronous machine.

               Figure 4.1: Asynchronous machine IEC 60909 short-circuit model

Depending on the selected options, several scenarios are possible for calculating the positive
sequence impedance z 1 = r1 + jx1 = rm + jx′′m :

    • Standard (User defined)
      In the standard case, the locked rotor current ratio (aiaznshc) and the r to x ratio (rtoxshc)
      are user defined and are used as following:

                                               z1 = 1/aiaznshc
                                                                                               (10)
                                            rtox = rtoxshc

      The positive sequence impedance is calculated as:
                                                        z1
                                             x1 = √
                                                    1 + rtox2                                  (11)
                                             r1 = x1 · rtox

    • Consider transient parameters
      In this case the parameters entered in the Load Flow tab are used for calculating the
      impedance z 1 (slip is 1 p.u.).
    • Static converter-fed drive (option located in ElmAsm)
      In the case of a static converter-fed drive, the subtransient impedance is fixed as well as
      the r to x ratio:
                                                    z1 = 1/3
                                                                                               (12)
                                                   r2x = 0.1

      The positive sequence impedance is calculated same as in Equation 11.
<!-- p.12 -->

The negative sequence impedance is set equal to the positive z 2 = z 1 .

If the machine has YN connection (type parameter nslty), the zero sequence impedance z 0 =
rzero + ȷ · xzero can be entered in the model. The internal grounding impedance and neutral
connection information can be also defined (Grounding/Neutral Conductor tab of the Basic Data
page of ElmAsm). The internal grounding impedance per unit values are calculated as z e =
(Re + ȷ · Xe )/zb = re + ȷ · xe using the base impedance zb = ugn2 /sgn (ugn is the rated voltage
of the machine and sgn is the rated apparent power).

### 4.2 Complete Short-Circuit Method

When using the complete short-circuit method, the internal voltage source is initialized by a
preceding load flow calculation. This method calculates subtransient and transient fault currents
using subtransient and transient voltage sources and impedances. Figure 4.2 shows the short-
circuit subtransient model of an asynchronous machine. The transient model does not have the
voltage source in the positive sequence.

         Figure 4.2: Asynchronous machine complete short-circuit subtransient model

The positive sequence impedance is calculated according to Equation 11. Depending on the
selected options, several scenarios for calculation of the parameters are possible:

    • Standard (User defined)
      In the standard case, the locked rotor current ratio (aiaznshc) and the r to x ratio (rtoxshc)
      are user defined and are used as following:

                                               z1 = 1/aiaznshc
                                                                                               (13)
                                            rtox = rtoxshc

      The negative sequence impedance is set equal to the positive z 2 = z 1 .
    • Consider transient parameters
      In this case the parameters entered in the Load Flow tab are used for calculating the
      impedances.For calculating the subtransient positive sequence impedance a slip value of
      1 p.u. is being used. For the transient positive sequence impedance the slip determined
      by the load flow solution is being used.
      For the negative sequence impedances a slip value of 1 p.u. is being used.

The zero and earthing impedances are calculated the same as for the IEC/VDE short-circuit.

Based on the calculated subtransient and transient (AC-) currents, PowerFactory derives other
relevant short-circuit indices, such as peak short-circuit current, peak-break current, AC-break
current, equivalent thermal short-circuit current by applying the relevant methods according to
IEC60909.
<!-- p.13 -->

### 4.3 ANSI-C37 Short-Circuit

PowerFactorysupports short-circuit calculation according to ANSI C-37. Similar to short-circuit
calculations according to IEC60909, only subtransient fault currents are actually calculated.

For further details related to ANSI C-37, please refer to the original ANSI C-37 standard and
corresponding literature.

### 4.4 Calculation parameters

The calculation parameters used in the Short-Circuit Analysis are presented in Table 4.1.

                    Table 4.1: Calculation parameters (Short-Circuit Analysis)

    Name         Symbol       Unit     Description
    z1                        p.u.     Subtransient Impedance (1-Sequ.) (Complex value)
    r1                        p.u.     Subtransient Resistance
    x1                        p.u.     Subtransient Reactance
    z2                        p.u.     Subtransient Impedance (2-Sequ.) (Complex value)
    z0                        p.u.     Subtransient Impedance (0-Sequ.) (Complex value)
    ze                        p.u.     Grounding Impedance (Complex value)
    uss                       p.u.     Subtransient Voltage (Complex value)
    P rm                      MW       Rated Mechanical Power
    isremote                           Remote Contribution
    Icontrib                  kA       Contribution Current
    currcont                  p.u.     Contribution Current
    rradd        rradd        p.u.     Additional Rotor Resistance
    xstadd       xstadd       p.u.     Additional Stator Reactance
    autotap                   p.u.     Auto Transformer Tap
<!-- p.14 -->

## 5 Harmonic Analysis

The asynchronous machine model for harmonic analysis can directly be derived from the equiv-
alent circuits according to Figure 3.1. If the constant P Q model has been used, then internally
a parallel susceptance is connected to the machine (Figure 5.1).

                           Figure 5.1: DIgSILENT TypAsm1 PQ model

The value of the susceptance is calculated from the reactive power compensation as follows:
                                                      qcomp
                                          bcomp =                                          (14)
                                                    |us |2 · Sr

where us is the positive sequence terminal voltage and Sr is the rated apparent power of the
machine in MVA. The susceptance is multiplied with the harmonic order when used in the har-
monic analysis (as well as all other reactances).

For higher frequencies, the asynchronous machine impedance corresponds to the subtransient
value. Only for frequencies around fundamental frequency, the actual slip dependence is impor-
tant. This accurate representation is especially required for sub-synchronous resonance studies
or self-excitation studies of asynchronous machines.

It is possible to neglect the effect of slip dependence by disabling the flag consider transient
parameters.

No phase capacitances are included in the model. The phase capacitances cannot be ignored
for frequencies higher than 1 kHz in the case of asynchronous machines connected on a voltage
higher than 10 kV.

### 5.1 Calculation parameters

The calculation parameters used in the Harmonic Analysis model are the same as for the Short-
Circuit Analysis presented in Table 4.1.
<!-- p.15 -->

## 6 RMS and EMT Simulation

The structure of the asynchronous machine model used for the RMS and EMT simulations is
given in Figure 6.1. The base equations, for both the RMS and EMT model, which can be found
in many references have been modified to account for the iron losses ([1], [3]).

                         Figure 6.1: DIgSILENT TypAsm1 Dynamic model

The nominal asynchronous speed speedn of the machine is calculated as a ratio between the
rated asynchronous and nominal synchronous speed:
                                     anend
                           speedn = 60·f rnom                                p.u.                     (15)
                                         nppol

where:

    • anend is the rated speed in rpm;
    • f rnom is the nominal frequency in Hz;
    • nppol is the number of pole pairs.

The p.u. value of the speed of the machine is based on the synchronous speed.

The parameters xs sum and xr sum are the reactance sum of the stator and rotor circuit respec-
tively:
                         xs sum = xmsat + xstr tot                             p.u.                   (16)
                         xr sum = xmsat + xstr tot                             p.u.                   (17)

### 6.1 RMS Electrical Equations

The available currents and voltages from the RMS simulation are referred to the global reference
system (usually fixed to the rotor of the reference machine). In the case of balanced RMS
simulation, the available values are positive sequence complex values and are directly used in
the model. In the case of unbalanced RMS simulation, the available complex phase values for
currents and voltages are first transformed into symmetrical components and then used in the
model.

The stator transients are neglected in the RMS simulation model. The RMS model uses a local
synchronously rotating reference frame for the variables. The variables are shifted (translated)
to this reference frame using the angle φref (in which case they get the notation ”loc ”) by multi-
plying with the transformation e−ı·φref . As for example:
          ψ R loc = (ψR r + ı · ψR i ) · e−ı·φref = (ψR r + ı · ψR i ) · (cos φref − ı · sin φref )   (18)
<!-- p.16 -->

The angle φref is initialised with zero and keeps track of the frequency changes at the local
bus where the machine is connected compared to the global reference frame (please note that
the reference system options influence this parameter and that this part is not supported in
TypAsmo). Its derivative is calculated as follows:

                          dφref
                                = hpi · (fe − fref )                                                 (19)
                           dt
where fe is the frequency of the terminal the machine is connected to, fref is the reference
machine frequency and hpi is the nominal angular frequency calculated using the nominal fre-
quency f rnom as:

                          hpi = 2 · π · f rnom                                 rad/s                 (20)

The stator flux is calculated using the following equation:

                ψ S loc = xs sum · is loc + xmsat · (ir loc − if e loc )                      p.u.   (21)

The stator and rotor voltage equations have the following form:

                      us loc = rstr · is loc + ı · fe · ψ S loc                                      (22)
                                                     slip                   1      dψ R loc
                           0 = rrtr · ir loc + ı ·        · fe · ψ R loc +     ·                     (23)
                                                     100                   hpi       dt

The internal parallel shunt compensation susceptance bcomp (Figure 5.1) is defined as a signal
and its value can be regulated using a DSL model (it is initialised from the load flow calculation
according to equation 14).

In the case of unbalanced RMS simulation, additionally the negative sequence, the zero se-
quence and neutral equations (if neutral is connected) have to be satisfied.

The negative sequence equations takes into account the negative sequence impedance z 2
which is calculated according to the equivalent circuit shown in Figure 3.2. Analogue as in the
load flow model, the rotor resistance is divided by 2 − slip (the normalised difference between
the air-gap MMF and the rotor speed in the negative sequence system is 2−slip (Chapter 9.3 of
[1])). The calculation of the leakage saturation and the slip dependence of the parameters, for
the usage in the negative sequence equivalent impedance, is carried out same as in the case
of the positive sequence model (using positive sequence current and using slip).

The negative sequence equation is given in Equation 24.
                                                          us2
                                                  is2 =                                              (24)
                                                          z2

If the Connection of the machine is set to YN (type parameter nslty), the zero sequence
impedance can be entered z0 = rzero + ı · xzero. For Y N connections, the internal grounding
impedance and neutral connection information can be defined in the Grounding/Neutral Con-
ductor tab of the Basic Data page of ElmAsm.

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
      In this case there is need only for zero sequence equations:

                                            us0 = z 0 · is0 + 3 · z e · is0                          (25)
                                                                                                     (26)
<!-- p.17 -->

    • N-connection at terminal (ABC-N)
      When a neutral conductor is connected, zero sequence and equations for the neutral are
      required. Here two sub-cases are possible:
         – Internal grounding impedance not connected
                                                  us0 = z 0 · is0 + un                     (27)
                                                    0 = 3 · is0 + in                       (28)
         – Internal grounding impedance connected
                                                us0 = z 0 · is0 + un                       (29)
                                                un = z e · (3 · is0 + in )                 (30)
    • N-connection at separate terminal (internal grounding impedance is never connected)
                                               us0 = z 0 · is0 + un                        (31)
                                                 0 = 3 · is0 + in                          (32)

The complex value z e is the internal grounding impedance calculated from the absolute values
Re and Xe using the base impedance Zb as:
                          z e = (Re + ı · Xe)/Zb                                 p.u.      (33)
                  2
where Zb = ugn /sgn (ugn is the rated voltage of the machine and sgn is the rated apparent
power).

### 6.2 EMT Electrical Equations

For the EMT model PowerFactory uses a stationary reference frame for the stator variables and
a synchronously rotating reference frame for the rotor variables. Most of the variables can be
observed in both reference frames.

The voltages and currents available from the EMT simulation are first transformed from instan-
taneous values in the αβγ system using the Clarke transformation. Consequently, the new
obtained values are based on a stationary reference frame.

The angle φ is used for transforming between the stationary and rotating reference frames. It is
initialised with 0 rad and is rotating with the nominal angular frequency hpi = 2 · π · f rnom.

The transformation of a certain variable from αβγ to a dq0 reference frame is carried out by
multiplying it with the transformation:
                                        e−ı·φ = cos φ − ı · sin φ                          (34)
The inverse transformation is used for transforming from a dq0 to a αβγ reference frame.

The stator flux and rotor flux equations have the following form:
                             ψ S αβ = xmsat · im αβ + xstr tot · is αβ                     (35)
                                                          −ı·φ
                             ψ R dq = xmsat · im αβ · e          + xstr tot · ir dq        (36)

The stator and rotor voltage equations have the following form:
                                                1 dψ S αβ
                      us αβ = rstr · is αβ +       ·                                       (37)
                                               hpi   dt
                                                                             1 dψ R dq
                          0 = rrtr · ir dq + ı · (1 − speed) · ψ R dq +         ·          (38)
                                                                            hpi   dt
<!-- p.18 -->

Same as for the RMS simulation, if the Connection is set to YN (type parameter nslty), the
zero sequence parameters can be entered and the internal grounding impedance and neutral
connection information can be defined. The internal grounding parameters are calculated using
the internal grounding impedance ze calculated in Equation 33. The resistance is obtained as
re z = ze .r and the inductance as le z = ze .i/hpi.

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
      In this case there is need only for a zero sequence equation:
                                                                                     dis γ
                           us γ = (r0 z + 3 · re z ) · is γ + (l0 z + 3 · le z ) ·               (39)
                                                                                      dt

    • N-connection at terminal (ABC-N)
      When a neutral conductor is connected, a zero sequence and an equation for the neutral
      are required. Here two sub-cases are possible:
         – Internal grounding impedance not connected
                                                                      dis γ
                                        us γ = r0 z · is γ + l0 z ·         + un                 (40)
                                                                       dt
                                           0 = 3 · is γ + in                                     (41)

         – Internal grounding impedance connected
                                                            dis γ
                              us γ = r0 z · is γ + l0 z ·         + un                           (42)
                                                             dt                             
                                                                            dis γ   din
                               un = re z · (3 · is γ + in ) + le z · 3 ·          +              (43)
                                                                             dt      dt

    • N-connection at separate terminal (internal grounding impedance is never connected)
                                                                   dis γ
                                     us γ = r0 z · is γ + l0 z ·         + un                    (44)
                                                                    dt
                                        0 = 3 · is γ + in                                        (45)

For the case when a PQ Bustype is selected (Load Flow page), a capacitance is calculated
for the internal reactive power compensation as ccomp = bcomp /(2 · π · Fnom ) (based on Figure
5.1 and equation 14 where Fnom is the nominal frequency in Hz). The current flowing through
the machine is then equal to the current flowing through the element minus the current flowing
through the capacitance iccomp αβ = ccomp · d uSαβ /dt.

### 6.3 Mechanical Equations and Torque

The speed derivative of the machine is calculated using the following equation:
                                  −xmt − xme
                               
                               
                                                  p.u. for motors
                               
                               
                                       tag
                      dspeed   
                             =     xmt − xme                                                     (46)
                         dt    
                                                  p.u. for generators
                               
                               
                               
                                       tag

where xmt is the mechanical torque, xme is the electrical torque and tag is the acceleration
time constant.
<!-- p.19 -->

From Equation 46 can be seen, that if there is a difference between the torques, the rotor will
be accelerated or decelerated. This equation represents the equation of motion [2].

The slip is calculated as follows (fe is the electrical frequency at the connection terminal):
                              
                              
                               (1 − speed/fe ) · 100 % RMS simulation
                              
                      slip =                                                                   (47)
                              
                                 (1 − speed) · 100       % EMT simulation
                              

#### 6.3.1 Electrical Torque

For the balanced RMS simulation, the (positive sequence) electrical torque xme is calculated
as ([3]):
             xmsat                                                                          
    xme = −         ℜ(ψ R loc ) · ℑ(is loc − if e loc ) − ℑ(ψ R loc ) · ℜ(is loc − if e loc )  p.u. (48)
            xr sum

For the unbalanced RMS simulation, the torque is the sum of the positive and negative sequence
torques xme = xme1 + xme2, where the negative sequence electrical torque xme2 is calculated
analytically to the positive sequence torque with using negative sequence quantities (and slip of
2 − slip).

In the EMT simulation, the torque is calculated analogue as in the balanced RMS simulation by
using dq quantities.

Depending on the selected option for Torque Based on (type parameter i torqueBase), the
torque base is the:

    • Rated Mechanical Power divided with the Asynchronous Speed (mech.); or
    • Rated Apparent Power divided with the Synchronous Speed (mech.).

If the base for the torque is selected as the Rated Mechanical Power and Asynchronous Speed,
the torque xme is modified by dividing it by the parameter torqueBase:

                                                       ef f ic   1
                                torqueBase = cosn ·            ·                                   (49)
                                                        100 speedn

where with cosn and ef f ic/100 the base is changed to mechanical power (pgn = sgn · cosn ·
ef f ic/100) and with speedn to asynchronous speed.

#### 6.3.2 Mechanical Torque

Mechanical loads can be defined in PowerFactory by connecting a so-called mdm model (motor-
driven machine) to the input xmdm of the asynchronous machine. Such an external mdm model
can either be defined by a DSL-model or by one of the already available models (M DM 1,
M DM 3 or M DM 5). If no separate mdm model is defined, the asynchronous machine uses
the speed-torque characteristic of the built-in mdm model.

When a generator is defined, the turbine power pt is being initialised using the initial value of
xmt (which is initialised as xmt = −xme). If no external pt is defined, then the mechanical
power remains constant during the simulation (the mechanical power remains constant and
the torque changes). During the simulation, the mechanical torque of the generator is being
<!-- p.20 -->

updated from pt only if speed > 0.001 p.u.. The turbine power pt is based on the active power
pgn and synchronous speed.

The calculation of the mechanical torque xmt depends on if the machine is defined as a motor
or as a generator and from the connected external signals:

              pt     cosn · ef f ic
          
          
                  ·                  p.u. for gen. or pt connected and i torqueBase = 0
          
          
          
           speed         100
          
          
                 pt
          
          
          
                     · speedn        p.u. for gen. or pt connected and i torqueBase = 1
    xmt =      speed                                                                           (50)
          
          
          
                    xmdm              p.u. for motors with external mdm connected
          
          
          
          
          
          
          
          
            mdmlp · speedmdmex        p.u. for motors with internal (build in) mdm
          

where mdmlp and mdmex are the proportional factor and the exponent of the built-in motor-
driven machine characteristic.

#### 6.3.3 Moment of Inertia

The acceleration time constant tag, which is also referred as the mechanical starting time is
equal to tag = 2 · H in s where H is the inertia constant. The following equation is used for
calculating tag depending on the base torque selected:
                           2
                    Jtot · ω0m
                                       s Apparent power and synchronous speed as base
        
        
                   sgn · 1000
        
        
        
 tag =
                     2
            Jtot · ω0m
        
        
                         · (1 − slipr) s Mechanical power and asynchronous speed as base
        
        
            pgn · 1000
        
                                                                                         (51)

where:

     • Jtot is the total moment of inertia consisting of the moment of inertia J defined in the type
       and the moment of inertia Jme of the mechanical load multiplied with the square of the
       gearbox ratio gratio defined in the element:

                            Jtot = J + Jme · gratio2                     kgm2                  (52)

     • ω0m is the rated mechanical angular frequency calculated as:

                                           f requ
                           ω0m = 2 · π ·                            mech.rad/s                 (53)
                                           nppol

     • slipr is the rated slip of the machine:

                                          nppol · anend
                            slipr = 1 −                                    p.u.                (54)
                                           60 · f requ

For the purpose of torsional analysis, an appropriate model can be built using DSL.
<!-- p.21 -->

#### 6.3.4 Speed input

If the speed of the machine is provided through the speedIn input signal, the internal mechanical
equation (where speed is calculated) is ignored and the speed state variable is set to the value
of the input signal speed = speedIn).

### 6.4 Main Flux Saturation

Figure 6.2 shows a main flux saturation curve (full line). For the asynchronous machine this is
the no-load saturation curve measured at synchronous speed. The linear line represents the
air-gap line. The degree of saturation is the deviation of the no-load characteristic curve from
the air-gap line.

                                   Figure 6.2: No-load saturation

The saturation curve of the main flux for TypAsm1 can be defined by a:

    • Quadratic function using parameters SG10 and SG12;
    • Exponential function using parameters SG10 and SG12;
    • smoothed curve with point-pairs of T erminal V oltage and N o Load Current using Tabular
      input.

In all cases, a saturation factor ksat is obtained with which the saturated magnetizing reactance
can be calculated:
                          xmsat = xm · ksat                            p.u.                      (55)
In order to take into account only the current flowing through the magnetisation reactance when
calculating the saturation factor, ksat is being multiplied by a coefficient which is smaller or equal
to one (calculated using a current divider for the magnetisation branch inoload = im + if e ).

There is no distinction made between the unsaturated magnetisation reactance xm , in d- and
q-axis (no saliency is considered for the rotor). Consequently, the no-load saturation function is
considered to be representative for the total main flux.
<!-- p.22 -->

For the RMS simulation, the flux magnitude is calculated using the electrical frequency fe of the
connected terminal as:
                                um = us − (rstr + ı · xstr tot · fe ) · is                  (56)
                                       um
                                ψM =                                                        (57)
                                      ı · fe
In the EMT model, the flux magnitude is calculated from the magnetisation flux :
                                    ψ m = ψ S αβ − xstr tot · is αβ                         (58)

                                    ψM = ψ m · e−ı·φ                                        (59)

#### 6.4.1 Quadratic and Exponential functions

The functions can be defined by specifying the currents i1.0p.u. and i1.2p.u. that are needed to
obtain values of 1 p.u and 1.2 p.u. respectively, of the rated voltage under no-load conditions.
With these values the parameters SG10 and SG12 are calculated as follows:
                                                        i1.0
                                       SG10         =        −1                             (60)
                                                         i0
                                                          i1.2
                                       SG12         =            −1                         (61)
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
                               csat =        ψM                                             (62)
                                      
                                      
                                              0                    else
                                      

        where:
                                                           r
                                                                SG12
                                                    1.2 − 1.2 ·
                                                                SG10
                                       Ag      =         r                                  (63)
                                                               SG12
                                                     1 − 1.2 ·
                                                               SG10
                                                      SG10
                                       Bg      =                                            (64)
                                                    (1 − Ag )2

    • Exponential:
      Based on the same parameters SG10/SG12, an exponential approximation is applied and
      the csat coefficient is calculated as:

                                                                 exp
                                             csat   =    SG10 · ψM                          (65)
        where:
                                                    ln(1.2 · SG10/SG12)
                                      exp     =                                             (66)
                                                            ln(1.2)

The saturation factor ksat is calculated using the csat coefficient as:
                                                           1
                                            ksat    =                                       (67)
                                                        1 + csat
<!-- p.23 -->

#### 6.4.2 Tabular Input

The data from a no-load test measurement on the machine can be entered in a table using the
measured data for the Terminal Voltage and No Load Current.

As in the case of the curves for the slip dependencies, a rounded curve, using the curve smooth-
ing factor satSmoothF ac in %, is created from the entered data. The curve is piecewise linear
where the corner points of the given intervals are rounded using a trigonometric function inter-
polation. The range around the corners which are rounded is defined by the percentage entered
in the curve smoothing factor.

For a certain amplitude of the magnetizing flux (approximated by using the magnetizing voltage),
a value for the current icurve = f (ψM ) is being read from the curve. The saturated value of the
magnetizing reactance is then calculated as:

                                      ψM
                           xmsat =                                       p.u.                      (68)
                                     icurve

The saturation factor can be calculated using Equation 55.

### 6.5 Signals

The signals used in the RMS model are presented in Table 6.1. The signals used in the EMT
model are presented in Table 6.2.

                               Table 6.1: Signals (RMS Simulation)

    Name       Symbol       Unit     Type          Description
    xrtr tot   xrtr tot     p.u.     STATE         Total Rotor reactance (including dependencies)
    psiR r     ψR r         p.u.     STATE         Rotor Flux, Real Part
    psiR i     ψR i         p.u.     STATE         Rotor Flux, Imaginary Part
    speed                   p.u.     STATE         Mechanical Speed
    phiref     φref         rad      STATE         Reference Angle
    pt                      p.u.     IN            Turbine Power
    xmdm                    p.u.     IN            MDM Torque
    f ref                   p.u.     IN            Reference Frequency
    rradd      rradd        p.u.     IN            Additional Rotor Resistance
    bcomp      bcomp        p.u.     IN            Compensation shunt susceptance
    speedIn                 p.u.     IN            Speed input
    xspeed                  p.u.     OUT           Mechanical Speed
    xme                     p.u.     OUT           Electrical Torque
    pgt                     p.u.     OUT           Electrical Power (rated to electrical active power)
    irot                    p.u.     OUT           Rotor Current (Magnitude)

### 6.6 Calculation parameters

The calculation parameters used in the RMS model are presented in Table 6.3. The calculation
parameters used in the EMT model are presented in Table 6.4.
<!-- p.24 -->

                                   Table 6.2: Signals (EMT Simulation)

    Name       Symbol           Unit    Type       Description
    xrtr tot   xrtr tot         p.u.    STATE      Total Rotor reactance (including dependencies)
    psiS a     ψS α             p.u.    STATE      Stator Flux, alpha-component
    psiS b     ψS β             p.u.    STATE      Stator Flux, beta-component
    psiR d     ψR d             p.u.    STATE      Rotor Flux, d-Axis
    psiR q     ψR q             p.u.    STATE      Rotor Flux, q-Axis
    ir d       ir d             p.u.    STATE      Rotor Current, d-Axis
    ir q       ir q             p.u.    STATE      Rotor Current, q-Axis
    speed                       p.u.    STATE      Mechanical Speed
    pt                          p.u.    IN         Turbine Power
    xmdm                        p.u.    IN         MDM Torque
    rradd      rradd            p.u.    IN         Additional Rotor Resistance
    speedIn                     p.u.    IN         Speed input
    phi        φ                rad     OUT        Reference Angle
    xspeed                      p.u.    OUT        Mechanical Speed
    xme                         p.u.    OUT        Electrical Torque
    pgt                         p.u.    OUT        Electrical Power (rated to electrical active power)
    irot                        p.u.    OUT        Rotor Current (Magnitude)

                            Table 6.3: Calculation parameters (RMS Simulation)

    Name           Symbol        Unit     Description
    speedn                       p.u.     Nominal Asynchronous Speed
    rrtr           rrtr          p.u.     Rotor Resistance (including slip dependency if enabled)
    xradd                        p.u.     Additional Rotor Reactance
    xstadd         xstadd        p.u.     Additional Stator Reactance
    xstr tot       xstr tot      p.u.     Total Stator reactance (including dependencies)
    xs sum         xs sum        p.u.     Sum of Stator Circuit Reactances (including xmsat )
    xr sum         xr sum        p.u.     Sum of Rotor Circuit Reactances (including xmsat )
    f rnom                       Hz       Nominal Frequency
    fe             fe            p.u.     Electrical Frequency
    slip                         %        Slip
    us loc         us loc        p.u.     Stator Voltage, Local reference (Complex value)
    im loc                       p.u.     No-Load Current (Reactive), Local reference (Complex
                                          value)
    ir loc         ir loc        p.u.     Rotor Current, Local reference (Complex value)
    if e loc                     p.u.     No-Load Current (Resistive), Local reference (Complex
                                          value)
    psiS loc       ψ S loc       p.u.     Stator Flux, Local reference (Complex value)
    psiR loc       ψ R loc       p.u.     Rotor Flux, Local reference (Complex value)
    islim          islim         p.u.     Stator Current for Locked-Rotor and Nominal Voltage
    irlim          irlim         p.u.     Rotor Current for Locked-Rotor and Nominal Voltage
    xmt                          p.u.     Mechanical Torque
    addmt                        p.u.     Additional Torque
    xmem                         p.u.     Electrical Torque (Motor)
    mdmlp                        p.u.     Proportional Factor of the build-in MDM
    mdmex                                 Exponent of the build-in MDM
    tag                          s        Acceleration Time Constant
    psiM           ψM            p.u.     Magnetizing Flux (Magnitude)
    ksat           ksat                   Saturation Factor
    xmsat          xmsat         p.u.     Saturated Magnetising Reactance
<!-- p.25 -->

                        Table 6.4: Calculation parameters (EMT Simulation)

    Name         Symbol       Unit     Description
    speedn                    p.u.     Nominal Asynchronous Speed
    rrtr         rrtr         p.u.     Rotor Resistance (including slip dependency if enabled)
    xradd                     p.u.     Additional Rotor Reactance
    xstadd       xstadd       p.u.     Additional Stator Reactance
    ccomp                     p.u.     Capacitance (Shunt for Compensation)
    xstr tot     xstr tot     p.u.     Total Stator reactance (including dependencies)
    xs sum       xs sum       p.u.     Sum of Stator Circuit Reactances (including xmsat )
    xr sum       xr sum       p.u.     Sum of Rotor Circuit Reactances (including xmsat )
    islim        islim        p.u.     Stator Current for Locked-Rotor and Nominal Voltage
    irlim        irlim        p.u.     Rotor Current for Locked-Rotor and Nominal Voltage
    f rnom                    Hz       Nominal Frequency
    slip                      %        Slip
    us alpha     us α         p.u.     Stator Voltage, alpha-component
    us beta      us β         p.u.     Stator Voltage, beta-component
    us gamma     us γ         p.u.     Stator Voltage, gamma-component
    is alpha     is α         p.u.     Stator Current, alpha-component
    is beta      is β         p.u.     Stator Current, beta-component
    is gamma     is γ         p.u.     Stator Current, gamma-component
    us dq                     p.u.     Stator Voltage, dq-system (Complex value)
    is dq                     p.u.     Stator Current, dq-system (Complex value)
    im dq                     p.u.     No-Load Current (Reactive), dq-system (Complex value)
    if e dq                   p.u.     No-Load Current (Resistive), dq-system (Complex value)
    psiS dq                   p.u.     Stator Flux, dq-system (Complex value)
    xmt                       p.u.     Mechanical Torque
    addmt                     p.u.     Additional Torque
    xmem                      p.u.     Electrical Torque (Motor)
    mdmlp                     p.u.     Proportional Factor of the build-in MDM
    mdmex                              Exponent of the build-in MDM
    tag                       s        Acceleration Time Constant
    psiM         ψM           p.u.     Magnetizing Flux (Magnitude)
    ksat         ksat                  Saturation Factor
    xmsat        xmsat        p.u.     Saturated Magnetising Reactance
<!-- p.26 -->

## 7 Motor starting

The Motor Starting command can be carried out by using a Dynamic or a Static simulation
type. The dynamic motor starting supports balanced and unbalanced RMS simulations (for
EMT simulation, the motor starting has to be configured manually).

In this section the different types of dynamic motor starting are described. Additional information
is provided in the Motor Starting chapter of the User Manual.

### 7.1 Dynamic Motor Starting

The following starting methods are supported for the dynamic motor starting:

    • Directly Online
    • Star-Delta
    • Variable Rotor Resistance

    • Reactor
    • Auto Transformer

The motor starting method can be selected in the Motor Starting tab of the ElmAsm element
(RMS-Simulation page). If the option Use Motor Starting is not enabled, but anyway the Motor
Starting command is executed, then the Directly Online method is used.

#### 7.1.1 Directly Online

With the Directly Online method, the motor is turned on and connected directly to the network
by the Motor Starting command.

#### 7.1.2 Star-Delta Method

In the star-delta method, the motor is first connected in star configuration in order to reduce
the voltage across its windings. While connected in star√configuration, the input voltages and
currents that are being fed to the model are divided with 3.

After the time specified in Switch to D after (parameter T yd) or if the speed gets higher than the
speed specified in Switch to D at Speed >= (parameter speedyd), the configuration is changed
to Delta (input voltages and currents are not modified anymore).

#### 7.1.3 Variable Rotor Resistance

With this starting method, a user-specified table determines the additional rotor resistance at
different times or for different speed values in the motor starting simulation. The changes of
the additional rotor resistance can be monitored in the results of the simulation using the signal
rradd .
<!-- p.27 -->

#### 7.1.4 Reactor

With this method, the motor is connected initially to the network via a reactance xrea and the
by-pass switch is open (Figure 7.1).

                              Figure 7.1: Additional Stator Reactance

This is implemented in such a way that the value of the additional stator reactance parameter
xstadd is calculated from xrea and is considered by the equations of the motor. The additional
stator reactance is calculated as:
                                 xrea   sgn
                        xstadd =      ·                              p.u.                 (69)
                                 100 ratedStr
where sgn is the type parameter Rated Apparent Power and ratedStr is the Rated Apparent
Power from the reactor. The parameter xstadd can be monitored in the results of the simulation.

Depending on the option Triggered by... (parameter iT rigg), the by-pass switch is closed, short-
circuiting the reactance xrea and setting xstadd = 0. This can be triggered using the time speci-
fied in Bypass after or after the motor speed has reached the value specified in Bypass at speed
≥.

#### 7.1.5 Auto Transformer

The starting scheme of a motor using an auto transformer is shown in Figure 7.2. Initially, the
star-contactor is closed and the by-pass switch is open.

                          Figure 7.2: Auto Transformer Starting Method

The input voltages and currents of the asynchronous machine are modified to take into account
the Tap (autotap) setting of the auto transformer by multiplying them with autotap/100. The
<!-- p.28 -->

additional stator reactance xstadd is calculated from xrea and is taken into the equations of the
motor. The additional stator reactance is calculated as:
                                                     2
                             xrea     sgn        T ap
                    xstadd =      ·          ·                            p.u.               (70)
                             100 ratedStr        100

After the specified time in Release Star Contactor after or when the speed is greater than the
value entered in Release Star Contactor at speed ≥, the star contactor is opened. Since the
by-pass switch is still open, the auto transformer reactance becomes (same as in Equation 69):
                                   xrea   sgn
                        xstadd =        ·                             p.u.                  (71)
                                   100 ratedStr

After the specified time in Bypass after or when the speed is greater than the value in Bypass
at speed ≥, the by-pass switch is closed, short-circuiting the additional reactance and therefore
setting xstadd = 0.
<!-- p.29 -->

## 8 Additional functionality of the RMS and EMT simulations

The functionality of the asynchronous machine models can be increased for the RMS and EMT
simulations by using some predefined parameters/signals that the user can change during the
simulation. Initially these parameters are set to 0 so that they do not have any influence on the
simulation and can be changed by DSL parameter events.

Here is a list and description of the additional parameters/signals:

    • The parameter addmt (in p.u.) is an additional mechanical torque which is added to the
      mechanical torque xmt.

    • The parameter xstadd (in p.u.) is additional stator reactance added to the total stator
      reactance xstr tot . This parameter is being utilised by the Motor Starting Command.
    • The parameter rradd (in p.u.) is additional rotor resistance added to the rotor resistance
      rrtr . This parameter is being utilised by the Motor Starting Command. Also it is being
      used in the Load Flow calculation when with Variable Resistance machine type is defined
      (Basic Data page of the element).
    • The parameter xradd (in p.u.) is additional rotor reactance added to the total rotor reac-
      tance xrtr tot .

All these parameters can be plotted and monitored during the RMS/EMT simulation.
<!-- p.30 -->

## A References

[1] P. Krause, O. Wasynczuk, S. Sudhoff, and S. Pekarek. Analysis of Electric Machinery and
    Drive Systems. Wiley, 2013.
[2] Prabha Kundur. Power System Stability and Control. McGraw-Hill, Inc, 1994.
[3] E. Levi. Impact of iron loss on behavior of vector controlled induction machines. IEEE
    Transactions on Industry Applications, 31(6), Nov/Dec 1995.
