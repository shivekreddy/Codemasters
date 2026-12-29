# PowerFactory 2025 Technical Reference: Voltage Protection (RelUlim, TypUlim)

Source: `TechRef_RelUlim.pdf`, DIgSILENT PowerFactory 2025, 18 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Setting the model parameters (p.4)
  - 2.1 Voltage Protection Type Input (TypUlim) (p.4)
  - 2.2 Voltage Protection Element Input (RelUlim) (p.4)
- 3 Calculation Models (p.5)
  - 3.1 Single-Phase Under-/Overvoltage Model (p.5)
    - 3.1.1 Load Flow and Short-Circuit Calculation (p.6)
    - 3.1.2 RMS and EMT Simulation (p.7)
  - 3.2 3-Phase Under-/Overvoltage Model (p.8)
    - 3.2.1 Load Flow and Short-Circuit Calculation (p.8)
    - 3.2.2 RMS and EMT Simulation (p.10)
  - 3.3 6-Phase Under-/Overvoltage Model (p.11)
    - 3.3.1 Load Flow and Short-Circuit Calculation (p.11)
    - 3.3.2 RMS and EMT Simulation (p.13)
  - 3.4 3-Phase Vector-Shift Model (p.15)
    - 3.4.1 Static calculation (p.15)
    - 3.4.2 Dynamic simulation (p.15)

---
<!-- p.4 -->

## 1 General Description

The Voltage Protection Model is a function for detecting :

    • overvoltages,
    • undervoltages and
    • vector jumps.

The Model can be configured with the Voltage Protection Type (TypeUlim) and the Voltage
Protection Element (RelUlim).

## 2 Setting the model parameters

### 2.1 Voltage Protection Type Input (TypUlim)

The Parameter IEC Symbol (t:sfiec) and ANSI Symbol (t:sfansi) allow the insertion of standard
symbols for documentation purposes. A list of possible symbols is available, but any other
symbol can also be entered.

With the parameter Function (t:ifunc), the user can select one of the following functions:

    • Undervoltage
    • Overvoltage
    • Vector Shift

If the selected function is “Undervoltage” or “Overvoltage”, the range and unit for the voltage
setting can be entered in the voltage field (t:rUset and t:iunitu). Additionally the range and unit
for the Time Delay can be entered (t:rTdel and t:iunitt). If the selected function is “Vector Shift”,
only one range for the delta angle in degrees can be entered (t:rUang). The “Vector Shift” does
not require a time delay.

The number and the type of the input quantities processed can be selectet using the parameter
Type (t:itype). The models for the different types are shown in section 3.

For all types except “Voltage (6ph)”, the reference voltage can be selected between “Unom” and
“Unom / sqrt(3)” with the selection list based on (t:puBaseV ).

### 2.2 Voltage Protection Element Input (RelUlim)

For the function “Undervoltage” or “Overvoltage” the voltage threshold and the time delay can
be set using the Voltage (e:Uset) and the Time Delay (c:Tdel). If the Function “Vector Shift”, the
angular threshold can be set using the Delta Angle (e:Uang).

If the measurement type (t:ityp) is “Voltage (6ph)”, the desired input voltages (phase-phase or
phase-earth) can be selected. The leading unit of the pickup voltage is the specification of the
type TypUlim. The values of the other units are calculated with the nominal voltage and the
transmission ratio.
<!-- p.5 -->

                                                        Usec.V
                                              Up.u. =
                                                        Unom

                                             Usec.V = Up.u. · Unom                              (1)

                                                        Upri.V
                                                tVT =
                                                        Usec.V

      Where is:

           Up.u. is the Voltage in [p.u.].

           Unom is the nominal Voltage in [V].

           Upri.V is the rated primary voltage of the connected voltage transformer in [V].

           Usec.V is the rated secondary voltage of the connected voltage transformer in [V].

           tVT is the transmission ratio of the connected voltage transformer.

## 3 Calculation Models

Depending on the combination of selected measurement Type and Function, four different cal-
culation models are available. Please see the following sections for more information about the
models and the relevant combinations for each. “Undervoltage” and “Overvoltage” are imple-
mented in the following models:

    • Single-Phase Under-/Overvoltage Model,
    • 3-Phase Under-/Overvoltage Model or
    • 6-Phase Under-/Overvoltage Model.

“Vector Shift” is only available as a 3-phase model.

### 3.1 Single-Phase Under-/Overvoltage Model

The Single-Phase Under-/Overvoltage Model is used for the following types:

    • “Voltage (1ph)”
    • “Earth Voltage (3*U0)”
    • “Negative Sequence (U2)”

    • “Positive Sequence (U1)”
<!-- p.6 -->

#### 3.1.1 Load Flow and Short-Circuit Calculation

Figure 3.1 shows the Single-Phase Under-/Overvoltage Model for use in Load Flow and Short-
Circuit Calculation.

Figure 3.1: Logic scheme of the Single-Phase Under-/Overvoltage Model for use in Load Flow
and Short-Circuit Calculations

The detection of undervoltage and overvoltage is calculated as:
                                          (
                                                   Ts, for wUabs ≤ Usetr
                Undervoltage:     Start =
                                            9999.999, for wUabs > Usetr

                                                     (                                   (2)
                                                              Ts, for    wUabs ≥ Usetr
                     Overvoltage:          Start =
                                                         9999.999, for   wUabs < Usetr

     Where:

           Usetr is the Voltage Pickup.

           Ts is the Pickup Time in [s].

The Starting Time (s:y s) and the Tripping Time (s:yout) is calculated as:

                            y s = max(wsup, Start)

                                   (
                                        (y s + Tdel), for     (y s + Tdel) < iblock      (3)
                          yout =
                                           9999.999, for      (y s + Tdel) ≥ iblock

     Where:

           Tdel is the Time Delay in [s].

Table 3.1: Input/output signals of the Single-Phase Under-/Overvoltage Model for use in Load
Flow and Short-Circuit Calculations

                       Signal           Description                       Unit    Type
                       wsup             Supervising Signal                s       IN
                       wUabs            Voltage, Magnitude                sec.V   IN
                       iblock           Blocking Input                    s       IN
                       ys               Starting                          s       OUT
                       yout             Tripping Time                     s       OUT
<!-- p.7 -->

Table 3.2: Parameters of the Single-Phase Under-/Overvoltage Model for use in Load Flow and
Short-Circuit Calculations

                       Parameter        Description                                Unit
                       uabs             Voltage, Magnitude                         p.u.
                       Uabs             Voltage, Magnitude                         sec.V
                       Upabs            Voltage, Magnitude                         pri.V

#### 3.1.2 RMS and EMT Simulation

The Figure 3.2 shows the Single-Phase Under-/Overvoltage Model for RMS and EMT Simula-
tions.

Figure 3.2: Logic scheme of the Single-Phase Under-/Overvoltage Model for RMS and EMT
Simulations

The internal Start of undervoltage and overvoltage is calculated as:
                                              (
                                                 1, for wUabs ≤ Usetr
                     Undervoltage:    Start =
                                                 0, for wUabs > Usetr

                                                         (                                          (4)
                                                             1, for    wUabs ≥ Usetr
                         Overvoltage:          Start =
                                                             0, for    wUabs < Usetr

In the RMS and EMT Simulation the Start can fall back with internal Reset. It is calculated as:
                                                    (
                                                       1, for wUabs ≥ Usetr · Kr
        Undervoltage (with Kr ≤ 100 %):   Reset =
                                                       0, for wUabs < Usetr · Kr

                                                                 (                                  (5)
                                                                      1, for   wUabs ≤ Usetr · Kr
            Overvoltage (with Kr ≥ 100 %):             Reset =
                                                                      0, for   wUabs > Usetr · Kr

     Where:

           Usetr is the Voltage Pickup.

           Kr is the Reset Ratio.
<!-- p.8 -->

The starting signal (s:y s) and the tripping signal (s:yout) is calculated as:

                                         y s = wsup ∧ ¬ (¬ Start ∨ Reset)
                                                                                            (6)
                                        yout = y s ∧ ¬ iblock

Table 3.3: Input/output signals of the Single-Phase Under-/Overvoltage Model for RMS and
EMT Simulations

                       Signal            Description                   Unit    Type
                       wsup              Supervising Signal                    IN
                       wUabs             Voltage, Magnitude            sec.V   IN
                       iblock            Blocking Input                        IN
                       ys                Starting                              OUT
                       yout              Tripping                              OUT

Table 3.4: Parameters of the Single-Phase Under-/Overvoltage Model for RMS and EMT Simu-
lations

                       Parameter         Description                           Unit
                       Ttrip             Tripping Time                         s
                       uabs              Voltage, Magnitude                    p.u.
                       Uabs              Voltage, Magnitude                    sec.V
                       Upabs             Voltage, Magnitude                    pri.V

### 3.2 3-Phase Under-/Overvoltage Model

This model is used for the Type “Voltage 3ph”. The structure of the 3-phase model is similar to
that of the single-phase model.

#### 3.2.1 Load Flow and Short-Circuit Calculation

The Figure 3.3 shows the structure of the 3-Phase Under-/Overvoltage Model for use in Load
Flow and Short-Circuit Calculations.
<!-- p.9 -->

Figure 3.3: Logic scheme of 3-Phase Under-/Overvoltage Model for use in Load Flow and Short-
Circuit Calculations

The starting signals (s:y X ) and corresponding to tripping signals (s:yout X ) are calculated as:

                   y X = max(wsup, wsup X, Start X)

                           (
                               (y X + Tdel), for       (y n + Tdel) < min(iblock, iblock X)    (7)
               yout X =
                                   9999.999, for       (y X + Tdel) ≥ min(iblock, iblock X)

     Where:

           Tdel is the Time Delay in [s].

The phase combination signals are calculated as:

                                         y s = min(y A, y B, y C)

                                        yout = min(yout A, yout B, yout C)
                                                                                               (8)

                                   yallout = max(yout A, yout B, yout C)

Table 3.5: Input/output signals of the 3-Phase Under-/Overvoltage Model for use in Load Flow
and Short-Circuit Calculations

                       Signal           Description                      Unit    Type
                       wsup             Supervising Signal               s       IN
                       wsup A           Supervising Signal A             s       IN
                       wsup B           Supervising Signal B             s       IN
                       wsup C           Supervising Signal C             s       IN
                       wUabs A          Voltage, Magnitude A             sec.V   IN
                       wUabs B          Voltage, Magnitude B             sec.V   IN
                       wUabs C          Voltage, Magnitude C             sec.V   IN
<!-- p.10 -->

Table 3.5: Input/output signals of the 3-Phase Under-/Overvoltage Model for use in Load Flow
and Short-Circuit Calculations

                       Signal           Description            Unit   Type
                       iblock           Blocking Input         s      IN
                       iblock A         Blocking Input A       s      IN
                       iblock B         Blocking Input B       s      IN
                       iblock C         Blocking Input C       s      IN
                       ys               Starting (OR)          s      OUT
                       yA               Starting A             s      OUT
                       yB               Starting B             s      OUT
                       yC               Starting C             s      OUT
                       yout             Tripping Time (OR)     s      OUT
                       yout A           Tripping Time A        s      OUT
                       yout B           Tripping Time B        s      OUT
                       yout C           Tripping Time C        s      OUT
                       yallout          Tripping Time (AND)    s      OUT

Table 3.6: Parameters of the 3-Phase Under-/Overvoltage Model for use in Load Flow and
Short-Circuit Calculations

                       Parameter        Description                   Unit
                       uabs:A           Voltage, Magnitude A          p.u.
                       uabs:B           Voltage, Magnitude B          p.u.
                       uabs:C           Voltage, Magnitude C          p.u.
                       Uabs:A           Voltage, Magnitude A          sec.V
                       Uabs:B           Voltage, Magnitude B          sec.V
                       Uabs:C           Voltage, Magnitude C          sec.V
                       Upabs:A          Voltage, Magnitude A          pri.V
                       Upabs:B          Voltage, Magnitude B          pri.V
                       Upabs:C          Voltage, Magnitude C          pri.V

#### 3.2.2 RMS and EMT Simulation

The Figure 3.4 shows the structure of the 3-Phase Under-/Overvoltage Model for RMS and EMT
Simulations.

Figure 3.4: Logic scheme of the 3-Phase Under-/Overvoltage Model for RMS and EMT Simula-
tions
<!-- p.11 -->

The starting signals (s:y X ) and tripping signals (s:yout X ) is calculated for every Phase X is
as:
                               y X = wsup ∧ wsup X ∧ ¬(¬Start X ∨ Reset X)
                                                                                              (9)
                           yout X = y X ∧ ¬iblock ∧ ¬iblock X

Table 3.7: Input/output signals of the 3-Phase Under-/Overvoltage Model for RMS and EMT
Simulations

                       Signal           Description                 Unit    Type
                       wsup             Supervising Signal                  IN
                       wsup A           Supervising Signal A                IN
                       wsup B           Supervising Signal B                IN
                       wsup C           Supervising Signal C                IN
                       wUabs A          Line Voltage, Magnitude A   sec.V   IN
                       wUabs B          Line Voltage, Magnitude B   sec.V   IN
                       wUabs C          Line Voltage, Magnitude C   sec.V   IN
                       iblock           Blocking Input                      IN
                       iblock A         Blocking Input A                    IN
                       iblock B         Blocking Input B                    IN
                       iblock C         Blocking Input C                    IN
                       ys               Starting (OR)                       OUT
                       yA               Starting A                          OUT
                       yB               Starting B                          OUT
                       yC               Starting C                          OUT
                       yout             Tripping (OR)                       OUT
                       yout A           Tripping A                          OUT
                       yout B           Tripping B                          OUT
                       yout C           Tripping C                          OUT
                       yallout          Tripping (AND)                      OUT

Table 3.8: Parameters of the 3-Phase Under-/Overvoltage Model for RMS and EMT Simulations

                       Parameter        Description                         Unit
                       Ttrip            Tripping Time                       s
                       Ttripall         Tripping Time (AND)                 s
                       Ttripp:A         Tripping Time A                     s
                       Ttripp:B         Tripping Time B                     s
                       Ttripp:C         Tripping Time C                     s
                       uabs:A           Voltage, Magnitude A                p.u.
                       uabs:B           Voltage, Magnitude B                p.u.
                       uabs:C           Voltage, Magnitude C                p.u.
                       Uabs:A           Voltage, Magnitude A                sec.V
                       Uabs:B           Voltage, Magnitude B                sec.V
                       Uabs:C           Voltage, Magnitude C                sec.V
                       Upabs:A          Voltage, Magnitude A                pri.V
                       Upabs:B          Voltage, Magnitude B                pri.V
                       Upabs:C          Voltage, Magnitude C                pri.V

### 3.3 6-Phase Under-/Overvoltage Model

The 6-Phase Under-/Overvoltage Model is used for the Type “Voltage (6ph)”. Functionally the
model is identical to the 3-Phase Under-/Overvoltage Model, but depending on the usedLoop
setting, either the line-ground or line-line voltages are used as voltage inputs.

#### 3.3.1 Load Flow and Short-Circuit Calculation

The Figure 3.5 shows the structure of the 6-Phase Under-/Overvoltage Model for use in Load
Flow and Short-Circuit Calculations.
<!-- p.12 -->

Figure 3.5: Logic scheme of 6-Phase Under-/Overvoltage Model for use in Load Flow and Short-
Circuit Calculations

Table 3.9: Input/output signals of the 6-Phase Under-/Overvoltage Model for use in Load Flow
and Short-Circuit Calculations

                       Signal           Description                        Unit    Type
                       wsup             Supervising Signal                 s       IN
                       wsup A           Supervising Signal A               s       IN
                       wsup B           Supervising Signal B               s       IN
                       wsup C           Supervising Signal C               s       IN
                       wUabs A          Line-Ground Voltage, Magnitude A   sec.V   IN
                       wUlabs A         Line-Line Voltage, Magnitude A     sec.V   IN
                       wUabs B          Line-Ground Voltage, Magnitude B   sec.V   IN
                       wUlabs B         Line-Line Voltage, Magnitude B     sec.V   IN
                       wUabs C          Line-Ground Voltage, Magnitude C   sec.V   IN
                       wUlabs C         Line-Line Voltage, Magnitude C     sec.V   IN
                       iblock           Blocking Input                     s       IN
                       iblock A         Blocking Input A                   s       IN
                       iblock B         Blocking Input B                   s       IN
                       iblock C         Blocking Input C                   s       IN
                       ys               Starting (OR)                      s       OUT
                       yA               Starting A                         s       OUT
                       yB               Starting B                         s       OUT
                       yC               Starting C                         s       OUT
                       yout             Tripping Time (OR)                 s       OUT
                       yout A           Tripping Time A                    s       OUT
                       yout B           Tripping Time B                    s       OUT
                       yout C           Tripping Time C                    s       OUT
                       yallout          Tripping Time (AND)                s       OUT

Table 3.10: Parameters of the 6-Phase Under-/Overvoltage Model for use in Load Flow and
Short-Circuit Calculations

                       Parameter        Description                                Unit
                       uabs:A           Voltage, Magnitude A                       p.u.
                       uabs:B           Voltage, Magnitude B                       p.u.
                       uabs:C           Voltage, Magnitude C                       p.u.
                       Uabs:A           Voltage, Magnitude A                       sec.V
                       Uabs:B           Voltage, Magnitude B                       sec.V
                       Uabs:C           Voltage, Magnitude C                       sec.V
                       Upabs:A          Voltage, Magnitude A                       pri.V
                       Upabs:B          Voltage, Magnitude B                       pri.V
<!-- p.13 -->

Table 3.10: Parameters of the 6-Phase Under-/Overvoltage Model for use in Load Flow and
Short-Circuit Calculations

                       Parameter        Description                           Unit
                       Upabs:C          Voltage, Magnitude C                  pri.V

#### 3.3.2 RMS and EMT Simulation

The Figure 3.6 shows the structure of the 6-Phase Under-/Overvoltage Model for RMS and EMT
Simulations.

Figure 3.6: Logic scheme of the 6-Phase Under-/Overvoltage Model for RMS and EMT Simula-
tions

Table 3.11: Input/output signals of the 6-Phase Under-/Overvoltage Model for RMS and EMT
Simulations

                    Signal         Description                        Unit    Type
                    wsup           Supervising Signal                         IN
                    wsup A         Supervising Signal A                       IN
                    wsup B         Supervising Signal B                       IN
                    wsup C         Supervising Signal C                       IN
                    wUabs A        Line-Ground Voltage, Magnitude A   sec.V   IN
                    wUlabs A       Line-Line Voltage, Magnitude A     sec.V   IN
                    wUabs B        Line-Ground Voltage, Magnitude B   sec.V   IN
                    wUlabs B       Line-Line Voltage, Magnitude B     sec.V   IN
                    wUabs C        Line-Ground Voltage, Magnitude C   sec.V   IN
                    wUlabs C       Line-Line Voltage, Magnitude C     sec.V   IN
                    iblock         Blocking Input                             IN
                    iblock A       Blocking Input A                           IN
                    iblock B       Blocking Input B                           IN
                    iblock C       Blocking Input C                           IN
                    ys             Starting (OR)                              OUT
                    yA             Starting A                                 OUT
                    yB             Starting B                                 OUT
                    yC             Starting C                                 OUT
                    yout           Tripping (OR)                              OUT
                    yout A         Tripping A                                 OUT
                    yout B         Tripping B                                 OUT
                    yout C         Tripping C                                 OUT
                    yallout        Tripping (AND)                             OUT
<!-- p.14 -->

Table 3.12: Parameters of the 6-Phase Under-/Overvoltage Model for RMS and EMT Simula-
tions

                    Parameter      Description                    Unit
                    Ttrip          Tripping Time                  s
                    Ttripall       Tripping Time (AND)            s
                    Ttripp:A       Tripping Time A                s
                    Ttripp:B       Tripping Time B                s
                    Ttripp:C       Tripping Time C                s
                    uabs:A         Voltage, Magnitude A           p.u.
                    uabs:B         Voltage, Magnitude B           p.u.
                    uabs:C         Voltage, Magnitude C           p.u.
                    Uabs:A         Voltage, Magnitude A           sec.V
                    Uabs:B         Voltage, Magnitude B           sec.V
                    Uabs:C         Voltage, Magnitude C           sec.V
                    Upabs:A        Voltage, Magnitude A           pri.V
                    Upabs:B        Voltage, Magnitude B           pri.V
                    Upabs:C        Voltage, Magnitude C           pri.V
<!-- p.15 -->

### 3.4 3-Phase Vector-Shift Model

When in the Function ifunc combo box the Vector shift item has been set, the block monitors the
angle of the phase voltages and trips when the variation of the angle of phases is greater than
the Delta Angle rUang parameter value. This model has been developed to be used running
an EMT simulation, but it can be also used running a RMS simulation or a SHC calculation.
The algorithm is also slightly different in the static calculation (short circuit calculation) to the
dynamic simulation (RMS and EMT).

#### 3.4.1 Static calculation

In the short circuit calculation, except the angular differences calculated at the short circuit
time, the only other data available are the load flow data. For this reason the angle variation is
calculated as the difference between the angles calculated running the load flow and the angles
calculated running the short circuit calculation. If the angle variation of all phases is greater than
the Delta Angle rUang parameter value then a Vector shift is detected and the block trips

#### 3.4.2 Dynamic simulation

The RMS/EMT algorithm calculates the angular difference between the actual voltage angles
and the angles measured a cycle and an half cycle before the actual simulation time. If at least
5 of these 6 angular differences are greater than the Delta Angle rUang parameter value then a
Vector shift is detected and the block trips.

         Table 3.13: Input/output signals of 3 phase Vector Shift element (CalUvecshift)

                       Signal           Description                      Unit    Type
                       wsup             Supervising Signal                       IN
                       wsup A           Supervising Signal A                     IN
                       wsup B           Supervising Signal B                     IN
                       wsup C           Supervising Signal C                     IN
                       wUr A            Phase A voltage real part        sec.V   IN
                       wUi A            Phase A voltage imaginary part   sec.V   IN
                       wUr B            Phase B voltage real part        sec.V   IN
                       wUi B            Phase B voltage imaginary part   sec.V   IN
                       wUr C            Phase C voltage real part        sec.V   IN
                       wUi C            Phase C voltage imaginary part   sec.V   IN
                       clock            Clock signal                             IN
                       iblock           Blocking Input                           IN
                       iblock A         Blocking Input A                         IN
                       iblock B         Blocking Input B                         IN
                       iblock C         Blocking Input C                         IN
                       ys               Starting (OR)                            OUT
                       yA               Starting A                               OUT
                       yB               Starting B                               OUT
                       yC               Starting C                               OUT
                       yout A           Tripping A                               OUT
                       yout B           Tripping B                               OUT
                       yout C           Tripping C                               OUT
                       yallout          Tripping (AND)                           OUT

              Table 3.14: Parameters of 3 phase Vector Shift element (CalUvecshift)

                       Parameter        Description                              Unit
                       Ttripall         Tripping Time (AND)                      s
                       Ttripp:A         Tripping Time A                          s
                       Ttripp:B         Tripping Time B                          s
<!-- p.16 -->

              Table 3.14: Parameters of 3 phase Vector Shift element (CalUvecshift)

                       Parameter        Description                    Unit
                       Ttripp:C         Tripping Time C                s
