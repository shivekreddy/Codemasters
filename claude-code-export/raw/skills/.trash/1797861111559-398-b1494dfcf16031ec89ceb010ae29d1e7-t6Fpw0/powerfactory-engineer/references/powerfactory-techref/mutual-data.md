# PowerFactory 2025 Technical Reference: Frequency Dependent Mutual Data (ElmMut)

Source: `TechRef_MutualData.pdf`, DIgSILENT PowerFactory 2025, 5 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 Description (p.4)
  - 1.1 Definition (p.4)
- 2 Harmonic Load Flow and Frequency Sweep (p.4)
  - 2.1 Balanced (p.4)
  - 2.2 Unbalanced (p.5)

---
<!-- p.4 -->

## 1 Description

The Frequency Dependent Mutual Data element ElmMut is used to calculate mutual impedances
between buses. It can be used to inspect the off-diagonal elements of the impedance matrix.

### 1.1 Definition

A Frequency Dependent Mutual Data element can be defined by selecting two buses, right-
clicking and selecting Define... Freq. Dep. Mutual Data from the context-sensitive menu. The
element dialog will then be displayed, with both buses assigned. No additional inputs are re-
quired. These elements are used to calculate mutual impedances between buses. Impedance-
related calculation variables are available for bus 1-2 and bus 2-1.

The impedances are given in Ω. The impedance between bus 1 and bus 2, Z 12 is equal to
the ratio between the voltage at bus 1, V1 in kV, and the current injected into bus 2, I2 in kA,
with no other injected current at any other bus. PowerFactory first calculates the p.u. mutual
impedance z 12, based on 1 MVA. Z 12 is then calculated in Ω as:

                                 Z 12 = z 12 · U nombus1 · U nombus2                         (1)

where U nombus1 and U nombus2 are the nominal voltages in kV of bus 1 and bus 2.

It is noted that the presence of phase-shifting transformers in the system can lead to different
coupling impedances for bus 1-2 and bus 2-1.

## 2 Harmonic Load Flow and Frequency Sweep

### 2.1 Balanced

                                   Table 2.1: Calculation variables

    Name            Unit      Description
    bus1                      Node 1
    bus2                      Node 2
    R 12            Ω         Coupling Resistance Node 1 - Node 2
    X 12            Ω         Coupling Reactance Node 1 - Node 2
    Z 12            Ω         Coupling Impedance Node 1 - Node 2
    phiz 12         deg       Coupling Impedance Node 1 - Node 2, Angle
    R 21            Ω         Coupling Resistance Node 2 - Node 1
    X 21            Ω         Coupling Reactance Node 2 - Node 1
    Z 21            Ω         Coupling Impedance Node 2 - Node 1
    phiz 21         deg       Coupling Impedance Node 2 - Node 1, Angle
<!-- p.5 -->

### 2.2 Unbalanced

                                   Table 2.2: Calculation variables

    Name            Unit      Description
    bus1                      Node 1
    bus2                      Node 2
    R 12            Ω         Coupling Resistance Node 1 - Node 2
    X 12            Ω         Coupling Reactance Node 1 - Node 2
    Z 12            Ω         Coupling Impedance Node 1 - Node 2
    phiz 12         Ω         Coupling Impedance Node 1 - Node 2, Angle
    R 21            Ω         Coupling Resistance Node 2 - Node 1
    X 21            Ω         Coupling Reactance Node 2 - Node 1
    Z 21            Ω         Coupling Impedance Node 2 - Node 1
    phiz 21         Ω         Coupling Impedance Node 2 - Node 1, Angle
    R0 12           Ω         Coupling Resistance Node 1 - Node 2, 0-Sequ.
    X0 12           Ω         Coupling Reactance Node 1 - Node 2, 0-Sequ.
    Z0 12           Ω         Coupling Impedance Node 1 - Node 2, 0-Sequ.
    phiz0 12        Ω         Coupling Impedance Node 1 - Node 2, Angle., 0-Sequ.
    R0 21           Ω         Coupling Resistance Node 2 - Node 1, 0-Sequ.
    X0 21           Ω         Coupling Reactance Node 2 - Node 1, 0-Sequ.
    Z0 21           Ω         Coupling Impedance Node 2 - Node 1, 0-Sequ.
    phiz0 21        Ω         Coupling Impedance Node 2 - Node 1, Angle., 0-Sequ.
    R1 12           Ω         Coupling Resistance Node 1 - Node 2, 1-Sequ.
    X1 12           Ω         Coupling Reactance Node 1 - Node 2, 1-Sequ.
    Z1 12           Ω         Coupling Impedance Node 1 - Node 2, 1-Sequ.
    phiz1 12        Ω         Coupling Impedance Node 1 - Node 2, Angle., 1-Sequ.
    R1 21           Ω         Coupling Resistance Node 2 - Node 1, 1-Sequ.
    X1 21           Ω         Coupling Reactance Node 2 - Node 1, 1-Sequ.
    Z1 21           Ω         Coupling Impedance Node 2 - Node 1, 1-Sequ.
    phiz1 21        Ω         Coupling Impedance Node 2 - Node 1, Angle., 1-Sequ.
    R2 12           Ω         Coupling Resistance Node 1 - Node 2, 2-Sequ.
    X2 12           Ω         Coupling Reactance Node 1 - Node 2, 2-Sequ.
    Z2 12           Ω         Coupling Impedance Node 1 - Node 2, 2-Sequ.
    phiz2 12        Ω         Coupling Impedance Node 1 - Node 2, Angle., 2-Sequ.
    R2 21           Ω         Coupling Resistance Node 2 - Node 1, 2-Sequ.
    X2 21           Ω         Coupling Reactance Node 2 - Node 1, 2-Sequ.
    Z2 21           Ω         Coupling Impedance Node 2 - Node 1, 2-Sequ.
    phiz2 21        Ω         Coupling Impedance Node 2 - Node 1, Angle., 2-Sequ.
