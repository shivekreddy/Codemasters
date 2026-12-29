# PowerFactory 2025 Technical Reference: Directional Determination (RelDir, TypDir)

Source: `TechRef_RelDir.pdf`, DIgSILENT PowerFactory 2025, 15 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Directional Determination Type (TypDir) (p.4)
  - 1.2 Directional Determination (RelDir) (p.5)
  - 1.3 Phase Comparator (p.5)
  - 1.4 3-Phase Polarising Methods (p.7)
    - 1.4.1 Self-Polarisation (p.7)
    - 1.4.2 Cross-Polarisation (p.7)
    - 1.4.3 Positive Sequence Polarisation (p.8)
  - 1.5 1-Phase Polarising Methods (p.8)
    - 1.5.1 Self-Polarisation (p.8)
    - 1.5.2 Current Polarisation (p.9)
    - 1.5.3 Dual Polarisation (p.9)
  - 1.6 Power Direction (p.10)
    - 1.6.1 3-Phase (p.10)
    - 1.6.2 1-Phase (p.11)
- 2 Calculation Models (p.12)
  - 2.1 Supervisory Signals (p.12)
  - 2.2 Directional and Tripping Signals (p.12)
    - 2.2.1 Phase Comparator in Dynamic Simulation (p.12)
    - 2.2.2 Power Direction in Dynamic Simulation (p.13)
  - 2.3 Voltage Memory and Fallback (p.13)
  - 2.4 3-Phase Phase Comparator (p.14)
  - 2.5 1-Phase Phase Comparator (p.14)
  - 2.6 1-Phase Dual Phase Comparator (p.14)
  - 2.7 3-Phase Power Direction (p.15)
  - 2.8 1-Phase Power Direction (p.15)

---
<!-- p.4 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the Directional Determination unit for protection devices in PowerFactory.

The directional unit can be used to provide directional information for other overcurrent units or
as a stand-alone directional tripping unit, such as reverse power flow protection.

### 1.1 Directional Determination Type (TypDir)

The Directional Determination Type defines the general characteristic and available ranges.
The ranges specifying the operating sector should be provided to ensure correct operation of
the unit. Other ranges are considered optional and may be left empty.

The IEC Symbol and ANSI Symbol inputs are purely descriptive. The pre-defined entries in the
drop-down selection are commonly used descriptions, but both field can be edited freely.

The Type selection defines the number of inputs and available polarising methods. It is also
used for filtering in plots and has some additional implications for value processing. Please
refer to Section 2 for additional information.

The Method selection defines the basic operation principle of the directional unit. The Methods
“P, cos phi/Q, sin phi” “P, cos phi” and “Q, cos phi” are available for all Type selections. Please
refer to Section 1.6 for detailed information.

The following Polarisation methods are supported per Type if the Method is “Phase Compara-
tor”. Please refer to Sections 1.4 and 1.5 for detailed information.

    • 3-Phase
          – Voltage, Self
          – Voltage, Cross
          – Voltage, Cross (90deg)
          – Voltage, Positive Sequence
    • Zero Sequence (3I0) and Zero Sequence (I0)
          – Voltage, Self
          – Current
          – Dual
    • 1-Phase, Pos. Sequence (I1) and Neg. Sequence (I2)
          – Voltage, Self

Additional thresholds for the configured Methods can be entered on the Polarisation page. While
these are not mandatory, it is strongly recommended to provide thresholds to ensure operational
stability during no-flow or low voltage scenarios. The behaviour during faults with low voltage
can also be configured.

The Voltage Memory page can be used to enable and configure the voltage memory. Voltage
memory is only available if the Method is “Phase Comparator” and any of the voltage polarising
methods is used.

The Advanced Data page provides inputs for internal delays and the reset ratio.
<!-- p.5 -->

### 1.2 Directional Determination (RelDir)

The Directional Determination holds the actual settings of the unit, depending on the type con-
figuration. The overall layout is analogue to the Directional Determination Type and settings
correspond to the ranges provided there.

In addition, the tripping direction can be configured.

Note: The directional tripping is evaluated separately from the actual direction. “Tripping direc-
     tion: None” does not inhibit the directional functionality.

### 1.3 Phase Comparator

Phase comparators are the most common method to establish the fault direction. Depending
on the configured Polarising method, one of the following equations is used:

    • Voltage polarising:
                                             φ = arg I op − arg U pol · eȷφRCA,U
                                                                                
                                                                                               (1)

    • Current Polarising:
                                             φ = arg I op − arg I pol · eȷφRCA,I
                                                                                
                                                                                               (2)

where:

U pol is the complex polarised voltage in sec.V
I pol is the complex polarised current in sec.A
I op is the complex operating current in sec.A

φRCA,U is the Characteristic angle, voltage (e:mtau) in °
φRCA,I is the Characteristic angle, current (e:mtac) in °

Note: Depending on the manufacturer or the age of the device the characteristic angle may
     also be referred to as Directional Angle or Max. Torque Angle (MTA).

The orientation of the characteristic angle, i.e. the direction of rotation, can be configured as
“leading” (+φRCA ) or “lagging” (−φRCA ). For “Dual” polarising, the orientation applies to both
angles.
<!-- p.6 -->

Depending on the specific device model, the operating sector of the directional unit can be
configured as “Operating sector”, with “Limit angles” or as “Asymmetric limit angles”, as shown
in Figures 1.1a and 1.1b. Please note that “Limit angles” and “Asymmetric limit angles” use the
same definition, but instead of a symmetric reverse operating area, the reverse operating area
can be separately specified.

                    (a) Operating sector                                    (b) Limit angles

                           Figure 1.1: Input definitions for the operating sector

The directional decision is determined as follows:

    • Operating sector

                                     forward = −φsec ≤ φ ≤ φsec                                (3)
                                      reverse = −φsec + 180° ≤ φ ≤ φsec + 180°                 (4)

    • Limit angles

                                      forward = φmin ≤ φ ≤ φmax                                (5)
                                      reverse = φmin + 180° ≤ φ ≤ φmax + 180°                  (6)

    • Asymmetric limit angles

                                             forward = φmin ≤ φ ≤ φmax                         (7)
                                             reverse = φmin,rev ≤ φ ≤ φmax,rev                 (8)

where:

φsec is the Operating sector (e:phisec) in °
φmax is the Max. angle (e:phimax) in °

φmin is the Min. angle (e:phimin) in °
φmax,rev is the Max. reverse angle (e:phimaxrev) in °
φmin,rev is the Min. reverse angle (e:phiminrev) in °
<!-- p.7 -->

Note: If the effective (forward) operating sector is greater than 180°, the forward and reverse di-
     rection will form overlapping areas near the operating sector boundaries. Any angle inside
     these areas will be simultaneously forward and reverse. Similarly, if the effective operating
     sector is smaller than 180°, some angles will not result in any directional decision.

### 1.4 3-Phase Polarising Methods

The following definitions are used throughout the description of the polarising methods:

U i is the complex measured line-ground voltage for phases A, B, C in sec.V
U pol,i is the complex polarised line-ground voltage for phases A, B, C in sec.V

#### 1.4.1 Self-Polarisation

The basic polarising method, using the input voltage as polarised voltage.

                                                U pol,A = U A
                                                U pol,B = U B
                                                U pol,C = U C

#### 1.4.2 Cross-Polarisation

Widley used polarising method, sometimes also referred to as Quadrature-Polarising, using the
rotated voltage on the opposite side of the vector diagram. Cross-polarising is available in two
variants: “Cross-Polarisation” and “Cross-Polarisation (90deg)”. Both are functionally identical,
but the additional 90° shift changes the reference point for the characteristic angle φRCA . Please
note that the magnitude scaling is usually not part of the polarisation, but is performed here to
achieve comparable voltage vectors for multiple devices employing different polarising methods.

    • Cross-Polarisation:
                                                           1
                                                U pol,A = √ · U BC
                                                            3
                                                           1
                                                U pol,B = √ · U CA
                                                            3
                                                           1
                                                U pol,C = √ · U AB
                                                            3

    • Cross-Polarisation (90deg):
                                                        1
                                             U pol,A = √ · U BC · eȷ90°
                                                         3
                                                        1
                                             U pol,B = √ · U CA · eȷ90°
                                                         3
                                                        1
                                             U pol,C = √ · U AB · eȷ90°
<!-- p.8 -->

The line-line voltages, U ij , are either connected directly or calculated from the line-ground volt-
ages as follows:
                                            U ij = U i − U j

#### 1.4.3 Positive Sequence Polarisation

Polarisation with the positive-sequence equivalent of the voltage.

                                       U pol,A = U 1
                                                                   √ 
                                       U pol,B = U 1 · −0.5 + ȷ0.5 · 3
                                                                   √ 
                                       U pol,C = U 1 · −0.5 − ȷ0.5 · 3

The positive-sequence voltage, U 1 , is internally calculated from the connected voltages.

### 1.5 1-Phase Polarising Methods

#### 1.5.1 Self-Polarisation

The basic polarising method, using the input voltage as polarised voltage. For units configured
as “Zero Sequence (3I0)”, “Zero Sequence (I0)” or “Neg. Sequence (I2)” the voltage is addition-
ally rotated by 180° to compensate the fact that the negative- and zero-sequence currents are
oriented towards the device for a fault in forward direction.

    • 1-Phase and Pos. Sequence (I1)
                                                       U pol = U

    • Zero Sequence (3I0), Zero Sequence (I0) and Neg. Sequence (I2)

                                                       U pol = −U

where:

U is the complex measured voltage in sec.V
U pol is the complex polarised voltage in sec.V
<!-- p.9 -->

#### 1.5.2 Current Polarisation

Current polarisation is only available for units configured as “Zero Sequence (3I0)” or “Zero
Sequence (I0)”. It works in the same manner as voltage (self-)polarisation but uses a measured
current, usually at the transformer star-point, as polarising quantity. The polarising current is
always rotated by 180° for the same reason as the voltage polarisation.

                                             I pol = −I

where:

I is the complex measured current in sec.A
I pol is the complex polarised current in sec.A

#### 1.5.3 Dual Polarisation

Dual polarisation is a combination of voltage (self-)polarisation and current polarisation and only
available for units configured as “Zero Sequence (3I0)” or “Zero Sequence (I0)”. Both polarisa-
tion quantities are calculated independently, as described in the previous sections. Please refer
to Section 2.6 for additional information.
<!-- p.10 -->

### 1.6 Power Direction

Determination of the direction via the active or reactive power sign is most commonly used as
unit protection (reverse power flow) or as a more reliable way to determine the direction during
single-phase-to-ground faults in grids with compensated or isolated star-points. The latter is
also referred to as watt-metric direction.

#### 1.6.1 3-Phase

The 3-phase variant uses sign of the total active or reactive power. The total power is calculates
as follows:                                X
                                S sum =          (U i · eȷφRCA · I ∗i )                        (9)
                                              i=A,B,C

where:

U i is the complex measured voltage for phases A,B,C in sec.V
I ∗i is the complex conjugate of the measured current for phases A,B,C in sec.A

φRCA is the Characteristic Angle, voltage (e:mtau) in °

The directional decision is then determined as follows, depending on the configured Method:

    • P, cos phi

                                             forward = Psum ≥ Smin                           (10)
                                             reverse = Psum ≤ −Smin                          (11)

    • Q, sin phi

                                             forward = Qsum ≥ Smin                           (12)
                                             reverse = Qsum ≤ −Smin                          (13)

where:

Smin is the minimum power (e:produ) in sec.VA
<!-- p.11 -->

#### 1.6.2 1-Phase

The 1-phase variant is used if the configured Unit is not “3-Phase”. It uses the sign of active
and reactive power calculated from the inputs. For units configured as “Zero Sequence (3I0)”,
“Zero Sequence (I0)” or “Neg. Sequence (I2)” the voltage is additionally rotated by 180° to
compensate the fact that the negative- and zero-sequence currents are oriented towards the
device for a fault in forward direction.

Depending on the configured Unit, the power is calculated as follows:

    • 1-Phase and Pos. Sequence (I1):

                                               S = U · eȷφRCA · I ∗                              (14)

    • Zero Sequence (3I0), Zero Sequence (I0) and Neg. Sequence (I2)

                                               S = −U · eȷφRCA · I ∗                             (15)

where:

U is the complex measured voltage in sec.V
I ∗ is the complex conjugate of the measured current in sec.A
φRCA is the Characteristic Angle, voltage (e:mtau) in °

The directional decision is then determined as follows, depending on the configured Method:

    • P, cos phi

                                             forward = Psum ≥ Smin                               (16)
                                             reverse = Psum ≤ −Smin                              (17)

    • Q, sin phi

                                             forward = Qsum ≤ −Smin                              (18)
                                             reverse = Qsum ≥ Smin                               (19)

where:

Smin is the minimum power (e:produ) in sec.VA

Note: The relation for the Q, sin phi direction is intentionally inverted, as this method is typically
     used in cable dominated networks.
<!-- p.12 -->

## 2 Calculation Models

In general, all voltage and current signals should be connected to ensure correct operation of
the directional unit. Furthermore, the signals must be connected to a measurement providing
phasor quantities in EMT simulations.

### 2.1 Supervisory Signals

In many applications the supervisory signals are not required and don’t need to be connected.
If the supervisory signals are connected, the corresponding phase must be released before
the directional determination takes place. In order to ensure stable operation, the supervisory
signals should be connected, for example to an overcurrent unit’s starting signals, when the
directional unit has no minimum current or voltage configured.

The 3-Phase Phase Comparator provides the supervisory inputs s:wsup, s:wsup A, s:wsup B,
s:wsup C to allow phase-selective release. All other models only provide the general s:wsup
input.

### 2.2 Directional and Tripping Signals

The 3-Phase Phase Comparator provides the directional signals as two aggregated signals
for each direction: Forward (s:fwd) indicates if any phase is detected in forward direction and
Forward (AND) (s:allfwd) indicates if all phases are detected in forward direction. The Reverse
(s:rev) and Reverse (AND) signals perform the same for the reverse direction. The directional
information is also available per-phase (s:fwd X and s:rev X ).

All other models only provide one signal for Forward (s:forward) and one for Reverse (s:reverse)
direction.

The layout of the tripping signals is similar to the direction signals. A general tripping sig-
nals (s:yout) is available for all models. The 3-Phase Phase Comparator additionally provided
phase-wise tripping signals (s:yout X ) and a Tripping (AND) (s:yallout) signal, indicating all
phases tripping.

Tripping signals enable if the configured Tripping direction (e:idir) matches the directional deci-
sion.

#### 2.2.1 Phase Comparator in Dynamic Simulation

In dynamic simulations the angle has to be within the operating sector for at least the Pickup
time (t:Ts) before the corresponding directional signal enables. Similarly, the angle has to be
outside of the operating sector for the Reset time (t:Tr) before the signal disables. To ensure
stability for angles near the sector boundaries, a hysteresis can be introduced by increasing the
Reset ratio. The reset boundaries are calculated as follows:

                φmin,r = φc + kr · (φmin − φc )         φmax,r = φc + kr · (φmax − φc )       (20)

where:

φmin,r and φmax,r are minimum and maximum reset boundaries in °
<!-- p.13 -->

φmin and φmax are the minimum and maximum boundaries of the operating sector in °

φc is the virtual centre of the operating sector in °, calculated as:
                                                    φmax − φmin
                                             φc =
                                                         2

#### 2.2.2 Power Direction in Dynamic Simulation

In dynamic simulations the conditions described in Section 1.6 have to be satisfied for at least
the Pickup time (t:Ts) before the corresponding directional signal enables. Similarly, conditions
have to be dis-satisfied for the Reset time (t:Tr) before the signal disables. Power direction does
not support a hysteresis.

### 2.3 Voltage Memory and Fallback

The voltage memory stores the measured voltages and is be used if the calculated polarisa-
tion voltage drops below the Activation threshold (e:memuse). The voltage memory remains
active until the voltage recovers or if the memory expires. The memory expires after the input
voltage drops below the configured Synchronisation threshold (e:memreset) and the configured
Memory length (e:Tmem) elapsed. If the voltage recovers above the threshold the memory is
filled again. In order to avoid voltage jumps, the whole memory length will be emptied and re-
synchronised once the memory started to empty itself, even if the voltage recovers before the
memory expired.

In load flow or short-circuit calculations the time dimension can not be considered. If the memory
activates it will never expire, unless the input (pre-fault) voltage is already below the synchroni-
sation threshold. In the latter case the memory is considered to be already expired.

Note: Polarising units with voltage memory require the Clock (s:clock) signal to be connected
     in EMT simulations.

If a Min. Current (e:curopu or e:curopc) is configured and the operating current falls below the
threshold the directional decision for the corresponding phase is blocked.

If a Min. Voltage (e:upolu or e:upolc) is configured and the polarising voltage falls below the
threshold or if the memory expires the configured fallback becomes active for this phase.

The fallback can be either a pre-defined direction or the last direction is sealed-in. The fallback
is released once the voltage recovers above the configured threshold.

Note: The fallback configuration is only available for pure voltage polarisation. Power direction
     and current- or dual-polarised units will always fall back to “no direction”.
<!-- p.14 -->

### 2.4 3-Phase Phase Comparator

The directional angles are calculated from the Operating current (s:wIopr X, s:wIopi X) and
Polarising voltage (s:wUpolr X, s:wUpoli X) inputs. The directional decision is assigned to the
output signals Forward (s:fwd X) and Reverse (s:rev X) respectively.

Polar representation of the operating currents and polarising voltages, as well as the resulting
angles used in the directional decision, are available as calculation quantities. The polarising
voltages already include the rotation by φRCA .

### 2.5 1-Phase Phase Comparator

The directional angle is calculated from the Operating current (s:wIopr, s:wIopi) and Polarising
quantity (s:wPolr, s:wPoli) inputs.

Polar representation of the operating current and polarising voltage or current, as well as the
resulting angle used in the directional decision, are available as calculation quantities. The
polarising quantity already include the rotation by φRCA and the inversion, where applicable..

Note: To ensure correct operation, special care should be taken to connect the signals ac-
     cording to the selected polarising quantity. The polarising inputs also have a different
     designation, compared to other directional models described in this document, as they
     can be either be current or voltage.

### 2.6 1-Phase Dual Phase Comparator

This model calculates two directional decisions:

    • The voltage directional angle is calculated from the Operating current (s:wIopr, s:wIopi)
      and Polarising voltage (s:wUpolr, s:wUpoli) inputs;
    • The current directional angle is calculated from the Operating current (s:wIopr, s:wIopi)
      and Polarising current (s:wIpolr, s:wIpoli) inputs;

If the Used polarisation (e:idpol) is configured as either “Current” or “Voltage” the correspond-
ing directional decision is used to enable the output signals. If “Dual” is configured, the final
directional decision is based on the Dual pol. condition (t:dpolex) configuration. If “Voltage and
Current” is configured, both directional decisions indicate the same direction for the correspond-
ing output signal to enable. If “Voltage or Current” is configured, it is sufficient that one of the
two decisions to indicate a direction to enable the corresponding output signal. This may also
cause both directions to be enabled in rare cases.

Polar representation of the operating current, polarising voltage and current, as well as the
resulting angles used in the directional decision, are available as calculation quantities. Both
polarising quantities already include the rotation by φRCA and the inversion, where applicable.
<!-- p.15 -->

### 2.7 3-Phase Power Direction

The total power is calculated from the Operating current (s:wIopr X, s:wIopi X) and Polarising
voltage (s:wUpolr X, s:wUpoli X) inputs.

Depending on the Method configuration in the type or the Measure Method configuration in the
element (if the type is configured as “P, cos phi/Q, sin phi”), either active power or reactive power
are used for the directional decision, according to the conditions shown in Section 1.6.

The resulting power values used in the directional decision are available as calculation quanti-
ties.

Because this model uses the total power, all currents and voltages must satisfy the Min. Current
and Min. Voltage criteria for a directional decision to be made. It is recommended to configure
Min. Current and Min. Voltage to ensure stable operation.

### 2.8 1-Phase Power Direction

The power is calculated from the Operating current (s:wIopr, s:wIopi) and Polarising voltage
(s:wUpolr, s:wUpoli) inputs.

Depending on the Method configuration in the type or the Measure Method configuration in the
element (if the type is configured as “P, cos phi/Q, sin phi”), either active power or reactive power
are used for the directional decision, according to the conditions shown in Section 1.6.

For this model, the Min. Current check is slightly altered: Instead of |I| ≥ Imin it uses either
|I · sin (φS )| ≥ Imin or |I · cos (φS )| ≥ Imin , depending on the selected measurement. Here, φS is
the angle of the calculated power.

Polar representation of the operating current and polarising voltage, the modified currents checked
against the Min. Current, as well as the resulting power values for the directional decision, are
available as calculation quantities. The polarising voltage already includes the rotation by φRCA .

It is recommended to configure at least the Min. Current to ensure stable operation.
