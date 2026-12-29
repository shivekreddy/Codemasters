# PowerFactory 2025 Technical Reference: PLL Phase/Frequency Measurement (StaPll)

Source: `TechRef_StaPll.pdf`, DIgSILENT PowerFactory 2025, 18 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 RMS-Simulation (p.6)
  - 2.1 Three-phase measurement (p.6)
    - 2.1.1 Input voltage normalisation (p.7)
    - 2.1.2 Blocking functionality (p.7)
    - 2.1.3 Signals (p.7)
  - 2.2 Single-phase measurement (p.8)
    - 2.2.1 Input voltage normalisation (p.8)
    - 2.2.2 Blocking functionality (p.8)
    - 2.2.3 Signals (p.8)
- 3 EMT-Simulation (p.9)
  - 3.1 Three-phase measurement (p.9)
    - 3.1.1 SRF PLL (p.9)
    - 3.1.2 DSOGI PLL (p.11)
    - 3.1.3 Signals (p.12)
  - 3.2 Single-phase measurement (p.12)
    - 3.2.1 Inverse Park PLL (p.13)
    - 3.2.2 SOGI PLL (p.13)
    - 3.2.3 Signals (p.14)
- A Automatically connected input signals (p.15)
- References (p.15)

---
<!-- p.5 -->

## 1 General Description

Phase-locked loops (PLLs) are widely used for synchronization purposes, controller applications
and can also be used to demodulate frequency-modulated signals. For more information about
PLL definition and applications refer to [1] and [2].

The PLL Phase/Frequency Measurement element (StaPll) measures the frequency and phase
of a selected voltage in the system.

The PLL model is supported by the RMS and EMT simulations only.

The PLL model connects the required input signals from the Measurement Point automatically
to the model. Therefore, the input signals should not be manually connected. Please refer to
the Appendix A if it is required to plot these input signals.

In the following sections the working and behaviour of the PLL is presented.
<!-- p.6 -->

## 2 RMS-Simulation

Depending on the selected No. of phases option (parameter nphase), a three-phase or single-
phase measurement is possible.

### 2.1 Three-phase measurement

The PLL structure is the same for both balanced and unbalanced RMS simulations. Inter-
nally, the input signals to the PLL are the real and imaginary part of the positive sequence
voltage (in-quadrature signals). In the case of balanced network representation, the positive
sequence voltage resulting from the simulation is fed directly to the input signals (uR, uI) of
the PLL. In the case of unbalanced network representation, the positive sequence voltage is
first being calculated using the symmetrical transformation on the input signals fed to the PLL
(uR A, uI A, uR B, uI B, uR C, uI C). The input signals including the frequency of the refer-
ence machine in per unit f ref are connected automatically.

The block diagram of the PLL is presented in Figure 2.1.

                        Figure 2.1: RMS simulation model of the SRF PLL

The measured in-quadrature voltage input signals uR and uI are in the coordinate system of the
reference angle. The influence of the reference angle (and reference frequency) is eliminated
in order to obtain the local measured voltage without this external influence. This is done by
using a tracking angle phiref (between the measured frequency input f ref and the nominal
frequency), to construct the voltage inputs for the αβ/dq transformation.

The input to the PI controller (dphi) is the q-component of the dq-voltage obtained from the
constructed voltage as:
                              vd = v in r · cos(phi′ ) + v in i · sin(phi′ )                (1)
                                                    ′                     ′
                              vq = v in i · cos(phi ) − v in r · sin(phi )                  (2)
<!-- p.7 -->

The PI controller is implemented according to IEEE standard 421.5-2016. Depending if the
output of the PI controller dω is in limit or not, the following is valid for the output of the limiter
dωlim and for the state variable xpi of the PI controller:
                    
                    
                           dωmax              upper limit if dω > dωmax and dphi > 0
                    
                    
                    
           dωlim =     Kp · dphi + xpi         normal operation                                     (3)
                    
                    
                    
                    
                            dωmin              lower limit if dω < dωmin and dphi < 0
                    

                         
                         
                                0         upper limit if dω > dωmax and dphi > 0
                         
                         
               d         
                  xpi =   Ki · dphi        normal operation                                        (4)
               dt       
                        
                        
                        
                              0            lower limit if dω < dωmin and dphi < 0
                        

where the limits in rad/s are dωmax = (f max − 1) · 2 · π · F n and dωmin = (f min − 1) · 2 · π · F n
and:

    • f min is the Lower frequency limit parameter in p.u.;
    • f max is the Upper frequency limit parameter in p.u.;
    • F n is the nominal frequency in Hz;
    • Kp is the proportional gain of the PI controller;
    • Ki is the integral gain of the PI controller;

#### 2.1.1 Input voltage normalisation

If the Input voltage normalisation is enabled, the p
                                                   input to the PI controller dphi (vq voltage) is
divided by the magnitude of the dq voltage vdq = vd2 + vq 2 .

#### 2.1.2 Blocking functionality

In real devices, the angle cannot be tracked if the voltage falls below a certain threshold. The
option Voltage dependent blocking can be used to simulate this. If the option is enabled, the
Blocking voltage input parameter umin is compared against the voltage magnitude calculated
as:
                                              p
                                     umag = uR2 + uI 2                                        (5)

If the voltage magnitude gets below the blocking voltage, the blocking state is enabled and the
input to the PI controller is set to zero dphi = 0.

If in addition the option Set the angular frequency deviation to zero when blocked is enabled,
the angular frequency deviation is set to zero dwlim = 0.

#### 2.1.3 Signals

The outputs and state variables used in the case of a three-phase measurement are presented
in Table 2.1. The input signals are automatically connected (internally in PowerFactory).
<!-- p.8 -->

      Table 2.1: Outputs and state variables for three-phase measurement (RMS-Simulation)

                   Name       Unit    Type    Description
                   F meas     Hz      OUT     Measured Frequency
                   f meas     p.u.    OUT     Measured Frequency
                   cosphi             OUT     cos(phi)
                   sinphi             OUT     sin(phi)
                   xpi                STATE   State variable of the PI controller
                   xphi       rad     STATE   State variable of the integrator

### 2.2 Single-phase measurement

Depending on the Phase technology of the selected Measurement point, the single-phase PLL
can measure at phase a, b, c, a − n, b − n or c − n. This can be selected by using the Measured
phase parameter.

The in-quadrature signals fed to the PLL algorithm are then automatically selected from the
phase voltages depending on the Measured phase.

The block diagram of the single-phase PLL is equal to the three-phase PLL diagram (presented
in Figure 2.1).

#### 2.2.1 Input voltage normalisation

The normalisation of the input voltage is equivalent as for the three-phase measurement. Please
refer to Section 2.1.1.

#### 2.2.2 Blocking functionality

The blocking functionality is equivalent as for the three-phase measurement. Please refer to
Section 2.1.2.

#### 2.2.3 Signals

The signals used in the single-phase RMS model are the same as the signals used for the
three-phase measurement in the RMS simulation presented in Table 2.1.
<!-- p.9 -->

## 3 EMT-Simulation

Depending on the selected No. of phases option, a three-phase or single-phase PLL measure-
ment is possible.

### 3.1 Three-phase measurement

There are two different PLL types available in the StaPll for the EMT simulation:

    • SRF PLL,
    • DSOGI PLL.

#### 3.1.1 SRF PLL

The block diagram of the synchronous reference frame based PLL is presented in Figure 3.1.

The phase voltages available from the EMT-simulation are automatically connected to the PLL
and used by the abc/αβ transformation to obtain the αβ voltage components:
                                          2         1        1
                              valpha in =    ·u a− ·u b− ·u c                                      (6)
                                          3         3
                                                    √        3 √
                                                      3          3
                               vbeta in = 0 · u a +     ·u b−      ·u c                            (7)
                                                     3          3

The input to the PI controller (dphi) is the q-component of the dq-voltage calculated from
valpha in and vbeta in:

                           vd = valpha in · cos(phi) + vbeta in · sin(phi)                         (8)
                           vq = vbeta in · cos(phi) − valpha in · sin(phi)                         (9)

                        Figure 3.1: EMT simulation model of the SRF PLL

The PI controller is implemented according to IEEE standard 421.5-2016. Depending if the
output of the PI controller dω is in limit or not, the following is valid for the output of the limiter
<!-- p.10 -->

dωlim and for the derivative of the state variable xpi of the PI controller:
                   
                   
                          dωmax             upper limit if dω > dωmax and dphi > 0
                   
                   
                   
         dωlim =       Kp · dphi + xpi       normal operation                                   (10)
                   
                   
                   
                   
                           dωmin             lower limit if dω < dωmin and dphi < 0
                   

                         
                         
                                0         upper limit if dω > dωmax and dphi > 0
                         
                         
               d         
                  xpi =   Ki · dphi        normal operation                                     (11)
               dt       
                        
                        
                        
                              0            lower limit if dω < dωmin and dphi < 0
                        

where the limits in rad/s are dωmax = (f max − 1) · 2 · π · F n and dωmin = (f min − 1) · 2 · π · F n
and:

    • f min is the Lower frequency limit parameter in p.u.;

    • f max is the Upper frequency limit parameter in p.u.;
    • F n is the nominal frequency in Hz;
    • Kp is the proportional gain of the PI controller;

    • Ki is the integral gain of the PI controller;

##### 3.1.1.1 Notch filter for oscilations at double nominal angular frequency

The notch filter is filtering the the dq-voltages vd and vq that are obtained from the αβ/dq
transformation (Figure 3.2).

                Figure 3.2: Notch filter placement in the block diagram of the PLL

The following transfer function is used for the notch filter:

                                     yo(s)     s2 + wnf 2
                                           = 2                                                  (12)
                                     yi(s)  s + s · bw + wnf 2

where :

    • wnf is the notch filter angular frequency (rejected frequency) in rad/s which is always set
      to double nominal angular frequency 2 · ωn = 2 · 2 · π · F n;
    • bw is the bandwidth of the notch filter (width of rejected band) input parameter in rad/s.
      The default value is set to 10% of the 50Hz wnf value;
<!-- p.11 -->

##### 3.1.1.2 Input voltage normalisation

If the Input voltage normalisation is enabled, the inputpto the PI controller dphi (vq voltage)
is divided by the magnitude of the dq voltage vdq =        vd2 + vq 2 (obtained from the αβ/dq
transformation or from the notch filter if it is enabled).

##### 3.1.1.3 Blocking functionality

In real devices, the angle cannot be tracked if the voltage falls below a certain threshold. The
option Voltage dependent blocking can be used to simulate this. If the option is enabled, the
Blocking voltage input parameter umin is compared against the voltage magnitude calculated
as:
                                        p
                               umag = valpha in2 + vbeta in2                                 (13)

If the voltage magnitude gets below the blocking voltage, the blocking state is enabled and the
input to the PI controller is set to zero (dphi = 0).

#### 3.1.2 DSOGI PLL

The double second-order generalized integrator (DSOGI) based PLL gives more accurate phase
and frequency in the case of unbalanced and harmonic grid voltage conditions.

The difference between the DSOGI PLL and the SRF PLL models lies in how the αβ voltage-
components inputs to the αβ/dq transformation block are calculated (the rest of the logic is
same):

    • The SRF PLL model feeds the variables valpha in and vbeta in to the αβ/dq transforma-
      tion block after being transformed from the automatically connected input signals.
    • The DSOGI PLL model feeds the resulting variables of a second-order adaptive filter,
      valpha pos and vbeta pos to the αβ/dq transformation block. And, so only the input to the
      PI controller dphi (the q-component of the dq-voltage) is calculated differently.

The block diagram showing the calculation of the αβ voltage-components of the DSOGI PLL is
presented in Figure 3.3.
<!-- p.12 -->

                       Figure 3.3: EMT simulation model of the DSOGI PLL

##### 3.1.2.1 Input voltage normalisation

The input voltage normalisation is identical as in Section 3.1.1.2.

##### 3.1.2.2 Blocking functionality

The blocking functionality is identical as in Section 3.1.1.3.

#### 3.1.3 Signals

The outputs and state variables used for the three-phase measurement in the EMT model are
presented in Table 3.1. The input signals are automatically connected (internally in PowerFac-
tory ).

      Table 3.1: Outputs and state variables for three-phase measurement (EMT-Simulation)

                    Name     Unit    Type    Description
                    F meas   Hz      OUT     Measured Frequency
                    f meas   p.u.    OUT     Measured Frequency
                    cosphi           OUT     cos(phi)
                    sinphi           OUT     sin(phi)
                    xpi              STATE   State variable of the PI controller
                    xphi     rad     STATE   State variable of the integrator (phi)

### 3.2 Single-phase measurement

The single-phase PLL can measure at phase a, b, c, a − n, b − n or c − n.
<!-- p.13 -->

There are two different PLL types available in the StaPll:

    • Inverse Park PLL,
    • SOGI PLL.

#### 3.2.1 Inverse Park PLL

Since the EMT simulation provides only one voltage and the PLL algorithm requires in-quadrature
signals, the second signal has to be constructed. The in-quadrature image of the input single-
phase signal is created using the Inverse Park Transform [2]. The image signal is constructed
by introducing two low-pass filters in a loop consisting of the direct and inverse Park transfor-
mations. The filters use the Low-pass filter time constant T 1 in ms. The default value of T 1 is
selected for a 50Hz system [2]. The rest of the logic is same as for the SRF PLL.

The block diagram showing the inverse Park based PLL is presented in Figure 3.4.

                     Figure 3.4: EMT simulation model of the inverse Park PLL

The variable valpha in = uR, or if the neutral connection is measured valpha in = uR − uN .

##### 3.2.1.1 Input voltage normalisation

The input voltage normalisation is identical as in Section 3.1.1.2.

##### 3.2.1.2 Blocking functionality

The blocking functionality is identical as in Section 3.1.1.3.

#### 3.2.2 SOGI PLL

Similar ss in the case of the inverse park based PLL, the in-quadrature signal of the input single-
phase signal is created by the second-order generalized integrator (SOGI). The input to the PI
controller dphi (the q-component of the dq-voltage) is calculated using valpha and qvalpha. The
rest of the logic is same as for the SRF PLL.
<!-- p.14 -->

The block diagram showing the calculation of the αβ voltage-components for the SOGI PLL is
presented in Figure 3.5.

                        Figure 3.5: EMT simulation model of the SOGI PLL

The variable valpha in = uR, or if the neutral connection is measured valpha in = uR − uN .

##### 3.2.2.1 Input voltage normalisation

The input voltage normalisation is identical as in Section 3.1.1.2.

##### 3.2.2.2 Blocking functionality

The blocking functionality is identical as in Section 3.1.1.3.

#### 3.2.3 Signals

The outputs and state variables used for the single-phase measurement in the EMT model are
presented in Table 3.2. The input signal is automatically connected (internally in PowerFactory).

    Table 3.2: Outputs and state variables for single-phase Measurement (EMT-Simulation)

                    Name     Unit   Type     Description
                    F meas   Hz     OUT      Measured Frequency
                    f meas   p.u.   OUT      Measured Frequency
                    cosphi          OUT      cos(phi)
                    sinphi          OUT      sin(phi)
                    xpi             STATE    State variable of the PI controller
                    xphi     rad    STATE    State variable of the integrator (P hi)
<!-- p.15 -->

## A Automatically connected input signals

## References

As described in the previous sections, the signals available from the simulation (input signals)
are automatically connected to the PLL. In the following tables, the automatically connected
input signals for the different models are presented.

These signals are not visible in the variable selection, but if required for plotting, they can be
manually entered in the selection. For example, to add the automatically connected f ref signal
to the Variable Selection (IntMon), the following needs to be added manually in the editor where
the Complete list of selected variables is shown: ”s:fref ”.

      Table A.1: Input Signals for Three-Phase Measurement (Balanced RMS-Simulation)

                       Name       Unit     Type   Description
                       uR         p.u.     IN     Input Voltage, Real Part
                       uI         p.u.     IN     Input Voltage, Imaginary Part
                       f ref      p.u.     IN     Reference Frequency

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

                       Name       Unit     Type   Description
                       uR         p.u.     IN     Input Voltage, Real Part
                       uI         p.u.     IN     Input Voltage, Imaginary Part
                       f ref      p.u.     IN     Reference Frequency

            Table A.4: Input Signals for Three-Phase Measurement (EMT-Simulation)

                          Name      Unit     Type    Description
                          ua        p.u.     IN      Input Voltage, Phase a
                          ub        p.u.     IN      Input Voltage, Phase b
                          uc        p.u.     IN      Input Voltage, Phase c

           Table A.5: Input Signals for Single-Phase Measurement (EMT-Simulation))

                                Name       Unit   Type   Description
                                uR         p.u.   IN     Input Voltage
