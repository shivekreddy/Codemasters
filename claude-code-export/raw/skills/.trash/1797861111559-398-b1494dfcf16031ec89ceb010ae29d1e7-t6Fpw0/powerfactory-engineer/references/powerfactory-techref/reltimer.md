# PowerFactory 2025 Technical Reference: Timer (RelTimer, TypTimer)

Source: `TechRef_RelTimer.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Features & User interface (p.5)
  - 2.1 Timer (RelTimer) (p.5)
    - 2.1.1 Basic data (p.5)
    - 2.1.2 Description (p.5)
  - 2.2 Timer Type(TypTimer) (p.6)
- 3 Integration in the relay scheme (p.8)
- 4 Logic (p.9)
  - 4.1 Simple timer (p.9)
    - 4.1.1 Single phase (p.9)
    - 4.1.2 Three phase (p.9)
  - 4.2 Timer with OR Logic (p.10)
    - 4.2.1 Single phase (p.10)
    - 4.2.2 Three phase (p.10)
  - 4.3 Timer with AND Logic (p.11)
    - 4.3.1 Single phase (p.11)
    - 4.3.2 Three phase (p.11)
  - 4.4 Timer with AND and OR logic (p.12)
    - 4.4.1 Single phase (p.12)
    - 4.4.2 Three phase (p.12)
  - 4.5 Timer as a Flip-Flop (p.13)
    - 4.5.1 Single phase (p.13)
    - 4.5.2 Three phase (p.13)
- A Parameter Definitions (p.14)
  - A.1 Timer Type (TypTimer ) (p.14)
  - A.2 Timer Element (RelTimer) (p.14)
- B Signal Definitions (p.14)
  - B.1 Single phase (p.14)
  - B.2 Three phase (p.14)

---
<!-- p.5 -->

## 1 General Description

The Timer “RelTimer” block implements one of the following logic:

    • A timer applied to a single input signal.

    • A timer applied to the output of an OR logic or of an AND logic combining two input signals.
    • A flip-flop.

The Timer “RelTimer” block is operational during short circuit, load flow and RMS/EMT simula-
tions.

## 2 Features & User interface

### 2.1 Timer (RelTimer)

The user can change the block settings using the “Timer” dialogue (“RelTimer” class). The
dialogue consists of two tab pages: Basic Data, and Description. The main settings are located
in the Basic Data tab page.

#### 2.1.1 Basic data

The “Basic Data” dialogue contains the following controls:

    • An editbox which allows to insert a name to identify the Timer.
    • A pointer to a “Timer type” object which defines the timer type and the time delay range.

    • A check box to disable the timer.
    • An graphical control which allows to define the timer time delay.

The block can be disabled using the “Out of service” check box. The time delay can be set using
the “Time Setting” control (“Tdelay” parameter). The “Time Setting” control is a combo box if a
range of discrete values has been defined in the “Timer Type” dialogue or otherwise an edit box.

#### 2.1.2 Description

The Description tab page can be used to insert some information to identify the Timer protective
element (both with a generic string and with an unique textual string similar to the Foreign Key
approach used in the relational databases) and to identify the source of the data used to create
it.
<!-- p.6 -->

### 2.2 Timer Type(TypTimer)

The Timer block main characteristics must be configured in the “Timer Type” dialogue (TypTimer
class). The dialogue consists of an unique page.

The block can be configured as a 3phase or a single phase timer using the “Phases” combo
box (“nphase” parameter). The underlying types are:

    • CalTimer (3 phase timer logic)
    • CalTimer1p (a single phase timer logic)

The time delay range and unit can be set using the “Time Setting Range” (“rTdelay” parameter)
and the unit combo box (“iunit” parameter).
The timer logic can set using the “Type” combo box (“iresetdel” parameter) as:

    • Set delay
    • Output Hold Time
    • Reset delay

When the Set delay logic has been selected, the block creates a delay between the input setting
time and the output signal setting time.

The typical behaviour of Timer block set as Set Delay is showed in Figure 2.1.

               Figure 2.1: Behaviour of a Timer (“RelTimer” class) set as Set Delay

In the example the input starting signal is set at t1 ; the block output signal is set at t2 = t1 +tdelay
and reset at t3 , without any delay when the input starting signal goes to zero. The t5 − t4 time
difference is smaller than tdelay and the block output signal status doesn’t have the time to be
set.

The Min Holding time logic creates a delay between the input setting time and the output signal
resetting time. No delay is created between the input setting time and the output signal setting
time.
<!-- p.7 -->

The typical behaviour of Timer block set as Min Holding time is showed in Figure 2.2.

           Figure 2.2: Behaviour of a Timer (“RelTimer” class) set as Min Holding time

In the example the input starting signal is set at t1 ; the block output signal is also set at t1 ,
without any delay with the input starting signal, and is reset at t4 = t1 + tdelay. The input
starting signal resets between t2 and t3 but it doesn’t affect the delay applied to the output
signal reset. The block output signal reset even if the input starting signal is on.

The Reset delay logic creates a delay between the input resetting time and the output signal
resetting time.
The typical behaviour of Timer “RelTimer ” block set as Reset Delay is showed in Figure 2.3.

             Figure 2.3: Behaviour of a Timer (“RelTimer” class) set as Reset Delay

In the example the input starting signal is set at t1 , is reset at t2 , is set at t3 and is reset at t4 ;
the block output signal is also set at t1 , without any delay with the input starting signal, and is
reset with a T delay time after the last reset at t5 = t4 + T delay. The t3 − t2 time difference is
smaller than T delay and the block output signal doesn’t have the time to be reset.
<!-- p.8 -->

## 3 Integration in the relay scheme

The Timer “RelTimer” type class name is TypTimer. The Timer dialogue class name is RelTimer
. As already shown, there are two main versions of the block: a single phase and a three phase
version. The number and the name of the input signals depends only upon which of these
versions is used. The typical connection of a Timer block is in a distance protection scheme: a
timer is located between each distance trip zone and the output block. The typical connection
of a single phase Timer “RelTimer ” block is showed in Figure 3.1.

 Figure 3.1: DIgSILENT Typical connection scheme of a single phase Timer “RelTimer” block.

If the relay model implements a single phase trip scheme a 3 phases timer block will be used.
The connections associated with a three phase Timer “RelTimer” block are quite similar. The
main difference is that an input signal for each phase is included.

Figure 3.2:    DIgSILENT Typical connection scheme of a three phase directional
Timer “RelTimer” block with OR logic.
<!-- p.9 -->

## 4 Logic

### 4.1 Simple timer

To implement a simple timer the block starting signal (“wstart”) must be used as input signal.
The block output “yout” is equal to input signal plus the timer block time delay (“Tdelay” variable).
This logic can represented by the following simple relation: yout = wstart + T delay

#### 4.1.1 Single phase

                       Figure 4.1: The Single Phase Timer logic (CalTimer1p)

#### 4.1.2 Three phase

The three phase logic is identical to the single phase logic and is simply duplicated for each
phase.

                         Figure 4.2: The Three Phase Timer logic (CalTimer)
<!-- p.10 -->

### 4.2 Timer with OR Logic

In a timer with the OR Logic the output signal “yout” is equal to the smaller value between
the starting signal (“wstart”) and the OR starting (“wors”) signal plus the timer block time delay
(“Tdelay” variable). This logic can represented by the following function:
yout = (wstart OR wors) + T delay

#### 4.2.1 Single phase

                     Figure 4.3: The Single Phase Timer OR logic (CalTimer1p)

#### 4.2.2 Three phase

The three phase logic is identical to the single phase logic and is simply duplicated for each
phase.

                      Figure 4.4: The Three phase Timer OR logic (CalTimer)
<!-- p.11 -->

### 4.3 Timer with AND Logic

In a timer with the AND Logic the output signal “yout” is equal to the greater value between the
starting signal (“wstart”) and the AND starting (“wands”) signal plus the timer block time delay
(“Tdelay” variable). This logic can represented by the following function:
yout = (wstart AN D wands) + T delay

#### 4.3.1 Single phase

                    Figure 4.5: The Single Phase Timer AND logic (CalTimer1p)

#### 4.3.2 Three phase

The three phase logic is identical to the single phase logic and is simply duplicated for each
phase.

                      Figure 4.6: The Three phase Timer AND logic (CalTimer)
<!-- p.12 -->

### 4.4 Timer with AND and OR logic

In a timer with both the AND and the OR Logic active, the output signal “yout” is equal to the
timer block time delay (“Tdelay” variable) plus the greater value between the AND starting signal
(“wands”) and the smaller value between the Starting signal (“wstart”) and the OR Starting
signal (“wors”). This logic can represented by the following function:
yout = ((wstart OR wors) AN D wands) + T delay

#### 4.4.1 Single phase

                Figure 4.7: The Single Phase Timer AND & OR logic (CalTimer1p)

#### 4.4.2 Three phase

The three phase logic is identical to the single phase logic and is simply duplicated for each
phase.

                  Figure 4.8: The Three phase Timer AND & OR logic (CalTimer)
<!-- p.13 -->

### 4.5 Timer as a Flip-Flop

To implement a flip-flop the “set” input signal must be used. The “yout” output signal is set equal
to the “set” input signal after that the timer block time delay (“Tdelay” variable) expires; during
the simulation the block holds the value until a “wreset” reset signal is sent. The “yout” output
signal is set equal to the “set” input signal without the timer block time delay when the “wtrip”
trip signal is connected.

#### 4.5.1 Single phase

                 Figure 4.9: The Single Phase Timer Flip-Flop logic (CalTimer1p)

#### 4.5.2 Three phase

The three phase logic is identical to the single phase logic and is simply duplicated for each
phase.

                         Figure 4.10: The Three phase Flip Flop (CalTimer)
<!-- p.14 -->

## A Parameter Definitions

### A.1 Timer Type (TypTimer )

                      Table A.1: Input parameters of the Timer type (TypTimer )

 Parameter          Description                                                                    Unit
 loc name           Name assigned by the user to the block type                                    Text
 nphase             The number of timer (1 or 3)                                                   Integer
 rTdelay            Range of the time delay                                                        Text
 iunit              Unit of the time delay (Seconds or cycles)                                     Integer
 iresetdel          Setting to configure the timer type. (“Set delay” or “Minimum holding time””   Integer
                    or “Reset delay”)

### A.2 Timer Element (RelTimer)

                   Table A.2: Input parameters of the Timer element (RelTimer ))

 Parameter          Description                                                                    Unit
 loc name           Name assigned by the user to the block element                                 Text
 typ id             Pointer to the relevant TypTimer object                                        Pointer
 outserv            Flag to put out of service the block                                           Y/N
 Tdelay             Timer time delay in seconds                                                    Real number
 Tcdelay            Timer time delay in cycles                                                     Real number

## B Signal Definitions

### B.1 Single phase

            Table B.1: Input/output signals of the single phase Timer element (CalTimer1p)

 Name         Description                                          Unit                                 Type     Model
 wstart       Start signal                                         Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wtrip        Trip input signal                                    Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wset         Flip-flop mode set signal                            Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wors         2nd start signal used by the OR mode                 Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wands        2nd start signal used by the AND mode                Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wreset       Resetting signal (used by any operation mode)        Sec( or 1/0 RMS/EMT simulation)      IN       Any
 yout         Trip signal                                          Sec( or 1/0 RMS/EMT simulation)      OUT      Any

### B.2 Three phase

                 Table B.2: Input/output signals of 3 phase Timer element (CalTimer )

 Name         Description                                          Unit                                 Type     Model
 wstart A     Phase A start signal                                 Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wstart B     Phase B start signal                                 Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wstart C     Phase C start signal                                 Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wtrip A      Phase A trip input signal                            Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wtrip B      Phase B trip input signal                            Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wtrip C      Phase C trip input signal                            Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wset A       Phase A Flip-flop mode set signal                    Sec( or 1/0 RMS/EMT simulation)      IN       Any
 wset B       Phase B Flip-flop mode set signal                    Sec( or 1/0 RMS/EMT simulation)      IN       Any
<!-- p.15 -->

                Table B.2: Input/output signals of 3 phase Timer element (CalTimer )

 Name        Description                                        Unit                              Type   Model
 wset C      Phase C Flip-flop mode set signal                  Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wors A      Phase A 2nd start signal used by the OR mode       Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wors B      Phase B 2nd start signal used by the OR mode       Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wors C      Phase C 2nd start signal used by the OR mode       Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wands A     Phase A 2nd start signal used by the AND mode      Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wands B     Phase B 2nd start signal used by the AND mode      Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wands C     Phase C 2nd start signal used by the AND mode      Sec( or 1/0 RMS/EMT simulation)   IN     Any
 wreset A    Phase A resetting signal (used by any operation    Sec( or 1/0 RMS/EMT simulation)   IN     Any
             mode)
 wreset B    Phase B resetting signal (used by any operation    Sec( or 1/0 RMS/EMT simulation)   IN     Any
             mode)
 wreset C    Phase C resetting signal (used by any operation    Sec( or 1/0 RMS/EMT simulation)   IN     Any
             mode)
 yout A      Phase A trip signal Sec( or 1/0 RMS/EMT simula-    Sec( or 1/0 RMS/EMT simulation    OUT    Any
             tion)
 yout B      Phase B trip signal Sec( or 1/0 RMS/EMT simula-    Sec( or 1/0 RMS/EMT simulation    OUT    Any
             tion)
 yout C      Phase C trip signal Sec( or 1/0 RMS/EMT simula-    Sec( or 1/0 RMS/EMT simulation    OUT    Any
             tion)
 youtall     All phases trip Sec( or 1/0 RMS/EMT simulation)    Sec( or 1/0 RMS/EMT simulation    OUT    Any
 yout        At least one phase trip Sec( or 1/0 RMS/EMT sim-   Sec( or 1/0 RMS/EMT simulation    OUT    Any
             ulation)
