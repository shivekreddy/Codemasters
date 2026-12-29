# PowerFactory 2025 Technical Reference: Register (ElmReg)

Source: `TechRef_Register.pdf`, DIgSILENT PowerFactory 2025, 10 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Dynamic Simulation (p.5)
- 3 Example Configuration (p.5)
- A Parameter Definitions (p.8)
- B Signal Definitions (p.8)

---
<!-- p.4 -->

## 1 General Description

The Register model in PowerFactory is a digital shifting register. With every rising edge of the
clock signal the values are shifted by one, then the output is set and the input is read and stored
in the register. Therefore there is a delay of at least one clock pulse at the output. The output of
the register depends on the setting Type of Model (iopt mod). The possible settings are listed
in the following:

Register The input value is written to the output with a delay of n pulses.
Moving Average Filter The output value is the average of the last n values read.
Maximum The output is the maximum of the values in the register.

Minimum The output is the minimum of the values in the register.

where n equals the size of the register.

                                                                                             DIgSILENT
              1.25
              1.00
              0.75
              0.50
              0.25
              0.00
                    0.000      0.200        0.400          0.600         0.800    [s] 1.0000
                                Clock: Output

           50.010
           50.008
           50.006
           50.004
           50.002
           50.000
                    0.000      0.200         0.400         0.600         0.800    [s] 1.0000
                                Register: Input Signal
                                Register: Output

                                  Figure 1.1: Plot register size 1

Note: For a register size of one the output is the input delayed by one pulse. This applies for all
types of models.

Like for digital hardware the input of digital models must be digitized first. Therefore the register
is working fine for signals already digitized. An analog value should not be input to the register
directly. There is no error message if the input signal of a register was not digitized before but
the register might not work properly. The Sample and Hold (S & H) model is to be used for
sampling the analog signal first. The input of the S & H block is the analog signal, the output is
connected to the input of the register. It is recommended to use the same clock source for the
S & H and the register. Apart from the parameter Number of Phases (nphase) there is no input
parameter to be specified in the S & H.
<!-- p.5 -->

                                                                                                               DIgSILENT
               Typical Configuration:

                                                       cl
                                                                                     0

                        Clock
                      ElmClock                                                                        output
                                                0
                                                                                         Register
                                                                digitized signal         ElmReg
                                                Sample & Hold
                                                                                     1
                        analog signal             ElmSamp
                                                1

                                         Figure 1.2: Typical block diagram

## 2 Dynamic Simulation

                       Three Phase                                                 Single Phase
        input_A                             output_A
                                                                  input
        input_B                             output_B                                                output

        input_C                             output_C              cl

        cl

                                        Figure 2.1: Input/Output Definitions

The input signals input and cl must always be connected for using the model in the simulation.

input A, input B and input C need not to be connected. Input values not connected are set to 0.

## 3 Example Configuration

There are four registers in the example configuration. Each of the registers is set to a different
model type. The clock and input signal are identical for every register. All plots, one for every
register, display the input and output of the register model.
<!-- p.6 -->

                                                                                                      DIgSILENT
                Register:

                                                                   0
                                                                       Register
                                                                   1
                                                                       ElmReg

                                                cl
                      Clock                                                           0
                    ElmClock                                                              Average
                                                                                      1
                                                                                          ElmReg
                                          0

                                                                   0
                                          Sample & Hold   input1       Minimum
                                                                   1
                                  input    ElmSamp                     ElmReg
                     Input File           1                                           0
                      ElmFile                                                         Maximum
                                                                                      1
                                                                                      ElmReg

                                              Figure 3.1: Block Diagram

                                          Table 3.1: Example Settings

    Element                 Class name         Variable            Value
    Initial Conditions      ComInc             iopt sim            RMS values (Electromechanical Transients)
                                               iopt net            Balanced, Positive Sequence
                                               dtgrd and dtout     0.01 s
                                               tstart              0s
    Clock                   ElmClock           cFreq               0.01 kHz
                                               Tp                  0.1 s
                                               tonTp               0.5
    Register                ElmFft             iopt mod            Register
                                               nphase              1
                                               nsamp               8
    Average                 ElmFft             iopt mod            Moving Average Filter
                                               nphase              1
                                               nsamp               8
    Minimum                 ElmFft             iopt mod            Minimum
                                               nphase              1
                                               nsamp               8
    Maximum                 ElmFft             iopt mod            Maximum
                                               nphase              1
                                               nsamp               8
<!-- p.7 -->

                                                                                                               DIgSILENT
            50.025
                             2.560 s                         3.360 s
                            50.021                          50.021
            50.015

            50.005

            49.995                                           3.260 s
                                                            50.019
            49.985

            49.975
                     0.00           2.00                   4.00             6.00   8.00          [s]   10.00
                            Register: Output is input delayed by 8 pulses
                            Register: Input Signal

            50.025                                                                   50.0049
                                           50.0121
                                                                                   + 50.0084
                                         50.0109                                   + 50.0109
            50.015
                                        50.0084                                    + 50.0121
            50.005                     50.0049                                     + 50.0109
                                                                                   + 50.0104
            49.995                                                                 + 50.0050
                                       50.0109                                     + 50.0067
                                        50.0104                                    =400.0693
            49.985                       50.0050                                    400.0693/8
                                           50.0067                                 = 50.0087
            49.975
                     0.00          2.00                   4.00              6.00   8.00          [s]   10.00
                            Average: Mean of last 8 values
                            Average: Input Signal

            50.025

            50.015

            50.005

            49.995                                     3.0600 s
                                                       49.9991
            49.985
                                                       2.3500 s
                                                       49.9991
            49.975
                     0.00              2.00               4.00              6.00   8.00          [s]   10.00
                            Minimum: Min. of last 8 values input
                            Minimum: Input Signal

            50.025
                                                             3.350 s
                                                            50.012
            50.015

            50.005

            49.995
                                                             3.560 s
            49.985                                          50.012

            49.975
                     0.00              2.00               4.00              6.00   8.00          [s]   10.00
                            Maximum: Max. of last 8 values input
                            Maximum: Input Signal

                            Figure 3.2: Plots of different register models
<!-- p.8 -->

## A Parameter Definitions

                                   Table A.1: Trigger Parameters

                              Parameter     Description            Unit
                              loc name      Name
                              outserv       Out of service
                              iopt mod      Type of model
                              nphase        Number of phases
                              nsamp         Buffer size

## B Signal Definitions

                                   Table B.1: Input/Output signals

                         Name     Description    Unit   Type    Model
                         input    Input signal          IN      RMS, EMT
                         cl       Clock signal          IN      RMS, EMT
                         output   Output                OUT     RMS, EMT
