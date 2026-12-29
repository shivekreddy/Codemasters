# PowerFactory 2025 Technical Reference: Fast Fourier Transformation (ElmFft)

Source: `TechRef_FFT.pdf`, DIgSILENT PowerFactory 2025, 13 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Operation (p.4)
    - 1.1.1 Calculating the frequency scale from the time scale (p.6)
  - 1.2 Window (p.6)
- 2 Dynamic Simulation (p.7)
- 3 Example Configuration (p.7)
  - 3.1 Overview (p.7)
  - 3.2 Frequency <=> Time Scale (p.8)
  - 3.3 Plots (p.10)
- A Parameter Definitions (p.11)

---
<!-- p.4 -->

## 1 General Description

The Fast Fourier Transformation (FFT) model is used for calculating a fast fourier transformation
in the simulation. The spectral lines of the magnitude, phase, real part and imaginary part are
output signals. In addition there is the option to apply a hanning window on the input signal.
The fourier transformation model has the option to input three or one single signals.

### 1.1 Operation

                             Figure 1.1: Plot operation FFT input and output

The FFT calculation outputs the left half of the spectrum. Therefore it is possible to perform
a new FFT calculation every n/2 values. Up to the first n samples after starting the simulation
the output is set to 0. The first calculation is performed after n samples. All following FFT
calculations are performed after another n/2 samples. The plot on top shows the analyzed
waveform, the one on the bottom displays the magnitude of the frequencies. P1 in the frequency
plot is calculated from the signal in P1 in the time plot. The following equations show the relation
between sampling frequency, FFT size and the output.

                                                       1
                                                Tc =                                             (1)
                                                       fc
<!-- p.5 -->

                                                                 n
                                                 T1 = Tc · n =                                   (2)
                                                                 fc

                                                            fc
                                                   fmax =                                        (3)
                                                            2

                                                         1    fc
                                                  df =      =                                    (4)
                                                         T1   n

The following variables have been used in the equations above:

    • Tc : Clock period
    • fc : Clock frequency
    • n : Number of samples in FFT calculation
    • T1 : Time sampled for one complete fft calculation
    • fmax : Highest frequency in fft calculation
    • df : Delta f of frequency between spectral lines

With the settings used in the plots above:

                                                  fc = 12.8kHz

                                                     n = 256

the calculated values are:

                                                n      256
                                        T1 =       =         = 20ms
                                                fc   12.8kHz

                                                fc   12.8kHz
                                       fmax =      =         = 6.4kHz
                                                2        2

                                                 1      1
                                          df =      =      = 50Hz
                                                 T1   20ms

Therefore a new calculation is completed every 10 ms.

Every time that a spectrum has completed the ready signal is set to 1. Other models using the
FFT output as input value use the ready signal to trigger their calculations. If the ready signal is
shown in a plot it can be used to calculate the time period sampled by the FFT calculation or to
mark the beginning of a new FFT calculation.
<!-- p.6 -->

#### 1.1.1 Calculating the frequency scale from the time scale

                                            dt = t − tstart                                     (5)

                                              i = dt · fc                                       (6)

                                              f = i · df                                        (7)

Calculating the time on the scale for a given frequency:

                                                       f
                                               i=                                               (8)
                                                      df

                                                       i
                                               dt =                                             (9)
                                                      fc

                                            t = tstart + dt                                    (10)

The newly invented variables are:

     • dt : Time difference on time scale between current time and start of current spectrum
     • t : Time
     • i : Index in spectrum
     • tstart : Time at start of current spectrum
     • f : Frequency

### 1.2 Window

There are two different windows for the FFT calculation. These are:

    1. Rectangular (no window)
    2. Hanning window, where the following filter is applied to the input:

                                                           
                                                         2πi
                                       yi = xi 1 − cos
                                                          n

with n = Number of samples in FFT calculation
<!-- p.7 -->

      input_A                          mag_A
                                                                                       mag
      input_B                          mag_B
                                                                                       phase
      input_C                          mag_C               input
                                                                                       re
                                       phase_A             cl           Single Phase
                                                                                       im
                                       phase_B
                                                                                       ready
                                       phase_C
                                       re_A
                     Three Phase
                                       re_B
                                       re_C
                                       im_A
                                       im_B
                                       im_C
      cl                               ready

                                       Figure 2.1: Signal definitions

                                       mag

## 2 Dynamic Simulation

                      phase
      input
                                       re
      cl             Single Phase
The input signals input and cl must always be connected for using the model in the simulation.
input A, input B and input C need not to be connected. Input values not connected are set to 0.

## 3 Example Configuration

### 3.1 Overview

The following example shows a small configuration where the Fast Fourier Transformation model
is used to perform a FFT analysis on a signal. The analyzed signal is created with the Fourier
Source (ElmFsrc) model. The output yo of the Fourier Source is a waveform created from given
harmonic orders and their corresponding amplitudes.
<!-- p.8 -->

                                                                                                       DIgSILENT
              FFT 1 ph:

                                  Clock                      Fast Fourier Transformation

                                                 Output         cl
                                   Clock                                0
                                 ElmClock

                                                                             FFT
                              Fourier Source
                                                                            ElmFft

                                                 yo           input
                                Waveform A                              1
                                 ElmFsrc

                                               Figure 3.1: Block diagram

                                            Table 3.1: Example settings

                                          Object          Variable                         Value
                  Simulation              ComInc          dtemt and dtout emt              5.0e-6 s
                  Clock                   ElmClock        cFreq                            12.8 kHz
                  FFT                     ElmFft          nsamp                            256
                                                          i win                            no window
                  Fourier Source          ElmFsrc         Frequency                        Amplitude
                                                          0                                0.2
                                                          50                               1
                                                          250                              0.2
                                                          350                              0.18
                                                          550                              0.35
                                                          750                              0.15
                                                          1050                             0.085
                                                          1650                             0.1

### 3.2 Frequency <=> Time Scale

To get the ’starting times’ of the spectra plot ’ready’ of the FFT calculation. The output looks like:

For example it is assumed that we want to calculate the frequency of the spectral line around
40.9375ms. From the ready output we get the starting time of the spectrum which is 40.0781ms
in the given example. The time between two consecutive FFT calculations is:
<!-- p.9 -->

                                                                                                          DIgSILENT
            1.25
                                             30.0781 ms                                 40.0781 ms
                                             1.0000                                     1.0000
            1.00

            0.75                                                                        40.9375 ms
                                                                                        0.3500 p.u.

            0.50
                                                                                        41.7187 ms
            0.25                                                                        0.0850 p.u.

            0.00
              25.00               29.00             33.00            37.00     41.00    [ms]      45.00

                                          Figure 3.2: Ready output

 T r = 40.0781ms − 30.0781ms = 10ms
 The FFT is calculated every n2 values. Therefore T1 = 2 · Tr = 2 · 10ms = 20ms and df = T11 =
       1
     20ms = 50Hz

 Time between spectral line of interest and start dt = t − tstart = 40.9375ms − 40.0781ms =
     0.8594ms
 The index of the spectral line is i = dt · fc = 0.8594ms · 12.8kHz = 11
 The frequency of the spectral line around 40.9375ms in the plot is f = i·df = 11·50Hz = 550Hz

It is assumed that we want to calculate the value on the time scale for a given frequency of
1050Hz

                                        f
 The index of the spectral line is i = df = 1050Hz
                                             50Hz = 21

 The difference on the time scale between the spectral line and the start of the FFT is dt = fic =
         21
     12.8kHz = 1.64ms

 The value on the time scale results in t = tstart + dt = 40.0781ms + 1.641ms = 41.719ms
<!-- p.10 -->

### 3.3 Plots

                                                                                                     DIgSILENT
             3.00

             2.00

             1.00

            -0.00

            -1.00

            -2.00

            -3.00
               0.040             0.048                      0.056      0.064   0.072   [s]   0.080
                          FFT Analysis: Input Signal

             1.25

             1.00

             0.75

             0.50

             0.25

            -0.00

            -0.25
               0.040              0.041                     0.042      0.043   0.044   [s]   0.045
                          FFT Analysis: Magnitude / (n/2)

                                                       Figure 3.3: FFT plot
<!-- p.11 -->

## A Parameter Definitions

                           Table A.1: Fast Fourier Transformation Parameters

                                 Parameter   Description          Unit
                                 loc name    Name
                                 nphase      Number of phases
                                 nsamp       Buffer size
                                 I win       Window
