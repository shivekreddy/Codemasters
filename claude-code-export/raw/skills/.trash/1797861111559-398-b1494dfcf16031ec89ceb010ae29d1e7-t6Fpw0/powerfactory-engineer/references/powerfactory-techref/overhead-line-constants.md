# PowerFactory 2025 Technical Reference: Overhead Line Constants (TypGeo, TypTow, TypCon)

Source: `TechRef_OverheadLineConstants.pdf`, DIgSILENT PowerFactory 2025, 26 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 Introduction (p.5)
- 2 Definition in Terms of Geometrical Data (p.5)
- 3 Conductor Type (p.6)
  - 3.1 Geometrical Mean Radius (GMR) of a Conductor (p.6)
    - 3.1.1 GMR of solid conductors (p.6)
    - GMR of tubular conductors (p.7)
    - 3.1.3 Numerical example (p.8)
  - 3.2 Bundle Conductor (p.8)
- 4 Calculation of Overhead Line Constants (p.9)
  - 4.1 Series Impedance (p.9)
    - 4.1.1 Internal impedance (p.10)
    - 4.1.2 Geometrical impedance (p.11)
    - 4.1.3 Earth return impedance (p.12)
    - 4.1.4 Series impedance matrix (p.14)
  - 4.2 Shunt Capacitance (p.15)
    - 4.2.1 Shunt Conductance (p.16)
  - 4.3 Transposition (p.17)
    - 4.3.1 None (p.17)
    - 4.3.2 Circuit-wise (p.17)
    - 4.3.3 Symmetrical (p.17)
    - 4.3.4 Perfect (p.18)
  - 4.4 Output Results (p.18)
- 5 Definition in Terms of Electrical Data (p.20)
- A Parameter Definitions (p.21)
- B References (p.24)

---
<!-- p.5 -->

## 1 Introduction

This document describes the calculation of the electrical parameters of an overhead line system
from its configuration characteristics such as tower geometry, conductor types, number, phasing
and grounding condition of its circuits, etc. The calculation function is available for lines having
a tower type (TypTow) or a tower geometry type (TypGeo).

The line parameters calculation function, or ‘line constants’, supports overhead line systems
with any number of parallel circuits of the same or different nominal voltage, 3-ph, 2-ph and
single-phase, with or without earth wires and neutral conductors and different types of trans-
positions. The calculation accounts for the skin effect in the conductors and for the frequency
dependency of the earth return path.

The calculation function can be used in a stand-alone mode, in which case PowerFactory prints
the calculation results (impedance and admittance matrices) to the output window, or it can be
automatically called by the line (ElmLne) or line coupling (ElmTow) elements when associated
with a tower type (TypTow) or a tower geometry type (TypGeo). In the latter case, the parameter
calculation function will automatically return the resulting impedance and admittance matrices
of the overhead line system to the simulation model.

Finally, the tower type (TypTow) also supports the definition of the tower in terms of its electrical
parameters, so that the user has the option to enter the impedance and admittance matrices
either in natural or in sequence components. This is useful when the user has to define an
unbalanced system (eg. untransposed line) with multiple circuits not supported by the line type
(TypLne).

## 2 Definition in Terms of Geometrical Data

The overhead line system is defined in terms of geometrical data, i.e. the physical dimensions
of the towers (geometrical data) and the conductor data. The model consists in the conductor
types (TypCon) and the tower geometries (TypTow or TypGeo).

The input parameters of the conductor type are listed in Table A.1 and discussed in 3.

The geometry of the tower is entered in either a tower type (TypTow) or a tower geometry type
(TypGeo). In the tower type (TypTow) the user associates corresponding conductor types of
each circuit to the geometry of the tower. The tower type (TypTower ) therefore contains all
required data of the overhead line system for the calculation of the electrical parameters. The
tower geometry type (TypGeo) however, does not contain a reference to the conductor type, so
that the definition is not complete. The conductor types are added later in the line (ElmLne)
or coupling (ElmTow) elements. For that reason the tower geometry type (TypGeo) is more
flexible, and should be therefore the preferred option when combining the same tower geometry
with different conductor types. This is often the case in distribution systems.

The input parameters of the tower type (TypTow) are shown in Table A.3 and those of the tower
geometry type (TypGeo) in Table A.2. The calculation of the electrical parameters is discussed
in 4.
<!-- p.6 -->

## 3 Conductor Type

         The geometrical and electrical characteristics of the conductor are defined in a conductor type
         (TypCon). The user has the option between solid and tubular conductors, and between single
         conductors and a bundle of sub-conductors (number of sub-conductors >1) in which case the
         bundle spacing must be specified.

         The parameters of the sub-conductors are used to calculate the internal impedance. These
         parameters are the DC resistance, the diameter (or radius) and the internal inductance. The
         internal impedance can be also defined in terms of relative permeability or geometrical mean
         radius GMR as explained in 3.1.

          If the Skin effect option is selected, the calculation of the internal impedance will account for the
If the “Skin
          skineffect”
                effect flag is asserted,
                        (using           the calculation
                                Bessel functions)        of the internal
                                                  as described            impedance
                                                                 in section 4.      will account for the skin effect
(Bessel functions) as described in 4.

### 3.1 Geometrical Mean Radius (GMR) of a Conductor

3.1 Geometrical   mean radius (GMR) of a conductor
          The Geometrical Mean Radius (GMR) is usually provided in manufacturers’ data sheets. This
Geometrical Mean Radius (GMR) is usually provided in manufactures´ datasheets. This is the data the user is
          is the data the user is encouraged to provide as input for the conductor type definition.
encouraged to give as input for the conductor type definition.
          If not available, PowerFactory can calculate the GMR at power frequency using the conductor
          diameter  (or radius)
If not available, Power         or can
                          Factory  the relative permeability
                                       also calculate the GMR(assuming
                                                                at powera frequency
                                                                          uniform current distribution
                                                                                    starting from theover the
                                                                                                       conductor
          conductor cross-section). The influence of elementary wires is not taken into account [1, 3, 4].
diameter (or radius) or the relative permeability; however, under the assumption of an uniform current
distribution over its cross section. In other words, the influence of elementary wires is not taken into account.

#### 3.1.1 GMR of solid conductors

3.1.1 GMR of solid conductors
        Consider a solid conductor of non-magnetic material and radius r as depicted in Figure 3.1.
Consider a solid conductor of nonmagnetic material and radius r as depicted in Figure 2.

                                               Figure 3.1: Solid conductor
                                               Figure 2: Solid conductor

From theFrom
         magnetic field theory,
              magnetic           the auto
                         field theory, the inductance  of the
                                           self-inductance  ofconductor can be
                                                               the conductor outcalculated as indistance
                                                                                 at any point,   (1),    D
        from the conductor centre, can be calculated as in (1),
                                                      m     m        æ 1 ö
                                              Lself = µ00 + µ00 × lnçD  ÷                                             (1)
                                               Lself =8p + 2p · ln è 2 × r ø                                 (1)
                                                        8π      2π         r

where thewhere
            first term   of the
                   the first    sum
                             term of is
                                     thethe internal inductance
                                          summation               associated
                                                       is the internal        with the
                                                                       inductance      magnetic
                                                                                   associated   fluxthe
                                                                                              with    inside the conductor
                                                                                                        magnetic
(2) and the second one represents the external inductance associated to the external flux (3).
         flux  inside  the  conductor  (6) and the second   term  represents the external inductance   associated
         with the external flux (3).
                                                                      m0
                                                       Lint ernal =                                                     (2)
                                                                      8p
         Overhead Line Constants (TypGeo, TypTow, TypCon)
                                                              m0      æ 1 ö
                                                Lexternal =      × ln ç     ÷                                           (3)
                                                              2p      è 2×r ø
<!-- p.7 -->

#### GMR of tubular conductors

                                                                        µ0
                                                      Linternal =                                           (2)
                                                                        8π

                                                                                   
                                                               µ0               D
                                                Lexternal =       · ln                                      (3)
                                                               2π               r

         In terms of the GMR of the conductor, (1) can be rewritten as (4)

                                                                                   
                                                        µ0               D
                                                Lself =    · ln                                             (4)
                                                        2π              GM R

         Therefore, using (1) and (4) the following expression can be deduced for the GMR of a solid
         conductor under the above-mentioned assumptions:

                                                                           1
                                                     GM R = r · e− 4                                        (5)

         For a solid conductor of magnetic material with a Relative Permeability µr the internal induc-
         tance and the GMR are calculated as:

                                                                    µ0 · µr
                                                    Linternal =                                             (6)
                                                                      8π

                                                                           µr
                                                     GM R = r · e− 4                                        (7)

3.1.2 GMR
       3.1.2 of tubular
              GMR         conductors
                   of tubular conductors

A similar A similar procedure
          procedure             canto
                      can be used   becalculate
                                        used to calculate
                                                the GMR ofthea GMR   of conductor.
                                                               tubular  a tubular conductor.
                                                                                    A uniformAmagnetic
                                                                                                uniform distri-
                                                                                                        distribution of
          bution of the current over the conductor  cross-section is assumed   as  in the previous
the current over the conductor section is here to be assumed as in the preceding case as well.     subsection.

                                             Figure 3.2: Tubular conductor

                                             Figure 3: Tubular conductor.
         For the tubular non-magnetic conductor depicted in Figure 3.2, the self-inductance is calculated
         as in (8):
For the tubular conductor depicted in Figure 3, the auto inductance is calculated as in (6):
                                       "                               #
                                 µ0é       q4              3q 2 2− r2 2 ù µ0
                                                                              
                                                       r                        D
                         Lself m
                               =     ·   q 4      · ln r − 3q2 - r2 + m· ln      æ 1                    ö   (8)
                                 × ê (r − q ) × ln q - 4 · (r − q ) ú +2π 0 × lnr
                                                2
                        L = 0 2π         2    2
                                                                                                  ç     ÷             (6)
                                2p ê ( r 2 - q 2 )2   q 4 × ( r 2 - q 2 ) ú 2p                    è 2×r ø
                         self

                                     ë the internal inductance, and thusû for the tubular conductor:
         Again, the first term represents

Again, the first term represents the internal inductance, and thus for the tubular conductor:
         Overhead Line Constants (TypGeo, TypTow, TypCon)

                                           m0 é          q4                r      3q 2 - r 2 ù
                                  Lint =       ×ê                   × ln        -           2 ú
                                                                                                                      (7)
                                                     2        2 2                     2
<!-- p.8 -->

                                        "                                         #
                                   µ0         q4             r     3q 2 − r2
                            Lint =    ·               2 · ln q − 4 · (r 2 − q 2 )              (9)
                                   2π     (r2 − q 2 )

Between (4) and (8), equation (10) results, and the GMR of a tubular conductor is expressed
as:

                                             "                                    #
                                          3q 2 − r2     q4          r
                          GM R = r · exp     2    2
                                                    −        2 · ln                          (10)
                                         4 (r − q ) (r − q )
                                                      2    2        q

It should be re-emphasized that (5) and (10) assume a uniform distribution of the current over the
cross-section of the conductor and therefore the elementary wires are not taken into account.

#### 3.1.3 Numerical example

For an Al/St Conductor, 120/20 mm2 , Radius 7.75 mm and q/r= 0.367, the following values can
be verified in PowerFactory(D in Eq. 8 is assumed to 1 m):

    • From Eq. (9), Linternal =0,039255 mH/km

    • From Eq. (8), Lself = 1,0113 mH/km
    • From Eq. (10), GMR = 6.3689 mm

### 3.2 Bundle Conductor

Bundle conductors are frequently used in high voltage transmission lines to reduce corona
losses and fulfil electromagnetic radiation requirements. Two or more sub-conductors per phase
are held together by spacers forming a symmetrical bundle conductor.

For the calculation of electrical parameters, PowerFactory replaces the bundle sub-conductors
with a conductor of equivalent radius. Subsequent calculations of line parameters (internal
impedance and geometrical impedance due to external flux) are then carried out considering
this equivalent single conductor as if it were located in the middle of the bundle.

This approach is based on the following two assumptions:

    • The bundle is symmetrical
    • The current distribution among the sub-conductors within a bundle is uniform

Under these assumptions, the radius of the equivalent conductor will be:

                                                   √
                                                   n
                                           rB =        n · r · Rn−1                          (11)

where r is the radius of an individual sub-conductor, n is the number of sub-conductors and R
the radius of the bundle (calculated from the bundle spacing a as depicted in Figure 3.3).
<!-- p.9 -->
        §   The current distribution among the subconductors within a bundle is uniform

    Under these assumptions, the radius of the equivalent conductor will be:

                                                  rB = n n × r × R n-1                                            (9)

## 4 Calculation of Overhead Line Constants

    where r is the radius of an individual subconductor, n the number of subconductors and R the radius of the
    bundle (calculated from the bundle spacing a as depicted in Figure 4 ).
                                                                   2r

                                         R

                                                                               a

      Figure 3.3: Symmetrical bundle of radius R with n sub-conductors. Bundle spacing a.
              Figure 4: Symmetrical bundle of radius R with n subconductors. Bundle spacing a

    The relationship between the bundle spacing a and angle a is given by:
The relationship between the bundle spacing a and angle α is given by:
                                                               æp ö
                                                  a = 2 R × sinç  π÷ 
                                                  a = 2R · sinè n ø
                                                                   n
    The equivalent GMR results:
The equivalent GMR results:
                                           GMRB = n n × GMR × R n-1                                              (10)
                                                  √n
                                          GM RB = n · GM R · Rn−1                                                       (12)
    where GMR is the geometrical mean radius of individual sub-conductor in bundle.
where GMR is the geometrical mean radius of individual sub-conductor in bundle.

A different method for calculating line parameters of bundle conductors involves computing the
parameters
     O v e r h e a d for
                      L i n each
                            e S y s t sub-conductor
                                      ems           as if it were represented as an individual conductor.
                                                                                               P a g e 8 o f 2 2Since
all sub-conductors within a bundle have the same voltage, the order of the geometrical matrices
is then reduced to matrices of equivalent phase conductors. Even though a non-symmetrical
bundle conductor can also be considered in this case, a uniform current distribution among sub-
conductors within the bundle is still to be assumed. Differences between both methods seem to
be very minor and therefore not relevant. PowerFactory supports the first approach described
above.

For calculating the internal impedance of the bundle, the internal impedance of one sub-conductor
must be divided by the number of sub-conductors n.

4     Calculation of Overhead Line Constants

### 4.1 Series Impedance

The line impedance consists of three components:

                                   ′       ′
    1. The internal impedance ZInt    = RInt  (ω)+jω·L′ Int (ω), which accounts for the voltage drop
       due to conductor resistance and the magnetic field inside the conductor itself. Because of
       the skin effect, both the internal reactance and resistance are frequency dependent.
                                  ′
    2. Geometrical impedance ZG     , being the impedance of an ideal conductor without any mag-
       netic field inside and an ideally-conducting ground. The geometrical inductance is not
       frequency dependent.
                                ′
    3. Earth correction term ZE   = Rt′ (ω) + jω · L′ t (ω), a frequency-dependent term considering
       finite earth conductivity and proximity effects. It depends on the earth resistivity and the
       line geometry (different coefficients for self- and mutual-impedances).
<!-- p.10 -->

#### 4.1.1 Internal impedance

Without considering skin effect

If skin effect is not considered (Skin effect flag in the conductor type), the following formulae are
used for the calculation of the internal impedance:

                                                ′      ′
                                               ZInt = RInt + jωL′Int                                    (13)

                                                       ′
                                                      RInt = RDC                                        (14)

                                                      µ0
                            
                            
                                                     8π                             solid conductor
                  L′Int =            h                                          i                       (15)
                             µ0 ·            q4                 3q 2 −r 2
                                                      · ln rq − 4·(r                tubular conductor
                            
                                2π       (r 2 −q 2 )2                2 −q 2 )

where RDC is the DC resistance of the conductor Ω/km and r and q the outside and inside
radius of the tubular conductor, respectively.

Considering skin effect

If the skin effect is considered, the internal impedance of the conductor becomes a function of
the frequency and it is calculated using the complex Bessel functions:

                                      1        p  J ς · √−j 
                                                         0
                                ZInt = · RDC · ς · −j ·       √                                        (16)
                                      2                 J1 ς · −j

where

                                                           ω · µr · µ0
                                                     r
                                           ς =r·                       =r·m                             (17)
                                                                ρ

                                                  ∞                 k    x n+2k
                                                  X         (−1)
                                     Jn (x) =                         ·                                 (18)
                                                        k! · (n + k)!     2
                                                  k=0

The parameter
                                                               ω · µr · µ0
                                                           r
                                                  m=
                                                                    ρ
in (17) is the reciprocal (absolute value) of the complex depth of penetration p. Eq. (17) can
also be expressed in terms of the DC resistance of the conductor as follows:

                                                           r
                                                               ω · µr · µ0
                                                   ς=                                                   (19)
                                                                RDC · π

The relative permeability µr accounts for the conductor geometry (µr = 1 for solid conductor
and µr ≤ 1 for tubular conductors), with µr ̸= 1 if the conductor material is magnetic.
<!-- p.11 -->

Temperature coefficient

If the Temperature Dependency of lines/cables option is enabled in the Load Flow command,
the resistivity of the conducting layers is adjusted by the following equation:

                                     ρT = ρ20◦ C · [1 + α (T − 20)]

where α is the temperature coefficient of resistance. The resistivities and temperature coeffi-
cient of common metals are given in Table 4.1 for reference.

                 Table 4.1: Resistivities and temperature coefficient of resistance

          Material                       Resistivity at 20           Temperature coefficient
                                         ◦
                                           C [µΩ.cm]                 at 20◦ C [1/◦ C]
          Aluminum                       2.83                        0.0039
          Copper, hard drawn             1.77                        0.00382
          Copper, annealed               1.72                        0.00393
          Brass                          6.4-8.4                     0.0020
          Iron                           10                          0.0050
          Silver                         1.59                        0.0038
          Steel                          12-88                       0.001-0.005

#### 4.1.2 Geometrical impedance

                                             ′            µ0
                                            ZGii = jω        Nii                               (20)
                                                          2π

                                             ′            µ0
                                            ZGik = jω        Nik                               (21)
                                                          2π

By default (i.e. when using Carson’s formula), the frequency independent coefficients N are
calculated as follows:

                                                           2hi
                                              Nii = ln                                         (22)
                                                            ri

                                                           d′ik
                                              Nik = ln                                         (23)
                                                           dik

where hi , dij and ri are as defined in Figure 4.1.

If using the Deri-Semlyen option, these coefficients are instead [3]:

                                                        2(hi + p̄)
                                           Nii = ln                                            (24)
                                                           ri

                                              s
                                                   (hi + hk + 2p̄)2 + x2ik
                                   Nik = ln                                                    (25)
                                                            dik
<!-- p.12 -->

where hi , dij and ri are as defined in Figure 4.1, and p̄ represents a complex depth:
                                                r
                                                     ρ
                                           p̄ =                                              (26)
                                                  jωµ0

                       ri
             i                           rk
                            dik
                                             k
            hi
                 ϑik
                                        hk
                                   '
                              d   ik

                                        k'

                 i'

    Figure 4.1: Calculation of the geometrical coefficients. Conductor profiles between towers.

For bundle conductors, the radius ri in (17) is to be replaced by the equivalent radius as calcu-
lated in (11).

hi is the average height above ground of conductor i. If the conductor profile can be described
as a parabola (which is quite accurate for spans below 500 meters), then the average height
above ground is:
                                            2              1
                           hi = haverage = · hmidspan + · htower
                                            3              3
where hmidspan is the conductor height at midspan and htower at tower as shown in Figure (4.1).

When using the tower type (TypTow), the user should enter the average height of a conductor
(i.e. considering already the sag).

When using the tower geometry type (TypGeo), the user can enter the actual conductor height
at the tower, while the sag can be defined in the line couplings (ElmTow). PowerFactory will
then consider the average height of the conductor as:

                                                                   2
                                       hi = haverage = htower −      · sag
                                                                   3

#### 4.1.3 Earth return impedance

Carson’s Formula The impedance of the earth return path is calculated by default in Power-
Factory according to the Carson’s series which is given by:

                                                  ′      µ0
                                                 ZE =ω      (P + jQ)                         (27)
                                                         π
<!-- p.13 -->

The coefficients P and Q are highly frequency dependent and are calculated as follows when
x <= 5 (x is defined below):
       π
    P = −
       8
       − b1 x cos ϑ + b2 (c2 − ln x) x2 cos 2ϑ + x2 ϑ sin 2ϑ + b3 x3 cos 3ϑ − d4 x4 cos 4ϑ
                                                           

       − b5 x5 cos 5ϑ + b6 (c6 − ln x) x6 cos 6ϑ + x6 ϑ sin 6ϑ + b7 x7 cos 7ϑ − d8 x8 cos 8ϑ . . .
                                                             
                                                                                                     (28)

       1
    Q = (k − ln x) +
       2
       + b1 x cos ϑ − d2 x2 cos 2ϑ + b3 x3 cos 3ϑ − b4 (c4 − ln x) x4 cos 4ϑ + x4 ϑ sin 4ϑ
                                                                                          

       + b5 x5 cos 5ϑ − d6 x6 cos 6ϑ + b7 x7 cos 7ϑ − b8 (c8 − ln x) x8 cos 8ϑ + x8 ϑ sin 8ϑ . . .
                                                                                            
                                                                                                     (29)

where:
       √
x = 2hi µ · κ · ω for the self-impedance
       √
x = dij µ · κ · ω for the mutual impedance

ϑii = 0 for the self-impedance

ϑik = acos( hid+h
               ′
                 k
                   ) for the mutual impedance
                ik

and

                                                                sign
                                             bi = |bi−2 |
                                                            i · (i + 2)

sign = +1 for I = 1,2,3,4. . . .

sign = -1 for I = 5,6,7,8 . . . and alternating after 4 terms
                                                            1    1
                                             ci = ci−2 +      +
                                                            i   i+2
                                                          π
                                                  di =      · bi
                                                          4
                                           1
                                       k=    + ln 2 − C = 0,61593
                                           2
                                              n
                                                          !
                                             X    1
                                   C = lim          − ln n = 0,577215
                                      n→∞
                                             ν=1
                                                 ν

Following initial values are being used:
                                                            √
                                                              2
                                                   b1 =
                                                             6
                                                            1
                                                    b2 =
                                                            16
                                             5
                                      c2 =     − C + ln 2 = 1,3659315
                                             4

When x > 5, the coefficients P and Q are calculated as follows:
<!-- p.14 -->

                                                          √                                                      !
                                        1        cosϑ         2 · cos2ϑ cos3ϑ 3 · cos5ϑ 45 · cos7ϑ
                                    P =√ ·            −                +     +         −                                    (30)
                                         2         x             x2       x3      x5        x7

                                                                                                        
                                                 1        cosϑ cos3ϑ 3 · cos5ϑ 45 · cos7ϑ
                                             Q =√ ·           −     +         +                                             (31)
                                                  2         x    x3      x5        x7

            1
      k=      + ln 2 - C = 0,Approximation
                              61593
            2 Deri-Semlyen                      The impedance of the earth return path for overhead lines
               can be optionally calculated using the approximation proposed by Deri and Semlyen [2, 3] by
            selecting the option Deri-Semlyen in the associated line or tower dialog. This approximation
             æ considered
            is  n
                  1        toö be highly accurate [3] and uses relatively simple formulae for the series and
     C = limmutual
             ç
            n ®¥
                     å
                     - ln n ÷ = 0as
                    impedances,
                   è n =1 n
                                   ,577215
                                    ø
                                     shown below:

                                                                                                            
                                                                          µ0 2(hi + p̄)
                                           Zii′ = Ri−internal
                                                   ′
                                                              +j·       ω    ln            ′
                                                                                        + Xi−internal                       (32)
Following initial values are being used:                                  2π    ri

                                                                        s
           2       1                                        µ0              (hi + hk + 2p̄)2 + x2ik
     b1 =    b2 =                                   ′
                                                   Zik =j·ω
                                                            2π
                                                               ln
                                                                                     dik
                                                                                                                            (33)
          6       16
                 where hi , hk and ri are as defined in Figure 4.1, and R′                     and X ′           are the per-unit
         5 length AC internal resistance and internal reactance ofi−internal      i−internal

     c2 = - C + ln 2 = 1,3659315                                   conductor i, respectively.
         4

#### 4.1.4 Series impedance matrix

4.1.4 Series impedance matrix

Figure 6: Definition ofFigure
                        the self
                              4.2:(left) and of
                                   Definition mutual
                                                the self(right)   impedance
                                                         (left) and            of a
                                                                    mutual (right)   line.
                                                                                   impedance of a line.

According to Figure 6 the self and mutual impedances can hence be expressed as follows:
               According to Figure 4.2 the self and mutual impedances can hence be expressed as follows:

      Z 'ii = Z 'Gii + Z ' Eii + Z ' Lii                                                                                      (25)
                                                           Zii′ = ZGii
                                                                   ′      ′
                                                                       + ZEii    ′
                                                                              + ZLii                                        (34)

      Z 'ij = Z 'Gij + Z ' Eij                                                                                                 (26)
                 Overhead Line Constants (TypGeo, TypTow, TypCon)

It should be noticed that even though when Z ' ij defines a mutual impedance, it still has a real component due to
<!-- p.15 -->

                                            ′     ′      ′
                                           Zij = ZGij + ZEij                                  (35)

                                      ′
It should be noted that even though Zij defines a mutual impedance, it still has a real component
due to the resistance of the earth return path.

For an overhead line with multiple conductors, the voltage drop along the line can be written
in terms of an impedance matrix, which relates the voltage drop along every conductor to the
currents across them:
                                       ∆U = Z × I
The dimension of the matrix depends on the total number of conductors in the line and therefore
corresponds to the number of phase conductors plus the number of earth wires. Such a matrix
is called the “natural” impedance matrix of the line.

                                                          
                                   ∆UE     ZEE        ZEP     I
                                        =                   × E
                                   ∆UP    ZP E        ZP P    IP

When using the impedance matrix in a three-phase model, it must be reduced to the number of
phase conductors. Therefore, an ideal grounding is considered leading to the assumption that
there is no voltage drop across the earth conductors. The reduced matrix is hence:
                                                −1
                                                       
                        ∆UP = ZP P − ZP E ZEE      ZEP IP = Zred IP

If a detailed modelling of earth wires is required, earth wires must be entered as phase conduc-
tors.

The symmetrical impedance matrix is calculated as follows:

                                          Z012 = S · Zred · T

                           
            1       1    1
                                                    ◦
where T =  1       a2   a , S = T −1 and a = ej120
            1       a    a2

For perfectly transposed lines, the resulting symmetrical matrix is diagonal, with all off-diagonal
elements equal to zero, and hence there is no coupling between sequence modes. In this case,
the resulting matrix looks like:
                                                                      
                                     Zs + 2Zm       0           0
                          Z012 =         0      Zs − Zm        0      
                                          0         0      Zs − Zm

where Zs is the self impedance and Zm the mutual impedance of the perfectly transposed line.

### 4.2 Shunt Capacitance

The natural potential coefficient matrix P relates the voltage to the charge of each conductor.
The dimension of this “natural” matrix corresponds to the number of phase conductors + the
number of earth wires.
                                          U =P ×Q

The natural potential coefficient matrix P is printed in the output window when pressing the
Calculate button in TypTow. The natural matrix of capacitance coefficients can be obtained by
inverting the natural potential coefficient matrix.
<!-- p.16 -->

Analogous to the impedance matrix, the matrix of potential coefficients is also reduced to the
number of phase conductors, under the assumption that the voltage at the earth wires is zero.
It follows:                                                
                            UE         PEE PEP             QE
                                  =                   ×
                            UP         PP E PP P           QP
                                            UE = 0
                                                   −1
                                                        
                                 UP = PP P − PP E PEE PEP · QP
and hence the reduced coefficient matrix is
                                                  −1
                                                        
                              Pred = PP P − PP E PEE PEP

The matrix of capacitance coefficients can be obtained now by inverting the potential coefficient
matrix:
                                                   −1
                                         Cred = Pred

Using the same transformation matrix T and S as for the impedance, we can now calculate the
symmetrical admittance matrix as follows:

                                         C012 = S · CRST · T

As in the impedance case, the resulting symmetrical matrix Z012 is diagonal only for perfectly
transposed lines, with all off-diagonal elements equal to zero. Hence there is no coupling be-
tween sequence modes. In this case, the resulting admittance matrix looks like:

                                                                      
                                    Cs − 2 · Cm       0           0
                           C012 =       0         Cs + Cm        0    
                                         0            0        Cs + Cm

where Cs is the self capacitance and Cm the coupling capacitance of the perfectly transposed
line.

#### 4.2.1 Shunt Conductance

A shunt conductance can be directly defined in µS/km either in:

    • TypTow

    • ElmTow if the number of overhead line systems is higher than one or if a TypGeo is used
      for the geometry definition of the overhead line system
    • ElmLne on the Overhead Line Configuration tab if the line is assigned a Tower Geometry
      Type.

The shunt conductance is added to all diagonal elements of the admittance matrix. In the case
a constant parameter model is used, the shunt conductance is instead lumped at each terminal.
<!-- p.17 -->

### 4.3 Transposition

PowerFactory supports various transposition options for line and line coupling elements (ElmLne
and ElmTow, respectively). The transposition can be selected either by a Transpose flag in the
tower type (TypTow) and a selection of the type of Transposition; or by a Transpose flag in
the line coupling element (ElmTow) (if a tower geometry type (TypGeo) instead of a tower type
(TypTow) has been chosen) and a selection of the type of Transposition. The options available
are described below.

#### 4.3.1 None

The line is not transposed and each wire in the line maintains its position for the entire length
of the line. There will be mutual coupling between the phases of each circuit and between the
phases of one circuit and the phases of the other circuits.

#### 4.3.2 Circuit-wise

Each 3-phase circuit can be separately transposed, depending on the user selection in the
Transposition column of the table in the tower type. The phases of each individual circuit are
therefore transposed. Circuit-wise transposition eliminates the positive and zero sequence off-
diagonal elements of the mutual sub-matrices between transposed circuits. These mutual sub-
matrices may differ from one another. The equivalent sequence impedance matrix is as follows
(where X indicates a non-zero value):

                                                                    
                                             X     0   0   X   0   0
                                            0     X   0   0   X   0
                                                                    
                                            0     0   X   0   0   X
                                 Z012 =     
                                            X
                                                                     
                                                  0   0   X   0   0
                                            0     X   0   0   X   0
                                              0    0   X   0   0   X

#### 4.3.3 Symmetrical

Each 3-phase circuit is transposed, followed by the transposition of the circuits at the same
tower. Zero and positive sequence couplings between the two circuits exist but are equal. The
equivalent sequence impedance matrix is as follows (where X indicates a non-zero value, and
like colours indicate identical values):

                                                                    
                                             X     0   0   X   0   0
                                            0     X   0   0   X   0
                                                                    
                                            0     0   X   0   0   X
                                 Z012 =     
                                            X
                                                                     
                                                  0   0   X   0   0
                                            0     X   0   0   X   0
                                              0    0   X   0   0   X
<!-- p.18 -->

#### 4.3.4 Perfect

All phases of each circuit occupy all conductor positions, yielding perfectly symmetrical, bal-
anced impedance and admittance matrices. All positive sequence couplings are eliminated. In
practice, the perfectly-transposed impedance (or admittance) matrix can be calculated as the
average of the main- and the off-diagonal element of the reduced impedance (or admittance)
matrix. The equivalent sequence impedance matrix is as follows (where X indicates a non-zero
value):

                                                                        
                                             X     0   0   0     0     0
                                            0     X   0   0     0     0
                                                                        
                                            0     0   X   0     0     0
                                 Z012 =     
                                            0
                                                                         
                                                  0   0   X     0     0
                                            0     0   0   0     X     0
                                              0    0   0   0     0     X

### 4.4 Output Results

The line constants calculation function in stand-alone mode can be started from the Calculate
button on the edit dialog of the tower type TypTow. Then PowerFactory prints the resulting
impedance and admittance matrices to the output windows.

The natural impedance matrix corresponds to the system of physical conductors including the
earth wires. The size of the natural impedance matrix results:
                                                           Nc
                                                           X
                                   Size (Zn) = NEW +             (Nph )j
                                                           j=1

where NEW is the total number of earth wires, Nc the line circuits and Nph the number of phases
of the corresponding line circuit. Rows and columns of the natural impedance matrix proceed in
the sequence ground wire 1, 2, . . . NEW followed by phases A, B C for line circuits 1, 2 . . . .Nc .

The reduced impedance matrix represents the system of equivalent phase conductors after
reduction of the earth wires. Rows and columns proceed in the same sequence as before but
without the earth wires. The symmetrical components matrix proceed in the sequence 0, 1, 2
for line circuits 1, 2, . . . Nc . The size of the reduced impedance matrix ZABC is equal to the size
of the symmetrical components matrix Z012 :
                                                                 Nc
                                                                 X
                              Size (ZABC ) = Size (Z012 ) =            (Nph )j
                                                                 j=1

It follows for reference an extract of the output window for a 132 kV, 2 x 3-phase circuits, 1 x
earth wire, circuit-wise transposed. First matrix corresponds to the natural impedance matrix
(7 x 7), the second and third one to the reduced impedance matrix in natural components and
symmetrical components respectively.
<!-- p.19 -->
                                                Nc
              Size ( Z ABC ) = Size ( Z 012 ) = å ( N ph )
                                                             j
                                                j =1

4      It follows for
    Calculation    ofreference
                      Overhead an extract of the output window for a 132 kV, 2 x 3-phase circuits, 1 x earth wire, circuit-
                                   Line Constants
        wise transposed. First matrix corresponds to the natural impedance matrix (7 x 7), the second and third one to
        the reduced impedance matrix in natural components and symmetrical components respectively.

        DIgSI/info - Natural Impedance Matrix (R+jX) [ohm/km]
        DIgSI/info - Earth conductors first, followed by phase conductors in same order as the input.
        DIgSI/info - Rows follow R,X, R,X... in [ohm/km]
                                                                                Phase conductors, in same order as the input

          1.93180e-001    4.48600e-002    4.52553e-002       4.55627e-002   4.48600e-002   4.52553e-002         4.55627e-002
          6.87017e-001    2.64516e-001    2.32909e-001       2.19884e-001   2.64516e-001   2.32909e-001         2.19884e-001

          4.48600e-002    1.13864e-001    4.58758e-002       4.61923e-002   4.54536e-002   4.58589e-002         4.61788e-002
          2.64516e-001    6.63646e-001    2.91102e-001       2.60068e-001   2.70790e-001   2.47761e-001         2.40699e-001

          4.52553e-002    4.58758e-002    1.14699e-001       4.66221e-002   4.58589e-002   4.62714e-002         4.66000e-002
          2.32909e-001    2.91102e-001    6.62649e-001       3.08999e-001   2.47761e-001   2.42940e-001         2.46523e-001

          4.55627e-002    4.61923e-002    4.66221e-002       1.15352e-001   4.61788e-002   4.66000e-002         4.69345e-002
          2.19884e-001    2.60068e-001    3.08999e-001       6.61891e-001   2.40699e-001   2.46523e-001         2.59351e-001

          4.48600e-002    4.54536e-002    4.58589e-002       4.61788e-002   1.13864e-001   4.58758e-002         4.61923e-002
          2.64516e-001    2.70790e-001    2.47761e-001       2.40699e-001   6.63646e-001   2.91102e-001         2.60068e-001

          4.52553e-002    4.58589e-002    4.62714e-002       4.66000e-002   4.58758e-002   1.14699e-001         4.66221e-002
          2.32909e-001    2.47761e-001    2.42940e-001       2.46523e-001   2.91102e-001   6.62649e-001         3.08999e-001

          4.55627e-002    4.61788e-002    4.66000e-002       4.69345e-002   4.61923e-002   4.66221e-002         1.15352e-001
          2.19884e-001    2.40699e-001    2.46523e-001       2.59351e-001   2.60068e-001   3.08999e-001         6.61891e-001

                          Earth wire                      Circuit 1                                Circuit 2

     DIgSI/info - Reduced Impedance Matrix (R+jX) [ohm/km]
     DIgSI/info - Circuits (phases A,B,C...) follow in same order as the input.
     DIgSI/info - Rows follow R,X, R,X... in [ohm/km]

        1.06521e-001       3.78915e-002        3.78915e-002           3.81026e-002    3.78741e-002             3.78741e-002
        5.79697e-001       2.04396e-001        2.04396e-001           1.74662e-001    1.62667e-001             1.62667e-001

        3.78915e-002       1.06521e-001        3.78915e-002           3.78741e-002    3.81026e-002             3.78741e-002
        2.04396e-001       5.79697e-001        2.04396e-001           1.62667e-001    1.74662e-001             1.62667e-001

        3.78915e-002       3.78915e-002        1.06521e-001           3.78741e-002    3.78741e-002             3.81026e-002
        2.04396e-001  2.04396e-001             5.79697e-001           1.62667e-001    1.62667e-001             1.74662e-001
        Overhead Line Systems                                                                                   Page 17 of 22

        3.81026e-002       3.78741e-002        3.78741e-002           1.06521e-001    3.78915e-002             3.78915e-002
        1.74662e-001       1.62667e-001        1.62667e-001           5.79697e-001    2.04396e-001             2.04396e-001

        3.78741e-002       3.81026e-002        3.78741e-002           3.78915e-002    1.06521e-001             3.78915e-002
        1.62667e-001       1.74662e-001        1.62667e-001           2.04396e-001    5.79697e-001             2.04396e-001

        3.78741e-002       3.78741e-002        3.81026e-002           3.78915e-002    3.78915e-002             1.06521e-001
        1.62667e-001       1.62667e-001        1.74662e-001           2.04396e-001    2.04396e-001             5.79697e-001

     DIgSI/info - Symmetrical Impedance Matrix (R+jX) [ohm/km]
     DIgSI/info - Circuits (seq. 0,1,2...) follow in same order as the input.
     DIgSI/info - Rows follow R,X, R,X... in [ohm/km]
Overhead Line Constants (TypGeo, TypTow, TypCon)
        1.82304e-001       1.38778e-017        2.77556e-017           1.13851e-001    1.86483e-017             0.00000e+000
        9.88490e-001       0.00000e+000        0.00000e+000           4.99996e-001    4.33681e-018             9.54098e-018
<!-- p.20 -->
       1.74662e-001     1.62667e-001     1.62667e-001   5.79697e-001   2.04396e-001    2.04396e-001

       3.78741e-002     3.81026e-002     3.78741e-002   3.78915e-002   1.06521e-001    3.78915e-002
       1.62667e-001     1.74662e-001     1.62667e-001   2.04396e-001   5.79697e-001    2.04396e-001

5      3.78741e-002
    Definition in Terms3.78741e-002    3.81026e-002
                        of Electrical Data              3.78915e-002   3.78915e-002    1.06521e-001
       1.62667e-001     1.62667e-001     1.74662e-001   2.04396e-001   2.04396e-001    5.79697e-001

     DIgSI/info - Symmetrical Impedance Matrix (R+jX) [ohm/km]
     DIgSI/info - Circuits (seq. 0,1,2...) follow in same order as the input.
     DIgSI/info - Rows follow R,X, R,X... in [ohm/km]

       1.82304e-001     1.38778e-017     2.77556e-017   1.13851e-001   1.86483e-017    0.00000e+000
       9.88490e-001     0.00000e+000     0.00000e+000   4.99996e-001   4.33681e-018    9.54098e-018

       5.55112e-017     6.86296e-002     0.00000e+000   0.00000e+000   2.28545e-004   -1.82146e-017
       0.00000e+000     3.75301e-001     5.55112e-017   0.00000e+000   1.19951e-002    5.63785e-018

       5.55112e-017     0.00000e+000     6.86296e-002   0.00000e+000   1.60462e-017    2.28545e-004
       0.00000e+000     2.77556e-017     3.75301e-001   0.00000e+000   4.33681e-019    1.19951e-002

       1.13851e-001     1.86483e-017     0.00000e+000   1.82304e-001   1.38778e-017    2.77556e-017
       4.99996e-001     4.33681e-018     9.54098e-018   9.88490e-001   0.00000e+000    0.00000e+000

       0.00000e+000     2.28545e-004    -1.82146e-017   5.55112e-017   6.86296e-002    0.00000e+000
       0.00000e+000     1.19951e-002     5.63785e-018   0.00000e+000   3.75301e-001    5.55112e-017

       0.00000e+000     1.60462e-017     2.28545e-004   5.55112e-017   0.00000e+000   6.86296e-002
       0.00000e+000     4.33681e-019     1.19951e-002   0.00000e+000   2.77556e-017    3.75301e-001

     The output admittance matrices follow the same structure.
The output admittance matrices follow the same structure.

## 5 Definition in Terms of Electrical Data

The overhead line system can be alternatively defined in terms of electrical data. In that case,
only the tower type (TypTow) can be used.

In the tower type set the input parameter i mode to 1 (electrical parameters, see Table A.3). On
the load flow page you are able now to enter the impedance and admittance matrices in Ω/km.
Note that you can choose between phase/symmetrical components, reactance/inductance and
     O v e r h e a d L i n e S y s tby
susceptance/capacitance             e mclicking
                                        s       . Use the arrows swap between the impedance P a g e 1 8 o f 2 2
and admittance matrices.

On the basic data page, note that you still need to specify the number of circuits and the number
of phases per circuit as they define the size of the Z/Y matrix. Besides you will be prompted
to select a conductor type for each circuit as it defines the nominal voltage of the circuit (see
parameter uline in TypCon, Table A.1).

It should also be noted that in case of electrical parameters the user just enters the reduced
matrices, i.e. after elimination of the earth wires. In case that only the non-reduced natural
matrices were available, the user shall define single-phase circuits for the earth wires and then
ground these circuits externally in the network model.
<!-- p.21 -->

## A Parameter Definitions

                   Table A.1: Input parameters of the conductor type (TypCon)

    Name          Description                          Unit    Range    Default Symbol
    loc name      Name
    uline         Nominal Voltage                      kV      x>0      6
    sline         Nominal Current                      kA      x>0      1
    ncsub         Number of Subconductors                      x>0      1
                                                               and
                                                               x<100
    dsubc         Bundle Spacing                       m                0.1
    iModel        Conductor model:                             x=0 or   0
                  iModel = 0 : solid conductor                 x=1
                  iModel = 1 : tubular conductor; in
                  this case inner diameter is com-
                  pulsitory
    rpha          (Sub-)Conductor:              DC-    Ω/km    x>0      0.05
                  Resistance (20◦ C)
    erpha         (Sub-)Conductor: GMR (Equiva-        mm      x>0      11.682
                  lent Radius)
    Lint          (Sub-)Conductor: Internal Induc-     mH/km   x>0      0.05
                  tance
    my r          (Sub-)Conductor: Relative Per-               x>0      1
                  meability
    diaco         (Sub-)Conductor: Outer Diame-        mm      x>0      30
                  ter
    radco         (Sub-)Conductor: Outer Radius        mm      x>0      15
    diatub        (Sub-)Conductor: Inner Diame-        mm      x>0      16
                  ter
    radtub        (Sub-)Conductor: Inner Radius        mm      x>0      8
    iskin         Consider skin effect (iskin=1)               x=0 or   1
                  Neglect skin effect (iskin=0)                x=1
                                                       ◦
    tmax          (Sub-)Conductor: Max. opera-             C   x>=0     80
                  tional temperature
    rpha tmax     (Sub-)Conductor:              DC-    Ω/km    x>=0     0.05
                  Resistance at max. operational
                  temperature
    alpha         (Sub-)Conductor: Temperature         1/K     x>=0     0
                  Coefficient
    mlei          (Sub-)Conductor:        Conductor                     Al
                  Material
                                                       ◦
    rtemp         (Sub-)Conductor: Max.         End        C   x>0      80
                  Temperature
    Ithr          (Sub-)Conductor: Rated Short-        kA      x>=0     0
                  Time (1s) Current
<!-- p.22 -->

                Table A.2: Input parameters of the tower geometry type (TypGeo)

          Name        Description                      Unit   Range   Default       Symbol
          loc name    Name
          nlear       Number of Earth Wires                   x>=0    1
          nlcir       Number of Line Circuits                 x>0     1
          xy e        Coordinates Earth Wires          m              0
          xy c        Coordinates Phase Circuits       m              3

                      Table A.3: Input parameters of the tower type (TypTow)

 Name            Description                       Unit         Range           Default Symbol
 loc name        Name
 frnom           Nominal Frequency                 Hz                           50
 nlear           Number of Earth Wires                          x>=0            1
 nlcir           Number of Line Circuits                        x>=1            1
 iTransMode      Transposition                                  None            none
                                                                Circuit-wise
                                                                Symmetrical
                                                                perfect
 i mode          Input Mode:                                    x=0 or x=1      0
                 =0 : geometrical parameters.
                 Coordinates of earth and
                 phase conductors required
                 (parameters      “xy e”    and
                 “xy c”)
                 = 1 : electrical parameters:
                 R, X, G and B matrices re-
                 quired (parameters R c, X c,
                 G c and B c or their equiv-
                 alent matrices in sequence
                 components)
 gearth          Earth Conductivity                uS/cm        x>0             100
 rearth          Earth Resistivity                 Ωm           x>0             100
 pcond e         Conductor types of earth          TypCon
                 wires
 pcond c         Conductor types of line cir-      TypCon
                 cuits
 nphas           Num. of Phases per line cir-                                   3
                 cuit
 cktrto          Assert this flag to enable                                     0
                 transposition of the corre-
                 sponding circuit in case if
                 iTransMode=circuit-wise. For
                 iTransMode other than circuit-
                 wise this option is read only.
 xy e            Coordinate of Earth Conduc-       m                            0
                 tors
 xy c            Coordinate of Line Circuits       m                            0
 Rc              : Matrix of Resistances R ij      Ω/km                         0
                 (natural components)
 Xc              : Matrix of Reactances X ij       Ω/km                         0
                 (natural components)
 Lc              : Matrix of Inductances L ij      H/km                         0
                 (natural components)
<!-- p.23 -->

 R c0            :   Matrix of 0-Sequence-         Ω/km    0
                 Resistances R ij 0
 R c1            :   Matrix of 1-Sequence-         Ω/km    0
                 Resistances R ij 1
 X c0            :   Matrix of 0-Sequence-         Ω/km    0
                 Reactances X ij 0
 X c1            :   Matrix of 1-Sequence-         Ω/km    0
                 Reactances X ij 1
 L c0            :   Matrix of 0-Sequence-         H/km    0
                 Inductances L ij 0
 L c1            :   Matrix of 1-Sequence-         H/km    0
                 Inductances L ij 1
 Gc              : Matrix of Conductances G ij     uS/km   0
                 (natural components)
 Bc              : Matrix of Susceptances B ij     uS/km   0
                 (natural components)
 Cc              : Matrix of Capacitances C ij     uF/km   0
                 (natural components)
 G c0            :   Matrix of 0-Sequence-         uS/km   0
                 Conductances G ij 0
 G c1            :   Matrix of 1-Sequence-         uS/km   0
                 Conductances G ij 1
 B c0            :   Matrix of 0-Sequence-         uS/km   0
                 Susceptances B ij 0
 B c1            :   Matrix of 1-Sequence-         uS/km   0
                 Susceptances B ij 1
 C c0            :   Matrix of 0-Sequence-         uF/km   0
                 Capacitances C ij 0
 C c1            :   Matrix of 1-Sequence-         uF/km   0
                 Capacitances C ij 1
 pStoch          Stochastic model (StoTyplne)
<!-- p.24 -->

## B References

[1] B. Oswald D. Oeding. Elektrische Kraftwerke und Netze. Springer Verlag, 6 edition, 2004.
[2] A. Deri, G. Tevan, A. Semlyen, and A. Castanheira. The complex ground return plane-
    a simplified model for homogeneous and multi-layer earth return. IEEE Transactions on
    Power Apparatus and Systems, Vol. PAS-100 No. 8:3686–3693, 1981.
[3] H. Dommel. EMTP Theory Book. Microtran Power System Analysis Corporation, 1 edition,
    1996.
[4] B. Oswald.          Netzberechnung 2:       Berechnung transienter         Vorgänge   in
    Elektroenergieversorgungs-netzen. VDE-Verlag, 1 edition, 1996.
