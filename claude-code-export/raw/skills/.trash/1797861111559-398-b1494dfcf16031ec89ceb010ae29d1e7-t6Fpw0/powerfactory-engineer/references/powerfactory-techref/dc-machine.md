# PowerFactory 2025 Technical Reference: DC Machine (ElmDcm, ElmDcmbi)

Source: `TechRef_ElmDcm.pdf`, DIgSILENT PowerFactory 2025, 22 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 DC Machine (p.5)
  - 2.1 Load Flow Analysis (p.5)
    - 2.1.1 AC Load Flow (p.5)
    - 2.1.2 Calculation parameters (p.5)
  - 2.2 Short-Circuit Analysis (p.6)
    - 2.2.1 DC Short-Circuit (p.6)
  - 2.3 RMS-Simulation (p.10)
    - 2.3.1 Common initialisation of all models (RMS-Simulation) (p.10)
    - 2.3.2 Model description (p.11)
    - 2.3.3 Common calculation for all machine types (RMS-Simulation) (p.15)
    - 2.3.4 Signals (p.16)
    - 2.3.5 Calculation parameters (p.16)
  - 2.4 EMT-Simulation (p.18)
- 3 DC Machine with Two Terminals (p.19)
  - 3.0.1 AC Load Flow (p.19)
  - 3.1 Short Circuit Analysis (p.19)
  - 3.2 RMS-Simulation (p.19)
  - 3.3 EMT-Simulation (p.19)
- A References (p.20)

---
<!-- p.4 -->

## 1 General Description

Many classical industrial applications use DC machines due to their variable speed capability
and simplicity in control. To represent the DC machine behaviour a dedicated model Although
the DC machines are not as widely used as synchronous machines in power systems, their
modelling is also very important for the power system analysis.

The DC Machine element (ElmDcm) can be used to represent a direct-current generator or a
direct-current motor.This one-port element can be connected to dc terminals only. The ElmDcm
has been implemented in PowerFactory according to the references [1] and [2].

The default parameters of the machine type TypDcm are used from [1].The DC Machine element
is relevant for Load Flow and DC Short-Circuit calculation and RMS and EMT simulations.

The ElmDcm element supports five different models:

    • Separately Excited model;

    • Shunt-Connected model;
    • Series-Connected model;
    • Compound-Connected model with a shunt located ahead of the series field;

    • Compound-Connected model with a shunt located behind of the series field.

The equations and parameters of the DC Machine element are documented in the following
sections.

In addition, this document describes the models of the DC Machine with two terminals ElmDcbi.
<!-- p.5 -->

## 2 DC Machine

### 2.1 Load Flow Analysis

The DC machine is a direct-current element and therefore it is only being considered for AC
balanced and unbalanced Load Flow calculations. The equations for balanced and unbalanced
Load Flow are the same.

#### 2.1.1 AC Load Flow

The DC machine is represented as a constant active power model for the load flow analysis
irrelevant of the machine type. The power of the machine p is calculated using the Active Power
parameter pini and the Number of Parallel Machines ngnum as described in Equation (1):

                                       P = pini · ngnum                                     (1)
                                          P = UDC · IDC                                     (2)

The loading (in %) is calculated according to Equation (3).

                                                 |pini|
                                    loading =       pgn     · 100                           (3)
                                                ef f ic/100

#### 2.1.2 Calculation parameters

The calculation parameters used in the Load Flow model are presented in Table 2.1.

                        Table 2.1: Calculation parameters (AC Load Flow)

    Name       Symbol        Unit   Description
    p                        W      Active power
    pgn                      kW     Rated mechanical power
    loading                  %      Loading of the element
<!-- p.6 -->

### 2.2 Short-Circuit Analysis

The short-circuit analysis on the DC elements in general has been the scope of interest for the
many power engineering branches. Since the DC elements can be both sources and loads it
might be useful to know how the DC or even the AC network behaves in such fault conditions.
All DC machines can be both generators and motors, which means they might have different
impact on the connected network and different contribution to the total fault current. This Section
details the DC short-circuit analysis for the DC machine element.

#### 2.2.1 DC Short-Circuit

For fault conditions, as in the case of a short-circuit, the DC machine shall contribute with the DC
components of its current and voltage to the connected network and to the fault location. The
DC short-circuit can be defined according to the IEC 61660 and the ANSI/IEEE 946 standards.
Each standard is treated separately with respect to the DC Short-Circuit contribution of the DC
machine element.

IEC 61660 According to IEC 61660 only DC motors with separate or independent excitation
are considered for DC short-circuit analysis.

The quasi steady-state short-circuit current of the motor, IkM is given as in equation (4) and is
valid when the motor speed n = nn = const.
                                        LF     UrM − RM · IrM
                                IkM =       ·(                )                                    (4)
                                        LOF        RM Br
Otherwise, when the speed is decreasing, which is the most probable case, n → 0 then the
quasi steady-state short-circuit current is IkM = 0.

The peak short-circuit current ipM is as in equation (5).

                                                UrM − RM · IrM
                                 ipM = XκM ·                                                       (5)
                                                    RM Br

The calculation parameters used in the presented equations are explained in the provided table
2.2.

                         Table 2.2: Calculation parameters (IEC 61660)

      Name       Unit      Description
      RM         Ω         resistance of the armature circuit including the brushes
      LM         H         inductance of the armature circuit including the brushes
      LF         H         equivalent saturated inductance of the field circuit at short circuit
      LOF        H         equivalent unsaturated inductance of the field circuit at no load
      RM Br      Ω         total resistance of the motor branch up to the fault location
      LM Br      H         total inductance of the motor branch up to the fault location
      UrM        V         rated voltage of motor
      IrM        A         rated current of motor
      nn         1/s       nominal speed of motor
      n0         1/s       no-load speed of motor
      κM                   factor for the peak short-circuit current
      J          kgm2      moment of inertia of the whole rotating part
      Mr         Nm        rated torque of the motor
<!-- p.7 -->

The DC motor time constants (in seconds) relevant to the short-circuit are calculated as follows:

a) time constant of the armature circuit up to the short-circuit location, τM (6):
                                                     LM Br
                                              τM =                                            (6)
                                                     RM Br
b) mechanical time constant, τmec (7):
                                            2 · π · n0 · J · RM Br · IrM
                                   τmec =                                                     (7)
                                                      Mr · UrM
c) field circuit time constant, τF (8):
                                                         LF
                                                τF =                                          (8)
                                                         RF
d) time to peak, tpM (9):

                                             tpM = k1M · τM                                   (9)

e) rise-time constant, τ1M (10), for decreasing or nominal speed with τmec ≥ 10 · τF :

                                            τ1M = k2M · τM                                  (10)

or for decreasing speed with τmec < 10 · τF :

                                            τ1M = k3M · τM                                  (11)

f) decay-time constant, τF (12), for decreasing or nominal speed with τmec ≥ 10 · τF :

                                              τ2M = k · τM                                  (12)

or for decreasing speed with τmec < 10 · τF :

                                            τ2M = k4M · τM                                  (13)

The value of κM or k-factors can be found in the corresponding standard figures (refer to the
Figures 17. - 21., IEC 61660:1997).

ANSI/IEEE 946 The ANSI/IEEE 946:1992 does not provide any calculation details on the DC
short-circuit calculation for DC machines, but instead suggests some estimated values for the
fault current. However, the standard provides a reference which is related to the General Elec-
tric’s guidance ”Industrial Power Systems Data Book”, 1956, where the short-circuit character-
istic of DC motors and generators is being specified. The equations below are extracted from
this book and apply for the ANSI/IEEE 946 calculations of the DC machine element during DC
Short Circuit Analysis.

A complete expression for the short-circuit current ia if it occurs on the machine terminals is
provided by equation (14). The current is time dependent.
                               e0                        e0  e0
                        ia =       · (1 − exp−σa ·t ) − ( ′ − ) · (1 − exp−σf ·t )          (14)
                               rd′                       rd  rd

The peak short-circuit current is given in equation (15).
                                                         e0
                                                 i′a =                                      (15)
                                                         rd′
<!-- p.8 -->

And (15) can be rewritten and expressed in terms of amperes as in equation (16).
                                                          e0
                                             i′a = Ia ·                                   (16)
                                                          rd′

The steady state-current Ik is calculated by means of the usual calculation approach for the
machine current as in equation (17).
                                                 Vn − EM F
                                          Ik =                                            (17)
                                                     Ra

The initial rate of rise of the short-circuit current is given by equation (18).

                                                 dia       e0
                                        RR =         = V1 · ′                             (18)
                                                 dt        La

The calculation parameters used in the equations above are explained in the Table2.3.

                         Table 2.3: Calculation parameters (ANSI/IEEE 946)

    Name          Unit       Description
    ia            p.u.       short-circuit current of the DC machine in the time domain
    i′a           p.u.       peak short-circuit current of the DC machine
    Ia            A          rated DC machine current
    Ia′           A          peak short-circuit current of the DC machine
    e0            p.u.       internal emf prior the fault conditions
    V1            V          rated DC machine voltage
    Vn            V          rated DC network voltage
    EM F          V          back electromotive force of the machine
    rd            p.u.       steady-state effective resistance of the machine
    rd′           p.u.       transient effective resistance of the machine
    L′a           H          machine armature circuit unsaturated inductance
    Ra            Ω          machine armature resistance
    Rf            Ω          machine field resistance
    Lf f          H          machine saturated field self-inductance
    RR            A/s        rate of rise of the short-circuit current
    σa            1/s        armature circuit decrement factor
    σf            1/s        field circuit decrement factor
    TM            s          machine time constant
    N1            rpm        machine nominal speed
    P             rpm        machine pole number
    Cx                       inductance factor

The decrement factor σa is calculated according to equation (19).

                                                 rd′ · 2 · π · f
                                          σa =                                            (19)
                                                       Cx

The decrement factor σf is calculated using the machine field resistance and inductance as in
equation (20).
                                                      Rf
                                              σf =                                        (20)
                                                      Lf f
<!-- p.9 -->

The machine time constant TM is calculated using the machine field resistance and inductance
as in equation (21).

                                                    L′a
                                            TM =                                          (21)
                                                    Ra

The value of L′a is calculated by equation (22).

                                               19.1 · Cx · V1
                                       L′a =                                              (22)
                                                P · N1 · Ia

Note: If the fault occurred on a distant terminal then the branch resistance and inductance up
to the fault location must be added to the machine resistance and inductance, respectively.
<!-- p.10 -->

### 2.3 RMS-Simulation

The equations for balanced and unbalanced RMS simulation are the same and are described
in the following sections.

Depending on the connection type between stator and rotor, the ElmDcm element supports five
different models:

    • Separately Excited model;
    • Shunt-Connected model;
    • Series-Connected model;
    • Compound-Connected model with a shunt located ahead of the series field;
    • Compound-Connected model with a shunt located behind of the series field.

#### 2.3.1 Common initialisation of all models (RMS-Simulation)

In this subsection the parameters are shown that have/use the same definition/initialisation for
all RMS models.

The nominal angular velocity ωn and the angular velocity ω are initialised as:
                                    speednom
                        ωn = 2 · π ·                                rad/s                  (23)
                                        60
                         ω = ωn · speed                             rad/s                  (24)

where:

    • speednom is nominal speed in rpm;
    • speed is speed in p.u..

The rated mechanical torque of the element xmtr is calculated using the rated mechanical
power pgn and the nominal angular velocity wn :
                                                   pgn
                                          xmtr =                                           (25)
                                                   ωn

Some parameters of the DC Machine element are differently initialised depending if it is oper-
ated as a generator or as a motor.

If the DC Machine operates as a generator, the mechanical torque xmt, turbine power pt and
external MDM xmdm are initialised as follows:
                                          D·ω
                           xmt = xme +                               p.u.                  (26)
                                          xmtr
                             pt = xmt · speed                        p.u.                  (27)
                        xmdm = 0                                     p.u.                  (28)

where:

    • xme is electrical torque in p.u.;
<!-- p.11 -->

    • D is friction coefficient in Nms;
    • w is angular velocity in rad/s;
    • xmtr is rated mechanical torque in Nm.

If the DC Machine operates as a motor, the mechanical torque xmt, turbine power pt, propor-
tional factor for internal MDM mdmlp (if motor is connected and speed > 0) and external MDM
xmdm are initialised as follows:
                                                      D·ω
                           xmt = −xme −                                            p.u.     (29)
                                                      xmtr
                               pt = 0                                              p.u.     (30)
                                           xmt
                       mdmlp =                                                     p.u.     (31)
                                         ω mdmex

                                    
                                     xmt           if external M DM is connected
                    xmdm =                                                                  (32)
                                          0         if external M DM is not connected
                                    

where:

    • xme is electrical torque in p.u.;
    • D is friction coefficient in Nms;
    • ω is angular velocity in rad/s;
    • xmtr is rated mechanical torque in Nm;
    • mdmex is exponent for internal MDM.

#### 2.3.2 Model description

In this Section the equations describing the specific model types are presented.

Separately Excited DC Machine model (RMS-Simulation)
  The equivalent circuit of the Separately Excited model is depicted in Figure 2.1. The field and
armature windings of the Separately Excited DC Machine are excited from separate sources.

                          If            Rf+Rfadd             Ra   Laa     Ia=Idc

                               Uf             Lff        Ea                 Ua=Udc

                     Figure 2.1: DIgSILENT Separately Excited DC Machine

The separately excited machine uses the parameters Initial Field Voltage U f init and Initial
Speed speedinit that are defined on the RMS/EMT tab of the element window. Depending if the
separately excited machine is connected or disconnected, there are two ways of initialising:
<!-- p.12 -->

    • If the machine is disconnected, U f init is used for initialisation of the field current If and
      of the Field Winding Voltage Uf input signal:

                                 Uf = Uf init · 1000                          V                 (33)
                                      Uf
                                 If =                                         A                 (34)
                                      Rf
                             speed = 0                                      p.u.                (35)

    • If the machine is connected, speedinit is used for initialisation of the speed and then the
      field current If is calculated from the induced voltage:

                            speed = speedinit                               p.u.                (36)
                                    Udc − Idc · Ra
                               If =                                           A                 (37)
                                       Laf · ω
                                 Uf = Rf · If                                 V                 (38)

The electrical torque xme and the induced voltage Ea are calculated as follows:

                      xme = −Laf · If · Ia /xmtr                            p.u.                (39)
                        Ea = Laf · If ω                                       V                 (40)

The differential equations of the Separately Excited DC Machine model are:

                                                 dIa
                     Udc = Ea + Ra · Ia + Laa ·                                V                (41)
                                                  dt
                                                    dIf
                      Uf = (Rf + Rf add ) · If + Lf                            V                (42)
                                                     dt

The resistance of the field winding can be adjusted by modifying the Rf add signal. This enables
the adjustment of the field current and flux of the machine.

Model of a Shunt-Connected DC Machine (RMS-Simulation)
 The connection of the field and armature windings in the case of the shunt-connected dc
machine is shown in Figure 2.1.

                                Ra     Laa      Ia           Idc

                                                If     Rf+Rfadd
                            Ea                                     Uf=Udc
                                                       Lff

                     Figure 2.2: DIgSILENT Shunt-Connected DC Machine

The field current If and armature current Ia are initialised as follows:

                                     Udc
                            If =                                        A                       (43)
                                     Rf
                            Ia = Idc − If                               A                       (44)
<!-- p.13 -->

The machine speed is initialised to:
                                     Ua − Ia · Ra
                         speed =                                             p.u               (45)
                                     Laf · If · wn

The electrical torque xme and the induced voltage Ea are calculated as follows:

                      xme = −Laf · If · Ia /xmtr                              p.u.             (46)
                         Ea = Laf · If · ω                                         V           (47)

The differential equations of the Shunt-Connected DC Machine model are:

                                                     dIa
                    Udc = Ea + Ra · Ia + Laa ·                                         V       (48)
                                                      dt
                                                           dIf
                    Udc = (Rf + Rf add ) · If + Lf f ·                                 V       (49)
                                                            dt

Model of a Series-Connected DC Machine (RMS-Simulation)
  In the case of the series-connected DC machine the field winding is connected in series with
the armature winding (Figure 2.3) which makes the field current to be equal with the armature
current.                   Series Connection

                                Ra     Laa     Rf+Rfadd Lff      Ia=If=Idc

                            Ea                Ua                   Udc

                    Figure 2.3: DIgSILENT Series-Connected DC Machine

The machine speed is initialised to:

                                 Udc − Idc · (Ra + Rf )
                     speed =                                                   p.u             (50)
                                     Laf · If · wn

The electrical torque xme and the induced voltage Ea are calculated as follows:

                      xme = −Laf · If · Ia /xmtr                              p.u.             (51)
                         Ea = Laf · If · ω                                         V           (52)

The differential equations of the Series-Connected DC Machine model are:

                                                                      dIdc
            Udc = Ea + Idc · (Ra + Rf + Rf add ) + (Laa + Laf ) ·                          V   (53)
                                                                       dt
              If = Idc                                                                     A   (54)

Model of a Compound Connected DC Machine where Shunt is ahead of Series Field
(RMS-Simulation)
  The compound dc machine is equipped with both shunt and series field winding. The model
used in PowerFactory is the so called cumulative connection and it is illustrated in Figure 2.4.
<!-- p.14 -->

                          Ra         Laa         Rs    Lss       Ia=Is              Idc

                                                              If         Rf+Rfadd
                         Ea                Ua                                           Uf=Udc
                                                                         Lff

                     Compound – Shunt behind series field
 Figure 2.4: DIgSILENT Compound Connected DC Machine with Shunt ahead of Series Field

The field current If and armature current Ia are initialised as follows:

                                     Udc
                              If =                                                  A                    (55)
                                     Rf
                              Ia = Idc − If                                         A                    (56)
                                                                                                         (57)

The machine speed is initialised to:

                                  Udc − Ia · (Ra + Rs )
                    speed =                                                                p.u           (58)
                                (Laf · If + Las · Is ) · wn

The electrical torque xme and the induced voltage Ea are calculated as follows:

                 xme = − (Laf · Ia · If + Las · Ia · Is ) /xmtr                               p.u.       (59)
                  Ea = (Laf · If + Las · Is ) · ω                                                V       (60)

The differential equations of the compound-connected dc machine model where the shunt is
located ahead of the series field are:
                                                         dIa           dIf
            Udc = Ea + (Ra + Rs ) · Ia + (Laa + Lss ) ·       + Lf s ·                               V   (61)
                                                          dt            dt
                                               dIf          dIa
            Udc = (Rf + Rf add ) · If + Lf f ·     + Lf s ·                                          V   (62)
                                                dt           dt

Model of a Compound Connected DC Machine where Shunt is behind of series field
(RMS-Simulation)
   The model of the compound-connected dc machine where the shunt is located behind of the
series field is illustrated in Figure 2.5. For this model also the so called cumulative connection
is being used.

                           Ra        Laa     Ia               Rs          Lss       Is=Idc

                                                If    Rf+Rfadd
                         Ea          Ua=Uf                                              Udc
                                                      Lff

Figure 2.5: DIgSILENT Compound Connected DC Machine with Shunt behind of Series Field
<!-- p.15 -->

The field current If and armature current Ia are initialised as follows:

                                   Udc − Rs · Idc
                            If =                                            A                       (63)
                                        Rf
                            Ia = Idc − If                                   A                       (64)

The machine speed is initialised to:
                                Udc − Ia · Ra − Idc · Rs
                      speed =                                                   p.u                 (65)
                                (Laf · If + Las · Is ) · ωn

The electrical torque xme and the induced voltage Ea are calculated as follows:

                  xme = − (Laf · Ia · If + Las · Ia · Is ) /xmtr                   p.u.             (66)
                    Ea = (Laf · If + Las · Is ) · ω                                     V           (67)

The differential equations of the compound-connected dc machine model where the shunt is
located behind of the series field are:
                                dIa                      dIdc          dIf
    Udc = Ea + Ra · Ia + Laa ·        + Rs · Idc + Lss ·      + Lf s ·                          V   (68)
                                 dt                       dt            dt
                                       dIf          dIs                     dIdc          dIf
    Udc = (Rf + Rf add ) · If + Lf f ·     + Lf s ·      + Rs · Idc + Lss ·      + Lf s ·       V   (69)
                                        dt          dt                       dt            dt

#### 2.3.3 Common calculation for all machine types (RMS-Simulation)

The mechanical torque and the speed derivative are calculated differently dependent if the dc
machine is used as a generator or as a motor. These calculations are same for all dc machine
types and therefore are presented in the following subsection.

The electrical torque has been set negative in the equations in order that we have consistency
with the asynchronous machine. Therefore we have negative electrical torque for motors (Ia
is positive for motors) and positive for generators (Ia is negative for generators). An additional
calculation parameter has been added xmem = −xme in order to be able to plot a positive
electrical torque when working with motors.

DC Machine as a Generator (RMS-Simulation)
  If the speed of the generator is higher than a certain threshold (speed > 0.001), the mechanical
torque xmt is calculated using the turbine power pt and speed speed as follows:
                                        pt
                             xmt =                                      p.u.                        (70)
                                      speed

If the speed of the generator is speed ≤ 0.001 the speed derivative is set to 0, else it is calculated
according to the following equation:

                     dspeed   −xme + xmt − D · w/xmtr
                            =                                                    p.u.               (71)
                       dt           ωn · J/xmtr

DC Machine as a Motor (RMS-Simulation)
 The mechanical torque xmt for the motor is calculated depending if the external signal MDM
<!-- p.16 -->

torque xmdm is connected or not. If the external MDM is not connected, the internal MDM is
being used:

                     
                               xmdm            if external M DM is connected
             xmt =                                                                           (72)
                         mdmlp · speedmdmex     if external M DM is not connected
                     

If the speed of the motor is speed ≤ 0.001 the speed derivative is set to 0, else it is calculated
according to the following equation:

                   dspeed   −xme − xmt − D · w/xmtr
                          =                                                p.u.              (73)
                     dt           ωn · J/xmtr

#### 2.3.4 Signals

The signals used in the RMS model are presented in Table 2.4.

                                Table 2.4: Signals (RMS-Simulation)

    Name      Symbol        Unit    Type      Description
    speed                   p.u.    STATE     Machine speed
    If        If            A       STATE     Field current
    pt                      p.u.    IN        Turbine power
    xmdm                    p.u.    IN        MDM torque
    Uf        Uf            kV      IN        Field winding voltage
    Rf add    Rf add        Ω       IN        Additional resistance for adjusting the field winding
                                              resistance
    xspeed                  p.u.    OUT       Machine speed
    Xme                     Nm      OUT       Electrical torque
    Xmt                     Nm      OUT       Mechanical torque

#### 2.3.5 Calculation parameters

The calculation parameters used in the RMS model are presented in Table 2.5.
<!-- p.17 -->

                         Table 2.5: Calculation parameters (RMS-Simulation)

    Name          Symbol       Unit    Description
    Ia            Ia           A       Armature current
    Is            Is           A       Series field current (only compound-connected ma-
                                       chines)
    Ea            Ea           V       Induced voltage
    speednoms                  rad/s   Nominal speed
    U f init      Uf init      V       Initial field voltage (used for initialisation of Uf )
    speedinit                  p.u.    Initial speed (used for initialisation of speed)
    xmt                        p.u.    Mechanical torque
    xme                        p.u.    Electrical torque
    xmem                       p.u.    Electrical torque (Motor)
    mdmlp                      p.u.    Internal MDM proportional factor
    mdmex                              Internal MDM exponent
    pgn                        kW      Rated mechanical power
    J                          kgm2    Inertia
    D                          Nms     Friction coefficient
    Ra            Ra           Ω       Armature winding resistance
    Rf            Rf           Ω       Field winding resistance
    Rs            Rs           Ω       Series field winding resistance (only compound-
                                       connected machines)
    Laa           Laa          H       Armature winding self-inductance
    Lf f          Lf f         H       Field winding self-inductance
    Lss           Lss          H       Series field winding self-inductance (only compound-
                                       connected machines)
    Laf           Laf          H       Mutual field-armature inductance
    Las           Las          H       Mutual series field-armature inductance
    Lf s          Lf s         H       Mutual series-shunt field windings inductance
<!-- p.18 -->

### 2.4 EMT-Simulation

The model equations for the EMT-Simulation are same with the equations used for the RMS-
Simulation. Please refer to Section 2.3 of this document.
<!-- p.19 -->

## 3 DC Machine with Two Terminals

The DC machine with two terminals is a direct-current element and therefore it is only being con-
sidered for AC balanced and unbalanced Load Flow calculations. The equations for balanced
and unbalanced Load Flow are the same.

### 3.0.1 AC Load Flow

The models described in Section 2.1.1 are also valid for the two terminals model. The only
difference is the calculation of the dc voltage, which is considered as follows:

                                      UDC = UT (+) − UT (−)                                 (74)

### 3.1 Short Circuit Analysis

The battery with two terminals is ignored for the short circuit calculation.

### 3.2 RMS-Simulation

The models described in Section 2.3 are also valid for the two terminals model.

### 3.3 EMT-Simulation

The models described in Section 2.4 are also valid for the two terminals model.
<!-- p.20 -->

## A References

[1] P. Krause. Analysis of Electric Machinery. McGraw-Hill, 1987.
[2] F. Milano. Power System Modelling and Scripting. Springer, 2010.
