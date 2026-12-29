# PowerFactory 2025 Technical Reference: DC Load (ElmLoddc, ElmLoddcbi, TypLod)

Source: `TechRef_DCLoad.pdf`, DIgSILENT PowerFactory 2025, 12 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- DC Load (p.4)
  - 2.1 Load Flow (p.4)
    - Model Equations (p.4)
    - 2.1.2 Voltage dependency (p.5)
    - 2.1.3 Reference Voltage (p.5)
    - 2.1.4 Load Scaling Factors (p.6)
  - 2.2 Short Circuit Analysis (p.7)
  - 2.3 Harmonics/Power Quality (p.7)
  - 2.4 RMS-Simulation (p.7)
    - 2.4.1 Load Events (p.7)
  - 2.5 EMT-Simulation (p.7)
- 3 DC Load with Two Terminals (p.8)
  - 3.1 Load Flow (p.8)
    - 3.1.1 Model Equations (p.8)
    - 3.1.2 Voltage dependency (p.8)
    - 3.1.3 Load Scaling Factors (p.9)
  - 3.2 Short Circuit Analysis (p.9)
  - 3.3 RMS-Simulation (p.9)
  - 3.4 EMT-Simulation (p.9)
  - 3.5 Harmonics/Power Quality (p.9)

---
<!-- p.4 -->
                               Figure 12: 1-phase, Technology 1PH PH-E load mod

## 1 General Description

## DC Load

This document describes the models of the Load ElmLod with DC Load Type TypLoddc, the DC
Load ElmLoddc, and the DC Load with two terminals ElmLoddcbi.

2       DC Load                1.1.3 DC loads
                             DC-loads
DC loads are always single-phase, as shownare    always
                                              in Figure 2.1. “single-phase”,         as DC
                                                             For load flow analysis, the shown
                                                                                           load in Figure 10
is characterized by the active power flow P. Inductive effects are only considered in transient
simulations.                 the active power flow P. Inductive effects are only conside

                               Figure
                                Figure 2.1:13:   1-phase
                                            1-phase          DC load model diagram
                                                    DC load model

### 2.1 Load Flow

#### Model Equations

In Load-Flow Analysis the DC Load element supports AC balanced and unbalanced calcula-
tions. The model is not considered for DC Load Flow calculations.

2.1.1    Model Equations       General Load Model
For AC balanced and unbalanced Load Flow Analysis the reactive power of the load model is
ignored, therefore only the active power P is considered.

The model is described in the equations below:

                                                    P
                                         IDC =                                        (1)
                                                   UDC
<!-- p.5 -->

#### 2.1.2 Voltage dependency

The voltage dependency of loads in PowerFactory (since v14.0) is modelled using three poly-
nomial terms as shown in (2) and (3), instead of only one polynomial term. In (2) and (3), the
subscript ’0’ indicates the Operating Point values as defined on the Load Flow page of the load
element dialogue.

                         e aP        e bP                    e cP 
                          v             v
              P = P0 aP · v0     + bP · v0     + (1 − aP − bP ) · vv0
                                                                                                                (2)

where
[1 − aP − bP = cP ], and v is the busbar voltage (p.u.).

                                      e aQ                    e bQ                               e cQ !
                                  v                         v                                    v
            Q = Q0     aQ ·                    + bQ ·                    + (1 − aQ − bQ) ·                      (3)
                                  v0                        v0                                   v0

where
[1 − aQ − bQ = cQ], and v is the busbar voltage (p.u.).

By specifying the respective exponents (e aP/e bP/e cP and e aQ/e bQ/e cQ) on the Load
Flow page in the dialogue of the general load type, the load behaviour can be modelled. Table
2.1 shows the values required for the exponents in order to model constant power, constant cur-
rent and constant impedance. The relative proportion of each coefficient can be freely defined
using the coefficients aP, bP, cP and aQ, bQ, cQ.

            Table 2.1: Selection of exponent value for different load model behaviour

                                           Exponent               Constant
                                              0                    power
                                              1                    current
                                              2                  impedance

Note: These factors are only considered if the parameter Consider Voltage Dependency of
     Loads is checked in the Load Flow Calculation command dialogue.

The exponents e aP, e bP, e cP are effectively equivalent to kpu0, kpu1, kpu when considering
the earlier PowerFactory load model which used only one exponent, kpu, which can be ex-
pressed in terms of the variables as kpu=aP*e aP. The same can be said regarding variables
e aQ, e bQ, e cQ and kqu. Equivalence with the earlier PowerFactory single exponent load
model can be obtained by setting aP = bP = 0 and aQ = bQ = 0.

#### 2.1.3 Reference Voltage

The reference voltage v0 in (2) and (3) is the busbar voltage at which P = P0 and Q = Q0 ,
and is therefore referred to as the nominal voltage of the load model. However, in contingency
analysis, v0 may be selected to be the busbar voltage in the base case. When executing a
contingency analysis, this option can be enabled as follows:

    • In the contingency analysis command dialogue: select option Allow different settings on
      the Multiple Time Phases tab; and
<!-- p.6 -->

    • access the Contingency Load Flow on the same page, in order to select Consider Voltage
      Dependency of Loads in the Load Flow Calculation dialogue; and
    • on the Advanced Options page of the Load Flow Calculation dialogue: select the option
      Use Base Case voltage as reference.

#### 2.1.4 Load Scaling Factors

Loads can be scaled individually by setting the Scaling Factor on the Load Flow page in the
load element.

Considering the scaling factor, the load is calculated as follows:

                                                    P = scale · P0                                                    (4)
                                                    Q = scale · Q0                                                    (5)

If the voltage dependency of loads is considered, then ((4)) and ((5)) become:

                                           e aP                    e bP                                e cP !
                                       v                         v                                     v
           P = scale · P0   aP ·                    + bP ·                    + (1 − aP − bP ) ·                      (6)
                                       v0                        v0                                    v0

                                           e aQ                    e bQ                                e cQ !
                                       v                         v                                     v
           Q = scale · Q0   aQ ·                    + bQ ·                    + (1 − aQ − bQ) ·                       (7)
                                       v0                        v0                                    v0

As an alternative to explicitly specifying the scaling factors, loads in radial feeders can be scaled
based on the total inflow into the feeder, as illustrated in Figure 2.2.
        Figure 16: Scaling factor specification

        Figure 17: Diagram indicating load scaling (adjustment) in order to maintain the feeder settings
        Figure 2.2:inLoad
        specified          scalingDefinition
                      the Feeder   to maintain feeder settings specified in the feeder definition

In order for a load in the feeder to be considered by the load scaling process, the option in the
relevant load elements’ dialogues Adjusted by Load Scaling must be enabled. In this case, the
individual load element’s Scaling Factor is not considered and the feeder scaling factor is used
instead.

The feeder load scaling function can be enabled or disabled globally using the corresponding
load flow option Feeder Load Scaling.
<!-- p.7 -->

### 2.2 Short Circuit Analysis

The DC Load element is ignored for short circuit calculation.

### 2.3 Harmonics/Power Quality

The DC Load element is ignored for harmonic load flow and frequency sweep calculations.

### 2.4 RMS-Simulation

The initialization for this model is:

                                                   IDC,ldf
                                          glod =                                               (8)
                                                   UDC,ldf

An the equation for this model is:

                                         UDC · glod = IDC                                      (9)

#### 2.4.1 Load Events

A value pertaining to a load can be changed throughout the course of a RMS simulation via
the use of load events. The user must specify a load element, and also a point in time in the
simulation for the event to occur. The value of the load can then be altered using the load event.
There are different ways to change the power of the selected load/s:

    • Step
      Changes the current value of the power (positive or negative) by the given value (in % of
      the nominal power of the load) at the time of the event;

    • Ramp
      Changes the current value of the power by the given value (in % of the nominal power of
      the load), over the time specified by the Ramp Duration (in seconds). The load ramping
      starts at the time of the event.

In order for a load-ramp event to be simulated, the Allow Load-Ramp Event option in the load
element dialogue on the RMS-Simulation tab must be enabled. If only load-step events are to
be simulated, the Allow Load-Ramp Event option does not need to be enabled. Load events
must be defined using the Load Event object.

### 2.5 EMT-Simulation

For EMT-Simulation the same model is used as in Section 2.4.
<!-- p.8 -->

## 3 DC Load with Two Terminals

Figure 3.1 depicts the equivalent circuit of the model with two terminals.

                                                           T(+)
                               IDC(T+)

                                  P                               UDC

                               IDC(T-)

                                                           T(-)
                           Figure 3.1: DC load model with two terminals

### 3.1 Load Flow

In Load-Flow Analysis the DC Load element supports AC balanced and unbalanced calcula-
tions. The model is not considered for DC Load Flow calculations.

#### 3.1.1 Model Equations

For AC balanced and unbalanced Load Flow Analysis the reactive power of the load model is
ignored, therefore only the active power P is considered.

The model is described in the equations below:

                                                      P
                                             IDC =                                   (10)
                                                     UDC

where:

                                         UDC = UT (+) − UT (−)                       (11)
                                         IDC = IT (+) + IT (−)                       (12)

#### 3.1.2 Voltage dependency

The voltage dependency for this model is as described in Section 2.1.2.
<!-- p.9 -->

#### 3.1.3 Load Scaling Factors

The load scaling factors for this model is as described in Section 2.1.4.

### 3.2 Short Circuit Analysis

The DC load with two terminals is ignored for the short circuit calculation.

### 3.3 RMS-Simulation

The models described in Section 2.4 are also valid for the two terminals model.

Also the load events can be defined for the DC load with two terminals, see Section 2.4.1.

### 3.4 EMT-Simulation

The models described in Section 2.5 are also valid for the two terminals model.

### 3.5 Harmonics/Power Quality

The DC load with two terminals is ignored for the harmonics calculation.
