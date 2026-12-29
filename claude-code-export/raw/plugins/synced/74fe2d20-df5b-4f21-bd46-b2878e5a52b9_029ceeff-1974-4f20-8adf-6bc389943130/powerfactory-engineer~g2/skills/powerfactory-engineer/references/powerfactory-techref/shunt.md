# PowerFactory 2025 Technical Reference: Filter/Shunt (ElmShnt)

Source: `TechRef_Shunt.pdf`, DIgSILENT PowerFactory 2025, 46 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 R-L Shunt (p.5)
    - 1.1.1 Common Relations (p.5)
    - 1.1.2 Technology: 3PH-'D' (p.5)
    - 1.1.3 Technology: 3PH-`YN', 3PH-`Y' (p.6)
    - 1.1.4 Technology: 2PH-'YN' (p.8)
    - 1.1.5 Technology: 1PH PH-PH (p.9)
    - 1.1.6 Technology: 1PH PH-E and 1PH PH-N (p.10)
    - 1.1.7 Technology: 2PH-'Y' (p.11)
  - 1.2 C Shunt (p.12)
    - 1.2.1 Common Relations (p.12)
    - 1.2.2 Technology: 3PH-'D' (p.13)
    - 1.2.3 Technology: 3PH-'YN' and 3PH-'Y' (p.13)
    - 1.2.4 Technology: 2PH-'YN' (p.14)
    - 1.2.5 Technology: 1PH PH-PH (p.16)
    - 1.2.6 Technology: 1PH PH-E and 1PH PH-N (p.17)
    - 1.2.7 Technology: 2PH-'Y' (p.18)
  - 1.3 R-L-C Shunt (p.19)
    - 1.3.1 Common Relations (p.19)
    - 1.3.2 Technology: 3PH-'D' (p.21)
    - 1.3.3 Technology: 3PH-'YN' and 3PH-'Y' (p.22)
    - 1.3.4 Technology: 2PH-'YN' (p.23)
    - 1.3.5 Technology: 1PH PH-PH (p.24)
    - 1.3.6 Technology: 1PH PH-E and 1PH PH-N (p.25)
    - 1.3.7 Technology: 2PH-'Y' (p.26)
  - 1.4 R-L-C, Rp Shunt (p.27)
    - 1.4.1 Common Relations (p.27)
    - 1.4.2 Technology: 3PH-'D' (p.27)
    - 1.4.3 Technology: 3PH-'YN' and 3PH-'Y' (p.28)
    - 1.4.4 Technology: 2PH-'YN' (p.28)
    - 1.4.5 Technology: 1PH PH-PH (p.29)
    - 1.4.6 Technology: 1PH PH-E and 1PH PH-N (p.30)
    - 1.4.7 Technology: 2PH-'Y' (p.30)
  - 1.5 R-L-C1-C2,Rp shunt (p.31)
  - 1.6 Measurement table (p.31)
  - 1.7 Internal Grounding Impedance (p.31)
- 2 Load Flow Analysis (p.33)
  - 2.0.1 Voltage Control (p.33)
  - 2.1 Reactive Power Control (p.34)
  - 2.2 Power Factor Control (p.35)
  - 2.3 Calculation Quantities (p.36)
    - 2.3.1 Detailed Quantities (p.36)
    - 2.3.2 Losses (p.39)
- 3 Harmonics/Power Quality (p.40)
  - 3.1 Parameter Frequency Dependency (p.40)
    - 3.1.1 R-L-C (p.40)
    - 3.1.2 R-L (p.40)
    - 3.1.3 C (p.40)
    - 3.1.4 R-L-C,Rp (p.40)
    - 3.1.5 R-L-C1-C2,Rp (Hipass Filter) (p.40)
  - 3.2 Result Variables (p.40)
- 4 RMS Simulation (p.43)
- 5 EMT Simulation (p.44)
- 6 Inputs/Outputs/State Variables of the Dynamic Model (p.44)
  - 6.1 EMT-Model (p.44)

---
<!-- p.5 -->

## 1 General Description

All the internal p.u. voltages and fluxes available as result variables (such as p.u. voltage/flux
of an inductor or p.u. voltage of a capacitor) are based on the busbar nominal voltage Ubus,nom ,
and not on the shunt element rated voltage. All internal p.u. currents available as result variables
(such as p.u. current through an inductor or resistor) are based on the following base current:

                                                         1M V A
                                           Ibase = √
                                                        3 · Ubus,nom

In case of single phase shunts (technology: 1PH PH-N and 1PH PH-E) the base of p.u. voltages
is the corresponding line-ground voltage of the busbar (for system type AC/BI: Ubus,nom /2).

### 1.1 R-L Shunt

The R-L shunt is a reactance/inductance and a resistance in series. To define the reactance/inductance
and the resistance there are two input modes:

    a) Design Parameter: the parameters are defined with the rated reactive power or the rated
       current and a quality factor.
    b) Layout Parameter: the parameters are defined with the reactance or inductance and the
       resistance in Ω.

When the technology is 3PH-’YN’, the zero sequence impedance can be defined through the
R0toR1 and X0toX1 parameters, available on the Zero Sequence/Neutral Conductor tab of the
Basic Data page.

#### 1.1.1 Common Relations

Relation between the reactance Xrea and the inductance Lrea

The inductance Lrea is calculated:

                                      Xrea
                         Lrea =                · 1000                  Inductance in mH
                                  2 · π · fnom

Xrea : Reactance in Ω
fnom : Nominal Frequency in Hz of the grid

#### 1.1.2 Technology: 3PH-'D'

Model
<!-- p.6 -->

     Figure 1.1: Model for the 3PH-’D’ technology with and without susceptance to ground

The 3PH-‘D’ model is a 3-phase shunt in delta connection. Additionally it is possible to enter a
susceptance to ground (Bg) in µS.

Xrea , Rrea <-> Qrea relation

                                       Ur2                  Xrea
                         Xrea = 3 ·          and   Rrea =                     in Ω
                                      Qrea                  qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:

                                             √
                                       Irea · 3 · Ur
                                Qrea =                              in Mvar
                                            1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A

#### 1.1.3 Technology: 3PH-`YN', 3PH-`Y'

Model
<!-- p.7 -->

                     Figure 1.2: Models for the 3PH-‘YN’ and 3PH-‘Y’ technology

For the 3PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point) and to setup if the internal grounding impedance star point is ‘con-
nected’, ‘connected (Petersen Coil)’ or ‘disconnected’. For a ‘connected’ star point a grounding
reactance (Xe) and grounding resistance (Re) in Ω is considered. For a ‘disconnected’ internal
star point the grounding reactance and resistance is neglected (-> isolated star point). For the
3PH-‘Y’ technology it’s further possible to enter a susceptance to ground (Bg) in µS.

Xrea , Rrea <-> Qrea relation

                                       Ur2                      Xrea
                         Xrea = 3 ·             and    Rrea =                     in Ω
                                      Qrea                      qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:

                                                   √
                                             Irea · 3 · Ur
                                Qrea =                                  in Mvar
                                                  1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A
<!-- p.8 -->

#### 1.1.4 Technology: 2PH-'YN'

Model

                            Figure 1.3: Model for the 2PH-’YN’ technology

For the 2PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point). For a ‘connected’ or ‘connected (Petersen Coil)’ internal star point
grounding reactance (Xe) and a grounding resistance (Re) is considered. For a ‘disconnected’
star point the grounding reactance and resistance is neglected (-> isolated star point).

Xrea , Rrea <-> Qrea relation

                 2 · Ur2                       Xrea
      Xrea =               and        Rrea =                        in Ω for shunts with AC system type
                3 · Qrea                       qfrea

                              Ur2
                  Xrea =                               in Ω for shunts with AC/BI system type
                           2 · Qrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:
<!-- p.9 -->

                       2 · Irea · Ur
                Qrea = √                         in Mvar for shunts with AC system type
                           3 · 1000

                         Irea · Ur
                Qrea =                         in Mvar for shunts with AC/BI system type
                           1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A

#### 1.1.5 Technology: 1PH PH-PH

Model

                          Figure 1.4: Model for the 1PH PH-PH technology

The 1PH PH-PH model is a single phase shunt connected between two phases (A-B, B-C or
A-C). Additionally it is possible to enter a susceptance to ground Bg in µS.

Xrea , Rrea <-> Qrea relation

                                   Ur2                   Xrea
                         Xrea =          and    Rrea =                     in Ω
                                  Qrea                   qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:
<!-- p.10 -->

                                           Irea · Ur
                                 Qrea =                               in Mvar
                                             1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A

#### 1.1.6 Technology: 1PH PH-E and 1PH PH-N

Model

                   Figure 1.5: Model for the 1PH PH-E and 1PH PH-N technology

The 1PH PH-E technology can be used as grounding resistance, reactance to ground e.g. the
neutral wire or a transformer star point.

Xrea , Rrea <-> Qrea relation

                   Ur2                         Xrea
      Xrea =               and        Rrea =                        in Ω for shunts with AC system type
                3 · Qrea                       qfrea

                              Ur2
                  Xrea =                               in Ω for shunts with AC/BI system type
                           4 · Qrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation
<!-- p.11 -->

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:

                        Irea · Ur
                 Qrea = √                            in Mvar for shunts with AC system type
                          3 · 1000

                          Irea · Ur
                Qrea =                             in Mvar for shunts with AC/BI system type
                          2 · 1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A

#### 1.1.7 Technology: 2PH-'Y'

Model

                              Figure 1.6: Model for the 2PH-‘Y’ technology

The 2PH-’Y’ model is a two phase shunt connected at two phases (A or B and B or C) it is not
recommended to connect the second phase at the neutral phase. Additionally it is possible to
enter a susceptance to ground Bg in µS.

Xrea , Rrea <-> Qrea relation

                                     Ur2                      Xrea
                         Xrea =              and     Rrea =                      in Ω
                                  2 · Qrea                    qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
<!-- p.12 -->

qf rea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

Qrea , Irea <-> relation

The relation between the reactive power in Mvar of the shunt and the rated current, L in A is the
following:

                                           Irea · Ur
                                 Qrea =                        in Mvar
                                             1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Irea : Rated Current, L in A

### 1.2 C Shunt

The C shunt is a pure capacitance. To define the susceptance/capacitance are two input modes
available:

    a) Design Parameter: the parameter are defined with the rated capacitive power or the rated
       current.
    b) Layout Parameter: the parameter are defined with the susceptance or capacitance.

When the technology is 3PH-’YN’, the zero sequence admittance can be defined through the
G0toG1 and B0toB1 parameters, available on the Zero Sequence/Neutral Conductor tab of the
Basic Data page.

#### 1.2.1 Common Relations

Relation between the susceptance Bcap and the capacitance Ccap

The capacitance Ccap is calculated:

                                         Bcap
                            Ccap =                         Capacitance in µF
                                     2 · π · fnom

Bcap : Susceptance in µS
fnom : Nominal Frequency in Hz of the grid

Relation between the loss factor, tan(delta) tandc and the parallel conductance Gp

                         Gp = Bcap · tandc             Parallel conductance in µS

Bcap : Susceptance in µS
tandc: Loss Factor, tan(delta)
<!-- p.13 -->

#### 1.2.2 Technology: 3PH-'D'

Model

     Figure 1.7: Model for the 3PH-’D’ technology with and without susceptance to ground

The 3PH-’D’ model is a 3-phase shunt in delta connection. Additionally it is possible to enter a
susceptance to ground (Bg) in µS.

Bcap <-> Qcap relation

                                      Qcap
                             Bcap =           · 106          in µS
                                      3 · Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                                        √
                                  Icap · 3 · Ur
                           Qcap =                            in Mvar
                                       1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A

#### 1.2.3 Technology: 3PH-'YN' and 3PH-'Y'

Model
<!-- p.14 -->

                     Figure 1.8: Models for the 3PH-’YN’ and 3PH-’Y’ technology

For the 3PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point) and to setup if the internal grounding impedance star point is ‘con-
nected’, ‘connected (Petersen Coil)’ or ‘disconnected’. For a ‘connected’ star point a grounding
reactance (Xe) and grounding resistance (Re) in Ω is considered. For a ‘disconnected’ internal
star point the grounding reactance and resistance is neglected (-> isolated star point). For the
3PH-‘Y’ technology it’s further possible to enter a susceptance to ground (Bg) in µS.

Bcap <-> Qcap relation

                                         Qcap
                                Bcap =        · 106           in µS
                                          Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                                           √
                                     Icap · 3 · Ur
                              Qcap =                          in Mvar
                                          1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A

#### 1.2.4 Technology: 2PH-'YN'

Model
<!-- p.15 -->

                            Figure 1.9: Models for the 2PH-’YN’ technology

For the 2PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point). For a ‘connected’ or ‘connected (Pertersen Coil)’ internal star point
grounding reactance (Xe) and a grounding resistance (Re) is considered. For a ‘disconnected’
star point the grounding reactance and resistance is neglected (-> isolated star point).

Bcap <-> Qcap relation

                          3 · Qcap
                Bcap =             · 106          in µS for shunts with AC system type
                           2 · Ur2

                         2 · Qcap
               Bcap =             · 106          in µS for shunts with AC/BI system type
                            Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                       2 · Icap · Ur
                Qcap = √                        in Mvar for shunts with AC system type
                           3 · 1000

                          Icap · Ur
                Qcap =                        in Mvar for shunts with AC/BI system type
                            1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A
<!-- p.16 -->

#### 1.2.5 Technology: 1PH PH-PH

Model

                         Figure 1.10: Model for the 1PH PH-PH technology

The 1PH PH-PH model is a single phase shunt connected between two phases (A-B, B-C or
A-C). Additionally it is possible to enter a susceptance to ground Bg in µS.

Bcap <-> Qcap relation

                                        Qcap
                               Bcap =        · 106           in µS
                                         Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                                        Icap · Ur
                               Qcap =                      in Mvar
                                          1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A
<!-- p.17 -->

#### 1.2.6 Technology: 1PH PH-E and 1PH PH-N

Model

                  Figure 1.11: Model for the 1PH PH-E and 1PH PH-N technology

The 1PH PH-E technology can be used as grounding resistance, reactance to ground e.g. the
neutral wire or a transformer star point.

Bcap <-> Qcap relation

                          3 · Qcap
                Bcap =             · 106        in µS for shunts with AC system type
                             Ur2

                         4 · Qcap
               Bcap =             · 106       in µS for shunts with AC/BI system type
                            Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                        Icap · Ur
                 Qcap = √                    in Mvar for shunts with AC system type
                          3 · 1000

                          Icap · Ur
                Qcap =                     in Mvar for shunts with AC/BI system type
                          2 · 1000
<!-- p.18 -->

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A

#### 1.2.7 Technology: 2PH-'Y'

Model

                          Figure 1.12: Model for the 2PH-’Y’ technology

The 2PH-’Y’ model is a two phase shunt connected at two phases (A or B and B or C) it is not
recommended to connect the second phase at the neutral phase. Additionally it is possible to
enter a susceptance to ground Bg in µS.

Bcap <-> Qcap relation

                                      2 · Qcap
                             Bcap =            · 106          in µS
                                         Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power in Mvar
Bcap : Susceptance in µS

Qcap <-> Icap relation

The relation between the capacitive power in Mvar of the shunt and the rated current, C in A is
the following:

                                       Icap · Ur
                              Qcap =                       in Mvar
                                         1000

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Icap : Rated Current, C in A
<!-- p.19 -->

### 1.3 R-L-C Shunt

The R-L-C shunt is a reactance/inductance, a resistance and a susceptance/capacitance in
series. To define the reactance/inductance, the resistance and the susceptance/capacitance
there are two input modes:

    a) Design Parameter: the parameters are defined with the rated reactive power (L-C) or the
       rated current (L-C), the degree of inductance or the resonance frequency or the tuning
       order and the quality factor at nominal frequency (at fn) or the quality factor at resonance
       frequency (at fr).
    b) Layout Parameter: the parameters are defined with the reactance (in Ω) or inductance (in
       mH), the susceptance (in S) or capacitance (in µF) and the resistance in Ω.

#### 1.3.1 Common Relations

Relation between the susceptance Bcap and the capacitance Ccap

The capacitance Ccap is calculated:

                                           Bcap
                             Ccap =                          Capacitance in µF
                                       2 · π · fnom

Bcap : Susceptance in µS
fnom : Nominal Frequency in Hz of the grid

Relation between the reactance Xrea and the inductance Lrea

The inductance Lrea is calculated:

                                        Xrea
                          Lrea =                 · 1000          inductance in mH
                                    2 · π · fnom

Xrea : Reactance in Ω fnom : Nominal Frequency in Hz of the grid

Relation between Degree of Inductance, Resonance Frequency and Tuning Order

                                     fnom
                         fres = p                         Resonance Frequency in Hz
                                    Pgrad /100

                                             fres
                                    nres =                   Tuning Order
                                             fnom

pgrad : Degree of Inductance in %
fnom : Nominal Frequency of the grid in Hz
fres : Resonance Frequency in Hz
nres : Tuning Order
<!-- p.20 -->

Relation between Quality Factor (at fnom ) and Quality Factor (at fres )

                                                                          fres
                                   greaf 0 = grea · nres = grea ·
                                                                          fnom

grea : ‘Quality Factor at fnom’, at nominal frequency
greaf 0 : ‘Quality Factor at fres’ at resonance frequency
nres : Tuning Order

Rated Capacitive Power Qcap and Rated Reactive Power, L-C Qtot

The rated capacitive power can be calculated according to following additional equations:

                                                                                              2 !
                                                         1                                fnom
    Qcap = Qtot · (1 − pgrad /100) = Qtot ·        1−               = Qtot ·   1−                        in Mvar
                                                        n2res                             fres

Qcap : ‘Rated Capacitive Power, C’ in Mvar
Qtot : ‘Rated Reactive Power, L-C’ in Mvar
pgrad : Degree of Inductance in %
fnom : Nominal Frequency of the grid in Hz
fres : Resonance Frequency in Hz
nres : Tuning Order

Rated Reactive Power Qcea and Rated Reactive Power, L-C Qtot

The rated reactive power can be calculated according to following additional equations:

                                                                                         2      !
                                                                                   fres
     Qrea = Qtot · (100/pgrad − 1) = Qtot · (n2res − 1) = Qtot ·                               −1       in Mvar
                                                                                   fnom

Qrea : ’Rated Reactive Power, L’ in Mvar
Qtot : ’Rated Reactive Power, L-C’ in Mvar
pgrad : Degree of Inductance in %
fnom : Nominal Frequency of the grid in Hz
fres : Resonance Frequency in Hz
nres : Tuning Order

Resonance Frequency fres

Resonance Frequency is calculated:

                                                     1
                         fres =          p                                            in Hz
                                  2·π·       Lrea · 10−3 · Ccap · 10−6
<!-- p.21 -->

Lrea : Inductance in mH
Ccap : Capacitance in µF

Relation between Inductance Lrea , Resonance Frequency fres and Capacitance Ccap

The inductance Lrea can be calculated according to following equation:

                                                  103
                           Lrea =                                       in mH
                                    (2 · π · fres )2 · Ccap · 10−6

Ccap : Capacitance in µF
fres : Resonance Frequency in Hz

#### 1.3.2 Technology: 3PH-'D'

Model

     Figure 1.13: Model for the 3PH-’D’ technology with and without susceptance to ground

The 3PH-’D’ model is a 3-phase shunt in delta connection. Additionally it is possible to enter a
susceptance to ground (Bg) in µS.

Qcap <-> Bcap relation

                                         Qcap
                              Bcap =             · 106               in µS
                                         3 · Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power (3phase) in Mvar
Bcap : Susceptance in µS
<!-- p.22 -->

Xrea , Rrea <-> Qrea relation

                                        Ur2                     Xrea
                          Xrea = 3 ·          and      Rrea =               in Ω
                                       qrea                     qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power of the reactor in Mvar
Xrea : Reactance in one phase in mH

#### 1.3.3 Technology: 3PH-'YN' and 3PH-'Y'

Model

                     Figure 1.14: Model for the 3PH-’YN’ and 3PH-’Y’ technology

For the 3PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point) and to setup if the internal grounding impedance star point is ‘con-
nected’, ‘connected (Petersen Coil)’ or ‘disconnected’. For a ‘connected’ star point a grounding
reactance (Xe) and grounding resistance (Re) in Ω is considered. For an ‘disconnected’ internal
star point the grounding reactance and resistance is neglected (-> isolated star point). The
3PH-‘Y’ technology it is further possible to enter a susceptance to ground (Bg) in µS.

Qcap <-> Bcap relation

                                          Qcap
                                Bcap =         · 106                in µS
                                           Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power (3phase) in Mvar
Bcap : Susceptance in µS
<!-- p.23 -->

Xrea , Rrea <-> Qrea relation

                                       Ur2                   Xrea
                             Xrea =          and    Rrea =               in Ω
                                      Qrea                   qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power of the reactor in Mvar
qfrea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

#### 1.3.4 Technology: 2PH-'YN'

Model

                            Figure 1.15: Model for the 2PH-’YN’ technology

For the 2PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point). For a ‘connected’ or ‘connected (Pertersen Coil)’ internal star point
grounding reactance (Xe) and a grounding resistance (Re) is considered. For a ‘disconnected’
star point the grounding reactance and resistance is neglected (-> isolated star point).

Qcap <-> Bcap relation

                          3 · Qcap
                Bcap =             · 106            in µS for shunts with AC system type
                           2 · Ur2

                         2 · Qcap
               Bcap =             · 106            in µS for shunts with AC/BI system type
                            Ur2
<!-- p.24 -->

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power, C in Mvar
Bcap : Susceptance in µS

Xrea , Rrea <-> Qrea relation

                    2 · Ur2                           Xrea
          Xrea =                  and        Rrea =            in Ω for shunts with AC system type
                   3 · Qrea                           qfrea

                                     Ur2
                         Xrea =                   in Ω for shunts with AC/BI system type
                                  2 · Qrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar qfrea : Quality Factor (at fn, nominal frequency) for a
quality factor of zero (=0) the resistance is set to zero (=0)

#### 1.3.5 Technology: 1PH PH-PH

Model

                            Figure 1.16: Model for the 1PH PH-PH technology

The 1PH PH-PH model is a single phase shunt connected between two phases (A-B, B-C or
A-C). Additionally it is possible to enter a susceptance to ground Bg in µS.

Qcap <-> Bcap relation

                                               Qcap
                                     Bcap =         · 106             in µS
                                                Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power, C in Mvar
Bcap : Susceptance in µS
<!-- p.25 -->

Xrea , Rrea <-> Qrea relation

                                       Ur2                   Xrea
                             Xrea =          and    Rrea =               in Ω
                                      Qrea                   qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power of the reactor in Mvar qfrea : Quality Factor (at fn, nominal fre-
quency) for a quality factor of zero (=0) the resistance is set to zero (=0)

#### 1.3.6 Technology: 1PH PH-E and 1PH PH-N

Model

                  Figure 1.17: Model for the 1PH PH-E and 1PH PH-N technology

The 1PH PH-E technology can be used as grounding resistance, reactance to ground e.g. the
neutral wire or a transformer star point.

Qcap <-> Bcap relation

                          3 · Qcap
                Bcap =             · 106            in µS for shunts with AC system type
                             Ur2

                         4 · Qcap
               Bcap =             · 106            in µS for shunts with AC/BI system type
                            Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power, C in Mvar
Bcap : Susceptance in µS

Xrea , Rrea <-> Qrea relation
<!-- p.26 -->

                      Ur2                             Xrea
          Xrea =                  and        Rrea =             in Ω for shunts with AC system type
                   3 · Qrea                           qfrea

                                     Ur2
                         Xrea =                    in Ω for shunts with AC/BI system type
                                  4 · Qrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power, L in Mvar
qfrea : Quality Factor (at fn, nominal frequency) for a quality factor of zero (=0) the resistance is
set to zero (=0)

#### 1.3.7 Technology: 2PH-'Y'

Model

                              Figure 1.18: Model for the 2PH-’Y’ technology

The 2PH-’Y’ model is a two phase shunt connected at two phases (A or B and B or C) it is not
recommended to connect the second phase at the neutral phase. Additionally it is possible to
enter a susceptance to ground Bg in µS.

Qcap <-> Bcap relation

                                              2 · Qcap
                                   Bcap =              · 106             in µS
                                                 Ur2

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qcap : Rated Capacitive Power, C in Mvar
Bcap : Susceptance in µS

Xrea , Rrea <-> Qrea relation
<!-- p.27 -->

                                     Ur2                    Xrea
                         Xrea =              and   Rrea =              in Ω
                                  2 · Qrea                  qfrea

Ur : Rated Line-Line voltage of the shunt/filter in kV (Ur = ushnm)
Qrea : Rated Reactive Power of the reactor in Mvar qfrea : Quality Factor (at fn, nominal fre-
quency) for a quality factor of zero (=0) the resistance is set to zero (=0)

### 1.4 R-L-C, Rp Shunt

The R-L-C, Rp shunt is a reactance/inductance, a resistance and a susceptance/capacitance
in series with an additional resistance in parallel to the R-L impedance. To define the reac-
tance/inductance, the resistance and the susceptance/capacitance there are two input modes:

    a) Design Parameter: the parameter are defined with the rated reactive power (L-C) or the
       rated current (L-C), the degree of inductance or the resonance frequency or the tuning
       order and the quality factor at nominal frequency (at fn) or the quality factor at resonance
       frequency (at fr).
    b) Layout Parameter: the parameter are defined with the reactance (in Ω) or inductance (in
       mH), the susceptance (in µS) or capacitance (in µF) and the resistance in Ω.

The parallel resistance Rp can be entered in the layout parameter frame in Ω and is independent
on the input option. If the parallel resistance Rp is equal zero (Rp = 0) the parallel resistance is
not considered (equal to G = 0).

#### 1.4.1 Common Relations

All common relations are similar/equal to those used by the R-L-C shunt. See section 1.3.1.

#### 1.4.2 Technology: 3PH-'D'

Model

      Figure 1.19: Model for the 3PH-’D’ technology with and without susceptance to ground
<!-- p.28 -->

The 3PH-’D’ model is a 3-phase shunt in delta connection. Additionally it is possible to enter a
susceptance to ground (Bg) in S.

All relations are similar/equal to those used by the R-L-C shunt. See section 1.3.2.

#### 1.4.3 Technology: 3PH-'YN' and 3PH-'Y'

Model

                    Figure 1.20: Models for the 3PH-’YN’ and 3PH-’Y’ technology

For the 3PH-’YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point) and to setup if the internal grounding impedance star point is ‘con-
nected’, ‘connected (Petersen Coil)’ or ‘disconnected’. For a ‘connected’ star point a grounding
reactance (Xe) and grounding resistance (Re) in Ω is considered. For an ‘disconnected’ internal
star point the grounding reactance and resistance is neglected (-> isolated star point). The
3PH-‘Y’ technology it is further possible to enter a susceptance to ground (Bg) in µS.

All relations are similar/equal to those used by the R-L-C shunt. See section 1.3.3.

#### 1.4.4 Technology: 2PH-'YN'

Model
<!-- p.29 -->

                          Figure 1.21: Model for the 2PH-’YN’ technology

For the 2PH-‘YN’ technology it is possible to connect the star point to the neutral wire (enable
option: External Star Point). For a ‘connected’ or ‘connected (Petersen Coil)’ internal star point
grounding reactance (Xe) and a grounding resistance (Re) is considered. For a ‘disconnected’
star point the grounding reactance and resistance is neglected (-> isolated star point).

All relations are similar/equal to those used by the R-L-C shunt. See chapter 1.3.4.

#### 1.4.5 Technology: 1PH PH-PH

Model

                         Figure 1.22: Model for the 1PH PH-PH technology

The 1PH PH-PH model is a single phase shunt connected between two phases (A-B, B-C or
A-C). Additionally it is possible to enter a susceptance to ground Bg in µS.

All relations are similar/equal to those used by the R-L-C shunt. See section 1.3.5.
<!-- p.30 -->

#### 1.4.6 Technology: 1PH PH-E and 1PH PH-N

Model

                  Figure 1.23: Model for the 1PH PH-E and 1PH PH-N technology

The 1PH PH-E technology can be used as grounding resistance, reactance to ground e.g. the
neutral wire or a transformer star point.

All relations are similar/equal to those used by the R-L-C shunt. See chapter 1.3.6.

#### 1.4.7 Technology: 2PH-'Y'

Model

                          Figure 1.24: Model for the 2PH-’Y’ technology

The 2PH-’Y’ model is a two phase shunt connected at two phases (A or B and B or C). Connec-
tion of the second phase at the neutral phase is not recommended. In addition, it is possible to
<!-- p.31 -->

enter a susceptance to ground, Bg, in µS.

All relations are similar/equal to those used by the R-L-C shunt. See section 1.3.7.

### 1.5 R-L-C1-C2,Rp shunt

                                          C2

                                          C1

                                          Xrea
                                                       Rp

                                          Rrea

                          Figure 1.25: Model for the R-L-C1-C2,Rp shunt

The R-L-C1-C2,Rp shunt is only available in 3 phase technology.

All relations are similar/equal to those used by the R-L-C shunt. See sections 1.3.2 and 1.3.3.

### 1.6 Measurement table

Without the use of a measurement table the reactive power of the shunt can be varied only by
constant discrete steps. Using a measurement table allows to specify the total reactive power
versus number of steps. In this way, an effective varying reactive power per step can be used. A
measurement table can be defined activating the checkbox ”According to Measurement Report”
in the Basic Data page. The possibility to use a measurement table only exists for C and R-L
shunts with three-phase technology.

When using the measurement table, the internal calculation parameters of the shunt (e.g. the
current through capacitors) refer to the sum of all steps. Without the use of a measurement
table the internal calculation parameters are given for one step.

It is also possible to define the zero sequence impedance/admittance per step (only for technol-
ogy 3PH-’YN’).

Note: The values of the reactive power have to be in ascending or descending order

### 1.7 Internal Grounding Impedance

The internal grounding impedance can be defined on the Zero Sequence/Neutral Conductor tab
of the Basic Data page, when the technology is 3PH-’YN’ or 2PH-’YN’.

The configuration of the grounding can be selected as either Per step or Common, see Figure
1.26. The first option corresponds to the implementation in PowerFactory versions prior 2018.
<!-- p.32 -->

    Zstep       Zstep         Zstep                 Zstep     Zstep                Zstep

    Zgrnd       Zgrnd         Zgrnd                                   Zgrnd

                         a)                                                   b)

                   Figure 1.26: Grounding configuration: a) Per step, b) Common
<!-- p.33 -->

## 2 Load Flow Analysis

An integrated shunt controller is available in Load Flow and can be activated by selecting the
checkbox Switchable on the element Load Flow page. The controller can be configured to
control voltage, reactive power or power factor. The internal logic for the different control modes
is described in the next sections.

### 2.0.1 Voltage Control

                                   Figure 2.1: Voltage Control

uset : voltage set point in p.u.
u: measured voltage in p.u.
T 1: time constant                 T 1 = Tctrl /(Tminctrl × krelax)
Tctrl : controller Time Constant
K: controller Factor                 K = 100% × ncapx × Kctrl × orientation
Kctrl : Sensitivity dq/dv in p.u./%
ncapx: Max. no of steps
orientation: step orientation ( +1 for capacitive shunts, -1 for inductive shunts)
∆step: step changes

Tminctrl : is the fastest controller time constant of all automatic adjusted tap-changer and shunts
krelax: is the min. controller relaxation factor parameter in the load-flow command (’Advanced
Options’ page)

uset : is calculated from the upper and lower voltage limits according to following equation:

                                         uset (upper) + uset (lower)
                                uset =
<!-- p.34 -->

### 2.1 Reactive Power Control

                              Figure 2.2: Reactive Power Control

Qset : reactive power set point in Mvar
Q: measured reactive power in Mvar
T 1: time constant                T 1 = Tctrl /(Tminctrl × krelax )
Tctrl : Controller Time Constant
K: controller factor               K = ncapx/Qrmax × orientation × iQorientation
ncapx: Max. no of steps
Qrmax: Max. rated reactive power in Mvar
orientation: step orientation ( +1 for capacitive shunts, -1 for inductive shunts)
iQorient: Orientation of reactive power ( ’+Q’ = 1 for ’-Q’ = -1 )
∆step: step changes

T minctrl: is the fastest controller time constant of all automatic adjusted tap-changer and
shunts
krelax: is the min. controller relaxation factor parameter in the load-flow command (’Advanced
Options’ page)

Qset : is calculated from the upper and lower reactive power limits according to following equa-
tion:

                                  Qset (upper) + Qset (lower)
                         Qset =                               in M var
                                               2

Figure 2.3 explains the definition of the parameter iQorient.
<!-- p.35 -->

    Figure 2.3: Reactive power orientation setting for reactive power and power factor control

In case when the reactive power is controlled at a remote cubicle or boundary, an automatic
topological check proofs if the reactive power could be controlled (e.g. not possible when the
breaker is opened) An information message is issued in the Output Window Reactive power flow
at the measurement location cannot be influenced by the Shunt or Shunt Controller; control is
disabled. if the reactive power could not be controlled. The actual no. of steps will be when kept
constant and is not changed during load flow calculation.

### 2.2 Power Factor Control

                                Figure 2.4: Power Factor Control

phiset : power angle set point
Q: measured reactive power in Mvar
P : measured active power in MW
|S|: measured apparent power in MVA
phi: calculated power angle phi = arctan(Q/P)
T 1: time constant               T 1 = Tctrl /(Tminctrl × krelax)
Tctrl : Controller Time Constant
K: controller factor              K = ncapx/Qrmax × orientation × iQorientation
ncapx: Max. no of steps
Qrmax: Max. rated reactive power in Mvar
<!-- p.36 -->

orientation: step orientation ( +1 for capacitive shunts, -1 for inductive shunts)
iQorient: Orientation of reactive power ( ’+Q’ = 1 for ’-Q’ = -1 )
∆step: step changes

Tminctrl : is the fastest controller time constant of all automatic adjusted tap-changer and shunts
krelax: is the min. controller relaxation factor parameter in the load-flow command (’Advanced
Options’ page)

phiset : is calculated from the upper and lower power factor limits according to following equation:

                                          phi(upper) + phi(lower)
                               phiset =                             deg
                                                     2
Upper power angle:
For inductive power factor (ind.):

                                  phi(upper) = arccos(pf setp mx)

For capacitive power factor (cap.):

                             arccos(pf setp mx) ≥ 90◦         360◦ − arccos(pf setp mx)
                         
                                                         →
          phi(upper) =
                             arccos(pf setp mx) ≤ 90◦    →      −arccos(pf setp mx)

Lower power angle:
For inductive power factor (ind.):

                                  phi(lower) = arccos(pf setp mn)

For capacitive power factor (cap.):

                             arccos(pf setp mn) ≥ 90◦         360◦ − arccos(pf setp mn)
                         
                                                         →
          phi(lower) =
                             arccos(pf setp mn) ≤ 90◦    →      −arccos(pf setp mn)

If the lower power angle is greater than the upper power angle, the angles are swapped. If both
angles are negative, the reactive power orientation iQorient is multiplied by -1.

In case when the power factor is controlled at a remote cubicle or boundary, an automatic
topological check proofs if the power factor could be controlled (e.g. not possible when the
breaker is opened) An information message is issued in the Output Window Reactive power
flow at the measurement location cannot be influenced by the Shunt or Shunt Controller; control
is disabled. if the reactive power could not be controlled. The actual no. of steps will be when
kept constant and is not changed during load flow calculation.

### 2.3 Calculation Quantities

The following calculation quantities are available.

#### 2.3.1 Detailed Quantities

The p.u. voltage of the detailed quantities are base either on
<!-- p.37 -->

    • Uph−ph , nominal line-line voltage of the connected busbar

    • Uph−e , nominal line-ground voltage of the connected busbar

Balanced load flow

    Quantity      Unit   Description                        Comment
      uc          p.u.   Voltage across Capacitor           = 0 for R-L shunt
                                                            based on Uph−ph for D-connections
                                                            or Uph−e for Y /Y N -connections
       Uc         kV     Voltage across Capacitor           = 0 for R-L shunt
       IL          A     Current through Inductor L         = 0 for C shunt
       IC          A     Current through Capacitor C        = 0 for R-L shunt
      IRp          A     Current through Rp
      P Rp        kW     Losses in Rp
      PL          kW     Losses in Inductor (Rs)            = 0 for C shunt
       url        p.u.   Voltage across Inductor (Rs-L)     = 0 for C shunt
                                                            based on Uph−ph for D-connections
                                                            or Uph−e for Y /Y N -connections
       U rl        kV    Voltage across Inductor (Rs-L)     = 0 for C shunt

                         Table 2.1: Detailed quantities for balanced load flow

The losses in Rp and the losses in the inductor (Rs) are calculated as follows:

                                  P L = ℜ ((ubus1 − uC ) · i∗L ) · 1000                         (1)
                                 P Rp = ℜ (ubus1 − uC ) · i∗Rp · 1000
                                                                 
                                                                                                (2)

where

    • ubus1 is the voltage in p.u. of the busbar
    • uC is the voltage across the capacitor in p.u

    • i∗L is the complex conjugate of current through inductor in p.u
    • i∗Rp is the complex conjugate of current through Rp in p.u

Unbalanced load flow
<!-- p.38 -->

    Quantity     Unit    Description                                         Comment
     ucph        p.u.    Voltage across Capacitor (Phase Value)              = 0 for R-L shunt
                                                                             based on Uph−ph for D-connections
                                                                             or Uph−e for Y /Y N -connections
      U cph      kV      Voltage across Capacitor (Phase Value)              = 0 for R-L shunt
      ILph        A      Current through Inductor L (Phase Value)            = 0 for C shunt
     ICph         A      Current through Capacitor C (Phase Value)           = 0 for R-L shunt
     IRpph        A      Current through Rp (Phase Value)
     urlph       p.u.    Voltage across Inductor (Phase Value)               = 0 for C shunt
                                                                             based on Uph−ph for D-connections
                                                                             or Uph−e for Y /Y N -connections
     U rlph      kV      Voltage across Inductor (Phase Value)               = 0 for C shunt
       uc        p.u.    Voltage across Capacitor (max abc)                  Max. of all phase, ucph
       Uc        kV      Voltage across Capacitor (max abc)                  Max. of all phase, U cph
       IL         A      Current through Inductor (max abc)                  Max. of all phase, ILph
      IC          A      Current through Capacitor (max abc)                 Max. of all phase, ICph
      IRp         A      Current through Rp (max abc)                        Max. of all phase, IRpph
      url        p.u.    Voltage across Inductor (max abc)                   Max. of all phase, url
      U rl       kV      Voltage across Inductor (max abc)                   Max. of all phase, U rl
     P Rp        kW      Losses in Rp
      PL         kW      Losses in Inductor (Rs)

                         Table 2.2: Detailed quantities for unbalanced load flow

The losses in Rp and the losses in the inductor (Rs) are for a 3-phase shunt/filter calculated as
follows:

     • Technology 3PH-’D’:

            P L = ℜ (uab − uC,ab ) · i∗L,a + (ubc − uC,bc ) · i∗L,b + (uca − uC,ca ) · i∗L,c · 1000/3
                                                                                            

           P Rp = ℜ (uab − uC,ab ) · i∗Rp,a + (ubc − uC,bc ) · i∗Rp,b + (uca − uC,ca ) · i∗Rp,c · 1000/3
                                                                                               

     • Technology 3PH-’Y’ and 3PH-’YN’:

                P L = ℜ (ua − uC,a ) · i∗L,a + (ub − uC,b ) · i∗L,b + (uc − uC,c ) · i∗L,c · 1000/3
                                                                                          

               P Rp = ℜ (ua − uC,a ) · i∗Rp,a + (ub − uC,b ) · i∗Rp,b + (uc − uC,c ) · i∗Rp,c · 1000/3
                                                                                             

     • Technology 2PH-’Y’ and 2PH-’YN’:

                           P L = ℜ (ua − uC,a ) · i∗L,a + (ub − uC,b ) · i∗L,b · 1000/3
                                                                              

                          P Rp = ℜ (ua − uC,a ) · i∗Rp,a + (ub − uC,b ) · i∗Rp,b · 1000/3
                                                                                

     • Technology 1PH PH-PH:

                                     P L = ℜ (uab − uC,ab ) · i∗L,a · 1000/3
                                                                   

                                    P Rp = ℜ (uab − uC,ab ) · i∗Rp,a · 1000/3
                                                                     

     • Technology 1PH-E and 1PH-N:

                                      P L = ℜ (ua − uC,a ) · i∗L,a · 1000/3
                                                                  

                                     P Rp = ℜ (ua − uC,a ) · i∗Rp,a · 1000/3
                                                                    

where
<!-- p.39 -->

    • ua,b,c = ua,b,c;bus1 − u0 , busbar phase voltages minus zero-sequence voltage u0

    • uab,bc,ca = uab,bc,ca;bus1 , are the busbar phase line to line voltages in p.u.
    • uC;a,b,c are the voltages across the capacitors in p.u
    • i∗L;a,b,c are the complex conjugate of current through inductors in p.u

    • i∗Rp;a,b,c are the complex conjugate of current through Rp in p.u

u0 is

    • for a shunt/filter with neutral connection u0 = uneutral

    • for a 3-phase grounded shunt/filter u0 = z e · 3 · i0
    • for a 3-phase ungrounded e.g. Y shunt/filter u0 = 13 · (ua,bus1 + ub,bus1 + uc,bus1 )
    • for a 2-phase grounded shunt/filter u0 = z e · 2 · i0
    • for a 2-phase ungrounded e.g. Y shunt/filter u0 = 12 · (ua,bus1 + ub,bus1 )

and ze is the p.u. grounding impedance (Re, Xe)

#### 2.3.2 Losses

The active power flow of a shunt caused by the entered resistances are equal to the P loss.

               Quantity    Unit          Description                      Value
                 P loss    MW            Losses (total)                    =P
                 Qloss     Mvar     Reactive-Losses (total)                =0
               P lossld    MW            Losses (load)             = P loss − P lossnld
               Qlossld     Mvar     Reactive-Losses (load)         = Qloss − Qlossnld
               P lossnld   MW          Losses (no load)                    =0
               Qlossnld    Mvar    Reactive-Losses (no load)               =0

                                    Table 2.3: Losses Quantities
<!-- p.40 -->

## 3 Harmonics/Power Quality

### 3.1 Parameter Frequency Dependency

Frequency-dependent characteristics may be defined for the parameters as listed in the follow-
ing subsections.

Note: For absolute characteristics, the values defined in the element (not in the characteristic)
will be used at the fundamental frequency.

#### 3.1.1 R-L-C

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rrea), L (rlrea) and C (ccap).

#### 3.1.2 R-L

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rrea) and L (rlrea).

#### 3.1.3 C

Frequency-dependent parameters may optionally be defined for the following parameter (pa-
rameter name follows in parentheses): C (ccap).

#### 3.1.4 R-L-C,Rp

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rrea), L (rlrea), C (ccap) and Rp (rpara).

#### 3.1.5 R-L-C1-C2,Rp (Hipass Filter)

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rrea), L (rlrea), C1 (c1), C2 (c2) and Rp (rpara).

### 3.2 Result Variables

Different quantities relevant to harmonics calculations are available for each inductor, capaci-
tor and parallel resistor as result variables. As an example, for inductor L the following result
variables are defined:

    • url (p.u.), Voltage across Inductor L (value at the output frequency)
    • ufn rl (p.u.), Fundamental Frequency Voltage across Inductor L (Rs-L)
<!-- p.41 -->

    • uhrms rl (p.u.), Harmonic Voltage (rms) across Inductor L (Rs-L)

    • uha rl (p.u.), Harmonic Voltage (arith.) across Inductor L (Rs-L)
    • ut rl (p.u.), Total Voltage (u fn+uhrms) across Inductor L (Rs-L)
    • Url (kV), Voltage across Inductor L (value at the output frequency)

    • Ufn rl (kV), Fundamental Frequency Voltage across Inductor L (Rs-L)
    • Uhrms rl (kV), Harmonic Voltage (rms) across Inductor L (Rs-L)
    • Uha rl (kV), Harmonic Voltage (arith.) across Inductor L (Rs-L)
    • Ut rl (kV), Total Voltage (U fn+Uhrms) across Inductor L (Rs-L)

    • IL (A), Current through Inductor L (value at the output frequency)
    • Ifn L (A), Fundamental Frequency Current through Inductor L (Rs-L)
    • Ihrms L (A), Harmonic Current (rms) through Inductor L (Rs-L)
    • Irms L (A), RMS Value of Current through Inductor L (Rs-L)

    • PL (kW), Losses in Inductor (Rs) (value at the output frequency)
    • Pfn L (kW), Fundamental Frequency Losses of Inductor (Rs)
    • Ph L (kW), Harmonic Losses of Inductor (Rs)

    • Pt L (kW), Total Losses of Inductor (Rs)

The ufn rl, Ufn rl, Pfn rl and Ifn rl parameters are the voltage, power and current values at
fundamental frequency.

The url, Url, PL and IL parameters are the voltage, power and current values at the selected
output frequency.

The remaining parameters are calculated as:

                                               v
                                               u      n
                                                      X
                                                            urlk 2
                                               u
                                    uhrms rl = t
                                                      k=2
                                                      n
                                                      X
                                          uha rl =           urlk
                                                      k=2
                                   ut rl = uf n rl + uhrms rl

                                               v
                                               u      n
                                                      X
                                                            U rlk 2
                                               u
                                   U hrms rl = t
                                                      k=2
                                                       n
                                                       X
                                          U ha rl =          U rlk
                                                       k=2
                                  U t rl = U f n rl + U hrms rl
<!-- p.42 -->

                                                v
                                                u        n
                                                         X
                                                                ILk 2
                                                u
                                      Ihrms L = t
                                                         k=2
                                      q
                              Irms L = If n L2 + Ihrms L2

                                                   n
                                                   X
                                        Ph L =           P Lk
                                                   k=2
                                   Pt L = Pfn L + Ph L

where n is the total number of harmonics which are being considered and the subscript k refers
to the kth harmonic.
<!-- p.43 -->

## 4 RMS Simulation

The integrated shunt controller is available also in RMS Simulations but only for 3PH-’D’, 3PH-
’Y’ and 3PH-’YN’ technology.
<!-- p.44 -->

## 5 EMT Simulation

The integrated shunt controller is not available in EMT simulations.

In EMT simulations it is possible to take into account saturation of the inductor. Saturation is
modelled is a similar way as for the magnetizing impedance of a 2-winding transformer. More
detailed information can be found in the 2-Winding Transformer Technical Reference.

However, notice that in the shunt the value of the Linear reactance refers to the value of the
unsaturated inductance specified in the Basic Data page and it is always 1 p.u.

Attention must be paid when entering the current-flux (voltage) values of the saturation curve
or the value of the knee point flux for a 2PH-’Y’ ungrounded shunt with system type ”AC” (and
connected to a three-phase system). In this case the fluxes refer to one single impedance Xrea ,
see Figure
         √ 1.6. When all voltages over the shunt are at nominal value, the voltage over Xrea is
equal to 3/2. Therefore the flux values defined for saturation must take this factor into account.

## 6 Inputs/Outputs/State Variables of the Dynamic Model

### 6.1 EMT-Model

          Parameter       Symbol     Description                                    Unit
          psil d                     Flux, alpha-component                          p.u.
          psil q                     Flux, beta-component                           p.u.
          psil 0                     Flux, gamma-component                          p.u.
          uC a                       Voltage at Capacitance, Phase a                p.u.
          uC b                       Voltage at Capacitance, Phase b                p.u.
          uC c                       Voltage at Capacitance, Phase c                p.u.

                         Table 6.1: State Variables Definition of the EMT-Model

                            Parameter     Symbol     Description      Unit
                            psil a                   Flux, Phase a    p.u.
                            psil b                   Flux, Phase b    p.u.
                            psil c                   Flux, Phase c    p.u.

                             Table 6.2: Output Definition of the EMT-Model
