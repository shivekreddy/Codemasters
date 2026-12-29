# PowerFactory 2025 Technical Reference: Voltage Transformer (StaVt, StaVtsec, TypVt, TypVtsec)

Source: `TechRef_StaVt.pdf`, DIgSILENT PowerFactory 2025, 40 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Voltage Transformer Type (p.4)
  - 1.2 Secondary Voltage Transformer Type (p.4)
  - 1.3 Voltage Transformer (p.5)
  - 1.4 Secondary Voltage Transformer Winding (p.7)
- 2 Calculation Models (p.8)
  - 2.1 Calculation of Primary Input (p.8)
  - 2.2 Ideal 2- or 3-Phase Voltage Transformer (p.9)
    - 2.2.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.9)
    - 2.2.2 EMT Simulation (p.10)
  - 2.3 Detailed 2- or 3-Phase Voltage Transformer (p.12)
    - 2.3.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.12)
    - 2.3.2 EMT Simulation (p.16)
  - 2.4 Capacitive 2- or 3-Phase Voltage Transformer (p.21)
    - 2.4.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.21)
    - 2.4.2 EMT Simulation (p.27)
  - 2.5 Ideal Single-Phase Voltage Transformer (p.33)
    - 2.5.1 Load Flow, Short-Circuit Calculation and RMS Simulation (p.33)
    - 2.5.2 EMT Simulation (p.34)
  - 2.6 Saturation Characteristic (p.36)
    - 2.6.1 Piecewise linear saturation (p.36)
    - 2.6.2 Polynomial saturation (p.36)
- 3 References (p.38)

---
<!-- p.4 -->

## 1 General Description

This document describes the PowerFactory voltage transformers and their calculation models.

### 1.1 Voltage Transformer Type

The voltage transformer type (TypVt) facilitates the input of data for the primary side of the
transformer. It can be used for generic voltage transformers or to replicate a specific data sheet.

The Basic Data page offers the possibility to input multiple primary taps and select the level of
detail to be used.

Note: For capacitive voltage transformers, only one primary voltage can be entered.

The Additional Data page offers input for the parameters of a detailed, inductive voltage trans-
former. The Additional CVT Data page extends the input of the Additional Data page with the
input for a detailed, capacitive voltage transformer.

Note: The Additional Data and Additional CVT Data pages only require input if the model type
     has been set accordingly.

If the input option for the Rated Burden is set to “Impedance”, the rated apparent power Sr is
calculated as follows:
                                                 Ur,s 2
                                           Sr =                                            (1)
                                                  Zb
where:

Ur,s is the rated secondary voltage in [V]
Zb is the rated burden in [Ω] (Zb)

As the type itself does not specify a rated secondary voltage, the secondary tap set in the
corresponding element is used when calculating the rated power for calculation models.

### 1.2 Secondary Voltage Transformer Type

The secondary voltage transformer type (TypVtsec) allows input of data for the secondary wind-
ing of the transformer. The Basic Data page offers input for multiple secondary taps. Otherwise
similar to the detailed TypVt in terms of data input, the Advanced Data page is limited to param-
eters relevant to a secondary winding.

Note: Whether or not the parameters on the Advanced data page influence the calculation will
     ultimately depend on the element configuration.

The calculation of the rated apparent power Sr is identical to TypVt (see Section 1.1), but will
use the first entry of the secondary tap list for Ur,s while editing the type.
<!-- p.5 -->

### 1.3 Voltage Transformer

A voltage transformer (StaVt) can be defined by a TypVt and an optional TypVtsec. It is also
possible to assign no type at all, in which case the voltage transformer is considered as an ideal
transformer with a 1 : 1 ratio.

Measurement Location:
Typically a voltage transformer is placed inside a cubicle (StaCubic) within the network model
to indicate the measurement location. For advanced applications, it is also possible to specify
the measurement location directly via the “Reference (pbusbar )” selection.

The following measurement locations can be selected:

    • Cubicle (StaCubic) : measure the voltage at the cubicle’s parent terminal
    • Terminal (ElmTerm) : measures the voltage at the terminal
    • Voltage Transformer (StaVt, StaVtsec) : measure as an an auxiliary transformer to the
      selected transformer

Note: Voltage transformers can also be used to measure the voltage at DC equipment. In this
     case the transformer will always be treated as ideal single-phase transformer.

Tap Selection:
If multiple taps are defined in the associated TypVt, the primary tap to be used can be selected
here. If multiple primary taps are available, the “Detect primary tap” button can be used to
automatically select the tap, which is closest to the nominal voltage of the measured terminal.

If no TypVtsec is assigned, the secondary tap to be used can be selected from a list of values
commonly found in voltage transformers. If a TypVtsec is assigned, the selectable values are
taken from the type.

Note: The taps are always in line-line quantities, even if the transformer is in wye connection.
     The conversion from line-line to line-ground quantities if performed internally where nec-
     essary.

Connection:
The voltage transformer element can be configured to measure 1-3 phases. In the case of
a 3-phase voltage transformer, the vector group and phase rotation for the connection of the
secondary side can be configured. The wye (“Y”) and open delta (“V”) connections are shown
in Figures 1.1a and 1.1b respectively.

Note: Even though an open delta connection only uses 2 voltage transformers, it is classified
     as 3-phase, because it implicitly provides three line-line voltages.

For single-phase transformers one additional phase, ’N’, can be selected. A single-phase trans-
former with phase ’N’ selected models a broken delta winding (see Figure 1.2) which is used
to measure the zero sequence displacement voltage in 3-phase systems. If the measurement
location has less than three phases and a neutral conductor, the single-phase transformer will
measure directly at the neutral.

For 2-phase current transformers the two measured phases, which are always wye connected,
can be selected.
<!-- p.6 -->

                  (a) Wye connection (Y)                          (b) Open delta connection (V)

                         Figure 1.1: 3-phase voltage transformer connections

              Figure 1.2: 1-phase voltage transformer in broken delta connection (N)

Additional Windings:
It is possible to group several secondary voltage transformer windings (see Section 1.4) in one
voltage transformer. They can be created and accessed with the buttons “Add Winding” and
“Edit Windings”. The contained windings are listed with their nameplate.

Additional Data:
The Additional Data page can be used to enable and configure the detailed model for calcula-
tion. For detailed information, please see Sections 2.3 and 2.4. Only 2- or 3-phase voltage
transformers can be set to detailed. Additionally, the associated type must be configured for
either detailed or capacitive voltage transformer input (see Section 1.1).

If the input option for the Actual Burden is set to “Impedance” or “Apparent Power”, the param-
eters Rb and Lbare calculated as follows:

Impedance:

                                       Rb = Zb ∗ cos φb                                           (2)
                                                 p
                                            Zb ∗ 1 − (cos φb )2
                                       LB =                                                       (3)
                                                  2 · π · fN
Apparent Power:
                                             2
                                            Utap,s
                                        Rb =       ∗ cos φb                                       (4)
                                             Sb
                                              2
                                            Utap,s   p
                                                   ∗ 1 − (cos φb )2
                                              Sb
                                       LB =                                                       (5)
                                                    2 · π · fN
<!-- p.7 -->

where:

Utap,s is the selected secondary voltage in [V] (stapset)

Zb is the burden impedance in [Ω] (Zburd)
Sb is the burden apparent power in [VA] (Sburd)
cos φb is the burden power factor (cosburd)
fN is the nominal frequency of the network in [Hz]

### 1.4 Secondary Voltage Transformer Winding

A secondary voltage transformer winding (StaVtsec) can either be placed inside a voltage trans-
former or a combined instrument transformer (StaCombi). The configuration options are very
similar to voltage transformers (see Section 1.3), but reduced to the secondary side. The mea-
surement location is always derived from the parent transformer. Additionally, for 3-phase sec-
ondary voltage transformer windings, the connection is fixed to the one used by the parent
transformer. Whether a detailed model is configurable or not depends on the type configuration
of the parent transformer.

Note: Apart from sharing the same measurement location and certain configuration options
     with their parent transformer, secondary voltage transformers windings are completely
     separate models. During calculations, there is no influence of a secondary transformer
     winding on its parent (or vice versa) or on any other secondary transformer windings in
     the same transformer.
<!-- p.8 -->

## 2 Calculation Models

This section describes the calculation models.

### 2.1 Calculation of Primary Input

Typically the input signals for primary voltage are automatically connected to the corresponding
measurement location. The per-unit values obtained in this manner are subsequently converted
into primary quantities using the nominal voltage of the measurement location. In contrast to
most PowerFactory models, voltage transformers always provide an unbalanced output, even
in balanced calculations. The following equations are used to generate the necessary primary
phase voltages from balanced calculations:

                 U p,A = U p                   U p,B = a · U p     U p,C = a2 · U p          (6)

where:

U p is the symmetrical primary voltage in [V]
U p,X is the generated primary voltage, phase X in [V]

a is the phasor rotation operator a = ej120°
<!-- p.9 -->

### 2.2 Ideal 2- or 3-Phase Voltage Transformer

#### 2.2.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Wye-connected voltage transformer:

                                                       1
                                             U s,A =       · U p,A                            (7)
                                                     ratio
                                                       1
                                             U s,B =       · U p,B                            (8)
                                                     ratio
                                                       1
                                             U s,C =       · U p,C                            (9)
                                                     ratio
Open delta-connected voltage transformer:

                                                 1
                                        U s,A =      · (U p,A − U p,B )                     (10)
                                               ratio
                                       U s,B = 0                                            (11)
                                                 1
                                       U s,C =       · (U p,C − U p,B )                     (12)
                                               ratio
where:

U p,X is the primary voltage, phase X in [V] (see Section 2.1)
U s,X is the secondary voltage, phase X in [V] (s:U2r X + j · s:U2i X)

ratio is the transmission ratio (c:ratio), where:
                                                              Utap,p
                                                    ratio =
                                                              Utap,s

        Utap,p is the selected primary voltage in [V] (e:ptapset)
        Utap,s is the selected secondary voltage in [V] (e:stapset)

For 2-phase, wye-connected voltage transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

Table 2.1: Signals, ideal 2- or 3-phase VT, balanced load flow, short-circuit calculation and RMS
simulation

                   Signal      Description                                Unit   Type
                   Ur p        Primary Voltage, Real Part                 p.u.   IN
                   Ui p        Primary Voltage, Imaginary Part            p.u.   IN
                   U2r A       Secondary Voltage, Real Part A             V      OUT
                   U2i A       Secondary Voltage, Imaginary Part A        V      OUT
                   U2r B       Secondary Voltage, Real Part B             V      OUT
                   U2i B       Secondary Voltage, Imaginary Part B        V      OUT
                   U2r C       Secondary Voltage, Real Part C             V      OUT
                   U2i C       Secondary Voltage, Imaginary Part C        V      OUT
<!-- p.10 -->

Table 2.2: Signals, ideal 2- or 3-phase VT, unbalanced load flow, short-circuit calculation and
RMS simulation

                   Signal      Description                              Unit   Type
                   Ur A        Primary Voltage, Real Part A             p.u.   IN
                   Ui A        Primary Voltage, Imaginary Part A        p.u.   IN
                   Ur B        Primary Voltage, Real Part B             p.u.   IN
                   Ui B        Primary Voltage, Imaginary Part B        p.u.   IN
                   Ur C        Primary Voltage, Real Part C             p.u.   IN
                   Ui C        Primary Voltage, Imaginary Part C        p.u.   IN
                   U2r A       Secondary Voltage, Real Part A           V      OUT
                   U2i A       Secondary Voltage, Imaginary Part A      V      OUT
                   U2r B       Secondary Voltage, Real Part B           V      OUT
                   U2i B       Secondary Voltage, Imaginary Part B      V      OUT
                   U2r C       Secondary Voltage, Real Part C           V      OUT
                   U2i C       Secondary Voltage, Imaginary Part C      V      OUT

Table 2.3: Calculation parameters, ideal 2- or 3-phase VT, load flow, short-circuit calculation
and RMS simulation

                              Parameter        Description              Unit
                              ratio            Ratio
                              seccon           Connection, secondary
                              Usec:A           Secondary voltage A      V
                              Usec:B           Secondary voltage B      V
                              Usec:C           Secondary voltage C      V

The calculation parameters c:Usec:A, c:Usec:B and c:Usec:C show the magnitudes of the cor-
responding complex secondary voltages.

#### 2.2.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation.

Wye-connected voltage transformer:

                                                      1
                                              Us,A =      · Up,A                          (13)
                                                    ratio
                                                      1
                                             Us,B =       · Up,B                          (14)
                                                    ratio
                                                      1
                                             Us,C =       · Up,C                          (15)
                                                    ratio

Open delta-connected voltage transformer:

                                                 1
                                        Us,A =       · (Up,A − Up,B )                     (16)
                                               ratio
                                        Us,B = 0                                          (17)
                                                 1
                                        Us,C =       · (Up,C − Up,B )                     (18)
                                               ratio
where:
<!-- p.11 -->

Up,X is the primary voltage, phase X in [V] (see Section 2.1)

Us,X is the secondary voltage, phase X in [V] (s:U2r X )
ratio is the transmission ratio (c:ratio), where:
                                                              Utap,p
                                                    ratio =
                                                              Utap,s

      Utap,p is the selected primary voltage in [V] (e:ptapset)
      Utap,s is the selected secondary voltage in [V] (e:stapset)

For 2-phase, wye-connected voltage transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

                      Table 2.4: Signals, ideal 2- or 3-phase VT, EMT simulation

                             Signal      Description                   Unit   Type
                             UA          Primary Voltage A             p.u.   IN
                             UB          Primary Voltage B             p.u.   IN
                             UC          Primary Voltage C             p.u.   IN
                             U2r A       Secondary Voltage A           V      OUT
                             U2r B       Secondary Voltage B           V      OUT
                             U2r C       Secondary Voltage C           V      OUT

            Table 2.5: Calculation parameters, ideal 2- or 3-phase VT, EMT simulation

                              Parameter        Description                    Unit
                              ratio            Ratio
                              seccon           Connection, secondary
                              Usec:A           Secondary voltage A            V
                              Usec:B           Secondary voltage B            V
                              Usec:C           Secondary voltage C            V

The calculation parameters c:Usec:A, c:Usec:B and c:Usec:C show the magnitudes of the cor-
responding secondary voltages.
<!-- p.12 -->

### 2.3 Detailed 2- or 3-Phase Voltage Transformer

Detailed voltage transformer models consider the influence of leakage and magnetising current
to the resulting voltage measurement.

#### 2.3.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Saturation is considered with a steady state equivalent. The equivalent circuit is shown in
Figure 2.1.

Figure 2.1: Equivalent circuit for a detailed VT used in load flow, short-circuit calculation and
RMS simulation

Some of the equations below are given in per-unit for readability. The relevant system bases
are calculated as follows:
                          2
                         Utap,p                               Sr                 Utap,p
             Zbase,p =                       Ibase,p = √                Ubase,p = √         (19)
                          Sr                               3 · Utap,p               3
                          2
                         Utap,s                               Sr                 Utap,s
             Zbase,s =                       Ibase,s = √                Ubase,s = √         (20)
                          Sr                               3 · Utap,s               3

where:

Utap,p is the selected primary voltage in [V] (e:ptapset)
Utap,s is the selected secondary voltage in [V] (e:stapset)
Sr is the rated apparent power Sr in [VA] (t:Snom)

Various equivalent impedances, derived from Figure 2.1 and used in the equations for output
signals and calculation parameters, are calculated as follows:
<!-- p.13 -->

Complex impedances:
                                                                   1
                                          z b = (Rb + j · Xb ) ·           (21)
                                                                 Zbase,s
                                                Rm · j · Xm         1
                                         zm =                  ·           (22)
                                                Rm + j · Xm Zbase,p
                                                                 1
                                          z t = Rt + j · Xt ·              (23)
                                                              Zbase,p
                                                           1
                                         z C = j · XC ·                    (24)
                                                         Zbase,p

Equivalent impedances:
                                                  zm · zb
                                       z b∥m =                             (25)
                                                  zm + zb
                                                    z b∥m
                                        k ind =                            (26)
                                                  z t + z b∥m
                                                  z C · (z t + z b∥m )
                                          ze =                             (27)
                                                  z C + (z t + z b∥m )

where:

Rb is the actual burden resistance in [Ω] (e:Rb)
Xb is the actual burden reactance in [Ω], where:

                                                     Xb = ωN · Lb

      Lb is the actual burden inductance in [H] (e:Lb)
Rm is the magnetising resistance in [Ω] (t:Rm)
Xm is the magnetising reactance in [Ω], where:

                                                    Xm = ωN · Lm

      Lb is the magnetising inductance in [H] (t:Lm)
Rt is the leakage resistance in [Ω] (t:Rt)
Xt is the leakage reactance in [Ω], where:

                                                     Xt = ωN · Lt

      Lt is the leakage inductance in [H] (t:Lt)
XC is the stray reactance in [Ω], where:
                                                                1
                                               XC = −
                                                          ωN · Ct · 10−9
      Ct is the stray capacitance in [nF] (e:Ct)
k ind is the complex factor for the inductive voltage divider
ωN is the nominal angular velocity in [rad/s], where:

                                                    ωN = 2 · π · fN

      fN is the nominal frequency of the network in [Hz]
<!-- p.14 -->

Wye-connected voltage transformer:

                                                                    1
                                          U s,A = U p,A · k ind ·                            (28)
                                                                  ratio
                                                                    1
                                          U s,B = U p,B · k ind ·                            (29)
                                                                  ratio
                                                                    1
                                          U s,C = U p,C · k ind ·                            (30)
                                                                  ratio
Open delta-connected voltage transformer:

                                                                           1
                                    U s,A = (U p,A − U p,B ) · k ind ·                       (31)
                                                                         ratio
                                    U s,B = 0                                                (32)
                                                                           1
                                    U s,C = (U p,C − U p,B ) · k ind ·                       (33)
                                                                         ratio

where:

U p,X is the primary voltage, phase X in [V] (see Section 2.1)
U s,X is the secondary voltage, phase X in [V] (s:U2r X + j · s:U2i X)
ratio is the transmission ratio (c:ratio), where:
                                                              Utap,p
                                                    ratio =
                                                              Utap,s

      Utap,p is the selected primary voltage in [V] (e:ptapset)
      Utap,s is the selected secondary voltage in [V] (e:stapset)

For 2-phase, wye-connected voltage transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

Signal connections are identical to the ideal voltage transformer. See Tables 2.1 and 2.2.
<!-- p.15 -->

Table 2.6: Calculation parameters, detailed 2- or 3-phase VT, load flow, short-circuit calculation
and RMS simulation

                       Parameter       Description                         Unit
                       ratio           Ratio
                       seccon          Connection, secondary
                       Usec:A          Secondary voltage A                 V
                       Usec:B          Secondary voltage B                 V
                       Usec:C          Secondary voltage C                 V
                       ip A            Primary Current A                   p.u.
                       ip B            Primary Current B                   p.u.
                       ip C            Primary Current C                   p.u.
                       ib A            Burden Current A                    p.u.
                       ib B            Burden Current B                    p.u.
                       ib C            Burden Current C                    p.u.
                       ileak A         Leakage Current A                   p.u.
                       ileak B         Leakage Current B                   p.u.
                       ileak C         Leakage Current C                   p.u.
                       ub A            Burden Voltage A                    p.u.
                       ub B            Burden Voltage B                    p.u.
                       ub C            Burden Voltage C                    p.u.
                       Zb:r            Burden, Impedance, Real Part        Ω
                       Zb:i            Burden, Impedance, Imaginary Part   Ω
                       Zb:phi          Burden, Impedance, Angle            °
                       Zb:mag          Burden, Impedance, Magnitude        Ω
                       Zb:phirad       Burden, Impedance, Angle            rad

The calculation parameters c:Usec:A, c:Usec:B and c:Usec:C show the magnitudes of the cor-
responding complex secondary voltages.

Note: Per-unit quantities are referred to the primary-side base system

The calculation parameters c:ip A, c:ip B and c:ip C show the complex current magnitudes
flowing into the whole voltage transformer and are calculated as follows:
                                                            up
                                                    ip =                                     (34)
                                                            ze

The calculation parameters c:ib A, c:ib B and c:ib C show the complex current magnitudes
flowing into the burden and are calculated as follows:
                                                         up · k ind
                                                ib =                                         (35)
                                                            zb

The calculation parameters c:ileak A, c:ileak B and c:ileak C show the complex current magni-
tudes flowing into the leakage branch and are calculated as follows:

                                                              up
                                              ileak =                                        (36)
                                                         z t + z b∥m

The calculation parameters c:ub A, c:ub B and c:ub C show the complex voltage magnitudes
at the burden and are calculated as follows:
                                                ub = up · k ind                              (37)
<!-- p.16 -->

where:

up is connection dependent primary voltage in [p.u.]

#### 2.3.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation. The saturation is considered with a
non-linear magnetising inductance. The equivalent circuit is shown in Figure 2.2.

               Figure 2.2: Equivalent circuit for a detailed VT used in EMT simulation

Some of the equations below are given in per-unit for readability. The relevant system bases
are calculated as follows:
                      2
                                            √                             √
                    Utap,p                     2 · Sr                       2 · Utap,p
         Zbase,p =               Ibase,p = √                    Ubase,p =     √          (38)
                      Sr                     3 · Utap,p                          3
                      2
                                            √                             √
                    Utap,s                     2 · Sr                       2 · Utap,s
         Zbase,s =               Ibase,s = √                    Ubase,s =     √          (39)
                      Sr                     3 · Utap,s                          3
                    Ubase,p
           Ψbase =                                                                       (40)
                      ωN
where:

Utap,p is the selected primary voltage in [V] (e:ptapset)
Utap,s is the selected secondary voltage in [V] (e:stapset)

Sr is the rated apparent power Sr in [VA] (t:Snom)
ωN is the nominal angular velocity in [rad/s], where:

                                                    ωN = 2 · π · fN

        fN is the nominal frequency of the network in [Hz]

Wye-connected voltage transformer:
<!-- p.17 -->

Secondary voltages:

             Us,A = ue,A · Ubase,s                                                                  (41)
             Us,B = ue,A · Ubase,s                                                                  (42)
             Us,C = ue,A · Ubase,s                                                                  (43)

Voltage equations:
                                   d                               d
             up,A = (rt · ileak,A +   ileak,A · lt ) + (rb · ib,A + ib,A · lb ) = uleak,A + ue,A    (44)
                                   dt                              dt
                                   d                                d
             up,B = (rt · ileak,B + ileak,B · lt ) + (rb · ib,B + ib,B · lb ) = uleak,B + ue,B      (45)
                                   dt                              dt
                                   d                               d
             up,C = (rt · ileak,C + ileak,C · lt ) + (rb · ib,C + ib,C · lb ) = uleak,C + ue,C      (46)
                                   dt                              dt
Magnetic flux equations:
            d
               ψA = ωN · ue,A                                                                       (47)
            dt
            d
               ψB = ωN · ue,B                                                                       (48)
            dt
            d
               ψC = ωN · ue,C                                                                       (49)
            dt
Current equations:
                             1
           ileak,A = ue,A ·    + ie,A + ib,A                                                        (50)
                            rm
                             1
           ileak,B = ue,B ·    + ie,B + ib,B                                                        (51)
                            rm
                             1
           ileak,C = ue,C ·    + ie,C + ib,C                                                        (52)
                            rm
                      d
              ip,A = up,A · ct + ileak,A = istray,A + ileak,A                                       (53)
                     dt
                      d
              ip,B = up,B · ct + ileak,B = istray,B + ileak,B                                       (54)
                     dt
                      d
              ip,C = up,C · ct + ileak,C = istray,C + ileak,C                                       (55)
                     dt
                                                                                                    (56)

Open delta-connected voltage transformer:

Secondary voltages:

               Us,A = ue,A · Ubase,s                                                                (57)
               Us,B = 0                                                                             (58)
               Us,C = ue,C · Ubase,s                                                                (59)

Voltage equations:
                                    d                               d
    (up,A − up,B ) = (rt · ileak,A +   ileak,A · lt ) + (rb · ib,A + ib,A · lb ) = uleak,A + ue,A   (60)
                                    dt                              dt
                                    d                                d
                0 = (rt · ileak,B + ileak,B · lt ) + (rb · ib,B + ib,B · lb ) = uleak,B + ue,B      (61)
                                    dt                              dt
                                    d                               d
    (up,C − up,B ) = (rt · ileak,C + ileak,C · lt ) + (rb · ib,C + ib,C · lb ) = uleak,C + ue,C     (62)
                                    dt                              dt
<!-- p.18 -->

Magnetic flux equations:

              d
                 ψA = ωN · ue,A                                                            (63)
              dt
              d
                 ψB = 0                                                                    (64)
              dt
              d
                 ψC = ωN · ue,C                                                            (65)
              dt
Current equations:
                                1
            ileak,A = ue,A ·      + ie,A + ib,A                                            (66)
                               rm
            ileak,B = 0                                                                    (67)
                                1
            ileak,C = ue,C ·      + ie,C + ib,C                                            (68)
                               rm
                       d
                ip,A =   (up,A − up,B ) · ct + ileak,A = istray,A + ileak,A                (69)
                      dt
               ip,B = 0                                                                    (70)
                       d
               ip,C = (up,C − up,B ) · ct + ileak,C = istray,C + ileak,C                   (71)
                      dt

where:

Note: Per-unit quantities are referred to the primary-side base system, unless stated otherwise.

Us,X is the secondary voltage, phase X in [V] (s:U2r X)
up,X is the primary voltage, phase X in [p.u.] (see also Section 2.1)

ue,X is the excitation voltage, phase X in [p.u.]
ie,X is the excitation current, phase X in [p.u.] (c:ie X ; see also Section 2.6)
ileak,X is the leakage current, phase X in [p.u.] (s:ileak X )

ib,X is the burden current, phase X in [p.u.] (s:ib X )
istray,X is the current into the stray capacitance, phase X in [p.u.] (c:istray X )
ip,X is the current into the whole voltage transformer, phase X in [p.u.] (s:ip X )
ψX is the magnetic flux, phase X in [p.u.], referred to Ψbase (s:psim X )

rt is the leakage resistance in [p.u.] (t:Rt)
lt is the leakage inductance in [p.u.] (t:Lt)
ct is the stray capacitance in [p.u.] (e:Ct)

rb is the actual burden resistance in [p.u.], referred to Zbase,s (e:Rb)
lb is the actual burden inductance in [p.u.], referred to Zbase,s (e:Lb)
ωN is the nominal angular velocity in [rad/s], where:

                                                    ωN = 2 · π · fN

      fN is the nominal frequency of the network in [Hz]
<!-- p.19 -->

For 2-phase, wye-connected voltage transformers the missing phase remains zero. In the case
of a non-standard phase rotation, the primary phases are rotated accordingly.

                    Table 2.7: Signals, detailed 2- or 3-phase VT, EMT simulation

                   Signal         Description                          Unit     Type
                   UA             Primary Voltage A                    p.u.     IN
                   UB             Primary Voltage B                    p.u.     IN
                   UC             Primary Voltage C                    p.u.     IN
                   U2r A          Secondary Voltage A                  V        OUT
                   U2r B          Secondary Voltage B                  V        OUT
                   U2r C          Secondary Voltage C                  V        OUT
                   U2r A:dt       Secondary Voltage, derivative A      V/s      OUT
                   U2r B:dt       Secondary Voltage, derivative B      V/s      OUT
                   U2r C:dt       Secondary Voltage, derivative C      V/s      OUT
                   ileak A        Leakage Current A                    p.u.     STATE
                   ileak B        Leakage Current B                    p.u.     STATE
                   ileak C        Leakage Current C                    p.u.     STATE
                   ib A           Burden Current A                     p.u.     STATE
                   ib B           Burden Current B                     p.u.     STATE
                   ib C           Burden Current C                     p.u.     STATE
                   ip A           Primary Current A                    p.u.     STATE
                   ip B           Primary Current B                    p.u.     STATE
                   ip C           Primary Current C                    p.u.     STATE
                   psim A         Mag. Flux A                          p.u.     STATE
                   psim B         Mag. Flux B                          p.u.     STATE
                   psim C         Mag. Flux C                          p.u.     STATE
                   ileak A:dt     Leakage Current, derivative A        p.u./s   d/dt
                   ileak B:dt     Leakage Current, derivative B        p.u./s   d/dt
                   ileak C:dt     Leakage Current, derivative C        p.u./s   d/dt
                   ib A:dt        Burden Current, derivative A         p.u./s   d/dt
                   ib B:dt        Burden Current, derivative B         p.u./s   d/dt
                   ib C:dt        Burden Current, derivative C         p.u./s   d/dt
                   ip A:dt        Primary Current, derivative A        p.u./s   d/dt
                   ip B:dt        Primary Current, derivative B        p.u./s   d/dt
                   ip C:dt        Primary Current, derivative C        p.u./s   d/dt
                   psim A:dt      Mag. Flux, derivative A              p.u./s   d/dt
                   psim B:dt      Mag. Flux, derivative B              p.u./s   d/dt
                   psim C:dt      Mag. Flux, derivative C              p.u./s   d/dt

          Table 2.8: Calculation parameters, detailed 2- or 3-phase VT, EMT simulation

                              Parameter        Description              Unit
                              ratio            Ratio
                              seccon           Connection, secondary
                              Usec:A           Secondary voltage A      V
                              Usec:B           Secondary voltage B      V
                              Usec:C           Secondary voltage C      V
                              ie A             Excitation Current A     p.u.
                              ie B             Excitation Current B     p.u.
                              ie C             Excitation Current C     p.u.
                              istray A         Stray Current A          p.u.
                              istray B         Stray Current B          p.u.
                              istray C         Stray Current C          p.u.
<!-- p.20 -->

The calculation parameters c:Usec:A, c:Usec:B and c:Usec:C show the magnitudes of the cor-
responding secondary voltages.
<!-- p.21 -->

### 2.4 Capacitive 2- or 3-Phase Voltage Transformer

The capacitive voltage transformer combines a capacitive voltage divider with a detailed induc-
tive voltage transformer. It also includes compensation circuits commonly found in CVTs. The
model is based on [1], [2] and [3].

Note: Capacitive voltage transformers can only be modelled as wye-connected transformers.

#### 2.4.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Saturation is considered with a steady state equivalent. The equivalent circuit is shown in
Figure 2.3.

Figure 2.3: Equivalent circuit for a capacitive VT used in load flow, short-circuit calculation and
RMS simulation

Some of the equations below are given in per-unit for readability. The relevant system bases
are calculated as follows:
                          2
                         Utap,p                               Sr                 Utap,p
             Zbase,p =                       Ibase,p = √                Ubase,p = √           (72)
                          Sr                               3 · Utap,p               3
                       Ui2                               Sr                       Ui
             Zbase,i =                       Ibase,i = √                Ubase,i = √           (73)
                       Sr                                3 · Ui                     3
                         2
                       Utap,s                               Sr                    Utap,s
             Zbase,s =                       Ibase,s = √                Ubase,s = √           (74)
                        Sr                               3 · Utap,s                   3

where:

Utap,p is the selected primary voltage in [V] (e:ptapset)
Utap,s is the selected secondary voltage in [V] (e:stapset)

Ui is the nominal intermediate voltage in [V] (t:Uinom)
Sr is the rated apparent power Sr in [VA] (t:Snom)
<!-- p.22 -->

Various equivalent impedances, derived from Figure 2.3 and used in the equations for output
signals and calculation parameters, are calculated as follows:

Complex impedances:
                                                           1
                               z b = ·(Rb + j · Xb ) ·                                 (75)
                                                         Zbase,s
                                                                     
                                                    XL,f sc · XC,f sc       1
                            z f sc = Rf sc + j ·                        ·              (76)
                                                   XL,f sc + XC,f sc      Zbase,s
                                       Rm · j · Xm         1
                              zm =                    ·                                (77)
                                      Rm + j · Xm Zbase,i
                                                          1
                                z t = (Rt + j · Xt ) ·                                 (78)
                                                        Zbase,i
                                                   1
                             z C,t = j · XC,t ·                                        (79)
                                                Zbase,i
                                       (Rcomp + j · XL,comp ) · j · XC,comp       1
                          z comp =                                            ·        (80)
                                      (Rcomp + j · XL,comp ) + j · XC,comp Zbase,i
                                                   1
                             z C1 = j · XC1 ·                                          (81)
                                                Zbase,i
                                                   1
                             z C2 = j · XC2 ·                                          (82)
                                                Zbase,i

Equivalent impedances:
                                     z f sc · z b
                            z sec =                                                    (83)
                                    z f sc + z b
                                     z ·z
                         z m∥sec = m sec                                               (84)
                                    z m + z sec
                                        z m∥sec
                            k ind =                                                    (85)
                                    z t + z m∥sec
                                      z C,t · (z t + z m∥sec )
                             z vt =                                                    (86)
                                      z C,t + (z t + z m∥sec )
                              z i = z comp + z vt                                      (87)
                                            z ·z
                              z e = z C1 + C2 i                                        (88)
                                           z C2 + z i

where:

Rb is the actual burden resistance in [Ω] (e:Rb)
Xb is the actual burden reactance in [Ω], where:

                                                      Xb = ωN · Lb

      Lb is the actual burden inductance in [H] (e:Lb)
Rf sc is the ferroresonance suppression coil resistance in [Ω] (t:Rfsc)
XL,f sc is the ferroresonance suppression coil inductive reactance in [Ω], where:

                                                   XL,f sc = ωN · Lf sc

      Lf sc is the ferroresonance suppression coil inductance in [H] (t:Lfsc)
<!-- p.23 -->

XC,f sc is the ferroresonance suppression coil capacitive reactance in [Ω], where:

                                                                 1
                                            XC,f sc = −
                                                          ωN · Cf sc · 10−9

      Cf sc is the ferroresonance suppression coil capacitance in [nF] (t:Cfsc)
Rm is the magnetising resistance in [Ω] (t:Rm)
Xm is the magnetising reactance in [Ω], where:

                                                    Xm = ωN · Lm

      Lb is the magnetising inductance in [H] (t:Lm)
Rt is the leakage resistance in [Ω] (t:Rt)
Xt is the leakage reactance in [Ω], where:

                                                     Xt = ωN · Lt

      Lt is the leakage inductance in [H] (t:Lt)
XC,t is the stray capacitance reactance in [Ω], where:

                                                                 1
                                             XC,f sc = −
                                                           ωN · Ct · 10−9
      Ct is the stray capacitance in [nF] (e:Ct)

Rcomp is the compensation coil resistance in [Ω] (t:Rcomp)
XL,comp is the compensation coil inductive reactance in [Ω], where:

                                               XL,comp = ωN · Lcomp

      Lcomp is the suppression coil inductance in [H] (t:Lcomp)

XC,comp is the compensation coil capacitive reactance in [Ω], where:

                                                                  1
                                          XC,comp = −
                                                          ωN · Ccomp · 10−9

      Ccomp is the suppression coil capacitance in [nF] (e:Ccomp)
XC1 is the primary capacitance reactance in [Ω], where:
                                                                1
                                              XC1 = −
                                                          ωN · C1 · 10−9
      C1 is the primary capacitance in [nF] (t:C1)
XC2 is the secondary capacitance reactance in [Ω], where:
                                                                1
                                              XC1 = −
                                                          ωN · C2 · 10−9
      C2 is the secondary capacitance in [nF] (t:C2)
k ind is the complex factor for the inductive voltage divider
ωN is the nominal angular velocity in [rad/s], where:

                                                    ωN = 2 · π · fN
<!-- p.24 -->

      fN is the nominal frequency of the network in [Hz]

Secondary voltages:

                                         U s,A = ub,A · Ubase,s                            (89)
                                         U s,B = ub,B · Ubase,s                            (90)
                                         U s,C = ub,C · Ubase,s                            (91)

Intermediate voltages:

                                          ub,A = uvt,A · k ind                             (92)
                                          ub,B = uvt,B · k ind                             (93)
                                          ub,C = uvt,C · k ind                             (94)
                                         uvt,A = ui,A − icomp,A · z comp                   (95)
                                         uvt,B = ui,B − icomp,B · z comp                   (96)
                                         uvt,C = ui,C − icomp,C · z comp                   (97)
                                          ui,A = up,A − ip,A · z C1                        (98)
                                          ui,A = up,B − ip,B · z C1                        (99)
                                          ui,A = up,C − ip,C · z C1                       (100)

Intermediate currents:
                                                 up,A
                                          ip,A =                                          (101)
                                                  ze
                                                 up,B
                                          ip,B =                                          (102)
                                                  ze
                                                 up,C
                                          ip,C =                                          (103)
                                                  ze
                                                 ui,A
                                      icomp,A =                                           (104)
                                                  zi
                                                 ui,B
                                      icomp,B =                                           (105)
                                                  zi
                                                 ui,C
                                      icomp,C =                                           (106)
                                                  zi

where:

Note: Per-unit quantities are referred to the intermediate base system, unless stated otherwise.

U s,X is the secondary voltage, phase X in [V] (s:U2r X + j · s:U2i X)
up,X is the primary voltage, phase X in [p.u.] (see also Section 2.1)
ub,X is the burden voltage, phase X in [p.u.]
uvt,X is the voltage seen by the inductive transformer, phase X in [p.u.]

ui,X is the intermediate circuit voltage, phase X in [p.u.]
ip,X is the current flowing into the whole voltage transformer , phase X in [p.u.]
<!-- p.25 -->

icomp,X is current flowing into the compensation branch, phase X in [p.u.]

For 2-phase voltage transformers the missing phase remains zero. In the case of a non-standard
phase rotation, the primary phases are rotated accordingly.

Signal connections are identical to the ideal voltage transformer. See Tables 2.1 and 2.2.

Table 2.9: Calculation parameters, capacitive 2- or 3-phase VT, load flow, short-circuit calcula-
tion and RMS simulation

                      Parameter        Description                         Unit
                      ratio            Ratio
                      seccon           Connection, secondary
                      Usec:A           Secondary voltage A                 V
                      Usec:B           Secondary voltage B                 V
                      Usec:C           Secondary voltage C                 V
                      ip A             Primary Current A                   p.u.
                      ip B             Primary Current B                   p.u.
                      ip C             Primary Current C                   p.u.
                      ib A             Burden Current A                    p.u.
                      ib B             Burden Current B                    p.u.
                      ib C             Burden Current C                    p.u.
                      ileak A          Leakage Current A                   p.u.
                      ileak B          Leakage Current B                   p.u.
                      ileak C          Leakage Current C                   p.u.
                      ub A             Burden Voltage A                    p.u.
                      ub B             Burden Voltage B                    p.u.
                      ub C             Burden Voltage C                    p.u.
                      Zb:r             Burden, Impedance, Real Part        Ω
                      Zb:i             Burden, Impedance, Imaginary Part   Ω
                      Zb:phi           Burden, Impedance, Angle            °
                      Zb:mag           Burden, Impedance, Magnitude        Ω
                      Zb:phirad        Burden, Impedance, Angle            rad
                      ui A             Intermediate Circuit Voltage A      p.u.
                      ui B             Intermediate Circuit Voltage B      p.u.
                      ui C             Intermediate Circuit Voltage C      p.u.
                      icomp A          Compensation Current A              p.u.
                      icomp B          Compensation Current B              p.u.
                      icomp C          Compensation Current C              p.u.
                      irlcomp A        Compensation Current, RL-Branch A   p.u.
                      irlcomp B        Compensation Current, RL-Branch B   p.u.
                      irlcomp C        Compensation Current, RL-Branch C   p.u.
                      uvt A            Intermediate VT Voltage A           p.u.
                      uvt B            Intermediate VT Voltage B           p.u.
                      uvt C            Intermediate VT Voltage C           p.u.
                      ifsc A           Ferroresonance Current A            p.u.
                      ifsc B           Ferroresonance Current B            p.u.
                      ifsc C           Ferroresonance Current C            p.u.

The calculation parameters c:Usec:A, c:Usec:B and c:Usec:C show the magnitudes of the cor-
responding complex secondary voltages.

Most of the calculation quantities correspond to the magnitudes of the corresponding complex
value used in the equations. Quantities which are not explicitly calculated in the equations are
explained below.
<!-- p.26 -->

Note: Per-unit quantities are referred to the intermediate base system

The calculation parameters c:ib A, c:ib B and c:ib C show the complex current magnitudes
flowing into the burden and are calculated as follows:
                                                           ub,X
                                                 ib,X =                                    (107)
                                                            zb

The calculation parameters c:ileak A, c:ileak B and c:ileak C show the complex current magni-
tudes flowing into the leakage branch of the inductive transformer and are calculated as follows:

                                                             uvt,X
                                           ileak,X =                                       (108)
                                                         z t + z m∥sec

The calculation parameters c:irlcomp A, c:irlcomp B and c:irlcomp C show the complex current
magnitudes flowing into the RL-branch of the compensation and are calculated as follows:
                                                        ui,X − uvt,X
                                      irlcomp,X =                                          (109)
                                                     rcomp + j · xL,comp

The calculation parameters c:ifsc A, c:ifsc B and c:ifsc C show the complex current magnitudes
flowing into the ferroresonance suppresion coil and are calculated as follows:
                                                           ub,X
                                                 ib,X =                                    (110)
                                                           z f sc
<!-- p.27 -->

#### 2.4.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation. The saturation is considered with a
non-linear magnetising inductance. The equivalent circuit is shown in Figure 2.4.

             Figure 2.4: Equivalent circuit for a capacitive VT used in EMT simulation

                     2
                                                   √                              √
                    Utap,p                            2 · Sr                          2 · Utap,p
          Zbase,p =                     Ibase,p = √                   Ubase,p =         √          (111)
                     Sr                             3 · Utap,p                             3
                                                  √                               √
                    Ui2                             2 · Sr                        2 · Ui
          Zbase,i =                     Ibase,i = √                   Ubase,i =   √                (112)
                    Sr                              3·U                              3
                      2
                                                   √ i                          √
                    Utap,s                            2 · Sr                      2 · Utap,s
          Zbase,s =                     Ibase,s = √                   Ubase,s =     √              (113)
                     Sr                             3 · Utap,s                         3
                    Ubase,p
           Ψbase =                                                                                 (114)
                      ωN
where:

Utap,p is the selected primary voltage in [V] (e:ptapset)
Utap,s is the selected secondary voltage in [V] (e:stapset)
Ui is the nominal intermediate voltage in [V] (t:Uinom)
Sr is the rated apparent power Sr in [VA] (t:Snom)
ωN is the nominal angular velocity in [rad/s], where:
                                                    ωN = 2 · π · fN
        fN is the nominal frequency of the network in [Hz]

Secondary voltages:
                      Us,A = ue,A · Ubase,s                                                        (115)
                      Us,B = ue,A · Ubase,s                                                        (116)
                      Us,C = ue,A · Ubase,s                                                        (117)
<!-- p.28 -->

Voltage equations:

                     ue,A = up,A − ucomp,A − uleak,A = ub,A = uf sc,A                           (118)
                     ue,B = up,B − ucomp,B − uleak,B = ub,B = uf sc,B                           (119)
                    ue,C = up,C − ucomp,C − uleak,C = ub,C = uf sc,C                            (120)
                                           d
                    ub,A = rb · ib,A + ib,A · lb                                                (121)
                                           dt
                                           d
                    ub,B = rb · ib,B + ib,B · lb                                                (122)
                                           dt
                                           d
                    ub,C = rb · ib,C + ib,C · lb                                                (123)
                                           dt
                                              d
                  uf sc,A = rf sc · if sc,A + iL,f sc,A · lf sc = rf sc · if sc,A + uC,f sc,A   (124)
                                              dt
                                              d
                  uf sc,B = rf sc · if sc,B + iL,f sc,B · lf sc = rf sc · if sc,B + uC,f sc,B   (125)
                                              dt
                                              d
                  uf sc,C = rf sc · if sc,C + iL,f sc,C · lf sc = rf sc · if sc,C + uC,f sc,C   (126)
                                              dt
                    up,A = uC1,A + uC2,A = uC1,A + ucomp,A + ustray,A                           (127)
                     up,B = uC1,B + uC2,B = uC1,B + ucomp,B + ustray,B                          (128)
                     up,C = uC1,C + uC2,C = uC1,C + ucomp,C + ustray,C                          (129)
                                                d
                 ucomp,A = rcomp · irlcomp,A + iRL,comp,A · lcomp                               (130)
                                               dt
                                                d
                 ucomp,B = rcomp · irlcomp,B + iRL,comp,B · lcomp                               (131)
                                               dt
                                                d
                 ucomp,C = rcomp · irlcomp,C + iRL,comp,C · lcomp                               (132)
                                               dt
                                          d
                  uleak,A = rt · ileak,A + ileak,A · lt                                         (133)
                                          dt
                                          d
                  uleak,B = rt · ileak,B + ileak,B · lt                                         (134)
                                          dt
                                          d
                  uleak,C = rt · ileak,C + ileak,C · lt                                         (135)
                                          dt
Magnetic flux equations:

                   d
                      ψA = ωN · ue,A                                                            (136)
                   dt
                   d
                      ψB = ωN · ue,B                                                            (137)
                   dt
                   d
                      ψC = ωN · ue,C                                                            (138)
                   dt
<!-- p.29 -->

Current equations:
                                    1
                  ileak,A = ue,A ·       + ie,A + if sc,A + ib,A                          (139)
                                   rm
                                    1
                  ileak,B = ue,B ·       + ie,B + if sc,B + ib,B                          (140)
                                   rm
                                    1
                  ileak,C = ue,C ·       + ie,C + if sc,C + ib,C                          (141)
                                   rm
                             ue,A − uC,f sc,A      d
                   if sc,A =                    = uC,f sc,A · cf sc + iL,f sc,A           (142)
                                   rf sc          dt
                             ue,B − uC,f sc,B      d
                   if sc,B =                    = uC,f sc,B · cf sc + iL,f sc,B           (143)
                                   rf sc           dt
                             ue,C − uC,f sc,C      d
                   if sc,C =                    = uC,f sc,C · cf sc + iL,f sc,C           (144)
                                   rf sc           dt
                             d                              d
                 icomp,A = ustray,A · ct + ileak,A = ucomp,A · ccomp + iRL,comp,A         (145)
                             dt                            dt
                             d                              d
                 icomp,B = ustray,B · ct + ileak,B = ucomp,B · ccomp + iRL,comp,B         (146)
                             dt                            dt
                             d                              d
                 icomp,C = ustray,C · ct + ileak,C = ucomp,C · ccomp + iRL,comp,C         (147)
                             dt                            dt
                             d
                 istray,A = ustray,A · ct                                                 (148)
                             dt
                             d
                 istray,B = ustray,B · ct                                                 (149)
                             dt
                             d
                 istray,C = ustray,C · ct                                                 (150)
                             dt
                             d
                      ip,A = up,A · c1                                                    (151)
                             dt
                             d
                      ip,B = up,B · c1                                                    (152)
                             dt
                             d
                      ip,C = up,C · c1                                                    (153)
                             dt
                                                                                          (154)

where:

Note: Per-unit quantities are referred to the intermediate base system, unless stated otherwise.

Us,X is the secondary voltage, phase X in [V] (s:U2r X)
up,X is the primary voltage, phase X in [p.u.] (see also Section 2.1)
ue,X is the excitation voltage, phase X in [p.u.]

ie,X is the excitation current, phase X in [p.u.] (c:ie X ; see also Section 2.6)
ustray,X is the voltage at the stray capacitance, phase X in [p.u.] (s:ustray X )
ileak,X is the leakage current, phase X in [p.u.] (s:ileak X )
ib,X is the burden current, phase X in [p.u.] (s:ib X )

if sc,X is the ferroresonance suppression current, phase X in [p.u.] (c:ifsc X )
iL,f sc,X is the current following into the FSC inductance, phase X in [p.u.]
<!-- p.30 -->

istray,X is the current into the stray capacitance, phase X in [p.u.] (c:istray X )

icomp,X is the current into compensation coil, phase X in [p.u.] (c:icomp X )
ip,X is the current into the whole voltage transformer, phase X in [p.u.] (s:i X )
ψX is the magnetic flux, phase X in [p.u.], referred to Ψbase (s:psim X )

c1 is the primary capacitance in [p.u.] (t:C1)
c2 is the secondary capacitance in [p.u.] (t:C2)
rcomp is the compensation coil resistance in [p.u.] (t:Rcomp)
lcomp is the compensation coil coil inductance in [p.u.] (t:Lcomp)

ccomp is the compensation coil capacitance in [p.u.] (e:Ccomp)
rt is the leakage resistance in [p.u.] (t:Rt)
lt is the leakage inductance in [p.u.] (t:Lt)
ct is the stray capacitance in [p.u.] (e:Ct)

rf sc is the ferroresonance suppression coil resistance in [p.u.], referred to Zbase,s (t:Rfsc)
lf sc is the ferroresonance suppression coil inductance in [p.u.], referred to Zbase,s (t:Lfsc)
cf sc is the ferroresonance suppression coil capacitance in [p.u.], referred to Zbase,s (t:Cfsc)

rb is the actual burden resistance in [p.u.], referred to Zbase,s (e:Rb)
lb is the actual burden inductance in [p.u.], referred to Zbase,s (e:Lb)
ωN is the nominal angular velocity in [rad/s], where:

                                                    ωN = 2 · π · fN

      fN is the nominal frequency of the network in [Hz]

For 2-phase voltage transformers the missing phase remains zero. In the case of a non-standard
phase rotation, the primary phases are rotated accordingly.
<!-- p.31 -->

                  Table 2.10: Signals, capacitive 2- or 3-phase VT, EMT simulation

                  Signal           Description                       Unit     Type
                  UA               Primary Voltage A                 p.u.     IN
                  UB               Primary Voltage B                 p.u.     IN
                  UC               Primary Voltage C                 p.u.     IN
                  U2r A            Secondary Voltage A               V        OUT
                  U2r B            Secondary Voltage B               V        OUT
                  U2r C            Secondary Voltage C               V        OUT
                  U2r A:dt         Secondary Voltage, derivative A   V/s      OUT
                  U2r B:dt         Secondary Voltage, derivative B   V/s      OUT
                  U2r C:dt         Secondary Voltage, derivative C   V/s      OUT
                  ileak A          Leakage Current A                 p.u.     STATE
                  ileak B          Leakage Current B                 p.u.     STATE
                  ileak C          Leakage Current C                 p.u.     STATE
                  ib A             Burden Current A                  p.u.     STATE
                  ib B             Burden Current B                  p.u.     STATE
                  ib C             Burden Current C                  p.u.     STATE
                  psim A           Mag. Flux A                       p.u.     STATE
                  psim B           Mag. Flux B                       p.u.     STATE
                  psim C           Mag. Flux C                       p.u.     STATE
                  ustray A         Intermediate VT Voltage           p.u.     STATE
                  ustray B         Intermediate VT Voltage           p.u.     STATE
                  ustray C         Intermediate VT Voltage           p.u.     STATE
                  ileak A:dt       Leakage Current, derivative A     p.u./s   d/dt
                  ileak B:dt       Leakage Current, derivative B     p.u./s   d/dt
                  ileak C:dt       Leakage Current, derivative C     p.u./s   d/dt
                  ib A:dt          Burden Current, derivative A      p.u./s   d/dt
                  ib B:dt          Burden Current, derivative B      p.u./s   d/dt
                  ib C:dt          Burden Current, derivative C      p.u./s   d/dt
                  psim A:dt        Mag. Flux, derivative A           p.u./s   d/dt
                  psim B:dt        Mag. Flux, derivative B           p.u./s   d/dt
                  psim C:dt        Mag. Flux, derivative C           p.u./s   d/dt
                  ustray A:dt      Intermediate VT Voltage           p.u./s   d/dt
                  ustray B:dt      Intermediate VT Voltage           p.u./s   d/dt
                  ustray C:dt      Intermediate VT Voltage           p.u./s   d/dt
<!-- p.32 -->

         Table 2.11: Calculation parameters, detailed 2- or 3-phase VT, EMT simulation

                             Parameter        Description              Unit
                             ratio            Ratio
                             seccon           Connection, secondary
                             Usec:A           Secondary voltage A      V
                             Usec:B           Secondary voltage B      V
                             Usec:C           Secondary voltage C      V
                             ie A             Excitation Current A     p.u.
                             ie B             Excitation Current B     p.u.
                             ie C             Excitation Current C     p.u.
                             istray A         Stray Current A          p.u.
                             istray B         Stray Current B          p.u.
                             istray C         Stray Current C          p.u.
                             iA               Primary Current A        p.u.
                             iB               Primary Current B        p.u.
                             iC               Primary Current C        p.u.
                             icomp A          Compensation Current A   p.u.
                             icomp B          Compensation Current B   p.u.
                             icomp C          Compensation Current C   p.u.
                             ifsc A           FSC Current A            p.u.
                             ifsc B           FSC Current B            p.u.
                             ifsc C           FSC Current C            p.u.
<!-- p.33 -->

### 2.5 Ideal Single-Phase Voltage Transformer

For compatibility reasons, single-phase voltage transformers also provide a set of output signals
with phase designation (s:U2r A and s:U2i A). These identical to the default signal (s:U2r s:U2i)
and are therefore not listed in the equations below.

#### 2.5.1 Load Flow, Short-Circuit Calculation and RMS Simulation

Connected to A, B or C:

                                                        1
                                                Us =        · U p,X                        (155)
                                                      ratio
                                             3U s,0 = 0                                    (156)

Connected to N:

                                              1
                                      Us =        · (U p,A + U p,B + U p,C )               (157)
                                            ratio
                                   3U s,0 = U s                                            (158)

where:

U p,X is the primary voltage, phase X in [V] (see Section 2.1)
U s is the secondary voltage in [V] (s:U2r + j · s:U2i)
3U s,0 is the secondary zero sequence voltage in [V] (s:U0x3r + j · s:U0x3i)
ratio is the transmission ratio ratio = Utap,p /Utap,s (c:ratio), where:

        Utap,p is the selected primary voltage in [V] (e:ptapset)
        Utap,s is the selected secondary voltage in [V] (e:stapset)

Table 2.12: Signals, single-phase VT, balanced load flow, short-circuit calculation and RMS
simulation

                     Signal     Description                               Unit   Type
                     Ur p       Primary Voltage, Real Part                p.u.   IN
                     Ui p       Primary Voltage, Imaginary Part           p.u.   IN
                     U2r        Secondary Voltage, Real Part              V      OUT
                     U2i        Secondary Voltage, Imaginary Part         V      OUT
                     U2r A      Secondary Voltage, Real Part              V      OUT
                     U2i A      Secondary Voltage, Imaginary Part         V      OUT
                     U0x3r      3*U0, Real Part                           V      OUT
                     U0x3i      3*U0, Imaginary Part                      V      OUT
<!-- p.34 -->

Table 2.13: Signals, ideal single-phase VT, unbalanced load flow, short-circuit calculation and
RMS simulation

                     Signal     Description                            Unit       Type
                     Ur A       Primary Voltage, Real Part A           p.u.       IN
                     Ui A       Primary Voltage, Imaginary Part A      p.u.       IN
                     Ur B       Primary Voltage, Real Part B           p.u.       IN
                     Ui B       Primary Voltage, Imaginary Part B      p.u.       IN
                     Ur C       Primary Voltage, Real Part C           p.u.       IN
                     Ui C       Primary Voltage, Imaginary Part C      p.u.       IN
                     U2r        Secondary Voltage, Real Part           V          OUT
                     U2i        Secondary Voltage, Imaginary Part      V          OUT
                     U2r A      Secondary Voltage, Real Part           V          OUT
                     U2i A      Secondary Voltage, Imaginary Part      V          OUT
                     U0x3r      3*U0, Real Part                        V          OUT
                     U0x3i      3*U0, Imaginary Part                   V          OUT

Table 2.14: Calculation parameters, ideal single-phase VT, load flow, short-circuit calculation
and RMS simulation

                              Parameter       Description                  Unit
                              ratio           Ratio
                              seccon          Connection, secondary
                              Usec            Secondary voltage            V
                              U0x3            3*U0 Secondary voltage       V

The calculation parameters c:Usec and c:U0x3 show the magnitudes of the corresponding com-
plex secondary voltages.

#### 2.5.2 EMT Simulation

The model for EMT simulation uses instantaneous values instead of the complex phasors used
in load flow, short-circuit calculation and RMS simulation.

Connected to A, B or C:

                                                       1
                                                Us =       · Up,X                        (159)
                                                     ratio
                                             3Us,0 = 0                                   (160)

Connected to N:

                                             1
                                      Us =       · (Up,A + Up,B + Up,C )                 (161)
                                           ratio
                                   3Us,0 = Us                                            (162)

where:

Up,X is the primary voltage, phase X in [V] (see Section 2.1)
Us is the secondary voltage in [V] (s:U2r )
<!-- p.35 -->

3Us,0 is the secondary zero sequence voltage in [V] (s:U0x3r )

ratio is the transmission ratio ratio = Utap,p /Utap,s (c:ratio), where:
      Utap,p is the selected primary voltage in [V] (e:ptapset)
      Utap,s is the selected secondary voltage in [V] (e:stapset)

                     Table 2.15: Signals, ideal single-phase VT, EMT simulation

                              Signal      Description         Unit   Type
                              UA          Primary Voltage A   p.u.   IN
                              UB          Primary Voltage B   p.u.   IN
                              UC          Primary Voltage C   p.u.   IN
                              U2r         Secondary Voltage   V      OUT
                              U2r A       Secondary Voltage   V      OUT
                              U0x3r       3*U0                V      OUT
<!-- p.36 -->

### 2.6 Saturation Characteristic

This section describes the saturation characteristics available for EMT simulation.

#### 2.6.1 Piecewise linear saturation

                                 1
                      Iknee +
                                     · (ΨX − Ψknee )    if ΨX > Ψknee
                      
                      
                              Lm,sat
                      
                        1
               Ie,X =      · ΨX                          if − Ψknee ≤ ΨX ≤ Ψknee      (163)
                      
                       Lm
                                    1
                      
                      
                      −Iknee +          · (ΨX + Ψknee ) if ΨX < −Ψknee
                      
                      
                                 Lm,sat

where:

Ie,X is the excitation current, phase X in [A]
ΨX is the magnetic flux, phase X in [Vs]
Ψknee is the knee-point flux in [Vs]
Iknee is the knee-point current in [A]
Lm is the unsaturated magnetising inductance in [H] (t:Lm)
Lm,sat is the saturated magnetising inductance in [H] (t:Lmsat)

The relevant parameters at knee-point are calculated as follows:

                                             Ψknee = ψinp · Ψbase                     (164)
                                                     Ψknee
                                             Iknee =                                  (165)
                                                      Lm
where:

ψinp is the knee flux input in [p.u.] (t:psi0)
Lm is the unsaturated magnetising inductance in [H] (t:Lm)

#### 2.6.2 Polynomial saturation

                                   1
                      
                      
                       Iknee +        · (ΨX − Ψknee )    if ΨX > Ψknee
                                L
                      
                                 m,sat
                      
                      
                      
                                                 !
                                              k
                       1                  ΨX sat
               Ie,X =       · ΨX · 1 +                    if − Ψknee ≤ ΨX ≤ Ψknee     (166)
                      
                       Lm                 Ψ0
                      
                      
                      
                                    1
                      −Iknee +           · (ΨX + Ψknee ) if ΨX < −Ψknee
                      
                      
                                  Lm,sat

where:

Ie,X is the excitation current, phase X in [A]
<!-- p.37 -->

ΨX is the magnetic flux, phase X in [Vs]

Ψknee is the knee-point flux in [Vs]
Ψ0 is the nominal flux in [Vs]
Iknee is the knee-point current in [A]

ksat is the saturation exponent (e:ksat)
Lm is the unsaturated magnetising inductance in [H] (t:Lm)
Lm,sat is the saturated magnetising inductance in [H] (t:Lmsat)

The relevant parameters at knee-point and the nominal flux are calculated as follows:

                                                            ksat + 1
                                     Ψknee = ψinp · Ψbase ·                             (167)
                                                              ksat
                                                             
                                                        Lm
                                                                      
                                                   Lm ,sat      −  1 
                                             − ln                    
                                                       ksat + 1      

                                         k0 =
                                                              ksat
                                                         k0
                                        Ψ0 = Ψknee · e                                  (168)
                                                               ksat
                                              Ψknee      Lm
                                      Iknee =       ·                                   (169)
                                               Lm       Lm ,sat

where:

ψinp is the knee flux input in [p.u.] (t:psi0)
Lm is the unsaturated magnetising inductance in [H] (t:Lm)

Lm,sat is the saturated magnetising inductance in [H] (t:Lmsat)
<!-- p.38 -->

## 3 References

[1] L. Kojovic, M. Kezunovic, and C. Fromen, “A new method for the ccvt performance analysis
    using field measurements, signal processing and emtp modeling,” IEEE Transactions on
    Power Delivery, vol. 9, no. 4, 1994.
[2] M. Kezunovic, L. Kojovic, V. Skendzic, C. W. Fromen, D. R. Sevcik, and S. L. Nilsson, “Dig-
    ital models of coupling capacitor voltage transformers for protective relay transient studies,”
    IEEE Transactions on Power Delivery, vol. 7, no. 4, 1992.

[3] D. Fernandes Jr., W. L. A. Neves, and J. C. A. Vasconcelos, “Identification of parameters for
    coupling capacitor voltage transformers,” Proceedings of IPST, no. 01IPST080, 2001.
