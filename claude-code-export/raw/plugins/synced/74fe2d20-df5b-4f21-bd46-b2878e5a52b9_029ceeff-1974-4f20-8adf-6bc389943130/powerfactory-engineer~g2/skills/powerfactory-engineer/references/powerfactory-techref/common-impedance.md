# PowerFactory 2025 Technical Reference: Common Impedance (ElmZpu)

Source: `TechRef_Common_Impedance.pdf`, DIgSILENT PowerFactory 2025, 13 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Positive Sequence Model (p.4)
  - 1.2 Negative Sequence Model (p.5)
  - 1.3 Zero Sequence Model (p.6)
  - 1.4 Admittance Model (p.6)
- 2 Load flow Analysis (p.6)
  - 2.1 AC-Model (p.6)
    - 2.1.1 Calculation Quantities (p.6)
  - 2.2 AC model for linear DC Load Flow (p.8)
    - 2.2.1 Calculation Quantities (p.8)
- 3 Short-circuit Analysis (p.8)
  - 3.1 IEC and ANSI Method (p.9)
  - 3.2 'complete' Method (p.9)
- 4 EMT Simulation (p.9)
- 5 Harmonics/Power Quality Model (p.11)

---
<!-- p.4 -->

## 1 General Description

The Common Impedance is a per unit impedance model including an ideal transformer. The
main usage is for branches used for network reduction. The transformer ratio is equivalent to
the nominal voltage of the connected busbars. The transformer includes also a tap ratio (uratio),
a nominal phase shift (nphshift) and an additional phase shift (ag). Figure 1.1 shows the model
for absolute impedance. Figure 1.2 shows the model for p.u. impedance.

                                                                      Zij
                                                                      Zij
                            Ii                                            Zji         Ij
                            Ii                                            Zji         Ij
               Ui                                       Yi                      Yj         Uj
               Ui                                       Yi                      Yj         Uj

                                      Ui,nom : (Uj,nom·uratio) -j(nphshift·30°+ag)
                                      U      : (U      ·uratio) -j(nphshift·30°+ag)
Figure 1.1: Common impedance positive,
                              i,nom     negative and zero-sequence model in Ω, absolute
                                       j,nom

values

                                                                      Zij
                                                                      Zij
                            Ii                                            Zji         Ij
                            Ii                                            Zji         Ij
               Ui                                       Yi                      Yj         Uj
               Ui                                       Yi                      Yj         Uj

                                          1 : uratio-j(nphshift·30°+ag)
                                          1 : uratio-j(nphshift·30°+ag)

      Figure 1.2: Common impedance positive, negative and zero-sequence model in p.u.

Ui,nom and Uj,nom are the nominal voltage of the connected busbars in kV.

For the single-phase model, the transformer and the shunt admittances are not supported.

### 1.1 Positive Sequence Model

The following equations in p.u. are used for the positive sequence:
                                                                               
                                                              ii
                                       k · ui − uj = z ij ·      − y i · ui · k
                                                              k∗
                                                  
                                 ii                                       
                        z ij ·     ∗ − y i · ui · k = z ji · ij − y j · uj
                                 k
<!-- p.5 -->

where the complex voltage, phase shift ratio k is:
                                                   π
                                 k = uratio−j 180 (nphshif t·30+ag)                       (1)

and

                                      z ij = rij pu + jxij pu
                                      z ji = rji pu + jxji pu
                                          y i = gi pu + jbi pu
                                          y j = gj pu + jbj pu

When different impedances for Zij and Zji are required, the option: Use equal Impedances (zij
= zji)) should be disabled.

The corresponding impedance in Ω seen from connection side i (bus1) is calculated according
to:

                                           2
                                          Ui,nom
                                 Z ij =          · (rij pu + jxij pu)
                                           Sn

from connection side j (bus2):

                                           2
                                          Uj,nom
                                 Z ji =          · (rji pu + jxji pu)
                                           Sn

with

 Ui,nom and Uj,nom : Nominal busbar voltages of side i (bus1) and j (bus2)
 Sn: Rated power in MVA of common impedance

Both inductive and capacitive impedances are supported. The shunt admittances can only be
inductive (capacitive shunt admittance is not supported in EMT studies).

### 1.2 Negative Sequence Model

Similar equations are valid for the negative sequence. In case of the option Use Impedance
z2=z1 is enabled, the negative sequence impedances are equal to the positive sequence impedances.
Are similar option can be found also for the negative sequence admittances at dialogue page
’Admittances’ (Use Admittances y2=y1).

In EMT simulations, the negative-sequence impedance is always considered equal to the positive-
sequence impedance.

The complex ratio k is defined for the negative sequence as:

                                                  π
                                  k = uratio j 180 (nphshif t·30+ag)
<!-- p.6 -->

### 1.3 Zero Sequence Model

Similar equations are valid for the zero sequence.

The complex ratio k is considered as follow for the zero sequence:

                                            k = uratio

The zero sequence impedances can be inserted separately.

### 1.4 Admittance Model

The following admittance model is used dependent on the entered susceptance values.

                                  Figure 1.3: Admittance Model

When the susceptance value is negative a reactor is considered, otherwise the capacitor. This
is applied for all entered admittance values.

## 2 Load flow Analysis

### 2.1 AC-Model

#### 2.1.1 Calculation Quantities

Loading

The loading of the common impedance is calculated as follows:

                                                                     
                                                 |Ii |        |Ij |
                            loading = max                ,                · 100   %
                                                Ii,nom       Ij,nom

where for 3 phase common impedances:
                 Sn
    • Ii,nom = √3·U      · ratf ac is nominal current of the common impedance for terminal i (bus1)
                   i,nom
      in kA
<!-- p.7 -->

                 Sn
    • Ij,nom = √3·U      · ratf ac is nominal current of the common impedance for terminal j (bus2)
                   j,nom
      in kA
    • Ii is magnitude of the current at terminal i (bus1)
    • Ij is magnitude of the current at terminal j (bus2)

and for 1 phase common impedances:

    • Ii,nom = USn
                i,nom
                      · ratf ac is nominal current of the common impedance for terminal i (bus1) in
      kA
    • Ij,nom = USn
                j,nom
                      · ratf ac is nominal current of the common impedance for terminal j (bus2) in
      kA
    • Ii is magnitude of the current at terminal i (bus1)
    • Ij is magnitude of the current at terminal j (bus2)

The nominal currents are accessible by the element parameter Inom i and Inom j in kA. The
corresponding actual nominal currents, including also the scaled characteristic value (when
defined), are Inom i a and Inom j a

Losses

The total losses are obtained as:
                                         P loss = Pi + Pj         MW
                                                                                                           (2)
                                         Qloss = Qi + Qj           Mvar

The load losses are obtained using the no-load loss parameters:
                                 P lossld = P loss − P lossnld            MW
                                                                                                           (3)
                                 Qlossld = Qloss − Qlossnld               Mvar

The no-load losses are calculated as follows:
                         S lossnld = ui · k · (y ij · k · ui )∗ + uj · (y ji · uj )∗   MVA
                     P lossnld = ℜ(S lossnld )       MW                                                    (4)
                     Qlossnld = ℑ(S lossnld )        Mvar
where ui (bus1) and uj (bus2) are the terminal voltages in p.u. where the common impedance
is connected and k is the voltage, phase shift ratio, see equation (1) in section 1.1. The admit-
tances are re-based to 1 MVA and nominal voltage of the corresponding connection side.

Voltage Drop

                           Table 2.1: Voltage Drop Quantities, AC-model

         Quantity     Unit                    Description                              Value
            du        p.u.                   Voltage Drop                              = |ui | − |uj |
           dupc        %                     Voltage Drop                              = du · 100
          dphiu       deg                 Voltage Drop Angle                           = ϕu,i − ϕu,j
           du1        p.u.        Positive Sequence Voltage Drop                       = |u1i | − |u1j |
          du1pc        %          Positive Sequence Voltage Drop                       = du1 · 100
          dphiu1      deg       Positive Sequence Voltage Drop Angle                   = ϕu1,i − ϕu1,j
<!-- p.8 -->

where ui (bus1) and uj (bus2) are the amplitudes of the corresponding terminal voltage in p.u.
based on the rated voltage of the terminal. ϕu,i and ϕu,j the terminal voltage angle in deg. For
an unbalanced load flow du, dupc, and dphiu are available per phase (e.g. c : dupc : B).

### 2.2 AC model for linear DC Load Flow

The model ignores all susceptance and considers only the impedance and the phase shift angle.

Only the 3-phase common impedance is considered for the DC Load Flow:

In case of the impedances (ij and ji) are equal:

                                       (ϕi − ϕj )/xij = Pi
                                                 Pi + P j = 0

otherwise:

                                       (ϕi − ϕj ) = Pi · xij
                                       (ϕj − ϕi ) = Pj · xji

where ϕi is the voltage angle on terminal i (bus1), ϕj angle on terminal j (bus2) and xij , xji are
the entered p.u. reactances, re-based on system p.u. (1 MVA).

The nominal phase shift angle and the additional phase shift angle is taken into account like for
transformer models.

#### 2.2.1 Calculation Quantities

Loading

The loading of the common impedance is calculated as follows:

                                                                 
                                                  |Pi |   |Pj |
                             loading = max              ,             · 100   %
                                                 Pi,nom Pj,nom

where:

    • Pi : Active power at terminal i (bus1)
    • Pj : Active power at terminal j (bus2)
    • Pi,nom = Sn · ratf ac : Nominal power at terminal i (bus1)
    • Pj,nom = Sn · ratf ac : Nominal power at terminal j (bus2)

## 3 Short-circuit Analysis

For the short-circuit calculation method IEC/VDE, ANSI complete it is possible to use different
impedances as for the load flow calculation (see option: Use same impedance as for load-flow).
<!-- p.9 -->

### 3.1 IEC and ANSI Method

The IEC and ANSI standard ignores the positive and negative sequence susceptances, only the
zero sequence susceptances are considered.

For the R/X ratio calculation, in case of the susceptances are defined as a positive value (con-
sidered as capacitances, see also figure 1.4), the zero sequence capacitances are ignored.

### 3.2 'complete' Method

When the option Use same impedance as for load flow is disable, also different impedance can
be entered for the transient or subtransient case by disabling the option Transient = Subtransient
Impededance.

The entered reactances are scaled by f /fn for the R/X ratio calculation, positive, negative se-
quence admittances and zero sequence capacitances are ignored. When the zero sequence
susceptances are entered negative, the zero sequence susceptance is divided by the corre-
sponding frequency ratio by f /fn .

Alternatively, e.g. after a network reduction for short-circuit, the corresponding impedances can
be entered in a table depending on which frequency ratio f /fn is used.

## 4 EMT Simulation

In EMT simulations, the negative-sequence impedance is always considered equal to the positive-
sequence impedance. Moreover, capacitive shunt admittances are not supported in EMT stud-
ies.

The equations used in EMT simulation depend on the type of impedance (inductive or capac-
itive). When capacitive, the resistive and capacitive part can either be considered in series
(default, iCapParallel flag unselected) or in parallel (iCapParallel flag selected).

If the reactance is inductive, the following p.u. equations are used for the alpha-beta-gamma
components:

                                                                       diαβ,ij
                       k · uαβ,i − uαβ,j = rij pu · iαβ,ij + xij pu ·
                                                                         dt
                                                                       diγ,ij
                         k · uγ,i − uγ,j = r0ij pu · iγ,ij + x0ij pu ·
                                                                         dt
                                                                       diαβ,ji
                       uαβ,j − k · uαβ,i = rji pu · iαβ,ji + xji pu ·
                                                                         dt
                                                                       diγ,ji
                         uγ,j − k · uγ,i = r0ji pu · iγ,ji + x0ji pu ·
                                                                         dt

If the reactance is capacitive and iCapParallel flag is unselected (resistive and capacitive part
in series), the following p.u. equations are used for the alpha-beta-gamma components:
<!-- p.10 -->

                                 1           duαβ,i    duαβ,j              diαβ,ij
                   iαβ,ij = −        · (k ·         −          − rij pu ·          )
                              xij pu           dt        dt                  dt
                                 1            duγ,i   duγ,j               diγ,ij
                    iγ,ij = −          · (k ·       −        − r0ij pu ·         )
                              x0ij pu          dt       dt                  dt
                                 1       duαβ,j     duαβ,i             diαβ,ji
                   iαβ,ji = −        ·(           −         − rji pu ·         )
                              xji pu        dt        dt                  dt
                                 1        duγ,j       duγ,i               diγ,ji
                    iγ,ji = −          ·(        −k·         − r0ji pu ·         )
                              x0ji pu       dt          dt                  dt

If the reactance is capacitive and iCapParallel flag is selected (resistive and capacitive part in
parallel), the following equations are usedfor the alpha-beta-gamma components:

                          1
                  y ij =       = gij pu + jbij pu
                         z ij
                           1
                 y 0ij =        = g0ij pu + jb0ij pu
                         z 0ij
                          1
                  y ji =       = gji pu + jbji pu
                         z ji
                           1
                 y 0ji =        = g0ji pu + jb0ji pu
                         z 0ji
                                                                        duαβ,i   duαβ,j
               iαβ,ij = gij pu · (k · uαβ,i − uαβ,j ) + bij pu · (k ·          −         )
                                                                          dt        dt
                                                                      duγ,i    duγ,j
                iγ,ij = g0ij pu · (k · uγ,i − uγ,j ) + b0ij pu · (k ·        −       )
                                                                         dt      dt
                                                                    duαβ,j        duαβ,i
               iαβ,ji = gji pu · (uαβ,j − k · uαβ,i ) + bji pu · (           −k·         )
                                                                      dt            dt
                                                                   duγ,j       duγ,i
                iγ,ji = g0ji pu · (uγ,j − k · uγ,i ) + b0ji pu · (        −k·        )
                                                                     dt          dt

where

                               iαβ,i                                      duαβ,i
                      iαβ,ij =     ∗ − (gi pu · k · uαβ,i + bi pu · k ·           )
                                 k                                           dt
                               iγ,i                                     duγ,i
                       iγ,ij =      − (g0i pu · k · uγ,i + b0i pu · k ·         )
                                k                                          dt
                                                                 duαβ,j
                      iαβ,ji = iαβ,j − (gj pu · uαβ,j + bj pu ·            )
                                                                    dt
                                                                duγ,j
                       iγ,ji = iγ,j − (g0j pu · uγ,j + b0j pu ·         )
                                                                  dt
<!-- p.11 -->

## 5 Harmonics/Power Quality Model

The harmonic load flow and frequency sweep calculation uses the same basic model e.g. as
the load flow calculation, see section 1. Also the entered impedances and admittances are the
same input parameter as for the load flow model.

The imaginary part of the impedances are scaled by the harmonic order h = f /fn .

Dependent if the susceptance is considered as reactance (when negative) or capacitance (when
positive), the reactance is divided or multiplied by h.
