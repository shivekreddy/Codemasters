# PowerFactory 2025 Technical Reference: Common Result Variables for Terminals and Elements

Source: `TechRef_CommonResultVariables_ShortCircuit.pdf`, DIgSILENT PowerFactory 2025, 55 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Derived Short-Circuit Currents (p.5)
  - 1.2 Multiple Short-Circuit Locations (p.5)
  - 1.3 Symmetrical Component Transformation (p.5)
- 2 VDE/IEC Short-Circuit (p.6)
  - 2.1 Balanced Representation (p.6)
    - 2.1.1 Result Variables for Terminals (p.6)
    - 2.1.2 Result Variables for Elements (p.15)
  - 2.2 Unbalanced Representation (p.24)
    - 2.2.1 Result Variables for Terminals (p.24)
    - 2.2.2 Result Variables for Elements (p.24)
- 3 Complete Short-Circuit (p.25)
  - 3.1 Balanced Representation (p.25)
    - 3.1.1 Result Variables for Terminals (p.25)
    - 3.1.2 Result Variables for Elements (p.33)
- 4 ANSI Short-Circuit (p.41)
  - 4.1 Balanced Representation (p.41)
    - 4.1.1 Result Variables for Terminals (p.41)
    - 4.1.2 Result variables for Elements (p.45)
  - 4.2 Unbalanced Representation (p.45)
- 5 DC Short-Circuit (p.47)
  - 5.1 IEC 61660 (p.47)
    - 5.1.1 Result Variables for Terminals (p.47)
    - 5.1.2 Result Variables for Branches (p.48)
  - 5.2 ANSI/IEEE 946 (p.51)
    - 5.2.1 Result Variables for Terminals (p.51)
    - 5.2.2 Result Variables for Branches (p.52)
- 6 References (p.55)

---
<!-- p.5 -->

## 1 General Description

This document describes common variables available for terminals, single- and multiple-port
elements following a short-circuit calculation. As a general rule, variable names starting with
a capital letter express physical quantities and variable names starting with a lower case letter
express per unit values.

### 1.1 Derived Short-Circuit Currents

Most of the derived short-circuit currents, such as the peak short-circuit current or the breaking
current, depend on R/X ratios, either explicitly or implicitly. The calculated R/X ratios are only
valid for the short-circuit location due to limitations of the used methodology. Therefore the
derived currents, and specifically the branch contributions, can only be calculated for branches
directly connected to the short-circuit location.

### 1.2 Multiple Short-Circuit Locations

Most of the short-circuit calculation methods offer the possibility to process multiple short-circuit
location simultaneously. In these cases, the Result Variables for Terminals described below are
calculated only for the selected short-circuit locations. The Result Variables for Elements are
calculated for the side connected to a short-circuit location. For example, if both ends of a line
are connected to short-circuit locations, the result at each end will reflect the contribution for a
short-circuit at that end.

### 1.3 Symmetrical Component Transformation

Currents, voltages and impedances are commonly provided as phase quantities and as sym-
metrical components.

Sequence currents or voltages, such as those shown in Table 4.8, are calculated using the
following transformation:
                                     I012 = T012 · I                                   (1)
where I is the vector of phase currents and T012 is defined as:
                                                                      
                                1 + 0j     1 + 0j √           1 + 0j √
                           1
                  T012 = ·  1 + 0j −0.5 + 0.5 · √3j −0.5 − 0.5 · √3j 
                           3
                                1 + 0j −0.5 − 0.5 · 3j −0.5 + 0.5 · 3j

Sequence impedances, such as those shown in Table 4.9, are calculated using the following
transformation:
                             Z012 = T012 · ZABC · TABC                                 (2)
where T012 is as defined above, ZABC is the phase impedance matrix and TABC is:
                                                                      
                              1 + 0j      1 + 0j √       1 + 0j √
                   TABC =  1 + 0j −0.5 − 0.5 · √3j −0.5 + 0.5 · √3j 
                              1 + 0j −0.5 + 0.5 · 3j −0.5 − 0.5 · 3j
<!-- p.6 -->

## 2 VDE/IEC Short-Circuit

Short-circuit calculations according to IEC60909 ([9, 10]) differentiate between near-to-generator
and far-from-generator faults in their equations. A short-circuit is considered as near-to-generator
if any synchronous machine contributes more than twice its nominal current to a fault, or asyn-
chronous motors contribute more than 5% of the short-circuit current.

In addition, differentiation is made between short-circuits in meshed networks and single- or
multiple single-fed short-circuits. A meshed network is assumed if any contributing branch is
connected to at least two machines or if there are parallel impedances.

The two conditions explained above are evaluated separately for each short-circuit location.
There are no variables available that explicitly show the result of the evaluation itself.

### 2.1 Balanced Representation

#### 2.1.1 Result Variables for Terminals

2.1.1.1      Short-Circuit Current and Derived Values

             Table 2.1: Variables for short-circuit current and derived values at terminals

      Name            Unit      Description
      Ikss            kA        Initial Short-Circuit Current
      I               kA        Short-Circuit Current
      phii            deg       Phase Current, Angle
      Skss            MVA       Initial Short-Circuit Power
      ip              kA        Peak Short-Circuit Current
      Ib              kA        Short-Circuit Breaking Current
      Sb              MVA       Short-Circuit Breaking Power
      Ik              kA        Steady-State Short-Circuit Current
      Ith             kA        Thermal equivalent Short-Circuit Current
      idc             kA        Decaying Component
      Iasy            kA        Asymmetrical Breaking Current

                                                       ′′
The calculated initial short-circuit current, Ik , is available as:
                                                  ′′        ′′
                                                I k = Ik · ej·φk                                (3)

where:

 ′′
Ik is the magnitude of the initial short-circuit current in kA (m:Ikss or m:I)
φk is the phase angle of the initial short-circuit current in deg (m:phii)
<!-- p.7 -->

                                       ′′
The initial short-circuit power, Sk , is a fictitious value to facilitate comparison of short-circuit
strengths across different voltage levels and is calculated as follows:
                                           ′′    √     ′′
                                         Sk = 3 · Ik · UN                                         (4)

where:

      ′′
    Sk is the initial short-circuit power in MVA (m:Skss)
      ′′
    Ik is the magnitude of the initial short-circuit current in kA (m:Ikss or m:I)
    UN is the nominal voltage of the terminal in kV (e:uknom)

The peak short-circuit current, ip , is calculated as follows:

      • (multiple) single-fed                                  X
                                                        ip =        ip,j                           (5)

      • meshed network                             √           ′′       √       ′′
                                            ip =       2 · κ · Irot +       2 · Icdp               (6)

where:

ip is the peak short-circuit current in kA (m:ip)
ip,j is the peak short-circuit current contribution of the j-th branch in kA (see Section 2.1.2)
κ is a factor depending on the R/X ratio (m:RtoX ) at the short-circuit location
 ′′
Irot is the contribution of rotating machines to the short-circuit current in kA
 ′′
Icdp is the contribution of full size converters to the short-circuit current in kA

Please refer to the corresponding IEC60909 standard for detailed information regarding the cal-
culation of κ. Short-circuit calculations according to IEC60909-2001 and earlier do not support
                                                ′′
full size converters and thus always assume Ik,cdp = 0.
<!-- p.8 -->

The symmetrical breaking current, Ib , is calculated as follows:

                                                near-to-generator                        far-from-generator

                                                          P                                         ′′
          (multiple) single-fed                    Ib =       Ib,j                           Ib = Ik

                                          ′′   P √3·Z j ·I ′′k,j                  ′′                ′′
          meshed network          Ib = I k −          c·UN         · (1 − µj ) · I k,j       Ib = Ik

where:

Ib is the symmetrical breaking current in kA (m:Ib)
Ib,j is the symmetrical breaking current contribution of the j-th branch in kA (see Section 2.1.2)
 ′′
I k is the complex initial short-circuit current in kA
Z j is the complex impedance of the j-th machine contributing to the fault, including correction
      factors, in Ω
 ′′
I k,j is the complex initial short-circuit current contribution of the j-th machine in kA

µ is the factor for the calculation of the breaking current contribution of the j-th machine
UN is the nominal voltage of the terminal in kV (e:uknom)

The equation for short-circuits in meshed networks is simplified for clarity. Please refer to the
corresponding IEC60909 standard for the detailed equation. Short-circuit calculations according
to IEC60909-2001 and earlier only use the reactive part of Z j , whereas later versions use the
full complex impedance.

Similar to the initial short-circuit power, the short-circuit breaking power, Sb , is a fictitious value
to facilitate comparison of short-circuit breaking requirements across different voltage levels and
is calculated as follows:                        √
                                           Sb = 3 · Ib · UN                                           (7)
where:

Sb is the short-circuit breaking power in MVA (m:Sb)

Ib is the short-circuit breaking current in kA (m:Ib)
UN is the nominal voltage of the terminal in kV (e:uknom)
<!-- p.9 -->

According to IEC60909-2016, the steady-state short-circuit current, Ik is calculated as follows:

                                         Max. Short-Circuit Currents   Min. Short-Circuit Currents

                                                      P                             P
                (multiple) single-fed          Ik =       Ik,j               Ik =        Ik,j

                                                                                         ′′
                meshed network                  Ik = Ib,M O                      Ik = Ik

According to IEC60909-2001, the steady-state short-circuit current, Ik is calculated as follows:

                                                near-to-generator      far-from-generator

                                                          P                         ′′
                       (multiple) single-fed       Ik =         Ik,j        Ik = Ik

                                                           ′′                       ′′
                       meshed network              Ik = Ik,M O              Ik = Ik

where:

Ik is the steady-state short-circuit current in kA (m:Ik)
Ik,j is the steady-state short-circuit current contribution of the j-th branch in kA (see Sec-
      tion 2.1.2)
 ′′
Ik is the magnitude of the initial short-circuit current in kA

Ib,M O is the symmetrical breaking current without motors in kA
 ′′
Ik,M O is the magnitude of the initial short-circuit current without motors in kA

When calculating according to IEC60909-2001, the way motors are ignored can be configured
in the short-circuit command. Please refer to the PowerFactory User Manual for additional
information.

The asymmetrical breaking current, Ib,asym , is used to assess circuit-breaker requirements and
is calculated as follows:
                                                q
                                    Ib,asym = Ib2 + i2DC                                     (8)

where:

Ib,asym is the asymmetrical breaking current in kA (m:Iasy)
Ib is the symmetrical breaking current in kA (m:Ib)

iDC is the decaying component of the short-circuit current in kA (m:idc)
<!-- p.10 -->

The decaying component of the short-circuit current, iDC is calculated as follows:
                                   √     ′′
                            iDC = 2 · Irot · e−2·π·fN ·Tb ·R/X DC                                (9)

where:

iDC is the decaying component of the short-circuit current in kA (m:idc)
 ′′
Irot is the magnitude of rotating machine contributions to the initial short-circuit current in kA

fN is the nominal frequency of the network in Hz
Tb is the breaking time in s (c:Tb)
R/X DC is the R/X ratio for the DC component calculation (m:RtoX b)

The breaking time depends on the Used Break Time (iBrkTime) setting in the short-circuit com-
mand. If set to “global”, the Break Time (Ta) entered in the command will be used. For “min. of
local” or “local” the smallest non-zero Break Time (e:Tb) of all breakers (ElmCoup) and fuses
(RelFuse) connected to the short-circuit location will be used.

The thermal equivalent short-circuit current, Ith , is a fictitious current expressing the thermal
strain on equipment and is calculated as follows:
                                              ′′ √
                                      Ith = Ik · m + n                                         (10)

where:

Ith is the thermal equivalent short-circuit current in kA (m:Ith)
m is a factor expressing the heat effect of the DC component with

                                                    m = f (κ, Tk )

n is a factor expressing the heat effect of the AC component with
                                                     ′′
                                                             !
                                                    Ik
                                             n=f        , Tk
                                                    Ik

 ′′
Ik is the magnitude of the initial short-circuit current in kA (m:Ikss)
Ik is the steady-state short-circuit current in kA (m:Ik)
κ is a factor depending on the R/X ratio (m:RtoX ) at the short-circuit location

Tk is the Fault Clearing Time (Ith) (Tk ) from the short-circuit command in s

For a detailed description of the factors, m and n, please refer to the IEC60909.
<!-- p.11 -->

2.1.1.2    Impedances

                             Table 2.2: Variables for impedances at terminals

    Name              Unit       Description
    R                 Ω          Short-Circuit Impedance, Real Part
    X                 Ω          Short-Circuit Impedance, Imaginary Part
    Z                 Ω          Short-Circuit Impedance, Magnitude
    phiz              deg        Short-Circuit Impedance, Angle
    rSbase            p.u.       Short-Circuit Impedance, Real Part
    xSbase            p.u.       Short-Circuit Impedance, Imaginary Part
    zSbase            p.u.       Short-Circuit Impedance, Magnitude
    X1toR1                       X1/R1 ratio (Zk”)
    R1toX1                       R1/X1 ratio (Zk”)
    XtoR                         X/R ratio (peak)
    RtoX                         R/X ratio (peak)
    XtoR b                       X/R ratio (dc)
    RtoX b                       R/X ratio (dc)
    fctof b                      Equivalent Frequency fc/f (dc)
    Tn                ms         Grid Time Constant

The calculated equivalent impedance, Zk , is available as:

                                       Z k = Rk + j · Xk = Zk · ej·φZ                      (11)

where:

Rk is the real part of the equivalent impedance in Ω (m:R)
Xk is the imaginary part of the equivalent impedance in Ω (m:X )
Zk is the magnitude of the equivalent impedance in Ω (m:Z )
φZ is the angle of the equivalent impedance in deg (m:phiz)

The R1/X1 ratio (Zk”) (m:R1toX1) and its inverse (m:X1toR1) are convenience variables ex-
pressing the corresponding ratio of the calculated equivalent impedance Zk .

The impedance is also available in per unit values (m:rSbase, m:xSbase and m:zBase). The
corresponding base impedance, ZB , is calculated as follows:
                                                           2
                                                          UN
                                                  ZB =                                     (12)
                                                         Sbase
where:

Sbase is the Base Apparent Power (Sbase) from the Project Settings in MVA

UN is the nominal voltage of the terminal in kV (e:uknom)

In meshed networks, the R/X ratio (m:RtoX) and its inverse (m:XtoR) are used in the calcu-
lation of the Peak Short-Circuit Current (m:ip). The R/X ratio is calculated based on the short-
circuit command settings, typically using the equivalent frequency method. For more information
please refer to the PowerFactory User Manual or the IEC60909 standard.
<!-- p.12 -->

For (multiple) single-fed short-circuit locations, the R/X ratio at the fault location is not used
and simply shows the R/X ratio of the equivalent impedance.

Similarly, the R/X ratio (dc) (m:RtoX b) and its inverse (m:XtoR b) are used in the calculation
of the Decaying Component (m:idc) of the short-circuit current for meshed networks. They
are not used for (multiple) single-fed short-circuit locations. The Equivalent Frequency fc/f (dc)
(m:fctof b) shows the equivalent frequency ratio used for the decaying component calculation.
For more information please refer to the PowerFactory User Manual or the IEC60909 standard.

Note: Both, R/X (peak) and R/X (dc), ratios are typically calculated with an equivalent frequency
     method and thus may differ from the R1/X1 ratio obtained from the equivalent impedance,
     especially in meshed networks.

The grid time constant, TN , is calculated as follows:
                                                     X    1000
                                             TN =      ·                                     (13)
                                                     R 2 · π · fN
where:

TN is grid time constant in ms (m:Tn)
X
  is peak X/R ratio (m:XtoR)
R
fN is the nominal frequency of the network in Hz

2.1.1.3    Voltages

                              Table 2.3: Variables for voltages at terminals

    Name              Unit      Description
    ur                p.u.      Voltage, Real Part
    ui                p.u.      Voltage, Imaginary Part
    u                 p.u.      Voltage, Magnitude
    upc               p.u.      Voltage, Magnitude
    u1                p.u.      Voltage, Magnitude
    u1pc              %         Voltage, Magnitude
    u1r               p.u.      Voltage, Magnitude
    u1i               p.u.      Voltage, Magnitude
    U                 kV        Line-Ground Voltage, Magnitude
    Ul                kV        Line-Line Voltage, Magnitude
    phiu              deg       Voltage, Angle
    du                %         Voltage Deviation
    urpref            p.u.      Pre-fault Voltage, Real Part
    uipref            p.u.      Pre-fault Voltage, Imaginary Part
    upref             p.u.      Pre-fault Voltage, Magnitude
    uprefpc           %         Pre-fault Voltage, Magnitude
    Upref             kV        Line-Ground Pre-fault Voltage, Magnitude
    Ulpref            kV        Line-Line Pre-fault Voltage, Magnitude
    phiupref          deg       Pre-fault Voltage, Angle
    phiui                       Angle between Voltage and Current
    cfac                        Voltage Factor
<!-- p.13 -->

                                                              ′′
The calculated subtransient short-circuit voltage, u , is available as:
                                         ′′    ′′        ′′        ′′
                                        u = ur + j · ui = u · ej·φu′′                       (14)

where:

    ′′
ur is the real part of the subtransient short-circuit voltage in p.u. (m:ur )
    ′′
ui is the imaginary part of the subtransient short-circuit voltage in p.u. (m:ui)
    ′′
u        is the magnitude of the subtransient short-circuit voltage in p.u. (m:u)
φu′′ is the phase angle of the subtransient short-circuit voltage in deg (m:phiu)

The positive sequence variables m:u1, m:u1pc, m:u1r and m:u1i are made available to to fa-
cilitate comparison between balanced and unbalanced calculations via Comparison of Results.
They are calculated identically to their non positive sequence counterparts.

The angle between voltage and current, φu,i , is calculated as follows:

                                               φu,i = φu′′ − φk                             (15)

where:

φu,i is the angle between voltage and current in deg (m:phiui)
φu′′ is the phase angle of the subtransient short-circuit voltage in deg (m:phiu)
φk is the phase angle of the initial short-circuit current in deg (m:phii)

The pre-fault voltage, up , used for the calculation is available as:

                                        c · UN
                                 up =     √    = up,r + j · up,i = up · ej·φup              (16)
                                            3
where:

up,r is the real part of the pre-fault short-circuit voltage in p.u. (m:urpref )
up,i is the imaginary part of the pre-fault short-circuit voltage in p.u. (m:uipref )
up is the magnitude of the pre-fault short-circuit voltage in p.u. (m:upref )
φup is the phase angle of the short-circuit voltage in deg (m:phiupref )

c is the voltage factor according to the short-command configuration (m:cfac)
UN is the nominal voltage of the terminal in kV (e:uknom)

While the pre-fault voltage is always a purely real number in VDE/IEC short-circuit calculations,
it is shown as complex number for consistency with other short-circuit calculation methods.

Note: The pre-fault voltage is calculated with the voltage factor configured in the short-circuit
     command and does not include the additional voltage from converter driven plants.
<!-- p.14 -->

All voltage variables are also available as denormalised quantities, U and Ul , which are calcu-
lated as follows:
                                                          UN
                                                 U =u· √                                         (17)
                                                            3
                                                 Ul = u · UN                                     (18)

where:

U is the magnitude of the line-ground voltage in kV (m:U, m:Upref )
Ul is the magnitude of the line-line voltage in kV (m:Ul, m:Ulpref )
u is the magnitude of the voltage in p.u. (m:u, m:upref )

UN is the nominal voltage of the terminal in kV (e:uknom)

Similarly, the convenience variables m:upc and m:uprefpc express the magnitude of the corre-
sponding voltage in percent. The variable m:du shows the deviation of the short-circuit voltage
from the nominal voltage in p.u.

2.1.1.4    Loadings

                              Table 2.4: Variables for loadings at terminals

    Name              Unit      Description
    Ithload           %         Loading, Thermal equivalent Current
    Ipload            %         Loading, Peak Short-Circuit Current
    Ithrtk            kA        Rated Short-Time Current (Tk)

Loading variables require rated values. These can be entered in the Busbar Type (TypBar)
assigned to the terminal. If no type is assigned or the the corresponding rated value is zero, the
loadings are assumed to be zero.

The thermal loading m:Ithload is calculated as follows:
                                                r
                                                              2        Tr
                                           Ith,r (Tk ) =     Ith,r ·                             (19)
                                                                       Tk
                                                              Ith
                                            loading =                                            (20)
                                                           Ith,r (Tk )

where:

Ith,r is the rated short-time thermal current in kA (t:Ithlim)
Tr is the rated short-time in s (t:Tkr )
Tk is the Fault Clearing Time (Ith) (Tk) from the short-circuit command in s

Ith,r (Tk ) is the short-time thermal current rated to the fault clearing time in kA (m:Ithrk)
Ith is the calculated thermal equivalent short-circuit current in kA (m:Ith)
<!-- p.15 -->

The peak short-circuit loading m:Ipload is calculated as follows:
                                                              ip
                                                loading =                                   (21)
                                                             Ip,r

where:

Ip,r is the rated peak short-circuit current in kA (t:Iplim)

ip is the calculated peak short-circuit current in kA (m:ip)

#### 2.1.2 Result Variables for Elements

Variables described in this section are available “per Connection”, unless stated otherwise. The
corresponding designation has been omitted for readability.

2.1.2.1    Short-Circuit Current and Derived Values

            Table 2.5: Variables for short-circuit current and derived values at elements

    Name              Unit      Description
    Ikss              kA        Initial Short-Circuit Current
    ikss              p.u.      Initial Short-Circuit Current, Magnitude
    phii              deg       Phase Current, Angle
    Skss              MVA       Initial Short-Circuit Power
    ip                kA        Peak Short-Circuit Current
    Ib                kA        Short-Circuit Breaking Current
    Sb                MVA       Short-Circuit Breaking Power
    Ik                kA        Steady-State Short-Circuit Current
    Ith               kA        Thermal equivalent Short-Circuit Current
    I                 kA        Short-Circuit Current
    maxIkss           kA        Max. Initial Short-Circuit Current
    maxip             kA        Max. Peak Short-Circuit Current
    maxIb             kA        Max. Breaking Current
    maxIth            kA        Max. Thermal equivalent Short-Circuit Current
    i1                p.u.      Positive-Sequence Current, Magnitude
    I1                kA        Positive-Sequence Current, Magnitude
    phii1             deg       Positive-Sequence Current, Angle
    phiui             deg       Angle between Voltage and Current
    phiu1i1           deg       Angle between Voltage and Current in Pos. Sequence System
    cosphiui                    cosphi
<!-- p.16 -->

                                                               ′′
The calculated initial short-circuit contribution, Ik,j , is available as:
                                     ′′      ′′           ′′             ′′             ′′
                                   I k,j = Ik,j · ej·φk,j = ik,j · Ir · ej·φk,j                (22)

where:

 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss or m:I)
    ′′
φk,j is the phase angle of the initial short-circuit contribution in deg (m:phii)
′′
ik,j is the magnitude of the initial short-circuit contribution in p.u. (m:ikss)

Ir is the rated current of the element in kA

                                                          ′′
The initial short-circuit power contribution, Sk , is a fictitious value to facilitate comparison of
short-circuit strengths across different voltage levels and is calculated as follows:
                                         ′′    √     ′′
                                       Sk,j = 3 · Ik,j · UN                                     (23)

where:

    ′′
Sk,j is the initial short-circuit power contribution in MVA (m:Skss)
 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss or m:I)
UN is the nominal voltage in kV (e:uknom of the connected terminal)

The peak short-circuit current contribution, ip,j , is calculated as follows:

         • (multiple) single-fed                   √                          √
                                                                    ′′                 ′′
                                          ip,j =       2 · κj · Ij,rot +          2 · Ij,cdp   (24)

         • meshed network                          √                ′′        √        ′′
                                          ip,j =       2 · κ · Ij,rot +           2 · Ij,cdp   (25)

where:

ip,j is the peak short-circuit current contribution in kA (m:ip)
κj is a factor depending on the R/X ratio of the branch (m:RtoX )

κ is a factor depending on the R/X ratio at the short-circuit location (n:RtoX )
 ′′
Ij,rot is the rotating part of the initial short-circuit contribution in kA
 ′′
Ij,cdp is the full size converter part of the initial short-circuit contribution in kA

Please refer to the corresponding IEC60909 standard for detailed information regarding the cal-
culation of κ. Short-circuit calculations according to IEC60909-2001 and earlier do not support
                                                ′′
full size converters and thus always assume Ik,cdp = 0.

Note: The R/X ratio of the branch considers the complete impedance to the source of the con-
     tribution, not just the directly connected element.
<!-- p.17 -->

The short-circuit breaking current contribution, Ib,j , is calculated as follows:

      • (multiple) single-fed
                                                    Ib,j = Ib,source                              (26)

      • meshed network                                             ′′
                                                                  Ik,j
                                                    Ib,j = Ib ·     ′′                            (27)
                                                                  Ik

where:

Ib,j is the short-circuit breaking current contribution in kA (m:Ib)
Ib,source is the short-circuit breaking current contribution of the source in kA
Ib is the symmetrical breaking current at the short-circuit location in kA (n:Ib)
 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss)
 ′′
Ik is the magnitude of the initial short-circuit current at the short-circuit location in kA (n:Ikss)

Please refer to the corresponding IEC60909 standard or the Technical Reference of the source
element for detailed information regarding the calculation of the breaking current contribution in
(multiple) single-fed scenarios.

Similar to the initial short-circuit power, the short-circuit breaking power contribution, Sb,j , is a
fictitious value to facilitate comparison of short-circuit breaking requirements across different
voltage levels and is calculated as follows:
                                                √
                                         Sb,j = 3 · Ib,j · UN                                    (28)

where:

Sb,j is the short-circuit breaking power contribution in MVA (m:Sb)
Ib,j is the short-circuit breaking current contribution in kA (m:Ib)
UN is the nominal voltage in kV (e:uknom of the connected terminal)

The stead-state short-circuit current contribution, Ik,j , is calculated as follows:

      • (multiple) single-fed
                                                   Ik,j = Ik,source                               (29)

      • meshed network                                             ′′
                                                                  Ik,j
                                                   Ik,j = Ik ·      ′′                            (30)
                                                                  Ik
<!-- p.18 -->

where:

Ik,j is the stead-state short-circuit current contribution in kA (m:Ik )

Ik,source is the steady-state short-circuit current contribution of the source in kA
Ik is the steady-state short-circuit current at the short-circuit location in kA (n:Ik )
 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss)
 ′′
Ik is the magnitude of the initial short-circuit current at the short-circuit location in kA (n:Ikss)

Please refer to the corresponding IEC60909 standard or the Technical Reference of the source
element for detailed information regarding the calculation of the steady-state short-current con-
tribution in (multiple) single-fed scenarios.

The thermal equivalent short-circuit current contribution, Ith,j , is a fictitious current expressing
the thermal strain on equipment and is calculated as follows:

      • (multiple) single-fed
                                                         ′′    p
                                              Ith,j = Ik,j ·       mj + nj                        (31)

      • meshed network                                              ′′
                                                                   Ik,j
                                                  Ith,j = It h ·     ′′                           (32)
                                                                    Ik

where:

Ith,j is the thermal equivalent short-circuit current contribution in kA (m:Ith)
mj is a factor expressing the heat effect of the DC component with

                                                   mj = f (κj , Tk )

nj is a factor expressing the heat effect of the AC component with
                                                     ′′       !
                                                    Ik,j
                                           nj = f        , Tk
                                                    Ik,j

 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss)

Ik,j is the steady-state short-circuit contribution in kA (m:Ik)
κj is a factor depending on the R/X ratio of the branch (m:RtoX )
Tk is the Fault Clearing Time (Ith) (Tk ) from the short-circuit command in s
Ith is the thermal equivalent short-circuit current at the short-circuit location in kA (n:Ith)
 ′′
Ik is the magnitude of the initial short-circuit current at the short-circuit location in kA (n:Ikss)

For a detailed description of the factors, m and n, please refer to the IEC60909.
<!-- p.19 -->

The calculation of the maximum short-circuit currents depends on the Calculate max. Branch
Currents = Busbar Currents (iopt brc) setting in the short-circuit command. If the setting is
enabled, the values are taken directly from the short-circuit location. If the setting is disabled,
               ′′
the value for Ik,max is calculated as follows:
                                       ′′
                                                   ′′     ′′      ′′
                                                                       
                                      Ik,max = max I k − I k,j ; I k,j                        (33)

where:

 ′′
I k is the complex initial short-circuit at the terminal in kA
 ′′
I k,j is the complex initial short-circuit contribution of the branch in kA

                               ′′
The resulting values for Ik,max and the corresponding partial rotating and full size converter
parts are then used with the corresponding equations to calculate the derived values ip,max ,
Ib,max and Ith,max . Where required, the R/X ratio from the short-circuit location is used.

The angle between voltage and current, φui , is calculated as follows:

                                                φui = φu − φi                                 (34)

where:

φui is the angle between voltage and current in deg (m:phiui)

φu is the voltage angle in deg (m:phiu of the connected terminal)
φi is the initial short-current angle in deg (m:phii)

The positive sequence variables m:i1, m:I1, m:phii1, m:phiu1i1 are made available to to facilitate
comparison between balanced and unbalanced calculations via Comparison of Results. They
are calculated identically to their non positive sequence counterparts. The variable m:cosphiui
is a convenience variable, showing the power factor for the calculated angle between voltage
and current.

2.1.2.2    Impedances

                             Table 2.6: Variables for impedances at elements

      Name            Unit      Description
      R               Ω         Fault Impedance, Real Part
      X               Ω         Fault Impedance, Imaginary Part
      Z               Ω         Fault Impedance, Magnitude
      phiz            deg       Fault Impedance, Angle
      rSbase          p.u.      Fault Impedance, Real Part
      xSbase          p.u.      Fault Impedance, Imaginary Part
      zSbase          p.u.      Fault Impedance, Magnitude
      XtoR                      X/R ratio
      RtoX                      R/X ratio
      Zs              Ω         Source Impedance, Magnitude
      phizs           deg       Source Impedance, Angle
      Rs              Ω         Source Impedance, Real Part
      Xs              Ω         Source Impedance, Imaginary Part
<!-- p.20 -->

The fault impedance, Z, is calculated as follows:
                                                                            ′′

                                                               j·φZ    U
                                      Z =R+j·X =Z ·e                  = ′′                   (35)
                                                                        Ik

where:

R is the real part of the fault impedance in Ω (m:R)
X is the imaginary part of the fault impedance in Ω (m:X )
Z is the magnitude of the fault impedance in Ω (m:Z )
φZ is the angle of the fault impedance in deg (m:phiz)
    ′′
U        is the complex subtransient voltage of the connected terminal in kV
 ′′
I k is the complex subtransient current in kA

The convenience variables m:XtoR and m:RtoX show the X/R ratio and R/X ratio of the branch
impedance.

Note: The fault impedance is back-calculated from calculation results. It therefore includes ad-
     ditional influences, such as correction factors, and will not necessarily match input values.

The fault impedance is also available in per unit values (m:rSbase, m:xSbase and m:zBase).
The corresponding base impedance, ZB , is calculated as follows:
                                                           2
                                                          UN
                                                  ZB =                                       (36)
                                                         Sbase
where:

Sbase is the Base Apparent Power (Sbase) from the Project Settings in MVA
UN is the nominal voltage in kV (e:uknom of the connected terminal)

The source impedance, Zs , is calculated as follows:
                                                                                      ′′

                                                              j·φZs
                                                                          Up − U
                                 Z s = Rs + j · Xs = Zs · e           =          ′′          (37)
                                                                             Ik

where:

Rs is the real part of the source impedance in Ω (m:Rs)
Xs is the imaginary part of the source impedance in Ω (m:Xs)
Zs is the magnitude of the source impedance in Ω (m:Zs)
φZs is the angle of the source impedance in deg (m:phizs)
    ′′
U        is the complex subtransient voltage of the connected terminal in kV
 ′′
I k is the complex subtransient current in kA
U p is the complex pre-fault voltage of the connected terminal in kV
<!-- p.21 -->

2.1.2.3         Powers

                                Table 2.7: Variables for powers at elements

         Name            Unit    Description
         P               MW      Active Power
         Q               Mvar    Reactive Power
         i1P             p.u.    Positive-Sequence Active Current
         i1Q             p.u.    Positive-Sequence Reactive Current
         I1P             kA      Positive-Sequence Active Current
         I1Q             kA      Positive-Sequence Reactive Current

The power flows, P and Q, are calculated as follows:
                                                       √        ′′
                                                                    ′′ ∗
                                        P +j·Q=            3 · U · Ik                       (38)

where:

P is active power in MW (m:P)
Q is reactive power in Mvar (m:Q)
    ′′
U is the complex subtransient voltage of the connected terminal in kV
 ′′ ∗
 Ik     is the complex conjugate of the subtransient current in kA

                                             ′′
Note: The initial short-circuit power Sk is a fictitious value and does not express the magnitude
     of the apparent power corresponding to P and Q.

The positive sequence active and reactive currents are calculated as follows:

                                                  φ = ̸ (P + j · Q)
                                            I1,P = i1,p · Ir · cos φ                        (39)
                                            I1,Q = i1,q · Ir · sin φ                        (40)

where:

φ is the angle of the apparent power
I1,P is the positive sequence active current in kA (m:I1P)
I1,Q is the positive sequence reactive current in kA (m:I1Q)

i1,P is the positive sequence active current in p.u. (m:i1P)
i1,Q is the positive sequence reactive current in p.u. (m:i1Q)
Ir is the rated current of the element in kA

Note: Close to the fault location the apparent power will be almost zero. The angle, and by
     extension the positive sequence active and reactive currents, will therefore be undefined.
<!-- p.22 -->

2.1.2.4    Beaker Loadings

                         Table 2.8: Variables for breaker loadings at elements

    Name              Unit      Description
    BrkIpload         %         Breaker Loading (peak)
    BrkIbload         %         Breaker Loading (breaking)
    BrkmaxIb          kA        Max. Breaking Current (breaker time)

Loading variables require rated values. These can be entered in the Switch Type (TypSwitch)
assigned to the breaker associated with the connection side. If no type is assigned or the the
corresponding rated value is zero, the loadings are assumed to be zero.

The peak short-circuit loading m:BrkIpload is calculated as follows:
                                                           ip,max
                                              loading =                                   (41)
                                                             Ip,r

where:

Ip,r is the rated peak short-circuit current in kA (t:Ipnom of the breaker)
ip,max is the calculated maximum peak short-circuit current in kA (m:maxip)

The break short-circuit loading m:BrkIbload is calculated as follows:

                                                           Ib,max
                                              loading =                                   (42)
                                                            Ib,r

where:

Ib,r is the rated breaking current in kA (t:Ibnom of the breaker)
Ib,max is the calculated maximum breaking current in kA (m:BrkmaxIb)

The Max. Breaking Current (breaker time) (m:BrkmaxIb) is identical to the Max. Breaking
Current (m:maxIb).
<!-- p.23 -->

2.1.2.5    Protection Related

                          Table 2.9: Protection related variables at elements

    Name              Unit      Description
    Tfct              s         Fault Clearing Time

The fault clearing time, Tfct is calculated as follows:

                                             Tf ct = Ttrip + Topen                              (43)

where:

Tf ct is the fault clearing time in s (m:Tfct)

Ttrip is the calculated tripping time in s (c:yout of the relay (ElmRelay) or fuse (RelFuse))
Topen is the breaker opening time in s (t:t open of the breaker)

If multiple protection operate the same breaker, the fastest tripping time is used. A value of
9999.999 s indicates that no trip occurred.

Note: The fault clearing time is only calculated if protection devices are considered in the short-
     circuit calculation.
<!-- p.24 -->

### 2.2 Unbalanced Representation

#### 2.2.1 Result Variables for Terminals

For most variables, please refer to the definitions provided in Section 2.1.1.

Short-Circuit Current and Derived Values

           Table 2.10: Variables for short-circuit current and derived values at terminals

    Name              Unit      Description
    IkssA,B,C         kA        Initial Short-Circuit Current
    IA,B,C            kA        Short-Circuit Current
    phiiA,B,C         deg       Phase Current, Angle
    SkssA,B,C         MVA       Initial Short-Circuit Power
    ipA,B,C           kA        Peak Short-Circuit Current
    IbA,B,C           kA        Short-Circuit Breaking Current
    SbA,B,C           MVA       Short-Circuit Breaking Power
    IkA,B,C           kA        Steady-State Short-Circuit Current
    IthA,B,C          kA        Thermal equivalent Short-Circuit Current
    idcA,B,C          kA        Decaying Component
    IasyA,B,C         kA        Asymmetrical Breaking Current

Most phase variables are calculated in a similar manner to those in Table 2.1, however some
minor differences exist. Specifically, the breaking current, Ib , is calculated as follows:
                                                            ′′
                                                    Ib = Ik                                  (44)

and similarly, the steady-state short-circuit current, Ik , is:
                                                            ′′
                                                    Ik = Ik                                  (45)

#### 2.2.2 Result Variables for Elements

For most variables, please refer to the definitions provided in Section 2.1.2.
<!-- p.25 -->

## 3 Complete Short-Circuit

Short-circuit calculation with the complete method is based on the Engineering Recommenda-
tion G74 [1]. It is typically used with load flow superposition.

### 3.1 Balanced Representation

#### 3.1.1 Result Variables for Terminals

3.1.1.1       Short-Circuit Current and Derived Values

               Table 3.1: Variables for short-circuit current and derived values at terminals

         Name           Unit      Description
         Ikss           kA        Initial Short-Circuit Current
         I              kA        Short-Circuit Current
         phii           deg       Phase Current, Angle
         Skss           MVA       Initial Short-Circuit Power
         Iks            kA        Transient Short-Circuit Current
         phiiks         deg       Transient Short-Circuit Current, Angle
         ip             kA        Peak Short-Circuit Current
         Ib             kA        Short-Circuit Breaking Current
         Sb             MVA       Short-Circuit Breaking Power
         ib             kA        Peak Breaking Current
         Ibasym         kA        Asymmetrical Breaking Current
         idc            kA        Decaying Component
         Ith            kA        Thermal equivalent Short-Circuit Current

                                                      ′′
The calculated initial short-circuit current, Ik , is available as:
                                                 ′′        ′′   ′′
                                                I k = Ik · ej·φk                                (46)

where:

 ′′
Ik is the magnitude of the initial short-circuit current in kA (m:Ikss or m:I)
    ′′
φk is the phase angle of the initial short-circuit current in deg (m:phii)

                                       ′′
The initial short-circuit power, Sk , is a fictitious value to facilitate comparison of short-circuit
strengths across different voltage levels and is calculated as follows:
                                           ′′    √     ′′
                                         Sk = 3 · Ik · UN                                       (47)

where:

    ′′
Sk is the initial short-circuit power in MVA (m:Skss)
 ′′
Ik is the magnitude of the initial short-circuit current in kA (m:Ikss or m:I)
UN is the nominal voltage of the terminal in kV (e:uknom)
<!-- p.26 -->

                                                          ′
The calculated transient short-circuit current, Ik , is available as:
                                                    ′         ′     ′
                                                I k = Ik · ej·φk                                 (48)

where:

 ′
Ik is the magnitude of the transient short-circuit current in kA (m:Iks)
    ′
φk is the phase angle of the transient short-circuit current in deg (m:phiiks)

The peak short-circuit current, ip , is calculated as follows:
                                               √              ′′    √       ′′
                                        ip =       2 · κ · Irot +       2 · Icdp                 (49)

where:

ip is the peak short-circuit current in kA (m:ip)
κ is a factor depending on the R/X ratio (m:RtoX ) at the short-circuit location
 ′′
Irot is the magnitude of rotating machine contributions to the initial short-circuit current in kA
 ′′
Icdp is the magnitude of full size converter contributions to the initial short-circuit current in kA

The short-circuit breaking current, Ib , is calculated as follows:
                           ( ′       ′′           ′
                             Ik + (Irot,break − Irot ) · e−25·Tb Tb < 120 ms
                      Ib =    ′                                                                  (50)
                             Ik                                  Tb ≥ 120 ms

where:

Ib is the short-circuit breaking current in kA (m:Ib)
 ′′
Irot,break is the magnitude of rotating machine contributions (excluding DFIGs) to the initial
       short-circuit current in kA
 ′
Irot is the magnitude of rotating machine contributions to the transient short-circuit current in
      kA
 ′
Ik is the magnitude of the transient short-circuit current in kA (m:Iks)
Tb is the breaking time in s (c:Tb)

The breaking time depends on the Used Break Time (iBrkTime) setting in the short-circuit com-
mand. If set to “global”, the Break Time (Ta) entered in the command will be used. For “min. of
local” or “local” the smallest non-zero Break Time (e:Tb) of all breakers (ElmCoup) and fuses
(RelFuse) connected to the short-circuit location will be used.
<!-- p.27 -->

Similar to the initial short-circuit power, the short-circuit breaking power, Sb , is a fictitious value
to facilitate comparison of short-circuit breaking requirements across different voltage levels and
is calculated as follows:                        √
                                           Sb = 3 · Ib · UN                                         (51)
where:

Sb is the short-circuit breaking power in MVA (m:Sb)
Ib is the short-circuit breaking current in kA (m:Ib)
UN is the nominal voltage of the terminal in kV (e:uknom)

The peak breaking current, ib , and the asymmetrical breaking current, Ib,asym , are used to
assess circuit-breaker requirements and are calculated as follows:
                                             √
                                         ib = 2 · Ib + iDC                              (52)
                                             q
                                   Ib,asym = Ib2 + i2DC                                 (53)

where:

ib is the peak breaking current in kA (m:ib)
Ib,asym is the asymmetrical breaking current in kA (m:Ibasym)
Ib is the short-circuit breaking current in kA (m:Ib)

iDC is the decaying component of the short-circuit current in kA (m:idc)

The decaying component of the short-circuit current, iDC is calculated as follows:
                                   √     ′′
                            iDC = 2 · Irot · e−2·π·fN ·Tb ·R/X DC                                  (54)

where:

iDC is the decaying component of the short-circuit current in kA (m:idc)
 ′′
Irot is the magnitude of rotating machine contributions to the initial short-circuit current in kA
fN is the nominal frequency of the network in Hz
Tb is the breaking time in s (c:Tb)
R/X DC is the R/X ratio for DC component calculation (m:RtoX b)
<!-- p.28 -->

The thermal equivalent short-circuit current, Ith , is a fictitious current expressing the thermal
strain on equipment and is calculated as follows:
                                              ′′ √
                                      Ith = Ik · m + n                                         (55)

where:

Ith is the thermal equivalent short-circuit current in kA (m:Ith)
m is a factor expressing the heat effect of the DC component with

                                                    m = f (κ, Tk )

n is a factor expressing the heat effect of the AC component with
                                                     ′′
                                                            !
                                                    Ik
                                             n=f     ′ , Tk
                                                    Ik

 ′′
Ik is the magnitude of the initial short-circuit current in kA (m:Ikss)
 ′
Ik is the magnitude of the transient short-circuit current in kA (m:Iks)
κ is a factor depending on the R/X ratio (m:RtoX ) at the short-circuit location

Tk is the Fault Clearing Time (Ith) (Tk ) from the short-circuit command in s

For a detailed description of the factors, m and n, please refer to the IEC60909 [9, 10]. Due
to the absence of a steady-state current, the complete method uses the transient short-circuit
current (m:Iks) for calculating the factor n.

3.1.1.2    Impedances

                             Table 3.2: Variables for impedances at terminals

      Name            Unit       Description
      R               Ω          Short-Circuit Impedance, Real Part
      X               Ω          Short-Circuit Impedance, Imaginary Part
      Z               Ω          Short-Circuit Impedance, Magnitude
      phiz            deg        Short-Circuit Impedance, Angle
      rSbase          p.u.       Short-Circuit Impedance, Real Part
      xSbase          p.u.       Short-Circuit Impedance, Imaginary Part
      zSbase          p.u.       Short-Circuit Impedance, Magnitude
      X1toR1                     X1/R1 ratio (Zk”)
      R1toX1                     R1/X1 ratio (Zk”)
      XtoR                       X/R ratio (peak)
      RtoX                       R/X ratio (peak)
      XtoR b                     X/R ratio (dc)
      RtoX b                     R/X ratio (dc)
      fctof b                    Equivalent Frequency fc/f (dc)
      Tn              ms         Grid Time Constant
<!-- p.29 -->

The calculated equivalent impedance, Zk , is available as:

                                       Z k = Rk + j · Xk = Zk · ej·φZ                        (56)

where:

Rk is the real part of the equivalent impedance in Ω (m:R)
Xk is the imaginary part of the equivalent impedance in Ω (m:X )

Zk is the magnitude of the equivalent impedance in Ω (m:Z )
φZ is the angle of the equivalent impedance in deg (m:phiz)

The R1/X1 ratio (Zk”) (m:R1toX1) and its inverse (m:X1toR1) are convenience variables ex-
pressing the corresponding ratio of the calculated equivalent impedance Zk .

The impedance is also available in per unit values (m:rSbase, m:xSbase and m:zBase). The
corresponding base impedance, ZB , is calculated as follows:
                                                           2
                                                          UN
                                                  ZB =                                       (57)
                                                         Sbase
where:

Sbase is the Base Apparent Power (Sbase) from the Project Settings in MVA
UN is the nominal voltage of the terminal in kV (e:uknom)

The R/X ratio (m:RtoX) and its inverse (m:XtoR) are used in the calculation of the Peak Short-
Circuit Current (m:ip). The R/X ratio is calculated based on the short-circuit command settings,
typically using the equivalent frequency method. For more information please refer to the Pow-
erFactory User Manual or the IEC60909 standard.

Similarly, the R/X ratio (dc) (m:RtoX b) and its inverse (m:XtoR b) are used in the calculation of
the Decaying Component (m:idc) of the short-circuit current. The Equivalent Frequency fc/f (dc)
(m:fctof b) shows the equivalent frequency ratio used for the decaying component calculation.
For more information please refer to the PowerFactory User Manual or the IEC60909 standard.

Note: Both, R/X (peak) and R/X (dc), ratios are typically calculated with an equivalent frequency
     method and thus may differ from the R1/X1 ratio obtained from the equivalent impedance.

The grid time constant, TN , is calculated as follows:

                                                     X    1000
                                             TN =      ·                                     (58)
                                                     R 2 · π · fN

where:

TN is grid time constant in ms (m:Tn)
X
  is peak X/R ratio (m:XtoR)
R
fN is the nominal frequency of the network in Hz
<!-- p.30 -->

3.1.1.3        Voltages

                                 Table 3.3: Variables for voltages at terminals

         Name             Unit     Description
         ur               p.u.     Voltage, Real Part
         ui               p.u.     Voltage, Imaginary Part
         u                p.u.     Voltage, Magnitude
         upc              p.u.     Voltage, Magnitude
         u1               p.u.     Voltage, Magnitude
         u1pc             %        Voltage, Magnitude
         u1r              p.u.     Voltage, Magnitude
         u1i              p.u.     Voltage, Magnitude
         U                kV       Line-Ground Voltage, Magnitude
         Ul               kV       Line-Line Voltage, Magnitude
         phiu             deg      Voltage, Angle
         du               %        Voltage Deviation
         usr              p.u.     Transient Voltage, Real Part
         usi              p.u.     Transient Voltage, Imaginary Part
         us               p.u.     Transient Voltage, Magnitude
         uspc             %        Transient Voltage, Magnitude
         Us               kV       Transient Line-Ground Voltage, Magnitude
         Uls              kV       Transient Line-Line Voltage, Magnitude
         phius            p.u.     Transient Voltage, Angle
         dus              %        Transient Voltage Deviation
         urpref           p.u.     Pre-fault Voltage, Real Part
         uipref           p.u.     Pre-fault Voltage, Imaginary Part
         upref            p.u.     Pre-fault Voltage, Magnitude
         uprefpc          %        Pre-fault Voltage, Magnitude
         Upref            kV       Line-Ground Pre-fault Voltage, Magnitude
         Ulpref           kV       Line-Line Pre-fault Voltage, Magnitude
         phiupref         deg      Pre-fault Voltage, Angle

                                                              ′′
The calculated subtransient short-circuit voltage, u , is available as:
                                          ′′   ′′        ′′        ′′
                                        u = ur + j · ui = u · ej·φu′′                  (59)

where:

    ′′
ur is the real part of the subtransient short-circuit voltage in p.u. (m:ur )
    ′′
ui is the imaginary part of the subtransient short-circuit voltage in p.u. (m:ui)
    ′′
u        is the magnitude of the subtransient short-circuit voltage in p.u. (m:u)
φu′′ is the phase angle of the subtransient short-circuit voltage in deg (m:phiu)

The positive sequence variables m:u1, m:u1pc, m:u1r and m:u1i are made available to to fa-
cilitate comparison between balanced and unbalanced calculations via Comparison of Results.
They are calculated identically to their non positive sequence counterparts.
<!-- p.31 -->

The angle between voltage and current, φu,i , is calculated as follows:
                                                                    ′′
                                               φu,i = φu′′ − φk                           (60)

where:

φu,i is the angle between voltage and current in deg (m:phiui)
φu′′ is the phase angle of the subtransient short-circuit voltage in deg (m:phiu)
    ′′
φk is the phase angle of the subtransient short-circuit current in deg (m:phii)

                                                        ′
The calculated transient short-circuit voltage, u , is available as:
                                          ′     ′           ′   ′
                                        u = ur + j · ui = u · ej·φu′                      (61)

where:

    ′
ur is the real part of the transient short-circuit voltage in p.u. (m:usr )
    ′
ui is the imaginary part of the transient short-circuit voltage in p.u. (m:usi)
    ′
u is the magnitude of the transient short-circuit voltage in p.u. (m:us)
φu′ is the phase angle of the short-circuit voltage in deg (m:phius)

The pre-fault voltage, up , used for the calculation is available as:

                                      up = up,r + j · up,i = up · ej·φup                  (62)

where:

up,r is the real part of the pre-fault short-circuit voltage in p.u. (m:urpref )
up,i is the imaginary part of the pre-fault short-circuit voltage in p.u. (m:uipref )

up is the magnitude of the pre-fault short-circuit voltage in p.u. (m:upref )
φup is the phase angle of the short-circuit voltage in deg (m:phiupref )

Note: The pre-fault voltage is obtained from the pre-fault load flow calculation or the voltage
     factor configured in the short-circuit command and does not include the additional voltage
     from converter driven plants.
<!-- p.32 -->

All voltage variables are also available as denormalised quantities, U and Ul , which are calcu-
lated as follows:
                                                          UN
                                                 U =u· √                                         (63)
                                                            3
                                                 Ul = u · UN                                     (64)

where:

U is the magnitude of the line-ground voltage in kV (m:U, m:Us, m:Upref )
Ul is the magnitude of the line-line voltage in kV (m:Ul, m:Uls, m:Ulpref )
u is the magnitude of the voltage in p.u. (m:u, m:us, m:upref )

UN is the nominal voltage of the terminal in kV (e:uknom)

Similarly, the convenience variables m:upc, m:uspc and m:uprefpc express the magnitude of
the corresponding voltage in percent. The variables m:du and m:dus show the deviation of the
corresponding short-circuit voltage from the nominal voltage in p.u..

3.1.1.4    Loadings

                              Table 3.4: Variables for loadings at terminals

    Name              Unit      Description
    Ithload           %         Loading, Thermal equivalent Current
    Ipload            %         Loading, Peak Short-Circuit Current
    Ithrtk            kA        Rated Short-Time Current (Tk)

Loading variables require rated values. These can be entered in the Busbar Type (TypBar)
assigned to the terminal. If no type is assigned or the the corresponding rated value is zero, the
loadings are assumed to be zero.

The thermal loading m:Ithload is calculated as follows:
                                                r
                                                              2        Tr
                                           Ith,r (Tk ) =     Ith,r ·                             (65)
                                                                       Tk
                                                              Ith
                                            loading =                                            (66)
                                                           Ith,r (Tk )

where:

Ith,r is the rated short-time thermal current in kA (t:Ithlim)
Tr is the rated short-time in s (t:Tkr )
Tk is the Fault Clearing Time (Ith) (Tk) from the short-circuit command in s

Ith,r (Tk ) is the short-time thermal current rated to the fault clearing time in kA (m:Ithrk)
Ith is the calculated thermal equivalent short-circuit current in kA (m:Ith)
<!-- p.33 -->

The peak short-circuit loading m:Ipload is calculated as follows:
                                                              ip
                                                loading =                                   (67)
                                                             Ip,r

where:

Ip,r is the rated peak short-circuit current in kA (t:Iplim)

ip is the calculated peak short-circuit current in kA (m:ip)

#### 3.1.2 Result Variables for Elements

Variables described in this section are available “per Connection”, unless stated otherwise. The
corresponding designation has been omitted for readability.

3.1.2.1    Short-Circuit Current and Derived Values

            Table 3.5: Variables for short-circuit current and derived values at elements

    Name              Unit      Description
    Ikss              kA        Initial Short-Circuit Current
    ikss              p.u.      Initial Short-Circuit Current, Magnitude
    phii              deg       Phase Current, Angle
    Skss              MVA       Initial Short-Circuit Power
    Iks               kA        Transient Short-Circuit Current
    iks               p.u.      Transient Short-Circuit Current, Magnitude
    phiiks            deg       Transient Short-Circuit Current, Angle
    ip                kA        Peak Short-Circuit Current
    Ib                kA        Short-Circuit Breaking Current
    Sb                MVA       Short-Circuit Breaking Power
    Ith               kA        Thermal equivalent Short-Circuit Current
    I                 kA        Short-Circuit Current
    maxIkss           kA        Max. Initial Short-Circuit Current
    maxIks            kA        Max. Transient Current
    maxip             kA        Max. Peak Short-Circuit Current
    maxIb             kA        Max. Breaking Current
    maxIth            kA        Max. Thermal equivalent Short-Circuit Current
    i1                p.u.      Positive-Sequence Current, Magnitude
    I1                kA        Positive-Sequence Current, Magnitude
    phii1             deg       Positive-Sequence Current, Angle
    phiui             deg       Angle between Voltage and Current
    phiu1i1           deg       Angle between Voltage and Current in Pos. Sequence System
    cosphiui                    cosphi
<!-- p.34 -->

                                                                   ′′
The calculated initial short-circuit contribution, Ik,j , is available as:
                                     ′′           ′′         ′′         ′′                 ′′
                                   I k,j = Ik,j · ej·φk,j = ik,j · Ir · ej·φk,j                 (68)

where:

 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss or m:I)
    ′′
φk,j is the phase angle of the initial short-circuit contribution in deg (m:phii)
′′
ik,j is the magnitude of the initial short-circuit contribution in p.u. (m:ikss)

Ir is the rated current of the element in kA

                                                             ′′
The initial short-circuit power contribution, Sk , is a fictitious value to facilitate comparison of
short-circuit strengths across different voltage levels and is calculated as follows:
                                         ′′    √     ′′
                                       Sk,j = 3 · Ik,j · UN                                     (69)

where:

    ′′
Sk,j is the initial short-circuit power contribution in MVA (m:Skss)
 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss or m:I)
UN is the nominal voltage in kV (e:uknom of the connected terminal)

                                                                        ′
The calculated transient short-circuit contribution, Ik , is available as:
                                     ′            ′          ′          ′                  ′
                                   I k,j = Ik,j · ej·φk,j = ik,j · Ir · ej·φk,j                 (70)

where:

 ′
Ik,j is the magnitude of the transient short-circuit contribution in kA (m:Iks)
    ′
φk,j is the phase angle of the transient short-circuit contribution in deg (m:phiiks)
′
ik,j is the magnitude of the transient short-circuit contribution in p.u. (m:iks)

Ir is the rated current of the element in kA

The peak short-circuit current contribution, ip,j , is calculated as follows:
                                                  √               ′′         √        ′′
                                         ip,j =        2 · κ · Ij,rot +          2 · Ij,cdp     (71)

where:

ip,j is the peak short-circuit current contribution in kA (m:ip)
κ is a factor depending on the R/X ratio (m:RtoX at the short-circuit location)
 ′′
Ij,rot is the rotating part of the initial short-circuit contribution in kA
 ′′
Ij,cdp is the full size converter part of the initial short-circuit contribution in kA
<!-- p.35 -->

The short-circuit breaking current contribution, Ib,j , is calculated as follows:
                           ( ′       ′′             ′
                            Ik,j + (Ij,rot,break − Ij,rot ) · e−25·Tb Tb < 120 ms
                    Ib,j =   ′                                                                      (72)
                            Ik,j                                      Tb ≥ 120 ms

where:

Ib,j is the short-circuit breaking current contribution in kA (m:Ib)
 ′′
Ij,rot,break is the rotating part of the initial short-circuit contribution excluding DFIGs in kA
 ′
Ij,rot is the rotating part of the transient short-circuit contribution in kA
 ′
Ik,j is the magnitude of the transient short-circuit contribution in kA (m:Iks)
Tb is the breaking time in s (c:Tb of the short-circuit location)

Similar to the initial short-circuit power, the short-circuit breaking power contribution, Sb,j , is a
fictitious value to facilitate comparison of short-circuit breaking requirements across different
voltage levels and is calculated as follows:
                                                √
                                         Sb,j = 3 · Ib,j · UN                                    (73)

where:

Sb,j is the short-circuit breaking power contribution in MVA (m:Sb)
Ib,j is the short-circuit breaking current contribution in kA (m:Ib)
UN is the nominal voltage in kV (e:uknom of the connected terminal)

The thermal equivalent short-circuit current contribution, Ith,j is a fictitious current expressing
the thermal strain on equipment and is calculated as follows:
                                              ′′   √
                                     Ith,j = Ik,j · m + n                                      (74)

where:

Ith,j is the thermal equivalent short-circuit current contribution in kA (m:Ith)
m is a factor expressing the heat effect of the DC component with

                                                    m = f (κ, Tk )

n is a factor expressing the heat effect of the AC component with
                                                    ′′       !
                                                   Ik,j
                                            n=f     ′   , Tk
                                                   Ik,j

 ′′
Ik,j is the magnitude of the initial short-circuit contribution in kA (m:Ikss)
 ′
Ik,j is the magnitude of the transient short-circuit contribution in kA (m:Iks)

κ is a factor depending on the R/X ratio at the short-circuit location (n:RtoX )
Tk is the Fault Clearing Time (Ith) (Tk ) from the short-circuit command in s
<!-- p.36 -->

For a detailed description of the factors, m and n, please refer to the IEC60909 [9, 10]. Due
to the absence of a steady-state current, the complete method uses the transient short-circuit
current (m:Iks) for calculating the factor n.

The calculation of the maximum short-circuit currents depends on the Calculate max. Branch
Currents = Busbar Currents (iopt brc) setting in the short-circuit command. If the setting is
enabled, the values are taken directly from the short-circuit location. If the setting is disabled,
                ′′             ′
the values for Ik,max and for Ik,max are calculated as follows :
                                     Imax = |max (I bus − I branch ; I branch )|               (75)
where:

I bus is the complex short-circuit at the terminal in kA
I branch is the complex short-circuit contribution of the branch in kA

                                ′′         ′
The resulting values for Ik,max , Ik,max and their corresponding partial rotating and full size
converter parts are then used with the corresponding equations to calculate the derived values
ip,max , Ib,max and Ith,max . Where required, the R/X ratio from the short-circuit location is used.

The angle between voltage and current, φui , is calculated as follows:
                                                  φui = φu − φi                                (76)
where:

φui is the angle between voltage and current in deg (m:phiui)
φu is the subtransient voltage angle in deg (m:phiu of the connected terminal)
φi is the subtransient current angle in deg (m:phii)

The positive sequence variables m:i1, m:I1, m:phii1, m:phiu1i1 are made available to to facilitate
comparison between balanced and unbalanced calculations via Comparison of Results. They
are calculated identically to their non positive sequence counterparts. The variable m:cosphiui
is a convenience variable, showing the power factor for the calculated angle between voltage
and current.

3.1.2.2    Impedances

                             Table 3.6: Variables for impedances at elements

    Name              Unit       Description
    R                 Ω          Fault Impedance, Real Part
    X                 Ω          Fault Impedance, Imaginary Part
    Z                 Ω          Fault Impedance, Magnitude
    phiz              deg        Fault Impedance, Angle
    rSbase            p.u.       Fault Impedance, Real Part
    xSbase            p.u.       Fault Impedance, Imaginary Part
    zSbase            p.u.       Fault Impedance, Magnitude
    XtoR                         X/R ratio
    RtoX                         R/X ratio
    Zs                Ω          Source Impedance, Magnitude
    phizs             deg        Source Impedance, Angle
    Rs                Ω          Source Impedance, Real Part
    Xs                Ω          Source Impedance, Imaginary Part
<!-- p.37 -->

The fault impedance, Z, is calculated as follows:
                                                                           ′′
                                                                         U
                                     Z = R + j · X = Z · ej·φZ =          ′′                (77)
                                                                         Ik
where:

R is the real part of the fault impedance in Ω (m:R)
X is the imaginary part of the fault impedance in Ω (m:X )
Z is the magnitude of the fault impedance in Ω (m:Z )
φZ is the angle of the fault impedance in deg (m:phiz)
    ′′
U        is the complex subtransient voltage of the connected terminal in kV
 ′′
I k is the complex subtransient current in kA

The convenience variables m:XtoR and m:RtoX show the X/R ratio and R/X ratio of the branch
impedance.

Note: The fault impedance is back-calculated from calculation results. It therefore includes ad-
     ditional influences, such as pre-fault loading, and will not necessarily match input values.

The fault impedance is also available in per unit values (m:rSbase, m:xSbase and m:zBase).
The corresponding base impedance, ZB , is calculated as follows:
                                                           2
                                                          UN
                                                  ZB =                                      (78)
                                                         Sbase
where:

Sbase is the Base Apparent Power (Sbase) from the Project Settings in MVA
UN is the nominal voltage in kV (e:uknom of the connected terminal)

The source impedance, Zs , is calculated as follows:
                                                                                  ′′

                                                             j·φZs
                                                                         Up − U
                               Z s = Rs + j · Xs = Zs · e            =    ′′                (79)
                                                                         Ik − Ip

where:

Rs is the real part of the source impedance in Ω (m:Rs)
Xs is the imaginary part of the source impedance in Ω (m:Xs)
Zs is the magnitude of the source impedance in Ω (m:Zs)
φZs is the angle of the source impedance in deg (m:phizs)
    ′′
U        is the complex subtransient voltage of the connected terminal in kV
 ′′
I k is the complex subtransient current in kA
U p is the complex pre-fault voltage of the connected terminal in kV
I p is the complex pre-fault current in kA
<!-- p.38 -->

3.1.2.3         Powers

                                Table 3.7: Variables for powers at elements

         Name            Unit     Description
         P               MW       Active Power
         Q               Mvar     Reactive Power
         i1P             p.u.     Positive-Sequence Active Current
         i1Q             p.u.     Positive-Sequence Reactive Current
         I1P             kA       Positive-Sequence Active Current
         I1Q             kA       Positive-Sequence Reactive Current

The power flows, P and Q, are calculated as follows:
                                                       √        ′′
                                                                    ′′ ∗
                                        P +j·Q=            3 · U · Ik                       (80)

where:

P is active power in MW (m:P)
Q is reactive power in Mvar (m:Q)
    ′′
U is the complex subtransient voltage of the connected terminal in kV
 ′′ ∗
 Ik     is the complex conjugate of the subtransient current in kA

                                             ′′
Note: The initial short-circuit power Sk is a fictitious value and does not express the magnitude
     of the apparent power corresponding to P and Q.

The positive sequence active and reactive currents are calculated as follows:

                                                  φ = ̸ (P + j · Q)
                                            I1,P = i1,p · Ir · cos φ                        (81)
                                            I1,Q = i1,q · Ir · sin φ                        (82)

where:

φ is the angle of the apparent power
I1,P is the positive sequence active current in kA (m:I1P)
I1,Q is the positive sequence reactive current in kA (m:I1Q)

i1,P is the positive sequence active current in p.u. (m:i1P)
i1,Q is the positive sequence reactive current in p.u. (m:i1Q)
Ir is the rated current of the element in kA

Note: Close to the fault location the apparent power will be almost zero. The angle, and by
     extension the positive sequence active and reactive currents, will therefore be undefined.
<!-- p.39 -->

3.1.2.4    Beaker Loadings

                         Table 3.8: Variables for breaker loadings at elements

    Name              Unit      Description
    BrkIpload         %         Breaker Loading (peak)
    BrkIbload         %         Breaker Loading (breaking)
    BrkmaxIb          kA        Max. Breaking Current (breaker time)

Loading variables require rated values. These can be entered in the Switch Type (TypSwitch)
assigned to the breaker associated with the connection side. If no type is assigned or the the
corresponding rated value is zero, the loadings are assumed to be zero.

The peak short-circuit loading m:BrkIpload is calculated as follows:
                                                           ip,max
                                              loading =                                   (83)
                                                             Ip,r

where:

Ip,r is the rated peak short-circuit current in kA (t:Ipnom of the breaker)
ip,max is the calculated maximum peak short-circuit current in kA (m:maxip)

The break short-circuit loading m:BrkIbload is calculated as follows:

                                                           Ib,max
                                              loading =                                   (84)
                                                            Ib,r

where:

Ib,r is the rated breaking current in kA (t:Ibnom of the breaker)
Ib,max is the calculated maximum breaking current in kA (m:BrkmaxIb)

The Max. Breaking Current (breaker time) (m:BrkmaxIb) is identical to the Max. Breaking
Current (m:maxIb).
<!-- p.40 -->

3.1.2.5    Protection Related

                          Table 3.9: Protection related variables at elements

    Name              Unit      Description
    Tfct              s         Fault Clearing Time

The fault clearing time, Tfct is calculated as follows:

                                             Tf ct = Ttrip + Topen                              (85)

where:

Tf ct is the fault clearing time in s (m:Tfct)

Ttrip is the calculated tripping time in s (c:yout of the relay (ElmRelay) or fuse (RelFuse))
Topen is the breaker opening time in s (t:t open of the breaker)

If multiple protection operate the same breaker, the fastest tripping time is used. A value of
9999.999 s indicates that no trip occurred.

Note: The fault clearing time is only calculated if protection devices are considered in the short-
     circuit calculation.
<!-- p.41 -->

## 4 ANSI Short-Circuit

Short-circuit calculations according to ANSI consider three types of fault currents [11]:

    • Momentary (or first cycle) currents: Relevant up to and including one cycle immediately
      following the occurrence of a fault;
    • Interrupting currents: Applicable to MV and HV circuit breaker parting times. These pertain
      to the time period ranging from 1.5 to 4 cycles. AC decrement must be considered when
      calculating interrupting currents.
    • 30-cycle (or steady-state) short-circuit currents: Relevant for the time period beyond the
      opening time of MV circuit breakers and falling within 30 cycles and beyond from the onset
      of the fault.

For a detailed explanation and derivation of the various quantities listed throughout this section,
the reader is referred to [11].

It should be noted that for all fault currents calculated, the interrupting pre-fault voltage, Upref is
based on the rated busbar voltage, Urated .
Note: If option Consider Transformer Taps is selected, the pre-fault voltage is recalculated.

### 4.1 Balanced Representation

#### 4.1.1 Result Variables for Terminals

      Table 4.1: Variables for momentary short-circuit current and derived values at terminals

    Name              Unit      Description
    Isym m            kA        Sym. Momentary Current
    phii m            deg       Sym. Momentary Current, Angle
    Ssym m            MVA       Sym. Momentary Power
    I16asym m         kA        Asym. Momentary Current, Duty
    I27peak m         kA        Asym. Momentary Peak Current, Duty
    Iasym m           kA        Asym. Momentary Current, calculated
    Ipeak m           kA        Asym. Momentary Peak Current, calculated
    XtoR m                      Momentary X/R Ratio
    M f act m                   Momentary Mult. Factor
    Rm                Ω         Momentary Short-Circuit Impedance, Real Part
    X m               Ω         Momentary Short-Circuit Impedance, Imaginary Part
    Z m               Ω         Momentary Short-Circuit Impedance, Magnitude
    phiz m            deg       Momentary Short-Circuit Impedance, Angle
    phiui m           deg       Momentary Angle between Voltage and Current
    upref m           p.u.      Momentary Pre-fault Voltage
    U pref m          kV        Momentary Pre-fault Voltage

The Asym. Momentary Current is calculated according to either the simplified method, which
uses a constant value of 1.6 under the assumption that X
                                                       R = 25 [11]:

                                           I16asymm = 1.6 · Isymm                                 (86)
or based on the actual X/R ratio itself:
                                         q
                                                     −2·π          p
                         Iasymm = Isymm · 1 + 2 · e (X/R) = Isymm · Mf actm                       (87)
<!-- p.42 -->

Similarly, the Asym. Momentary Peak Current is calculated according to either the simplified
method, which uses a constant value of 2.7 under the assumption that X
                                                                     R = 25 [11]:

                                            I27peakm = 2.7 · Isymm                            (88)
or based on the actual X/R ratio itself:
                                                         √                −2·π·τ
                                    Ipeakm = Isymm ·         2 · (1 + e (X/R) )               (89)
where τ is calculated according to [11] (Eqn. (9.5)).

The Momentary Mult. Factor is calculated as follows:
                                                                   −2·π
                                           Mf actm = 1 + 2 · e X/R                            (90)

The Momentary Short-Circuit Impedance Magnitude is calculated from the complex impedance:
                                     Zm = |Z · ej·ϕz | = |Rm + j · Xm |                       (91)

The Momentary Angle between Voltage and Current is:
                                          phiuim = ̸ U − ̸ Isymm                              (92)

where U is the voltage in kV.

    Table 4.2: Variables for interrupting short-circuit current and derived values at terminals

    Name              Unit      Description
    Ilvcb             kA        LV Power Fuse Breaker
    Ilvf use          kA        LV Fuse
    Ilvmccbg20        kA        Molded Case Circuit Breaker > 20 kA
    Ilvmccb1020       kA        Molded Case Circuit Breaker 10-20 kA
    Ilvmccb010        kA        Molded Case Circuit Breaker 0-10 kA
    Isym i            kA        Sym. Interrupting Current
    phii i            deg       Sym. Interrupting Current, Angle
    Ssym i            MVA       Sym. Interrupting Power
    XtoR i                      Interrupting X/R Ratio
    N ACD                       No AC Current Decay
    Iremote           kA        Remote Current Contribution
    phiIrem           deg       Remote Current Contribution, Angle
    Ri                Ω         Interrupting Short-Circuit Impedance, Real Part
    X i               Ω         Interrupting Short-Circuit Impedance, Imaginary Part
    Z i               Ω         Interrupting Short-Circuit Impedance, Magnitude
    phiz i            deg       Interrupting Short-Circuit Impedance, Angle
    phiui i           deg       Interrupting Angle between Voltage and Current
    upref i           p.u.      Interrupting Pre-fault Voltage
    U pref i          kV        Interrupting Pre-fault Voltage

The LV Power Fuse Breaker is calculated by default as follows:
                                                  Ilv = Isymi                                 (93)
and if X/R(momentary) > (X/R)′ according to:
                                                                    −π
                                                         (1. + e (X/R) )
                                         Ilv = Isymi ·              −π                        (94)
                                                         (1. + e (X/R)′ )
where (X/R)′ is defined as follows:
<!-- p.43 -->

    • For LV Power Fuse Breaker: (X/R)′ = tan(arccos(0.15))

    • For LV Fuse: (X/R)′ = tan(arccos(0.2))

For Molded Case Circuit Breakers the default calculation is:

                                               Ilvmccbx = Isymi                               (95)

and if X/R(momentary) > (X/R)′ :
                                                                      −π
                                                            (1. + e (X/R) )
                                      Ilvmccbx = Isymi ·              −π                      (96)
                                                           (1. + e (X/R)′ )

where:

    • Ilvmccbx is the molded case circuit breaker current in kA, where x signifies the current
      range considered (i.e. m:Ilvmccbg20, m:Ilvmccbg1020 or m:Ilvmccbg010) according to
      the definition of (X/R)′ :

         – For > 20 kA (m:Ilvmccbg20): (X/R)′ = tan(arccos(0.2))
         – For 10-20 kA (m:Ilvmccbg1020): (X/R)′ = tan(arccos(0.3))
         – For 0-10 kA (m:Ilvmccbg010): (X/R)′ = tan(arccos(0.5))

The NACD is calculated as:
                                                           Iremote
                                              N ACD =                                         (97)
                                                            If ault
The Interrupting Short-Circuit Impedance Magnitude and Interrupting Angle between Voltage
and Current are calculated in a similar manner to Eqn. (91) and Eqn. (92), respectively.

    Table 4.3: Variables for interrupting short-circuit current and derived values at terminals

    Name              Unit      Description
    Isym2c            kA        2 cycle Sym. Interrupting Current
    Isym3c            kA        3 cycle Sym. Interrupting Current
    Isym5c            kA        5 cycle Sym. Interrupting Current
    Isym8c            kA        8 cycle Sym. Interrupting Current
    M f sym2c                   2 cycle Int. Mult. Factor
    M f sym3c                   3 cycle Int. Mult. Factor
    M f sym5c                   5 cycle Int. Mult. Factor
    M f sym8c                   8 cycle Int. Mult. Factor
    Itot2c            kA        2 cycle Total Interrupting Current
    Itot3c            kA        3 cycle Total Interrupting Current
    Itot5c            kA        5 cycle Total Interrupting Current
    Itot8c            kA        8 cycle Total Interrupting Current
    M f tot2c                   2 cycle Total Mult. Factor
    M f tot3c                   3 cycle Total Mult. Factor
    M f tot5c                   5 cycle Total Mult. Factor
    M f tot8c                   8 cycle Total Mult. Factor

The 2-,3-,5-, and 8-Cycle Symmetrical Interrupting Currents are calculated as follows:

                                         Isym,xc = Mf sym,xc · Isymi                          (98)

where:
<!-- p.44 -->

    • Isym,xc is the 2-,3-,5-, or 8-cycle symmetrical interrupting current in kA , where x is the
      number of cycles (m:Isym2c, m:Isym3c, m:Isym5c or m:Isym8c).
    • Mf sym,xc is the 2-,3-,5-, or 8-cycle interrupting multiplication factor (m:Mfsym2c, m:Mfsym3c,
      m:Mfsym5c or m:Mfsym8c) as given in the multiplying factor curves in [11].

The 2-,3-,5-, and 8-Cycle Total Interrupting Currents (m:Itot2c, m:Itot3c, m:Itot5c and m:Itot8c)
are calculated in a similar manner.

      Table 4.4: Variables for 30-cycle short-circuit current and derived values at terminals

    Name              Unit      Description
    Isym 30           kA        30 cycle Sym. Current
    phii 30           deg       30 cycle Sym. Current, Angle
    Ssym 30           MVA       30 cycle Sym. Power
    R 30              Ω         30 cycle Short-Circuit Impedance, Real Part
    X 30              Ω         30 cycle Short-Circuit Impedance, Imaginary Part
    Z 30              Ω         30 cycle Short-Circuit Impedance, Magnitude
    phiz 30           deg       30 cycle Short-Circuit Impedance, Angle
    phiui 30          deg       30 cycle Angle between Voltage and Current
    upref 30          p.u.      30 cycle Pre-fault Voltage
    U pref 30         kV        30 cycle Pre-fault Voltage

The 30 cycle current, impedance and voltage values are analogous to the values calculated in
Table 4.1.

                               Table 4.5: Additional variables for terminals

    Name              Unit      Description
    I                 kA        Short-Circuit Current
    phii              deg       Short-Circuit Current, Angle
    phiui             deg       Angle between Voltage and Current
    S                 MVA       Short-Circuit Power
    ur                p.u.      Voltage, Real Part
    ui                p.u.      Voltage, Imaginary Part
    u                 p.u.      Voltage, Magnitude
    upc               %         Voltage, Magnitude
    u1                p.u.      Voltage, Magnitude
    u1pc              %         Voltage, Magnitude
    u1r               p.u.      Positive-Sequence Voltage, Real-Part
    u1i               p.u.      Positive-Sequence Voltage, Imaginary-Part
    U                 kV        Line-Ground Voltage, Magnitude
    Ul                kV        Line-Line Voltage, Magnitude
    phiu              deg       Voltage, Angle
    du                %         Voltage Deviation
    Ipload            %         Loading, Peak Short-Circuit Current

The Loading, Peak Short-Circuit Current is:

                                                         I pm
                                             Ipload =         · 100                             (99)
                                                        Iplim

where Ipm is the larger of I27peakm and Ipeakm .
<!-- p.45 -->

#### 4.1.2 Result variables for Elements

Select result variables for single- and multiple-port elements following a balanced ANSI Short-
Circuit calculation are presented in the following subsections.

                                Table 4.6: Variables for branch elements

    Name                      Unit      Description
    BrkIpload                 %         Breaker Loading (peak)
    BrkIbload                 %         Breaker Loading (Interrupting)
    BrkmaxIb                  kA        Max. Breaking Current (breaker time)

If the detailed definition of switches is available via user-defined switch types (TypSwitch), then
the Breaker Loading (peak) is calculated as follows:

                                                      maxIasymm · 100
                                     BrkIpload =           BrkIclose
                                                                                             (100)
                                                   ( BrkKf actor ·BrkK ′         )
                                                                       f actor

where:

    • maxIasymm is the larger of I16asymm and Iasymm

    • BrkIclose is the maximum closing and latching capability
    • BrkKf actor is the user-defined voltage range factor in the switch type
    • BrkKf′ actor is the adjusted voltage range factor, recalculated as BrkKf′ actor = BrkU max
                                                                                          ubus   if
      BrkUmax
        ubus   <  BrkK   f actor .

                                                    (BrkmaxIb · 100)
                                  BrkIbload =                                                (101)
                                                 (BrkIratshc · BrkKf′ actor )

where BrkKf′ actor is the adjusted voltage range factor, recalculated as BrkKf′ actor = BrkU max
                                                                                          ubus
  BrkUmax
if ubus < BrkKf actor .

                                                           maxItotx,c
                                        BrkmaxIb,x =                                         (102)
                                                           maxIsymx,c
where maxItotx,c and maxIsymx,c are the maximum total and symmetrical interrupting currents
and x represents the number of cycles (i.e. 2, 3, 5 or 8).

### 4.2 Unbalanced Representation

For most variables, please refer to the definitions provided in Section 4.1.1.

Note: The ANSI unbalanced short-circuit calculation only considers 3-phase terminals (with or
without neutral) and therefore does not provide results for 1- and 2-phase terminals.
<!-- p.46 -->

                                     Table 4.7: Variables for terminals

    Name              Unit      Description
    IA,B,C            kA        Short-Circuit Current
    phiiA,B,C         deg       Short-Circuit Current, Angle
    phiuiA,B,C        deg       Angle between Voltage and Current
    SA,B,C            MVA       Short-Circuit Power
    urA,B,C           p.u.      Voltage, Real Part
    uiA,B,C           p.u.      Voltage, Imaginary Part
    uA,B,C            p.u.      Voltage, Magnitude
    upcA,B,C          %         Voltage, Magnitude
    u1A,B,C           p.u.      Voltage, Magnitude
    u1pcA,B,C         %         Voltage, Magnitude
    u1rA,B,C          p.u.      Positive-Sequence Voltage, Real-Part
    u1iA,B,C          p.u.      Positive-Sequence Voltage, Imaginary-Part
    UA,B,C            kV        Line-Ground Voltage, Magnitude
    U lA,B,C          kV        Line-Line Voltage, Magnitude
    phiuA,B,C         deg       Voltage, Angle
    duA,B,C           %         Voltage Deviation
    IploadA,B,C       %         Loading, Peak Short-Circuit Current

All phase variables are calculated in a similar manner to those in Table 4.5.

                              Table 4.8: Sequence variables for terminals

    Name              Unit      Description
    I0 i              kA        Interrupting Zero-Sequence Current, Magnitude
    I1 i              kA        Interrupting Positive-Sequence Current, Magnitude
    I2 i              kA        Interrupting Negative-Sequence Current, Magnitude

                              Table 4.9: Sequence variables for terminals

    Name              Unit      Description
    Z0 m              Ω         Momentary Zero-Sequence Impedance, Magnitude
    Z1 m              Ω         Momentary Positive-Sequence Impedance, Magnitude
    Z2 m              Ω         Momentary Negative-Sequence Impedance, Magnitude
<!-- p.47 -->

## 5 DC Short-Circuit

The short-circuit analysis of the DC networks could be performed using the approach described
either in the IEC 61660 standard or ANSI/IEEE 946 guideline. Both methods are for the DC
voltages up to 1000 Volts, but for the users convenience P owerF actory scope is extended
beyond that limit.

### 5.1 IEC 61660

The common understanding of the calculation method and resulting variables could be investi-
gated in the corresponding IEC publications [7] and [8].

#### 5.1.1 Result Variables for Terminals

5.1.1.1     Short-Circuit Current and Derived Values

Table 5.1: Variables for short-circuit current and derived values at d.c. terminals with fault
location

    Name              Unit        Description
    Ik                kA          Quasi Steady-State Short-Circuit Current
    Ik t              kA          Total Short-Circuit Current w.r.t Tk
    ip                kA          Peak Short-Circuit Current
    Uf                V           Fault Voltage
    Upref             V           Pre-fault Voltage
    Req               Ω           Equivalent System Resistance
    Leq               mH          Equivalent System Inductance
    tp                ms          Time to Peak
    tau1              ms          τ1 , Rise-Time Constant
    tau2              ms          τ2 , Decay-Time Constant

The total short-circuit current i(t) is found by superimposing the time functions of the currents
from the different sources i(t)j , for the fault duration Tk :
                                                                 −t
                                            m
                                            X             1 − e τ1j
                                  i(t)1 =         ipj ·         −tpj    , 0 <= t <= tpj           (103)
                                            j=1           1−e   τ1j

                                  m
                                  X                         −(t−tpj )

                        i(t)2 =         ipj · [(1 − pj )e     τ2j
                                                                        + pj ], tpj <= t <= T k   (104)
                                  j=1

                                                  i(t) = i(t)1 + i(t)2                            (105)
where:

pj is the ratio Ikj /ipj
i(t) is the total short-circuit current
j is the number of voltage sources

m is the number of sources
<!-- p.48 -->

Tk is the short-circuit duration.

             Table 5.2: Variables for short-circuit voltages at d.c. non-faulted terminals

    Name              Unit      Description
    Uf                V         Fault Voltage

#### 5.1.2 Result Variables for Branches

5.1.2.1     Short-Circuit Current and Derived Values of Sources

The total fault current consists of the contributing partial fault currents from different sources,
such as: rectifier (ElmRec, ElmRecmono), lead-acid battery (ElmBattery, ElmBatterybi, ElmDcu,ElmDcubi),
capacitor (ElmShnt) and motor (ElmDcm). Each current source contributing the total fault cur-
rent is considered to be the partial short-circuit current source.

          Table 5.3: Variables for short-circuit currents and derived values for the rectifier

    Name              Unit      Description
    Ik                kA        IkD , Quasi Steady-State Short-Circuit Current
    IkDi              kA        IkD , Quasi Steady-State Short-Circuit Current without correction
                                factor σD
    ik t              kA        Partial Short-Circuit Current w.r.t Tk(s)
    ip                kA        ipD , Peak Short-Circuit Current
    ipi               kA        ipD , Peak Short-Circuit Current without correction factor σD
    sigmaD                      σD , Correction Factor
    lambda                      λD , Factor for the calculation of the Quasi Steady-State Short-
                                Circuit Current
    kaD                         κD , Factor for the calculation of the Peak Short-Circuit Current
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    Un                V         AC Voltage
    UdcD              V         DC Voltage
    cvf                         Voltage Factor, c
    Zn                Ω         ZN , impedance of the three-phase a.c.
    Rbr               Ω         RDBr , Branch (Path) Resistance
    Lbr               mH        LDBr , Branch (Path) Inductance
    rnxn                        Ratio RN /XN
    rbrrn                       Ratio RDBr /RN
    lbrln                       Ratio LDBr /LN
    tpD               ms        tp , Time to Peak
    tau1D             ms        τ1D , Rise-Time Constant
    tau2D             ms        τ2D , Decay-Time Constant,

The calculated quasi steady-state short-circuit current, IkD is the output from the rectifier:
                                            √
                                          3 2 cUN          UrT LV
                              IkD = λD ·        ·√       ·                                    (106)
                                            π       3ZN UrT HV
And the peak short-circuit current ppD is:

                                                ipD = κD · IkD                                   (107)

Other quantities could be obtained as described in [7] and [8].
<!-- p.49 -->

    Table 5.4: Variables for short-circuit currents and derived values for the lead-acid battery

    Name              Unit      Description
    Ik                kA        IkB , Quasi Steady-State Short-Circuit Current
    IkBi              kA        IkB , Quasi Steady-State Short-Circuit Current without correction
                                factor σB
    ik t              kA        Partial Short-Circuit Current w.r.t Tk
    ip                kA        ipB , Peak Short-Circuit Current
    ipi               kA        ipB , Peak Short-Circuit Current without correction factor σB
    sigmaB                      σB , Correction Factor
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    Eb                V         EB , Operational Voltage
    Rbr               Ω         RBBr , Branch (Path) Resistance
    Lbr               mH        LBBr , Branch (Path) Inductance
    tpB               ms        tpB , Time to Peak
    tau1B             ms        τ1B , Rise-Time Constant
    tau2B             ms        τ2B , Decay-Time Constant,

The calculated quasi steady-state short-circuit current, IkB is the output from the battery 1 s
after the fault occurred:
                                               0.95EB
                                     IkB =                                                (108)
                                           RBBr + 0.1RB
And the peak short-circuit current ipB is:
                                                          EB
                                                 ipB =                                          (109)
                                                         RBBr
Other quantities could be obtained as described in [7] and [8].

        Table 5.5: Variables for short-circuit currents and derived values for the capacitor

    Name              Unit      Description
    Ik                kA        IkC , Quasi Steady-State Short-Circuit Current
    ik t              kA        Partial Short-Circuit Current w.r.t Tk
    ip                kA        ipC , Peak Short-Circuit Current
    ipi               kA        ipC , Peak Short-Circuit Current without correction factor σC
    sigmaC                      σC , Correction Factor
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    Ec                V         EC , Capacitor Voltage before the fault
    k1C                         k1C , Factor for the calculation of the Rise-Time Constant
    k2C                         k2C , Factor for the calculation of the Decay-Time Constant
    kaC                         κC , Factor for the calculation of the Peak Short-Circuit Current
    omegaC            Hz        ω0 , Undamped Natural Angular Frequency
                                1
    deltainv                    δ , Decay Coefficient, reciprocal
    delta                       δ, Decay Coefficient
    Rbr               Ω         RCBr , Branch (Path) Resistance
    Lbr               mH        LCBr , Branch (Path) Inductance
    tpC               ms        tpC , Time to Peak
    tau1C             ms        τ1C , Rise-Time Constant
    tau2C             ms        τ2C , Decay-Time Constant,

The quasi steady-state short-circuit current does not contribute the total fault current, or the
output from the capacitor is zero:
                                           IkC = 0                                         (110)
<!-- p.50 -->

And the peak short-circuit current ipC is:

                                                             EC
                                              ipC = κC ·                                        (111)
                                                            RCBr
Other quantities could be obtained as described in [7] and [8].

Table 5.6: Variables for short-circuit currents and derived values for the DC motor with indepen-
dent excitation

    Name              Unit      Description
    Ik                kA        IkM , Quasi Steady-State Short-Circuit Current
    ik t              kA        Partial Short-Circuit Current w.r.t Tk
    ip                kA        ipM , Peak Short-Circuit Current
    ipi               kA        ipM , Peak Short-Circuit Current without correction factor σC
    sigmaM                      σM , Correction Factor
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    ugn               V         UrM , Rated Voltage
    tauM              ms        τM , Armature Time Constant
    tauMec            ms        τM ec , Mechanical Time Constant
    tauF              ms        τF , Field Circuit Time Constant
    LffLof                      Inductance Ratio LL0FF
    k1m                         k1M , Factor when τM ec >= 10τF
    k2m                         k2M , Factor when τM ec >= 10τF
    k3m                         k3M , Factor when τM ec < 10τF
    k4m                         k4M , Factor when τM ec < 10τF
    kaM                         κM , Factor for the calculation of the Peak Short-Circuit Current
    omega             Hz        ω0 , Undamped Natural Angular Frequency
                                1
    deltainv          ms        δ , Decay Coefficient, reciprocal
    delta             Hz        δ, Decay Coefficient
    Rbr               Ω         RM Br , Branch (Path) Resistance
    Lbr               mH        LM Br , Branch (Path) Inductance
    tpM               ms        tpM , Time to Peak
    tau1M             ms        τ1M , Rise-Time Constant
    tau2M             ms        τ2M , Decay-Time Constant,

The calculated quasi steady-state short-circuit current, IkM is the output from the motor if the
rotor speed n remains constant during the fault event:

                                      LF UrM − IrM RM
                             IkM =        ·           , n = nn = const.                         (112)
                                      L0F   RM Br
The quasi steady-state short-circuit current does not contribute the total fault current, or the
output from the motor is zero in case the rotor speed n reduces to zero during the fault event:

                                               IkM = 0, n− > 0                                  (113)

And the peak short-circuit current ipM is:

                                                       UrM − IrM RM
                                        ipM = κM ·                                              (114)
                                                          RM Br
Other quantities could be obtained as described in [7] and [8].
<!-- p.51 -->

5.1.2.2     Short-Circuit Current in Lines

                   Table 5.7: Variables for short-circuit currents flowing d.c. lines

    Name              Unit      Description
    Ik                kA        Quasi Steady-State Short-Circuit Current

### 5.2 ANSI/IEEE 946

The common understanding of the calculation method and resulting variables could be inves-
tigated in the corresponding IEEE publications [12] and in the relatively old General Electric
guideline book [6].

#### 5.2.1 Result Variables for Terminals

5.2.1.1     Short-Circuit Current and Derived Values

Table 5.8: Variables for short-circuit current and derived values at d.c. terminals with fault
location

    Name              Unit      Description
    Ik                kA        IT , Quasi Steady-State Short-Circuit Current, also Total Short-
                                Circuit Current
    ip                kA        Peak Short-Circuit Current
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    Req               Ω         Equivalent System Resistance
    Leq               mH        Equivalent System Inductance
                                di
    RR                kA/s      dt , Rate of Rise of total current
    Tn                ms        TT , Time Constant for total current

The total short-circuit current IT is found by superimposing the time functions of the currents
from the different sources Ij :
                                                 m
                                                 X
                                           IT =     Ij                                    (115)
                                                         j=1

where:

IT is the total short-circuit current
Ij is the individual source short-circuit current
j is the number of voltage source
m is the number of sources

Other quantities could be obtained as described in [2] and [12].

             Table 5.9: Variables for short-circuit voltages at d.c. non-faulted terminals

    Name              Unit      Description
    Uf                V         Fault Voltage
<!-- p.52 -->

#### 5.2.2 Result Variables for Branches

5.2.2.1     Short-Circuit Current and Derived Values of Sources

The total fault current consists of the contributing partial fault currents from different sources,
such as: rectifier (ElmRec, ElmRecmono), lead-acid battery (ElmBattery, ElmBatterybi, ElmDcu,ElmDcubi)
and motor (ElmDcm). Each current source contributing the total fault current is considered to
be the partial short-circuit current source.

          Table 5.10: Variables for short-circuit currents and derived values for the rectifier

    Name              Unit      Description
    Ik                kA        Ik, Quasi Steady-State Short-Circuit Current
    Ide               kA        Ide , Sustained short-circuit current (Ik)
    ip                kA        Idp , Peak Short-Circuit Current
    iip               kA        Iip , Peak Short-Circuit Current (Instantaneous value)
    Ed                          ED , Rated DC Voltage
    Id                          ID , Rated DC Current
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    zc                pu        zc , Total a.c. impedance, Commutation impedance
    Zc                Ω         Zc , Total a.c. impedance, Commutation impedance
    Rc                Ω         RC , Total a.c. Resistance, Commutation resistance
    Xc                Ω         XC , Total a.c. Reactance, Commutation reactance
    Zrec              Ω         ZR , Equivalent Rectifier Impedance
    Rrec              Ω         RR , Equivalent Rectifier Resistance
    Lrec              H         LR , Equivalent Rectifier Inductance
    Rbr               Ω         RD , Branch (Path) Resistance, d.c. system resistance
    Lbr               mH        LD , Branch (Path) Inductance, d.c. system inductance
    RR                kA/s      RRdc , Rate of Rise of current
    k1                          K1 , Peak Short-Circuit Current Factor
    k2                          K2 , Sustained Short-Circuit Current Factor
    k3                          K3 , Reactance Constant for determining K1
    k4                          K4 , Reactance Constant for determining K1
    Tr                ms        TR , Time Constant
    Ede               V         Ede , Rectifier terminal fault voltage
    Eda               V         Eda , Assumed rectifier terminal fault voltage

The calculated sustained short-circuit current, Ide is the output from the rectifier:
                                                         ED
                                               Ide =                                              (116)
                                                       RR + RD
And the peak short-circuit current Idp is:

                                                 Idp = K1 · Ide                                   (117)

Other quantities could be obtained as described in [12] and [4].
<!-- p.53 -->

    Table 5.11: Variables for short-circuit currents and derived values for the lead-acid battery

    Name              Unit      Description
    Ik                kA        IkB , Quasi Steady-State Short-Circuit Current
    ip                kA        IpB , Peak Short-Circuit Current
    Ic                A         Ic , Available Short-Circuit Current at Cell Terminal
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    Eb                V         EB , Operational Voltage
    Rbr               Ω         RC , Branch (Path) Resistance
    Lbr               mH        LC , Branch (Path) Inductance
    Rb                Ω         RB , Battery Resistance
    Lb                mH        LB , Battery Inductance
    Tb                ms        τB , Time Constant
    Tbp               ms        τpB , Time Constant for the peak current
    tbp               ms        TB , Time to Peak (5 · τpB )
    RR                kA/       RRB , Rate of Rise

The maximum short-circuit current, IB is the output from the battery:
                                                        EB
                                               IB =                                           (118)
                                                      RB + RC
With the equal peak short-circuit current IpB :
                                                   IpB = IB                                   (119)
Other quantities could be obtained as described in [12] and [5].

Table 5.12: Variables for short-circuit currents and derived values for the DC motors and gener-
ators

    Name              Unit      Description
    Ik                kA        IkM , Quasi Steady-State Short-Circuit Current
    Irtd              kA        Ia , Rated Machine Current
    ip                kA        Ia′ , Peak Short-Circuit Current
    sigma             1/s       σa , Armature Circuit Decrement Factor
    sigmaf            1/s       σf , Field Circuit Decrement Factor
    emf0              pu        e0 , Internal emf prior to short-circuit
    Uf                V         Fault Voltage
    Upref             V         Pre-fault Voltage
    ugn               V         V1 , Rated Machine Voltage
    Ras               Ω         Rd′ , Transient resistance´
    Lpa               H         L′a , Armature Circuit Unsaturated Inductance
    Rbr               Ω         RBr , Branch (Path) Resistance
    Lbr               mH        LBr , Branch (Path) Inductance
    Tm                ms        TM , Time Constant
    RR                kA/s      RRM , Rate of Rise

The calculated quasi steady-state short-circuit current, IkM is the output from the dc machine:
                                                     e0
                                        IkM = Ia ·                                        (120)
                                                     rbr
And the peak short-circuit current I′a is:
                                                               e0
                                                  Ia′ = Ia ·                                  (121)
                                                               rd′
Other quantities could be obtained as described in [12] and [3].
<!-- p.54 -->

5.2.2.2    Short-Circuit Current in Lines

                   Table 5.13: Variables for short-circuit currents flowing d.c. lines

    Name              Unit      Description
    Ik                kA        Quasi Steady-State Short-Circuit Current
<!-- p.55 -->

## 6 References

 [1] Engineering Recommendation G74 Issue 2 Procedure to meet the requirements on IEC
     60909 for the calculation of short-circuit currents in three-phase AC power systems. Stan-
     dard, Energy Networks Association, 2020.
 [2] GE. D-c System Short-circuit Current Calculations. GE, 1956.

 [3] GE. Short-circuit Characteristics of D-c Motors and Generators. GE, 1956.
 [4] GE. Short-circuit Characteristics of Electronic Power Converters. GE, 1956.
 [5] GE. Short-circuit Characteristics of Lead-acid Storage Batteries. GE, 1956.
 [6] GE. Industrial Power Systems Data Book. GE, 1964.

 [7] IEC. Short-circuit currents in d.c. auxiliary installations in power plants and substations,
     part 1: Calculation of short-circuit currents, 1997.
 [8] IEC. Short-circuit currents in d.c. auxiliary installations in power plants and substations,
     part 3: Example of calculations, 2000.

 [9] Short-circuit currents in three-phase a.c. systems. Standard, International Electrotechnical
     Commission (IEC), 2001.
[10] Short-circuit currents in three-phase a.c. systems. Standard, International Electrotechnical
     Commission (IEC), 2016.

[11] IEEE violet Book: 551 IEEE Recommended Practice for Calculating Short-Circuit Currents
     in Industrial and Commercial Power Systems. Standard, IEEE, 2006.
[12] IEEE SA. IEEE recommended practice for the design of dc power systems for stationary
     applications, 2020.
