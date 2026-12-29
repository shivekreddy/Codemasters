# PowerFactory 2025 Technical Reference: MV Load (ElmLodmv, TypDistrf)

Source: `TechRef_MVLoad.pdf`, DIgSILENT PowerFactory 2025, 31 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Zero Sequence Representation (p.5)
- 3 Load-Flow Analysis (p.6)
  - 3.1 Voltage dependency (p.6)
  - 3.2 Balanced Calculations (p.7)
    - 3.2.1 Calculation Quantities (p.9)
    - 3.2.2 MV Load Elements with E, cos(phi) mode (p.10)
  - 3.3 Unbalanced Calculations (p.10)
    - 3.3.1 3PH-D (p.12)
    - 3.3.2 3PH PH-E (p.13)
    - 3.3.3 3PH-'YN' (p.13)
    - 3.3.4 2-Phase Loads (2PH PH-E, 2PH-'YN') (p.14)
    - 3.3.5 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E) (p.15)
    - 3.3.6 Calculation Quantities (p.16)
  - 3.4 Input Signals (p.17)
    - 3.4.1 3-phase Load (p.17)
    - 3.4.2 2-phase Load (p.19)
    - 3.4.3 1-phase Load (p.19)
- 4 Short-Circuit (p.19)
  - 4.1 Complete (p.19)
    - 4.1.1 Short-Circuit Contribution (p.19)
- 5 RMS Simulation (p.22)
  - 5.1 Balanced RMS Simulation (p.22)
    - 5.1.1 Load, No Generation (p.22)
    - 5.1.2 Load with Generation (p.23)
  - 5.2 Unbalanced RMS Simulation (p.24)
    - 5.2.1 Load, No Generation (p.24)
    - 5.2.2 Load with Generation (p.24)
    - 5.2.3 3PH-D (p.25)
    - 5.2.4 3PH PH-E (p.26)
    - 5.2.5 3PH-'YN' (p.27)
- 6 EMT Simulation (p.27)
- 7 Harmonics (p.28)
  - 7.1 Impedance Model (p.28)
    - 7.1.1 Inductive (p.28)
    - 7.1.2 Capacitive (p.28)
    - 7.1.3 Mixed inductive and capacitive (p.29)
  - 7.2 Current Source Model (p.30)

---
<!-- p.5 -->

## 1 General Description

The Medium-Voltage Load represents an aggregation of general loads and static generation.
Optionally, they can be connected through a MV-LV transformer. In this case, the specification
and measurement of electric quantities is done on the MV side of the transformer.

Representations of the MV load model (with and without distribution transformer) are provided
in Figure 1.1.

                                Figure 1.1: PowerFactoryMV load model.

Note: The MV load element in PowerFactory may be used in conjunction with the Distribution
     Transformer Type. The load element contains all of the operational data associated with
     the particular load being modelled, and the type contains the non-specific data required
     for the modelling of that particular class of power system equipment, in addition with the
     MV-LV transformer. The terms ’element’ and ’type’ used throughout this document refer to
     these PowerFactory objects.

## 2 Zero Sequence Representation

The zero sequence representation depends on whether the zero sequence impedance is spec-
ified on the Basic Data page of the Distribution Transformer Type, as shown in Figure 2.1. To
specify a zero sequence impedance, check the iZzero flag.

                                                                Z0

                                a)                     b)

       Figure 2.1: Zero sequence model of MV load: a) Z0 not specified, b) Z0 specified
<!-- p.6 -->

## 3 Load-Flow Analysis

The Load Flow tab available in the MV load element’s dialogue allows the user to specify
whether the load is balanced or unbalanced. Additionally, on the Load Flow tab the user can
specify the input parameters for the load by using the Input Mode drop-down menu. Based on
the load data available to the user, the appropriate combination of parameters can be selected
from the following:

    • P,cosphi: Enter active power and power factor for the load and for the generation parts
    • S,cosphi: Enter apparent power and power factor for the load and for the generation parts

    • E,cosphi: Enter yearly energy consumption, power factor, and consumption profile for the
      load part, and active power and power factor for the generation part

For load flow analysis, it suffices to only specify the electrical consumption and generation of
the MV load on the MV side.

Other data characterizing a MV load, such as the number of phases, are defined in the distri-
bution transformer type. If no Type is specified on the Basic Data tab of the MV load element,
a technology configuration is assumed based on the technology of the bus to which the load is
connected.

### 3.1 Voltage dependency

On the Load Flow page in the Distribution Transformer Type, it is possible to specify the voltage
dependency of the MV load.

Note: This dependency is only taken into account if the flag Consider Voltage Dependency of
     Loads in the Load Flow Calculation command dialog is selected.

Voltage dependency of MV loads can be specified as Composite (ZIP) model or exponent
model.

For the Composite (ZIP) model, coefficient aP specifies the part of total active power load which
is constant power, coefficient bP specifies the part of total active power load which is constant
current and coefficient cP = 1 − aP − bP specifies the part of total active power load which is
constant impedance. For the Composite (ZIP) the voltage dependency of loads is given in (1)
and (2). The subscript ’0’ indicates the Operating Point values as defined on the Load Flow
page of the MV load element dialog.

                                                                                 2 !
                                                         u                     u
                                P = P0   aP + bP ·                + cP ·                        (1)
                                                         u0                    u0

                                                                                 2 !
                                                         u                     u
                                Q = Q0   aQ + bQ ·                + cQ ·                        (2)
                                                         u0                    u0

where u is the busbar voltage in p.u..
<!-- p.7 -->

For the Exponent model, coefficients eP and eQ specify the voltage dependency of the load
according to (3) and (4):

                                                            eP
                                                        u
                                         P = P0 ·                                            (3)
                                                        u0

                                                            eQ
                                                        u
                                         Q = Q0 ·                                            (4)
                                                        u0

If the flag Consider Voltage Dependency of Loads in the Load Flow Calculation command di-
alog is not selected, a MV load is always considered to be constant power load in a load flow
calculation.

### 3.2 Balanced Calculations

Figure 3.1 shows the load model used for balanced load flow analysis.

                   Figure 3.1: Load model used for balanced load-flow analysis

All loads specified as 2-phase or 1-phase loads are only considered in unbalanced load flow
calculations. They are ignored when a balanced load flow is performed.

The total active power of the MV load is the substraction of the generation active power (Pgen )
from the consumption active power (Pload ):

                                       Ptotal = Pload − Pgen

With

                      Pload = slini ∗ coslini ∗ scale0 ∗ zonescale ∗ scLoadF ac
                       Pgen = sgini ∗ cosgini ∗ gscale ∗ scGenF ac

Where
<!-- p.8 -->

    • slini is the specified load apparent power

    • coslini is the specified load power factor
    • scale0 is the load scaling factor
    • zonescale is the zone scaling factor, if available

    • scLoadF ac is the load scaling factor of the load flow analysis command
    • sgini is the specified generation apparent power
    • coslini is the specified generation power factor
    • gscale is the generation scaling factor

    • scGenF ac is the generation scaling factor of the load flow analysis command

The corresponding reactive power is calculated:

                                      Qtotal = Qload − Qgen

With

            (       √
             slini · 1 − coslini2 · scale0 · zonescale · scLoadF ac,     if load is inductive
    Qload =          √
             −slini · 1 − coslini2 · scale0 · zonescale · scLoadF ac, if load is capacitive.
            (       p
             sgini · 1 − cosgini2 · gscale · scGenF ac,      if generation is inductive
    Qgen =            p
                                    2
             −sgini · 1 − cosgini · gscale · scGenF ac, if generation is capacitive.

Where

    • slini is the specified load apparent power

    • coslini is the specified load power factor
    • scale0 is the load scaling factor
    • zonescale is the zone scaling factor, if available
    • scLoadF ac is the load scaling factor of the load flow analysis command

    • sgini is the specified generation apparent power
    • coslini is the specified generation power factor
    • gscale is the generation scaling factor

    • scGenF ac is the generation scaling factor of the load flow analysis command
<!-- p.9 -->

#### 3.2.1 Calculation Quantities

Depending on the tap position of the transformer defined in the load flow, the actual voltage on
the LV side is calculated as follows:

                           z trf = r1 + ȷx1
                                                      imv
                           imv′ =
                                      dutap
                                  1+            · (nntap − nnenutral)
                                        100
                                                                             
                                                  dutap
                          umv′ = umv · 1 +               · (nntap − nneutral)
                                                   100
                                                                     z trf 
                                  
                                         P  fe
                                                       
                                                    · umv′ − imv′ ·
                          iP f e = 1000 · Snom                         2
                                  0, if |i
                                           P f e | > |imv ′ |

                            ilv′ = imv′ − iP f e
                                                    z trf
                            ulv = tratio · umv′ −         · (imv′ + ilv′ )
                                                      2

Where

    • r1 is the positive-sequence resistance of the transformer in p.u.
    • x1 is the positive-sequence reactance of the transformer in p.u.
    • z trf is the transformer impedance in p.u.
    • imv is the current on the MV side in p.u.
    • dutap is the additional voltage per tap in %
    • nntap is the actual tap position
    • nnenutral is the neutral tap position
    • umv is the voltage on the MV side in p.u.
    • iP f e is the current due to iron losses
    • Pf e is the no load losses magnetizing impedance in kW
    • Snom is the rated power in MW
    • tratio is the transformer ratio
    • ulv is the calculated voltage on the LV side in p.u.

The iron losses, Gmload, are calculated as:

                                 n                       z trf        o
                       Gmload = ℜ i∗P f e · umv′ − imv′ ·         · 1000 in kW
                                                            2

And the total losses are calculated as:

                                z trf                       Gmload
                     Losses =         · |imv′ |2 − |ilv′ |2 +       in MW/Mvar
                                  2                           1000
<!-- p.10 -->

#### 3.2.2 MV Load Elements with E, cos(phi) mode

If the medium-voltage load element is specified as E, cos(phi), the variables used for calculation
are shown in Table 3.1.

                         Table 3.1: Parameters for input mode ”E, cos(phi)”

                    Parameter Name        Description              Obtained from
                    coslini               Power factor             Element
                    elini                 Yearly Energy            Element
                    pProfile              Consumption Profile      Element

A standard load profile specifies daily power values (in W) in minutes or hours intervals for
different days (Saturday, Sunday, and Weekdays) and for different seasons of the year (Summer,
Winter and Rest). These values are already normalized, such that when these values are
aggregated to a yearly-scale, the total energy consumed for the whole year is exactly 1000
kWh/a.

In PowerFactory, the Consumption Profile can point to a Season Profile or to a Time Charac-
teristic. The total energy consumed for the whole year in kWh/a can be specified by the user
through the Yearly Energy field.

The current active and reactive power values are calculated by:

                                                elini
                                  P = p(ti ) ∗ P                                                    (5)
                                                  p(ti )
                                      r
                                             P          P
                                  Q=              ·       −P ·P                                     (6)
                                         coslini coslini

Where

    • p(ti ) is the value of consumption profile at time ti .
      P
    •    p(ti ) is the integral of the season profile or time characteristic for the whole year. In this
      case, it is irrelevant whether the characteristic is marked as absolute or relative, since it is
      normalized by equation 5.

### 3.3 Unbalanced Calculations

The total per-phase active power of the MV load is the substraction of the generation active
power per phase from the consumption active power per phase:

                                         Pr = Ploadr − Pgenr
                                         Ps = Ploads − Pgens
                                         Pt = Ploadt − Pgent

With
<!-- p.11 -->

                     Ploadr = slinir ∗ coslinir ∗ scale0 ∗ zonescale ∗ scLoadF ac
                     Ploads = slinis ∗ coslinis ∗ scale0 ∗ zonescale ∗ scLoadF ac
                     Ploadt = slinit ∗ coslinit ∗ scale0 ∗ zonescale ∗ scLoadF ac
                     Pgenr = sginir ∗ cosginir ∗ gscale ∗ scGenF ac
                     Pgens = sginis ∗ cosginis ∗ gscale ∗ scGenF ac
                     Pgent = sginit ∗ cosginit ∗ gscale ∗ scGenF ac

Where

     • slinir, slinis, and slinit are the specified load apparent power per phase
     • coslinir, coslinis, and coslinit are the specified load power factor per phase
     • scale0 is the load scaling factor
     • zonescale is the zone scaling factor, if available
     • scLoadF ac is the load scaling factor of the load flow analysis command
     • sginir, sginis, and sginit are the specified generation apparent power per phase
     • coslinir, coslinis, and coslinit are the specified generation power factor per phase
     • gscale is the generation scaling factor
     • scGenF ac is the generation scaling factor of the load flow analysis command

The corresponding total per-phase reactive power values are calculated as follows:

                                           Qr = Qloadr − Qgenr
                                           Qs = Qloads − Qgens
                                           Qt = Qloadt − Qgent

With

             (         √
               slinir · 1 − coslinir2 · scale0 · zonescale · scLoadF ac,      if load is inductive
    Qloadr =             √
               −slinir · 1 − coslinir2 · scale0 · zonescale · scLoadF ac, if load is capacitive.
             (         √
               slinis · 1 − coslinis2 · scale0 · zonescale · scLoadF ac,      if load is inductive
    Qloads =             √
                                       2
               −slinis · 1 − coslinis · scale0 · zonescale · scLoadF ac, if load is capacitive.
             (         √
               slinit · 1 − coslinit2 · scale0 · zonescale · scLoadF ac,     if load is inductive
    Qloadt =            √
                                      2
               −slinit · 1 − coslinit · scale0 · zonescale · scLoadF ac, if load is capacitive.
             (          p
              sginir · 1 − cosginir2 · gscale · scGenF ac,        if generation is inductive
    Qgenr =              p
                                         2
              −sginir · 1 − cosginir · gscale · scGenF ac, if generation is capacitive.
             (         p
              sginis · 1 − cosginis2 · gscale · scGenF ac,        if generation is inductive
    Qgens =              p
                                         2
              −sginis · 1 − cosginis · gscale · scGenF ac, if generation is capacitive.
             (         p
               sginit · 1 − cosginit2 · gscale · scGenF ac,      if generation is inductive
    Qgent =              p
              −sginit · 1 − cosginit2 · gscale · scGenF ac, if generation is capacitive.
<!-- p.12 -->

Where

    • slinir, slinis, and slinit are the specified load apparent power values per phase
    • coslinir, coslinis, and coslinit are the specified load power factors per phase
    • scale0 is the load scaling factor

    • zonescale is the zone scaling factor, if available
    • scLoadF ac is the load scaling factor of the load flow analysis command
    • sginir, sginis, and sginit are the specified generation apparent power values per phase

    • coslinir, coslinis, and coslinit are the specified generation power factors per phase
    • gscale is the generation scaling factor
    • scGenF ac is the generation scaling factor of the load flow analysis command

#### 3.3.1 3PH-D

             Figure 3.2: Load model used for unbalanced 3-phase Delta connection

The voltages for this model are calculated as follows:

                                           ur = ua − ub
                                           us = ub − uc
                                           ut = uc − ua
<!-- p.13 -->

#### 3.3.2 3PH PH-E

             Figure 3.3: Load model used for unbalanced 3-phase PH-E connection

The voltages for this model are calculated as follows:

                                            ur = ua
                                            us = ub
                                            ut = uc

If the load has a distribution transformer type assigned with specified zero sequence impedance,
then the voltages are:

                                         ur = ua − u0
                                         us = ub − u0
                                          ut = uc − u0

#### 3.3.3 3PH-'YN'

              Figure 3.4: Load model used for unbalanced 3-phase YN connection

The voltages for this model are calculated as follows:
<!-- p.14 -->
                     Figure 6: 3-phase, Technology 3PH PH-E load model diagram
3   Load-Flow Analysis

                                         ur = ua − un
                                         us = ub − un
                                         ut = uc − un

If the load has a distribution transformer type assigned with specified zero sequence impedance,
then the voltages are:

                                         ur = ua − u0
                                              = ub − u0 3PH ‘YN’ load model diagram
                         Figure 7: 3-phase,usTechnology
                                           ut = uc − u0

#### 3.3.4 2-Phase Loads (2PH PH-E, 2PH-'YN')

                         1.1.2.2 2-Phase Loads (2PH PH-E, 2PH-’YN’)
This load type can be used for modelling loads in two-phase or bi-phase systems as shown in
Figure 3.5 and Figure Such
                      3.6. a load type can be used for modelling loads in two-phase or bi-phase systems.

                      Figure 3.5: 2-phase, Technology 2PH PH-E load model

                  Figure 8: 2-phase, Technology 2PH PH-E load model diagram
                         General Load Model

                  Figure 9: 2-phase, Technology 2PH-‘YN’ load model diagram
                      Figure 3.6: 2-phase, Technology 2PH-’YN’ load model

MV Load (ElmLodmv, TypDistrf)

                  1.1.2.3 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E)
<!-- p.15 -->

#### 3.3.5 1-phase loads (1PH PH-PH, 1PH PH-N, 1PH PH-E)

The 1PH PH-PH load model can be used for representing single-phase loads connected be-
tween two phases (see Figure 3.7).

                     Figure 3.7: 1-phase, Technology 1PH PH-PH load model

The 1PH PH-N load model can be used for a load connected between one phase and the neutral
phase (see Figure 3.8).

                                Figure 11: 1-phase, Technology 1PH PH-N load model diagram
                      Figure 3.8: 1-phase, Technology 1PH PH-N load model
                                The “1PH PH-E” load model can be used for a load connected between one phase and earth (see Figu
                                    Figure 11: 1-phase, Technology 1PH PH-N load model diagram
The 1PH PH-E load model can be used for a load connected between one phase and earth
(see Figure 3.9).          The “1PH PH-E” load model can be used for a load connected between one phase and

                                Figure 12: 1-phase, Technology 1PH PH-E load model diagram

                                  Figure 12: 1-phase, Technology 1PH PH-E load model diagram
                      Figure 3.9: 1-phase, Technology 1PH PH-E load model
                                1.1.3 DC loads
                                DC-loads are always “single-phase”, as shown in Figure 10. For load flow analysis, the load is characte
                                the active power flow P. Inductive effects are only considered in transient simulations.

                                    1.1.3 DC loads
MV Load (ElmLodmv, TypDistrf)
                                                                                                           11

                                    DC-loads are always “single-phase”, as shown in Figure 10. For load flow analysis, the
                                    the active power flow P. Inductive effects are only considered in transient simulations.
<!-- p.16 -->

#### 3.3.6 Calculation Quantities

Depending on the tap position of the transformer defined in the load flow, the actual voltage on
the LV side is calculated as follows:

                                z trf = r1 + ȷx1
                                                       ir(mv)
                          ir(mv)′ =
                                         dutap
                                     1+           · (nntap − nnenutral)
                                           100
                                                       is(mv)
                          is(mv)′ =
                                         dutap
                                     1+           · (nntap − nnenutral)
                                           100
                                                        it(mv)
                          it(mv)′ =
                                         dutap
                                     1+           · (nntap − nnenutral)
                                           100                                      
                                                        dutap
                         ur(mv)′ = ur(mv) · 1 +                 · (nntap − nneutral)
                                                          100
                                                                                    
                                                        dutap
                         us(mv)′ = us(mv) · 1 +                 · (nntap − nneutral)
                                                          100
                                                                                   
                                                       dutap
                          ut(mv)′ = ut(mv) · 1 +                · (nntap − nneutral)
                                                          100
                                                       
                            i0′               ir(mv)′
                         i1′  = A−1  is(mv)′ 
                            i2′               it(mv)′
                                                        
                           u0′                ur(mv)′
                         u1′  = A−1  us(mv)′ 
                           u2′                ut(mv)′
                                                                       z trf 
                                     
                                            Pf e           
                                                        · u1′ − i1′ ·
                          i1(P f e) = 1000 · Snom                        2
                                     0, if |i
                                              1(P f e) | > |i1′ |
                                                                       z trf 
                                     
                                            Pf e           
                                                        · u2′ − i2′ ·
                          i2(P f e) = 1000 · Snom                        2
                                     0, if |i
                                              2(P f e) | > |i2′ |

                           i1(lv)′ = i1(mv)′ − i1(P f e)
                           i2(lv)′ = i2(mv)′ − i2(P f e)
                                                      z trf
                           u1(lv) = tratio · u1(mv)′ −      · (i1(mv)′ + i1(lv)′ )
                                                        2
                                                      z trf
                          u2(lv) = tratio · u2(mv)′ −       · (i2(mv)′ + i2(lv)′ )
                                                        2
                          u0(lv) = 0
                                             
                        ulv:a            u0(lv)
                       ulv:b  = A  u1(lv)  in p.u.
                        ulv:c            u2(lv)

Where

    • r1 is the positive-sequence resistance of the transformer in p.u.
    • x1 is the positive-sequence reactance of the transformer in p.u.
<!-- p.17 -->

    • z trf is the transformer impedance in p.u.
    • ir(mv) , is(mv) , and it(mv) are the phase currents on the MV side in p.u.
    • dutap is the additional voltage per tap in %
    • nntap is the actual tap position
    • nnenutral is the neutral tap position
    • ur(mv) , us(mv) , and ut(mv) are the phase voltages on the MV side in p.u.
    • i1(P f e) and i2(P f e) are the positive and negative sequence currents due to iron losses
    • Pf e is the no load losses magnetizing impedance in kW
    • Snom is the rated power in MW
    • tratio is the transformer ratio
    • ulv:a , ulv:b , and ulv:c are the calculated phase voltages on the LV side in p.u.

The iron losses, Gmload, are calculated as:

               nh                                z trf                                    z trf i       o
Gmload = ℜ       i∗1(P f e) · u1(mv)′ − i1(mv)′ ·         + i∗2(P f e) · u2(mv)′ − i2(mv)′ ·          · 1000 in kW
                                                    2                                          2

And the total losses are calculated as:

               z trf h                                                  i Gmload
    Losses =        · |i1(mv)′ |2 − |i1(lv)′ |2 + |i2(mv)′ |2 − |i2(lv)′ |2 +        in MW/Mvar
                 2                                                             1000

### 3.4 Input Signals

Note: The QDSL input only control the consumption contribution. The generation contribution
cannot be controlled and it is still as defined in the element. Therefore, all equations in this
paragraph refer only to the consumption contribution.

A load can be connected to a QDSL model in order to control its active and reactive power
during load flow calculations.

#### 3.4.1 3-phase Load

##### Balanced Load Flow

Balanced Load Flow For balanced load flow the input signals are pini set, qini set, scale and
scalephi. The output power P0 and Q0 are then calculated as following:

    • When feeder load scaling is enabled:

                                  P0 = pini set · scale · scalelf · scalezone
                                                                                                         (7)
                                 Q0 = qini set · scalephi · scalelf · scalezone

        where scale and scalephi are determined by the feeder scaling.
<!-- p.18 -->

##### Unbalanced Load Flow

    • When feeder load scaling is not enabled, first p0 and q0 are calculated according to:
                                     p0 = pini set · scale · scalelf · scalezone
                                                                                                   (8)
                                     q0 = qini set · scale · scalelf · scalezone

      where scale is an input signal (initialized to scale0 from the element if not connected).
      Finally, P0 and Q0 are calculated depending if the scalephi input is connected or not:
         – scalephi input is connected:
                                                 q
                                             P0 = p20 + q02 · cos(scalephi)
                                                 q                                                 (9)
                                             Q0 = p20 + q02 · sin(scalephi)

         – scalephi input is not connected:
                                                         P0 = p0
                                                                                                 (10)
                                                         Q0 = q0

Unbalanced Load Flow For unbalanced load flow, the input signals to be used depend on
definition of the load as Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (7) - (10).

If the load is defined as Unbalanced the user can control the phase-wise power through the
input signals prini set, qrini set, psini set, qsini set, ptini set, qtini set, scale, scaler, scales,
scalet and scalephi.

Th phase-wise output power P0r , Q0r , P0s , Q0s ,P0t , Q0t are calculated as follows:

    • When feeder load scaling is enabled:
                                  P0r = prini set · scale · scalelf · scalezone
                                  P0s = psini set · scale · scalelf · scalezone
                                  P0t = ptini set · scale · scalelf · scalezone
                                                                                                 (11)
                                  Q0r = qrini set · scalephi · scalelf · scalezone
                                  Q0s = qsini set · scalephi · scalelf · scalezone
                                  Q0t = qtini set · scalephi · scalelf · scalezone

      where scale and scalephi are determined by the feeder scaling.
    • When feeder load scaling is not enabled, first p0r , q0r , p0s , q0s , p0t , q0t are calculated
      according to:
                                p0r = prini set · scale · scaler · scalelf · scalezone
                                p0s = psini set · scale · scales · scalelf · scalezone
                                p0t = ptini set · scale · scalet · scalelf · scalezone
                                                                                                 (12)
                                q0r = qrini set · scale · scaler · scalelf · scalezone
                                q0s = qsini set · scale · scales · scalelf · scalezone
                                q0t = qtini set · scale · scalet · scalelf · scalezone

      where scale, scaler, scales and scalet are input signal (scale is initialized to scale0 from
      the element if not connected. scaler, scales and scalet are initialized to 1). Finally, P0r ,
      Q0r , P0s , Q0s ,P0t , Q0t are calculated depending if the scalephi input is connected or not:
<!-- p.19 -->

          – scalephi input is connected:
                                           q
                                      P0r = p20r + q0r
                                                    2 · cos(scalephi)
                                           q
                                                    2 · cos(scalephi)
                                      P0s = p20s + q0s
                                           q
                                      P0t = p20t + q0t
                                                    2 · cos(scalephi)
                                           q                                                  (13)
                                                    2 · sin(scalephi)
                                      Q0r = p20r + q0r
                                           q
                                      Q0s = p20s + q0s
                                                    2 · sin(scalephi)
                                           q
                                      Q0t = p20t + q0t
                                                    2 · sin(scalephi)

          – scalephi input is not connected:

                                                   P0r = p0r
                                                   P0s = p0s
                                                   P0t = p0t
                                                                                              (14)
                                                 Q0r = q0r
                                                 Q0s = q0s
                                                   Q0t = q0t

#### 3.4.2 2-phase Load

The input signals to be used depend on definition of the load as Balanced/Unbalanced.

If the load is defined as Balanced the user can control the power (equally shared among the
phases) through the input pini set, qini set, scale and scalephi according to equations (7) - (10).

If the load is defined as Unbalanced the user can control the phase-wise power through the input
signals prini set, qrini set, psini set, qsini set, scale, scaler, scales and scalephi according to
equations (11) - (14), where only the equations for the first two phases are considered.

#### 3.4.3 1-phase Load

The power can be controlled through the input pini set, qini set, scale and scalephi according
to equations (7) - (10).

## 4 Short-Circuit

### 4.1 Complete

#### 4.1.1 Short-Circuit Contribution

The MV Load model for the ”complete” short-circuit calculation is the following:
<!-- p.20 -->

                      Figure 4.1: Load model used for complete short-circuit

Where

    • Yload is the load admittance for ”Impedance” load type
    • Iload is the load current for ”Current” load type
    • Igen is the generation current for ”Impedance” load type
       ′′
    • Zshc is the sub-transient short-circuit contribution (load + generation)
       ′
    • Zshc is the transient short-circuit contribution (load + generation)
    • Uldf is the voltage value calculated with load-flow analysis

The total sub-transient short-circuit contribution is:

                                 ′′                                    U ′′ − Uldf
                                Ishc = U ′′ · Iload + Iload − Igen +         ′′
                                                                           Zshc

Where U ′′ is the sub-transient short-circuit voltage.

The total transient short-circuit contribution is:

                                 ′                                     U ′ − Uldf
                                Ishc = U ′ · Iload + Iload − Igen +         ′
                                                                          Zshc

Where U ′ is the transient short-circuit voltage.

For the X/R ratio (X/R ratio break) calculation only the short-circuit contribution is considered,
the load impedance and load current are ignored.

##### The Subtransient Short-Circuit Contribution Impedance

<!-- p.21 -->

     ′′                                                       1
    Zshc =    ′′ · S                                           ′′
             Sk,l   l,ini · cosphil,ini · scale · zonescale + Sk,g · Sg,ini · cosphig,ini · zonescale + Skssf ix
                     ′′
   ′′               Zshc
ℑ{Zshc }= p
               1 + (R/X)2
   ′′               ′′
ℜ{Zshc } = R/X · ℑ{Zshc }

Where

       ′′
    • Zshc is the subtransient short-circuit contribution
       ′′
    • Sk,l is the subtransient short-circuit level for load in MVA/MW
       ′′
    • Sk,g is the subtransient short-circuit level for generation in MVA/MW

    • Skssf ix is the fixed subtransient short-circuit level in MVA
    • Sl,ini is the load apparent power operating point
    • cosphil,ini is the load power factor
    • Sg,ini is the generation apparent power operating point

    • cosphig,ini is the generation power factor
    • scale is the scaling factor
    • zonescale is the zone scaling factor
    • R/X is the R to X” ratio

##### The Transient Short-Circuit Contribution Impedance

     ′                                                      1
    Zshc =    ′ ·S                                            ′
             Sk,l l,ini · cosphil,ini · scale · zonescale + Sk,g · Sg,ini · cosphig,ini · zonescale + Sksf ix
                   ′
   ′      R      Zshc
ℑ{Zshc }=   ·p
          X    1 + (R/X)2
          q
   ′         ′ )2 − (ℜ{Z ′ })2
ℜ{Zshc } = (Zshc        shc

Where

       ′
    • Zshc is the transient short-circuit contribution
       ′
    • Sk,l is the transient short-circuit level for load in MVA/MW
       ′
    • Sk,g is the transient short-circuit level for generation in MVA/MW
    • Sksf ix is the fixed transient short-circuit level in MVA
    • Sl,ini is the load apparent power operating point

    • cosphil,ini is the load power factor
<!-- p.22 -->

    • Sg,ini is the generation apparent power operating point
    • cosphig,ini is the generation power factor
    • scale is the scaling factor
    • zonescale is the zone scaling factor
    • R/X is the R to X” ratio

##### "Impedance" Load Type

The load admittance is calculated as follows:

                                                         2
                                                   Ildf             Sgini
                                     Yload =                   −
                                                   Uldf            (Uldf )2

The load current is set to zero:

                                               Iload = 0

and

                                             Sgini
                                    Igen =         when Sgini > 0
                                             Uldf

##### "Current Source" Load Type

The load current is calculated as follows:

                                         Iload + Igen = Ildf

The load admittance is set to zero

                                               Yload = 0

## 5 RMS Simulation

### 5.1 Balanced RMS Simulation

#### 5.1.1 Load, No Generation

If no generation is available, the load is modelled as a constant admittance.
<!-- p.23 -->

                  Figure 5.1: RMS-Simulation model with load and no generation

The initialization for this model is thus:

                                                          ildf
                                               y load =
                                                          uldf

And the equation for this model is:

                                         irms = y load · urms

#### 5.1.2 Load with Generation

If generation is available, the load part is modelled as a constant admittance, while the gener-
ation part is modelled as a current source, with a magnitude of current injection (igen ) and the
angle with respect to the load-flow voltage (phiuigen ).

                   Figure 5.2: RMS-Simulation model with load and generation

The initialization equations for this model are thus:

                                               ildf
                                    y load =
                                               uldf
                                     igen = −ildf + y load · uldf
                                phiuigen = angle(uldf ) − angle(igen )
<!-- p.24 -->

The equation of the model is:

           i∗rms · urms = (y load · urms )∗ − |urms | · igen · (cos(phiuigen ) + ȷsin(phiuigen ))

### 5.2 Unbalanced RMS Simulation

#### 5.2.1 Load, No Generation

If no generation is available, the load is modelled as a constant admittance. The initialization for
this model is thus:

                                                        ir,ldf
                                             y r,load =
                                                        ur,ldf
                                                        is,ldf
                                             y s,load =
                                                        us,ldf
                                                        it,ldf
                                             y t,load =
                                                        ut,ldf

And the equations for this model are:

                                         ir,rms = y r,load · ur,rms
                                         is,rms = y s,load · us,rms
                                         it,rms = y t,load · ut,rms

#### 5.2.2 Load with Generation

Initialization:
<!-- p.25 -->

                                              ir,ldf  sr,gen
                                    y r,load =       − 2
                                              ur,ldf  ur,ldf
                                              is,ldf  ss,gen
                                   y s,load =        − 2
                                              us,ldf   us,ldf
                                              it,ldf  st,gen
                                   y t,load =        − 2
                                              ut,ldf  ut,ldf
                                     ir,gen = −ir,ldf + y r,load · ur,ldf

                                    is,gen = −is,ldf + y s,load · us,ldf

                                     it,gen = −it,ldf + y t,load · ut,ldf
                                phiuir,gen = angle(ur,ldf ) − angle(ir,gen )
                                phiuis,gen = angle(us,ldf ) − angle(is,gen )
                                phiuit,gen = angle(ut,ldf ) − angle(it,gen )

Equations:

                                                                                                                    
ir,rms = (y r,load · ur,rms ) − |ir,gen | · cos(angle(ur,rms ) − phiuir,gen ) + ȷsin(angle(ur,rms ) − phiuir,gen )
                                                                                                                     
is,rms = (y s,load · us,rms ) − |is,gen | · cos(angle(us,rms ) − phiuis,gen ) + ȷsin(angle(us,rms ) − phiuis,gen )
                                                                                                                   
it,rms = (y t,load · ut,rms ) − |it,gen | · cos(angle(ut,rms ) − phiuit,gen ) + ȷsin(angle(ut,rms ) − phiuit,gen )

#### 5.2.3 3PH-D

             Figure 5.3: Load model used for unbalanced 3-phase Delta connection

The phase voltages for this model are calculated as follows:

                                                 ur = ua − ub
                                                 us = ub − uc
                                                 ut = uc − ua
<!-- p.26 -->

The phase currents are calculated as:

                                           ir = ia − ib
                                           is = ib − ic
                                           it = ic − ia

#### 5.2.4 3PH PH-E

             Figure 5.4: Load model used for unbalanced 3-phase PH-E connection

The voltages for this model are calculated as follows:

                                            ur = ua
                                            us = ub
                                             ut = uc

The phase currents are calculated as:

                                             ir = ia
                                             is = ib
                                             it = ic

If the load has a distribution transformer type assigned, then the voltages are:

                                          ur = ua − u0
                                          us = ub − u0
                                          ut = uc − u0
<!-- p.27 -->

                                           ir = ia − i0
                                           is = ib − i0
                                           it = ic − i0

#### 5.2.5 3PH-'YN'

              Figure 5.5: Load model used for unbalanced 3-phase YN connection

The voltages for this model are calculated as follows:

                                          ur = ua − un
                                          us = ub − un
                                          ut = uc − un

                                             ir = ia
                                             is = ib
                                             it = ic

If the load has a distribution transformer type assigned, then the voltages are:

                                       ur = ua − un − u0
                                       us = ub − un − u0
                                       ut = uc − un − u0

                                           ir = ia − i0
                                           is = ib − i0
                                           it = ic − i0

## 6 EMT Simulation

A constant admittance model is used. Generation is ignored.
<!-- p.28 -->

## 7 Harmonics

### 7.1 Impedance Model

                                Figure 7.1: Harmonics: Impedance model

The load admittance is calculated from the load flow analysis results:

                                                     ildf  sgen
                                          y load =        − 2
                                                     uldf  uldf

#### 7.1.1 Inductive

If the imaginary part of y load is negative, the load is modelled as an inductive load:

                        Figure 7.2: Harmonics: Impedance model, Inductive

with:

                                                         (            )
                                                               1
                                          rload = ℜ
                                                             y load
                                                         (            )
                                                               1
                                                     ℑ
                                                             y load
                                          lload =
                                                      2πfnom

#### 7.1.2 Capacitive

If the imaginary part of y load is positive, the load is modelled as a capacitive load:
<!-- p.29 -->

                       Figure 7.3: Harmonics: Impedance model, Capacitive

with:

                                                       (        )
                                                           1
                                           rload = ℜ
                                                         y load
                                                       n       o
                                                      ℑ y load
                                           cload =
                                                       2πfnom

#### 7.1.3 Mixed inductive and capacitive

            Figure 7.4: Harmonics: Impedance model, Mixed inductive and capacitive

with:

                                                 n       o
                                                ℑ y load
                                cload =
                                         (1 − ppgrd) · 2πfnom
                                                         1
                                 z rea =
                                                        ℑ{y load } · ppgrd
                                         ℜ{y load } − ȷ
                                                           1 − ppgrd
                                rload = ℜ{z rea }
                                          ℑ{z rea }
                                lload =
                                          2pifnom
<!-- p.30 -->

### 7.2 Current Source Model

                           Figure 7.5: Harmonics: Current Source Model

Initialization:

                                       i1 = ildf − uldf · y 1

Equation:

                                          i = y 1 · u + i1
