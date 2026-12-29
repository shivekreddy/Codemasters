# PowerFactory 2025 Technical Reference: Battery (ElmBattery, ElmBatterybi)

Source: `TechRef_Battery.pdf`, DIgSILENT PowerFactory 2025, 13 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Battery (p.4)
  - 2.1 Load Flow Analysis (p.4)
    - 2.1.1 Model Equations (p.4)
    - 2.1.2 Slack Assignment (p.5)
    - 2.1.3 Calculation Parameters (p.5)
    - 2.1.4 QDSL Interface (p.5)
  - 2.2 Short Circuit Analysis (p.5)
    - 2.2.1 DC Short Circuit (p.6)
  - 2.3 Time Domain Simulation (p.8)
    - 2.3.1 Calculation Parameters (p.9)
    - 2.3.2 Signals (p.9)
  - 2.4 Harmonics/Power Quality (p.9)
  - 2.5 Optimal Power Flow (p.9)
- 3 Battery with Two Terminals (p.10)
  - 3.1 Load Flow Analysis (p.10)
    - 3.1.1 Model Equations (p.10)
  - 3.2 Short Circuit Analysis (p.10)
  - 3.3 Time Domain Simulation (p.10)
  - 3.4 Harmonics/Power Quality (p.11)
  - 3.5 Optimal Power Flow (p.11)

---
<!-- p.4 -->

## 1 General Description

This document describes the models of the DC Battery ElmBattery and the DC Battery with two
terminals ElmBatterybi.

These elements are based on the model of a DC voltage source element (ElmDcu). The Battery
element can be connected to DC terminals only (Phase technology: DC).

## 2 Battery

Figure 2.1 depicts the equivalent circuit of the model composed of an ideal DC voltage source
and an output impedance.

                                               Ri           Li       IDC

                       Ui
                             =
                                                                           UDC

                                     Figure 2.1: DIgSILENT Battery Model

### 2.1 Load Flow Analysis

In Load Flow Analysis the Battery element supports AC balanced and unbalanced calculations.
The model is not considered for DC Load Flow calculations.

#### 2.1.1 Model Equations

For AC balanced and unbalanced Load Flow Analysis the internal inductance Li of the battery
model is ignored, therefore only the internal resistance Ri is considered. The internal voltage is
kept constant as described in the equations below:

                                              Ui = Unom · uset                                 (1)
                                            UDC = Ui − IDC · Ri                                (2)

where:

    • Ui is the internal voltage in kV;
    • Unom is the nominal voltage of the battery in kV;
<!-- p.5 -->

    • uset is the voltage setpoint in p.u.;
    • Ri is the internal resistance in Ω;
    • IDC is the DC current in kA;
    • UDC is the DC voltage in kV.

#### 2.1.2 Slack Assignment

The priority for the automatic slack assignment algorithm is dependent on the nominal voltage
and the corresponding voltage setpoint if uset > 0.7 p.u.:

                                        P rio = 1015 · Unom · uset

else
                                       P rio = 0.001 · Unom · uset

For the battery model with two terminals the following priority is always used:

                                        P rio = 1015 · Unom · uset

#### 2.1.3 Calculation Parameters

The following calculation parameters are available for Load Flow Analysis:

                        Table 2.1: Calculation parameters (Load Flow Analysis)

               Variable              Unit        Description               Symbol
               U nom                 kV          Nominal Voltage           Unom
               uset                  p.u.        Voltage Setpoint          uset
               ri                    p.u.        Internal Resistance       ri
               iRef Element                      Reference Element

where ri in p.u. is defined as shown below:
                                                           1
                                              ri = Ri ·
                                                          U n2
and U n is the rated voltage in kV of the corresponding connected terminal.

The parameter iRef Element is set to 1 if the battery is marked as “Slack” for the DC system.

#### 2.1.4 QDSL Interface

The following input signals are available to control the battery via QDSL model:

    • uset is the voltage setpoint in p.u.

### 2.2 Short Circuit Analysis

The battery model is considered only for DC short-circuit calculation.
<!-- p.6 -->

#### 2.2.1 DC Short Circuit

The DC short-circuit calculation considers the battery as a DC source which contributes to the
total fault current. From the aspects of the international standards it is being described in the
IEC 61660 and in the ANSI/IEEE 946.

For the DC short-circuit calculation the nominal voltage can be entered in an alternative manner:
                                     Unom = cellnum · cellvol
The internal resistance is defined as below:
                                       Ri = cellnum · cellres
The internal inductance is defined as below:
                                        Li = cellnum · cellind

where:

    • cellnum is the number of cells;
    • cellvol is the cell nominal voltage in kV;
    • cellres is the resistance per cell in Ω;
    • cellind is the inductance per cell in mH;

The operational voltage depends on the DC short-circuit standard chosen. EB is set to:

    • for IEC 61660 method to EB = fB · Unom
    • for ANSI 946\IEEE method to EB = Unom

IEC 61660
  The quasi steady-state short-circuit current is calculated using equation (3) and is usually
taken as the current one second after the fault has occurred.
                                               0.95 · EB
                                   IkB =                                                  (3)
                                           RBBr + 0.1 · RB
The peak short-circuit current is calculated as in equation (4).

                                                     EB
                                            ipB =                                             (4)
                                                    RBBr

The time to peak tpB and the rise-time constant τ1B depend on the 1δ and are shown on the
Figurefig:fig10.

                                           1        2
                                             = RBBr                                           (5)
                                           δ   L     + T1
                                                   BBr     B

Figure 2.2 shows the time constants as provided in the Figure 10. of the IEC 61660:1997
standard.

The battery time constant is taken as fixed TB = 30 ms. The decay-time constant is τ2B = 100
ms.
<!-- p.7 -->

                        Figure 2.2: Time to peak tpB and rise-time constant τ2B

ANSI/IEEE 946
  If the internal resistance is set to 0, then a default value is calculated as shown in equation
(6).

                                                     EB
                                           RB =                                               (6)
                                                  100 · I8hrs

The maximum short-circuit current and the quasi steady-state current are described in equation
(7).

                                                         EB
                                          IkB = ipB =                                         (7)
                                                        RBBr

The initial rate of rise of the short-circuit current is described in equation (8).

                                                     EB
                                             RR =                                             (8)
                                                    LBBr

The battery time constant is calculated based on equation (9).

                                                    LBBr
                                             TB =                                             (9)
                                                    RBBr

Calculation Parameters
  The following calculation parameters are available:
<!-- p.8 -->

                          Table 2.2: Calculation parameters (DC Short Circuit)

         Variable           Unit             Description
         Unom               kV               Operational System Voltage
         EB                 kV               Operational Battery Voltage
         RB                 Ω                Battery Resistance
         LB                 mH               Battery Inductance
         RBBr               Ω                Branch Resistance (up to the fault location)
         LBBr               mH               Branch Inductance (up to the fault location)
         δ                  1/s              Decay coefficient (for IEC 61660)
         TB                 s                Battery time-constant
         tpB                ms               Time to peak (for IEC 61660)
         τ1B                ms               Rise-time constant (for IEC 61660)
         τ2B                ms               Decay-time constant (for IEC 61660)
         fB                                  Battery voltage coefficient (for IEC 61660)
         ipB                kA               Peak short-circuit current
         IkB                kA               Quasi steady-state short-circuit current
         RR                 kA/s             Rate of rise (for ANSI/IEEE)

RBBr is the internal battery resistance added to the resistance of the line to the fault location.

                                               RBBr = RB + RBr                                 (10)

LBBr is the internal battery inductance added to the inductance of the line to the fault location.

                                               LBBr = LB + LBr                                 (11)

### 2.3 Time Domain Simulation

The response of the model is given by the following differential equation:

                                       Ui = Unom · uset
                                                                         dIDC                  (12)
                                     UDC = Ui + IDC · Ri + Li · 1000 ·
                                                                          dt
where:

    • Ui is the internal voltage in kV;

    • Unom is the nominal voltage of the battery in kV;
    • uset is the voltage setpoint input signal in p.u.;
    • Ri is the internal resistance in Ω;

    • Li is the internal inductance in mH;
    • IDC is the DC current in kA;
    • dIDC /dt is the derivative of the DC current in kA/s;
    • UDC is the DC voltage in kV.

For dynamic studies it is possible to externally control the desired voltage on the DC terminal by
using the uset input signal.
<!-- p.9 -->

#### 2.3.1 Calculation Parameters

The following calculation parameters are available:

                                     Table 2.3: Calculation parameters

                       Parameter            Unit          Description
                       U nom                kV            Nominal Voltage
                       ri                   p.u.          Internal Resistance
                       li                   p.u.          Internal Inductance

where ri and li in p.u. are defined as follows:
                                                          1
                                             ri = Ri ·
                                                         U n2
                                                     Li   1
                                             li =       ·
                                                    1000 U n2

and U n represents the rated voltage in kV of the corresponding connected terminal.

#### 2.3.2 Signals

The following signals are available:

                                      Table 2.4: ElmBattery Signals

                            Parameter      Unit     IN/OUT      Description
                            uset           p.u.        IN       Voltage Setpoint

### 2.4 Harmonics/Power Quality

The Battery element is ignored for harmonic load flow and frequency sweep calculations.

### 2.5 Optimal Power Flow

The model equations described in Section 2.1 apply for Optimal Power Flow.
<!-- p.10 -->

## 3 Battery with Two Terminals

Figure 3.1 depicts the equivalent circuit of the model with two terminals, composed of an ideal
DC voltage source and an output impedance.

                                          Ri             Li       IT(+)
                                                                          T(+)

                        IDC

                       Ui
                              =                                            UDC

                                                                          T(-)
                                                                  IT(-)
                       Figure 3.1: DIgSILENT Battery Model with Two Terminals

### 3.1 Load Flow Analysis

In Load-Flow Analysis the Battery with two terminals element supports AC balanced and unbal-
anced calculations. The model is not considered for DC Load Flow calculations.

#### 3.1.1 Model Equations

The models described in section 2.1 are also valid for the two-terminal model. The only differ-
ence is the calculation of the dc voltage and current, which are considered as follows:

                                       UDC = UT (+) − UT (−)                              (13)
                                        IDC = IT (+) + IT (−)                             (14)

### 3.2 Short Circuit Analysis

The battery with two terminals is ignored for the short circuit calculation.

### 3.3 Time Domain Simulation

The models described in section 2.3 are also valid for the two-terminal model.

The DC voltage (UDC ) is:
                                       UDC = UT (+) − UT (−)
<!-- p.11 -->

and the following additional equation is fulfilled:

                                        IDC = IT (+) + IT (−)

### 3.4 Harmonics/Power Quality

The battery with two terminals is ignored for the harmonics calculation.

### 3.5 Optimal Power Flow

The models described in Section 2.5 are also valid for the two-terminal model.
