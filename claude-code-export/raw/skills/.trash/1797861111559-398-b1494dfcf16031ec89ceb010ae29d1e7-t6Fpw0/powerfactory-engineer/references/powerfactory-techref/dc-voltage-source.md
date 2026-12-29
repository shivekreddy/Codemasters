# PowerFactory 2025 Technical Reference: DC Voltage Source (ElmDcu, ElmDcubi)

Source: `TechRef_DC_VoltageSource.pdf`, DIgSILENT PowerFactory 2025, 11 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 DC Voltage Source (p.4)
  - 2.1 Load Flow Analysis (p.4)
    - 2.1.1 Model Equations (p.4)
    - 2.1.2 Slack Assignment (p.5)
    - 2.1.3 QDSL Interface (p.5)
  - 2.2 Short Circuit Calculation (p.5)
  - 2.3 Time Domain Simulation (p.6)
    - 2.3.1 Inputs to the Dynamic Model (p.6)
  - 2.4 Harmonics/Power Quality (p.6)
- 3 DC Voltage Source with Two Terminals (p.7)
  - 3.1 Load Flow Analysis (p.7)
    - 3.1.1 Model Equations (p.7)
  - 3.2 Short Circuit Calculation (p.8)
  - 3.3 Time Domain Simulation (p.8)
    - 3.3.1 Inputs to the Dynamic Model (p.8)
  - Harmonics/Power Quality (p.8)

---
<!-- p.4 -->

## 1 General Description

The DC Voltage Source element is the model of a DC voltage source. The element can be
connected to DC terminals only (Phase technology: DC). It is available both as a single-port
and two-ports element.

The models used in the different calculation functions are described in the following chapters.
The same load flow model is used in the balanced and in the unbalanced load flow calculation.
Furthermore, the same dynamic model is used for the balanced/unbalanced RMS and EMT
simulations.

## 2 DC Voltage Source

### 2.1 Load Flow Analysis

In Load Flow Analysis the DC Voltage Source element supports AC balanced and unbalanced
calculations. The model is not considered for DC Load Flow calculations.

For the load flow analysis the model corresponds to the equivalent circuit shown in 2.1. When
the internal resistance Ri is set to zero, the DC voltage source imposes a constant DC voltage
on the connected terminal and behaves as an ideal DC voltage source.

                         Figure 2.1: Load Flow DC Voltage Source Model

#### 2.1.1 Model Equations

The resulting voltage of the DC voltage source is given by the following equation:
                                            Ui = uset · U nom
                                                                                            (1)
                                         Udc = Ui + Idc · Ri
where:

    • Udc is the resulting DC voltage on the connected terminal in kV;
    • uset is the voltage setpoint in p.u.;
    • U nom is the nominal DC voltage of the element in kV;
    • Idc is the DC current flowing through the element in kA;
    • Ri is the internal resistance in Ω.
<!-- p.5 -->

#### 2.1.2 Slack Assignment

The priority for the automatic slack assignment algorithm is dependent on the nominal voltage
and the corresponding voltage setpoint if uset > 0.7 p.u.:

                                       P rio = 1015 · Unom · uset

else if uset ≥ 1e−6 p.u.
                                       P rio = 0.001 · Unom · uset
else, when used as grounding element the voltage source is not used as slack.

For the DC voltage source with two terminals the following priority is always used:

                                       P rio = 1015 · Unom · uset

#### 2.1.3 QDSL Interface

The following input signals are available to control the voltage source via QDSL model:

    • uset is the voltage setpoint in p.u.

### 2.2 Short Circuit Calculation

There is no DC current contribution from the DC voltage source model to DC fault. The DC
voltage source is therefore ignored in the short-circuit calculation in all short-circuit methods.
<!-- p.6 -->

### 2.3 Time Domain Simulation

As shown in Figure 2.2 the model of the DC voltage source is extended by a series inductance
for the time domain simulations.

                       Figure 2.2: RMS and EMT DC Voltage Source Model

Hence the response of the model is given by the following differential equation:

                                  Ui = uset · U nom
                                                                    dIdc                       (2)
                                Udc = Ui + Idc · Ri + Li · 1000 ·
                                                                     dt

where:

    • Udc is the resulting DC voltage on the connected terminal in kV;

    • uset is the voltage setpoint input signal in p.u.;
    • U nom is the nominal DC voltage of the element in kV;
    • Idc is the DC current flowing through the element in kA;
    • Ri is the internal resistance in Ω.

    • Li is the internal inductance in mH.

For dynamic studies it is possible to externally control the desired voltage on the DC terminal by
using the uset input signal.

#### 2.3.1 Inputs to the Dynamic Model

                      Table 2.1: Input Definition of the RMS and EMT Models

                      Input Signal     Symbol     Description              Unit
                      uset                        DC voltage setpoint      p.u.

### 2.4 Harmonics/Power Quality

The DC Voltage Source element is ignored for harmonic load flow and frequency sweep calcu-
lations.
<!-- p.7 -->

## 3 DC Voltage Source with Two Terminals

### 3.1 Load Flow Analysis

In Load Flow Analysis the DC Voltage Source with Two Terminals element supports AC bal-
anced and unbalanced calculations. The model is not considered for DC Load Flow calcula-
tions.

The equivalent circuit of the DC voltage source with two terminals is shown in 3.1. The difference
to the model with one terminal is that the DC voltage (Udc ) is actually the DC voltage difference
between the two DC terminals Udc = ∆Udc = Udc,bus1 − Udc,bus2 .

              Figure 3.1: Load Flow DC Voltage Source with Two Terminals Model

#### 3.1.1 Model Equations

The resulting voltage of the DC voltage source is given by the following equation:

                                                 Ui = uset · U nom
                                              ∆Udc = Ui + Idc,bus1 · Ri                        (3)
                                Idc,bus1 + Idc,bus2 = 0

where:

    • ∆Udc is the DC voltage difference between the two DC terminals (∆Udc = Udc,bus1 −
      Udc,bus2 ) in kV;
    • uset is the voltage setpoint in p.u.;

    • U nom is the nominal DC voltage of the element in kV;
    • Idc,bus1 is the DC current at terminal bus1 flowing through the element in kA;
    • Idc,bus2 is the DC current at terminal bus2 flowing through the element in kA;
    • Ri is the internal resistance in Ω.
<!-- p.8 -->

### 3.2 Short Circuit Calculation

The DC Voltage Source with Two Terminals is ignored for the short circuit calculation.

### 3.3 Time Domain Simulation

As shown in Figure 3.2 the model of the DC voltage source with Two Terminals is extended
by a series inductance for the time domain simulations. The difference to the model with one
terminal is that the (Udc ) is actually the DC voltage difference between the two DC terminals
Udc = ∆Udc = Udc,bus1 − Udc,bus2 .

            Figure 3.2: RMS and EMT DC Voltage Source with Two Terminals Model

Hence the response of the model is given by the following differential equation:
                                       Ui = uset · U nom
                                                                           dIdc,bus1
                                 ∆Udc = Ui + Idc,bus1 · Ri + Li · 1000 ·                       (4)
                                                                              dt
                    Idc,bus1 + Idc,bus2 = 0
where:

    • ∆Udc is the DC voltage difference between the two DC terminals ( ∆Udc = Udc,bus1 −
      Udc,bus2 ) in kV;
    • uset is the voltage setpoint input signal in p.u.;
    • U nom is the nominal DC voltage of the element in kV;
    • Idc,bus1 is the DC current at terminal bus1 flowing through the element in kA;
    • Idc,bus2 is the DC current at terminal bus2 flowing through the element in kA;
    • Ri is the internal resistance in Ω.
    • Li is the internal inductance in mH.

For dynamic studies it is possible to externally control the desired voltage on the DC terminal by
using the uset input signal.

#### 3.3.1 Inputs to the Dynamic Model

### Harmonics/Power Quality

                      Table 3.1: Input Definition of the RMS and EMT Models

                      Input Signal       Symbol     Description             Unit
                      uset                          DC voltage setpoint     p.u.
