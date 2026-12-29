# PowerFactory 2025 Technical Reference: Common Result Variables for Terminals and Elements

Source: `TechRef_CommonResultVariables_RMS.pdf`, DIgSILENT PowerFactory 2025, 38 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Terminals (p.5)
  - 1.2 Elements (single and multiple port) (p.5)
    - 1.2.1 Currents, Voltages and Powers (p.5)
    - 1.2.2 Bus Results (p.6)
- 2 Balanced RMS Simulation (p.7)
  - 2.1 Result variables for terminals (p.7)
    - 2.1.1 Voltage related variables for terminals (p.7)
    - 2.1.2 Short circuit variables for terminals (p.8)
    - 2.1.3 Frequency related variables for terminals (p.9)
  - 2.2 Result variables for elements (p.10)
    - 2.2.1 Voltage related variables for elements (p.10)
    - 2.2.2 Current related variables for elements (p.11)
    - 2.2.3 Power-related variables for elements (p.13)
    - 2.2.4 Miscellaneous variables for elements (p.14)
- 3 Unbalanced RMS simulation (p.16)
  - 3.1 Result variables for terminals (p.16)
    - 3.1.1 Phase voltage related variables for terminals (p.16)
    - 3.1.2 Line to line voltage related variables for terminals (p.18)
    - 3.1.3 Line to neutral voltage related variables for terminals (p.19)
    - 3.1.4 Short circuit variables for terminals (p.20)
    - 3.1.5 0,1,2 sequence and neutral voltage related variables for terminals (p.22)
    - 3.1.6 Neutral short circuit current related variables for terminals (p.25)
    - 3.1.7 Frequency related variables for terminals (p.26)
  - 3.2 Result variables for elements (p.26)
    - 3.2.1 Voltage related variables for elements (p.26)
    - 3.2.2 Current related variables for elements (p.27)
    - 3.2.3 Miscellaneous variables per phase for elements (p.30)
    - 3.2.4 0,1,2 sequence voltage related variables for elements (p.30)
    - 3.2.5 0,1,2 sequence current related variables for elements (p.33)
    - 3.2.6 0,1,2 sequence power-related variables for elements (p.36)
    - 3.2.7 Miscellaneous variables (min/max values) for elements (p.38)

---
<!-- p.5 -->

## 1 General Description

This document describes the common variables available for monitoring in PowerFactory for
the terminals and for the single- and multiple-port elements (primary equipment). These are the
parameters which are not specific to a certain element, that can be selected to be displayed
in the result boxes, in the flexible data page of the elements or can be plotted in the virtual
instruments.

Variables starting with capital letters are expressed in absolute values and variables starting
with a lower case letters are expressed in per unit values. However for the RMS simulation
there are few exceptions for the frequency related variables.

### 1.1 Terminals

For the terminals (ElmTerm) only the set Currents, Voltages and Powers displays common result
variables that can be monitored after a calculation. The identification name of a result variable
contains the letter m to denominate that it is a common monitoring variable (in opposite to c
which stands for calculation variable), a semicolon and the name of the variable. For example,
the result variable Voltage, Magnitude has the following identification name m:u.

For the unbalanced representation, the phase result variables get a slightly different identifica-
tion name where the name of the phase is added. For example: m:u:A.

### 1.2 Elements (single and multiple port)

For the single- and multiple-port elements (ex.: ElmSym, ElmLne, ElmTr3, etc.), there are two
sets containing common result variables that can be monitored after a calculation:

    • Currents, Voltages and Powers

    • Bus Results

#### 1.2.1 Currents, Voltages and Powers

The identification name of the variables available in this set is similar to the one used for the
terminals with the difference that for the elements also the connection point name is added.

For example m:i1: LOCALBU S is the magnitude of the positive-sequence current of the con-
nected element. If the result variable is shown for a certain type of an element, the real con-
nection point name is used. For example m:i1:bushv is the magnitude of the positive-sequence
current flowing through the HV connection of a transformer and m:i1:busi is the magnitude of
the positive-sequence current flowing through the connection ’busi’ of a line.

For the unbalanced representation, the phase result variables get a slightly different identifi-
cation name where the name of the phase is added. For example: m:i1: LOCALBU S:A,
m:i1:bushv: A, m:I:bus1:A.

The result variables available for the elements in p.u. values are based on the element (not
on the terminal). Due to this, the same variable for a port element and a terminal may have a
different value. For example, if the rated voltage of an element differs from the nominal voltage
of a terminal, the positive sequence voltage magnitude m:u will have a different value compared
to m:u of a terminal.
<!-- p.6 -->

#### 1.2.2 Bus Results

The result variables available in the Bus Results set for the terminals are actually the variables
from the connected terminal i.e. they are the same as the variables available in the Currents,
Voltages and Powers set from the terminals.

There are two differences regarding the identification name:

    • the letter ’n’ is used to denominate that this is a node (terminal) variable

    • the connection-point name is also used

The result variables in p.u. values from this set are based on the terminal. Please note that if for
example for a certain element n:u1:bus1 and m:u1:bus1 are displayed, the result will be different
if the rated voltage of the element differs from the nominal voltage of the terminal.
<!-- p.7 -->

## 2 Balanced RMS Simulation

The balanced RMS simulation uses positive sequence network representation which is valid for
balanced symmetrical networks. The resulting quantities are positive sequence quantities.

For DC terminals and elements, the variables displaying imaginary values are zero.

### 2.1 Result variables for terminals

As described in Section 1.2.2, the result variables from the Bus Results set from the port ele-
ments are equivalent to the result variables from the Currents, Voltages and Currents set for the
terminals.

The result variables available for terminals after a balanced RMS simulation are presented in
the following sub chapters.

#### 2.1.1 Voltage related variables for terminals

The voltage related variables for the terminals are all based on the positive-sequence, phase
to ground complex voltage u resulting from the balanced RMS simulation. The relationship
between the absolute
                √     and per unit value voltage is U = u · Ubase where the base voltage is
Ubase = uknom/ 3 where uknom is the nominal line to line voltage of the terminal.

                          Table 2.1: Voltage related variables for terminals

                Name           Unit      Description
                u1             p.u.      Positive-Sequence Voltage, Magnitude
                u1r            p.u.      Positive-Sequence Voltage, Real-Part
                u1i            p.u.      Positive-Sequence Voltage, Imaginary-Part
                u              p.u.      Voltage, Magnitude
                ur             p.u.      Voltage, Real Part
                ui             p.u.      Voltage, Imaginary Part
                U              kV        Line-Ground Voltage, Magnitude
                Ul             kV        Line-Line Voltage, Magnitude
                phiu           deg       Voltage, Angle
                phiurel        deg       Voltage, Relative Angle
                u1pc           %         Voltage, Magnitude
                upc            %         Voltage, Magnitude
                du             %         Voltage Deviation

The result variables from Table 2.1 are calculated as follows:

    • u1 is obtained as the magnitude of the complex voltage u as:
                                                     u1 = |u|

    • u1r is obtained from the complex voltage u as:
                                                   u1r = ℜ(u)

    • u1i is obtained from the complex voltage u as:
                                                   u1i = ℑ(u)
<!-- p.8 -->

    • u is equal to the positive sequence voltage magnitude:

                                                      u = u1

    • ur is obtained as:

                                                    ur = u1r

    • ui is obtained as:

                                                     ui = u1i

    • U is obtained as:
                                                             √
                                               U = u · uknom/ 3

        where uknom is the nominal voltage of the terminal.
    • U l is obtained as:

                                                 U l = u · uknom

    • phiu is obtained from the complex voltage u as:
                                                        
                                                    ℑ(u)     180
                                   phiu = arctan           ·
                                                    ℜ(u)      π

    • phiurel is obtained using the Initial Angle of Bus Voltage phiini basic data parameter as:
                                                                      180
                                        phiurel = phiu − phiini ·
                                                                       π

    • u1pc is obtained as:

                                                 u1pc = u · 100

    • upc is obtained as:

                                                  upc = u · 100

    • du is obtained as:

                                                 du = upc − 100

#### 2.1.2 Short circuit variables for terminals

If a short circuit event is defined at the terminal, the short circuit current Ishc can be monitored
by these variables.

                            Table 2.2: Short circuit variables for terminals

                 Name               Unit      Description
                 Ishc               kA        Short-Circuit Current, magnitude
                 ishc               p.u.      Short-Circuit Current, magnitude
                 ishcr              p.u.      Short-Circuit Current, real
                 ishci              p.u.      Short-Circuit Current, imag

The result variables from Table 2.2 are calculated as follows:
<!-- p.9 -->

    • Ishc is the magnitude of the short circuit current at the terminal flowing through the short
      circuit impedance:

                                                  Ishc = |Ishc |

    • ishc is obtained as:
                                                           Ishc
                                                 ishc =
                                                          Ir 1MVA
                               1
        where Ir 1MVA = √             is the rated current for 1 MVA and uknom is the nominal
                           3 · uknom
        voltage of the connected terminal.
    • ishcr is obtained as:
                                                          ℜ(Ishc )
                                                ishcr =
                                                          Ir 1MVA

    • ishci is obtained as:
                                                          ℑ(Ishc )
                                                ishci =
                                                          Ir 1MVA

#### 2.1.3 Frequency related variables for terminals

                         Table 2.3: Frequency related variables for terminals

                 Name               Unit      Description
                 f rnom             Hz        Nominal Frequency
                 fe                 p.u.      Electrical Frequency
                 df edt             1/s       Derivative of Electrical Frequency
                 f ehz              Hz        Electrical Frequency
                 df ehz             Hz        Deviation of the Electrical Frequency

The result variables from Table 2.3 are calculated as follows:

    • f rnom is the nominal frequency defined in the Grid (ElmNet).
    • f e is calculated by measuring the phase variation between the past and present positive
      sequence voltage phasors with respect to the integration step size.
    • df edt is calculated using the past and present frequency values and the integration step
      size.
    • f ehz is calculated as:

                                               f ehz = f e · f rnom

    • df ehz is calculated as:

                                            df ehz = f ehz − f rnom

Note: The frequency relevant variables (except f rnom) are only calculated when the corre-
     sponding terminal is recorded or in special cases indirectly recorded via variable selection
     (IntMon), otherwise the quantities are marked as ’nan’.
<!-- p.10 -->

### 2.2 Result variables for elements

The result variables available for single- and multiple-port elements after a balanced RMS sim-
ulation are presented in the following sub chapters.

#### 2.2.1 Voltage related variables for elements

Similar as for the voltage related variables for the terminals, these variables are calculated from
the same positive-sequence, phase to ground complex voltage u resulting from the balanced
RMS simulation.

For the element based variables, the relationship between the√absolute and per unit value volt-
age is U = u · Ubase where the base voltage is Ubase = Ur el / 3 where Ur el is the rated line to
line voltage of the element. Due to the change in base, the per unit values are multiplied with
the factor uknom/Ur el .

                          Table 2.4: Voltage related variables for elements

          Name         Unit      Description
          u1           p.u.      Positive-Sequence-Voltage, Magnitude
          u1r          p.u.      Positive-Sequence Voltage, Real-Part
          u1i          p.u.      Positive-Sequence Voltage, Imaginary-Part
          phiu1        deg       Positive-Sequence-Voltage, Angle
          u            p.u.      Voltage, Magnitude
          ur           p.u.      Voltage, Real Part
          ui           p.u.      Voltage, Imaginary Part
          U1           kV        Line-Ground Positive-Sequence-Voltage, Magnitude
          U 1l         kV        Line-Line Positive-Sequence-Voltage, Magnitude

The result variables from Table 2.4 are calculated as follows:

    • u1 is obtained from the complex voltage u as:
                                                             uknom
                                                u1 = |u| ·
                                                              Ur el
        where uknom is the nominal voltage of the connected terminal and Ur el is the rated voltage
        of the element.
    • u1r is obtained from the complex voltage u as:
                                                              uknom
                                              u1r = ℜ(u) ·
                                                               Ur el

    • u1i is obtained from the complex voltage u as:
                                                              uknom
                                              u1i = ℑ(u) ·
                                                               Ur el

    • phiu1 is obtained from the complex voltage u as:
                                                        
                                                    ℑ(u)     180
                                    phiu = arctan          ·
                                                    ℜ(u)      π

    • phiurel is obtained using the Initial Angle of Bus Voltage phiini basic data parameter as:
                                                                       180
                                        phiurel = phiu − phiini ·
                                                                        π
<!-- p.11 -->

    • u is equal to the positive sequence voltage magnitude:

                                                       u = u1

    • ur is obtained as:

                                                      ur = u1r

    • ui is obtained as:

                                                      ui = u1i

    • U 1 is obtained as:
                                                                 √
                                                U 1 = u · Ur el / 3

    • U 1l is obtained as:

                                                  U 1l = u · Ur el

#### 2.2.2 Current related variables for elements

The current related variables for the elements are all based on the positive-sequence complex
current resulting from the balanced RMS simulation. The relationship between the absolute and
per unit value current is I = i · Ir el .

The rated current Ir el for elements with a given rated apparent power is calculated:

                                                      Sr el
                                          Ir el = √                kA
                                                      3 · Ur el

where

    • Sr el is the rated power of the element in MVA
    • Ur el is the rated voltage of the element in kV

and for elements where the rated current is an input parameter in the type e.g. for lines

                                             Ir el = sline        kA

sline is the rated current from line type.
<!-- p.12 -->

                           Table 2.5: Current related variables for elements

    Name         Unit       Description
    I1           kA         Positive-Sequence Current, Magnitude
    phii1        deg        Positive-Sequence Current, Angle
    I            kA         Current, Magnitude
    phii         deg        Current, Angle
    i1           p.u.       Positive-Sequence Current, Magnitude
    i1r          p.u.       Positive-Sequence Current, Real Part
    i1i          p.u.       Positive-Sequence Current, Imaginary Part
    i            p.u.       Current, Magnitude
    ir           p.u.       Current, Real Part
    ii           p.u.       Current, Imaginary Part
    i1P          p.u.       Positive-Sequence Active Current
    i1Q          p.u.       Positive-Sequence Reactive Current
    I1P          kA         Positive-Sequence Active Current
    I1Q          kA         Positive-Sequence Reactive Current
    phiui        deg        Angle between Voltage and Current
    phiu1i1      deg        Angle between Voltage and Current in positive sequence system
    inet         p.u.       Current, Magnitude, referred to network

The result variables from Table 2.5 are calculated as follows:

    • I1 is obtained as the amplitude of the complex current I:

                                                     I1 = |I|

    • phii1 is obtained from the complex voltage inet as:
                                                         
                                                     ℑ(I)     180
                                    phii1 = arctan          ·
                                                     ℜ(I)      π

    • I is equivalent to the positive sequence current magnitude:

                                                      I = I1

    • phii is obtained as:

                                                  phii = phii1

    • i1 is obtained as:
                                                            I
                                                    i1 =
                                                           Ir el
      where Ir el is the rated current of the element.
    • i1r is obtained as:
                                                           ℜ(I)
                                                   i1r =
                                                           Ir el

    • i1i is obtained as:
                                                           ℑ(I)
                                                   i1i =
                                                           Ir el
<!-- p.13 -->

    • i is obtained as:
                                                      i = i1

    • ir is obtained as:
                                                     ir = i1r

    • ii is obtained as:
                                                     ii = i1i

    • I1P , I1Q, i1P and i1Q are obtained as:
                                        I1P = I1 · cos(φ) = I1 · cosphi
                                        I1Q = I1 · sin(φ)
                                                            I1P
                                        i1P = i1 · cos(φ) =
                                                             Ir el
                                                            I1Q
                                        i1Q = i1 · sin(φ) =
                                                            Ir el
        where φ is the angle of the complex apparent power and can be obtained as:
        φ = arccos(cosphi). See definition of cosphi (power factor) in Section 2.2.3.
    • phiui is obtained as:
                                              phiui = phiu − phii

    • phiu1i1 is obtained as:
                                            phiu1i1 = phiu1 − phii1

    • inet is obtained as:
                                                              I
                                                 inet =
                                                          Ir 1MVA
                               1
        where Ir 1MVA = √             is the rated current for 1 MVA and uknom is the nominal
                           3 · uknom
        voltage of the connected terminal.

#### 2.2.3 Power-related variables for elements

The apparent power is calculated as S = 3 · U 1 · I ∗ where U 1 is the positive sequence voltage.

                           Table 2.6: Power-related variables for elements

                   Name            Unit             Description
                   S               MVA              Apparent Power
                   P               MW               Active Power
                   Q               Mvar             Reactive Power
                   cosphi                           Power Factor
                   tanphi                           tan(phi)
                   P sum           MW               Total Active Power
                   Qsum            Mvar             Total Reactive Power
                   Ssum            MVA              Total Apparent Power
                   cosphisum                        Total Power Factor
                   tanphisum                        Total tan(phi)
                   Spu             MVA/p.u.         Apparent Power per p.u. Voltage
<!-- p.14 -->

The result variables from Table 2.6 are calculated as follows:

    • S is obtained as the magnitude of the apparent power:

                                                      S = |S|

    • P is obtained as:

                                                    P = ℜ(S)

    • Q is obtained as:

                                                    Q = ℑ(S)

    • cosphi is obtained as:
                                                          
                                                           Q     P
                                      cosphi = cos arctan      =
                                                           P     S

    • tanphi is obtained as:
                                                                Q
                                                   tanphi =
                                                                P

    • P sum is equal to the magnitude of the active power:

                                                   P sum = P

    • Qsum is equal to the magnitude of the reactive power:

                                                   Qsum = Q

    • Ssum is equal to the magnitude of the apparent power:

                                                   Ssum = S

    • cosphisum is obtained as:

                                              cosphisum = cosphi

    • tanphisum is obtained as:

                                              tanphisum = tanphi

    • Spu is obtained as:
                                                      √
                                              Spu =       3 · uknom · I

#### 2.2.4 Miscellaneous variables for elements

                           Table 2.7: Miscellaneous variables for elements

                        Name           Unit            Description
                        T f ct         s               Fault Clearing Time
                        Brkload        %               Breaker Loading

The result variables from Table 2.7 are calculated as follows:
<!-- p.15 -->

    • T f ct gives the fault clearing time of a fuse or a relay located in the local cubicle. If the
      fuse/relay model is not triggered with the current, a default value of 9999,999s is used.
    • Brkload is obtained as:
                                                          I
                                          Brkload =            · 100
                                                       BrkInom
      where BrkInom is the rated current of a switch (input parameter Inom in TypSwitch).
<!-- p.16 -->

## 3 Unbalanced RMS simulation

The balanced RMS simulations uses multi-phase network representation which is valid for un-
balanced networks. The resulting quantities are phase quantities.

For DC terminals and elements, the variables displaying imaginary values are zero.

### 3.1 Result variables for terminals

As described in Section 1.2.2, the result variables from the Bus Results set from the port ele-
ments are equivalent to the result variables from the Currents, Voltages and Currents set for the
terminals.

The result variables available for terminals after an unbalanced RMS simulation are presented
in the following sub chapters.

#### 3.1.1 Phase voltage related variables for terminals

The voltage related variables for the terminals are all based on the phase to ground complex
voltages uA , uB and uC resulting from the unbalanced RMS simulation. The relationship be-
                √ and per unit value voltage is U A = uA · Ubase where the base voltage is
tween the absolute
Ubase = uknom/ 3 where uknom is the nominal line to line voltage of the terminal.

                      Table 3.1: Phase voltage related variables for terminals

                  Name              Unit      Description
                  ur:A              p.u.      Line-Ground Voltage, Real Part
                  ur:B              p.u.      Line-Ground Voltage, Real Part
                  ur:C              p.u.      Line-Ground Voltage, Real Part
                  ui:A              p.u.      Line-Ground Voltage, Real Part
                  ui:B              p.u.      Line-Ground Voltage, Real Part
                  ui:C              p.u.      Line-Ground Voltage, Real Part
                  u:A               p.u.      Line-Ground Voltage, Magnitude
                  u:B               p.u.      Line-Ground Voltage, Magnitude
                  u:C               p.u.      Line-Ground Voltage, Magnitude
                  upc:A             %         Line-Ground Voltage, Magnitude
                  upc:B             %         Line-Ground Voltage, Magnitude
                  upc:C             %         Line-Ground Voltage, Magnitude
                  du:A              %         Voltage Deviation
                  du:B              %         Voltage Deviation
                  du:C              %         Voltage Deviation
                  U :A              kV        Line-Ground Voltage, Magnitude
                  U :B              kV        Line-Ground Voltage, Magnitude
                  U :C              kV        Line-Ground Voltage, Magnitude
                  phiu:A            deg       Line-Ground Voltage, Angle
                  phiu:B            deg       Line-Ground Voltage, Angle
                  phiu:C            deg       Line-Ground Voltage, Angle

The result variables from Table 3.1 are calculated as follows:

    • ur:A, ur:B, ur:C are the real part quantities of the resulting complex line to ground volt-
<!-- p.17 -->

      ages:

                                                  ur:A = ℜ(uA )
                                                 ur:B = ℜ(uB )
                                                 ur:C = ℜ(uC )

    • ui:A, ui:B, ui:C are the imaginary part quantities of the resulting complex line to ground
      voltages:

                                                  ui:A = ℑ(uA )
                                                 ui:B = ℑ(uB )
                                                  ui:C = ℑ(uC )

    • u:A, u:B, u:C are the magnitudes of the resulting line-ground voltages:

                                                   u:A = |uA |
                                                   u:B = |uB |
                                                   u:C = |uC |

    • upc:A, upc:B, upc:C are obtained as:

                                                upc:A = u:A · 100
                                               upc:B = u:B · 100
                                               upc:C = u:C · 100

    • du:A, du:B, du:C are obtained as:

                                              du:A = upc:A − 100
                                              du:B = upc:B − 100
                                              du:C = upc:C − 100

    • U :A, U :B, U :C are obtained as:
      For AC terminals:
                                                                  √
                                            U :A = u:A · uknom   3
                                                              √
                                            U :B = u:B · uknom 3
                                                              √
                                            U :C = u:C · uknom 3

      For AC/BI terminals:
                                                              
                                            U :A = u:A · uknom 2
                                                              
                                            U :B = u:B · uknom 2
                                                              
                                            U :C = u:C · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiu:A, phiu:B, phiu:C are obtained as:
                                                              
                                                          ui:A     180
                                        phiu:A = arctan          ·
                                                          ur:A      π
                                                              
                                                          ui:B     180
                                        phiu:B = arctan          ·
                                                          ur:B      π
                                                              
                                                          ui:C     180
                                        phiu:C = arctan          ·
                                                          ur:C      π
<!-- p.18 -->

#### 3.1.2 Line to line voltage related variables for terminals

The line to line voltages are calculated as the difference between the two phases:

For 3-phase and 2-phase (AC) terminals (120◦ ):
                                                             √
                                           ulA = (uA − uB ) / 3
                                                             √
                                           ulB = (uB − uC ) / 3
                                                             √
                                           ulC = (uC − uA ) / 3

For BI-phase terminals (180◦ ):

                                           ulA = (uA − uB ) / 2
                                           ulB = (uB − uC ) / 2
                                           ulC = (uC − uA ) / 2

For a system containing two phases only the corresponding voltage phase difference is available
(ulA or ulB or ulC ).

For single phase systems, the line to line voltages are not available (cannot be calculated).

                    Table 3.2: Line to line voltage related variables for terminals

                  Name              Unit      Description
                  ul:A              p.u.      Line to Line Voltage, Magnitude
                  ul:B              p.u.      Line to Line Voltage, Magnitude
                  ul:C              p.u.      Line to Line Voltage, Magnitude
                  ulpc:A            %         Line to Line Voltage, Magnitude
                  ulpc:B            %         Line to Line Voltage, Magnitude
                  ulpc:C            %         Line to Line Voltage, Magnitude
                  U l:A             kV        Line to Line Voltage, Magnitude
                  U l:B             kV        Line to Line Voltage, Magnitude
                  U l:C             kV        Line to Line Voltage, Magnitude
                  phiul:A           deg       Line to Line Voltage, Angle
                  phiul:B           deg       Line to Line Voltage, Angle
                  phiul:C           deg       Line to Line Voltage, Angle

The result variables from Table 3.2 are calculated as follows:

    • ul:A, ul:B, ul:C are the magnitudes of the line to line voltages:

                                                   ul:A = |ulA |
                                                  ul:B = |ulB |
                                                   ul:C = |ulC |

    • ulpc:A, ulpc:B, ulpc:C are obtained as:

                                               ulpc:A = ul:A · 100
                                              ulpc:B = ul:B · 100
                                               ulpc:C = ul:C · 100
<!-- p.19 -->

    • U l:A, U l:B, U l:C are obtained as:
                                              U l:A = ul:A · uknom
                                             U l:B = ul:B · uknom
                                             U l:C = ul:C · uknom
        where uknom is the nominal voltage of the terminal.
    • phiul:A, phiul:B, phiul:C are obtained as:
                                                                
                                                         ℑ(ulA )     180
                                      phiul:A = arctan             ·
                                                         ℜ(ulA )      π
                                                                
                                                         ℑ(ulB )     180
                                      phiul:B = arctan             ·
                                                         ℜ(ulB )      π
                                                                
                                                         ℑ(ulC )     180
                                      phiul:C = arctan             ·
                                                         ℜ(ulC )      π

#### 3.1.3 Line to neutral voltage related variables for terminals

The line to neutral voltages are calculated as the difference between the phase and neutral
complex voltages:
                                             ulnA = uA − un
                                             ulnB = uB − un
                                             ulnC = uC − un

                  Table 3.3: Line to neutral voltage related variables for terminals

           Name              Unit     Description
           uln:A             p.u.     Line-Neutral Voltage, Magnitude
           uln:B             p.u.     Line-Neutral Voltage, Magnitude
           uln:C             p.u.     Line-Neutral Voltage, Magnitude
           U ln:A            kV       Line-Neutral Voltage, Magnitude
           U ln:B            kV       Line-Neutral Voltage, Magnitude
           U ln:C            kV       Line-Neutral Voltage, Magnitude
           phiuln:A          deg      Line-Neutral Voltage, Angle
           phiuln:B          deg      Line-Neutral Voltage, Angle
           phiuln:C          deg      Line-Neutral Voltage, Angle
           upht:A            p.u.     Phase Technology dependent Voltage, Magnitude
           upht:B            p.u.     Phase Technology dependent Voltage, Magnitude
           upht:C            p.u.     Phase Technology dependent Voltage, Magnitude
           U pht:A           kV       Phase Technology dependent Voltage, Magnitude
           U pht:B           kV       Phase Technology dependent Voltage, Magnitude
           U pht:C           kV       Phase Technology dependent Voltage, Magnitude

If no neutral connection exists the values of the variables from Table 3.3 are set to zero. If
neutral connection exists, the result variables are calculated as follows:

    • uln:A, uln:B, uln:C are the magnitudes of the line to neutral voltages:
                                                 uln:A = |ulnA |
                                                 uln:B = |ulnB |
                                                 uln:C = |ulnC |
<!-- p.20 -->

    • U ln:A, U ln:B, U ln:C are obtained as:
      For AC terminals with neutral:
                                                               √
                                         U ln:A = uln:A · uknom 3
                                                               √
                                         U ln:B = uln:B · uknom 3
                                                               √
                                         U ln:C = uln:C · uknom 3

        For AC/BI terminals with neutral:
                                                                
                                          U ln:A = uln:A · uknom 2
                                                                
                                          U ln:B = uln:B · uknom 2
                                                                
                                          U ln:C = uln:C · uknom 2

        where uknom is the nominal voltage of the terminal.
    • phiuln:A, phiuln:B, phiuln:C are obtained as:
                                                            
                                                    ℑ(ulnA )     180
                                phiuln:A = arctan              ·
                                                    ℜ(ulnA )      π
                                                            
                                                    ℑ(ulnB )     180
                                phiuln:B = arctan              ·
                                                    ℜ(ulnB )      π
                                                            
                                                    ℑ(ulnC )     180
                                phiuln:C = arctan              ·
                                                    ℜ(ulnC )      π

    • upht:A, upht:B, upht:C are obtained depending if there is neutral connection or not. If
      there is neutral connection the variables are obtained as:

                                                 upht:A = uln:A
                                                upht:B = uln:B
                                                upht:C = uln:C

        If there is no neutral connection as:

                                                 upht:A = ul:A
                                                 upht:B = ul:B
                                                 upht:C = ul:C

    • U pht:A, U pht:B, U pht:C are obtained depending if there is neutral connection or not. If
      there is neutral connection the variables are obtained as:

                                                U pht:A = U ln:A
                                                U pht:B = U ln:B
                                                U pht:C = U ln:C

        If there is no neutral connection as:

                                                 U pht:A = U l:A
                                                 U pht:B = U l:B
                                                 U pht:C = U l:C

#### 3.1.4 Short circuit variables for terminals

If a short circuit event is defined at the terminal, the short circuit currents Ishc A , Ishc B and Ishc C
can be monitored by these variables.
<!-- p.21 -->

                            Table 3.4: Short circuit variables for terminals

                 Name               Unit      Description
                 Ishc:A             kA        Short-Circuit Current, magnitude
                 Ishc:B             kA        Short-Circuit Current, magnitude
                 Ishc:C             kA        Short-Circuit Current, magnitude
                 ishc:A             p.u.      Short-Circuit Current, magnitude
                 ishc:B             p.u.      Short-Circuit Current, magnitude
                 ishc:C             p.u.      Short-Circuit Current, magnitude
                 ishcr:A            p.u.      Short-Circuit Current, real
                 ishcr:B            p.u.      Short-Circuit Current, real
                 ishcr:C            p.u.      Short-Circuit Current, real
                 ishci:A            p.u.      Short-Circuit Current, imag
                 ishci:B            p.u.      Short-Circuit Current, imag
                 ishci:C            p.u.      Short-Circuit Current, imag

The result variables from Table 3.4 are calculated as follows:

    • Ishc:A, Ishc:B, Ishc:C are the magnitudes of the short circuit currents at the terminal
      flowing through the short circuit impedance:

                                                Ishc:A = |Ishc A |
                                                Ishc:B = |Ishc B |
                                                Ishc:C = |Ishc C |

    • ishc:A, ishc:B, ishc:C are obtained as:
                                                         Ishc:A
                                                ishc:A =
                                                         Ir 1MVA
                                                         Ishc:B
                                                ishc:B =
                                                         Ir 1MVA
                                                         Ishc:C
                                                ishc:C =
                                                         Ir 1MVA

                             1
      where Ir 1MVA = √             is the rated current for 1 MVA and uknom is the nominal
                         3 · uknom
      voltage of the connected terminal.
    • ishcr:A, ishcr:B, ishcr:C are obtained as:

                                                        ℜ(Ishc A )
                                              ishcr:A =
                                                         Ir 1MVA
                                                        ℜ(Ishc B )
                                              ishcr:B =
                                                         Ir 1MVA
                                                        ℜ(Ishc C )
                                              ishcr:C =
                                                         Ir 1MVA
<!-- p.22 -->

    • ishci:A, ishci:B, ishci:C are obtained as:

                                                        ℑ(Ishc A )
                                              ishci:A =
                                                         Ir 1MVA
                                                        ℑ(Ishc B )
                                              ishci:B =
                                                         Ir 1MVA
                                                        ℑ(Ishc C )
                                              ishci:C =
                                                         Ir 1MVA

#### 3.1.5 0,1,2 sequence and neutral voltage related variables for terminals

In addition to the phase, line to line and line to neutral voltage quantities, also quantities in the
positive, negative and zero sequence are available. u1 , u2 and u0 are obtained when the phase
values are transformed to symmetrical components.

For 3-phase terminals:

                                     u0 = 31 (uA + uB + uC )
                                     u1 = 31 uA + a · uB + a2 · uC
                                                                      

                                     u2 = 31 uA + a2 · uB + a · uC
                                                                      

where a = ̸ 120◦

For BI-phase terminals (180◦ ):

                                            u0 = 12 (uA + uB )
                                            u1 = 12 (uA − uB )
                                            u2 = 0

For 2-phase terminals (120◦ ):

                                           u0 = √13 (uA + uB )
                                           u1 = √13 (uA − uB )
                                           u2 = 0

For 1-phase terminals:

                                                 u0 = 0
                                                 u1 = uA
                                                 u2 = 0
<!-- p.23 -->

                 Table 3.5: 0,1,2 sequence voltage related variables for terminals

    Name           Unit      Description
    un             p.u.      Neutral-Ground Voltage, Magnitude
    Un             kV        Neutral-Ground Voltage, Magnitude
    phiun          deg       Neutral-Ground Voltage, Angle
    um             p.u.      Average-Voltage, Magnitude
    Um             kV        Average-Voltage, Magnitude
    u0             p.u.      Zero-Sequence Voltage, Magnitude
    U0             kV        Zero-Sequence Voltage, Magnitude
    U 0×3          kV        3*U0
    phiu0          deg       Zero-Sequence Voltage, Angle
    u1             p.u.      Positive-Sequence Voltage, Magnitude
    u1pc           %         Positive-Sequence Voltage, Magnitude
    u1r            p.u.      Positive-Sequence Voltage, Real Part
    u1i            p.u.      Positive-Sequence Voltage, Imaginary Part
    U1             kV        Line-Ground Positive-Sequence Voltage, Magnitude
    phiu1          deg       Positive-Sequence Voltage, Angle
    phiurel        deg       Voltage, Relative Angle
    u2             p.u.      Negative-Sequence Voltage, Magnitude
    U2             kV        Line-Ground Negative-Sequence Voltage, Magnitude
    phiu2          deg       Negative-Sequence Voltage, Angle
    U 1l           kV        Line to Line Positive-Sequence Voltage, Magnitude
    U 2l           kV        Line to Line Negative-Sequence Voltage, Magnitude

The variables from Table 3.5 are calculated as follows:

    • un is obtained from the neutral complex voltage as:
                                                    un = |un |

    • U n is obtained as:
      for AC terminals:
                                                             √
                                             U n = un · uknom 3
      for AC/BI terminals:
                                                              
                                              U n = un · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiun is obtained as:
                                                                      
                                                              ℑ(un )           180
                                        phiun = arctan                     ·
                                                              ℜ(un )            π

    • um is calculated by dividing the sum of phase voltage magnitudes of all phases by the
      number of phases.
    • U m is obtained as:
      for AC terminals:
                                                                   √
                                            U m = um · uknom               3
      for AC/BI terminals:
                                                             
                                             U m = um · uknom 2

      where uknom is the nominal voltage of the terminal.
<!-- p.24 -->

    • u0 is obtained from the zero sequence complex voltage as:

                                                    u0 = |u0 |

    • U 0 is obtained as:
      for 3-phase, 1-phase and 2-phase terminals:
                                                                  √
                                             U 0 = u0 · uknom          3

      for AC/BI terminals:
                                                              
                                              U 0 = u0 · uknom 2

      where uknom is the nominal voltage of the terminal.
    • U 0×3 is calculated as 3 · U 0 for three phase, as 2 · U 0 for two phase and as U 0 for single
      phase systems.
    • phiu0 is obtained as:
                                                                      
                                                              ℑ(u0 )           180
                                        phiu0 = arctan                     ·
                                                              ℜ(u0 )            π

    • u1 is obtained from the positive sequence complex voltage as:

                                                    u1 = |u1 |

    • u1pc is obtained as:

                                                 u1pc = u1 · 100

    • u1r is obtained from the positive sequence complex voltage as:

                                                  u1r = ℜ(u1 )

    • u1i is obtained from the positive sequence complex voltage as:

                                                   u1i = ℑ(u1 )

    • U 1 is obtained as:
      for AC terminals:
                                                                  √
                                             U 1 = u1 · uknom          3

      for AC/BI terminals:
                                                              
                                              U 1 = u1 · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiu1 is obtained as:
                                                                      
                                                              ℑ(u1 )           180
                                        phiu1 = arctan                     ·
                                                              ℜ(u1 )            π

    • phiurel is obtained by using the Initial Angle of Bus Voltage phiini basic data parameter
      as:
                                                                               180
                                        phiurel = phiu1 − phiini ·
                                                                                π
<!-- p.25 -->

    • u2 is obtained from the negative sequence complex voltage as:

                                                    u2 = |u2 |

    • U 2 is obtained as (only for 3-phase terminals):
                                                                  √
                                             U 2 = u2 · uknom          3

        where uknom is the nominal voltage of the terminal.
    • phiu2 is obtained as:
                                                                      
                                                              ℑ(u2 )           180
                                        phiu2 = arctan                     ·
                                                              ℜ(u2 )            π

    • U 1l is obtained as:
      for 2-phase and 3-phase terminals:

                                               U 1l = u1 · uknom

        for 1-phase terminals:

                                                    U 1l = U 1

    • U 2l is obtained as (only for 3-phase terminals):

                                               U 2l = u2 · uknom

#### 3.1.6 Neutral short circuit current related variables for terminals

If a short circuit event is defined at the terminal, the short circuit current flowing through the
neutral can be monitored by these variables.

               Table 3.6: Neutral short circuit current related variables for terminals

    Name           Unit      Description
    Inshc          kA        Neutral Short-Circuit Current, Magnitude
    inshc          p.u.      Neutral Short-Circuit Current, Magnitude

The variables from Table 3.6 are calculated as follows:

    • Inshc is the magnitudes of the short circuit currents at the terminal flowing through the
      short circuit impedance:

                                                 Inshc = |Ishc n |

    • inshc is obtained as:
                                                           Inshc
                                                inshc =
                                                          Ir 1 MVA
                               1
        where Ir 1MVA = √             is the rated current for 1 MVA and uknom is the nominal
                           3 · uknom
        voltage of the connected terminal.
<!-- p.26 -->

#### 3.1.7 Frequency related variables for terminals

The frequency calculation is based on the positive sequence voltage which is transformed from
the phase values through the symmetrical components.

                         Table 3.7: Frequency related variables for terminals

                 Name               Unit      Description
                 f rnom             Hz        Nominal Frequency
                 fe                 p.u.      Electrical Frequency
                 df edt             1/s       Derivative of Electrical Frequency
                 f ehz              Hz        Electrical Frequency
                 df ehz             Hz        Deviation of the Electrical Frequency

The result variables from Table 3.7 are calculated same as the result variables from Table 2.3.

Note: The frequency relevant variables (except f rnom) are only calculated when the corre-
     sponding terminal is recorded or in special cases indirectly recorded via variable selection
     (IntMon), otherwise the quantities are marked as ’nan’.

### 3.2 Result variables for elements

The result variables available for for single- and multiple-port elements after an unbalanced
RMS simulation are presented in the following sub chapters.

#### 3.2.1 Voltage related variables for elements

The voltage related variables for the terminals are all based on the phase to ground complex
voltages uA , uB , uC and uN resulting from the unbalanced RMS simulation.

For the element based variables, the relationship between the absolute
                                                                 √        and per unit value volt-
age is U A = uA · Ubase where the base voltage is Ubase = Ur el / 3 where Ur el is the rated line
to line voltage of the element. Due to the change in base, the per unit values are multiplied with
the factor uknom/Ur el .

                          Table 3.8: Voltage related variables for elements

                       Name           Unit      Description
                       ur:A           p.u.      Phase Voltage, Real Part
                       ur:B           p.u.      Phase Voltage, Real Part
                       ur:C           p.u.      Phase Voltage, Real Part
                       ur:N           p.u.      Phase Voltage, Real Part
                       ui:A           p.u.      Phase Voltage, Imaginary Part
                       ui:B           p.u.      Phase Voltage, Imaginary Part
                       ui:C           p.u.      Phase Voltage, Imaginary Part
                       ui:N           p.u.      Phase Voltage, Imaginary Part
                       u:A            p.u.      Phase Voltage, Magnitude
                       u:B            p.u.      Phase Voltage, Magnitude
                       u:C            p.u.      Phase Voltage, Magnitude
                       u:N            p.u.      Phase Voltage, Magnitude
<!-- p.27 -->

The result variables from Table 3.8 are calculated as follows:

    • ur:A, ur:B, ur:C, ur:N are obtained from the complex phase voltages as:
                                                            uknom
                                            ur:A = ℜ(uA ) ·
                                                             Ur el
                                                            uknom
                                            ur:B = ℜ(uB ) ·
                                                             Ur el
                                                            uknom
                                            ur:C = ℜ(uC ) ·
                                                             Ur el
                                                            uknom
                                            ur:N = ℜ(uN ) ·
                                                             Ur el
        where uknom is the nominal voltage of the connected terminal and Ur el is the rated voltage
        of the element.
    • ui:A, ui:B, ui:C, ui:N are obtained from the complex phase voltages as:
                                                            uknom
                                             ui:A = ℑ(uA ) ·
                                                             Ur el
                                                            uknom
                                            ui:B = ℑ(uB ) ·
                                                             Ur el
                                                            uknom
                                            ui:C = ℑ(uC ) ·
                                                             Ur el
                                                            uknom
                                            ui:N = ℑ(uN ) ·
                                                             Ur el
        where uknom is the nominal voltage of the connected terminal and Ur el is the rated voltage
        of the element.
    • u:A, u:B, u:C, u:N are obtained from the complex phase voltages as:
                                                            uknom
                                              u:A = |uA | ·
                                                             Ur el
                                                            uknom
                                              u:B = |uB | ·
                                                             Ur el
                                                            uknom
                                              u:C = |uC | ·
                                                             Ur el
                                                            uknom
                                              u:N = |uN | ·
                                                             Ur el

#### 3.2.2 Current related variables for elements

The current related variables for the elements are all based on the complex phase current
resulting from the unbalanced RMS simulation. The relationship between the absolute and per
unit value current is I = i · Ir el .

The rated current Ir el for elements with a given rated apparent power is calculated:
                                                      Sr el
                                          Ir el = √               kA
                                                      3 · Ur el

where

    • Sr el is the rated power of the element in MVA
<!-- p.28 -->

    • Ur el is the rated voltage of the element in kV

and for elements where the rated current is an input parameter in the type e.g. for lines

                                             Ir el = sline   kA

sline is the rated current from line type.

                          Table 3.9: Current related variables for elements

            Name           Unit      Description
            I:A            kA        Phase Current, Magnitude
            I:B            kA        Phase Current, Magnitude
            I:C            kA        Phase Current, Magnitude
            I:N            kA        Phase Current, Magnitude
            phii:A         deg       Phase Current, Angle
            phii:B         deg       Phase Current, Angle
            phii:C         deg       Phase Current, Angle
            phii:N         deg       Phase Current, Angle
            ir:A           p.u.      Phase Current, Real Part
            ir:B           p.u.      Phase Current, Real Part
            ir:C           p.u.      Phase Current, Real Part
            ir:N           p.u.      Phase Current, Real Part
            ii:A           p.u.      Phase Current, Imaginary Part
            ii:B           p.u.      Phase Current, Imaginary Part
            ii:C           p.u.      Phase Current, Imaginary Part
            ii:N           p.u.      Phase Current, Imaginary Part
            i:A            p.u.      Phase Current, Magnitude
            i:B            p.u.      Phase Current, Magnitude
            i:C            p.u.      Phase Current, Magnitude
            i:N            p.u.      Phase Current, Magnitude
            phiui:A        deg       Angle between Voltage and Current
            phiui:B        deg       Angle between Voltage and Current
            phiui:C        deg       Angle between Voltage and Current
            phiui:N        deg       Angle between Voltage and Current
            inet:A         p.u.      Phase Current, Magnitude, referred to network
            inet:B         p.u.      Phase Current, Magnitude, referred to network
            inet:C         p.u.      Phase Current, Magnitude, referred to network
            inet:N         p.u.      Phase Current, Magnitude, referred to network

The result variables from Table 3.9 are calculated as follows:

    • I:A, I:B, I:C, I:N are obtained as amplitudes of the complex currents:

                                                    I:A = |I A |
                                                    I:B = |I B |
                                                    I:C = |I C |
                                                   I:N = |I N |
<!-- p.29 -->

    • phii:A, phii:B, phii:C, phii:N are obtained as:
                                                              
                                                       ℑ(I A )     180
                                     phii:A = arctan             ·
                                                       ℜ(I A )      π
                                                              
                                                       ℑ(I B )     180
                                    phii:B = arctan              ·
                                                       ℜ(I B )      π
                                                              
                                                       ℑ(I C )     180
                                    phii:C = arctan              ·
                                                       ℜ(I C )      π
                                                              
                                                       ℑ(I N )     180
                                    phii:N = arctan              ·
                                                       ℜ(I N )      π

    • ir:A, ir:B, ir:C, ir:N are obtained as:
                                                         ℜ(I A )
                                                  ir:A =
                                                          Ir el
                                                         ℜ(I B )
                                                  ir:B =
                                                          Ir el
                                                         ℜ(I C )
                                                  ir:C =
                                                          Ir el
                                                         ℜ(I N )
                                                 ir:N =
                                                          Ir el

    • ii:A, ii:B, ii:C, ii:N are obtained as:
                                                         ℑ(I A )
                                                  ii:A =
                                                          Ir el
                                                         ℑ(I B )
                                                  ii:B =
                                                          Ir el
                                                         ℑ(I C )
                                                  ii:C =
                                                          Ir el
                                                         ℑ(I N )
                                                 ii:N =
                                                          Ir el

    • i:A, i:B, i:C, i:N are obtained as:
                                                          I:A
                                                    i:A =
                                                          Ir el
                                                          I:B
                                                    i:B =
                                                          Ir el
                                                          I:C
                                                    i:C =
                                                          Ir el
                                                          I:N
                                                   i:N =
                                                          Ir el

    • phiui:A, phiui:B, phiui:C, phiui:N are obtained as:
                                                       
                                                 ℑ(uA )      180
                              phiui:A = arctan             ·     − phii:A
                                                 ℜ(uA )       π
                                                       
                                                 ℑ(uB )      180
                              phiui:B = arctan            ·      − phii:B
                                                 ℜ(uB )       π
                                                       
                                                 ℑ(uC )      180
                              phiui:C = arctan            ·      − phii:C
                                                 ℜ(uC )       π
                                                       
                                                ℑ(uN )       180
                             phiui:N = arctan             ·      − phii:N
                                                ℜ(uN )        π
<!-- p.30 -->

    • inet:A, inet:B, inet:C, inet:N are obtained from the amplitude of the phase currents as:
                                                           I:A
                                                inet:A =
                                                         Ir 1MVA
                                                           I:B
                                                inet:B =
                                                         Ir 1MVA
                                                           I:C
                                                inet:C =
                                                         Ir 1MVA
                                                           I:N
                                                inet:N =
                                                         Ir 1MVA
                               1
        where Ir 1MVA = √             is the rated current for 1 MVA and uknom is the nominal
                           3 · uknom
        voltage of the connected terminal.

#### 3.2.3 Miscellaneous variables per phase for elements

                    Table 3.10: Miscellaneous variables per phase for elements

                          Name                  Unit    Description
                          T f ctP h:A           s       Fault Clearing Time
                          T f ctP h:B           s       Fault Clearing Time
                          T f ctP h:C           s       Fault Clearing Time
                          T f ctP h:N           s       Fault Clearing Time
                          BrkloadP h:A          %       Breaker Loading
                          BrkloadP h:B          %       Breaker Loading
                          BrkloadP h:C          %       Breaker Loading
                          BrkloadP h:N          %       Breaker Loading

The result variables from Table 3.10 are calculated as follows:

    • T f ctP h:A, T f ctP h:B, T f ctP h:C, T f ctP h:N give the fault clearing time of a fuse or a
      relay located in the local cubicle. If the fuse/relay model is not triggered with the current,
      a default value of 9999.999 s is used.
    • BrkloadP h:A, BrkloadP h:B, BrkloadP h:C, BrkloadP h:N are calculated as:
                                                        I:A
                                       BrkloadP h:A =         · 100
                                                      BrkInom
                                                        I:B
                                       BrkloadP h:B =         · 100
                                                      BrkInom
                                                        I:C
                                       BrkloadP h:C =         · 100
                                                      BrkInom
                                                        I:N
                                       BrkloadP h:N =         · 100
                                                      BrkInom
        where BrkInom is the rated current of a switch (input parameter Inom in TypSwitch)
        located in the cubicle.

#### 3.2.4 0,1,2 sequence voltage related variables for elements

In addition to the phase, line to line and line to neutral voltage quantities, also quantities in the
positive, negative and zero sequence are available.
<!-- p.31 -->

For 3-phase elements:

                                     u0 = 31 (uA + uB + uC )
                                     u1 = 31 uA + a · uB + a2 · uC
                                                                       

                                     u2 = 31 uA + a2 · uB + a · uC
                                                                       

where a = ̸ 120◦

For BI-phase elements (180◦ ):

                                            u0 = 12 (uA + uB )
                                            u1 = 12 (uA − uB )
                                            u2 = 0

For 2-phase elements (120◦ ):

                                           u0 = √13 (uA + uB )
                                           u1 = √13 (uA − uB )
                                           u2 = 0

For 1-phase elements:

                                                 u0 = 0
                                                 u1 = uA
                                                 u2 = 0

                Table 3.11: 0,1,2 sequence voltage related variables for elements

    Name           Unit      Description
    u0             p.u       Zero-Sequence-Voltage, Magnitude
    phiu0          deg       Zero-Sequence-Voltage, Angle
    u1r            p.u       Positive-Sequence-Voltage, Real Part
    u1i            p.u       Positive-Sequence-Voltage, Imaginary Part
    u1             p.u       Positive-Sequence-Voltage, Magnitude
    U1             kV        Line-Ground Positive-Sequence-Voltage, Magnitude
    U 1l           kV        Line-Line Positive-Sequence-Voltage, Magnitude
    phiu1          deg       Positive-Sequence-Voltage, Angle
    u2             p.u       Negative-Sequence-Voltage, Magnitude
    phiu2          deg       Negative-Sequence-Voltage, Angle

The variables from Table 3.11 are calculated as follows:

    • u0 is obtained from the zero sequence complex voltage as:

                                                              uknom
                                               u0 = |u0 | ·
                                                               Ur el
      where uknom is the nominal voltage of the connected terminal and Ur el is the rated voltage
      of the element.
<!-- p.32 -->

    • phiu0 is obtained as:
                                                                      
                                                              ℑ(u0 )           180
                                        phiu0 = arctan                     ·
                                                              ℜ(u0 )            π

    • u1r is obtained from the positive sequence complex voltage as:

                                                               uknom
                                             u1r = ℜ(u1 ) ·
                                                                Ur el

    • u1i is obtained from the positive sequence complex voltage as:

                                                               uknom
                                             u1i = ℑ(u1 ) ·
                                                                Ur el

    • u1 is obtained from the positive sequence complex voltage as:

                                                              uknom
                                               u1 = |u1 | ·
                                                               Ur el

    • U 1 is obtained as:
      for AC elements:
                                                                  √
                                               U 1 = u1 · Ur el        3

      for AC/BI elements:
                                                                
                                                U 1 = u1 · Ur el 2

    • U 1l is obtained as:
      for 2-phase and 3-phase terminals:

                                                 U 1l = u1 · Ur el

      for 1-phase terminals:

                                                    U 1l = U 1

    • phiu1 is obtained as:
                                                                      
                                                              ℑ(u1 )           180
                                        phiu1 = arctan                     ·
                                                              ℜ(u1 )            π

    • u2 is obtained from the negative sequence complex voltage as:

                                                              uknom
                                               u2 = |u2 | ·
                                                               Ur el

    • phiu2 is obtained as:
                                                                      
                                                              ℑ(u2 )           180
                                        phiu2 = arctan                     ·
                                                              ℜ(u2 )            π
<!-- p.33 -->

#### 3.2.5 0,1,2 sequence current related variables for elements

In addition to the phase quantities, also quantities in the positive, negative and zero sequence
are available. I 1 , I 2 and I 0 are obtained when the phase values are transformed to symmetrical
components.

For 3-phase elements:

                                      i0 = 13 (iA + iB + iC )
                                      i1 = 13 iA + a · iB + a2 · iC
                                                                      

                                      i2 = 13 iA + a2 · iB + a · iC
                                                                      

where a = ̸ 120◦

For BI-phase elements (180◦ ):

                                             i0 = 12 (iA + iB )
                                             i1 = 12 (iA − iB )
                                             i2 = 0

For 2-phase elements (120◦ ):

                                            i0 = √13 (iA + iB )
                                            i1 = √13 (iA − iB )
                                            i2 = 0

For 1-phase elements:

                                                  i0 = 0
                                                  i1 = iA
                                                  i2 = 0
<!-- p.34 -->

                 Table 3.12: 0,1,2 sequence current related variables for elements

    Name         Unit       Description
    I0           kA         Zero-Sequence Current, Magnitude
    I0×3         kA         3*I0
    phii0        deg        Zero-Sequence Current, Angle
    i0           p.u        Zero-Sequence Current, Magnitude
    i0r          p.u        Zero-Sequence Current, Real Part
    i0i          p.u        Zero-Sequence Current, Imaginary Part
    I1           kA         Positive-Sequence Current, Magnitude
    phii1        deg        Positive-Sequence Current, Angle
    i1           p.u        Positive-Sequence Current, Magnitude
    i1r          p.u        Positive-Sequence Current, Real Part
    i1i          p.u        Positive-Sequence Current, Imaginary Part
    I2           kA         Negative-Sequence Current, Magnitude
    phii2        deg        Negative-Sequence Current, Angle
    i2           p.u        Negative-Sequence Current, Magnitude
    i2r          p.u        Negative-Sequence Current, Real Part
    i2i          p.u        Negative-Sequence Current, Imaginary Part
    i1P          p.u.       Positive-Sequence Active Current
    i1Q          p.u.       Positive-Sequence Reactive Current
    I1P          kA         Positive-Sequence Active Current
    I1Q          kA         Positive-Sequence Reactive Current
    i2P          p.u.       Negative-Sequence Active Current
    i2Q          p.u.       Negative-Sequence Reactive Current
    I2P          kA         Negative-Sequence Active Current
    I2Q          kA         Negative-Sequence Reactive Current
    phiu0i0      deg        Angle between Voltage and Current in zero sequence system
    phiu1i1      deg        Angle between Voltage and Current in positive sequence system
    phiu2i2      deg        Angle between Voltage and Current in negative sequence system

The result variables from Table 3.12 are calculated as follows:

    • I0 is obtained as the magnitude of the zero sequence current:

                                                    I0 = |I 0 |

    • I0×3 is obtained as 3·I0 for three phase, as 2·I0 for two phase and as I0 for single phase
      systems.
    • phii0 is obtained as:
                                                                        
                                                               ℑ(I 0 )           180
                                        phii0 = arctan                       ·
                                                               ℜ(I 0 )            π

    • i0 is obtained as:
                                                            I0
                                                    i0 =
                                                           Ir el
      where Ir el is the rated current of the element.
    • i0r is obtained as:
                                                           ℜ(I 0 )
                                                  i0r =
                                                            Ir el
<!-- p.35 -->

    • i0i is obtained as:
                                                           ℑ(I 0 )
                                                   i0i =
                                                            Ir el
    • I1 is obtained as the magnitude of the positive sequence current:
                                                    I1 = |I 1 |

    • phii1 is obtained as:
                                                                        
                                                               ℑ(I 1 )           180
                                        phii1 = arctan                       ·
                                                               ℜ(I 1 )            π

    • i1 is obtained as:
                                                            I1
                                                    i1 =
                                                           Ir el
      where Ir el is the rated current of the element.
    • i1r is obtained as:
                                                           ℜ(I 1 )
                                                  i1r =
                                                            Ir el
    • i1i is obtained as:
                                                           ℑ(I 1 )
                                                   i1i =
                                                            Ir el
    • I2 is obtained as the magnitude of the negative sequence current:
                                                    I2 = |I 2 |

    • phii2 is obtained as:
                                                                        
                                                               ℑ(I 2 )           180
                                        phii2 = arctan                       ·
                                                               ℜ(I 2 )            π

    • i2 is obtained as:
                                                            I2
                                                    i2 =
                                                           Ir el
      where Ir el is the rated current of the element.
    • i2r is obtained as:
                                                           ℜ(I 2 )
                                                  i2r =
                                                            Ir el
    • i2i is obtained as:
                                                           ℑ(I 2 )
                                                   i2i =
                                                            Ir el
    • I1P , I1Q, i1P and i1Q are obtained as:
                                           I1P = I1 · cos(φ1 )
                                           I1Q = I1 · sin(φ1 )
                                                                 I1P
                                           i1P = i1 · cos(φ1 ) =
                                                                  Ir el
                                                                 I1Q
                                           i1Q = i1 · sin(φ1 ) =
                                                                 Ir el
      where φ1 is the angle of the complex apparent power in the positive sequence, corre-
      sponds to the angle phiu1i1.
<!-- p.36 -->

    • I2P , I2Q, i2P and i2Q are obtained as:

                                           I2P = I2 · cos(φ2 )
                                           I2Q = I2 · sin(φ2 )
                                                                 I2P
                                           i2P = i2 · cos(φ2 ) =
                                                                  Ir el
                                                                 I2Q
                                           i2Q = i2 · sin(φ2 ) =
                                                                 Ir el
        where φ2 is the angle the complex apparent power in the negative sequence, corresponds
        to the angle phiu2i2.
    • phiu0i0 is obtained as:

                                            phiu0i0 = phiu0 − phii0

    • phiu1i1 is obtained as:

                                            phiu1i1 = phiu1 − phii1

    • phiu2i2 is obtained as:

                                            phiu2i2 = phiu2 − phii2

#### 3.2.6 0,1,2 sequence power-related variables for elements

The total complex apparent power is the sum of apparent powers of all phases:

                                      S sum = S A + S B + S C + S N

where:

                                              S A = U A · I ∗A
                                              S B = U B · I ∗B
                                              S C = U C · I ∗C
                                              S N = U N · I ∗N

and the sequence powers:

For 3-phase elements:

                                             S 1 = 3 · U 1 · I1∗
                                             S 2 = 3 · U 2 · I2∗
                                             S 0 = 3 · U 0 · I0∗

For AC/BI elements (180◦ ):

                                             S 1 = 2 · U 1 · I1∗
                                             S2 = 0
                                             S 0 = 2 · U 0 · I0∗
<!-- p.37 -->

For 2-phase elements (120◦ ):

                                            S 1 = 3/2 · U 1 · I1∗
                                            S2 = 0
                                            S 0 = 3/2 · U 0 · I0∗

where

                                          S sum = S 1 + S 2 + S 0

                 Table 3.13: 0,1,2 sequence power-related variables for elements

    Name          Unit       Description
    P sum         MW         Total Active Power
    Qsum          Mvar       Total Reactive Power
    Ssum          MVA        Total Apparent Power
    cosphisum                Total Power Factor
    tanphisum                Total tan(phi)
    P1            MW         Positive Sequence Active Power
    Q1            Mvar       Positive Sequence Reactive Power
    P2            MW         Negative Sequence Active Power
    Q2            Mvar       Negative Sequence Reactive Power

The result variables from Table 3.13 are calculated as follows:

     • P sum is obtained as:

                                               P sum = ℜ(S sum )

     • Qsum is obtained as:

                                               Qsum = ℑ(S sum )

     • Ssum is obtained as:

                                                 Ssum = |S sum |

     • cosphisum is obtained as:

                                             cosphisum = cos(φs )

       where the angle is defined as:
                                                                        
                                                             ℑ(S sum )
                                           φs = arctan
                                                             ℜ(S sum )

     • tanphisum is obtained as:

                                             tanphisum = tan(φs )

     • P 1 is the positive sequence active power of the element.

                                                   P 1 = ℜ(S1)
<!-- p.38 -->

    • Q1 is the positive sequence reactive power of the element.

                                                   Q1 = ℑ(S1)

    • P 2 is the negative sequence active power of the element.

                                                   P 2 = ℜ(S2)

    • Q2 is the negative sequence reactive power of the element.

                                                   Q2 = ℑ(S2)

#### 3.2.7 Miscellaneous variables (min/max values) for elements

                Table 3.14: Miscellaneous variables (min/max values) for elements

                        Name           Unit           Description
                        T f ct         s              Fault Clearing Time
                        Brkload        %              Breaker Loading

The result variables from Table 3.14 are calculated as follows:

    • T f ct is the minimum from the fault clearing times: T f ctP h:A, T f ctP h:B, T f ctP h:C,
      T f ctP h:N .
    • Brkload is the maximum breaker loading from: BrkloadP h:A, BrkloadP h:B, BrkloadP h:C,
      BrkloadP h:N .
