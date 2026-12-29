# PowerFactory 2025 Technical Reference: Measurement Block (RelMeasure, TypMeasure)

Source: `TechRef_RelMeasure.pdf`, DIgSILENT PowerFactory 2025, 16 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Measurement Type Input (TypMeasure) (p.4)
  - 2.1 Basic Data (p.4)
  - 2.2 EMT Simulation (p.4)
    - 2.2.1 Analogue Measurement (p.4)
    - 2.2.2 Digital Measurement (p.5)
  - 2.3 Transformed quantities outputs (p.7)
- 3 Measurement Element Input (RelMeasure) (p.7)
- 4 Calculation Models (p.8)
  - 4.1 Single-phase measurement (p.8)
    - 4.1.1 Current (p.8)
    - 4.1.2 Voltage (p.8)
  - 4.2 3-phase measurement (p.9)
    - 4.2.1 Current (p.9)
    - 4.2.2 Voltage (p.10)
  - 4.3 6-phase measurement (p.11)
    - 4.3.1 Current (p.12)
    - 4.3.2 Voltage (p.13)

---
<!-- p.4 -->

## 1 General Description

The Measurement block is used to calculate the RMS values and sequence components of
current and voltage. The block receives the inputs from a Ct and / or a Vt block. The function
performed by a Measurement block will depend on whether a static or a dynamic simulation is
being carried out. For the dynamic simulation it can be selected between analogue and digital
measurement.

Depending on the combination of measurement selection, number of phases and kind of mea-
surement, different calculation models are available. The following sections describe the models
and combinations for each.

## 2 Measurement Type Input (TypMeasure)

### 2.1 Basic Data

The No. Phases (e:iphases) defines the number of output loops available. Current and voltage
measurement can be enabled separately.

The nominal current and voltage ranges (e:rInom and e:rUnom) are mandatory if the corre-
sponding measurement is enabled. The additional Current Scaling range (e:rIs) can be used to
model LVCB rating plugs.

For 3- and 6-phase measurements, the zero sequence treatment can be defined to one of the
following:

    • Measured: The zero sequence will be taken from the corresponding zero sequence input
      signal;
    • Calculated: The zero sequence will be calculated from the three phase input signals;
    • User-defined: The selection can be made in the element (see Section 3).

The selection can be made separately for current (e:icalI0) and voltage (e:icalU0) measurement.

For a 3-phase measurement, an additional selection whether the output loops are “Phase-
phase” or “Phase-earth” can be made. The selection can be made separately for current and
voltage measurement.

### 2.2 EMT Simulation

For dynamic simulations an analogue measurement is selected by definition of the “Measuring
time”. A digital measurement can be selected by activating the check box “RMS calculation”.

#### 2.2.1 Analogue Measurement

A 2nd order analogue filter is used if the check box “RMS calculation” is not activated. The
algorithm executed by the transfer procedure each simulation step is using two internal variables
(S1 , S2 ) and their derivative (S1′ , S2′ ):
<!-- p.5 -->

The 1st and 2nd internal variable derivative calculated to

                                                              
                                  S1′ (n) = 2πf v(n) − v(n − 1) .                                  (1)

    Where:

         v(n) is the input value read during the n step of the simulation.

         f is the system frequency.

The 2nd internal variable derivative S2′ is calculated under consideration of the filter time constant
Tf :

                                               v(n) − S1 (n) − S2 (n)
                                   S2′ (n) =                          .                            (2)
                                                        Tf

The filter output value vout is calculated for every n step of the simulation:

                                                   √
                                                     2 S2 (n)
                                       vout (n) = q                                                (3)
                                                    1 + w2 Tf2

#### 2.2.2 Digital Measurement

For the digital measurement, the RMS calculation method (e:idftenabled) determines which
algorithm type is used to calculated the RMS values. For this purpose, the combo box shows
four items: “Integral”, “FFT”, “DFT” and “Cosine”.

The number of calculation samples of the input signal given during each cycle is defined in the
field “RMS calculation samples”. This value is used by the “Integral” and the “FFT” algorithms.

For the RMS calculation methods “DFT” and “Cosine”, the harmonic order (e:dftharmonic) can
also be defined with a value > 0. Only the harmonic specified in the parameter is extracted from
the input samples. The parameter last harmonic (e:fftlastharm) define the last harmonic which
is extracted from the input current and voltage samples by the “FFT” algorithm. A value > 0 may
be entered. The specified harmonic parameter is the higher harmonic extracted from the input
samples.

Integral Method
When v(t) is sampled, the resulting sample values are denoted by v(n). Since v(k) represents
sampled values with a fixed sample rate of N samples per cycle of sinusoidal value. The
“Integral” method calculates the RMS magnitude as follows.

                                            v
                                            u           n
                                            u1          X
                                    V (n) = t                   v(k)2                              (4)
                                              N
                                                     k=n−N +1

    Where:

         V (n) is the RMS value.
<!-- p.6 -->

         N defines the number of RMS calculation samples per cycle (e:meassamples).

         v(k) is the input value of a series of samples.

The integral method can only calculate magnitudes and therefore cannot differentiate between
real and imaginary parts. The calculated magnitude is assigned to the real part of the signal.
The imaginary part is kept at zero. Therefore, a transformation of the output quantities using
the symmetrical components transformation in positive- and negative-sequence value is not
possible.

Discrete Fourier Transform
The sinusoidal form of a value v(t) with the angular frequency ω = 2πf can be described with a
cosine function:

                                       v(t) = v̂ cos(ωt + φv ) .                                 (5)

This can be expanded as:

                                                                       
                           v(t) = v̂ cos(ωt) sin(φv ) + cos(φv ) sin(ωt) .                       (6)

The iscrete Fourier Transform can be defined by the following equations:

                                               n                     
                                      2        X                    k
                              Re{v} =                   v(k) sin 2π
                                      N                             N
                                             k=n−N +1
                                                                                                 (7)
                                               n                     
                                      2        X                    k
                              Im{v} =                   v(k) cos 2π
                                      N                             N
                                             k=n−N +1

Applying these equations to the original signal equation results in the following expressions:

                                         Re{V } = v̂ cos(φv )
                                                                                                 (8)
                                         Im{V } = v̂ sin(φv )

The magnitude of the signal phasor can be calculated by the following equation:

                                             p
                                     V =      Re{V }2 + Im{V }2                                  (9)

The phase angle of the signal phasor can be calculated by the following equation:

                                                          
                                                    Im{V }
                                        φ = arctan                                           (10)
                                                    Re{V }

With these definitions, the Discrete Fourier Transform calculation is able to convert the sinu-
soidal voltage wave shape to a phasor. For each input quantity the measurement will output 3
values:
<!-- p.7 -->

    • the magnitude (also described as instantaneous RMS),

    • the real component of the RMS phasor and
    • the imaginary component of the RMS phasor.

Fast Fourier Transform
If the number of samples per cycle is great and equal to 2n it could be interesting to use a Fast
Fourier Transform (FFT) algorithm instead of the normal DFT method.

Cosine Filter
Another approach as the Fourier transformation is to only use the coefficients from the cosine
with the second signal being the cosine value from the calculation 90 electrical degrees previ-
ous.

### 2.3 Transformed quantities outputs

In the case of the three-phase system, the transformed quantities outputs are the real and
imaginary parts and magnitude of the positive-, negative- and zero-sequence voltage that are
calculated using the symmetrical components transformation. For example of voltage the trans-
formed quantities outputs are calculated as:
                                  1
                U0 r + j U0 i =     · (U a + U b + U c )
                                  3
                                                     √ !               √ !      !
                               1                 1     3           1     3
                U1 r + j U1 i = ·      Ua +     − +j     · Ub +   − −j     · Uc             (11)
                               3                 2    2            2    2

                                                     √ !               √ !      !
                               1                 1     3           1     3
                U2 r + j U2 i = ·      Ua +     − +j     · Ub +   − −j     · Uc
                               3                 2    2            2    2

The sequence components for current are also calculated with symmetrical components trans-
formation.

## 3 Measurement Element Input (RelMeasure)

The nominal current and the nominal voltage can be selected from the range of settings defined
by parameters in the measurement type. The same applies to the current setting (e:Is). For the
zero sequence value it can be selected between directly measuring or calculate with a check
box in the measurement type dialogue or in the measurement element dialogue when it be
selected “user defined” in the measurement type dialogue.
<!-- p.8 -->

## 4 Calculation Models

For the different number of phases

    • Single-phase,
    • 3-phases and

    • 6-phases

a measurement for current, voltage and their combination is available.

### 4.1 Single-phase measurement

This measurement type provides for a single phase the current or / and voltage RMS value
calculated using the real and imaginary values.

#### 4.1.1 Current

                 Table 4.1: Parameters of the single-phase current measurement

                        Parameter        Description                  Unit
                        Inom             Nominal Current              sec.A
                        Is               Current Setting              p.u.

Table 4.2: Input signals of the single-phase current measurement for use in load flow and short-
circuit calculations

                        Signal           Description                  Unit
                        wIr              Current, Real part           sec.A
                        wIi              Current, Imaginary part      sec.A

Table 4.3: Input signal of the single-phase current measurement for RMS and EMT simulations

                        Signal           Description                  Unit
                        wIr              Current, Real part           sec.A

              Table 4.4: Output signals of the single-phase current measurement

                        Signal           Description                  Unit
                        I                Current, Magnitude           sec.A
                        Ir               Current, Real part           sec.A
                        Ii               Current, Imaginary part      sec.A

#### 4.1.2 Voltage

                   Table 4.5: Parameter of the single-phase voltage measurement

                        Parameter        Description                  Unit
                        Unom             Nominal Voltage              sec.V
<!-- p.9 -->

Table 4.6: Input signals of the single-phase voltage measurement for use in load flow and short-
circuit calculations

                      Signal             Description                  Unit
                      wUr                Voltage, Real part           sec.V
                      wUi                Voltage, Imaginary part      sec.V

Table 4.7: Input signal of the single-phase voltage measurement for RMS and EMT simulations

                      Signal             Description                  Unit
                      wUr                Voltage, Real part           sec.V

              Table 4.8: Output signals of the single-phase voltage measurement

                      Signal             Description                  Unit
                      U                  Voltage, Magnitude           sec.V
                      Ur                 Voltage, Real part           sec.V
                      Ui                 Voltage, Imaginary part      sec.V

### 4.2 3-phase measurement

This measurement type provides in a 3 phase system the current and / or voltage RMS values
for every loop and the sequence components. It can be selected phase-earth and phase-phase
loop for current and voltage. The phase-phase values (Vpp ) are calculated with phase-earth
values (Vpe ) as follows:

                                         Vpp a = Vpe a − Vpe b

                                         Vpp b = Vpe b − Vpe c                              (12)

                                         Vpp c = Vpe c − Vpe a

The current measurement can also calculate the greater between the phase current RMS sig-
nals and return this in a separate output signal (“Imax”).

#### 4.2.1 Current

                   Table 4.9: Parameters of the 3-phase current measurement

                    Parameter         Description                       Unit
                    Inom              Nominal Current                   sec.A
                    Is                Current Setting                   p.u.
                    calcI0            Calculate I0
                    usedLoopCurrent   Current Loop

Table 4.10: Input signals of the 3-phase current measurement for use in load flow and short-
circuit calculations

                    Signal            Description                       Unit
                    wIr A             Current, Real part A              sec.A
                    wIi A             Current, Imaginary part A         sec.A
<!-- p.10 -->

Table 4.10: Input signals of the 3-phase current measurement for use in load flow and short-
circuit calculations

                     Signal            Description                         Unit
                     wIr B             Current, Real Part B                sec.A
                     wIi B             Current, Imaginary part B           sec.A
                     wIr C             Current, Real part C                sec.A
                     wIi C             Current, Imaginary part C           sec.A
                     wI0x3r            3*I0, Real part                     sec.A
                     wI0x3i            3*I0, Imaginary part                sec.A

 Table 4.11: Input signals of the 3-phase current measurement for RMS and EMT simulations

                     Signal            Description                         Unit
                     wIr A             Current, Real part A                sec.A
                     wIr B             Current, Real Part B                sec.A
                     wIr C             Current, Real part C                sec.A
                     wI0x3r            3*I0, Real part                     sec.A

                  Table 4.12: Output signals of the 3-phase current measurement

                     Signal            Description                         Unit
                     IA                Current, Magnitude A                sec.A
                     Ir A              Current, Real part A                sec.A
                     Ii A              Current, Imaginary part A           sec.A
                     IB                Current, Magnitude B                sec.A
                     Ir B              Current, Real part B                sec.A
                     Ii B              Current, Imaginary part B           sec.A
                     IC                Current, Magnitude C                sec.A
                     Ir C              Current, Real part C                sec.A
                     Ii C              Current, Imaginary part C           sec.A
                     Imax              Max. Current, Magnitude             sec.A
                     I0                Zero Seq. Current, Magnitude        sec.A
                     I0r               Zero Seq. Current, Real part        sec.A
                     I0i               Zero Seq. Current, Imaginary part   sec.A
                     I0x3              3*I0, Magnitude                     sec.A
                     I0x3r             3*I0, Real part                     sec.A
                     I0x3i             3*I0, Imaginary part                sec.A
                     I1                I1, Magnitude                       sec.A
                     I1r               I1, Real part                       sec.A
                     I1i               I1, Imaginary part                  sec.A
                     I2                I2, Magnitude                       sec.A
                     I2r               I2, Real part                       sec.A
                     I2i               I2, Imaginary part                  sec.A
                     I2x3              3*I2, Magnitude                     sec.A
                     I2x3r             3*I2, Real part                     sec.A
                     I2x3i             3*I2, Imaginary part                sec.A

#### 4.2.2 Voltage

                   Table 4.13: Parameters of the 3-phase voltage measurement

                     Parameter         Description                         Unit
                     Unom              Nominal Voltage                     sec.V
                     calcU0            Calculate U0
                     usedLoopVoltage   Voltage Loop
<!-- p.11 -->

Table 4.14: Input signals of the 3-phase voltage measurement for use in load flow and short-
circuit calculations

                    Signal            Description                         Unit
                    wUr A             Voltage, Real part A                sec.V
                    wUi A             Voltage, Imaginary part A           sec.V
                    wUr B             Voltage, Real Part B                sec.V
                    wUi B             Voltage, Imaginary part B           sec.V
                    wUr C             Voltage, Real part C                sec.V
                    wUi C             Voltage, Imaginary part C           sec.V
                    wU0x3r            3*U0, Real part                     sec.V
                    wU0x3i            3*U0, Imaginary part                sec.V

 Table 4.15: Input signals of the 3-phase voltage measurement for RMS and EMT simulations

                    Signal            Description                         Unit
                    wUr A             Voltage, Real part A                sec.V
                    wUr B             Voltage, Real Part B                sec.V
                    wUr C             Voltage, Real part C                sec.V
                    wU0x3r            3*U0, Real part                     sec.V

                Table 4.16: Output signals of the 3-phase voltage measurement

                    Signal            Description                         Unit
                    UA                Voltage, Magnitude A                sec.V
                    Ur A              Voltage, Real part A                sec.V
                    Ui A              Voltage, Imaginary part A           sec.V
                    UB                Voltage, Magnitude B                sec.V
                    Ur B              Voltage, Real part B                sec.V
                    Ui B              Voltage, Imaginary part B           sec.V
                    UC                Voltage, Magnitude C                sec.V
                    Ur C              Voltage, Real part C                sec.V
                    Ui C              Voltage, Imaginary part C           sec.V
                    U0                Zero Seq. Voltage, Magnitude        sec.V
                    U0r               Zero Seq. Voltage, Real part        sec.V
                    U0i               Zero Seq. Voltage, Imaginary part   sec.V
                    U0x3              3*U0, Magnitude                     sec.V
                    U0x3r             3*U0, Real part                     sec.V
                    U0x3i             3*U0, Imaginary part                sec.V
                    U1                U1, Magnitude                       sec.V
                    U1r               U1, Real part                       sec.V
                    U1i               U1, Imaginary part                  sec.V
                    U2                U2, Magnitude                       sec.V
                    U2r               U2, Real part                       sec.V
                    U2i               U2, Imaginary part                  sec.V
                    U2x3              3*U2, Magnitude                     sec.V
                    U2x3r             3*U2, Real part                     sec.V
                    U2x3i             3*U2, Imaginary part                sec.V

### 4.3 6-phase measurement

This measurement type provides in a 3 phases system additionally the phase-phase current
and the phase-phase voltage RMS values and instantaneous values (real part and imaginary
part). The greater between the phase-earth current RMS signals is returned in a separated
output signal(“Imax”). This measurement type provides a whole set of phase-phase current and
voltage signals.
<!-- p.12 -->

#### 4.3.1 Current

                  Table 4.17: Parameters of the 6-phase current measurement

                    Parameter         Description                             Unit
                    Inom              Nominal Current                         sec.A
                    Is                Current Setting                         p.u.
                    calcI0            Calculate I0

Table 4.18: Input signals of the 6-phase current measurement for use in load flow and short-
circuit calculations

                    Signal            Description                             Unit
                    wIr A             Current, Real part A                    sec.A
                    wIi A             Current, Imaginary part A               sec.A
                    wIr B             Current, Real Part B                    sec.A
                    wIi B             Current, Imaginary part B               sec.A
                    wIr C             Current, Real part C                    sec.A
                    wIi C             Current, Imaginary part C               sec.A
                    wI0x3r            3*I0, Real part                         sec.A
                    wI0x3i            3*I0, Imaginary part                    sec.A

 Table 4.19: Input signals of the 6-phase current measurement for RMS and EMT simulations

                    Signal            Description                             Unit
                    wIr A             Current, Real part A                    sec.A
                    wIr B             Current, Real Part B                    sec.A
                    wIr C             Current, Real part C                    sec.A
                    wI0x3r            3*I0, Real part                         sec.A

                Table 4.20: Output signals of the 6-phase current measurement

                    Signal            Description                             Unit
                    IA                Line-Ground Current, Magnitude A        sec.A
                    Ir A              Line-Ground Current, Real part A        sec.A
                    Ii A              Line-Ground Current, Imaginary part A   sec.A
                    IB                Line-Ground Current, Magnitude B        sec.A
                    Ir B              Line-Ground Current, Real part B        sec.A
                    Ii B              Line-Ground Current, Imaginary part B   sec.A
                    IC                Line-Ground Current, Magnitude C        sec.A
                    Ir C              Line-Ground Current, Real part C        sec.A
                    Ii C              Line-Ground Current, Imaginary part C   sec.A
                    Il A              Line-Line Current, Magnitude A          sec.A
                    Ilr A             Line-Line Current, Real part A          sec.A
                    Ili A             Line-Line Current, Imaginary part A     sec.A
                    Il B              Line-Line Current, Magnitude B          sec.A
                    Ilr B             Line-Line Current, Real part B          sec.A
                    Ili B             Line-Line Current, Imaginary part B     sec.A
                    Il C              Line-Line Current, Magnitude C          sec.A
                    Ilr C             Line-Line Current, Real part C          sec.A
                    Ili C             Line-Line Current, Imaginary part C     sec.A
                    Imax              Max. Current, Magnitude                 sec.A
                    I0                Zero Seq. Current, Magnitude            sec.A
                    I0r               Zero Seq. Current, Real part            sec.A
                    I0i               Zero Seq. Current, Imaginary part       sec.A
                    I0x3              3*I0, Magnitude                         sec.A
                    I0x3r             3*I0, Real part                         sec.A
                    I0x3i             3*I0, Imaginary part                    sec.A
                    I1                I1, Magnitude                           sec.A
                    I1r               I1, Real part                           sec.A
                    I1i               I1, Imaginary part                      sec.A
                    I2                I2, Magnitude                           sec.A
                    I2r               I2, Real part                           sec.A
<!-- p.13 -->

                  Table 4.20: Output signals of the 6-phase current measurement

                     Signal           Description                             Unit
                     I2i              I2, Imaginary part                      sec.A
                     I2x3             3*I2, Magnitude                         sec.A
                     I2x3r            3*I2, Real part                         sec.A
                     I2x3i            3*I2, Imaginary part                    sec.A

#### 4.3.2 Voltage

                   Table 4.21: Parameters of the 6-phase voltage measurement

                     Parameter        Description                             Unit
                     Unom             Nominal Voltage                         sec.V
                     calcU0           Calculate U0

Table 4.22: Input signals of the 6-phase voltage measurement for use in load flow and short-
circuit calculations

                     Signal           Description                             Unit
                     wUr A            Voltage, Real part A                    sec.V
                     wUi A            Voltage, Imaginary part A               sec.V
                     wUr B            Voltage, Real Part B                    sec.V
                     wUi B            Voltage, Imaginary part B               sec.V
                     wUr C            Voltage, Real part C                    sec.V
                     wUi C            Voltage, Imaginary part C               sec.V
                     wU0x3r           3*U0, Real part                         sec.V
                     wU0x3i           3*U0, Imaginary part                    sec.V

 Table 4.23: Input signals of the 6-phase voltage measurement for RMS and EMT simulations

                     Signal           Description                             Unit
                     wUr A            Voltage, Real part A                    sec.V
                     wUr B            Voltage, Real Part B                    sec.V
                     wUr C            Voltage, Real part C                    sec.V
                     wU0x3r           3*U0, Real part                         sec.V

                Table 4.24: Output signals of the 6-phase voltage measurement

                     Signal           Description                             Unit
                     UA               Line-Ground Voltage, Magnitude A        sec.V
                     Ur A             Line-Ground Voltage, Real part A        sec.V
                     Ui A             Line-Ground Voltage, Imaginary part A   sec.V
                     UB               Line-Ground Voltage, Magnitude B        sec.V
                     Ur B             Line-Ground Voltage, Real part B        sec.V
                     Ui B             Line-Ground Voltage, Imaginary part B   sec.V
                     UC               Line-Ground Voltage, Magnitude C        sec.V
                     Ur C             Line-Ground Voltage, Real part C        sec.V
                     Ui C             Line-Ground Voltage, Imaginary part C   sec.V
                     Ul A             Line-Line Voltage, Magnitude            sec.V
                     Ulr A            Line-Line Voltage, Real part            sec.V
                     Uli A            Line-Line Voltage, Imaginary part       sec.V
                     Ul B             Line-Line Voltage, Magnitude            sec.V
                     Ulr B            Line-Line Voltage, Real part            sec.V
                     Uli B            Line-Line Voltage, Imaginary part       sec.V
                     Ul C             Line-Line Voltage, Magnitude            sec.V
                     Ulr C            Line-Line Voltage, Real part            sec.V
                     Uli C            Line-Line Voltage, Imaginary part       sec.V
                     U0               Zero Seq. Voltage, Magnitude            sec.V
                     U0r              Zero Seq. Voltage, Real part            sec.V
                     U0i              Zero Seq. Voltage, Imaginary part       sec.V
<!-- p.14 -->

                Table 4.24: Output signals of the 6-phase voltage measurement

                    Signal            Description                    Unit
                    U0x3              3*U0, Magnitude                sec.V
                    U0x3r             3*U0, Real part                sec.V
                    U0x3i             3*U0, Imaginary part           sec.V
                    U1                U1, Magnitude                  sec.V
                    U1r               U1, Real part                  sec.V
                    U1i               U1, Imaginary part             sec.V
                    U2                U2, Magnitude                  sec.V
                    U2r               U2, Real part                  sec.V
                    U2i               U2, Imaginary part             sec.V
                    U2x3              3*U2, Magnitude                sec.V
                    U2x3r             3*U2, Real part                sec.V
                    U2x3i             3*U2, Imaginary part           sec.V
