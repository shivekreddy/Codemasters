# PowerFactory 2025 Technical Reference: External Grid (ElmXnet)

Source: `TechRef_ExternalGrid.pdf`, DIgSILENT PowerFactory 2025, 32 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Load Flow Model (p.6)
  - 2.1 Primary Frequency Control (p.6)
  - 2.2 Secondary Frequency Control (p.7)
  - 2.3 Operational Limits (p.7)
  - 2.4 Unbalanced Load Flow (p.8)
- 3 Short-Circuit Models (p.10)
  - 3.1 Short-Circuit Positive Sequence Model (p.10)
  - 3.2 VDE/IEC Short-Circuit Model (p.10)
  - 3.3 ANSI Short-Circuit Model (p.10)
  - 3.4 Complete Short-Circuit Model (p.10)
  - 3.5 Short-Circuit Zero Sequence Model (p.11)
  - 3.6 Short-Circuit Negative Sequence Model (p.12)
- 4 Harmonics and Frequency Sweep Analysis (p.13)
  - 4.1 Calculation of Network Impedance (p.13)
    - 4.1.1 Positive Sequence Model (p.13)
    - 4.1.2 Negative Sequence Model (p.14)
    - 4.1.3 Zero Sequence Model without Neutral Connection (p.15)
    - 4.1.4 Zero Sequence Model with Neutral Connection (p.16)
  - 4.2 Harmonic Voltages and Background Harmonics (p.17)
    - 4.2.1 Harmonic Voltages (p.17)
    - 4.2.2 Harmonic Voltages Selection (TypHmcvolt) (p.18)
    - 4.2.3 Operational Dependent Harmonic Voltages (TypHmcopvolt) (p.19)
  - 4.3 Frequency Dependencies (p.19)
    - 4.3.1 Operational Dependent Frequency Characteristic (p.21)
- 5 RMS- and EMT-Simulation (p.22)
  - 5.1 Parameters (p.22)
  - 5.2 Flux equations and time constants (p.23)
  - 5.3 Rotor equations (p.24)
  - 5.4 Stator equations (p.25)
    - 5.4.1 Stator equations used in the RMS-simulation (p.25)
    - 5.4.2 Stator equations used in the EMT-simulation (p.26)
  - 5.5 Mechanical Equations (p.27)
    - 5.5.1 Rotor angle definition (p.28)
    - 5.5.2 Initialisation of the mechanical parameters (p.28)
    - 5.5.3 Excitation system interfacing (p.28)
  - 5.6 Using default machine input parameters (p.29)
  - 5.7 Inputs/Outputs/State Variables of the Dynamic Model (p.29)
    - 5.7.1 Stability Model (RMS) (p.29)
    - EMT-Model (p.29)

---
<!-- p.5 -->

## 1 General Description

The PowerFactory External Grid Element ElmXnet is used to represent external networks. The
models used in the different calculation functions are described in the following chapters.
<!-- p.6 -->

## 2 Load Flow Model

The model used for the Load Flow calculation depends upon the selected bus type:

    • PQ Bus Type
      The external grid is modelled as a constant P (active power) and constant Q (reactive
      power) infeed. A positive value for P is considered to be a generated active power and a
      negative value is considered to be a consumed active power.
    • PV Bus Type
      The external grid infeeds a constant active power (for P > 0) and by default controls
      the voltage of the busbar to which it is connected. Alternatively, the user may select a
      reference busbar for voltage control. The voltage setpoint is defined in p.u. of the busbar
      voltage. Only one external grid may control the voltage at any given busbar.
    • SL Bus Type
      The external grid controls the voltage, the angle and the frequency of the busbar to which it
      is connected. If a reference busbar is selected, the voltage and the angle of this reference
      busbar are controlled. In such cases, the user must define the voltage set point (in p.u.)
      and the reference angle (in degrees).

Optionally, the active and reactive power input values may be entered as a combination of: P
and cos(phi), S and cos(phi), Q and cos(phi), S and P or S and P.

If the active power is set to zero and the option Out of service when active power is zero, the
machine does not take part in any voltage or frequency control.

### 2.1 Primary Frequency Control

A primary controlled state of a power system represents a state following an active power distur-
bance, in which the primary governors have settled and the system finds a “quasi steady-state”
before the secondary controlled power plants take over the active power balancing task. During
the primary frequency controlled state, the frequency deviates from nominal frequency. In or-
der to represent this state, the Load Flow calculation to be executed using active power control
according to primary control.

If the dispatched power of the participating elements is too low, in all isolated grids a common
frequency deviation dF in is calculated and the missing active power is distributed depending on
the primary frequency bias Kpf of the participating elements (power balance is established):

                                     P = Pset − Kpf · dF in

where:

    • P is actual active power in MW;
    • Pset is active power setpoint in MW;
    • Kpf is primary frequency bias in MW/Hz;
    • dF in = F − F nom is frequency deviation in Hz.

Note: For SL Bus Type the frequency deviation is forced to 0. Hz (dF in = 0.).

An example of how the balancing active power is calculated and distributed to the participating
elements is shows in Figure 2.1.
<!-- p.7 -->

    Figure 2.1: Example of a primary controlled Load Flow using Primary Frequency Bias factor

### 2.2 Secondary Frequency Control

For bringing frequency back to nominal frequency and/or for re-establishing area exchange flows
of an interconnected power system, secondary controlled power plants take over the active
power balancing task from the primary control after a few minutes (typically five minutes).

For simulating a secondary controlled state a power frequency controller needs to be specified
and the participating element needs to be part of this controller. The Load Flow calculation
needs to be executed using active power control according to secondary control. For more in-
formation related to the Power Frequency Controller object, refer to the corresponding Technical
Reference Manual.

If a Load Flow with active power control according to secondary control is calculated, the Ex-
ternal Grid participates to the secondary frequency control (as a part of a Power-Frequency
controller) and the active power is modified as:
                                P = Pset + (Kp · dP sco − K · dF in)
where:

      • Pset is the active power setpoint in MW,
      • K is the secondary frequency bias,
      • dF in = F − F nom is the frequency deviation,
      • Kp is the external grid participation factor for secondary frequency control, as defined in
        the Power-Frequency controller,
      • dP sco is the power unbalance (deviation), as calculated by the Power-Frequency con-
        troller.

Normally the frequency deviation dF in is always zero for the secondary frequency control. This
is not the case when there is no frequency controller defined or if the participating elements
in the frequency controller are already in the limit. The corresponding calculation quantities
(signal) for the frequency deviation can be found in the variable selection dialogue (s : dF in in
Hz).

### 2.3 Operational Limits

The entered Reactive Power Operational Limits in the load flow page are considered in load
flow analysis only if the option Consider Reactive Power Limits is selected in the Load Flow
<!-- p.8 -->

calculation dialogue. Alternatively, PowerFactory allows defining the Capability Curve, which
can be manually entered. The P-Q characteristic of the capability curve is defined using either
p.u. values or MW/Mvar values. PowerFactory allows defining the Capability Curve considering
voltage dependent limits.

### 2.4 Unbalanced Load Flow

The calculation of the negative and zero sequence impedances used in the unbalanced Load
Flow calculation is carried out using the positive sequence reactance. The positive sequence
reactance is not used directly in the calculation for the load flow models. The maximum or the
minimum entered values are used for the calculation depending if the minimum or maximum
values option of the drop-down list Use for calculation is selected:
                                                       2
                                           cf actor   Unom
                                 X1 = s             ·          Ω
                                                2
                                                 R     Sk′′                                  (1)
                                          1+
                                                 X

where :

    • Unom is the nominal voltage of the busbar to which the external grid is connected,

    • cf actor is the c-factor coefficient (minimum or maximum value depending on the selected
      option Use for calculation),
    • Sk′′ is the short-circuit power (minimum value snssmin or maximum value snss),
        R
    •     is the positive sequence R to X short circuit-ratio (minimum value rntxnmin or maxi-
        X
        mum value rntxn).

The zero sequence resistance and reactance are calculated as:
                                               X0
                                         X0 =     · X1
                                               X1                                            (2)
                                               R0
                                          R0 =    · X0
                                               X0
where :
        X0
    •       is the short-circuit ratio between the zero and positive sequence reactance (minimum
        X1
        value x0tx1min or maximum value x0tx1),
        R0
    •       is the zero sequence R to X short circuit-ratio (minimum value r0tx0min or maximum
        X0
        value r0tx0).

In addition a zero-sequence capacitance C0 is taken into account, where C0 = C0 max. or
C0 = C0 min. is used depending of the Use for calculation (Max. Values or Min. Values)
option. The zero-sequence model is the same as for the short-circuit calculation, see also
figure 3.3.
<!-- p.9 -->

The negative sequence resistance and reactance are calculated as:

                                           Z2 cf actor
                                      Z2 =    ·
                                           Z1    Sk′′
                                                Z2
                                      X2 = s      2                                     (3)
                                                   R
                                             1+
                                                   X
                                           p
                                      R2 = Z22 − X22

where :
        Z2
    •       is the negative to positive sequence short-circuit impedance ratio (minimum value
        Z1
        z2tz1min or maximum value z2tz1).
<!-- p.10 -->

## 3 Short-Circuit Models

### 3.1 Short-Circuit Positive Sequence Model

The short-circuit positive sequence model is depicted in Figure 3.1.

                          Figure 3.1: Short-Circuit Positive Sequence Model

                           cf actor    U2       cf actor         Unom2
                    X1 = q            · nom
                                          ′′ =q            ·√                   Ω               (4)
                          1 + (X  R 2
                                    )   Sk     1 + (X  R 2
                                                         )    3 · Ik′′ · Unom

and
                                                 R
                                          R1 =     · X1   Ω                                     (5)
                                                 X
where Unom is the nominal voltage of the busbar to which the external grid is connected.

### 3.2 VDE/IEC Short-Circuit Model

The method used to calculate the internal resistance and reactance is dependent upon the
                                                                          ′′
short-circuit model used. For maximum short-circuits, the parameters Skmax      and cf actor = cmax
                                                            ′′
are used. For minimum short-circuits, the parameters Skmin and cf actor = cmin are used. The
voltage factor, cf actor , depends on the voltage level of the busbar to which the external grid is
connected.

### 3.3 ANSI Short-Circuit Model

The ANSI short-circuit method defines Sk′′ and cf actor using the corresponding input parameters
depending on whether the option “min. Values” or “max. Values” has been selected.

### 3.4 Complete Short-Circuit Model

The Complete short-circuit method defines Sk′′ and cf actor using the corresponding input param-
eters depending on whether the option “min. Values” or ”max. Values” has been selected. The
pre-fault positive sequence model is depicted in Figure 3.2.
<!-- p.11 -->

                    Figure 3.2: Short-Circuit Pre-Fault Positive Sequence Model

The internal voltage depends on the load flow result and the pre-fault voltage and current, and
is calculated according to:
                                  U0     = U1 pref + I1 pref · (R1 + ȷX1)                          (6)
                               U1 pref   = U 1ldf                                                  (7)
                               I1 pref   = I1ldf                                                   (8)

where U 1ldf is the positive sequence voltage and I1ldf is the positive sequence current after a
Load Flow calculation.

The entered Sk′′ or Ik′′ can be obtained from the element if the cfactor is set to 1 and in the Short-
Circuit Calculation dialogue the load flow initialisation is disabled and the all positive sequence
data is ignored.

### 3.5 Short-Circuit Zero Sequence Model

The short-circuit zero sequence model is depicted in Figure 3.3.

                          Figure 3.3: Short-Circuit Zero Sequence Model

The zero sequence resistance and reactance are calculated according to following equations:
                                                    X0
                                             X0 =      · X1                                        (9)
                                                    X1

                                                    R0
                                             R0 =      · X0                                      (10)
                                                    X0
<!-- p.12 -->

In addition a zero sequence capacitance C0 is taken into account (C0 max. or C0 min.). The
zero sequence capacitance may represent e.g. the equivalent zero sequence capacitance of a
cable system.

For ungrounded external grids, the grounding resistance (Re) and reactance (Xe) are neglected
(infinitive). Additionally, it is possible to connect a neutral conductor to the star point (see option:
External Star Point).

Assuming that Z1 = Z2 where ( Z2                  R1       R0
                                      Z1 = 1), X1 = X0 and the grounding impedance is zero
(Ze = 0), it is possible to calculate the X0/X1 ratio if the short-circuit current Ik′′ (3p) for a three-
phase fault and the short-circuit current Ik′′ (1p) for a single-phase to ground fault are given. This
ratio is calculated according to the following equation:
                                                            ′′
                                                X0   3 · Ik3p
                                                   =     ′′   −2                                    (11)
                                                X1    Ik1p

where the fault current for a three phase fault is:

                                                      cf actor · Unom
                                          I ′′k3p =                                                 (12)
                                                            Z1

and the fault current of a single phase to ground fault is:

                                                  3 · cf actor · Unom
                                    I ′′k1p =                                                       (13)
                                                Z1 + Z2 + Z0 + 3 · Ze

### 3.6 Short-Circuit Negative Sequence Model

The short-circuit negative sequence model is depicted in Figure 3.4.

                          Figure 3.4: Short-Circuit Negative Sequence Model

The negative sequence resistance, R2, and reactance, X2, are calculated according to following
equations:
                                                         Z2
                                                 R2 =       · R1                                    (14)
                                                         Z1

                                                         Z2
                                                 X2 =       · X1                                    (15)
                                                         Z1
<!-- p.13 -->

## 4 Harmonics and Frequency Sweep Analysis

### 4.1 Calculation of Network Impedance

The impedance of the external grid, which is taken into account for power quality assessment,
is calculated internally based on one of: the short-circuit power, Sk, at normal operation; the
maximum short-circuit power, Sk”max for faulted operation; or the minimum short-circuit power
Sk”min for faulted operation, depending on the user’s selection.

If the user has selected the network impedance to be based on the short-circuit power, Sk, and
impedance angle, psik, data for input fields SkV, psikV, z2tz1kV, x0tx1kV, and r0tx0kV can first
be calculated from a detailed network model using the Harmonic Load Flow command option
Calculate Sk at Fundamental Frequency, performed, for example, by the network operator. A
third party, (i.e. a wind farm planner) could get this information for the point of common coupling
(PCC for the planned wind farm) from the network operator. The planner can then enter the
data into the external grid element, which is a simplified representation of the network as seen
from the PCC.

#### 4.1.1 Positive Sequence Model

                          Figure 4.1: Harmonics Positive Sequence Model

where:

                                 U 1 (f ) = U ini1 (f ) − I 1 (f ) · Z 1 (f )                   (16)

and

    • Positive sequence impedance: Z 1 (f ) = R1(f ) + ȷX1(f ) in Ω
                                                                            √
    • Internal harmonic positive sequence voltage source: U ini1 (f ) = Unom 3 · uini1 (f ) in kV

Unom is the nominal voltage of the busbar to which the external grid is connected.

See section 4.2 for the definitions of the internal harmonic positive sequence voltage uini1 (f ).
For the frequency sweep calculation, the internal voltage source is set to zero.

The fundamental impedance Z 1 (fn ) in Ω is defined dependent upon the setting of option ‘Used
for calculation’ (cusedhrm):
<!-- p.14 -->

    1. If option ‘Max. Values’ has been selected:
                                                      cmax       U2
                                       X1(fn ) = √             · nom                             (17)
                                                   1 + rntxn2 snss
                                       R1(fn ) = rntxn · X1(fn )                                 (18)

    2. If option ‘Min. Values’ has been selected:
                                                                              2
                                                         cmin               Unom
                                    X1(fn ) = p                        ·                         (19)
                                                     1 + rntxn2min         snssmin
                                    R1(fn ) = rntxnmin · X1(fn )                                 (20)

    3. If option ‘Sk’ has been selected:
                                               2
                                              Unom                π
                                    X1(fn ) =      · sin(psikV ·     )                           (21)
                                              SkV                180
                                              U2                  π
                                     R1(fn ) = nom · cos(psikV ·     )                           (22)
                                              SkV                180

If where is no frequency dependency is defined for the reactance X1, the corresponding reac-
tance at frequency is scaled by the harmonic order X1(f ) = X1(fn ) · h where h = f /fn . The
resistance R1(f ) = R1(fn ) is then constant.

See further information at section 4.3 for the definition of frequency dependencies.

#### 4.1.2 Negative Sequence Model

The following negative sequence model is used for the harmonic load flow and frequency sweep.

                          Figure 4.2: Harmonics Negative Sequence Model

where

                                  U 2 (f ) = U ini2 (f ) − I 2 (f ) · Z 2 (f )                   (23)

and

     • Negative sequence impedance: Z 2 (f ) = R2(f ) + ȷX2(f ) in Ω
                                                                               √
     • Internal harmonic negative sequence voltage source: U ini2 (f ) = Unom / 3 · uini2 (f ) in kV

See section 4.2 for the definitions of the internal harmonic negative sequence voltage uini2 (f ).
For the frequency sweep calculation, the internal voltage source is set to zero.

The fundamental negative sequence impedance Z 2 (fn ) = R2(fn ) + ȷX2(fn ) is defined depen-
dent upon the setting of option ‘Used for calculation’ (cusedhrm) and the fundamental positive
sequence impedance:
<!-- p.15 -->

    1. If option ‘Max. Values’ has been selected:

                                               X2(fn ) = z2tz1 · X1(fn )
                                                R2(fn ) = z2tz1 · R1(fn )

    2. If option ‘Min. Values’ has been selected:

                                             X2(fn ) = z2tz1min · X1(fn )
                                              R2(fn ) = z2tz1min · R1(fn )

    3. If option ‘Sk’ has been selected:

                                             X2(fn ) = z2tz1kV · X1(fn )
                                              R2(fn ) = z2tz1kV · R1(fn )

where X1(fn ) and R1(fn ) are as defined in Section 4.1.1.

If where is no frequency dependency is defined for the reactance X2, the corresponding reac-
tance at frequency f is scaled by the harmonic order X2(f ) = X2(fn ) · h where h = f /fn . The
resistance R2(f ) = R2(fn ) is then constant.

See further information at section 4.3 for the definition of frequency dependencies.

#### 4.1.3 Zero Sequence Model without Neutral Connection

                             Figure 4.3: Harmonics Zero Sequence Model

where

                  U 0 (f ) = U ini0 (f ) − (I 0 (f ) + U 0 (f ) · ȷB0(f )) · (Z 0 (f ) + 3 · Z e (f ))   (24)

and

     • Zero sequence impedance: Z 0 (f ) = R0(f ) + ȷX0(f ) in Ω
     • Grounding impedance: Z e (f ) = Re + ȷXe (f ) in Ω
                                                                           √
     • Internal harmonic zero sequence voltage source: U ini0 (f ) = Unom / 3 · uini0 (f ) in kV
     • Zero sequence capacitance current: I 0c (f ) = U 0 (f ) · ȷB0(f ) in kA and
       B0(f ) = C0(f ) · ωn · 10−6 in S
<!-- p.16 -->

See section 4.2 for the definitions of the internal harmonic zero sequence voltage uini0 (f ). For
the frequency sweep calculation, the internal voltage source is set to zero.

The grounding resistance Re is constant and has no frequency dependency. The grounding
reactance is scaled by the harmonic order Xe (f ) = Xe (fn ) · h where h = f /fn .

The fundamental zero sequence impedance and grounding impedance in Ω:

                                      Z 0 (fn ) = R0(fn ) + ȷX0(fn )
                                      Z e (fn ) = Re + ȷXe (fn )

The fundamental zero sequence impedance is defined dependent upon the setting of option
‘Used for calculation’ (cusedhrm) and the fundamental positive sequence impedance:

    1. If option ‘Max. Values’ has been selected:

                                            X0(fn ) = x0tx1 · X1(fn )
                                            R0(fn ) = r0tx0 · X0(fn )

    2. If option ‘Min. Values’ has been selected:

                                         X0(fn ) = x0tx1min · X1(fn )
                                          R0(fn ) = r0tx0min · X0(fn )

    3. If option ‘Sk’ has been selected:

                                          X0(fn ) = x0tx1kV · X1(fn )
                                          R0(fn ) = r0tx0kV · X0(fn )

where X1(fn ) and R1(fn ) are as defined in Section 4.1.1.

If where is no frequency dependency is defined for the reactance X0, the corresponding reac-
tance at frequency f is scaled by the harmonic order X0(f ) = X0(fn ) · h where h = f /fn . The
resistance R0(f ) = R0(fn ) is then constant.

See further information at section 4.3 for the definition of frequency dependencies.

#### 4.1.4 Zero Sequence Model with Neutral Connection

The zero sequence impedance model is the same as in section 4.1.3, see also figure 4.3.

The neutral current (In ) and voltage (Un ) must be then also taken into account.

     • Internal grounding impedance not connected or N-connection at separate terminal

                          U 0 (f ) = U ini0 (f ) + U n (f ) − (I 0 (f ) + I 0,c (f )) · Z 0 (f )
                                0 = 3 · (I 0 (f ) + I 0c (f )) + I n (f )

     • Internal grounding impedance connected

                          U 0 (f ) = U ini0 (f ) + U n (f ) − (I 0 (f ) + I 0,c (f )) · Z 0 (f )
                          U n (f ) = −Z e (f ) · (I n (f ) + 3 · (I 0 (f ) + I 0,c (f ))

where the zero sequence capacitance current is I 0,c (f ) = U 0 (f ) · jB0(f )
<!-- p.17 -->

### 4.2 Harmonic Voltages and Background Harmonics

The harmonic voltages can be defined either directly in the external grid or via a selected har-
monic voltages (TypHmcvolt or TypHmcopvolt).

#### 4.2.1 Harmonic Voltages

Harmonic voltages may be entered according to one of the following two options:

    • Phase Correct (where harmonic voltage magnitudes and angles may be entered for inte-
      ger and non-integer harmonic orders)
    • IEC 61000 (where harmonic voltage magnitudes may be entered for integer and non-
      integer harmonic orders)

Background harmonics can be modelled using either the external grid element or the AC volt-
age source element, on their respective Harmonics/Power Quality pages. If only the harmonic
voltage amplitude is known (and not the angle), the IEC 61000 option can be selected.

The consideration of sequence component for the harmonic orders defined in the external grid
is detailed in Table 4.1.

Note: Harmonic voltages define the magnitude and phase of the internal positive, negative and
zero-sequence source voltages, corresponding to uini1 (f ), uini2 (f ) and uini0 (f ) in Figures 4.1, 4.2
and 4.3 respectively. This is different than in load flow, where the voltage setpoint determines
the voltage at the connection terminal of the external grid, i.e. voltage u1 in Figure 4.1. Also,
notice that if a Reference Busbar has been defined on the load flow page, this has no effect in
harmonic calculations.

The angle of the internal positive sequence voltage is shifted in case of the external grid is not
the reference machine.

                              phirelref = phiini − phiini,ref
                              uini1 (f ) = u1 mag(f ) · eȷ(u1 phase(f )+phirelref )

where phirelref is the relative angle difference between external grid initial voltage angle and the
initial reference node angle, due to transformer vector group phase shift angles. In case of the
external grid is the reference machine, this angle is zero.

and the negative sequence voltage is shifted conjugate complex in case of the external grid is
not the reference machine.

                            uini2 (f ) = u2 mag(f ) · eȷ(u2 phase(f )) · e−ȷ(phiini )

where

    • phiini is the initial load flow angle of the corresponding connected busbar
    • phiini,ref is the initial load flow angle of the reference busbar (normally zero)

The internal zero sequence harmonic voltage is

                                  uini0 (f ) = u0 mag(f ) · eȷ(u0 phase(f ))
<!-- p.18 -->

    Table 4.1: Consideration of Sequence Components of Harmonic Injections for External Grid

    Harmonic        ElmXnet Setting       Sequence Components of Harmonic Injections
    Load Flow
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

                                               • Positive, negative, zero
                                               • Non-integer harmonics are considered

                    IEC 61000
                                               • As for balanced harmonic load flow

#### 4.2.2 Harmonic Voltages Selection (TypHmcvolt)

When a harmonic voltages (TypHmcvolt) is selected the local entered ’Harmonic Voltages’ table
is not used. The internal harmonic voltages are taken from the corresponding selected harmonic
voltages object.

Note: The difference between local entered value and the selection of the harmonic voltages is
how the angle of the internal harmonic voltage is defined.

The angle of the internal positive, negative and zero sequence voltage is rotated by the load
flow voltage angle of phase A (phiunode,A ) of the connected node multiplied by the harmonic
order h = f /fn .

                           uini1 (f ) = u1 mag(f ) · eȷ(u1 phase(f )+h·phiunode,A )
                           uini2 (f ) = u2 mag(f ) · eȷ(u2 phase(f )+h·phiunode,A )
                           uini0 (f ) = u0 mag(f ) · eȷ(u0 phase(f )+h·phiunode,A )
<!-- p.19 -->

#### 4.2.3 Operational Dependent Harmonic Voltages (TypHmcopvolt)

In case of a operational dependent harmonic voltages (TypHmcopvolt) is selected. The used
internal harmonic voltages depends on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic voltages characteristic is then used during the har-
monic load flow calculation.

### 4.3 Frequency Dependencies

Frequency dependent characteristics of the reactances, inductances and resistances can be
defined for the external grid, see at ‘Harmonics/Power Quality’ page and ’Frequency Depen-
dencies’ tab of the external grid element.

Several types of characteristics can be applied to the resistances and reactances:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)

    • Matrix Characteristic (ChaMat)
    • Operational Dependent Frequency Characteristic (ChaOpfreq), see section 4.3.1

For example, when using the vector characteristic, values for the resistance can be entered for
predefined frequencies (defined through a frequency scale). When using the frequency polyno-
mial characteristic, the resistance can be made frequency dependent using the parameters a
and b according to the functions:
                                                                            
                                                                           b
                           r(f ) = r · k(f ) = r · (1 − a) + a · (f /fn )
                                                                                        (25)
                                                                           b
                            r(f ) = r · k(f ) = r · 1 + a · ((f /fn ) − 1)

The characteristics can be defined either for ’Inductances’ or ’Reactances’.

For configuration ’Reactances’:

    • relative:

                                       R1 (f ) = R1(fn ) · fcharR1(f)
                                     X1 (f ) = X1(fn ) · fcharX1(f)

                                       R2 (f ) = R2(fn ) · fcharR2(f)
                                     X2 (f ) = X2(fn ) · fcharX2(f)

                                       R0 (f ) = R0(fn ) · fcharR0(f)
                                     X0 (f ) = X0(fn ) · fcharX0(f)
                                       C0 (f ) = C0(fn ) · fcharC0(f)
<!-- p.20 -->

    • relative %:

                                   R1 (f ) = R1(fn ) · fcharR1(f)/100
                                   X1 (f ) = X1(fn ) · fcharX1(f)/100

                                   R2 (f ) = R2(fn ) · fcharR2(f)/100
                                   X2 (f ) = X2(fn ) · fcharX2(f)/100

                                   R0 (f ) = R0(fn ) · fcharR0(f)/100
                                   X0 (f ) = X0(fn ) · fcharX0(f)/100
                                   C0 (f ) = C0(fn ) · fcharC0(f)/100

    • absolute:

                                        R1 (f ) = fcharR1(f) Ω
                                        X1 (f ) = fcharX1(f) Ω

                                        R2 (f ) = fcharR2(f) Ω
                                        X2 (f ) = fcharX2(f) Ω

                                        R0 (f ) = fcharR0(f) Ω
                                        X0 (f ) = fcharX0(f) Ω
                                        C0 (f ) = fcharC0(f) µF

      Note: The characteristic values for R1,R2,R0 and X1,X2,X0 must always be specified in
          Ω, even if the unit has been changed e.g. to mΩ in the dialogue. For the C0 charac-
          teristic, the values must be in µF.

and for configuration ’Inductances’:

    • relative:

                                       L1 (f ) = L1(fn ) · fcharL1(f)
                                       L2 (f ) = L2(fn ) · fcharL2(f)
                                       L0 (f ) = L0(fn ) · fcharL0(f)

    • relative %:

                                   L1 (f ) = L1(fn ) · fcharL1(f)/100
                                   L2 (f ) = L2(fn ) · fcharL2(f)/100
                                   L0 (f ) = L0(fn ) · fcharL0(f)/100

    • absolute:

                                        L1 (f ) = fcharL1(f) mH
                                        L2 (f ) = fcharL2(f) mH
                                        L0 (f ) = fcharL0(f) mH

      Note: The characteristic values for L1,L2 and L0 must always be specified in mH, even if
          the unit has been changed e.g. to H in the dialogue.
<!-- p.21 -->

where
                                          X1(fn )
                                L1(fn ) =         · 1000    mH
                                           ωn
                                          X2(fn )
                                L2(fn ) =         · 1000    mH
                                           ωn
                                          X0(fn )
                                L0(fn ) =         · 1000    mH
                                           ωn

and the reactances are then:

                                   X1 (f ) = L1 (f )/1000 · ω
                                   X2 (f ) = L2 (f )/1000 · ω
                                   X0 (f ) = L0 (f )/1000 · ω

with ωn = 2 · π · fn (fn is the nominal frequency) and ω = 2 · π · f . The dependencies of the
resistances and C0 are the same as for configuration ’Reactances’.

Further information are described in the User’s Manual chapter Harmonic Analysis, section
Frequency Dependent Parameters, and Chapter Parameter Characteristics.

#### 4.3.1 Operational Dependent Frequency Characteristic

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
<!-- p.22 -->

## 5 RMS- and EMT-Simulation

For the simulation model of the external network a model of a synchronous generator is being
used. The subtransient reactances of the model are predefined to 0.2p.u. and the saturation
and leakage rectances are neglected in the model so that the model takes a simplified form.

### 5.1 Parameters

The nominal power of the External Grid is calculated depending if maximum or minimum short-
circuit data is used:
                        √             s′′
               
                   0.2 · 1 + rntxn2 · k        MVA if maximum values are used
               
                                     cmax
      snom =                                                                           (26)
                                         ′′
                      p               s
                0.2 · 1 + rntxn2 · kmin
               
                                                MVA if minimum values are used
               
                                  min
                                        cmin
where:

    • s′′k is the short circuit (snss) power in MVA;
    • rntxn is the R to X ratio;

    • c is the c-factor.

Similarly, the stator resistance is calculated depending if maximum or minimum short-circuit
data is used:
                       
                        0.2 · rntxn         p.u. if maximum values are used
                  rs =                                                                 (27)
                          0.2 · rntxnmin     p.u. if minimum values are used
                       

where the minimum value is limited to 1e−4 [p.u.]

The internal grounding impedance and neutral connection information can be defined in the
Grounding/Neutral Conductor tab of the Basic Data page of ElmXnet. The internal grounding
impedance per unit values are calculated as:
                                                          snom
                                               rearth = Re ·
                                                          u2nom
                                                          snom                          (28)
                                             xearth = Xe · 2
                                                          unom

where unom is the nominal voltage of the connected busbar.

The zero sequence reactance and resistance are calculated as follows:
                    
                     0.2 · x0tx1       p.u. if maximum values are used
               x0 =                                                                     (29)
                       0.2 · x0tx1min   p.u. if minimum values are used
                    

                           
                               x0 · r0tx0         p.u. if maximum values are used
                    r0 =                                                                (30)
                               x0 · r0tx0min       p.u. if minimum values are used
                           
<!-- p.23 -->

For the unbalanced RMS-simulation, the negative sequence resistance is set equal to the sta-
tor resistance r2 = rs and using the pre-defined X and Y matrices, the negative sequence
reactance is calculated as:
                                                                                     
               1                Xd11                             Xq 11
          x2 = ·                                  +                                     (31)
               2    1 − Xd12 · Yd21 − Xd13 · Yd31   1 − Xq 12 · Yq 21 − Xq 13 · Yq 31

### 5.2 Flux equations and time constants

The rotor d-axis is modelled by two rotor loops representing the excitation (field) winding and
the damper winding. The q-axis is modelled using two damper windings. The model is written
using sub-transient variables.

The matrix of the d-axis and q-axis fluxes have the following forms:
                                                                     
                    ψd            xd          −1      1       id            id
                   ψe  = −(1 − σe ) · xd   1     −µe  ·  ie  = Xd ·  ie            (32)
                   ψD        (1 − σD ) · xd −µD       1      iD            iD

                                                                             
                       ψq           xq              −1       1        iq            iq
                      ψx  = −(1 − σx ) · xq       1      −µx  ·  ix  = Xq ·  ix    (33)
                      ψQ       (1 − σQ ) · xq      −µQ       1       iQ            iQ

where µ is translation/screening factor and σ is decrement factor and saturation is neglected
and leakage reactance xl is zero.

These factors are calculated as follows:
                                            x′d
                                     σe =
                                            xd
                                                     x′d · x′′d
                                    σD =
                                         x′d · x′′d + xd · (x′d − x′′d )
                                         xd − x′d
                                    µe =
                                             xd
                                               xd · (x′d − x′′d )
                                    µD = ′
                                         xd · x′′d + xd · (x′d − x′′d )
                                                                                           (34)
                                          x′q
                                     σx =
                                          xq
                                                        x′q · x′′q
                                    σQ =
                                            x′q · x′′q + xq · (x′q − x′′q )
                                        xq − x′q
                                     µx =
                                           xq
                                             xq · (x′q − x′′q )
                                    µQ = ′
                                        xq · x′′q + xq · (x′q − x′′q )
<!-- p.24 -->

The time constants of the rotor winding are calculated as:

                                  t′d · xd
                              Te =
                                     x′d
                                  t′′ · x′ x′ · x′′ + xd · (x′d − x′′d )
                             TD = d ′′ d · d d
                                     xd               x′′2
                                                       d

                                                                                         (35)
                                   t′q · xq
                              Tx =
                                      x′q
                                     t′′q · x′q x′q · x′′q + xq · (x′q − x′′q )
                              TQ =             ·
                                         x′′q                x′′2
                                                              q

The stator and rotor currents can be expressed by using the inverse of the reactance matrices
Yd = Xd −1 and Yq = Xq −1 :
                                                  
                                       id            ψd
                                      ie  = Yd ·  ψe                                 (36)
                                       iD           ψD

                                                     
                                          iq            ψq
                                         ix  = Yq ·  ψx                              (37)
                                         iQ            ψQ

### 5.3 Rotor equations

The rotor equations presented in this sub-section are used in both RMS and EMT simulations.

The following expressions are valid for the rotor currents:

                             ie = ψd · Yd21 + ψe · Yd22 + ψD · Yd23
                            iD = ψd · Yd31 + ψe · Yd32 + ψD · Yd33
                                                                                         (38)
                             ix = ψq · Yq 21 + ψx · Yq 22 + ψQ · Yq 23
                            iQ = ψq · Yq 31 + ψx · Yq 32 + ψQ · Yq 33

The rotor voltage equations for the d-axis and q-axis have the following form:

                                             dψe   ve − ie
                                                 =
                                              dt     Te
                                            dψD      iD
                                                 =−
                                             dt      TD
                                                                                         (39)
                                            dψx      ix
                                                 =−
                                              dt     Tx
                                            dψQ      iQ
                                                 =−
                                             dt      TQ
<!-- p.25 -->

### 5.4 Stator equations

#### 5.4.1 Stator equations used in the RMS-simulation

The stator fluxes in the d- and q-axis are calculated using the following equations:

                                                ψd = x′′d · id − ψd′′
                                                                                            (40)
                                                ψq = x′′q · iq − ψq′′

Using these definitions for the flux, the stator voltage equations can be written (with neglected
stator flux derivatives) as:
                                      ud = u′′d − rstr · id + n · x′′q · iq
                                                                                            (41)
                                      uq = u′′q − rstr · iq − n · x′′d · id

If the signal f ref is connected to the model then its value is used instead of the speed in
Equation 41.

The subtransient stator voltages in Equation 41 are calculated as:

                                                  u′′d = −n · ψq′′
                                                                                            (42)
                                                  u′′q = n · ψd′′

where the subtransient stator fluxes ψd′′ and ψq′′ are calculated as:

                                              ψe · Yd12 + ψD · Yd13
                                       ψd′′ =
                                                         Yd11
                                                                                            (43)
                                              ψ x · Y q 12 + ψQ · Yq 13
                                       ψq′′ =
                                                         Yq 11

The electrical torque te is calculated according to:
                                 iq · ψd − id · ψq
                          te =                                                p.u.          (44)
                                       cosn

In the case of unbalanced RMS simulation, additionally, the negative sequence, the zero se-
quence and neutral equations (if neutral is connected) have to be satisfied.

The negative sequence equations take into account the negative sequence impedance of the
model:

                                          u2 = −(r2 + ȷ · x2 ) · i2                         (45)

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
        In this case there is need only for zero sequence equations:

                            u0 = −(r0 + ȷ · x0 ) · i0 − 3 · (rearth + ȷ · xearth ) · i0     (46)

    • N-connection at terminal (ABC-N)
        When a neutral conductor is connected, zero sequence and equations for the neutral are
        required. Here two sub-cases are possible:
<!-- p.26 -->

          – Internal grounding impedance not connected

                                                 u0 = −(r0 + ȷ · x0 ) · i0 + un                                (47)
                                                  0 = 3 · i0 + in                                              (48)

          – Internal grounding impedance connected

                                          u0 = −(r0 + ȷ · x0 ) · i0 + un                                       (49)
                                          un = −(rearth + ȷ · xearth ) · (3 · i0 + in )                        (50)

    • N-connection at separate terminal (internal grounding impedance is never connected)

                                           u0 = −(r0sy + ȷ · x0sy ) · i0 + un                                  (51)
                                             0 = 3 · i0 + in                                                   (52)

#### 5.4.2 Stator equations used in the EMT-simulation

For the EMT model, the stator voltage equations are written using the stator αβ0 stationary
reference frame.

The following equations are obtained for the stator voltage uαβ = uα + ȷ · uβ :
                                                                                                      ∗
                                                                        x′′ diαβ  x′′           diαβ
        uαβ = u′′αβ − rstr · iαβ − ȷ · 2 · n · x′′∆ · eȷ·2·φ · i∗αβ −      ·     − ∆ · eȷ·2·φ ·                (53)
                                                                        ωn   dt   ωn             dt
where the dq subtransient voltages are transformed to the αβ stationary reference frame using
the rotor position angle φ as u′′αβ = (u′′d +ȷ·u′′q )·eȷ·φ . The dq subtransient voltages are calculated
as:
                                                      Yq 13    1 dψD Yd13
                                u′′d = u′d − n · ψQ ·       +    ·    ·
                                                      Yq 11   ωn   dt Yd11
                                                                                                               (54)
                                                      Yd13     1 dψQ Yq 13
                                u′′q = u′q + n · ψD ·       +    ·    ·
                                                      Yd11    ωn dt Yq 11

where the transient voltages have the following form:
                                                   Yq 12    1 dψe Yd12
                                   u′d = −n · ψx ·       +     ·   ·
                                                   Yq 11   ωn dt Yd11
                                                                                                               (55)
                                                  Yd12    1 dψx Yq 12
                                   u′q = n · ψe ·      +     ·   ·
                                                  Yd11   ωn dt Yq 11

                                                                           x′′d − x′′q          x′′ + x′′q
In the above equations, x′′∆ and x′′ are calculated as: x′′∆ =                         and x′′ = d         .
                                                                                2                   2
The electrical torque te is calculated the same as in the RMS simulation (according to Equation
44).

Three different cases can be distinguished depending on the neutral conductor and internal
grounding impedance connection modes:

    • No neutral connection and internal grounding impedance connected
        In this case there is a need only for a zero sequence equation:
                                                                                      1 di0
                             u0 = −(r0 + 3 · rearth ) · i0 − (x0 + 3 · xearth ) ·       ·                      (56)
                                                                                     hpi dt
<!-- p.27 -->

    • N-connection at terminal (ABC-N)
      When a neutral conductor is connected, a zero sequence and an equation for the neutral
      are required. Here two sub-cases are possible:
         – Internal grounding impedance not connected

                                                                1 di0
                                        u0 = −r0 · i0 − x0 ·      ·   + un                    (57)
                                                               hpi dt
                                           0 = 3 · i0 + in                                    (58)

         – Internal grounding impedance connected

                                                       1 di0
                                u0 = −r0 · i0 − x0 ·       ·     + un                         (59)
                                                      hpi dt
                                                                               
                                                             xe       di0   din
                                un = −re · (3 · i0 + in ) −      · 3·     +                   (60)
                                                             hpi      dt     dt

    • N-connection at separate terminal (internal grounding impedance is never connected)

                                                              1 di0
                                      u0 = −r0 · i0 − x0 ·      ·   + un                      (61)
                                                             hpi dt
                                       0 = 3 · i0 + in                                        (62)

### 5.5 Mechanical Equations

The speed derivative dn/dt of the machine is calculated using the following equation:

                                               dn   tm − te
                                                  =                                           (63)
                                               dt     tag

where:

    • tm is the mechanical torque in p.u.;
    • te is the electrical torque in p.u. calculated according to Equation 44;

    • tag is the acceleration time constant in s (also referred as the mechanical starting time and
      it is equal to tag = 2 · H where H is the inertia constant).

From Equation 63 can be seen that, if there is a difference between the torques, the rotor will
be accelerated or decelerated. This equation represents the equation of motion.

The base torque is the ratio between the electrical active power and the nominal mechanical
angular frequency in mech. rad/s:
                                    sgn · cosn
                          tbase =                                          p.u.               (64)
                                      ω0m

The calculation of the mechanical torque tm (parameter xmt) is calculated as:

                                           pt dp
                                    tm =     +   + xmdm + addmt                               (65)
                                           n   n
where:

    • pt is the Turbine Power input signal in p.u..
<!-- p.28 -->

    • dp is the power adjustment due to speed deviation;
    • xmdm is the Torque Input input signal in p.u.;
    • addmt is the Additional Torque parameter in p.u.. It can be used as an additional MDM
      torque for the motor or as an additional pt torque for the generator.

The parameter dp is calculated using the secondary frequency bias K as:
                                                   fnom
                                     dp = K ·               · (1 − n)                            (66)
                                                snom · cosn

               fnom
where K ·               represents the system regulation (parameter droop).
            snom · cosn

#### 5.5.1 Rotor angle definition

The angle φ (parameter phi) is the position of the rotor (d-axis) referenced to the reference
voltage of the network. The angle φ is a state variable in the model and its time derivative dφ/dt
is calculated as follows:
                           
                             ω · (n − fref )    rad in the RMS simulation
                     dφ  n
                         =                                                                    (67)
                      dt
                                 ωn · n         rad in the EMT simulation
                           

where fref is an input signal connected to the reference machine frequency automatically by
PowerFactory.

In the RMS simulation, for the reference machine (slack), the reference frequency is equal to
the speed (fref = n), so the derivative of the angle is set to zero ( dφ dt = 0). The state variable φ
is initialised by first calculating the q-axis angle and then shifting this angle for 90◦ :
                                                               π
                    φ = arctan (ut + (rs + ȷ · xq ) · it ) −                   rad               (68)
                                                               2
where ut is the terminal voltage of the machine, rstr is the stator resistance, xq is the q-axis
synchronous reactance of the machine and it is the current flowing through the machine.

#### 5.5.2 Initialisation of the mechanical parameters

The mechanical torque is initialised with the value of the electrical torque. Since the initial speed
is 1 p.u., pt is initialised with the value of the electrical torque. xmdm and addmt are initialised
to zero.

#### 5.5.3 Excitation system interfacing

For interfacing with the excitation system, the excitation current output signal ie and the exci-
tation voltage input signal ve are used which are based on a non-reciprocal p.u. system. This
p.u. system can be also referred to as a no load, no saturation p.u.-system. Under no-load,
steady-state and rated speed conditions, excitation current of ie = 1 p.u. is required to produce
1 p.u. stator voltage on the air-gap line. Excitation voltage of ve = 1 p.u. is the corresponding
excitation voltage. The excitation voltage input signal is being initialised as:

                                                  ve = ie                                        (69)
<!-- p.29 -->

### 5.6 Using default machine input parameters

The default values of the synchronous, transient and sub-transient reactances, the transient and
sub-transient time constants in the d- and q-axis and the power factor are presented in Table
5.1.

                     Table 5.1: Default machine parameters in the d- and q-axis

      Parameter           Symbol     Value       Description
      xd                  xd         0.2 p.u.    Synchronous reactance d-axis
      xq                  xq         0.2 p.u.    Synchronous reactance q-axis
      xds                 x′d        0.2 p.u.    Transient reactance d-axis
      xqs                 x′q        0.2 p.u.    Transient reactance q-axis
      xdss                x′′d       0.2 p.u.    Subtransient reactance d-axis
      xqss                x′′q       0.2 p.u.    Subtransient reactance q-axis
      tds                 t′d        1s          Short-circuit transient time constant d-axis
      tqs                 t′q        1s          Short-circuit transient time constant q-axis
      tdss                t′′d       0.1 s       Short-circuit subtransient time constant d-axis
      tqss                t′′q       0.1 s       Short-circuit subtransient time constant q-axis

Using these default values, the model matrices get a simplified form, all the σ parameters obtain
the value 1 p.u. and all µ parameters obtain the value 0 p.u.. Similarly, the time constants in the
d- and q-axis obtain the values Te = Tx = 1 s and TD = TQ = 0.1 s. The negative sequence
reactance is obtained as x2 = 0.2 p.u.. Using the default input parameters, the dynamic model
of the external network is highly simplified.

### 5.7 Inputs/Outputs/State Variables of the Dynamic Model

#### 5.7.1 Stability Model (RMS)

#### EMT-Model

                               Table 5.2: Input Definition of the RMS-Model

                          Input Signal    Symbol     Description              Unit
                          ve              ve         Excitation voltage       p.u.
                          pt                         Turbine power            p.u.
                          xmdm                       Torque input             p.u.
                          fref            fref       Reference frequency      p.u.

                          Table 5.3: State Variables Definition of the RMS-Model

          Parameter         Symbol       Description                                     Unit
          psisr                          Stator flux, real part                          p.u.
          psisi                          Stator flux, imaginary part                     p.u.
          psie              ψe           Excitation flux                                 p.u.
          psiD              ψD           Flux in D-damper winding, d-axis                p.u.
          psix              ψx           Flux in x-damper winding, q-axis                p.u.
          psiQ              ψQ           Flux in Q-damper winding, q-axis                p.u.
          speed             n            Speed                                           p.u.
          phi               φ            Rotor position angle                            rad
