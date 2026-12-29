# PowerFactory 2025 Technical Reference: Voltage Measurement (StaVmea)

Source: `TechRef_Vmeas.pdf`, DIgSILENT PowerFactory 2025, 22 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow (p.6)
  - 2.1 Phase quantities (p.6)
  - 2.2 Symmetrical components (p.6)
- 3 RMS simulation (p.7)
  - 3.1 Balanced (p.7)
    - 3.1.1 Phase quantities (p.7)
    - 3.1.2 Symmetrical components (p.7)
  - 3.2 Unbalanced (p.8)
    - 3.2.1 Phase quantities (p.8)
    - 3.2.2 Symmetrical components (p.9)
- 4 EMT Simulation (p.12)
  - 4.1 Instantaneous values (phase quantities) (p.12)
    - 4.1.1 Single-phase measurement (Number of phases=1) (p.12)
  - 4.2 True RMS amplitude values (phase quantities) (p.13)
    - 4.2.1 Single-phase measurement (Number of phases=1) (p.13)
  - 4.3 RMS phasor, symmetrical components and frequency (phase quantities) (p.14)
    - 4.3.1 Single-phase measurement (Number of phases=1) (p.16)
  - 4.4 Alpha, beta and gamma components (p.17)
    - 4.4.1 Single-phase measurement (Number of phases=1) (p.19)
- References (p.19)

---
<!-- p.4 -->

## 1 General Description

The Voltage Measurement Device (StaVmea) can be used to measure the voltage at terminals
and cubicles. The measured voltage can then for example be fed as a signal into a controller
for a RMS or EMT simulation.

The Voltage Measurement Device has either to be connected to a measurement point by se-
lecting a terminal or cubicle for the Measurement Point (pbusbar parameter) or it can be directly
stored at the measurement location - which has to be a cubicle (StaCubic). If the cubicle has a
circuit-breaker, the measurement device is connected to the circuit-breaker from the side of the
edge element.

AC, DC and BI-phase system types can be measured by the StaVmea element. With the
option Measurement, the voltage can be measured at :

    • Single terminal
      If the model with Number of phases =3 is used, PH-E, PH-N and PH-PH quantities can be
      measured. With this option, not only three-phase, but also two-phase and single-phase
      terminals can be measured (the non-relevant outputs are then set to 0).
      If the model with Number of phases =1 is used, the measured quantities can be selected
      as PH-E or PH-N quantities (a, b, c, a-n, b-n, c-n or n) by selecting the appropriate Mea-
      sured Phase).

    • Between two terminals
      If the model with Number of phases =3 is used, only PH-E quantities can be measured.
      With this option, not only three-phase, but also two-phase and single-phase terminals can
      be measured (the non-relevant outputs are then set to 0).
      If the model with Number of phases =1 is used, the measured quantities can be selected
      as PH-E or PH-N quantities (a, b, c, a-n, b-n, c-n or n) by selecting the appropriate Mea-
      sured Phase).
      The PH-PH and voltage difference values are calculated as the voltage at the first minus
      the voltage at the second measurement point.

The outputs of the measurement device can be selected to be phase or transformed quantities
(symmetrical components for LF and RMS calculations and αβγ components for the EMT).
depending on the selection of the Output base three different options are available:

    • Equivalent to kV values, where the output value corresponds to the phase value in kV,

    • Based on nominal voltage of connected terminal where the output is based on the uknom
      parameter of the connected terminal, and
    • Based on user-defined voltage where the output has is calculated using the U nom input
      parameter as base value. If the nominal voltage of the connected/measured terminal is
      used as U nom, this option is equivalent to the second option.

For the EMT calculation, options are also available to measure RMS quantities. This option can
be selected on the EMT page and is supported for phase quantities measurements at single
terminals.

The voltage magnitudes (u, u2, u0, ...) are calculated by using the real and imaginary part of
the corresponding voltage as follows:
                                           p
                                       u = ur2 + ui2                                       (1)
<!-- p.5 -->

and the voltage difference magnitude is calculated using the real and imaginary voltage differ-
ence between the two measurement points:
                           p
                      du = (urmeas1 − urmeas2 )2 + (uimeas1 − uimeas2 )2                    (2)

The frequency output based on phase angle derivation is available only for three phase mea-
surement devices (option No. of Phases = 3). If the option Calculate only if signal is connected
is used, the output frequency f e is calculated only if the output signal is connected to another
model e.g. via a composite model. Additional possibilities to estimate the frequency are avail-
able in the EMT simulation when calculating RMS phasors.

If an element and its controller models are using the A-stable integration algorithm, the con-
nected measurement device should also use this algorithm, thus the flag ’iAstabint’ on the
RMS-simulation page should be selected.

The output signals and transformation equations of the StaVmea element are documented in
the following sections.
<!-- p.6 -->

## 2 Load Flow

### 2.1 Phase quantities

The phase quantities output signals available for the Load Flow calculation are identical to the
output signals presented in the RMS simulation. Please refer to Section 3 for more information.

### 2.2 Symmetrical components

The symmetrical components output signals available for the Load Flow calculation are iden-
tical to the output signals presented in the RMS simulation, except that the frequency-related
quantities are not available. Please refer to Section 3 for more information.
<!-- p.7 -->

## 3 RMS simulation

The output signals available for balanced and unbalanced RMS simulation are described in the
following subsections.

### 3.1 Balanced

From the balanced RMS simulation, the real and imaginary part of the positive-sequence voltage
are available. Based on these voltages, also additional voltage quantities can be calculated.

#### 3.1.1 Phase quantities

The available outputs for a measurement at a single terminal are presented in Table 3.1.

        Table 3.1: Outputs, Phase quantities for Balanced RMS simulation, single terminal

               Name     Unit     Description
               u1r      p.u.     Positive sequence voltage, real part
               u1i      p.u.     Positive sequence voltage, imaginary part
               f ref    p.u.     Reference frequency (from the reference machine)
               fe       p.u.     Measured frequency

For information on the calculation of f e, please refer to subsection 3.1.2.

The available outputs for a measurement between two terminals are presented in Table 3.2.

    Table 3.2: Outputs, Phase quantities for Balanced RMS simulation, between two terminals

              Name     Unit     Description
              du1r     p.u.     Voltage difference, positive sequence, real part
              du1i     p.u.     Voltage difference, positive sequence, imaginary part

#### 3.1.2 Symmetrical components

The available outputs for a measurement at a single terminal are presented in Table 3.3.

    Table 3.3: Outputs, Symmetrical components for Balanced RMS simulation, single terminal

               Name     Unit     Description
               ur       p.u.     Positive sequence voltage, real part
               ui       p.u.     Positive sequence voltage, imaginary part
               u        p.u.     Positive sequence voltage, magnitude
               f ref    p.u.     Reference frequency (from the reference machine)
               fe       p.u.     Measured frequency

     • The frequency f e is calculated by adding the frequency deviation to the frequency of the
       reference machine. The calculation of the frequency deviation is based on the following
       equation:
                                                       dϕ
                                                ∆f =                                         (3)
                                                       dt
<!-- p.8 -->

        Equation 3 is implemented using the following differential equations (two state variables
        are defined internally cos ϕ and sin ϕ) for calculating the frequency output f e:
                                                                     .
                                   d cos ϕ           ur
                                            = √               − cos ϕ    Tf e                 (4)
                                      dt          ur2 + ui2
                                                                     .
                                    d sin ϕ          ui
                                            = √               − sin ϕ    Tf e                 (5)
                                      dt          ur2 + ui2
        where Tf e = 3/F nom and F nom is the Nominal Frequency of the network in Hz.
        The frequency change (in p.u.) is equal to:
                                             .
                              d sin ϕ      1
                                      ·          (2 · π · F nom)     if | cos ϕ| > | sin ϕ|
                         
                         
                                dt      cos ϕ
                         
                         
                         
                  df e =                       .                                               (6)
                         
                              d cos ϕ       1
                          −            ·          (2 · π · F nom)   if | cos ϕ| ≤ | sin ϕ|
                         
                         
                                  dt      sin ϕ

        The frequency is then calculated using f ref (reference machine frequency in p.u.) as:
                                              f e = f ref + df e                                 (7)

    • For DC systems, only one signal is available ur (ui = 0, f e = 0):

The available outputs for a measurement between two terminals are presented in Table 3.4.

Table 3.4: Outputs, Symmetrical components for Balanced RMS simulation, between two termi-
nals

               Name     Unit     Description
               dur      p.u.     Voltage difference, positive sequence, real part
               dui      p.u.     Voltage difference, positive sequence, imaginary part
               du       p.u.     Voltage difference, positive sequence, magnitude

### 3.2 Unbalanced

From the unbalanced RMS simulation, the real and imaginary parts of the voltages (ua , ub , uc
and un ) are available to the measurement device. Using these available voltages, also additional
quantities like the positive-, negative-, and zero-sequence voltages can be calculated.

#### 3.2.1 Phase quantities

The available outputs for a measurement at a single terminal are presented in Table 3.5.

      Table 3.5: Outputs, Phase quantities for Unbalanced RMS simulation, single terminal

                Name      Unit    Description
                ur A      p.u.    Voltage, phase a, real part
                ui A      p.u.    Voltage, phase a, imaginary part
                ur B      p.u.    Voltage, phase b, real part
                ui B      p.u.    Voltage, phase b, imaginary part
                ur C      p.u.    Voltage, phase c, real part
                ui C      p.u.    Voltage, phase c, imaginary part
                f ref     p.u.    Reference frequency (from the reference machine)
                fe        p.u.    Measured frequency
<!-- p.9 -->

For information on the calculation of f e, please refer to subsection 3.2.2.

The available outputs for a measurement between two terminals are presented in Table 3.6.

 Table 3.6: Outputs, Phase quantities for Unbalanced RMS simulation, between two terminals

                   Name     Unit     Description
                   dur A    p.u.     Voltage difference, phase a, real part
                   dui A    p.u.     Voltage difference, phase a, imaginary part
                   dur B    p.u.     Voltage difference, phase b, real part
                   dui B    p.u.     Voltage difference, phase b, imaginary part
                   dur C    p.u.     Voltage difference, phase c, real part
                   dui C    p.u.     Voltage difference, phase c, imaginary part

##### 3.2.1.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase measurement at a single terminal are presented in
Table 3.7.

Table 3.7: Outputs, Phase quantities for Unbalanced RMS simulation, single-phase measure-
ment at a single terminal

                           Name     Unit    Description
                           ur       p.u.    Phase voltage, real part
                           ui       p.u.    Phase voltage, imaginary part

The available outputs for a single-phase measurement (Number of phases= 1) between two
terminals are presented in Table 3.8.

Table 3.8: Outputs, Phase quantities for Unbalanced RMS simulation, single-phase measure-
ment between two terminals

                        Name       Unit    Description
                        dur        p.u.    Voltage difference, real part
                        dui        p.u.    Voltage difference, imaginary part

#### 3.2.2 Symmetrical components

In the case of the three-phase system, the Symmetrical components are the real and imaginary
parts and magnitude of the positive-, negative- and zero-sequence voltage that are calculated
using the symmetrical components transformation. Similar transformation is being used for the
two-phase system (modal components transformation).

The available outputs for a measurement at a single terminal are presented in Table 3.9.
<!-- p.10 -->

Table 3.9: Outputs, Symmetrical components for Unbalanced RMS simulation, single terminal

               Name     Unit     Description
               ur       p.u.     Positive sequence voltage, real part
               ui       p.u.     Positive sequence voltage, imaginary part
               u        p.u.     Positive sequence voltage, magnitude
               u2r      p.u.     Negative sequence voltage, real part
               u2i      p.u.     Negative sequence voltage, imaginary part
               u2       p.u.     Negative sequence voltage, magnitude
               u0r      p.u.     Zero sequence voltage, real part
               u0i      p.u.     Zero sequence voltage, imaginary part
               u0       p.u.     Zero sequence voltage, magnitude
               f ref    p.u.     Reference frequency (from the reference machine)
               fe       p.u.     Measured frequency

The output voltages for unbalanced RMS simulation are calculated depending on the phase
technology of the terminal as follows:

    • 3-phase system (using symmetrical components transformation)
                                               √ !                 √ !      !
                              1            1     3             1     3
                   ur + j ui = · ua + − + j          · ub + − − j      · uc                   (8)
                              3            2    2              2    2
                                               √ !                 √ !      !
                              1            1     3             1     3
                 u2r + j u2i = · ua + − − j          · ub + − + j      · uc                   (9)
                              3            2    2              2    2
                                   1
                   u0r + j u0i =     · (ua + ub + uc )                                      (10)
                                   3

    • BI-phase system (180◦ ):
                                                      1
                                           ur + j ui =  · (ua − ub )                        (11)
                                                      2
                                        u2r + j u2i = 0                                     (12)
                                                      1
                                        u0r + j u0i = · (ua + ub )                          (13)
                                                      2

    • 2-phase system (120◦ ):
                                                       1
                                         ur + j ui = √ · (ua − ub )                         (14)
                                                        3
                                       u2r + j u2i = 0                                      (15)
                                                       1
                                       u0r + j u0i = √ · (ua + ub )                         (16)
                                                        3

    • Single-phase (Number of phases= 3):
      The voltage is set (transformation is not used) to the complex voltage u available from the
      RMS simulation as follows:

                                               ur + j ui = u                                (17)

    • For DC systems, only one signal is available ur (ui = 0, f e = 0).
    • The reference frequency f ref is the frequency of the reference machine.
    • The frequency f e is calculated using the positive-sequence voltage and the same equa-
      tions are valid as for the balanced RMS simulation (Equation 3 to Equation 7).
<!-- p.11 -->

The available outputs for a measurement between two terminals are presented in Table 3.10.

Table 3.10: Outputs, Symmetrical components for Unbalanced RMS simulation, between two
terminals

             Name      Unit     Description
             dur       p.u.     Voltage difference, positive sequence, real part
             dui       p.u.     Voltage difference, positive sequence, imaginary part
             du        p.u.     Voltage difference, positive sequence, magnitude
             du2r      p.u.     Voltage difference, negative sequence, real part
             du2i      p.u.     Voltage difference, negative sequence, imaginary part
             du2       p.u.     Voltage difference, negative sequence, magnitude
             du0r      p.u.     Voltage difference, zero sequence, real part
             du0i      p.u.     Voltage difference, zero sequence, imaginary part
             du0       p.u.     Voltage difference, zero sequence, magnitude

##### 3.2.2.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase measurement (Number of phases= 1) at a single
terminal are presented in Table 3.11.

Table 3.11: Outputs, Symmetrical components for Unbalanced RMS simulation, single-phase
measurement at a single terminal

                                Name     Unit   Description
                                ur       p.u.   Voltage, real part
                                ui       p.u.   Voltage, imaginary part
                                u        p.u.   Voltage, magnitude

    • Single-phase measurement (Number of phases= 1):
      The voltage is set (transformation is not used) to the complex voltage u available from the
      RMS simulation for the selected measured phase (a, b, c, a-n, b-n, c-n or n) as follows:

                                                ur + j ui = u                               (18)

The available outputs for a single-phase measurement (Number of phases= 1) between two
terminals are presented in Table 3.12.

Table 3.12: Outputs, Symmetrical components for Unbalanced RMS simulation, single-phase
measurement between two terminals

                        Name      Unit    Description
                        dur       p.u.    Voltage difference, real part
                        dui       p.u.    Voltage difference, imaginary part
                        du        p.u.    Voltage difference, magnitude
<!-- p.12 -->

## 4 EMT Simulation

From the EMT Simulation, the phase voltages (ua , ub , uc and un ) are available to the measure-
ment device. Using these voltages, additional quantities like the alpha, beta components or
RMS voltages can be calculated.

The output signals available for the EMT Simulation are described in the following subsections.

### 4.1 Instantaneous values (phase quantities)

The available outputs for a instantaneous values measurement at a single terminal are pre-
sented in Table 4.1.

Table 4.1: Outputs, Instantaneous values (phase quantities) for EMT Simulation, single terminal

                       Name      Unit   Description
                       uA        p.u.   Voltage A
                       uB        p.u.   Voltage B
                       uC        p.u.   Voltage C
                       fe        p.u.   Measured frequency
                       phiref    rad    Reference angle (rotating system)

For information on the calculation of f e and phiref , please refer to subsection 4.4.

The available outputs for a instantaneous values measurement between two terminals are pre-
sented in Table 4.2.

Table 4.2: Outputs, Instantaneous values (phase quantities) for EMT Simulation, between two
terminals

                                Name    Unit   Description
                                du A    p.u.   Voltage difference A
                                du B    p.u.   Voltage difference B
                                du C    p.u.   Voltage difference C

#### 4.1.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase instantaneous values measurement at a single terminal
are presented in Table 4.3.

Table 4.3: Outputs, Instantaneous values (phase quantities) for EMT Simulation, single-phase
measurement (Number of phases= 1) at a single terminal

                                 Name     Unit     Description
                                 u        p.u.     Phase voltage

The available outputs for a single-phase instantaneous values measurement between two ter-
minals are presented in Table 4.4.
<!-- p.13 -->

Table 4.4: Outputs, Instantaneous values (phase quantities) for EMT Simulation, single-phase
measurement between two terminals

                                Name      Unit       Description
                                du        p.u.       Voltage difference

### 4.2 True RMS amplitude values (phase quantities)

The measurement device measuring true RMS values is a clocked device, for which the follow-
ing input parameters need to be defined:

    • Number of samples per period (input parameter samplesP erP eriod)
    • Calculate (update) outputs every number of samples (input parameter samplesF orU pdate)

The resulting sampling frequency in [Hz] with which the calculation buffer is filled at defined inter-
vals is obtained using the nominal frequency F nom and the input parameter samplesP erP eriod
as:
                           samplingF req = F nom · samplesP erP eriod                            (19)

The output of the measurement device is calculated at constant intervals after the defined num-
ber of samples for updating. The resulting update cycle (parameter clockP eriod) in [s] is:
                                                samplesF orU pdate
                            clockP eriod =                                                       (20)
                                             samplesP erP eriod · F nom

The calculation of the true RMS amplitudes from the instantaneous values x1 ,x2 , ...xsamplesP erP eriod
is based on the following equation:
                                   s
                                     x21 + x22 + ... + x2samplesP erP eriod
                            RM S =                                                             (21)
                                            samplesP erP eriod

The available outputs for a true RMS value measurement at a single terminal are presented in
Table 4.5.
Table 4.5: Digital outputs, True RMS amplitude values (phase quantities) for EMT Simulation,
single terminal

                                  Name       Unit     Description
                                  uA         p.u.     RMS voltage A
                                  uB         p.u.     RMS voltage B
                                  uC         p.u.     RMS voltage C

#### 4.2.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase instantaneous values measurement at a single terminal
are presented in Table 4.6.

Table 4.6: Digital outputs, True RMS amplitude values (phase quantities) for EMT Simulation,
single-phase measurement (Number of phases= 1) at a single terminal

                                   Name       Unit     Description
                                   u          p.u.     RMS voltage
<!-- p.14 -->

### 4.3 RMS phasor, symmetrical components and frequency (phase quantities)

The measurement device measuring RMS phasors is a clocked device which calculates a Dis-
crete Fourier Transform (DFT) for a single frequency. There are four different options for esti-
mating the frequency for which the DFT is calculated:

    • Use nominal frequency
      The DFT is executed for nominal frequency.
    • Phase angle derivative
      The frequency supplied to the DFT (f e), is estimated based on the phase angle derivative.
      The calculation of the frequency f e is similar to the calculation in the RMS simulation, with
      the difference that instead the positive-sequence, the dq voltage values are used. The dq
      quantities of the voltage are obtained as:

                        ud + j uq = (ur + j ui) · (cos(phiref ) − j (sin(phiref )))            (22)

      The following differential equations are being used:
                                                                        !
                                d cos ϕ            ud                       .
                                        =    p                − cos ϕ           Tf e           (23)
                                  dt             ud2 + uq 2
                                                                        !
                                d sin ϕ            uq                       .
                                        =    p                − sin ϕ        Tf e              (24)
                                  dt             ud2 + uq 2

      where Tf e is fixed to 3/F nom.
      The frequency change (in p.u.) is equal to:
                              v
                              u d cos ϕ 2
                              u                          2
                                                    d sin ϕ
                              u                +
                              u       dt              dt       .
                       df e = t              2           2       (2 · π · F nom)               (25)
                                      (cos ϕ) + (sin ϕ)

      The frequency is then calculated as f e = 1 + df e or as f e = 1 − df e depending on the
      angle change.
      Please note that this option works best with balanced, sinusoidal signals and is available
      only for three-phase systems.
    • Frequency-locked loop
      The frequency supplied to the DFT (f e), is estimated based on a double second-order
      generalized integrator frequency-locked loop (DSOGI-FLL) with gain normalisation as pre-
      sented in [1]. For the single phase measurement, a SOGI-FLL is used for estimating the
      frequency.
      The following proportional gain parameters need to be defined:
        – SOGI proportional gain (input parameter Ksogi)
        – FLL proportional gain (input parameter Gf ll)
      In some cases, the frequency transients when locking the frequency can be very high, and
      therefore a rate limiter has been included in order to limit the estimated frequency. If the
      estimated frequency f e has high transients, a corresponding rate limit in Hz/s (parameter
      rateLimit) can be used in order to provide a ”smoother” transient frequency value to the
      DFT calculation.
      Please note that this option works very well also with unbalanced signals. The frequency
      tracking does not work properly for very strong distorted signals.
<!-- p.15 -->

    • Fast fourier transformation
      The frequency supplied to the DFT is obtained by a Fast Fourier Transform (FFT) calcula-
      tion (separately for each signal) at the clocked interval.
      The following input parameters need to be defined:
        – Number of samples per period (input parameter samplesP erP eriod)
        – Number of samples for FFT window (input parameter samplesP erW indow)
      The resulting sampling frequency in Hz, with which the calculation buffer is filled at de-
      fined intervals, is obtained using the nominal frequency F nom and the input parameter
      samplesP erP eriod as:

                                samplingF req = F nom · samplesP erP eriod                   (26)

      The resulting FFT window length in s of the buffer used in the calculation is obtained using
      the nominal frequency F nom as:

                                                   samplesP erW indow
                                windowLength =                                               (27)
                                                 samplesP erP eriod · F nom

      Using a moving FFT on the buffer gives us the frequency of the signal with which the DFT
      is executed.
      Please note that this method has a limited bandwidth and may produce inaccurate results
      if the frequency deviates from the nominal frequency by more than ±10%.

The outputs are updated at constant intervals defined by the parameter Calculate outputs ev-
ery (input parameter samplesF orU pdate) which defines after how many samples the DFT is
calculated (and outputs are updated). The resulting update cycle (parameter clockP eriod) in s
is:
                                                samplesF orU pdate
                            clockP eriod =                                                   (28)
                                             samplesP erP eriod · F nom

The available outputs for a FFT/DFT based measurement at a single terminal are presented in
Table 4.7.
<!-- p.16 -->

Table 4.7: Digital outputs, RMS phasor, symmetrical components and frequency (phase quanti-
ties) for EMT Simulation, single terminal

                   Name         Unit    Description
                   uA           p.u.    RMS voltage A
                   uB           p.u.    RMS voltage B
                   uC           p.u.    RMS voltage C
                   F A          Hz      Frequency A
                   F B          Hz      Frequency B
                   F C          Hz      Frequency C
                   ur A         p.u.    RMS voltage, phase A, real part
                   ui A         p.u.    RMS voltage, phase A, imaginary part
                   ur B         p.u.    RMS voltage, phase B, real part
                   ui B         p.u.    RMS voltage, phase B, imaginary part
                   ur C         p.u.    RMS voltage, phase C, real part
                   ui C         p.u.    RMS voltage, phase C, imaginary part
                   u1           p.u.    Positive sequence voltage
                   u2           p.u.    Negative sequence voltage
                   u0           p.u.    Zero sequence voltage
                   u1r          p.u.    Positive sequence voltage, real part
                   u2r          p.u.    Negative sequence voltage, real part
                   u0r          p.u.    Zero sequence voltage, real part
                   u1i          p.u.    Positive sequence voltage, imaginary part
                   u2i          p.u.    Negative sequence voltage, imaginary part
                   u0i          p.u.    Zero sequence voltage, imaginary part
                   ul A         p.u.    Line to line RMS voltage A (A-B)
                   ul B         p.u.    Line to line RMS voltage B (B-C)
                   ul C         p.u.    Line to line RMS voltage C (C-A)

The available calculation parameters for a FFT/DFT based measurement at a single terminal
are presented in Table 4.8.

Table 4.8: Calculation quantities, RMS phasor, symmetrical components and frequency (phase
quantities) for EMT Simulation, single terminal

                       Name            Unit   Description
                       phiu A          rad    Voltage angle, phase a
                       phiu B          rad    Voltage angle, phase b
                       phiu C          rad    Voltage angle, phase c
                       phiu0           rad    Zero-sequence voltage angle
                       phiu1           rad    Positive-sequence voltage angle
                       phiu2           rad    Negative-sequence voltage angle

#### 4.3.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase FFT/DFT based measurement at a single terminal are
presented in Table 4.9.
<!-- p.17 -->

Table 4.9: Digital outputs, RMS phasor, symmetrical components and frequency (phase quanti-
ties) for EMT Simulation, single-phase measurement (Number of phases= 1) at a single termi-
nal

                            Name   Unit    Description
                            u      p.u.    RMS voltage
                            F      p.u.    Frequency
                            ur     p.u.    RMS voltage, real part
                            ui     p.u.    RMS voltage, imaginary part

The available calculation parameters for a single-phase FFT/DFT based measurement at a
single terminal are presented in Table 4.10.

Table 4.10: Calculation quantities, RMS phasor, symmetrical components and frequency (phase
quantities) for EMT Simulation, single-phase measurement (Number of phases= 1) at a single
terminal

                                   Name    Unit    Description
                                   phiu    rad     Voltage angle

### 4.4 Alpha, beta and gamma components

The alpha, beta and gamma voltage components are calculated using the Clarke transforma-
tion.

The available outputs for a measurement at a single terminal are presented in Table 4.12.

Table 4.11: Outputs, Alpha, beta and gamma components for EMT Simulation, single terminal

          Name       Unit    Description
          ur         p.u.    Voltage, alpha-component
          ui         p.u.    Voltage, beta-component
          u          p.u.    Voltage, magnitude (using the alpha and beta component)
          u0         p.u.    Voltage, gamma-component
          fe         p.u.    Measured frequency
          phiref     rad     Reference angle (rotating system)

The output voltages for the EMT simulation are calculated depending on the phase technology
of the terminal as follows:

    • 3-phase system:
      The phase voltages are transformed using the αβγ transformation:
                                             1
                                   ur = uα =   · (2 · ua − ub − uc )                        (29)
                                             3
                                             1 √             √
                                    ui = uβ = · ( 3 · ub − 3 · uc )                         (30)
                                             3
                                             1
                                    u0 = uγ = · (ua + ub + uc )                             (31)
<!-- p.18 -->

    • BI-phase system (180◦ ):
                                                  1
                                             ur =   · (ua − ub )                               (32)
                                                  2
                                             ui = 0                                            (33)
                                                  1
                                             u0 = · (ua + ub )                                 (34)
                                                  2

    • 2-phase system (120◦ ):
                                                    1
                                             ur = √ · (ua − ub )                               (35)
                                                     3
                                             ui = 0                                            (36)
                                                    1
                                             u0 = √ · (ua + ub )                               (37)
                                                     3

    • Single-phase (Number of phases= 3):
      The voltage is set (transformation is not used) to the voltage u available from the EMT
      Simulation as follows:

                                                    ur = u                                     (38)
                                                     ui = 0                                    (39)
                                                    u0 = 0                                     (40)

    • For DC systems, only one signal is available ur (ui = 0, u0 = 0, f e = 0).
    • The angle phiref in rad is used when calculating the frequency (artificially created rotating
      system). Its time derivative is calculated using the nominal frequency of the network F nom
      in Hz as follows:
                                        d phiref
                                                 = 2 · π · F nom                               (41)
                                           dt

    • The calculation of the frequency f e is similar to the calculation in the RMS simulation, with
      the difference that instead the positive-sequence, the dq voltage values are used. The dq
      quantities of the voltage are obtained as:

                        ud + j uq = (ur + j ui) · (cos(phiref ) − j (sin(phiref )))            (42)

      The following differential equations are being used:
                                                                          !
                                 d cos ϕ             ud                       .
                                         =     p                − cos ϕ           Tf e         (43)
                                   dt              ud2 + uq 2
                                                                          !
                                 d sin ϕ             uq                       .
                                         =     p                − sin ϕ        Tf e            (44)
                                   dt              ud2 + uq 2

      where Tf e is fixed to 3/F nom.
      The frequency change (in p.u.) is equal to:
                              v
                              u d cos ϕ 2
                              u                          2
                                                    d sin ϕ
                              u                +
                              u       dt              dt       .
                       df e = t              2           2       (2 · π · F nom)               (45)
                                      (cos ϕ) + (sin ϕ)

      The frequency is then calculated as f e = 1 + df e or as f e = 1 − df e depending on the
      angle change.
<!-- p.19 -->

The available outputs for a measurement between two terminals are presented in Table 4.12.

Table 4.12: Outputs, Alpha, beta and gamma components for EMT Simulation, between two
terminals

     Name       Unit    Description
     dur        p.u.    Voltage difference, alpha-componentt
     dui        p.u.    Voltage difference, beta-component
     du         p.u.    Voltage difference, magnitude (using the alpha and beta component)
     du0        p.u.    Voltage difference, gamma-component

#### 4.4.1 Single-phase measurement (Number of phases=1)

## References

The available outputs for a single-phase measurement (Number of phases= 1) at a single
terminal are presented in Table 4.13.

Table 4.13: Outputs, Alpha, beta and gamma components for EMT Simulation, single-phase
measurement at a single terminal

                                Name       Unit    Description
                                ur         p.u.    Voltage
                                ui         p.u.    Voltage (set to 0)
                                u          p.u.    Voltage, magnitude

    • Single-phase measurement (Number of phases= 1):
        The voltage is set (transformation is not used) to the voltage uphase available from the EMT
        Simulation for the selected measured phase (a, b, c, a-n, b-n, c-n or n) as follows:

                                                  ur = uphase                                  (46)
                                                  ui = 0                                       (47)

The available outputs for a single-phase measurement (Number of phases= 1) between two
terminals are presented in Table 4.14.

Table 4.14: Outputs, Alpha, beta and gamma components for EMT Simulation, single-phase
measurement between two terminals

                           Name     Unit    Description
                           du       p.u.    Voltage difference, magnitude
