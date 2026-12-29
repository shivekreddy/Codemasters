# PowerFactory 2025 Technical Reference: DC Valve (ElmValve)

Source: `TechRef_DCvalve.pdf`, DIgSILENT PowerFactory 2025, 13 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow Analysis (p.5)
  - 2.1 Model Equations (p.5)
  - 2.2 State change control (p.5)
  - 2.3 Losses (p.6)
- 3 Short Circuit Calculation (p.7)
- 4 Time domain simulation (p.8)
  - 4.1 State change control (p.8)
    - 4.1.1 Diode (not controllable) (p.9)
    - 4.1.2 Thyristor (semi-controllable) (p.9)
    - 4.1.3 GTO, IGCT, IGBT (fully controllable) (p.9)
  - 4.2 Inputs/State Variables of the Dynamic Model (p.10)
- Harmonics/Power Quality (p.10)

---
<!-- p.4 -->

## 1 General Description

The DC Valve element can be used in PowerFactory for modelling different semiconductor
devices. The element can be connected to DC terminals only. To an AC terminal it can be
connected through the AC/DC connector element ElmConnectacdc.

Depending on the selected valve type, several different devices can be modelled as presented
in Table 1.1 and shown in Figure 1.1.

                                    Table 1.1: DC Valve models

        Controllability                    Device
        Not controllable                   Diode
        Semi-controllable (turn-on)        Thyristor
        Fully controllable (turn-on/off)   Gate Turn-Off thyristor (GTO),
                                           Integrated Gate-Commutated Thyristor (IGCT),
                                           Isolated Gate Bipolar Transistor (IGBT), ...

                 Figure 1.1: Symbol representation of the semiconductor devices

The antiparallel diode option is available for the turn-on and for the turn-on/off devices as shown
for a thyristor and an IGBT in Figure 1.2.

    Figure 1.2: Symbol representation of the semiconductor devices with antiparallel diode

The models used in the different calculation functions are described in the following chapters.

The same load flow model is used in the balanced and in the unbalanced load flow calculation.
The same dynamic model is used for the balanced/unbalanced RMS and EMT simulations.
<!-- p.5 -->

## 2 Load Flow Analysis

In Load Flow Analysis the DC Valve element supports AC balanced and unbalanced calcula-
tions. The model is not considered for DC Load Flow calculations.

For the load flow analysis the model corresponds to the equivalent circuit shown in 2.1.

                                   Figure 2.1: Load flow model

### 2.1 Model Equations

If the device is blocked, the current flows through the conductance and the following equation is
valid:

                                    (Udc1 − Udc2 ) · Gof f = Idc                              (1)

and if the device is not blocked, the current flows through the resistance:

                       Udc1 − Udc2 − uthres · (1 − Ron · Gof f ) = Idc · Ron                  (2)

where:

    • Udc1 , Udc2 are the terminal DC voltages of the element in kV;

    • Idc is the DC current flowing through the element in kA;
    • Gof f is the internal conductance in S;
    • Ron is the internal resistance in Ω;
    • uthres is the forward voltage in kV.

### 2.2 State change control

During the Load Flow calculation, the initial state of the diode can change automatically if the
current gets negative or if the voltage difference gets higher then the voltage threshold (Figure
2.2). The switching to On state of the controllable devices depends also on the f ired input
parameter of the device (Figure 2.3).
<!-- p.6 -->

                  Figure 2.2: Load Flow state change of diode (not controllable)

      Figure 2.3: Load Flow state change of semi-controllable and fully controllable devices

### 2.3 Losses

The total losses for the element in MW and Mvar are obtained as:
                                      P loss = Pbus1 + Pbus2
                                                                                               (3)
                                      Qloss = 0

where Pbus1 and Pbus2 are calculation parameters available for the element.

The load losses are calculated as the difference between the total losses and the no-load losses:
                              P lossld = P loss − P lossnld = P loss
                                                                                               (4)
                              Qlossld = 0

where the no-load losses are P lossnld = 0.
<!-- p.7 -->

## 3 Short Circuit Calculation

When calculating maximum DC short-circuit current, the DC Valve is neglected (it has no resis-
tance).

When calculating the minimum DC short-circuit current, the DC Valve is taken into account
having a resistance Ron .
<!-- p.8 -->

## 4 Time domain simulation

As shown in Figure 4.1 the model for the time domain simulation is extended by a parallel
snubber circuit consisting of a capacitance and conductance. The same model is valid for RMS
and EMT simulations.

                          Figure 4.1: RMS and EMT simulation model

If the device is blocked, the current flows through the conductances and the following equation
is valid:

                       (Udc1 − Udc2 ) · Gof f + (Udc1 − Udc2 − Uc ) · Gp = Idc                   (5)

and if the device is not blocked, Gof f is replaced with 1/Ron and equation is multiplied with Ron
to evade division with zero:

      (Udc1 − Udc2 − uthres · (1 − Ron · Gof f )) + (Udc1 − Udc2 − Uc ) · Gp · Ron = Idc · Ron   (6)

The following equation needs to be satisfied for the capacitor voltage:
                                                                  dUc
                                (Udc1 − Udc2 − Uc ) · Gp = Cp ·                                  (7)
                                                                   dt

    • Udc1 , Udc2 are the terminal DC voltages of the element in kV;
    • Uc is the DC voltages of the parallel capacitance kV;
    • Idc is the DC current flowing through the element in kA;
    • Gof f is the internal conductance in S;
    • Ron is the internal resistance in Ω;
    • Gp is the internal parallel conductance of the snubber circuit in S;
    • Cp is the internal parallel capacitance of the snubber circuit in F;
    • uthres is the forward voltage in kV.

### 4.1 State change control

The state change logic differs for the not controllable, semi-controllable and fully controllable
devices.

The semi-controllable and fully controllable devices are controlled by the external input signal
gate.
<!-- p.9 -->

#### 4.1.1 Diode (not controllable)

If the diode is conducting or not depends on the conditions presented in Figure 4.2.

                       Figure 4.2: State change of diode (not controllable)

#### 4.1.2 Thyristor (semi-controllable)

The switching to on state of the thyristors depends also on the gate input signal of the device as
shown in Figure 4.3.

                      Figure 4.3: State change of thyristor(semi-controllable)

#### 4.1.3 GTO, IGCT, IGBT (fully controllable)

The switching to on and off state of the fully controllable devices depends also on the gate input
signal of the device as shown in Figure 4.4.

                      Figure 4.4: State change of thyristor(semi-controllable)
<!-- p.10 -->

### 4.2 Inputs/State Variables of the Dynamic Model

## Harmonics/Power Quality

                      Table 4.1: Input Definition of the RMS and EMT Models

             Input Signal    Symbol     Description                              Unit
             gate                       Gate signal for controlling the device

                Table 4.2: State Variables Definition of the RMS and EMT Models

                       Parameter    Symbol     Description             Unit
                       uC           Uc         Capacitance voltage      V
