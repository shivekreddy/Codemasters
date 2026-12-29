# PowerFactory 2025 Technical Reference: Distance Directional Determination (RelDisdir, TypDisdir)

Source: `TechRef_RelDisdir.pdf`, DIgSILENT PowerFactory 2025, 10 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Distance Directional Determination Type (TypDisdir) (p.4)
  - 1.2 Distance Directional Determination (RelDisdir) (p.5)
  - 1.3 Operating Sector Definition (p.5)
- 2 Calculation Models (p.7)
  - 2.1 Supervisory Signals (p.7)
  - 2.2 Directional Signals (p.8)
  - 2.3 Tripping and Timer Signals (p.8)
  - 2.4 Voltage Memory and Fallback (p.9)
  - 2.5 6-Phase (p.9)
  - 2.6 3-Phase (p.9)
  - 2.7 1-Phase (p.10)

---
<!-- p.4 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the Distance Directional Determination unit for protection devices in Power-
Factory.

The directional determination is an integral part of distance protection devices. Depending on
the specific device, a single directional unit may be connected to all zones or each zone may
be connected to a separate directional unit. Directional units usually receive their input signals
from Distance Polarisation units, which provide earth fault compensation or voltage memory
functionality.

### 1.1 Distance Directional Determination Type (TypDisdir)

The Distance Directional Determination Type defines the general characteristic and available
ranges. The ranges specifying the operating sector should be provided to ensure correct oper-
ation of the unit. Other ranges are considered optional and may be left empty.

The No. Phases determines the number of outputs available. 6-phase directional units are
always considered as “Multifunctional” units. For 3- and 1-phase directional units the Unit se-
lection is mostly descriptive and used for filtering in plots, for example. The notable exceptions
are 3-phase directional units configured as “Multifunctional”. Please refer to Section 2.6 for
more information.

The Method defines the calculation algorithm for the directional angle, φ as follows:

    • Phase comparator:
                                          φ = arg I op · eȷφRCA − arg U pol
                                                                           
                                                                                               (1)

    • Impedance:                                                           !
                                                                   U pol
                                              φ = arg (Z) = arg                                (2)
                                                                   I op

where:

U pol is the complex polarised voltage in sec.V
I op is the complex operating current in sec.A
φRCA is the Directional angle (see Section 1.3) in °

The various variants to define the operating sector are explained in Section 1.3. The Directional
Tripping configuration can be used to configure the units own tripping behaviour. Please refer
to Section 2 for additional information.

The Advanced Data page provides inputs for internal delays, reset ratio and ranges for for mini-
mum current and voltage. The behaviour during faults with low voltage can also be configured.
Please refer to Section 2 for detailed information.
<!-- p.5 -->

### 1.2 Distance Directional Determination (RelDisdir)

The Distance Directional Determination holds the actual settings of the unit, depending on the
type configuration. The overall layout is analogue to the Distance Directional Determination
Type and settings correspond to the ranges provided there.

In addition, the tripping direction can be configured if the Directional Tripping configuration in
the type is not “None”.

Note: The directional tripping is evaluated separately from the actual direction. “Tripping direc-
     tion: None” does not inhibit the directional functionality.

### 1.3 Operating Sector Definition

Depending on the specific device model, the operating sector of the directional unit can be
configured as “Operating sector” or with “Limit angles” as shown in Figures 1.1a and 1.1b.

                    (a) Operating sector                               (b) Limit angles

                           Figure 1.1: Input definitions for the operating sector

where:

φRCA corresponds to the Directional angle, phi (e:phi) in °
φsec corresponds to the Operating sector angle, (e:phisec) in °
φmax corresponds to the Directional angle, phi (e:phi) in °
φmin corresponds to the Directional angle, alpha (e:alpha) in °

Note: Some manufacturers, such as Siemens, use the imaginary axis as reference for φmax .
     The +90° (t:ioffset) option is provided for this purpose.

The operating sector definition always applies to the Forward area of the directional unit. The
Reverse area can be determined by rotating the forward area by 180° around the origin.
<!-- p.6 -->

The directional decision is determined as follows:

    • Phase comparator:

                                     forward = −φsec ≤ φ ≤ φsec                                 (3)
                                      reverse = −φsec + 180° ≤ φ ≤ φsec + 180°                  (4)

    • Impedance:

                                    forward = −φmin ≤ φ ≤ φmax                                  (5)
                                     reverse = −φmin + 180° ≤ φ ≤ φmax + 180°                   (6)

While both input variants are usually paired with a specific angle calculation method (phase
comparators use operating sectors and impedances use limit angles) this is not mandatory.

The conversion between the input variants is as follows:

    • Operating sector to limit angles:

                            φmin = φRCA − φsec                    φmax = φRCA + φsec            (7)

    • Limit angles to operating sector:
                                      φmax − φmin                          φmax + φmin
                            φRCA =                                φsec =                        (8)
                                           2                                    2

Note: If the effective (forward) operating sector is greater than 180°, the forward and reverse di-
     rection will form overlapping areas near the operating sector boundaries. Any angle inside
     these areas will be simultaneously forward and reverse. Similarly, if the effective operating
     sector is smaller than 180°, some angles will not result in any directional decision.
<!-- p.7 -->

## 2 Calculation Models

In general, all voltage and current signals should be connected to a suitably configured Distance
Polarising (RelZpol) to ensure correct operation of the directional unit. If the unit is connected
directly to a measurement, the measurement should provide phasor quantities in EMT simula-
tions.

### 2.1 Supervisory Signals

In many applications the supervisory signals are not required and don’t need to be connected.
If the supervisory signals are connected, the corresponding loop must be released before the
directional determination takes place. When using the directional tripping it is recommended to
connect the supervisory signals to prevent nuisance tripping without starting.

In order to facilitate integration with different starting units the supervisory signals are available
as phase-encoded signals (s:wsup, s:wsup A, s:wsup B, s:wsup C and s:wearth) and as loop-
encoded signal (s:wloop). These can be used separately or in combination. Supervisory signals
which are not connected are treated as released. The 1-phase directional element only uses
the general starting signal (s:wsup).

When evaluating supervisory information from phase-encoded signals, the following logic ap-
plies:

    • Line-Ground loops are released if the starting signal for the corresponding phase and the
      earth fault signal release;

    • Line-Line loops are released if the starting signals for both corresponding phases release.

The loop-encoded supervisory information directly indicates the released loops as a integer
value, where each bit of the binary representation corresponds to a loop as shown in Table 2.1:

                                Table 2.1: Bit-wise layout of the loop signal

                                      Bit       5      4    3    2    1    0
                                     Loop     CA      BC    AB   C   B    A

For example, a combination of the A, B and AB loops is encoded as 001011 (binary is read and
written from right to left) and results in the following integer value:

                            0 · 25 + 0 · 24 + 1 · 23 + 0 · 22 + 1 · 21 + 1 · 20 = 11

Note: This conversion can also be performed with the Windows Calculator in Programmer
     mode.
<!-- p.8 -->

### 2.2 Directional Signals

Depending on the configured No. Phases a corresponding number of directional signals is
available. Directional signals are available as sets of signals, one for forward and one for reverse
direction. Please refer to Sections 2.5, 2.6 and 2.7 for a detailed description.

Additionally, the 6- and 3-phase variants provide two aggregated signals for each direction:
Forward (s:fwd) indicates if any measurement loop is detected in forward direction and For-
ward (AND) (s:allfwd) indicates if all measurement loops are detected in forward direction. The
Reverse (s:rev) and Reverse (AND) signals perform the same for the reverse direction. The
directional signals are always specific for the connected measurement loop.

In dynamic simulations the angle has to be within the operating sector for at least the Pickup
time (t:Ts) before the corresponding directional signal enables. Similarly, the angle has to be
outside of the operating sector for the Reset time (t:Tr) before the signal disables. To ensure
stability for angles near the sector boundaries, a hysteresis can be introduced by increasing the
Reset ratio. The reset boundaries are calculated as follows:

                φmin,r = φc + kr · (φmin − φc )                   φmax,r = φc + kr · (φmax − φc )   (9)

where:

φmin,r and φmax,r are minimum and maximum reset boundaries in °
φmin and φmax are the minimum and maximum boundaries of the operating sector in °
φc is the virtual centre of the operating sector in °, calculated as:
                                                            φmax − φmin
                                                    φc =
                                                                 2

The directional information is additionally provided as loop encoded signals (s:fwdloop and
s:revloop) to facilitate integration with some polygonal and MHO zone characteristics. The en-
coding is identical to the supervisory signals described in Table 2.1.

### 2.3 Tripping and Timer Signals

All variants provide a general tripping signal (s:yout) for directional tripping. Additionally, the 6-
and 3-phase variants provide phase-wise tripping signals (s:yout A, s:yout B and s:yout C) and
an aggregated signal (s:yallout).

A loop trips if the configured Tripping direction (e:idir) matches the directional decision for this
loop and the timer is expired, if connected.

Note: Tripping signals are always phase-encoded. For example an AB loop trip will result in a
     trip signal for phases A and B.

Timers (RelTimer ) can be connected to the directional unit in two ways: Either the output signal
of the timer is connected to the corresponding Timer (s:wtimer) input or the tripping signals are
connected to the corresponding inputs of the timer.
<!-- p.9 -->

### 2.4 Voltage Memory and Fallback

The directional units do not provide voltage memory themselves. The voltage memory is mod-
elled in Distance Polarisation (RelZpol) and is therefore directly available via the voltage input.

If a Min. Current (e:imin) is configured and the operating current falls below the threshold the
directional decision for the corresponding loop is blocked.

If a Min. Voltage (e:umin) is configured and the polarising voltage falls below the threshold
or if the memory signals (s:memExp X and s:memgExp X ) indicate an expired memory, the
configured fallback becomes active for this loop.

The fallback can be either a pre-defined direction or the last direction is sealed-in. The fallback
is released once the voltage recovers above the configured threshold.

### 2.5 6-Phase

The 6-phase variant provides inputs and outputs for line-line and line-ground loops.

The line-ground loops are calculated from the Operating current (s:Igopr X, s:Igopi X) and Po-
larising voltage (s:Ugpolr X, s:Ugpoli X) inputs. The directional decision is assigned to the
output signals Forward (s:fwdg X) and Reverse (s:revg X) respectively.

The line-line loops are calculated from the Line-Line operating current (s:Iopr X, s:Iopi X) and
Line-Line polarising voltage (s:Upolr X, s:Upoli X) inputs. The directional decision is assigned
to the output signals Line-Line forward (s:fwd X) and Line-Line reverse (s:rev X) respectively.

Polar representation of the operating currents and polarising voltages, as well as the resulting
angles used in the directional decision, are available as calculation quantities. The operating
currents already include the rotation by φRCA where applicable.

### 2.6 3-Phase

The 3-phase variant provides inputs and outputs for line-line and/or line-ground loops. The
signals should be connected based on the Unit selection in the type. For “Multifunctional” units
the supervisory signals should be connected to ensure correct operation.

Note: 3-Phase multifunctional units will change the interpretation of the input and output signals
     based on the earth fault starting. These should only be used in combination with similarly
     configured Distance Polarisation (RelZpol), Distance Polygon (RelDispoly) and Distance
     MHO (RelDismho) units to avoid unexpected behaviour. Please refer to the corresponding
     Technical Reference documents for additional information.

The loops are calculated from the Operating current (s:Iopr X, s:Iopi X) and Polarising voltage
(s:Upolr X, s:Upoli X) inputs. The directional decision is assigned to the output signals Forward
(s:fwd X) and Reverse (s:rev X) respectively.

Polar representation of the operating currents and polarising voltages, as well as the resulting
angles used in the directional decision, are available as calculation quantities. The operating
currents already include the rotation by φRCA where applicable.
<!-- p.10 -->

### 2.7 1-Phase

The 1-phase variant only provides inputs and outputs for one loop and thus does not provide
the phase-wise output signals.

The output is calculated from the Operating current (s:Iopr, s:Iopi) and Polarising voltage (s:Upolr,
s:Upoli) inputs. The directional decision is assigned to the output signals Forward (s:fwd) and
Reverse (s:rev) respectively.

Polar representations of the operating current and polarising voltages as well as the resulting
angle used in the directional decision, are available as calculation quantities. The operating
current already includes the rotation by φRCA where applicable.
