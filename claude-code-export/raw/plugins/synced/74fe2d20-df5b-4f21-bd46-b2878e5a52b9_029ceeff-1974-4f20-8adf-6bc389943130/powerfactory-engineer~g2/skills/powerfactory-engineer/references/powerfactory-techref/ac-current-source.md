# PowerFactory 2025 Technical Reference: AC Current Source (ElmIac, ElmIacbi)

Source: `TechRef_AC_CurrentSource.pdf`, DIgSILENT PowerFactory 2025, 21 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Load Flow Analysis (p.6)
  - 2.1 QDSL Interface (p.7)
- 3 Short-Circuit Analysis (p.8)
- 4 Harmonics and Frequency Sweep Analysis (p.9)
  - 4.1 Harmonic Load Flow (p.9)
    - 4.1.1 Harmonic Sources (TypHmccur) (p.9)
    - 4.1.2 Operational Dependent Harmonic Sources (TypHmcopcur) (p.9)
  - 4.2 Frequency Sweep Analysis (p.9)
    - 4.2.1 Spectral Density of the Current Magnitude/Angle (p.10)
  - 4.3 Frequency Dependencies (p.10)
    - 4.3.1 Operational Dependent Frequency Characteristic (p.11)
- 5 Dynamic Simulation (p.13)
  - 5.1 RMS Simulation (p.13)
    - 5.1.1 Input signal i0 or I0 is connected (p.13)
    - 5.1.2 Input signals I_A, I_B and I_C are connected (p.14)
    - 5.1.3 No signals connected (p.14)
    - 5.1.4 Initialisation and control (p.15)
  - 5.2 EMT Simulation (p.15)
    - 5.2.1 Input signal i0 or I0 is connected (p.15)
    - 5.2.2 Input signals I_A, I_B and I_C are connected (p.16)
    - 5.2.3 No signals connected (p.16)
    - 5.2.4 Initialisation (p.16)
  - 5.3 Input/Output signals definition (p.17)
- A Signal Definitions (p.19)

---
<!-- p.5 -->

## 1 General Description

This document describes the AC current Source ElmIac and the AC current Source with two
terminals ElmIacbi.

The AC Current Source model can be used to represent a current injection in the system. It
should be connected to three phase AC terminals, as it does not support two phase and single
phase systems. The current source can be used for balanced and unbalanced calculations and
can be useful for:

    • Wind turbine modelling

    • HVDC system modelling
    • Photovoltaic modelling
    • Injection of harmonic currents in the system

    • General circuit analysis
<!-- p.6 -->

## 2 Load Flow Analysis

Figure 2.1 shows the positive, negative and zero sequence circuit diagram of the AC current
source.

                           Figure 2.1: AC current source sequence models

Figure 2.2 shows the positive, negative and zero sequence circuit diagram of the AC current
source with two terminals.

                   Figure 2.2: Two terminal AC current source sequence models

In contrast with the AC voltage source where it is possible to define negative and zero sequence
voltages, in the AC current source the current injection can be controlled only in the positive
sequence (for both balanced and unbalanced models). For the negative and zero sequence
currents, the internal admittances in the negative and zero sequence are considered.

The positive sequence equation is defined with an apparent power equation instead of a current
equation (due to numerical stability) as:
                                   √                                   ∗
                            S 1 = 3 · U 1 · (I 1 − (G1 + ȷB1 ) · U 1 )                     (1)
                                 S 1 = S 1setp                                               (2)

where the setpoint apparent power is:
                            √
                   S 1setp = 3 · isetp · Ir · |U 1 | · (cos(phiui) + ȷ sin(phiui))           (3)

In terms of the positive sequence current, equation (2) is equivalent to:

                                       I 1 = I 1setp + (G1 + ȷB1 ) · U 1                     (4)

where the setpoint current is:
                                                  |U 1 |
                         I 1setp = isetp · Ir ·          · (cos(phiui) + ȷ sin(phiui))       (5)
                                                   U ∗1
<!-- p.7 -->

The angle phiui is defined through the power factor cosini as:
                           
                               arccos(cosini) if power factor is inductive
                  phiui =                                                                       (6)
                              − arccos(cosini) if power factor is capacitive

The negative and zero sequence equations for the unbalanced calculation are defined for the
two terminal AC current source or in case when the negative and zero sequence current set-
points are zero also for the AC current source model as:

                                         I 0 = U 0 · G0 + ȷ U 0 · B0                            (7)

                                         I 2 = U 2 · G2 + ȷ U 2 · B2                            (8)

In the above equations, U 1 , U 2 and U 0 are the sequence voltages of the connected terminal
and isetp, Ir , G1 , B1 , G2 , B2 , G0 and B0 are the input parameters.

The current setpoint isetp can be defined as a negative value to generate/inject power.

For the two terminal AC current source, the equations are similar where same equations are
valid where the sequence voltages are replaced by the difference in voltage between the two
terminals ∆U 1 = U 1,bus1 − U 1,bus2 and the corresponding ∆U 0 and ∆U 2 . The angle between
voltage and current phiui is based on the voltage and current of connection bus1.

In case if the negative and zero sequence current setpoints are not zero, the following equations
are used for the unbalanced load flow calculation:

                                       I 2 = I 2setp + (G2 + ȷB2 ) · U 2                        (9)
                                       I 0 = I 0setp + (G0 + ȷB0 ) · U 0                      (10)

where the current setpoints (I 2setp and I 0setp ) are:

                         I 2setp = isetp2 · Ir · (cos(phisetp2) + ȷ sin(phisetp2))            (11)
                         I 0setp = isetp0 · Ir · (cos(phisetp0) + ȷ sin(phisetp0))            (12)

### 2.1 QDSL Interface

The following input signals are available to control the current source via QDSL model:

    • i0 is the Current Input in p.u.
    • phiui is the Angle-Input (u,i) in rad

If the signal i0 is connected the current setpoint isetp is replaced by the input signal (see equa-
tion (3)).
<!-- p.8 -->

## 3 Short-Circuit Analysis

For VDE/IEC and ANSI short-circuit calculation there is no defined short-circuit contribution for
AC current sources.

In the Complete Short-Circuit Method data of the internal conductance and susceptance for
positive, negative and zero sequence are needed. The ElmIac and ElmIacbi behave as a
constant current source for symmetrical faults. For unsymmetrical faults, they behave as a
constant current source in the positive sequence network and as a constant admittance in the
negative and zero sequence networks.
<!-- p.9 -->

## 4 Harmonics and Frequency Sweep Analysis

### 4.1 Harmonic Load Flow

The AC current source can be used to define harmonic current injections into the network. To
define the harmonics it is possible to select a spectrum which contains the harmonic currents.

For more information regarding how to define a spectrum refer to User’s Manual “Definition of
Harmonic Injections”.

The harmonic currents can be defined via selection of a Harmonic Sources (TypHmccur or
Op.-dependent Harmonic Sources (TypHmcopcur ).

#### 4.1.1 Harmonic Sources (TypHmccur)

The type of the harmonic sources can be configures as follow:

    • Balanced, Phase Correct
    • Unbalanced, Phase Correct
    • IEC 61000
    • Unbalanced 012, Phase Correct

For Unbalanced, Phase Correct, the phase quantities are internally transformed to 012-sequence
quantities.

#### 4.1.2 Operational Dependent Harmonic Sources (TypHmcopcur)

If an operational dependent harmonic voltages (TypHmcopcur ), the internal harmonic currents
are in addition depending on the load flow results (operating points e.g. positive sequence
active, reactive power and positive sequence voltage at the connected node).

In case of a AC current source with two terminals the active, reactive power of ’Terminal i’ is
used (like ’m:P:bus1’, ’m:Q:bus1’) and the positive sequence voltage difference in p.u. (based
on nominal voltage of ’terminal i’) between the two nodes.

A Trilinear interpolation is used to interpolate the defined harmonic currents depending on the
operation points. An equivalent harmonic currents characteristic is then used during the har-
monic load flow calculation.

### 4.2 Frequency Sweep Analysis

In the frequency sweep calculation the internal current of the current source is set to 0 A and 0
deg (open-circuit).

For the internal conductances and susceptances a frequency dependent characteristic can be
selected, see detailed description in section 4.3.

Further information are also described in the User’s Manual chapter Harmonic Analysis, section
Frequency Dependent Parameters, and Chapter Parameter Characteristics.
<!-- p.10 -->

#### 4.2.1 Spectral Density of the Current Magnitude/Angle

The parameter Spectral Density of the Current Magnitude/Angle (didf, dϕdf in p.u./Hz, deg/Hz)
and the corresponding frequency dependent characteristic allows for the definition of an internal
current according to equations (13) and (14).

                                         ii (ωh ) = didf · ichar (ωh )                      (13)

                                   ϕIi (ωh ) = dϕdf · ϕI,char (ωh ) − ∆ϕIi                  (14)

where:

                                            ∆ϕIi = ϕIi − ϕIref                              (15)

didf and dϕdf are constant input parameters used to scale the frequency characteristics ichar
and ϕI,char in (13). The characteristics can be either polynomial (using the PowerFactory
ChaPol object) or a vectorial characteristic (using the ChaVec object) with a frequency scale
(using the TriFreq object). The angle ∆ϕIi accounts for the angle deviation between the current
and the system reference voltage angle.

A common application is the analysis of the transfer function of a part of the system or the
propagation of a current impulse in frequency domain. To do this, the amplitude and phase of
the spectrum current can be defined and using the frequency sweep function, the voltage at the
remote end can be calculated.

### 4.3 Frequency Dependencies

For the internal conductances and susceptances a frequency dependent characteristics can
be defined, see at ‘Harmonics/Power Quality’ page and ’Frequency Dependencies’ tab of the
current source element.

The conductances and susceptances are then accordingly dependent on the frequency changed
as follows:

    • relative:

                                         G1 (f ) = G1(fn ) · f charG1(f )
                                         B1 (f ) = B1(fn ) · f charB1(f )

                                         G2 (f ) = G2(fn ) · f charG2(f )
                                         B2 (f ) = B2(fn ) · f charB2(f )

                                         G0 (f ) = G0(fn ) · f charG0(f )
                                         B0 (f ) = B0(fn ) · f charB0(f )
<!-- p.11 -->

    • relative %:
                                       G1 (f ) = G1(fn ) · f charG1(f )/100
                                       B1 (f ) = B1(fn ) · f charB1(f )/100

                                       G2 (f ) = G2(fn ) · f charG2(f )/100
                                       B2 (f ) = B2(fn ) · f charB2(f )/100

                                       G0 (f ) = G0(fn ) · f charG0(f )/100
                                       B0 (f ) = B0(fn ) · f charB0(f )/100

    • absolute:
                                          G1 (f ) = f charG1(f ) inS
                                          B1 (f ) = f charB1(f ) inS

                                          G2 (f ) = f charG2(f ) inS
                                          B2 (f ) = f charB2(f ) inS

                                          G0 (f ) = f charG0(f ) inS
                                          B0 (f ) = f charB0(f )

        Note: The characteristic values must always be specified in S, even if the unit has been
            changed to mS in the dialogue.

Several types of characteristics can be applied to the conductances and susceptances:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)
    • Matrix Characteristic (ChaMat)
    • Operational Dependent Frequency Characteristic (ChaOpfreq)

#### 4.3.1 Operational Dependent Frequency Characteristic

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results or for the frequency sweep calculation
without load flow initialisation on the corresponding entered operation points:

    • Active power, parameter P1hrm
    • Reactive power, parameter Q1hrm
    • Positive sequence voltage, parameter u1hrm

When the calculation is initialised from load flow the positive sequence active, reactive power
and voltage are used for the operational points.

In case of a AC current source with two terminals the active, reactive power of terminal i is used
(like ’m:P:bus1’, ’m:Q:bus1’) and the positive sequence voltage difference in p.u. (based on
nominal voltage of terminal i) between the two nodes.
<!-- p.12 -->

The corresponding characteristic value is evaluated, by using a Trilinear interpolation of the
characteristics and corresponding actual frequency f in Hz.
<!-- p.13 -->

## 5 Dynamic Simulation

For dynamic simulation, two different models can be distinguished depending on the connected
input signals.

The models are described in the following subsections. For balanced RMS simulation only the
positive sequence equations are used.

The capacitances used in the RMS and EMT model are obtained by dividing the input suscep-
tances by 2 · π · Fnom where Fnom is the nominal system frequency in Hz.

### 5.1 RMS Simulation

In the RMS simulation, depending on the connected input signals, there are two ways to control
the current amplitude, angle and frequency of the current source.

The angle phii is used in both models and its derivative changes if there is a frequency change:
             
             
                         2 · π · Fn · (f 0 − fref )   if input signal f0 is connected
             
             
  d (phii)   
           =      2 · π · F 0Hz − 2 · π · F nom · fref if input signal F0Hz is connected    (16)
     dt      
             
             
             
                                       0               if it is the reference element
             

where f 0 and F 0Hz are input signals and F nom is the nominal frequency in Hz. Note that the
signal fref is automatically connected to the reference machine.

For the two terminal current source, similar as in the load flow calculation, the sequence voltages
need to be replaced by the difference of the sequence voltages at the two terminals: U 1 = ∆U 1 ,
U 2 = ∆U 2 and U 0 = ∆U 0 .

#### 5.1.1 Input signal i0 or I0 is connected

The positive sequence current setpoint is calculated depending which of the input signals is
connected:
                        
                         i0 · Ir · ei·(phii+dphii) if input signal i0 is connected
              I 1setp =                                                                (17)
                            I0 · ei·(phii+dphii)    if input signal I0 is connected
                        

where Ir is the rated current of the current source and dphii is current angle input signal.

The positive sequence current behind the internal admittance is controlled, the resulting current
depends on the admittance value and on the voltage the element is connected to. The main
equations that need to be satisfied, are:

                               I 1 = I 1setp + (G1 + ȷ 2 · π · Fnom · C1 ) · U 1
                               I 2 = I 2setp + (G2 + ȷ 2 · π · Fnom · C2 ) · U 2               (18)
                               I 0 = I 0setp + (G0 + ȷ 2 · π · Fnom · C0 ) · U 0

Only positive sequence current can be controlled. I 2setp and I 0setp are constant and initialised
from the unbalanced load flow model or zero then simulation is initialised with an balanced load
flow.
<!-- p.14 -->

#### 5.1.2 Input signals I_A, I_B and I_C are connected

This model can be used to independently control magnitude and phase of the A, B and C current
components.

If the input signals I A, I B and I C are connected, the complex currents I A , I B and I C are
calculated as follows:

                                             I A = I A · ei·phiA
                                             I B = I B · ei·phiB                               (19)
                                                            i·phiC
                                             IC = I C · e

The angle for phase A (phiA ) can be configured with the input signal dphii (in rad) as:

                                            phiA = phii + dphii                                (20)

For the angles of phases B and C, two additional signals are available. The angles are relative
to the angle of phase A:
                                                               π
                                       phiB = phiA + phii B ·
                                                              180◦                             (21)
                                                               π
                                       phiC = phiA + phii C ·
                                                              180◦

If the two angle signals phii B and phii C (in deg) are not connected, PowerFactory uses a
120◦ shift to calculate the two angles in case of the simulation is initialised with a balanced load
flow:
                                                              π
                                        phiB = phiA − 120◦ ·
                                                             180◦                              (22)
                                                              π
                                        phiC = phiA + 120◦ ·
                                                             180◦

When the simulation is initialised with an unbalanced load flow the two angles signals are cor-
respondingly initialised with the load flow current angles:

                                       phiB = phiiB,ldf − phiiA,ldf
                                                                                               (23)
                                       phiC = phiiC,ldf − phiiA,ldf

The setpoint currents I 1setp , I 2setp and I 0setp are obtained from the complex currents I A , I B
and I C by using the symmetrical component transformation. The resulting currents are:

                               I 1 = I 1setp + (G1 + ȷ 2 · π · Fnom · C1 ) · U 1
                               I 2 = I 2setp + (G2 + ȷ 2 · π · Fnom · C2 ) · U 2               (24)
                               I 0 = I 0setp + (G0 + ȷ 2 · π · Fnom · C0 ) · U 0

#### 5.1.3 No signals connected

If no input signals are connected, the model is equivalent to the model described in Section
5.1.1 using the input signal I0. This is possible since all input signals (also I0) of the RMS
simulation are initialised from the results provided by the Load Flow calculation.
<!-- p.15 -->

#### 5.1.4 Initialisation and control

The state variable phii is initialised to the value of the initial angle of bus voltage b : phiini (basic
data parameter available for the connected terminal).

The additional angle dphii is initialised as the difference between the angle of the setpoint
current I 1setp (Equation 18) and phii.

Only positive sequence current can be controlled. I 2setp and I 0setp are constant and initialised
from the unbalanced load flow model or zero then simulation is initialised with an balanced load
flow.

The angle difference can be controlled using the input signal dphii. If a specific value ϕset is
desired, then dphii = ϕset − phii, where phii changes only if the frequency at the connection
terminal changes.

### 5.2 EMT Simulation

Very similar as in the RMS simulation, the EMT model being used depends on the connected
signals and there are two ways to control the current amplitude, angle and frequency of the
current source.

The two available EMT models transform the phase voltages available from the EMT simulation
to αβγ components.

The angle phii (state variable) is used in both of the models and its derivative is changed if there
is a frequency change:
                           
                              2 · π · Fn · f 0   if input signal f0 is connected
               d (phii) 
                        =                                                                       (25)
                  dt
                               2 · π · F 0Hz     if input signal F0Hz is connected
                           

where f 0 and F 0Hz are input signals and Fn is the nominal frequency in Hz.

For two terminal current source, the voltages and voltage derivatives need to be replaced by the
difference of the voltages and voltage derivatives at the two terminals.

#### 5.2.1 Input signal i0 or I0 is connected

The α and β setpoint currents are calculated depending which of the input signals is connected:
                         
                          i0 · Ir · ej·(phii+dphii) if input signal i0 connected
              I αβsetp =                                                                   (26)
                             I0 · ej·(phii+dphii)    if input signal I0 connected
                         

where Ir is the rated current of the current source and dphii is additional current angle input
signal.

For the EMT model, the following equations are valid:

                                                                 d U αβ
                              I αβ = I αβsetp + G1 · U αβ + C1 ·        + I ∗2
                                                                   dt                               (27)
                                                              d Uγ
                                Iγ = I 0setp + G0 · Uγ + C0 ·
                                                               dt
<!-- p.16 -->

where U αβ = Uα + ȷ · Uβ and Uγ are the αβγ components of the terminal voltage.

The negative sequence current I2 is rotated by angle phii (state variable, see equation(25)).

                                          I 2 = Iini2 · ej·(phii+phiini2)                           (28)

Iini2 and phiini2 are constant and initialised from the load flow model, see equation (33).

The zero sequence current setpoint I 0setp is also rotated by the angle phii.

                                        I 0setp = Iini0 · ej·(phii+phiini0)                         (29)

Iini0 and phiini0 are constant and initialised from the load flow model, see equation (35).

#### 5.2.2 Input signals I_A, I_B and I_C are connected

For calculating the setpoints, the input signals I A, I B and I C are internally first transformed
to αβ values I inputαβ . The setpoints are then obtained as:
                                                         √
                                   I αβsetp = I inputαβ / 2
                                                                    √                               (30)
                                       Iγsetp = (I A + I B + I C)/3/ 2

The resulting currents for the current source are:
                                                                  d U αβ
                                 I αβ = I αβsetp + G1 · U αβ + C1 ·
                                                                    dt                              (31)
                                                               d Uγ
                                  Iγ = Iγsetp + G0 · Uγ + C0 ·
                                                                dt

#### 5.2.3 No signals connected

If no input signals are connected, the model is equivalent to the model described in Section
5.2.2. This is possible since all input signals of the EMT simulation are initialised from the
results provided by the Load Flow calculation.

#### 5.2.4 Initialisation

The state variable phii is initialised to the value of the initial angle of bus voltage b : phiini (basic
data parameter available for the connected terminal).

The additional angle dphii is initialised as the difference between the angle of the setpoint
current I 1setp (Equation 18) and phii.

The negative sequence quantity is initialised as follow:

                            I ini2 = I 2,ldf − (G2 + ȷ 2 · π · Fnom · C2 ) · U 2,ldf                (32)

then
                                            Iini2 = |I ini2 |
                                                                                                    (33)
                                         phiini2 = ang(I ini2 ) − phii
<!-- p.17 -->

and correspondingly the zero sequence current:

                            I ini0 = I 0,ldf − (G0 + ȷ 2 · π · Fnom · C0 ) · U 0,ldf       (34)

then
                                           Iini0 = |I ini0 |
                                                                                           (35)
                                       phiini0 = ang(I ini0 ) − phii

### 5.3 Input/Output signals definition

The use of input and output signals from the dynamic model shown in Figure 5.1 could be used
to control the current injection into a system. This is useful to model a current impulse source
or to define a lightning current standard model.

                              i0
                              I0
                              f0
                              F0Hz
                              I_A
                              I_B                 RMS
                                                Simulation          xspeed
                              I_C
                              phii_B
                              phii_C
                              dphii
                              fref

           Figure 5.1: Input/Output Definition of AC Current Source (RMS-Simulation)
                          i0
With the help of a composite model and using a Fourier source ElmFsrc harmonic currents
can be injected during an I0
                          EMT simulation. For more information please refer to Fourier Source
Technical Reference.      f0
                              F0Hz
                                                  EMT
                              I_A               Simulation
                              I_B
                              I_C
                              dphii
<!-- p.18 -->

                              i0
                              I0
                              f0
                              F0Hz
                              I_A
                              I_B          RMS
                                         Simulation     xspeed
                              I_C
                              phii_B
                              phii_C
                              dphii
                              fref

                              i0
                              I0
                              f0
                              F0Hz
                                           EMT
                              I_A        Simulation
                              I_B
                              I_C
                              dphii

            Figure 5.2: Input/Output Definition of AC Current Source (EMT-Simulation)
<!-- p.19 -->

## A Signal Definitions

                                       Table A.1: Input/Output signals

                  Name        Description                  Unit   Type   Model
                  i0          Current-Input                p.u.   IN     RMS, EMT
                  I0          Current-Input                kA     IN     RMS, EMT
                  f0          Frequency-Input              p.u.   IN     RMS, EMT
                  F0Hz        Frequency-Input              Hz     IN     RMS, EMT
                  IA          Current, Magnitude           kA     IN     RMS, EMT
                  IB          Current, Magnitude           kA     IN     RMS, EMT
                  IC          Current, Magnitude           kA     IN     RMS, EMT
                  phii B      Current, Angle, Phase b      deg    IN     RMS
                  phii C      Current, Angle, Phase c      deg    IN     RMS
                  dphii       Additional Angle             rad    IN     RMS, EMT
                  fref        Reference Frequency          p.u.   IN     RMS
                  xspeed      Frequency                    p.u.   OUT    RMS
