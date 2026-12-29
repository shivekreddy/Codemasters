# PowerFactory 2025 Technical Reference: Complex Load (ElmLod, TypLodind)

Source: `TechRef_ComplexLoad.pdf`, DIgSILENT PowerFactory 2025, 18 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load-Flow Model (p.5)
  - 2.1 Static part of the load (p.5)
  - 2.2 Dynamic part of the load (p.6)
  - 2.3 Model for unbalanced calculation (p.6)
- 3 Short-Circuit Calculation (p.7)
  - 3.1 Complete Short-Circuit (p.7)
    - 3.1.1 Model: Consider dynamic part (p.7)
    - 3.1.2 Model: Impedance, Model 1 (p.8)
- 4 Harmonic Analysis (p.9)
- 5 RMS Simulation (p.10)
  - 5.1 Calculation of variables (p.10)
    - 5.1.1 Load shedding (p.10)
    - 5.1.2 Static part of the load (p.10)
    - 5.1.3 Dynamic part of the load (p.11)
  - 5.2 Initialising of variables (p.12)
- 6 EMT Simulation (p.13)
  - 6.1 Calculation of variables (p.13)
    - 6.1.1 Static part of the load (p.13)
    - 6.1.2 Dynamic part of the load (p.13)
  - 6.2 Initialising of variables (p.14)
  - 6.3 Inputs/Outputs/State Variables of the Dynamic Model (p.16)
    - 6.3.1 Stability Model (RMS) (p.16)
    - 6.3.2 EMT-Model (p.16)

---
<!-- p.4 -->

## 1 General Description

In power systems, electrical load consists of various different types of electrical devices, from
incandescent lamps and heaters to large arc furnaces and motors. It is often very difficult to
identify the exact composition of static and dynamic loads in the network.

In most cases the general load model (see Technical Reference Manual for the General Load)
is sufficient to model the static and dynamic load characteristic for load-flow and dynamic sim-
ulations. Although for modelling industrial loads with a large portion of induction motors the
general load model might not be adequate. Therefore a second load model is available, which
is representing a composition of a static load and an induction motor.

The complex load model diagram is shown in Figure 1.1.

                          Figure 1.1: PowerFactoryComplex Load Model
<!-- p.5 -->

## 2 Load-Flow Model

The current flowing in the load (Equation 1) is the sum of the currents flowing in the static and
in the dynamic part of the load (Figure 1.1). The percentage of the dynamic relative to the static
load can be defined using the parameter tm0 .
                                                 i = is + id                                     (1)

The complex load model is used only if the Load Flow option Consider Voltage Dependency
of Loads is used. Without this option, the load model used is a constant PQ model (without a
voltage dependent static part and the dynamic part is completely not taken into account id = 0).

### 2.1 Static part of the load

The static part of the load is defined using an ’extended’ polynomial representation of the voltage
dependency and is described by Equation 2.
                                  e aP             e bP                       e cP !
                                     u                u                            u
       p = p0 · kp = p0 · aP ·              + bP ·            + (1 − aP − bP ) ·
                                    u0               u0                           u0
                                  e aQ            e bQ                        e cQ !       (2)
                                    u                 u                           u
       q = q0 · kq = q0 · aQ ·              + bQ ·           + (1 − aQ − bQ) ·
                                    u0               u0                           u0

where aP, bP, cP, aQ, bQ, cQ are the proportional coefficients of the static part of the load,
e aP, e bP, e cP, e aQ, e bQ, e cQ are the exponential coefficients of the static part of the load
and u is the magnitude of the busbar voltage. u0 is the voltage input parameter (ElmLod) and u
is the absolute voltage where the load is connected.

The active and reactive power p0 and q0 are defined as:
                                  p0 = plini · scale0 · scalezone · scalelf
                                                                                                 (3)
                                  q0 = qlini · scale0 · scalezone · scalelf
where plini , qlini and scale0 are the active power, reactive power and the scaling factor of the
load defined in ElmLod. Furthermore, scalezone is the zone load scaling factor and scalelf is the
load scaling factor defined in the Load Flow settings. Note that plini and qlini have the same
absolute and per-unit values since the base is 1 MVA.

By selecting certain values for the proportional and exponential coefficients, different exponen-
tial and polynomial models can be defined.

Changing the load type to constant power, current or impedance can be accomplished by mod-
ifying the exponential coefficients of the load according to Table 2.1.

            Table 2.1: Selection of exponent value for different load model behaviour

               Load model type            Exponential coefficient (e aP , e bP , e cP )
                Constant power                                0
               Constant current                               1
              Constant impedance                              2

The current of the static part of the load can be described using the following equation:
                                                                          u20
                                    is = u · (gs · kp + ȷ · bs · kq ) ·                          (4)
                                                                          u2
<!-- p.6 -->

where kp and kq are the coefficients defined in Equation 2 and the admittance (conductance
and susceptance) of the static part of the load is defined as:
                                                          
                                            p0         tm0
                                      gs = 2 · 1 −                                      (5)
                                            u0         100

                                                       tm0 s0
                                             q0 − p0 ·    ·
                                                       100 scr                                 (6)
                                    bs = −
                                                      u20

where u0 is the voltage input parameter (ElmLod), s0 is the normal operating slip in %, scr is the
critical slip in % and tm0 is the percentage of dynamic compared to static load.

Please note that the second term of equation 6 uses the dynamic part input data. This is done
so that the reactive power consumption of the dynamic part is compensated in order to get the
desired reactive power operating point from the complex load.

### 2.2 Dynamic part of the load

The dynamic part of the load is actually a simplified asynchronous machine model and the
current is calculated using the impedance and the normal operating slip of the asynchronous
machine:
                                          u             u
                                   id =      =      rd
                                          zd             + ȷ · xd                              (7)
                                                 s0 /100

where:
                                         u20 100 s0 · scr
                                    xd =     ·     ·
                                          p tm0 s20 + s2cr                                     (8)
                                               scr
                                    rd = xd ·
                                               100

### 2.3 Model for unbalanced calculation

The positive sequence equation of the Load Flow model of the Complex Load is given by
Equation 1.

In addition to the positive sequence equation, the unbalanced Load Flow calculation requires a
model in the zero and in the negative sequence. The zero sequence impedance is set to infinite
so that there is no flow of zero sequence current and the negative sequence model uses the
negative sequence impedance:

                                              i0 = 0                                           (9)
                                                   u
                                              i2 = 2                                         (10)
                                                   z2

where the negative sequence impedance is defined using the admittances of the static and
dynamic part of the load:
                                                      1
                                      z2 =                                                   (11)
                                              gs + ȷ · bs + y d
<!-- p.7 -->

## 3 Short-Circuit Calculation

While the complex load is an aggregation of a static load and a simplified induction machine, it is
still considered as a load model overall. As such, it is not considered in short-circuit calculations
according to VDE/IEC, ANSI or IEC 61363.

### 3.1 Complete Short-Circuit

When the load model is Impedance, Model 1, the whole load is a considered as Constant
Impedance.

#### 3.1.1 Model: Consider dynamic part

The loads are considered as Constant Impedance for the static portion and as simplified asyn-
chronous machine for the dynamic portion when the load model option is configured as Consider
dynamic part in the complete short-circuit calculation.

The common equivalent circuit is shown in Figure 3.1.

Figure 3.1: Equivalent positive sequence circuit for use in the complete short-circuit calculation

The dynamic impedance Z d = Rd + j · Xd and the static admittance Y s = Gs + j · Bs are
calculated as described in Sections 2.1 and 2.2 respectively. The per-unit system for loads is
                                                                      2
chosen in a way, so that p.u. to Ω conversion can be done with ZN = UN  .

The internal voltage U i depends on the initialisation of the complete short-circuit.

    • With load flow initialisation:
                                          I d = I 1,ldf − U 1,ldf · Y s                         (12)
                                          U i = U 1,ldf − I d · Z d                             (13)

    • Without load flow initialisation:
                                                         UN
                                                Ui = c · √                                      (14)
                                                           3

where:

    • U 1,ldf is the positive sequence pre-fault voltage in kV
<!-- p.8 -->

    • I 1,ldf is the positive sequence pre-fault current in kA

    • c is the pre-fault voltage factor (Short-Circuit command input)
    • UN is the nominal voltage in kV (e:uknom of the connected bus)

#### 3.1.2 Model: Impedance, Model 1

The load is considered as Constant Impedance, includes the static and the dynamic part of the
load.

The common equivalent circuit is shown in Figure 3.2.

            Figure 3.2: Equivalent positive sequence circuit for Impedance, Model 1

                                   1
The dynamic admittance Y d = Rd +j·X  d
                                        and the static admittance Y s = Gs +j ·Bs are calculated
as described in Sections 2.1 and 2.2 respectively. The per-unit system for loads is chosen in a
                                                            2
way, so that p.u. to Ω conversion can be done with ZN = UN    .

Subtransient and Transient Contribution Both, subtransient and transient, short-circuit con-
tributions use the equivalent circuit shown in Figure 3.1.

Note: As mentioned previously, the complex load is considered as a load and may be ignored
     for certain configurations of the short-circuit command. In case of complete short-circuit
     calculations without load flow initialisation, the behaviour might differ from expectation as
     the contributions from static and dynamic part are diametrically opposed with regards to
     the retained voltage.

Unbalanced Faults For unbalanced faults, the negative and zero sequence models described
                                                                         2
in Section 2.3 are used. The p.u. to Ω conversion can be done with ZN = UN .
<!-- p.9 -->

## 4 Harmonic Analysis

In the type data of the complex load model, the harmonic load model can only be specified as
constant impedance or with frequency dependent impedance characteristics for the dynamic
and the static part individually.
<!-- p.10 -->

## 5 RMS Simulation

The voltage dependency of the static part of the load is the same as described for the Load
Flow Model.

### 5.1 Calculation of variables

The current flowing in the complex load is the sum of the currents flowing in the static and
dynamic parts multiplied by the shedding factor:

                                           i = fshed · (is + id )                                 (15)

#### 5.1.1 Load shedding

If the input signal f shedin is connected, the shedding factor takes its value. If not, a Weibull
cumulative distribution function is being used if the absolute value of the connected positive
sequence voltage |u1 | drops below the Voltage setting for load shedding ushed:
                                                                          shape
                                  fshed = 1 − e−((ushed−|u1 |)/scale)                             (16)

where scale and shape are the Scale Factor of Load Shedding Probability Function and Shape
of Load Shedding Probability Function input parameters.

If the positive sequence voltage |u1 | increases above the Voltage setting for reclosing ureclose,
the fshed parameter is calcuated as:
                                                                                          shape
               fshed = fshed,rec + (fshed,sh − fshed,rec ) · e−((|u1 |−ureclose)/scale)           (17)

where

    • fshed,rec is the value of fshed before the reclosing event
    • fshed,sh is the value of fshed before the last shedding event

#### 5.1.2 Static part of the load

The current of the static part of the load can be described using the following equation:

                                                                          u20
                        is = u · (gs · kp · dPf + ȷ · bs · kq · dQf ) ·       · kapprox           (18)
                                                                          u2
where the frequency dependency parameters are defined using the frequency factor P (kpf )
and Q (kqf ) as:

                                        dPf = 1 + kpf · (fe − 1)
                                                                                                  (19)
                                        dQf = 1 + kqf · (fe − 1)

A voltage range is defined for the static part of the load by the variables umin and umax . Outside
this voltage range, the power is adjusted according to the graph shown in Figure 5.1 and the
<!-- p.11 -->

load equations of the static load representing the full voltage range can be expressed using the
following equations:
                                        P = kapprox · Pout
                                                                                            (20)
                                        Q = kapprox · Qout
where:
                               
                               
                                               1                     umin < u < umax
                               
                               
                               
                                                    2
                                             2 · |u|
                               
                               
                                                                               umin
                               
                                                                     0<u<
                                              u2min                              2
                               
                               
                               
                   kapprox =                                                                   (21)
                                                        2
                                              |u| − umin              umin
                               
                               
                                 k =1−2·
                               
                               
                                                                          < u < umin
                               
                               
                               
                                                umin                  2
                               
                               
                               
                                                       2
                                   k = 1 + (|u| − umax )              u > umax
                               

    Figure 5.1: Low/High voltage approximations used in the non-linear dynamic load model

#### 5.1.3 Dynamic part of the load

The current flowing in the dynamic part of the load (rotor current) is calculated as:

                                                     ψs − ψr
                                              id =                                             (22)
                                                         xd
where the stator flux is being calculated as:

                                             ψ s = −ȷ · u/fe                                   (23)

In addition, for the dynamic part of the load, a rotor voltage equation has to be satisfied:

                                                                    1        d ψr
                             0 = −rd · id + ȷ · s · ψ r −                  ·                   (24)
                                                              2 · π · Fnom    dt

The slip is calculated as:

                                             s = fe − speed                                    (25)
<!-- p.12 -->

where fe is the electrical frequency and the speed derivative of the machine is calculated using
the following equation:

                                        d speed   xme − xmt
                                                =                                             (26)
                                           dt        Tj

where:

    • xmt is the mechanical torque in p.u.;

    • xme is the electrical torque in p.u.;
    • Tj is the acceleration time constant in s

The electrical torque is calculated using the stator flux and rotor current as:

                            ℜ(ψ s ) · ℑ(id ) − ℑ(ψ s ) · ℜ(id )
                    xme =                                                     p.u.            (27)
                                      p0 · tm0 /100

If the signal xmdm is connected, the mechanical torque takes its value. If it is not connected,
the following equation is used:
                                                                  tm1
                                                           speed
                                     xmt = xmt0 ·                                             (28)
                                                          speed0

where xmt0 is the initial mechanical torque, speed0 is the initial speed and tm1 is the Mechanical
Torque Exponent input parameter.

For the unbalanced RMS simulation, the same from the load flow model applies (Chapter 2.3).

### 5.2 Initialising of variables

The speed and slip in p.u. are initialised as:

                                          speed = 1 − s0 /100
                                                                                              (29)
                                                s = s0 /100

The electrical torque, the initial mechanical torque and the MDM-torque are initialised as:

                                      |u|2    s     (s0 /100)2 + scr /100)2
                             xme =      2  ·      ·
                                       u0 s0 /100       s2 + (scr/100)2
                                                                                              (30)
                             xmt = −xme
                          xmdm = xmt

The current flowing in the dynamic part of the load (rotor current) is initialised as:
                                                        u
                                           id =                                               (31)
                                                  rd /s + ȷ · xd
<!-- p.13 -->

## 6 EMT Simulation

The EMT model does not have the voltage and frequency dependent parts of the Load Flow/RMS
model.

### 6.1 Calculation of variables

The phase currents flowing in the complex load is the sum of the phase currents flowing in the
static and dynamic parts multiplied by the shedding factor:
                                         iA = fshed · (is A + id A )
                                         iB = fshed · (is B + id B )                           (32)
                                         iC = fshed · (is C + id C )
where fshed is defined as described in section 5.1.1, but using the connected voltage magnitude
u = |uα + j · uβ | instead of the positive sequence voltage magnitude.

#### 6.1.1 Static part of the load

The current of the static part of the load can be described using the following equation:
                                                            d uA
                                          is A = iL A + c ·
                                                             dt
                                                            d uB
                                          is B = iL B + c ·                                    (33)
                                                             dt
                                                            d uC
                                          is C = iL C + c ·
                                                             dt

                                                             d iA
                                         uA = r · i L A + l ·
                                                              dt
                                                             d iB
                                         uB = r · iL B + l ·                                   (34)
                                                              dt
                                                             d iC
                                         uC = r · iL C + l ·
                                                              dt

#### 6.1.2 Dynamic part of the load

The variables for the dynamic part of the load are expressed in the dq rotating reference frame.
To do this, first they are transferred to the stationary αβ reference frame using the Clarke
transformation and then to the dq rotating reference frame using the rotating angle phiref .
The phiref angle is initialised with 0 rad and is rotating with the nominal angular frequency
      d phiref
ωn =     dt    = 2 · π · Fnom .

The flux derivative is being calculated as:
                                   d ψs
                                           = 2 · π · Fnom · (u − ȷ · ψ s )                     (35)
                                    dt

In addition, for the dynamic part of the load, a rotor voltage equation has to be satisfied:
                        d id   2 · π · Fnom
                             =              · (−rd · id + s · u − ȷ · s · xd · id )            (36)
                         dt         xd
<!-- p.14 -->

where the rotor flux is used in the following part of the equation s · u − ȷ · s · xd · id = ȷ · s · ψ r (for
fe = 1).

The slip is calculated as:
                                               s = 1 − speed                                            (37)
where the speed derivative of the machine is calculated using the following equation:
                                         d speed   xme − xmt
                                                 =                                                      (38)
                                            dt        Tj
where:

    • xmt is the mechanical torque in p.u.;
    • xme is the electrical torque in p.u.;
    • Tj is the acceleration time constant in s

The electrical torque is calculated using the stator flux and rotor current as:
                             ℜ(ψ s ) · ℑ(id ) − ℑ(ψ s ) · ℜ(id )
                     xme =                                                         p.u.                 (39)
                                       p0 · tm0 /100

If the signal xmdm is connected, the mechanical torque takes its value. If it is not connected,
the following equation is used:
                                                     tm1
                                                speed
                                xmt = xmt0 ·                                               (40)
                                               speed0
where xmt0 is the initial mechanical torque, speed0 is the initial speed and tm1 is the Mechanical
Torque Exponent input parameter.

### 6.2 Initialising of variables

If the load is capacitative, then the inductance is set to zero and the capacitance and resistance
are calculated as:
                                                      bs
                                              c=
                                                2 · π · Fnom
                                                                                                        (41)
                                                1
                                             r=
                                                gs
If the load is inductive, then the capacitance is set to zero and inductance and resistance are
calculated as:
                                                      1
                                             z=
                                                 gs + ȷ · bs
                                                      z.i                                               (42)
                                             l=
                                                 2 · π · Fnom
                                             r = z.r
The conductance and susceptance are calculated same as for the load flow calculation.

The speed and slip in p.u. are initialised as:
                                           speed = 1 − s0 /100
                                                                                                        (43)
                                                 s = s0 /100
<!-- p.15 -->

The electrical torque, the initial mechanical torque and the MDM-torque are initialised as:

                                     |u|2    s     (s0 /100)2 + scr /100)2
                             xme =     2  ·      ·
                                      u0 s0 /100       s2 + (scr/100)2
                                                                                              (44)
                             xmt = −xme
                          xmdm = xmt
<!-- p.16 -->

### 6.3 Inputs/Outputs/State Variables of the Dynamic Model

#### 6.3.1 Stability Model (RMS)

                           Table 6.1: Input Definition of the RMS-Model

                      Input Signal   Symbol      Description                Unit
                      xmdm                       MDM-Torque                 p.u.
                      fref           fref        Reference frequency        p.u.

                      Table 6.2: State Variables Definition of the RMS-Model

                    Parameter     Symbol      Description                    Unit
                    speed         n           Speed                          p.u.
                    psirr         ℜ(ψ r )     Rotor flux, real part          p.u.
                    psiri         ℑ(ψ r )     Rotor flux, imaginary part     p.u.

#### 6.3.2 EMT-Model

                           Table 6.3: Input Definition of the RMS-Model

                         Input Signal       Symbol   Description      Unit
                         xmdm                        MDM-Torque       p.u.

                      Table 6.4: State Variables Definition of the RMS-Model

                   Parameter      Symbol      Description                    Unit
                   speed          n           Speed                          p.u.
                   psir           ℜ(ψ s )     Stator flux, real part         p.u.
                   psii           ℑ(ψ s )     Stator flux, imaginary part    p.u.

                          Table 6.5: Output Definition of the EMT-Model

    Parameter    Symbol      Description                                                   Unit
    phiref       phiref      Refernce angle used for conversion to the rotating dq frame   rad
