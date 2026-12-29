# PowerFactory 2025 Technical Reference: PWM Converter (ElmVsc, ElmVscmono)

Source: `TechRef_PWM.pdf`, DIgSILENT PowerFactory 2025, 105 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.7)
  - 1.1 Two-level Converter (p.7)
  - 1.2 Modular Multilevel Converter (MMC) (p.8)
  - 1.3 Fundamental Frequency Model (p.9)
    - 1.3.1 Losses (p.9)
    - 1.3.2 DC Side Representation of Two-level PWM Converter (p.10)
    - 1.3.3 DC Side Representation of Half-Bridge MMC (p.11)
    - DC Side Representation of Full-Bridge MMC (p.12)
    - 1.3.5 AC Side Representation (p.14)
    - 1.3.6 Saturation (p.17)
- 2 Load Flow Analysis (p.20)
  - 2.1 PWM-converter as Slack (p.20)
    - 2.1.1 Grid-following or grid-forming converter (p.21)
  - 2.2 Positive Sequence (p.21)
  - 2.3 Negative Sequence (p.21)
    - 2.3.1 Constant impedance model (p.22)
    - 2.3.2 Current source model (p.22)
  - 2.4 Zero Sequence (p.22)
  - 2.5 Consider Modulation Index Limit (p.23)
  - 2.6 P-setpoint Adaption (p.23)
  - 2.7 Frequency Control (p.26)
  - 2.8 AC voltage droop control (p.26)
  - 2.9 Operational Limits (p.27)
- 3 Short-Circuit Analysis (p.28)
  - 3.1 VDE/IEC Short-Circuit (p.28)
    - 3.1.1 No Short-Circuit Contribution (p.29)
    - 3.1.2 Static Converter-Fed Drive (p.29)
    - 3.1.3 Equivalent Synchronous Machine (p.29)
    - 3.1.4 Full Size Converter (p.31)
    - 3.1.5 Externally Modelled Unit Transformer (p.32)
  - 3.2 Complete Short-Circuit (p.33)
    - 3.2.1 Equivalent Synchronous Machine (p.34)
    - 3.2.2 Dynamic Voltage Support (p.36)
    - 3.2.3 Constant Voltage (p.37)
    - 3.2.4 Constant Current (p.38)
    - 3.2.5 Full Size Converter (p.39)
    - 3.2.6 Constant Current Injection (p.40)
  - 3.3 ANSI Short-Circuit (p.43)
    - 3.3.1 No Short-Circuit Contribution (p.43)
    - 3.3.2 Equivalent Synchronous Machine (p.43)
  - 3.4 IEC 61363 (p.44)
- 4 Harmonics and Frequency Sweep Analysis (p.45)
  - 4.1 Thevenin Equivalent Voltage Source (const. V) (p.45)
    - 4.1.1 Operational Dependent Harmonic Voltages (TypHmcopvolt) (p.47)
  - 4.2 Norton Equivalent Current Source (const. I) (p.47)
    - 4.2.1 Operational Dependent Harmonic Sources (TypHmcopcur) (p.48)
  - 4.3 Constant voltage (const. V (deprec.)) (p.48)
  - 4.4 Frequency Dependencies (p.48)
    - 4.4.1 Operational Dependent Frequency Characteristic (p.50)
- 5 RMS-Simulation (p.51)
  - 5.1 PWM Converter Control (p.51)
    - 5.1.1 Input priority (p.53)
    - 5.1.2 Use of input signal simModel (p.54)
    - 5.1.3 Behaviour when part of an isolated area (p.54)
  - 5.2 Control of MMC (p.55)
  - 5.3 Negative Sequence (p.55)
    - 5.3.1 Constant Impedance Model (p.55)
    - 5.3.2 Current Source Model (p.55)
    - 5.3.3 Voltage Source Model (p.55)
    - 5.3.4 Input priority (p.56)
  - 5.4 Zero Sequence (p.56)
    - 5.4.1 Constant Impedance Model (p.56)
    - 5.4.2 Voltage Source Model (p.56)
  - 5.5 Built-in Current Controller (p.56)
  - 5.6 Blocking Mode in RMS-simulations (p.57)
    - 5.6.1 Blocking Mode of Two-level Converter (p.57)
    - 5.6.2 Blocking Mode of MMC (p.61)
  - 5.7 Independent AC and DC voltage/current source model (p.61)
    - 5.7.1 Input priority (p.63)
- 6 EMT Simulation (p.64)
  - 6.1 Behaviour when part of an isolated area (p.65)
  - 6.2 Detailed Model of Two-level Converter (p.65)
    - 6.2.1 Internal PWM triggering (p.66)
    - 6.2.2 External PWM triggering (p.66)
  - 6.3 MMC Average value model (p.67)
  - 6.4 MMC Aggregate arm model (p.69)
  - 6.5 MMC Detailed equivalent circuit model (p.71)
  - 6.6 Control of Controlled voltage source model (p.73)
  - 6.7 Control of MMC Average value model (p.74)
    - 6.7.1 Control of half-bridge MMC Average value model (p.74)
    - 6.7.2 Control of full-bridge MMC Average value model (p.75)
    - 6.7.3 Input priority (p.77)
  - 6.8 Control of MMC Aggregate arm model (p.77)
    - 6.8.1 Input priority (p.78)
  - 6.9 Control of MMC Detailed equivalent circuit (p.78)
    - 6.9.1 Input priority (p.80)
  - 6.10 Built-in Current Controller (p.80)
  - 6.11 Blocking Mode in EMT-simulations (p.80)
  - 6.12 Independent AC and DC voltage/current source model (p.81)
    - Input priority (p.81)
- 7 Input/Output Definition of the Dynamic Model (p.84)
  - 7.1 Stability Model (RMS), Two-level and MMC converter (p.84)
  - 7.2 Stability Model (RMS), Independent AC and DC voltage/current source model (p.85)
  - 7.3 Two-level Converter, EMT Model (p.86)
  - 7.4 Modular Multilevel Converter, Controlled voltage source model, EMT Model (p.87)
  - 7.5 Modular Multilevel Converter, Average value model, EMT Model (p.88)
  - 7.6 Modular Multilevel Converter, Aggregate arm model, EMT Model (p.89)
  - 7.7 Modular Multilevel Converter, Detailed equivalent circuit, EMT Model (p.90)
  - 7.8 Independent AC and DC voltage/current source, EMT Model (p.91)
- A Parameters Definitions (p.92)
- B Signals Definitions, Two-level Converter (p.95)
- C Signals Definitions, MMC Controlled voltage source model (p.97)
- D Signals Definitions, MMC Average value model (p.98)
- E Signals Definitions, MMC Aggregate arm model and Detailed equivalent circuit (p.99)
- F Signals Definitions, Independent AC and DC voltage/current source model (p.101)
- References (p.101)

---
<!-- p.7 -->

## 1 General Description

The PWM converter model can be configured to represent both a self-commutated, voltage
source AC/DC two-level converter and a modular multilevel converter. The selection between
two-level or modular multilevel converter is performed through the Converter Type drop-down
list in the Basic Data page.

PowerFactoryoffers two different PWM converter models, one with two DC-connections (ElmVsc),
shown in Figure 1.1, and one with one DC-connection (ElmVscmono), shown in Figure 1.2. This
Technical Reference is valid for both. The internal model used in both cases is the same, the
only difference is that in the case of ElmVscmono the negative DC-pole is directly earthed as
shown in Figure 1.2 and manual connection cannot be done.

                 Figure 1.1: PWM-converter with two DC-connection (ElmVsc)

                     Udc                                               Uac

              Figure 1.2: PWM-converter with one DC-connection (ElmVscmono)

### 1.1 Two-level Converter

The model equations for the two-level converter are derived from the circuit according to Figure
1.3. The circuit is composed of valves with turn-off capability (two dashes), which are usually
realized by IGBTs. However, fundamental frequency models for Load Flow, Stability etc. are
valid for other circuit designs as well, e.g. three level designs. Only the detailed PWM-converter
model for EMT-simulations is restricted to the topology according to Figure 1.3.

The two-level converter supports sinusoidal and rectangular modulation. The definition of the
K0 -factor depends on the selected modulation, see section 1.3.5.
<!-- p.8 -->

Figure 1.3: Equivalent circuit, with DC-capacitance (optionally included in the model only for
RMS-simulations)

### 1.2 Modular Multilevel Converter (MMC)

                                                         C                                C

                                 Half-bridge Submodule                          Full-bridge Submodule

                           iua                     iub                    iuc                           +
                                   SM                         SM                     SM
                                    1                          1                      1

                     vua           SM        vub              SM         vuc         SM
                                    2                          2                      2
                                                                                                      Udc/2
                                   SM                         SM                     SM
                                    N                          N                      N

                                 Zarm                        Zarm                  Zarm
      ua         ia                                                                                      -
                                        ib                                                                        ung -
           ub                                                       ic                    Arm                 +
                uc                                                                                      +
                                 Zarm                        Zarm                  Zarm

                                   SM                         SM                     SM
                                    1                          1                      1
                                                                                                      Udc/2
                                   SM                         SM                     SM
                     vla                     vlb                         vlc
                                    2                          2                      2

                                   SM                         SM                     SM
                                    N                          N                      N
                                                                                                Leg
                      ila                     ilb                         ilc                            -

                                  Figure 1.4: Modular multilevel converter topology
<!-- p.9 -->

The MMC model is based on the topology shown in Figure 1.4. Both submodules with half-
bridge and full-bridge configuration are supported.

Four MMC models are supported for EMT simulations: Controlled voltage source, Average
value, Aggregate arm and Detailed equivalent circuit. All models are described in section 6.

When the MMC is blocked, for example due to a DC fault, the submodules are bypassed and
the MMC behaves as a six-pulse diode rectifier.

The pulse generation can be performed internally or externally (in a DSL model). For the De-
tailed equivalent circuit the gate state of each valve can be controlled externally.

When the pulse generation is performed internally, the EMT half-bridge MMC model supports
three modulation methods: Phase-Shift PWM, Phase-Disposition PWM and Nearest Level Con-
trol. The full-bridge model supports only Nearest Level Control. Nearest Level Control technique
is more efficient as the number of levels of the MMC increases [1]. Additionally a continu-
ous modulation method is also available, except for the Detailed equivalent circuit. When this
method is selected, the MMC is switched in a continuous way as if it had an infinite number of
submodules. Simulations using continuous modulation method is much faster than when using
other modulation methods, but results are reasonable only if the number of submodules is suf-
ficiently high. Continuous modulation can be useful for preliminary studies, needed for ex. to
tune controller parameters.

### 1.3 Fundamental Frequency Model

The converter models for load flow calculation, RMS-simulation and the Controlled voltage
source model for EMT-simulations are based on a fundamental frequency approach, both for
two-level converter and MMC.

#### 1.3.1 Losses

The most important type of losses are no-load losses resulting from periodically recharging
the transistor capacitances (switching losses). These losses are basically V 2 -losses and can
approximately be modelled by an equivalent resistance between the DC-terminals.

The representation of station and line losses of an HVDC transmission system for load-flow
calculations is shown in Figure 1.5.

        Figure 1.5: PWM-converter with equivalent resistance representing switching losses

Grid-connected PWM-converters are connected to the AC-system through a reactance. For
simplifying the modelling of converter and reactance, an AC-reactance is included in the built-in
model. Load losses can be modelled by specifying the series resistance.
<!-- p.10 -->

        Figure 1.6: PWM-converter with no-load losses, series reactance and load-losses

The complete fundamental frequency model, including no-load losses, the grid-side reactance
and load-losses is shown in Figure 1.6. For modelling the reactance externally, using Power-
Factory’s series inductance model, the value of the built-in reactance can simply be set equal
to zero.

The PWM converter losses are specified in the fundamental frequency models as the sum of:

    • No-load losses: specified with the parameter P nold in kW.
    • Switching losses: specified with the parameter swtLossF actor in kW/A.
    • Resistive losses: specified with the parameter resLossF actor in Ω.

The PWM converter losses in MW are calculated depending on the DC side representation (the
calculation of the different type of losses is given in the subchapters 1.3.2,1.3.3 and 1.3.4.). The
load losses associated with the resistive part of the grid-side reactance are excluded.

The total losses for the element in MW and Mvar are obtained as:
                                       P loss = Pbusac + Pbusdc
                                                                                                 (1)
                                       Qloss = 0

where Pbusac and Pbusdc are calculation parameters available for the element.

The load losses are calculated as the difference between the total losses and the no-load losses:
                                     P lossld = P loss − P lossnld
                                                                                                 (2)
                                     Qlossld = 0

where the no-load losses P lossnld are calculated depending on the DC side representation
(subchapters 1.3.2,1.3.3 and 1.3.4).

#### 1.3.2 DC Side Representation of Two-level PWM Converter

In fundamental frequency models, the two-level PWM converter is modelled on the DC side
according to the equivalent circuit shown in Figure 1.7.

The capacitor is modelled externally and the voltage at the converter DC terminals is equal to
the capacitor voltage:
<!-- p.11 -->
                            Line width 2mm

                                     xb              xb

1   General Description

                           resLossFactor Vdrop
                                           + -
                            +                             IDC
                                                                              Icap
                           UDC0                                  UDC
                  IDC0                    Gnoload                              Ucap
                            -

Figure 1.7: Equivalent circuit for the DC side of the two-level PWM converter. The capacitor is
modelled externally

                            resLossFactor Vdrop                 2/3R arm      2/3L arm
                                           + -
                            +               Ucap = UDC I
                                                           cap
                                                                                             IDC          (3)

                           U                               U                                       UDC
Active power conservation DC0                          cap
                          between AC- and DC-side is assumed, leading to:
                  IDC0                    Gnoload         Ceq
                            -

         PAC = ℜ(U AC · I ∗AC ) = UDC · IDC + DCP oleLosses = PDC + DCP oleLosses                         (4)

where:
                           resLossFactor Vdrop                    PDC1                PDC2 2/3R arm        2/3L arm
    • UDC : DC-voltage                     + -
                            +
                                                          Icap                                                        IDC
    • PAC : AC-active power
                           U
                                                                                       +

                          DC0 (RMS-value)
    • U AC : AC-voltage phasor                             Ucap                          -     mdc·Ucap                UDC
                  IDC0                    Gnoload         Ceq              mdc·I
    • I ∗AC : Conjugate complex
                           -    value of AC-current phasor (RMS-value) DC
    • IDC : DC-current
    • PDC : DC-power

The DCPoleLosses are calculated as:
                                                              2
                DCP oleLosses = P lossnld + resLossF actor · IDC + Vdrop · IDC
                                                2
                         P lossnld = Gnoload · UDC                                                        (5)

where:

                      P nold
    • Gnoload =           2      where UDC,nom is expressed in kV
                  1000 · UDC,nom

    • Vdrop = sign(IDC ) · swtLossF actor · (1 − exp−200·|IDC | )

#### 1.3.3 DC Side Representation of Half-Bridge MMC

The DC representation of the MMC for fundamental frequency models is a simplified one and
does not allow to reproduce phenomena related to energy balancing and circulating currents.
The half-bridge MMC is modelled on the DC side according to the equivalent circuit shown in
Figure 1.8.
<!-- p.12 -->

#### DC Side Representation of Full-Bridge MMC

                                                      IDC
                                                                          Icap
                      UDC0                                   UDC
              IDC0                    Gnoload                              Ucap
                       -

1   General Description

                       resLossFactor Vdrop                  2/3R arm      2/3L arm
                                       + -
                       +
                                                      Icap                               IDC
                      UDC0                             Ucap                                    UDC
              IDC0                    Gnoload         Ceq
                       -

              Figure 1.8: Equivalent circuit for the DC side of the half-bridge MMC

The equivalent arm capacitor is modelled internally. The equivalent arm capacitor voltage is
                         DC terminal Vdrop
                      resLossFactor
related to the converter
                                                        PDC1 equation: PDC2 2/3R arm 2/3L arm
                                     voltage by the following
                                       + -
                       +
                                                      Icap                                                  IDC
                      UDC0

                                                                                  +
                                                   UZarm
                                      Ucap = UDC + U cap                             -     mdc·Ucap   (6)    UDC
              IDC0                    Gnoload         Ceq              mdc·IDC
                       -
where:
                                                                                          
                                                 2               2         dIDC
                 UZarm = iZarmDCside ·             · Rarm · IDC + · Larm ·                            (7)
                                                 3               3          dt

and

    • Rarm : Arm reactor resistance
    • Larm : Arm reactor inductance

    • iZarmDCside is either 0 or 1

iZarmDCside is a parameter that can be defined on the Advanced tab of the Basic Data page,
by selecting the flag “Consider arm reactor on DC side”. If the flag is not checked the arm reactor
is not considered on the DC side (as in PowerFactory 2017 version) and iZarmDCside = 0.
When the flag is checked, iZarmDCside = 1. The factor 2/3 is due to the fact that, as seen
from the DC side, each arm has an impedance equal to 2 · Zarm and 3 of them are in parallel.

Active power conservation between AC- and DC-side is assumed, leading to:

                PAC = UDC · IDC + UZarm · IDC + Ucap · Icap + DCP oleLosses                           (8)

where the DCPoleLosses are calculated as:

      DCP oleLosses = P lossnld + resLossF actor · (IDC + Icap )2 + Vdrop · (IDC + Icap )

Notice that Vdrop is calculated as in section 1.3.2 but using IDC + Icap instead of only IDC . The
small current flowing into Gnoload is neglected.
<!-- p.13 -->
              UDC0                                 UDC
    IDC0                      Gnoload                          Ucap
               -

1    General Description

1.3.4      DCresLossFactor Vdrop
              Side Representation         2/3R armMMC 2/3L arm
                                  of Full-Bridge
                               + -
               +
For the full-bridge MMC the DC terminal   Icap voltage is coupled to DC     I
                                                                      the equivalent arm capacitor
voltage through
           UDC0   the  DC  bias of the insertion
                                             Ucapindex  [4], which can beUvaried from -1 to 1 (for a
                                                                          DC
half-bridge MMC     the insertion index DC bias    is always assumed equal    to 1). The full-bridge
  IDC0                     Gnoload        C  eq AC side even with zero voltage at DC terminals,
MMC is able to continue operation on the
            -
assuming that   the equivalent arm capacitor voltage is kept around its nominal value.

In fundamental frequency models, the full-bridge MMC is modelled on the DC side according to
the equivalent circuit shown in Figure 1.9.

              resLossFactor Vdrop                   PDC1              PDC2 2/3R arm        2/3L arm
                               + -
               +
                                            Icap                                                      IDC
              UDC0

                                                                       +
                                              Ucap                      -       mdc·Ucap               UDC
    IDC0                      Gnoload        Ceq           mdc·IDC
               -

                   Figure 1.9: Equivalent circuit for the DC side of the full-bridge MMC

The equivalent arm capacitor is modelled internally. Assuming that the insertion index DC bias
mdc is the same for the arms in the three phases, the equivalent arm capacitor voltage is related
to the converter DC terminal voltage by the following equation:

                                        mdc · Ucap = UDC + UZarm                                            (9)

where UZarm is defined in equation 7 and mdc is an input for the fundamental frequency RMS
and EMT models. For the Aggregate arm and Detailed equivalent circuit models an insertion
index DC bias per phase can be input to the model, which normally can contain also higher
order (for. ex. second) harmonic components.

With reference to the equivalent circuit in Figure 1.9, the power on the capacitor side PDC1 is
equal to the power on the terminals side PDC2 :

                         PDC1 = Ucap · (mdc · IDC ) = (mdc · Ucap ) · IDC = PDC2                        (10)

Active power conservation between AC- and DC-side is assumed, leading to:

                     PAC = UDC · IDC + UZarm · IDC + Ucap · Icap + DCP oleLosses                        (11)

where the DC losses are calculated as:

DCP oleLosses = P lossnld + resLossF actor · (mdc · IDC + Icap )2 + Vdrop · (mdc · IDC + Icap )
                                  2
           P lossnld = Gnoload · Ucap                                                                   (12)
<!-- p.14 -->

Notice that Vdrop is calculated as in section 1.3.2 but using mdc · IDC + Icap instead of only IDC .
The small current flowing into Gnoload is neglected.

For a full-bridge MMC the equivalent arm capacitor voltage is related to the DC terminal voltage
through the insertion index DC bias. The capacitor voltage and the insertion index DC bias are
initialized in load flow based on the following criteria:

                                               
                                               Ucap = UDC,nom
                                               
    • |UDC + UZarm | ≤ UDC,nom ==>
                                               −1 < mdc = UDC +UZarm < 1
                                               
                                                              Ucap
                                               
                                               Ucap = |UDC + UZarm |
                                               
    • |UDC + UZarm | > UDC,nom ==>
                                               
                                                |mdc| = 1
                                               

#### 1.3.5 AC Side Representation

At fundamental frequency, the converter is modelled by a DC-voltage controlled AC-voltage
source conserving active power balance between AC- and DC-side. For values of |P m| < 1
(where |P m| is the modulation index magnitude), the following equations can be applied:

                                          UACr = K0 · P mr · UDC0
                                          UACi = K0 · P mi · UDC0                              (13)

The variables in equations (13) and (4) are defined as follows:

    • UACr : Real part of AC-voltage (RMS-value)
    • UACi : Imaginary part of AC-voltage (RMS-value)

    • K0 : Constant depending on the modulation method
    • P mr: Real part of modulation index
    • P mi: Imaginary part of modulation index

    • UDC0 : DC-voltage including voltage drop due to losses

UDC0 is shown in Figure 1.7 for the two-level converter, in Figure 1.8 for the half-bridge MMC
and in Figure 1.9 for the full-bridge MMC.

The pulse width modulation index, which can be defined by magnitude and phase, by real-
and imaginary part or by d- and q- axis components is the (complex) control variable of the
PWM-converter.

The VSC two-level converter supports sinusoidal and rectangular modulation. The definition of
the different modulation-modes is illustrated in Figure 1.10, Figure 1.11 and Figure 1.12. 1 The
fundamental frequency MMC model supports only sinusoidal modulation.

    1 The DC-offset is not considered by the fundamental frequency model
<!-- p.15 -->

      • If no modulation is applied, the modulation indices are equal to one and the converter
        cannot be controlled (see Figure 1.10). The K0 factor is in this case:
                                                   √ √
                                                     2· 3
                                             K0 =                                         (14)
                                                      π

      • Rectangular modulation means that there is a fixed on-off ratio of the pulse stream (see
        Figure 1.11). The K0 factor is again defined according to (14).
      • In case of sinusoidal modulation, the average of every on-off pulse corresponds to the
        sinusoidal reference signal (see Figure 1.12). The amount of harmonics is here con-
        siderably lower compared to the case of rectangular modulation. This is the standard
        modulation method in power applications. The K0 factor is here:

                                                     √
                                                       3
                                             K0 =     √                                     (15)
                                                    2· 2

    Figure 1.10: Actual voltage and fundamental frequency component in case of no modulation

In all steady-state functions and RMS-simulation, real and imaginary parts of the AC-voltage
correspond to the positive sequence component. In EMT-simulations, they correspond to the
space-phasor.
<!-- p.16 -->

Figure 1.11: Actual voltage and fundamental frequency component for rectangular modulation

 Figure 1.12: Actual voltage and fundamental frequency component for sinusoidal modulation
<!-- p.17 -->

#### 1.3.6 Saturation

                             Figure 1.13: PWM-converter saturation

In case of |P m| > 1 and with sinusoidal PWM modulation, the converter starts saturating result-
ing in the fundamental frequency relationship between the AC-RMS-value and the DC-voltage
according to Figure 1.13. As an additional result of converter saturation, low order harmonics
start to increase and thus only low levels of saturation are usually allowed.

To extend the linear range of operation of the converter and for a better utilization of the DC-link
voltage, the sinusoidal modulation technique can be modified by the injection of a third harmonic
in the modulating signals. The third harmonic will not be present in the grid line-line voltages.
Four options are available for the third harmonic injection:

    • None.
    • Sinusoidal, 1/6 amplitude.
    • Sinusoidal, 1/4 amplitude.
    • Equivalent to SVPWM.

Choosing ”None”, sinusoidal modulation will be implemented. Sinusoidal modulation with third
harmonic injection of type ”Sinusoidal, 1/6 Amplitude” is often referred in the literature as THIPWM.
The fourth option results in a modulation equivalent to the space vector modulation technique.

The original sinusoidal modulating signal are given as:
                                     ma,sin = A · cos(ω · t)
                                     mb,sin = A · cos(ω · t − 2/3π)
                                     mc,sin = A · cos(ω · t + 2/3π)

The resulting modulating signals with third harmonic injection are given as:
                                           ma = ma,sin + v0
                                           mb = mb,sin + v0
                                           mc = mc,sin + v0
<!-- p.18 -->

where v0 depends on the selected third harmonic injection method.

For ”Sinusoidal, 1/6 Amplitude”:

                                       v0 = A/6 · cos(3 · ω · t)

For ”Sinusoidal, 1/4 Amplitude”:

                                       v0 = A/4 · cos(3 · ω · t)

For ”Equivalent to SVPWM”:

                         max(ma,sin ,mb,sin ,mc,sin ) + min(ma,sin ,mb,sin ,mc,sin )
                  v0 =
                                                      2

A modulating signal with different types of third harmonic injection is shown in figure 1.14.

The fundamental frequency relationship between the AC-RMS-value and the DC-voltage ac-
cording to Figure 1.13 is no longer valid if third harmonic injection is used. Depending on the
type of third harmonic injection selected, in the overmodulation region the fundamental fre-
quency relationship between AC-RMS-value and the DC-voltage is modified according to figure
1.15.

    Figure 1.14: PWM Converter reference signal. Pulse width modulation index is equal to 1
<!-- p.19 -->

              Figure 1.15: PWM-converter saturation with third harmonic injection
<!-- p.20 -->

## 2 Load Flow Analysis

In load flow analysis it is common practice not to specify control-variables directly but to define
the controlled variables instead. The control-variable (modulation index) is then resulting from
the Load Flow calculation.

For load-flow analysis several common control conditions are supported by the PWM-converter
model. The meaning and the typical application of each control mode are described below:

    • Vac-phi: Specifies magnitude and phase of the AC-terminal. Typical control mode for
      motor-side converters in variable speed drive applications.

    • Vdc-phi: Specifies the DC-voltage and the AC-voltage phase. No typical application.
    • PWM-phi: Load-flow setup without control. The pulse-width modulation factor is directly
      set in magnitude and phase.
    • Vdc-Q: Specifies DC-voltage and reactive power output/flow. Typical applications: STAT-
      COM, shunt-converter of UPFC, grid-side converter of doubly-fed induction machines,
      VSC-HVDC applications.
    • P-Vac: Specifies AC-voltage magnitude and active power. This is equivalent to a “PV”
      characteristic of conventional synchronous machines. Typical applications: Grid-Side con-
      verter of converter driven synchronous machines, VSC-HVDC.

    • P-Q: Specifies P and Q at the AC-side. This control mode is equivalent to a “PQ”-
      characteristic of synchronous machines. Typical applications: Same as “P-Vac”.
    • Vdc-Vac: Specifies DC- and AC-voltage. Typical applications similar to the control mode
      “Vdc-Q”: STATCOM, grid-side converter of doubly-fed induction machines, VSC-HVDC
      applications.

    • P-cos(phi): Specifies P and cos(phi) at the AC-side. This control mode can be typically
      apply on grid-side converter of renewables with PWM converters.
    • Vdc-cos(phi): Specifies DC-voltage and cos(phi). Some typical applications: VSC-HVDC
      implementations and renewables.

For remotely controlled power flow quantities (P, Q), the controlled cubicle can be selected and
the orientation of the flow needs to be specified. In case of voltage control, there is the possibility
to control a remote busbar or terminal.

### 2.1 PWM-converter as Slack

When the control mode is set to Vac-phi, the PWM-converter is considered as the reference
machine. This has two consequences:

    • Voltage angle at the converter’s terminal is fixed
    • The converter balances active power if the Active Power Control option as Dispatched
      is selected and the Balancing option by Reference Machine is enabled, or the Active
      Power Control according to Secondary Control is selected and no Secondary Controller
      is specified in the network.
<!-- p.21 -->

The voltage angle can be also be changed via Quasi-Dynamic Model (ElmQdsl), by uysing the
input signal phiset in rad. The signal is initialised to:

                                     phiset = phiini · π/180

The voltage angle of the node is then controlled by the following equation:

                                     ∠u = phiset + phirelref                                (18)

where the attribute phirelref in rad is the relative angle difference between the reference node
and the corresponding machine, including transformer vector group phase shift angles. In case
of the PWM-converter is the reference machine, the angle is zero.

#### 2.1.1 Grid-following or grid-forming converter

The Control strategy of the PWM-converter can be selected on the Basic Data page. If it
is marked as Grid-forming, the PWM-converter is considered as a slack candidate when the
control mode is PWM-phi, P-Vac, P-Q, P-cos(phi). This means that the converter will be the
reference machine if a slack is not defined and no other slack candidate with higher priority is
found in the area.

A Grid-forming converter with control mode Vdc-phi, Vdc-Q, Vdc-Vac, Vdc-cos(phi) is not con-
sidered as a slack candidate.

A Grid-following converter is never considered as a slack candidate.

Notice that if the control mode is set to Vac-phi, the converter will be considered as slack ma-
chine, independently of the selected Control strategy.

### 2.2 Positive Sequence

In load flow studies, the two-level and the modular multilevel converter are represented at the
positive sequence as:

                              U AC1 = U bus1 + Z sr · I AC1                                (19a)
                                                         Z
                              U AC1 = U bus1 + (Z sr + arm ) · I AC1                       (19b)
                                                           2

where Z sr is the impedance of the series reactor, Z arm is the impedance of the arm reactor,
U AC1 is the internal converter positive sequence voltage phasor, I AC1 is the converter positive
sequence current phasor and U bus1 is the bus positive sequence voltage phasor. The first
equation is valid for a two-level converter, the second equation holds for a MMC. The impedance
Z arm is considered exclusively for an MMC.

### 2.3 Negative Sequence

In unbalanced load flow studies, the two-level and the modular multilevel converter can be
represented at the negative sequence as a constant impedance or as a current source model.
<!-- p.22 -->

#### 2.3.1 Constant impedance model

The equations describing the negative sequence behaviour of the converter are:

                                      U bus2 + (Z sr + Z 2 ) · I AC2 = 0                 (20a)
                                                    Z
                             U bus2 + (Z sr + Z 2 + arm ) · I AC2 = 0                    (20b)
                                                      2

where Z 2 is the additional negative sequence impedance which can be specified (in p.u.) in the
Advanced tab of the Load Flow page, I AC2 is the converter negative sequence current phasor
and U bus2 is the bus negative sequence voltage phasor. The first equation is valid for a two-
level converter, the second equation holds for an MMC. The negative sequence impedance Z 2
can be used for example to emulate the action of a controller which blocks the flow of negative
sequence current.

#### 2.3.2 Current source model

In load flow it is possible to control the injected negative sequence current through the input
i2r set and i2i set, using a Quasi-Dynamic Simulation Model (ElmQdsl).

If these input are not connected, a constant impedance model is considered.

### 2.4 Zero Sequence

In unbalanced load flow studies, the two-level and the modular multilevel converter are repre-
sented at the zero sequence as an impedance. The equations describing the zero sequence
behaviour of the converter are:

                                      U bus0 + (Z sr0 + Z 0 ) · I AC0 = 0                (21a)
                                                     Z
                             U bus0 + (Z sr0 + Z 0 + arm ) · I AC0 = 0                   (21b)
                                                       2

where Z sr0 is the zero-sequence impedance of the series reactor. Z 0 is the additional zero
sequence impedance which can be specified in the Advanced tab of the Basic Data page, I AC0
is the converter zero sequence current phasor and U bus0 is the bus zero sequence voltage
phasor. The first equation is valid for a two-level converter, the second equation holds for a
MMC.

The zero-sequence impedance Z sr0 of the series reactor is defined as:

                         Z sr0 = ℜ(Z sr ) · R0toR1 + ȷ · ℑ(Z sr ) · X0toX1                (22)

where R0toR1 and X0toX1 can be defined in the Basic data page.

This modelling approach is also valid in unbalanced RMS studies and in EMT studies when the
Controlled voltage source model is selected, if input signals for controlling the zero sequence
are not provided. The additional zero sequence impedance Z 0 is not considered for the detailed
EMT model and for the controlled voltage source model when the input Pm0 is connected.
<!-- p.23 -->

### 2.5 Consider Modulation Index Limit

For a given control mode, the solution of the Load Flow calculation will satisfy the control ob-
jective for the PWM converter, disregarding the physical limits due to the actual DC voltage.
To account for these limits, the flag Consider modulation index limit should be checked and
a maximum PWM factor should be specified. In this case, the load flow solution will limit the
pulse modulation index to the specified value and the control objective might not be achieved.
A warning message is printed in the output window.

### 2.6 P-setpoint Adaption

For control modes P-Vac, P-Q, or P-cos(phi), the active power setpoint can be modified by the
following controllers, if selected:

    • DC-voltage dependent P-droop
    • Angle-difference dependent P-droop
    • Active power participation

When the DC-voltage dependent P-droop option is selected, the active power setpoint is
modified according to:

                                      1
                         P = Pset +     · (V dc − V dcset ) · signP Qorient
                                      K

When the Angle-difference dependent P-droop option is selected, the active power setpoint is
modified. If the option Consider active power setpoint is selected, the new active power setpoint
is given according to:

                  P = Pset − Kpphi · (phiulocal − phiuremote ) · signP Qorient

If the option Consider active power setpoint is not selected, the new active power setpoint is
given according to:

                     P = −Kpphi · (phiulocal − phiuremote ) · signP Qorient

When the Active power participation option is selected, the active power setpoint is modified.
If the option Consider active power setpoint is selected, the new active power setpoint is given
according to:

                            P = Pset − Pmeas · Kpart · signP Qorient

If the option Consider active power setpoint is not selected, the new active power setpoint is
given according to:
<!-- p.24 -->

                               P = −Pmeas · Kpart · signP Qorient

where:

    • Pset is the active power setpoint.
    • V dcset is the DC voltage setpoint.

    • P is the modified active power setpoint.
    • K is the specified factor for DC-voltage dependent P-droop.
    • Kpphi is the specified factor for Angle-difference dependent P-droop.
    • Kpart is the specified factor for Active power participation.

    • phiuremote is the positive-sequence voltage angle of the remote busbar.
    • phiulocal is the positive-sequence voltage angle of the local busbar.
    • Pmeas is the active power measured (assumed positive with load orientation) at a specified
      cubicle/boundary.

    • signP Qorient specifies the sign of the active and reactive power flow at the controlled
      remote cubicle, if selected. If a remote cubicle is not selected, signP Qorient = 1.

For control modes Vdc-phi, Vdc-Q, Vdc-Vac, or Vdc-cos(phi), when the DC-voltage dependent
P-droop option is selected, an additional equation is considered:

                                  V dc = K · (P − Pset ) + V dcset

When controlling the power flow at a remote cubicle, the user must specify the Orientation of the
active and reactive power flow at the controlled remote cubicle, through the parameter iQorient
in the load flow page.

This parameter determines the sign of signP Qorient in the above equations. The parameter
must be selected as +P/Q Flow if the power flow at the controlled point is in the same direction
as the power flow at the PWM converter terminals (in this case signP Qorient = 1). If the power
flow at the controlled point is in opposite direction, the parameter must be selected as -P/Q Flow
(in this case signP Qorient = −1). The power flow for the PWM converter is defined according
to generator convention, with positive power flow when exiting the terminals. Figure 2.1 shows
the correct way to select the orientation of the power flow and the sign of the power setpoint.
Additionally, the Orientation parameter iQorient is used to release the reactive power limit in the
outer loop when the reactive power is remotely controlled.

The Angle-difference dependent P-droop and the Active power participation options can be
used to adapt the active power of the converter depending on the active power flow on a parallel
AC line. When the Active power participation option is selected, the sign of the parameter
Kpart depends on the orientation of the power flow at the point where the parameter Pmeas
is measured. Figure 2.2 shows how to correctly define the sign of Kpart. In the example, the
converter PWM2 is performing the active power control and has the Active power participation
option selected.
<!-- p.25 -->

                          Figure 2.1: Power flow orientation example.

 Figure 2.2: Active power participation example for PWM2. Active power setpoint is P=10MW.
<!-- p.26 -->

### 2.7 Frequency Control

The possibility for the PWM converter to participate to primary and secondary frequency control
is available only for the control modes P-Vac, P-Q, or P-cos(phi). Participation of the PWM to
secondary frequency control is available if a Power-Frequency controller is defined and selected
for the PWM through Ext. secondary controller in the load flow page. The modified active power
P is calculated as:

                     P = Pset + (Kp · dpsco − Kpf · dF in) · signP Qorient

where

    • Pset is the active power setpoint.
    • Kpf is the primary frequency bias.
    • dF in = F − F nom is the frequency deviation.
    • Kp is the PWM converter participation factor for secondary frequency control, as defined
      in the Power-Frequency controller.
    • dpsco is the power unbalance, as calculated by the Power-Frequency controller
    • signP Qorient specifies the sign of the active and reactive power flow at the controlled
      remote cubicle.

The corresponding calculation quantities (signal) for the frequency deviation can be found in the
variable selection dialogue (s : dF in in Hz).

### 2.8 AC voltage droop control

The PWM converter can be set to control the local voltage at its terminal or the voltage on
a remote busbar to a specified setpoint. Two modes of droop control can also be enabled, Q-
droop and Iq-droop. The voltage at local or remote busbar is then controlled according Equation
23 for the Q-droop option:

                                                   Qmeas − Qsetp
                                 ubus = usetp −                                             (23)
                                                      Qdroop

and according to Equation 24 for the Iq-droop option:

                                                  Iqmeas − Iqsetp
                                 ubus = usetp −                                             (24)
                                                     Kdroop

where

    • ubus is the positive sequence AC local terminal (or the specified remote controlled AC
      terminal) voltage
               Snom
    • Qdroop = ddroop · 100%
<!-- p.27 -->

                 1
    • Kdroop = ddroop · 100%

    • Qsetp is the reactive power setpoint (within the operational limits). Qsetp = qsetp if no
      station controller is connected to the PWM converter, otherwise Qsetp is the reactive power
      setpoint as determined by the station controller.

    • Qmeas is the reactive power injected by the PWM converter
    • Iqsetp = Qsetp /(sqrt(3) · U nom)
    • Iqmeas is the reactive current injected by the PWM converter
    • qsetp, usetp, Snom, U nom, ddroop are input parameters

Further, ubus in Equations 23 and 24 is limited within the specified minimum and maximum
voltage setpoint, input parameters usp min and usp max.

The droop control is also depicted in Figure 2.3.

      p.u.                                                 p.u.
             usp_max                                              usp_max
    usetp                   -1/Qdroop                    usetp                     -1/Kdroop
      ubus                                usp_min         ubus                                  usp_min

                       Qsetp   Qmeas       MVar                               Iqsetp   Iqmeas      p.u.

                                     Figure 2.3: Droop control

As seen from Figure 2.3 , with droop control the voltage setpoint is not reached exactly. The
advantage of the droop control is that more than one network element at one busbar can control
the voltage.

### 2.9 Operational Limits

Active and reactive power limits can be entered in the Operational Limits tab of the load flow
page. These limits are considered in load flow analysis only if the options Consider Active Power
Limits or Consider Reactive Power Limits are selected in the Load Flow calculation dialogue.

Since the capability of a PWM-converter to help the stability of the system is limited, it is common
to describe this capability using a P-Q diagram. PowerFactory allows defining the Capability
Curve, which can be manually entered. The P-Q characteristic is defined using either p.u.
values or MW/Mvar values. PowerFactory allows defining the Capability Curve considering
voltage dependent limits.

The minimum and maximum active power operational limits can be entered in MW.
<!-- p.28 -->

## 3 Short-Circuit Analysis

### 3.1 VDE/IEC Short-Circuit

PWM-converters can be considered as one of the following in any VDE/IEC short-circuit calcu-
lation:

    • No short-circuit contribution
    • Static converter-fed drive
    • Equivalent synchronous machine

An additional configuration as Full size converter is available for the short-circuit calculation
according to IEC60909-2016.

The common equivalent circuit is shown in Figure 3.1.

Figure 3.1: Equivalent positive sequence circuit for use in the VDE/IEC short-circuit calculation

The impedance Z 1 = R1 + ȷ · X1 is calculated as follows:
                                               |Z1 |
                                      X1 = q                                                 (25)
                                                     2
                                            1 + (R/X)
                                      R1 = R/X · X1                                          (26)

where:

    • |Z1 | is the magnitude of the impedance in Ω
    • R/X is the R/X ratio

Details of the different configurations and the calculation of the impedance are given in the sec-
tions below. PWM-converters are only considered for the calculation of maximum short-circuit
currents in the VDE/IEC short-circuit calculation and are always neglected when calculating
minimum short-circuit currents.

Note: Short-circuit calculations according to VDE/IEC focus on AC networks, hence the DC
     side of the PWM-converter will be neglected.
<!-- p.29 -->

#### 3.1.1 No Short-Circuit Contribution

In this configuration, the PWM-converter will not contribute to VDE/IEC short-circuit calculations.

#### 3.1.2 Static Converter-Fed Drive

PWM-converters configured as a Static Converter-Fed Drive will only contribute to the subtran-
sient and peak short-circuit currents.

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.1, is calculated as follows:

                                                  2
                                              1 Ur,AC
                                         |Z1 | =·                                             (27)
                                              3   Sr
                                        R/X = 0.1                                             (28)

where:

    • Ur,AC is the rated AC voltage in kV (e:Unom)
    • Sr is the rated apparent power in MVA (e:Snom)

Steady-State and Breaking Current

As per IEC60909, static converter-fed drives do not contribute to breaking or steady-state cur-
rents.

Unbalanced Faults

As per IEC60909, static converter-fed drives are always neglected for unbalanced faults.

#### 3.1.3 Equivalent Synchronous Machine

PWM-converters configured using the option Equivalent Synchronous Machine allow input of
an individual contribution per converter.

Note: This model is not explicitly included in VDE/IEC standards and should be utilised at the
     user’s discretion.

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.1, is calculated as follows:

                                                     Ur,AC
                                         |Z1 | = c · √      ′′
                                                                                              (29)
                                                       3 · Ik
                                                       ′′
                                        R/X = R/X                                             (30)

where:
<!-- p.30 -->

    • c is the VDE/IEC voltage factor
    • Ur,AC is the rated AC voltage in kV (e:Unom)
         ′′
    • Ik is the subtransient short-circuit current in kA (e:Ikss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the PWM-converter will not
contribute more than the specified subtransient short-circuit contribution, even with a fault at the
terminals. This models the power electronic nature of the converter.

Alternative Input Modes

                                                                 ′′      ′′              ′′   √                ′′
The subtransient short-circuit level can be entered as Sk or Ik , where Sk =                      3 · Ur,AC · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

Breaking and Steady-State Current

For breaking and steady-state current calculations, the Equivalent Synchronous Machine is
treated like an external grid, i.e.:
                                                   ′′
                                       Ik = Ib = Ik                                  (31)

Unbalanced Faults

The equivalent circuits for the negative and zero sequence are shown in Figure 3.2.

                   (a) Negative sequence                                      (b) Zero sequence

Figure 3.2: Equivalent negative and zero sequence circuits for use in the VDE/IEC short-circuit
calculation

The impedances Z 2 = R2 + ȷ · X2 and Z 0 = R0 + ȷ · X0 are calculated as follows:
                                                                       2
                                                                      Ur,AC
                                    Z 2 = (r2,shc + ȷ · x2,shc ) ·                                                  (32)
                                                                       Sr
                                                              2
                                                             Ur,AC
                                    Z 0 = (r0 + ȷ · x0 ) ·                                                          (33)
                                                              Sr
where:
<!-- p.31 -->

    • Ur,AC is the rated AC voltage in kV (e:Unom)

    • Sr is the rated apparent power in MVA (e:Snom)
    • r2,shc is the negative sequence short-circuit resistance in p.u. (e:r2shc)
    • x2,shc is the negative sequence short-circuit reactance in p.u. (e:x2shc)

    • r0 is the additional zero sequence resistance in p.u. (e:r0)
    • x0 is the additional zero sequence reactance in p.u. (e:x0)

#### 3.1.4 Full Size Converter

PWM-converters configured using the option Full Size Converter model a type of wind or pho-
tovoltaic generation which is connected to the network via power electronics. This model is only
available for the short-circuit calculation according to IEC60909-2016.

Due to the unique characteristics of power electronics, Full Size Converters are treated as ideal
current sources and do not use the equivalent impedance shown in Figure 3.1; i.e. |Z1| = ∞.
Instead, they inject the specified currents as positive sequence current, based on the fault type:

        ′′
    • Ik3,P F for 3-phase faults; in kA (e:Ikss3PF )
        ′′
    • Ik2,P F for 2-phase or 2-phase-to-ground faults; in kA (e:Ikss2PF )
        ′′
    • Ik1,P F for 1-phase-to-ground faults; in kA (e:Ikss1PF )

                                                               ′′      ′′          ′′
If the Externally Modelled Unit Transformer option is used, Ik3,P F , Ik2,P F and Ik1,P F are referred
to the HV side of the transformer.

Breaking and Steady-State Current

For breaking and steady-state calculations of radially-fed short-circuits, the Full Size Converter
uses the input value for the maximum steady-state contribution e:ikPFmax in kA.

If the Externally Modelled Unit Transformer option is used, Ik,P F is referred to the HV side of
the transformer.

                                          Ik = Ib = Ik,P F                                       (34)

Note: PWM-converters will always be neglected for the calculation of minimum short-circuit
     currents, hence the input value for the minimum steady-state contribution will not be used.

For breaking and steady-state calculations of meshed short-circuits, the Full Size Converter
uses the calculated subtransient current.

                                                        ′′
                                            Ik = Ib = Ik                                         (35)
<!-- p.32 -->

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.
However, dedicated sets of parameters for the negative sequence impedance (e:r2iec and
e:x2iec) and zero sequence (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 3.1.5. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the PWM-converter.

#### 3.1.5 Externally Modelled Unit Transformer

Input values obtained from manufacturers for Full Size Converters are typically referred to the
HV side of the converter unit transformer. In most cases, the PWM-converter is assumed to
model the whole unit; i.e. the nominal voltage of the model is equal to the HV side of the
unit transformer. However, if the network model requires the unit transformer to be modelled
separately, this option can be used to facilitate this approach.

The following conditions must be met for a transformer to be considered a unit transformer:

    • there must be exactly one transformer connected to the PWM-converter;
    • it must be a 2-winding transformer (ElmTr2);

    • it must be a 3-phase transformer; and
    • it must be explicitly marked as a unit transformer (iblock on the Short-Circuit VDE/IEC
      page)

With the option enabled and a unit transformer present, relevant equations are referred to the
HV side of the transformer and assumed to be in the following form:
                                                        2
                                                 Ur,HV
                                  Z = ZT +                    · ZP W M                      (36)
                                                 Ur,LV

where:

    • Z is the impedance of the whole unit seen from the HV side of the unit transformer in Ω
    • Z T is the impedance of the unit transformer referred to the HV side in Ω
    • Ur,HV is the rated voltage on the HV side of the unit transformer in kV (t:utrn h)

    • Ur,LV is the rated voltage on the LV side of the unit transformer in kV (t:utrn l)
    • Z P W M is impedance of the PWM-converter in Ω

Note: The impedance correction factor kT for unit transformers of Full Size Converters is ig-
     nored, i.e. kT = 1.0

.
<!-- p.33 -->

### 3.2 Complete Short-Circuit

PWM-converters can be configured as one of the following in the complete short-circuit calcu-
lation:

    • Equivalent synchronous machine
    • Dynamic voltage support
    • Constant Voltage
    • Constant Current
    • Full size converter

The common equivalent circuit is shown in Figure 3.3.

Figure 3.3: Equivalent positive sequence circuit for use in the complete short-circuit calculation

The impedance Z 1 = R1 + ȷ · X1 is calculated as follows:
                                                   |Z1 |
                                          X1 = q                                             (37)
                                                         2
                                                1 + (R/X)
                                          R1 = R/X · X1                                      (38)
where:

    • |Z1 | is the magnitude of the impedance in Ω
    • R/X is the R/X ratio

The load flow admittance Y ldf = Gldf + ȷ · Bldf and the internal voltage U i depend on the
initialisation of the complete short-circuit.

    • With load flow initialisation:
                                                          I 1,ldf
                                               Y ldf =                                       (39)
                                                          U 1,ldf
                                                 U i = U 1,ldf                               (40)

    • Without load flow initialisation:
                                              Y ldf = 0                                      (41)
                                                       Ur,AC
                                               Ui = c · √                                    (42)
<!-- p.34 -->

where:

    • U 1,ldf is the positive sequence pre-fault voltage in kV

    • I 1,ldf is the positive sequence pre-fault current in kA
    • c is the pre-fault voltage factor (Short-Circuit command input)
    • Ur,AC is the rated AC voltage in kV (e:Unom)

Note: Complete short-circuit calculations focus on AC networks, hence the DC side of the
     PWM-converter will be neglected.

#### 3.2.1 Equivalent Synchronous Machine

PWM-converters configured using the option Equivalent Synchronous Machine allow input of
an individual subtransient and transient contribution per converter. Both contributions are con-
sidered as rotating contributions.

Subtransient Contribution

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.3, is calculated as follows:
                                               √
                                                  3 · |U i |
                                          c=                                                   (43)
                                                 Ur,AC
                                                   Ur,AC
                                       |Z1 | = c · √        ′′
                                                                                               (44)
                                                      3 · Ik
                                                       ′′
                                         R/X = R/X                                             (45)

where:

    • Ur,AC is the rated AC voltage in kV (e:Unom)
         ′′
    • Ik is the subtransient short-circuit current in kA (e:Ikss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the PWM-converter will not
contribute more than the specified subtransient short-circuit contribution, even with a fault at the
terminals. This models the power electronic nature of the converter.

Transient Contribution

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.3, is calculated as follows (depending
on whether a subtransient contribution has been specified):
<!-- p.35 -->

                   ′′
    • With Ik > 0
                                                √
                                                 3 · |U i |
                                          c=                                                       (46)
                                                Ur,AC
                                        ′′        Ur,AC
                                      |Zk | = c · √        ′′
                                                                                                   (47)
                                                     3 · Ik
                                         ′        Ur,AC
                                      |Zk | = c · √        ′
                                                                                                   (48)
                                                     3 · Ik
                                                                           ′′
                                                      ′′                 |Zk |
                                       R1 = R/X · q                                                (49)
                                                                                 2
                                                                   1 + (R/X ′′ )
                                               q
                                                           2
                                                               − R1 2
                                                      ′
                                       X1 =         Zk                                             (50)

                   ′′
    • With Ik = 0
                                                               √
                                                           3 · |U i |
                                                    c=                                             (51)
                                                          Ur,AC
                                                            Ur,AC
                                                |Z1 | = c · √        ′
                                                                                                   (52)
                                                               3 · Ik
                                                                    ′′
                                              R/X = R/X                                            (53)

where:

    • Ur,AC is the rated AC voltage in kV (e:Unom)
         ′′
    • Ik is the subtransient short-circuit current in kA (e:Ikss)
         ′
    • Ik is the transient short-circuit current in kA (e:Iks)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the PWM-converter will not
contribute more than the specified transient short-circuit contribution, even with a fault at the
terminals. This models the power electronic nature of the converter.

The additional dependence on the subtransient short-circuit contribution is used to keep the
resistive part of the impedance constant, so that the change in short-circuit contribution is mod-
elled as a time-dependent reactance.

Alternative Input Modes

                                                                                     ′′   ′   ′′     ′
The subtransient
           √ and transient    short-circuit
                                    √       levels can be entered as Sk and Sk or Ik and Ik ,
       ′′               ′′      ′                  ′
where Sk = 3 · Ur,AC · Ik and Sk = 3 · Ur,AC · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.
<!-- p.36 -->

#### 3.2.2 Dynamic Voltage Support

PWM-converters configured using the option Dynamic Voltage Support are similar to an Equiv-
alent Synchronous Machine, but the transient contribution is modelled as a constant current
injection. The subtransient contribution is considered as a rotating contribution.

Note: This model is deprecated and will be removed in future versions.

Subtransient Contribution

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.3, is calculated as follows:
                                               √
                                                  3 · |U i |
                                          c=                                                   (54)
                                                 Ur,AC
                                                   Ur,AC
                                       |Z1 | = c · √        ′′
                                                                                               (55)
                                                      3 · Ik
                                                      ′′
                                        R/X = R/X                                              (56)

where:

    • Ur,AC is the rated AC voltage in kV (e:Unom)
         ′′
    • Ik is the subtransient short-circuit current in kA (e:Ikss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, c, is used in the calculation of |Z1 | to ensure that the PWM-converter will not
contribute more than the specified subtransient short-circuit contribution, even with a fault at the
terminals. This models the power electronic nature of the converter.

Transient Contribution

The transient contribution is modelled as a constant current injection, i.e. |Z1 | = ∞. For more
information, see Section 3.2.6.

Alternative Input Modes

                                                                           ′′      ′      ′′      ′
The subtransient
           √ and transient   short-circuit
                                   √       levels can be entered as Sk and Sk , or Ik and Ik ,
       ′′               ′′     ′                  ′
where Sk = 3 · Ur,AC · Ik and Sk = 3 · Ur,AC · Ik

                                                ′′   ′′            ′′
                                                                       ′′ −1
The subtransient R/X ratio can be entered as R/X or X /R, where R/X = X /R

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.
<!-- p.37 -->

#### 3.2.3 Constant Voltage

PWM-converters configured using the option Const V. aim to maintain the pre-fault voltage
during short-circuit conditions. Both subtransient and transient contributions are considered
as rotating contributions.

Subtransient and Transient Contribution

The impedance Z 1 = R1 + ȷ · X1 , as shown in Figure 3.3, is calculated as follows:
                                                   2
                                           uk Ur,AC
                                     |Z1 | =   ·                                                (57)
                                           100     Sr
                                                         2
                                             PCU        Ur,AC
                                      R1 =            ·                                         (58)
                                           1000 ∗ Sr     Sr
                                           q
                                                 2
                                      X1 = |Z1 | − R1 2                                         (59)

where:

    • uk is the magnitude of the short-circuit impedance in [%] (e:uk)
    • Ur,AC is the rated AC voltage in kV (e:Unom)
    • Sr is the rated apparent power in MVA (e:Snom)
    • PCU are the copper losses in kW (e:Pcu)

For Half-bridge type MMC or Full-bridge type MMC PWM-converters, the additional impedance
of the arms is considered as follows:
                                          Rarm + j · ω · Larm · 0.001
                              Z1 = Z1 +                                                         (60)
                                                      2
where:

    • Rarm is the arm resistance in Ω (e:Rarm)
    • Larm is the arm inductance in mH (e:Larm)
    • ω is the angular frequency in rad/s, with ω = 2 · π · fN
    • fN is the nominal frequency in Hz

The load flow admittance is always neglected; i.e. Y ldf = 0.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models are identical to the positive
sequence model shown in Figure 3.3, but use U 2,ldf and U 0,ldf , respectively, for the inner voltage
U i and for the impedance Z 0 and Z 2 . If the complete short-circuit is initialised without a load
flow, it follows that U 2,ldf = 0 and U 0,ldf = 0.

The negative sequence impedance is equal to the positive sequence impedance

                                               Z2 = Z1                                          (61)
<!-- p.38 -->

The following zero sequence impedance is used:
                                            2
                                           Ur,AC
                                 R0 = r0 ·       + R1 · R0toR1                                 (62)
                                            Sr
                                             2
                                           Ur,AC
                                 X0 = x0 ·       + X1 · X0toX1                                 (63)
                                            Sr
where:

    • r0 is the additional zero sequence resistance in p.u. (e:r0)
    • x0 is the additional zero sequence reactance in p.u. (e:x0)
    • R0toR1 is the R0/R1 ratio of the series reactor (e:R0toR1)
    • X0toX1 is the X0/X1 ratio of the series reactor (e:X0toX1)

For Half-bridge type MMC or Full-bridge type MMC PWM-converters, the additional impedance
of the arms is considered for the zero sequence impedance as follows:
                                           Rarm + j · ω · Larm · 0.001
                              Z0 = Z0 +                                                        (64)
                                                       2

#### 3.2.4 Constant Current

PWM-converters configured using the option Const I. aim to maintain the pre-fault current dur-
ing short-circuit conditions. Both, subtransient and transient, contributions are considered as
rotating contributions.

Note: While similar in name, the Const I. configuration is fundamentally different from the Con-
     stant Current Injection described in Section 3.2.6 in terms of behaviour during short-circuit
     conditions and should not be confused with the latter.

Subtransient and Transient Contribution

Due to the nature of this configuration, it does not use the equivalent circuit shown in Figure 3.3,
but instead evaluates the following equation:

                                           I 1 − I 1,ldf = 0                                   (65)
where:

    • I 1 is the positive sequence short-circuit current in kA
    • I 1,ldf is the positive sequence pre-fault current in kA

Unbalanced Faults

For unbalanced faults, the following additional equations are evaluated:
                                           I 2 − I 2,ldf = 0                                   (66)
                                           I 0 − I 0,ldf = 0                                   (67)
where:
<!-- p.39 -->

    • I 2 is the negative sequence short-circuit current in kA

    • I 2,ldf is the negative sequence pre-fault current in kA
    • I 0 is the zero sequence short-circuit current in kA
    • I 0,ldf is the zero sequence pre-fault current in kA

#### 3.2.5 Full Size Converter

PWM-converters configured using the option Full Size Converter represent generation which
is connected to the network via power electronics. This type is typically found in wind power
or photovoltaic plants. Both contributions, subtransient and transient, are modelled as constant
current injections.

Subtransient Contribution

The subtransient contribution is modelled as a constant current injection; i.e. |Z1 | = ∞. For
more information, see Section 3.2.6.

Transient Contribution

The transient contribution is modelled as a constant current injection; i.e. |Z1 | = ∞. For more
information, see Section 3.2.6.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.
However, dedicated sets of parameters for the negative sequence impedance (e:r2iec and
e:x2iec) and zero sequence (e:r0iec and e:x0iec) are used.

If the Externally Modelled Unit Transformer option is used, Z 2 is referred to the HV side of the
transformer and distributed as described in Section 3.1.5. The zero sequence is not distributed.

Note: Even with the Externally Modelled Unit Transformer option enabled, the per-unit system
     used for the negative sequence impedance remains that of the PWM-converter.
<!-- p.40 -->

#### 3.2.6 Constant Current Injection

When modelled as constant current injections, PWM-converters contribute an additional fixed
positive sequence current at their terminals. The magnitude of this current depends on the
voltage dip after the short-circuit calculation has been performed with only rotating machines
participating. The angle of the current is chosen so that the additional voltage at the fault
location, caused by the current injection, is in phase with the pre-fault voltage.

The corresponding equivalent circuit is shown in Figure 3.4.

Figure 3.4: Equivalent positive sequence circuit for constant current injections used in the com-
plete short-circuit calculation

The magnitude of the injected current, |∆I1 |, is calculated as follows:

                                       |U 1,ldf | − |U 1,rot |
                              ∆u1 =
                                              Ur,AC
                                       (
                                         K · ∆u1 · Ir if K · ∆u1 < imax
                             |∆I 1 | =                                                      (68)
                                         imax · Ir          if K · ∆u1 ≥ imax

where:

    • imax is the maximum current injection in p.u. (e:imax)
                                                 √
    • Ir is the nominal current in kA (Ir = Sr /( 3 · Ur,AC ))
    • Sr is the rated apparent power in MVA (e:Snom)
    • Ur,AC is the rated AC voltage in kV (e:Unom)

    • U 1,ldf is the positive-sequence pre-fault voltage in kV
    • U 1,rot is the retained positive-sequence voltage from rotating machines in kV
    • K is a scaling factor (e:K )

Note: The voltages are always measured at the converter terminal, including when the Exter-
     nally Modelled Unit Transformer option is enabled.

The calculated voltage dip ∆u1 and the magnitude of the infeed ∆i1 = |∆I 1 |/Ir are also avail-
able as calculation parameters, as shown in Table 3.1.
<!-- p.41 -->

           Table 3.1: Additional calculation parameters for constant current injections

                Parameter       Description                                   Unit
                du1ss           Subtransient voltage dip, pos. sequence       p.u.
                du1s            Transient voltage dip, pos. sequence          p.u.
                di1ss           Subtransient current infeed, pos. sequence    p.u.
                di1s            Transient current infeed, pos. sequence       p.u.

Voltage Deadband

Additionally, a voltage deadband for the current injection can be enabled. This expands the
calculation of |∆I1 | to the following:

                                      Uref − |U 1,rot |
                              ∆u1 =
                                          Ur,AC
                                      
                                      0
                                                         if ∆u1 ≤ 0
                             |∆I 1 | = K · ∆u1 · IN       if K · ∆u1 < imax                   (69)
                                      
                                       imax · IN          if K · ∆u1 ≥ imax
                                      

where:

    • Uref is the reference voltage for the deadband in kV
         – From pre-fault voltage: Uref = |U 1,ldf | − uDB · UN
         – From nominal voltage: Uref = (1 − uDB ) · UN

    • uDB is the voltage deadband in p.u. (e:uDeadband)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)

Current Iteration

The standard model for the constant current injection, as described above, is likely to result
in a contribution higher than the specified maximum current when using load flow initialisation
and the fault is neither electrically close nor far away. While an exact replication of the real
world behaviour is hard to achieve due to the vast variety of different dynamic control strategies,
a good approximation can be achieved with the Current iteration enabled in the short-circuit
command.

After the first half of the iteration has converged so that the voltage drop from rotating machine
contributions can be determined, static generators are enabled and contribute to the short-
circuit as described in Equation 68. Subsequent iterations adjust the magnitude of the injected
current |∆I 1 | so that the following two conditions are satisfied:

                                    0 ≤ |∆I 1 | ≤ ∆I1,max                                     (70)
                                 |I 1 | = U 1 · Y ldf − ∆I 1 ≤ imax · Ir                      (71)

where:

    • ∆I1,max is the maximum current injection according to Equation 68
<!-- p.42 -->

     • I 1 is the positive-sequence contribution of the static generator in kA

     • U 1 is the positive-sequence voltage in kV
     • Y ldf is the load flow admittance in S
     • imax is the maximum current injection in p.u. (e:imax)
                                                  √
     • Ir is the nominal current in kA (Ir = Sr /( 3 · Ur,AC ))
     • Sr is the rated apparent power in MVA (e:Snom)
     • Ur,AC is the rated AC voltage in kV (e:Unom)

Note: The iterative process only adapts the magnitude of the injected current, |∆I 1 |, not the
     phase angle.

The calculated maximum injection ∆i1,max = |∆I 1,max |/IN and an indication whether the injec-
tion was limited are available as calculation parameters, as shown in Table 3.2.

Table 3.2: Additional calculation parameters for constant current injections for current iteration

            Parameter        Description                                           Unit
            di1ssmax         Maximum subtransient current infeed, pos. sequence    p.u.
            di1smax          Maximum transient current infeed, pos. sequence       p.u.
            icursslim        Subtransient current limited
            icurslim         Transient current limited

The possible values for the limiting parameters are as follows:

 −1: in lower limit, i.e. |I 1 | = U 1 · Y ldf

    0: not limited , i.e. |I 1 | = U 1 · Y ldf − ∆I 1,max
    1: in upper limit, i.e. |I 1 | = imax · Ir
<!-- p.43 -->

### 3.3 ANSI Short-Circuit

PWM-converters can be configured as one of the following in the ANSI short-circuit calculation:

     • No short-circuit contribution
     • Equivalent synchronous machine

The common equivalent circuit is shown in Figure 3.5.

    Figure 3.5: Equivalent positive sequence circuit for use in the ANSI short-circuit calculation

The impedance Z 1 = R1 + ȷ · X1 is calculated as follows:
                                                 |Z1 |
                                        X1 = q                                                 (72)
                                                       2
                                              1 + (R/X)
                                        R1 = R/X · X1                                          (73)
where:

     • |Z1 | is the magnitude of the impedance in Ω
     • R/X is the R/X ratio

Details of the different configurations and the calculation of the impedance are given in the
sections below.

Note: ANSI short-circuit calculations focus on AC networks, hence the DC side of the PWM-
     converter will be neglected.

#### 3.3.1 No Short-Circuit Contribution

In this configuration, the PWM-converter will not contribute to ANSI short-circuit calculations.

#### 3.3.2 Equivalent Synchronous Machine

PWM-converters not configured using the option No Short-Circuit Contribution allow input of an
individual contribution per converter.
<!-- p.44 -->

The impedance Z 1 = R1 + ȷ · X1 is calculated as follows:

                                                           Ur,AC
                                      |Z1 | = upref ault · √      ′′
                                                                                                (74)
                                                             3 · Ik
                                                    ′′
                                     R/X = R/X                                                  (75)

where:

    • upref ault is the pre-fault voltage factor (Short-Circuit command input)
    • Ur,AC is the rated AC voltage in kV (e:Unom)
         ′′
    • Ik is the subtransient short-circuit current in kA (e:Ikss)
              ′′
    • R/X is the subtransient R/X ratio (e:rtox)

The voltage factor, upref ault , is used in the calculation of |Z1 | to ensure that the PWM-converter
will not contribute more than the specified short-circuit level, even with a fault at the terminals.
This models the power electronic nature of the converter.

Momentary Current Contribution

For the calculation of momentary currents, the model is considered as described above.

Interrupting Current Contribution

For the calculation of interrupting currents, the model is considered as described above and
always considered as a “remote contribution”.

30-Cycle Current Contribution

For the calculation of 30-cycle currents, the model is neglected.

Unbalanced Faults

For unbalanced faults, the negative and zero sequence models shown in Figure 3.2 are used.

### 3.4 IEC 61363

PWM-converters are not considered in the IEC61363 short-circuit calculation.
<!-- p.45 -->

## 4 Harmonics and Frequency Sweep Analysis

A voltage source converter defines the voltage waveform at the busbar to which it is connected
(see Figure 1.10, Figure 1.11 and Figure 1.12), therefore the most accurate harmonic model
is a harmonic voltage source behind an impedance, as shown in Figure 4.1. The impedance
in Figure 4.1 represents the series reactor that is either modelled externally or internally to
the PWM converter model. The impedance of the internal series reactor is considered in the
equations of the harmonic voltage source model. In case of an MMC, half the value of the arm
reactor (see eq. 111) is also considered in series with the series reactor. Alternatively also a
Norton equivalent currents source model can be selected, shown in Figure 4.2.

Harmonics can be defined by selecting an associated type on the Harmonics page of the PWM
converter element. The options for the selection of a Model are described below.

### 4.1 Thevenin Equivalent Voltage Source (const. V)

The equivalent circuits of the Thevenin equivalent voltage source model for harmonics analysis
are shown in Figure 4.1 .

                      Figure 4.1: Contant voltage source model (const. V)

The model allows the selection of a harmonic voltage type (TypHmcvolt) or an operating depen-
dent harmonic voltage type (TypHmcopvolt).

The angle of the internal positive, negative and zero sequence voltage is rotated by the load
flow voltage angle of phase A (phiunode,A ) of the connected node multiplied by the harmonic
order h = f /fn .

                       u1 (f ) = u1 (fn ) · u1 mag(f ) · eȷ(u1 phase(f )+h·phiunode,A )
                       u2 (f ) = u1 (fn ) · u2 mag(f ) · eȷ(u2 phase(f )+h·phiunode,A )
                       u0 (f ) = u1 (fn ) · u0 mag(f ) · eȷ(u0 phase(f )+h·phiunode,A )

where u1 (fn ) is the fundament frequency voltage (determined form the load flow result) behind
the positive sequence impedance (Z 1 ).

                                     u1 (fn ) = u1,node,ldf + i1,ldf · z 1                   (76)

    • u1,node,ldf is the AC terminal voltage from load flow calculation in p.u. based on the rated
      AC voltage of the converter
<!-- p.46 -->

    • i1,ldf is the AC current of the converter from load flow calculation in p.u.

    • z 1 is the positive sequence impedance in p.u.

The models use the same positive sequence impedances (Z 1 ) for the fundamental frequency
(fn ) as for the ’Constant Voltage’ complete short-circuit model in chapter 3.2.3, based on the
short-circuit impedance and copper losses of the series reactor.

For unbalanced harmonic calculations the following zero sequence impedance (Z 0 ) is used
when the option Addition zero sequence impedance is enabled:
                                                2
                                               Ur,AC
                               R0 (fn ) = r0 ·       + R1 · R0toR1                         (77)
                                                Sr
                                                 2
                                               Ur,AC
                               X0 (fn ) = x0 ·       + X1 · X0toX1                         (78)
                                                Sr

otherwise

                                      R0 (fn ) = R1 · R0toR1                               (79)
                                      X0 (fn ) = X1 · X0toX1                               (80)

where:

    • r0 is the additional zero sequence resistance in p.u. (e:r0)
    • x0 is the additional zero sequence reactance in p.u. (e:x0)
    • R0toR1 is the R0/R1 ratio of the series reactor (e:R0toR1)

    • X0toX1 is the X0/X1 ratio of the series reactor (e:X0toX1)

For Half-bridge type MMC or Full-bridge type MMC PWM-converters, the additional impedance
of the arms is considered for the zero sequence impedance as follows:
                                                Rarm + ȷ · ω · Larm · 0.001
                            Z 0 (fn ) = Z 0 +                                              (81)
                                                            2

The negative sequence impedance is equal to the positive sequence impedance

                                          Z 2 (fn ) = Z 1 (fn )                            (82)

When the defined harmonic voltages model is configured as IEC61000 source, the model is
only be considered when the positive sequence impedance (z 1 (f )) is greater then zero.

The corresponding current infeed is then:

                                                         umag,iec (f )
                                       iini,iec (f ) =                                     (83)
                                                          |z 1 (f )|

where umag,iec (f ) is the corresponding integer harmonic value from the selected harmonic volt-
ages or non-integer harmonic voltages value.
<!-- p.47 -->

           Table 4.1: Consideration of Sequence Components of Harmonic Voltages

    Harmonic      Setting            Sequence Components of Harmonic Injections
    Load Flow     (TypHmcvolt)
     Balanced
                  Phase Correct
                                         • Parameter: u1 mag(f) and u1 phase(f)
                                         • Positive (i.e. 4, 7, 10, ...), negative (i.e. 2, 5, 8, ...)

                                         • Non-integer harmonic orders (i.e. 5.5, 6.2, 8.35,
                                           ...) are considered in the positive sequence
                                         • Zero sequence orders are ignored (with warning)

                  IEC 61000
                                         • Positive, negative
                                         • Zero sequence orders (i.e. 3, 6, 9, ...) and non-
                                           integer harmonics are in the positive sequence
    Unbalanced
                  Phase Correct
                                         • Parameter: u1 mag(f), u1 phase(f) and u2 mag(f),
                                           u2 phase(f) and u0 mag(f), u0 phase(f)

                                         • Positive, negative, zero
                                         • Non-integer harmonics are considered

                  IEC 61000
                                         • As for balanced harmonic load flow

#### 4.1.1 Operational Dependent Harmonic Voltages (TypHmcopvolt)

In case of a operational dependent harmonic voltages (TypHmcopvolt) is selected. The used
internal harmonic voltages depends on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected AC node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic voltages characteristic is then used during the har-
monic load flow calculation.

### 4.2 Norton Equivalent Current Source (const. I)

In many applications, harmonic injections are given as harmonic current injections at the output
of the converter. When set to const. I, the PWM converter is modelled as a harmonic current
source in parallel with an admittance (norton equivalant) shown in Figure 4.2.

The spectrum of harmonic currents can be entered using the harmonic sources type (TypHm-
ccur ) as either balanced, unbalanced or IEC61000. In addition, the harmonic currents can be
specified to refer to either the fundamental current or the rated current.

The parallel admittance is determined by the user-defined values for positive, negative and zero
sequence resistance and reactance. Positive sequence values (r1hmc and x1hmc) are used
for harmonic orders 4, 7, 10, etc. Negative sequence values (r2hmc and x2hmc) are used for
harmonic orders 2, 5, 8, etc. Zero sequence values (r0hmc and x0hmc) are used for harmonic
orders 3, 6, 9, etc.
<!-- p.48 -->

                          Figure 4.2: Norton Equivalent current source

It should be noted that these resistances and reactances (r1hmc, x1hmc, r2hmc, x2hmc, r0hmc
and x0hmc) are used only when the harmonic current source representation is selected.

#### 4.2.1 Operational Dependent Harmonic Sources (TypHmcopcur)

In case of a operational dependent harmonic sources (TypHmcopcur ) is selected. The used in-
ternal harmonic current sources depends on the load flow results (operating points e.g. positive
sequence active, reactive power and positive sequence voltage at the connected AC node).

A Trilinear interpolation is used to interpolate the defined harmonic voltages depending on the
operation points. An equivalent harmonic current sources characteristic is then used during the
harmonic load flow calculation.

### 4.3 Constant voltage (const. V (deprec.))

This corresponds to the Constant voltage (const. V) option in PowerFactory versions prior
to PF2022. It is a deprecated model maintained for backwards compatibility. The equivalent
circuits of the voltage source model are shown in section 4.1 Figure 4.1 .

A harmonic sources type (TypHmccur ) can be defined and the amplitude and angle of the
harmonic currents entered. A balanced or unbalanced representation is available. It should
be noted that although a harmonic current sources type is used, the injections are converted
to harmonic voltage amplitudes and angles at the specified frequencies, relative to the positive
sequence voltage from load flow.

The models use the same impedances (Z 1 , Z 2 , Z 0 ,) as for the ’Constant Voltage (const. V)’
model in chapter 4.1.

### 4.4 Frequency Dependencies

Frequency dependent characteristics of the reactances and resistances (in p.u.) can be define
for the PWM-converter, see at ‘Harmonics/Power Quality’ page and ’Frequency Dependencies’
tab.

Several types of characteristics can be applied to the resistances and reactances:

    • Frequency Polynomial Characteristic (ChaPol)
    • Vector Characteristic (ChaVec)
    • Matrix Characteristic (ChaMat)

    • Operational Dependent Frequency Characteristic (ChaOpfreq), see section 4.4.1
<!-- p.49 -->

For example, when using the vector characteristic, values for the resistance can be entered for
predefined frequencies (defined through a frequency scale). When using the frequency polyno-
mial characteristic, the resistance can be made frequency dependent using the parameters a
and b according to the functions:
                                                                            
                                                                           b
                          r(f ) = r · k(f ) = r · (1 − a) + a · (f /fnom )
                                                                                        (84)
                                                                           b
                          r(f ) = r · k(f ) = r · 1 + a · ((f /fnom ) − 1)

If no frequency dependence is specified, the resistance value is considered to be constant with
respect to frequency, while the value of the reactance is considered proportional to frequency
(i.e. the value of the inductance is considered constant with respect to frequency).

The internal reactances and resistances are then:

    • relative:
                                       r1 (f ) = r1h(fn ) · fcharr1(f)
                                       x1 (f ) = x1h(fn ) · fcharx1(f)
                                       r2 (f ) = r2h(fn ) · fcharr2(f)
                                       x2 (f ) = x2h(fn ) · fcharx2(f)
                                       r0 (f ) = r0h(fn ) · fcharr0(f)
                                       x0 (f ) = x0h(fn ) · fcharx0(f)

    • relative %:
                                     r1 (f ) = r1h(fn ) · fcharr1(f)/100
                                     x1 (f ) = x1h(fn ) · fcharx1(f)/100
                                     r2 (f ) = r2h(fn ) · fcharr2(f)/100
                                     x2 (f ) = x2h(fn ) · fcharx2(f)/100
                                     r0 (f ) = r0h(fn ) · fcharr0(f)/100
                                     x0 (f ) = x0h(fn ) · fcharx0(f)/100

    • absolute:
                                            r1 (f ) = fcharr1(f)
                                            x1 (f ) = fcharx1(f)
                                            r2 (f ) = fcharr2(f)
                                            x2 (f ) = fcharx2(f)
                                            r0 (f ) = fcharr0(f)
                                            x0 (f ) = fcharx0(f)

where for a current source model (const. I) the norton equivalent input parameter are used:
                                      r1h(fn ) = r1hmc
                                         x1h(fn ) = x1hmc
                                          r2h(fn ) = r2hmc
                                         x2h(fn ) = x2hmc
                                          r0h(fn ) = r0hmc
                                         x0h(fn ) = x0hmc

for the voltage source model (const. V ), the corresponding internal impedances of section 4.1
are used, where the p.u. impedances are:
<!-- p.50 -->

                                                                   Sr
                                r1h(fn ) + ȷ · x1h(fn ) = Z 1 ·    2
                                                                  Ur,AC
                                                                   Sr
                                r2h(fn ) + ȷ · x2h(fn ) = Z 2 ·    2
                                                                  Ur,AC
                                                                   Sr
                                r0h(fn ) + ȷ · x0h(fn ) = Z 0 ·    2
                                                                  Ur,AC

#### 4.4.1 Operational Dependent Frequency Characteristic

In case of when an operational dependent frequency characteristic (ChaOpfreq) is selected, the
frequency dependency depends on the load flow results or for the frequency sweep calculation
without load flow initialisation on the corresponding entered operation points:

    • Active power, parameter P1hrm

    • Reactive power, parameter Q1hrm
    • Positive sequence voltage, parameter u1hrm

When the calculation is initialised from load flow the positive sequence active, reactive power
and voltage are used for the operational points.

The corresponding characteristic value is evaluated, by using a Trilinear interpolation of the
characteristics and corresponding actual frequency f in Hz.
<!-- p.51 -->

## 5 RMS-Simulation

For RMS-Simulation, the model is equivalent to the fundamental frequency model described
in section 1.3. Sequence modelling of the PWM converter in RMS-simulations is done as de-
scribed in sections 2.2, 2.3 and 2.4. A DC capacitance can be included internally in the two-level
converter model during RMS-simulations.

Alternatively, the PWM can be represented as independent current/voltage sources on the AC
and DC side. To use this model, the user has to select the Independent AC and DC volt-
age/current source model flag on the RMS or EMT data page. The model described in section
5.7 can be useful when the user wants to interface its own element and control model to the
rest of the grid, without the need of creating a variation where the PWM would be replaced by
voltage/current sources.

The control mode defined on the load flow page is available through the parameter i acdc, which
can be defined as output from the PWM slot in a frame and hence used in the DSL control if
needed.

### 5.1 PWM Converter Control

Control is performed similarly for the two-level and the modular multilevel converters. The pulse
width modulation index (magnitude and phase) can be defined in different ways, depending on
the application:

    • Pmr, Pmi: Real and imaginary part of the pulse width modulation index. Reference sys-
      tem is here the global reference-frame, which is usually defined by a reference-machine,
      external network or voltage source (or even a PWM-converter), therefore this set of inputs
      must always be used in combination with phase measurement devices (e.g. PLL) and
      reference-frame transformations.
    • Pmd, Pmq, cosref, sinref: This set of input variables is convenient in grid-connected ap-
      plications. It allows specifying a pulse-width modulation index-vector, with reference to
      a reference-system that is defined by cosref and sinref. A very common application is to
      measure the voltage angle using a PLL and to connect the output of a dq-current controller
      to Pmd and Pmq. The output of the PLL must be connected to cosref, sinref. This set of
      input variables avoids the explicit definition of reference-frame transformations.
    • id ref, iq ref, cosref, sinref: as input variables reference values for the d- and q-axis cur-
      rents can be used, when an internal current controller is defined on the RMS-simulation
      page (see also Figure 5.1). Similar to the previous set of input variables, the currents are
      defined with reference to a reference-system that is defined by cosref and sinref. Also here
      the explicit definition of transformation from local to global reference-frame is not needed.
    • Pm in, dphiu: Magnitude and phase of the pulse-width modulation index. This represen-
      tation is fully equivalent to Pmr and Pmi (dphiu is expressed with reference to the global
      reference-frame).
    • Pm in, f0 (F0Hz): Pm in defines the magnitude of the pulse-width modulation index. The
      frequency f0 allows varying the frequency of the output voltage. This is especially useful in
      variable speed-drive applications, in which a PWM-converter is used for driving an induc-
      tion machine. The variable F0Hz can be used alternatively to f0 and defines the frequency
      in Hz (f0 is in p.u.).

The line-line RMS value of the PWM positive sequence internal voltage is calculated as:
<!-- p.52 -->

                         U AC1 = K0 · P m · UDC0 · (cosphi + ȷ · sinphi)                   (85)

The voltage UDC0 is determined, given the DC-link voltage UDC and the converter losses, from
the following equations:

                     IDC = Idp + Icap
                    Vdrop = sign(IDC ) · swtLossF actor · (1 − exp−200·|IDC | )

                          UDC0 = UDC + Vdrop + resLossF actor · IDC                        (86)

where

    • Icap is the current flowing into the internally modelled DC-link capacitor, if any (or the
      equivalent DC-link capacitor for the MMC).
    • Idp is the current out of the positive DC-terminal.

For the definition of the voltage UDC0 for the MMC, refer to Figures 1.8 and 1.9.

Depending on the selected control inputs, P m, cosphi and sinphi are calculated as described
below (the angle phiu is defined at the end of this section):

    • Control inputs P m in, f 0 (F 0Hz) or P m in, dphiu are used:
                                            P m = P m in
                                         phiu1 = phiu + dphiu
                                         cosphi = cos(phiu1)
                                         sinphi = sin(phiu1)

    • Control inputs P mr, P mi are used:
                                                 p
                                          Pm =       P mr2 + P mi2
                                       cosphi = P mr/P m
                                       sinphi = P mi/P m

    • Control inputs P md, P mq are used:
                                       p
                                P m = P md2 + P mq 2
                               cosphi = (P md · cosu − P mq · sinu)/P m
                               sinphi = (P md · sinu + P mq · cosu)/P m

    • Control inputs id ref , iq ref are used:
                                      q
                                P m = P md2ctrl + P mqctrl
                                                      2

                            cosphi = (P mdctrl · cosu − P mqctrl · sinu)/P m
                            sinphi = (P mdctrl · sinu + P mqctrl · cosu)/P m
<!-- p.53 -->

P mdctrl and P mqctrl are calculated with a PI controller, according to Figure 5.1. The value of
cosu and sinu, which define the transformation between global- and dq-reference frames, de-
pends on whether the input cosref and sinref are connected or not. When they are connected:

                                             cosu = cosref
                                             sinu = sinref

When they are not connected, the dq-transformation is defined by default with reference to the
terminal voltage U bus1 :

                                       cosu = ℜ(U bus1 )/|U bus1 |
                                       sinu = ℑ(U bus1 )/|U bus1 |

The angle phiu is calculated depending whether f 0, F 0Hz or none of them are connected:

    • Input f 0 is used:
                                     d(phiu)
                                             = 2 · π · F nom · (f 0 − fref )
                                        dt
    • Input F 0Hz is used:
                              d(phiu)
                                      = 2 · π · F 0Hz − 2 · π · F nom · fref
                                 dt

    • Input f 0 and F 0Hz are not used (or no reference machine is defined in the system):
                                                 d(phiu)
                                                         =0
                                                    dt

where fref is the p.u. frequency of the reference machine in the system.

In addition, for RMS-simulations of the two-level converter the cell capacitor Cdc can be mod-
elled internally and its value can be entered in the RMS dialogue. Note that for EMT-simulations
of the two-level converter, the cell capacitor cannot be defined internally in the model.

#### 5.1.1 Input priority

Input signals id ref and iq ref are considered first if the option Use integrated current control is
selected.

Otherwise, when more than one set of input are simultaneously connected, the following priori-
tization is performed:

    • P mr, P mi
    • P md, P mq
    • P m in, f 0 (F 0Hz), dphiu
<!-- p.54 -->

#### 5.1.2 Use of input signal simModel

By connecting the input signal simModel it is possible to switch the considered input during the
simulation. If the value of the input simModel is 0, then current input id ref and iq ref are used.
If the value of the input simModel is 1, then pulse modulation index input signals are used. The
typical application for using the input signal simModel is to switch from current control to voltage
control after an islanding switch event, having connected both current and pulse modulation
reference input signals. It is not recommended to use the input signal simModel to switch to
current control if the option Use integrated current control is not selected.

#### 5.1.3 Behaviour when part of an isolated area

The PWM converter can become part of an isolated area during the simulation, for example due
to a switching event. In this case, its behaviour is determined based on on the following criteria:

      • The converter was the reference machine in the load flow. In this case it continues
        operation in the area and it is the reference machine also during the simulation, indepen-
        dently of other options.
      • RMS page option Enable operation if part of an isolated area is selected, parameter
        islandOperRMS = 1. The converter continues operation in the isolated area. If the Control
        strategy on the Basic Data page was set to Grid-forming, the PWM converter becomes
        the reference machine in the isolated area. The frequency in the isolated area can be
        changed via the input f0 or F0Hz. A Grid-following converter cannot become reference
        machine in an isolated area, but it continues operation.
      • RMS page option Enable operation if part of an isolated area is not selected, pa-
        rameter islandOperRMS = 0. The PWM converter is ignored for the remainder of the
        simulation, its currents are forced to zero (except if it was the reference machine in the
        load flow).

By connecting the input signal simModel it is possible to switch during the simulation the con-
sidered control input signals. This can be particularly useful after a switching event resulting in
the formation of an isolated area, e.g. in order to switch from current control to voltage control.
Both current and pulse modulation reference input signals should be connected.

Note 1: Enabling the operation if part of an isolated area can cause non-convergence issues
depending on the control mode and the configuration of the system.

Note 2: The options Enable operation if part of an isolated area are separate for RMS and EMT
simulation and they can be set independently for the two simulations.

            Table 5.1: Behaviour when part of an isolated area during RMS simulation

                                                             Ignored          Reference        ma-
                                             Considered
                                                             (I=0)            chine
    Reference machine in the load flow       ✓               ×                ✓
                                                                              ✓, if Grid-forming
    islandOperRMS = 1                        ✓               ×
                                                                              ×, if Grid-following
    islandOperRMS = 0                        ×               ✓                ×
<!-- p.55 -->

### 5.2 Control of MMC

In RMS simulations, the half-bridge MMC is controlled in the same way as in section 5.1.

The full-bridge MMC is also controlled in the same way but it has one additional input, the
insertion index DC bias mdc, which relates the equivalent arm capacitor voltage to the DC
terminal voltage, see equation 6 and Figure 1.9. The insertion index DC bias must be adapted
by the controller for example in case of operation with low DC voltage while continuing normal
operation on the AC side. The equivalent arm capacitor voltage is also available as an output
(yU cell) for control purposes.

### 5.3 Negative Sequence

In unbalanced RMS simulations, the PWM converter can be represented at the negative se-
quence as a constant impedance, a current source or a voltage source model.

#### 5.3.1 Constant Impedance Model

The PWM converter is modelled at the negative sequence as an impedance, as described in
section 2.3, when the available input to control the negative sequence current and voltage are
not connected.

#### 5.3.2 Current Source Model

It is available only if the built-in current controller is not used. The negative sequence current
references have to be supplied through the input i2d ref and i2q ref. The following equations
describe the behaviour of the negative sequence current source:

                                 i2d ref = i2r · cosu + i2i · sinu                           (87)
                                 i2q ref = i2r · sinu − i2i · cosu                           (88)

where i2r and i2i are the real and imaginary part of the negative sequence grid current in p.u.
of the nominal converter current, cosu and sinu are defined as in section 5.1.

#### 5.3.3 Voltage Source Model

It is available only if the built-in current controller is not used. The negative sequence voltage
references have to be supplied through the input u2r in and u2i in. The following equations are
used:

                  (u2r in + j · u2i in) · Unom = U bus2 + Z sr · I AC2                       (89)
                                                                    Z
                  (u2r in + j · u2i in) · Unom = U bus2 + (Z sr + arm ) · I AC2              (90)
                                                                      2

where Z sr is the series reactor impedance, I AC2 is the converter negative sequence current
phasor, Unom is the PWM nominal voltage defined in the Basic Data page and U bus2 is the
<!-- p.56 -->

bus negative sequence voltage phasor. The first equation is valid for a two-level converter,
the second equation holds for an MMC. Note: in PowerFactory 2018, the negative sequence
voltage input were based on the AC bus nominal voltage, Ubus,nom .

#### 5.3.4 Input priority

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • i2d ref , i2q ref
    • u2r in, u2i in

### 5.4 Zero Sequence

In unbalanced RMS simulations, the PWM converter can be represented at the zero sequence
as a constant impedance or a voltage source model.

#### 5.4.1 Constant Impedance Model

The PWM converter is modelled at zero sequence as an impedance, as described in section
2.4.

#### 5.4.2 Voltage Source Model

The zero sequence voltage references have to be supplied through the input u0r in and u0i in.
The following equations are used:

                  (u0r in + j · u0i in) · Unom = U bus0 + Z sr0 · I AC0                   (91)
                                                                     Z
                  (u0r in + j · u0i in) · Unom = U bus0 + (Z sr0 + arm ) · I AC0          (92)
                                                                       2

where Z sr0 is the zero sequence series reactor impedance defined in section 2.4, I AC0 is the
converter zero sequence current phasor, Unom is the PWM nominal voltage defined in the Basic
Data page and U bus0 is the bus zero sequence voltage phasor. The first equation is valid for a
two-level converter, the second equation holds for an MMC.

### 5.5 Built-in Current Controller

In many applications, a dq-current controller is building the fastest stage of a PWM-converter-
controller. Enabling the flag Use Integrated Current Controller enables the built-in controller
according to Figure 5.1.

The input currents to the controller are the converter’s AC-currents expressed in a reference
frame that is defined by the input signals cosref, sinref. The output signals Pmd and Pmq are
defined in the same reference frame and transformed back to a global reference frame using
the same reference angle.
<!-- p.57 -->

                                     id_Red

                       id                               1           Pmd
                                                Kd 1 +     
                                                       sTd 

                       iq                                 1         Pmq
                                                Kq  1 +      
                                                         sTq 

                                     iq_Red

                   Figure 5.1: Block-diagram of the built-in current controller

The current-references id ref and iq ref are available as additional input signals to the PWM-
converter model.

If the integration time constants parameters of the built-in current controller are set to zero
(Td=0s, Tq=0s), the controller is disabled and the converter output currents id and iq are set
equal to the input variables id ref and iq ref. Hence the PWM converter is operating as a
current source. Notice that if the input id ref and iq ref are used, but the Use Integrated Current
Controller flag is not selected, the PWM is modelled as a controlled voltage source with Pmr
and Pmi or Pmd and Pmq (constant to their initial value, if not connected).

### 5.6 Blocking Mode in RMS-simulations

For some applications it is desirable to consider the PWM converter as a non switched rectifier
diode model. Using the input signal block the PWM model can be switched from a controlled
IGBT mode to a non switched rectifier diode operating mode.

    • Using parameter event (EvtParam):
      Name of Variable = block
    • Connecting the block input signal
      block=1 ⇒ block (Diode Mode)
      block=0 ⇒ release blocking

#### 5.6.1 Blocking Mode of Two-level Converter

In RMS simulations, the behaviour of the PWM converter during blocking mode is approximated
in PowerFactory by using a two slope DC-current - DC-voltage characteristic, as shown in Figure
5.2. For low DC-currents, the operation mode is here referred to as “Regular Diode Mode”, while
for high DC-currents the operation mode is here referred to as “High Current Diode Mode”. The
condition for switching between the two modes is specified at the end of this section.

When in “Regular diode mode”, the AC- and DC-side equivalent circuit diagrams of the converter
are shown in Figure 5.3.

The commutation reactance (parameter Xd) can be defined in the RMS dialogue and it repre-
sents the total commutation reactance including the series reactor and the external transformer
<!-- p.58 -->

    Udc
                  Udio

                                                                                        Idcmax

             solid: Regular Diode mode            dashed: High Current Diode mode                    Idc

                         Figure 5.2: Blocking mode, two slope characteristic

                         Xd

             Xf               IAC   Xrea                       Rc         D1      ID1         IDC
                                                                                                           +
                                                                                            Icell

                                                       +                                    DCell
                                                       -    Udio

          UfAC            UAC              U‘AC                                Ucell         CCell
                                                                                                           UDC
                                                                                                           -

          Figure 5.3: Equivalent circuit diagram (AC- and DC-side), regular diode mode
<!-- p.59 -->

(for an MMC, the arm reactance must also be considered). Xrea is the reactance of the series
reactor and is defined in the Basic data page through the parameters uk and Pcu. If the value
defined by the user for the commutation reactance is lower than the reactance of the series
reactor, this last value is used for the commutation reactance.

The equivalent commutating resistance is equal to:

                                                        3Xd
                                                 Rc =                                      (93)
                                                         π

The commutation AC-voltage U fAC is calculated as:

                                     √              √
                         U fAC =         3 · (U AC / 3 − ȷ · (Xd − Xrea ) · I AC )         (94)

The DC-voltage Udi0 is calculated as follow:

                                                   √
                                                  3 2
                                           Udi0 =     · |U fAC |                           (95)
                                                   π

The DC-current is given by:

                                                     Udi0 − UDC
                                             ID1 =                                         (96)
                                                          Rc

In addition the following equations must be fulfilled:

                                                   UDC · ID1 = −PAC                        (97)
                                   √
                                       3 · U AC · I ∗AC = PAC + jQAC                       (98)

The value of the reactive power QAC depends on the value of the overlap angle ol. Since for
a diode rectifier the value of the ignition delay angle α = 0, the cosinus of the overlap angle
(cos(ol)) can be calculated as:

                                                  2 · Rc · ID1     2 · Rc · ID1
                        cos(ol) = cos(α) −                     =1−                         (99)
                                                      Udi0             Udi0

If cos(ol) > 0.5, corresponding to an overlap angle ol < 60◦ , the reactive power is calculated
according to:

                               √         4 · k · ID1 · cos(π/6)
                       QAC =       3·|           p              | · |U fAC | · Qf actor   (100)
                                                   (2) · π

where
<!-- p.60 -->

                  p
                      (cos(2 · α) − cos(2(α + ol)))2 + (2 · ol + sin(2 · α) − sin(2(α + ol)))2
          k=
                                            4(cos(α) − cos(α + ol))

                                             2 · ol + sin(2 · α) − sin(2(α + ol))
                                Qf actor =
                                                    4(cos(α) − cos(α + ol))

When instead cos(ol) < 0.5, i.e. the overlap angle ol > 60◦ , the diode bridge is in an abnormal
operating mode and the magnitude of the AC-current is calculated as:

                                             |I AC | = ID1 · Iac2Idc                                     (101)

where the factor Iac2Idc is calculated by using the equations of the “Regular Diode Mode”, an
overlap angle of 60◦ (cos(ol) = 0.5) and assuming an AC-voltage of 1 p.u.

When in “High Current Diode Mode”, the equivalent circuit of the converter is shown in Figure
5.4.

                           Xd

             Xf                 IAC   Xrea                                         D1      ID1     IDC
                                                                                                         +
                                                                                                 Icell

                                                                                                 DCell
                                                                             Rcf
                                                                    IDCmax
         UfAC                UAC                 U‘AC                                   Ucell    CCell
                                                                                                         UDC
                                                                                                         -

      Figure 5.4: Equivalent circuit diagram (AC- and DC-side), high current diode mode

In this case, the equivalent commutating resistance is set equal to:

                                                          √        3
                                              Rcf = 2 ·       2·     · Xd                                (102)
                                                                   π

The maximum DC-current is calculated as:

                                                          √
                                                              2 · |U fAC |
                                             IDCmax =         √                                          (103)
                                                                 3 · Xd

and the DC-current is thus given as:

                                                                     UDC
                                             ID1 = IDCmax −                                              (104)
                                                                     Rcf
<!-- p.61 -->

The transition from “Regular Diode Mode” to “High Current Diode Mode” is done if the DC-
current calculated assuming the regular diode mode according to Equation 96 is higher than
the DC-current calculated for the high current diode mode according to Equation 104.

The diode “Dcell” in Figures 5.3 and 5.4 avoids the discharge of the cell capacitor during short-
circuits on the DC-side. In cases where this function is not be implemented (tipically, applications
with two-level converters), the DC-capacitor can be defined directly in the grid, externally to the
PWM converter model.

#### 5.6.2 Blocking Mode of MMC

During DC-faults causing high DC-currents, the submodules of the MMC with half-bridge con-
figuration are blocked and sometimes shorted through a dedicated thyristor to avoid damaging
the anti-parallel diodes. When all submodules are blocked, the half-bridge MMC can be repre-
sented by a six-pulse bridge diode rectifier as in the case of a two-level converter. Blocking of
the half-bridge MMC during RMS simulations is implemented in a similar way as for the two-level
converter, with the main difference that the equivalent DC-capacitor of the half-bridge MMC is
disconnected, since all submodules are bypassed. The equations presented in section 5.6.1
are still valid, but the voltage UDC should be replaced by UDC + UZarm , with UZarm defined in
equation 7.

The full-bridge MMC has the capability to block the DC current during DC-faults. This char-
acteristic is due to the charging of the arm capacitors inserted in the circuit. This blocking
characteristic is implemented in the RMS model of the full-bridge MMC by assuming that two
arm capacitors (each charged at the voltage of the equivalent capacitor) are always inserted
in the circuit during a DC fault. The equations presented in section 5.6.1 are still valid, but the
voltage UDC should be replaced by UDC + 2 · Ucap + UZarm , where Ucap is the equivalent arm
capacitor voltage and UZarm is defined in equation 7.

If the value defined by the user for the commutation reactance is lower than the sum of the
reactances of the series and arm reactors, this last value is used for the commutation reactance.

### 5.7 Independent AC and DC voltage/current source model

When the Independent AC and DC voltage/current source model flag on the RMS or EMT data
page is selected, the PWM is represented by a simple model made up of a voltage or current
source on the AC side and a voltage or current source on the DC side. The AC and DC sources
are totally independent. The choice between voltage or current source is based on the input
provided by the customer. This model assumes that the modelling of the converter element and
its control are performed externally. Thus, it allows interfacing custom models to the rest of the
grid.

The impedance parameters can be defined on the RMS or EMT data page. The resistance
and inductance parameters entered for the voltage source model are independent of the data
entered for the series reactor. When the Independent AC and DC voltage/current source model
is used in RMS or EMT simulations, the series reactor is not considered.

Whenever dq-input are used the input signals cosref and sinref should also be provided, see
section 5.1. The negative sequence current source model is equivalent to the one described in
5.3.2.

The following figures show how the voltage and current source are modelled and the corre-
sponding input signals.
<!-- p.62 -->
               id_ref                                                  i2d_ref
               iq_ref                                                  i2q_ref
5   RMS-Simulation

                  id_ref                                               i2d_ref
                  iq_ref        Rac         Xac                        i2q_ref
                                                                      Rac       Xac
      u_in, dphiu
           or
                         I1                                  I2
    u_in, f0 (f0Hz)
           or          +                                         u2r_in

                                                                                       +
    u1r_in, u1i_in -                                      -      u2i_in
           or
    u1d_in, u1q_in              Rac         Xac                       Rac       Xac
      u_in, dphiu
           or
                         I                                   I2
    u_in, Figure
          f0 (f0Hz)5.5: Positive
                         R1ac·R0toR1ac  Xac·X0toX1ac
                                  and negative  sequence voltage  Xacsource
                                                                     ·X0toX1ac + X0
                                                                            model (AC-side)
           or                                                    u2r_in
                       +

                                                                                       +
    u1r_in, u1i_in -                                      -      u2i_in
           or            I                                    I0
                           0
    u1d_in, u1q_in
                             u0r_in                               Rac·R0toR1ac + R0
                       +

                       -     u0i_in
                         Rac·R0toR1ac Xac·X0toX1ac                Xac·X0toX1ac + X0

                                I                                                          I0
                                    0
                                            Rdc                  Ldc
                                  u0r_in                                                        Rac·R0toR1ac + R0
                       +

                                id_ref                                       i2d_ref
                           -      u0i_in
                                iq_ref                                       i2q_ref
                               idc
                                                                                 iDC_in
                       +

          uDC_in       -
Figure 5.6: Zero sequence voltage source model (AC-side). Zero sequence voltage input con-
                              Rdc
nected (left) and not connected   (right).Ldc R0 and X0 are defined in p.u. on the Basic Data -
Advanced page                     Rac           Xac               Rac        Xac
              u_in, dphiui
                           dc
                  or
                                                I1                               iDC_in I2
                       +

           u_in, f0 (f0Hz)
          uDC_in
                  or  -                                                                              u2r_in
                                        +

                                                                                           +

            u1r_in, u1i_in              -                                                  -         u2i_in
                  or
            u1d_in, u1q_in
                  id_ref id_ref                      i2d_ref
                  iq_ref iq_ref Rac·R0toR1ac Xac·X0toX1ac
                                                     i2q_ref                                         Xac·X0toX1ac + X0

                                                I                                               I0
                                                    0
          Figure 5.7: Positive and negative sequence current source model (AC-side)
                                                        u0r_in                                       Rac·R0toR1ac + R0
                                        +

                                        -
                                     u0i_in
                    id_ref              Rac            Xac                  Rac    Rac·R0toR1ac
                                                                                        Xac                              Lac·X0toX1ac        L
                    iq_ref
               u_in, dphiu       Rac            Lac
     u_in, dphiu or                                                                I0                                                   I0
                                 I1                                 I2
           oru_in, f0 (f0Hz)
                            I
    u_in, f0 (f0Hz)or        1                                          u2r_in
                                        +

                                                                                           +

                                       Rdc            Ldc
                                                                                                              +

                                                                                      u0_in                                                  R
           oru1r_in, u1i_in -                                     -     u2i_in -
                       +

     ur_in, ui_in or -                                                             Rac·R0toR1ac                          Lac·X0toX1ac        L
           oru1d_in, u1q_in     idc
     ud_in, uq_in                Rac            Lac            iDC_in
                                        +

     u_in, dphiu uDC_in -                                                          I0 + X0                                              I0
           or                    R   ·R0toR1ac
                                    ac
                                                  X  ·X0toX1ac
                                                    ac
                                                                         Xac·X0toX1ac
                            I1
    u_in, f0 (f0Hz)
                                                                                                              +

                                                                                      u0_in                                                  R
           or                   RIdc           Ldc                   I0
                       +

                                                                                 -
     ur_in, ui_in        -        0
                        Figure 5.8: Voltage and current source model (DC-side)
           or                        u0r_in                              Rac·R0toR1ac + R0
                                        +

     ud_in, uq_in          idc - u0i_in
                                                                                 iDC_in
                       +

           uDC_in      -
                             Rdc
PWM Converter (ElmVsc, ElmVscmono)                               Ldc
                                id_ref                    Rdc          Ldc
                                iq_ref
<!-- p.63 -->

#### 5.7.1 Input priority

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • id ref , iq ref
    • u1r in, u1i in

    • u1d in, u1q in
    • u in, f 0 (f 0Hz), dphiu

and for the negative sequence:

    • i2d ref , i2q ref
    • u2r in, u2i in

and for the DC side input:

    • iDC in
    • uDC in
<!-- p.64 -->

## 6 EMT Simulation

For EMT-simulations of the two-level converter, there are two models available:

    • Controlled voltage source: fundamental frequency model according to section 1.3, which
      is equivalent to the stability model according to section 5, including the built-in current
      controller.
    • Detailed model: based on the circuit according to Figure 1.3. The valves are represented
      by switches having an on- and an off-resistance (Ron, Goff) and a snubber-circuit in par-
      allel (see Figure 6.1).

Note that for EMT-simulations of the two-level converter, the cell capacitor cannot be defined
internally in the model, but it must be defined explicitly as a separate element in the grid.

If the integration step size for the detailed model of the two-level converter is too large, so that
it is not possible to accurately represent the switching, a warning message will be displayed in
the output window.

For EMT-simulations of the MMC, there are four models available:

    • Controlled voltage source: as for the two-level converter.
    • Average value: based on the circuit according to Figure 1.4. The valves are not repre-
      sented explicitly. The AC-side is represented through controlled voltage sources including
      the harmonic content due to the switching according to the modulation method. The DC-
      side representation is based on power balance between AC-side, DC-side and converter
      losses, see Figures 1.8 and 1.9. An equivalent capacitor is used to model the total capac-
      itance of the MMC, due to the submodule capacitors.
    • Aggregate arm: based on the circuit according to Figure 1.4. The valves are not rep-
      resented explicitly. Each arm of the MMC is averaged using a switching function and it
      is represented by one equivalent capacitor and a voltage source. Capacitor voltages of
      all submodules are assumed balanced. This model allows to conduct studies regarding
      circulating current and energy balancing phenomena.
    • Detailed equivalent circuit: based on the circuit according to Figure 1.4. Each submodule
      is represented explicitly with its capacitor and valves. Each valve is represented by a two-
      value resistor, depending on the gate signal and on the arm current direction. The number
      of nodes within an arm is reduced in order to increase simulation speed. Each submodule
      is represented by a Thevenin equivalent and since all submodules in an arm are connected
      in series, a single Thevenin equivalent can be used to represent all submodules. A sorting
      algorithm is used in order to keep the capacitor voltages balanced among all submodules
      in an arm. This model is equivalent to a detailed representation of all valves, but runs
      much faster.

For the MMC Average value and Aggregate arm models, the modulation will be considered as
“continuous” and a warning message is printed in the output window. Note that this check is not
performed for the MMC Detailed equivalent circuit model.

In case of EMT-simulations of the Detailed model of the two-level converter and of the switched
models of the MMC (when modulation is not “continuous”), it may be necessary to decrease
the parameter Resolution factor to avoid incorrect switching events. The parameter Resolution
factor can be found selecting the Calculate Initial Conditions (ComInc) command, under the
Solver Options - Advanced tab.
<!-- p.65 -->

Moreover, the Independent AC and DC voltage/current source model is available also for EMT
simulations. The model has been introduced in section 6 and its input signals for EMT simulation
are described in section 6.12.

As for RMS simulation, the control mode defined on the load flow page is available through the
parameter i acdc, which can be defined as output from the PWM slot in a frame and hence used
in the DSL control if needed.

The input signal simModel is available also for the EMT simulation and it can be used in the
same way as already described for the RMS simulation.

### 6.1 Behaviour when part of an isolated area

The EMT behaviour of the PWM converter after a switch event resulting in an isolated operation
is the same as already described for RMS simulation, see section 5.1.3, with the exception that
parameter islandOperEMT should be considered instead.

            Table 6.1: Behaviour when part of an isolated area during EMT simulation

                                                             Ignored          Reference        ma-
                                             Considered
                                                             (I=0)            chine
    Reference machine in the load flow       ✓               ×                ✓
                                                                              ✓, if Grid-forming
    islandOperEMT = 1                        ✓               ×
                                                                              ×, if Grid-following
    islandOperEMT = 0                        ×               ✓                ×

### 6.2 Detailed Model of Two-level Converter

The detailed model of the two-level converter is based on the circuit topology of Figure 1.3. The
controlled valves are represented as switches with an on-resistance and an off-conductance
with a snubber circuit in parallel, according to Figure 6.1. The anti-parallel diodes, which are not
shown in Figure 6.1, are also represented as switches. The on-resistance and off-conductance
(parameters Ron and Goff ) are assumed equal for the controlled valves and the diodes.

                              Figure 6.1: Valve represented as switch

For the detailed model and during EMT-simulations it is possible to get the capacitive voltage
of the snubber circuit of the individual valve for each phase bridge using the following output
signals:

      • Upc A: valve (thyristor) for phase A (AC) to ”+” DC path
      • Upc B: valve (thyristor) for phase B (AC) to ”+” DC path

      • Upc C: valve (thyristor) for phase C (AC) to ”+” DC path
<!-- p.66 -->

    • Umc A: valve (thyristor) for phase A (AC) to ”-” DC path

    • Umc B: valve (thyristor) for phase B (AC) to ”-” DC path
    • Umc C: valve (thyristor) for phase C (AC) to ”-” DC path

In the current model, only two-level circuits can be simulated in detail. EMT-simulations with
a detailed converter model are initialised from load-flow results. However, in general a flat
initialisation of the detailed converter model from load-flow results is not possible, since the
actual converter currents are not pure sinusoids.

#### 6.2.1 Internal PWM triggering

The built-in trigger-circuit can be used to realize the PWM switching according to the selected
modulation method using the specified modulation frequency:

    • Sinusoidal modulation
    • Rectangular modulation
    • No modulation

When using the built-in trigger circuit, the same input signals as in the stability model can be
used (including the built-in current-controller). For the detailed EMT model it is recommended
to connect the signals cosref, sinref from an external PLL. In addition, only for the EMT detailed
model, three input signals urefA, urefB and urefC defining the phase reference voltages are
available for controlling the converter, with no need for the PLL input signals.

The built-in trigger circuit allows to represent the effects of dead-time in the converter valves,
via a dedicated parameter Tdeadtime defined in the EMT dialogue page. The effects of dead-
time modelling are mainly observed in the magnitude of the low-order harmonics of the output
current.

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • uref A, uref B, uref C (only detailed model)
    • P mr, P mi
    • P md, P mq
    • P m in, f 0 (F 0Hz), dphiu

#### 6.2.2 External PWM triggering

The firing and blocking of the valves can be triggered from an external (DSL) model using one
of the two following set of input signals:

    • u a, u b, u c
    • g1, g2, g3, g4, g5, g6
<!-- p.67 -->

The signals u a, u b and u c control the output of a leg and not the state of each single controlled
valve. They do not allow to introduce a dead-time between the turn-off and turn-on of the two
controlled valves of the same leg. These signals define the on/off states of the three-phase legs
of the converter according to the logic:

    • A value higher than 0.5 indicates that the output is connected to the positive DC voltage.
    • A value below 0.5 indicates that the output is connected to the negative DC voltage.

The signals g1, g2, g3, g4, g5, g6 control the state of each individual controlled valve. Signals
g1, g4 refer to the upper and lower controlled valve in phase-a leg respectively; g2, g5 refer
to the upper and lower controlled valve in phase-b leg respectively; g3, g6 refer to the upper
and lower controlled valve in phase-c leg respectively. These signals allow non-standard PWM
modulation techniques to be used. The signals define the on/off states of the controlled valve
according to the logic:

    • A value higher than 0.5 indicates that the valve is in the on-state.
    • A value below 0.5 indicates that the valve is in the off-state.

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • u a, u b, u c
    • g1, g2, g3, g4, g5, g6

Notice that these signals are prioritized over the signals used for the internal PWM triggering,
see section 6.2.1.

### 6.3 MMC Average value model

The MMC Average value model (type 5) is based on the theory exposed in [1] and [2]. The
valves are not represented explicitly and the AC side is represented through a controlled voltage
source in each arm. The equations are derived with reference to Figure 1.4. The Average value
model assumes that capacitor voltages of all submodules are equal, therefore no circulating
currents flow between phase legs. The number of submodule capacitors inserted in each phase
leg is always equal to the number of submodules per arm, N .

With reference to Figure 1.4, the following equations are valid for phase a of the modular multi-
level converter:

                                                         diua    UDC
                       ua = −vua − Rarm · iua − Larm ·        +      + ung                    (105)
                                                           dt     2
                                                      dila    UDC
                       ua = vla + Rarm · ila + Larm ·       −     + ung                       (106)
                                                       dt      2
                       ia = iua − ila                                                         (107)

Assuming no circulating current flows in the converter arms, the upper and lower arm currents
are:
<!-- p.68 -->

                                                         ia
                                        iua = −ila =                                      (108)
                                                         2

Let

                                                vla − vua
                                        ea =                                              (109)
                                                    2

Using the above equations, the relation between the terminal voltage, current and the converter
voltages is expressed as:

                                               Rarm        Larm dia
                            ea + ung = ua +         · ia +     ·                          (110)
                                                2           2    dt

Similar equations are valid for phase b and phase c. Transforming these equations into a static
reference frame using alpha, beta and zero coordinates, the system is described by the uncou-
pled equations:

                                           Rarm         Larm diαβ
                             eαβ = uαβ +        · iαβ +     ·                             (111)
                                            2            2    dt

                                               Rarm        Larm di0
                             e0 + ung = u0 +        · i0 +     ·                          (112)
                                                2           2    dt

If a series reactor is specified in the dialogue window (parameters uk and P cu), its resistance
and inductance are added in series with Rarm /2 and Larm /2, respectively.

Reference signals for the controlled voltage sources in the lower arms of each phase (vla , vlb
and vlc ) are generated internally given the input control signals. These reference signals are
used to determine the number of inserted submodules in the lower arms, depending on the
selected modulation technique. The number of inserted submodules in the upper arms are
determined so to have always N submodule capacitors inserted in each leg. Reference [1]
describes the three modulation techniques supported by the model.

The DC-side of the multilevel converter is modelled according to Figure 1.8 for a half-bridge
MMC and according to Figure 1.9 for a full-bridge MMC, Power balance between AC-active
power, DC-power and converter losses is assumed. All currents on the AC- and DC-side are
assumed positive when exiting the terminal. To account for the N submodule capacitors per
arm, an equivalent capacitance Ceq is represented on the DC-side. This capacitance is calcu-
lated as [1]:

                                                   6·C
                                           Ceq =                                          (113)
                                                    N

where C is the capacitance of a single submodule and N is the number of submodules per arm.

The dynamics of the voltage on the DC-side during normal operation is determined as:
<!-- p.69 -->

                                                      dUcap
                                           Icap = Ceq ·                                       (114)
                                                        dt
                                     mdc · Ucap = UDC + UZarm                                 (115)

where UZarm is defined in equation 7 and mdc = 1 for a half-bridge MMC and −1 < mdc < 1
for a full-bridge MMC.

In the general case, a zero sequence AC-current may flow through the DC-side [2]. The positive
DC-pole current IDCp (assumed positive when exiting the terminal) is given as:

                                          Plosses + PAC          3 · iAC0
                         mdc · IDCp = −                 − Icap −                              (116)
                                               Ucap                  2

where mdc = 1 for a half-bridge MMC and −1 < mdc < 1 for a full-bridge MMC.

The relation between positive and negative DC-pole currents is given as:

                                     IDCp + IDCn + 3 · iAC0 = 0                               (117)

The instantaneous zero sequence current iAC0 in Equations 116 and 117 is considered only
in EMT-simulations. Equation 116 assumes that iAC0 divides equally between positive and
negative DC-poles.

### 6.4 MMC Aggregate arm model

The MMC Aggregate arm model is based on the theory exposed in [3]. The valves are not rep-
resented explicitly and each of the six arms is averaged using its switching function sn defined
as:

                                                 1 X
                                          sn =     · Si                                       (118)
                                                 N

where N is the number of submodules per arm. Si = 0 if the ith submodule is turned off, Si = 1
if the ith submodule is inserted with positive polarity and Si = −1 if the ith submodule is inserted
with negative polarity (only for the full-bridge model).

Assuming all submodule capacitors in one arm to be charged at the same voltage, the total
voltage output from all the submodules will depend on their switching status and it is given by:

                              vSM = sn · ucap + kN · N · Ron · iarm                           (119)

where kN = 1 for a half-bridge MMC and kN = 2 for a full-bridge MMC and Ron is the on-state
resistance of the switches.

The submodules capacitance in one arm is represented through an equivalent capacitor Ceq ,
calculated as:
<!-- p.70 -->

                                                                                                            C
                                                                                              Ceq =                                                                                    (120)
                                                                                                            N

where C is the capacitance of a single submodule and N is the number of submodules per arm.

The current flowing in the equivalent capacitor per arm is zero if all submodules are bypassed
while it is equal to the arm current if all submodules are inserted. The equivalent capacitor
current is calculated as:

                                                                                      icap = sn · iarm                                                                                 (121)

Based on the above equations the equivalent circuit shown in Figure 6.2 can be used to repre-
sent the MMC. Each arm uses the above equations, with the corresponding switching function
and arm quantities.

                                            iup,a                                                  iup,b                                                iup,c
                    icap,up,a                                            icap,up,b                                             icap,up,c
      ucap,up,a                                            ucap,up,b                                              ucap,up,c
                                        +

                                                                                              +

                                                                                                                                                    +
                                        -      vSM,up,a                                        -      vSM,up,b                                      -      vSM,up,c
                   Ceq                                                  Ceq

                                 Rarm                                                 Rarm                                                  Rarm                          UDC/2

                                 Larm                                                 Larm                                                  Larm

                         ia                                                   ib                                                 ic                                          ung
              ua                                                   ub                                                     uc

                                 Larm                                                 Larm                                                  Larm

                                 Rarm                                                 Rarm                                                  Rarm                          UDC/2

                    icap,low,a                                           icap,low,b                                            icap,low,c
                                            vSM,low,a                                               vSM,low,b                                            vSM,low,c
                                        +

                                                                                              +

                                                                                                                                                    +

     ucap,low,a                         -                 ucap,low,b                           -                 ucap,low,c                         -

                                            ilow,a                                                 ilow,b                                               ilow,c

                                    Figure 6.2: Equivalent circuit for the Aggregate arm model

The voltage equations for the upper and lower arms are written for each phase (k = a,b,c) as:
                                            iup,a                                                  iup,b                                                iup,c
                    icap,up,a                                            icap,up,b                                             icap,up,c
      ucap,up,a                                            ucap,up,b                                              ucap,up,c
                                        +

                                                                                              +

                                                                                                                                                    +

                                        -                                                      -
                                               vSM,up,a          vSM,up,b
                                                                 di up,k                   U- DCvSM,up,c
                                    uup,k + Rarm · iup,k + Larm ·         + vSM,up,k =             + ung                                                                               (122)
                                                                   dt                         2
                                Rarm1                    Rarm1 dilow,k              R         UDC
                              ulow,k  − Rarm · ilow,k − Larm  ·           − vSM,low,k arm1
                                                                                       =−               + ung                                                                          (123)
                                                                 dt                             2
                                                                                                                                                                              UDC/2
The current equations
               Larm1  are:                                                            Larm1                                                 Larm1

                  Lfilt ElmVscmono)
PWM Converter (ElmVsc,                                                                Lfilt                                                 Lfilt

                                i                         C                          i                           C                         i                          C            u
<!-- p.71 -->

                                      ik = iup,k − ilow,k                                       (124)
                                               X
                                      IDCp =      iup,k                                         (125)
                                                       X
                                      IDCp + IDCn +       ik = 0                                (126)

The equivalent arm capacitor dynamics is according to the following equations:

                                            ducap,up,k
                                     Ceq ·             = icap,up,k                              (127)
                                               dt
                                           ducap,low,k
                                     Ceq ·             = icap,low,k                             (128)
                                               dt

In some applications a second harmonic filter can be used in each arm to reduced second
harmonics in the circulating current [5]. The second harmonic filter is shown in the equivalent
circuit in Figure 6.3. The filter is optional and can be selected for the Aggregate arm model on
the Advanced tab of the EMT page, where the parameters Lfilt and Cfilt can be entered. The
resistance of the filter, not shown in the figure, is calculated as Rf ilt = Lf ilt /Larm · Rarm . The
following relations hold: Larm1 + Lf ilt = Larm and Rarm1 + Rf ilt = Rarm .

When the filter is selected the above circuit equations are modified to account for the presence
of the filter components.

The switching function is calculated per arm, given the control input and the selected modula-
tion.

### 6.5 MMC Detailed equivalent circuit model

The MMC Detailed equivalent circuit model (type 4) is based on the theory exposed in [1]. Each
submodule is represented explicitly with its capacitor voltage dynamics and its valves. Each
valve is represented as a two valued resistance, one for the on-state and one for the off-state.

A Thevenin equivalent circuit is derived for each submodule. For a half-bridge submodule, the
Thevenin resistance and voltage are given by

                                                         R1 · R2
                                             Rsubmod =                                          (129)
                                                         R1 + R2
                                                    R2
                                      usubmod =           · ucap                                (130)
                                                  R1 + R2

where R1 (R2) is the resistance of the upper (lower) transistor in parallel with the upper (lower)
diode.

In order to reduce the internal number of nodes, a Thevenin equivalent is derived for each arm
by summing up the contribution for all submodules in that arm:
<!-- p.72 -->
                                Rarm                                                 Rarm                                                 Rarm                              UDC/2

                                Larm                                                 Larm                                                 Larm

6   EMT Simulation
           i                                                              ib                                                   ic
                      a                                                                                                                                                        ung
              ua                                                   ub                                                   uc

                                Larm                                                 Larm                                                 Larm

                                Rarm                                                 Rarm                                                 Rarm                              UDC/2

                   icap,low,a                                           icap,low,b                                           icap,low,c
                                        +   vSM,low,a                                             vSM,low,b                                            vSM,low,c

                                                                                             +

                                                                                                                                                  +
     ucap,low,a                         -                 ucap,low,b                         -                 ucap,low,c                         -

                                            ilow,a                                               ilow,b                                               ilow,c

                                            iup,a                                                iup,b                                                iup,c
                   icap,up,a                                            icap,up,b                                            icap,up,c
      ucap,up,a                                             ucap,up,b                                            ucap,up,c
                                        +

                                                                                             +

                                                                                                                                                  +
                                        -      vSM,up,a                                      -      vSM,up,b                                      -      vSM,up,c

                                Rarm1                                                Rarm1                                                Rarm1

                                                                                                                                                                                UDC/2
                                Larm1                                                Larm1                                                Larm1

                                Lfilt                                                Lfilt                                                Lfilt

                               ia                         Cfilt                     ib                         Cfilt                     ic                         Cfilt            ung
                    ua                                                   ub                                                   uc

                                Lfilt                                                Lfilt                                                Lfilt

                                Larm1                                                Larm1                                                Larm1

                                                                                                                                                                                UDC/2

                                Rarm1                                                Rarm1                                                Rarm1

                   icap,low,a                                           icap,low,b                                           icap,low,c
                                            vSM,low,a                                             vSM,low,b                                            vSM,low,c
                                        +

                                                                                             +

                                                                                                                                                  +

     ucap,low,a                         -                 ucap,low,b                         -                 ucap,low,c                         -

                                            ilow,a                                               ilow,b                                               ilow,c

        Figure 6.3: Equivalent circuit for the Aggregate arm model with 2nd harmonic filter
<!-- p.73 -->

                                                   N
                                                   X
                                       RT hev =          Rsubmod,j                        (131)
                                                   j=1
                                                   N
                                                   X
                                        uT hev =         usubmod,j                        (132)
                                                   j=1

The total voltage output from all the submodules in an arm is given as:

                                     vSM = uT hev + RT hev · iarm                         (133)

The voltage equations for the upper and lower arms are written for each phase (k = a,b,c) as:

                                                 diup,k               UDC
                  uup,k + Rarm · iup,k + Larm ·         + vSM,up,k =        + ung         (134)
                                                   dt                   2
                                               dilow,k                  UDC
               ulow,k − Rarm · ilow,k − Larm ·          − vSM,low,k = −      + ung        (135)
                                                 dt                       2

The current equations are:

                                      ik = iup,k − ilow,k                                 (136)
                                               X
                                      IDCp =      iup,k                                   (137)
                                                       X
                                      IDCp + IDCn +       ik = 0                          (138)

The submodule capacitor dynamics is given by:

                                              ducap,j
                                         C·           = icap,j                            (139)
                                                dt

where for a half-bridge submodule icapj is calculated as:

                                    R2                              ucap,j
                       icap,j =           · iarm − Gcap · ucap,j −                        (140)
                                  R1 + R2                          R1 + R2

Gcap represents the no-load losses for the capacitor.

The second harmonic filter is also available for the Detailed equivalent circuit model. Its mod-
elling is the same as already described for the Aggregate arm model.

### 6.6 Control of Controlled voltage source model

The Controlled voltage source model in EMT-simulations is controlled in the same way as the
RMS converter model, see section 5.1. The only difference is the definition of the angle phiu,
which is now given as:
<!-- p.74 -->

    • Input f 0 is used:

                                      d(phiu)
                                              = 2 · π · F nom · f 0
                                         dt

    • Input F 0Hz is used:

                                          d(phiu)
                                                  = 2 · π · F 0Hz
                                             dt

    • Input f 0 and F 0Hz are not used:

                                          d(phiu)
                                                  = 2 · π · F nom
                                             dt

The line-line RMS value of the converter internal voltage in the global stationary reference frame
is:

                           uαβ = K0 · P m · UDC0 · (cosphi + ȷ · sinphi)                    (141)

For the MMC, K0 is always calculated according to sinusoidal modulation. UDC0 is calculated
according to Figures 1.8 and 1.9.

Note that the negative sequence voltage source and constant impedance modelling approach
described in section 5.3 for the RMS simulation is not used EMT simulation. Normally in EMT
the negative sequence is controlled through the P md, P mq, etc. input. However, in EMT sim-
ulation the user can still model a negative sequence current source by providing input i2d ref
and i2q ref . For more information refer to section 6.10.

A zero sequence input, Pm0, for the pulse modulation index is also available. If Pm0 is not
connected, the PWM converter is represented at the zero sequence as described in 2.4. The
additional zero sequence impedance Z 0 is not considered for the controlled voltage source
model when the input Pm0 is connected. The controlled voltage source model is only valid
for small Pm0 values and the effect of Pm0 on the saturation of the phase modulation indexes
(Pma, Pmb, Pmc) is neglected. Whenever this effect cannot be neglected, simulation with the
detailed model should be preferred.

For the prioritization of the input, when more input are connected, please refer to section 6.2.1.

### 6.7 Control of MMC Average value model

#### 6.7.1 Control of half-bridge MMC Average value model

The half-bridge MMC Average value model can be controlled using the same control input as
for the two-level converter. A zero sequence input, Pm0, for the pulse modulation index is
also available. In this case, the insertion indexes are generated internally and, depending on
the selected modulation method, used for controlling the number of submodules (and thus the
equivalent voltage sources) switched-on in the lower arms.
<!-- p.75 -->

The insertion indexes for the lower arms can also be provided through input nlow a, nlow b,
nlow c. The insertion index DC bias must be one for the half-bridge MMC Average value model.

Three modulation methods are available, Phase-Shift PWM, Phase-Disposition PWM and Near-
est Level Control. Figures 6.4, 6.5 and 6.6 illustrate how the number of submodules switched-on
in one arm is determined, according to the three different available modulation methods. In the
considered example, the number of submodules per arm is N = 4. Continuous modulation,
described in section 1.2, is also available.

    Figure 6.4: Number of lower arm submodules switched on according to Phase-Shift PWM

Alternatively, instead of using the available modulation methods the user can implement the
modulation externally and directly control the number of switched-on submodules in the lower
arms by providing the input signals Nla , Nlb , Nlc .

The number of inserted submodules in the upper arms are calculated so to always have N
switched-on submodules per phase leg.

#### 6.7.2 Control of full-bridge MMC Average value model

The full-bridge MMC Average value model can be controlled as explained in the previous section
for the half-bridge MMC.

However, the insertion index DC bias for the full-bridge model can be varied, so that the equiv-
alent arm capacitor voltage is decoupled from the DC terminal voltage, see Figure 1.9.

If the MMC is controlled through real and imaginary (or d- and q-axis) components of the pulse
modulation factor in a similar way as for the two-level converter, the DC bias of the insertion
index can be varied with the mdc input signal. In this case, the reference signals calculated
internally and passed to the modulation module are:
<!-- p.76 -->

Figure 6.5: Number of lower arm submodules switched on according to Phase-Disposition PWM

Figure 6.6: Number of lower arm submodules switched on according to Nearest Level Control
<!-- p.77 -->

                               1
                     reflow,a =  · (mdc + P m0 + P m · cos(phiu))                              (142)
                               2
                               1
                     reflow,b = · (mdc + P m0 + P m · cos(phiu − 2/3 · π))                     (143)
                               2
                               1
                     reflow,c = · (mdc + P m0 + P m · cos(phiu + 2/3 · π))                     (144)
                               2

where P m and phiu are calculated as in section 6.6.

Alternatively, the input signals nlow a, nlow b, nlow c or Nla , Nlb , Nlc can be used. The insertion
index DC bias must still be provided for a full-bridge MMC. The DC bias can be varied between
-1 and 1. For example, a negative Nla means that |Nla | submodules are inserted with negative
polarity in phase a lower arm.

For the full-bridge MMC Average value model the number of inserted submodules in the upper
arm is calculated based on the assumption:

                                     |Nl,a | + |Nu,a | = N                                     (145)
                                        Nl,a + Nu,a = mdc · N                                  (146)

#### 6.7.3 Input priority

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • N la, N lb, N lc
    • nlow a, nlow b, nlow c

    • P mr, P mi
    • P md, P mq
    • P m in, f 0 (F 0Hz), dphiu

### 6.8 Control of MMC Aggregate arm model

For the half-bridge and full-bridge MMC Aggregate arm model, the inserted number of sub-
modules can be controlled independently for each of the six arms. Therefore, input signals for
the upper arms are also available (nup a, nup b, nup c or Nua , Nub , Nuc ) along with the input
signals for the lower arms described in section 6.7.

Alternatively, if the MMC is controlled through real and imaginary (or d- and q-axis) components
of the pulse modulation factor in a similar way as for the two-level converter, the DC bias of
the insertion index can be varied with the mdc a, mdc b, mdc c input signals. This input signals
may contain also fundamental frequency and second harmonic components, depending on the
implemented control scheme for arm energy balancing or circulating current shaping. In this
case, the reference signals calculated internally and passed to the modulation module are:
<!-- p.78 -->

                               1
                     refup,a =   · (mdca − P m0 − P m · cos(phiu))                             (147)
                               2
                               1
                      refup,b = · (mdcb − P m0 − P m · cos(phiu − 2/3 · π))                    (148)
                               2
                               1
                      refup,c = · (mdcc − P m0 − P m · cos(phiu + 2/3 · π))                    (149)
                               2
                               1
                     reflow,a = · (mdca + P m0 + P m · cos(phiu))                              (150)
                               2
                               1
                     reflow,b = · (mdcb + P m0 + P m · cos(phiu − 2/3 · π))                    (151)
                               2
                               1
                     reflow,c = · (mdcc + P m0 + P m · cos(phiu + 2/3 · π))                    (152)
                               2

It is noted that for the half-bridge model, the mdc a, mdc b, mdc c input signals (the same
applies to the other input signals) might contain fundamental frequency and second harmonic
components but reducing the DC component below 1 could result in loss of control of the current
on the AC side. This is due to the fact that the half-bridge MMC cannot insert submodules
with negative polarity and the generated AC voltage peak is reduced if the number of inserted
submodules per arm is reduced.

#### 6.8.1 Input priority

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • N la, N lb, N lc, N ua, N ub, N uc
    • nlow a, nlow b, nlow c, nup a, nup b, nup c

    • P mr, P mi
    • P md, P mq
    • P m in, f 0 (F 0Hz), dphiu

### 6.9 Control of MMC Detailed equivalent circuit

For the half-bridge and full-bridge MMC Detailed equivalent circuit model, the inserted number
of submodules can be controlled in exactly the same way as described for the Aggregate arm
model. In case of Nearest Level Control or Phase-Disposition PWM, a sorting algorithm for the
capacitor voltages is implemented internally in order to select which submodules are inserted.
The sorting algorithm is applied whenever a switching action occurs. Sorting is performed
based on the magnitude of all submodule capacitor voltages in an arm and on the arm current
direction.

Alternatively, the half-bridge and full-bridge MMC Detailed equivalent circuit model can be con-
trolled using the gate input signal, which is an array of signals for the state of each single valve.
The MMC gate input signal must be connected through a vector of objects IntVecobj to the
output of six (one per each arm) pulse generators ElmPulsegen. The ordering of the six pulse
generators in the vector of objects must be the following: upper arm phase A, upper arm phase
B, upper arm phase C, lower arm phase A, lower arm phase B and lower arm phase C. If the
pulse generator is using NLC or PD-PWM modulation with sorting algorithm option selected,
<!-- p.79 -->

the submodule capacitor voltages of the MMC must be provided as input to the vector of objects.
The submodule capacitor voltages are available as Ucap output signal from the PWM, with the
same order for the arms as described above for the gates. The arm currents are also available
as output from the PWM (for ex. Iup A) and can be connected to the respective pulse genera-
tor. Summarizing, in a control frame the vector of objects should have as output the signal gate
connected to the MMC input signal gate. The vector of objects should have as input the signal
Ucap connected to the output signal Ucap from the MMC. The MMC output arm current should
be connected as input to the corresponding pulse generator Iarm input signal. Note that if in the
pulse generators the sorting algorithm option is not selected, the Ucap and Iarm input signals
to the pulse generator do not have to be connected.

For a large number of submodules, it is recommended to use the Detailed equivalent circuit
along with six pulse generators, since the pulse generator offers the possibility to update the
switch state of all valve with a fixed sampling time. This can result in faster simulations.

Please refer to the ElmPulsegen technical reference.

The submodule capacitor voltages are available as Ucap output signal. Each single submodule
capacitor voltage is accessible for plotting. As an example, for an MMC with 10 submodules
per arm in order to plot the capacitor voltage the following signals must be defined in the PWM
variable selection (IntMon) editor:

    • s:Ucap:0, first submodule, upper arm, phase A
    • s:Ucap:1, second submodule, upper arm, phase A
    • s:Ucap:10, first submodule, upper arm, phase B
    • s:Ucap:12, third submodule, upper arm, phase B
    • s:Ucap:20, first submodule, upper arm, phase C
    • s:Ucap:30, first submodule, lower arm, phase A
    • s:Ucap:40, first submodule, lower arm, phase B
    • s:Ucap:50, first submodule, lower arm, phase C

The same is valid for the gate signals of the valves. As an example, for a half-bridge MMC with
10 submodules per arm in order to plot the gate signals of the valves the following signals must
be defined in the PWM variable selection (IntMon) editor:

    • s:gate:0, first valve, first submodule, upper arm, phase A
    • s:gate:1, second valve, first submodule, upper arm, phase A
    • s:gate:2, first valve, second submodule, upper arm, phase A
    • s:gate:10, first valve, first submodule, upper arm, phase B
    • s:gate:20, first valve, first submodule, upper arm, phase C
    • s:gate:30, first valve, first submodule, lower arm, phase A
    • s:gate:40, first valve, first submodule, lower arm, phase B
    • s:gate:50, first valve, first submodule, lower arm, phase C

Note that the size of the gate signals is 2 ∗ 6 ∗ N for half-bridge configuration and 4 ∗ 6 ∗ N for
full-bridge configuration, where N is the number of submodules per arm.
<!-- p.80 -->

#### 6.9.1 Input priority

When more than one set of input are simultaneously connected, the following prioritization is
performed:

    • gate
    • N la, N lb, N lc, N ua, N ub, N uc

    • nlow a, nlow b, nlow c, nup a, nup b, nup c
    • P mr, P mi
    • P md, P mq
    • P m in, f 0 (F 0Hz), dphiu

### 6.10 Built-in Current Controller

The built-in current controller described in section 5.5 is also available during EMT-simulations.

Both the two-level converter and the MMC Controlled voltage source models can be configured
to behave as a current source. The built-in current controller must be selected and its parame-
ters Td and Tq must be set to zero. Input id ref, iq ref and (optionally) i2d ref and i2q ref must
be provided in this case. The equations describing the behaviour of the model are:

                                       cos2u = 2 · cosu2 − 1
                                      sin2u = 2 · sinu · cosu
                         id = id ref + (i2d ref · cos2u + i2q ref · sin2u)
                         iq = iq ref + (−i2d ref · sin2u + i2q ref · cos2u)

where cosu and sinu are calculated according to section 5.1. The possibility to inject a negative
sequence current using the input signals i2d ref and i2q ref is available in EMT-simulations only
when the PWM converter is modelled as a current source, i.e. Controlled voltage source model
and the built-in current controller with parameters Td and Tq set to zero.

### 6.11 Blocking Mode in EMT-simulations

The block signal can be used to switch both the two-level and the MMC Controlled voltage
source and Average value model to a detailed representation of a six-pulse diode rectifier. The
diodes are represented as switches with on- and off-resistance (Ron,Goff ).

In the case of the detailed model of a two-level converter, the specified snubber circuit is also
included in the diode rectifier representation during blocking.

During blocking of the half-bridge MMC Controlled voltage source and Average value model,
the equivalent capacitor on the DC-side is disconnected.

The full-bridge MMC has the capability to block the DC current during DC-faults. This char-
acteristic is due to the charging of the arm capacitors inserted in the circuit. This blocking
characteristic is implemented in the Controlled voltage source and Average value models of
<!-- p.81 -->

the full-bridge MMC by assuming that two arm capacitors (each charged at the voltage of the
equivalent capacitor) are always inserted in the circuit during a DC fault.

The blocking for the MMC Aggregate arm     id_refmodel is based on
                                                                i2d_ref
                                                                    the circuit in Figure 6.2, but the
                                           iq_ref               i2q_ref
submodules in each arm are represented as in Figure 6.7, instead         of a voltage source and an
equivalent capacitor. It is noted that for the full-bridge MMC in blocking state, a DC fault causes
the blocked submodule capacitors to charge and block the short-circuit current.

                                                                      Rac       Xac                        Rac             Xac
                                  u_in, dphiu
                                      +or                  I1                   -               +I
                                u_in, f0 (f0Hz)                                                      2

                                        Ucap
                                       or                                     Ucap              Ucap
                                                                                                  u2r_in

                                                  +

                                                                                              +
                                u1r_in,- u1i_in       -                         +              - - u2i_in
                                       or
                                u1d_in, u1q_in

                                                           Rac·R0toR1ac      Xac·X0toX1ac                Xac·X0toX1ac + X0

                                                           I                                         I
                   Half-bridge Submodule                       0            Full-bridge Submodule
                                                                                              0

                                                                   u0r_in                                Rac·R0toR1ac + R0
                                                  +

                                                      -            u0i_in
         Figure 6.7: Equivalent circuit for half- and full-bridge submodules in blocking state

The blocking for the MMC Detailed equivalent circuit is based on representing explicitely each
                                             Rdc        Ldc
submodule in each block state.
                                                          idc
                                                                                            iDC_in
                                                  +

                                 -
                                      uDC_in

### 6.12 Independent AC and DC voltage/current source model

#### Input priority

This model has been already described in section 5.7. The following figures show how the
voltage and current source are modelled and the corresponding input signals.

The impedance parameters can be defined on the RMS or EMT data page. The resistance
and inductance parameters entered for the voltage source model are independent of the data
entered for the series reactor. When the Independent AC and DC voltage/current source model
                                       id_ref
is used in RMS or EMT simulations, theiq_ref
                                         series reactor is not considered.

Whenever dq-input are used the input signals cosref and sinref should also be provided, see
section 5.1.
                                                                                                                      Rac·R0toR1ac   Lac·X0toX1ac
                                                                      Rac       Lac
                                 u_in, dphiu                                                                          I0                            I0
                                       or
                                                           I1
                                u_in, f0 (f0Hz)
                                                                                                                 +

                                       or                                                                                  u0_in
                                                  +

                                                                                                                  -
                                 ur_in, ui_in         -
                                       or
                                 ud_in, uq_in

                 Figure 6.8: EMT alpha-beta (d-q)Rdcvoltage Lsource
                                                              dc
                                                                    model (AC-side)

                                                          idc
                                                                                            iDC_in
                                                  +

6.12.1     Input priority              uDC_in     -

When more than one set of input are simultaneously connected, the following prioritization is
performed:
<!-- p.82 -->
                    dc

                                             or
                                          iDC_in
          +
DC_in      -                                               I1                                                           I2
                                      u_in, f0 (f0Hz)                         Rac                             Xac                                       Rac              Xac
                                             or                                                                              u2r_in

                                                      +

                                                                                                                   +
                                                        u_in, dphiu
                                      u1r_in, u1i_in - or                                                           -        u2i_in
                                             or                         I1                                                                  I2
                                                      u_in, f0 (f0Hz)
                               6      u1d_in,
                                     EMT      u1q_in
                                          Simulation          or                                                                                  u2r_in

                                                                                   +

                                                                                                                                        +
                                                      u1r_in, u1i_in -                                                                  -         u2i_in
                                                              or
                                                           Rac·R0toR1ac
                                                      u1d_in,  u1q_in    Xac·X0toX1ac                                        Xac·X0toX1ac + X0
        id_ref
        iq_ref
                                                               I                                                    I0
                                                                   0
                                                                                            Rac·R0toR1ac   Xac·X0toX1ac                               Xac·X0toX1ac + X0
                                                                       u0r_in                                                Rac·R0toR1ac + R0

                                                      +
                                                          - R ·R0toR1ac     I
                                                                u0i_in Lac·X0toX1ac                                L ac·X0toX1ac + L0   I0
                                                             ac
                                                                                             0
                         Rac   Lac
dphiu                                                                                            u0r_in                                               Rac·R0toR1ac + R0

                                                                                   +
                                                               I0                                             I0
                    I1                                                                 -         u0i_in
(f0Hz)
                                                          +

                                                                       u0_in                                       Rac·R0toR1ac + R0
           +

                                                           -
ui_in          -
                                                                          Rdc                    Ldc
uq_in

                                                       idc                Rdc        Ldc
                         Rdc   LFigure 6.9: EMT gamma (0) voltage source model (AC-side). Zero sequence voltage input
                                                                                    iDC_in
                                                     +

                                dc

                               connecteduDC_in
                                          (left) and -not connected (right). R0 and L0 are defined in p.u. on the Basic Data -
                   idc         Advanced page                        idc
                                       iDC_in                                                    iDC_in
          +

                                                                                  +

DC_in      -                                              uDC_in                   -

                                                   id_ref
                                                   iq_ref
                                                                                id_ref
                                                                                iq_ref

                                                                                                                                                 Rac·R0toR1ac           Lac·X0toX1ac
                                                               FigureR6.10:
                                                                      ac
                                                                            EMT Lcurrent
                                                                                  ac
                                                                                         source model (AC-side)
                                      u_in, dphiu                                                                                                I0                Rac·R0toR1ac        Lac·X0toX1ac   I
                                            or                                                      Rac       Lac
                                                         I
                                     u_in, f0 (f0Hz) u_in,1 dphiu
                                                                                                                                        +

                                            or                                                                                                        u0_in        I0
                                                      +

                                                           or                                                                               -
                                      ur_in, ui_in u_in,
                                                       - f0 (f0Hz)                          I1
                                                                                                                                                              +

                                            or             or                                                                                                           u0_in
                                                                                   +

                                                                                                                                                               -
                                      ud_in, uq_in ur_in, ui_in                        -
                                                           or
                                                     ud_in, uq_in

                                                                          Rdc                    Ldc

                                                                                                   Rdc       Ldc
                                                           idc
                                                                                                            iDC_in
                                                     +

                                            uDC_in    -
                                                                                           idc
                                                                                                                                  iDC_in
                                                                                  +

                                                                       uDC_in      -

                                                  Figure 6.11: EMT voltage and current source model (DC-side)
<!-- p.83 -->

    • id ref , iq ref

    • ur in, ui in
    • ud in, uq in
    • u in, f 0 (f 0Hz), dphiu

and for the DC side input:

    • iDC in
    • uDC in
<!-- p.84 -->

## 7 Input/Output Definition of the Dynamic Model

### 7.1 Stability Model (RMS), Two-level and MMC converter

            Pm_in
            f0
            F0Hz
            dphiu
                                                                 xspeed
            fref
                                                                 iDC
            Pmr
                                                                 uDC
            Pmi
                                                                 iAC_r
            cosref
                                           RMS                   iAC_i
            sinref                       Simulation              uAC_r
            Pmd
                                                                 uAC_i
            Pmq
                                                                 id
            id_ref
                                                                 iq
            iq_ref
                                                                 yUcell
            i2d_ref
            i2q_ref
            u2r_in
            u2i_in
            u0r_in
            u0i_in
            block
            mdc
            simModel

Figure 7.1: Input/Output definition of the PWM-converter model for stability analysis (RMS-
simulation). The input i2d ref , i2q ref , u2r in, u2i in, u0r in, u0i in are available only for
unbalanced RMS simulations
<!-- p.85 -->

### 7.2 Stability Model (RMS), Independent AC and DC voltage/current source model

            u_in
             f0
            F0Hz
            dphiu
                                                                     xspeed
             fref
                                                                     iDC
            u1r_in
                                                                     uDC
            u1i_in
                                                                     iAC_r
            cosref
                                             RMS                     iAC_i
            sinref                         Simulation                uAC_r
            u1d_in
                                                                     uAC_i
            u1q_in
                                                                     id
            id_ref
                                                                     iq
            iq_ref
            i2d_ref
             i2q_ref
            u2r_in
            u2i_in
            u0r_in
            u0i_in
            uDC_in
            iDC_in

Figure 7.2: Input/Output definition of the Independent AC and DC voltage/current source model
for stability analysis (RMS-simulation). The input i2d ref , i2q ref , u2r in, u2i in, u0r in, u0i in
are available only for unbalanced RMS simulations
<!-- p.86 -->

### 7.3 Two-level Converter, EMT Model

            Pm_in
            f0
            F0Hz
                                                                 iDC
            dphiu
                                                                 uDC
            u_a
                                                                 iAC_r
            u_b
                                                                 iAC_i
            u_c
                                                                 uAC_r
            Pmr
                                                                 uAC_i
            Pmi
                                                                 id
            cosref
                                                                 iq
            sinref                        EMT
                                                                 xd
            Pmd                         Simulation
                                                                 xq
            Pmq
                                                                 Upc_A
            id_ref
                                                                 Upc_B
            iq_ref
                                                                 Upc_C
            i2d_ref
                                                                 Umc_A
            i2q_ref
                                                                 Umc_B
            block
                                                                 Umc_C
            urefA
            urefB
            urefC
            Pm0
            g1, g2, ..., g6
            simModel

Figure 7.3: Input/Output definition of the two-level converter transient model (EMT-Simulation)
<!-- p.87 -->

### 7.4 Modular Multilevel Converter, Controlled voltage source model, EMT Model

              Pm_in
              f0
              F0Hz
              dphiu
                                                            iDC
              Pmr
                                                            uDC
              Pmi
                                                            iAC_r
              cosref
                                                            iAC_i
              sinref
                                                            uAC_r
              Pmd
                                                            uAC_i
                                           EMT
              Pmq
                                         Simulation         id
              id_ref
                                                            iq
              iq_ref
                                                            xd
              i2d_ref
                                                            xq
              i2q_ref
                                                            yUcell
              block
              Pm0
              mdc
              simModel

Figure 7.4:    Input/Output definition of the MMC Controlled voltage source model (EMT-
Simulation)
<!-- p.88 -->

### 7.5 Modular Multilevel Converter, Average value model, EMT Model

             Pm_in
             f0
             F0Hz
             dphiu
             Pmr                                                iDC
             Pmi                                                uDC
             cosref                                             iAC_r
             sinref                                             iAC_i
             Pmd                                                uAC_r
                                           EMT
             Pmq                                                uAC_i
                                         Simulation
             id_ref
                                                                id
             iq_ref                                             iq
             i2d_ref
                                                                xd
             i2q_ref                                            xq
             block                                              yUcell
             N_la
             N_lb
             N_lc
             nlow_a
             nlow_b
             nlow_c
             Pm0
             mdc
             simModel

      Figure 7.5: Input/Output definition of the MMC Average value model (EMT-Simulation)
<!-- p.89 -->

### 7.6 Modular Multilevel Converter, Aggregate arm model, EMT Model

             Pm_in
             f0
             F0Hz
                                                                iDC
             dphiu
                                                                uDC
             Pmr                                                iAC_r
             Pmi                                                iAC_i
             cosref                                             uAC_r
             sinref                                             uAC_i
             Pmd
                                           EMT                  id
             Pmq
                                         Simulation             iq
             id_ref
                                                                xd
             iq_ref
                                                                xq
             i2d_ref
                                                                Iup_A (B, C)
             i2q_ref
                                                                Ilow_A (B, C)
             block
                                                                Uupcap_A (B, C)
             N_la (b, c)
                                                                Ulowcap_A (B, C)
             N_ua (b, c)
             nlow_a (b, c)                                      Uuparm_A (B, C)

             nup_a (b, c)                                       Ulowarm_A (B, C)
             mdc_a (b, c)
             Pm0
             simModel

      Figure 7.6: Input/Output definition of the MMC Aggregate arm model (EMT-Simulation)
<!-- p.90 -->

### 7.7 Modular Multilevel Converter, Detailed equivalent circuit, EMT Model

              Pm_in
              f0
              F0Hz
                                                                  iDC
              dphiu
                                                                  uDC
              Pmr                                                  iAC_r
              Pmi                                                  iAC_i
              cosref                                               uAC_r
              sinref                                               uAC_i
              Pmd
                                             EMT                   id
              Pmq
                                           Simulation              iq
              id_ref
                                                                   xd
              iq_ref
                                                                   xq
              i2d_ref
                                                                   Iup_A (B, C)
              i2q_ref
                                                                   Ilow_A (B, C)
              block
                                                                   Uupcap_A (B, C)
              N_la (b, c)
                                                                   Ulowcap_A (B, C)
              N_ua (b, c)
              nlow_a (b, c)                                        Uuparm_A (B, C)

              nup_a (b, c)                                         Ulowarm_A (B, C)
              mdc_a (b, c)                                         Ucap[]
              Pm0
              gate[]
              simModel

    Figure 7.7: Input/Output definition of the MMC Detailed Equivalent circuit (EMT-Simulation)
<!-- p.91 -->

### 7.8 Independent AC and DC voltage/current source, EMT Model

            u_in
            f0
            F0Hz
            dphiu
                                                               iDC
            ur_in
                                                               uDC
            ui_in                                              iAC_r
            cosref
                                          EMT                  iAC_i
            sinref                      Simulation
                                                               uAC_r
            ud_in
                                                               uAC_i
            uq_in
                                                               id
            id_ref
                                                               iq
            iq_ref
            u0_in
            uDC_in
            iDC_in

Figure 7.8: Input/Output definition of the Independent AC and DC voltage/current source tran-
sient model (EMT-Simulation)
<!-- p.92 -->

## A Parameters Definitions

                         Table A.1: Parameters of the PWM Converter

    Parameter        Description                                            Unit
    loc name         Name
    busac            Terminal AC (StaCubic)
    busdp            Terminal DC+ (StaCubic)
    busdm            Terminal DC- (StaCubic)
    outserv          Out of service
    nparnum          Number of parallel converters
    Unom             Ratings: Rated AC-voltage                              kV
    Unomdc           Ratings: Rated DC-voltage (DC)                         kV
    Snom             Ratings: Rated power                                   MVA
    uk               Series reactor: Short circuit impedance                %
    Pcu              Series reactor: Copper losses                          kW
    R0toR1           Series reactor: R0/R1 ratio
    X0toX1           Series reactor: X0/X1 ratio
    vsctype          Converter type
    i mod            Modulation (only two-level converter)
    Rarm             Arm reactor Resistance (only MMC)                      Ohm
    Larm             Arm reactor inductance (only MMC)                      mH
    iArmFilt         2nd-Harmonic Filter
    r0               Additional zero sequence impedance: Resistance         p.u.
    x0               Additional zero sequence impedance: Reactance          p.u.
    c pmod           Model
    i acdc           Control mode
    usetp            AC voltage setpoint                                    p.u.
    usetpdc          DC voltage setpoint                                    p.u.
    p uctrldc        Controlled Node DC (ElmTerm*, StaBar*) (only ElmVsc-
                     mono)
    pmsetp           PWM factor                                             p.u.
    p uctrl          Controlled node AC (ElmTerm*, StaBar*, ElmLdfctrl*)
    phisetp          Phase setpoint                                         deg
    p phictrl        Controlled node (ElmTerm*, StaBar*, ElmLdfctrl*)
    psetp            Active power setpoint                                  MW
    qsetp            Reactive power setpoint                                Mvar
    pfsetp           Power factor setpoint
    pf recap         Reactive factor inductive/capacitive
    p pctrl          Controlled flow (StaCubic*)
    iQorient         Orientation +P/Q flow
    c pstac          External station controller (StaCtrl*)
    Kpf              Prim. frequency bias                                   MW/Hz
    c psecc          External secondary controller (SecCtrl*)
    iVacMax          Consider modulation index limit
    Pmmax            Max. PWM factor
    Pnold            Losses: No-load losses                                 kW
    swtLossFactor    Losses: Switching loss factor                          kW/A
    resLossFactor    Losses: Resistive loss factor                          Ohm
    iWindGen         Wind generator model
    idroop           DC-voltage dependent P-droop
    K                K                                                      p.u./MW
    iPphidrp         Angle difference dependent P-Droop
    Kpphi            Kpphi                                                  MW/degree
    p b1phiu         Remote AC busbar (ElmTerm*)
<!-- p.93 -->

    p b2phiu         Local AC busbar (ElmTerm*)
    iPpart           Active power participation
    Kpart            Participation factor
    p pmeas          P(AC) measured at (StaCubic*,ElmBoundary)
    considerPset     Consider active power setpoint
    pQlimType        Reactive power limits: Capability Curve (IntQlim)
    q min            Reactive power limits: Min.                              p.u.
    q max            Reactive power limits: Max.                              p.u.
    cQ min           Reactive power limits: Min.                              Mvar
    cQ max           Reactive power limits: Max.                              Mvar
    scaleQmin        Reactive power limits: Scaling factor (min.)             %
    scaleQmax        Reactive power limits: Scaling factor (max.)             %
    Pmin uc          Active power operational limits: Min.                    MW
    Pmax uc          Active power operational limits: Max.                    MW
    r2               Negative sequence impedance: Resistance                  p.u.
    x2               Negative sequence impedance: Reactance                   p.u.
    iNoShcContr      No short-circuit contribution
    iconfed          Static converter-fed drive
    Ikss             Fault contribution: Subtransient short-circuit current   kA
    rtox             Fault contribution: R to X” ratio
    iShcModel        Fault contribution: short-circuit model
    Iks              Fault contribution: Transient short-circuit current      kA
    Kfactor          Fault contribution: K factor
    imax             Fault contribution: Max. current                         p.u.
    r2shc            Negative sequence impedance: Resistance r2shc            p.u.
    x2shc            Negative sequence impedance: Reactance x2shc             p.u.
    iAstabint        A-stable integration algorithm
    islandOperRMS    Enable operation if part of an isolated area
    islandOperEMT    Enable operation if part of an isolated area
    i ctrl           Use integrated current controller
    Kd               Current controller: Kd
    Td               Current controller: Td                                   s
    Kq               Current controller: Kq
    Tq               Current controller: Tq                                   s
    Cdc              Cell capacitor (only two-level converter)                uF
    Xd               Commutation reactance                                    Ohm
    mmcCmod          Submodule capacitance (only MMC)                         uF
    MmmcSM           Number of submodules per arm (only MMC)
    i det            Model (only two-level converter)
    fmod             Modulation frequency (only two-level converter)          Hz
    fmodMmc          Modulation frequency (only MMC)                          Hz
    Tdeadtime        Dead time (only two-level converter)                     uS
    Ron              Transistor/diode parameter: On-resistance                Ohm
    Goff             Transistor/diode parameter: Off-conductance              uS
    Cvalve           Transistor/diode parameter: Snubber capacitance (only    uF
                     two-level converter)
    Gvalve           Transistor/diode parameter: Snubber conductance (only    S
                     two-level converter)
    mmcModel         MMC model (only MMC)
    mmcModType       Modulation method (only MMC)
    iZarmDCside      Consider arm reactor on DC side
    Lfilt            2nd-harmonic filter inductance
    Cfilt            2nd-harmonic filter capacitance
    iVIsource        Independent AC and DC voltage/current source model
    Rac              AC resistance                                            Ohm
    Lac              AC inductance                                            mH
<!-- p.94 -->

    R0toR1ac          R0/R1 ratio
    X0toX1ac          X0/X1 ratio
    Rdc               DC resistance                                                 Ohm
    Ldc               DC inductance                                                 mH
    ictrltp           Model
    1:phmc            Harmonic Voltages (TypHmccur)
    icurref           Harmonic Current Injections: Harmonic currents referred
                      to
    r1hmc             Harmonic Current Injections Norton Equivalent: Resis-         p.u.
                      tance r1h
    x1hmc             Harmonic Current Injections Norton Equivalent: Reac-          p.u.
                      tance x1h
    fcharr1           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         r1h(f) (ChaPol,       ChaVec,
                      ChaMat)
    fcharx1           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         x1h(f) (ChaPol,       ChaVec,
                      ChaMat)
    r2hmc             Harmonic Current Injections Norton Equivalent: Resis-         p.u.
                      tance r2h
    x2hmc             Harmonic Current Injections Norton Equivalent: Reac-          p.u.
                      tance x2h
    fcharr2           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         r2h(f) (ChaPol,       ChaVec,
                      ChaMat)
    fcharx2           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         x2h(f) (ChaPol,       ChaVec,
                      ChaMat)
    r0hmc             Harmonic Current Injections Norton Equivalent: Resis-         p.u.
                      tance r0h
    x0hmc             Harmonic Current Injections Norton Equivalent: Reac-          p.u.
                      tance x0h
    fcharr0           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         r0h(f) (ChaPol,       ChaVec,
                      ChaMat)
    fcharx0           Harmonic Current Injections Norton Equivalent:
                      Frequency-Dependence,         x0h(f) (ChaPol,       ChaVec,
                      ChaMat)
    pFlicker          Flicker Contribution: Flicker Coefficients (TypFlicker)
    cTypHmc           Harmonic Current Injections: Type of Harmonic Sources
    Inom              Harmonic Current Injections: Rated Current                    kA
<!-- p.95 -->

## B Signals Definitions, Two-level Converter

                  Table B.1: I/O Signals of the Two-level PWM-converter model

 Name         Description                                    Unit   Type        Model
 Pm in        Pulse-width modulation index, Mag.                    IN          RMS, EMT
 f0           Input frequency                                       IN          RMS, EMT
 F0Hz         Input frequency (in Hz)                        Hz     IN          RMS, EMT
 dphiu        Voltage angle (input)                          rad    IN          RMS, EMT
 phiu         Voltage angle                                  rad    STATE       RMS, EMT
 fref         Reference frequency                            p.u.   IN          RMS
 Pmr          Pulse-width modulation index, Real Part               IN          RMS, EMT
 Pmi          Pulse-width modulation index, Imag. Part              IN          RMS, EMT
 cosref       cos of reference angle                                IN          RMS, EMT
 sinref       sin of reference angle                                IN          RMS, EMT
 Pmd          Pulse-width modulation index, d-axis                  IN          RMS, EMT
 Pmq          Pulse-width modulation index, q-axis                  IN          RMS, EMT
 id ref       Current reference, d-axis                      p.u.   IN          RMS, EMT
 iq ref       Current reference, q-axis                      p.u.   IN          RMS, EMT
 i2d ref      Negative sequence current reference, d-axis    p.u.   IN          RMS, EMT
 i2q ref      Negative sequence current reference, q-axis    p.u.   IN          RMS, EMT
 u2r in       Negative Sequence Voltage Input, Real Part     p.u.   IN          RMS
 u2i in       Negative Sequence Voltage Input, Imaginary     p.u.   IN          RMS
              Part
 u0r in       Zero Sequence Voltage Input, Real Part         p.u.   IN          RMS
 u0i in       Zero Sequence Voltage Input, Imaginary Part    p.u.   IN          RMS
 Pm0          Pulse-modulation factor (zero sequence)               IN          EMT
 ua           Firing signal, Phase A (only two-level con-    p.u.   IN          EMT
              verter)
 ub           Firing signal, Phase B (only two-level con-    p.u.   IN          EMT
              verter)
 uc           Firing signal, Phase C (only two-level con-    p.u.   IN          EMT
              verter)
 urefA        Reference voltage, Phase A (only two-level     p.u.   IN          EMT
              converter)
 urefB        Reference voltage, Phase B (only two-level     p.u.   IN          EMT
              converter)
 urefC        Reference voltage, Phase C (only two-level     p.u.   IN          EMT
              converter)
 g1           Firing signal, T1 (only two-level converter)   p.u.   IN          EMT
 g2           Firing signal, T2 (only two-level converter)   p.u.   IN          EMT
 g3           Firing signal, T3 (only two-level converter)   p.u.   IN          EMT
 g4           Firing signal, T4 (only two-level converter)   p.u.   IN          EMT
 g5           Firing signal, T5 (only two-level converter)   p.u.   IN          EMT
 g6           Firing signal, T6 (only two-level converter)   p.u.   IN          EMT
 block        Blocking                                       p.u.   IN          RMS, EMT
 simModel     0 - Current source model, 1 - Voltage source                      RMS, EMT
              model
 xspeed       Voltage frequency (output)                     p.u.   OUT         RMS
 uDC          DC-voltage                                     p.u.   OUT         RMS, EMT
 iDC          DC-current, terminal DC+                       p.u.   OUT         RMS, EMT
 iAC r        AC-current, real part                          p.u.   OUT         RMS, EMT
 iAC i        AC-current, imag. part                         p.u.   OUT         RMS, EMT
 uAC r        AC-voltage, real part                          p.u.   OUT         RMS, EMT
 uAC i        AC-voltage, imag. part                         p.u.   OUT         RMS, EMT
<!-- p.96 -->

 id           AC-current, d-Axis                          p.u.   OUT          RMS, EMT
 iq           AC-current, q-Axis                          p.u.   OUT          RMS, EMT
 xd           Current controller d-axis, state variable   p.u.   STATE, OUT   RMS, EMT
 xq           Current controller q-axis, state variable   p.u.   STATE, OUT   RMS, EMT
 Ucell        Voltage across cell capacitor               kV     STATE        RMS
 Upc A        Capacitive voltage, TpA                     kV     OUT          EMT
 Upc B        Capacitive voltage, TpB                     kV     OUT          EMT
 Upc C        Capacitive voltage, TpC                     kV     OUT          EMT
 Umc A        Capacitive voltage, TmA                     kV     OUT          EMT
 Umc B        Capacitive voltage, TmB                     kV     OUT          EMT
 Umc C        Capacitive voltage, TmC                     kV     OUT          EMT
<!-- p.97 -->

## C Signals Definitions, MMC Controlled voltage source model

               Table C.1: I/O Signals of the MMC Controlled voltage source model

 Name         Description                                    Unit   Type           Model
 Pm in        Pulse-width modulation index, Mag.             p.u.   IN             RMS, EMT
 f0           Input frequency                                       IN             RMS, EMT
 F0Hz         Input frequency (in Hz)                        Hz     IN             RMS, EMT
 dphiu        Voltage angle (input)                          rad    IN             RMS, EMT
 phiu         Voltage angle                                  rad    STATE          RMS, EMT
 fref         Reference frequency                            p.u.   IN             RMS
 Pmr          Pulse-width modulation index, Real Part               IN             RMS, EMT
 Pmi          Pulse-width modulation index, Imag. Part              IN             RMS, EMT
 Pm0          Pulse-modulation factor (zero sequence)               IN             EMT
 cosref       cos of reference angle                                IN             RMS, EMT
 sinref       sin of reference angle                                IN             RMS, EMT
 Pmd          Pulse-width modulation index, d-axis                  IN             RMS, EMT
 Pmq          Pulse-width modulation index, q-axis                  IN             RMS, EMT
 id ref       Current reference, d-axis                      p.u.   IN             RMS, EMT
 iq ref       Current reference, q-axis                      p.u.   IN             RMS, EMT
 i2d ref      Negative sequence current reference, d-axis    p.u.   IN             RMS, EMT
 i2q ref      Negative sequence current reference, q-axis    p.u.   IN             RMS, EMT
 u2r in       Negative Sequence Voltage Input, Real Part     p.u.   IN             RMS
 u2i in       Negative Sequence Voltage Input, Imaginary     p.u.   IN             RMS
              Part
 u0r in       Zero Sequence Voltage Input, Real Part         p.u.   IN             RMS
 u0i in       Zero Sequence Voltage Input, Imaginary Part    p.u.   IN             RMS
 block        Blocking                                       p.u.   IN             RMS, EMT
 simModel     0 - Current source model, 1 - Voltage source                         RMS, EMT
              model
 xspeed       Voltage frequency (output)                     p.u.   OUT            RMS
 uDC          DC-voltage                                     p.u.   OUT            RMS, EMT
 iDC          DC-current, terminal DC+                       p.u.   OUT            RMS, EMT
 iAC r        AC-current, real part                          p.u.   OUT            RMS, EMT
 iAC i        AC-current, imag. part                         p.u.   OUT            RMS, EMT
 uAC r        AC-voltage, real part                          p.u.   OUT            RMS, EMT
 uAC i        AC-voltage, imag. part                         p.u.   OUT            RMS, EMT
 id           AC-current, d-Axis                             p.u.   OUT            RMS, EMT
 iq           AC-current, q-Axis                             p.u.   OUT            RMS, EMT
 xd           Current controller d-axis, state variable      p.u.   STATE, OUT     RMS, EMT
 xq           Current controller q-axis, state variable      p.u.   STATE, OUT     RMS, EMT
 Ucell        Voltage across DC side equivalent capacitor    kV     STATE          RMS, EMT
 yUcell       Voltage across cell capacitor, output          kV     OUT            RMS, EMT
 mdc          Insertion index, DC-bias                              IN             RMS, EMT
<!-- p.98 -->

## D Signals Definitions, MMC Average value model

                     Table D.1: I/O Signals of the MMC Average value model

 Name         Description                                    Unit   Type         Model
 Pm in        Pulse-width modulation index, Mag.             p.u.   IN           RMS, EMT
 f0           Input frequency                                       IN           RMS, EMT
 F0Hz         Input frequency (in Hz)                        Hz     IN           RMS, EMT
 dphiu        Voltage angle (input)                          rad    IN           RMS, EMT
 phiu         Voltage angle                                  rad    STATE        RMS, EMT
 fref         Reference frequency                            p.u.   IN           RMS
 Pmr          Pulse-width modulation index, Real Part               IN           RMS, EMT
 Pmi          Pulse-width modulation index, Imag. Part              IN           RMS, EMT
 Pm0          Pulse-modulation factor (zero sequence)               IN           EMT
 cosref       cos of reference angle                                IN           RMS, EMT
 sinref       sin of reference angle                                IN           RMS, EMT
 Pmd          Pulse-width modulation index, d-axis                  IN           RMS, EMT
 Pmq          Pulse-width modulation index, q-axis                  IN           RMS, EMT
 id ref       Current reference, d-axis                      p.u.   IN           RMS, EMT
 iq ref       Current reference, q-axis                      p.u.   IN           RMS, EMT
 i2d ref      Negative sequence current reference, d-axis    p.u.   IN           RMS, EMT
 i2q ref      Negative sequence current reference, q-axis    p.u.   IN           RMS, EMT
 u2r in       Negative Sequence Voltage Input, Real Part     p.u.   IN           RMS
 u2i in       Negative Sequence Voltage Input, Imaginary     p.u.   IN           RMS
              Part
 u0r in       Zero Sequence Voltage Input, Real Part         p.u.   IN           RMS
 u0i in       Zero Sequence Voltage Input, Imaginary Part    p.u.   IN           RMS
 block        Blocking                                       p.u.   IN           RMS, EMT
 simModel     0 - Current source model, 1 - Voltage source                       RMS, EMT
              model
 xspeed       Voltage frequency (output)                     p.u.   OUT          RMS
 uDC          DC-voltage                                     p.u.   OUT          RMS, EMT
 iDC          DC-current, terminal DC+                       p.u.   OUT          RMS, EMT
 iAC r        AC-current, real part                          p.u.   OUT          RMS, EMT
 iAC i        AC-current, imag. part                         p.u.   OUT          RMS, EMT
 uAC r        AC-voltage, real part                          p.u.   OUT          RMS, EMT
 uAC i        AC-voltage, imag. part                         p.u.   OUT          RMS, EMT
 id           AC-current, d-Axis                             p.u.   OUT          RMS, EMT
 iq           AC-current, q-Axis                             p.u.   OUT          RMS, EMT
 xd           Current controller d-axis, state variable      p.u.   STATE, OUT   RMS, EMT
 xq           Current controller q-axis, state variable      p.u.   STATE, OUT   RMS, EMT
 Ucell        Voltage across DC side equivalent capacitor    kV     STATE        RMS, EMT
 yUcell       Voltage across cell capacitor, output          kV     OUT          RMS, EMT
 N la         Number of submodules (lower arm), phase A             IN           EMT
 N lb         Number of submodules (lower arm), phase B             IN           EMT
 N lc         Number of submodules (lower arm), phase C             IN           EMT
 nlow a       Insertion index (lower arm), phase A                  IN           EMT
 nlow b       Insertion index (lower arm), phase B                  IN           EMT
 nlow c       Insertion index (lower arm), phase C                  IN           EMT
 mdc          Insertion index, DC-bias                              IN           RMS, EMT
<!-- p.99 -->

## E Signals Definitions, MMC Aggregate arm model and Detailed equivalent circuit

     Table E.1: I/O Signals of the MMC Aggregate arm model and Detailed equivalent circuit

 Name           Description                                    Unit   Type         Model
 Pm in          Pulse-width modulation index, Mag.             p.u.   IN           RMS, EMT
 f0             Input frequency                                       IN           RMS, EMT
 F0Hz           Input frequency (in Hz)                        Hz     IN           RMS, EMT
 dphiu          Voltage angle (input)                          rad    IN           RMS, EMT
 phiu           Voltage angle                                  rad    STATE        RMS, EMT
 fref           Reference frequency                            p.u.   IN           RMS
 Pmr            Pulse-width modulation index, Real Part               IN           RMS, EMT
 Pmi            Pulse-width modulation index, Imag. Part              IN           RMS, EMT
 Pm0            Pulse-modulation factor (zero sequence)               IN           EMT
 cosref         cos of reference angle                                IN           RMS, EMT
 sinref         sin of reference angle                                IN           RMS, EMT
 Pmd            Pulse-width modulation index, d-axis                  IN           RMS, EMT
 Pmq            Pulse-width modulation index, q-axis                  IN           RMS, EMT
 id ref         Current reference, d-axis                      p.u.   IN           RMS, EMT
 iq ref         Current reference, q-axis                      p.u.   IN           RMS, EMT
 i2d ref        Negative sequence current reference, d-axis    p.u.   IN           RMS, EMT
 i2q ref        Negative sequence current reference, q-axis    p.u.   IN           RMS, EMT
 u2r in         Negative Sequence Voltage Input, Real Part     p.u.   IN           RMS
 u2i in         Negative Sequence Voltage Input, Imaginary     p.u.   IN           RMS
                Part
 u0r in         Zero Sequence Voltage Input, Real Part         p.u.   IN           RMS
 u0i in         Zero Sequence Voltage Input, Imaginary Part    p.u.   IN           RMS
 block          Blocking                                       p.u.   IN           RMS, EMT
 simModel       0 - Current source model, 1 - Voltage source                       RMS, EMT
                model
 xspeed         Voltage frequency (output)                     p.u.   OUT          RMS
 uDC            DC-voltage                                     p.u.   OUT          RMS, EMT
 iDC            DC-current, terminal DC+                       p.u.   OUT          RMS, EMT
 iAC r          AC-current, real part                          p.u.   OUT          RMS, EMT
 iAC i          AC-current, imag. part                         p.u.   OUT          RMS, EMT
 uAC r          AC-voltage, real part                          p.u.   OUT          RMS, EMT
 uAC i          AC-voltage, imag. part                         p.u.   OUT          RMS, EMT
 id             AC-current, d-Axis                             p.u.   OUT          RMS, EMT
 iq             AC-current, q-Axis                             p.u.   OUT          RMS, EMT
 xd             Current controller d-axis, state variable      p.u.   STATE, OUT   RMS, EMT
 xq             Current controller q-axis, state variable      p.u.   STATE, OUT   RMS, EMT
 N la           Number of submodules (lower arm), phase A             IN           EMT
 N lb           Number of submodules (lower arm), phase B             IN           EMT
 N lc           Number of submodules (lower arm), phase C             IN           EMT
 N ua           Number of submodules (upper arm), phase A             IN           EMT
 N ub           Number of submodules (upper arm), phase B             IN           EMT
 N uc           Number of submodules (upper arm), phase C             IN           EMT
 nlow a         Insertion index (lower arm), phase A                  IN           EMT
 nlow b         Insertion index (lower arm), phase B                  IN           EMT
 nlow c         Insertion index (lower arm), phase C                  IN           EMT
 nup a          Insertion index (upper arm), phase A                  IN           EMT
 nup b          Insertion index (upper arm), phase B                  IN           EMT
 nup c          Insertion index (upper arm), phase C                  IN           EMT
<!-- p.100 -->

 mdc a          Insertion index, DC-bias, phase A                    IN            EMT
 mdc b          Insertion index, DC-bias, phase B                    IN            EMT
 mdc c          Insertion index, DC-bias, phase C                    IN            EMT
 Iup a          Upper arm current, phase A                      kA   OUT           EMT
 Iup b          Upper arm current, phase B                      kA   OUT           EMT
 Iup c          Upper arm current, phase C                      kA   OUT           EMT
 Ilow a         Lower arm current, phase A                      kA   OUT           EMT
 Ilow b         Lower arm current, phase B                      kA   OUT           EMT
 Ilow c         Lower arm current, phase C                      kA   OUT           EMT
 Uuparm A       Upper arm submodules voltage, phase A           kV   OUT           EMT
 Uuparm B       Upper arm submodules voltage, phase B           kV   OUT           EMT
 Uuparm C       Upper arm submodules voltage, phase C           kV   OUT           EMT
 Ulowarm A      Lower arm submodules voltage, phase A           kV   OUT           EMT
 Ulowarm B      Lower arm submodules voltage, phase B           kV   OUT           EMT
 Ulowarm C      Lower arm submodules voltage, phase C           kV   OUT           EMT
 Uupcap A       Upper arm capacitor voltage, phase A            kV   OUT           EMT
 Uupcap B       Upper arm capacitor voltage, phase B            kV   OUT           EMT
 Uupcap C       Upper arm capacitor voltage, phase C            kV   OUT           EMT
 Ulowcap A      Lower arm capacitor voltage, phase A            kV   OUT           EMT
 Ulowcap B      Lower arm capacitor voltage, phase B            kV   OUT           EMT
 Ulowcap C      Lower arm capacitor voltage, phase C            kV   OUT           EMT
 gate           Gate signals (array, only Detailed equivalent        IN            EMT
                circuit)
 Ucap           Submodule capacitor voltages (array, only       kV   OUT           EMT
                Detailed equivalent circuit)
<!-- p.101 -->

## F Signals Definitions, Independent AC and DC voltage/current source model

## References

     Table F.1: I/O Signals of the Independent AC and DC voltage/current source model

    Name       Description                                   Unit   Type      Model
    u in       Positive Sequence Voltage Input                      IN        RMS, EMT
    f0         Input frequency                                      IN        RMS, EMT
    F0Hz       Input frequency (in Hz)                       Hz     IN        RMS, EMT
    dphiu      Voltage angle (input)                         rad    IN        RMS, EMT
    phiu       Voltage angle                                 rad    STATE     RMS, EMT
    fref       Reference frequency                           p.u.   IN        RMS
    xspeed     Voltage frequency (output)                    p.u.   OUT       RMS
    iDC        DC-current, terminal DC+                      p.u.   OUT       RMS, EMT
    uDC        DC-voltage                                    p.u.   OUT       RMS, EMT
    iAC r      AC-current, real part                         p.u.   OUT       RMS, EMT
    iAC i      AC-current, imag. part                        p.u.   OUT       RMS, EMT
    id         AC-current, d-Axis                            p.u.   OUT       RMS, EMT
    iq         AC-current, q-Axis                            p.u.   OUT       RMS, EMT
    uAC r      AC-voltage, real part                         p.u.   OUT       RMS, EMT
    uAC i      AC-voltage, imag. part                        p.u.   OUT       RMS, EMT
    u1r in     Positive Sequence Voltage Input, Real Part    p.u.   IN        RMS
    u1i in     Positive Sequence Voltage Input, Imaginary    p.u.   IN        RMS
               Part
    u2r in     Negative Sequence Voltage Input, Real Part    p.u.   IN        RMS
    u2i in     Negative Sequence Voltage Input, Imaginary    p.u.   IN        RMS
               Part
    u1d in     Positive Sequence Voltage Input, d-axis       p.u.   IN        RMS
    u1q in     Positive Sequence Voltage Input, q-axis       p.u.   IN        RMS
    u0r in     Zero Sequence Voltage Input, Real Part        p.u.   IN        RMS
    u0i in     Zero Sequence Voltage Input, Imaginary Part   p.u.   IN        RMS
    ur in      Voltage Input, Real Part                      p.u.   IN        EMT
    ui in      Voltage Input, Imaginary Part                 p.u.   IN        EMT
    ud in      Voltage Input, d-axis                         p.u.   IN        EMT
    uq in      Voltage Input, q-axis                         p.u.   IN        EMT
    u0 in      Voltage Input, Zero sequence component        p.u.   IN        EMT
    id ref     Current reference, d-axis                     p.u.   IN        RMS, EMT
    iq ref     Current reference, q-axis                     p.u.   IN        RMS, EMT
    i2d ref    Negative sequence current reference, d-axis   p.u.   IN        RMS
    i2q ref    Negative sequence current reference, q-axis   p.u.   IN        RMS
    uDC in     DC Voltage Input                              p.u.   IN        RMS, EMT
    iDC in     DC Current Input                              p.u.   IN        RMS, EMT
    cosref     cos of reference angle                               IN        RMS, EMT
    sinref     sin of reference angle                               IN        RMS, EMT
