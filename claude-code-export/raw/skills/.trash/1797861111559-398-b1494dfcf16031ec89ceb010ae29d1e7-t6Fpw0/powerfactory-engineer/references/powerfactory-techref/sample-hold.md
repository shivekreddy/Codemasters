# PowerFactory 2025 Technical Reference: Sample and Hold (ElmSamp)

Source: `TechRef_SampleHold.pdf`, DIgSILENT PowerFactory 2025, 10 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Dynamic Simulation (p.4)
- 3 Example Configuration (p.5)
- A Parameter Definitions (p.8)
- B Signal Definitions (p.8)

---
<!-- p.4 -->

## 1 General Description

Analog signals can not be connected to digital signal processing modules directly. The analog
signal must be sampled first. Usually a sample and hold module is setting the output at the
rising edge of the clock signal. The output value is constant up to the next clock pulse. The
Sample and Hold model of PowerFactory is providing exactly this functionality. In the following
S&H denotes Sample and Hold.

In PowerFactory the S&H model will produce the following output.

                         cl1 x= 1.3500 s             cl2 x= 1.4500 s          cl3 x= 1.5500 s

                                                                                                                    DIgSILENT
           1.60

           1.20                   1.0726                                               1.0130
                                                              0.8135
           0.80

           0.40

                                  0.0007                      0.0007                   0.0008
           0.00

          -0.40
                  1.30                    1.40                         1.50                     1.60   [s]   1.70
                              Sample & Hold: Input Signal
                              Clock: Output

           1.60

           1.20

           0.80

           0.40

          -0.00
                                   1.3500 s                     1.4500 s                  1.5500 s
                                   1.0726                       0.8135                    1.0130
          -0.40
                  1.30                        1.40                     1.50                     1.60   [s]   1.70
                              Sample & Hold: Output
                              Clock: Output

                                       Figure 1.1: Plot Sample & Hold Output

In the example given in 1.1 the clock period is 100 ms. The upper plot shows the input signal of
the clock. The plot on the bottom shows the output signal. At every rising edge of the clock pulse
the input of the S&H model is read and written to the output. The intersection point between the
vertical bars in the upper plot and the curve show the sampled value. The output of the S&H
model is constant up to the next rising edge of the clock.

## 2 Dynamic Simulation

The input signals input and cl must always be connected for using the model in the simulation.
input A, input B and input C need not to be connected. Input values not connected are set to 0.
<!-- p.5 -->

                         Three Phase                                            Single Phase
        input_A                             output_A
                                                                        input
        input_B                             output_B                                                 output

        input_C                             output_C                    cl

        cl

                                       Figure 2.1: Input/Output Definitions

## 3 Example Configuration

Figure 3.1 shows a typical configuration for the use of the S&H model. An analog signal is
connected to the input of the S&H model. The output of the S&H is the connected to the input
of a register (ElmReg). The size of the register is one. Both, the register and the S&H model
are connected to the same clock source. The plots show input and output of the S&H model
and the output of the register.

Due to the register size of one there is a delay of one clock period between the input and the
output of the register.

                                                                                                              DIgSILENT
             Sample & Hold + Register:

                                                   cl
                    Clock                                                             0
                  ElmClock

                                                        0
                                                                                          Register
                                                                                          ElmReg
                                                        Sample & Hold
                                                                                      1
                                        input            ElmSamp
                  Input File                            1
                   ElmFile

                                            Figure 3.1: Block Diagram
<!-- p.6 -->

                                     Table 3.1: Example settings

    Element              Classname     Variable          Value
    Initial Conditions   ComInc        iopt sim          RMS values (Electromechanical Transients)
                                       iopt net          Balanced, Positive Sequence
                                       dtgrd and dtout   0.05 ms
                                       tstart            0.05 ms
    Clock                ElmClock      cFreq             0.01 kHz
                                       Tp                100 ms
                                       tonTp             0.5
    Sample & Hold        ElmSamp       nphase            1
    Register             ElmReg        nphase            1
                                       nsamp             1
                                       iopt mod          Register
<!-- p.7 -->

                           cl1 x= 1.350 s              cl2 x= 1.450 s              cl3 x= 1.550 s              cl4 x= 1.650 s

                                                                                                                                             DIgSILENT
             1.60

                                                                                                                           1.272
             1.20
                                    1.073
                                                                                            1.013
                                                                0.813
             0.80

             0.40

                                    0.001                       0.001                       0.001                          0.001
             0.00

            -0.40
                    1.30                        1.40                        1.50                        1.60         [s]              1.70
                                Sample & Hold: Input Signal
                                Clock: Output

             1.60
                                      1.350 s                     1.450 s                     1.550 s                       1.650 s
                                      1.073                       0.813                       1.013                         1.272
             1.20

             0.80

             0.40

             0.00

            -0.40
                    1.30                    1.40                            1.50                        1.60         [s]              1.70
                                Sample & Hold: Output
                                Clock: Output

             1.60
                                                                 1.450 s                      1.550 s                       1.650 s
                                                                 1.073                        0.813                         1.013
             1.20

             0.80

             0.40

             0.00

            -0.40
                    1.30                        1.40                        1.50                        1.60         [s]              1.70
                                Register: Output
                                Clock: Output

                                                   Figure 3.2: Example plots
<!-- p.8 -->

## A Parameter Definitions

                            Table A.1: Sample and Hold Parameters

                            Parameter    Description          Unit
                            loc name     Name
                            outserv      Out of service
                            nphase       Number of phases

## B Signal Definitions

                                Table B.1: Input/Output signals

                     Name       Description     Unit   Type       Model
                     input A    Input                  IN         RMS, EMT
                     input B    Input                  IN         RMS, EMT
                     input C    Input                  IN         RMS, EMT
                     input      Input signal           IN         RMS, EMT
                     cl         Clock signal           IN         RMS, EMT
                     output A   Output                 OUT        RMS, EMT
                     output B   Output                 OUT        RMS, EMT
                     output C   Output                 OUT        RMS, EMT
                     output     Output signal          OUT        RMS, EMT
