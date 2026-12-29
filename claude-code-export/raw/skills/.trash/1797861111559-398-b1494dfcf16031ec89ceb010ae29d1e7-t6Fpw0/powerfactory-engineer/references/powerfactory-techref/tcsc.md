# PowerFactory 2025 Technical Reference: Thyristor-Controlled Series Compensation (ElmTcsc)

Source: `TechRef_TCSC.pdf`, DIgSILENT PowerFactory 2025, 15 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Basic Data (p.4)
- 3 Load Flow Analysis (p.4)
  - 3.1 Power control (p.5)
  - 3.2 Limits (p.5)
  - 3.3 Quasi-Dynamic Simulation (p.6)
  - 3.4 Calculation Quantities (p.7)
  - 3.5 DC Load Flow (linear) (p.8)
- 4 Short-Circuit Analysis (p.9)
  - 4.1 VDE/IEC Short-Circuit (p.9)
  - 4.2 Complete Short-Circuit (p.9)
  - 4.3 ANSI Short-Circuit (p.10)
- 5 RMS-Simulation (p.11)
- 6 EMT Simulation (p.11)
  - 6.0.1 With Metal Oxide Varistor Protection (p.12)
    - 6.0.2 Bypass Breaker (p.12)
- Signals Definitions (p.12)

---
<!-- p.4 -->

## 1 General Description

PowerFactory provides an AC thyristor-controlled series compensation (TCSC) model.

## 2 Basic Data

Figure 2.1 shows the basic scheme of the TCSC.

                                        Figure 2.1: Basic Scheme

If the option Bypassed is enabled the corresponding bypass switch is closed and the series
capacitor is isolated by opening the corresponding separators.

## 3 Load Flow Analysis

Typically, in load flow calculations, the controlled operation of a TCSC is modelled. The following
operation modes are supported:

    • Active power: see Section 3.1.
    • Reactive power: see Section 3.1.
    • Current magnitude: Controls the magnitude of the current value going through the TCSC.
    • Effective reactance: Controls the effective reactance of the TCSC.
    • Transmission angle: Controls the difference of the voltage angle at both terminals (u:phiu:1
      - u:phiu:2).

For each of these methods, the effective reactance (XT CSC ) in Ω is calculated so that following
equations are satisfied:

                                                            (jXT CSC )
                                           u1 − u2 = i1 ·      2                                (1)
                                                              Unom:1
                                             i1 + i2 = 0                                        (2)
                                      actualvalue = setpoint                                    (3)
<!-- p.5 -->

The values of voltage and current are in p.u. based on 1 MVA and Unom:1 .

From the effective reactance, the firing angle (α) is calculated, such that the equation 4 is
satisfied.

                                           
                  XT CSC (α) = − XC + C1 2(π − α) + sin[2(π − α)]
                                                                                                   (4)
                               − C2 cos2 (π − α) kx tan[kx (π − α)] − tan(π − α)
                                                

Where:

    • Xc is the capacitor reactance
    • Xl is the thyristor-controlled reactance
           r
              Xc
    • kx =
              Xl
                Xc · Xl
    • XLC =
                Xc − Xl
             Xc + XLC
    • C1 =
                 π
               2
             4XLC
    • C2 =
              πXl

### 3.1 Power control

The active or reactive power can be controlled at the local terminal (terminal i or terminal j can
be selected), or at a remote location (remote cubicle or boundary).

When the remote location has been selected, an orientation parameter iOrient has to be speci-
fied. The options are the following:

    • +P, +Q: At these locations, any increase in the measured power will result in more power
      flowing through the TCSC, which in turn will decrease the effective reactance.
    • -P, -Q: At these locations, any increase in the measured power will result in less power
      flowing through the TCSC, which in turn will increase the effective reactance.

The figure 3.1 explains it graphically.

### 3.2 Limits

The limits can be specified as minimum and maximum effective reactance values. The firing
angle is then calculated from the computed effective reactance during the load flow solution,
within a range of 90◦ to 180◦ . If there is at least one pole within this range, then the first firing
angle found will be displayed. If no firing angle value was found, then the displayed value is
zero.

Alternatively, the limits can be given as minimum and maximum firing angles.In this case, the
respective effective reactance limits will be calculated using equation 4. If there is at least one
<!-- p.6 -->

                                    Figure 3.1: Orientation parameter

pole within this range, then the effective reactance limits will not be considered and the first
firing angle found will be displayed. If no firing angle value was found, then the displayed value
is zero.

The number of poles in the specified range are calculated by equation 5.

                                          "         √   #
                                           (2n − 1)ω LC
                            αT CSC = π 1 −                , n = 1,2,3...                       (5)
                                                  2

In addition, the maximum voltage drop/rise can be specified. This parameter modifies the ef-
fective reactance, so that the voltage drop/rise does not exceed the given value. The modified
effective reactance will still respect the maximum/minimum reactance limits.

### 3.3 Quasi-Dynamic Simulation

For the quasi-dynamic simulation, the following input signal is available:

    • XTCSCin, effective reactance in Ω

When this signal is connected, the value is used directly in Equation 1, and disregarding Equa-
tion 3, thus disabling the specified control mode.
<!-- p.7 -->

### 3.4 Calculation Quantities

Loading

The loading of the TCSC is calculated as follows:

                                               max(Ibus1 , Ibus2 )
                                   loading =                       · 100 %
                                                    Inom

    • loading : Loading in %
    • Inom : Nominal current = Ir of the TCSC in kA
    • Ibus1 : Magnitude of the current at terminal i
    • Ibus2 : Magnitude of the current at terminal j

If a thermal ratings object is selected, the nominal current Inom is determined as follows:

    • if the continuous rating is entered in MVA:
         – 3-phase TCSC:
                                                            √
                                         Inom = ContRating/( 3 · Un(bus1) )

      where Un(bus1) is the nominal voltage in kV of the connected terminal i
    • if the continuous rating is entered in kA:

                                               Inom = ContRating

    • if the continuous rating is entered in %:

                                          Inom = ContRating/100 · Ir

Further details regarding thermal ratings object (IntThrating), see Technical Reference of the
Thermal Ratings Definition

For an unbalanced load flow calculation the highest current of all phases is used.

Losses

The losses are calculated as follows:

                       Quantity      Unit           Description              Value
                         P loss      MW             Losses (total)            =0
                         Qloss       Mvar      Reactive-Losses (total)        =0
                       P lossld      MW             Losses (load)             =0
                       Qlossld       Mvar      Reactive-Losses (load)         =0
                       P lossnld     MW           Losses (no load)            =0
                       Qlossnld      Mvar     Reactive-Losses (no load)       =0

                                Table 3.1: Losses Quantities, AC-model
<!-- p.8 -->

Voltage Drop

       Quantity      Unit                   Description               Value
          du         p.u.                  Voltage Drop               = |ubus1 | − |ubus2 |
         dupc         %                    Voltage Drop               = du · 100
        dphiu        deg                Voltage Drop Angle            = ϕu,bus1 − ϕu,bus2
         du1         p.u.       Positive Sequence Voltage Drop        = |u1bus1 | − |u1bus2 |
        du1pc         %         Positive Sequence Voltage Drop        = du1 · 100
        dphiu1       deg      Positive Sequence Voltage Drop Angle    = ϕu1,bus1 − ϕu1,bus2

                            Table 3.2: Voltage Drop Quantities, AC-model

ubus1 and ubus2 are the corresponding terminal voltage in p.u. based on the rated voltage of the
terminal. ϕu,bus1 and ϕu,bus2 the terminal voltage angle in deg. For an unbalanced load flow du,
dupc, dphiu is per phase available, e.g. c : dupc : B.

### 3.5 DC Load Flow (linear)

For the DC load flow, only the following control methods are supported:

    • Active power: see Section 3.1.
    • Effective reactance: Controls the effective reactance of the TCSC.

For each of these methods, the effective reactance (XT CSC ) in Ω, is calculated so that the
followings equations are satisfied:

                                      (ϕbus1 − ϕbus2 )/Xrea = Pbus1                             (6)
                                               Pbus1 + Pbus2 = 0                                (7)

where ϕbus1 is the voltage angle on terminal i, ϕbus2 angle on terminal j.
<!-- p.9 -->

## 4 Short-Circuit Analysis

### 4.1 VDE/IEC Short-Circuit

Thyristor-controlled series compensation models use the effective reactance, calculated using
equation 4 and assuming a firing angle of α = 90°, during VDE/IEC short-circuit calculations.

During R/X ratio calculations, or if the option Bypassed is enabled, the effective reactance is
assumed to be zero.

### 4.2 Complete Short-Circuit

Thyristor-controlled series compensation models use the effective reactance during complete
short-circuit calculations. If Load Flow Initialisation is enabled, the effective reactance resulting
from the load flow calculation is used, otherwise it is calculated using equation 4 and assuming
a firing angle of α = 90°.

During R/X ratio calculations, or if the option Bypassed is enabled, the effective reactance is
assumed to be zero.

The option Consider bypass circuit allows for integrated protective circuits (such as a spark
gap or metal oxide varistor) to be considered automatically during the short-circuit calculation.
Voltage and current thresholds for activating the bypass can be enabled separately or together.
The phase current is compared with the current threshold (e:shcIprot) and the voltage across
the TCSC with the voltage threshold (e:shcVprot).

If at least one threshold is enabled, the short-circuit calculation is carried out as follows:

    1. Calculate the subtransient short-circuit without bypass;
    2. Evaluate current and/or voltage against the thresholds and activate the bypass if neces-
       sary;
    3. If the bypass is activated, the subtransient short-circuit is re-calculated.

The state of the bypass determined for the subtransient calculation is retained for the transient
calculation.

For unbalanced short-circuit calculations, it is sufficient for one phase to exceed the threshold
to trigger the bypass for the whole TCSC.
<!-- p.10 -->

### 4.3 ANSI Short-Circuit

Thyristor-controlled series compensation models use the effective reactance, calculated using
equation 4 and assuming a firing angle of α = 90°, during VDE/IEC short-circuit calculations.

If the short-circuit command setting Bypass Series Capacitor is configured to a value other than
“No Bypassing”, TCSCs will be neglected (i.e. bypassed) for the selected calculations.

Depending on the calculation method used for the X/R calculation, the following applies:

Separate R and X TCSCs are always neglected (i.e. bypassed);

Complex TCSCs are considered according to the selection made for Bypass Series Capacitor.
<!-- p.11 -->

## 5 RMS-Simulation

Two input signals are available:

    • gatea, firing angle in deg
    • XTCSC, effective reactance in Ω

The signal gatea has priority over XTCSC. When the gatea is used, the effective reactance is
calculated using 4 and then using equations 1 and 2.

## 6 EMT Simulation

The EMT model is described by the following equations and the Figure 6.1.

Two input signals are available:

    • gatea, firing angle in deg

    • XTCSC, effective reactance in Ω

The signal gatea has priority over XTCSC. When the XTCSC is used, the firing angle is calcu-
lated using 4 and then using the following equations:

                                                  duC:A
                                      iC A = c ·                                         (8)
                                                dt
                                                0       if thyristor off
                                     diL A 
                                             =                                           (9)
                                       dt       uC:A if thyristor on
                                               
                                                    l
                                        i1:A = iC A + iL A                              (10)
                                 i1:A + i2:A = 0                                        (11)

The equations are the same for phases B and C.
The values of voltage and current are in p.u. based on 1 MVA and U1:A .

In addition the following currents and voltage are available in kA or kV:

    • U cap : A,U cap : B and U cap : C: Capacitor voltage in kV
    • Icap : A,Icap : B and Icap : C”: Current through Capacitor in kA
    • Itcr : A,Itcr : B and Itcr : C,: TCR Current in kA

    • Imov : A,Imov : B and Imov : C,: MOV Current in kA
    • Ibybrk : A,Ibybrk : B and Ibybrk : C,: Bypass Breaker Current in kA
    • U bybrk : A,U bybrk : B and U bybrk : C,: Bypass Breaker Voltage in kV
<!-- p.12 -->

                                          Figure 6.1: EMT Model

### 6.0.1 With Metal Oxide Varistor Protection

When the option Metal Oxide Varistor is selected, a non linear resistance can be defined which
represents the protection of the TCSC by the MOV. The non linear resistance is entered by a
voltage-current characteristic table. The entire characteristic is then approximated using cubic
splines or alternative with a piecewise linear interpolation.

The model equations of the TCSC with MOV protection are:
                                           iM OV (t) = f (u12 (t))                          (12)
The dissipated MOV energy is calculated as follows:
                                     PM OV (t) = iM OV (t) · uM OV (t)                      (13)
                                                     Z t
                                     EM OV (t) =               PM OV (τ )dτ                 (14)
                                                      tstart

#### 6.0.2 Bypass Breaker

## Signals Definitions

The TCSC model for EMT simulations allows the definition of a protection bypass breaker, via
the selection of the Bypass Breaker option. Once this option is selected, the resistance,reactance
and the parallel conductance of the damping circuit can be defined. The bypass breaker model
with optional parallel MOV surge arrester is shown in Figure 6.1.

External Tripping

When the option Built-In Tripping Unit is deactivated, the bypass breaker can be triggered via
the use of input signals byBrk A, byBrk B and byBrk C (defined in Table A.1) using either a pa-
rameter event (EvtParam) defined for the EMT simulation, or via an external DSL controller. The
surge arrester is described in detail in the PowerFactory Surge Arrester Technical Reference
document.
<!-- p.13 -->

Built-In Tripping Unit

By activating the option Built-In Tripping Unit, it is possible to specify when to trigger the bypass
breaker, according to any of the following thresholds:

    • Trip when Current value is above the specified value in kA

    • Trip when Voltage value is above the specified value in kV. Available only for option Metal
      Oxide Varistor deactivated.
    • Trip when Energy value is above the specified value in MW. Available only for option Metal
      Oxide Varistor selected.

    • Trip when Power value is above the specified value in MW. Available only for option Metal
      Oxide Varistor selected.

Concurrent Tripping

The triggering of the models can be done concurrently by the built-in tripping conditions as well
as by using the external signals.
