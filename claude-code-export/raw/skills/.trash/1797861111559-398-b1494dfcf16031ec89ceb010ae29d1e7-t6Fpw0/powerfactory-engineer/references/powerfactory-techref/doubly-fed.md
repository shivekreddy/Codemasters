# PowerFactory 2025 Technical Reference: Doubly-Fed Induction Machine (ElmAsmsc, TypAsmo)

Source: `TechRef_DoublyFed.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow Analysis (p.6)
  - 2.1 DFIG (p.6)
  - 2.2 DFIG with integrated rotor-side PWM (p.6)
- 3 Short-Circuit Calculation (p.8)
- 4 Harmonics (p.9)
- 5 Stability/Electromagnetic Transients (RMS/EMT Simulation) (p.10)
  - 5.1 General (p.10)
  - 5.2 DFIG (p.11)
    - 5.2.1 Rotor protection (p.11)
  - 5.3 DFIG with integrated rotor-side PWM (p.11)
    - 5.3.1 Rotor Protection (p.12)
- 6 Input/Output Definitions of Dynamic Models (p.13)

---
<!-- p.4 -->

## 1 General Description

The doubly-fed induction generator (DFIG) is a rotor-voltage controlled, slip-ring induction ma-
chine. The PWM converter connected to the slip-rings controls the rotor voltage in magnitude
and phase angle, why active and reactive power output of the DFIG can be controlled.

There are two different models in PowerFactory, one is without and the other one with integrated
PWM converter. The doubly-fed induction machine model without an integrated rotor-side con-
verter is a model with two AC terminals and is shown in Figure 1.1. The doubly-fed induction
machine model with an integrated rotor-side converter is a model with AC and a DC terminal
and is shown in Figure 1.2.

                         Figure 1.1: Equivalent Circuit of the DFIG Model

             Figure 1.2: Equivalent Circuit of the DFIG model with integrated PWM

The rotor-side converter according to Figure 1.3 is modelled by a fundamental frequency ap-
proach. The AC- and the DC-voltages are related to each other by the modulation index P m.
It is assumed that the modulation corresponds to a sinusoidal pulse-width modulation (PWM).
The PWM converter model is lossless and the active power flowing through the rotor is equal to
the active power through the converter.

                              Figure 1.3: Rotor-Side PWM-Converter

If relevant, switching losses can be considered as no-load losses by an equivalent resistance
connected between the DC-node and ground. The detailed PWM-converter model (ElmVsc-
mono) of PowerFactory integrates no-load losses and it is recommended to consider all switch-
ing losses in the grid-side converter model.

The winding ratio between stator and rotor is directly calculated from the open-loop rotor voltage
without considering the voltage drop across the leakage reactance due to no-load currents.
<!-- p.5 -->

If the winding ratio and the actually measured nominal rotor voltage are available, the input
parameter U rot (Rated Slip Ring Voltage) should be calculated from the winding ratio.

The induction machine model is identical to the standard induction machine model of Power-
Factory, including a very detailed approximation of the rotor impedance z rot with up to three R-L
ladder circuits. For more information on the rotor side model, please refer to the asynchronous
machine technical reference document.

All resistances and reactances of the model need to be entered for slip = 0 in p.u. values.
Additionally, all rotor resistances and reactances need to be referred to the stator side. If the
rotor impedance referred to the stator is in absolute value, the base impedance for converting
to p.u. values is Zb = ugn2 /sgn where ugn is the nominal voltage of the machine and sgn is the
nominal apparent power.
<!-- p.6 -->

## 2 Load Flow Analysis

The rated voltage of the stator side is taken from the asynchronous machine type parameter
ugn and the rated rotor voltage from the input parameter U rot/1000 (Rated Slip Ring Voltage).

The slip of the machine (slip) is defined as an input signal and therefore can be used to imple-
ment slip-dependent characteristics (for example a power-slip characteristic) by using a QDSL
model. If the input signal is not connected, it is set to the element parameter slipset (Load Flow
page) depending if the machine is defined as a generator or a motor:
                                   
                                    slipset        in % for generators
                            slip =                                                              (1)
                                      −slipset      in % for motors
                                   

Note: For a generator operating at over-synchronous speed, slipset is entered as positive.

### 2.1 DFIG

The DFIG model without integrated PWM requires the input of the steady state slip slipset for
load flow calculations. The control of the active and reactive power is done using an external
PWM. Therefore, load flow equations for the element are simple:
                                              uR − um · slip/100
                                         iR =
                                                    z rot
                                                                                                (2)
                                              um
                                    iS + iR =
                                              ȷxm
where:
    • uS and iS are stator voltage and current;
    • uR and iR are rotor voltage and current;
    • um = uS − (rstr + ȷ xstr ) · iS and xm are magnetising voltage and magnetising reactance;
    • rstr and xstr are stator resistance and reactance;
    • z rot is rotor impedance;

### 2.2 DFIG with integrated rotor-side PWM

For load flow analysis, active and reactive power and steady state slip need to be specified.
All other variables, including the corresponding modulation index are calculated during the load
flow iterations.

The active and reactive power inputs define the stator active and reactive power and not the
total power of the doubly-fed induction machine. For many applications, it is useful to specify
the power at a different point, e.g. at the HV-side of a three-winding transformer fed by a DFIG.

The following are the load flow equations from which also the voltage source voltage uac =
usr + ȷ usi is determined:
                                         usr + ȷ usi − um · slip/100
                                     iR =
                                                     z rot
                                         um                                                     (3)
                               iS + iR =
                                         ȷxm
                                   pR = udc · idc
<!-- p.7 -->

where:
   • udc and idc are stator voltage and current;
    • pR is the active power of the rotor.

The pulse-width modulation indexes are calculated as:
                                         √
                                      2 · 2 usr U rot/1000
                              P mr = √ ·          ·
                                         3    udc     udc nom
                                         √                           (4)
                                      2 · 2 usi U rot/1000
                              P mi = √ ·          ·
                                         3    udc    udc nom

where udc nom is the nominal voltage of the connected DC terminal.
<!-- p.8 -->

## 3 Short-Circuit Calculation

The short-circuit model for doubly-fed induction generators is identical to the short-circuit model
of the standard asynchronous machine with the Doubly Fed Induction Machine option set.
Please refer to the Technical Reference of the asynchronous machine (ElmAsm) for more de-
tails.

Note: Short-circuit contributions will be provided by the stator-side connection. The connection
     to the rotor side is neglected.
<!-- p.9 -->

## 4 Harmonics

For harmonic analysis, the doubly-fed induction machine model is based on the subtransient
model and is the same as the standard asynchronous machine model with DFIG option se-
lected. For more details please refer to the asynchronous machine technical reference docu-
ment.
<!-- p.10 -->

## 5 Stability/Electromagnetic Transients (RMS/EMT Simulation)

### 5.1 General

The common properties of the DFIG and the DFIG with integrated PWM models are described
here. In the following subsections, the characteristics that are valid for the separate models will
be given.

The DFIG machine model is very similar to the model used for the asynchronous machine part
when the DFIG option is used (without the simplified power converter). The differences com-
pared to the standard asynchronous machine model will be presented here for better compari-
son and readability. More information on the standard asynchronous machine with and without
the DFIG option can be found in the asynchronous machine technical reference document.

Considering the rotor voltage of the rotor side terminal (voltage source) uac = usr + ȷusi , the
following rotor voltage equation is obtained:
                                              1 dΨR     ωref − ωR
                           uac = rR · iR +      ·    +j           · ΨR                           (5)
                                             ωn   dt        ωn

If the option Effect of frequency variation (available on the Advanced tab of the RMS-Simulation
page of the TypAsmo edit dialog) is disabled, it is assumed that the frequency changes are small
and don’t have a big effect on the stator voltage (the frequency is kept constant ωref = ωn . Else,
the effect of frequency variation on the stator voltage is taken into account.

The variables of the machine (currents, voltages,...) are expressed in a synchronous reference
frame rotating with the global system reference (usually fixed to the rotor of the reference ma-
chine). The variables can be expressed in the rotor reference frame by shifting them using the
rotating angle phim (as in Equation 9) . This angle is initialised to zero, and its rotation depends
on the speed of the machine i.e. its derivative is initialised and calculated as:
                     d phim
                            = 2 · π · fnom · (speed − fref )                                     (6)
                        dt
where:
    • fref is the speed (frequency) of the reference machine;
    • fnom is the nominal frequency.

The variables are shifted to this reference frame by multiplying them with the transformation
e−ȷ·phim .

The output signals ird and irq are calculated using the internal rotor currents iR as:
                                      ird + ȷ irq = iR · e−ȷ·phim                                (7)
The calculation quantities urd and urq are similarly calculated as:
                                urd + ȷ urq = (usr + ȷ usi) · e−ȷ·phim                           (8)

The phase currents and voltages ira, irb, irc, ura, urb and urc are calculated from ird, irq, urd
and urq using the inverse Clarke transformation.

The DFIG model does not support neutral connections for both RMS and EMT simulations. The
zero sequence equations remain the same. For the unbalanced RMS simulation, the nega-
tive sequence impedance z 2 is slip dependent and calculated same as for the asynchronous
machine (with slip of 2 − slip).
<!-- p.11 -->

### 5.2 DFIG

The configuration of the doubly fed induction machine without integrated PWM is shown in
Figure 5.1.

                  Figure 5.1: Configuration of the DFIG without integrated PWM

For this model an additional equation needs to be satisfied for the rotor-side current:
                                          irot = iR · e−ȷ·phim                                 (9)
where iR is the internal model rotor current and irot is the rotor-side current expressed in the
rotor reference frame available from the simulation (m : i1r : bus2 and m : i1i : bus2).

The voltages of rotor-side connected terminal are also expressed in the rotor reference frame
(m : u1r : bus2 and m : u1i : bus2).

In this model, the Rated Slip Ring Voltage is required only for calculating the parameters Ird
and Irq (in A).

#### 5.2.1 Rotor protection

For limiting the rotor current and for influencing the speed-torque characteristic of the machine,
the rotor additional resistance and reactance can be included. These can be inserted by chang-
ing the values of the input parameter rradd and calculation parameter xradd using Parameter-
Events.

### 5.3 DFIG with integrated rotor-side PWM

                   Figure 5.2: Configuration of the DFIG with integrated PWM

The converter is controlled by the pulse width modulation factors P md and P mq (input signals)
in the rotor reference frame . It is therefore necessary to convert the d-q output of a controller
(usually expressed in a stator reference frame) to the rotor reference frame of the machine.
<!-- p.12 -->

Internally first the modulation factors in the synchronous frame are being calculated:

                              P mr + ȷ P mi = (P md + ȷ P mq) · eȷ·phim                      (10)

The rotor voltage of the machine is then controlled using the modulation factors as:
                                       √
                                         3           u ·u
                              usr =     √ · P mr · dc dc nom
                                      2· 2            U rot/1000
                                       √                                                     (11)
                                         3          u ·u
                               usi =    √ · P mi · dc dc nom
                                      2· 2           U rot/1000

where udc nom is the nominal voltage of the connected DC terminal. The same can be written in
the rotor reference frame as :
                                       √
                                         3          u ·u
                               urd =     √ · P md · dc dc nom
                                     2· 2            U rot/1000
                                       √                                                 (12)
                                         3          udc · udc nom
                               uri =     √ · P mq ·
                                     2· 2            U rot/1000

#### 5.3.1 Rotor Protection

For protecting the rotor side PWM-converter against high rotor currents, the converter can be
bypassed during fault conditions. The crowbar activation can be simulated by using Parameter-
Events on set bypass and reset bypass. When the bypass is set, the converter is bypassed (the
voltages usr and usi are set to zero) and a series impedance consisting of the input parameters
rcrow and xcrow is inserted in the rotor.

For limiting the rotor current and for influencing the speed-torque characteristic of the machine,
an additional resistance and reactance can be included in the rotor circuit. These can be in-
serted by changing the values of the input parameter rradd and calculation parameter xradd
using Parameter-Events.

Additional protection, e.g. protection against under- or over-voltage can be implemented using
standard PowerFactory relay models.
<!-- p.13 -->

## 6 Input/Output Definitions of Dynamic Models

The following per-unit systems are used:

-Rated Apparent Power, Rated Voltage:

                                                            Vr2
                                           Sr ; Vr ; Zb =           (13)
                                                            Sr

-Rated (Electrical) Active Power:

                                          Per = Sr · cos(ϕr )       (14)

-Rated Mechanical Power:

                                            Pmr = Per · ηr          (15)

where ηr is the motor rated efficiency.

-Rated Mechanical Torque:
                                             Pmr       Pmr
                                    Mmr =        = ωn               (16)
                                             ωmr      · (1 − sn )
                                                   pz

where sn is the nominal slip;
      ωn is the nominal electrical angular velocity in rad/s;
      pz is the number of pole-pairs.
<!-- p.14 -->

                   Table 6.1: DFIG - dynamic model signals and state variables

    Parameter    Symbol      Unit    I/O           Description
    pt                       p.u.    INPUT         Turbine power (rated to mechanical power)
    xmdm         mm          p.u.    INPUT         Mechanical load torque (rated to mechanical
                                                   torque)
    speedIn      speedIn     p.u.    INPUT         Speed input
    rradd                    p.u.    INPUT         Additional rotor resistance
    usr                      p.u.    INPUT         Rotor voltage (voltage source converter)
    usi                      p.u.    INPUT         Rotor voltage (voltage source converter)
    iqgrid                   p.u.    INPUT         Reactive current of Grid-Side Converter
    xspeed       speed       p.u.    OUTPUT        Mechanical speed (equal to speed)
    pgt                      p.u.    OUTPUT        Active power (rated to nominal active power)
    xme          me          p.u.    OUTPUT        Electrical torque, based on rated mechanical
                                                   torque
    phi          phi         rad     OUTPUT        Rotating angle for transferring between dq and
                                                   αβ system (EMT only)
    ird          ird         p.u.    OUTPUT        d-axis rotor current (referred to rotor angle)
    irq          ird         p.u.    OUTPUT        q-axis rotor current (referred to rotor angle)
    xphim        phim        p.u.    OUTPUT        Rotating angle with slip frequency
    psis r                   p.u.    OUTPUT        Stator Flux, Real Part
    psis i                   p.u.    OUTPUT        Stator Flux, Imaginary Part
    psir r                   p.u.    OUTPUT        Rotor Flux, Real Part
    psir i                   p.u.    OUTPUT        Rotor Flux, Imaginary Part
    cosphim                  p.u.    OUTPUT        cos(phim)
    sinphim                  p.u.    OUTPUT        sin(phim)
    cosphi                   p.u.    OUTPUT        cos(phi) (EMT only)
    sinphi                   p.u.    OUTPUT        sin(phi) (EMT only)
    phim         phim        p.u.    STATE         Rotating angle with slip frequency
    speed        speed       p.u.    STATE         Mechanical speed
    psiA1 r      ψR          p.u.    STATE         Flux of loop A1, real
    psiA1 i      ψR          p.u.    STATE         Flux of loop A1, imaginary
    psiA2 r      ψR          p.u.    STATE         Flux of loop A2, real
    psiA2 i      ψR          p.u.    STATE         Flux of loop A2, imaginary
    psiB r       ψR          p.u.    STATE         Flux of loop B, real
    psiB i       ψR          p.u.    STATE         Flux of loop B, imaginary
<!-- p.15 -->

          Table 6.2: DFIG with integrated PWM - dynamic model signals and state variables

    Parameter     Symbol       Unit   I/O          Description
    Pmd                        p.u.   INPUT        d-axis-modulation index (referred to rotor angle)
    Pmq                        p.u.   INPUT        q-axis-modulation index (referred to rotor angle)
    pt                         p.u.   INPUT        Turbine power (rated to mechanical power)
    xmdm          mm           p.u.   INPUT        Mechanical load torque (rated to mechanical
                                                   torque)
    speedIn       speedIn      p.u.   INPUT        Speed input
    rradd                      p.u.   INPUT        Additional rotor resistance
    usr                        p.u.   INPUT        Rotor voltage (voltage source converter)
    usi                        p.u.   INPUT        Rotor voltage (voltage source converter)
    iqgrid                     p.u.   INPUT        Reactive current of Grid-Side Converter
    xspeed        speed        p.u.   OUTPUT       Mechanical speed (equal to speed)
    pgt                        p.u.   OUTPUT       Active power (rated to nominal active power)
    xme           me           p.u.   OUTPUT       Electrical torque, based on rated mechanical
                                                   torque
    phi           phi          rad    OUTPUT       Rotating angle for transferring between dq and
                                                   αβ system (EMT only)
    ird           ird          p.u.   OUTPUT       d-axis rotor current (referred to rotor angle)
    irq           ird          p.u.   OUTPUT       q-axis rotor current (referred to rotor angle)
    xphim         phim         p.u.   OUTPUT       Rotating angle with slip frequency
    psis r                     p.u.   OUTPUT       Stator Flux, Real Part
    psis i                     p.u.   OUTPUT       Stator Flux, Imaginary Part
    psir r                     p.u.   OUTPUT       Rotor Flux, Real Part
    psir i                     p.u.   OUTPUT       Rotor Flux, Imaginary Part
    cosphim                    p.u.   OUTPUT       cos(phim)
    sinphim                    p.u.   OUTPUT       sin(phim)
    cosphi                     p.u.   OUTPUT       cos(phi) (EMT only)
    sinphi                     p.u.   OUTPUT       sin(phi) (EMT only)
    phim          phim         p.u.   STATE        Rotating angle with slip frequency
    speed         speed        p.u.   STATE        Mechanical speed
    psiA1 r       ψR           p.u.   STATE        Flux of loop A1, real
    psiA1 i       ψR           p.u.   STATE        Flux of loop A1, imaginary
    psiA2 r       ψR           p.u.   STATE        Flux of loop A2, real
    psiA2 i       ψR           p.u.   STATE        Flux of loop A2, imaginary
    psiB r        ψR           p.u.   STATE        Flux of loop B, real
    psiB i        ψR           p.u.   STATE        Flux of loop B, imaginary

                        Table 6.3: Additional parameters (calculation parameters)

    Parameter     Unit     Description
    slip          %        Slip
    xmem          p.u.     Electrical torque (inverted sign), based on rated mechanical torque
    xmt           p.u.     Mechanical Torque, based on rated mechanical torque
    xradd         p.u.     Additional rotor reactance
    addmt         p.u.     Additional mechanical torque, based on rated mechanical torque
