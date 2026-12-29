# PowerFactory 2025 Technical Reference: Common Result Variables for Terminals and Elements

Source: `TechRef_CommonResultVariables_LoadFlow.pdf`, DIgSILENT PowerFactory 2025, 61 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.6)
  - 1.1 Terminals (p.6)
  - 1.2 Elements (single and multiple port) (p.6)
    - 1.2.1 Currents, Voltages and Powers (p.6)
    - 1.2.2 Bus Results (p.7)
  - 1.3 Grouping Elements (p.7)
- 2 Balanced Load Flow calculation (p.8)
  - 2.1 Result variables for terminals (p.8)
    - 2.1.1 Voltage-related variables for terminals (p.8)
    - 2.1.2 Aggregated power variables for terminals (p.10)
    - 2.1.3 Low-voltage analysis related variables for terminals (p.11)
    - 2.1.4 Feeder losses variables for terminals (p.11)
    - 2.1.5 Max. current and loading for busbars (p.12)
  - 2.2 Result variables for elements (p.12)
    - 2.2.1 Voltage-related variables for elements (p.12)
    - 2.2.2 Current-related variables for elements (p.14)
    - 2.2.3 Power-related variables for elements (p.16)
    - 2.2.4 Miscellaneous variables for elements (p.17)
  - 2.3 Result variables for grouping elements (p.18)
    - 2.3.1 Total results (p.18)
    - 2.3.2 Sum results for generators (p.20)
    - 2.3.3 Sum results for external networks (p.21)
    - 2.3.4 Sum results for motors (p.22)
    - 2.3.5 Sum results for loads (p.22)
    - 2.3.6 Sum results for compensation equipment (p.23)
    - 2.3.7 Interchange flow, Import and Export (p.24)
    - 2.3.8 Losses (p.25)
    - 2.3.9 Statistics (p.29)
- 3 Unbalanced Load Flow calculation (p.31)
  - 3.1 Result variables for terminals (p.31)
    - 3.1.1 Phase voltage related variables for terminals (p.31)
    - 3.1.2 Line-to-line voltage-related variables for terminals (p.33)
    - 3.1.3 Line-to-neutral voltage-related variables for terminals (p.34)
    - 3.1.4 0,1,2 sequence and neutral voltage-related variables for terminals (p.35)
    - 3.1.5 Aggregated power variables for terminals (p.39)
    - 3.1.6 Low-voltage analysis related variables for terminals (p.40)
    - 3.1.7 Feeder losses variables for terminals (p.40)
    - 3.1.8 Max. current and loading for busbars (p.40)
  - 3.2 Result variables for elements (p.41)
    - 3.2.1 Voltage-related variables for elements (p.41)
    - 3.2.2 Current-related variables for elements (p.42)
    - 3.2.3 Miscellaneous variables per phase for elements (p.45)
    - 3.2.4 0,1,2 sequence voltage-related variables for elements (p.45)
    - 3.2.5 0,1,2 sequence current-related variables for elements (p.48)
    - 3.2.6 0,1,2 sequence power-related variables for elements (p.51)
    - 3.2.7 Miscellaneous variables (min/max values) for elements (p.53)
  - 3.3 Result variables for grouping elements (p.53)
- 4 Linear DC Load Flow calculation (p.54)
  - 4.1 Result variables for terminals (p.54)
    - 4.1.1 Voltage-related variables for terminals (p.54)
    - 4.1.2 Power-related variables for terminals (p.55)
    - 4.1.3 Max. power and loading for busbars (p.55)
  - 4.2 Result variables for elements (p.56)
    - 4.2.1 Power-related variables for elements (p.56)
  - 4.3 Result variables for grouping elements (p.56)
    - 4.3.1 Total sum results (p.56)
    - 4.3.2 Sum results for generators (p.57)
    - 4.3.3 Sum results for external networks (p.58)
    - 4.3.4 Sum results for motors (p.58)
    - 4.3.5 Sum results for loads (p.59)
    - 4.3.6 Interchange flow, Import and Export (p.59)
    - 4.3.7 Statistics (p.60)

---
<!-- p.6 -->

## 1 General Description

This document describes the common variables available for monitoring in PowerFactory for
the terminals and for the single- and multiple-port elements (primary equipment). These are the
parameters that can be selected to be displayed in the result boxes and in the flexible data page
of the elements, which are not specific to a certain element.

Variables starting with capital letters are expressed in absolute values and variables starting
with a lower case letters are expressed in per unit values.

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
<!-- p.7 -->

#### 1.2.2 Bus Results

The result variables available in the Bus Results set for the terminals are actually the variables
from the connected terminal i.e. they are the same as the variables available in the Currents,
Voltages and Powers set from the terminals.

There are two differences regarding the identification name:

    • the letter ’n’ is used to denominate that this is a node (terminal) variable

    • the connection-point name is also used

The result variables in p.u. values from this set are based on the terminal. If for a certain
element n:u1:bus1 and m:u1:bus1 are displayed, the result will be different if the rated voltage of
the element differs from the nominal voltage of the terminal.

### 1.3 Grouping Elements

For the grouping elements (ElmNet, ElmArea, ElmZone), there is one set containing common
result variables that can be monitored after a calculation:

    • Calculation Parameters
<!-- p.8 -->

## 2 Balanced Load Flow calculation

The balanced load flow calculations uses positive sequence network representation which is
valid for balanced symmetrical networks. The resulting quantities are positive sequence quanti-
ties.

For DC terminals and elements, the variables displaying imaginary values are zero.

### 2.1 Result variables for terminals

As described in Section 1.2.2, the result variables from the Bus Results set from the port ele-
ments are equivalent to the result variables from the Currents, Voltages and Currents set for the
terminals.

The result variables available for terminals after a balanced Load Flow calculation are presented
in the following sub chapters.

#### 2.1.1 Voltage-related variables for terminals

The voltage related variables for the terminals are all based on the positive-sequence, phase to
ground complex voltage u resulting from the balanced load flow. The relationship between the √
absolute and per unit value voltage is U = u·Ubase where the base voltage is Ubase = uknom/ 3
where uknom is the nominal line-to-line voltage of the terminal.

                           Table 2.1: Voltage related variables for terminals

                Name           Unit       Description
                u1             p.u.       Positive-Sequence Voltage, Magnitude
                u1r            p.u.       Positive-Sequence Voltage, Real-Part
                u1i            p.u.       Positive-Sequence Voltage, Imaginary-Part
                u              p.u.       Voltage, Magnitude
                ur             p.u.       Voltage, Real Part
                ui             p.u.       Voltage, Imaginary Part
                U              kV         Line-Ground Voltage, Magnitude
                Ul             kV         Line-Line Voltage, Magnitude
                phiu           deg        Voltage, Angle
                phiurel        deg        Voltage, Relative Angle
                u1pc           %          Voltage, Magnitude
                upc            %          Voltage, Magnitude
                du             %          Voltage Deviation

The result variables from Table 2.1 are calculated as follows:

    • u1 is obtained as the magnitude of the complex voltage u as:

                                                      u1 = |u|

    • u1r is obtained from the complex voltage u as:

                                                    u1r = ℜ(u)
<!-- p.9 -->

    • u1i is obtained from the complex voltage u as:

                                                    u1i = ℑ(u)

    • u is equal to the positive sequence voltage magnitude:

                                                       u = u1

    • ur is obtained as:

                                                     ur = u1r

    • ui is obtained as:

                                                      ui = u1i

    • U is obtained as:
                                                            √
                                               U = u · uknom 3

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
<!-- p.10 -->

#### 2.1.2 Aggregated power variables for terminals

                         Table 2.2: Aggregated power variables for terminals

                  Name              Unit       Description
                  P gen             MW         Generation, Active Power
                  Qgen              Mvar       Generation, Reactive Power
                  P mot             MW         Motor Load, Active Power
                  Qmot              Mvar       Motor Load, Reactive Power
                  P load            MW         General Load, Active Power
                  Qload             Mvar       General Load, Reactive Power
                  P comp            MW         Compensation (Losses)
                  Qcomp             Mvar       Compensation
                  P net             MW         External Networks, Active Power
                  Qnet              Mvar       External Networks, Reactive Power
                  P f low           MW         Power Flow, Active Power
                  Qf low            Mvar       Power Flow, Reactive Power
                  P out             MW         Outgoing Flow, Active Power
                  Qout              Mvar       Outgoing Power, Reactive Power
                  Sout              MVA        Outgoing Power, Apparent Power
                  cosphiout                    Outgoing Power, Power Factor
                  P balance         MW         Active Power Balance (=0)
                  Qbalance          Mvar       Reactive Power Balance (=0)

The result variables from Table 2.2 are calculated as follows:

    • P gen is the active power sum of all synchronous, asynchronous and static generators con-
      nected to the terminal. If generation is defined in the MV Load (ElmLodmv ), the generated
      active power is also added to this sum.
    • Qgen is the reactive power sum of all synchronous, asynchronous and static generators
      connected to the terminal. If generation is defined in the MV Load (ElmLodmv ), the gen-
      erated reactive power is added to this sum.
    • P mot is the active power sum of all synchronous and asynchronous motors connected to
      the terminal.
    • Qmot is the reactive power sum of all synchronous and asynchronous motors connected
      to the terminal.

    • P load is the active power sum of all loads connected to the terminal.
    • Qload is the reactive power sum of all loads connected to the terminal.
    • P comp is the active power sum of all shunts and filters connected to the terminal.

    • Qcomp is the reactive power sum of all shunts and filters connected to the terminal.
    • P net is the active power sum of all external network elements connected to the terminal.
    • Qnet is the reactive power sum of all external network elements connected to the terminal.
    • P f low is the sum of all active power flowing out of the terminal.

    • Qf low is the sum of all reactive power flowing out of the terminal.
    • P out is the sum of all active power flowing out of the terminal.
<!-- p.11 -->

    • Qout is the sum
                    P of reactive powers of all elements whose active power is flowing out of
      the terminal ( Q if P > 0).
    • Sout is calculated as:
                                                     p
                                            Sout =    P out2 + Qout2

    • cosphiout is obtained as:
                                                                            
                                                                     Qout
                                          cosphiout = arctan
                                                                     P out

    • P balance is the sum of all active power at the terminal. This sum is always zero or near
      zero and is dependent on the maximum acceptable load flow error setting.
    • Qbalance is the sum of all reactive power at the terminal. This sum is always zero or near
      zero and is dependent on the maximum acceptable load flow error setting.

#### 2.1.3 Low-voltage analysis related variables for terminals

                   Table 2.3: Low-voltage analysis related variables for terminals

        Name                    Unit      Description
        umin                    p.u.      Minimum Voltage
        U min                   kV        Minimum Voltage (Line to Neutral)
        dumax                   %         Maximum Voltage Drop along Feeder
        dU max                  kV        Maximum Voltage Drop along Feeder
        dU lmax                 kV        Maximum Voltage Drop along Feeder (Line-Line)
        U lmin                  kV        Minimum Voltage (Line to Line)

The result variables from Table 2.3 are calculated from a low-voltage load flow analysis where
coincidence of low-voltage loads is considered.

#### 2.1.4 Feeder losses variables for terminals

                Table 2.4: Load flow, balanced, feeder losses variables (terminals)

        Name                     Unit      Description
        LossP down               MW        Losses, downstream
        LossQdown                Mvar      Losses, downstream (Reactive Power)
        LossP download           MW        Load losses, downstream
        LossQdownload            Mvar      Load losses, downstream
        LossP downnoload         MW        No load losses, downstream
        LossQdownnoload          Mvar      No load losses, downstream
        du f eed                 %         Voltage difference relative to feeder begin

The result variables from Table 2.4 are calculated as follows:

    • LossP down is the sum of active power load and no-load losses of all elements downward
      the feeder.
<!-- p.12 -->

    • LossQdown is the sum of reactive power load and no-load losses of all elements down-
      ward the feeder.
    • LossP download is the sum of active power load losses of all elements downward the
      feeder.
    • LossQdownload is the sum of reactive power load losses of all elements downward the
      feeder.

    • LossP downnoload is the sum of active power no-load losses of all elements downward
      the feeder.
    • LossQdownnoload is the sum of reactive power no-load losses of all elements downward
      the feeder.

    • du f eed is obtained using the magnitude of the voltage where the feeder is defined uf eeder
      and the local positive sequence voltage magnitude:

                                          du f eed = (uf eeder − u) · 100

#### 2.1.5 Max. current and loading for busbars

                                  Table 2.5: Max. current and loading

        Name                     Unit      Description
        Imax                     kA        Max. Current
        loading                  %         Loading

The maximum current results for busbars are only available for busbars with a bay configuration.
The topological order is defined by the position of the bays (see corresponding bay element
(ElmBay) parameter position). A current is calculated for each section of the busbar. Imax is
then the maximum current of all sections.

If the busbar has a busbar type (TypBar ) with a given rated current (Ir, see the Load Flow page)
assigned, the loading for the busbar is calculated as follows:

                                         loading = Imax/Ir · 100

### 2.2 Result variables for elements

The result variables available for single- and multiple-port elements after a balanced Load Flow
calculation are presented in the following sub chapters.

#### 2.2.1 Voltage-related variables for elements

Similar to the voltage-related variables for terminals, these variables are calculated from the
same positive-sequence, phase-to-ground complex voltage u resulting from the balanced load
flow.

For the element based variables, the relationship between√  the absolute and per unit value volt-
age is U = u·Ubase where the base voltage is Ubase = Ur el / 3 where Ur el is the rated line-to-line
<!-- p.13 -->

voltage of the element. Due to the change in base, the per unit values are multiplied with the
factor uknom/Ur el .

                           Table 2.6: Voltage-related variables for elements

         Name          Unit       Description
         u1            p.u.       Positive-Sequence-Voltage, Magnitude
         u1r           p.u.       Positive-Sequence Voltage, Real-Part
         u1i           p.u.       Positive-Sequence Voltage, Imaginary-Part
         phiu1         deg        Positive-Sequence-Voltage, Angle
         u             p.u.       Voltage, Magnitude
         ur            p.u.       Voltage, Real Part
         ui            p.u.       Voltage, Imaginary Part
         U1            kV         Line-Ground Positive-Sequence-Voltage, Magnitude
         U 1l          kV         Line-Line Positive-Sequence-Voltage, Magnitude

The result variables from Table 2.6 are calculated as follows:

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
    • u is equal to the positive sequence voltage magnitude:
                                                       u = u1

    • ur is obtained as:
                                                     ur = u1r

    • ui is obtained as:
                                                      ui = u1i

    • U 1 is obtained as:
                                                                   √
                                                 U 1 = u · Ur el        3

    • U 1l is obtained as:
                                                   U 1l = u · Ur el
<!-- p.14 -->

#### 2.2.2 Current-related variables for elements

The current-related variables for the elements are all based on the positive-sequence complex
current resulting from the balanced load flow. The relationship between the absolute and per
unit value current is I = i · Ir el .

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

                           Table 2.7: Current-related variables for elements

    Name          Unit      Description
    I1            kA        Positive-Sequence Current, Magnitude
    phii1         deg       Positive-Sequence Current, Angle
    I             kA        Current, Magnitude
    phii          deg       Current, Angle
    i1            p.u.      Positive-Sequence Current, Magnitude
    i1r           p.u.      Positive-Sequence Current, Real Part
    i1i           p.u.      Positive-Sequence Current, Imaginary Part
    i             p.u.      Current, Magnitude
    ir            p.u.      Current, Real Part
    ii            p.u.      Current, Imaginary Part
    i1P           p.u.      Positive-Sequence Active Current
    i1Q           p.u.      Positive-Sequence Reactive Current
    I1P           kA        Positive-Sequence Active Current
    I1Q           kA        Positive-Sequence Reactive Current
    phiui         deg       Angle between Voltage and Current
    phiu1i1       deg       Angle between Voltage and Current in positive sequence system
    inet          p.u.      Current, Magnitude, referred to network

The result variables from Table 2.7 are calculated as follows:

    • I1 is obtained as the amplitude of the complex current I:

                                                        I1 = |I|

    • phii1 is obtained from the complex voltage inet as:
                                                         
                                                     ℑ(I)     180
                                    phii1 = arctan          ·
                                                     ℜ(I)      π
<!-- p.15 -->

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
<!-- p.16 -->

#### 2.2.3 Power-related variables for elements

The apparent power is calculated as S = 3 · U 1 · I ∗ where U 1 is the positive sequence voltage.

                            Table 2.8: Power-related variables for elements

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

The result variables from Table 2.8 are calculated as follows:

    • S is obtained as the magnitude of the apparent power:

                                                      S = |S|

    • P is obtained as:

                                                     P = ℜ(S)

    • Q is obtained as:

                                                     Q = ℑ(S)

    • cosphi is obtained as:
                                                                      
                                                                    Q            P
                                       cosphi = cos arctan                   =
                                                                    P            S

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
<!-- p.17 -->

    • cosphisum is obtained as:

                                               cosphisum = cosphi

    • tanphisum is obtained as:

                                               tanphisum = tanphi

    • Spu is obtained as:
                                                       √
                                               Spu =       3 · uknom · I

#### 2.2.4 Miscellaneous variables for elements

                           Table 2.9: Miscellaneous variables for elements

                         Name           Unit             Description
                         T f ct         s                Fault Clearing Time
                         Brkload        %                Breaker Loading
                         Imax           kA               Maximum Current
                         Smax           MVA              Maximum Power

The result variables from Table 2.9 are calculated as follows:

    • T f ct gives the fault clearing time of a fuse or a relay located in the local cubicle. If the
      fuse/relay model is not triggered with the Load Flow current, a default value of 9999,999s
      is used.
    • Brkload is obtained as:
                                                              I
                                           Brkload =               · 100
                                                           BrkInom
        where BrkInom is the rated current of a switch (input parameter Inom in TypSwitch).
    • Imax is the maximum current from low-voltage load flow analysis (coincidence of low-
      voltage loads is considered).

    • Smax is obtained as:
                                                     √
                                          Smax =         3 · uknom · Imax
<!-- p.18 -->

### 2.3 Result variables for grouping elements

#### 2.3.1 Total results

                      Table 2.10: Total variables (generation and consumption)

        Name              Unit      Description                              Short Descr.
        T otgenP          MW        Total Generation, Active Power           Total P gen.
        T otgenQ          Mvar      Total Generation, Reactive Power         Total Q gen.
        T otconsP         MVA       Total Consumption, Active Power          Total P cons.
        T otconsQ                   Total Consumption, Reactive Power        Total Q cons.
        T otP             MW        Total Demand
        T otLoadP         MW        Total Load, Active Power
        T otLoadQ         Mvar      Total Load, Reactive Power
        T otLoadS         MVA       Total Load, Apparent Power
        T otLoadcos       Mvar      Total Load, Power Factor
        U nsupP           MW        Unsupplied Demand
        SupP              MW        Supplied Demand

The “Total Generation, Active Power” (T otgenP ), is the sum of all active power fed into the
system; that is, for generators when P > 0, and for loads when P < 0. Correspondingly,
the reactive power (T otgenQ) is the sum of all reactive power infeed to the system; e.g. for
generators when Q > 0, and for loads when Q < 0.

The “Total Consumption, Active Power” (T otconP ), is the sum of all active power consumption
from the system; e.g. for loads when P > 0, and for generators when P < 0.
Correspondingly, the reactive power is the sum of all reactive power consumption from the
system; e.g. for loads when Q > 0, and for generators when Q < 0.

Notes:

    • The losses of compensation models (see Compensation (Losses) in Table 2.16) are not
      taken into account for the active power consumption.
    • The reactive power of rectifier/inverter models (ElmRecmono, ElmRec or ElmHvdclcc) are
      taken into account for the reactive power consumption.
    • The reactive power of PWM Converters (ElmVscmono or ElmVsc) are dependent on the
      sign of Q, and are therefore assigned to the generation (when Q > 0), or to the consump-
      tion (when Q < 0), accordingly.

The demand quantities (T otP ,U nsupP and SupP ) take all load models and all motors into
account. The total demand (T otP ) and total load, active and reactive power is then:

                                       T otP = LoadP nom + M otP nom
                                 T otLoadP = LoadP + M otP
                                 T otLoadQ = LoadQ + M otQ

where:

    • LoadP nom is the nominal power of all load models; see Table 2.15
    • M otP nom is the sum of the nominal active power of all motors
<!-- p.19 -->

    • LoadP , LoadQ is the active and reactive power of all load models; see Table 2.15
    • M otP , M otQ is the active and reactive power of all motor models; see Table 2.14

The active power is split into unsupplied and supplied loads and motors.

                                                                             p
The “Total Load, Apparent Power”, (T otLoadS), is then T otLoadS =               T otLoadP 2 + T otLoadQ2
and the power factor is T otLoadcos = T otLoadP/T otLoadS.

For zones (ElmZone) and areas (ElmArea) the following additional quantities are available:

                        Table 2.11: Reactive power capacity related variables

              Name                      Unit       Description
              RU C Lead                 Mvar       Used Reactive Capacity Lead
              RU C Lag                  Mvar       Used Reactive Capacity Lag
              RSC Lead                  Mvar       Spare Reactive Capacity Lead
              RSC Lag                   Nvar       Spare Reactive Capacity Lag
              Q shgain                  Mvar       Reactive Power Shunt Gain
              ConnM var max             Mvar       Connected MVAR Capacity (max)
              ConnM var min             Mvar       Connected MVAR Capacity (min)

The used reactive capacity lead and lag is:
                X
  RU C Lead =      Qgen − Qcomp,L          when the sign of Qgen is the same as that of Pgen
                X
   RU C Lag =      Qgen − Qcomp,C           when the sign of Qgen is different to that of Pgen

where

    • Qcomp,L is the reactive power consumption of shunts/filter and SVS (positive for reactors);
    • Qcomp,C is the reactive power infeed to the system of shunts/filters and SVSs (negative for
      capacitors);
    • Qgen is the reactive power of the generator model;
    • Pgen is the active power of the generator model.

If Pgen is zero (< 0.0001 MW) and the generator is feeding reactive power into the system, the
reactive power is added to the RU C Lead quantity, otherwise to the RU C Lag quantity.

The connected MVAR capacity (min,max) (only for spinning machines, shunts/filters and SVSs)
is:
                                                  X
                             ConnM var max =         Qmax
                                                  X
                              ConnM var min =        Qmin

Is should be noted that Qmax is positive for all capacitive shunts/filters and Qmin is negative for
all reactive shunts/filters.

The following generator models are taken into account:

    • Synchronous generators (ElmSym);
<!-- p.20 -->

    • Asynchronous generators (ElmAsm) configured as a DFIG;
    • Static generators (ElmGenstat);
    • PV systems (ElmPvsys);

The spare reactive capacity is then the difference between the min., max. reactive power of the
generators, shunts/filters and SVSs, and the actual reactive power:
                                               X
                                 RSC Lead =        Qgen − Qmin
                                               X
                                  RSC Lag =        Qmax − Qgen

The reactive power shunt gain, (Q shgain), is the sum of the actual reactive power for shunts/filters
(ElmShnt).

#### 2.3.2 Sum results for generators

The following elements are taken into account:

    • Synchronous Generators (ElmSym, configured as a generator)
    • Asynchronous Generators (ElmAsm, configured as a generator)
    • Static generators (ElmGenstat)
    • PV Systems (ElmPvsys)
    • DC Generators (with one or two terminals) (ElmDcm and ElmDcmbi, configured as a
      generator)
    • DFIG Generators (ElmAsmsc, configured as a generator)
    • MV loads (ElmLodmv, only the generation part

                           Table 2.12: Sum-related variables for generators

        Name              Unit      Description                               Short Descr.
        GenP              MW        Generators, Active Power                  Generators, P
        GenQ              Mvar      Generators, Reactive Power                Generators, Q
        GenS              MVA       Generators, Apparent Power                Generators, S
        Gencos                      Generators, Power Factor
        GenP nom          MW        Generators, Nominal Active Power
        GenQnom           Mvar      Generators, Nominal Reactive Power
        GenSnom           MVA       Generators, Nominal Apparent Power
        Gencosnom                   Generators, Nominal Power Factor
        GenP dif f        MW        Generators, difference between nomi-
                                    nal and actual active power
        GenQdif f         Mvar      Generators, difference between nomi-
                                    nal and actual reactive power
        GenP disp         MW        Generators, Dispatch Active Power
        GenP mism         MW        Generators, difference between actual
                                    and dispatched active power
        GenP spinres MW             Generators, difference between maxi-
                                    mum and actual active power
        GenQspinres Mvar            Generators, difference between maxi-
                                    mum and actual reactive power
        cst disp          X1 /h     Total Production Costs
<!-- p.21 -->

1
    : X is replaced by the currency unit of the project (USD, EUR, GBP, ... ).

GenP and GenQ is the sum of the active and reactive power of all generators assigned to the
grouping object, regardless of the sign; e.g. if the generator consumes power (negative active
or reactive power).
                                            p
The apparent power, GenS, is then GenS = GenP 2 + GenQ2 and the power factor is Gencos =
GenP/GenS.

The nominal active and reactive power (GenP nom and GenQnom) are calculated based on the
rated apparent power and rated power factor of the generators. The difference between the
nominal and actual active and reactive power (GenP dif f and GenQdif f is then GenP dif f =
GenP nom − GenP and GenP dif f = GenQnom − GenQ.

The dispatched active power GenP disp is the sum of the entered dispatched active power,
including the wind generation scaling factor of the zone (ElmZone) and the generator scaling
factor from the Load Flow command. The difference between the actual and dispatched active
power is then GenP mism = GenP − GenP disp.

The difference between the maximum and actual active, reactive power (GenP spinres and
GenQspinres) is only for generators with the option Consider for region spinning reserve en-
abled (see the Load Flow page ⇒ Advanced). The external grid (ElmXnet) is also taken into
account.
Note: The option is enabled by default for synchronous machines and disabled for static gener-
ators, PV systems, asynchronous machines and external grids. DFIG machines and MV loads
(ElmAsmsc and ElmLodmv ) are not taken into account.

                                                      X
                                   GenP spinres =         (Pmax − Pgen )
                                                      X
                                   GenQspinres =          (Qmax − Qgen )

where Pgen is the active power, Qgen the reactive power and Pmax , Qmax are the maximum
active and reactive power of the generator, respectively.

The total production cost (cst disp) is calculated as follows and only considers synchronous gen-
erators (ElmSym), static generators (ElmGenstat, external grids (ElmXnet) and asynchronous
generators (ElmAsm) configured as a DFIG.

#### 2.3.3 Sum results for external networks

The following elements are taken into account:

      • External Grids (ElmXnet)
      • AC Voltage Sources (with one or two terminals) (ElmVac and ElmVacbi), but only if not
        used as an earthing model (voltage setpoint < 1.−6 ).
      • DC Voltage Sources (with one or two terminals) (ElmDcu and ElmDcubi), but only if not
        used as an earthing model (|voltage setpoint| < 1.−6 ).
      • Batteries (with one or two terminals) (ElmBattery and ElmBatterybi)
<!-- p.22 -->

                       Table 2.13: Sum-related variables for external networks

    Name              Unit       Description                                 Short Descr.
    N etP             MW         External Networks, Active Power             External Networks, P
    N etQ             Mvar       External Networks, Reactive Power           External Networks, Q
    N etS             MVA        External Networks, Apparent Power           External Networks, S
    N etcos                      External Networks, Power Factor

N etP and N etQ is the sum of the active and reactive power of all external network models
assigned to the grouping object, regardless of the sign (consumption or infeed of power).
                                          p
The apparent power N etS is then N etS = N etP 2 + N etQ2 and the power factor is N etcos =
N etP/N etS.

#### 2.3.4 Sum results for motors

The following elements are taken into account:

    • Synchronous Motors (ElmSym, configured as a motor)
    • Asynchronous Motors (ElmAsm, configured as a motor)
    • DC Motors (with one or two terminals) (ElmDcm and ElmDcmbi, configured as a motor)
    • DFIG Motors (ElmAsmsc, configured as a motor)

                             Table 2.14: Sum-related variables for motors

        Name              Unit      Description                                 Short Descr.
        M otP             MW        Motor Loads, Active Power                   Motors, P
        M otQ             Mvar      Motor Loads, Reactive Power                 Motors, Q
        M otS             MVA       Motor Loads, Apparent Power                 Motors, S
        M otcos                     Motor Loads, Power Factor

The variables M otP and M otQ are the sum of the active and reactive power of all motors
assigned to the grouping object, respectively, regardless of the sign; e.g. if the motor infeeds
power (negative active or reactive power).
                                           p
The apparent power, M otS, is then M otS = M otP 2 + M otQ2 and the power factor is M otcos =
M otP/M otS.

#### 2.3.5 Sum results for loads

The following elements are taken into account:

    • General Loads (ElmLod)

    • MV Loads (ElmLodmv, load part only)
    • LV Loads (ElmLodlv )
    • DC Loads (with one or two terminals) (ElmLoddc and ElmLoddcbi)
<!-- p.23 -->

    • Trains (AC or DC) (ElmTrain)

    • AC Current Sources (with one or two terminals) ((ElmIac and ElmIacbi)
    • DC Current Sources (with one or two terminals) ((ElmDci and ElmDcibi)
    • Impulse Sources (ElmImpulse)

    • Lines with line loads (ElmLne with ElmLodlvp)

                              Table 2.15: Sum-related variables for loads

        Name             Unit      Description                               Short Descr.
        LoadP            MW        Loads, Active Power                       Loads, P
        LoadQ            Mvar      Loads, Reactive Power                     Loads, Q
        LoadS            MVA       Loads, Apparent Power                     Loads, S
        Loadcos                    Loads, Power Factor
        LoadP nom        MW        Loads, Nominal Active Power               Loads, P
        LoadQnom         Mvar      Loads, Nominal Reactive Power             Loads, Q
        LoadSnom         MVA       Loads, Nominal Apparent Power             Loads, S
        Loadcosnom                 Loads, Nominal Power Factor
        LoadP dif f      MW        Loads, difference between nominal         Loads, dP(Un-U)
                                   and actual active power
        LoadQdif f       Mvar      Loads, difference between nominal         Loads, dQ(Un-U)
                                   and actual reactive power
        LoadP dem        MW        Loads, Active Power Demand
        LoadP mism       MW        Loads, difference between actual ac-
                                   tive power and demand

LoadP and LoadQ are the sum of the active and reactive power of all loads assigned to the
grouping object, respectively, regardless of the sign; e.g. if the load infeeds power (negative
active or reactive power).
                                                  p
The apparent power, LoadS, is then LoadS =          LoadP 2 + LoadQ2 and the power factor is
Loadcos = LoadP/LoadS.

The nominal active and reactive power, LoadP nom and LoadQnom, respectively, are calculated
based on the dispatched active and reactive power of the loads, including the entered scaling
factor (scale0), the load scaling factor of the corresponding zone (ElmZone) and the load scaling
factor of the Load Flow command.

The difference between the nominal and actual active, reactive power, LoadP dif f and LoadQdif f ,
is then LoadP dif f = LoadP nom − LoadP and LoadP dif f = LoadQnom − LoadQ.
It should be noted that the difference can be caused by, for example, the load flow being cal-
culated using the Distributed slack by load option, or when the loads are voltage dependent or
scaled via feeder load scaling.

The active power demand for loads (LoadP dem) is equal to the nominal active power of the
loads. The differences between the actual active power and demand, LoadP mism, is then
LoadP mism = LoadP − LoadP dem.

#### 2.3.6 Sum results for compensation equipment

The following elements are taken into account:
<!-- p.24 -->

    • Static Var System (ElmSvs)
    • Shunt/Filters, AC and DC (ElmShnt)
    • Line compensation (ElmLnecomp)
    • Harmonic Filters (ElmFilter )
    • AC Voltage Sources (with one terminal) (ElmVac), only if used as an earthing model
      (voltage setpoint < 1.−6 ).
    • DC Voltage Sources (with one or two terminals) (ElmDcu and ElmDcubi), only if used as
      an earthing model (|voltage setpoint| < 1.−6 ).

                         Table 2.16: Sum-related variables for compensation

                  Name               Unit      Description
                  CompP              MW        Compensation (Losses)
                  CompQ              Mvar      Compensation, C
                  ComprQ             Mvar      Compensation, L

The compensation losses, CompP , are the total losses of all compensation elements assigned
to the grouping object (i.e. the sum of the active power).

Compensation, C (CompQ) is the sum of the reactive power of all compensation elements
assigned to the grouping object when Q < 0 (i.e. feeding reactive power into the system).

Compensation, L (CompQr) is the sum of the reactive power of all compensation elements
assigned to the grouping object when Q > 0 (i.e. consuming reactive power from the system).

#### 2.3.7 Interchange flow, Import and Export

                                 Table 2.17: Interchange flow variables

    Name              Unit      Description                                  Short Descr.
    ExportP           MW        Export, Active Power                         Export, P
    ExportQ           Mvar      Export, Reactive Power                       Export, Q
    ImportP           MW        Import, Active Power                         Import, P
    ImportQ           Mvar      Import, Reactive Power                       Import, Q
    InterP            MW        Interchange Flow, Active Power               Interchange Flow, P
    InterQ            Mvar      Interchange Flow, Reactive Power             Interchange Flow, Q
    ptot              MW        Total Area Exchange Power

For the export and import active and reactive power (ExportP , ExportQ, ImportP , ImportQ),
all models are considered where the grouping is different; e.g. for lines, transformers between
different grids, zones or areas. Elements with only one terminal connection are taken into
account when the corresponding terminal is in a different grouping to that of the element. It
should be noted that the export power and import power quantities are always positive.

The interchange flow of the active and reactive power, InterP and InterQ, is positive when the
power is exported and calculated as follows:

                                     InterP = ExportP − ImportP
                                     InterQ = ExportQ − ImportQ
<!-- p.25 -->

The total area exchange power, ptot, is equal to the interchange flow active power, InterP , and
is only available for grids (ElmNet).

#### 2.3.8 Losses

The losses for elements with more than one connection are distributed depending on the option
Loss assignment (see the Load Flow page) when the model is connected between two different
grouping elements; e.g. inter grid/area/zone lines, transformers, etc).

The losses are assigned as follows:

    • According to grouping: the losses are assigned to the grouping element;
    • Uniformly distributed: the losses are split and assigned 50/50;

    • To terminal i/j (HV,LV...): the losses are assigned to the corresponding grouping of the
      terminal.

2.3.8.1    Total Losses

                                         Table 2.18: Total losses

     Name               Unit      Description                                Short Descr.
     LossP              MW        Losses, Active Power                       Losses, P
     LossQ              Mvar      Losses, Reactive Power                     Losses, Q
     LossP ld           MW        Losses, Active Power (load)                Losses, P (load)
     LossQld            Mvar      Losses, Reactive Power (load)              Losses, Q (load)
     LossP nld          MW        Losses, Active Power (no load)             Losses, P (no load)
     LossQnld           Mvar      Losses, Reactive Power (no load)           Losses, Q (no load)

Losses are calculated for elements with more than one connection as the sum of the active
power for all connections:
                                                       n
                                                       X
                                            P loss =         Pbus(i)
                                                       i=1
                                                       Xn
                                            Qloss =          Qbus(i)
                                                       i=1

where n is the number of terminal connections.

The total losses are then the sum of all model losses for the corresponding assigned grouping
element, depending on the Loss assignment parameter.

Note:

    • For lines with line loads, the active and reactive power of the loads are not taken into
      account.
    • Models with AC and DC connections (e.g. rectifier/inverter models (ElmRecmono, ElmRec
      or ElmHvdclcc) or PWM converters (ElmVscmono or ElmVsc)) are not taken into account
      for the reactive power losses (LossQ).
<!-- p.26 -->

     • Voltage and current source models and DC machines with two connections are not taken
       into account.
     • Compensation (Losses) (CompP ) (see Section 2.3.6) are also taken into account for the
       active power losses (LossQ).

The losses, active and reactive power (no load) are the losses for branch elements with a shunt;
e.g. the iron losses, no load current (magnetising reactance) for transformers or for lines the
with a given insulation factor or conductance.

The losses, active and reactive power (load) (LossP ld and LossQld) are then calculated as
follows:

                                     LossP ld = LossP − LossP nld
                                     LossQld = LossQ − LossQnld

Note:

     • Compensation (Losses) (CompP ) (see Section 2.3.6) are always taken into account for
       the losses, active power (load) (LossP ld). For compensation models the no load losses
       equal zero.

2.3.8.2   Line Losses

Line losses are calculated for all AC or DC line models (ElmLne).

                                          Table 2.19: Line losses

    Name             Unit      Description                                    Short Descr.
    LossP lne        MW        Line Losses, Active Power                      Line Losses, P
    LossQlne         Mvar      Line Losses, Reactive Power                    Line Losses, Q
    LossP ldlne      MW        Line Losses, Active Power (load)               Line Losses, P (load)
    LossQldlne       Mvar      Line Losses, Reactive Power (load)             Line Losses, Q (load)
    LossP nldlne     MW        Line Losses, Active Power (no load)            Line Losses, P (no load)
    LossQnldlne      Mvar      Line Losses, Reactive Power (no load)          Line Losses, Q (no load)

Losses for a line are calculated as follows:
                                            2
                                            X
                                 P loss =         Pbus(i) − Pload − Pcomp,i
                                            i=1
                                            2
                                            X
                                 Qloss =          Qbus(i) − Qload − Qcomp,i
                                            i=1

The total line losses are then the sum of all line losses for the corresponding assigned grouping
element, depending on the Loss assignment parameter.

Note:

     • The active and reactive power of the defined line loads (Pload , Qload ) are not taken into
       account for the line loss calculation.
<!-- p.27 -->

      • The active and reactive power of line compensation (Pcomp,i , Qcomp,i ) are not taken into
        account for the line loss calculation.

The line losses, active and reactive power (no load) (LossP nldlne and LossQnldlne) are calcu-
lated as follows:
                                                 X
                                LossP nldlne =      Gload/1000
                                                 X
                                LossQnldlne =       −Cload

where:

      • Gload is the Active no load losses, total of a line in kW
      • Cload is the Capacitive Losses, total of a line in Mvar

For details please see Technical Reference of the Overhead Line Models, Section ‘Losses’.

The losses, active and reactive power (load) (LossP ldlne and LossQldlne) are then calculated
as follows:

                                LossP ldlne = LossP lne − LossP nldlne
                                LossQldlne = LossQlne − LossQnldlne

2.3.8.3    Transformer Losses

Transformer losses are calculated for all transformer models (ElmTr2, ElmTr3, ElmTr4, ElmTrb,
ElmVoltreg), and additionally for MV loads (ElmLodmv ) when a transformer is specified in the
corresponding distribution transformer type (TypDistrf ).

                                     Table 2.20: Transformer losses

    Name            Unit      Description                                    Short Descr.
    LossP trf       MW        Transformer Losses, Active Power               Transformer Losses, P
    LossQtrf        Mvar      Transformer Losses, Reactive Power             Transformer Losses, Q
    LossP ldtrf     MW        Transformer Losses, Active Power               Transformer Losses, P
                              (load)                                         (load)
    LossQldtrf      Mvar      Transformer Losses, Reactive Power             Transformer Losses, Q
                              (load)                                         (load)
    LossP nldtrf    MW        Transformer Losses, Active Power (no           Transformer Losses, P
                              load)                                          (no load)
    LossQnldtrf     Mvar      Transformer Losses, Reactive Power             Transformer Losses, Q
                              (no load)                                      (no load)

Losses are calculated for all transformers as the sum of the active power for all connections:
                                                       n
                                                       X
                                            P loss =         Pbus(i)
                                                       i=1
                                                       Xn
                                            Qloss =          Qbus(i)
                                                       i=1

where n is the number of terminal connections.
<!-- p.28 -->

The total transformer losses are then the sum of all transformer losses for the corresponding
assigned grouping element, depending on the Loss assignment parameter.

Note:

    • In addition, the losses for the MV load with distribution transformers are also taken into
      account. For details please see Technical Reference of the MV Load, Section ‘Calculation
      Quantities’.

The transformer losses, active and reactive power (no load) (LossP nldtrf and LossQnldtrf )
are calculated as follows:
                                             X
                              LossP nldtrf =    Gmload/1000
                                             X
                              LossQnldtrf =     Xmload/1000

where:

    • Gmload is the Iron Losses of a transformer or distribution transformer of an MW load in
      kW
    • Xmload is the Magnetising Losses of a transformer or distribution transformer of an MW
      load in kvar

For further details please see the Technical Reference of the Two-Winding Transformer (3-
Phase), Chapter ‘Losses’.

The losses, active and reactive power (load) (LossP ldtrf and LossQldtrf ) are then calculated
as follows:

                                LossP ldtrf = LossP trf − LossP nldtrf
                                LossQldtrf = LossQtrf − LossQnldtrf
<!-- p.29 -->

#### 2.3.9 Statistics

                                           Table 2.21: Statistics

    Name            Description                          Classes
    n ele           Number of Elements
    n area1         Number of Connected Grids
    n volt          Number of Voltage Levels
    n sta2          No. of Substations                   ElmSubstat and ElmTrfstat
    n bar           No. of Busbars                       ElmTerm, Usage: Busbar
    n term          No. of Terminals                     ElmTerm, Usage: Junction Node or Internal Node
    n lne           No. of Lines                         ElmLne
    n 2wt2          No. of 2-w Trfs.                     ElmTr2 and ElmTrb
    n 3wt2          No. of 3-w Trfs.                     ElmTr3
    n 4wt2          No. of 4-w Trfs.                     ElmTr4
    n sym           No. of syn. Machines                 ElmSym
    n asm           No. of asyn. Machines                ElmAsm and ElmAsmsc
    n stg           No. of Static Generators             ElmGenstat
    n pvs           No. of PV Systems                    ElmPvsys
    n lod           No. of Loads                         ElmLod, ElmLodmv, ElmLodlv, ElmLoddc, ElmLoddcbi,
                                                         ElmIac, ElmIacbi, ElmDci, ElmDcibi, ElmTrain
    n svs2          No. of SVS                           ElmSvs
    n shnt2         No. of Shunts/Filters                ElmShnt, ElmFilter and ElmVac,ElmDcu used as an earth-
                                                         ing element (uset < 1−6 )
    n other2        No. of Other Elements
    n cust          Number of Customers                  ElmLod, ElmLodmv, ElmLodlv, ElmLoddc, ElmLoddcbi. In
                                                         addition are line loads (ElmLodlvp) also taken into account
    n cunsu2        Number of unsupplied Cus-            see n cust
                    tomers
    n unsup2        Number of unsupplied Loads           see n lod and in addition motors are also taken into ac-
                                                         count (ElmSym, ElmAsm, ElmAsmsc, ElmDcm, ElmD-
                                                         cmbi)

Notes:

      • 1 : For zones (ElmZone), a corresponding parameter is available: Number of Connected
        Zones, n zones; and for areas, ElmArea: Number of Connected Areas, n areas.
      • 2 : Not available for zones (ElmZone) and areas (ElmArea).

In addition, the following statistics are available:

                                           Table 2.22: Statistics

    Name                           Description
    N rOvlBranch                   Number of overloaded branch components
    N rGenQM ax                    Number of generators above their maximum reactive power limit
    N rGenQM in                    Number of generators below their minimum reactive power limit
    N rT ermM in                   Number of terminals below their minimum voltage limit
    N rT ermM ax                   Number of terminals above their maximum voltage limit

where:
<!-- p.30 -->

    • N rOvlBranch is the number of elements with more than one connection (pure neutral
      wire connections are not taken into account) where loading > 100%
    • N rGenQM ax is the number of synchronous generators (ElmSym), static generators (Elm-
      Genstat) and PV systems (ElmPvsys) where Q > Qmax + eps
    • N rGenQM in is the number of synchronous generators (ElmSym), static generators (Elm-
      Genstat) and PV systems (ElmPvsys) where Q < Qmin − eps

    • N rT ermM in is the number of calculation nodes where u < vmin (vmin, see the Load
      Flow page of the terminal (ElmTerm)). It should be noted that unsupplied nodes are not
      taken into account.
    • N rT ermM ax is the number of calculation nodes where u > vmax (vmax, see the Load
      Flow page of the terminal (ElmTerm))

The variable eps is the maximum acceptable allowed load flow error (see the Load Flow com-
mand), multiplied by 5.

The following are only available for grids (ElmNet):

                            Table 2.23: Overall statistics for summary grid

            Name              Description
            n iso             No. of Isolated Areas
            n isoof f         No. of Unsupplied Isolated Areas

An unsupplied isolated area is, for example, a terminal without a reference machine.
<!-- p.31 -->

## 3 Unbalanced Load Flow calculation

The balanced load flow calculations uses multi-phase network representation which is valid for
unbalanced networks. The resulting quantities are phase quantities.

For DC terminals and elements, the variables displaying imaginary values are zero.

### 3.1 Result variables for terminals

As described in Section 1.2.2, the result variables from the Bus Results set from the port ele-
ments are equivalent to the result variables from the Currents, Voltages and Currents set for the
terminals.

The result variables available for terminals after an unbalanced Load Flow calculation are pre-
sented in the following sub chapters.

#### 3.1.1 Phase voltage related variables for terminals

The voltage-related variables for terminals are all based on the phase-to-ground complex volt-
ages uA , uB and uC resulting from the unbalanced load flow. The relationship between the ab-√
solute and per unit value voltage is U A = uA ·Ubase where the base voltage is Ubase = uknom/ 3
where uknom is the nominal line-to-line voltage of the terminal.

                       Table 3.1: Phase voltage related variables for terminals

                  Name               Unit      Description
                  ur:A               p.u.      Line-Ground Voltage, Real Part
                  ur:B               p.u.      Line-Ground Voltage, Real Part
                  ur:C               p.u.      Line-Ground Voltage, Real Part
                  ui:A               p.u.      Line-Ground Voltage, Real Part
                  ui:B               p.u.      Line-Ground Voltage, Real Part
                  ui:C               p.u.      Line-Ground Voltage, Real Part
                  u:A                p.u.      Line-Ground Voltage, Magnitude
                  u:B                p.u.      Line-Ground Voltage, Magnitude
                  u:C                p.u.      Line-Ground Voltage, Magnitude
                  upc:A              %         Line-Ground Voltage, Magnitude
                  upc:B              %         Line-Ground Voltage, Magnitude
                  upc:C              %         Line-Ground Voltage, Magnitude
                  du:A               %         Voltage Deviation
                  du:B               %         Voltage Deviation
                  du:C               %         Voltage Deviation
                  U :A               kV        Line-Ground Voltage, Magnitude
                  U :B               kV        Line-Ground Voltage, Magnitude
                  U :C               kV        Line-Ground Voltage, Magnitude
                  phiu:A             deg       Line-Ground Voltage, Angle
                  phiu:B             deg       Line-Ground Voltage, Angle
                  phiu:C             deg       Line-Ground Voltage, Angle

The result variables from Table 3.1 are calculated as follows:

    • ur:A, ur:B, ur:C are the real part quantities of the resulting complex line-to-ground volt-
<!-- p.32 -->

      ages:

                                                   ur:A = ℜ(uA )
                                                  ur:B = ℜ(uB )
                                                  ur:C = ℜ(uC )

    • ui:A, ui:B, ui:C are the imaginary part quantities of the resulting complex line-to-ground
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
      for AC terminals (120◦ ):
                                                                    √
                                             U :A = u:A · uknom  3
                                                              √
                                            U :B = u:B · uknom 3
                                                              √
                                            U :C = u:C · uknom 3

      for AC/BI terminals (180◦ ):
                                                                
                                              U :A = u:A · uknom 2
                                                                
                                              U :B = u:B · uknom 2
                                                                
                                              U :C = u:C · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiu:A, phiu:B, phiu:C are obtained as:
                                                              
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
<!-- p.33 -->

#### 3.1.2 Line-to-line voltage-related variables for terminals

The line-to-line voltages are calculated as the difference between the two phases:

for AC terminals (120◦ ):
                                                               √
                                            ulA = (uA − uB )        3
                                                               √
                                            ulB = (uB − uC )        3
                                                               √
                                            ulC = (uC − uA )        3

for AC/BI terminals (180◦ ):
                                                            
                                            ulA = (uA − uB ) 2
                                                            
                                            ulB = (uB − uC ) 2
                                                            
                                            ulC = (uC − uA ) 2

For a system containing two phases only the corresponding voltage phase difference is available
(ulA or ulB or ulC ).

For single phase systems, the line-to-line voltages are not available (cannot be calculated).

                    Table 3.2: Line-to-line voltage-related variables for terminals

                  Name               Unit      Description
                  ul:A               p.u.      Line to Line Voltage, Magnitude
                  ul:B               p.u.      Line to Line Voltage, Magnitude
                  ul:C               p.u.      Line to Line Voltage, Magnitude
                  ulpc:A             %         Line to Line Voltage, Magnitude
                  ulpc:B             %         Line to Line Voltage, Magnitude
                  ulpc:C             %         Line to Line Voltage, Magnitude
                  U l:A              kV        Line to Line Voltage, Magnitude
                  U l:B              kV        Line to Line Voltage, Magnitude
                  U l:C              kV        Line to Line Voltage, Magnitude
                  phiul:A            deg       Line to Line Voltage, Angle
                  phiul:B            deg       Line to Line Voltage, Angle
                  phiul:C            deg       Line to Line Voltage, Angle

The result variables from Table 3.2 are calculated as follows:

    • ul:A, ul:B, ul:C are the magnitudes of the line-to-line voltages:

                                                    ul:A = |ulA |
                                                   ul:B = |ulB |
                                                    ul:C = |ulC |

    • ulpc:A, ulpc:B, ulpc:C are obtained as:

                                                ulpc:A = ul:A · 100
                                               ulpc:B = ul:B · 100
                                               ulpc:C = ul:C · 100
<!-- p.34 -->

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

#### 3.1.3 Line-to-neutral voltage-related variables for terminals

The line-to-neutral voltages are calculated as the difference between the phase and neutral
complex voltages:
                                              ulnA = uA − un
                                              ulnB = uB − un
                                              ulnC = uC − un

                  Table 3.3: Line-to-neutral voltage-related variables for terminals

           Name              Unit      Description
           uln:A             p.u.      Line-Neutral Voltage, Magnitude
           uln:B             p.u.      Line-Neutral Voltage, Magnitude
           uln:C             p.u.      Line-Neutral Voltage, Magnitude
           U ln:A            kV        Line-Neutral Voltage, Magnitude
           U ln:B            kV        Line-Neutral Voltage, Magnitude
           U ln:C            kV        Line-Neutral Voltage, Magnitude
           phiuln:A          deg       Line-Neutral Voltage, Angle
           phiuln:B          deg       Line-Neutral Voltage, Angle
           phiuln:C          deg       Line-Neutral Voltage, Angle
           upht:A            p.u.      Phase Technology dependent Voltage, Magnitude
           upht:B            p.u.      Phase Technology dependent Voltage, Magnitude
           upht:C            p.u.      Phase Technology dependent Voltage, Magnitude
           U pht:A           kV        Phase Technology dependent Voltage, Magnitude
           U pht:B           kV        Phase Technology dependent Voltage, Magnitude
           U pht:C           kV        Phase Technology dependent Voltage, Magnitude

If no neutral connection exists the values of the variables from Table 3.3 are set to zero. If
neutral connection exists, the result variables are calculated as follows:

    • uln:A, uln:B, uln:C are the magnitudes of the line-to-neutral voltages:
                                                  uln:A = |ulnA |
                                                  uln:B = |ulnB |
                                                  uln:C = |ulnC |
<!-- p.35 -->

    • U ln:A, U ln:B, U ln:C are obtained as:
      for AC terminals with neutral (120◦ ):
                                                                √
                                          U ln:A = uln:A · uknom 3
                                                                √
                                          U ln:B = uln:B · uknom 3
                                                                √
                                          U ln:C = uln:C · uknom 3
        for AC/BI terminals with neutral (180◦ ):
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

#### 3.1.4 0,1,2 sequence and neutral voltage-related variables for terminals

In addition to the phase, line-to-line and line-to-neutral voltage quantities, quantities in the pos-
itive, negative and zero sequence are available as well. u1 , u2 and u0 are obtained when the
phase values are transformed to symmetrical components.
<!-- p.36 -->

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
<!-- p.37 -->

                 Table 3.4: 0,1,2 sequence voltage-related variables for terminals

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
    uphtmin        p.u.      Minimum of Phase Technology dependent Voltage, Magnitude
    uphtmax        p.u.      Maximum of Phase Technology dependent Voltage, Magnitude
    ubf ac         %         Unbalance factor

The variables from Table 3.4 are calculated as follows:

    • un is obtained from the neutral complex voltage as:

                                                     un = |un |

    • U n is obtained as:
      for AC terminals (120◦ ):
                                                              √
                                              U n = un · uknom 3

      for AC/BI terminals (180◦ ):
                                                               
                                               U n = un · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiun is obtained as:
                                                                       
                                                               ℑ(un )           180
                                        phiun = arctan                      ·
                                                               ℜ(un )            π

    • um is calculated by dividing the sum of phase voltage magnitudes of all phases by the
      number of phases.
    • U m is obtained as:
      for AC terminals:
                                                                    √
                                             U m = um · uknom               3
<!-- p.38 -->

      for AC/BI terminals:
                                                              
                                              U m = um · uknom 2

      where uknom is the nominal voltage of the terminal.
    • u0 is obtained from the zero sequence complex voltage as:

                                                     u0 = |u0 |

    • U 0 is obtained as:
      for AC terminals (120◦ ):
                                                                   √
                                              U 0 = u0 · uknom          3

      for AC/BI terminals (180◦ ):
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
      for AC terminals (120◦ ):
                                                                   √
                                              U 1 = u1 · uknom          3

      for AC/BI terminals (180◦ ):
                                                               
                                               U 1 = u1 · uknom 2

      where uknom is the nominal voltage of the terminal.
    • phiu1 is obtained as:
                                                                       
                                                               ℑ(u1 )           180
                                         phiu1 = arctan                     ·
                                                               ℜ(u1 )            π
<!-- p.39 -->

    • phiurel is obtained by using the Initial Angle of Bus Voltage phiini basic data parameter
      as:
                                                                180
                                    phiurel = phiu1 − phiini ·
                                                                 π
    • u2 is obtained from the negative sequence complex voltage as:
                                                     u2 = |u2 |

    • U 2 is obtained as (only for 3-phase terminals):
                                                                    √
                                              U 2 = u2 · uknom           3
        where uknom is the nominal voltage of the terminal.
    • phiu2 is obtained as:
                                                                        
                                                                ℑ(u2 )           180
                                         phiu2 = arctan                      ·
                                                                ℜ(u2 )            π
    • U 1l is obtained as:
      for 2-phase and 3-phase terminals:
                                                U 1l = u1 · uknom
        for 1-phase terminals:
                                                     U 1l = U 1

    • uphtmin is the minimum of upht:A, upht:B, upht:C.
    • uphtmax is the maximum of upht:A, upht:B, upht:C.
    • ubf ac is calculated as:
                                                        u2
                                                 ubf ac =   · 100
                                                        u1
        If number of phases is less then three, it is set to zero.

#### 3.1.5 Aggregated power variables for terminals

                         Table 3.5: Aggregated power variables for terminals

                  Name              Unit       Description
                  P gen             MW         Generation, Active Power
                  Qgen              Mvar       Generation, Reactive Power
                  P mot             MW         Motor Load, Active Power
                  Qmot              Mvar       Motor Load, Reactive Power
                  P load            MW         General Load, Active Power
                  Qload             Mvar       General Load, Reactive Power
                  P comp            MW         Compensation (Losses)
                  Qcomp             Mvar       Compensation
                  P net             MW         External Networks, Active Power
                  Qnet              Mvar       External Networks, Reactive Power
                  P f low           MW         Power Flow, Active Power
                  Qf low            Mvar       Power Flow, Reactive Power
                  P out             MW         Outgoing Flow, Active Power
                  Qout              Mvar       Outgoing Power, Reactive Power
                  Sout              MVA        Outgoing Power, Apparent Power
                  cosphiout                    Outgoing Power, Power Factor
                  P balance         MW         Active Power Balance (=0)
                  Qbalance          Mvar       Reactive Power Balance (=0)
<!-- p.40 -->

The result variables from Table 3.5 are equivalent as the variables presented from the balanced
load flow calculation in Table 2.2. Please refer to Table 2.2 for more information.

#### 3.1.6 Low-voltage analysis related variables for terminals

                   Table 3.6: Low-voltage analysis related variables for terminals

        Name                    Unit      Description
        umin                    p.u.      Minimum Voltage
        U min                   kV        Minimum Voltage (Line to Neutral)
        dumax                   %         Maximum Voltage Drop along Feeder

The result variables from Table 3.6 are calculated from a low-voltage load flow analysis where
coincidence of low-voltage loads is considered.

#### 3.1.7 Feeder losses variables for terminals

               Table 3.7: Load flow, unbalanced, feeder losses variables (terminals)

        Name                     Unit      Description
        LossP down               MW        Losses, downstream
        LossQdown                Mvar      Losses, downstream (Reactive Power)
        LossP download           MW        Load losses, downstream
        LossQdownload            Mvar      Load losses, downstream
        LossP downnoload         MW        No load losses, downstream
        LossQdownnoload          Mvar      No load losses, downstream

Please refer to Table 2.4 for more information on the variables from Table 3.7.

#### 3.1.8 Max. current and loading for busbars

                                  Table 3.8: Max. current and loading

        Name                     Unit      Description
        Imax                     kA        Max. Current
        ImaxP h : A              kA        Max. Current (per phase) A
        ImaxP h : B              kA        Max. Current (per phase) B
        ImaxP h : C              kA        Max. Current (per phase) C
        ImaxP h : N              kA        Max. Current (per phase) N
        loading                  %         Max. Loading
        loadingP h : A           %         Loading A
        loadingP h : B           %         Loading B
        loadingP h : C           %         Loading C
        loadingP h : N           %         Loading N

The maximum current results for busbars are only available for busbars with a bay configuration.
The topological order is defined by the position of the bays (see corresponding bay element
(ElmBay) parameter position).
<!-- p.41 -->

A current is calculated for each section and phase of the busbar. ImaxP h (A/B/C/N) is then
the maximum current of all sections per phase. The max. current, Imax, is the maximum of all
max. currents per phase.

If the busbar has a busbar type (TypBar ) with a given rated current (Ir, see the Load Flow page)
assigned, the loading for the busbar is calculated as follows:

                                         loading = Imax/Ir · 100

### 3.2 Result variables for elements

The result variables available for for single- and multiple-port elements after an unbalanced
Load Flow calculation are presented in the following sub chapters.

#### 3.2.1 Voltage-related variables for elements

The voltage-related variables for terminals are all based on the phase-to-ground complex volt-
ages uA , uB , uC and uN resulting from the unbalanced load flow.

For the element based variables, the relationship between the absolute
                                                                    √ and per unit value volt-
age is U A = uA · Ubase where the base voltage is Ubase = Ur el / 3 where Ur el is the rated
line-to-line voltage of the element. Due to the change in base, the per unit values are multiplied
with the factor uknom/Ur el .

                           Table 3.9: Voltage-related variables for elements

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

The result variables from Table 3.9 are calculated as follows:
<!-- p.42 -->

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

#### 3.2.2 Current-related variables for elements

The current-related variables for the elements are all based on the complex phase current re-
sulting from the unbalanced load flow.The relationship between the absolute and per unit value
current is I = i · Ir el .

The rated current Ir el for elements with a given rated apparent power is calculated:

                                                       Sr el
                                           Ir el = √               kA
                                                       3 · Ur el

where

    • Sr el is the rated power of the element in MVA
    • Ur el is the rated voltage of the element in kV
<!-- p.43 -->

and for elements where the rated current is an input parameter in the type e.g. for lines

                                              Ir el = sline   kA

sline is the rated current from line type.

                          Table 3.10: Current-related variables for elements

             Name          Unit      Description
             I:A           kA        Phase Current, Magnitude
             I:B           kA        Phase Current, Magnitude
             I:C           kA        Phase Current, Magnitude
             I:N           kA        Phase Current, Magnitude
             phii:A        deg       Phase Current, Angle
             phii:B        deg       Phase Current, Angle
             phii:C        deg       Phase Current, Angle
             phii:N        deg       Phase Current, Angle
             ir:A          p.u.      Phase Current, Real Part
             ir:B          p.u.      Phase Current, Real Part
             ir:C          p.u.      Phase Current, Real Part
             ir:N          p.u.      Phase Current, Real Part
             ii:A          p.u.      Phase Current, Imaginary Part
             ii:B          p.u.      Phase Current, Imaginary Part
             ii:C          p.u.      Phase Current, Imaginary Part
             ii:N          p.u.      Phase Current, Imaginary Part
             i:A           p.u.      Phase Current, Magnitude
             i:B           p.u.      Phase Current, Magnitude
             i:C           p.u.      Phase Current, Magnitude
             i:N           p.u.      Phase Current, Magnitude
             phiui:A       deg       Angle between Voltage and Current
             phiui:B       deg       Angle between Voltage and Current
             phiui:C       deg       Angle between Voltage and Current
             phiui:N       deg       Angle between Voltage and Current
             inet:A        p.u.      Phase Current, Magnitude, referred to network
             inet:B        p.u.      Phase Current, Magnitude, referred to network
             inet:C        p.u.      Phase Current, Magnitude, referred to network
             inet:N        p.u.      Phase Current, Magnitude, referred to network

The result variables from Table 3.10 are calculated as follows:

    • I:A, I:B, I:C, I:N are obtained as amplitudes of the complex currents:

                                                     I:A = |I A |
                                                     I:B = |I B |
                                                     I:C = |I C |
                                                    I:N = |I N |
<!-- p.44 -->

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
<!-- p.45 -->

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

                    Table 3.11: Miscellaneous variables per phase for elements

                           Name                  Unit    Description
                           T f ctP h:A           s       Fault Clearing Time
                           T f ctP h:B           s       Fault Clearing Time
                           T f ctP h:C           s       Fault Clearing Time
                           T f ctP h:N           s       Fault Clearing Time
                           BrkloadP h:A          %       Breaker Loading
                           BrkloadP h:B          %       Breaker Loading
                           BrkloadP h:C          %       Breaker Loading
                           BrkloadP h:N          %       Breaker Loading

The result variables from Table 3.11 are calculated as follows:

    • T f ctP h:A, T f ctP h:B, T f ctP h:C, T f ctP h:N give the fault clearing time of a fuse or a
      relay located in the local cubicle. If the fuse/relay model is not triggered with the Load
      Flow current, a default value of 9999,999s is used.
    • BrkloadP h:A, BrkloadP h:B, BrkloadP h:C, BrkloadP h:N are calculated as:
                                                        I:A
                                        BrkloadP h:A =        · 100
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

#### 3.2.4 0,1,2 sequence voltage-related variables for elements

In addition to the phase, line-to-line and line-to-neutral voltage quantities, quantities in the posi-
tive, negative and zero sequence are available as well.
<!-- p.46 -->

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

                 Table 3.12: 0,1,2 sequence voltage-related variables for elements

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

The variables from Table 3.12 are calculated as follows:

    • u0 is obtained from the zero sequence complex voltage as:

                                                               uknom
                                                u0 = |u0 | ·
                                                                Ur el
      where uknom is the nominal voltage of the connected terminal and Ur el is the rated voltage
      of the element.
<!-- p.47 -->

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
<!-- p.48 -->

#### 3.2.5 0,1,2 sequence current-related variables for elements

In addition to the phase quantities, quantities in the positive, negative and zero sequence are
available as well. I 1 , I 2 and I 0 are obtained when the phase values are transformed to sym-
metrical components.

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
<!-- p.49 -->

                 Table 3.13: 0,1,2 sequence current-related variables for elements

    Name          Unit      Description
    I0            kA        Zero-Sequence Current, Magnitude
    I0×3          kA        3*I0
    phii0         deg       Zero-Sequence Current, Angle
    i0            p.u       Zero-Sequence Current, Magnitude
    i0r           p.u       Zero-Sequence Current, Real Part
    i0i           p.u       Zero-Sequence Current, Imaginary Part
    I1            kA        Positive-Sequence Current, Magnitude
    phii1         deg       Positive-Sequence Current, Angle
    i1            p.u       Positive-Sequence Current, Magnitude
    i1r           p.u       Positive-Sequence Current, Real Part
    i1i           p.u       Positive-Sequence Current, Imaginary Part
    I2            kA        Negative-Sequence Current, Magnitude
    phii2         deg       Negative-Sequence Current, Angle
    i2            p.u       Negative-Sequence Current, Magnitude
    i2r           p.u       Negative-Sequence Current, Real Part
    i2i           p.u       Negative-Sequence Current, Imaginary Part
    i1P           p.u.      Positive-Sequence Active Current
    i1Q           p.u.      Positive-Sequence Reactive Current
    I1P           kA        Positive-Sequence Active Current
    I1Q           kA        Positive-Sequence Reactive Current
    i2P           p.u.      Negative-Sequence Active Current
    i2Q           p.u.      Negative-Sequence Reactive Current
    I2P           kA        Negative-Sequence Active Current
    I2Q           kA        Negative-Sequence Reactive Current
    phiu0i0       deg       Angle between Voltage and Current in zero sequence system
    phiu1i1       deg       Angle between Voltage and Current in positive sequence system
    phiu2i2       deg       Angle between Voltage and Current in negative sequence system
    ubf acI       %         Current Unbalance Factor

The result variables from Table 3.13 are calculated as follows:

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
<!-- p.50 -->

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
<!-- p.51 -->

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

    • ubf acI is obtained as:
                                                            i2
                                                ubf acI =      · 100
                                                            i1
        If number of phases (without neutral) is less then three, it is set to zero.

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
<!-- p.52 -->

For AC/BI elements (180◦ ):

                                              S 1 = 2 · U 1 · I1∗
                                              S2 = 0
                                              S 0 = 2 · U 0 · I0∗

For 2-phase elements (120◦ ):

                                            S 1 = 3/2 · U 1 · I1∗
                                            S2 = 0
                                            S 0 = 3/2 · U 0 · I0∗

where

                                           S sum = S 1 + S 2 + S 0

                 Table 3.14: 0,1,2 sequence power-related variables for elements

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
    ubf acS       %          Power Unbalance Factor

The result variables from Table 3.14 are calculated as follows:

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
<!-- p.53 -->

    • tanphisum is obtained as:

                                               tanphisum = tan(φs )

    • P 1 is the positive sequence active power of the element.

                                                    P 1 = ℜ(S1)

    • Q1 is the positive sequence reactive power of the element.

                                                    Q1 = ℑ(S1)

    • P 2 is the negative sequence active power of the element.

                                                    P 2 = ℜ(S2)

    • Q2 is the negative sequence reactive power of the element.

                                                    Q2 = ℑ(S2)

    • ubf acS is calculated as a ratio between ∆max abs and the average of absolute apparent
      powers. ∆max abs is the biggest absolute difference between the apparent power of a
      phase and the average apparent power. In this calculation the neutral connection is not
      taken into account.

#### 3.2.7 Miscellaneous variables (min/max values) for elements

                Table 3.15: Miscellaneous variables (min/max values) for elements

                         Name           Unit             Description
                         T f ct         s                Fault Clearing Time
                         Brkload        %                Breaker Loading
                         Imax           kA               Maximum Current
                         Smax           MVA              Maximum Power

The result variables from Table 3.15 are calculated as follows:

    • T f ct is the minimum from the fault clearing times: T f ctP h:A, T f ctP h:B, T f ctP h:C,
      T f ctP h:N .
    • Brkload is the maximum breaker loading from: BrkloadP h:A, BrkloadP h:B, BrkloadP h:C,
      BrkloadP h:N .
    • Imax is the biggest value of the maximum currents per phase from low-voltage load flow
      analysis (coincidence of low-voltage loads is considered).
    • Smax is obtained as:
                                                     √
                                          Smax =         3 · uknom · Imax

### 3.3 Result variables for grouping elements

See Section 2.3 for the balanced load flow calculation.
<!-- p.54 -->

## 4 Linear DC Load Flow calculation

For the linear DC calculation all the terminal magnitudes are set to 1p.u. and the losses are
neglected. The calculation delivers only active power and voltage angles as results.

### 4.1 Result variables for terminals

As described in Section 1.2.2, the result variables from the Bus Results set from the port ele-
ments are equivalent to the result variables from the Currents, Voltages and Currents set for the
terminals.

The result variables available for terminals after a linear DC Load Flow calculation are presented
in the following sub chapters.

#### 4.1.1 Voltage-related variables for terminals

                           Table 4.1: Voltage-related variables for terminals

                Name           Unit      Description
                u              p.u.      Voltage, Magnitude
                u1             p.u.      Positive-Sequence Voltage, Magnitude
                upc            %         Voltage, Magnitude
                U              kV        Line-Ground Voltage, Magnitude
                Ul             kV        Line-Line Voltage, Magnitude
                phiu           deg       Voltage, Angle
                phiurel        deg       Voltage, Relative Angle

The result variables from Table 4.1 are calculated as follows:

    • u has a constant value of 1 p.u..
    • u1 has a constant value of 1 p.u..

    • upc has a constant value of 100 %.
    • U is obtained as:
                                                              √
                                                U = 1 · uknom/ 3

        where uknom is the nominal voltage of the terminal.

    • U l is obtained as:

                                                  U l = 1 · uknom

    • phiu is a result from the calculation.

    • phiurel is obtained using the Initial Angle of Bus Voltage phiini basic data parameter as:
                                                                        180
                                         phiurel = phiu − phiini ·
                                                                         π
<!-- p.55 -->

#### 4.1.2 Power-related variables for terminals

                            Table 4.2: Power-related variables for terminals

                  Name              Unit       Description
                  P gen             MW         Generation, Active Power
                  P mot             MW         Motor Load, Active Power
                  P load            MW         General Load, Active Power
                  P comp            MW         Compensation (Losses)
                  P net             MW         External Networks, Active Power
                  P f low           MW         Power Flow, Active Power

The result variables from Table 4.2 are calculated as follows:

    • P gen is the active power sum of all synchronous, asynchronous and static generators con-
      nected to the terminal. If generation is defined in the MV Load (ElmLodmv ), the generated
      active power is added to this sum.
    • P mot is the active power sum of all synchronous and asynchronous motors connected to
      the terminal.

    • P load is the active power sum of all loads connected to the terminal.
    • P comp is the active power sum of all shunts and filters connected to the terminal.
    • P net is the active power sum of all external network elements connected to the terminal.
    • P f low is the sum of all active power flowing out of the terminal.

#### 4.1.3 Max. power and loading for busbars

                                   Table 4.3: Max. power and loading

        Name                     Unit      Description
        P max                    MW        Max. Active Power
        loading                  %         Loading

The maximum power results for busbars are only available for busbars with bay configuration.
The topological order is defined by the position of the bays, see corresponding parameter of the
bay element (ElmBay, parameter position).
For each section of the busbar is a corresponding maximum power calculated. P max is then
the maximum power of all sections.

If the busbar has a busbar type (TypBar ) with a given rated current (Ir, see the Load Flow page)
assigned, the loading for the busbar is calculated as follows:

                                                  √
                                  loading = P max/ 3 · Ir · Unom · 100

where Unom is the nominal voltage of the busbar in kV.
<!-- p.56 -->

### 4.2 Result variables for elements

The result variables available for for single- and multiple-port elements after a linear DC Load
Flow calculation are presented in the following sub chapters.

#### 4.2.1 Power-related variables for elements

                            Table 4.4: Power-related variables for elements

                                 Name       Unit        Description
                                 P          MW          Active Power
                                 Q          Mvar        Reactive Power

The result variables from Table 4.4 are calculated as follows:

    • P is a calculation result.
    • Q is always 0 Mvar.

### 4.3 Result variables for grouping elements

#### 4.3.1 Total sum results

               Table 4.5: Total sum-related variables (generation and consumption)

        Name              Unit      Description                               Short Descr.
        T otgenP          MW        Total Generation, Active Power            Total P gen.
        T otconsP         MVA       Total Consumption, Active Power           Total P cons.
        T otP             MW        Total Demand
        T otLoadP         MW        Total Load, Active Power
        U nsupP           MW        Unsupplied Demand
        SupP              MW        Supplied Demand

The “Total Generation, Active Power”, T otgenP , is the sum of all active power fed into the
system; e.g. for generators when P > 0 and for loads when P < 0.

The “Total Consumption, Active Power”, T otconP , is the sum of all active power consumption
from the system; e.g. for loads when P > 0 or generators when P < 0.

The demand quantities (T otP , U nsupP and SupP ) take all loads and all motors into account.
The total demand, T otP , and the total load, active power, T otLoadP , is then:

                                        T otP = LoadP nom + M otP nom
                                 T otLoadP = LoadP + M otP

where LoadP nom is the nominal power of all loads (refer to Table 4.9), and M otP nom is the
sum of the nominal active power of all motors. The active power is split into unsupplied and
supplied loads and motors.
T otLoadP is the actual active power of all loads (LoadP ) (refer to Table 4.9) and the sum of the
active power for all motors (M otP ) (refer to Table 4.8).
<!-- p.57 -->

#### 4.3.2 Sum results for generators

The following elements are taken into account:

      • Synchronous Generators (ElmSym, configured as a generator)
      • Asynchronous Generators (ElmAsm, configured as a generator)
      • Static generators (ElmGenstat)
      • PV Systems (ElmPvsys)
      • DC Generators (with one or two terminals) (ElmDcm and ElmDcmbi, configured as a
        generator)
      • DFIG Generators (ElmAsmsc, configured as a generator)
      • MV loads (ElmLodmv, only the generation part

                            Table 4.6: Sum-related variables for generators

         Name             Unit      Description                               Short Descr.
         GenP             MW        Generators, Active Power                  Generators, P
         GenP nom         MW        Generators, Nominal Active Power
         GenP dif f       MW        Generators, difference between nomi-
                                    nal and actual active power
         GenP disp        MW        Generators, Dispatch Active Power
         GenP mism        MW        Generators, difference between actual
                                    and dispatched active power
         GenP spinres MW            Generators, difference between maxi-
                                    mum and actual active power
         cst disp         X1 /h     Total Production Costs

1
    : X is replaced by the currency unit of the project (USD, EUR, GBP, ... ).

GenP is the sum of the active power of all generators assigned to the grouping object, regard-
less of the sign; e.g. if the generator consumes power (negative active power).

The nominal active power, GenP nom, is calculated based on the rated apparent power and
rated power factor of the generators. The difference between the nominal and actual active
power, GenP dif f , is then GenP dif f = GenP nom − GenP .

The dispatched active power GenP disp is the sum of the entered dispatched active power
including the wind generation scaling factor of the zone (ElmZone) and the generator scaling
factor from the Load Flow command. The difference between the actual and dispatched active
power is then GenP mism = GenP − GenP disp.

The difference between the maximum and actual active power (GenP spinres) is only for gener-
ators with the option Consider for region spinning reserve enabled (see the Load Flow page ⇒
Advanced). The external grid (ElmXnet) is also taken into account.
Note: The option is enabled by default for synchronous machines and disabled for static gener-
ators, PV systems, asynchronous machines and external grids. DFIG machines and MV loads
(ElmAsmsc and ElmLodmv ) are not taken into account.

                                                      X
                                   GenP spinres =          (Pmax − Pgen )
<!-- p.58 -->

where Pgen is the active power and Pmax the maximum active power of the generator.

The total production cost (cst disp) is calculated as follow and only considers synchronous gen-
erators (ElmSym), static generators (ElmGenstat, external grids (ElmXnet) and asynchronous
generators (ElmAsm) configured as a DFIG.

#### 4.3.3 Sum results for external networks

The following elements are taken into account:

    • External Grids (ElmXnet)
    • AC Voltage Sources (with one or two terminals) (ElmVac and ElmVacbi), but only if not
      used as an earthing model (voltage setpoint < 1.−6 ).

    • DC Voltage Sources (with one or two terminals) (ElmDcu and ElmDcubi), but only if not
      used as an earthing model (|voltage setpoint| < 1.−6 ).
    • Batteries (with one or two terminals) (ElmBattery and ElmBatterybi)

                       Table 4.7: Sum-related variables for external networks

    Name              Unit       Description                                 Short Descr.
    N etP             MW         External Networks, Active Power             External Networks, P

N etP is the sum of the active power of all external network models assigned to the grouping
object, regardless of the sign (consumption or infeed of power).

#### 4.3.4 Sum results for motors

The following elements are taken into account:

    • Synchronous Motors (ElmSym, configured as a motor)
    • Asynchronous Motors (ElmAsm, configured as a motor)
    • DC Motors (with one or two terminals) (ElmDcm and ElmDcmbi, configured as a motor)

    • DFIG Motors (ElmAsmsc, configured as a motor)

                              Table 4.8: Sum-related variables for motors

        Name              Unit      Description                                 Short Descr.
        M otP             MW        Motor Loads, Active Power                   Motors, P

The variable M otP is the sum of the active power of all motors assigned to the grouping object,
regardless of the sign; e.g. if the motor infeeds power (negative active).
<!-- p.59 -->

#### 4.3.5 Sum results for loads

The following elements are taken into account:

    • General Loads (ElmLod)

    • MV Loads (ElmLodmv, load part only)
    • LV Loads (ElmLodlv )
    • DC Loads (with one or two terminals) (ElmLoddc and ElmLoddcbi)
    • Trains (AC or DC) (ElmTrain)

    • Lines with line loads (ElmLne with ElmLodlvp)

                                Table 4.9: Sum-related variables for loads

        Name             Unit      Description                                 Short Descr.
        LoadP            MW        Loads, Active Power                         Loads, P
        LoadP nom        MW        Loads, Nominal Active Power                 Loads, P
        LoadP dif f      MW        Loads, difference between nominal           Loads, dP(Un-U)
                                   and actual active power
        LoadP dem        MW        Loads, Active Power Demand
        LoadP mism       MW        Loads, difference between actual ac-
                                   tive power and demand

LoadP is the sum of the active power of all loads assigned to the grouping object, regardless of
the sign; e.g. if the load infeeds power (negative active power).

The nominal active power, LoadP nom, is calculated based on the dispatched active power of the
loads, including the entered scaling factor (scale0), the load scaling factor of the corresponding
zone (ElmZone) and the load scaling factor of the Load Flow command.

The difference between the nominal and actual active power, LoadP dif f , is then LoadP dif f =
LoadP nom − LoadP .
It should be noted that the difference can be caused by, for example, the load flow being cal-
culated using the Distributed slack by load option, or when the loads are voltage dependent or
scaled via feeder load scaling.

The active power demand for loads (LoadP dem) is equal to the nominal active power of the
loads. The differences between the actual active power and demand, LoadP mism, is then
LoadP mism = LoadP − LoadP dem.

#### 4.3.6 Interchange flow, Import and Export

                                 Table 4.10: Interchange flow variables

    Name              Unit       Description                                 Short Descr.
    ExportP           MW         Export, Active Power                        Export, P
    ImportP           MW         Import, Active Power                        Import, P
    InterP            MW         Interchange Flow, Active Power              Interchange Flow, P
    ptot              MW         Total Area Exchange Power
<!-- p.60 -->

For the export and import active power, ExportP , ImportP , all models are considered where
the grouping is different e.g. for lines, transformers between different grids, zones or areas.
Elements with only one terminal connection are taken into account when the corresponding
terminal is in a different grouping to that of the element. It should be noted that the export power
and import power quantities are always positive.

The interchange flow of the active power (InterP ) is positive when the power is exported and
calculated as follows:

                                     InterP = ExportP − ImportP

The total area exchange power, ptot, is equal to the interchange flow active power, InterP , and
is only available for grids (ElmNet).

#### 4.3.7 Statistics

                                           Table 4.11: Statistics

    Name            Description                          Classes
    n ele           Number of Elements
    n area1         Number of Connected Grids
    n volt          Number of Voltage Levels
    n sta2          No. of Substations                   ElmSubstat and ElmTrfstat
    n bar           No. of Busbars                       ElmTerm, Usage: Busbar
    n term          No. of Terminals                     ElmTerm, Usage: Junction Node or Internal Node
    n lne           No. of Lines                         ElmLne
    n 2wt2          No. of 2-w Trfs.                     ElmTr2 and ElmTrb
    n 3wt2          No. of 3-w Trfs.                     ElmTr3
    n 4wt2          No. of 4-w Trfs.                     ElmTr4
    n sym           No. of syn. Machines                 ElmSym
    n asm           No. of asyn. Machines                ElmAsm and ElmAsmsc
    n stg           No. of Static Generators             ElmGenstat
    n pvs           No. of PV Systems                    ElmPvsys
    n lod           No. of Loads                         ElmLod, ElmLodmv, ElmLodlv, ElmLoddc, ElmLoddcbi,
                                                         ElmIac, ElmIacbi, ElmDci, ElmDcibi, ElmTrain
    n svs2          No. of SVS                           ElmSvs
    n shnt2         No. of Shunts/Filters                ElmShnt, ElmFilter and ElmVac,ElmDcu used as an earth-
                                                         ing element (uset < 1−6 )
    n other2        No. of Other Elements
    n cust          Number of Customers                  ElmLod, ElmLodmv, ElmLodlv, ElmLoddc, ElmLoddcbi. In
                                                         addition are line loads (ElmLodlvp) also taken into account
    n cunsu2        Number of unsupplied Cus-            see n cust
                    tomers
    n unsup2        Number of unsupplied Loads           see n lod and in addition motors are also taken into ac-
                                                         count (ElmSym, ElmAsm, ElmAsmsc, ElmDcm, ElmD-
                                                         cmbi)

Notes:

      • 1 : For zones (ElmZone), a corresponding parameter is available: Number of Connected
        Zones, n zones; and for areas, ElmArea: Number of Connected Areas, n areas.
      • 2 : Not available for zones (ElmZone) and areas (ElmArea).
<!-- p.61 -->

In addition, the following statistics are available:

                                           Table 4.12: Statistics

    Name                           Description
    N rOvlBranch                   Number of overloaded branch components

where:

     • N rOvlBranch: The number of elements with more than one connection (pure neutral wire
       connections are not taken into account) where loading > 100%

The following are only available for grids (ElmNet):

                            Table 4.13: Overall statistics for summary grid

            Name              Description
            n iso             No. of Isolated Areas
            n isoof f         No. of Unsupplied Isolated Areas

An unsupplied isolated area is, for example, a terminal without a reference machine.
