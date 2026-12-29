# PowerFactory 2025 Technical Reference: Power Measurement (StaPqmea)

Source: `TechRef_PQMeasurement.pdf`, DIgSILENT PowerFactory 2025, 16 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow (p.5)
- 3 RMS-Simulation (p.6)
  - 3.1 Balanced (symmetrical components) (p.6)
  - 3.2 Unbalanced (symmetrical components) (p.6)
- 4 EMT-Simulation (p.9)
  - 4.1 Alpha, beta and gamma components (p.9)
  - 4.2 RMS phasor and symmetrical components (phase quantities) (p.11)
    - 4.2.1 Single-phase measurement (Number of phases=1) (p.13)
- A References (p.15)

---
<!-- p.4 -->

## 1 General Description

The Power Measurement Device (StaPqmea) can be used to measure the power flow at a
cubicle of any element, which is connected to a terminal/busbar. The measured active and
reactive power can then be fed for example into a DSL model of a controller.

The power direction (sign) can be defined for the measurement device individually according to
the parameter Orientation (i orient):

    • Load oriented
    • Generator oriented
    • Orientation of connected element

If the third option is selected, the direction of the power flow depends on the element where
the power is being measured. For loads, motors or passive elements (lines, transformers, etc.)
the power flow is defined in load orientation. This means the power which flows out of the
terminal into the element is positive. For sources, e.g. generators, external network, current
and voltage sources, etc. the power flow is in generator orientation and thus out of the element
in the direction of the connected bus is defined as positive.

The power output is normalised depending on the selected Power Rating (i mode parameter)
to:

    • Equivalent to MVA value where the p.u. output value corresponds to the values in MVA
      and Mvar,
    • Power rating of connected element where the p.u. output is based on the power rating of
      the connected element, and
    • User-defined power rating where the p.u. output is calculated using the Snom input pa-
      rameter as base value.

For the EMT calculation, an option is also available to measure RMS quantities. This option can
be selected on the EMT page.

The measurement device is mostly used in combination with controller models. If an element
and its controller models are using the A-stable integration algorithm, the connected measure-
ment device should also use this algorithm, thus the flag iAstabint on the RMS-simulation page
should be selected.

The equations and parameters of the StaPqmea element are documented in the following sec-
tions.
<!-- p.5 -->

## 2 Load Flow

The output signals available for the Load Flow calculation are identical to the output signals
presented in the RMS-Simulation. Please refer to Section 3 for more information.
<!-- p.6 -->

## 3 RMS-Simulation

The equations for balanced and unbalanced RMS simulation are described in the following
subsections.

### 3.1 Balanced (symmetrical components)

From the balanced RMS-Simulation, the real and imaginary part of the positive-sequence volt-
age are available.

    • For AC systems, the power output signals are calculated as follows:

                                          p = Re{3 · u1 · i∗1 }                             (1)
                                          q = Im{3 · u1 · i∗1 }                             (2)

      where ∗ is the complex conjugate operator.
    • For DC systems, only the real parts of the voltage and current are available:

                                              p = u1 · i1                                   (3)
                                              q=0                                           (4)

The output signals of the balanced RMS model are presented in Table 3.1.

           Table 3.1: Outputs, Balanced (symmetrical components) RMS-Simulation

                       Name     Unit   Description
                       p        p.u.   Positive sequence active power
                       q        p.u.   Positive sequence reactive power

### 3.2 Unbalanced (symmetrical components)

The three-phase unbalanced RMS simulation delivers the complex voltages and currents for
phase A, B and C to the measurement device (ua , ub , uc , ia , ib and ic ) . The output power
signals for three-phase unbalanced RMS simulation are calculated depending on the phase
technology of the element. The unbalanced measurement depends on the No. of Phases
option (parameter nphase).

In the case of a three-phase system, the output signals are the active and reactive power which
are calculated using the positive sequence of the voltage and current. Similar calculation is
done for the BI and two phase system.

    • 3-phase system (using symmetrical components transformation):
<!-- p.7 -->

     The sequence voltages and currents are calculated as:
                           1
                       u0 =  · [u + ub + uc ]                                         (5)
                           3 "a
                                              √ !                       √ !      #
                           1            1       3                   1     3
                       u1 = · ua + − + j          · ub +           − −j     · uc      (6)
                           3            2      2                    2    2
                               "              √ !                       √ !      #
                           1            1       3                   1     3
                       u2 = · ua + − − j          · ub +           − +j     · uc      (7)
                           3            2      2                    2    2
                            1
                        i0 =  · [i + ib + ic ]                                        (8)
                            3 "a
                                               √ !                  √ ! #
                            1             1      3              1     3
                        i1 = · ia + − + j          · ib +      − −j     · ic          (9)
                            3             2     2               2    2
                                "              √ !                  √ ! #
                            1             1      3              1     3
                        i2 = · ia + − − j          · ib +      − +j     · ic         (10)
                            3             2     2               2    2

     The output powers are calculated as:
                                              √
                                      p0 = Re{ 2 · 3 · u0 · i∗0 }                    (11)
                                              √
                                      q0 = Im{ 2 · 3 · u0 · i∗0 }                    (12)
                                              √
                                       p = Re{ 2 · 3 · u1 · i∗1 }                    (13)
                                              √
                                       q = Im{ 2 · 3 · u1 · i∗1 }                    (14)
                                              √
                                      p2 = Re{ 2 · 3 · u2 · i∗2 }                    (15)
                                              √
                                      q2 = Im{ 2 · 3 · u2 · i∗2 }                    (16)

    • BI-phase system (180◦ )
     The sequence voltages and currents are calculated as:
                                             1
                                         u0 =  · (ua + ub )                          (17)
                                             2
                                             1
                                         u1 = · (ua − ub )                           (18)
                                             2
                                             1
                                         i0 = · (ia + ib )                           (19)
                                             2
                                             1
                                         i1 = · (ia − ib )                           (20)
                                             2

     The output powers are calculated as:

                                          p = Re {2 · u1 · i∗1 }                     (21)
                                          q = Im {2 · u1 · i∗1 }                     (22)
                                         p0 = Re {2 · u2 · i∗2 }                     (23)
                                         q0 = Im {2 · u2 · i∗2 }                     (24)

    • 2-phase system (120◦ )
<!-- p.8 -->

     The sequence voltages and currents are calculated as:
                                              1
                                        u0 = √ · (ua + ub )                               (25)
                                               3
                                              1
                                        u1 = √ · (ua − ub )                               (26)
                                               3
                                              1
                                        i0 = √ · (ia + ib )                               (27)
                                               3
                                              1
                                        i1 = √ · (ia − ib )                               (28)
                                               3
                                                                                          (29)

     The output powers are calculated as:
                                                             
                                                 3
                                         p = Re    · u1 · i∗1                             (30)
                                                 2
                                                             
                                                 3
                                        q = Im     · u1 · i∗1                             (31)
                                                 2
                                                             
                                                 3
                                       p0 = Re     · u2 · i∗2                             (32)
                                                 2
                                                             
                                                 3
                                       q0 = Im     · u2 · i∗2                             (33)
                                                 2

    • Single-phase (system):
     The output powers are calculated as:

                                          p = Re {ua · i∗a }                              (34)
                                          q = Im {ua · i∗a }                              (35)

     In case of a multi phase system where only the power of one phase should be measured
     the option No. of Phases has to be set to 1. Depending on the selected Measurement
     Point, the power can be measured at phase a, b, c, a-n, b-n or c-n by selecting the appro-
     priate Measured Phase.
     The output signals are calculated as above.

    • DC system:

                                             p = ua · ia                                  (36)
                                             q=0                                          (37)

The output signals of the unbalanced RMS model are presented in Table 3.2.

         Table 3.2: Outputs, Unbalanced (symmetrical components) RMS-Simulation

                       Name    Unit   Description
                       p       p.u.   Positive sequence active power
                       q       p.u.   Positive sequence reactive power
                       p2      p.u.   Negative sequence active power
                       q2      p.u.   Negative sequence reactive power
                       p0      p.u.   Zero sequence active power
                       q0      p.u.   Zero sequence reactive power
<!-- p.9 -->

## 4 EMT-Simulation

Same as in the RMS simulation, two types of measurement modes are available depending on
the No. of Phases parameter.

In the EMT simulation, in addition the RMS quantities can be also calculated.

### 4.1 Alpha, beta and gamma components

The three-phase unbalanced EMT simulation provides the phase voltages and currents for
phase A, B and C to the measurement device (ua , ub , uc , ia , ib and ic ).

The output power signals for EMT simulation are calculated as follows:

    • 3-phase system:
      The phase voltages and currents are first transformed using the αβγ transformation.
                                           1
                                       uα =  · (2 · ua − ub − uc )                          (38)
                                           3
                                           1 √             √
                                       uβ = · ( 3 · ub − 3 · uc )                           (39)
                                           3
                                           1
                                       uγ = · (ua + ub + uc )                               (40)
                                           3
                                           1
                                       iα = · (2 · ia − ib − ic )                           (41)
                                           3
                                           1 √            √
                                       iβ = · ( 3 · ib − 3 · ic )                           (42)
                                           3
                                           1
                                       iγ = · (ia + ib + ic )                               (43)
                                           3

      The output signals are calculated as follows:
                                                                        
                                          3
                                 p = Re     · (uα + j uβ ) · (iα − j iβ )                   (44)
                                          2
                                                                         
                                          3
                                 q = Im     · (uα + j uβ ) · (iα − j iβ )                   (45)
                                          2
                                     3
                               p0 = · uγ · iγ                                               (46)
                                     2

      Note: the reactive power calculation is accurate under the assumption of balanced volt-
      ages and currents. Carrying out the calculations, one finds that:
                            3
                        q=    · (uβ · iα − uα · iβ )                                        (47)
                            2
                             1
                        q = √ · {(ub − uc ) · ia + (uc − ua ) · ib + (ua − ub ) · ic }      (48)
                              3

    • BI-phase system (180◦ ):
<!-- p.10 -->

     The phase voltages and currents are first transformed using the αβγ transformation.
                                             1
                                         uα =  · (ua − ub )                                (49)
                                             2
                                             1
                                         uγ = · (ua + ub )                                 (50)
                                             2
                                             1
                                         iα = · (ia − ib )                                 (51)
                                             2
                                             1
                                         iγ = · (ia + ib )                                 (52)
                                             2
     The output signals are calculated as follows:

                                            p = 2 · uα · iα                                (53)
                                            q=0                                            (54)
                                           p0 = 2 · uγ · iγ                                (55)

    • 2-phase system (120◦ ):
     The phase voltages and currents are first transformed using the αβγ transformation.
                                              1
                                        uα = √ · (ua − ub )                                (56)
                                               3
                                              1
                                        uγ = √ · (ua + ub )                                (57)
                                               3
                                              1
                                        iα = √ · (ia − ib )                                (58)
                                               3
                                              1
                                        iγ = √ · (ia + ib )                                (59)
                                               3

     The output signals are calculated as follows:
                                              3
                                           p=   · uα · iα                                  (60)
                                              2
                                           q=0                                             (61)
                                              3
                                          p0 = · uγ · iγ                                   (62)
                                              2

    • Single-phase (system):
     The output signals are calculated as follows:

                                              p = ua · ia                                  (63)
                                              q=0                                          (64)
                                            p0 = 0                                         (65)

     For the unbalanced EMT simulation, depending on the selected Measurement Point, the
     power can be measured at phase a, b, c, a-n, b-n and c-n.
     In this case the output signals are calculated as above.
    • DC system:
     The output signals are calculated as follows:

                                             p = ua · ia                                   (66)
                                             q=0                                           (67)
                                             p=0                                           (68)
<!-- p.11 -->

The output signals used by the EMT model using the Alpha, beta and gamma components are
presented in Table 4.1.

           Table 4.1: Outputs, Alpha, beta and gamma components EMT-Simulation

                       Name      Unit    Description
                       p         p.u.    Active power
                       q         p.u.    Reactive power
                       p0        p.u.    Active Power, gamma-component

### 4.2 RMS phasor and symmetrical components (phase quantities)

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

                        ud + j uq = (ur + j ui) · (cos(phiref ) − j (sin(phiref )))            (69)

      The following differential equations are being used:
                                                                        !
                                d cos ϕ            ud                       .
                                        =    p                − cos ϕ           Tf e           (70)
                                  dt             ud2 + uq 2
                                                                        !
                                d sin ϕ            uq                       .
                                        =    p                − sin ϕ        Tf e              (71)
                                  dt             ud2 + uq 2

      where Tf e is fixed to 3/F nom.
      The frequency change (in p.u.) is equal to:
                              v
                              u d cos ϕ 2
                              u                          2
                                                    d sin ϕ
                              u                +
                              u       dt              dt       .
                       df e = t              2           2       (2 · π · F nom)               (72)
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
<!-- p.12 -->

        – SOGI proportional gain (input parameter Ksogi)
        – FLL proportional gain (input parameter Gf ll)
     In some cases, the frequency transients when locking the frequency can be very high, and
     therefore a rate limiter has been included in order to limit the estimated frequency. If the
     estimated frequency f e has high transients, a corresponding rate limit in Hz/s (parameter
     rateLimit) can be used in order to provide a ”smoother” transient frequency value to the
     DFT calculation.
     Please note that this option works very well also with unbalanced signals. The frequency
     tracking does not work properly for very strong distorted signals.
    • Fast fourier transformation
     The frequency supplied to the DFT is obtained by a Fast Fourier Transform (FFT) calcula-
     tion (separately for each signal) at the clocked interval.
     The following input parameters need to be defined:
       – Number of samples per period (input parameter samplesP erP eriod)
        – Number of samples for FFT window (input parameter samplesP erW indow)
     The resulting sampling frequency in Hz, with which the calculation buffer is filled at de-
     fined intervals, is obtained using the nominal frequency F nom and the input parameter
     samplesP erP eriod as:

                               samplingF req = F nom · samplesP erP eriod                   (73)

     The resulting FFT window length in s of the buffer used in the calculation is obtained using
     the nominal frequency F nom as:

                                                  samplesP erW indow
                               windowLength =                                               (74)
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
                           clockP eriod =                                                   (75)
                                            samplesP erP eriod · F nom

For the PQ measurement device, separately the RMS phasor values of the voltage and the
current signals are measured and then the resulting active and reactive power quantities are
calculated.

The available outputs for the DFT based measurement are presented in Table 4.2.
<!-- p.13 -->

Table 4.2: Digital outputs, RMS phasor and symmetrical components (phase quantities) for
EMT-Simulation

                       Name     Unit   Description
                       pA       p.u.   RMS active power A
                       pB       p.u.   RMS active power B
                       pC       p.u.   RMS active power C
                       qA       p.u.   RMS reactive power A
                       qB       p.u.   RMS reactive power B
                       qC       p.u.   RMS reactive power C
                       p        p.u.   Positive sequence active power
                       q        p.u.   Positive sequence reactive power
                       p2       p.u.   Negative sequence active power
                       q2       p.u.   Negative sequence reactive power
                       p0       p.u.   Zero sequence active power
                       q0       p.u.   Zero sequence reactive power

The available calculation parameters for the DFT based measurement are presented in Table
4.3.

Table 4.3: Calculation quantities, RMS phasor and symmetrical components (phase quantities)
for EMT-Simulation

                       Name     Unit   Description
                       ur:A     p.u.   RMS voltage A, real part
                       ur:B     p.u.   RMS voltage B, real part
                       ur:C     p.u.   RMS voltage C, real part
                       ui:A     p.u.   RMS voltage A, imaginary part
                       ui:B     p.u.   RMS voltage B, imaginary part
                       ui:C     p.u.   RMS voltage C, imaginary part
                       ir:A     p.u.   RMS current A, real part
                       ir:B     p.u.   RMS current B, real part
                       ir:C     p.u.   RMS current C, real part
                       ii:A     p.u.   RMS current A, imaginary part
                       ii:B     p.u.   RMS current B, imaginary part
                       ii:C     p.u.   RMS current C, imaginary part
                       F :A     Hz     Frequency of the voltage signal A
                       F :B     Hz     Frequency of the voltage signal B
                       F :C     Hz     Frequency of the voltage signal C
                       F i:A    Hz     Frequency of the current signal A
                       F i:B    Hz     Frequency of the current signal B
                       F i:C    Hz     Frequency of the current signal C

#### 4.2.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase DFT based measurement are presented in Table 4.5.

Table 4.4: Digital outputs, RMS phasor and symmetrical components (phase quantities) for
EMT-Simulation, single-phase measurement (Number of phases= 1)

                               Name    Unit   Description
                               p       p.u.   RMS active power
                               q       p.u.   RMS reactive power
<!-- p.14 -->

The available calculation parameters for a single-phase DFT based measurement are presented
in Table 4.5.

Table 4.5: Calculation quantities, RMS phasor and symmetrical components (phase quantities)
for EMT-Simulation, single-phase measurement (Number of phases= 1)

                        Name    Unit   Description
                        ur      p.u.   RMS voltage, real part
                        ui      p.u.   RMS voltage, imaginary part
                        ir      p.u.   RMS current, real part
                        ii      p.u.   RMS current, imaginary part
                        F       Hz     Frequency of the voltage signal
                        Fi      Hz     Frequency of the current signal
<!-- p.15 -->

## A References

[1] R. Teodorescu, M. Liserre, and P. Rodriguez. Grid Converters for Photovoltaic and Wind
    Power Systems. Wiley, 2011.
