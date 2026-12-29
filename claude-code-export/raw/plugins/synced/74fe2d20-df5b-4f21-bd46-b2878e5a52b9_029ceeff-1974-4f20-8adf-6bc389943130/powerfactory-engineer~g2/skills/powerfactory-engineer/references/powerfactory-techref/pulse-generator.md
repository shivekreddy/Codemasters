# PowerFactory 2025 Technical Reference: Pulse Generator (ElmPulsegen)

Source: `TechRef_PulseGenerator.pdf`, DIgSILENT PowerFactory 2025, 12 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 EMT simulation (p.5)
  - 2.1 PS-PWM (p.5)
    - 2.1.1 Half-bridge configuration (p.5)
    - 2.1.2 Full-bridge configuration (p.6)
  - 2.2 PD PWM (p.7)
    - 2.2.1 Half-bridge configuration (p.7)
    - 2.2.2 Full-bridge configuration (p.7)
  - 2.3 NLC (p.8)
    - 2.3.1 Half-bridge configuration (p.8)
    - Full-bridge configuration (p.8)
  - Input and output signals (p.8)

---
<!-- p.4 -->

## 1 General Description

The Pulse Generator element in PowerFactory generates pulses for controlled modular multi-
level converters.

The Pulse Generator is a purely EMT model and is described in chapter 2.
<!-- p.5 -->

## 2 EMT simulation

A sinusoidal reference signal is required in order to generate the output pulses.

The ElmPulsegen element in PowerFactory can be configured to run as a sampled system,
updating the gate output signals once in every defined sampling period. For typical MMC appli-
cations this option reduces the required simulation time and is recommended to be used when a
higher number of ElmMmcvalve elements are controlled by it. When the option Precise crossing
time is selected, a natural sampling method is used when generating the pulses.

The blocking of the MMC is implemented in the MMC valve element (ElmMmcvalve). The usage
of the blocking signal in the pulse generator is not obligatory. If used, the simulation performance
during blocking is increased due to the fact that no switching events are executed in this case.
The same block signal needs to be connected to the ElmMmcvalve and ElmPulsegen.

The size of the output signals array depends on the selected number of valves (submodules)
and the valve type selected. For each half-bridge valve there are two signals and for each
full-bridge valve there are four signals.

### 2.1 PS-PWM

The PS-PWM modulation is supported for half-bridge and full-bridge configurations.

#### 2.1.1 Half-bridge configuration

For the phase-shifting PWM in the half-bridge configuration, one carrier signal per sub-module
is internally generated. The carriers are phase-shifted by an angle of 360°/nvalves.

There are two different ways of providing reference signals:

    • Uref - a single input needs to be provided and the same input is used for each sub-module.
    • Individual per valve - an array signal needs to be connected at the input U ref . The size
      of the array signal needs to be equal to the defined Number of valves.

In Figure 2.1 the carriers are shown for a system of four half-bridge submodules with a frequency
of 150Hz, with values from −1 to 1 with starting value of −1 in descending order. In Figure 2.2
the carriers are shown for a system of four half-bridge submodules with a frequency of 150Hz,
with values from 0 to 1 with starting value of 0 in ascending order.

         Figure 2.1: Phase-shifting carriers for a half-bridge system in descending order
<!-- p.6 -->

         Figure 2.2: Phase-shifting carriers for a half-bridge system in ascending order

#### 2.1.2 Full-bridge configuration

For the phase-shifting PWM in the half-bridge configuration, one carrier signal per sub-module
is internally generated. The carriers are phase-shifted by an angle of 180°/nvalves.

There are three different ways of providing reference signals:

    • Uref - a single input needs to be provided. An unipolar switching is used for each sub-
      module where the second reference voltage is automatically created by mirroring the U ref
      input signal.
    • Uref and Urefadd - the switching is based on two input signals U ref and U ref add for each
      sub-module.
    • Individual per valve - an array signal needs to be connected at the input U ref with size
      equal to the defined Number of valves (one signal per sub-module). An unipolar switching
      is used for each sub-modules where the second reference voltage is automatically created
      by mirroring the input signal for the corresponding sub-module.

In Figure 2.3 the carriers are shown for a system of four full-bridge submodules with a frequency
of 150Hz, with values from −1 to 1 with starting value of −1 in descending order.

        Figure 2.3: Phase-shifting carriers for a full-bridge system and unipolar switching

An example where the switching is based on two separate input signals U ref and U ref add is
shown in Figure 2.4.
<!-- p.7 -->

      Figure 2.4: Phase-shifting carriers for a full-bridge system (two separate input signals)

### 2.2 PD PWM

For the phase-disposition PWM one carrier signal is internally generated per sub-module.

The sorting option requires the input of an array signal U cap consisting of the capacitor voltages
values. The transistors are sorted depending on the values of U cap. The input signal Iarm is
also required for the sorting algorithm. For the half-bridge configuration, for positive values of
Iarm, the transistors are sorted in ascending order. Else, for negative values, the transistors
are sorted in descending order. For the full-bridge configuration, the order depends also if the
capacitors need to be inserted positively or negatively.

#### 2.2.1 Half-bridge configuration

In Figure 2.5 the carriers are shown for a system of four half-bridge submodules with a frequency
of 150Hz, with values from 0 to 1.

                  Figure 2.5: Phase disposition carriers for a half-bridge system

#### 2.2.2 Full-bridge configuration

For the full-bridge configuration a unipolar switching can be used where the second reference
voltage is automagically created by mirroring the U ref input signal. In Figure 2.6 the carriers
are shown for a system of four full-bridge submodules with a frequency of 150Hz, with values
from 0 to 1.
<!-- p.8 -->

                   Figure 2.6: Phase disposition carriers for a full-bridge system

### 2.3 NLC

For the nearest level control, the input signal U ref is shifted and stretched so that when it is
rounded to integer values, it directly represents the number of submodules on at any given time.

The sorting option requires the input of an array signal U cap consisting of the capacitor voltages
values. The transistors are sorted depending on the values of U cap. The input signal Iarm is
also required for the sorting algorithm. For the half-bridge configuration, for positive values of
Iarm, the transistors are sorted in ascending order. Else, for negative values, the transistors
are sorted in descending order. For the full-bridge configuration, the order depends also if the
capacitors need to be inserted positively or negatively.

#### 2.3.1 Half-bridge configuration

### Input and output signals

#### Full-bridge configuration

In Figure 2.7 the number of the submodules with ON state for a system of four submodules is
shown together with the modified input signal from which the ON-states are determined.

The input signal U ref is shifted and stretched so that the lower limit is 0 and the upper limit
corresponds to the number of submodules. The internal signal U ref modif ied is then rounded
to integer values and it directly represents the number of submodules on at any given time.

                        Figure 2.7: NLC: Number of turned on submodules
