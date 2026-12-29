# PowerFactory 2025 Technical Reference: MMC STATCOM (ElmStatcom)

Source: `TechRef_STATCOM.pdf`, DIgSILENT PowerFactory 2025, 36 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Rating of the MMC STATCOM (p.6)
- 2 Load Flow Analysis (p.7)
  - 2.1 Const. V (p.7)
  - 2.2 Const. Q (p.7)
  - 2.3 Voltage Q-droop (p.7)
  - 2.4 Q(V)-characteristic (p.9)
  - 2.5 Voltage Iq-droop (p.10)
  - 2.6 Phase leg converter voltage (p.11)
  - 2.7 Losses (p.12)
  - 2.8 Negative Sequence (p.13)
    - 2.8.1 Constant impedance model (p.13)
    - 2.8.2 Current source model (p.14)
    - 2.8.3 Voltage source model (p.14)
  - 2.9 Zero Sequence (p.14)
  - 2.10 Pulse Modulation Factor (p.15)
  - 2.11 Operational Limits (p.17)
- 3 Short-Circuit Analysis (p.18)
  - 3.1 Complete Short-Circuit (p.18)
    - 3.1.1 No Short-Circuit Contribution (p.18)
    - 3.1.2 Full Size Converter (p.18)
- 4 Harmonics (p.22)
  - 4.1 Constant voltage (const. V) (p.22)
    - 4.1.1 Phase Correct (p.22)
    - 4.1.2 IEC 61000 (p.23)
  - 4.2 Constant current (const. I) (p.23)
  - 4.3 Interharmonics (p.24)
  - 4.4 Frequency Dependence (p.24)
- 5 RMS-Simulation (p.25)
  - 5.1 Converter Control (p.26)
  - 5.2 Blocking (p.27)
  - 5.3 Inputs/Outputs/State Variables of the RMS model (p.28)
- 6 EMT Simulation (p.29)
  - 6.1 Controlled voltage source model (p.29)
  - 6.2 Detailed equivalent circuit model (p.29)
    - 6.2.1 Control of Detailed equivalent circuit (p.30)
    - 6.2.2 Blocking Mode (p.31)
  - 6.3 Submodel (p.31)
  - 6.4 Inputs/Outputs/State Variables of the EMT model (p.31)
    - 6.4.1 Inputs/Outputs/State Variables of the Controlled voltage source EMT model (p.31)
    - 6.4.2 Inputs/Outputs/State Variables of the Detailed equivalent circuit EMT model (p.32)
- References (p.32)

---
<!-- p.5 -->

## 1 General Description

This document describes the PowerFactory MMC STATCOM model (ElmStatcom), as used for
the various steady-state and dynamic power system analysis functions in PowerFactory.

This model can be used to represent a Modular Multilevel Converter (MMC) based Static Syn-
chronous Compensator (STATCOM) in full-bridge configuration.

The MMC STATCOM has three phase legs which can be connected in a Y or in a ∆ connection
(as shown in Figure 1.1). Each phase leg consists of the following elements in series:

    • Phase leg reactor,
    • Multiple full-bridge MMC submodules (as shown in Figure 1.2) connected in series,
    • Start-up resistor with a bypass switch.

                       Figure 1.1: MMC STATCOM Y and ∆ connections

                               Figure 1.2: Full-bridge submodule

The power flow of the MMC STATCOM model is defined as load oriented. This means that a
<!-- p.6 -->

positive reactive power corresponds to inductive behaviour and negative reactive power corre-
sponds to capacitive behaviour.

### 1.1 Rating of the MMC STATCOM

The Rated apparent power and the Rated current of the MMC STATCOM are based on the input
data of the element. In order to calculate them, the entered Rated reactive power (Qr) and the
losses at rated current are being used. These losses are calculated based on the following
losses per phase leg (defined at rated current):

    • No-load losses (P loss0) at rated current in kW,
    • Linear dependent losses(P loss1) at rated current in kW,

    • Quadratic dependent losses(P loss2) at rated current in kW,
    • Phase leg reactor losses calculated based on the Phase leg reactor Resistance (Rleg) in
      Ω.
<!-- p.7 -->

## 2 Load Flow Analysis

The load flow control of the ElmStatcom can be defined in the element or by using an External
station controller.

The MMC STATCOM load flow model supports five internal control modes:

    • Const. V

    • Const. Q
    • Voltage Q-droop
    • Q(V)-characteristic

    • Voltage Iq-droop

If an External station controller is being used, its settings have precedence over the internal
MMC STATCOM control settings.

### 2.1 Const. V

The MMC STATCOM controls the voltage at the local bus or at a specified remote bus. The
remote bus can be defined by using the Remote control flag and specifying a Controlled node.

The voltage Setpoint can be defined as local or as bus target voltage. In the last case, the
MMC STATCOM controls the voltage at the defined Target Voltage on the load flow page of the
controlled terminal.

The reactive power will be increased or decreased till either the voltage setpoint or the total or
reactive current limit (if the option Consider Reactive Power Limits in the Load Flow command
is enabled) is reached.

### 2.2 Const. Q

The MMC STATCOM controls the reactive power flow at the defined Q Setpoint. The control
location can be either as local (i.e. at the cubicle where the element is connected) or as remote.
The remote location can be defined by using the Remote control flag and specifying a remote
cubicle.

### 2.3 Voltage Q-droop

Figure 2.1 shows the Voltage Q-droop control mode. The droop control corresponds to a pro-
portional control. This means the amount of reactive power is calculated in proportion to the
deviation from the voltage setpoint. The droop control can be used if several voltage controlling
devices are placed close together.
<!-- p.8 -->

                               Figure 2.1: Voltage Q-droop control

It is possible to measure the voltage remotely by using the Remote control flag. Otherwise, the
local bus voltage is considered. It is also possible to control the reactive power remotely by
selecting a cubicle for Q measured at. Otherwise, the local reactive power is considered.

When set to Voltage Q-droop control, a droop value can be entered. The local or remote voltage
is controlled according to the equations below. The equation is also represented graphically in
Figure 2.2.

When the load option Consider reactive power limits is enabled, the voltage limits uspmax and
uspmin are considered.

                           u = usetpoint + dusetpoint + ∆udroop                              (1)
                               
                               uspmax if u > uspmax
                               
                           u = uspmin if u < uspmin                                          (2)
                                ′
                               
                                 u          if u >= uspmin & us <= uspmax
                               Q − Qsetpoint
                    ∆udroop =                                                                (3)
                                   Qdroop
                               Sr · 100
                      Qdroop =                                                               (4)
                               ddroop

where:

    • u is the actual voltage value at the controlled terminal (local or remote)
    • usetpoint is the specified voltage setpoint (e:usetp)
    • uspmax , uspmin is the max. and min. voltage setpoint (e:usp max, e:usp min)
    • ∆udroop is the voltage deviation
    • dusetpoint is the voltage signal coming from the station controller, when the station con-
      troller is set to Voltage Setpoint Adaptation method, otherwise is zero by default. Please
      consult the Technical Reference of the Station Controller
    • Q is the actual reactive power output (local or remote)
    • Qsetpoint is the specified dispatch reactive power (e:qsetp)
    • Qdroop is the additional reactive power for the specified voltage droop
    • Qr is the rated reactive power (e:Qr )
    • ddroop is the voltage droop value specified in percentage (e:ddroop)
<!-- p.9 -->

By re-writing the above equations, the injected reative power is calculated as:

                                Q = Qdroop · ∆udroop + Qsetpoint                                (5)

                              Figure 2.2: Voltage Q-droop control

It can be inferred that a droop value of ddroop = 1% and a voltage deviation of ∆udroop = 0.01
p.u. result in an additional reactive power of 100% of the rated reactive power of the MMC
STATCOM. Similarly, a droop value of 2% and the same voltage deviation of 0.01 p.u. result in
an additional reactive power of 50% of the rated apparent power of the MMC STATCOM.

### 2.4 Q(V)-characteristic

The Q(V) characteristic is a reactive power control and follows a specified characteristic.

The local controller acts as a reactive power controller with a variable voltage-dependent set-
point. While the reference voltage is within the deadband, the entered reactive power setpoint
is kept. If the reference voltage leaves the deadband, the reactive power setpoint is adapted
according to the droop entered by the user and the voltage deviation from the respective end of
the deadband.

The characteristic can be defined by using a separate Q(V)-Curve (IntQvcurve) in the opera-
tional library of the project or in a customer library. The characteristic is then specified in the
Q(V)-Curve object.

For further details regarding using Q(V)-curve object (IntQvcurve), see Technical Reference of
the Q(V)-Curve

Note: The Q(V)-curve can be configured having a generator or a load oriented droop direction.
Normally, for the MMC STATCOM element it should be defined as load oriented (inductive reac-
tive power is positive). In case of the curve is defined in generator oriented direction, the droop
is rotated and in addition the reactive power limits of the curve Qmin and Qmax .

The Q(V)-curve can be shifted horizontally when defined with voltage deadband by changing
the dispatched reactive power, and shifted vertically when defined without voltage deadband by
changing the reference voltage parameter (e:u0qvref, internally mapped to the voltage setpoint
parameter e:usetp).
<!-- p.10 -->

In case the option Consider Reactive Power Limits in the Load Flow command is enabled and
Total current or Reactive current limits of the MMC STATCOM is reached before the min. or
max. reactive power limit of the Q(V)-Curve, the characteristic is limited by the MMC STATCOM
limits.

### 2.5 Voltage Iq-droop

The block diagram for this option is shown in Figure 2.3. When the load option Consider reactive
power limits is enabled, the voltage limits uspmax and uspmin are considered.

The Voltage Iq-droop control corresponds to a reactive current controller, in which the reac-
tive current is calculated in proportion to the deviation from the voltage setpoint entered in the
element.

                               Figure 2.3: Voltage Iq-droop control

The voltage reactive current droop in p.u. is based on the rated reactive current of the MMC
STATCOM and it is calculated as follows:

                           u = usetpoint + dusetpoint + ∆udroop                                (6)
                               
                               uspmax if u > uspmax
                               
                           u = uspmin if u < uspmin                                            (7)
                               
                                 u          if u >= uspmin & us <= uspmax
                               

                               Iq − Iqsetpoint
                    ∆udroop =                                                                  (8)
                                Kdroop · Iqr
                                 100
                      Kdroop =                                                                 (9)
                               ddroop

with the reactive current setpoint:

                                                    Qsetpoint
                                       Iqsetpoint = √                                        (10)
                                                      3 · Unom

and with the rated reactive current:

                                                     Qr
                                           Iqr = √                                           (11)
                                                     3 · Ur
<!-- p.11 -->

where:

    • u is the actual voltage value at the terminal
    • usetpoint is the specified voltage setpoint (e:usetp)

    • uspmax , uspmin is the max. and min. voltage setpoint (e:usp max, e:usp min)
    • ∆udroop is the voltage deviation
    • dusetpoint is the voltage signal coming from the station controller, when the station con-
      troller is set to Voltage Setpoint Adaptation method, otherwise is zero by default. Please
      consult the Technical Reference of the Station Controller
    • Iq is the reactive current output of the machine in kA
    • Iqsetpoint is the reactive current setpoint of the MMC STATCOM in kA, calculated by using
      the nominal voltage of the connected busbar

    • Kdroop is the gain
    • ddroop is the voltage droop value specified in percentage (e:ddroop)
    • Unom is the nominal voltage of the corresponding connected busbar in kV (e:uknom)

    • Ur is the rated voltage of the MMC STATCOM in kV (e:Ur )
    • Iqr is the rated reactive current in kA
    • Qr is the rated reactive power in Mvar (e:Qr )

                               Figure 2.4: Voltage Iq-droop control

The dispatched reactive current setpoint Iqsetpoint is calculated by using the nominal voltage of
the connected busbar instead of the rated voltage of the MMC STATCOM.

### 2.6 Phase leg converter voltage

The internal phase leg converter voltage of the MMC STATCOM is a resulting quantity from the
Load Flow calculation.
<!-- p.12 -->

    • Y connection:
      For a Y connected MMC STATCOM, the internal phase leg converter voltages in kV are
      calculated according to the following equations:

                                       Uconv,A = |U A − Z leg · I leg,A |                                         (12)
                                       Uconv,B = |U B − Z leg · I leg,B |                                         (13)
                                       Uconv,C = |U C − Z leg · I leg,C |                                         (14)

      and
                                                                        Lleg
                                   Z leg = Rleg + j · 2 · π · F nom ·                                             (15)
                                                                        1000
      where:
        – U A , U B , U C are the phase-ground bus phasor voltages in kV
        – I leg,A , I leg,B , I leg,C are the MMC STATCOM phasor currents in kA
        – F nom is the nominal frequency of the grid
        – Rleg and Lleg are the phase leg reactor resistance and reactance (e:Rleg, e:Lleg)
    • ∆ connection:
      For a ∆ connected MMC STATCOM, the internal phase leg converter voltages in kV are
      calculated according to the following equations:

                                   Uconv,AB = |U AB − Z leg /3 · I leg,AB |                                       (16)
                                   Uconv,BC = |U BC − Z leg /3 · I leg,BC |                                       (17)
                                   Uconv,CA = |U CA − Z leg /3 · I leg,CA |                                       (18)

      where:
        – U AB , U BC , U CA are the line-line bus phasor voltages in kV
        – I leg,AB , I leg,BC , I leg,CA are the internal leg phasor currents in kA
        – F nom is the nominal frequency of the grid
      For example, Ileg,AB is the phasor current in kA in the leg connected between phase A
      and phase B.

### 2.7 Losses

The losses of the MMC STATCOM are taken into account in the load flow equations. In the
equations below, (P loss0) is the No-load losses, P loss1 is the Linear dependent losses, P loss2
is the Quadratic dependent losses and Rleg is the phase leg reactor resistance.

    • Y connection:
      The total losses in kW, P loss, are calculated as:

                             "                                                            2                         #
                     X                              Ileg,k                       Ileg,k                           2
        P loss =             P loss0 + P loss1 ·              + P loss2 ·                       + Rleg · Ileg,k
                                                   Ileg,nom                     Ileg,nom
                   k=A,B,C
                                                                                                                  (19)

      where Ileg,k is the magnitude of leg (or phase) current in kA.
<!-- p.13 -->

        Ileg,nom is calculated as:

                                                                     Sr
                                                 Ileg,nom = √                                                        (20)
                                                                     3 · Ur

    • ∆ connection:
      The total losses in kW, P loss, are calculated as:

                                "                                                                 2                         #
                       X                                   Ileg,k                        Ileg,k                           2
        P loss =                    P loss0 + P loss1 ·               + P loss1 ·                       + Rleg · Ileg,k
                                                          Ileg,nom                      Ileg,nom
                   k=AB,BC,CA
                                                                                                                     (21)

        where Ileg,k is the magnitude of the leg current in kA. For ex, Ileg,AB is the magnitude of
        the current in kA in the leg connected between phase A and phase B.
        Ileg,nom is calculated as:

                                                                      Sr
                                                  Ileg,nom =                                                         (22)
                                                                    3 · Ur

### 2.8 Negative Sequence

In unbalanced load flow studies, the MMC STATCOM can be represented at the negative se-
quence as a constant impedance, as a current source or as a voltage source model.

#### 2.8.1 Constant impedance model

If no input are connected, a constant impedance model is considered. The equations describing
the negative sequence behaviour of the converter are:

    • For a Y connection:
                                                              
                                             U 2 − Z leg + Z 2 · I 2 = 0                                             (23)

    • For a ∆ connection:
                                                                
                                            U 2 − Z leg /3 + Z 2 · I 2 = 0                                           (24)

        where:
          – Z 2 is the additional negative sequence impedance in Ω which can be specified (in
            p.u.) on the Load Flow page
          – I 2 is the MMC STATCOM negative sequence current phasor in kA
          – U 2 is the bus negative sequence voltage phasor in kV

The negative sequence impedance Z 2 can be used for example to emulate the action of a
controller which blocks the flow of negative sequence current.
<!-- p.14 -->

#### 2.8.2 Current source model

In the load flow calculation it is possible to control the injected negative sequence current
through the input i2r set and i2i set, using a Quasi-Dynamic Simulation Model (ElmQdsl).

When these input are connected, the negative sequence current I 2 injected into the grid is
given, independently of the Y or ∆ connection, by:

                                   (i2r set + j · i2i set) · Ir = I 2                     (25)

where:
                                                     Sr
                                            Ir = √                                        (26)
                                                     3 · Ur

and I 2 is the MMC STATCOM negative sequence current phasor in kA.

#### 2.8.3 Voltage source model

The internal phase leg converter negative sequence voltage can be controlled by connecting
the input u2r set and u2i set, using a Quasi-Dynamic Simulation Model (ElmQdsl).

The equations describing the negative sequence behaviour of the converter are different, de-
pending on the connection.

    • For a Y connection:
                                                     Ur
                           (u2r set + j · u2i set) · √ = U 2 − (Z leg + Z 2 ) · I 2       (27)
                                                      3

    • For a ∆ connection:
                                                     π
                                                  j·   Ur          Z leg
                       (u2r set + j · u2i set) · e 6 · √ = U 2 − (       + Z 2) · I 2     (28)
                                                        3           3

        where:
          – Z 2 is the additional negative sequence impedance in Ω which can be specified (in
            p.u.) on the Load Flow page
          – I 2 is the MMC STATCOM negative sequence current phasor in kA
          – U 2 is the bus negative sequence voltage phasor in kV

Typically, the additional negative sequence impedance Z 2 is defined as zero if the negative
sequence input are connected.

The 30 degrees phase shift in Equation 28 is due the ∆ connection. This means that in order
to counteract the bus negative sequence voltage U 2 , the input voltage must be provided with a
-30 degrees phase shift as compared to U 2 .

### 2.9 Zero Sequence

Since the MMC STATCOM does not support grounded configurations, the zero sequence cur-
rent is always zero.
<!-- p.15 -->

### 2.10 Pulse Modulation Factor

At fundamental frequency, the converter is modelled by a DC-voltage controlled AC-voltage
source. The AC voltage is obtained applying sinusoidal modulation. The pulse modulation
factor, P m, of the MMC STATCOM is a resulting quantity from the Load Flow calculation:

                                       P m = P mr + j · P mi                                   (29)

where P mr and P mi are the real and imaginary part of the pulse modulation factor and are
both available as result from the Load Flow calculation.

For values of |P m| < 1 (where |P m| is the modulation factor magnitude), the equations de-
scribed below are applied.

The phase-leg converter voltage defined in Section 2.6. The DC voltage in the equations below
is defined as:

                                   UDC = N submod · U capnom                                   (30)

where N submod is the Number of submodules per phase leg and U capnom is the Nominal DC
voltage of capacitors defined on the Basic Data page.

Note: The MMC STATCOM takes always into account the limitation due to the actual DC volt-
     age. If not enough DC voltage is available, the load flow control objective might not
     be achieved and a high current can flow through the MMC STATCOM. In this case,
     the warning message ”Maximum PWM factor reached. Not enough DC voltage to control
     the converter ” is printed in the output window. The DC voltage should then be increased,
     by increasing the number of submodules per phase leg and/or the nominal DC voltage of
     the capacitors.

    • For a Y connection:
      For values of P m < 1, the relationship between the pulse modulation factor and the line-
      line leg converter voltage is:

                                       Uconv,LL = K0 · P m · UDC                               (31)
                                                  √
                                                    3
                                            K0 = √                                             (32)
                                                    2

       In case of P m ≥ 1 and with sinusoidal PWM modulation, the MMC STATCOM starts
       saturating resulting in the fundamental frequency relationship between the RMS-value of
       the line-line leg converter voltage and the DC-voltage according to Figure 2.5. In this case,
       for values of P m ≥ 1, the saturated values of Pm is used instead, which is calculated as
       follows:
                                                                                             
                                                                                            1
                                                               cos arcsin
                    Pm                1      1                   1                        Pm
         P msat =        · arcsin          − · sin 2 · arcsin            +
                    π/2             Pm       2                  Pm                  π/4
                                                                                                (33)
<!-- p.16 -->

                 Figure 2.5: MMC STATCOM saturation curve, Y connection

     At full saturation, the
                           √ratio between the line-line leg converter voltage and the DC-voltage
     reaches the value 2 6/π.

    • For a ∆ connection:
      For values of P m < 1, the relationship between the pulse modulation factor and the phase
      leg (which is connected line-line) converter voltage is:

                                      Uconv = K0 · P m · UDC                               (34)
                                               1
                                        K0 = √                                             (35)
                                                2

     In case of P m ≥ 1 and with sinusoidal PWM modulation, the MMC STATCOM starts
     saturating resulting in the fundamental frequency relationship between the RMS-value of
     the phase leg converter voltage and the DC-voltage according to Figure 2.5. In this case,
     for values of P m ≥ 1, the saturated values of Pm is used instead as presented in Equation
     33.

                 Figure 2.6: MMC STATCOM saturation curve, D connection
<!-- p.17 -->

       At full saturation, the
                             √ ratio between the phase leg converter voltage and the DC-voltage
       reaches the value 2 2/π.

### 2.11 Operational Limits

If the load flow option Consider reactive power limits is used, then the current injected by the
MMC STATCOM is limited by the maximum Total current limit and by the minimum and maximum
Reactive current limits. These are defined on the Operational Limits tab of the Load Flow page.

The Total current limit accounts for the active power losses of the MMC STATCOM and its
magnitude should be higher than the Reactive current limits.

A negative value of a Reactive current limit implies capacitive operation of the MMC STATCOM.
A positive value implies inductive operation. By defining for example the minimum Reactive
current as 0 p.u. and the maximum as 1 p.u., the MMC STATCOM is limited to operate only in
inductive mode.

Note: The current limits can be achieved as long as enough DC voltage has been defined for
     the MMC STATCOM. If not enough DC voltage is available, the MMC STATCOM may lose
     its ability to control the current and as a result the current limits might not be respected.
     See also Section 2.10.
<!-- p.18 -->

## 3 Short-Circuit Analysis

The MMC STATCOM is considered only for Complete Short-Circuit calculations. Its contribution
is ignored for VDE/IEC Short-Circuit calculations.

### 3.1 Complete Short-Circuit

#### 3.1.1 No Short-Circuit Contribution

If the No short-circuit contribution flag is selected, the PWM-converter will not contribute to
Complete Short-Circuit calculations.

#### 3.1.2 Full Size Converter

In this configuration both subtransient and transient contributions are modelled as constant cur-
rent injections. The MMC STATCOM contributes an additional fixed positive sequence current
at its terminals. The magnitude of this current depends on the voltage dip after the short-circuit
calculation has been performed with only rotating machines participating. The angle of the cur-
rent is chosen so that the additional voltage at the fault location, caused by the current injection,
is in phase with the pre-fault voltage.

The corresponding equivalent circuit is shown in Figure 3.1.

Figure 3.1: Equivalent positive sequence circuit for the MMC STATCOM used in the complete
short-circuit calculation

The magnitude of the injected current, |∆I1 |, is calculated as follows:

                                       |U 1,ldf | − |U 1,rot |
                              ∆u1 =                                                             (36)
                                                 Ur
                                       (
                                         K · ∆u1 · Ir if K · ∆u1 < imax
                             |∆I 1 | =                                                          (37)
                                         imax · Ir          if K · ∆u1 ≥ imax

where:

    • imax is the maximum current injection in p.u. (e:imax)
                                                 √
    • Ir is the nominal current in kA (Ir = Sr /( 3 · Ur ))
    • Sr is the MMC STATCOM rated apparent power in MVA (e:Sr )
<!-- p.19 -->

    • Ur, is the MMC STATCOM rated voltage in kV (e:Ur )

    • U 1,ldf is the positive-sequence pre-fault voltage in kV
    • U 1,rot is the retained positive-sequence voltage from rotating machines in kV
    • K is a scaling factor, (e:K )

The calculated voltage dip ∆u1 and the magnitude of the infeed ∆i1 = |∆I 1 |/Ir are also avail-
able as calculation parameters, as shown in Table 3.1.

                             Table 3.1: Additional calculation parameters

                Parameter       Description                                   Unit
                du1ss           Subtransient voltage dip, pos. sequence       p.u.
                du1s            Transient voltage dip, pos. sequence          p.u.
                di1ss           Subtransient current infeed, pos. sequence    p.u.
                di1s            Transient current infeed, pos. sequence       p.u.

Voltage Deadband

Additionally, a voltage deadband for the current injection can be enabled. This expands the
calculation of |∆I1 | to the following:

                                      Uref − |U 1,rot |
                              ∆u1 =                                                           (38)
                                            Ur
                                      
                                      0
                                                       if ∆u1 ≤ 0
                             |∆I 1 | = K · ∆u1 · Ir if K · ∆u1 < imax                         (39)
                                      
                                        imax · Ir       if K · ∆u1 ≥ imax
                                      

where:

    • Uref is the reference voltage for the deadband in kV
         – From pre-fault voltage: Uref = |U 1,ldf | − uDB · UN
         – From nominal voltage: Uref = (1 − uDB ) · UN
    • uDB is the voltage deadband in p.u. (e:uDeadband)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)

Current Iteration

The standard model for the constant current injection, as described above, is likely to result
in a contribution higher than the specified maximum current when using load flow initialisation
and the fault is neither electrically close nor far away. While an exact replication of the real
world behaviour is hard to achieve due to the vast variety of different dynamic control strategies,
a good approximation can be achieved with the Current iteration enabled in the short-circuit
command.
<!-- p.20 -->

After the first half of the iteration has converged so that the voltage drop from rotating machine
contributions can be determined, static generators and converters are enabled and contribute
to the short-circuit as described in Equation 37. Subsequent iterations adjust the magnitude of
the injected current |∆I 1 | so that the following two conditions are satisfied:

                                       0 ≤ |∆I 1 | ≤ ∆I1,max                                 (40)
                                    |I 1 | = U 1 · Y ldf − ∆I 1 ≤ imax · Ir                  (41)

where:

     • ∆I1,max is the maximum current injection according to Equation 37
     • I 1 is the positive-sequence contribution of the MMC STATCOM in kA

     • U 1 is the positive-sequence voltage in kV
     • Y ldf is the load flow admittance in S
     • imax is the maximum current injection in p.u. (e:imax)
                                                  √
     • Ir is the nominal current in kA (Ir = Sr /( 3 · Ur ))
     • Sr is the rated apparent power in MVA (e:Sr )
     • Ur is the rated AC voltage in kV (e:Ur )

Note: The iterative process only adapts the magnitude of the injected current |∆I 1 |, not the
     phase angle.

The calculated maximum injection ∆i1,max = |∆I 1,max |/Ir and an indication whether the injec-
tion was limited are available as calculation parameters, as shown in Table 3.2.

                               Table 3.2: Additional calculation parameters

            Parameter        Description                                          Unit
            di1ssmax         Maximum subtransient current infeed, pos. sequence   p.u.
            di1smax          Maximum transient current infeed, pos. sequence      p.u.
            icursslim        Subtransient current limited
            icurslim         Transient current limited

The possible values for the limiting parameters are as follows:

 −1: in lower limit, i.e. |I 1 | = U 1 · Y ldf

    0: not limited , i.e. |I 1 | = U 1 · Y ldf − ∆I 1,max

    1: in upper limit, i.e. |I 1 | = imax · Ir
<!-- p.21 -->

Unbalanced Faults

For unbalanced faults, the negative model is described by Equation 43. Dedicated sets of
parameters for the negative sequence impedance (e:r2shc and e:x2shc) are used.

                                          z 2 = r2shc + j · x2shc                   (42)
                                 u2 − u2,ldf = z 2 · (i2 − i2,ldf )                 (43)

where:

    • u2 is the negative-sequence voltage in p.u.

    • u2,ldf is the negative-sequence voltage in p.u. from load flow
    • i2 is the negative-sequence current in p.u.
    • i2,ldf is the negative-sequence current in p.u. from load flow
    • r2shc is the negative-sequence short-circuit resistance (e:r2shc)

    • x2shc is the negative-sequence short-circuit reactance (e:x2shc)

The zero sequence current of the MMC STATCOM is always zero.
<!-- p.22 -->

## 4 Harmonics

In harmonics studies the MMC STATCOM can be modelled either as a constant harmonic volt-
age source or as a constant harmonic current source

Harmonics can be defined by selecting an associated type on the Harmonics page of the MMC
STATCOM element, parameter Model. The two models are described below.

### 4.1 Constant voltage (const. V)

The constant voltage model allows the selection of a harmonic voltage type (TypHmcvolt) or an
Op.-dependent harmonic voltage type (TypHmcopvolt). The spectrum of harmonic voltages can
be entered as phase correct or IEC 61000.

This model uses the impedance of the leg reactor (i.e. for positive- and negative-sequence).

#### 4.1.1 Phase Correct

The equations describing the behaviour is this case are described below. First, the internal
positive-sequence converter voltages is calculated from the load flow voltage and current as

                                       u1,conv = u1,ldf − z 1 · i1,ldf                               (44)

The injected positive- and negative-sequence harmonic voltages are then calculated as:

                                 u1,hrm = u1,hmcvolt · |u1,conv | · eh·phiA                          (45)
                                                                         h·phiA
                                 u2,hrm = u2,hmcvolt · |u1,conv | · e                                (46)

where:
                                                            Sr
             z 1 = (Rleg + j · 2 · π · F nom · Lleg · 0.001) ·                for Y connection       (47)
                                                            Ur 2
                  (Rleg + j · 2 · π · F nom · Lleg · 0.001) Sr
             z1 =                                          · 2                    for ∆ connection   (48)
                                       3                    Ur
and where:

    • u1,ldf is the positive-sequence bus voltage from load flow
    • i1,ldf is the positive-sequence current from load flow

    • u1,hmcvolt is the positive-sequence harmonic injection defined in the harmonic voltage type
      (through magnitude and angle)
    • u2,hmcvolt is the negative-sequence harmonic injection defined in the harmonic voltage
      type (through magnitude and angle)
    • phiA is the angle in radians of phase A voltage from load flow

    • h is the actual harmonic order
    • F nom is the nominal frequency of the grid
    • Rleg and Lleg are the phase leg resistance (e:Rleg) and inductance (e:Lleg)
<!-- p.23 -->

    • Sr is the rated apparent power in MVA (e:Sr )

    • Ur is the rated voltage in kV (e:Ur )

Finally, the equations valid for the constant harmonic voltage model are:

                                          u1,hrm = u1,h − z 1,h · i1,h                       (49)
                                          u2,hrm = u2,h − z 2,h · i2,h                       (50)

where:

    • u1,h is the positive-sequence bus voltage at the actual harmonic order

    • u2,h is the negative-sequence bus voltage at the actual harmonic order
    • i1,h is the positive-sequence current at the actual harmonic order
    • i2,h is the negative-sequence current at the actual harmonic order

and where:
                                                                   Sr
      z 1,h = z 2,h = (Rleg + j · 2 · π · h · fnom · Lleg · 0.001) ·      for Y connection   (51)
                                                                   Ur 2
                      (Rleg + j · 2 · π · h · fnom · Lleg · 0.001) Sr
      z 1,h = z 2,h =                                             · 2     for ∆ connection   (52)
                                            3                      Ur

In Equation 51, if a frequency characteristic was defined the values for Rleg and Lleg are
changed accordingly.

The zero-sequence current is always zero.

#### 4.1.2 IEC 61000

If the harmonic voltage source is defined as IEC 61000, an equivalent harmonic current is
calculated and injected into the grid. The harmonic current is calculated as:
                                                          uiec,h
                                                 iiec =                                      (53)
                                                           z 1,h

where uiec,h is the IEC harmonic voltage magnitude defined in the harmonic voltage type, z 1,h
is defined in Equation 51.

### 4.2 Constant current (const. I)

In many applications, harmonic injections are given as harmonic current injections at the output
of the converter. When set to const. I, the MMC STATCOM is modelled as a harmonic current
source in parallel with an admittance. The spectrum of harmonic currents can be entered using
the harmonic sources type (TypHmccur ) as either balanced, unbalanced or IEC61000. In ad-
dition, the harmonic currents can be specified to refer to either the fundamental current or the
rated current.

The parallel admittance is determined by the user-defined values for positive, negative and zero
sequence resistance and reactance. Positive sequence values (r1hmc and x1hmc) are used
<!-- p.24 -->

for harmonic orders 4, 7, 10, etc. Negative sequence values (r2hmc and x2hmc) are used for
harmonic orders 2, 5, 8, etc.

It should be noted that these resistances and reactances (r1hmc, x1hmc, r2hmc and x2hmc)
are used only when the harmonic current source representation is selected.

For further info on the definition of the harmonic current injection, please refer to the User
Manual.

### 4.3 Interharmonics

Interharmonics resulting from modulations are typical for pulse-width modulated converters.
The angle of the harmonic spectrum table is defined with reference to the fundamental fre-
quency component of each phase assuming that a fundamental frequency component of zero
degrees corresponds to a cosine shape.

### 4.4 Frequency Dependence

It is possible to specify a frequency dependence for the sequence resistance and reactance. If
no frequency dependence is specified, the resistance value is considered to be constant with
respect to frequency, while the value of the reactance is considered proportional to frequency
(i.e. the value of the inductance is considered constant with respect to frequency).

The frequency dependency of the impedance can be considered by using characteristics. Sev-
eral types of characteristics can be applied to the resistances and reactances shown on the
Frequency Dependencies tab of the Power Quality/Harmonic page of the MMC STATCOM:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)
    • Matrix Characteristic (ChaMat)

For example, when using the vector characteristic, values for the resistance can be entered for
predefined frequencies (defined through a frequency scale). When using the frequency polyno-
mial characteristic, the resistance can be made frequency dependent using the parameters a
and b according to the functions:
                                                                            
                                                                           b
                          r(f ) = r · k(f ) = r · (1 − a) + a · (f /fnom )                (54)
                                                                            
                                                                           b
                          r(f ) = r · k(f ) = r · 1 + a · ((f /fnom ) − 1)                (55)
<!-- p.25 -->

## 5 RMS-Simulation

At fundamental frequency, the converter is modelled by a DC-voltage controlled AC-voltage
source conserving active power balance between AC- and DC-side.

In this section, the model as used for the unbalanced RMS simulation is presented. For the bal-
anced RMS simulation, only the positive sequence equations are used. Further, no summation
is needed when calculating the current dependent losses.

The positive and negative sequence voltages at the converter are calculated dependent on the
connection of the MMC STATCOM:

    • For a Y connection:
                                      U 1conv = U 1 − Z leg · I 1leg                         (56)
                                      U 2conv = U 2 − Z 2 · I 2leg                           (57)

    • For a ∆ connection:
                                     U 1conv = U 1 − Z leg /3 · I 1leg                       (58)
                                     U 2conv = U 2 − Z 2 · I 2leg                            (59)
     where, the positive I 1leg and negative I 2leg sequence currents are shifted for −30 degrees
     due to the delta connection.

Active power conservation between AC- and DC-side is assumed, leading to:
                      P1conv + P2conv = P l0 + P l1 + P l2 + P cap                           (60)
                               P1conv = ℜ(U 1conv · I 1leg )                                 (61)
                               P2conv = ℜ(U 2conv · I 2leg )                                 (62)
                                                              2
                                  P l0 = 3 · Gloss0 · U ceq                                  (63)
                                         P loss0/1000
                               Gloss0 =         2
                                                                                             (64)
                                              Uceq
                                                                       
                                         X                      Ileg,k
                                  P l1 =      P loss1/1000 ·                                 (65)
                                                              Ileg,nom
                                          k
                                             "                           2 #
                                         X                        Ileg,k
                                  P l2 =       P loss2/1000 ·                                (66)
                                                                Ileg,nom
                                          k
                                                         d U ceq
                                 P cap = U ceq · Ceq ·                                       (67)
                                                           dt
where:

    • P1conv and P2conv : Positive and negative sequence losses behind the series reactor in
      MW
    • P l0: No load losses in MW, where U ceq = U dc is voltage of the DC capacitor
    • P l1 and P l2: Linear dependent and quadratic dependent losses in MW calculated based
      on the connection configuration using the ratio of the leg current magnitudes Ileg,k and the
      nominal leg current Ileg,nom :
         – ∆ connection: k = AB,BC,CA
                                                              Sr
                                              Ileg,nom =                                     (68)
                                                            3 · Ur
<!-- p.26 -->

         – Y connection: k = A,B,C
                                                            Sr
                                             Ileg,nom = √                                    (69)
                                                            3 · Ur

    • P cap: Capacitor losses where the equivalent capacitance is selected as:

                                                 3 · Ccap/1000
                                         Ceq =                                               (70)
                                                   N submod
      where N submod is the Number of submodules per phase leg

The following positive sequence equation must be satisfied for the MMC STATCOM:

                         U 1conv = K0 · U ceq · P m · (cosphi + ȷ · sinphi)                  (71)

where:

    • U 1conv : Positive sequence converter voltage

    • K0 : Constant depending if the element is connected in Y or in ∆:
                               1
         – ∆ connection: K0 = √
                                2
                              √
                                3
         – Y connection: K0 = √
                                2
    • U ceq = U dc = N submod · U capnom: Equivalent capacitor voltage where N submod is
      the Number of submodules per phase leg and U capnom is the Nominal DC voltage of
      capacitors defined on the Basic Data page.

    • P m: Modulation index magnitude
    • cosphi and sinphi: Resulting angle as defined in 5.1

For values of P m ≥ 1, the saturated values of Pm is used instead, which is calculated as follows:
                                                                                     
                                                                                    1
                                                         cos arcsin
            Pm                1       1                   1                        Pm
  P msat =       · arcsin          − · sin 2 · arcsin             +                           (72)
            π/2              Pm       2                  Pm                   π/4

In unbalanced RMS simulations, the MMC STATCOM can be represented at the negative se-
quence as a voltage source model. The negative sequence equation is written in model p.u.
and used the input signals u2r in and u2i in with which the negative sequence voltage can be
controlled:

                                   u2conv = u2r in + ȷ u2i in                                (73)

The zero sequence equation sets the zero sequence current to 0.

### 5.1 Converter Control

The pulse width modulation index (magnitude and phase) can be defined and controlled in
different ways, depending on the application:
<!-- p.27 -->

    • P mr, P mi: Real and imaginary part of the pulse width modulation index. Reference
      system is here the global reference-frame.
      If the signals P mr, P mi are connected then the amplitude of the modulation factor and
      the resulting angle from Equation 71 are defined as:
                                               p
                                        P m = P mr2 + P mi2                               (74)
                                       cosphi = P mr/P m                                       (75)
                                       sinphi = P mi/P m                                       (76)

    • P md, P mq, cosref , sinref : This set of input variables is convenient in grid-connected
      applications. It allows specifying a pulse-width modulation index-vector, with reference to
      a reference-system that is defined by cosref and sinref. A very common application is to
      measure the voltage angle using a PLL and to connect the output of a dq-current controller
      to Pmd and Pmq. The output of the PLL must be connected to cosref, sinref. This set of
      input variables avoids the explicit definition of reference-frame transformations.
      If the signals P md, P mq and cosref and sinref are connected then the amplitude of the
      modulation factor and the resulting angle (referred to the global reference frame) from
      Equation 71 are defined as:
                                      p
                               P m = P md2 + P mq 2                                       (77)
                             cosphi = (P md · cosref − P mq · sinref )/P m                     (78)
                             sinphi = (P md · sinref + P mq · cosref )/P m                     (79)

      If only the signals P md and P mq are connected, then the reference system from Equation
      71 the dq-transformation is defined by default with reference to the terminal voltage U bus1 :

                               cosphi = (P md · cosu − P mq · sinu)/P m                        (80)
                               sinphi = (P md · sinu + P mq · cosu)/P m                        (81)

      where:

                                        cosu = ℜ(U bus1 )/|U bus1 |                            (82)
                                        sinu = ℑ(U bus1 )/|U bus1 |                            (83)

### 5.2 Blocking

When the MMC STATCOM is set to blocking, all the currents are set to zero. This is done by
using the input signal block :

    • Using parameter event (EvtParam):
      Name of Variable = block
    • Connecting the block input signal
      block=1 ⇒ block
      block=0 ⇒ release blocking
<!-- p.28 -->

### 5.3 Inputs/Outputs/State Variables of the RMS model

                           Table 5.1: Input definition of the RMS-Model

        Input Signal     Description                                                    Unit
        Pmr              Pulse-modulation factor (real part)
        Pmi              Pulse-modulation factor (imaginary part)
        Pmd              Pulse-modulation factor (d-axis)
        Pmq              Pulse-modulation factor (q-axis)
        cosref           Cos(dq-reference-angle)
        sinref           Sin(dq-reference-angle)
        u2r in           Phase leg converter neg. seq. voltage, Real part               p.u.
        u2i in           Phase leg converter neg. seq. voltage, Imaginary part          p.u.

                     Table 5.2: State Variables definition of the RMS-Model

                   Parameter      Description                             Unit
                   Uceq           Voltage across equivalent capacitor     kV

                         Table 5.3: Output definition of the RMS-Model

              Parameter      Description                                         Unit
              Udc            DC-voltage (value of the state variable Uceq)       kV
              Idc            DC-current                                          kA
              id             Current, d-axis                                     p.u.
              iq             Current, q-axis                                     p.u.

The output signals are calculated as follows:

    • U dc: The DC voltage is equivalent to the value of the state variable U ceq.
                                                         d U ceq
    • Idc: The DC current is equivalent to Idc = Ceq ·           + U ceq · Gloss0.
                                                           dt
    • id and iq: dq components of the MMC STATCOM current (independent of connection
      type) are calculated using the dq transformation id = ℜ(i1) · cosref + ℑ(i1) · sinref and
      iq = −ℜ(i1) · sinref + ℑ(i1) · cosref . If cosref and sinref are not connected, cosu and
      sinu are used instead.
<!-- p.29 -->

## 6 EMT Simulation

For EMT-simulations of the MMC Statcom, there are two built-in models available and also the
possibility to use a Submodel:

    • Controlled voltage source model,
    • Detailed equivalent circuit model,
    • Submodel (requires a manually built model).

### 6.1 Controlled voltage source model

This model is equivalent to the fundamental frequency model for RMS simulation as described
in Section 5. In the EMT simulation, the instantaneous phase values are transferred to αβγ
components by the Clarke transformation. The αβ components are then used instead of the
positive sequence values and the γ component instead of the zero sequence value (in the EMT
simulation there is no negative sequence available). The current dependent losses are based
on the αβ components and no summation is used.

For example, in the EMT simulation the following equation need to be satisfied (instead of Equa-
tion 71):

                        U αβconv = K0 · U ceq · P m · (cosphi + ȷ · sinphi)                (84)

and U αβ , instead as in Equation 56, is set as:

                                                                       d Iαβ
                         U αβconv = U αβleg − Rleg · Iαβleg − Lleg ·                       (85)
                                                                         dt

### 6.2 Detailed equivalent circuit model

The Detailed equivalent circuit model is based on the circuit according to Figure 1.1. Each
submodule is represented explicitly with its capacitor and valves. Each valve is represented by
a two-value resistor, depending on the gate signal and on the arm current direction. The number
of nodes within an arm is reduced in order to increase simulation speed. Each submodule is
represented by a Thevenin equivalent and since all submodules in a phase leg are connected
in series, a single Thevenin equivalent can be used to represent all submodules. This model is
equivalent to a detailed representation of all valves, but runs much faster. At ech phase leg a
switchable start-up resistor .

The MMC Detailed equivalent circuit model (type 4) is based on the theory exposed in [1]. Each
submodule is represented explicitly with its capacitor voltage dynamics and its valves. Each
valve is represented as a two valued resistance, one for the on-state and one for the off-state.

A Thevenin equivalent circuit using Thevenin resistance Rsubmod and voltage Usubmod is derived
for each submodule. In order to reduce the internal number of nodes, an additional Thevenin
equivalent is derived for each phase leg by summing up the contribution for all submodules in
that phase leg:
<!-- p.30 -->

                                                 N
                                                 X
                                      RT hev =         Rsubmod,j                               (86)
                                                 j=1
                                                 N
                                                 X
                                      UT hev =         usubmod,j                               (87)
                                                 j=1

The total voltage output from all the submodules in a phase leg is given as:

                                   Uconv = UT hev + RT hev · Ileg                              (88)

The MMC STATCOM equations are dependent on the connection type:

    • For a Y connection:
                                                                    d IlegA
                    UA − U star = (Rleg + Rstart ) · IlegA + Lleg ·         + UconvA           (89)
                                                                      dt
                                                                    d IlegB
                    UB − U star = (Rleg + Rstart ) · IlegB + Lleg ·         + UconvB           (90)
                                                                       dt
                         U star = (UA − UconvA + UB − UconvB + UC − UconvC )/3                 (91)
                               0 = Ileg,A + Ileg,B + Ileg,C                                    (92)

    • For a ∆ connection:
                                                                 d IlegAB
                    UA − UB = (Rleg + Rstart ) · IlegAB + Lleg ·          + UconvAB            (93)
                                                                    dt
                                                                 d IlegBC
                    UB − UC = (Rleg + Rstart ) · IlegBC + Lleg ·          + UconvBC            (94)
                                                                    dt
                                                                 d IlegCA
                    UC − UA = (Rleg + Rstart ) · IlegCA + Lleg ·          + UconvCA            (95)
                                                                    dt
                          0 = Ileg,A + Ileg,B + Ileg,C                                         (96)
                                                                                               (97)

where: Rstart is the start-up resistor which can be enabled by using the input signal startup.

#### 6.2.1 Control of Detailed equivalent circuit

The full-bridge MMC STATCOM Detailed equivalent circuit model can be controlled using the
gate input signal, which is an array of signals for the state of each single valve. The MMC gate
input signal must be connected through a vector of objects IntVecobj to the output of three (one
per each phase leg) pulse generators ElmPulsegen (the pulse generator offers the possibility
to update the switch state of all valves with a fixed sampling time). For a large number of
submodules, it is recommended to use the Detailed equivalent circuit.

The submodule capacitor voltages are available as Ucap output signal from the MMC STAT-
COM, with the same order for the phase legs as for the gates. The phase leg currents are also
available as output from the STATCOM (for ex. Ileg A).

For simulating MMC STATCOM start-up, the start-up resistor can be used. Rstart is the re-
sistance of the start-up resistor which can be enabled by setting the value of the input signal
startup to 1. If the value is 0 or the signal is not connected, the resistor is being ignored in the
equations.
<!-- p.31 -->

In case of EMT-simulations of the switched models of the MMC, it may be necessary to decrease
the parameter Resolution factor to avoid incorrect switching events. The parameter Resolution
factor can be found selecting the Calculate Initial Conditions (ComInc) command, under the
Solver Options - Advanced tab.

#### 6.2.2 Blocking Mode

The blocking for the MMC Detailed equivalent circuit is based on representing explicitly each
submodule in each block state. For this purpose the input signal block can be used.

### 6.3 Submodel

By using a Submodel, the EMT model needs to be built manually. The advantage here is that
different configurations can be built using MMC valve elements and its available models. In
the available template, three DC busbars are already defined which are connected to the AC
busbars internally (by a AC/DC connector).

The Submodel can be defined in the right-click menu of the ElmStatcom, by selecting Network
Models → Submodel → New and then selecting the ElmStatcom template.

In case of EMT-simulations of the switched models of the MMC, it may be necessary to decrease
the parameter Resolution factor to avoid incorrect switching events. The parameter Resolution
factor can be found selecting the Calculate Initial Conditions (ComInc) command, under the
Solver Options - Advanced tab.

### 6.4 Inputs/Outputs/State Variables of the EMT model

#### 6.4.1 Inputs/Outputs/State Variables of the Controlled voltage source EMT model

             Table 6.1: Input definition of the Controlled voltage source EMT model

                Input Signal    Description                                Unit
                Pmr             Pulse-modulation factor (real part)
                Pmi             Pulse-modulation factor (imaginary part)
                Pmd             Pulse-modulation factor (d-axis)
                Pmq             Pulse-modulation factor (q-axis)
                cosref          Cos(dq-reference-angle)
                sinref          Sin(dq-reference-angle)

        Table 6.2: State Variables definition of the Controlled voltage source EMT model

                   Parameter     Description                           Unit
                   Uceq          Voltage across equivalent capacitor   kV
<!-- p.32 -->

            Table 6.3: Output definition of the Controlled voltage source EMT model

               Parameter     Description                                        Unit
               Udc           DC-voltage (value of the state variable Uceq)      kV
               Idc           DC-current                                         kA
               id            Current, d-axis                                    p.u.
               iq            Current, q-axis                                    p.u.

The output signals are calculated as follows:

    • U dc: The DC voltage is equivalent to the value of the state variable U ceq.
                                                          d U ceq
    • Idc: The DC current is equivalent to Idc = Ceq ·            + U ceq · Gloss0.
                                                            dt
    • id and iq: dq components of the MMC STATCOM current (independent of connection
      type) are calculated using the dq transformation id = ℜ(i1) · cosref + ℑ(i1) · sinref and
      iq = −ℜ(i1) · sinref + ℑ(i1) · cosref . If cosref and sinref are not connected, cosu and
      sinu are used instead.

#### 6.4.2 Inputs/Outputs/State Variables of the Detailed equivalent circuit EMT model

## References

            Table 6.4: Input definition of the Detailed equivalent circuit EMT model

                     Input Signal     Description                        Unit
                     gate             Gate signals (array of signals)
                     startup          Start-up resistor (On/Off)
                     block            Blocking (On/Off)

Each full-bridge submodule requires four gate signals. Since the MMC STATCOM is a three
phase element, it require three times the signals, and so the required total number of gate input
signals is 4 ∗ 3 ∗ N submod where N submod is the number of submodules per phase leg. In
order to plot the input gate signals of the valves, the signals must be defined in the ElmStatcom
variable selection (IntMon) editor. For example a MMC STATCOM with 22 submodels per phase
leg requires 264 gate input signals (88 per phase) and some of the gate input signals can be
accessed as follows:

    • s:gate:0, first valve, first submodule, phase A
    • s:gate:1, second valve, first submodule, phase A
    • s:gate:4, first valve, second submodule, phase A
    • s:gate:5, second valve, second submodule, phase A
    • s:gate:88, first valve, first submodule, phase B
    • s:gate:89, second valve, first submodule, phase B
    • s:gate:92, first valve, second submodule, phase B
    • s:gate:93, second valve, second submodule, phase B
    • s:gate:176, first valve, first submodule, phase B
    • s:gate:177, second valve, first submodule, phase C
<!-- p.33 -->

    • s:gate:180, first valve, second submodule, phase C

    • s:gate:181, second valve, second submodule, phase C

Each full-bridge submodule has one capacitor. Since the MMC STATCOM is a three phase
element, the number of capacitors used in the model is 3 ∗ N submod where N submod is the
number of submodules per phase leg. The value of the submodule capacitor voltages U cap is
equivalent to the state variables of the model used internally.

           Table 6.5: Output definition of the Detailed equivalent circuit EMT model

             Parameter     Description                                       Unit
             Ucap          Submodule capacitor voltages (array of signal)    kV
             Ucap avg      Average of capacitor voltages                     kV
             Ucap A        Sum of capacitor voltages, phase A                kV
             Ucap B        Sum of capacitor voltages, phase B                kV
             Ucap C        Sum of capacitor voltages, phase C                kV
             Uconv A       MMC voltage, phase A                              kV
             Uconv B       MMC voltage, phase B                              kV
             Uconv C       MMC voltage, phase C                              kV
             Ileg A        MMC current, phase A                              kA
             Ileg B        MMC current, phase B                              kA
             Ileg C        MMC current, phase C                              kA

In order to plot the output submodule capacitor voltages, the output signals must be defined
in the ElmStatcom variable selection (IntMon) editor. For example a MMC STATCOM with 22
submodels per phase leg has 66 submodule capacitor voltage output signals (22 per phase)
and some of the signals can be accessed as follows:

    • s:Ucap:0, first submodule, phase A (or AB for ∆ connection)
    • s:Ucap:1, second submodule, phase A (or AB for ∆ connection)

    • s:Ucap:22, first submodule, phase B (or BC for ∆ connection)
    • s:Ucap:23, second submodule, phase B (or BC for ∆ connection)
    • s:Ucap:44, first submodule, phase C (or CA for ∆ connection)

    • s:Ucap:45, second submodule, phase C (or CA for ∆ connection)

The Average of capacitor voltages is calculated as: U cap avg = (U cap A+U cap B+U cap C)/3.
