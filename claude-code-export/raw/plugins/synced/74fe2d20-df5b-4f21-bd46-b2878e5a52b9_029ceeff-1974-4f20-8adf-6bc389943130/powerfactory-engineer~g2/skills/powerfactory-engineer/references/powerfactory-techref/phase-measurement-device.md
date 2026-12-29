# PowerFactory 2025 Technical Reference: Phase Measurement Device (ElmPhi pll)

Source: `TechRef_PLL.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 RMS-Simulation (p.5)
  - 2.1 Three-phase measurement (p.5)
    - 2.1.1 Blocking functionality (p.6)
    - 2.1.2 Signals (p.6)
    - 2.1.3 Calculation parameters (p.8)
  - 2.2 Single-phase measurement (p.8)
    - 2.2.1 Blocking functionality (p.8)
    - 2.2.2 Signals (p.9)
    - 2.2.3 Calculation parameters (p.9)
- 3 EMT-Simulation (p.10)
  - 3.1 Three-phase measurement (p.10)
    - 3.1.1 Blocking functionality (p.11)
    - 3.1.2 Signals (p.11)
    - 3.1.3 Calculation parameters (p.11)
  - 3.2 Single-phase measurement (p.12)
    - 3.2.1 Blocking functionality (p.12)
    - 3.2.2 Signals (p.12)
    - 3.2.3 Calculation parameters (p.13)
- A Automatically connected input signals (p.14)
- B References (p.15)

---
<!-- p.4 -->

## 1 General Description

Note: The Phase Measurement Device PLL element (ElmPhi pll) is a legacy model. Please
     consider using the new and more versatile PLL Phase/Frequency Measurement model
     (StaPll).

PLLs are widely used for synchronization purposes, controller applications and can also be
used to demodulate frequency-modulated signals. For more information about PLL definition
and applications refer to [1] and [2].

The Phase-Locked Loop element (ElmPhi pll) measures the frequency and phase of a voltage
in the system. It is a SRF-PLL (synchronous reference frame pll) model.

The PLL model is supported by the RMS and EMT simulations only. Model Version 3 is the
preferred model to be used.

In the following sections the working and behaviour of the PLL Model Version 2 and Model
Version 3 (parameter mversion) are presented. These versions support blocking functionality
and single-phase measurement. In Model Version 1, instead of a typical gain Ki, a gain of
Ki · Ki is used in the integrator part of the PI controller.

The PLL model connects the required input signals from the Measurement Point automatically
to the model. Therefore, the input signals should not be manually connected. Please refer to
the Appendix A if it is required to plot these input signals.
<!-- p.5 -->

## 2 RMS-Simulation

Depending on the selected No. of Phases option (parameter nphase), a three-phase or single-
phase measurement is possible.

### 2.1 Three-phase measurement

The PLL structure is the same for both balanced and unbalanced RMS simulations and uses
the real and imaginary part of the positive sequence voltage (in-quadrature signals) ur and
ui. In the case of a balanced network representation, the positive sequence voltage (uR, uI)
resulting from the simulation is fed directly to the PLL. In the case of an unbalanced network
representation, the positive sequence voltage is first being calculated using the symmetrical
transformation on the input signals fed to the PLL (uR A, uI A, uR B, uI B, uR C, uI C). The
input signals including the frequency of the reference machine in per unit f ref are connected
automatically.

The input to the PI controller (dphi) is the q-component of the dq-voltage.

The block diagram of the PLL version 2 is presented in Figure 2.1 and the block diagram of the
PLL Version 3 is presented in Figure 2.2. The following input parameters are used (connected
automatically):

    • ur and ui are the in-quadrature input signals of the PLL in p.u.;
    • u is the magnitude of the input voltage in p.u.; and
    • f ref is the frequency of the reference machine in p.u..

The measured in-quadrature voltage input signals ur and ui are in the coordinate system of
the reference angle. In Model Version 3 the influence of the reference angle (and reference
frequency) is eliminated in order to obtain the local measured voltage without this external influ-
ence. This is done by using a tracking angle, between the measured frequency input (f ref ) and
the nominal frequency, with which the in-quadrature input signals of the PLL are transformed
(ur0 and ui0).

Depending if the output of the PI controller dom is in limit or not, the following is valid for the
state variable derivative of the PI controller:
          
          
                0           upper limit if dom > 2 · π · F nom · (f max − f ref ) and dphi > 0
          
          
  d       
     x1 =    Ki · dphi       normal operation                                                    (1)
  dt      
          
          
          
                 0           lower limit if dom < 2 · π · F nom · (f min − f ref ) and dphi < 0
          

    • f min is the Lower frequency limit parameter in p.u.;
    • f max is the Upper frequency limit parameter in p.u.;
    • F nom is the nominal frequency in Hz;
    • f ref is the frequency of the reference machine in p.u. (connected automatically);
    • Kp is the proportional gain of the PI controller; and
    • dom is the dom signal (see Figure 2.1 and Figure 2.2).

In the case of Model 3, f ref is exchanged with 1p.u. frequency in the above equations.
<!-- p.6 -->

             Figure 2.1: DIgSILENT PLL block diagram Version 2 (RMS simulation)

#### 2.1.1 Blocking functionality

In real devices, the angle cannot be tracked if the voltage falls below a certain threshold. The
option Enable Blocking can be used to simulate this. When this option is enabled, the blue
colour shaded blocks in Figure 2.1 are considered in the calculation. The same is valid also for
Figure 2.2 although the blocks are not shaded.

The blocking mode uses the parameters Blocking voltage umin (in p.u.) and Blocking filter time
constant T b (in ms).

If the voltage magnitude drops below the user defined umin, the PLL goes into blocking mode
and the signal block is set to 1. If the magnitude of the voltage rises above umin + 5%, the PLL
switches to normal mode and the signal block is set to 0.

The following changes are done when the PLL is in blocking mode:

    • The outputs of the two integrators and of the tracking (first-order lag) block are kept con-
      stant;
    • The frequency is calculated using the angular velocity difference input from the tracking
      block.

Blocking functionality is available in Version 2 and Version 3.

#### 2.1.2 Signals

The outputs and state variables used for the three-phase measurement are presented in Table
2.1. The input signals are automatically connected (internally in PowerFactory).
<!-- p.7 -->

             Figure 2.2: DIgSILENT PLL block diagram Version 3 (RMS simulation)
<!-- p.8 -->

    Table 2.1: Outputs and state variables for Three-Phase Measurement (RMS-Simulation)

                 Name       Unit    Type     Description
                 F meas     Hz      OUT      Measured Frequency
                 f meas     p.u.    OUT      Measured Frequency
                 x1                 STATE    State variable of the PI controller
                 x2         rad     STATE    State variable of the integrator (P hi)
                 cosphi             OUT      cos(P hi)
                 sinphi             OUT      sin(P hi)

#### 2.1.3 Calculation parameters

The calculation parameters used in the three-phase RMS measurement are presented in Table
2.2.

        Table 2.2: Calculation parameters for Three-Phase Measurement (RMS-Simulation)

               Name        Unit     Description
               Kp                   PI controller Proportional Gain
               Ki                   PI controller Integral Gain
               ommax       rad/s    Upper Angular Frequency (2 · π · f rnom · f max)
               ommin       rad/s    Lower Angular Frequency (2 · π · f rnom · f min)
               f rnom      Hz       Nominal Frequency
               hpi         rad/s    Nominal Angular Frequency
               P hi        deg      Voltage Angle
               phi AC      rad      Angle between Phase a and c
               umin        p.u.     Blocking voltage limit
               block                Blocking
               Tb          s        Blocking Filter Time Constant

### 2.2 Single-phase measurement

Depending on the Phase Technology of the selected Measurement Point, the single-phase PLL
can measure at phase a, b, c, a − n, b − n or c − n. This can be selected by using the Measured
Phase it2p parameter.

The in-quadrature signals fed to the PLL algorithm are then automatically selected from the
phase voltages depending on the Measured Phase.

The block diagram of the single-phase PLL is equal to the three-phase PLL diagram (presented
in Figure 2.1).

#### 2.2.1 Blocking functionality

Since the PLL structure of the three-phase PLL and single-phase PLL is the same, please refer
to Section 2.1.1.
<!-- p.9 -->

#### 2.2.2 Signals

The signals used in the single-phase RMS model are the same as the signals used for the
three-phase measurement in the balanced RMS simulation presented in Table 2.1.

#### 2.2.3 Calculation parameters

The calculation parameters used for the single-phase measurement in the RMS model are
presented in Table 2.3.

        Table 2.3: Calculation parameters for Single-Phase Measurement (RMS-Simulation)

                Name       Unit     Description
                Kp                  PI controller Proportional Gain
                Ki                  PI controller Integral Gain
                ommax      rad/s    Upper Angular Frequency (2 · π · f rnom · f max)
                ommin      rad/s    Lower Angular Frequency (2 · π · f rnom · f min)
                f rnom     Hz       Nominal Frequency
                hpi        rad/s    Nominal Angular Frequency
                P hi       deg      Voltage Angle
                umin       p.u.     Blocking voltage limit
                block               Blocking
                Tb         s        Blocking Filter Time Constant
<!-- p.10 -->

## 3 EMT-Simulation

Depending on the selected No. of Phases option (parameter nphase), a three-phase or single-
phase PLL measurement is possible. The Model Version 2 and the Model Version 3 are identical
in the EMT-simulation model.

### 3.1 Three-phase measurement

The block diagram of the PLL is presented in Figure 3.1.

The phase voltages available from the EMT-simulation are automatically fed to the PLL (u a, u b
and u c). The voltages used in the calculation ur and ui (as shown in Figure 3.1), are obtained
by using the αβ transformation on these voltages.

The input to the PI controller (dphi) is the q-component of the dq-voltage.

                   Figure 3.1: DIgSILENT PLL block diagram (EMT simulation)

Depending if the output of the PI controller dom is in limit or not, the following is valid for the
state variable derivative of the PI controller:
            
            
                  0           upper limit if dom > 2 · π · F nom · (f max − 1) and dphi > 0
            
            
    d       
       x1 =    Ki · dphi       normal operation                                                  (2)
    dt      
            
            
            
                   0           lower limit if dom < 2 · π · F nom · (f min − 1) and dphi < 0
            

    • f min is the Lower frequency limit parameter in p.u.;
    • f max is the Upper frequency limit parameter in p.u.;
<!-- p.11 -->

    • F nom is the nominal frequency in Hz;

    • Kp is the proportional gain of the PI controller; and
    • dom is the dom signal (see Figure 3.1).

#### 3.1.1 Blocking functionality

The blocking functionality in the EMT model is very similar to the one in the RMS model. When
this option is enabled, the blue colour shaded blocks in Figure 3.1 are enabled.

The following changes are done when the PLL is in blocking mode:

    • The outputs of the integrator part of the PI controller of the tracking block are being kept
      constant;
    • The frequency and the angle are calculated using the angular velocity difference input
      from the tracking block.

#### 3.1.2 Signals

The outputs and state variables used for the three-phase measurement in the EMT model are
presented in Table 3.1. The input signals are automatically connected (internally in PowerFac-
tory ).

    Table 3.1: Outputs and state variables for Three-Phase Measurement (EMT-Simulation)

                  Name      Unit    Type    Description
                  F meas    Hz      OUT     Measured Frequency
                  f meas    p.u.    OUT     Measured Frequency
                  x1                STATE   State variable of the PI controller
                  x2        rad     STATE   State variable of the integrator (P hi)
                  cosphi            OUT     cos(P hi)
                  sinphi            OUT     sin(P hi)

#### 3.1.3 Calculation parameters

The calculation parameters used for the three-phase measurement in the EMT model are pre-
sented in Table 3.2.
<!-- p.12 -->

        Table 3.2: Calculation parameters for Three-Phase Measurement (EMT-Simulation)

               Name        Unit     Description
               Kp                   PI controller Proportional Gain
               Ki                   PI controller Integral Gain
               ommax       rad/s    Upper Angular Frequency (2 · π · f rnom · f max)
               ommin       rad/s    Lower Angular Frequency (2 · π · f rnom · f min)
               f rnom      Hz       Nominal Frequency
               hpi         rad/s    Nominal Angular Frequency
               P hi        deg      Voltage Angle
               phi AC      rad      Angle between Phase a and c
               umin        p.u.     Blocking voltage limit
               block                Blocking
               Tb          s        Blocking Filter Time Constant
               v in r      p.u.     Voltage fed to the PLL algorithm
               v in i      p.u.     Voltage fed to the PLL algorithm

### 3.2 Single-phase measurement

As in the RMS model, the single-phase PLL can measure at phase a, b, c, a − n, b − n or c − n.

Since the EMT simulation provides only one voltage and the PLL algorithm requires in-quadrature
signals, the second signal has to be constructed. The in-quadrature image of the input single-
phase signal is created using the Inverse Park Transform [3]. The image signal is constructed
by introducing two low-pass filters in a loop consisting of the direct and inverse Park transfor-
mations. The filters use the Low-Pass Filter Time Constant T 1 in ms. The default value of T 1 is
selected for a 50Hz system [3].

The single-phase signal from the EMT-simulation and the constructed image signal are fed to
the PLL algorithm presented in Figure 3.1.

#### 3.2.1 Blocking functionality

Since the PLL structure of the three-phase PLL and single-phase PLL is the same, please refer
to Section 3.1.1.

#### 3.2.2 Signals

The outputs and state variables used for the single-phase measurement in the EMT model are
presented in Table 3.3. The input signal is automatically connected (internally in PowerFactory).
<!-- p.13 -->

    Table 3.3: Outputs and state variables for Single-Phase Measurement (EMT-Simulation)

                 Name       Unit    Type    Description
                 F meas     Hz      OUT     Measured Frequency
                 f meas     p.u.    OUT     Measured Frequency
                 x1                 STATE   State variable of the PI controller
                 x2         rad     STATE   State variable of the integrator (P hi)
                 cosphi             OUT     cos(P hi)
                 sinphi             OUT     sin(P hi)
                 xd                 STATE   State variable d Low-Pass Filter
                 xq                 STATE   State variable q Low-Pass Filter

#### 3.2.3 Calculation parameters

The calculation parameters used for the single-phase measurement in the EMT model are pre-
sented in Table 3.4.

        Table 3.4: Calculation parameters for Single-Phase Measurement (EMT-Simulation)

        Name      Unit     Description
        Kp                 PI controller Proportional Gain
        Ki                 PI controller Integral Gain
        ommax     rad/s    Upper Angular Frequency (2 · π · f rnom · f max)
        ommin     rad/s    Lower Angular Frequency (2 · π · f rnom · f min)
        f rnom    Hz       Nominal Frequency
        hpi       rad/s    Nominal Angular Frequency
        P hi      deg      Voltage Angle
        umin      p.u.     Blocking voltage limit
        block              Blocking
        Tb        s        Blocking Filter Time Constant
        T1        s        Low-Pass Filter Time Constant (used for both Low-Pass Filters)
        v in r    p.u.     Voltage fed to the PLL algorithm
        v in i    p.u.     Voltage fed to the PLL algorithm
        vd        p.u.     Voltage fed to the d Low-Pass Filter
        vq        p.u.     Voltage fed to the q Low-Pass Filter
<!-- p.14 -->

## A Automatically connected input signals

As described in the previous sections, the signals available from the simulation (input signals)
are automatically connected to the PLL. In the following tables, the automatically connected
input signals for the different models are presented.

These signals are not visible in the variable selection, but if required for plotting, they can be
manually entered in the selection. For example, to add the automatically connected f ref signal
to the Variable Selection (IntMon), the following needs to be added manually in the editor where
the Complete list of selected variables is shown: ”s:fref ”.

      Table A.1: Input Signals for Three-Phase Measurement (Balanced RMS-Simulation)

                       Name       Unit   Type     Description
                       uR         p.u.   IN       Input Voltage, Real Part
                       uI         p.u.   IN       Input Voltage, Imaginary Part
                       f ref      p.u.   IN       Reference Frequency

    Table A.2: Input Signals for Three-Phase Measurement (Unbalanced RMS-Simulation)

                 Name      Unit     Type     Description
                 uR A      p.u.     IN       Input Voltage, Phase a, Real Part
                 uI A      Hz       IN       Input Voltage, Phase a, Imaginary Part
                 uR B      p.u.     IN       Input Voltage, Phase b, Real Part
                 uI B      Hz       IN       Input Voltage, Phase b, Imaginary Part
                 uR C      p.u.     IN       Input Voltage, Phase c, Real Part
                 uI C      Hz       IN       Input Voltage, Phase c, Imaginary Part
                 f ref     p.u.     IN       Reference Frequency

           Table A.3: Input Signals for Single-Phase Measurement (RMS-Simulation)

                       Name       Unit   Type     Description
                       uR         p.u.   IN       Input Voltage, Real Part
                       uI         p.u.   IN       Input Voltage, Imaginary Part
                       f ref      p.u.   IN       Reference Frequency

           Table A.4: Input Signals for Three-Phase Measurement (EMT-Simulation)

                          Name      Unit     Type    Description
                          ua        p.u.     IN      Input Voltage, Phase a
                          ub        p.u.     IN      Input Voltage, Phase b
                          uc        p.u.     IN      Input Voltage, Phase c

           Table A.5: Input Signals for Single-Phase Measurement (EMT-Simulation))

                               Name        Unit   Type   Description
                               uR          p.u.   IN     Input Voltage
<!-- p.15 -->

## B References

[1] R. E. Best. Phase-Locked Loops: Design, Simulation and Applications. McGraw Hill, 6
    edition, 2007.
[2] B. K. Bose. Modern Power Electronics and AC Drivers. Prentice Hall of India, 1 edition,
    2008.
[3] R. Teodorescu, M. Liserre, and P. Rodriguez. Grid Converters for Photovoltaic and Wind
    Power Systems. Wiley, 2011.
