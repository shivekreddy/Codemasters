# PowerFactory 2025 Technical Reference: Frequency Dependent Network Equivalent

Source: `TechRef_EquivalentData.pdf`, DIgSILENT PowerFactory 2025, 7 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Definition (p.4)
- 2 Harmonic Load Flow and Frequency Sweep (p.4)
  - 2.0.1 Balanced (p.5)
    - 2.0.2 Unbalanced (p.5)
- 3 References (p.7)

---
<!-- p.4 -->

## 1 General Description

The Frequency Dependent Network Equivalent Data element is used to calculate equivalent
impedances and admittances between buses.

### 1.1 Definition

A Frequency Dependent Network Equivalent Data element (ElmEquivalent) can be defined by
right-clicking on multiple buses and selecting Define... Freq. Dep. Network Equivalent Data
from the context-sensitive menu. The element dialog will then be displayed, with the bus/es as
an entry in the table. No additional inputs are required. The purpose of this element is to provide
a means to access the frequency dependent network equivalent self- and mutual impedances
and admittances of the selected buses. It is available for use in Harmonic Load Flow and in the
Frequency Sweep and the calculation results are the impedance and admittance matrices that
represent the equivalent system of user-selected buses.

In addition, a radiality factor (RF) can be calculated, similarly to the definition in [1]. However,
note that PowerFactory uses the bus of the oscillating generator and not its fictitious internal
bus behind the transient reactance.

## 2 Harmonic Load Flow and Frequency Sweep

Frequency Dependent Network Equivalent Data elements are used to calculate self-impedances
and admittances of buses, and mutual impedances and admittances between buses. Impedance-
and admittance related calculation variables are available in matrix form, representing the equiv-
alent defined by the selected buses.

The impedances are given in Ω. The impedance between e.g. bus 1 and bus 2, Z12 is equal
to the ratio between the voltage at bus 1, V1 in kV, and the current injected into bus 2, I2 in kA,
with no other injected current at any other bus. PowerFactory first calculates the p.u. mutual
impedance z12 , based on 1 MVA. Z12 is then calculated in Ω as:

                                   Z12 = z12 · U nombus1 · U nombus2                             (1)

where U nombus1 and U nombus2 are the nominal voltages in kV of bus 1 and bus 2.

The admittances are given in S. PowerFactory first calculates the p.u. mutual admittance e.g.
between bus 1 and 2 y12 , based on 1 MVA. Y12 is then calculated in S as:

                                                      y12
                                      Y12 =                                                      (2)
                                              U nombus1 · U nombus2

It is noted that the presence of phase-shifting transformers in the system can lead to different
coupling impedances for bus 1-2 and bus 2-1.

The selection of a single “Oscillating generator” and a single “Influencing device” is only required
for the calculation of the radiality factor, which is defined as:

                                                      2 · Y12 (f )
                                       RF (f ) =                                                 (3)
                                                   Y11 (f ) + Y22 (f )
<!-- p.5 -->

where

      • Y11 (f ) is the frequency-dependent self-admittance seen at the oscillating generator bus
        (index 1)

      • Y22 (f ) is the frequency-dependent self-admittance seen at the influencing device bus (in-
        dex 2)
      • Y12 (f ) is the frequency-dependent mutual admittance between the oscillating generator
        bus and the the influencing device bus.

### 2.0.1 Balanced

The impedance and admittance matrices must be accessed using a zero-based index, and the
buses are ordered in the matrices in the order that they appear in the equivalent element table.

Assuming that two buses have been selected, an example configuration of results is:

    Z:0:0:r   The real part of the self-impedance in Ω at the first bus (index ‘0’) defined in the
              equivalent element.
    Z:0:1:mag The magnitude of the mutual impedance in Ω between the first (index ‘0’) and
              second buses (index ‘1’) defined in the equivalent element.
    Y:1:1:phi The angle of the self-admittance in deg of the second bus (index ‘1’) defined in
              the equivalent element.

                                    Table 2.1: Calculation variables

     Name            Unit      Description
     buses                     Nodes
     Z:r             Ω         Equivalent impedance matrix, Real Part
     Z:i             Ω         Equivalent impedance matrix, Imaginary Part
     Z:phi           deg       Equivalent impedance matrix, Angle
     Z:mag           Ω         Equivalent impedance matrix, Magnitude
     Z:phirad        rad       Equivalent impedance matrix, Angle
     Y:r             S         Equivalent admittance matrix, Real Part
     Y:i             S         Equivalent admittance matrix, Imaginary Part
     Y:phi           deg       Equivalent admittance matrix, Angle
     Y:mag           S         Equivalent admittance matrix, Magnitude
     Y:phirad        rad       Equivalent admittance matrix, Angle
     RF                        Radiality factor

#### 2.0.2 Unbalanced

The impedance and admittance matrices must be accessed using a zero-based index, and the
buses are ordered in the matrices in the order that they appear in the equivalent element table.

In the unbalanced case, each phase of a bus corresponds to a row/column in the matrix. In the
case all defined buses are three-phase, index ‘0’, ‘1’, ‘2’ refer to phase A, B, C respectively of the
first bus defined in the equivalent element; index ‘3’, ‘4’, ‘5’ refer to phase A, B, C respectively
of the second bus defined in the equivalent element. And so on, if more than two buses are
defined.
<!-- p.6 -->

Assuming that two three-phase buses have been selected, the matrices have size 6x6. An
example configuration of results is:

    Z:0:0:r   The real part of the self-impedance of phase A in Ω at the first bus defined in the
              equivalent element.
    Z:0:1:mag The magnitude of the mutual impedance in Ω between phase A and B of the first
              bus defined in the equivalent element.
    Z:4:4:r   The real part of the self-impedance of phase B in Ω at the second bus defined in
              the equivalent element.
    Z:1:5:r   The magnitude of the mutual impedance in Ω between phase B of the first bus
              and phase C of the second bus defined in the equivalent element.
    Y:5:0:phi The angle of the mutual admittance in deg, between phase C of the second bus
              and phase A of the first bus defined in the equivalent element.

                                    Table 2.2: Calculation variables

     Name            Unit      Description
     buses                     Nodes
     Z:r             Ω         Equivalent impedance matrix, Real Part
     Z:i             Ω         Equivalent impedance matrix, Imaginary Part
     Z:phi           deg       Equivalent impedance matrix, Angle
     Z:mag           Ω         Equivalent impedance matrix, Magnitude
     Z:phirad        rad       Equivalent impedance matrix, Angle
     Y:r             S         Equivalent admittance matrix, Real Part
     Y:i             S         Equivalent admittance matrix, Imaginary Part
     Y:phi           deg       Equivalent admittance matrix, Angle
     Y:mag           S         Equivalent admittance matrix, Magnitude
     Y:phirad        rad       Equivalent admittance matrix, Angle
     RF                        Radiality factor
<!-- p.7 -->

## 3 References

[1] M. S. Annakkage, C. Karawita, and U. D. Annakkage. Frequency scan-based screening
    method for device dependent sub-synchronous oscillations. IEEE Transactions on Power
    Systems, 31(3):1872–1878, 2016.
