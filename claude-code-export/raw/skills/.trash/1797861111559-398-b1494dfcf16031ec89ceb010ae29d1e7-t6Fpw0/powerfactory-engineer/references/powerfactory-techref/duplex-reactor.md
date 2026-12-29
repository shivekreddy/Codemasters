# PowerFactory 2025 Technical Reference: Duplex Reactor (ElmDuplex)

Source: `TechRef_DuplexReactor.pdf`, DIgSILENT PowerFactory 2025, 10 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Mathematical Modelling (p.4)
  - 2.1 Including the common path resistance (p.5)
- 3 Zero Sequence (p.6)
- 4 Impedance Input Data (p.6)
- 5 Common Relationships (p.7)
  - 5.1 Three-phase Model (p.8)
  - 5.2 Single-phase Model (p.8)
- 6 Harmonics (p.8)
- 7 References (p.9)

---
<!-- p.4 -->

## 1 General Description

PowerFactoryoffers both a three-phase and a single-phase model of a duplex reactor.

The single-phase duplex reactor is a centre-tapped reactor with three terminals. It is effectively
made up of two oppositely mutually coupled coils, one connected between terminal 1 and the
common terminal and the second connected between terminal 2 and the common terminal.

The three-phase duplex reactor model in PowerFactory is assumed to be formed by three single-
phase duplex reactors without any mutual coupling between different phases.

When there is a balanced power flow from the common terminal toward terminal 1 and terminal
2, the configuration with the duplex reactor offers certain advantages compared to a configura-
tion in which terminal 1 and terminal 2 are connected to the common terminal through uncou-
pled reactors. The duplex reactor configuration results in lower voltage drops and lower reactive
losses.

Another advantage of the duplex reactor is that during a short-circuit at e.g. terminal 1, the
short-circuit contribution from terminal 2 sees an increased reactance due to the coupling.

The magnetic coupling between the two coils can be expressed in terms of the coupling coeffi-
cient. Typical values for the coupling coefficient are between 0.3 and 0.6. This means that if a
current flows in the first coil, approximately 30 to 60 % of the produced flux links with the second
coil.

The duplex reactor was fairly common in the past and still provides a valuable technical solution
for connecting power generation to an industrial power system [1].

                                                  IC     UC

                                                  I1     I2
                             U1                                            U2
                                     R1     X1                 X2     R2

                             Figure 1.1: Duplex reactor configuration

## 2 Mathematical Modelling

                                                  UC been presented in [1] and [2].
The mathematical modelling of the duplex reactor has
                                                 I1+I2
With reference to Figure 1.1, the current flowing in-Xone
                                                       m
                                                          coil section of the reactor will produce
a voltage of opposite polarity in the second coil. The equations for the duplex reactor are
described below:                              I1    I2
                             U1                                            U2
                                     R1   X1+Xm               X2+Xm   R2

                                  U1 = Uc − Z1 · I1 + j · Xm · I2                                (1)
                                  U2 = Uc − Z2 · I2 + j · Xm · I1                                (2)
                                  Ic = I1 + I2                                                   (3)

where                                                    UC
                                                   IC
                                                         Rm
Duplex Reactor (ElmDuplex)
                                                         UC,int
<!-- p.5 -->

    • R1 is the resistance of coil 1
    • X1 is the self-reactance of coil 1
    • Z1 = R1 + j · X1
    • R2 is the resistance of coil 2
    • X2 is the self-reactance of coil 2
    • Z2 = R2 + j · X2
               √
    • Xm = kc · X1 · X2
    • kc is the mutual coupling coefficient

The terms j · Xm · I2 and j · Xm · I1 represent the mutual coupling between the coils.
                                                    IC     UC
The above equations can be rearranged differently, leading to an equivalent circuit for the duplex
reactor:                                    I1     I2
                              U1                                             U2
                                       R1     X1                 X2     R2

                   Uc − U1 = R1 · I1 + j · (X1 + Xm ) · I1 + (−j · Xm ) · (I1 + I2 )           (4)
                   Uc − U2 = R2 · I2 + j · (X2 + Xm ) · I2 + (−j · Xm ) · (I1 + I2 )           (5)

The equivalent circuit representing the last equations is shown in Figure 2.1.

                                                           UC
                                                   I1+I2
                                                           -Xm
                                                    I1     I2
                              U1                                             U2
                                       R1   X1+Xm               X2+Xm   R2

                             Figure 2.1: Duplex reactor equivalent circuit

### 2.1 Including the common path resistance

                                                     I     UC
The equations presented above do not take intoC account the resistance Rm on the coupling path
between the Common terminal and the mid-point of   Rm the reactor. This common path resistance
is normally very small and it can be neglected in the vast majority of cases. The common path
resistance can be taken into account according to Figure 2.2 and 2.3.
                                                           UC,int
The equations of the duplex reactor developed above remain unchanged if the voltage drop over
Rm is subtracted from the Common terminal Ivoltage
                                               1
                                                 I2 Uc and the internal voltage Uc,int is used
                            U
in the duplex reactor equations
                             1 instead of Uc .
                                                                  U2
                                       R1     X1                 X2     R2
The duplex reactor equations can be expressed as:

                        Uc,int = Uc − Rm · (I1 + I2 )                                          (6)
                  Uc,int − U1 = R1 · I1 + j · (X1 + Xm ) · I1 + (−j · Xm ) · (I1 + I2 )        (7)
                  Uc,int − U2 = R2 · I2 + j · (X2 + Xm ) · I2 + (−j · Xm ) · (I1 + I2 )        (8)

Duplex Reactor (ElmDuplex)                         I1+I2

                                                           Rm
<!-- p.6 -->
                             U1                                           U2
                                   R1    X1+Xm              X2+Xm    R2

                                                 IC     UC
4   Impedance Input Data
                                                       Rm

                                                 IC     UC
                                                        UC,int

                                                I1     RI m
                                                         2
                             U1                                           U2
                                   R1     X1                X        R2
                                                        UC,int 2

                                                I1     I2
                             U1                                           U2
                                   R1     X1                    X2   R2

        Figure 2.2: Duplex reactor configuration, including the common path resistance

                                               I1+I2    UC

                                                       Rm

                                               I1+I2    U
                                                        UCC,int
                                               I1+I2
                                                       R-Xm m

                                              I1       I2
                                                        UC,int
                             U1             I1+I2                         U2
                                   R1    X1+Xm            X +X       R2
                                                       -Xm2 m
                                              I1
      Figure 2.3: Duplex reactor equivalent circuit, Iincluding
                                                       2        the common path resistance
                             U1                                           U2
                                   R1    X1+Xm              X2+Xm    R2

## 3 Zero Sequence

It is possible to define a X0toX1 ratio in order to account for different positive and zero-
sequence reactances.

Positive and zero sequence resistances are assumed to be equal.

## 4 Impedance Input Data

The impedance data are usually available from a measurement report.

The following impedance data are required in PowerFactory:

    • impedance between Common terminal and terminal 1
    • impedance between Common terminal and terminal 2

    • mutual magnetic coupling coefficient or reactance/inductance
    • common path resistance in mΩ
    • zero sequence to positive sequence reactance ratio
<!-- p.7 -->

The impedance between Common terminal and terminal 1 can be obtained through a short-
circuit test between the two terminals, while terminal 2 is open. With reference to Figure 2.3,
the input resistance is the sum of the coil 1 resistance (R1 ) and the common path resistance
(Rm ) and the input reactance is the self-reactance of coil 1 (X1 ):
                                        rrea1 = R1 + Rm                                          (9)
                                        xrea1 = X1                                             (10)

The impedance between Common terminal and terminal 2 can be obtained through a short-
circuit test between the two terminals, while terminal 1 is open. With reference to Figure 2.3,
the input resistance is the sum of the coil 2 resistance (R2 ) and the common path resistance
(Rm ) and the input reactance is the self-reactance of coil 2 (X2 ).
                                        rrea2 = R2 + Rm                                        (11)
                                        xrea2 = X2                                             (12)

If its value is available from the manufacturer or measurements, the common path resistance
can be entered in mΩ. By default, it is neglected since it is often very small. Notice that if
the common path resistance is neglected, the input resistance between Common terminal and
terminal 1 (or 2) coincides with coil 1 (or 2) resistance.

## 5 Common Relationships

Given the coil self reactances and the mutual coupling coefficient, the mutual reactance is cal-
culated as:

                                                   p
                                       Xm = kc ·       X1 · X2                                 (13)

The mutual inductance is calculated as:

                                                    Xm
                                        Lm =                                                   (14)
                                               2 · π · f nom

If the mutual reactance is entered as data, the coupling coefficient is calculated from Equation
13 as:

                                                    Xm
                                          kc = √                                               (15)
                                                   X1 · X2

Between the self-inductance and the self-reactance of a coil, e.g. 1, the following relation exists:

                                                    X1
                                        L1 =                                                   (16)
                                               2 · π · f nom

The impedance data of a coil can also be entered in terms of absolute impedance (Zd) and
copper losses (P cu) or short-circuit voltage (uk) and copper losses (P cu). The relationships
between various quantities are reported below for coil 1. Similar relationships hold for coil 2.
<!-- p.8 -->

### 5.1 Three-phase Model

The following relationships hold for the three-phase model:

                                             q
                                      Zd =     R12 + X12                                      (17)
                                                   p
                                                     R12 + X12
                                      uk = 100 ·                                              (18)
                                                      Zbase
                                     P cu = 3 · R1 · Inom2                                    (19)

where

                                               ucn2
                                        Zbase =
                                                Sn
                                                  Sn
                                        Inom = √
                                                 3 · ucn

and ucn is the line-line rated voltage, Sn is the rated power.

### 5.2 Single-phase Model

For a single-phase duplex reactor, the relationships are as follows:

                                             q
                                      Zd =    R12 + X12                                       (20)
                                                  p
                                                    R12 + X12
                                      uk = 100 ·                                              (21)
                                                    Zbase
                                     P cu = R1 · Inom2                                        (22)

where

                                                   √
                                              (ucn/ 3)2
                                      Zbase =
                                                  Sn
                                                Sn
                                      Inom =       √
                                              ucn/ 3

## 6 Harmonics

It is possible to define a frequency characteristic for the following parameters: rrea1 (R1 + Rm ),
lrea1 (L1 ), rrea2 (R2 + Rm ), lrea2 (L2 ), lm (Lm ), rm (Rm ).
<!-- p.9 -->

## 7 References

[1] P. S. Hamer. Application of the duplex reactor — an unusual and forgotten technique to
    reduce short circuit duty. IEEE Transactions on Industry Applications, 42(2):612–617, 2006.
[2] J. Twiss J.C. Das, W.F. Robertson. Duplex reactor for a large cogeneration distribution
    system - an old concept reinvestigated. TAPPI Engineering Conference Proceedings, pages
    637–648, 1991.
