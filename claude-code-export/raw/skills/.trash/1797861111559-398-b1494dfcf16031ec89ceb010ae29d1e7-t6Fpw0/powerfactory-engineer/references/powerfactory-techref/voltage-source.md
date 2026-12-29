# PowerFactory 2025 Technical Reference: AC Voltage Source (ElmVac, ElmVacbi)

Source: `TechRef_VoltageSource.pdf`, DIgSILENT PowerFactory 2025, 44 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.7)
- 2 Voltage Source (p.8)
  - 2.1 Load Flow Model (p.8)
    - 2.1.1 Standard voltage source (p.8)
    - 2.1.2 Voltage Magnitude and Angle Controlled at a Remote Node (p.9)
    - 2.1.3 Voltage Magnitude and Angle Controlled by an External Controller (p.10)
    - 2.1.4 QDSL Interface (p.10)
    - 2.1.5 Measurement File Interface (p.11)
    - 2.1.6 Slack Priority (p.12)
  - 2.2 Short-Circuit Model (p.13)
    - 2.2.1 IEC 60909 and VDE 102/103 (p.13)
    - 2.2.2 Complete Short-Circuit Method (p.13)
    - 2.2.3 ANSI-C37 Short-Circuit (p.13)
  - 2.3 Harmonics and Frequency Sweep Analysis (p.14)
    - 2.3.1 Harmonic Load Flow (p.14)
    - 2.3.2 Frequency Sweep Analysis (p.16)
    - 2.3.3 Frequency Dependencies (p.17)
  - 2.4 RMS-Simulation Model (p.20)
    - 2.4.1 Input signal u0 or Ul0 is connected (p.20)
    - 2.4.2 Input signals U_A, U_B and U_C are connected (p.20)
    - 2.4.3 No signals connected (p.20)
  - 2.5 EMT-Simulation Model (p.21)
    - 2.5.1 Input signal u0 or Ul0 is connected (p.21)
    - 2.5.2 Input signals U_A, U_B and U_C are connected (p.21)
    - 2.5.3 No signals connected (p.22)
- 3 Voltage Source with two terminals (p.23)
  - 3.1 Load Flow Model (p.23)
    - 3.1.1 Standard voltage source (no signals connected) (p.24)
    - 3.1.2 Input signal u0 or Ul0 is connected (p.24)
    - 3.1.3 Input signals U_A, U_B and U_C are connected (p.24)
  - 3.2 RMS-Simulation Model (p.24)
    - 3.2.1 Input signal u0 or Ul0 is connected (p.24)
    - 3.2.2 Input signals U_A, U_B and U_C are connected (p.25)
    - 3.2.3 No signals connected (p.25)
  - 3.3 EMT-Simulation Model (p.25)
    - 3.3.1 Input signal u0 or Ul0 is connected (p.25)
    - 3.3.2 Input signals U_A, U_B and U_C are connected (p.26)
    - 3.3.3 No signals connected (p.26)
- 4 2-Phase Voltage Source (p.27)
  - 4.1 Load Flow Model (p.27)
    - 4.1.1 Slack Priority (p.27)
  - 4.2 Short-Circuit Model (p.28)
    - 4.2.1 Complete Short-Circuit Method (p.28)
  - 4.3 Harmonics and Frequency Sweep Analysis (p.28)
    - 4.3.1 Harmonic Load Flow (p.28)
    - 4.3.2 Frequency Sweep Analysis (p.28)
  - 4.4 RMS-Simulation Model (p.28)
  - 4.5 EMT-Simulation Model (p.29)
- 5 1-Phase Voltage Source (p.30)
  - 5.1 Load Flow Model (p.30)
    - 5.1.1 QDSL Interface (p.30)
    - 5.1.2 Slack Priority (p.31)
  - 5.2 Short-Circuit Model (p.31)
    - 5.2.1 IEC 60909 and VDE 102/103 (p.31)
    - 5.2.2 Complete Short-Circuit Method (p.31)
    - 5.2.3 ANSI-C37 Short-Circuit (p.31)
  - 5.3 Harmonics and Frequency Sweep Analysis (p.31)
    - 5.3.1 Harmonic Load Flow (p.31)
    - 5.3.2 Frequency Sweep Analysis (p.31)
  - 5.4 RMS-Simulation Model (p.32)
  - 5.5 EMT-Simulation Model (p.32)
- 6 1-Phase Voltage Source with two terminals (p.33)
  - 6.1 Load Flow Model (p.33)
    - 6.1.1 QDSL Interface (p.33)
  - 6.2 Short-Circuit Model (p.33)
    - 6.2.1 Complete Short-Circuit Method (p.33)
  - 6.3 RMS-Simulation Model (p.33)
  - 6.4 EMT-Simulation Model (p.34)
- 7 Ideal RC Voltage Source (p.34)
  - 7.1 Harmonics Analysis Model (p.35)
- 8 Ward Equivalent (p.36)
  - 8.1 Load Flow Model (p.36)
    - 8.1.1 Slack Priority (p.37)
  - 8.2 Short-Circuit Model (p.37)
  - 8.3 RMS-Simulation Model (p.37)
  - 8.4 EMT-Simulation Model (p.37)
  - 8.5 Harmonics Analysis Model (p.37)
- 9 Extended Ward Equivalent (p.38)
  - 9.1 Load Flow Model (p.38)
    - 9.1.1 Slack Priority (p.39)
  - 9.2 Short-Circuit Model (p.39)
  - 9.3 RMS-Simulation Model (p.40)
  - 9.4 EMT-Simulation Model (p.40)
  - 9.5 Harmonics Analysis Model (p.40)
- A Signal Definitions (p.41)
  - A.1 Internal Signals (p.41)

---
<!-- p.7 -->

## 1 General Description

This document describes the models of the AC voltage Source ElmVac and the AC voltage
Source with two terminals ElmVacbi.

The selection of the Type of voltage source is made on the Basic Data tab of the voltage source
element. The following types are available:

    • Voltage Source (Section 2);
    • Voltage Source with two terminals (Section 3);
    • Ideal RC Voltage Source (Section 7);

    • Ward Equivalent (Section 8);
    • Extended Ward Equivalent (Section 9).
<!-- p.8 -->

## 2 Voltage Source

The AC voltage source model is represented in the positive-, negative-, and zero-sequence as
illustrated in Figure 2.1.

                        Figure 2.1: Sequence models of the voltage source

The resistance and reactance per unit values are obtained by dividing the input values by the
                         U2
base impedance Zbase = nom t where Unom t is the nominal voltage square of the connected
                           1
terminal an and the apparent power is 1 MVA.

Please note that the equations are given for all sequence components. For symmetrical calcu-
lations only the positive-sequence equations is taken into account.

### 2.1 Load Flow Model

Several models can be used for the Load Flow calculation. The standard model used in the
Load Flow analysis is described in Section 2.1.1. The models when a remote node is controlled
or an external controller is used are described in Sections 2.1.2 and 2.1.3. In cases when input
signals are connected to the model through a composite frame (for example when ElmFile is
used), the models are described in Sections 2.1.5.1 and 2.1.5.2.

Note: For a primary controlled load flow the voltage source forces the frequency deviation to 0.
Hz (dF in = 0.).

#### 2.1.1 Standard voltage source

In the voltage source, the voltage behind the internal impedance is controlled, and the resulting
voltage depends on the impedance value and the current flowing through the element. If the
internal impedance is zero, then the resulting busbar voltage is equal to the internal voltage
setpoint. The main equations that need to be satisfied, are:

                                       u1 = u1setp − z 1 · i1
                                       u2 = u2setp − z 2 · i2                                 (1)
                                       u0 = u0setp − z 0 · i0

The p.u. values of the voltage setpoint input parameters (usetp, usetp and usetp0) refer to
the nominal voltage of the voltage source. The voltage setpoints are calculated from the input
<!-- p.9 -->

parameters as follows:
                                                 Unom
                               u1setp = usetp ·        · eȷ·phiu
                                               Unom t
                                                  Unom                      ◦
                               u2setp = usetp2 ·         · eȷ·phisetp2·π/180                       (2)
                                                 Unom t
                                                  Unom                      ◦
                               u0setp = usetp0 ·         · eȷ·phisetp0·π/180
                                                 Unom t
where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal. The positive sequence voltage angle is calculated as follows:

                               phiu = (φini − φini ref ) + phisetp · π/180◦                        (3)

φini is the parameter b:phiini (available for terminals) representing the initial voltage angle of the
voltage source terminal and φini ref is the initial voltage angle of the reference machine terminal.
The basic data parameter b:phiini of the terminal takes into account only the initial dispatch an-
gle of the reference machine and the vector group phase shift displacement of the transformers
(e.g. if the initial dispatch angle of the reference machine is 0◦ and there is a Dyn5 transformer
connected between the reference machine and the voltage source, the initial angle of the volt-
age source terminal will be phiini = −210◦ · π/180 = 150◦ · π/180 [rad]);
If the voltage source is the reference machine, then the initial voltage angle is calculated as:
φini = φini ref .

The absolute values of the voltage setpoints can be obtained by multiplying them with the nom-
inal voltage of the connected terminal.

#### 2.1.2 Voltage Magnitude and Angle Controlled at a Remote Node

The voltage source can be used to control the positive sequence voltage magnitude and angle
at a user-specified remote node. To do this, it is necessary to select a node.

                                  Figure 2.2: Control of remote node

When a remote node is controlled, the p.u. value of the voltage setpoint input parameter
usetp refers to the nominal voltage of the remote node. The internal positive sequence volt-
age uinternal is automatically calculated so that the target node voltage is controlled to:

                                         u1setp = usetp · eȷ·phiu                                  (4)

where:

                            phiu = (φini remote − φini ref ) + phisetp · π/180◦                    (5)
<!-- p.10 -->

φini remote is the parameter b:phiini (available for terminals) representing the initial voltage angle
of the remote node.

The resulting remote busbar voltage in absolute values (in kV) is obtained by multiplying Equa-
tion 4 by the nominal voltage of the remote node (not of the voltage source as in the other
cases):

                                       U 1setp = u1setp · Unom rembus                              (6)

The negative and zero sequence voltages are controlled at the local bus and usetp2 and usetp0
refer to the nominal voltage of the voltage source.

In the case of the remote control being in a different area from the voltage source, the voltage
source switches to standard control (see chapter 2.1.1).

#### 2.1.3 Voltage Magnitude and Angle Controlled by an External Controller

The voltage source can be used to control the active power, reactive power or the voltage angle
at a busbar. To do this, it is necessary to define a load flow controller model and select it as a
voltage magnitude controller and/or a voltage angle controller.

               Figure 2.3: Voltage source controlled by external load flow controller

The output signal of the load flow controller is automatically connected to the voltage setpoint
signal, uctrl, or to the voltage angle setpoint signal, phictrl. These two internal input signals
are used to define the positive sequence voltage setpoint:

                             u1setp = uctrl · eȷ·(phictrl+dphiu) · Unom /Unom t                    (7)

The zero- and negative sequence voltage setpoints are similarly calculated, as in Equation 2.

#### 2.1.4 QDSL Interface

The following input signals are available to control the voltage source via QDSL model:

    • u0 is the Voltage-Input signal in p.u.
<!-- p.11 -->

    • U l0 is the Voltage-Input (Line-Line) in kV

    • dphiu is the Voltage Angle Input in rad

When one of the input signal is connected the voltage setpoint u1setp is defined as follow (see
equations (1)):
                                     Unom
                            
                            
                               u0 ·        · eȷ·phiu1  if u0 connected
                            
                                    Unom t
                   u1setp =                                                                  (8)
                                       1
                                             · eȷ·phiu1
                            
                             U l0 ·
                                                       if U l0 connected
                                     Unom t

where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal.

The angle phiu1 can be modified by the additional input signal dphiu in rad (which is always
initialised to 0).

                         phiu1 = (φini − φini ref ) + phisetp · π/180◦ + dphiu               (9)

#### 2.1.5 Measurement File Interface

In cases when input signals are connected to the model through a composite frame (for example
when ElmFile is used) the voltage voltage setpoint u1setp in equation (1)) is defined depending
on the connected signal.

##### 2.1.5.1 Input signal u0 or Ul0 is connected

The positive sequence voltage setpoint is calculated depending which of the input signals is
connected:
                                     Unom
                            
                            
                             u0 ·          · eȷ·phiu1  if u0 connected
                            
                                    Unom t
                   u1setp =                                                            (10)
                                       1
                                             · eȷ·phiu1
                            
                             U l0 ·
                                                       if Ul0 connected
                                     Unom t

where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal.

The angle phiu1 can be configured with the input parameter Positive Sequence Voltage Angle
(phisetp) in deg, or with the input signal dphiu in rad (which is always initialised to 0).

                         phiu1 = (φini − φini ref ) + phisetp · π/180◦ + dphiu             (11)

The model equations are the same as in Equation 1.
<!-- p.12 -->

##### 2.1.5.2 Input signals U_A, U_B and U_C are connected

If the input signals U A, U B and U C are connected (and optionally phiuB and phiuC ), the
complex voltages uA , uB and uC are calculated as follows:
                                              √      1
                                       uA =       3·U A·  · eȷ·phiuA
                                                   Unom t
                                        √            1
                                    uB = 3 · U B ·        · eȷ·phiuB                           (12)
                                                   Unom t
                                        √            1
                                    uC = 3 · U C ·        · eȷ·phiuC
                                                   Unom t

The complex voltages are then transformed to sequence components (Figure 2.4) by using
the symmetrical component transformation. These voltages are the setpoint voltages that are
used in Equation 1. Please note that these input signals are also available for the balanced
calculation. In this case, only the positive sequence equation is used.

                   Figure 2.4: Phase to symmetrical components transformation

The angle for phase A (phiA) can be configured with the input parameter Positive Sequence
Voltage Angle (phisetp) in deg, or with the input signal dphiu, in rad.

                           phiuA = (φini − φini ref ) + phisetp · π/180◦ + dphiu               (13)

For the angles of phases B and C, two additional signals are available. The angles are relative
to the angle of phase A:

                                    phiuB = phiuA + phiuB · π/180◦
                                                                                               (14)
                                    phiuC = phiuA + phiuC · π/180◦

If the two angle signals phiuB and phiuC are not connected, PowerFactory uses the standard
120◦ shift to calculate the two angles in case of the simulation is initialised with a balanced load
flow:
                                       phiuB = phiuA − 120◦ · π/180◦
                                                                                               (15)
                                       phiuC = phiuA + 120◦ · π/180◦

#### 2.1.6 Slack Priority

Additional information is provided in the Reference Machine Selection chapter of the User Man-
ual.
<!-- p.13 -->

### 2.2 Short-Circuit Model

#### 2.2.1 IEC 60909 and VDE 102/103

The model used for the calculating short-circuit currents according to the IEC 60909 (which is
equivalent to VDE 102/103) standard is presented in Figure 2.5.

                   Figure 2.5: IEC 60909 and VDE 102/103 short-circuit model

IEC 60909 makes no provision of the pre-fault state. It always considers a voltage factor cmax
of 1,1 (or 1,05 in LV-networks).

In case of the voltage setpoint is zero (smaller than 1e-6 p.u.) the model is used as grounding
element. When connected to a supplied area then:

    1. unbalanced short-circuit calculation: the positive and negative sequence impedance ig-
       nored (z1 = ∞ and z2 = ∞). The zero sequence impedance z0 is considered.
    2. balanced short-circuit calculation: the model ignored (z1 = ∞)

When connected to an unsupplied area the voltage setpoint is forced to 0 p.u. and the model is
considered as shown in 2.5.

#### 2.2.2 Complete Short-Circuit Method

Using the complete short-circuit method, the internal voltage source is initialized by a preceding
load flow calculation.

Based on the calculated subtransient and transient (AC) currents, PowerFactory derives other
relevant short-circuit indices, such as peak short circuit current, peak-break current, AC-break
current, equivalent thermal short-circuit current by applying the relevant methods according to
IEC 60909.

The model used for the calculating short-circuits according to the complete method is equivalent
to the model presented in Figure 2.1.

The complete short-circuit method calculates subtransient and transient fault currents using
subtransient and transient voltage sources and impedances.

#### 2.2.3 ANSI-C37 Short-Circuit

Besides IEC60909, PowerFactory supports short-circuit calculation according to ANSI C-37.
Similar to short-circuit calculations according to IEC60909, only subtransient fault currents are
<!-- p.14 -->

actually calculated.

For further details related to ANSI C-37, please refer to the original ANSI C-37 standard and
corresponding literature.

### 2.3 Harmonics and Frequency Sweep Analysis

The per unit values of the inductances and reactances are equivalent for frequency f equal to
the base/nominal frequency fbase = fn :
                        ω     L    Ω     2·π·f       L    Ω   f
                 x=         ·          =           ·        =    · l = l p.u.           (16)
                      ωbase Lbase Ω      2 · π · fn Lbase Ω   fn

The impedances in the harmonic analysis functions have frequency dependent reactances due
to the change in frequency in the term ωn · L.

                                                             f
                   z(f ) = r(f ) + ȷ · x(f ) = r(f ) + ȷ ·      · l(f ) = r(f ) + ȷ · h · l(f )   (17)
                                                             fn

where h = f /fn is the harmonic order.

See detailed description in section 2.3.3 for the definition of frequency dependent reactance,
inductances and resistances.

#### 2.3.1 Harmonic Load Flow

PowerFactory facilitates the modelling of background harmonics. This is done using either the
AC voltage source element (ElmVac, ElmVacbi) or the external grid element (ElmXnet), on their
respective Harmonics/Power Quality pages. If only the harmonic voltage amplitude is known
(and not the angle), the IEC 61000 option can be selected.

The harmonic voltages can be defined either directly in the voltage source or via a selected
harmonic voltages (TypHmcvolt or TypHmcopvolt).

##### 2.3.1.1 Harmonic Voltages

Note: The definition of harmonic voltages in the voltage source element is based on magnitudes
and angles. These angles are to be input as absolute, as they are not referenced to the load
flow angles. Therefore, if the fundamental frequency voltage angle is changed, the harmonic
voltage angle can be changed accordingly by adding h·phiu to it, where h is the harmonic order.

Table 2.1 describes the consideration of the sequence components of the harmonic orders for
the AC voltage source model.
<!-- p.15 -->

    Harmonic       Type of harm.              Sequence Components of Harmonic Injections
    Load Flow      voltages
     Balanced
                   Phase Correct
                                                   • Parameter: u1 mag(f) and u1 phase(f)

                                                   • Positive (i.e. 4, 7, 10, ...), negative (i.e. 2, 5, 8, ...)
                                                   • Non-integer harmonic orders (i.e. 5.5, 6.2, 8.35,
                                                     ...) are considered in the positive sequence
                                                   • Zero sequence orders (i.e. 3, 6, 9, ...) are ignored
                                                     (with warning)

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

Table 2.1: Consideration of Sequence Components of Harmonic Injections for AC Voltage
Source

The defined voltage magnitude in p.u. are based on the nominal voltage of the AC voltage
source Unom and are re-based to the nominal voltage of the corresponding connected terminal
Unom t .

The angle of the internal positive sequence voltage is shifted in case of the AC voltage source
is not the reference machine.

                           phirelref = phiini − phiini,ref
                                        Unom
                          u1setp (f ) =        · u1 mag(f ) · eȷ(u1 phase(f )+phirelref )
                                        Unom t

where phirelref is the relative angle difference between external grid initial voltage angle and the
initial reference node angle, due to transformer vector group phase shift angles. In case of the
external grid is the reference machine, this angle is zero.

and the negative sequence voltage is shifted conjugate complex in case of the AC voltage
source is not the reference machine.
                                        Unom
                        u2setp (f ) =          · u2 mag(f ) · eȷ(u2 phase(f )) · e−ȷ(phiini )
                                        Unom t

where

     • phiini is the initial load flow angle of the corresponding connected busbar
<!-- p.16 -->

    • phiini,ref is the initial load flow angle of the reference busbar (normally zero)

The internal zero sequence harmonic voltage is
                                              Unom
                              u0setp (f ) =          · u0 mag(f ) · eȷ(u0 phase(f ))
                                              Unom t

##### 2.3.1.2 Harmonic Voltages Selection (TypHmcvolt)

When a harmonic voltages (TypHmcvolt) is selected the local entered ’Harmonic Voltages’ table
is not used. The internal harmonic voltages are taken from the corresponding selected harmonic
voltages object.

Note: The difference between local entered value and the selection of the harmonic voltages is
how the angle of the internal harmonic voltage is defined.

The defined voltage magnitude in p.u. are based on the nominal voltage of the AC voltage
source Unom and are re-based to the nominal voltage of the corresponding connected terminal
Unom t .

The angle of the internal positive, negative and zero sequence voltage is rotated by the load
flow voltage angle of phase A (phiunode,A ) of the connected node multiplied by the harmonic
order h = f /fn .

                                     Unom
                        uini1 (f ) =        · u1 mag(f ) · eȷ(u1 phase(f )+h·phiunode,A )
                                     Unom t
                                     Unom
                        uini2 (f ) =        · u2 mag(f ) · eȷ(u2 phase(f )+h·phiunode,A )
                                     Unom t
                                     Unom
                        uini0 (f ) =        · u0 mag(f ) · eȷ(u0 phase(f )+h·phiunode,A )
                                     Unom t

##### 2.3.1.3 Operational Dependent Harmonic Voltages (TypHmcopvolt)

If an operational dependent harmonic voltages (TypHmcopvolt) is selected, the internal har-
monic voltages are in addition dependent on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic voltages characteristic is then used during the har-
monic load flow calculation.

#### 2.3.2 Frequency Sweep Analysis

In the frequency sweep calculation the internal voltage magnitude and angle of the voltage
source are set to 0kV and 0◦ (short-circuited), respectively.

For the internal resistances and reactance a frequency dependent characteristic can be se-
lected, see detailed description in section 2.3.3.

Further information are also described in the User’s Manual chapter Harmonic Analysis, section
Frequency Dependent Parameters, and Chapter Parameter Characteristics.
<!-- p.17 -->

##### 2.3.2.1 Spectral Density of the Voltage Magnitude/Angle

An internal voltage can be defined on the at ‘Harmonic Voltages’ tab of the element dialogue,
via the use of parameters Spectral Density of Voltage Magnitude/Angle (dudf , dϕdf ) in p.u./Hz
(or deg/Hz), and the corresponding frequency dependent characteristic. This internal voltage is
calculated according to:
                                        ui (ωh ) = dudf · uchar (ωh )                            (18)

                                  ϕU i (ωh ) = dϕdf · ϕU,char (ωh ) − ∆ϕU i                      (19)
where:
                                           ∆ϕU i = ϕUi − ϕUref                                   (20)
dudf and dϕdf are constant input parameters used to scale the frequency characteristics uchar
and ϕU,char in Equation 18. The characteristics can be either polynomial (using the PowerFactory
ChaPol object) or a vectorial characteristic (using the ChaVec object) with a frequency scale
(using the TriFreq object). The angle ∆ϕUi accounts for the angle deviation between the internal
voltage and the system reference voltage angle; that is, the angle of the reference machine or
slack bus. It allows for the compensation of the voltage shift introduced due to components such
as delta-wye connected transformers. Therefore, ϕUi (ωh ) is a relative angle - the voltage angle
of the harmonic referred to the voltage angle of the source, as calculated by the load flow.

A typical application is the analysis of the transfer function of a part of the system or a particular
piece of equipment, or the propagation of a voltage impulse in the frequency domain. For these
kinds of applications, the user can assign the spectrum (amplitude and phase) of the excitation
voltage to the voltage source and then execute a frequency sweep calculation to calculate the
voltage at the remote end.

#### 2.3.3 Frequency Dependencies

Frequency dependent characteristics of the reactances, inductances and resistances can be
defined for voltage source, see at ‘Harmonics/Power Quality’ page and ’Frequency Dependen-
cies’ tab.

Several types of characteristics can be applied to the resistances and reactances:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)
    • Matrix Characteristic (ChaMat)
    • Operational Dependent Frequency Characteristic (ChaOpfreq), see section 2.3.3.1

For example, when using the vector characteristic, values for the resistance can be entered for
predefined frequencies (defined through a frequency scale). When using the frequency polyno-
mial characteristic, the resistance can be made frequency dependent using the parameters a
and b according to the functions:
                                                                           
                                                                          b
                           r(f ) = r · k(f ) = r · (1 − a) + a · (f /fn )
                                                                                        (21)
                                                                          b
                            r(f ) = r · k(f ) = r · 1 + a · ((f /fn ) − 1)

The characteristics can be defined either for ’Inductances’ or ’Reactances’.

For configuration ’Reactances’:
<!-- p.18 -->

    • relative:

                                         r1 (f ) = r1(fn ) · f charR1(f )
                                         x1 (f ) = x1(fn ) · f charX1(f )

                                         r2 (f ) = r2(fn ) · f charR2(f )
                                         x2 (f ) = x2(fn ) · f charX2(f )

                                         r0 (f ) = r0(fn ) · f charR0(f )
                                         x0 (f ) = x0(fn ) · f charX0(f )

    • relative %:

                                       r1 (f ) = r1(fn ) · f charR1(f )/100
                                       x1 (f ) = x1(fn ) · f charX1(f )/100

                                       r2 (f ) = r2(fn ) · f charR2(f )/100
                                       x2 (f ) = x2(fn ) · f charX2(f )/100

                                       r0 (f ) = r0(fn ) · f charR0(f )/100
                                       x0 (f ) = x0(fn ) · f charX0(f )/100

    • absolute:
                                                       f charR1(f )
                                             r1 (f ) =
                                                           Zbase
                                                       f charX1(f )
                                             x1 (f ) =
                                                           Zbase

                                                       f charR2(f )
                                             r2 (f ) =
                                                           Zbase
                                                       f charX2(f )
                                             x2 (f ) =
                                                           Zbase

                                                       f charR0(f )
                                             r0 (f ) =
                                                           Zbase
                                                       f charX0(f )
                                             x0 (f ) =
                                                           Zbase

      Note: The characteristic values for the resistances and reactances must always be spec-
          ified in Ω, even e.g. the unit has been changed to mΩ in the dialogue.

and for configuration ’Inductances’:

    • relative:

                                         L1 (f ) = L1(fn ) · f charL1(f )
                                         L2 (f ) = L2(fn ) · f charL2(f )
                                         L0 (f ) = L0(fn ) · f charL0(f )
<!-- p.19 -->

    • relative %:
                                       L1 (f ) = L1(fn ) · f charL1(f )/100
                                       L2 (f ) = L2(fn ) · f charL2(f )/100
                                       L0 (f ) = L0(fn ) · f charL0(f )/100

    • absolute:
                                           L1 (f ) = f charL1(f )   mH
                                           L2 (f ) = f charL2(f )   mH
                                           L0 (f ) = f charL0(f )   mH
      Note: The characteristic values must always be specified in mH, even e.g. the unit has
          been changed to H in the dialogue.

where
                                                 X1(fn )
                                       L1(fn ) =         · 1000     mH
                                                  ωn
                                                 X2(fn )
                                       L2(fn ) =         · 1000     mH
                                                  ωn
                                                 X0(fn )
                                       L0(fn ) =         · 1000     mH
                                                  ωn

and the reactances are then:
                                                      L1 (f ) · ω
                                           x1 (f ) =
                                                     1000 · Zbase
                                                      L2 (f ) · ω
                                           x2 (f ) =
                                                     1000 · Zbase
                                                      L0 (f ) · ω
                                           x0 (f ) =
                                                     1000 · Zbase

with ωn = 2 · π · fn (fn is the nominal frequency) and ω = 2 · π · f . The dependencies of the
resistances and C0 are the same as for configuration ’Reactances’.

with ωn = 2 · π · fn (fn is the nominal frequency). The dependencies of the resistances are the
same as for configuration ’Reactances’.

##### 2.3.3.1 Operational Dependent Frequency Characteristic

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results or for the frequency sweep calculation
without load flow initialisation on the corresponding entered operation points:

    • Active power, parameter P1hrm
    • Reactive power, parameter Q1hrm
    • Positive sequence voltage, parameter u1hrm

When the calculation is initialised from load flow the positive sequence active, reactive power
and voltage (at terminal) are used for the operational points.

The corresponding characteristic value is evaluated, by using a Trilinear interpolation of the
characteristics and corresponding actual frequency f in Hz.
<!-- p.20 -->

### 2.4 RMS-Simulation Model

Very similar as in the Load Flow calculation, the model used for the RMS simulation depends
on the connected signals. The RMS model is initialised by using the results of a load flow
calculation. The resulting voltages are also described by Equation 1. Please note in the case of
a balanced simulation, only the positive sequence equation is used.

In the RMS simulation, the angle phiu1 is calculated using the state variable angle phiu and the
input signal dphiu in rad:

                                       phiu1 = phiu + dphiu                                       (22)

where the state variable angle phiu is initialised to the angle of the internal voltage (behind the
impedance R + ȷ · X), and is determined by the change of its derivative as (valid for all RMS
models):
                      
                      
                              2 · π · Fn · (f 0 − fref )   if f0 is connected
                      
                      
          d           
             (phiu) =     2 · π · F 0Hz − 2 · π · Fn · fref if F0Hz is connected               (23)
          dt          
                      
                      
                      
                                           0                if element is the reference
                      

If in the Load Flow calculation, a remote node was controlled, please refer to Section 2.4.3.

#### 2.4.1 Input signal u0 or Ul0 is connected

In cases when one of the input signals u0 or U l0 is connected, the model is equivalent to the
model described in 2.1.5.1 with the difference that the angle phiu1 is calculated as in 22 (and
not as in 11).

#### 2.4.2 Input signals U_A, U_B and U_C are connected

In cases when the input signals U A, U B and U C (and optionally phiuB and phiuC ) are
connected to the model, the models are described in Section 2.1.5.2 with the difference that the
angle phiuA is calculated as in 22 (and not as in 13).

#### 2.4.3 No signals connected

All the voltage and angle input signals of the RMS-simulation are initialised from the results
provided by the Load Flow calculation. Also in the case when in the Load Flow calculation a
remote node is controlled, u0, U l0, U A U B U C, ... are initialised.

Since all of the inputs are initialised, it is possible to use any of the models that require connected
signals (Sections 2.4.1 and 2.4.2) and the result will be the same.

By using the parameter Voltage input (advanced page), the model can be switched to use u0,
U l0 or U A U B U C. This is useful when a parameter event needs to be applied on one of the
signals.

By using the Frequency input parameter, it can be selected if a parameter event can be applied
on the signal F 0HZ or f 0.
<!-- p.21 -->

### 2.5 EMT-Simulation Model

Very similar as in the Load Flow calculation, the EMT model used depends on the connected
signals. The EMT model is initialised by using the results of a load flow calculation. The EMT
model transforms the phase voltages available from the EMT simulation to αβγ.

In the EMT simulation, the rotating state variable angle phiu is initialised to the angle of the
positive sequence internal voltage (behind the impedance R + ȷ · X), and is determined by the
change of its derivative as (valid for all EMT models):
                                   
                       d            2 · π · Fn · f 0 if f0 is connected
                         (phiu) =                                                           (24)
                      dt
                                       2 · π · F 0Hz  if F0Hz is connected
                                   

If in the Load Flow calculation, a remote node was controlled, please refer to Section 2.5.3.

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

For the EMT model, the following equations are valid:

                                                              x1        diαβ
                              uαβ = uαβsetp − r1 · iαβ −              ·
                                                          2 · π · Gn     dt
                                                                                              (25)
                                                            x0       diγ
                                uγ = uγsetp − r0 · iγ −            ·
                                                        2 · π · Fn dt
where uαβ = uα + ȷ · uβ and uγ are the αβγ components of the terminal voltage.

The setpoint voltages are calculated dependent on the model that is being used.

#### 2.5.1 Input signal u0 or Ul0 is connected

The α, β and γ setpoint voltages are calculated using the input signals u0 or U l0 and dphiu and
the state variable angle phiu as:
                                                                       ∗
             
                u0 · eȷ·(phiu+dphiu) + u2 ini · eȷ·(phiu+phiu2 ini ) )    if u0 is connected
             
   uαβsetp =                                                                                   (26)
                 U l0 · eȷ·(phiu+dphiu)                                 ∗
                                        + u2 ini · eȷ·(phiu+phiu2 ini )
             
             
                                                                          if Ul0 is connected
                         Unom t
    uγsetp = u0 ini · cos(phiu + phiu0 ini )                                                   (27)

where the constants due to the initial negative sequence voltage u2 ini and phiu2 ini and the
constants due to the initial zero sequence voltage u0 ini and phiu0 ini are initialised to fixed
values from the Load Flow calculation. If the simulation is initialised with a symmetric Load
Flow or there is no negative and zero sequence voltages present, these constants are all zero.

#### 2.5.2 Input signals U_A, U_B and U_C are connected

This model is different to the model described in Section 2.5.1 only in how the setpoint voltages
are calculated. First, the αβγ components are obtained from the input phase voltages U A,
<!-- p.22 -->

U B and U C. Then the following equations are used to calculate the setpoint voltages:
                                           √
                                             3 uαinput
                                  uαsetp = √ ·
                                             2 Unom t
                                           √
                                             3 uβinput
                                  uβsetp = √ ·                                                (28)
                                             2 Unom t
                                           √
                                             3 uγinput
                                  uγsetp = √ ·
                                             2 Unom t

#### 2.5.3 No signals connected

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

By using the parameter Voltage input (advanced page), the model can be switched to use
equations utilising u0 or U l0. This is useful when a parameter event needs to be applied on one
of the signals.

By using the Frequency input parameter, it can be selected if a parameter event can be applied
on the signal F 0HZ or f 0.

The input signals used for U A U B U C in the EMT model need to be sinusoidal. When no
input signals are connected, the outputs are initialised from the load flow calculation and are not
sinusoidal.
<!-- p.23 -->

## 3 Voltage Source with two terminals

The model of the AC voltage source with two terminals does not have an internal impedance.
The equivalent circuit is illustrated in Figure 3.1.

              Figure 3.1: Sequence models of the voltage source with two terminals

### 3.1 Load Flow Model

In the voltage source with two terminals the voltage difference is controlled directly (no impedance
is present as in the ElmVac model) to the setpoint voltages:

                                                 ∆u1 = u1setp
                                                 ∆u2 = u2setp                                 (29)
                                                 ∆u0 = u0setp

The p.u. values of the voltage setpoint input parameters (usetp, usetp and usetp0) refer to
the nominal voltage of the voltage source. The voltage setpoints are calculated from the input
parameters as follows:
                                                 Unom                       ◦
                               u1setp = usetp ·          · eȷ·phisetp·π/180
                                               Un, bus1
                                                  Unom                        ◦
                               u2setp = usetp2 ·           · eȷ·phisetp2·π/180                (30)
                                                 Un, bus1
                                                  Unom ȷ·phisetp0·π/180◦
                               u0setp = usetp0 ·          ·e
                                                 Un,bus1

where Unom is the nominal voltage of the voltage source in kV and Un,bus1 is the nominal voltage
of the connected terminal at side 1 in kV.

In case when the voltage source is connected between different voltage level the ∆ - voltages
are re-based to the terminal 1 nominal voltage:

                                                                   Un,bus2
                                       ∆u1 = u1, bus1 − u1, bus2 ·
                                                                   Un,bus1
                                                                   Un,bus2
                                       ∆u2 = u2, bus1 − u2, bus2 ·                            (31)
                                                                   Un,bus1
                                                                   Un,bus2
                                       ∆u0 = u0, bus1 − u0, bus2 ·
                                                                   Un,bus1
<!-- p.24 -->

where

    • Un,bus1 is the nominal voltage in kV of the terminal of connection 1 (bus1)
    • Un,bus2 is the nominal voltage in kV of the terminal of connection 2 (bus2)

In addition the following current equations are fulfilled:

                                         I a,bus1 + I a,bus2 = 0
                                         I b,bus1 + I b,bus2 = 0                            (32)
                                         I c,bus1 + I c,bus2 = 0

with I a/b/c,bus1/2 in kA.

#### 3.1.1 Standard voltage source (no signals connected)

The voltage setpoints for the standard model are calculated as in Section 2.1.1.

#### 3.1.2 Input signal u0 or Ul0 is connected

The voltage setpoints for this model are obtained as the setpoints desribed in Section 2.1.5.1.

#### 3.1.3 Input signals U_A, U_B and U_C are connected

The voltage setpoints for this model are obtained as the setpoints desribed in Section 2.1.5.2.

### 3.2 RMS-Simulation Model

Very similar as in the Load Flow calculation, the model used for the RMS simulation depends
on the connected signals. The RMS model is initialised by using the results of a load flow
calculation. The resulting voltages are also described by Equation 29.

In the RMS simulation, the angle phisetp is replaced by phiu which is determined by the change
of its derivative as (valid for all RMS models):
                         
                         
                                 2 · π · Fn · (f 0 − fref )   if f0 is connected
                         
                         
             d           
               (phiu) =      2 · π · F 0Hz − 2 · π · Fn · fref if F0Hz is connected        (33)
            dt           
                         
                         
                         
                                              0                if element is the reference
                         

#### 3.2.1 Input signal u0 or Ul0 is connected

In cases when one of the input signals u0 or U l0 is connected, the model is equivalent to the
model described in 3.1.2 (with the difference of how the angle is calculated).
<!-- p.25 -->

#### 3.2.2 Input signals U_A, U_B and U_C are connected

In cases when the input signals U A U B U C are connected to the model, the models are
described in Section 3.1.3 (with the difference of how the angle is calculated).

#### 3.2.3 No signals connected

All the voltage and angle input signals of the RMS-simulation are initialised from the results
provided by the Load Flow calculation. Also in the case when in the Load Flow calculation a
remote node is controlled, u0, U l0, U A U B U C, ... are initialised.

Since all of the inputs are initialised, it is possible to use any of the models that require connected
signals (Sections 3.2.1 and 3.2.2) and the result will be the same.

By using the parameter Voltage input (advanced page), the model can be switched to use u0,
U l0 or U A U B U C. This is useful when a parameter event needs to be applied on one of the
signals.

By using the Frequency input parameter, it can be selected if a parameter event can be applied
on the signal F 0HZ or f 0.

### 3.3 EMT-Simulation Model

Very similar as in the Load Flow calculation, the EMT model used depends on the connected
signals. The EMT model is initialised by using the results of a load flow calculation. The EMT
model transforms the phase voltages available from the EMT simulation to αβγ.

In the EMT simulation, the angle phisetp is replaced by the rotating angle phiu which is deter-
mined by the change of its derivative as (valid for all EMT models):
                                 
                    d             2 · π · Fn · f 0     if f0 is connected
                       (phiu) =                                                           (34)
                    dt
                                    2 · π · F 0Hz       if F0Hz is connected
                                 

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

For the EMT model, the following equations are valid:

                                           ∆uαβ = uαβsetp
                                                                                                  (35)
                                            ∆uγ = uγsetp

where uαβ = uα + ȷ · uβ and uγ are the αβγ components of the terminal voltage.

The sepoint voltages are calculated dependent on the model that is being used.

#### 3.3.1 Input signal u0 or Ul0 is connected

The voltage setpoints for this model are obtained as the setpoints desribed in Section 2.5.1.
<!-- p.26 -->

#### 3.3.2 Input signals U_A, U_B and U_C are connected

The voltage setpoints for this model are obtained as the setpoints desribed in Section 2.5.2.

#### 3.3.3 No signals connected

The same is valid as in Section 2.5.3.
<!-- p.27 -->

## 4 2-Phase Voltage Source

The 2-Phase AC voltage source model is illustrated in Figure 4.1.

                          Figure 4.1: 2-phase models of the voltage source

### 4.1 Load Flow Model

In the voltage source, the voltage behind the internal impedance is controlled, and the resulting
voltage depends on the impedance value and the current flowing through the element. If the
internal impedance is zero, then the resulting busbar voltage is equal to the internal voltage
setpoint. The main equations that need to be satisfied, are:
                                             √
                                  (ua − ub )/ 3 = usetp − z 1 · ia
                                                                                            (36)
                                        Ia + Ib = 0

The p.u. values of the voltage setpoint input parameters (usetp) refer to the nominal voltage of
the voltage source. The voltage setpoints are calculated from the input parameters as follows:

                                                   Unom                     ◦
                                 usetp = usetp ·          · eȷ·phisetp·π/180                (37)
                                                   Unom t
where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal.

The absolute values of the voltage setpoints can be obtained by multiplying them with the nom-
inal voltage of the connected terminal.

The resistance and reactance per unit value are obtained by dividing the input values by the
nominal voltage square of the connected terminal (Unom t ).

#### 4.1.1 Slack Priority

Additional information is provided in the Reference Machine Selection chapter of the User Man-
ual.
<!-- p.28 -->

### 4.2 Short-Circuit Model

The model does not contribute to the short-circuit when calculating according to the standards
IEC 60909 (VDE 102/103) and ANSI-C37.

#### 4.2.1 Complete Short-Circuit Method

Using the complete short-circuit method, the internal voltage source is initialized by a preceding
load flow calculation.

The model used for the calculating short-circuits according to the complete method is equivalent
to the model presented in Figure 4.1.

The voltage difference introduced by the AC voltage source with two terminals element is taken
into account when calculating according to the complete short-circuit method.

### 4.3 Harmonics and Frequency Sweep Analysis

#### 4.3.1 Harmonic Load Flow

Definition of harmonic voltages are not supported.

#### 4.3.2 Frequency Sweep Analysis

Please refer to Section 2.3.2 for more information.

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results like:

                                       P + ȷQ = (U a − U b ) · I ∗a                          (38)

and the the voltage at terminal |(U a − U b )/U nom| in p.u..

### 4.4 RMS-Simulation Model

Very similar as in the Load Flow calculation, the model used for the RMS simulation depends
on the connected signals. The RMS model is initialised by using the results of a load flow
calculation.

In the RMS simulation, the angle phiu is determined by the change of its derivative as:
                      
                      
                             2 · π · Fn · (f 0 − fref )   if f0 is connected
                      
                      
          d           
             (phiu) =    2 · π · F 0Hz − 2 · π · Fn · fref if F0Hz is connected              (39)
          dt          
                      
                      
                      
                                          0                if element is the reference
                      

The following input signals are available to control the voltage source via the RMS model:
<!-- p.29 -->

    • u0 is the Voltage-Input signal in p.u.

    • U i is the Voltage-Input (phase-phase voltage) in kV
    • dphiu is the Voltage Angle Input in rad

When one of the input signal is connected the voltage setpoint usetp is defined as follows:
                                
                                
                                 u0 · UUnom
                                          nom
                                              t
                                                · eȷ·(phiu+dphiu)   if u0 connected
                                
                      usetp =                                                                  (40)
                                        Ui
                                              · eȷ·(phiu+dphiu)     if U i connected
                                
                                
                                
                                       Unom t

where Unom t is the nominal voltage of the connected terminal.

### 4.5 EMT-Simulation Model

In the EMT simulation, the angle phiu is determined by the change of its derivative as:
                                
                     d           2 · π · Fn · f 0 if f0 is connected
                       (phiu) =                                                                (41)
                    dt
                                   2 · π · F 0Hz   if F0Hz is connected
                                

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

For the EMT model, the following equation is valid:

                                                                            dIa (t)
                               Ua (t) − Ub (t) = Usetp − R · Ia (t) − L ·
                                                                              dt               (42)
                                Ia (t) + Ib (t) = 0

in case of the reactance is a negative value x1, the reactance is internally interpreted as capac-
itance:

                                 Ua (t) − Ub (t) = Usetp − R · Ia (t) − Uc (t)                 (43)
                                           dUc (t)
                                      C·            = Ia (t)                                   (44)
                                             dt
                                    Ia (t) + Ib (t) = 0                                        (45)

where:
                                       √
                           
                            u0 · Unom · 2 · cos(phiu + dphiu)              if u0 connected
                           
                 Usetp =                                                                       (46)
                           
                                                 Ui                        if U i connected
                           

In the above equation Unom is the nominal voltage of the voltage source.
<!-- p.30 -->

## 5 1-Phase Voltage Source

In the voltage source, the voltage behind the internal impedance is controlled, and the resulting
voltage depends on the impedance value and the current flowing through the element. If the
internal impedance is zero, then the resulting busbar voltage is equal to the internal voltage
setpoint. The main equations that need to be satisfied, are:

                                               u = usetp − z 1 · i                            (47)

The per unit value of the impedance is obtained by dividing the input values by the base
                  U2
impedance Zbase = nom t where Unom t is the nominal voltage square of the connected terminal
                     1
an and the apparent power is 1 MVA.

### 5.1 Load Flow Model

The p.u. values of the voltage setpoint input parameters (usetp) refer to the nominal voltage of
the voltage source. The voltage setpoints are calculated from the input parameters as follows:

                                                           Unom
                                       usetp = usetp ·            · eȷ·phiu1                  (48)
                                                           Unom t
where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal. The voltage angle is calculated as follows:

                                         phiu1 = phisetp · π/180◦                             (49)

#### 5.1.1 QDSL Interface

The following input signals are available to control the voltage source via QDSL model:

    • u0 is the Voltage-Input signal in p.u.
    • U l0 is the Voltage-Input (Line-Line) in kV

    • dphiu is the Voltage Angle Input in rad

When one of the input signal is connected the voltage setpoint usetp is defined as follows:

                                         Unom
                                  
                                  
                                   u0 ·        · eȷ·phiu1           if u0 connected
                                  
                                        Unom t
                        usetp =                                                               (50)
                                              1
                                                      · eȷ·phiu1
                                  
                                   U l0 ·
                                                                    if U l0 connected
                                             Unom t
where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal.

The angle phiu1 can be modified by the additional input signal dphiu in rad (which is always
initialised to 0).

                                    phiu1 = phisetp · π/180◦ + dphiu                          (51)
<!-- p.31 -->

#### 5.1.2 Slack Priority

Additional information is provided in the Reference Machine Selection chapter of the User Man-
ual.

### 5.2 Short-Circuit Model

#### 5.2.1 IEC 60909 and VDE 102/103

The model is only considered as grounding element (when parameter usetp < 1e − 6)) e.g.
connected at neutral phase, otherwise the model is ignored.

#### 5.2.2 Complete Short-Circuit Method

Using the complete short-circuit method, the internal voltage source is initialized by a preceding
load flow calculation.

The model used for the calculating short-circuits according to the complete method is equivalent
to the model presented in Figure 2.1 (like the positive sequence model for the corresponding
phase).

#### 5.2.3 ANSI-C37 Short-Circuit

The model is only considered as grounding element (when parameter usetp < 1e − 6)) e.g.
connected at neutral phase, otherwise the model is ignored.

### 5.3 Harmonics and Frequency Sweep Analysis

#### 5.3.1 Harmonic Load Flow

Definition of harmonic voltages are not supported.

#### 5.3.2 Frequency Sweep Analysis

Please refer to Section 2.3.2 for more information.

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results like:

                                          P + ȷQ = U a · I ∗a                                (52)

and the the voltage at terminal |ua | in p.u..
<!-- p.32 -->

### 5.4 RMS-Simulation Model

Very similar as in the Load Flow calculation, the model used for the RMS simulation depends
on the connected signals. The RMS model is initialised by using the results of a load flow
calculation.

In the RMS simulation, the angle phiu is determined by the change of its derivative as:
                      
                      
                             2 · π · Fn · (f 0 − fref )   if f0 is connected
                      
                      
          d           
             (phiu) =    2 · π · F 0Hz − 2 · π · Fn · fref if F0Hz is connected               (53)
          dt          
                      
                      
                      
                                          0                if element is the reference
                      

The following input signals are available to control the voltage source via the RMS model:

    • u0 is the Voltage-Input signal in p.u.
    • U i is the Voltage-Input (Line-Earth) in kV
    • dphiu is the Voltage Angle Input in rad

When one of the input signal is connected the voltage setpoint usetp is defined as follows:
                                  Unom
                            u0 ·        · eȷ·(phiu+dphiu)  if u0 connected
                                  Unom t
                          
                          
                          
                  usetp =           √                                                         (54)
                          
                                     3
                           Ui ·          · eȷ·(phiu+dphiu) if U i connected
                          
                                  Unom t
where Unom is the nominal voltage of the voltage source and Unom t is the nominal voltage of the
connected terminal.

### 5.5 EMT-Simulation Model

In the EMT simulation, the angle phiu is determined by the change of its derivative as:
                                
                     d           2 · π · Fn · f 0 if f0 is connected
                       (phiu) =                                                               (55)
                    dt
                                   2 · π · F 0Hz   if F0Hz is connected
                                

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

For the EMT model, the following equation is valid:
                                                                 dI
                                       U = Usetp − R · I − L ·                                (56)
                                                                 dt
where:
                                        √
                                           2
                            u0 · Unom · √ · cos(phiu + dphiu)        if u0 connected
                           
                           
                                           3
                           
                           
                 Usetp =                                                                      (57)
                                             Ui                       if U i connected
                           
                           
                           
                           
                           

In the above equation Unom is the nominal voltage of the voltage source.
<!-- p.33 -->

## 6 1-Phase Voltage Source with two terminals

In the single phase voltage source with two terminals the voltage difference is controlled directly
(no impedance is present as in the ElmVac model) to the setpoint voltage:

                                                       Unom t2
                                       ubus1 − ubus2 ·
                                                       Unom t1                                (58)
                                                √              = usetp
                                                   3
where Unom is the nominal voltage of the voltage source, Unom t1 is the nominal voltage of the
connected terminal at side 1 (bus1) in kV, Unom t2 is the nominal voltage of the connected terminal
at side 2 (bus2) in kV.

### 6.1 Load Flow Model

The voltage setpoint is calculated usign the usetp input parameter as:

                                                         Unom
                                       usetp = usetp ·          · eȷ·phiu1                    (59)
                                                         Unom t
where the voltage angle is calculated as follows:

                                         phiu1 = phisetp · π/180◦                             (60)

#### 6.1.1 QDSL Interface

Please refer to Section 5.1.1.

### 6.2 Short-Circuit Model

The model does not contribute to the short-circuit when calculating according to the standards
IEC 60909 (VDE 102/103) and ANSI-C37.

#### 6.2.1 Complete Short-Circuit Method

Using the complete short-circuit method, the internal voltage source is initialized by a preceding
load flow calculation.

The model used for the calculating short-circuits according to the complete method is equivalent
to the model presented in Figure 4.1.

The voltage difference introduced by the AC voltage source with two terminals element is taken
into account when calculating according to the complete short-circuit method.

### 6.3 RMS-Simulation Model

Very similar as in the Load Flow calculation, the model used for the RMS simulation depends
on the connected signals. The RMS model is initialised by using the results of a load flow
calculation.
<!-- p.34 -->

In the RMS simulation, the angle phiu is determined by the change of its derivative as:
                      
                      
                             2 · π · Fn · (f 0 − fref )   if f0 is connected
                      
                      
          d           
             (phiu) =    2 · π · F 0Hz − 2 · π · Fn · fref if F0Hz is connected               (61)
          dt          
                      
                      
                      
                                          0                if element is the reference
                      

The following input signals are available to control the voltage source via the RMS model:

    • u0 is the Voltage-Input signal in p.u.
    • U l0 is the Voltage-Input (Line-Line) in kV
    • dphiu is the Voltage Angle Input in rad

When one of the input signal is connected the voltage setpoint usetp is defined as follows:
                                   Unom
                         
                         
                          u0 ·           · eȷ·(phiu+dphiu)  if u0 connected
                         
                                 Unom t1
                 usetp =                                                                      (62)
                                    1
                                           · eȷ·(phiu+dphiu)
                         
                          U l0 ·
                                                            if U l0 connected
                                  Unom t1
where Unom is the nominal voltage of the voltage source and Unom t1 is the nominal voltage of the
connected terminal from side 1.

### 6.4 EMT-Simulation Model

In the EMT simulation, the angle phiu is determined by the change of its derivative as:
                                
                     d           2 · π · Fn · f 0 if f0 is connected
                       (phiu) =                                                               (63)
                    dt
                                   2 · π · F 0Hz   if F0Hz is connected
                                

All the voltage and angle input signals of the EMT-simulation are initialised from the results
provided by the Load Flow calculation.

For the EMT model, the following equation is valid:
                               ubus1 · Unom t1 − ubus2 · Unom t2 √
                                              √                 · 2 = Usetp                   (64)
                                                3
where:
                          
                          
                                               U l0                  if U l0 connected
                          
                Usetp =                   √                                                   (65)
                          
                           u0 · Unom ·       2 · cos(phiu + dphiu)   if u0 connected
                          

In the above equation Unom is the nominal voltage of the voltage source.

## 7 Ideal RC Voltage Source

The ideal RC voltage source is not taken into account in load flow and short-circuit calculation
and in the RMS and EMT simulations.
<!-- p.35 -->

### 7.1 Harmonics Analysis Model

In the harmonic load flow, for all harmonic orders other than the fundamental frequency, the
model is considered to be a normal voltage source (Section 2.3). At the fundamental frequency,
the model is not considered and is therefore treated as having zero current.

The ideal RC voltage source is ignored for the frequency sweep analysis.
<!-- p.36 -->

## 8 Ward Equivalent

A Ward Equivalent element is normally created as a result of the network reduction algorithm
(depending on the settings).

### 8.1 Load Flow Model

The positive sequence model is comprised of the following elements:

    • Source with constant active and reactive power;
    • Load with constant active and reactive power;

    • Constant impedance;
    • Active power sources dependent on frequency.

The positive sequence load flow model of the Ward Equivalent is shown in Figure 8.1.

                                  Figure 8.1: Ward equivalent model

The negative and zero sequence models are identical as in Figure 2.1.

The total active power injection is calculated according to:

                  Pt = ℜ(u1 · i∗1 ) = Pgen − Pload − Pzload · |u1 |2 − (Kpf + Ksf ) · dF    (66)

where dF is the frequency deviation, u1 is the positive sequence terminal voltage and u∗1 is
the complex conjugate of the positive sequence current. The total reactive power injection is
calculated according to:

                             Qt = ℑ(u1 · i∗1 ) = Qgen − Qload − Qzload · |u1 |2             (67)

The corresponding calculation quantities (signal) for the frequency deviation can be found in the
variable selection dialogue (s : dF in in Hz).
<!-- p.37 -->

#### 8.1.1 Slack Priority

Additional information is provided in the Reference Machine Selection chapter of the User Man-
ual.

### 8.2 Short-Circuit Model

For the Short-Circuit calculation, the models described in Section 2.2 are valid. If the calculation
method uses load flow initialisation, the resulting short-circuit results may be different depending
on the load flow results.

### 8.3 RMS-Simulation Model

The RMS model is initialised by using the results of a load flow calculation. The models de-
scribed in Section 2.4 are also valid for the Ward Equivalent model.

### 8.4 EMT-Simulation Model

The EMT model is initialised by using the results of a load flow calculation. The models de-
scribed in Section 2.5 are also valid for the Ward Equivalent model.

### 8.5 Harmonics Analysis Model

In the harmonic load flow, the Ward Equivalent model is considered to be a normal voltage
source (Section 2.3). The same is valid for the frequency sweep analysis.
<!-- p.38 -->

## 9 Extended Ward Equivalent

An Extended Ward Equivalent element is normally created as a result of the network reduction
algorithm (depending on the settings).

### 9.1 Load Flow Model

The model is essentially a Ward equivalent with the addition of a voltage controller. Two cases
can be distinguished depending if the impedance Zext = Rext + ȷ Xext is defined:

    (i) If Z ext = 0 + ȷ 0:

       If the impedance is zero, the reactive power needed to hold the voltage at the given setpoint
       is calculated as a result of the equation solution. The reactive powers of the other elements
       of the extended ward equivalent are neglected. The model is shown in Figure 9.1.

                 Figure 9.1: Extended Ward equivalent model with no impedance Zext

       The amplitude of the positive sequence voltage of the busbar is controlled to the internal
       setpoint voltage uint and the internal angle is set equal to the busbar positive sequence
       voltage angle:

                                                     |u1 | = uint                               (68)
                                                    ϕuint = ϕu                                  (69)

       where uint = usetp · Unom /Unom t .
       The total active power injection is calculated according to (same as for the Ward Equiva-
       lent):

                       Pt = ℜ(u1 · i∗1 ) = Pgen − Pload − Pzload · |u1 |2 − (Kpf + Ksf ) · dF   (70)

 (ii) If Z ext ̸= 0 + ȷ 0:

       If the impedance is not zero, the voltage setpoint controls the positive sequence voltage
       magnitude before the impedance. The internal angle ϕuint is an unknown variable which is
       determined from the model equation solution for the given conditions. The model is shown
       in Figure 9.2.
<!-- p.39 -->

                              Figure 9.2: Extended Ward equivalent model

      The equations that need to be solved for the total active and reactive power are:

                  Pt = ℜ(u1 · i∗1 ) = Pgen − Pload − Pzload · |u1 |2 − (Kpf + Ksf ) · dF + Pext
                                                                                                            (71)
                  Qt = ℑ(u1 · i∗1 ) = Qgen − Qload − Qzload · |u1 |2 + Qext

      The apparent power Sext in Equation 71 is obtained as (defining uint as uint = usetp ·
      Unom /Unom t and since S = U · U ∗ · Y ∗ = |U |2 · Y ∗ ):

                          Pext + ȷ Qext = |u1 | · eȷ ϕu · uint · e−ȷ ϕuint − |u1 |2 · y ∗ext
                                                                                   
                                                                                             (72)

      where the internal angle ϕuint is an unknown variable and the admittance y ext is calculated
      as:
                                                               1
                                               y ext =
                                                         Rext    Xext                                       (73)
                                                              +ȷ 2
                                                         u21     u1

      The following additional equation needs to be solved for the active power (where Pint is set
      to 0) in order to obtaining the internal angle:
                                                                                                          
             u2int · ℜ(y ext ) = uint · |u1 | · ℜ(y ext ) · cos(ϕuint − ϕu ) − ℑ(y ext ) · sin(ϕuint − ϕu )  (74)

      The active power Pext is produced only due to the resistance Rext defined in the element
      (Pint = 0).

#### 9.1.1 Slack Priority

Additional information is provided in the Reference Machine Selection chapter of the User Man-
ual.

### 9.2 Short-Circuit Model

For the Short-Circuit calculation, the models described in Section 2.2 are valid. If the calculation
method uses load flow initialisation, the resulting short-circuit results may be different depending
on the load flow results.
<!-- p.40 -->

### 9.3 RMS-Simulation Model

The RMS model is initialised by using the results of a load flow calculation. The models de-
scribed in Section 2.4 are also valid for the Extended Ward Equivalent model.

### 9.4 EMT-Simulation Model

The EMT model is initialised by using the results of a load flow calculation. The models de-
scribed in Section 2.5 are also valid for the Extended Ward Equivalent model.

### 9.5 Harmonics Analysis Model

In the harmonic load flow, the Extended Ward Equivalent model is considered to be a normal
voltage source (Section 2.3). The same is valid for the frequency sweep analysis.
<!-- p.41 -->

## A Signal Definitions

### A.1 Internal Signals

                Parameter      Unit     I/O    Description                    Symbol
                u0             p.u.     IN     Voltage-Input                  u0
                Ul0            kV       IN     Voltage-Input (Line-Line)      U l0
                UA             kV       IN     Voltage, Magnitude, Phase a    U A
                UB             kV       IN     Voltage, Magnitude, Phase b    U B
                UC             kV       IN     Voltage, Magnitude, Phase c    U C
                phiu B         deg      IN     Voltage, Angle, Phase b        phiuB
                phiu C         deg      IN     Voltage, Angle, Phase c        phiuC
                dphiu          rad      IN     Voltage Angle Input            dphiu
                uctrl          p.u.     IN     Voltage Input                  uctrl
                phictrl        rad      IN     Phase Input                    phictrl
                dF             Hz       IN     Frequency Deviation            dF

                                Table A.1: Internal signals (Load Flow)

                Parameter      Unit     I/O    Description                    Symbol
                u0             p.u.     IN     Voltage-Input                  u0
                Ul0            kV       IN     Voltage-Input (Line-Line)      U l0
                UA             kV       IN     Voltage, Magnitude, Phase a    U A
                UB             kV       IN     Voltage, Magnitude, Phase b    U B
                UC             kV       IN     Voltage, Magnitude, Phase c    U C
                phiu B         deg      IN     Voltage, Angle, Phase b        phiuB
                phiu C         deg      IN     Voltage, Angle, Phase c        phiuC
                dphiu          rad      IN     Voltage Angle Input            dphiu

                              Table A.2: Internal signals (Short-Circuit)

             Parameter       Unit      I/O      Description                    Symbol
             u0              p.u.      IN       Voltage-Input                  u0
             Ul0             kV        IN       Voltage-Input (Line-Line)      U l0
             f0              p.u.      IN       Frequency-Input                f0
             F0Hz            Hz        IN       Frequency-Input                F 0Hz
             UA              kV        IN       Voltage, Magnitude, Phase a    U A
             UB              kV        IN       Voltage, Magnitude, Phase b    U B
             UC              kV        IN       Voltage, Magnitude, Phase c    U C
             phiu B          deg       IN       Voltage, Angle, Phase b        phiuB
             phiu C          deg       IN       Voltage, Angle, Phase c        phiuC
             dphiu           rad       IN       Additional Angle               dphiu
             phiu            rad       STATE    Voltage Angle                  phiu
             fref            p.u.      IN       Reference Frequency            f ref
             xspeed          p.u.      OUT      Frequency

                            Table A.3: Internal signals (RMS-Simulation)
