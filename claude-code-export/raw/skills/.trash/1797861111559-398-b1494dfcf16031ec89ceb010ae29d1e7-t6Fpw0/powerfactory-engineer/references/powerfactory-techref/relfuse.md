# PowerFactory 2025 Technical Reference: Fuse (RelFuse, TypFuse)

Source: `TechRef_RelFuse.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Time-Overcurrent Curve (p.4)
  - 1.2 Clearing of High Fault Currents - Current Limiting Fuse vs. Expulsion Fuse (p.4)
  - 1.3 Let-Through-Curve (p.4)
- 2 Load Flow Analysis (p.6)
- 3 Short-Circuit Calculation (p.6)
  - 3.1 Input parameters for the Short Circuit Calculation (p.6)
  - 3.2 Current Limiting Fuse (p.6)
- 4 RMS Simulation (p.8)
  - 4.1 Input Parameters for the RMS Simulation (p.8)
  - 4.2 Tripping Logic (p.8)
  - 4.3 Current Limiting Behaviour (p.8)
- 5 EMT Simulation (p.10)
  - 5.1 Ideal Switch Model (p.10)
  - 5.2 Expulsion Fuse Model (p.10)
  - 5.3 Current Limiting Fuse Model (p.11)
    - 5.3.1 Pre-melting energy, melting energy and arcing energy (p.13)
    - 5.3.2 Arc parameters (p.14)
- 6 References (p.15)

---
<!-- p.4 -->

## 1 General Description

This document describes the fuse models in PowerFactory.

### 1.1 Time-Overcurrent Curve

For detailed information about the tripping characteristic, please refer to the Technical Reference
on the Current Time Characteristic.

### 1.2 Clearing of High Fault Currents - Current Limiting Fuse vs. Expulsion Fuse

Fuses can be divided into the two categories based on their behaviour after arcing:

    • Current limiting fuses and
    • Expulsion fuses

Current limiting fuses are used for different applications and voltage levels. They are usually
enclosed with a quartz sand filler. The filler absorbs the energy of the fuse arc, that develops
after melting. This cools the arc, leading to a significant decrease in the fuse arc conductivity
over a short time. Consequently the current is quickly reduced to zero. If the current is high
enough to melt the fuse before the first natural peak, then the current is limited by the fuse. This
behaviour can be seen in figure 1.1 (a).

Expulsion fuses are only used in high voltage levels. They work through an expulsion action.
After melting of the conductor the fuse arc forms, destroying fuse the housing and leading to a
gap. This does not limit the current peak value but since the arc extinguishes in one of the next
zero crossings it limits the fault duration. This behaviour is shown in figure 1.1 (b).

### 1.3 Let-Through-Curve

As shown in figure 1.1 (a), current limiting fuses are able to melt and arc before the first natural
current peak is reached, if the prospective fault current is high. In doing so, they effectively
limit the maximum current to the so called ”let-through current”. Its value highly depends on the
following factors:

    • prospective fault current of the grid at fault location (initial symmetrical short-circuit current)

    • X/R ratio of fault circuit
    • voltage angle at fault occurrence

Manufacturers provide curves for the current peak values as function of the prospective short
circuit current under worst case conditions regarding R/X ratio and voltage angle, the so called
let-through curves. An example is given in figure 1.2.
<!-- p.5 -->

Figure 1.1: Comparison of current limiting fuse versus expulsion fuse at high current interruption

             Figure 1.2: Let-through-curve of an exemplary 10 A current limiting fuse

Three different points are shown on the curve which can be provided by the user in the fuse
type (TypFuse) on the Basic Data page to completely define the let-through behaviour.

Note: Any point left to the transition point can be provided by the user as ”Point below current
     limiting”, as long as it is on the curve provided by the manufacturer. For the ”Point with
     current limiting” any point right to the transition point can be provided. All other points on
     the let-through curve are calculated by linear interpolation and extrapolation on the double
     logarithmic plane.
<!-- p.6 -->

## 2 Load Flow Analysis

In the load flow analysis the tripping time according to the actual current is calculated based on
the TOC-curve.

## 3 Short-Circuit Calculation

### 3.1 Input parameters for the Short Circuit Calculation

      Table 3.1: Input parameters for the Short Circuit Calculation in the fuse type (TypFuse)

                 Parameter       Unit   Default Value    Description
                 Ibnom                                   Rated breaking current
                 Ipnom                                   Peak short-circuit current

    Table 3.2: Input parameters for the Short Circuit Calculation in the fuse element (RelFuse)

       Parameter          Unit   Default Value   Description                          Symbol
       Tb                 s      0               Break Time
       shcCurLim                 0               Consider current limiting effects
                                                                                      R
       shcMaxRtoX                0.05            Assumed R/X ratio (max.)             X min
                                                                                      R
       shcMinRtoX                0.1             Assumed R/X ratio (min.)             X max

### 3.2 Current Limiting Fuse

Note: The current limiting effect can only be considered for short-circuit calculations that use
     the complete method and have Current iteration enabled. Please refer to the User Manual
     for additional information about the configuration of the short-circuit command.

In order to consider the current limiting effects, a let-through characteristic must be defined
in type and the corresponding option for the short-circuit calculation in the element must be
enabled.

First iteration The initial Short Circuit Calculation is used to determine the calculate the fault
current Iprosp . If this current is smaller then the transition point on the let-through curve, the
current is not limited.

Otherwise the current needs to be limited. The prospective current is then used to get a cor-
responding let-through current from the let-through curve. While this let-through current is an
instantaneous value, RMS phasors are needed in the Short-Circuit Calculation. Therefore Iˆlet-thr
needs to be translated to a RMS target current. To do so, a ratio between RMS and peak value
is estimated from the given ratio, depending on the configuration of the short-circuit command.
                                                           R
Please note that, in order to obtain the expected results, X  min
                                                                  must be entered as Assumed
R/X ratio (max.) and vice versa.
<!-- p.7 -->

                                   Iˆlet-thr             √                            
                                                             2 · 1.02 + 0.98 · e(−3 X ) .
                                                                                    R
                                                   =                                                 (1)
                                 Itarget,RMS

Now the RMS target current is

                                                Iˆlet-thr                     Iˆlet-thr
                          Itarget,RMS =                     =√                                   (2)
                                                 Iˆlet-thr
                                                                    2 · 1.02 + 0.98 · e(−3 X )
                                                                                            R

                                               Itarget,RMS

Following iterations Based on the difference between the actual current and the target cur-
rent a fuse impedance is introduced in the circuit. If the actual current is higher than the target
current the impedance is increased, if the actual current is smaller the impedance is decreased.

To efficiently change the fuse impedance the difference between the target current and the
actual current
                                    ∆I = Itarget,RMS − |I|                              (3)
is used to estimate the necessary change in fuse impedance
                                                      
                                            1       1
                             ∆Zfuse =            −       · Upre-fault .                              (4)
                                        |I| + ∆I   |I|

The pre-fault voltage Upre-fault is used as an estimate for the voltage driving the short circuit
current. If the fault is initialised from a load flow calculation the line-ground voltage at the fuse
terminals is used, otherwise rated line-ground voltage is assumed.

The fuse impedance for the next iteration is set to

                                               Zfuse,i+1 = Zfuse,i + k · ∆Z.                         (5)

The factor k in equation (5) is the relaxation factor defined on the Complete page of the Short-
Circuit Calculation (ComShc). Values smaller 1 are used to improve stability of the iteration, but
might increase the number of necessary iterations.

The fuse impedance angle is selected according to the assumed X to R ratio for the fault case
as
                                                        X
                                   ̸ (Z
                                        fuse ) = arctan   .                                (6)
                                                        R

If the relative difference ∆I/Irat is smaller than the Acceptable Current Error defined on the
Complete page of the Short-Circuit Calculation, the iteration is finished.

If the fault circuit contains multiple fuses in series, e.g. as backup protection, only the fuse
with the smallest let-through current limits the current. Since the fuses work towards different
target currents, after some iterations the fuses with a larger let-through current will reach an
impedance ≤ 0, while the fault current is still below their target current. In this case the fuse
will detect that it is are not effectively limiting and set its impedance to Zfuse = 0 permanently, as
well as return ∆I/Irat to end its iteration.

Note: If the circuit contains multiple fuses in series as backup protection, it is strongly recom-
     mended to use a relaxation factor k < 1, e.g. 0.6. . . 0.8 to ensure stable iteration. Also a
     higher maximum number of iterations is advised (at least 20).
<!-- p.8 -->

## 4 RMS Simulation

### 4.1 Input Parameters for the RMS Simulation

               Table 4.1: Input parameters for the RMS in the fuse type (TypFuse)

      Parameter      Unit        Default Value               Description
      curLimMod                  0 (None)                    Current limiting model (0: None, 1: Impedance)

    Table 4.2: Input parameters for the Short Circuit Calculation in the fuse element (RelFuse)

        Parameter         Unit     Default Value                  Description                                   Symbol
        rmsCurLim                  0                              Consider current limiting effects
                                                                                                                R
        rmsRtoX                    0.5                            Assumed R/X ratio                             X

### 4.2 Tripping Logic

                                                                                 𝐼 2pu             𝐼 2pu
                                                                                               න           d𝑡
                                 𝐼[pu]                    𝐼 2pu                  𝑡Trip             𝑡Trip
    𝐼RMS(𝑡)          1/𝐼rat                  in 2
                                                                           ÷               ∫                    >1?   trip

                                         𝐼RMS> 𝐼min

                                             TOC          𝑡Trip

Figure 4.1: Block diagram for tripping functionality based on RMS current and TOC-curve used
in RMS simulations

The tripping functionality is similar to the EMT simulation, with the only difference, that the RMS
current does not have to be calculated internally, since all currents are already RMS values.

### 4.3 Current Limiting Behaviour

In order to consider the current limiting effects, a let-through characteristic must be defined in
type and the corresponding option for the RMS simulation in the element must be enabled.

Initially the fuse is assumed to have no resistance. If the fuse current exceeds the transition
point of the let-through curve (fig. 1.2) at the time t0 the fuse state changes to current limiting.

The prospective current Iprosp is determined as |I(t0 )| in the time step, in which the current
exceeds the transition point. Similar to the Complete Short Circuit Calculation the prospective
current is used to determine a corresponding let-through current Iˆlet-thr .

This peak value is translated to the target RMS current
                                             Iˆlet-thr                         Iˆlet-thr
                          Itarget,RMS =                  =√                                     .                        (7)
                                              Iˆlet-thr
                                                                    2 · 1.02 + 0.98 · e(−3 X )
                                                                                               R

                                            Itarget,RMS
<!-- p.9 -->

The current difference
                                       ∆I = Itarget,RMS − Iprosp                                   (8)
and the voltage Uprefault , that is assumed to drive the fault current, allow for the estimation of the
impedance, that is necessary to limit the fault current as
                                                     ∆I
                                Zfuse =                          · Uprefault .                     (9)
                                          Iprosp · (Iprosp + ∆I)

The step at t0 is repeated with this fuse resistance, effectively limiting the fault current.

If the fault circuit contains multiple fuses in series, e.g. as backup protection, multiple fuses will
try to limit the current at the same time. In this case overall impedance of the fuses in series
becomes unreasonably high and the fault current smaller than intended. If the fault current of a
fuse is smaller than 75 % of its target current, it is assumed that there is at least one fuse with
smaller rating in the same fault circuit. In this case the current limiting will be deactivated and
the fuse impedance reset to zero.

Note: For multiple serial fuses the RMS model is indented to correctly model the selective
     tripping of the fuse with the smallest let-through current rather than exactly calculate the
     current limiting behaviour with regards to the maximum fault currents. Due to the short
     time period, in which the physical effects of current limiting fuses take place, the EMT
     simulation is much better suited for cases, where maximum currents are of interest. For
     estimation purposes the Complete Short-Circuit Calculation is recommended.
<!-- p.10 -->

## 5 EMT Simulation

### 5.1 Ideal Switch Model

For cases where the detailed transient fuse behaviour is not of interest, but instead just the
information, if and in which time a fuse will trip, than it can be modelled as ideal switch. Fuse
tripping is triggered based on the fault current and the TOC-curve according to the following
block diagram.

Figure 5.1: Block diagram for tripping functionality based on RMS current and TOC-curve used
for all EMT models

The model internally estimates the RMS current IRMS from the instantaneous current i(t). IRMS is
used to decide, if the current is larger than the minimum current Imin in the TOC-curve. When this
threshold is exceeded, the squared current (in p.u.) is divided by the tripping time corresponding
to the RMS current, which is read from the TOC curve. The division output is then integrated
to get a measure for the energy I 2 t. When the integrator output exceeds 1, the fuse opens
instantly as ideal switch.

The ideal switch fuse conductance can be summarized as follows:
                                      (
                                       → ∞ if fuse is closed
                              gfuse =                                                        (10)
                                       → 0 if fuse is open

### 5.2 Expulsion Fuse Model

The expulsion fuse model uses the same tripping functionality based on the TOC-curve as
the ideal switch fuse. But instead of opening the fuse instantly, a fuse arc model is activated
when the I 2 t for a given fault current is exceeded. The fuse arc is modelled using the following
differential equation for the fuse conductance [2]

                                   dgarc  1
                                         = · (Garc (i) − garc ).                             (11)
                                    dt    τ
In this equation garc is the state variable which represents the thermal energy stored in the arc.
The thermal time constant is τ . Garc (i) is the stationary arc conductance, which would appear if
the current i was constant over a long time period. Garc (i) is calculated as

                                                       |i|
                                    Garc (i) =                     .                         (12)
                                                 Uarc + Rarc · |i|
<!-- p.11 -->

Rarc represents a current dependent voltage drop while Uarc is a constant voltage drop over
the arc, which is current-independent. For an expulsion fuse the arc resistance Rarc is small,
resulting in a low resistance and a low voltage across the arc.

If the user selects an expulsion in the fuse type (TypFuse), the default values for both arc voltage
and arc resistance are zero and the default thermal time constant is 1 ms.

The initial arc conductance directly after fuse melting is garc,0 = G (i(tmelt )) where i(tmelt ) is the
current at the time of melting.

At the first current zero crossing after melting the fuse will open the circuit.

The expulsion fuse conductance can be summarized as follows:
                
                → ∞ Z
                                              if fuse is closed
                          1
        gfuse = garc,0 +     (Garc − garc ) dt between melting and next current zero               (13)
                
                          τ
                  →0                           if fuse is open
                

### 5.3 Current Limiting Fuse Model

The current limiting fuse model divides the fault into four stages:

    • Heating / pre-melting phase
    • ”Melting”: transition solid → liquid → arc plasma

    • Arcing phase
    • Open state after fault clearing

Figure 5.2 shows the behaviour of the current limiting fuse over the first few milliseconds for a
high fault current. The model behaviour is very similar to measurements published in literature,
e.g. [3].

Pre-melting phase In the pre-melting phase the fuse is assumed to have no resistance. The
thermal energy I 2 t is calculated with a integrator, starting at each current zero crossing (t0 ) or
if the current suddenly increases (i(t) > 2 · IRMS ). This integral is compared to the pre-melting
energy (I 2 t)pre-melt :
                                      Z t
                                          i2 (t)dt ≥ (I 2 t)pre-melt                            (14)
                                        t0

If the condition is true, the melting phase starts at tmelt . This condition assumes adiabatic heat-
ing, which is only valid for small time periods. The integrator is reset at each current zero
crossing to ensure, that this criterion is only used for very high currents over a short time period.

For fault currents smaller than the ”transition point” on the let through-curve, this short term
integral will not reach the (adiabatic) pre-melting energy. To trip the fuse for smaller currents,
the tripping functionality shown in figure 5.1 will also trigger a state change to the melting phase.
<!-- p.12 -->

          “Melting”: transition solid → liquid → arc
               Pre-melting                         Arcing                        Fault cleared
               (“heating”)

 Figure 5.2: Behaviour of current limiting fuse model over time at clearing of high fault current

Melting phase Now the resistance increases linearly with the fault energy until the initial arc
conductance is reached:
                                 Z t
                                        i2 (t)dt
                                  tmelt                                           1
                     Rmelt (t) =                 · Rmelting,end = (0 . . . 1) ·            (15)
                                   (I 2 t)melt                                  garc,0
The initial arc conductance g0 is calculated as Garc (i(tmelt )) according to equation (12). Again
the integral comparison
                                   Z t
                                         i2 (t)dt ≥ (I 2 t)pre-melt                           (16)
                                          tm elt

is used to determine the end of the melting and the beginning of the arcing phase at tarc .

Arcing phase The fuse arc is modelled with the same differential equation, that was already
described in the section of the expulsion fuse (see (11) and (12)):
                      dgarc  1                                           |i|
                            = · (Garc (i) − garc ) with Garc (i) =
                       dt    τ                                     Uarc + Rarc · |i|
But the thermal time constant τ , the constant arc voltage parameter Uarc and the arc resistance
Rarc are very different from the expulsion fuse model. Since the arc diameter is strongly limited
by the fuse housing, the arc Resistance is much higher and the thermal time constant much
smaller. The default values for both parameters are Rarc = 0.06 p.u. · Urat /Irat and τ = 50µs, while
the default constant voltage drop is Uarc = 12 V.

The arcing phase ends at the first current zero crossing after tarc .

The fuse conductance can be summarized as follows:
<!-- p.13 -->

                                     
                                     
                                      →∞                             if closed
                                      R(I 2 t)melt · g
                                     
                                     
                                          i2 (t)dt     arc,0          if melting
                             gfuse =               R 1                                       (17)
                                     
                                     
                                      garc,0 + τ (Garc − garc ) dt   if arcing
                                     
                                     → 0                             if open

#### 5.3.1 Pre-melting energy, melting energy and arcing energy

Pre-melting energy This value is calculated internally. On the EMT page of the fuse type
(TypFuse) one of four options can be selected, if the ( Advanced parameter settings) are active:

    • Pre-melting energy from: Default
    • Pre-melting energy from: Let-through curve
    • Pre-melting energy from: TOC curve (Min./Avg. melt)
    • Pre-melting energy from: TOC curve (Total clear)

If Default is selected, the calculation will be done based on the let-through curve, if provided.
Otherwise it will be calculated based on the min./avg. melt. TOC-curve. It is recommended to
calculate the energy based on the let-through curve is recommended to ensure, since it leads
to the best fit of let-through currents between simulation and manufacturer data. If the minimum
melt curve is used, slightly smaller let-through currents can be expected. On the other hand,
let-through currents will increase if the total clear curve is used.

Melting energy      The melting energy is defined relative to the pre-melting energy in the range
of 0% to 100%:
                                   krel
                          (I 2 t)melt =  · (I 2 t)pre-melt = (0 . . . 1) · (I 2 t)pre-melt    (18)
                                  100 %
If the Advanced parameter settings are active, krel can be defined by the user, otherwise 10 %
are assumed. The parameter will influence the shape of the fuse current and voltage curves.
Small values will lead to a very fast increase in fuse voltage with a distinct voltage peak, while
higher values lead to a slower voltage increase with a smoother shape around the peak.

Note: Regarding the EMT simulation, the melting energy only describes the energy needed for
     the transition from to solid fuse conductor to an ionised arc plasma. Please consider, that
     in other contexts or publications the phrase ”melting energy” might be used differently, e.g.
     also including the energy needed to heat the fuse prior to physical state changes.

Arcing energy The arcing energy is not an input parameter, since it is a consequence of
the simulation results over time. But to give the user some idea what values to expect, worst
case estimations for different prospective currents are given on the EMT page of the fuse type
(TypFuse), taking into account the current arc parameter settings.
<!-- p.14 -->

#### 5.3.2 Arc parameters

The following arc parameters are needed in the equations (11 and (12):

    • Thermal time constant τ
    • Constant arc voltage parameter Uarc
    • Arc resistance parameter Rarc

The time constant for fuse arcs is assumed to be in the range of milliseconds to several 10
milliseconds [1]. A default value of 50 ms is used if the Advanced parameter settings are
inactive.

The constant arc voltage Uarc , which is current independent, is assumed to be in the range of
several volts, caused by the anode and cathode voltage drop.

For the arc resistance no general values can be found in literature. It highly depends on the
fuse construction, materials and rating.

But Rarc can be estimated based on the known or expected voltage across the fuse. On the
one hand the fuse voltage at let-through current needs to be larger than the system voltage to
effectively limit and reduce the fuse current. On the other hand unnecessary high voltage peaks
should be ruled out to avoid damage to the insulation.

The Arc parameter fitting button on the Advanced EMT page of the fuse type (TypFuse) leads
to a parameter fitting tool, which fits the fuse resistance to the given or assumed voltage peak
and prospective fault current.

On the EMT page of the fuse type also estimations for the worst case voltage peaks - depending
on the prospective fault current - are shown, to further assist the user in selecting suitable arc
parameters.
<!-- p.15 -->

## 6 References

[1] J. E. Daalder and E.F. Schreurs. Arcing phenomena in high voltage fuses. EUT report. E,
    Fac. of Electrical Engineering, Technische Hogeschool Eindhoven, 83-E-137, 1983.
[2] M. Igel, M. Ames, J. F. Glinka, T. Wippenbeck, and P. Erlinghagen. A generic model
    for fuses to calculate the transients in low-voltage power networks. In 10th Interna-
    tional Conference on Electric Fuses and their Applications, ICEFA, 2015. Available
    at https://www.iaew.rwth-aachen.de/cms/iaew/forschung/publikationen/
    ˜cyiqu/details/?file=564263&lidx=1, last accessed 31.05.2024.
[3] L. Kojovic and S. Hassler. Application of current limiting fuses in distribution systems for
    improved power quality and protection. IEEE Transactions on Power Delivery, 12(2):791–
    800, 1997.
