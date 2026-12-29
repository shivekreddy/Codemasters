# PowerFactory 2025 Technical Reference: Harmonic Filter (ElmFilter)

Source: `TechRef_Filter.pdf`, DIgSILENT PowerFactory 2025, 26 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Technology (p.5)
  - 1.2 Single-tuned Filter (p.9)
    - Common Relations (p.9)
  - 1.3 High-pass Second order Filter (p.12)
  - 1.4 High-pass Third order Filter (p.13)
  - 1.5 High-pass C-type Filter (p.14)
  - 1.6 Double-tuned filter (p.15)
    - 1.6.1 Double-tuned filter parameters (p.15)
    - 1.6.2 Double-tuned type 1 Filter (p.16)
    - 1.6.3 Double-tuned type 2 Filter (p.17)
    - 1.6.4 Double-tuned type 3 Filter (p.18)
    - 1.6.5 Double-tuned type 4 Filter (p.19)
- 2 Load Flow Analysis (p.20)
  - 2.1 Calculation Quantities (p.20)
    - 2.1.1 Detailed Quantities (p.20)
    - 2.1.2 Losses (p.21)
- 3 Harmonics/Power Quality (p.22)
  - 3.1 Parameter Frequency Depencency (p.22)
    - 3.1.1 Single-tuned Filter (p.22)
    - 3.1.2 High-pass Second order Filter (p.22)
    - 3.1.3 High-pass Third order Filter (p.22)
    - 3.1.4 High-pass C-type Filter (p.22)
    - 3.1.5 Double-tuned type 1 filter (p.22)
    - 3.1.6 Double-tuned type 2 filter (p.22)
    - 3.1.7 Double-tuned type 3 filter (p.23)
    - 3.1.8 Double-tuned type 4 filter (p.23)
  - 3.2 Result Variables (p.23)
- 4 References (p.25)

---
<!-- p.5 -->

## 1 General Description

The following filter topologies are supported in all calculation functions:

    • Single-tuned

    • High-pass Second order
    • High-pass Third order
    • High-pass C-type

    • Double-tuned type 1
    • Double-tuned type 2
    • Double-tuned type 3
    • Double-tuned type 4

For all filter types it is possible to enter parameter data either as design or layout parameters.
Each reactor is modelled as an inductance in series with a resistance.

In load flow calculations and RMS simulations, the harmonic filter is represented with its impedance
at nominal frequency. In harmonics calculations it is possible to specify frequency dependency
of the filter parameters.

The single-tuned, second-order and C-type high-pass topologies are also available in the Shunt/Filter
element ElmShnt.

All the internal p.u. voltages and fluxes available as result variables (such as p.u. voltage/flux
of an inductor or p.u. voltage of a capacitor) are based on the busbar nominal voltage Ubus,nom ,
and not on the filter element rated voltage. All internal p.u. currents available as result variables
(such as p.u. current through an inductor or resistor) are based on the following base current:

                                                    1M V A
                                       Ibase = √
                                                   3 · Ubus,nom

In case of single phase filters (technology: 1PH PH-N and 1PH PH-E) the base of p.u. voltages
is the corresponding line-ground voltage of the busbar (for system type AC/BI: Ubus,nom /2).

### 1.1 Technology

The connection technologies shown in Figures 1.1, 1.2 and 1.3 are available for all the filter
types. For the 3PH-’YN’, 2PH-’YN’ and 1PH-’PH-N’ technology, the neutral conductor can be
connected either to the neutral of the terminal where the filter is connected or to a separate
terminal. For the 3PH-’YN’ and 2PH-’YN’ technology it is possible to configure the star point
as ’connected’, i.e. grounded through an internal grounding impedance with resistance Re and
reactance Xe, or if the star point is ’disconnected’, i.e isolated star point. Filters with 2PH-’Y’ or
1PH PH-PH technology should not be connected to neutral.

The p.u. voltages across inductors, capacitors and parallel resistors available as result variables
are referred to the base voltages specified in Table 1.1 depending on the filter technology. These
base voltages always refer to the connected terminal and not to the filter rated voltage.
<!-- p.6 -->

                         Table 1.1: Base voltages according to filter technology

                          Technology                Base voltage
                            3PH-’D’      Terminal Line-Line nominal voltage
                            3PH-’Y’     Terminal Line-ground nominal voltage
                           3PH-’YN’     Terminal Line-ground nominal voltage
                            2PH-’Y’     Terminal Line-ground nominal voltage
                           2PH-’YN’     Terminal Line-ground nominal voltage
                          1PH PH-PH      Terminal Line-Line nominal voltage
                           1PH PH-N     Terminal Line-ground nominal voltage
                           1PH PH-E     Terminal Line-ground nominal voltage

                                Figure 1.1: 3PH connection technology
<!-- p.7 -->

                              Figure 1.2: 2PH connection technology
<!-- p.8 -->

                              Figure 1.3: 1PH connection technology
<!-- p.9 -->

### 1.2 Single-tuned Filter

#### Common Relations

The basic configuration of the single-tuned filter is shown in Figure 1.4.
                                                                                             C1              Rp1
                                                                                                                    C1
                                                                            C
                                                    R                                        C2
                                                                        L                     L                         L
                                                    L                                                        Rp2
                                                                                        Rp
                                                                     Rs                       Rs                       Rs
                                                    C

                                       Figure 1.4: Single-tuned filter

Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
Mvar), resonance frequency (in Hz) or tuning order, quality factor.

                                                                               C1
                                      C1 L (in mH), capacitance C (in µF) and resistance
Layout parameters are entered as inductance
R (in Ω).
                                                    L1                                                  L1

1.2.1    Common Relations                          Rs1                                                 Rs1

Resonance Frequency fres                                                        Rp1
                                          L2                                                      L2               C2
The filter resonance frequency is calculated as:
                                        Rs2                 Rp2 C2                                Rs2            Rp2
                                                        1
                              fres =          √                                 in Hz
                                       2·π·       L · 10−3 · C · 10−6

L: Inductance in mH
C: Capacitance in µF

Relation between Inductance L, Resonance Frequency fres and Capacitance C

The inductance L can be calculated according to following equation:

                                                   103
                                L=                                          in mH
                                       (2 · π · fres )2 · C · 10−6

C: Capacitance in µF
fres : Resonance Frequency in Hz

Relation between Resonance Frequency and Tuning Order

                                                    fres
                                         nres =
                                                    fnom
<!-- p.10 -->

fnom : Nominal frequency in Hz
fres : Resonance frequency in Hz
nres : Tuning order

Quality Factor (QF ) Definition

                                            2 · π · fres · L · 10−3
                                     QF =
                                                       R

Rated Capacitive Power Qcap

Define the susceptance Bcap in S as:

                                    Bcap = 2 · π · fnom · C · 10−6

where C is in µF.

Depending on the technology, the rated voltage (Ur ) and the phase system of the terminal, the
rated capacitive power in Mvar can be calculated as:

3PH-’D’
                                         Qcap = 3 · Bcap · Ur2

3PH-’Y’ or 3PH-’YN’
                                          Qcap = Bcap · Ur2

2PH-’Y’
                                                 1
                                        Qcap =     · Bcap · Ur2
                                                 2

2PH-’YN’ with AC system type
                                                     √     2
                              Qcap = 2 · Bcap · (Ur / 3)2 = · Bcap · Ur2
                                                           3

2PH-’YN’ with AC/BI system type

                                                             1
                              Qcap = 2 · Bcap · (Ur /2)2 =     · Bcap · Ur2
                                                             2

1PH PH-PH
                                          Qcap = Bcap · Ur2

1PH PH-N or 1PH PH-E with AC system type
                                                  √     1
                               Qcap = Bcap · (Ur / 3)2 = · Bcap · Ur2
                                                        3

1PH PH-N or 1PH PH-E with AC/BI system type

                                                           1
                                Qcap = Bcap · (Ur /2)2 =     · Bcap · Ur2
<!-- p.11 -->

where

Ur : ‘Rated line-line voltage’ in kV (Ur = uf ltnom)
Qcap : ‘Rated capacitive reactive power’ in Mvar

Rated Reactive Power Qtot

The relation between rated reactive power and rated capacitive power is:

                                          n2res                             2
                                                                                   
                                                                           fres
                   Qtot = Qcap ·                       = Qcap ·                           in Mvar
                                       n2res − 1                       2 − f2
                                                                      fres      nom

Qtot : ‘Rated reactive power’ in Mvar
fnom : Nominal frequency in Hz
fres : Resonance frequency in Hz
nres : Tuning order
<!-- p.12 -->

### 1.3 High-pass Second order Filter

The basic configuration of the High-pass Second order filter is shown in Figure 1.5.
                                                                         C1             Rp1
                                                                                              C1        Rp1         C1
                                                     C
                               R                                        C2                                           L1
                                                L                             L                L         C2
                               L                                                        Rp2                         Rs
                                                                 Rp
                                               Rs                             Rs              Rs        Rp2
                               C                                                                               L2

                                   Figure 1.5: High-pass Second order filter                                  Rs2
The filter impedance is predominantly resistive at high frequencies and approaches Rp as the
frequency increases.
                              C1                                                   C1
Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
                         L1 (in Hz) or tuning order, quality factor. L1
Mvar), resonance frequency

Layout parameters are entered as inductance L (in mH), capacitance C (in µF) and resistances
Rs and Rp (in Ω).      Rs1                                      Rs1

The resistance Rs, in series with the inductor,Rp1
                                                can be entered in the layout parameter frame in
Ω independently of L2                                            L2 Rs is equalC2to zero.
                   the input option. By default, the series resistance

The parallel resistance Rp is not considered
                                        C2 if it is defined as equal  to zero (Rp = 0). The branch
is then consideredRs2
                    open, i.e. theRp2
                                   corresponding conductance Gp
                                                                                  Rp2(Gp = 0).
                                                                 Rs2is equal to zero

All common relations, with the exception of the quality factor, are similar/equal to those used by
the Single-tuned filter, see section 1.2.1.

Differently from the Single-tuned filter, for the high-pass filters the quality factor is defined ac-
cording to the literature [1] as:

                                                              Rp
                                          QF =
                                                    2 · π · fres · L · 10−3
<!-- p.13 -->

### 1.4 High-pass Third order Filter

                 The basic configuration of the High-pass Third order filter is shown in Figure 1.6.

                                    C1                Rp1
                                                             C1                 Rp1               C1                     C1
                 C
 R                                 C2                                                              L1                     L1
             L                         L                       L                   C2                                                Rp1
 L                                                    Rp2                                         Rs1                    Rs1
                             Rp
            Rs                        Rs                      Rs                 Rp2
 C                                                                                           L2                     L2
                                                                                                              C2                     C2
                                                    Figure 1.6: High-pass Third order Rs2
                                                                                      filter            Rp2        Rs2         Rp2
                 The filter impedance is predominantly resistive at high frequencies and approaches Rp2 as the
                 frequency increases. This filter has lower power losses than the High-pass Second order filter
C1                                     C1 because of the high impedance due to capacitor C2 in series with
                 at fundamental frequency
                 Rp2 [1].
 L1                                            L1
                 Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
                 Mvar), resonance frequency
                                        Rs1 (in Hz) or tuning order, quality factor. In this case, layout parame-
Rs1
                 ters are calculated assuming C1 and C2 to be equal.
                     Rp1
                 Layout parameters are entered as inductance
                                                   C2        L (in mH), capacitances C1 and C2 (in µF) and
                 resistances Rs, Rp1L2
                                     and Rp2 (in Ω).

      Rp2 C2 The resistances RsRs2
                                and Rp1 can Rp2
                                            be entered in the layout parameter frame in Ω independently
                 of the input option. By default, the series resistance Rs is equal to zero. The parallel resistance
                 Rp1 is not considered if it is defined as equal to zero (Rp1 = 0). The branch is then considered
                 open, i.e. the corresponding conductance Gp1 is equal to zero (Gp1 = 0).

                 All common relations are similar/equal to those used by the Single-tuned filter, see section 1.2.1.

                 The quality factor is defined as:

                                                                             Rp
                                                          QF =
                                                                   2 · π · fres · L · 10−3
<!-- p.14 -->

### 1.5 High-pass C-type Filter

  The basic configuration of the High-pass C-type filter is shown in Figure 1.7.

                                           C1                 Rp1
                                                                          C1     Rp1             C1
                                C
        R                                  C2                                                      L1
                          L                   L                            L        C2
        L                                                      Rp2                               Rs1
                                      Rp
                         Rs                   Rs                          Rs       Rp2
        C                                                                                   L2
                                                                                                              C2
                                    Figure 1.7: High-pass C-type filter                    Rs2          Rp2        R
  The arm C2-L is tuned at fundamental frequency, bypassing the resistor Rp2 and thus reducing
  losses at fundamental frequency as compared to a High-pass Second order filter [1].
      C1                                            C1
  Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
  Mvar),                                       L1 quality factor.
      L1resonance frequency (in Hz) or tuning order,
  Layout parameters are entered as inductance L (in mH), capacitance C (in µF) and resistances
  Rs, Rs1
      Rp1 and Rp2 (in Ω).
                                             Rs1

   The resistances Rs and Rp1Rp1 can be entered in the layout parameter frame in Ω independently
                                                L2
 L2of the input option. By default, the series resistance        C2 to zero.
                                                          Rs is equal

  The parallel resistances  Rp1 and Rp2 are not considered if defined as equal to zero (e.g. Rp1 =
Rs2          Rp2 is C2
  0). The branch
                                            Rs2            Rp2
                      then considered open, i.e. the corresponding conductance is equal to zero
  (e.g. Gp1 = 0).

  All common relations are similar/equal to those used by the Single-tuned filter, see section 1.2.1.

  The quality factor is defined as:

                                                          Rp
                                       QF =
                                                2 · π · fres · L · 10−3
<!-- p.15 -->

### 1.6 Double-tuned filter

Four double-tuned filter topologies are available in PowerFactory. Filter parameters can be
specified as layout or design parameters. The next section describes the relationship between
layout and design parameters for a double-tuned filter.

#### 1.6.1 Double-tuned filter parameters

Given the design parameters, the layout parameters L1, L2, C1 and C2 of the double-tuned filter
are calculated according to [1]. Since near the resonance frequencies the double-tuned filter
is practically equivalent to two single-tuned filters in parallel, the double-tuned filter parameters
can be calculated if the single-tuned filters parameters are known.

The L and C parameters of each single-tuned filter (of ”R-L-C” type) can be determined assum-
ing that the two single-tuned filters share equally the rated reactive power of the double-tuned
filter and that each single-tuned filter is tuned to one of the two resonance frequencies of the
double-tuned filter. If subscripts a and b refer to the two single-tuned filters, the double-tuned
filter parameters are calculated given the single-tuned filter parameters as:

                                              C1 = Ca + Cb

                                        Ca · Cb · (Ca + Cb ) · (La + Lb )2
                                 C2 =
                                              (La · Ca − Lb · Cb )2

                                                     La · Lb
                                              L1 =
                                                     La + Lb

                                              (La · Ca − Lb · Cb )2
                                      L2 =
                                             (Ca + Cb )2 · (La + Lb )

The resistances Rp1 and Rp2 are then calculated, given the inductances L1 and L2, the mean
geometric frequency fmean and the quality factors QF 1 and QF 2.

If instead layout parameters are specified for the double-tuned filter, the design parameters are
calculated under the assumption that the filter is lossless. The two resonance frequencies of the
filter are calculated by solving the equation (obtained by equating the total frequency-dependent
filter impedance to zero):

                  ω 4 · (L1 · L2 · C1 · C2) − ω 2 · (L2 · C1 + L1 · C1 + L2 · C2) + 1 = 0

The nominal reactive power Qtot of the filter is calculated as:

                                                         Ur2
                                                Qtot =
                                                         |Z|

where

                                                1                      L2/C2
                      Z = j · (ωnom · L1 −               )+
                                             ωnom · C1        j · (ωnom · L2 − ωnom1 ·C2 )
<!-- p.16 -->

#### 1.6.2 Double-tuned type 1 Filter

                     The basic configuration of the Double-tuned type 1 filter is shown in Figure 1.8.
     C1                  Rp1
                                  C1               Rp1           C1                                 C1
     C2                                                             L1                               L1
      L                             L               C2                                                          Rp1
                         Rp2                                     Rs1                                Rs1
Rp
      Rs                           Rs              Rp2
                                                            L2                                 L2
                                                                                         C2                     C2
                                                           Rs2                Rp2             Rs2         Rp2

            C1                                       Figure 1.8: Double-tuned type 1 filter
                L1
                   Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
                   Mvar), filter resonance frequencies (in Hz) or tuning orders, quality factor for parallel branch
               Rs1 L2-Rp2 at mean geometric frequency.

                     Layout parameters are entered as inductances L1 and L2 (in mH), capacitances C1 and C2 (in
          L2                 C2
                     µF) and resistances Rp2, Rs1 and Rs2 (in Ω).

                     The series resistances Rs1 and Rs2 can be entered in the layout parameter frame in Ω in-
          Rs2              Rp2 of the input option. By default, the series resistances Rs1 and Rs2 are equal to
                     dependently
                     zero.

                     The parallel resistance Rp2 is not considered if it is defined as equal to zero (Rp2 = 0). The
                     branch is then considered open, i.e. the corresponding conductance is equal to zero (Gp2 = 0).

                     The quality factor is defined according to the following equations:

                                                                         p
                                                            fmean =          fres1 · fres2

                                                                            Rp2
                                                           QF 2 =
                                                                    2 · π · fmean · L2

                     The layout parameters are calculated given the design parameters according to section 1.6.1.
<!-- p.17 -->

#### 1.6.3 Double-tuned type 2 Filter

              The basic configuration of the Double-tuned type 2 filter is shown in Figure 1.9.
p1
      C1      Rp1              C1                              C1
                                 L1                              L1
          L       C2                                                           Rp1
p2                              Rs1                            Rs1
       Rs     Rp2
                          L2                              L2
                                                   C2                            C2
                        Rs2                 Rp2          Rs2            Rp2

                                                  Figure 1.9: Double-tuned fype 2 filter

              Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
              Mvar), filter resonance frequencies (in Hz) or tuning orders, quality factors for parallel branch
              L1-Rp1 and for parallel branch L2-Rp2 at mean geometric frequency.

              Layout parameters are entered as inductances L1 and L2 (in mH), capacitances C1 and C2 (in
     C2
              µF) and resistances Rp1, Rp2, Rs1 and Rs2 (in Ω).

 Rp2          The series resistances Rs1 and Rs2 can be entered in the layout parameter frame in Ω in-
              dependently of the input option. By default, the series resistances Rs1 and Rs2 are equal to
              zero.

              The parallel resistances Rp1 and Rp2 are not considered if defined as equal to zero (Rp1 =
              0 or Rp2 = 0). The corresponding branch is then considered open, i.e. the corresponding
              conductances are equal to zero (Gp1 = 0 or Gp2 = 0).

              The quality factors are defined according to the following equations:

                                                                    p
                                                         fmean =     fres1 · fres2

                                                                         Rp1
                                                        QF 1 =
                                                                 2 · π · fmean · L1

                                                                         Rp2
                                                        QF 2 =
                                                                 2 · π · fmean · L2

              The layout parameters are calculated given the design parameters according to section 1.6.1.
<!-- p.18 -->
                                                                             C1              Rp1
                                                                                                    C1       Rp1
                                                              C
                                          R                                  C2
                                                         L                    L                         L     C2
1   General Description                                                                      Rp2
                                          L
                                                                        Rp
                                                         Rs                   Rs                     Rs      Rp2

#### 1.6.4 Double-tuned type 3 Filter

                                          C                                                                         L2

The basic configuration of the Double-tuned type 3 filter is shown in Figure 1.10.                                 Rs2

                                         C1                                         C1
                                          L1                                            L1

                                         Rs1                                           Rs1

                                                                  Rp1
                                    L2                                            L2               C2

                                   Rs2           Rp2 C2                           Rs2          Rp2

                              Figure 1.10: Double-tuned type 3 filter

Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
Mvar), filter resonance frequencies (in Hz) or tuning orders, quality factor for parallel branch
L2-Rp2 at mean geometric frequency, resistance Rp1 in Ω.

Layout parameters are entered as inductances L1 and L2 (in mH), capacitances C1 and C2 (in
µF) and resistances Rp1, Rp2, Rs1 and Rs2 (in Ω).

The series resistances Rs1 and Rs2 can be entered in the layout parameter frame in Ω in-
dependently of the input option. By default, the series resistances Rs1 and Rs2 are equal to
zero.

The parallel resistances Rp1 and Rp2 are not considered if defined as equal to zero (Rp1 =
0 or Rp2 = 0). The corresponding branch is then considered open, i.e. the corresponding
conductances are equal to zero (Gp1 = 0 or Gp2 = 0).

The quality factor for the parallel branch L2-Rp2 is defined according to the following equations:

                                                 p
                                      fmean =     fres1 · fres2

                                                       Rp2
                                      QF 2 =
                                               2 · π · fmean · L2

The layout parameters are calculated given the design parameters according to section 1.6.1.
<!-- p.19 -->
                                                C1                  Rp1
                                                                            C1      Rp1        C1                     C1
                               C
         R                                     C2                                               L1                     L
                          L                       L                             L    C2
      1 LGeneral Description                                         Rp2                       Rs1                    Rs
                                          Rp
                          Rs                      Rs                          Rs    Rp2
         C                                                                                L2                     L2

#### 1.6.5 Double-tuned type 4 Filter

                                                                                                           C2
                                                                                                     Rp2
      The basic configuration of the Double-tuned type 4 filter is shown in Figure 1.11.Rs2                     Rs2

       C1                                              C1
         L1                                                L1

        Rs1                                                Rs1

                                    Rp1
 L2                                                   L2                   C2

Rs2              Rp2 C2                              Rs2                Rp2

                                          Figure 1.11: Double-tuned type 4 filter

      Design filter parameters are entered as rated reactive power Qtot at nominal frequency (in
      Mvar), filter resonance frequencies (in Hz) or tuning orders, quality factor for parallel branch
      L2-Rp2 at mean geometric frequency.

      Layout parameters are entered as inductances L1 and L2 (in mH), capacitances C1 and C2 (in
      µF) and resistances Rp2, Rs1 and Rs2 (in Ω).

      The series resistances Rs1 and Rs2 can be entered in the layout parameter frame in Ω in-
      dependently of the input option. By default, the series resistances Rs1 and Rs2 are equal to
      zero.

      The quality factor for the parallel branch L2-Rp2 is defined according to the following equations:

                                                                 p
                                                  fmean =         fres1 · fres2

                                                                    Rp2
                                                 QF 2 =
                                                            2 · π · fmean · L2

      The layout parameters are calculated given the design parameters according to section 1.6.1.
<!-- p.20 -->

## 2 Load Flow Analysis

### 2.1 Calculation Quantities

The following calculation quantities are available. The indexes ”1” or ”2” should be added to get
the corresponding quantities for components C1, C2, L1, L2, Rp1 and Rp2: For example, U c
is the voltage across capacitor C for a Single-tuned or High-pass Second order filter, while U c1
and U c2 are the corresponding voltages over the capacitors C1 and C2 for a Double-tuned filter.
In the same way, U rlph is the voltage (phase value) across inductor L for a Single-tuned or
High-pass Second order filter, while U rl1ph and U rl2ph are the corresponding voltages across
the inductors L1 and L2 for a Double-tuned filter. Note: only for the High-pass Third order and
C-type filter the variable U c represents the sum voltage over cacacitors C1 and C2.

#### 2.1.1 Detailed Quantities

The p.u. voltage of the detailed quantities are based either on

     • Uph−ph , nominal line-line voltage of the connected busbar

     • Uph−e , nominal line-ground voltage of the connected busbar

Balanced load flow

                              Table 2.1: Detailed quantities for balanced load flow

    Quantity     Unit     Description                          Comment
      uc         p.u.     Voltage across Capacitor             Only for High-pass Third order and C-type,
                                                               total voltage over capacitor C1 and C2.
                                                               Based on Uph−ph for D-connections
                                                               or Uph−e for Y /Y N -connections
      Uc          kV      Voltage across Capacitor             Only for High-pass Third order and C-type,
                                                               total voltage over capacitor C1 and C2
      IL          A       Current through Inductor L
      IC          A       Current through Capacitor C
     IRp          A       Current through Rp
     P Rp        kW       Losses in Rp
     PL          kW       Losses in Inductor (Rs)
      url        p.u.     Voltage across Inductor (Rs-L)       based on Uph−ph for D-connections
                                                               or Uph−e for Y /Y N -connections
      U rl        kV      Voltage across Inductor (Rs-L)
<!-- p.21 -->

Unbalance load flow

                         Table 2.2: Detailed quantities for unbalanced load flow

    Quantity     Unit     Description                                   Comment
     ucph        p.u.     Voltage across Capacitor (Phase Value)        Only for High-pass Third order and C-type,
                                                                        total voltage over capacitor C1 and C2.
                                                                        Based on Uph−ph for D-connections
                                                                        or Uph−e for Y /Y N -connections
     U cph        kV      Voltage across Capacitor (Phase Value)        Only for High-pass Third order and C-type,
                                                                        total voltage over capacitor C1 and C2
      ILph        A       Current through Inductor L (Phase Value)
     ICph         A       Current through Capacitor C (Phase Value)
     IRpph        A       Current through Rp (Phase Value)
     urlph       p.u.     Voltage across Inductor (Phase Value)         based on Uph−ph for D-connections
                                                                        or Uph−e for Y /Y N -connections
     U rlph      kV       Voltage across Inductor (Phase Value)
       uc        p.u.     Voltage across Capacitor (max abc)            Max. of all phase, ucph
                                                                        Only for High-pass Third order and C-type,
                                                                        total voltage over capacitor C1 and C2
      Uc          kV      Voltage across Capacitor (max abc)            Max. of all phase, U cph
                                                                        Only for High-pass Third order and C-type,
                                                                        total voltage over capacitor C1 and C2
      IL          A       Current through Inductor (max abc)            Max. of all phase, ILph
      IC          A       Current through Capacitor (max abc)           Max. of all phase, ICph
     IRp          A       Current through Rp (max abc)                  Max. of all phase, IRpph
      url        p.u.     Voltage across Inductor (max abc)             Max. of all phase, url
     U rl        kV       Voltage across Inductor (max abc)             Max. of all phase, U rl
     P Rp        kW       Losses in Rp
     PL          kW       Losses in Inductor (Rs)

#### 2.1.2 Losses

The active power flow of a filter, due to its resistances, is equal to the P loss.

                                      Table 2.3: Losses Quantities

                Quantity      Unit         Description                    Value
                  P loss      MW           Losses (total)                  =P
                  Qloss       Mvar    Reactive-Losses (total)              =0
                P lossld      MW           Losses (load)           = P loss − P lossnld
                Qlossld       Mvar    Reactive-Losses (load)       = Qloss − Qlossnld
                P lossnld     MW         Losses (no load)                  =0
                Qlossnld      Mvar   Reactive-Losses (no load)             =0
<!-- p.22 -->

## 3 Harmonics/Power Quality

### 3.1 Parameter Frequency Depencency

Frequency-dependent characteristics may be defined for the parameters as listed in the follow-
ing subsections.

Note: For absolute characteristics, the values defined in the element (not in the characteristic)
will be used at the fundamental frequency.

#### 3.1.1 Single-tuned Filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): R (rsrea), L (lrea) and C (ccap).

#### 3.1.2 High-pass Second order Filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rsrea), L (lrea), C (ccap) and Rp (rpara).

#### 3.1.3 High-pass Third order Filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rsrea), L (lrea), C1 (c1), C2 (c2), Rp1 (rp1) and Rp2
(rp2).

#### 3.1.4 High-pass C-type Filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs (rsrea), L (lrea), C1 (c1), C2 (c2), Rp1 (rp1) and Rp2
(rp2).

#### 3.1.5 Double-tuned type 1 filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs1 (rs1), L1 (l1), C1 (c1), Rs2 (rs2), L2 (l2), C2 (c2)
and Rp2 (rp2).

#### 3.1.6 Double-tuned type 2 filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs1 (rs1), L1 (l1), Rp1 (rp1), C1 (c1), Rs2 (rs2), L2 (l2),
C2 (c2) and Rp2 (rp2).
<!-- p.23 -->

#### 3.1.7 Double-tuned type 3 filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs1 (rs1), L1 (l1), C1 (c1), Rs2 (rs2), L2 (l2) C2 (c2),
Rp2 (rp2) and Rp1 (rp1).

#### 3.1.8 Double-tuned type 4 filter

Frequency-dependent parameters may optionally be defined for the following parameters (pa-
rameter names follow in parentheses): Rs1 (rs1), L1 (l1), C1 (c1), Rs2 (rs2), L2 (l2) C2 (c2) and
Rp2 (rp2).

### 3.2 Result Variables

Different quantities relevant to harmonics calculations are available for each inductor, capaci-
tor and parallel resistor as result variables. As an example, for inductor L the following result
variables are defined:

    • url (p.u.), Voltage across Inductor L (value at the output frequency)
    • ufn rl (p.u.), Fundamental Frequency Voltage across Inductor L (Rs-L)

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
<!-- p.24 -->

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
                                        U ha rl =           U rlk
                                                      k=2
                                 U t rl = U f n rl + U hrms rl

                                                v
                                                u          n
                                                           X
                                                                 ILk 2
                                                u
                                      Ihrms L = t
                                                           k=2
                                      q
                              Irms L = If n L2 + Ihrms L2

                                                    n
                                                    X
                                        Ph L =            P Lk
                                                    k=2
                                   Pt L = Pfn L + Ph L

where n is the total number of harmonics which are being considered and the subscript k refers
to the kth harmonic.
<!-- p.25 -->

## 4 References

[1] J. Arrillaga, N.R. Watson Power System Harmonics, Wiley, 2003.
