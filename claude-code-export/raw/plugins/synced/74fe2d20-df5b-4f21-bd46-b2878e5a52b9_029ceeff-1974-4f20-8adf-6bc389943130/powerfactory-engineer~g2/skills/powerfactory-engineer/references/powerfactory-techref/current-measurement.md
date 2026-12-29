# PowerFactory 2025 Technical Reference: Current Measurement (StaImea)

Source: `TechRef_Imeas.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow (p.6)
  - 2.1 Phase quantities outputs (p.6)
  - 2.2 Symmetrical components (p.6)
- 3 RMS-Simulation (p.7)
  - 3.1 Balanced (p.7)
    - 3.1.1 Phase quantities (p.7)
    - 3.1.2 Symmetrical components (p.7)
  - 3.2 Unbalanced (p.7)
    - 3.2.1 Phase quantities (p.7)
    - 3.2.2 Symmetrical components (p.8)
- 4 EMT-Simulation (p.10)
  - 4.1 Instantaneous values (phase quantities) (p.10)
    - 4.1.1 Single-phase measurement (Number of phases=1) (p.10)
  - 4.2 True RMS amplitude values (phase quantities) (p.10)
    - 4.2.1 Single-phase measurement (Number of phases=1) (p.11)
  - 4.3 RMS phasor and symmetrical components (phase quantities) (p.11)
    - 4.3.1 Single-phase measurement (Number of phases=1) (p.13)
  - 4.4 Alpha, beta and gamma components (p.14)
    - 4.4.1 Single-phase measurement (Number of phases=1) (p.15)
- References (p.15)

---
<!-- p.4 -->

## 1 General Description

The Current Measurement Device (StaImea) can be used to measure the current flow at a
cubicle of any element, which is connected to a terminal/busbar. The measured current can
then be fed into a controller. The reference ”Measurement Location” defines the cubicle at which
the current is measured. If no measurement location is set, the current measurement element
should be placed inside a cubicle, which then defines automatically the measured location.

The direction (sign) of the current flow is depending on the element and its connection point.
For loads, motors and passive elements (lines, transformers, etc.) the current flow is always
defined in load orientation (in the direction of the active power flow). This means the current
is always flowing out of the terminal into the element. For sources, e.g. generators, external
network, current and voltage sources, etc... the current is in generator orientation and thus out
of the element in the direction to the connected bus.

AC, DC and BI-phase system types can be measured by the StaImea element. Also, Number
of phases option is available in the StaImea:

    • if Number of phases =3, not only three-phase, but also two-phase and single-phase ele-
      ments can be measured (the non-relevant outputs are then set to 0).
    • if Number of phases = 1, the measured quantities a, b, c or n can be selected by the
      appropriate Measured Phase.

The outputs of the measurement device can be selected to be phase or transformed quantities
(symmetrical components for LF and RMS calculations and αβγ components for the EMT):

    • Phase quantities, depending on the selection of the p.u. values three different options are
      available:
        – Equivalent to kA values, where the p.u. output value corresponds to the value in kA,
         – Based on current rating of connected element where the p.u. output is based on
           current rating of the connected element, and
         – Based on user-defined current where the p.u. output is calculated using the Inom
           input parameter as base value.
    • Transformed quantities, depending on the selection of the p.u. values there are three
      different options:
         – Based on 1 MVA and nominal voltage, where the p.u. output is based on 1 kA,
         – Based on current rating of connected element where the p.u. output is based on
           current rating of the connected element, and
         – Based on user-defined current where the p.u. output is calculated using the Inom
           input parameter as base value.

For the EMT calculation, options are also available to measure RMS quantities. This option can
be selected on the EMT page and is supported for phase quantities measurements.

The current magnitudes (i, i2, i0, ...) are calculated by using the real and imaginary part of the
corresponding current as follows:
                                               p
                                           i = ir2 + ii2                                        (1)

If an element and its controller models are using an A-stable integration algorithm, the con-
nected measurement device should also use this algorithm, thus the flag ’iAstabint’ on the
RMS-simulation page should be selected.
<!-- p.5 -->

The output signals and transformation equations of the StaImea element are documented in the
following sections.
<!-- p.6 -->

## 2 Load Flow

### 2.1 Phase quantities outputs

The phase quantities output signals available for the Load Flow calculation are identical to the
output signals presented in the RMS-Simulation. Please refer to section 3 for more information.

### 2.2 Symmetrical components

The symmetrical components output signals available for the Load Flow calculation are identical
to the output signals presented in the RMS-Simulation. Please refer to Section 3 for more
information.
<!-- p.7 -->

## 3 RMS-Simulation

The equations for balanced and unbalanced RMS simulation are described in the following
subsections.

### 3.1 Balanced

From the balanced RMS-Simulation, the real and imaginary part of the positive-sequence cur-
rent are available. Based on these currents, also additional current quantities can be calculated.

#### 3.1.1 Phase quantities

The available measurement outputs are presented in Table 3.1.

               Table 3.1: Outputs, Phase quantities for Balanced RMS-Simulation

                    Name        Unit   Description
                    i1r         p.u.   Positive sequence current, real part
                    i1i         p.u.   Positive sequence current, imaginary part

    • For DC systems, only one signal is available i1r (i1i = 0).

#### 3.1.2 Symmetrical components

The available outputs for a measurement at a single terminal are presented in Table 3.2.

           Table 3.2: Outputs, Symmetrical components for Balanced RMS-Simulation

                    Name        Unit   Description
                    ir          p.u.   Positive sequence current, real part
                    ii          p.u.   Positive sequence current, imaginary part
                    i           p.u.   Positive sequence current, magnitude

    • For DC systems, only one signal is available ir (ii = 0).

### 3.2 Unbalanced

From the unbalanced RMS-Simulation, the real and imaginary parts currents (ia , ib and ic ) are
available to the measurement device. Using these available currents, also additional quantities
like the positive-, negative-, and zero-sequence currents can be calculated.

The unbalanced measurement depends on the No. of Phases option (parameter nphase).

#### 3.2.1 Phase quantities

The available measurement outputs are presented in Table 3.3.
<!-- p.8 -->

              Table 3.3: Outputs, Phase quantities for Unbalanced RMS-Simulation

                         Name          Unit    Description
                         ii A          p.u.    Current, phase a, imaginary part
                         ir B          p.u.    Current, phase b, real part
                         ii B          p.u.    Current, phase b, imaginary part
                         ir C          p.u.    Current, phase c, real part
                         ii C          p.u.    Current, phase c, imaginary part

##### 3.2.1.1 Single-phase measurement (Number of phases=1)

The available measurement outputs are presented in Table 3.4.

Table 3.4: Outputs, Phase quantities for Unbalanced RMS-Simulation, single-phase measure-
ment

                           Name         Unit    Description
                           ir           p.u.    Phase current, real part
                           ii           p.u.    Phase current, imaginary part

#### 3.2.2 Symmetrical components

In the case of a three-phase system, the Symmetrical components are the real and imaginary
parts and magnitude of the positive-, negative- and zero-sequence current that are calculated
using the symmetrical components transformation. Similar transformation is being used for the
two-phase system (modal components transformation).

The available measurement outputs are presented in Table 3.5.

          Table 3.5: Outputs, Symmetrical components for Unbalanced RMS-Simulation

                   Name         Unit    Description
                   ir           p.u.    Positive sequence current, real part
                   ii           p.u.    Positive sequence current, imaginary part
                   i            p.u.    Positive sequence current, magnitude
                   i2r          p.u.    Negative sequence current, real part
                   i2i          p.u.    Negative sequence current, imaginary part
                   i2           p.u.    Negative sequence current, magnitude
                   i0r          p.u.    Zero sequence current, real part
                   i0i          p.u.    Zero sequence current, imaginary part
                   i0           p.u.    Zero sequence current, magnitude

The output currents for three-phase unbalanced RMS simulation are calculated depending on
the phase technology of the element as follows:
<!-- p.9 -->

    • 3-phase system (using symmetrical components transformation)
                                               √ !                 √ ! !
                               1           1     3           1       3
                    ir + j ii = · ia + − + j         · ib + − − j      · ic                   (2)
                               3           2    2            2      2
                                               √ !                 √ ! !
                               1           1     3           1       3
                  i2r + j i2i = · ia + − − j         · ib + − + j      · ic                   (3)
                               3           2    2            2      2
                                     1
                     i0r + j i0i =     · (ia + ib + ic )                                      (4)
                                     3

    • BI-phase system (180◦ ):
                                                          1
                                              ir + j ii =   · (ia − ib )                      (5)
                                                          2
                                            i2r + j i2i = 0                                   (6)
                                                          1
                                            i0r + j i0i = · (ia + ib )                        (7)
                                                          2

    • 2-phase system (120◦ ):
                                                          1
                                            ir + j ii = √ · (ia − ib )                        (8)
                                                           3
                                          i2r + j i2i = 0                                     (9)
                                                          1
                                          i0r + j i0i = √ · (ia + ib )                      (10)
                                                           3

    • Single-phase (Number of phases= 3):
      The current is set (transformation is not used) to the complex current i available from the
      RMS-Simulation as follows:

                                                   ir + j ii = i                            (11)

    • For DC systems, only one signal is available ir (ii = 0).

##### 3.2.2.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase measurement (Number of phases= 1) are presented
in Table 3.6.

Table 3.6: Outputs, Symmetrical components for Unbalanced RMS-Simulation, single-phase
measurement

                                Name      Unit     Description
                                ir        p.u.     Current, real part
                                ii        p.u.     Current, imaginary part
                                i         p.u.     Current, magnitude

    • Single-phase measurement (Number of phases= 1):
      The current is set (transformation is not used) to the complex current i available from the
      RMS-Simulation for the selected measured phase (a, b, c, or n) as follows:

                                                   ir + j ii = i                            (12)
<!-- p.10 -->

## 4 EMT-Simulation

From the EMT-Simulation, the currents ia , ib and ic are available to the measurement device.
Using these currents, additional quantities like the alpha, beta and gamma components of the
current can be calculated.

The output signals available for the EMT-Simulation are described in the following subsections.

### 4.1 Instantaneous values (phase quantities)

The available measurement outputs are presented in Table 4.1.

         Table 4.1: Outputs, Instantaneous values (phase quantities) for EMT-Simulation

                                    Name     Unit       Description
                                    iA       p.u.       Current, phase a
                                    iB       p.u.       Current, phase b
                                    iC       p.u.       Current, phase c

#### 4.1.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase measurement are presented in Table 4.2.

Table 4.2: Outputs, Instantaneous values (phase quantities) for EMT-Simulation, single-phase
measurement

                                     Name        Unit    Description
                                     i           p.u.    Phase current

### 4.2 True RMS amplitude values (phase quantities)

The measurement device measuring true RMS values is a clocked device, for which the follow-
ing input parameters need to be defined:

    • Number of samples per period (input parameter samplesP erP eriod)
    • Calculate (update) outputs every number of samples (input parameter samplesF orU pdate)

The resulting sampling frequency in [Hz] with which the calculation buffer is filled at defined inter-
vals is obtained using the nominal frequency F nom and the input parameter samplesP erP eriod
as:

                           samplingF req = F nom · samplesP erP eriod                            (13)

The output of the measurement device is calculated at constant intervals after the defined num-
ber of samples for updating. The resulting update cycle (parameter clockP eriod) in [s] is:

                                                    samplesF orU pdate
                                clockP eriod =                                                   (14)
                                                 samplesP erP eriod · F nom
<!-- p.11 -->

The calculation of the true RMS amplitudes from the instantaneous values x1 ,x2 , ...xsamplesP erP eriod
is based on the following equation:
                                   s
                                     x21 + x22 + ... + x2samplesP erP eriod
                            RM S =                                                             (15)
                                            samplesP erP eriod

The available outputs for a true RMS value measurement are presented in Table 4.3.

    Table 4.3: Digital outputs, True RMS amplitude values (phase quantities) for EMT-Simulation

                                   Name       Unit    Description
                                   iA         p.u.    RMS current A
                                   iB         p.u.    RMS current B
                                   iC         p.u.    RMS current C

#### 4.2.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase instantaneous values measurement at a single terminal
are presented in Table 4.4.

Table 4.4: Digital outputs, True RMS amplitude values (phase quantities) for EMT-Simulation,
single-phase measurement (Number of phases= 1)

                                    Name       Unit    Description
                                    i          p.u.    RMS current

### 4.3 RMS phasor and symmetrical components (phase quantities)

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

                         ud + j uq = (ur + j ui) · (cos(phiref ) − j (sin(phiref )))             (16)

        The following differential equations are being used:
                                                                          !
                                  d cos ϕ             ud                      .
                                          =    p                − cos ϕ           Tf e           (17)
                                    dt             ud2 + uq 2
                                                                          !
                                  d sin ϕ             uq                      .
                                          =    p                − sin ϕ        Tf e              (18)
                                    dt             ud2 + uq 2

        where Tf e is fixed to 3/F nom.
<!-- p.12 -->

      The frequency change (in p.u.) is equal to:
                              v
                              u d cos ϕ 2
                              u                          2
                                                    d sin ϕ
                              u                +
                              u       dt              dt       .
                       df e = t              2           2       (2 · π · F nom)             (19)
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
    • Fast fourier transformation
      The frequency supplied to the DFT is obtained by a Fast Fourier Transform (FFT) calcula-
      tion (separately for each signal) at the clocked interval.
      The following input parameters need to be defined:
        – Number of samples per period (input parameter samplesP erP eriod)
         – Number of samples for FFT window (input parameter samplesP erW indow)
      The resulting sampling frequency in Hz, with which the calculation buffer is filled at de-
      fined intervals, is obtained using the nominal frequency F nom and the input parameter
      samplesP erP eriod as:

                                samplingF req = F nom · samplesP erP eriod                   (20)

      The resulting FFT window length in s of the buffer used in the calculation is obtained using
      the nominal frequency F nom as:

                                                   samplesP erW indow
                                windowLength =                                               (21)
                                                 samplesP erP eriod · F nom

      Using a moving FFT on the buffer gives us the frequency of the signal with which the DFT
      is executed.
      Please note that this method has a limited bandwidth and may produce inaccurate results
      if the frequency deviates from the nominal frequency by more than ±10%.

The outputs are updated at constant intervals defined by the parameter Calculate outputs ev-
ery (input parameter samplesF orU pdate) which defines after how many samples the DFT is
<!-- p.13 -->

calculated (and outputs are updated). The resulting update cycle (parameter clockP eriod) in s
is:
                                                    samplesF orU pdate
                                clockP eriod =                                            (22)
                                                 samplesP erP eriod · F nom

The available outputs for the DFT based measurement are presented in Table 4.5.

Table 4.5: Digital outputs, RMS phasor and symmetrical components (phase quantities) for
EMT-Simulation

                   Name         Unit     Description
                   iA           p.u.     RMS current A
                   iB           p.u.     RMS current B
                   iC           p.u.     RMS current C
                   ir A         p.u.     RMS current, phase A, real part
                   ii A         p.u.     RMS current, phase A, imaginary part
                   ir B         p.u.     RMS current, phase B, real part
                   ii B         p.u.     RMS current, phase B, imaginary part
                   ir C         p.u.     RMS current, phase C, real part
                   ii C         p.u.     RMS current, phase C, imaginary part
                   i1           p.u.     Positive sequence current
                   i2           p.u.     Negative sequence current
                   i0           p.u.     Zero sequence current
                   i1r          p.u.     Positive sequence current, real part
                   i2r          p.u.     Negative sequence current, real part
                   i0r          p.u.     Zero sequence current, real part
                   i1i          p.u.     Positive sequence current, imaginary part
                   i2i          p.u.     Negative sequence current, imaginary part
                   i0i          p.u.     Zero sequence current, imaginary part

The available calculation quantities for the DFT based measurement are presented in Table 4.6.

Table 4.6: Calculation quantities, RMS phasor and symmetrical components (phase quantities)
for EMT-Simulation

                     Name         Unit    Description
                     phii A       rad     Current angle, phase a
                     phii B       rad     Current angle, phase b
                     phii C       rad     Current angle, phase c
                     phii0        rad     Zero-sequence current angle
                     phii1        rad     Positive-sequence current angle
                     phii2        rad     Negative-sequence current angle
                     F :A         Hz      Frequency of the current signal phase A
                     F :B         Hz      Frequency of the current signal phase B
                     F :C         Hz      Frequency of the current signal phase C

#### 4.3.1 Single-phase measurement (Number of phases=1)

The available outputs for a single-phase DFT based measurement are presented in Table 4.7.
<!-- p.14 -->

Table 4.7: Digital outputs, RMS phasor and symmetrical components (phase quantities) for
EMT-Simulation, single-phase measurement (Number of phases= 1)

                            Name       Unit    Description
                            i          p.u.    RMS current
                            ir         p.u.    RMS current, real part
                            ii         p.u.    RMS current, imaginary part

The available calculation quantities for a single-phase DFT based measurement are presented
in Table 4.8.

Table 4.8: Calculation quantities, RMS phasor and symmetrical components (phase quantities)
for EMT-Simulation, single-phase measurement (Number of phases= 1)

                            Name     Unit     Description
                            F        Hz       Frequency of the current signal
                            phii     rad      Current angle

### 4.4 Alpha, beta and gamma components

The alpha, beta and gamma current components are calculated using the Clarke transformation.

The available measured outputs are presented in Table 4.9.

 Table 4.9: Outputs, Alpha, beta and gamma components for EMT-Simulation, single terminal

           Name      Unit       Description
           ir        p.u.       Current, alpha-component
           ii        p.u.       Current, beta-component
           i         p.u.       Current, magnitude (using the alpha and beta component)
           i0        p.u.       Current, gamma-component

                                                                            √
A symmetrical three-phase current
                                √ with an RMS-value of 1kA (peak value of 2 kA) will result
in a current with a magnitude of ir2 + ii2 = 1p.u., assuming a rated current of 1kA. Hence,
the output of RMS- and EMT-simulation is compatible, which is important for models that shall
be used in both simulation modes.

The output currents for the EMT simulation are calculated depending on the phase technology
of the terminal as follows:

    • 3-phase system:
      The phase currents are transformed using the αβγ transformation:
                                                 1
                                        ir = iα =  · (2 · ia − ib − ic )                  (23)
                                                 3
                                                 1 √             √
                                        ii = iβ = · ( 3 · ib − 3 · ic )                   (24)
                                                 3
                                                 1
                                        i0 = iγ = · (ia + ib + ic )                       (25)
<!-- p.15 -->

    • BI-phase system (180◦ ):
                                                1
                                           ir =   · (ia − ib )                              (26)
                                                2
                                           ii = 0                                           (27)
                                                1
                                           i0 = · (ia + ib )                                (28)
                                                2

    • 2-phase system (120◦ ):
                                                 1
                                          ir = √ · (ia − ib )                               (29)
                                                  3
                                          ii = 0                                            (30)
                                                 1
                                          i0 = √ · (ia + ib )                               (31)
                                                  3

    • Single-phase (Number of phases= 3):
        The current is set (transformation is not used) to the current i available from the EMT-
        Simulation as follows:

                                                  ir = iu                                   (32)
                                                  ii = 0                                    (33)
                                                  i0 = 0                                    (34)

    • For DC systems, only one signal is available ir (ii = 0, i0 = 0).

#### 4.4.1 Single-phase measurement (Number of phases=1)

## References

The available outputs for a single-phase measurement (Number of phases= 1) are presented
in Table 4.10.

Table 4.10: Outputs, Alpha, beta and gamma components for EMT-Simulation, single-phase
measurement

                                Name    Unit   Description
                                ir      p.u.   Current
                                ii      p.u.   Current (set to 0)
                                i       p.u.   Current, magnitude

    • Single-phase measurement (Number of phases= 1):
        The current is set (transformation is not used) to the current iphase available from the
        EMT-Simulation for the selected measured phase (a, b, c, or n) as follows:

                                               ir = iphase                                  (35)
                                               ii = 0                                       (36)
