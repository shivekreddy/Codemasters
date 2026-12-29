# PowerFactory 2025 Technical Reference: Impulse Source (ElmImpulse)

Source: `TechRef_Impulse.pdf`, DIgSILENT PowerFactory 2025, 12 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow Analysis (p.5)
  - 2.1 AC Load Flow (p.5)
    - 2.1.1 Unbalanced Calculations (p.5)
  - 2.2 Calculation parameters (p.5)
- 3 EMT-Simulation (p.6)
  - 3.1 Waveform description (p.6)
    - 3.1.1 Heidler and IEC 62305-1 waveforms (p.6)
    - 3.1.2 Double-Exponential waveform (p.7)
    - 3.1.3 Cigre waveform (p.7)
  - 3.2 Triggering of the Impulse Source (p.8)
  - 3.3 Signals of the EMT model (p.9)
  - 3.4 Calculation parameters of the EMT model (p.9)
- 4 References (p.10)

---
<!-- p.4 -->

## 1 General Description

A lightning strike can cause damage or affect an electrical installation and persons. In order
to make studies regarding protection of electric-power lines or other electrical installation it is
important to have a model of a lightning strike.

The Impulse Source element (ElmImpulse) is used to represent a lightning strike current wave-
form. It is modelled in PowerFactory as a current impulse source. It is a single-phase, single-
port element and it can be connected to any AC Terminal.

The Impulse Source element is relevant mainly for EMT (instantaneous values) simulations and
for Unbalanced Load Flow calculations.

The ElmImpulse supports four different current impulse waveforms:

    • Waveform according to the IEC 62305-1 standard,

    • Heidler waveform,
    • Double-Exponential waveform,
    • Cigre waveform.

The equations and parameters of the different waveforms are documented in the following sec-
tions.
<!-- p.5 -->

## 2 Load Flow Analysis

The ElmImpulse element is a single-phase element and therefore it is only being considered for
unbalanced AC Load Flow calculations.

### 2.1 AC Load Flow

#### 2.1.1 Unbalanced Calculations

The equivalent circuit of the model valid for the Load Flow calculations is depicted in Figure 2.1.

                                                            iS (t )
                              C            G            uS (t )

                     Figure 2.1: DIgSILENT Impulse Source Load Flow model

From Figure 2.1 can be seen that the model only consists of two internal parameters (capaci-
tance Ci and conductance Gi ). The model has been introduced to the Unbalanced Load Flow
calculation so that the EMT simulation can be initialised properly.

The default values of the internal parameters are zero which, in this case, makes the element an
ideal source. If the values are set to zero, there will be no current contribution from the Impulse
Source for the Unbalanced Load Flow calculation.

### 2.2 Calculation parameters

The calculation parameters used in the load flow model are presented in Table 2.1.

                         Table 2.1: Calculation parameters (AC Load Flow)

                Name          Symbol      Unit     Description
                Gi            Gi          S        Internal conductance
                Ci            Ci          F        Internal capacitance
<!-- p.6 -->

## 3 EMT-Simulation

The equivalent circuit of the EMT model is depicted in Figure 3.1. As in the Unbalanced Load
Flow calculation, the current source will be ideal if the internal parameters Ci and Gi are set to
zero.

                                                                         iS (t )

                        i (t )           C            G            uS (t )

                                 Figure 3.1: Impulse Source EMT model

As already mentioned in Section 1, the user can select between three different waveforms as
described in the following subsection.

### 3.1 Waveform description

#### 3.1.1 Heidler and IEC 62305-1 waveforms

The Heidler waveform is implemented according to [3] and is described by Equation (1):

                                         I   (t/τ1 )n
                                    i=     ·            · exp(−t/τ2 )                          (1)
                                         k 1 + (t/τ1 )n

where:

    • I is the peak current in kA (it can also be negative);
    • k is the correction factor for the peak current;
    • t is the time;

    • τ1 is the front time constant in µs;
    • τ2 is the tail time constant in µs;
    • n is the exponent or steepness factor.

The IEC 62305-1 waveform is implemented in PowerFactory according to [1] in which lightning
current time functions are presented. The IEC 62305-1 current waveform is defined in Equation
(2).

                                         I   (t/τ1 )10
                                    i=     ·             · exp(−t/τ2 )                         (2)
                                         k 1 + (t/τ1 )10
<!-- p.7 -->

Basically, the IEC 62305-1 waveform is equal to the Heidler waveform if the steepness factor n
is set to 10.

The default parameters of the Heidler/IEC 62305-1 source correspond to the LPLI (Lightning
Protection Level) parameters given in [1]. If the values of the internal variables Ci and Gi of the
model are set to 0 (default values), the Heidler/IEC 62305-1 source is an ideal source.

#### 3.1.2 Double-Exponential waveform

The Double-Exponential waveform is implemented according to [4] and [5] and is described by
Equation (3):
                                  I                    
                              i = · exp−t/τ2 − exp−t/τ1                                 (3)
                                  k

where:

    • I is the peak current in kA (it can also be negative);
    • k is the correction factor for the peak current;
    • t is the time;
    • τ1 is the front time constant in µs;
    • τ2 is the tail time constant in µs.

The disadvantages of the Double-Exponential function are that the current starts at maximum
steepness and the introduction of a discontinuity at time t = 0.

#### 3.1.3 Cigre waveform

The Cigre waveform is implemented according to [2].

The current front is described by Equation (4).

                                            i = Ac · t + Bc · tnc                               (4)

where:

    • nc is an exponent calculated as:

                                     nc = 1 + 2 · (sN − 1) · (2 + 1/sN )                        (5)

    • sN is calculated using the maximum steepness and the front time constant as:
                                                                τ1
                                                  sN = Sm ·                                     (6)
                                                                I0

    • tnc is calculated as:
                                                                3 · s2N
                                             tnc = 0.6 · τ1 ·                                   (7)
                                                                1 + s2N
<!-- p.8 -->

    • t is the simulation time in [µs].

    • Ac is a constant calculated as:
                                                                      
                                              1           I0
                                      Ac =        · 0.9 ·     · nc − Sm                         (8)
                                           nc − 1         tnc

    • Bc is a constant calculated as:
                                            1
                                   Bc =         · (nc − 1) · (Sm · tnc − 0.9 · I0)              (9)
                                          tnncc

The current tail is described by Equation (10).
                                                  t − tnc                        t − tnc
                                                            !                              !
                                              −                              −
                              i = I1c · exp         t1c         −I2c · exp         t2c         (10)

where:

    • t1c is a time constant calculated as:
                                                                τ2 − tnc
                                                     t1c =                                     (11)
                                                                 ln(2)

    • t2c is a time constant calculated as:
                                                                     I0
                                                     t2c = 0.1 ·                               (12)
                                                                     Sm

    • I1c is a constant calculated as:
                                                                          
                                                t1c · t2c              I0
                                       I1c =              · Sm + 0.9 ·                         (13)
                                               t1c − t2c               t2c

    • I2c is a constant calculated as:
                                                                        
                                              t1c · t2c              I0
                                       I2c =            · Sm + 0.9 ·                           (14)
                                             t1c − t2c               t1c

### 3.2 Triggering of the Impulse Source

The ElmImpulse can be triggered by the trigger signal. Depending on this signal, the element
can operate in two different states as shown in Table 3.1.

                        Table 3.1: ElmImpulse Triggering (EMT-Simulation)

                                          State         Threshold
                                          On           trigger > 0.5
                                          Off          trigger < 0.5

Using the trigger signal, the user can manually turn the output of the Impulse Source on or off.
<!-- p.9 -->

### 3.3 Signals of the EMT model

The signals used in the EMT model are presented in Table 3.2.

                               Table 3.2: Signals (EMT-Simulation)

           Name          Symbol     Unit   Type       Description
           trigger                         IN         Triggers the model on/off

### 3.4 Calculation parameters of the EMT model

The calculation parameters used in the EMT model are presented in Table 3.3.

                        Table 3.3: Calculation parameters (EMT-Simulation)

        Name            Symbol      Unit   Description
        I0              I0          kA     Peak current
        k                                  Correction factor for the peak current
        tau1            τ1          s      Front time constant
        tau2            τ2          s      Tail time constant
        n                                  Exponent or Steepness factor
        Gi              Gi          S      Internal conductance
        Ci              Ci          F      Internal capacitance
        nc              nc                 CIGRE waveform exponent
        tn c            tnc         µs     CIGRE waveform time constant
        Ac              Ac                 CIGRE waveform coefficient
        B c             Bc                 CIGRE waveform coefficient
        B c             Bc                 CIGRE waveform coefficient
        t1 c            t1c         µs     CIGRE waveform time constant
        t2 c            t2c         µs     CIGRE waveform time constant
        I1 c            I1c         kA     CIGRE waveform current constants
        I2 c            I2c         kA     CIGRE waveform current constants
<!-- p.10 -->

## 4 References

[1] IEC 62305-1 protection against lightning - part 1: General principles.
[2] GUIDE TO PROCEDURES FOR ESTIMATING THE LIGHTNING PERFORMANCE OF
    TRANSMISSION LINES. Technical report, CIGRE, 1991.
[3] F. Heidler and J. M. Cvetic. A Class of Analytical Functions to study the Lightning Effects
    associated with the Current Front. ETEP, 12(2), March/April 2002.

[4] F. Heidler, J. M. Cvetic, and B.V Stanic. Calculation of Lightning Current Parameters. IEEE
    Transactions on Power Delivery, 14(2), April 1999.
[5] F. Heidler, W. Zischank, Z. Flisowski, Ch. Bouquegneau, and C. Mazzetti. Parameters of
    Lightning Current given in IEC 62305 - Background, Experience and Outlook. In 29th Inter-
    national Conference on lightning protection, 2008.
