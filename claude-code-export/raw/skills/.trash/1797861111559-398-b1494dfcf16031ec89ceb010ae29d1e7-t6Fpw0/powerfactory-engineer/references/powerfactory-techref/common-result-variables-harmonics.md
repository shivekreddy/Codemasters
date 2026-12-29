# PowerFactory 2025 Technical Reference: Common Result Variables for Terminals and Elements

Source: `TechRef_CommonResultVariables_Harmonics.pdf`, DIgSILENT PowerFactory 2025, 74 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Calculation Considering Only Non-IEC Harmonic Sources (p.4)
  - 2.1 Balanced Calculation (p.4)
    - 2.1.1 Branch Monitor Variables (p.4)
    - 2.1.2 Bus Monitor Variables (p.8)
  - 2.2 Unbalanced Calculation (p.12)
    - 2.2.1 Branch Monitor Variables (p.12)
    - 2.2.2 Bus Monitor Variables (p.25)
- 3 Calculation Considering IEC Harmonic Sources (p.37)
  - 3.1 Balanced Calculation (p.37)
    - 3.1.1 Branch Monitor Variables (p.37)
    - 3.1.2 Bus Monitor Variables (p.41)
  - 3.2 Unbalanced Calculation (p.45)
    - 3.2.1 Branch Monitor Variables (p.45)
    - 3.2.2 Bus Monitor Variables (p.58)
- 4 Calculation Considering IEC Flicker Sources (p.70)
  - 4.1 Balanced and Unbalanced Calculations (p.71)
- 5 Frequency Dependent Mutual Data (p.72)
- 6 Frequency Dependent Network Equivalent Data (p.73)
- 7 References (p.74)

---
<!-- p.4 -->

## 1 General Description

The Harmonic Load Flow calculation in PowerFactory provides users with a multitude of result
(or ‘monitor’) variables to choose from. The calculation of these variables in PF is described in
this document, for three phase systems, considering harmonic sources defined as ‘IEC’ (see
[2]) and ‘non-IEC’.

## 2 Calculation Considering Only Non-IEC Harmonic Sources

### 2.1 Balanced Calculation

#### 2.1.1 Branch Monitor Variables

Table 2.1 provides the basic nomenclature used throughout this section.

                                         Table 2.1: Nomenclature

    Name           Unit    Description

    fk             Hz      Frequency of harmonic order k

    fout           Hz      Output frequency specified by user in Harmonic Load Flow Command
                           (parameter name: ifshow)

    i(fk )         p.u.    Complex harmonic current at frequency of harmonic order k (all p.u.
                           values are based on Ir )

    u(fk )         p.u.    Complex harmonic voltage at frequency of harmonic order k (all p.u.
                           values are based on the rated voltage of the element Ur )

    I(fk )         A       Complex harmonic current, at frequency of harmonic order k

    U (fk )        kV      Complex harmonic voltage, at frequency of harmonic order k

    Ir             A       Rated current of element

    Ur             kV      Rated voltage of element

    imax           p.u.    Maximum current of element, based on Ir

    tif (fk )      -       Telephone influence factor (according to IEEE) at frequency of harmonic
                           order k
<!-- p.5 -->

2.1.1.1       Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected Output Frequency, fout :

Intermediate variables:
     √
  S = 3 · U · I∗                  Complex power in kVA

Monitor variables:
    i = |i|                       Current magnitude in p.u. based on rated current Ir

    I = i · Ir                    Current magnitude in A

    I1 = I                        Positive sequence current magnitude in A

    I1 = 0                        Positive sequence current magnitude in A, for harmonic or-
                                  ders 5, 11, 17, 23,. . .

    I2 = I                        Negative sequence current magnitude in A, for harmonic or-
                                  ders 5, 11, 17, 23,. . .

    I2 = 0                        Negative sequence current magnitude in A

    phiui = ϕS                    Angle between voltage and current in deg

    phii = ϕi                     Current angle, absolute in deg

    P = ℜ(S)                      Active power in kW

    Q = ℑ(S)                      Reactive power in kvar

    S = |S|                       Apparent power in kVA

    cosphi = PS                   Power factor

Calculation variables:

The following calculation variables are available for lines, transformers and series compensa-
tion:

    Losses = Re(S)                        Losses in kW

    loading = imax /inom · 100            Loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element considering
derating factor of lines, rating factor of transformers, ... and thermal rating objects. For details,
see corresponding technical reference of the element.

The following calculation variable is available for machines (static generator, asynchronous ma-
chine and synchronous machine):
<!-- p.6 -->

    loading = S/Sn · 100                         Loading in %, where Sn is the total apparent nominal
                                                 power in MVA.

2.1.1.2      Monitor Variables Considering All Frequencies

The following variables are calculated considering all frequencies, fk :

Intermediate variables:
    i(fk ) = |i(fk )|                      Current magnitude in p.u. based on rated current Ir
               √
    S(fk ) =       3 · U (fk ) · I(fk )∗   Complex power in kVA

    P (fk ) = Re(S(fk ))                   Active power in kW

Monitor variables:

    HD = i(fout )
          i(f1 ) · 100                     Harmonic distortion, current in %; based on fundamental fre-
                                           quency values

    HD = i(fout ) · 100                    Harmonic distortion, current in %; based on rated current Ir

    HF = i(fout )
          irms · 100                       Harmonic factor, current in %

               qP
                      n         2
    Irms =            k≥1 i(fk ) · Ir /1000             Current, RMS in kA, where n is largest harmonic
                                                        order number of all harmonic sources

    irms = Irms·1000
              Ir                                        Current, RMS in p.u. based on rated current Ir
                        p
    T HD = i(f11 ) ·     irms2hmax − i(f1 )2 · 100      Total harmonic distortion, current in %; based on
                                                        fundamental frequency values
               p
    T HD =      irms2hmax − i(f1 )2 · 100               Total harmonic distortion, current in %; based on
                                                        rated current Ir

             1
                        p
    T HF = irms ·           irms2hmax − i(f1 )2 · 100   Total harmonic factor, current in %

where
                                                           v
                                                           uhmax
                                                           uX
                                                irmshmax = t     i(fk )2
                                                                k≥1

is the current, RMS value in p.u. based on rated current Ir , but the harmonic order k is limited
by the max. harmonic order hmax at page Advanced Option of the harmonic load flow command.
<!-- p.7 -->

           Pn
    TP =       k≥1 P (fk )                            Total active power in MW, where n is largest har-
                                                      monic order number of all harmonic sources
           √
    TS =       Irms2 · U rms2 · 3                     Total apparent
                                                               qP power in MVA, where
                                                                   n           2
                                                      U rms =      k≥1 |u(fk )| · Ur

           √
    TQ =       T S2 − T P 2                           Total reactive power in Mvar

    T cosphi = TT PS                                  Total power factor
           qP
                 n            2        2
    IT =         k≥1 tif (fk ) · i(fk ) · Ir /1000    IT-product in kA, where n is largest harmonic order
                                                      number of all harmonic sources
                       Pn
    T AD = i(f11 ) ·    k≥1 [i(fk ) − i(f1 )] · 100   Total arithmetic distortion in %, where n is largest
                                                      harmonic order number of all harmnonic sources
<!-- p.8 -->

Calculation variables:

The following calculation variables are available for lines, transformers, series compensation:
               Pn
 LossesT ot = h≥1 Losses                    Total losses, including the fundamental in kW, where
                                            h is the harmonic order, where n is largest harmonic
                                            order number of all harmonic sources
                       Pn
    LossesHrm =           h>1 Losses                  Harmonic losses in kW

    loadingT ot = irmsmax /inom · 100                 Total loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element.

#### 2.1.2 Bus Monitor Variables

Table 2.2 provides the basic nomenclature used throughout this section.

                                          Table 2.2: Nomenclature

    Name           Unit       Description

    fk             Hz         Frequency of harmonic order k

    fout           Hz         Output frequency specified by user in Harmonic Load Flow Command
                              (parameter name: ifshow)

    u(fk )                    Complex harmonic voltage at frequency of harmonic order k

    u(fk )         p.u.       Voltage magnitude at frequency of harmonic order k

    Unom           kV         Nominal voltage of the busbar

    ϕinitial       deg        Initial voltage angle

    Z              Ω          Short-circuit impedance (positive or negative sequence, depending on
                              the sequence characteristic of the harmonic order). In the balanced
                              Frequency Sweep, it is the positive sequence impedance.

    Z nc           Ω          Short-circuit impedance without capacitive effects (only available for the
                              Frequency Sweep calculation)

2.1.2.1        Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :
<!-- p.9 -->

    R = Re (Z)                    Network resistance in Ω

    X = Im (Z)                    Network reactance in Ω

    Z = |Z|                       Network impedance magnitude in Ω

    phiz = ϕZ                     Network impedance angle in deg

    u = |u|                       Voltage magnitude in p.u.

    upc = u · 100                 Voltage magnitude in %

    du = upc − 100                Voltage deviation in %

    u1 = u                        Voltage magnitude in p.u.

    u1 = 0                        Voltage magnitude in p.u., for orders 5, 11, 17, 23,. . . ,

    u1pc = u1 · 100               Voltage magnitude in %
                  √
    U = u · Unom / 3              Line-ground voltage magnitude in kV

    U l = u · Unom                Line-line voltage magnitude in kV

    phiu = ϕu                     Voltage angle in deg

    phiurel = ϕu − ϕinitial       Voltage, relative angle in deg

    u2 = u                        Negative sequence voltage in p.u., for orders 5, 11, 17, 23,
                                  ...,

    u2 = 0                        Negative sequence voltage in p.u.

and the following quantities for the short-circuit impedance without capacitive effects (Znc ). The
quantities are only available for the Frequency Sweep calculation when one of the following
calculation variables is selected for recording, otherwise the value is set to zero.

    Rnc = Re (Z nc )              Network resistance (without C) in Ω

    Xnc = Im (Z nc )              Network reactance (without C) in Ω

    Znc = |Z nc |                 Network impedance magnitude (without C) in Ω

    phiznc = ϕZ nc                Network impedance angle (without C) in deg
<!-- p.10 -->

2.1.2.2     Monitor Variables Considering All Frequencies

The following variables are calculated considering all frequencies, fk :

Intermediate variables:

    u(fk ) = |u(fk )|                  Voltage magnitude in p.u.

Monitor variables:
         qP
             n         2
 urms =      k≥1 u(fk )                RMS value of voltage in p.u., where n is largest harmonic or-
                                       der number of all harmonic sources

    HD = u(fout )
          u(f1 ) · 100                 Harmonic distortion in %; based on fundamental frequency
                                       values

    HD = u(fout ) · 100                Harmonic distortion in %; Based on nominal voltage

    HF = u(fout )
          urms · 100                   Harmonic factor in %

                      p
    T HD = u(f1 1 )       urms2hmax − u(f1 )2 · 100   Total harmonic distortion in %; based on fundamental
                                                      frequency values
             p
    T HD =    urms2hmax − u(f1 )2 · 100               Total harmonic distortion in %; based on nominal volt-
                                                      age

             1
                      p
    T HF = urms        urms2hmax − u(f1 )2 · 100      Total harmonic factor in %

where
                                                        v
                                                        uhmax
                                                        uX
                                             urmshmax = t     u(fk )2
                                                            k≥1

is the voltage, RMS value in p.u. based on nominal voltage , but the harmonic order k is limited
by the max. harmonic order hmax at page Advanced Option of the harmonic load flow command.
<!-- p.11 -->

    U lrms = urms · Unom                                     RMS value of line-line voltage in kV
                         √
    U rms = urms · Unom / 3                                  RMS value of line-ground voltage in kV
                        hP                       i
                           n
    T AD = u(f1 1 ) ·      k≥1 u(fk ) − u(f1 )       · 100   Total arithmetic distortion in %, where n is largest
                                                             harmonic order number of all harmonic sources
                   qP
             1            n            2         2
    T IF = urms           k≥1 tif (fk ) · u(fk )             Telephone interference factor, where n is largest
                                                             harmonic order number of all harmonic sources
               Pn
    uasum =       k≥1 |u(fk )|                               Arithmetic voltage sum in p.u., where n is largest
                                                             harmonic order number of all harmonic sources
                 pPn
    urmsint =                        2                       RMS value of integer harmonics in p.u., where n
                        k=2 u(fk )
                                                             is largest harmonic order number of all harmonic
                                                             sources
                   Pn
    uasumint =          k=2 u(fk )                           Arithmetic sum of integer harmonics in p.u., where
                                                             n is largest harmonic order number of all harmonic
                                                             sources

    T HDint = T HD                                           Total harmonic distortion in %, integer orders

    T HDnint = 0                                             Total harmonic distortion in %, non-integer orders

    T ADint = T AD                                           Arithmetic distortion in %, integer orders

    T ADnint = 0                                             Arithmetic distortion in %, non-integer orders
<!-- p.12 -->

### 2.2 Unbalanced Calculation

#### 2.2.1 Branch Monitor Variables

Table 2.3 provides the basic nomenclature used throughout this section.

                                          Table 2.3: Nomenclature

    Name               Unit       Description

    fk                 Hz         Frequency at harmonic order k

    fout               Hz         Output frequency specified by user in Harmonic Load Flow Com-
                                  mand (parameter name: ifshow)

    ia (fk )           p.u.       Complex harmonic current for phase A, at frequency of harmonic
                                  order k (all p.u. values are based on Ir ). Similar nomenclature
                                  follows for other phases.

    ua (fk )           p.u.       Complex harmonic voltage in p.u. for phase B, at frequency of
                                  harmonic order k (all p.u. values are based on the rated volt-
                                  age of the element Ur ). Similar nomenclature follows for other
                                  phases.

    I a (fk )          A          Complex harmonic current for phase A, at frequency of harmonic
                                  order k. Similar nomenclature follows for other phases.

    U a (fk )          kV         Complex harmonic voltage for phase A, at frequency of harmonic
                                  order k. Similar nomenclature follows for other phases.

    i0 (fk )           p.u.       Complex zero sequence current, at frequency of harmonic order
                                  k.

    u0 (fk )           p.u.       Complex zero sequence voltage, at frequency of harmonic order
                                  k.

    i:A(fk )           p.u.       Current magnitude at frequency of harmonic order k. Similar
                                  nomenclature follows for other phases.

    i0(fk )            p.u.       Zero sequence current magnitude at frequency of harmonic or-
                                  der k. Similar nomenclature follows for positive and negative se-
                                  quence currents.

    Ir                 A          Rated current of element

    Ur                 kV         Rated voltage of element

    tif (fk )                     Telephone influence factor (according to IEEE) at frequency of
                                  harmonic order k.
<!-- p.13 -->

2.2.1.1      Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Intermediate variables:
    S a = U a · I ∗a              Complex power in kVA
    S b = U b · I ∗b
    S c = U c · I ∗c
    S n = U n · I ∗n

Monitor variables:
    i:A = |ia |                   Phase currents in p.u. based on rated current Ir
    i:B = |ib |
    i:C = |ic |
    i:N = |in |

    I:A = i:A · Ir                Phase currents in A
    I:B = i:B · Ir
    I:C = i:C · Ir
    I:N = i:N · Ir

    phiui:A = ϕS a                Angle between voltage and current in deg
    phiui:B = ϕS b
    phiui:C = ϕS c
    phiui:N = ϕS n

    phii:A = ϕia                  Current angle, absolute in deg
    phii:B = ϕib
    phii:C = ϕic
    phii:N = ϕin
<!-- p.14 -->

    P :A = Re (S a )                             Active power in kW
    P :B = Re (S b )
    P :C = Re (S c )
    P :N = Re (S n )

    Q:A = Im (S a )                              Reactive power in kvar
    Q:B = Im (S b )
    Q:C = Im (S c )
    Q:N = Im (S n )

    S:A = |S a |                                 Apparent power in kVA
    S:B = |S b |
    S:C = |S c |
    S:N = |S n |

    cosphi:A = PS:A
                 :A
                                                 Power factor

    cosphi:B = PS:B
                 :B

    cosphi:C = PS:C
                 :C

    cosphi:N = PS:N
                 :N

    i0 = 31 (i:A + i:B + i:C)                    Zero sequence current in p.u.

    I0 = i0 · Ir                                 Zero sequence current in A

    phiu0i0 = ϕu0 − ϕi0                          Angle between voltage and current in zero se-
                                                 quence system in deg

    i1 = 31 i:A + a · i:B + a2 · i:C             Positive sequence current in p.u., where a = ̸ 120◦
                                       

    I1 = i1 · Ir                                 Positive sequence current in A

    phiu1i1 = ϕu1 − ϕi1                          Angle between voltage and current in positive se-
                                                 quence system in deg
<!-- p.15 -->

    i2 = 13 i:A + a2 · i:B + a · i:C
                                              
                                                  Negative sequence current in p.u.

    I2 = i2 · Ir                                  Negative sequence current in A

    phiu2i2 = ϕu2 − ϕi2                           Angle between voltage and current in negative se-
                                                  quence system in deg
                   hP                    i
    P sum = Re         x=[a,b,c,n] S x            Active power in kW
                   hP                     i
    Qsum = Im           x=[a,b,c,n] S x           Reactive power in kvar

               P
    Ssum =         x=[a,b,c,n] S x                Apparent power in kVA

    cosphisum = PSsum
                  sum
                                                  Power factor

             i2
    ubf ac = i1                                   Unbalance factor

Calculation variables:

The following calculation variables are available for lines:

    LossesP h:A = Re(S a )                        Losses in kW
    LossesP h:B = Re(S b )
    LossesP h:C = Re(S c )
    LossesP h:N = Re(S n )
               P
    Losses =       x=[A,B,C,N ] LossesP h:x       Losses in kW

The following calculation variables are available for lines, transformers and series compensa-
tion:
    loadingP h:A = i:Amax /inom · 100             Loading in %
    loadingP h:B = i:Bmax /inom · 100
    loadingP h:C = i:Cmax /inom · 100
    loadingP h:N = i:Nmax /inom · 100

    loading = imax /inom · 100                    Loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element considering
derating factor of lines, rating factor of transformers, ... and thermal rating objects. For details,
see corresponding technical reference of the element.

The following calculation variable is available for machines (static generator, asynchronous ma-
chine and synchronous machine):

    loading = S/Sn · 100                          Loading in %, where Sn is the total apparent nominal
                                                  power in MVA.
<!-- p.16 -->

2.2.1.2       Monitor Variables Considering All Frequencies

The following monitor variables are calculated considering all frequencies fk :

Intermediate variables:
    i:A(fk ) = |ia (fk )|                                  Current magnitude in p.u. based on rated current Ir
    i:B(fk ) = |ib (fk )|
    i:C(fk ) = |ic (fk )|
    i:N (fk ) = |in (fk )|

    S a (fk ) = U a (fk ) · I a (fk )∗                     Complex power in kVA
    S b (fk ) = U b (fk ) · I b (fk )∗
    S c (fk ) = U c (fk ) · I c (fk )∗
    S n (fk ) = U n (fk ) · I n (fk )∗

    P :A(fk ) = Re(S a (fk ))                              Active power in kW
    P :B(fk ) = Re(S b (fk ))
    P :C(fk ) = Re(S c (fk ))
    P :N (fk ) = Re(S n (fk ))

    i0(fk ) = 13 (ia (fk ) + ib (fk ) + ic (fk ))                      Zero sequence current in p.u. based
                                                                       on rated current Ir

    i1(fk ) = 13 i:A(fk ) + a · i:B(fk ) + a2 · i:C(fk )
                                                               
                                                                        Positive sequence current in p.u.
                                                                        based on rated current Ir , where a =
                                                                       ̸ 120◦

    i2(fk ) = 13 ia (fk ) + a2 · ib (fk ) + a · ic (fk )
                                                           
                                                                       Negative sequence current in p.u.
                                                                       based on rated current Ir

    i0(fk ) = |i0(fk )|                                    Zero sequence current magnitude in p.u. based on
                                                           rated current Ir
    i1(fk ) = |i1(fk )|                                    Positive sequence current magnitude in p.u. based
                                                           on rated current Ir
    i2(fk ) = |i2(fk )|                                    Negative sequence current magnitude in p.u. based
                                                           on rated current Ir
<!-- p.17 -->

Monitor variables:
          qP
               n           2
 irms:A =      k≥1 i:A(fk )               Phase currents, RMS value in p.u. based on rated cur-
                                          rent Ir , where n is largest harmonic order number of all
                                          harmonic sources
               qP
                    n            2
    irms:B =        k≥1 i:B(fk )

               qP
                  n                2
    irms:C =        k≥1 i:C(fk )

               qP
                 n               2
    irms:N =        k≥1 i:N (fk )

    Irms:A = irms:A · Ir /1000            Phase currents, RMS value in kA
    Irms:B = irms:B · Ir /1000
    Irms:C = irms:C · Ir /1000
    Irms:N = irms:N · Ir /1000

    HD:A = i:A(fout )
            i:A(f1 ) · 100                Harmonic distortion in %; based on fundamental frequency
                                          values

    HD:B = i:B(fout )
            i:B(f1 ) · 100

    HD:C = i:C(fout )
            i:C(f1 ) · 100

    HD:N = i:N (fout )
            i:N (f1 ) · 100

    HD:A = i:A(fout ) · 100               Harmonic distortion in %; based on rated current Ir
    HD:B = i:B(fout ) · 100
    HD:C = i:C(fout ) · 100
    HD:N = i:N (fout ) · 100

             i:A(fout )
    HF :A = irms:A(f  1)
                         · 100            Harmonic factor in %

             i:B(fout )
    HF :B = irms:B(f  1)
                         · 100

             i:C(fout )
    HF :C = irms:C(f  1)
                         · 100

             i:N (fout )
    HF :N = irms:N  (f1 ) · 100
<!-- p.18 -->

                1
                         p
    T HD:A = i:A(f1)
                     ·    irmshmax :A2 − i:A(f1 )2 · 100          Total harmonic distortion, current in %;
                                                                  based on fundamental frequency values

                1
                           p
    T HD:B = i:B(f1)
                     ·         irmshmax :B 2 − i:B(f1 )2 · 100

                1
                           p
    T HD:C = i:C(f1)
                     ·         irmshmax :C 2 − i:C(f1 )2 · 100
                           p
    T HD:N = i:N1(f1 ) ·       irmshmax :N 2 − i:N (f1 )2 · 100

               p
    T HD:A =       irmshmax :A2 − i:A(f1 )2 · 100                 Total harmonic distortion, current in %;
                                                                  based on rated current Ir
               p
    T HD:B =    irmshmax :B 2 − i:B(f1 )2 · 100
               p
    T HD:C =       irmshmax :C 2 − i:C(f1 )2 · 100
               p
    T HD:N =       irmshmax :N 2 − i:N (f1 )2 · 100

                 1
                         p
    T HF :A = irms:A ·    irmshmax :A2 − i:A(f1 )2 · 100          Total harmonic factor, current in %

                 1
                           p
    T HF :B = irms:B ·         irmshmax :B 2 − i:B(f1 )2 · 100

                 1
                           p
    T HF :C = irms:C ·         irmshmax :C 2 − i:C(f1 )2 · 100

                 1
                           p
    T HF :N = irms:N ·         irmshmax :N 2 − i:N (f1 )2 · 100

where
                                          v
                                          uhmax
                                          uX
                           irmshmax : x = t     i : x(fk )2       for x = [A,B,C,N ]
                                                k≥1

is the phase current, RMS value in p.u. based on rated current Ir , but the harmonic order k is
limited by the max. harmonic order hmax at page Advanced Option of the harmonic load flow
command.
<!-- p.19 -->

               Pn
    T P :A =       k≥1 P :A(fk )                     Total active power in MW, where n is largest har-
                                                     monic order number of all harmonic sources
               Pn
    T P :B =       k≥1 P :B(fk )

               Pn
    T P :C =       k≥1 P :C(fk )

               Pn
    T P :N =        k≥1 P :N (fk )

               √
    T S:A =        Irms:A2 · U rms:A2                Total apparent
                                                                qPpower in MVA, where
                                                                    n             2
                                                     U rms:A =      k≥1 |ua (fk )| · Ur

           √
    T S:B = Irms:B 2 · U rms:B 2
           √
    T S:C = Irms:C 2 · U rms:C 2
           √
    T S:N = Irms:N 2 · U rms:N 2
           √
    T Q:A = T S:A2 − T P :A2                                              Total reactive power in Mvar
           √
    T Q:B = T S:B 2 − T P :B 2
           √
    T Q:C = T S:C 2 − T P :C 2
           √
    T Q:N = T S:N 2 − T P :N 2

    T cosphi:A = TT PS:A
                      :A
                                                                          Total power factor

    T cosphi:B = TT PS:B
                      :B

    T cosphi:C = TT PS:C
                      :C

    T cosphi:N = TT PS:N
                      :N
<!-- p.20 -->

                         hP                            i
                1           n
    T AD:A = i:A(f1)
                     ·       k≥1 i:A(fk ) − i:A(f1 )          · 100           Arithmetic distortion in %, where n is
                                                                              largest harmonic order number of all
                                                                              harmonic sources
                           hP                             i
                1               n
    T AD:B = i:B(f1)
                     ·          k≥1 i:B(fk ) − i:B(f1 )       · 100
                           hP                          i
                1            n
    T AD:C = i:C(f1)
                     ·       k≥1 i:C(fk ) − i:C(f1 )          · 100
                           hP                               i
                                n
    T AD:N = i:N1(f1 ) ·        k≥1 i:N (fk ) − i:N (f1 )       · 100

              qP
                  n            2          2
    IT :A =       k≥1 tif (fk ) · i:A(fk ) · Ir /1000                         IT-product in kA, where n is largest har-
                                                                              monic order number of all harmonic
                                                                              sources
              qP
                   n            2          2
    IT :B =        k≥1 tif (fk ) · i:B(fk ) · Ir /1000

              qP
                n               2          2
    IT :C =        k≥1 tif (fk ) · i:C(fk ) · Ir /1000

              qP
                   n            2           2
    IT :N =        k≥1 tif (fk ) · i:N (fk ) · Ir /1000

              qP
                n              2
    I0rms =         k≥1 i0(fk ) · Ir /1000                                    Zero sequence current, RMS value in
                                                                              kA, where n is largest harmonic order
                                                                              number of all harmonic sources

    i0rms = I0rms·1000
                Ir                                                            Zero sequence current, RMS value in
                                                                              p.u. based on rated current Ir

               1
                      p
    T HD0 = i0(f 1)
                       i0rms2hmax − i0(f1 )2 · 100            Total harmonic distortion in % (current, zero se-
                                                              quence); based on fundamental frequency values
              p
    T HD0 =       i0rms2hmax − i0(f1 )2 · 100                 Total harmonic distortion in % (current, zero se-
                                                              quence); based on rated current Ir

                1
                      p
    T HF 0 = i0rms     i0rms2hmax − i0(f1 )2 · 100            Total harmonic factor in % (current, zero sequence)

where
                                                        v
                                                        uhmax
                                                        uX
                                            i0rmshmax = t     i0(fk )2
                                                                  k≥1

is the zero sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.
<!-- p.21 -->

              qP
                n              2
    I1rms =         k≥1 i1(fk ) · Ir /1000           Positive sequence current, RMS value in kA, where
                                                     n is largest harmonic order number of all harmonic
                                                     sources

    i1rms = I1rms·1000
                Ir                                   Positive sequence current, RMS value in p.u. based
                                                     on rated current Ir
               1
                      p
    T HD1 = i1(f 1)
                       i1rms2hmax − i1(f1 )2 · 100   Total harmonic distortion in % (current, positive se-
                                                     quence); based on fundamental frequency values
              p
    T HD1 =       i1rms2hmax − i1(f1 )2 · 100        Total harmonic distortion in % (current, positive se-
                                                     quence); based on rated current Ir

                1
                      p
    T HF 1 = i1rms     i1rms2hmax − i1(f1 )2 · 100   Total harmonic factor in % (current, positive se-
                                                     quence)

where
                                                     v
                                                     uhmax
                                                     uX
                                         i1rmshmax = t     i1(fk )2
                                                         k≥1

is the positive sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.

              qP
                n              2
    I2rms =         k≥1 i2(fk ) · Ir /1000           Negative sequence current, RMS value in kA,
                                                     where n is largest harmonic order number of all
                                                     harmonic sources

    i2rms = I2rms·1000
                Ir                                   Negative sequence current, RMS value in p.u.
                                                     based on rated current Ir

               1
                      p
    T HD2 = i2(f 1)
                       i2rms2hmax − i2(f1 )2 · 100   Total harmonic distortion in % (current, nega-
                                                     tive sequence); based on fundamental frequency
                                                     values
              p
    T HD2 =       i2rms2hmax − i2(f1 )2 · 100        Total harmonic distortion in % (current, negative
                                                     sequence); based on rated current Ir

                1
                      p
    T HF 2 = i2rms     i2rms2hmax − i2(f1 )2 · 100   Total harmonic factor in % (current, negative se-
                                                     quence)

where
                                                     v
                                                     uhmax
                                                     uX
                                         i2rmshmax = t     i2(fk )2
                                                         k≥1

is the negative sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.
<!-- p.22 -->

                      i0(fout )
    HD0 = √                                  · 100   Harmonic distortion, zero sequence in %; based
              i0(f1 )2 +i1(f1 )2 +i2(f1 )2
                                                     on fundamental frequency values

                      i1(fout )
    HD1 = √                                  · 100   Harmonic distortion, positive sequence in %
              i0(f1 )2 +i1(f1 )2 +i2(f1 )2

                      i2(fout )
    HD2 = √                                  · 100   Harmonic distortion, negative sequence in %
              i0(f1 )2 +i1(f1 )2 +i2(f1 )2

    HD0 = i0(fout ) · 100               Harmonic distortion, zero sequence in %; based on rated cur-
                                        rent Ir

    HD1 = i1(fout ) · 100               Harmonic distortion, positive sequence in %; based on rated
                                        current Ir

    HD2 = i2(fout ) · 100               Harmonic distortion, negative sequence in %; based on rated
                                        current Ir

    HF 0 = i0(fout )
            i0rms · 100                 Harmonic factor, zero sequence in %

    HF 1 = i1(fout )
            i1rms · 100                 Harmonic factor, positive sequence in %

    HF 2 = i2(fout )
            i2rms · 100                 Harmonic factor, negative sequence in %
<!-- p.23 -->

                P
    T P sum =      x=[A,B,C,N ] T P :x                   Total active power in MW
                P
    T Qsum =        x=[A,B,C,N ] T Q:x                   Total reactive power in Mvar
                p
    T Ssum =     T P sum2 + T Qsum2                      Total apparent power in MVA

    T cosphisum = TT PSsum
                       sum
                                                         Total power factor
                 √
    T HDbal =        T HD12 + T HD22                     Total harmonic distortion in %, excluding zero
                                                         sequence
                 √
    T HDtot =        T HD12 + T HD22 + T HD02            Total harmonic distortion in %, including zero
                                                         sequence

    T ADmx =          max       (T AD:x)                 Arithmetic distortion in %
                 x=[A,B,C,N ]

    T ADint =         max      (T ADint:x)               Arithmetic distortion, integer orders in %,
                 x=[A,B,C,N ]
                                                         where
                                                         T ADint:x
                                                                 =                     
                                                                        n
                                                            1
                                                                        P
                                                         i:x(f1 ) ·          i:x(fk ) − i:x(f1 ) · 100
                                                                                                
                                                                      k≥1
                                                                    integer

    T ADnint =         max      (T ADnint:x)             Arithmetic distortion, non-integer orders in %,
                  x=[A,B,C,N ]
                                                         where
                                                         T ADnint:x
                                                                 =                  
                                                                          n
                                                            1
                                                                          P
                                                         i:x(f1 ) ·               i:x(fk ) · 100
                                                                                          
                                                                       k>1
                                                                    non−integer

    T AD 3 =         max     (T ADint:x)                 Arithmetic distortion in %, harmonic orders:
                x=[A,B,C,N ]
                                                         multiples of three

    T AD 2 =         max     (T ADint:x)                 Arithmetic distortion in %, harmonic orders:
                x=[A,B,C,N ]
                                                         multiples of two

    T HDint =         max       (T HDint:x)      Total harmonic distortion, integer orders in %, where
                 x=[A,B,C,N ]
                                                                 1
                                                                       p
                                                 T HDint:x = i:x(f 1)
                                                                      · irmshmax,int :x2 − i:x(f1 )2 · 100
                                                 (Fundamental frequency values) or
                                                              p
                                                 T HDint:x = irmshmax,int :x2 − i:x(f1 )2 · 100
                                                 (Rated current) and
                                                                   v
                                                                   u hmax
                                                                      P
                                                 irmshmax,int :x = u
                                                                   t      i:x(fk )2
                                                                          k≥1
                                                                        integer
<!-- p.24 -->

    T HDnint =       max        (T HDnint:x)     Total harmonic distortion, non-integer orders in %,
                 x=[A,B,C,N ]
                                                 where                 p
                                                                 1
                                                 T HDnint:x = i:x(f1)
                                                                      · irmshmax,n-int :x2 − i:x(f1 )2 · 100
                                                 (Fundamental frequency values) or
                                                                p
                                                 T HDnint:x = irmshmax,n-int :x2 − i:x(f1 )2 · 100
                                                 (Rated current) and
                                                                     v
                                                                     u                 hmax
                                                                                        P
                                                 irmshmax,n-int :x = ti:x(f1 )2 +                 i:x(fk )2
                                                                     u
                                                                                       k>1
                                                                                    non−integer

    T HD 3 =      max       (T HDint:x)          Total harmonic distortion in %, harmonic orders: multi-
               x=[A,B,C,N ]
                                                 ples of three

    T HD 2 =      max       (T HDint:x)          Total harmonic distortion in %, harmonic orders: multi-
               x=[A,B,C,N ]
                                                 ples of two

    IT mx = max(IT :x)                           IT-Product in kA

Calculation variables:

The following calculation variables are available for lines, transformers and series compensa-
tion:
               Pn P
  LossesT ot = h≥1 x=[A,B,C,N ] Losses:x          Total losses, including the fundamental in kW,
                                                  where h is the harmonic order, where n is
                                                  largest harmonic order number of all har-
                                                  monic sources
                   Pn       P
    LossesHrm =       h>1     x=[A,B,C,N ] Losses:x      Harmonic losses in kW

    loadingT ot = irmsmax /inom · 100                    Total loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element.
<!-- p.25 -->

#### 2.2.2 Bus Monitor Variables

Table2.4 provides the basic nomenclature used throughout this section.

                                        Table 2.4: Nomenclature

    Name               Unit    Description

    fk                 Hz      Frequency of harmonic order k

    fout               Hz      Output frequency specified by user in Harmonic Load Flow Com-
                               mand (parameter name: ifshow)

    ua (fk )           p.u.    Complex harmonic voltage, phase A. Similar nomenclature is used
                               for the other phases.

    ula (fk )          p.u.    Complex line-line voltage, phase A, where ula (fk ) = ua (fk )−ub (fk ).

    ul:A(fk )          p.u.    Line-line voltage magnitude, phase A, where
                               ul:A(fk ) = |ua (fk ) − ub (fk )|. Similar follows for the other phases.

    ulna (fk )         p.u.    Complex line-neutral voltage, phase A, where
                               ulna (fk ) = ua (fk ) − un (fk ). Similar follows for the other phases.

    uln:A(fk )         p.u.    Line-line voltage magnitude, phase A, where
                               uln:A(fk ) = |ua (fk ) − un (fk )|. Similar follows for the other phases.

    u:A(fk )           p.u.    Voltage magnitude at frequency of harmonic order k

    Unom               kV      Nominal voltage of the busbar in kV

    ϕinitiala          deg     Initial voltage angle, phase A. Similar nomenclature is used for other
                               phases.

    Zla                Ω       Line impedance, phase A. Similar follows for the other phases.

    Zlna               Ω       Line-neutral impedance, phase A. Similar follows for the other
                               phases.

    Za                 Ω       Short-circuit impedance, phase A. Similar nomenclature is used for
                               other phases.

    Z nc,a             Ω       Short-circuit impedance without capacitive effects, phase A. Similar
                               nomenclature is used for other phases (only available for the Fre-
                               quency Sweep calculation).

2.2.2.1         Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Intermediate variables:
<!-- p.26 -->

    u0 = 13 (ua + ub + uc )                      Zero sequence voltage in p.u.

    u1 = 13 ua + a · ub + a2 · uc
                                    
                                                 Positive sequence voltage in p.u.

    u2 = 13 ua + a2 · ub + a · uc
                                    
                                                 Negative sequence voltage in p.u.

Monitor variables:
    u:A = |ua |                                  Line-ground voltage, magnitude in p.u.
    u:B = |ub |
    u:C = |uc |

    upc:A = u:A · 100                            Line-ground voltage, magnitude in %
    upc:B = u:B · 100
    upc:C = u:C · 100

    du:A = upc:A − 100                           Voltage Deviation in %
    du:B = upc:B − 100
    du:C = upc:C − 100
                       √
    U :A = u:A · Unom / 3                        Line-ground voltage magnitude in kV
                       √
    U :B = u:B · Unom / 3
                       √
    U :C = u:C · Unom / 3

    phiu:A = ϕua                                 Voltage angle in deg
    phiu:B = ϕub
    phiu:C = ϕuc

    phiurel:A = ϕua − ϕinitiala                  Voltage, relative angle in deg
    phiurel:B = ϕub − ϕinitialb
    phiurel:C = ϕuc − ϕinitialc

    ul:A = |ula |                                Line-line voltage magnitude in p.u.
    ul:B = |ulb |
    ul:C = |ulc |

    ulpc:A = ul:A · 100                          Line-line voltage magnitude in %
    ulpc:B = ul:B · 100
    ulpc:C = ul:C · 100

    U l:A = ul:A · Unom                          Line-line voltage magnitude in kV
    U l:B = ul:B · Unom
    U l:C = ul:C · Unom

    phiul:A = ϕula                               Line-line voltage angle in deg
    phiul:B = ϕulb
    phiul:C = ϕulc
<!-- p.27 -->

    uln:A = |ulna |               Line-neutral voltage magnitude in p.u.
    uln:B = |ulnb |
    uln:C = |ulnc |
                           √
    U ln:A = uln:A · Unom / 3     Line-neutral voltage magnitude in kV
                           √
    U ln:B = uln:B · Unom / 3
                           √
    U ln:C = uln:C · Unom / 3

    phiuln:A = ϕulna              Line-neutral voltage angle in deg
    phiuln:B = ϕulnb
    phiuln:C = ϕulnc

    R:A = ℜ(Z a )                 Line-ground resistance in Ω
    R:B = ℜ(Z b )
    R:C = ℜ(Z c )

    X:A = ℑ(Z a )                 Line-ground network reactance in Ω
    X:B = ℑ(Z b )
    X:C = ℑ(Z c )

    Z:A = |Z a |                  Line-ground network impedance in Ω
    Z:B = |Z b |
    Z:C = |Z c |

    phiz:A = ϕZ a                 Line-ground angle of network impedance in deg
    phiz:B = ϕZ b
    phiz:C = ϕZ c

    Rl:A = ℜ(Zla )                Line-line resistance in Ω
    Rl:B = ℜ(Zlb )
    Rl:C = ℜ(Zlc )

    Xl:A = ℑ(Zla )                Line-line network reactance in Ω
    Xl:B = ℑ(Zlb )
    Xl:C = ℑ(Zlc )

    Zl:A = |Zla |                 Line-line network impedance in Ω
    Zl:B = |Zlb |
    Zl:C = |Zlc |

    phizl:A = ϕZla                Line-line angle of network impedance in deg
    phizl:B = ϕZlb
    phizl:C = ϕZlc
<!-- p.28 -->

    Rln:A = ℜ(Zlna )              Line-neutral resistance in Ω
    Rln:B = ℜ(Zlnb )
    Rln:C = ℜ(Zlnc )

    Xln:A = ℑ(Zlna )              Line-neutral network reactance in Ω
    Xln:B = ℑ(Zlnb )
    Xln:C = ℑ(Zlnc )

    Zln:A = |Zlna |               Line-neutral network impedance in Ω
    Zln:B = |Zlnb |
    Zln:C = |Zlnc |

    phizln:A = ϕZlna              Line-neutral angle of network impedance in deg
    phizln:B = ϕZlnb
    phizln:C = ϕZlnc

    u0 = |u0|                     Line-ground zero sequence voltage magnitude in p.u.
                     √
    U 0 = u0 · Unom / 3           Zero sequence voltage magnitude in kV
    U 0x3 = 3 · U 0               3xU0 in kV
    phiu0 = ϕu0                   Zero sequence voltage angle in deg

    u1 = |u1|                     Line-ground positive sequence voltage magnitude in p.u.
    u1pc = u1 · 100               Line-ground positive sequence voltage magnitude in %
    u1r = ℜ(u1)                   Positive sequence voltage magnitude, real part in p.u.
    u1i = ℑ(u1)                   Positive sequence voltage magnitude, imaginary part in p.u.
                     √
    U 1 = u1 · Unom / 3           Line-ground positive sequence voltage magnitude in kV
    phiu1 = ϕu1                   Line-ground positive sequence voltage angle in deg

    u2 = |u2|                     Line-ground negative sequence voltage magnitude in p.u.
                     √
    U 2 = u2 · Unom / 3           Line-ground negative sequence voltage magnitude in kV
    phiu2 = ϕu2                   Line-ground negative sequence voltage magnitude in deg
    U 1l = u1 · Unom              Line-line positive sequence voltage magnitude in kV
    U 2l = u2 · Unom              Line-line negative sequence voltage magnitude in kV

    un = |un |                    Neutral-ground voltage magnitude in p.u.
                     √
    U n = un · Unom / 3           Neutral-ground voltage magnitude in kV
    phiun = ϕun                   Neutral-ground voltage angle in deg

    ubf ac = u2
             u1                   Unbalance factor
<!-- p.29 -->

    R0 = ℜ(Z0)                    Zero sequence resistance in Ω
    X0 = ℑ(Z0)                    Zero sequence network reactance in Ω
    Z0 = |Z0|                     Zero sequence network impedance in Ω
    phiz0 = ϕZ0                   Zero sequence network impedance angle in deg

    R1 = ℜ(Z1)                    Positive sequence resistance in Ω
    X1 = ℑ(Z1)                    Positive sequence network reactance in Ω
    Z1 = |Z1|                     Positive sequence network impedance in Ω
    phiz1 = ϕZ1                   Positive sequence network impedance angle in
                                  deg

    R2 = ℜ(Z2)                    Negative sequence resistance in Ω
    X2 = ℑ(Z2)                    Negative sequence network reactance in Ω
    Z2 = |Z2|                     Negative sequence network impedance in Ω
    phiz2 = ϕZ2                   Negative sequence network impedance angle in
                                  deg

    Rn = ℜ(Z n )                  Resistance, neutral in Ω
    Xn = ℑ(Z n )                  Network reactance, neutral in Ω
    Zn = |Z n |                   Network impedance, neutral in Ω
    phizn = ϕZ n                  Angle of network impedance, neutral in Ω

and the following quantities for the short-circuit impedance without capacitive effects (Znc,a/b/c ).
The quantities are only available for the Frequency Sweep calculation when one of the following
calculation variables is selected for recording, otherwise the value is set to zero.

    Rnc:A = ℜ(Z nc,a )            Line-ground resistance (without C) in Ω
    Rnc:B = ℜ(Z nc,b )
    Rnc:C = ℜ(Z nc,c )

    Xnc:A = ℑ(Z nc,a )            Line-ground network reactance (without C) in Ω
    Xnc:B = ℑ(Z nc,b )
    Xnc:C = ℑ(Z nc,c )

    Znc:A = Z nc,a                Line-ground network (without C) impedance in Ω
    Znc:B = Z nc,b
    Znc:C = Z nc,c

    phiznc:A = ϕZ nc,a            Line-ground angle of network impedance (without C) in deg
    phiznc:B = ϕZ nc,b
    phiznc:C = ϕZ nc,c
<!-- p.30 -->

    R0nc = ℜ(Z0nc )                   Zero sequence resistance (without C) in Ω
    X0nc = ℑ(Z0nc )                   Zero sequence network reactance (without C) in Ω
    Z0nc = |Z0nc |                    Zero sequence network impedance (without C) in Ω
    phiz0nc = ϕZ0nc                   Zero sequence network impedance angle (without C) in deg

    R1nc = ℜ(Z1nc )                   Positive sequence resistance (without C) in Ω
    X1nc = ℑ(Z1nc )                   Positive sequence network reactance (without C) in Ω
    Z1nc = |Z1nc |                    Positive sequence network impedance (without C) in Ω
    phiz1nc = ϕZ1nc                   Positive sequence network impedance angle (without C) in deg

    R2nc = ℜ(Z2nc )                   Negative sequence resistance (without C) in Ω
    X2nc = ℑ(Z2nc )                   Negative sequence network reactance (without C) in Ω
    Z2nc = |Z2nc |                    Negative sequence network impedance (without C) in Ω
    phiz2nc = ϕZ2nc                   Negative sequence network impedance angle (without C) in deg

2.2.2.2      Monitor Variables Considering All Frequencies

The following monitor variables are calculated considering all frequencies, fk :

Intermediate variables:
    u0(fk ) = 13 [ua (fk ) + ub (fk ) + uc (fk )]           Zero sequence voltage in p.u.

    u1(fk ) = 13 ua (fk ) + a · ub (fk ) + a2 · uc (fk )
                                                       
                                                            Positive sequence voltage in p.u.

    u2(fk ) = 13 ua (fk ) + a2 · ub (fk ) + a · uc (fk )
                                                       
                                                            Negative sequence voltage in p.u.

    u0(fk ) = |u0(fk )|                       Zero sequence voltage magnitude in p.u.
    u1(fk ) = |u1(fk )|                       Positive sequence voltage magnitude in p.u.
    u2(fk ) = |u2(fk )|                       Negative sequence voltage magnitude in p.u.

    u:A(fk ) = |ua (fk )|                     Line-ground voltage, magnitude in p.u.
    u:B(fk ) = |ub (fk )|
    u:C(fk ) = |uc (fk )|

    ul:A(fk ) = |ula (fk )|                   Line-line voltage magnitude in p.u.
    ul:C(fk ) = |ulc (fk )|
    ul:B(fk ) = |ulb (fk )|
<!-- p.31 -->

Monitor variables:
           qP
               n           2
 urms:A =      k≥1 u:A(fk )               RMS value of line-neutral voltage in p.u., where n is largest
                                          harmonic order number of all harmonic sources
               qP
                    n           2
    urms:B =        k≥1 u:B(fk )

               qP
                  n             2
    urms:C =        k≥1 u:C(fk )

                             √
    U rms:A = urms:A · Unom / 3           RMS value of line-neutral voltage in kV
                             √
    U rms:B = urms:B · Unom / 3
                             √
    U rms:C = urms:C · Unom / 3

              qP
                n            2
    u0rms =       k≥1 u0(fk )             RMS value of zero sequence voltage in p.u., where n is
                           √              largest harmonic order number of all harmonic sources
    U 0rms = u0rms · Unom / 3             RMS value of zero sequence voltage in kV

              qP
                n            2
    u1rms =       k≥1 u1(fk )             RMS value of positive sequence voltage in p.u., where n is
                           √              largest harmonic order number of all harmonic sources
    U 1rms = u1rms · Unom / 3             RMS value of positive sequence voltage in kV
    U 1lrms = u1rms · Unom                RMS value of positive sequence line-line voltage in kV

              qP
                n            2
    u2rms =       k≥1 u2(fk )             RMS value of negative sequence voltage in p.u., where n
                           √              is largest harmonic order number of all harmonic sources
    U 2rms = u2rms · Unom / 3             RMS value of negative sequence voltage in kV
    U 2lrms = u2rms · Unom                RMS value of negative sequence line-line voltage in kV

    HD:A = u:A(fout )
            u:A(f1 ) · 100                Harmonic distortion in %; based on fundamental frequency
                                          values
    HD:B = u:B(fout )
            u:B(f1 ) · 100

    HD:C = u:C(fout )
            u:C(f1 ) · 100

    HD:A = u:A(fout ):A · 100             Harmonic distortion in %; based on nominal voltage Unom
    HD:B = u:B(fout ):B · 100
    HD:C = u:C(fout ):C · 100

    HF :A = u:A(fout )
             urms:A · 100                 Harmonic factor in %

    HF :B = u:B(fout )
             urms:B · 100

    HF :C = u:C(fout )
             urms:C · 100
<!-- p.32 -->

                      u0(fout )
    HD0 = √                                  · 100              Harmonic distortion, zero sequence
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2
                                                                in %; based on fundamental fre-
                                                                quency values

                      u1(fout )
    HD1 = √                                  · 100              Harmonic distortion, positive se-
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2
                                                                quence in %

                      u2(fout )
    HD2 = √                                  · 100              Harmonic distortion, negative se-
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2
                                                                quence in %

    HF 0 = u0(fout )
            u0rms · 100               Harmonic factor, zero sequence in %

    HF 1 = u1(fout )
            u1rms · 100               Harmonic factor, positive sequence in %

    HF 2 = u2(fout )
            u2rms · 100               Harmonic factor, negative sequence in %

    HD0 = u0(fout ) · 100             Harmonic distortion, zero sequence in %; based on nominal
                                      voltage Unom
    HD1 = u1(fout ) · 100             Harmonic distortion, positive sequence in %

    HD2 = u2(fout ) · 100             Harmonic distortion, negative sequence in %

                1
                       p
    T HD:A = u:A(f1)
                           urmshmax :A2 − u:A(f1 )2 · 100       Total harmonic distortion in %;
                                                                based on fundamental frequency
                        p                                       values
                1
    T HD:B = u:B(f1)
                            urmshmax :B 2 − u:B(f1 )2 · 100

                1
                        p
    T HD:C = u:C(f1)
                         urmshmax :C 2 − u:C(f1 )2 · 100

               p
    T HD:A =       urmshmax :A2 − u:A(f1 )2 · 100               Total harmonic distortion in %;
               p                                                based on nominal voltage Unom
    T HD:B =    urmshmax :B 2 − u:B(f1 )2 · 100
               p
    T HD:C =       urmshmax :C 2 − u:C(f1 )2 · 100

                1
                       p
    T HF :A = urms:A       urmshmax :A2 − u:A(f1 )2 · 100       Total harmonic factor in %

                1
                        p
    T HF :B = urms:B        urmshmax :B 2 − u:B(f1 )2 · 100

                1
                        p
    T HF :C = urms:C        urmshmax :C 2 − u:C(f1 )2 · 100

where
                                         v
                                         uhmax
                                         uX
                          urmshmax : X = t     u : X(fk )2         for X = [A,B,C]
                                                     k≥1

is the line-ground voltage, RMS value in p.u. based on nominal voltage , but the harmonic order
k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic load
flow command.
<!-- p.33 -->

                  qP
                       n             2
    ulrms:A =          k≥1 ul:A(fk )                                         RMS value of line-line voltage in p.u.,
                                                                             where n is largest harmonic order num-
                  qP                                                         ber of all harmonic sources
                        n             2
    ulrms:B =           k≥1 ul:B(fk )

                  qP
                       n             2
    ulrms:C =          k≥1 ul:C(fk )

    U lrms:A = ulrms:A · Unom                                                RMS value of line-line voltage in kV
    U lrms:B = ulrms:B · Unom
    U lrms:C = ulrms:C · Unom

                           hP                                    i
                1               n
    T AD:A = u:A(f1)
                     ·          k≥1 u:A(fk ) − u:A(f1 )              · 100   Arithmetic distortion in %, where n is
                                                                             largest harmonic order number of all
                           hP                           i                    harmonic sources
                1            n
    T AD:B = u:B(f1)
                     ·          k≥1 u:B(f k ) − u:B(f1 )  · 100
                           hP                                    i
                1             n
    T AD:C = u:C(f1)
                     ·          k≥1 u:C(fk ) − u:C(f1 )              · 100

                        qP
                1             n            2          2
    T IF :A = urms:A          k≥1 tif (fk ) · u:A(fk )                       Telephone     interference  factor,
                                                                             where n is largest harmonic order
                        qP                                                   number of all harmonic sources
                1          n                   2 · u:B(f )2
    T IF :B = urms:B           k≥1 tif (fk )            k

                        qP
                1          n                   2 · u:C(f     2
    T IF :C = urms:C           k≥1 tif (fk )               k)

    urmsint =       max (urmsint : x)                      RMS value of integer orders in p.u., where
                  x=[A,B,C]
                                                                         v
                                                                         u P n
                                                           urmsint : x = u
                                                                         t       u : x(fk )2
                                                                                   k=2
                                                                                 integer

    urmsnint =        max (urmsnint : x)                   RMS value of non-integer orders in p.u., where
                   x=[A,B,C]
                                                                          v
                                                                          u     Pn
                                                           urmsnint : x = u
                                                                          t            u : x(fk )2
                                                                                     k>1
                                                                                  non−integer

                                             p
    T HD0 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u0rms2hmax − u0(f1 )2          Total harmonic distortion in %
                                                                                (voltage, zero sequence)
                                             p
    T HD1 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u1rms2hmax − u1(f1 )2          Total harmonic distortion in %
                                                                                (voltage, positive sequence)
                                             p
    T HD2 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u2rms2hmax − u2(f1 )2          Total harmonic distortion in %
                                                                                (voltage, negative sequence)
<!-- p.34 -->

where

      • the zero sequence voltage, RMS value in p.u. is:
                                                   v
                                                   uhmax
                                                   uX
                                     u0rmshmax = t       u0(fk )2
                                                             k≥1

      • the positive sequence voltage, RMS value in p.u. is
                                                   v
                                                   uhmax
                                                   uX
                                       u1rmshmax = t       u1(fk )2
                                                             k≥1

      • the negative sequence voltage, RMS value in p.u. is
                                                  v
                                                  uhmax
                                                  uX
                                      u2rmshmax = t      u2(fk )2
                                                             k≥1

based on nominal voltage, but the harmonic order k is limited by the max. harmonic order hmax
at page Advanced Option of the harmonic load flow command.

                √
    T HDbal =       T HD12 + T HD22                      Total harmonic distortion in %, excluding zero se-
                                                         quence
                √
    T HDtot =       T HD12 + T HD22 + T HD02             Total harmonic distortion in %, including zero se-
                                                         quence

    T ADmx =        max (T AD:x)                         Arithmetic distortion in %
                x=[A,B,C]

    T ADint =       max (T ADint:x)              Arithmetic distortion, integer orders in %, where
                x=[A,B,C]                                                                       
                                                                        n
                                                                1      P
                                                 T ADint:x = u:x(f   ·   u:x(fk ) − u:x(f1 ) · 100
                                                                                             
                                                                  1)
                                                                            k≥1
                                                                          integer

    T ADnint =       max (T ADnint:x)            Arithmetic distortion, non-integer orders in %, where
                 x=[A,B,C]                                                                  
                                                                                n
                                                                 1
                                                                                P
                                                 T ADnint:x = u:x(f   ·                 u:x(fk ) · 100
                                                                                                
                                                                   1)
                                                                              k>1
                                                                           non−integer

where n is largest harmonic order number of all harmonic sources.
<!-- p.35 -->

    T AD 3 =     max (T ADint:x)                     Arithmetic distortion in %, harmonic orders: multiples
               x=[A,B,C]
                                                     of three

    T AD 2 =     max (T ADint:x)                     Arithmetic distortion in %, harmonic orders: multiples
               x=[A,B,C]
                                                     of two

    T HDint =      max (T HDint:x)                   Total harmonic distortion, integer orders in %, where
                 x=[A,B,C]
                                                                     1
                                                                             p
                                                     T HDint:x = u:x(f 1 ) ·   urmshmax,int :x2 − u:x(f1 )2 · 100
                                                     (Fundamental frequency values) or
                                                                  p
                                                     T HDint:x = urmshmax,int :x2 − u:x(f1 )2 · 100
                                                     (Nominal voltage) and
                                                                       v
                                                                       u hmax
                                                                          P
                                                     urmshmax,int :x = u
                                                                       t      u:x(fk )2
                                                                            k≥1
                                                                          integer

    T HDnint =      max (T HDnint:x)                 Total harmonic distortion, non-integer orders in %,
                  x=[A,B,C]
                                                     where                 p
                                                                     1
                                                     T HDnint:x = u:x(f1)
                                                                          · urmshmax,n-int :x2 − u:x(f1 )2 ·100
                                                     (Fundamental frequency values) or
                                                                   p
                                                     T HDnint:x = urmshmax,n-int :x2 − u:x(f1 )2 · 100
                                                     (Nominal voltage) and
                                                                         v
                                                                         u                 hmax
                                                                                            P
                                                     urmshmax,n-int :x = tu:x(f1 )2 +                 u:x(fk )2
                                                                         u
                                                                                           k>1
                                                                                        non−integer

where urmshmax : x is the phase voltage, RMS value in p.u. based on nominal voltage, but the
harmonic order k is limited by the max. harmonic order hmax at page Advanced Option of the
harmonic load flow command.

    T HD 3 =      max (T HDint:x)                    Total harmonic distortion in %, harmonic orders: multi-
                x=[A,B,C]
                                                     ples of three

    T HD 2 =      max (T ADint:x)                    Total harmonic distortion in %, harmonic orders: multi-
                x=[A,B,C]
                                                     ples of two

    T IF mx =     max (T IF :x)                      Total interference factor, for harmonic orders
                x=[A,B,C]
<!-- p.36 -->

                Pn
    uasum:A =     k≥1 u:A(fk )                       Arithmetic voltage sum in p.u., where n is largest
                 Pn                                  harmonic order number of all harmonic sources
    uasum:B =     k≥1 u:B(fk )

                 Pn
    uasum:C =     k≥1 u:C(fk )

    uasummx =      max (uasum:x)                     Arithmetic voltage sum in p.u.
                 x=[A,B,C]

    uasumint =     max (uasumint:x)                  Arithmetic sum of integer orders in p.u., where
                 x=[A,B,C]
                                                                          n
                                                                          P
                                                     uasumint:x =               u:x(fk )
                                                                        k=2
                                                                      integer

    uasumnint =       max (uasumnint:x)              Arithmetic sum of non-integer orders in p.u., where
                  x=[A,B,C]
                                                                              n
                                                                              P
                                                     uasumnint:x =                      u:x(fk )
                                                                             k>1
                                                                          non−integer

where n is largest harmonic order number of all harmonic sources.
<!-- p.37 -->

## 3 Calculation Considering IEC Harmonic Sources

### 3.1 Balanced Calculation

#### 3.1.1 Branch Monitor Variables

Table 3.1 provides the basic nomenclature used throughout this section.

                                         Table 3.1: Nomenclature

    Name           Unit    Description

    fk                     Frequency of harmonic order k

    fout                   Output frequency specified by user in Harmonic Load Flow Command
                           (parameter name: ifshow)

    i(fk )         p.u.    Complex harmonic current at frequency of harmonic order k (all p.u.
                           values are based on Ir )

    u(fk )         p.u.    Complex harmonic voltage at frequency of harmonic order k (all p.u.
                           values are based on the rated voltage of the element Ur )

    I(fk )         A       Complex harmonic current, at frequency of harmonic order k

    U (fk )        kV      Complex harmonic voltage, at frequency of harmonic order k

    Ir             A       Rated current of element

    Ur             kV      Rated voltage of element

    tif (fk )              Telephone influence factor at frequency of harmonic order k

PowerFactory calculates monitor variables for the Harmonic Analysis command (balanced cal-
culation) in the following manner provided that at least one harmonic source in the network is
defined as ‘IEC’ (TypHmccur parameter name: i usym).

Per IEC source (subscript m ≥ 1) and per frequency (fk ), the quantities shown in Table 3.2 are
available for the calculation of branch monitor variables:

                                         Table 3.2: Nomenclature

                               Complex voltage          Complex current
                               um (fk )                 im (fk )

For non-IEC sources (subscript m = 0), the quantities shown in Table 3.3 are available as a
lumped representation of all non-IEC sources, for the calculation of branch monitor variables:

                                         Table 3.3: Nomenclature

                               Complex voltage          Complex current
                               u0 (fk )                 i0 (fk )
<!-- p.38 -->

3.1.1.1         Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Intermediate variables:
      qP
         N        α
  u = α m=0 |um |                            Voltage magnitude in kV according to IEC-61000-3-6

Monitor variables:
     qP
         N       α
 i = α m=0 |im |                             Current magnitude in p.u., according to IEC-61000-3-6

    I = i · Ir                               Current magnitude in A

    I1 = I                                   Positive sequence current magnitude in A

    I1 = 0                                   Positive sequence current magnitude in A, for harmonic
                                             orders 5, 11, 17, 23,. . . ,

    I2 = I                                   Negative sequence current magnitude in A, for har-
                                             monic orders 5, 11, 17, 23,. . . ,

    I2 = 0                                   Negative sequence current magnitude in A

    phiui                                    (N/A) Angle between voltage and current in deg

    phii                                     (N/A) Current angle, absolute in deg
                    PN                 ∗
    P = ku · ki ·         m=0 Re(um · im )   Activepower in kW, where
                                                      q                  2
                                                                α
                                                      α PN
                                                         m=0 um  |   |
                                             ku =            u2tot             q                2
                                                                                             α
                                                            PN
                                                                                α PN
                                                                                       | |
                                                                                   m=0 im
                                             utot (fk ) =     m=0 |um | ki =       i2tot

                                                            PN
                                             itot (fk ) =    m=0 |im |

    S =u·i                                   Apparent power in kVA
           √
    Q=         S2 − P 2                      Reactive power in kvar

    cosphi = PS                              Power factor

Calculation variables:

The following calculation variables are available for lines, transformers, series compensation:

    Losses = Re(S)                           Losses in kW

    loading = imax /inom · 100               Loading in %
<!-- p.39 -->

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element considering
derating factor of lines, rating factor of transformers, ... and thermal rating objects. For details,
see corresponding technical reference of the element.

The following calculation variable is available for machines (static generator, asynchronous ma-
chine and synchronous machine):

    loading = S/Sn · 100                      Loading in %, where Sn is the total apparent nominal
                                              power in MVA.

3.1.1.2      Monitor Variables Considering All Frequencies

The following variables are calculated considering all frequencies, fk :

Intermediate variables:
          qP
            N              α
  i(fk )= α m=0 |im (fk )|                                          Current magnitude in p.u., according to
                                                                    IEC-61000-3-6
            qP
              N             α
    u(fk )= α m=0 |um (fk )|                                        Voltage magnitude in p.u., according to
                                                                    IEC-61000-3-6
                                    PN                         ∗
    P (fk ) = ku(fk ) · ki(fk ) ·    m=0 Re(um (fk ) · im (fk ) )   Active power in kW, where
                                                                                   q                         2
                                                                                                    α
                                                                                    α PN
                                                                                             |
                                                                                       m=0 um (fk )       |
                                                                    ku(fk ) =           utot (fk )2

                                                                                   PN
                                                                    utot (fk ) =     m=0 |um (fk )|
                                                                                q                            2
                                                                                                   α
                                                                                   α PN
                                                                                            |
                                                                                      m=0 im (fk )    |
                                                                    ki(fk ) =           itot (fk )2

                                                                                   PN
                                                                    itot (fk ) =    m=0 |im (fk )|
<!-- p.40 -->

Monitor variables:

    HD = i(fout )
          i(f1 ) · 100                                  Harmonic distortion, current in %; based on fundamental fre-
                                                        quency values

    HD = i(fout ) · 100                                 Harmonic distortion, current in %; based on rated current Ir

    HF = i(fout )
          irms · 100                                    Harmonic factor, current in %
               qP
                    n         2
    Irms =          k≥1 i(fk ) · Ir /1000               Current, RMS in kA, where n is largest harmonic order num-
                                                        ber of all harmonic sources

    irms = Irms·1000
              Ir                                        Current, RMS in p.u. based on rated current Ir
                       p
    T HD = i(f11 ) ·    irms2hmax − i(f1 )2 · 100       Total harmonic distortion, current in %; based on fundamental
                                                        frequency values
               p
    T HD =      irms2hmax − i(f1 )2 · 100               Total harmonic distortion, current in %; based on rated current
                       p                                Ir
             1
    T HF = irms ·          irms2hmax − i(f1 )2 · 100    Total harmonic factor, current in %

where
                                                            v
                                                            uhmax
                                                            uX
                                                 irmshmax = t     i(fk )2
                                                               k≥1

is the current, RMS value in p.u. based on rated current Ir , but the harmonic order k is limited by
the max. harmonic order hmax at page Advanced Option of the harmonic load flow command.

           Pn
    TP =       k≥1 P (fk )                              Total active power in MW, where n is largest har-
                                                        monic order number of all harmonic sources
           √
    TS =       Irms2 · U rms2 · 3                       Total apparent
                                                                 qP power in MVA, where
                                                                     n         2
                                                        U rms =      k≥1 u(fk ) · Ur

           √
    TQ =       T S2 − T P 2                             Total reactive power in Mvar

    T cosphi = TT PS                                    Total power factor
           qP
                 n            2        2
    IT =         k≥1 tif (fk ) · i(fk ) · Ir /1000      IT-product in kA, where n is largest harmonic or-
                                                        der number of all harmonic sources
                       hP                    i
                          n
    T AD = i(f11 ) ·       k≥1 i(fk ) − i(f1 )   ·100   Arithmetic distortion in %, where n is largest har-
                                                        monic order number of all harmonic sources

Calculation variables:

The following calculation variables are available for lines, transformers and series compensa-
tion:
<!-- p.41 -->

                   Pn
    LossesT ot =       h≥1 Losses                    Total losses, including the fundamental in kW, where
                                                     h is the harmonic order, where n is largest harmonic
                                                     order number of all harmonic sources.
                      Pn
    LossesHrm =          h>1 Losses                  Harmonic losses in kW

    loadingT ot = irmsmax /inom · 100                Total loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element.

#### 3.1.2 Bus Monitor Variables

Table 3.4 provides the basic nomenclature used throughout this section.

                                         Table 3.4: Nomenclature

    Name          Unit       Description

    fk            Hz         Frequency of harmonic order k

    fout          Hz         Output frequency specified by user in Harmonic Load Flow command
                             (parameter name: ifshow)

    u(fk )        p.u.       Complex harmonic voltage at frequency of harmonic order k

    u(fk )        p.u.       Voltage magnitude at frequency of harmonic order k

    Unom          kV         Nominal voltage of the busbar

    ϕinitial      deg        Initial voltage angle

    Z             Ω          Short-circuit impedance (positive or negative sequence, depending on
                             the sequence characteristic of the harmonic order). In the balanced
                             Frequency Sweep, it is the positive sequence impedance.

PowerFactory calculates monitor variables for the Harmonic Analysis command (balanced cal-
culation) in the following manner provided that at least one harmonic source in the network is
defined as ‘IEC’ (TypHmccur parameter name: i usym).

Per IEC source (subscript m ≥ 1) and per frequency (fk ), the relevant quantities shown in
Table 3.5 are available for the calculation of bus monitor variables:
                                 Table 3.5: IEC sources: given quantities

                                         Complex voltage
                                         um (fk )

For non-IEC sources (subscript m = 0), the quantities shown in Table 3.6 are available as a
lumped representation of all non-IEC sources, for the calculation of bus monitor variables:

                              Table 3.6: Non-IEC sources: given quantities

                                         Complex voltage
                                         u0 (fk )
<!-- p.42 -->

3.1.2.1       Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Monitor variables:
    R = Re (Z)                    Resistance in Ω

    X = Im (Z)                    Network reactance in Ω

    Z = |Z|                       Network impedance magnitude in Ω

    phiz = ϕZ                     Network impedance angle in deg
       qP
         N        α
    u= α m=0 |um |                Voltage magnitude in p.u., according to IEC-61000-3-6

    upc = u · 100                 Voltage magnitude in %

    u1 = u                        Voltage magnitude in p.u. based on Unom

    u1 = 0                        Voltage magnitude in p.u., for harmonic orders 5, 11, 17,
                                  23,. . . ,

    u1pc = u1 · 100               Voltage magnitude in %
                  √
    U = u · Unom / 3              Line-ground voltage magnitude in kV

    U l = u · Unom                Line-line voltage magnitude in kV

    phiu                          (N/A) Voltage angle in deg

    phiurel                       (N/A) Voltage, relative angle in deg

    du = upc − 100                Voltage deviation in %

    u2 = u                        Negative sequence voltage in p.u., for orders 5, 11, 17, 23,. . . ,

    u2 = 0                        Negative sequence voltage in p.u.

3.1.2.2       Monitor Variables Considering All Frequencies

The following variables are calculated considering all frequencies, fk :

Intermediate variables:
          qP
            N             α
  u(fk )= α m=0 |um (fk )|        Voltage magnitude in p.u., according to IEC-61000-3-6

Monitor variables:
<!-- p.43 -->

              qP
                   n         2
    urms =         k≥1 u(fk )                                        RMS value of voltage in p.u. based on
                                                                     Unom , where n is largest harmonic order
                                                                     number of all harmonic sources.

    HD = u(fout )
          u(f1 ) · 100                                               Harmonic distortion in %; based on
                                                                     fundamental frequency values

    HD = u(fout ) · 100                                              Harmonic distortion in %; based on
                                                                     Unom

    HF = u(fout )
          urms · 100                                                 Harmonic factor in %
                      p
    T HD = u(f1 1 )       urms2hmax − u(f1 )2 · 100                  Total harmonic distortion in %; based
                                                                     on fundamental frequency values
              p
    T HD =     urms2hmax − u(f1 )2 · 100                             Total harmonic distortion in %; based
                                                                     on Unom

             1
                      p
    T HF = urms        urms2hmax − u(f1 )2 · 100                     Total harmonic factor in %

where
                                                           v
                                                           uhmax
                                                           uX
                                                urmshmax = t     u(fk )2
                                                               k≥1

is RMS value of voltage in p.u. based on nominal voltage Unom , but the harmonic order k is
limited by the max. harmonic order hmax at page Advanced Option of the harmonic load flow
command.

    U lrms = urms · Unom                                             RMS value of line-line voltage in kV
                         √
    U rms = urms · Unom / 3                                          RMS value of line-ground voltage in kV
                        hP                         i
                             n
    T AD = u(f1 1 ) ·        k≥1 u(fk ) − u(f1 )       · 100         Arithmetic distortion in %, where n is
                                                                     largest harmonic order number of all
                                                                     harmonic sources.
                   qP
             1              n            2         2
    T IF = urms             k≥1 tif (fk ) · u(fk )                   Telephone interference factor, where n
                                                                     is largest harmonic order number of all
                                                                     harmonic sources.
               Pn
    uasum =       k≥1 u(fk )                                         Arithmetic voltage sum in p.u., where n
                                                                     is largest harmonic order number of all
                                                                     harmonic sources.
              v
                n
              u P
    urmsint = u
              t   u(fk )2                                            RMS value of integer harmonics in
                        k=2                                          p.u., where n is largest harmonic order
                      integer
                                                                     number of all harmonic sources.
                        n
                        P
    uasumint =                u(fk )                                 Arithmetic sum of integer harmonics in
                     k=2                                             p.u., where n is largest harmonic order
                   integer
                                                                     number of all harmonic sources.
<!-- p.44 -->

                         q
    T HDint = u(f1 1 )    urms2hmax,int − u(f1 )2 · 100         Total harmonic distortion in %, integer
                                                                orders, (Fundamental frequency val-
                                                                ues)
                 q
    T HDint =     urms2hmax,int − u(f1 )2 · 100                 Total harmonic distortion in %, integer
                                                                orders (nominalvvoltage), where
                                                                               u hmax
                                                                                  P
                                                                urmshmax,int = u
                                                                               t       u(fk )2
                                                                                  k≥1
                                                                                integer

                          q
    T HDnint = u(f1 1 )    urms2hmax,n-int − u(f1 )2 · 100      Total harmonic distortion in %, non-
                                                                integer orders, (Fundamental fre-
                                                                quency values)
                  q
    T HDnint =     urms2hmax,n-int − u(f1 )2 · 100              Total harmonic distortion in %, non-
                                                                integer orders (nominal voltage),
                                                                where
                                                                urms
                                                                v hmax,n-int =
                                                                u              hmax
                                                                                P
                                                                tu(f1 )2 +           u(fk )2
                                                                u
                                                                              k>1
                                                                           non−integer

                                                    
                           n
    T ADint = u(f1 1 ) · 
                          P
                             u(fk ) − u(f1 ) · 100             Arithmetic distortion in %, integer or-
                                            
                              k≥1                               ders, where n is largest harmonic order
                            integer
                                                                number of all harmonic sources.
                                                
                                  n
    T ADnint = u(f1 1 ) · 
                                  P
                                            u(fk ) · 100       Arithmetic distortion in %, non-integer
                                                 
                                 k>1                            orders, where n is largest harmonic or-
                              non−integer
                                                                der number of all harmonic sources.
<!-- p.45 -->

### 3.2 Unbalanced Calculation

#### 3.2.1 Branch Monitor Variables

Table 3.7 provides the basic nomenclature used throughout this section.

                                          Table 3.7: Nomenclature

    Name            Unit    Description

    fk                      Frequency at harmonic order k

    fout                    Output frequency specified by user in Harmonic Load Flow Command
                            (parameter name: ifshow)

    ia (fk )        p.u.    Complex harmonic current for phase A, at frequency of harmonic order
                            k (all p.u. values are based on Ir ). Similar nomenclature follows for
                            other phases.

    ua (fk )        p.u.    Complex harmonic voltage for phase B, at frequency of harmonic order
                            k (all p.u. values are based on the rated voltage of the element Ur ).
                            Similar nomenclature follows for other phases.

    I a (fk )       A       Complex harmonic current for phase A, at frequency of harmonic order
                            k. Similar nomenclature follows for other phases.

    U a (fk )       kV      Complex harmonic voltage for phase A, at frequency of harmonic order
                            k. Similar nomenclature follows for other phases.

    i0 (fk )        p.u.    Complex zero sequence current, at frequency of harmonic order k.

    u0 (fk )        p.u.    Complex zero sequence voltage, at frequency of harmonic order k.

    i:A(fk )        p.u.    Current magnitude at frequency of harmonic order k. Similar nomen-
                            clature follows for other phases.

    i0(fk )         p.u.    Zero sequence current magnitude at frequency of harmonic order k.
                            Similar nomenclature follows for positive and negative sequence cur-
                            rents.

    Ir              A       Rated current of element

    Ur              kV      Rated voltage of element

    tif (fk )       -       Telephone influence factor (according to IEEE) at frequency of harmonic
                            order k.

PowerFactory calculates monitor variables for the Harmonic Analysis command (unbalanced
calculation) in the following manner provided that at least one harmonic source in the network
is defined as ‘IEC’ (TypHmccur parameter name: i usym).

Per IEC source (subscript m ≥ 1) and per frequency (fk ), the quantities shown in Table 3.8 are
available for the calculation of branch monitor variables:
<!-- p.46 -->

                               Table 3.8: IEC sources: given quantities

            Complex phase voltages                     Complex phase currents
            ua,m (fk )                                 ia,m (fk )
            ub,m (fk )                                 ib,m (fk )
            uc,m (fk )                                 ic,m (fk )
            un,m (fk )                                 in,m (fk )

For non-IEC sources (subscript m = 0), the quantities shown in Table 3.9 are available as a
lumped representation of all non-IEC sources, for the calculation of branch monitor variables:

                             Table 3.9: Non-IEC sources: given quantities

            Complex phase voltage                      Complex phase current
            ua,0 (fk )                                 ia,0 (fk )
            ub,0 (fk )                                 ib,0 (fk )
            uc,0 (fk )                                 ic,0 (fk )
            un,0 (fk )                                 in,0 (fk )

3.2.1.1   Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Intermediate variables:
        qP
            N         α
  u:A = α   m=0 ua,m              Phase voltage magnitudes in p.u. according to IEC-61000-3-6
          qP
            N        α
    u:B = α m=0 ub,m
          qP
            N        α
    u:C = α m=0 uc,m

          qP
            N        α
    u:N = α m=0 un,m

Monitor variables:
      qP
          N        α
 i:A= α   m=0 ia,m                        Phase current magnitudes in p.u. according to IEC-61000-
                                          3-6
         qP
           N        α
    i:B= α m=0 ib,m
         qP
           N        α
    i:C= α m=0 ic,m

         qP
           N        α
    i:N= α m=0 in,m
<!-- p.47 -->

    I:A = |i:A| · Ir                      Phase currents in A
    I:B = |i:B| · Ir
    I:C = |i:C| · Ir
    I:N = |i:N | · Ir

    phiui:A                               (N/A) Angle between voltage and current in deg
    phiui:B                               (N/A)
    phiui:C                               (N/A)
    phiui:N                               (N/A)

    phii:A                                (N/A) Current angle, absolute in deg
    phii:B                                (N/A)
    phii:C                                (N/A)
    phii:N                                (N/A)
             PN                 ∗
    P :A =       m=0 Re(ua,m · ia,m )     Active power in kW
             PN                 ∗
    P :B =       m=0 Re(ub,m · ib,m )

             PN                 ∗
    P :C =       m=0 Re(uc,m · ic,m )

             PN                 ∗
    P :N =       m=0 Re(un,m · in,m )

    S:A = u:A · i:A                       Apparent power in kVA
    S:B = u:B · i:B
    S:C = u:C · i:C
    S:N = u:N · i:N
             √
    Q:A =        S:A2 − P :A2             Reactive power in kvar
             √
    Q:B =        S:B 2 − P :B 2
             √
    Q:C =        S:C 2 − P :C 2
             √
    Q:N =        S:N 2 − P :N 2
<!-- p.48 -->

    cosphi:A                                         (N/A) Power factor
    cosphi:B                                         (N/A)
    cosphi:C                                         (N/A)
    cosphi:N                                         (N/A)
         qP
           N        α
    i0 = α m=0 i0,m                                  Zero sequence current in p.u. based on rated cur-
                                                     rent Ir , where
                                                     i0,m = 13 (ia,m + ib,m + ic,m )

    I0 = i0 · Ir                                     Zero sequence current in A

    phiu0i0                                          (N/A) Angle between voltage and current in zero se-
                                                     quence system in deg
         qP
           N        α
    i1 = α m=0 i1,m                                  Positive sequence current in p.u. based on rated
                                                     current Ir , where
                                                     i1,m = 13 (ia,m + a · ib,m + a2 · ic,m ) and a = ̸ 120◦

    I1 = i1 · Ir                                     Positive sequence current in A

    phiu1i1                                          (N/A) Angle between voltage and current in positive
                                                     sequence system in deg
         qP
           N        α
    i2 = α m=0 i2,m                                  Negative sequence current in p.u. based on rated
                                                     current Ir , where
                                                     i2,m = 13 (ia,m + a2 · ib,m + a · ic,m ) and a = ̸ 120◦

    I2 = i2 · Ir                                     Negative sequence current in A

    phiu2i2                                          (N/A) Angle between voltage and current in negative
                                                     sequence system in deg

    P sum = P :A + P :B + P :C + P :N                Active power in kW

    Qsum = Q:A + Q:B + Q:C + Q:N                     Reactive power in kvar
               P                  p
    Ssum =         x=[A,B,C,N ]       P :x2 + Q:x2                Apparent power in kVA

    cosphisum = PSsum
                  sum
                                                                  Power factor

    ubf ac = i2
             i1                                                   Unbalance factor
<!-- p.49 -->

Calculation variables:

The following calculation variables are available for lines:

    LossesP h:A = Re(S a )                          Losses in kW
    LossesP h:B = Re(S b )
    LossesP h:C = Re(S c )
    LossesP h:N = Re(S n )
                 P
    Losses =         x=[A,B,C,N ] LossesP h:x       Losses in kW

The following calculation variables are available for transformers and series compensation:

    loadingP h:A = i:Amax /inom · 100               Loading in %
    loadingP h:B = i:Bmax /inom · 100
    loadingP h:C = i:Cmax /inom · 100
    loadingP h:N = i:Nmax /inom · 100

    loading = imax /inom · 100                      Loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element considering
derating factor of lines, rating factor of transformers, ... and thermal rating objects. For details,
see corresponding technical reference of the element.

The following calculation variable is available for machines (static generator, asynchronous ma-
chine and synchronous machine):

    loading = S/Sn · 100                            Loading in %, where Sn is the total apparent nominal
                                                    power in MVA.

3.2.1.2     Monitor Variables Considering All Frequencies:

The following monitor variables are calculated considering all frequencies fk :

Intermediate variables:
             qP
               N              α
  i:A(fk ) = α m=0 ia,m (fk )                       Phase current magnitudes in p.u. according to IEC-
                  q P                               61000-3-6
                       N              α
    i:B(fk ) =     [α] m=0 ib,m (fk )
                  q         PN                  α
    i:C(fk ) =        [α]    m=0   ic,m (fk )
                 q P
                      N              α
    i:N (fk )=    [α] m=0 in,m (fk )
<!-- p.50 -->

                  q         PN                     α
    u:A(fk ) =        [α]      m=0   ua,m (fk )                Phase voltage magnitudes in p.u. according to IEC-
                  q P                                          61000-3-6
                       N              α
    u:B(fk ) =     [α] m=0 ub,m (fk )
                  q         PN                     α
    u:C(fk ) =        [α]      m=0   uc,m (fk )
                   q P
                        N              α
    u:N (fk ) =     [α] m=0 un,m (fk )

                q         PN                   α
    i0(fk ) =       [α]     m=0   i0,m (fk )                   Zero sequence current in p.u. based on rated cur-
                                                               rent Ir , where
                                                               i0,m (fk ) = 31 (ia,m (fk ) + ib,m (fk ) + ic,m (fk ))
                                                               and a = ̸ 120◦
                q         PN                   α
    i1(fk ) =       [α]     m=0   i1,m (fk )                   Positive sequence current in p.u. based on rated
                                                               current Ir , where
                                                               i1,m (fk ) = 31 (ia,m (fk ) + a · ib,m (fk ) + a2 · ic,m (fk ))
                                                               and a = ̸ 120◦
                q         PN                   α
    i2(fk ) =       [α]     m=0   i2,m (fk )                   Negative sequence current in p.u. based on rated
                                                               current Ir , where
                                                               i2,m (fk ) = 31 (ia,m (fk ) + a2 · ib,m (fk ) + a · ic,m (fk ))
                                                               and a = ̸ 120◦

                   PN                               ∗
    P :A(fk ) =       m=0 Re(ua,m (fk ) · ia,m (fk ) )         Active power in kW
                    PN                              ∗
    P :B(fk ) =       m=0 Re(ub,m (fk ) · ib,m (fk ) )

                    PN                              ∗
    P :C(fk ) =       m=0 Re(uc,m (fk ) · ic,m (fk ) )

                    PN                               ∗
    P :N (fk ) =       m=0 Re(un,m (fk ) · in,m (fk ) )

Monitor variables:
          qP
               n           2
 irms:A =      k≥1 i:A(fk )                              Phase currents in p.u. based on rated current Ir ,
                                                         where n is largest harmonic order number of all har-
                  qP                                     monic sources
                          n            2
    irms:B =              k≥1 i:B(fk )

                 qP
                    n                    2
    irms:C =              k≥1 i:C(fk )

                  qP
                    n                  2
    irms:N =              k≥1 i:N (fk )
<!-- p.51 -->

    Irms:A = irms:A · Ir /1000                                    Phase currents in kA
    Irms:B = irms:B · Ir /1000
    Irms:C = irms:C · Ir /1000
    Irms:N = irms:N · Ir /1000

    HD:A = i:A(fout )
            i:A(f1 ) · 100                                        Harmonic distortion in %; based on
                                                                  fundamental frequency values
    HD:B = i:B(fout )
            i:B(f1 ) · 100

    HD:C = i:C(fout )
            i:C(f1 ) · 100

    HD:N = i:N (fout )
            i:N (f1 ) · 100

    HD:A = i:A(fout ) · 100                                       Harmonic distortion in %; based on
                                                                  rated current Ir
    HD:B = i:B(fout ) · 100
    HD:C = i:C(fout ) · 100
    HD:N = i:N (fout ) · 100

             i:A(fout )
    HF :A = irms:A(f  1)
                         · 100                                    Harmonic factor in %

             i:B(fout )
    HF :B = irms:B(f  1)
                         · 100

             i:C(fout )
    HF :C = irms:C(f  1)
                         · 100

             i:N (fout )
    HF :N = irms:N  (f1 ) · 100

                1
                         p
    T HD:A = i:A(f1)
                     ·    irmshmax :A2 − i:A(f1 )2 · 100          Total harmonic distortion, current in %;
                                                                  based on fundamental frequency val-
                           p                                      ues
                1
    T HD:B = i:B(f1)
                     ·         irmshmax :B 2 − i:B(f1 )2 · 100

                1
                           p
    T HD:C = i:C(f1)
                     ·         irmshmax :C 2 − i:C(f1 )2 · 100
                           p
    T HD:N = i:N1(f1 ) ·       irmshmax :N 2 − i:N (f1 )2 · 100
<!-- p.52 -->

                   p
    T HD:A =           irmshmax :A2 − i:A(f1 )2 · 100               Total harmonic distortion, current in %;
                   p                                                based on rated current Ir
    T HD:B =        irmshmax :B 2 − i:B(f1 )2 · 100
                   p
    T HD:C =           irmshmax :C 2 − i:C(f1 )2 · 100
                   p
    T HD:N =           irmshmax :N 2 − i:N (f1 )2 · 100

                 1
                             p
    T HF :A = irms :A
                      ·       irmshmax :A2 − i:A(f1 )2 · 100        Total harmonic factor, current in %

                 1
                             p
    T HF :B = irms:B ·           irmshmax :B 2 − i:B(f1 )2 · 100

                 1
                             p
    T HF :C = irms:C ·           irmshmax :C 2 − i:C(f1 )2 · 100

                 1
                             p
    T HF :N = irms:N ·           irmshmax :N 2 − i:N (f1 )2 · 100

where
                                           v
                                           uhmax
                                           uX
                            irmshmax : X = t     i : X(fk )2        for X = [A,B,C,N ]
                                                  k≥1

is the phase current, RMS value in p.u. based on rated current Ir , but the harmonic order k is
limited by the max. harmonic order hmax at page Advanced Option of the harmonic load flow
command.

               Pn
    T P :A =       k≥1 P :A(fk )                                    Total active power in MW, where n is
                                                                    largest harmonic order number of all
               Pn                                                   harmonic sources
    T P :B =       k≥1 P :B(fk )

               Pn
    T P :C =       k≥1 P :C(fk )

               Pn
    T P :N =        k≥1 P :N (fk )

               √
    T S:A =        Irms:A2 · U rms:A2                               Total apparent
                                                                               qPpower in MVA, where
                                                                                   n           2
                                                                    U rms:A =      k≥1 u:A(fk ) · Ur
               √
    T S:B =        Irms:B 2 · U rms:B 2
               √
    T S:C =        Irms:C 2 · U rms:C 2
               √
    T S:N =        Irms:N 2 · U rms:N 2

               √
    T Q:A =        T S:A2 − T P :A2                                 Total reactive power in Mvar
               √
    T Q:B =        T S:B 2 − T P :B 2
               √
    T Q:C =        T S:C 2 − T P :C 2
               √
    T Q:N =        T S:N 2 − T P :N 2
<!-- p.53 -->

    T cosphi:A = TT PS:A
                      :A
                                                                           Total power factor

    T cosphi:B = TT PS:B
                      :B

    T cosphi:C = TT PS:C
                      :C

    T cosphi:N = TT PS:N
                      :N

                           hP                        i
                1             n
    T AD:A = i:A(f1)
                     ·        k≥1 i:A(fk ) − i:A(f1 )  · 100               Arithmetic distortion in %, where n is
                                                                           largest harmonic order number of all
                           hP                             i                harmonic sources
                1               n
    T AD:B = i:B(f1)
                     ·          k≥1 i:B(fk ) − i:B(f1 )       · 100
                           hP                           i
                1             n
    T AD:C = i:C(f1)
                     ·        k≥1 i:C(fk ) − i:C(f1 )         · 100
                           hP                               i
                                n
    T AD:N = i:N1(f1 ) ·        k≥1 i:N (fk ) − i:N (f1 )       · 100

              qP
                  n            2          2
    IT :A =       k≥1 tif (fk ) · i:A(fk ) · Ir /1000                      IT-product in kA, , where n is largest
                                                                           harmonic order number of all harmonic
              qP                                                           sources
                   n            2          2
    IT :B =        k≥1 tif (fk ) · i:B(fk ) · Ir /1000

              qP
                n               2          2
    IT :C =        k≥1 tif (fk ) · i:C(fk ) · Ir /1000

              qP
                   n            2           2
    IT :N =        k≥1 tif (fk ) · i:N (fk ) · Ir /1000

              qP
                n              2
    I0rms =         k≥1 i0(fk ) · Ir /1000                        Zero sequence current, RMS value in kA,
                                                                  where n is largest harmonic order number of
                                                                  all harmonic sources
    i0rms = I0rms·1000
                Ir                                                Zero sequence current, RMS value in p.u.

               1
                      p
    T HD0 = i0(f 1)
                       i0rms2hmax − i0(f1 )2 · 100                Total harmonic distortion in % (current, zero
                                                                  sequence); based on fundamental frequency
                                                                  values

                1
                      p
    T HF 0 = i0rms     i0rms2hmax − i0(f1 )2 · 100                Total harmonic factor in % (current, zero se-
                                                                  quence)
              p
    T HD0 =       i0rms2hmax − i0(f1 )2 · 100                     Total harmonic distortion in % (current, zero
                                                                  sequence); based on rated current Ir

where
                                                        v
                                                        uhmax
                                                        uX
                                            i0rmshmax = t     i0(fk )2
                                                                  k≥1

is the zero sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
<!-- p.54 -->

order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.

              qP
                n              2
    I1rms =         k≥1 i1(fk ) · Ir /1000               Positive sequence current, RMS value in kA,
                                                         where n is largest harmonic order number of
                                                         all harmonic sources
    i1rms = I1rms·1000
                Ir                                       Positive sequence current, RMS value in p.u.

               1
                      p
    T HD1 = i1(f 1)
                       i1rms2hmax − i1(f1 )2 · 100       Total harmonic distortion in % (current, pos-
                                                         itive sequence); based on fundamental fre-
                                                         quency values
              p
    T HD1 =       i1rms2hmax − i1(f1 )2 · 100            Total harmonic distortion in % (current, posi-
                                                         tive sequence); based on rated current Ir

                1
                      p
    T HF 1 = i1rms     i1rms2hmax − i1(f1 )2 · 100       Total harmonic factor in % (current, positive
                                                         sequence)

where
                                                     v
                                                     uhmax
                                                     uX
                                         i1rmshmax = t     i1(fk )2
                                                         k≥1

is the positive sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.

              qP
                n              2
    I2rms =         k≥1 i2(fk ) · Ir /1000               Negative sequence current, RMS value in kA,
                                                         where n is largest harmonic order number of
                                                         all harmonic sources
    i2rms = I2rms·1000
                Ir                                       Negative sequence current, RMS value in
                                                         p.u.

               1
                      p
    T HD2 = i2(f 1)
                       i2rms2hmax − i2(f1 )2 · 100       Total harmonic distortion in % (current, neg-
                                                         ative sequence); based on fundamental fre-
                                                         quency values
              p
    T HD2 =       i2rms2hmax − i2(f1 )2 · 100            Total harmonic distortion in % (current, nega-
                                                         tive sequence)l; based on rated current Ir

                1
                      p
    T HF 2 = i2rms     i2rms2hmax − i2(f1 )2 · 100       Total harmonic factor in % (current, negative
                                                         sequence)

where
                                                     v
                                                     uhmax
                                                     uX
                                         i2rmshmax = t     i2(fk )2
                                                         k≥1

is the negative sequence current, RMS value in p.u. based on rated current Ir , but the harmonic
order k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic
load flow command.
<!-- p.55 -->

                        i0(fout )
    HD0 = √                                    · 100   Harmonic distortion, zero sequence in %; based on
                i0(f1 )2 +i1(f1 )2 +i2(f1 )2
                                                       fundamental frequency values

                        i1(fout )
    HD1 = √                                    · 100   Harmonic distortion, positive sequence in %
                i0(f1 )2 +i1(f1 )2 +i2(f1 )2

                        i2(fout )
    HD2 = √                                    · 100   Harmonic distortion, negative sequence in %
                i0(f1 )2 +i1(f1 )2 +i2(f1 )2

    HD0 = i0(fout ) · 100                              Harmonic distortion, zero sequence in %
    HD1 = i1(fout ) · 100                              Harmonic distortion, positive sequence in %
    HD2 = i2(fout ) · 100                              Harmonic distortion, negative sequence in %

    HF 0 = i0(fout )
            i0rms · 100                                Harmonic factor, zero sequence in %

    HF 1 = i1(fout )
            i1rms · 100                                Harmonic factor, positive sequence in %

    HF 2 = i2(fout )
            i2rms · 100                                Harmonic factor, negative sequence in %

                P
    T P sum =       x=[A,B,C,N ] T P :x                Total active power in MW
                P
    T Qsum =        x=[A,B,C,N ] T Q:x                 Total reactive power in Mvar
                p
    T Ssum =     T P sum2 + T Qsum2                    Total apparent power in MVA

    T cosphisum = TT PSsum
                       sum
                                                       Total power factor

                 √
    T HDbal =        T HD12 + T HD22                         Total harmonic distortion in %, excluding zero se-
                                                             quence
                 √
    T HDtot =        T HD12 + T HD22 + T HD02                Total harmonic distortion in %, including zero sequence
<!-- p.56 -->

    T ADmx =        max        (T AD:x)              Arithmetic distortion in %
                x=[A,B,C,N ]

    T ADint =      max        (T ADint:x)            Arithmetic distortion, integer orders in %, where
                x=[A,B,C,N ]                                                                      
                                                                              n
                                                                    1        P
                                                     T ADint:x = i:x(f    ·     i:x(fk ) − i:x(f1 ) · 100
                                                                                                   
                                                                      1 )   
                                                                                  k≥1
                                                                                integer

    T ADnint =       max       (T ADnint:x)          Arithmetic distortion, non-integer orders in %, where
                 x=[A,B,C,N ]                                                                   
                                                                                      n
                                                                     1
                                                                                      P
                                                     T ADnint:x = i:x(f   ·                     i:x(fk ) · 100
                                                                                                        
                                                                       1)
                                                                                    k>1
                                                                                 non−integer

    T AD 3 =      max      (T ADint:x)               Arithmetic distortion in %, harmonic orders: multi-
               x=[A,B,C,N ]
                                                     ples of three

    T AD 2 =      max      (T ADint:x)               Arithmetic distortion in %, harmonic orders: multi-
               x=[A,B,C,N ]
                                                     ples of two

    T HDint =       max        (T HDint:x)       Total harmonic distortion, integer orders in %, where
                x=[A,B,C,N ]
                                                                 1
                                                                       p
                                                 T HDint:x = i:x(f 1)
                                                                      · irmshmax,int :x2 − i:x(f1 )2 · 100
                                                 (Fundamental frequency values) or
                                                              p
                                                 T HDint:x = irmshmax,int :x2 − i:x(f1 )2 · 100
                                                 (Rated current) and
                                                                   v
                                                                   u hmax
                                                                      P
                                                 irmshmax,int :x = u
                                                                   t      i:x(fk )2
                                                                        k≥1
                                                                      integer

    T HDnint =       max        (T HDnint:x)     Total harmonic distortion, non-integer orders in %,
                  x=[A,B,C,N ]
                                                 where                 p
                                                                 1
                                                 T HDnint:x = i:x(f1)
                                                                      · irmshmax,n-int :x2 − i:x(f1 )2 · 100
                                                 (Fundamental frequency values) or
                                                                p
                                                 T HDnint:x = irmshmax,n-int :x2 − i:x(f1 )2 · 100
                                                 (Rated current) and
                                                                     v
                                                                     u                    hmax
                                                                                           P
                                                 irmshmax,n-int :x = ti:x(f1 )2 +                   i:x(fk )2
                                                                     u
                                                                                       k>1
                                                                                    non−integer

    T HD 3 =       max        (T HDint:x)            Total harmonic distortion in %, harmonic orders:
               x=[A,B,C,N ]
                                                     multiples of three

    T HD 2 =       max        (T ADint:x)            Total harmonic distortion in %, harmonic orders:
               x=[A,B,C,N ]
                                                     multiples of two

    IT mx = max(IT :x)                               IT-Product in kA

Calculation variables:
<!-- p.57 -->

The following calculation variables are available for lines, transformers, series compensation:
               Pn P
 LossesT ot = h≥1 x=[A,B,C,N ] Losses:x            Total losses, including the fundamental in kW,
                                                   where h is the harmonic order and n is largest
                                                   harmonic order number of all harmonic sources
                   Pn       P
    LossesHrm =       h>1    x=[A,B,C,N ] Losses:x       Harmonic losses in kW

    loadingT ot = irmsmax /inom · 100                    Total loading in %

where inom is the nominal current in p.u. (based on Ir ) of the corresponding element.
<!-- p.58 -->

#### 3.2.2 Bus Monitor Variables

Table 3.10 provides the nomenclature used in this section.

                                        Table 3.10: Nomenclature

    Name          Unit     Description

    fk            Hz       Frequency of harmonic order k

    fout          Hz       Output frequency specified by user in Harmonic Load Flow Command
                           (parameter name: ifshow)

    ua (fk )      p.u.     Complex harmonic voltage, phase A. Similar nomenclature is used for
                           the other phases.

    ula (fk )     p.u.     Complex line-line voltage, phase A, where
                           ula (fk ) = ua (fk ) − ub (fk )

    ul:A(fk )     p.u.     Line-line voltage magnitude, phase A, where
                           ul:A(fk ) = |ua (fk ) − ub (fk )|. Similar follows for the other phases.

    ulna (fk )    p.u.     Complex line-neutral voltage, phase A, where
                           ulna (fk ) = ua (fk ) − un (fk ). Similar follows for the other phases.

    uln:A(fk )    p.u.     Line-line voltage magnitude, phase A, where
                           uln:A(fk ) = |ua (fk ) − un (fk )|. Similar follows for the other phases.

    u:A(fk )      p.u.     Voltage magnitude at frequency of harmonic order k

    Unom          kV       Nominal voltage of the busbar

    Zla           Ω        Line impedance, phase A. Similar follows for the other phases.

    Zlna          Ω        Line-neutral impedance, phase A. Similar follows for the other phases.

    Za            Ω        Short-circuit impedance, phase A. Similar nomenclature is used for
                           other phases.

PowerFactory calculates monitor variables for the Harmonic Analysis command (unbalanced
calculation) in the following manner provided that at least one harmonic source in the network
is defined as ‘IEC’ (TypHmccur parameter name: i usym).

Per IEC source (subscript m ≥ 1) and per frequency (fk ), the relevant quantities shown in
Table 3.11 are available for the calculation of bus monitor variables:

                               Table 3.11: IEC sources: given quantities

                                        Complex phase voltage
                                        ua,m (fk )
                                        ub,m (fk )
                                        uc,m (fk )

For non-IEC sources (subscript m = 0), the quantities shown in Table 3.12 are available as a
<!-- p.59 -->

lumped representation of all non-IEC sources, for the calculation of bus monitor variables:

                                   Table 3.12: Non-IEC sources: given quantities

                                            Complex phase voltage
                                            ua,0 (fk )
                                            ub,0 (fk )
                                            uc,0 (fk )

3.2.2.1        Monitor Variables for Output Frequency

The following monitor variables are calculated for user-selected output frequency, fout :

Intermediate variables:
      q P
             N          α
  u:A= [α] m=0 ua,m                           Line-ground voltage, magnitude in p.u., according to IEC-
           q                                  61000-3-6
                     PN            α
    u:B=       [α]    m=0   ub,m
           q         PN            α
    u:C=       [α]    m=0   uc,m

    upc:A = u:A · 100                         Line-ground voltage, magnitude in %
    upc:B = u:B · 100
    upc:C = u:C · 100
                       √
    U :A = u:A · Unom / 3                     Line-ground voltage magnitude in kV
                       √
    U :B = u:B · Unom /√ 3
    U :C = u:C · Unom / 3

    phiu:A                                    (N/A) Voltage angle in deg
    phiu:B                                    (N/A)
    phiu:C                                    (N/A)

    phiurel:A                                 (N/A) Voltage, relative angle in deg
    phiurel:B                                 (N/A)
    phiurel:C                                 (N/A)
<!-- p.60 -->

Monitor variables:
        q P
               N      α
 ul:A = [α] m=0 ula,m                         Line-line voltage magnitude in p.u.
             q         PN             α
    ul:B =       [α]    m=0   ulb,m
             q P
                  N         α
    ul:C =    [α] m=0 ulc,m

    ulpc:A = u:A · 100                        Line-line voltage magnitude in %
    ulpc:B = u:B · 100
    ulpc:C = u:C · 100

    U l:A = u:A · Unom                        Line-line voltage magnitude in kV
    U l:B = u:B · Unom
    U l:C = u:C · Unom

    phiul:A                                   (N/A) Line-line voltage angle in deg
    phiul:B                                   (N/A)
    phiul:C                                   (N/A)

              q P
                   N          α
    uln:A =    [α] m=0 ulna,m                 Line-neutral voltage magnitude in p.u.
              q         PN                α
    uln:B =       [α]    m=0   ulnb,m
              q P
                   N          α
    uln:C =    [α] m=0 ulnc,m
                           √
    U ln:A = uln:A · U nom/ 3                 Line-neutral voltage magnitude in kV
                           √
    U ln:B = uln:B · U nom/ 3
                           √
    U ln:C = uln:C · U nom/ 3

    phiuln:A                                  (N/A) Line-neutral voltage angle in deg
    phiuln:B                                  (N/A)
    phiuln:C                                  (N/A)

    U pht:A = uln:A · U nom                   Phase technology dependent voltage magnitude in kV
    U pht:B = uln:B · U nom
    U pht:C = uln:C · U nom
<!-- p.61 -->

    R:A = ℜ(Z a )                                Line-ground resistance in Ω
    R:B = ℜ(Z b )
    R:C = ℜ(Z c )

    X:A = ℑ(Z a )                                Line-ground network reactance in Ω
    X:B = ℑ(Z b )
    X:C = ℑ(Z c )

    Z:A = |Z a |                                 Line-ground network impedance in Ω
    Z:B = |Z b |
    Z:C = |Z c |

    phiz:A = ϕZ a                                Line-ground angle of network impedance in deg
    phiz:B = ϕZ b
    phiz:C = ϕZ c

    Rl:A = ℜ(Zla )                               Line-line resistance in Ω
    Rl:B = ℜ(Zlb )
    Rl:C = ℜ(Zlc )

    Xl:A = ℑ(Zla )                               Line-line network reactance in Ω
    Xl:B = ℑ(Zlb )
    Xl:C = ℑ(Zlc )

    Zl:A = |Zla |                                Line-line network impedance in Ω
    Zl:B = |Zlb |
    Zl:C = |Zlc |

    phizl:A = ϕZla                               Line-line angle of network impedance in deg
    phizl:B = ϕZlb
    phizl:C = ϕZlc

    Rln:A = ℜ(Zlna )                             Line-neutral resistance in Ω
    Rln:B = ℜ(Zlnb )
    Rln:C = ℜ(Zlnc )

    Xln:A = ℑ(Zlna )                             Line-neutral network reactance in Ω
    Xln:B = ℑ(Zlnb )
    Xln:C = ℑ(Zlnc )

    Zln:A = |Zlna |                              Line-neutral network impedance in Ω
    Zln:B = |Zlnb |
    Zln:C = |Zlnc |

    phizln:A = ϕZlna                             Line-neutral angle of network impedance in deg
    phizln:B = ϕZlnb
    phizln:C = ϕZlnc
<!-- p.62 -->

           q P
                N         α
    u0 =    [α] m=0 |u0m |            Line-ground zero sequence voltage  magnitude in p.u.,
                                      where u0m = 13 ua,m + ub,m + uc,m
                     √
    U 0 = u0 · Unom / 3               Zero sequence voltage magnitude in kV
    U 0x3 = 3 · U 0                   3xU0 in kV
    phiu0                             (N/A) Zero sequence voltage angle in deg

           q P
                N         α
    u1 =    [α] m=0 |u1m |            Line-ground positive sequence voltage magnitude in p.u.,
                                      according to IEC-61000-3-6 where
                                      u1m = 13 (ua,m + a · ub,m + a2 · uc,m ) and a = ̸ 120◦
                     √
    U 1 = u1 · Unom / 3               Line-ground positive sequence voltage magnitude in kV
    phiu1                             (N/A) Line-ground positive sequence voltage angle in deg

           q P
                N         α
    u2 =    [α] m=0 |u2m |            Line-ground negative sequence voltage magnitude in p.u.,
                                      according to IEC-61000-3-6 where
                                      u2m = 13 (ua,m + a2 · ub,m + a · uc,m ) and a = ̸ 120◦
                     √
    U 2 = u2 · Unom / 3               Line-ground negative sequence voltage magnitude in kV
    phiu2                             (N/A) Line-ground negative sequence voltage angle in deg

    u1pc = u1 · 100                   Line-ground positive sequence voltage magnitude in %
    U 1l = u1 · Unom                  Line-line positive sequence voltage magnitude in kV
    U 2l = u2 · Unom                  Line-line negative sequence voltage magnitude in kV
           q         PN         α
    un =       [α]    m=0 |unm |      Neutral-ground voltage magnitude in p.u.
                     √
    U n = un · Unom / 3               Neutral-ground voltage magnitude in kV
    phiun                             (N/A) Neutral-ground voltage angle in deg

    ubf ac = u2
             u1                       Unbalance factor

    R0 = ℜ(Z0)                        Zero sequence resistance in Ω
    X0 = ℑ(Z0)                        Zero sequence network reactance in Ω
    Z0 = |Z0|                         Zero sequence network impedance in Ω
    phiz0 = ϕZ0                       Zero sequence network impedance angle in deg

    R1 = ℜ(Z1)                        Positive sequence resistance in Ω
    X1 = ℑ(Z1)                        Positive sequence network reactance in Ω
    Z1 = |Z1|                         Positive sequence network impedance in Ω
    phiz1 = ϕZ1                       Positive sequence network impedance angle in deg
<!-- p.63 -->

    R2 = ℜ(Z2)                                 Negative sequence resistance in Ω
    X2 = ℑ(Z2)                                 Negative sequence network reactance in Ω
    Z2 = |Z2|                                  Negative sequence network impedance in Ω
    phiz2 = ϕZ2                                Negative sequence network impedance angle in deg

    Rn = ℜ(Z n )                               Resistance, neutral in Ω
    Xn = ℑ(Z n )                               Network reactance, neutral in Ω
    Zn = |Z n |                                Network impedance, neutral in Ω
    phizn = ϕZ n                               Angle of network impedance, neutral in Ω

3.2.2.2        Monitor Variables Considering All Frequencies:

The following monitor variables are calculated considering all frequencies, fk :

Intermediate variables:
           q P
                 N             α
  u:A(fk )= [α] m=0 ua,m (fk )                          Line-ground voltage, magnitude in p.u., according to
                q                                       IEC-61000-3-6
                          PN                   α
    u:B(fk )=       [α]     m=0   ub,m (fk )
                q P
                     N              α
    u:C(fk )=    [α] m=0 uc,m (fk )

               q P
                    N              α
    u0(fk )=    [α] m=0 |u0m (fk )|                     Zero sequence voltage magnitude in p.u. where
                                                        u0(fk ) = 13 ua,m (fk ) + ub,m (fk ) + uc,m (fk )
                                                                                                         

               q P
                    N              α
    u1(fk )=    [α] m=0 |u1m (fk )|                     Positive sequence voltage in p.u. where
                                                        u1m (fk ) = 13 (ua,m (fk ) + a · ub,m (fk ) + a2 · uc,m (fk ))
                                                        and a = ̸ 120◦
               q P
                    N              α
    u2(fk )=    [α] m=0 |u2m (fk )|                     Negative sequence voltage in p.u. where
                                                        u2m (fk ) = 13 (ua,m (fk ) + a2 · ub,m (fk ) + a · uc,m (fk ))
                                                        and a = ̸ 120◦
                  q P
                       N               α
    ul:A(fk ) =    [α] m=0 ula,m (fk )                  Line-line voltage magnitude in p.u.
                  q         PN                     α
    ul:B(fk ) =       [α]      m=0   ulb,m (fk )
                  q P
                       N               α
    ul:C(fk ) =    [α] m=0 ulc,m (fk )
<!-- p.64 -->

Monitor variables:
           qP
               n           2
 urms:A =      k≥1 u:A(fk )                      RMS value of line-neutral voltage in p.u., where n
                                                 is largest harmonic order number of all harmonic
               qP                                sources
                    n           2
    urms:B =        k≥1 u:B(fk )

               qP
                  n             2
    urms:C =        k≥1 u:C(fk )

                             √
    U rms:A = urms:A · Unom / 3                  RMS value of line-neutral voltage in kV
                             √
    U rms:B = urms:B · Unom / 3
                             √
    U rms:C = urms:C · Unom / 3

              qP
                n            2
    u0rms =       k≥1 u0(fk )                    RMS value of zero sequence voltage in p.u., where
                                                 n is largest harmonic order number of all harmonic
                           √                     sources
    U 0rms = u0rms · Unom / 3                    RMS value of zero sequence voltage in kV

              qP
                n            2
    u1rms =       k≥1 u1(fk )                    RMS value of positive sequence voltage in p.u.,
                                                 where n is largest harmonic order number of all har-
                           √                     monic sources
    U 1rms = u1rms · Unom / 3                    RMS value of positive sequence voltage in kV
    U 1lrms = u1rms · Unom                       RMS value of positive sequence line-line voltage in
                                                 kV

              qP
                n            2
    u2rms =       k≥1 u2(fk )                    RMS value of negative sequence voltage in p.u.,
                                                 where n is largest harmonic order number of all har-
                           √                     monic sources
    U 2rms = u2rms · Unom / 3                    RMS value of negative sequence voltage in kV
    U 2lrms = u2rms · Unom                       RMS value of negative sequence line-line voltage in
                                                 kV

    HD:A = u:A(fout )
            u:A(f1 ) · 100                       Harmonic distortion in %; based on fundamental fre-
                                                 quency values
    HD:B = u:B(fout )
            u:B(f1 ) · 100

    HD:C = u:C(fout )
            u:C(f1 ) · 100
<!-- p.65 -->

    HD:A = u:A(fout ) · 100                          Harmonic distortion in %; based on nominal voltage
    HD:B = u:B(fout ) · 100
    HD:C = u:C(fout ) · 100

    HF :A = u:A(fout )
             urms:A · 100                            Harmonic factor in %

    HF :B = u:B(fout )
             urms:B · 100

    HF :C = u:C(fout )
             urms:C · 100

                      u0(fout )
    HD0 = √                                  · 100      Harmonic distortion, zero sequence in %; based on
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2
                                                        fundamental frequency values

                      u1(fout )
    HD1 = √                                  · 100      Harmonic distortion, positive sequence in %
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2

                      u2(fout )
    HD2 = √                                  · 100      Harmonic distortion, negative sequence in %
              u0(f1 )2 +u1(f1 )2 +u2(f1 )2

    HD0 = u0(fout ) · 100                               Harmonic distortion, zero sequence in %; based on
                                                        nominal voltage
    HD1 = u1(fout ) · 100                               Harmonic distortion, positive sequence in %
    HD2 = u2(fout ) · 100                               Harmonic distortion, negative sequence in %

    HF 0 = u0(fout )
            u0rms · 100                                 Harmonic factor, zero sequence in %

    HF 1 = u1(fout )
            u1rms · 100                                 Harmonic factor, positive sequence in %

    HF 2 = u2(fout )
            u2rms · 100                                 Harmonic factor, negative sequence in %

                1
                       p
    T HD:A = u:A(f1)
                           urmshmax :A2 − u:A(f1 )2 · 100           Total harmonic distortion in %; based
                        p                                           on fundamental frequency values
                1
    T HD:B = u:B(f1)
                            urmshmax :B 2 − u:B(f1 )2 · 100

                1
                        p
    T HD:C = u:C(f1)
                         urmshmax :C 2 − u:C(f1 )2 · 100

               p
    T HD:A =       urmshmax :A2 − u:A(f1 )2 · 100                   Total harmonic distortion in %; based
               p                                                    on nominal voltage
    T HD:B =    urmshmax :B 2 − u:B(f1 )2 · 100
               p
    T HD:C =       urmshmax :C 2 − u:C(f1 )2 · 100

                1
                       p
    T HF :A = urms:A       urmshmax :A2 − u:A(f1 )2 · 100           Total harmonic factor in %

                1
                        p
    T HF :B = urms:B        urmshmax :B 2 − u:B(f1 )2 · 100

                1
                        p
    T HF :C = urms:C        urmshmax :C 2 − u:C(f1 )2 · 100
<!-- p.66 -->

where
                                        v
                                        uhmax
                                        uX
                         urmshmax : X = t     u : X(fk )2                       for X = [A,B,C]
                                                   k≥1

is the line-ground voltage, RMS value in p.u. based on nominal voltage , but the harmonic order
k is limited by the max. harmonic order hmax at page Advanced Option of the harmonic load
flow command.

                qP
                    n             2
    ulrms:A =       k≥1 ul:A(fk )                                             RMS value of line-line voltage in p.u.,
                                                                              where n is largest harmonic order num-
                qP                                                            ber of all harmonic sources
                     n             2
    ulrms:B =        k≥1 ul:B(fk )

                qP
                     n             2
    ulrms:C =        k≥1 ul:C(fk )

    U lrms:A = ulrms:A · Unom                                                 RMS value of line-line voltage in kV
    U lrms:B = ulrms:B · Unom
    U lrms:C = ulrms:C · Unom

                         hP                                    i
                1             n
    T AD:A = u:A(f1)
                     ·        k≥1 u:A(fk ) − u:A(f1 )              · 100      Total arithmetic distortion in %, where
                                                                              n is largest harmonic order number of
                         hP                                    i              all harmonic sources
                1          n
    T AD:B = u:B(f1)
                     ·        k≥1 u:B(fk ) − u:B(f1 )              · 100
                         hP                           i
                1           n
    T AD:C = u:C(f1)
                     ·        k≥1 u:C(fk ) − u:C(f 1 )  · 100

                       qP
                1           n            2          2
    T IF :A = urms:A        k≥1 tif (fk ) · u:A(fk )                          Telephone interference factor, where n
                                                                              is largest harmonic order number of all
                       qP                                                     harmonic sources
                1         n                  2 · u:B(f )2
    T IF :B = urms:B         k≥1 tif (fk )            k

                       qP
                1         n                  2 · u:C(f     2
    T IF :C = urms:C         k≥1 tif (fk )               k)

    urmsint =     max (urmsint:x)                                          RMS value of integer orders in p.u.,
                x=[A,B,C]
                                                                           where       s P
                                                                           urmsint:x =        u:x(fk )2
                                                                                            k=2
                                                                                          integer

    urmsnint =     max (urmsnint:x)                                        RMS value of non-integer orders in
                 x=[A,B,C]
                                                                           p.u., where  v
                                                                                        u    n
                                                                                             P
                                                                           urmsnint:x = u
                                                                                        t          u:x(fk )2
                                                                                               k>1
                                                                                            non−integer
<!-- p.67 -->

                                             p
    T HD0 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u0rms2hmax − u0(f1 )2      Total harmonic distortion in %
                                                                            (voltage, zero sequence)
                                             p
    T HD1 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u1rms2hmax − u1(f1 )2      Total harmonic distortion in %
                                                                            (voltage, positive sequence)
                                             p
    T HD2 = u1(f1 )2 +u0(f1 1 )2 +u2(f1 )2       u2rms2hmax − u2(f1 )2      Total harmonic distortion in %
                                                                            (voltage, negative sequence)

where

      • the zero sequence voltage, RMS value in p.u. is:
                                                   v
                                                   uhmax
                                                   uX
                                     u0rmshmax = t       u0(fk )2
                                                                   k≥1

      • the positive sequence voltage, RMS value in p.u. is
                                                   v
                                                   uhmax
                                                   uX
                                       u1rmshmax = t       u1(fk )2
                                                                   k≥1

      • the negative sequence voltage, RMS value in p.u. is
                                                  v
                                                  uhmax
                                                  uX
                                      u2rmshmax = t      u2(fk )2
                                                                   k≥1

based on nominal voltage, but the harmonic order k is limited by the max. harmonic order hmax
at page Advanced Option of the harmonic load flow command.

                  √
    T HDbal =         T HD12 + T HD22                                    Total harmonic distortion in %, exclud-
                                                                         ing zero sequence
                  √
    T HDtot =         T HD12 + T HD22 + T HD02                           Total harmonic distortion in %, includ-
                                                                         ing zero sequence

    T ADmx =          max (T AD:x)                                       Arithmetic distortion in %
                  x=[A,B,C]

    T ADint =         max (T ADint:x)                Arithmetic distortion, integer orders in %, where
                 x=[A,B,C]                                                                          
                                                                            n
                                                                    1      P
                                                     T ADint:x = u:x(f   ·   u:x(fk ) − u:x(f1 ) · 100
                                                                                                 
                                                                      1)
                                                                                 k≥1
                                                                               integer

    T ADnint =         max (T ADnint:x)              Arithmetic distortion, non-integer orders in %, where
                   x=[A,B,C]                                                                    
                                                                                     n
                                                                     1
                                                                                     P
                                                     T ADnint:x = u:x(f   ·                   u:x(fk ) · 100
                                                                                                      
                                                                       1)
                                                                                    k>1
                                                                                 non−integer
<!-- p.68 -->

    T AD 3 =     max (T ADint:x)             Arithmetic distortion in %, harmonic orders: multiples
               x=[A,B,C]
                                             of three

    T AD 2 =     max (T ADint:x)             Arithmetic distortion in %, harmonic orders: multiples
               x=[A,B,C]
                                             of two

    T HDint =      max (T HDint:x)           Total harmonic distortion, integer orders in %, where
                 x=[A,B,C]
                                             T HDint:x  p =
                                                1
                                             u:x(f1 ) ·  urmshmax,int :x2 − u:x(f1 )2 · 100
                                             (Fundamental frequency values) or
                                                          p
                                             T HDint:x = urmshmax,int :x2 − u:x(f1 )2 · 100
                                             (Nominal voltage) and
                                                               v
                                                               u hmax
                                                                  P
                                             urmshmax,int :x = u
                                                               t      u:x(fk )2
                                                                     k≥1
                                                                   integer

    T HDnint =      max (T HDnint:x)         Total harmonic distortion, non-integer orders in %,
                  x=[A,B,C]
                                             where
                                             T HDnint:x p =
                                                1
                                             u:x(f1 ) ·  urmshmax,n-int :x2 − u:x(f1 )2 · 100
                                             (Fundamental frequency values) or
                                                           p
                                             T HDnint:x = urmshmax,n-int :x2 − u:x(f1 )2 · 100
                                             (Nominal voltage) and
                                                                 v
                                                                 u        hmax
                                                                           P
                                             urmshmax,n-int :x = t                 u:x(fk )2
                                                                 u
                                                                        k>1
                                                                     non−integer

    T HD 3 =      max (T HDint:x)            Total harmonic distortion in %, harmonic orders:
                x=[A,B,C]
                                             multiples of three

    T HD 2 =      max (T ADint:x)            Total harmonic distortion in %, harmonic orders:
                x=[A,B,C]
                                             multiples of two

    T IF mx =     max (T IF :x)              Total interference factor, for harmonic orders
                x=[A,B,C]
<!-- p.69 -->

                Pn
    uasum:A =     k≥1 u:A(fk )                   Arithmetic voltage sum in p.u., where n is largest har-
                 Pn                              monic order number of all harmonic sources
    uasum:B =     k≥1 u:B(fk )

                 Pn
    uasum:C =     k≥1 u:C(fk )

    uasummx =      max (uasum:x)                 Arithmetic voltage sum in p.u.
                 x=[A,B,C]

    uasumint =     max (uasumint:x)              Arithmetic sum of integer harmonics in p.u., where
                 x=[A,B,C]
                                                                     n
                                                                     P
                                                 uasumint:x =               u:x(fk )
                                                                    k=2
                                                                  integer

    uasumnint =       max (uasumnint:x)          Arithmetic sum of integer harmonics in p.u., where
                  x=[A,B,C]
                                                                          n
                                                                          P
                                                 uasumnint:x =                    u:x(fk )
                                                                       k>1
                                                                    non−integer
<!-- p.70 -->

## 4 Calculation Considering IEC Flicker Sources

PowerFactory calculates monitor variables for the Flicker Assessment calculation within the
Harmonic Load Flow command if at least one flicker source is identified in the network. Such
sources may include asynchronous machines (ElmAsm), doubly-fed asynchronous machines
(ElmAsmsc) and static generators (ElmGenstat).

The calculation of flicker sources in the network is always based on the fundamental frequency.
Quantities are computed for busbars only. Table 4.1 provides the nomenclature used in this
section; detailed derivation of these quantities can be found in [1].

                                        Table 4.1: Nomenclature

    Name           Unit    Description

    ψk             deg     Network impedance angle, as seen by WTG k

    va             m/s     Annual average wind speed in m/s

    c(ψk ,va )             Flicker coefficient for continuous operation of the WTG

    Sn             VA      Rated apparent power of WTG

    Sk             VA      Short-circuit apparent power of grid

    N wt           -       Number of WTGs connected to PCC

    i              -       The ith WTG

    N10            -       Maximum number of switching operations within a 10-minute period

    N120           -       Maximum number of switching operations within a 120-minute period

    kf             -       Flicker step factor

    ku             -       Voltage change factor
<!-- p.71 -->

### 4.1 Balanced and Unbalanced Calculations

4.1.0.1      Bus Monitor Variables

                      qP
                         Nwt                          2
    PstΣ c = S1k ·          i=1 (ci (ψk ,va ) · Sn,i )                    Short-term flicker disturbance factor
                                                                          (continuous operation of the WTG)
                      qP
                            Nwt                        2
    PltΣ c = S1k ·          i=1 (ci (ψk ,va ) · Sn,i )                    Long-term flicker disturbance factor
                                                                          (continuous operation of the WTG)
                      hP                                          i0.31
                        Nwt
    PstΣ s = S18k ·        i=1 N10,i · (kf,i (ψk ) · Sn,i )
                                                            3.2
                                                                          Short-term flicker disturbance factor
                                                                          (switching operation of the WTG)
                      hP                                          i0.31
                        Nwt
    PltΣ s = S8k ·      i=1 N120,i · (kf,i (ψk ) · Sn,i )
                                                          3.2
                                                                          Short-term flicker disturbance factor
                                                                          (switching operation of the WTG)

    d = 100 · ku (ψk ) · SSnk                                             Relative voltage change due to the
                                                                          switching operation of a single WTG
                                                                          in % (Note: only maximum for entire
                                                                          network reported)
<!-- p.72 -->

## 5 Frequency Dependent Mutual Data

The Frequency Dependent Mutual Data element ElmMut is used to calculate mutual impedances
between buses. It can be used to inspect the off-diagonal elements of the impedance matrix.

For further information, please refer to the Technical Reference of the Frequency Dependent
Mutual Data.
<!-- p.73 -->

## 6 Frequency Dependent Network Equivalent Data

The Frequency Dependent Network Equivalent Data element is used to calculate equivalent
impedances and admittances between buses.

The purpose of this element is to provide a means to access the frequency dependent network
equivalent self- and mutual impedances and admittances of the selected buses.

For further information, please refer to the Technical Reference of the Frequency Dependent
Network Equivalent Data
<!-- p.74 -->

## 7 References

[1] IEC 61400 Part 21: Measurement and Assessment of Power Quality Characteristics of Grid
    Connected Wind Turbines, 2001.
[2] Standards Australia. AS/NZS61000.3.6:2001 Electromagnetic compatibility (EMC) - Limits
    - Assessment of emission limits for distorting loads in MV and HV power systems (IEC
    61000-3-6:1996).
