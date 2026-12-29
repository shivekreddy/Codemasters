# PowerFactory 2025 Technical Reference: Differential Protection (RelBiasidiff, TypBiasidiff)

Source: `TechRef_RelBiasidiff.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Differential Protection Type (TypBiasidiff) (p.4)
    - 1.1.1 Basic Data (p.4)
    - 1.1.2 Tap (p.4)
    - 1.1.3 Harmonic Blocking (p.4)
  - 1.2 Differential Protection (RelBiasidiff) (p.5)
- 2 Differential Characteristics (p.6)
  - 2.1 Standard (p.6)
  - 2.2 Independent 2nd Slope (p.7)
  - 2.3 All Slopes Independent (p.8)
  - 2.4 Transition Zone (p.9)
  - 2.5 Toshiba (p.10)
  - 2.6 Phase Comparison (p.11)
- 3 Calculation Models (p.12)
  - 3.1 Stabilised Current Comparison (p.12)
  - 3.2 Phase Comparison Differential (p.13)
  - 3.3 Connection Schemes (p.14)
    - 3.3.1 Digital Measurement (p.14)
    - 3.3.2 Analogue Measurement (p.15)
    - 3.3.3 Harmonic Blocking (p.15)

---
<!-- p.4 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the Differential Protection unit for protection devices in PowerFactory.

### 1.1 Differential Protection Type (TypBiasidiff)

The Differential Protection Type defines the general characteristic and available ranges for the
differential protection.

#### 1.1.1 Basic Data

The Type selection defines the number of CT inputs and the type of differential protection mod-
elled. The following options are available:

     • 3ph: stabilised current comparison with three phases per CT input
     • 1ph: stabilised current comparison with one phase per CT input
     • 3ph Phase Comparison: phase comparison with with three phases per CT input
     • 1ph Phase Comparison: phase comparison with with one phase per CT input
     • Restricted Earth Fault: stabilised current comparison with one phase per CT input

For stabilised current comparison types, the Characteristic defines the used differential char-
acteristic. Please refer to Section 2 for a detailed description. The Restraint type defines the
method used to calculate the restraint quantity. Please refer to Section 3 for a detailed descrip-
tion.

For the phase comparison types the characteristic described in Section 2.6 is used.

#### 1.1.2 Tap

The Tap page contains ranges for tap-based inputs, commonly found in SEL devices. Please
refer to Section 1.2 for a detailed description.

#### 1.1.3 Harmonic Blocking

Depending on the application the differential protection can harmonic blocking based on 2nd , 4th
and 5th harmonic order. If any of the three Threshold Ranges (e:rH2threshold, e:rH4threshold
or e:rH5threshold) is entered, harmonic blocking is enabled.

For 3-phase differential types a phase interlock for the harmonic blocking can be defined per
harmonic order. The following interlock modes are available.

     • 1 out of 3: All phases are blocked if at least one phase exceeds the threshold;
     • 2 out of 3: All phases are blocked if at least two phases exceed the threshold;
<!-- p.5 -->

     • Average: All phases are blocked if the average of the three harmonic ratios exceeds the
       threshold.

The configuration supports multi-selection. If more than one interlock mode is configured, the
phase interlock becomes user-configurable in the element. If no option or only the Disabled
option is selected, the phase interlock is disabled.

If the option Harmonic blocking can be disabled (e:ihblckdisav) is enabled, the harmonic block-
ing becomes user-configurable in the element.

If the Disable Harmonic Blocking Range is entered harmonic unblocking is enabled.

### 1.2 Differential Protection (RelBiasidiff)

Depending on the selection made in the type for a particular setting range, the following unit
conversions apply:
                                                                 Isec.A
                                                        Ip.u. =
                                                                 Inom
                                                                 Isec.A
                                                         Itap =
                                                                  tap
                                                                 Isec.A
                                                       IIdif f =
                                                                 Idif f

where:

Ip.u. is the setting in p.u.

Isec.A is the setting in sec.A
Itap is the setting in multiples of tap
IIdif f is the setting in multiples of the differential threshold (not available for the Release Thresh-
       old itself)

Inom is the nominal secondary current in sec.A (e:Inom of the connected measurement)
tap is the set tap value in sec.A. The value is taken from either Tap 1 (e:tap1) on the Taps page
      or from Differential Current (e:Itapr) on the Basic Data page, depending on whichever
      range is non-empty. If both ranges are provided, Tap 1 (e:tap1) is used.

Idif f is the set Release Threshold in sec.A (e:Idiffr)
<!-- p.6 -->

## 2 Differential Characteristics

The following sections provide an overview for different characteristics available for the differ-
ential protection. For simplicity, parameter explanations use p.u. values. Please refer to Sec-
tion 1.2 for the transformation into other input units.

### 2.1 Standard

                         Figure 2.1: Current Comparison Characteristic - Standard

The values indicated in Figure 2.1 are defined as follows:

Id,1 Differential Release in p.u. (e:Idiff )

Id,2 Unrestrained Differential Release in p.u. (e:Idiffunrest)
Ir,1 1st Slope Threshold in p.u. (e:Ipset1)
Ir,2 2nd Slope Threshold in p.u. (e:Ipset2)
α 1st Slope in % (e:Irestrpercent1)

β 2nd Slope in % (e:Irestrpercent2)
<!-- p.7 -->

### 2.2 Independent 2nd Slope

               Figure 2.2: Current Comparison Characteristic - Independent 2nd Slope

The values indicated in Figure 2.2 are defined as follows:

Id,1 Differential Release in p.u. (e:Idiff )
Id,2 Unrestrained Differential Release in p.u. (e:Idiffunrest)
Ir,1 1st Slope Threshold in p.u. (e:Ipset1)

Ir,2 2nd Slope Threshold in p.u. (e:Ipset2)
α 1st Slope in % (e:Irestrpercent1)
β 2nd Slope in % (e:Irestrpercent2)
<!-- p.8 -->

### 2.3 All Slopes Independent

               Figure 2.3: Current Comparison Characteristic - All Slopes Independent

The values indicated in Figure 2.3 are defined as follows:

Id,1 Differential Release in p.u. (e:Idiff )

Id,2 Unrestrained Differential Release in p.u. (e:Idiffunrest)
Ir,1 1st Slope Threshold in p.u. (e:Ipset1)
Ir,2 2nd Slope Threshold in p.u. (e:Ipset2)
α 1st Slope in % (e:Irestrpercent1)

β 2nd Slope in % (e:Irestrpercent2)
<!-- p.9 -->

### 2.4 Transition Zone

                    Figure 2.4: Current Comparison Characteristic - Transition Zone

The values indicated in Figure 2.4 are defined as follows:

Id,1 Differential Release in p.u. (e:Idiff )
Id,2 Unrestrained Differential Release in p.u. (e:Idiffunrest)
Ir,1 1st Slope Threshold in p.u. (e:Ipset1)

Ir,2 2nd Slope Threshold in p.u. (e:Ipset2)
α 1st Slope in % (e:Irestrpercent1)
β 2nd Slope in % (e:Irestrpercent2)

The transition zone between Ir,1 and Ir,2 is determined with a Hermite interpolation, configured
so that the slopes on either end of the transition zone match.
<!-- p.10 -->

### 2.5 Toshiba

                          Figure 2.5: Current Comparison Characteristic - Toshiba

The values indicated in Figure 2.5 are defined as follows:

Id,1 1st slope threshold
                                                                5
                                                       Id,1 =     · DIFI1
                                                                6
       with DIFI1 in p.u. (e:DIFI1)
Id,2 2nd slope threshold
                                                       Id,2 = −2 · DIFI2
       with DIFI2 in p.u. (e:DIFI2)
                              1
α Fixed 1st slope α =           · 100 %
                              6
β Fixed 2nd slope β = 100 %

Note: Stabilised current comparison with one phase per CT input only uses the first slope when
     configured as Toshiba.
<!-- p.11 -->

### 2.6 Phase Comparison

In contrast to other characteristics covered in this section the phase comparison characteristic
is unit-less and shown in the complex plane.

                                 Figure 2.6: Phase Comparison Characteristic

The values indicated in Figure 2.6 are defined as follows:

Ir,1 Restraint Region Radius (e:RestrRadius)
Ir,2 Inner restraint region radius
                                                                 1
                                                       Ir,2 =
                                                                Ir,1

φ Restraint Region Angle in ° (e:RestrAngle)
<!-- p.12 -->

## 3 Calculation Models

This section describes the calculation models and possible connection schemes for a differential
protection unit in PowerFactory. Figure 3.1 shows the schematic connection assumed in the
equations.

                       Figure 3.1: Schematic connection of a differential protection

For readability, the equations below are simplified to single phase and currents are expressed
as complex phasors. For 3-phase differential protection separate Id and Ir calculations are
performed per phase and the input and output signals receive the corresponding phase suffix
(“ A”, “ B” and “ C”). Please refer to Section 3.3 for differential protection using instantaneous
values.

### 3.1 Stabilised Current Comparison

Stabilised current comparison calculates the differential and restraint currents and compare the
resulting working point against the configured characteristic. If the point is above the character-
istic the internal timer starts. Once the timer expires the tripping output activates.

The differential current Id is calculated as follows:
                                                                  N
                                                                  X
                                                  Id = |I d | =        I CT i                   (1)
                                                                  i=

where:

Id is the magnitude of the differential current in sec.A (s:Idiffabs)
I d is the complex differential current in sec.A (s:Irdiff + j · s:Iidiff)
I CT i is the complex current from CTi in sec.A (s:IrCTi + j · s:IiCTi)
<!-- p.13 -->

The restraint current Ir is calculated as follows if the corresponding input signal (s:Istababs) is
not connected, depending on the Restraint Type selected in the type.

     • Average:
                                                                 N
                                                                 X ICT i
                                                          Ir =                                       (2)
                                                                 i=1
                                                                        N

     • Scalar Product:

                                φ1,2 = ̸ (I CT 1 ; −I CT 2 )
                                        q
                                         |I
                                              CT 1 | · |I CT 2 | · cos φ1,2    if     cos φ1,2 ≥ 0
                                  Ir =                                                               (3)
                                        0                                     if     cos φ1,2 < 0

     • Maximum:
                                                  Ir = max (ICT 1 ; . . . ; ICT N )                  (4)

     • Scalar Sum:
                                                                 N
                                                                 X
                                                          Ir =         ICT i                         (5)
                                                                 i=1

where:

Ir is the magnitude of the restraint current in sec.A

ICT i is the current magnitude from CTi in sec.A (s:ICTi)
I CT i is the complex current from CTi in sec.A (s:IrCTi + j · s:IiCTi)

Note: Due to the specialised equation, the Scalar Product restraint calculation can only be
     used with two CTs connected.

### 3.2 Phase Comparison Differential

Phase comparison differential calculates a complex quotient k from the two inputs and compares
it against the characteristic. If the quotient lies outside the characteristic the internal timer starts.
Once the timer expires the tripping output activates.

The complex quotient k is calculated as follows:
                                                              I CT 1
                                                        k=                                           (6)
                                                              I CT 2

where:

k is the complex quotient
I CT i is the complex current from CTi in sec.A (s:IrCTi + j · s:IiCTi)
<!-- p.14 -->

### 3.3 Connection Schemes

All equations in this document are expressed with complex phasors, as almost all calculations,
except the EMT simulations, in PowerFactory use complex phasors. In most cases, differential
protection models will also use complex phasors in EMT simulations, due to the digital filtering
performed by the measurement units. This section illustrates possible signal connections for
differential protection depending on the measurement configuration.

For simplicity, only directly connected measurements are used here. Especially for transformer
differential protection, a CT Adapter (RelCtadapt) may be interposed between measurement
and differential protection. Please refer to the Technical Reference of the adapter for more
information.

It is recommended to use either digital or analogue measurements for all connections. Please
refer to the Techical Reference of the Measurement (RelMeasure) for detailed information about
the configuration of the measurement.

#### 3.3.1 Digital Measurement

When using measurements with digital filtering enabled (e.g DFT), the output of the measure-
ment and therefore the input of the differential protection are complex phasors. This enables
direct calculation of all required quantities, as indicated throughout Section 3. The simplest
possible connection scheme is shown in in Figure 3.2

                         Figure 3.2: Example connection for digital measurements

With digital measurements it is sufficient to connect the signals for magnitude, real, and imagi-
nary part (s:ICTi, s:IrCTi, s:IiCTi). Differential and restraint current will be calculated internally
and used for the calculation.

It is possible to bypass the internal calculation by connecting the input signals for differential
(s:Idiffabs) and/or (s:Istababs). The input signals always take precedence over the internal
calculation.

Note: Phase Comparison Differential units or units with the Restraint Type set to “Scalar Prod-
     uct” must be connected to digital measurements to ensure correct operation.
<!-- p.15 -->

#### 3.3.2 Analogue Measurement

When using measurements without digital filtering enabled, the input for the differential protec-
tion consists of instantaneous values. The general equations can still be used, but an additional
measurement feedback loop is required. This measurement ensures a correct magnitude cal-
culation for the differential current, which would oscillate otherwise.

                       Figure 3.3: Example connection for analogue measurements

With analogue measurements the signals for magnitude and real part must be connected
(s:ICTi, s:IrCTi). In addition, the differential output signal (s:Irdiff ) must be connected to a suit-
ably configured measurement. Its output must connected to the differential current magnitude
input (s:Idiffabs), closing the feedback loop.

The restraint current calculation can be used as is, as it only uses the magnitudes.

#### 3.3.3 Harmonic Blocking

Harmonic blocking is only available for EMT simulations, as other calculations only consider the
fundamental frequency. Depending on the connected harmonic signals, different variants of the
harmonic ratio calculation can be achieved. The examples below use the signals for the 2nd
harmonic for readability. The connections for 4th and 5th harmonic are analogous.

To calculate the harmonic ratio based on the harmonic content of the differential current, connect
the s:Harm2Idiff signal. This signal can be calculated similarly to the differential current shown
in Figure 3.3. The ratio is calculated as follows:

                                                       ratio = Id,h /Id                            (7)

For digital measurements, it is sufficient to connect the real and imaginary parts for the the
2nd harmonic of the individual CTs (s:Harm2IrCTi and s:Harm2IiCTi). The harmonic differential
current will be calculated from the inputs and used in the equation.

To base the harmonic ratio on the fundamental frequency value of the differential current, the
corresponding inputs for the fundamental frequency (s:Harm1Idiff for analogue measurements
<!-- p.16 -->

or s:Harm1IrCTi and s:Harm1IiCTi for digital measurements) need to be connected as well.
The equation then becomes:
                                    ratio = Id,h /Id,1                              (8)

To calculate the harmonic ratio based on the harmonic content of individual CT connections,
only the harmonic magnitude signals for the individual CTs must be connected (s:Harm2ICTi).
The ratio is calculated as follows:

                                  ratio = max(ICT 1,h /ICT 1 ; . . . ; ICT N,h /ICT N )   (9)

To base the harmonic ratio on the fundamental frequency value for the individual CTs, con-
nect the fundamental frequency magnitude signal as well (s:Harm1ICTi). The equation then
becomes:
                       ratio = max(ICT 1,h /ICT 1,1 ; . . . ; ICT N,h /ICT N,1 )      (10)
