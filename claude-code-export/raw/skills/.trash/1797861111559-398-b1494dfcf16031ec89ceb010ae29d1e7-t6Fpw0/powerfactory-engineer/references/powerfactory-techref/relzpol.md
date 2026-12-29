# PowerFactory 2025 Technical Reference: Distance Polarising (RelZpol, TypZpol)

Source: `TechRef_RelZpol.pdf`, DIgSILENT PowerFactory 2025, 21 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Distance Polarising Type (TypZpol) (p.5)
    - 1.1.1 Basic Data (p.5)
    - 1.1.2 Polarisation (p.5)
    - 1.1.3 Impedance Calculation (p.6)
  - 1.2 Distance Polarising (RelZpol) (p.6)
  - 1.3 Polarising Methods (p.7)
    - 1.3.1 Self-Polarisation (p.7)
    - 1.3.2 Cross-Polarisation (p.7)
    - 1.3.3 Cross-Polarisation (Line-Line) (p.7)
    - 1.3.4 Positive Sequence Polarisation (p.8)
    - 1.3.5 Memory Polarisation (p.8)
    - 1.3.6 Mixed Polarisation (p.8)
    - 1.3.7 Adaptive Polarisation (p.9)
  - 1.4 Earth Fault Compensation (p.10)
    - 1.4.1 Complex (p.10)
    - 1.4.2 Alternative Inputs (p.10)
    - 1.4.3 Decoupled (p.11)
    - 1.4.4 Mutual Earth Fault Compensation (p.11)
  - 1.5 Impedance Calculation Methods (p.12)
    - 1.5.1 Classical (p.12)
    - 1.5.2 RMD Method (p.12)
- 2 Calculation Models (p.14)
  - 2.1 Supervisory Signals (p.14)
  - 2.2 Voltage Memory (p.15)
  - 2.3 Phase-Phase/Phase-Earth (without R,X Signals) (p.15)
  - 2.4 Phase-Phase/Phase-Earth (with R,X Signals) (p.17)
  - 2.5 Phase-Phase, Phase-Earth and Earth Fault Switching (p.19)
  - 2.6 Fault Type Switching (p.19)
- 3 References (p.20)

---
<!-- p.5 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the Distance Polarising unit for protection devices in PowerFactory.

In distance protection devices the polarising units are used to pre-process the measured cur-
rents and voltages for subsequent use in directional determination or distance zones. Depend-
ing on the specific device, a single polarising unit may be connected to all zones or each zone
may be connected to a separate polarising unit.

### 1.1 Distance Polarising Type (TypZpol)

The Distance Polarisation Type defines the general characteristic and available ranges. All
ranges available for a given option should be entered, unless explicitly specified otherwise, to
ensure correct operation of the unit.

#### 1.1.1 Basic Data

The Polarisation Unit selection primarily specifies the number of outputs available. The “Phase-
Phase/Phase-Earth” variant is used for for multifunctional applications and offers outputs for
all six measurement loops. The “Phase-Earth”, “Phase-Phase” and “Earth Fault Switching”
variants are mostly used in relays with separated phase-phase and phase-earth characteristics
and offer outputs for three loops. The “Fault Type Switching” variant is used in some niche device
models and only offers one output loop. For detailed information please refer to Section 2.

The Zone selection is mostly used for documentation purposes and for grouping in the RX
diagram.

The Secondary Ohm configuration defines the representation of secondary impedances. The
default value “sec.Ohm” has no special consideration, but if “sec.Ohm*In” is selected all sec-
ondary impedances are multiplied with the nominal current and operating currents will be divided
by the nominal current. Please refer to Section 2 for detailed information. This configuration also
has an influence on the range definitions of connected distances zones. Please refer to the cor-
responding Technical Reference documents.

The Earth fault factor and Mutual earth fault factor inputs define the earth fault compensation.
Please note, that the mutual earth fault compensation can only be configured if the earth fault
compensation is configured. Polarising units configured as “Phase-Phase” do not require earth
fault compensation. Please refer to Section 1.4 for a detailed description of available options.

#### 1.1.2 Polarisation

The Voltage polarisation defines the main polarising method employed to calculate the polarisa-
tion signals. Please refer to Section 1.3 for a detailed description of available polarising methods
and possible combinations.

The Voltage memory defines additional ranges required by the voltage memory, if enabled.
Please refer to Section 2 detailed information.

The Voltage polarisation after memory expired can be used to define an alternative polarising
method, to be used after an existing voltage memory expired. The available polarising methods
<!-- p.6 -->

are identical to the main polarising selection, excluding the “Adaptive” method. If “None” is
selected, the configured main polarising method will be used after the memory expired. This
configuration is not available for the “Adaptive” method even though it uses a voltage memory.

The Adaptive polarisation defines additional ranges required by the “Adaptive” method and is
only available if the main polarising method is set to “Adaptive”

#### 1.1.3 Impedance Calculation

The Impedance Calculation is only available if the polarising unit is configured as “Phase-
Phase/Phase-Earth”, If “Has addtional R,X signals” is enabled additional impedance output
signals become available. Please refer to Section 1.5 for detailed information about the avail-
able methods.

### 1.2 Distance Polarising (RelZpol)

The Distance Polarisation holds the actual settings of the unit, depending on the type configu-
ration. The overall layout is analogue to the Distance Polarisation Type and settings correspond
to the ranges provided there.
<!-- p.7 -->

### 1.3 Polarising Methods

The following definitions are used throughout the description of the polarising methods:

U i is the complex measured line-ground voltage for phases A, B, C in sec.V
U ij is the complex measured line-line voltage between phases AB, BC, CA in sec.V
U pol,i is the complex polarised line-ground voltage for phases A, B, C in sec.V

U pol,ij is the complex polarised line-line voltage between phases AB, BC, CA in sec.V

#### 1.3.1 Self-Polarisation

The basic polarising method, using the input voltage as polarised voltage.

                           U pol,A = U A                    U pol,AB = U AB
                           U pol,B = U B                    U pol,BC = U BC
                           U pol,C = U C                    U pol,CA = U CA

#### 1.3.2 Cross-Polarisation

Widley used polarising method, sometimes also referred to as Quadrature-Polarising, using the
rotated voltage on the opposite side of the vector diagram. Please note that the magnitude
scaling is usually not part of the polarisation, but is performed here to achieve comparable
voltage vectors for multiple devices employing different polarising methods.
                             1                                        √
                  U pol,A = √ · U BC · eȷ90°             U pol,AB =       3 · U C · e−ȷ90°
                              3
                             1                                        √
                  U pol,B = √ · U CA · eȷ90°             U pol,BC =       3 · U A · e−ȷ90°
                              3
                             1                                        √
                  U pol,C = √ · U AB · eȷ90°             U pol,CA =       3 · U B · e−ȷ90°
                              3

#### 1.3.3 Cross-Polarisation (Line-Line)

Similar to Cross-Polarisation, but uses line-line voltages as a substitute for the line-ground volt-
ages.
                         1                                    1
              U pol,A = √ · U BC · eȷ90°          U pol,AB = √ · (U BC − U CA ) · eȷ90°
                          3                                    3
                         1                                    1
              U pol,B = √ · U CA · eȷ90°          U pol,BC = √ · (U CA − U AB ) · eȷ90°
                          3                                    3
                         1                                    1
              U pol,C = √ · U AB · eȷ90°          U pol,CA = √ · (U AB − U BC ) · eȷ90°
                          3                                    3
<!-- p.8 -->

#### 1.3.4 Positive Sequence Polarisation

Polarisation with the positive-sequence equivalent of the voltage.
           U pol,A = U 1                                       U pol,AB = U 1,LL
                                       √                                                     √ 
           U pol,B = U 1 · −0.5 + ȷ0.5 · 3                     U pol,BC = U 1,LL · −0.5 + ȷ0.5 · 3
                                       √                                                     √ 
           U pol,C = U 1 · −0.5 − ȷ0.5 · 3                     U pol,CA = U 1,LL · −0.5 − ȷ0.5 · 3
where:

U 1 is the complex positive-sequence voltage calculated from line-ground voltages in sec.V
U 1,LL is the complex positive-sequence voltage calculated from line-line voltages in sec.V

#### 1.3.5 Memory Polarisation

Polarisation with voltage memory can be either conditional (“Activated by threshold” and “Ac-
tivated by signal”) or continuous (“Continuous”) voltage memory. Memory polarisation uses
self-polarisation, except if the main polarisation use positive sequence polarisation. In the latter
case the memory polarisation also uses positive sequence polarisation.

If continuous voltage memory is used, the resulting polarised voltages are calculated as follows:
                                  U pol = (1 − kp ) · U pol, meas + kp · U pol, mem
where:

U pol is the resulting complex polarised voltage in sec.V
U pol, meas is the complex polarised voltage from the main polarisation in sec.V
U pol, mem is the complex polarised voltage from memory polarisation in sec.V
kp is the distribution factor (e:pol2k)

Please refer to Section 2 for detailed information, specifically for the conditional and dynamic
behaviour.

#### 1.3.6 Mixed Polarisation

A combination of two polarising methods that is often used as a fallback after the voltage mem-
ory expired. The please refer to the preceding sections for detailed descriptions of the individual
polarising methods. The resulting polarised voltage is calculated as follows:
                                   U pol = (1 − kp ) · U pol, main + kp · U pol, add
where:

U pol is the resulting complex polarised voltage in sec.V
U pol, main is the complex polarised voltage from the main polarisation in sec.V
U pol, add is the complex polarised voltage from the additional polarisation in sec.V
kp is the distribution factor (e:pol2k)

Mixed Polarisation cannot be used in combination with continuous voltage memory.
<!-- p.9 -->

#### 1.3.7 Adaptive Polarisation

Polarising method, primarily used by Siemens devices, that switches between multiple polarising
methods, depending on the availability and magnitude of voltages. A simplified version of the
internal decision process, outlined in [2, Figure 3.8.2], is given below.

    1. The first 50 ms after fault inception always use Memory Polarisation;
    2. Afterwards, by default, self-polarisation is used;
    3. If Self-Polarisation provides insufficient magnitudes Cross-Polarisation is used;
    4. If even Cross-Polarisation provides insufficient magnitudes then Self-Polarisation is used.

Adaptive Polarisation can only be used as a stand-alone polarising method.
<!-- p.10 -->

### 1.4 Earth Fault Compensation

Earth Fault Compensation is used to compensate the influence of the zero-sequence current
during single-phase-to-ground or two-phase-to-ground faults. The compensation is applied to
the operating currents and influences the line-ground impedance calculation. Please refer to
Section 1.5 for a detailed description of the impedance calculation and Section 2 for the operat-
ing currents.

Note: If the relay is connected at a line, the buttons in the dialog can be used to automatically
     determine the compensation factor. Corresponding scripting functions are also available.
     Please refer to the Scripting References for detailed information.

#### 1.4.1 Complex

The complex compensation factor in its most widely used representation is calculated as follows:
                                                    Z0 − Z1
                                             k0 =
                                                     3 · Z1

where:

k 0 is the complex compensation factor (e:k0 and e:phik0)
Z 0 is the complex zero-sequence impedance of the line in Ω
Z 1 is the complex positive-sequence impedance of the line in Ω

#### 1.4.2 Alternative Inputs

Alternative representations of the compensation factor and the corresponding conversion to the
canonical representation are shown below:

    • Z0 / Z1:
                                                    Z0
                                             k=        = 3 · k0 + 1
                                                    Z1

    • (Z0 - Z1) / Z1:
                                                  Z0 − Z1
                                            k=            = 3 · k0
                                                    Z1

    • RAZFE:                                                            
                                              X0 − X1          X0 − X1
                                         k0 =         ̸
                                               3 · X1          R0 − R1

where:

k is the alternative complex compensation factor
k 0 is the canonical complex compensation factor
Z 0 is the complex zero-sequence impedance of the line in Ω
Z 1 is the complex positive-sequence impedance of the line in Ω
<!-- p.11 -->

#### 1.4.3 Decoupled

The decoupled version of the compensation factor is primarily used in Siemens devices. It is
calculated as follows:

                          RE   R0 − R1                           XE   X0 − X1
                             =                                      =
                          RL    3 · R1                           XL    3 · X1
where:

RE
   is the resistive compensation factor (e:ReRl)
RL
XE
   is the reactive compensation factor (e:XeXl)
XL
R0 is the zero-sequence resistance of the line in Ω
R1 is the positive-sequence resistance of the line in Ω
X0 is the zero-sequence reactance of the line in Ω
X1 is the positive-sequence reactance of the line in Ω

Decoupled and complex compensation factors can be converted as follows:

    • Decoupled to Complex:
                                                    
                          RE              XE
                   k0 =      · cos φL + ȷ    · sin φL · (cos (−φL ) + ȷ sin (−φL ))
                          RL              XL
    • Complex to Decoupled:
                                                                                        
                      RE            cos φk0 + φL            XE            sin φk0 + φL
                         = |k 0 | ·                            = |k 0 | ·
                      RL                cos φL              XL                sin φL

where:

RE
   is the resistive compensation factor (e:ReRl)
RL
XE
   is the reactive compensation factor (e:XeXl)
XL
k 0 is the complex compensation factor (e:k0 and e:phik0)
φL is the line angle in deg (e:lineangle)

#### 1.4.4 Mutual Earth Fault Compensation

Mutual earth fault compensation compensates the influence of zero-sequence currents in paral-
lel lines. The equations are identical to the normal earth fault compensation, but use the mutual
zero-sequence coupling impedance.

The mutual impedance compensation can be suppressed, for example if the fault is actually on
the coupled line, by configuring a suitable Earth Current Ratio (e:PcompRatio). The compensa-
tion becomes active if the following applies:
                                          |3I 0 |
                                                  ≥ PcompRatio
                                          3I 0,m
<!-- p.12 -->

### 1.5 Impedance Calculation Methods

The following definitions are used throughout the description of the impedance calculation meth-
ods:

Z i is the complex line-ground impedance for phases A, B, C in sec. Ω
Z ij is the complex line-line impedance between phases AB, BC, CA in sec. Ω
U i is the complex measured line-ground voltage for phases A, B, C in sec.V
U ij is the complex measured line-line voltage between phases AB, BC, CA in sec.V
I i is the complex measured phase current for phases A, B, C in sec.A
I ij is the complex measured phase-phase current between phases AB, BC, CA in sec.A
3I 0 is the complex earth return current in sec.A
3I 0,m is the complex earth return current of the coupled line in sec.A

Note: The phase-phase currents are a calculated quantity as, apart from actual short-circuit
     conditions, there is no direct connection between phases.

#### 1.5.1 Classical

The Classical impedance calculation uses the following equations:

    • With complex compensation:
                                                                Ui
                                           Zi =
                                                 I i + k 0 · 3I 0 + k 0,m · 3I 0,m
                                                 U ij
                                          Z ij =
                                                 I ij

    • With decoupled compensation:
                     RE              RM                                   XE              XM
          I R,i = I i +    · 3I 0 +      · 3I 0,m               I x,i = I i +    · 3I 0 +     · 3I 0,m
                     RL               RL                                  XL               XL
                 ℜ(U i ) · ℜ(I X,i ) + ℑ(U i ) · ℑ(I X,i )            ℑ(U i ) · ℜ(I R,i ) − ℜ(U i ) · ℑ(I R,i )
           Ri =                                                 Xi =
                ℜ(I R,i ) · ℜ(I X,i ) + ℑ(I R,i ) · ℑ(I X,i )        ℜ(I R,i ) · ℜ(I X,i ) + ℑ(I R,i ) · ℑ(I X,i )

                                                      Z i = Ri + jXi
                                                            U ij
                                                     Z ij =
                                                            I ij

#### 1.5.2 RMD Method

The RMD Method is derived from [1], is primarily used in modern Siemens distance protection
devices. This method compensates the influence of the fault resistance on the reactance cal-
culation using either the negative-or zero-sequence current. Depending on the determined fault
type, the following equations are used to calculate the reactance X and the fault resistance RF :
<!-- p.13 -->

    • 3-Phase:
                                             ℑ U 1 · I cmp · e−ȷφcmp · sin φL
                                                                     
                                          X=                                 
                                              ℑ eȷφL · I 1 · I cmp · e−ȷφcmp
                                                ℑ (U 1 · e−ȷφL · I ∗1 )
                                         RF =
                                                ℑ I cmp · e−ȷφL · I ∗1
                                                                       

    • Line-Line:
                                              ℑ U ij · I cmp · e−ȷφcmp · sin φL
                                                                        
                                         X=                                     
                                                ℑ eȷφL · I ij · I cmp · e−ȷφcmp
                                                    ℑ U ij · e−ȷφL · I ∗ij
                                                                            
                                         RF = 2 ·
                                                  ℑ I cmp − I 0 · e−ȷφL · I ∗ij
                                                                                 

    • Line-Ground:
                                           ℑ U i · I cmp · e−ȷφcmp · sin φL
                                                                    
                           X=                                                              
                               ℑ eȷφL · I i + k 0 · 3I 0 + k 0,m · 3I 0,m · I cmp · e−ȷφcmp
                                                                                 ∗ 
                                ℑ U i · e−ȷφL · I i + k 0 · 3I 0 + k 0,m · 3I 0,m
                           RF =                                                   ∗ 
                               ℑ I cmp · e−ȷφL · I i + k 0 · 3I 0 + k 0,m · 3I 0,m

where:

I cmp is the compensation current, which is selected as follows:
          • I 1 for 3-phase faults
          • I 2 for line-line loops
          • I 2 or I 0 for line-ground loops, depending on the configuration (e:IFsub)
       In addition, the compensation current is rotated from the sequence-domain into the corre-
       sponding phase-domain, where applicable.
φcmp is an additional compensation angle in deg, which is selected as follows:

          • φcmp,2 (e:CompAngle2) for 3-phase faults and line-line loops
          • φcmp,2 (e:CompAngle2) or φcmp,0 (e:CompAngle0) for line-ground loops, depending on
            the configuration (e:IFsub)
φL is the line angle in deg (e:lineangle)

Because the RMD Method only calculates the reactance and the fault resistance, the resulting
output impedance is calculated as follows:
                                                           X
                                             Z = RF +           + ȷX
                                                         tan φL

Note: The line-line and line-ground equations are only applied to faulted loops, as healthy loops
     would be negatively impacted by applying the compensation. Healthy loops always use
     the 3-phase equations.
<!-- p.14 -->

## 2 Calculation Models

In general all voltage and current signals should be connected to ensure correct operation of
the polarising unit. Furthermore, the signals must be connected to a measurement providing
phasor quantities in EMT simulations.

### 2.1 Supervisory Signals

In many applications the supervisory signals are not required and don’t need to be connected.
For some configurations however, supervisory signals should be connected to ensure correct
operation of the unit. The following configurations should have the supervisory signals con-
nected:

    • Units configured as “Earth Fault Switching” or “Fault Type Switching”;

    • Units using “Adaptive” polarisation;
    • Units using voltage memory which is “Activated by signal”.

In order to facilitate integration with different starting units the supervisory signals are available
as phase-encoded signals (s:wsup A, s:wsup B, s:wsup C and s:wearth) and as loop-encoded
signal (s:wloop). These can be used separately or in combination. Supervisory signals which
are not connected are treated as released.

When evaluating supervisory information from phase-encoded signals, the following logic ap-
plies:

    • Line-Ground loops are released if the starting signal for the corresponding phase and the
      earth fault signal release;

    • Line-Line loops are released if the starting signals for both corresponding phases release.

The loop-encoded supervisory information directly indicates the released loops as a integer
value, where each bit of the binary representation corresponds to a loop as shown below:

                                Table 2.1: Bit-wise layout of the loop signal

                                     Bit     5      4      3     2    1    0
                                    Loop    CA     BC     AB    C    B    A

For example, a combination of the A, B and AB loops is encoded as 001011 (binary is read and
written from right to left) and results in the following integer value:

                            0 · 25 + 0 · 24 + 1 · 23 + 0 · 22 + 1 · 21 + 1 · 20 = 11

Note: This conversion can also be performed with the Windows Calculator in Programmer
     mode.
<!-- p.15 -->

### 2.2 Voltage Memory

The voltage memory stores the measured voltages and will be used for the calculation polari-
sation voltages. The memory activation conditions are evaluated separately for each measure-
ment loop. Based on the selected activation criterion the following applies:

    • Activated by threshold: The polarisation voltage drops below the Activation threshold
      (e:memuse);
    • Activated by signal: The supervisory signals indicate the loop;
    • Continuous: The memory is always active.

The voltage memory remains active until the activation condition no longer applies or if the
memory expires. The memory expires after the input voltage drops below the configured Syn-
chronisation threshold (e:memreset) and the configured Memory length (e:Tmem) elapsed. If
the voltage recovers above the threshold the memory is filled again. In order to avoid voltage
jumps, the whole memory length will be emptied and re-synchronised once the memory started
to empty itself, even if the voltage recovers before the memory expired.

For “Continuous” voltage memory with “Pos. Sequence” polarisation, and additional option Do
not synchronise faulted loops (t:iremfloop) can be enabled. This will prevent the synchronisation
of the voltage memory for faulted loops, even if there is sufficient voltage. This is used to enforce
memory expiration when protecting series compensated lines.

In load flow or short-circuit calculations the time dimension can not be considered. If the memory
activates it will never expire, unless the input (pre-fault) voltage is already below the synchroni-
sation threshold. In the latter case the memory is considered to be already expired.

The signals Voltage memory expired (s:memExp), or Voltage memory expired (s:memgExp)
and Line-Line voltage memory expired (s:memExp) for “Phase-Phase/Phase-Earth” configura-
tions, indicate an expiration of the memory.

Note: Polarising units with voltage memory require the Clock (s:clock) signal to be connected
     in EMT simulations.

### 2.3 Phase-Phase/Phase-Earth (without R,X Signals)

The “Phase-Phase/Phase-Earth” configuration without R,X signals provides input signals for
three phase currents and voltages and output signals for all six measurement loops.

The operating currents are calculated as follows:

                  I op,A = I A + k 0 · 3I 0 + k 0,m · 3I 0,m           I op,AB = I A − I B
                  I op,B = I B + k 0 · 3I 0 + k 0,m · 3I 0,m           I op,BC = I B − I C
                  I op,C = I C + k 0 · 3I 0 + k 0,m · 3I 0,m           I op,CA = I C − I A

where:

I op,i is the complex operating current in sec.A for phases A,B,C (s:Igopr and s:Igopi)

I op,ij is the complex line-line operating current in sec.A for phases AB,BC,CA (s:Iopr and s:Iopi)

I i is the complex current input in sec.A for phases A,B,C (s:wIr and s:wIi)
<!-- p.16 -->

3I 0 is the complex zero sequence current in sec.A (s:wI0x3r and s:wI0x3i)

3I 0,m is the complex mutual zero sequence current in sec.A (s:wI0mx3r and s:wI0mx3i)

k0 is the complex compensation factor (e:k0 and e:phik0)

k0,m is the complex mutual compensation factor (e:k0m and e:phik0m)

If Secondary Ohm is configured as “sec.Ohm*In” the operating currents calculated above, I op,i
and I op,ij , are additionally divided by the nominal current from the connected measurement,
Inom :
                              ′        I op,i                       ′         I op,ij
                            I op,i =                              I op,ij =
                                       Inom                                   Inom

The operating voltages are calculated as follows:

                          U op,A = U A                        U op,AB = U A − U B
                          U op,B = U B                        U op,BC = U B − U C
                          U op,C = U C                        U op,CA = U C − U A

where:

U op,i is the complex operating voltage in sec.V for phases A,B,C (s:Ugopr and s:Ugopi)

U op,ij is the complex line-line operating voltage in sec.V for phases AB,BC,CA (s:Uopr and s:Uopi)

U i is the complex voltage input in sec.V for phases A,B,C (s:wUr and s:wUi)

The polarising voltages are calculated according to the selected polarisation method as de-
scribed in Section 1.3 and assigned to the corresponding signals U pol,i (s:Ugpoli and s:Ugpoli)
and U pol,ij (s:Upoli and s:Upoli).

The impedance calculation quantities are calculated as follows:
                                         U op,i                                         U op,ij
                 Z i = Ri + jXi =                             Z ij = Rij + jXij =
                                         I op,i                                         I op,ij
             Z p,i = Rp,i + ȷXp,i = Zratio · Z i          Z p,ij = Rp,ij + ȷXp,ij = Zratio · Z ij

where:

Z i is the complex impedance in sec.Ω for phases A,B,C (c:Z, c:phiz, c:R and c:X)

Z ij is the complex line-line impedance in sec.Ω for phases AB,BC,CA (c:Zl, c:phizl, c:Rl and c:Xl)

Z p,i is the complex impedance in pri.Ω for phases A,B,C (c:Zp, c:phiz, c:Rp and c:Xp)

Z p,ij is the complex line-line impedance in pri.Ω for phases AB,BC,CA (c:Zlp, c:phizl, c:Rlp and c:Xlp)

Zratio is the impedance ratio calculated from the relevant CT and VT ratios

U op,i is the complex operating voltage in sec.V for phases A,B,C (s:Ugopr and s:Ugopi)

U op,ij is the complex line-line operating voltage in sec.V for phases AB,BC,CA (s:Uopr and s:Uopi)

I op,i is the complex operating current in sec.A for phases A,B,C (s:Igopr and s:Igopi)

I op,ij is the complex line-line operating current in sec.A for phases AB,BC,CA (s:Iopr and s:Iopi)
<!-- p.17 -->

If Secondary Ohm is configured as “sec.Ohm*In” the impedances calculated above, Z i and Z ij ,
are additionally multiplied with the nominal current from the connected measurement, Inom :
                             ′                                      ′
                          Z ,i = Z i · Inom                       Z ij = Z ij · Inom

Note: This version always uses the impedance calculation for complex compensation, even if
     the earth fault compensation factor is decoupled.

### 2.4 Phase-Phase/Phase-Earth (with R,X Signals)

The “Phase-Phase/Phase-Earth” configuration with R,X signals provides input and output sig-
nals for all six measurement loops, including the calculated impedances.

The operating currents are calculated as follows:

                   I op,A = I A + k 0 · 3I 0 + k 0,m · 3I 0,m              I op,AB = I AB
                   I op,B = I B + k 0 · 3I 0 + k 0,m · 3I 0,m              I op,BC = I BC
                   I op,C = I C + k 0 · 3I 0 + k 0,m · 3I 0,m              I op,CA = I CA

where:

I op,i is the complex operating current in sec.A for phases A,B,C (s:Igopr and s:Igopi)

I op,ij is the complex line-line operating current in sec.A for phases AB,BC,CA (s:Iopr and s:Iopi)

I i is the complex current input in sec.A for phases A,B,C (s:wIr and s:wIi)

I ij is the complex line-line current input in sec.A for phases AB,BC,CA (s:wIlr and s:wIli)

3I 0 is the complex zero sequence current in sec.A (s:wI0x3r and s:wI0x3i)

3I 0,m is the complex mutual zero sequence current in sec.A (s:wI0mx3r and s:wI0mx3i)

k0 is the complex compensation factor (e:k0 and e:phik0)

k0,m is the complex mutual compensation factor (e:k0m and e:phik0m)

If Secondary Ohm is configured as “sec.Ohm*In” the operating currents calculated above, I op,i
and I op,ij ,are additionally divided by the nominal current from the connected measurement, Inom :

                                 ′     I op,i                       ′          I op,ij
                            I op,i =                               I op,ij =
                                       Inom                                    Inom
<!-- p.18 -->

The operating voltages are calculated as follows:

                            U op,A = U A                        U op,AB = U AB
                            U op,B = U B                        U op,BC = U BC
                            U op,C = U C                        U op,CA = U CA

where:

U op,i is the complex operating voltage in sec.V for phases A,B,C (s:Ugopr and s:Ugopi)

U op,ij is the complex line-line operating voltage in sec.V for phases AB,BC,CA (s:Uopr and s:Uopi)

U i is the complex voltage input in sec.V for phases A,B,C (s:wUr and s:wUi)

U ij is the complex line-line voltage input in sec.V for phases AB,BC,CA (s:wUlr and s:wUli)

Note: If the line-line inputs signals for currents or voltages are not connected, the line-line quan-
     tities are calculated from the phase inputs as described in Section 2.3.

The polarising voltages are calculated according to the selected polarisation method as de-
scribed in Section 1.3. The resulting values are then assigned to the corresponding signals
U pol,i (s:Ugpoli and s:Ugpoli) and U pol,ij (s:Upoli and s:Upoli).

The impedances are calculated according to the selected calculation method as described in
Section 1.5. The resulting values are then assigned to the corresponding signals Z i (s:R and
s:X) and Z ij (s:Rl and s:Xl).

If Secondary Ohm is configured as “sec.Ohm*In” the impedances Z i and Z ij are additionally
multiplied with the nominal current from the connected measurement, Inom , before they are
assigned to the signals:
                             ′                                     ′
                          Z ,i = Z i · Inom                      Z ij = Z ij · Inom

The impedance calculation quantities are calculated as follows:

             Z p,i = Rp,i + ȷXp,i = Zratio · Z i         Z p,ij = Rp,ij + ȷXp,ij = Zratio · Z ij

where:

Z i is the complex impedance in sec.Ω for phases A,B,C (c:Z, c:phiz, s:R and s:X)

Z ij is the complex line-line impedance in sec.Ω for phases AB,BC,CA (c:Zl, c:phizl, s:Rl and s:Xl)

Z p,i is the complex impedance in pri.Ω for phases A,B,C (c:Zp, c:phiz, c:Rp and c:Xp)

Z p,ij is the complex line-line impedance in pri.Ω for phases AB,BC,CA (c:Zlp, c:phizl,c:Rlp and c:Xlp)

Zratio is the impedance ratio calculated from the relevant CT and VT ratios
<!-- p.19 -->

### 2.5 Phase-Phase, Phase-Earth and Earth Fault Switching

In general the configurations “Phase-Phase”, “Phase-Earth” and “Earth Fault Switching” are
similar to the “Phase-Phase/Phase-Earth” configuration without R,X signals and use the equa-
tions described in Section 2.3. However, depending on the exact configuration, only the line-
ground or line-line loops are used.

    • “Phase-Phase”: Only uses the line-line loops;

    • “Phase-Earth”: Only uses the line-ground loops;
    • “Earth Fault Switching”: Uses the line-ground loops if the supervisory signals indicate at
      least one line-ground loop and the line-line loops otherwise.

Note: The calculation quantity Line-Ground loops (c:iearth) is provided as an indicator whether
     line-line or line-ground loops are used, especially when using the “Earth Fault Switching”
     configuration.

### 2.6 Fault Type Switching

The “Fault Type Switching” configuration is similar to the “Phase-Phase/Phase-Earth” configu-
ration without R,X signals and use the same equations described in Section 2.3. However only
one of the loops is selected, depending on the supervisory signals according to the following
table:

                     Table 2.2: Fault Type Switching: Loop selection by fault type

                    Fault Type      Loop      Fault Type   Loop   Fault Type   Loop
                       None              AB    A, AB-E      A        AB        AB
                        ABC              AB    B, BC-E      B        BC        BC
                                               C, CA-E      C        CA        CA

Note: The calculation quantity Fault type (c:iftype) shows the currently determined fault type.
<!-- p.20 -->

## 3 References

[1] Dzienis C., Yelgin Y., Steynberg G., and Claus M. Novel impedance determination method
    for phase-to-phase loops. 18th Power Systems Computation Conference, 2014.
[2] G. Ziegler. Numerical Distance Protection. Publicis Publishing, 4th edition, 2011.
