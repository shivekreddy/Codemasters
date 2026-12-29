# PowerFactory 2025 Technical Reference: PV MPP Tracking Controller (ElmPvmpp)

Source: `TechRef_PV_MPP_tracker.pdf`, DIgSILENT PowerFactory 2025, 14 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Maximum Power Point of Single PV Panel (p.4)
  - 1.2 Maximum Power Point of Partially Shaded PV String (p.4)
  - 1.3 Solar Power System Topology with MPP Tracker (p.6)
  - 1.4 Common MPP Tracking Algorithms (p.6)
- 2 MPPT Controller Setup (p.7)
  - 2.1 Input of PV Array Topology (p.7)
  - 2.2 Basic Data (p.8)
- 3 Load Flow Analysis (p.8)
  - 3.1 Analytic MPP Pre-Calculation (p.8)
  - 3.2 MPP Tracking in Outer Loop (p.8)
- 4 RMS and EMT Simulation (p.9)
  - 4.1 Input parameters (p.9)
  - 4.2 Perturb and Observe Algorithm (p.10)
  - 4.3 Incremental Conductance Algorithm (p.10)
- 5 References (p.12)

---
<!-- p.4 -->

## 1 General Description

This documents describes the maximum power point tracker (MPPT) model ElmPvmpp. It is
a controller for converters DC-DC or PWM-converters (ElmDcdc, ElmVsc) and can also be
applied to the DC voltage source with two terminals (ElmDcubi). It is required for usage of the
PV panel model (ElmPvpanel).

### 1.1 Maximum Power Point of Single PV Panel

Solar cells show a non-linear current-voltage characteristic specified by I(U ) curves. As a
result, there is a point of maximum power (MPP) characterised by a specific voltage UMPP and
a corresponding current IMPP . The MPP depends on the actual irradiation on the PV panel
surface and the cell temperature. An example for irradiation dependent I(U ) and corresponding
P (U ) curves is given in Figure 1.1, where the MPPs are marked with circles.

                          (a)                                           (b)
                                                                                TC
                                          Egpv
      I                                             I

                           U                                            U
                                                                                TC
                                          Egpv
      P                                            P

                           U                                            U
Figure 1.1: Exemplary I(U ) and P (U ) = I(U ) · U curves for (a) different irradiations Eg,pv and
(b) different cell temperatures TC

### 1.2 Maximum Power Point of Partially Shaded PV String

If multiple PV panels of same type, irradiation and cell temperature are connected in series to a
string, all panels will have the same current while the voltages just add up. The I(U ) and P (U )
characteristics will have the same shape as a single panel but voltage axis will be multiplied by
the number of panels.

But in case the modules differ, e.g. due to partial shading of a string, the current will be limited
by the panel with the smallest photovoltaic current.
<!-- p.5 -->

                 (a)                                   (b)                                           (c)
                                                                 𝐼bypassed                                 𝐼shaded

                                                𝑈 = 𝟑 ⋅ 𝑈panel

                                                                                         𝑈 = 𝟒 ⋅ 𝑈panel
                                W
                         1000
                                m2

                                W
                          200
                                m2

                                                        (d)
                                               shaded panels                    current limited
                                            bypassed by diode                   by shaded panels

      I

                                                            U
                                               shaded panels                    current limited
                                            bypassed by diode                   by shaded panels

     P

                                                            U
              Unshaded string, 4 panels in series                 1/4 panels shaded to 20% irradiation
              Shaded panel bypassed                               Global MPP
              Current limited by shaded panel                     Local MPP

Figure 1.2: Example of partially shaded solar generator string,
    (a) Different irradiations due to shading, e.g. caused by snow accumulated on bottom panel
    (b) Current path through bypass diode with reduced voltage and higher current
    (c) Current path through shaded panel with higher voltage and reduced current
    (d) I(U ) and P (U )-curves
<!-- p.6 -->

To protect the solar cells, most panels have integrated bypass diodes. These will come into
effect, if the string voltage is lowered sufficiently, basically removing the affected cells/panels
from the string since they are bypassed.

The resulting I(U ) and P (U ) curves will look quite different, as can be seen in the Figure 1.2.
These apply for a string of four PV panels in series with one panel being shaded to about 20%
of the other modules irradiation.

For high voltages all PV panels are active in the string and the current is limited by the shaded
panels. For lower voltages the current suddenly increases to the values of the not shaded mod-
ules. Therefore two local maxima in the P (U ) characteristic occur. In this case, the maximum
at the lower voltage is higher due to the significant current increase.

Note: Since the bypass diodes are essential for the described behaviour, by default a bypass
     diode model is included in the PV panel model. It can be removed by de-selecting Include
     bypass diode into circuit model on the Load Flow page of the panel.

### 1.3 Solar Power System Topology with MPP Tracker

Figure 1.3 shows a typical PV topology including a PV panel, a DC/DC boost converter and an
inverter connected to the grid. The PV panel can also represent multiple serial PV panels con-
nected to a string or an array of multiple parallel strings. In this topology the DC/DC-converter
is responsible to provide a DC voltage according to the MPP of the connected PV array.

This functionality is referred to as MPP tracking and is done by the MPPT controller. The
controller uses the measured voltage and current to adapt the duty cycle of the converter to
maximize the power output.

                          DC/DC Boost Converter               Inverter
       PV Panel                                                                       Grid
                      A                            A

                  V                            V                            A,V

                            duty cycle
                                    MPPT
                                                             Controller
                                  Controller

Figure 1.3: Schematic of PV generator, DC-DC boost converter with MPP controller and inverter
connected to the power grid

### 1.4 Common MPP Tracking Algorithms

MPP tracking algorithms work by incrementally changing the DC voltage over time and analysing
the power output [1]. Two commonly used algorithms are

    • Perturb and Observe (P&O)
    • Incremental Conductance (IC)
<!-- p.7 -->

While the P&O algorithm always alternates around the MPP, changing the voltage in every step,
the IC algorithm stays at a constant voltage operating point once the MPP is found. Only if the
output current changes due to external factors, such as varying temperature or irradiation, the
new MPP is searched by voltage variation.

## 2 MPPT Controller Setup

### 2.1 Input of PV Array Topology

As described in section 1.4, MPP tracking algorithms work by incrementally changing the DC
voltage. Therefore they adopt multiple points on the I(U ) curve over time.

This is not possible in stationary calculations such as the Load Flow Analysis or the initialisation
of time domain simulations. Instead different points on the I(U) curve can be approached in outer
loop iterations. But to completely span the entire range of possible voltages would take a high
number of iterations, which could drastically increase the calculation time. To avoid this issue,
the I(U ) and P (U ) curves are pre-calculated analytically to approximate the MPP voltage. This
approximation is then used as a starting point for outer loop iterations, to find the actual MPP
more precisely.

To pre-calculate I(U ) and P (U ) analytically, the MPP tracker model needs detailed information
about the PV panel topology, i. e. which panels are connected in which way on the DC side of
the controlled converter.

The following information is provided by the user in the Contents of the MPPT model:

    • Each PV string (at least one) is defined as Vector of Objects (IntVecobj)
    • Each PV panel (at least one per string) is added to a PV string by adding a row in the
      corresponding Vector of Objects and assigning the PV panel to the first cell

Figure 2.1 shows how to insert the PV topology information in the Contents of the MPPT con-
troller for three parallel strings, each containing n Panels.

                                                                               Contents
       PV String 1         PV String 2       PV String 3
                                                                  IntVecobj PV String 1
         Panel 1.1            Panel 2.1        Panel 3.1          containing: • ElmPvpanel Panel 1.1
                                                                               • ElmPvpanel Panel 1.2
         Panel 1.2            Panel 2.2        Panel 3.2                          …
                                                                               • ElmPvpanel Panel 1.n
         Panel 1.3            Panel 2.3        Panel 3.3          IntVecobj PV String 2
                                                                  containing: • ElmPvpanel Panel 2.1
                                                                                 …
                                                                  IntVecobj PV String 3
         Panel 1.n           Panel 2.n         Panel 3.n
                                                                  containing: • ElmPvpanel Panel 3.1
                                                                                 …

             Figure 2.1: PV panel topology as input in Contents of MPPT controller
<!-- p.8 -->

### 2.2 Basic Data

The parameters on the Basic Data page of the MPPT controller are shown in Table 2.1.

                          Table 2.1: Input parameters in Basic Data Page

    Parameter     Unit      Default Value     Description                              Symbol
    pConv                                     Controlled converter / DC element
    usetp mx      p.u.                  1.1   Upper voltage limit
    usetp mn      p.u.                    0   Lower voltage limit

The Controlled converter / DC element can either be a DC/DC Converter (ElmDcdc), a PWM
Converter (ElmVsc) or a DC Voltage Source (ElmDcubi). The voltage limits are per unit values
of the nominal DC voltage of the controlled element and are used for the MPP pre-calculation.

## 3 Load Flow Analysis

### 3.1 Analytic MPP Pre-Calculation

The MPP voltage is estimated analytically using the known PV panel topology and the panel
parameters. This returns an approximation of the entire I(U ) and P (U ) curves and several
relevant parameters, such as

    • the estimated global MPP voltage UMPP,PC ,
    • the estimated global MPP power PMPP,PC and

    • the estimated minimum distance between local maxima ∆UlocMPP,PC .

The estimated voltage is only an approximation of the actual MPP voltage. Several assumptions
and simplifications are made, such as:

    • Voltage drops over lines, resistors and other elements within the PV topology are ne-
      glected.
    • Elements parallel to the PV strings are neglected.

    • Circulating currents between strings due to voltage mismatch are neglected.

To obtain a more precise value for the MPP voltage, an MPP tracking algorithm is applied in the
Outer Loop.

### 3.2 MPP Tracking in Outer Loop

After the initial Load Flow calculation the actual P (UMPP,PC ) is compared to PMPP,PC . Dif-
ferences between pre-calculated and actual value smaller than 5 % are interpreted as good
accordance. In this case a second voltage point only 0.01 p.u. left of the initial value is adopted
in the next iteration. The relation ∆P/∆U is used as fast exit criterion to check if the MPP is
actually found.
<!-- p.9 -->

If the check is negative or the initial difference is larger than 5 %, the next task is to find the volt-
age interval containing the actual MPP. Therefore points around UMPP,PC are adopted with outer
loop iterations. The voltage step size for this task is chosen based on the distance ∆UlocMPP,PC
of local maxima on the pre-calculated P (U ) curve. The search interval is found when the highest
known point has two neighbours with lower corresponding P values.

The next task is to find the actual maximum within the search interval. Initially an interval
bisection method is used, alternately intersecting the intervals right and left of the currently
known maximum. This method is relatively robust but takes a higher number of iterations to
precisely find the maximum. Therefore the search method is changed, if the MPP is narrowed
down to a range smaller ∆UlocMPP,PC , in which several consecutive points follow the condition
d2 P
dU 2 < 0. Henceforth a cubic spline interpolation is performed on the known points to get the
next estimation for UMPP . This method takes very few iterations but is only reliable close to the
actual MPP.

Different exit criteria are established to facilitate a fast and reliable determination of whether the
MPP has been found:

    • Very fast exit criterion: Requires ≥ 2 known points, usually applied if pre-calculated MPP
      is close to actual MPP, based on ∆P/∆U of two highest known points
    • Fast exit criterion: Requires ≥ 3 known points, based on voltage distance between neigh-
      bours of highest known point

    • Robust exit criterion: Requires ≥ 4 known points, checks if there are significant changes
      in the last 4 iterations

## 4 RMS and EMT Simulation

The existing P&O and IC MPP tracking algorithms are be implemented for RMS and EMT sim-
ulations. Therefore the voltage and current at the terminal of the controlled element are mea-
sured and filtered using first order lags (PT1-filter, time constant τF ) and then used to analyse
the effect of incremental voltage setpoint changes.

### 4.1 Input parameters

Both algorithms need the input parameters given in table 4.1. Some additional parameters for
the IC algorithm are required acc. to table 4.2. The per unit values are nominalised based on
the nominal DC voltage Unom,DC of the controlled element and the pre-calculated MPP power
PMPP,PC .

          Table 4.1: Input parameters for RMS and EMT simulation for both algorithms

    Parameter     Unit              Default    Description                     Range      Symbol
    algorithm                       0 (P&O)    Algorithm                         0, 1
    tclock        ms                   1 ms    Update time step                  >0       tclock
    deltaU        p.u.                  0.01   Voltage step                      >0       ∆u
    Tf            ms                     0.3   Input filter time constant        >0       τF
<!-- p.10 -->

      Table 4.2: Additional input parameters for RMS and EMT simulation for IC algorithm

    Parameter      Unit                Default      Description                       Range       Symbol
    u thresh       p.u. (of ∆u)            0.1      Voltage change                      >0        uthresh
    i thresh       p.u.                  0.05       Current change                      >0        ithresh

### 4.2 Perturb and Observe Algorithm

                                                    Start

                                            Measure 𝑈 𝑡𝑖 and 𝐼 𝑡𝑖
                                             at current time step

                                             𝑃 𝑡𝑖 = 𝑈 𝑡𝑖 ⋅ 𝐼(𝑡𝑖 )
                                            Δ𝑃 = 𝑃 𝑡𝑖 − 𝑃(𝑡𝑖−1 )

                                 Yes                                           No
                                                  Δ𝑃 > 0 ?

       Yes                             No                             Yes                           No
               𝑈 𝑡𝑖 < 𝑈 𝑡𝑖−1 ?                                                  𝑈 𝑡𝑖 < 𝑈 𝑡𝑖−1 ?

    Decrease                      Increase                          Increase                      Decrease
     voltage                       voltage                           voltage                       voltage
    setpoint                      setpoint                          setpoint                      setpoint

                                                                      Yes           Continue with next time
                                                 𝑡𝑖 < 𝑡max ?
                                                                                        step 𝑖 = 𝑖 + 1

                                                            No

                                                     End

                  Figure 4.1: Flowchart of Perturb and Observe (P&O) algorithm

### 4.3 Incremental Conductance Algorithm

The flow chart of the IC algorithm is shown in Figure 4.2. The threshold values εU and εI are
calculated from the input parameters as follows:

                                        εU = Unom,DC · ∆u · uthresh                                           (1)
                                              PMPP,PC
                                         εI =          · ithresh                                              (2)
                                              Unom,DC
<!-- p.11 -->

                                                       Start

                                              Measure 𝑈 𝑡𝑖 and 𝐼 𝑡𝑖
                                               at current time step

                                              Δ𝑈 = 𝑈 𝑡𝑖 − 𝑈 𝑡𝑖−1
                                               Δ𝐼 = 𝐼 𝑡𝑖 − 𝐼(𝑡𝑖−1 )

                                        No                              Yes
                                                     Δ𝑈 < 𝜀U ?

               Δ𝐼                       Yes     No voltage setpoint            Yes
          𝐼+      𝑈   < 𝜀I ?                                                                  Δ𝐼 < 𝜀I ?
               Δ𝑈
                                                      change
                      No                                                                     No

          𝐼+
               Δ𝐼
                  𝑈 >0?        Yes                                                 Yes
               Δ𝑈                                                                             Δ𝐼 > 0 ?

                      No                                                                     No

        Decrease voltage         Increase voltage               Decrease voltage          Increase voltage
            setpoint                 setpoint                       setpoint                  setpoint

                                                                        Yes              Continue with next
                                                    𝑡𝑖 < 𝑡max ?
                                                                                         time step 𝑖 = 𝑖 + 1

                                                               No

                                                       End

                 Figure 4.2: Flowchart of Incremental Conductance (IC) algorithm
<!-- p.12 -->

## 5 References

[1] Z. M. S. Elbarbary and M. A. Alranini. Review of Maximum Power Point Tracking Algorithms
    of PV System. Frontiers in Engineering and Built Environment, 1:68–80, 2021.
