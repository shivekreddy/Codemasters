# PowerFactory 2025 Technical Reference: PV Panel (ElmPvpanel, TypPvpanel)

Source: `TechRef_PV_Panel.pdf`, DIgSILENT PowerFactory 2025, 19 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 Solar Panel Structure (p.4)
  - 1.2 Steady State Behaviour (p.4)
  - 1.3 Influence of Irradiation and Cell Temperature (p.5)
  - 1.4 Basic Data (p.6)
- 2 Calculation / Specification of Irradiation on Panel Surface (p.6)
  - 2.1 Specify indirectly choosing 'Solar Calculation' (p.7)
  - 2.2 Specify directly choosing 'Irradiation on PV panel' (p.7)
- 3 Load Flow Analysis (p.8)
  - 3.1 Equivalent Circuit Model (p.8)
  - 3.2 Model Equations (p.8)
  - 3.3 Parameter Calculation (p.9)
    - 3.3.1 Given data and preliminary calculations (p.9)
    - 3.3.2 Parameter Calculation for Standard Test Conditions (p.10)
    - 3.3.3 Translation of Parameters to Other Operating Conditions (p.12)
  - 3.4 Input parameters, signals and state variables (p.13)
- 4 RMS and EMT Simulation (p.14)
  - 4.1 RMS Simulation (p.14)
  - 4.2 EMT Simulation (p.14)
    - 4.2.1 Equivalent Circuit Model for EMT Simulation (p.14)
    - 4.2.2 Constant Capacitor Model (p.14)
    - 4.2.3 Voltage and Current Dependent Capacitor Model (p.14)
    - 4.2.4 Inputs/Outputs/State Variables in EMT Simulation (p.16)
- 5 References (p.17)

---
<!-- p.4 -->

## 1 General Description

The Solar Panel element ElmPvpanel is a two-pole DC model which is designed to reproduce
the steady state and dynamic behaviour of a PV module. Based on type parameters specified
in the TypPvpanel an equivalent circuit model is derived that reproduces the non linear current-
voltage characteristic of the solar cells. Based on a solar calculation the actual irradiation on
the PV panel surface and cell temperature are obtained, which are used to adapt the model
parameters to the actual operating conditions.

### 1.1 Solar Panel Structure

Solar panels are typically composed of multiple solar cells in series as well as integrated bypass
diodes which are connected in parallel to groups of solar cells as can be seen in figure 1.1.

         -                                                                               +

Figure 1.1: Solar panel composed of multiple solar cells in series with integrated bypass diodes

### 1.2 Steady State Behaviour

The steady state behaviour of a solar panel at given irradiation and temperature is described
by a non linear current-voltage characteristic I(U ) as shown in figure 1.2. For positive voltages
the characteristic is defined by the solar cell behaviour. For negative voltages the characteristic
is influenced by the bypass diodes as shown in the figure. The point where the output power
reaches its maximum called Maximum Power Point (MPP) and is marked in the curve.
<!-- p.5 -->

                                                                  with bypass diode
                                                                  no bypass diode
                         ISC
                        IMPP
              Current

                                                                 UMPP       UOC
                                                    Voltage

                   Figure 1.2: Non linear current-voltage characteristic of a solar cell

### 1.3 Influence of Irradiation and Cell Temperature

The current-voltage characteristic depends on both the actual irradiation Eg,pv on the PV panel
surface and the cell temperature TC of the semiconducting material. Both influences are shown
in figure 1.3.

                                                                                      TC

                                             Egpv
 current

                                                       current

                               voltage                                      voltage

               Figure 1.3: Influence of Eg,pv and TC on current-voltage characteristic

With increasing Irradiation the short circuit current of the panel increases, while the open circuit
voltage only slightly increases.

With increasing cell temperature the open circuit voltage is reduced significantly (UOC -temperature
coefficient cTU < 0) while the short circuit current slightly increases (ISC -temperature coefficient
cTI > 0).
<!-- p.6 -->

### 1.4 Basic Data

The parameters of the PV panel type (TypPvpanel) are shown in Table 1.1.

                         Table 1.1: Input parameters in Type (TypPvpanel)

    Parameter    Unit      Default       Description                         Range       Symbol
    Ppk          W            500        Rated Power of the Panel                        Ppk,panel
    Umpp         V             80        Rated Voltage at MPP                            UMPP,panel
    Impp         A               6       Rated Current at MPP                            IMPP,panel
    Uoc          V             90        Open Circuit Voltage                            UOC,panel
    Isc          A               7       Short-Circuit Current                           ISC,panel
    material                     0       Material
    iusetval                     1       Use default values
    cT           %/◦ C        -0.4       Temperature coefficient (P )     −100 . . . 0   cTP
    cTUoc        %/◦ C        -0.4       Temperature coefficient (UOC )   −100 . . . 0   cTU
    cTIsc        %/◦ C        -0.4       Temperature coefficient (ISC )    0 . . . 100   cTI
                 ◦
    noct           C           45        Nominal Operating Cell Temper-                  TNOCT
                                         ature

The parameters on the Basic Data page of the PV panel element (ElmPvpanel) are shown in
Table 1.2.
                  Table 1.2: Input parameters in Basic Data Page (ElmPvpanel)

         Parameter       Unit       Default Value             Description           Symbol
                                               General Tab
         typ id                                        Type
         mode pgi          2 (Radiation on PV panel) Model
         npnum             1                           Parallel panels              NP
         nsnum             1                           Panels in series             NS
                  System Configuration Tab (only needed if mode pgi == 1)
         cGPSLat     deg                               Latitude                     ϕ
         cGPSLon     deg                               Longitude                    λ
         timezone          UTC+01:00                   Local Time Zone              λR
         mount             0 (Fixed/stationary)        Mounting System
         orient      deg   0                           Orientation Angle            α
         tilt        deg   30                          Tilt Angle                   β

The orientation angle in the dialogue translates to cardinal directions as follows:

     • In the northern hemisphere: 0° ~south, 90° ~west, -90° ~east
     • In the southern hemisphere: 0° ~north, 90° ~west, -90° ~east

## 2 Calculation / Specification of Irradiation on Panel Surface

For calculation of the I(U ) characteristic and the electrical model parameters, the global irradi-
ation Eg,pv on the PV panel surface is required.

The user can specify the irradiation by choosing one of two different options for the Model-
parameter on the Basic Data page:
<!-- p.7 -->

     1. Solar calculation (indirect specification of Eg,pv )

     2. Irradiation on PV panel (direct specification of Eg,pv )

In the former case the Eg,pv is calculated based on irradiation on the horizontal plane and the
panels location, orientation and tilt assuming a perfectly spherical globe. In the latter case Eg,pv
is specified directly. The different irradiation components are listed in Table 2.1.

                                    Table 2.1: Irradiation components

    Parameter      Act. Value       Description                          Comment
    -              Egh a1           Global, on horizontal plane          only for solar calculation
    -              Ebh a1           Direct (beam), on horizontal plane   only for solar calculation
    -              Edh a1           Diffuse, on horizontal plane         only for solar calculation
    Egpv2          Egpv a           Global, on PV panel surface
    -              Ebpv a           Direct (beam), on PV panel surface   only for solar calculation
    -              Edpv a           Diffuse, on PV panel surface         only for solar calculation
    -              Erpv a           Reflected, on PV panel surface       only for solar calculation
1
    If Solar calculation is selected, two out of three components need to be specified
2
    Input parameter / input signal signal if Irradiation on PV panel is selected as input

### 2.1 Specify indirectly choosing 'Solar Calculation'

On the Load Flow page the user can specify different irradiation components depending on the
available data, e.g. global horizontal and global direct irradiation. Eg,pv is calculated based on
the panel location, orientation angle and tilt angle, which are specified in the System Configura-
tion subpage of the Basic Data page.

A detailed description of the solar calculation is found in the Technical Reference of the PV
System.

Note: If irradiation data from measurement or external sources is used, special attention is rec-
     ommended when defining the parameters on the System Configuration subpage of the
     Basic Data page. The irradiation data needs to be consistent with selected coordinates
     and time zone. Significant deviations might occur if the data is shifted in time.

Note: The solar calculator assumes a perfectly spherical globe without taking into account ter-
     rain! If irradiation data measured at an elevated position is used as input, unrealistically
     high values of Eg,pv might occur in the morning and/or in the evening, especially for high
     tilt angles.

### 2.2 Specify directly choosing 'Irradiation on PV panel'

Irradiation on the PV panel surface can be specified directly. This input mode does not require
specification of location and time zone and avoids assuming a perfectly spherical globe. It is
recommended if:

      • the data on the Panel surface is known, e.g. from measurement or external calculations
<!-- p.8 -->

    • the panels are mounted with a high tilt angle,

    • terrain and/or shading significantly influence the irradiation on the panel surface or
    • time domain simulations (RMS, EMT) with variable irradiation are performed.

## 3 Load Flow Analysis

### 3.1 Equivalent Circuit Model

A common approach to model this behaviour is to use a circuit model, that represents the
physical effects inside the solar cells. Those models are usually composed of an irradiation
dependent current source, one or more diodes to represent the semiconducting cell material as
well as resistors to model the current and voltage dependent losses inside the semiconductor
and the wiring.

In PowerFactory the common single diode five-parameter-model was implemented due to its
combination of good accuracy and convenient parameterisation. It is complemented with an
optional bypass model including a diode and a small resistor. The resulting equivalent circuit
model is shown in figure 3.1.

          Five Parameter Model                                   Bypass Model

                                                       𝑅s                           𝐼

                           𝐼D                                     𝐼BP

         𝐼pv                          𝑈D         𝑅p                                      𝑈

      Figure 3.1: Five parameter model of photovoltaic panel with optional bypass model

### 3.2 Model Equations

The PV panel current I is calculated as

                                I = IPV − ID − IRp + IBP
                                                      
                                                 UD       UD
                                  = IPV − I0 · e UT − 1 −    + IBP                             (1)
                                                          RP

with the diode voltage
                                     UD = U + RS · (I − IBP ).                                 (2)
<!-- p.9 -->

If the bypass is not considered (useBP = 0) the bypass current is set to IBP = 0. If the bypass
diode is considered, the user can choose between a linearised bypass model (equ. 3)
                          ( U −U
                                 f,BP
                           − Ron,BP      if U < −Uf,BP (bypass conducts)
                   IBP =                                                                     (3)
                           −U · Goff,BP  else (bypass diode blocks)

or an exponential diode function (equ. 4)
                                                  −(U +Ron,BP ·IBP )   
                                    IBP = I0,BP · e     UT,BP
                                                                      −1                        (4)

where the parameters I0,BP and UT,BP are calculated based on Uf,BP .

The five model parameters are

    • Photovoltaic source current IPV ,
    • Diode saturation current I0 ,
    • Diode ideality factor A in UT = k·A·Tq ·NC with cell temperature T in K, Boltzmann constant
      k , number NC of serial cells per panel and elementary charge q,
    • Series resistor RS and
    • Parallel resistor RP

complemented by the optional bypass parameters

    • Forward voltage UF,BP ,
    • On-resistance Ron,BP and
    • Off-conductance Goff,BP of the bypass.

### 3.3 Parameter Calculation

#### 3.3.1 Given data and preliminary calculations

Manufacturers usually provide points on the I(U) characteristic for standard test conditions (STC,
1000 W/m2 irradiation on the panel surface and 25 ◦ C cell temperature):

    • Open circuit voltage UOC,panel
    • Short circuit voltage ISC,panel
    • Voltage at maximum power point UMPP,panel
    • Current at maximum power point IMPP,panel

These parameters, as well temperature coefficients, cell material and normal operating condi-
tions, are defined in the PV panel type (TypPvpanel).

In addition to these parameters, the number NC,panel of cells in series per panel is required.
Since this information is not always provided in manufacturers data sheets, it is estimated based
on the ratio UOC,panel /UOC,cell . The open circuit voltage per cell depends on the material and is
assumed acc. to table 3.1.
<!-- p.10 -->

Table 3.1: Assumed open circuit voltage ranges of a single solar cell depending on the cell
material

                              Material                    UOC,cell in V
                              Mono-crystalline silicon    0.55 . . . 0.68
                              Poly-crystalline silicon    0.50 . . . 0.65
                              Amorphous silicon           0.70 . . . 1.10
                              Copper-indium-selenide      0.50 . . . 0.70
                              Cadmium telluride           0.80 . . . 1.00
                              Other                       0.55 . . . 0.68

The user can define the model to have multiple panels in series and/or in parallel. One overall
circuit model according to figure 3.1 is created to represent all NS serial and NP parallel panels.
To do so, the panel type data is translated to higher numbers of panels as follows:

                                        UOC = NS · UOC,panel                                    (5)
                                      UMPP = NS · UMPP,panel                                    (6)
                                         NC = NS · NC,panel                                     (7)
                                         ISC = NP · ISC,panel                                   (8)
                                       IMPP = NP · IMPP,panel                                   (9)

#### 3.3.2 Parameter Calculation for Standard Test Conditions

The five model parameters are calculated iteratively, using the algorithms acc. to [3].

In the first step RP is neglected. The remaining parameters are estimated as follows, with
the starting value of the diode ideality factor A = 1:

                                  k · A · T · NC
                            UT =                                                              (10)
                                         q
                                                                
                                   UOC        UT           UT        UMPP
                             RS =        +          ln             −                          (11)
                                  IMPP      IMPP         UT UMPP     IMPP
                                         ISC
                              I0 = UOC       RS ISC                                           (12)
                                  e UT
                                         − e UT
                                                 
                                        UOC
                            IPV = I0 e   UT
                                              −1                                              (13)

The MPP voltage UMPP,c , which would result from these parameters, is calculated as
                                                      
                                       IPV + I0 − IMPP
                   UMPP,c = UT ln                          − (RS IMPP )                       (14)
                                               I0

and compared to the actual value UMPP from the data sheet. If UMPP,c < UMPP , then in the next
iteration A is increased. If UMPP,c > UMPP then A is decreased. The procedure is shown as
flow chart in figure 3.2
<!-- p.11 -->

                         Start

                                                             𝑈MPP,𝑐 < 𝑈MPP?
                                               YES                                             NO
                      𝐴=1
                    𝑡𝑜𝑙 = 0,1
                                             𝐴 = 𝐴 − 0,01                            𝐴 = 𝐴 + 0,01
              𝑖 = 0, 𝑛iter = 10000

                                                                 Calculate
              Calculate 𝑈T , 𝑅S , 𝐼0 , 𝐼PV                  𝑈T , 𝐼0 , 𝐼PV , 𝑈MPP,𝑐

                                                       𝑒𝑟𝑟 = 𝑈MPP,𝑐 − 𝑈MPP
                                                             𝑖=𝑖+1
                 Calculate 𝑈MPP,𝑐
                                                               𝑒𝑟𝑟 > 𝑡𝑜𝑙 ?
                                                                𝑖 < 𝑛iter ?              YES
                                                                NO

                                                        Calculate 𝑈T and 𝑅S

                                                                     End

Figure 3.2: First step of parameter determination for A and RS acc. to [3]; calculation of param-
eters acc. to equations (10) to (14)

In the second step of the parameter determination method RP is calculated in a way to better
fit the MPP provided by the manufacturers data sheet which is defined in the PV panel type
(TypPvpanel). The maximum output power can be related to the circuit parameters as
                                                                               
                                             UMPP +RS IMPP       UMPP + RS IMPP
     Pmax = UMPP · IMPP = UMPP · IPV − I0 e       UT
                                                           −1 −                     .  (15)
                                                                         RP

Based on equation (15) the starting point for the parallel resistance is calculated as

                                         UMPP (UMPP + RS IMPP )
                  RP =                        
                                                 UMPP +RS IMPP
                                                                              .                    (16)
                            UMPP IPV − UMPP I0 e      UT
                                                               − 1 − UMPP IMPP

I0 and IPV are recalculated, now considering RP :
                                                   
                                                 RS
                                       ISC 1 + R  P
                                                      − UROCP
                                  I0 =      UOC     RS ISC                                          (17)
                                          e  UT
                                                 −e  UT

                                                    
                                             UOC           UOC
                                IPV = I0 e    UT
                                                 −1 +                                               (18)
                                                           RP
Now Pmax is recalculated according to equation (15) and used to calculate the theoretical value
IMPP,c = Pmax /UMPP,c for comparison with the real IMPP . This comparison is then used to
iteratively change RP , until a good fit is reached. The entire algorithm is shown in the flow chart
in figure 3.3.
<!-- p.12 -->

                        Start
                                                             𝐼MPP,𝑐 < 𝐼MPP?
                                                YES                                        NO

                Input from step 1:           𝑅P = 𝑅P + 0,1 ⋅ 𝑖                  𝑅P = 𝑅P − 0,1 ⋅ 𝑖
                    𝐴 and 𝑅S

                                                             Calculate 𝐼0 , 𝐼PV
                    t𝑜𝑙 = 0,1
              𝑖 = 0, 𝑛iter = 10000
                                                                            𝑈+𝑅S𝐼
                                                                                           𝑈+𝑅S 𝐼
                                               Solve 𝐼 𝑈 = 𝐼PV − 𝐼0 𝑒        𝑈T     −1 −
                                                                                            𝑅P
                                                         with 𝑈MPP to find 𝐼MPP,𝑐
                Calculate 𝑅P , 𝐼0 , 𝐼PV
                𝐼MPP = 𝑃max /𝑈MPP
                                                          𝑒𝑟𝑟 = 𝐼MPP,𝑐 − 𝐼MPP
                                                               𝑖=𝑖+1

                                                                 𝑒𝑟𝑟 > 𝑡𝑜𝑙 ?
                                                                  𝑖 < 𝑛iter ?           YES
                                                                 NO

                                                                      End

Figure 3.3: Second step of parameter determination for RP acc. to [3]; calculation of parameters
acc. to equations (15) to (18)

#### 3.3.3 Translation of Parameters to Other Operating Conditions

The previously described parameters are valid for standard test conditions (STC, 1000 W/m2
irradiation on the panel surface and 25 ◦ C cell temperature). For other irradiations and cell tem-
peratures the parameters need to be adapted, to achieve a behaviour as described in section
1.3.

In a first step the actual cell temperature is estimated based on the ambient temperature Tamb ,
the normal operating cell temperature TC,NOCT (at 800 W/m2 irradiation and 1 W/s wind speed
and 20 ◦ C ambient temperature) provided in the data sheet and defined in the type data.

                                                                        Eg,pv
                             TC,act = Tamb + (TC,NOCT − 20◦ C) ·                    2               (19)
                                                                      800 W/m

The actual parameters are calculated based on TC,act , the temperature coefficients cTI for short
                                                                                            Eg,pv
circuit current and cTU for open circuit voltage and the actual relative irradiation erel = ESTC
<!-- p.13 -->

based on [2] with a few adaptations.
                                           h       cTI                        i
                   IPV,act = erel · IPV · 1 +            · (TC,act − TC,STC )                           (20)
                                                 100%
                                     TC,act /K
                    UT,act = UT ·                                                                       (21)
                                    TC,STC /K
                                     RS
                    RS,act =                                                                            (22)
                              0.9 · erel + 0.1
                              RP
                    RP,act =                                                                            (23)
                              erel
                                                                                          
                                     erel − 0.2        I0 (1,TC,act )
                     I0,act = exp               · ln                  + ln I0 (0.2,TC,act )             (24)
                                      1 − 0.2        I0 (0.2,TC,act )

In equation 24 the currents I0 (erel ,TC,act ) are calculated using equation (17) but with UT,act ,
RS,act and RP,act acc. to equations (21) to (23) and with
                                      h      cTI                      i
                ISC,act = erel · ISC · 1 +        · (TC,act − TC,STC ) and                   (25)
                                            100%
                                  h      cTU                      i
               UOC,act = UOC · 1 +            · (TC,act − TC,STC ) + UT,act · ln (erel ).    (26)
                                        100%

### 3.4 Input parameters, signals and state variables

                   Table 3.2: Input parameters in Load Flow Page (ElmPvpanel)

    Parameter       Unit       Default Description                                       Range     Symbol
                               Irradiance input and environment factors
    iopt rad                          1 Specified components option
    iopt glo                          0 Global irradiance option
    kt                              0.6 Clearness index                                    0...1   KT
    ghi             W/m2           600 Global horizontal irradiance                                Eg,hor
    iopt dir                             Direct irradiance option
    dhi             W/m2           400 Direct horizontal Irradiance                                Eb,hor
    dni             W/m2           400 Direct normal irradiance                                    Eb,norm
    iopt dif                             Diffuse Irradiance option
                    ◦
    Tamb                C            25 Ambient temperature                                        Ta
    shfdir                            0 Shadowing factor (Direct)                          0...1   Sdir
    shfdif                            0 Shadowing factor (Diffuse)                         0...1   Sdiff
    albedo                         0.31 Ground albedo                                              ρg
    Egpv            W/m2           800 Global irradiation on PV panel                 Eg,pv ≥ 0    Eg,pv
                                       Bypass diode parameters
    useBpDiode                        1 Incl. bypass diode in circuit model
    iopt bplin                        1 Use linearized bypass model
    Uf BpDiode   V                  2.1 Forward voltage                                            Uf,BP
    Ron BpDiode Ohm                 0.1 On resistance                                              Ron,BP
    Goff BpDiode S                1.e-6 Off conductance                                            Goff,BP

                            Table 3.3: Input Signals in Load Flow Analysis

    Input Signal    Unit       Description                                                         Symbol
    Egpv            W/m2       Global irradiation on PV panel                                      Eg,pv
<!-- p.14 -->

                          Table 3.4: State variables in Load Flow Analysis

    State            Unit       Type       Description                                   Symbol
    BP BLOCKED                  discrete   Switching state of bypass diode

## 4 RMS and EMT Simulation

Changes in the irradiation Eg,pv during EMT/RMS simulation can be applied using parameter
events or by connecting a signal to the input. If the irradiation changes, the circuit parameters
will be recalculated using the translational equations (20) to (26). The cell temperature will only
be calculated once during initialisation based on the initial irradiation. In other words, equation
(19) is not updated during EMT/RMS simulation. This is because changes of the irradiation
do not influence the temperature immediately, but based on unknown thermal time constants,
which are usually significantly higher then typical simulation times.

Note: If the irradiation Egpv is changed abruptly during simulation by a connected signal, con-
     vergence issues might occur. In this case please consider adapting the irradiation in a
     continuous way, e.g. using a slope or a by filtering the signal with a first order lag.

### 4.1 RMS Simulation

The RMS model equations are identical to the Load Flow model.

### 4.2 EMT Simulation

#### 4.2.1 Equivalent Circuit Model for EMT Simulation

Most model equations, such as the internal and bypass current equations, are identical to the
load flow equations. To account for dynamic effects, the EMT model extends the Load Flow and
RMS model with a capacitor as shown in figure 4.1. The capacitor current IC is added to the
node current equation (1) resulting in

                                    I = IPV − ID − IRp − IC + IBP .                           (27)

#### 4.2.2 Constant Capacitor Model

If a constant capacitor is selected, the current is

                                     dQCp   d                    dUD
                              IC =        =    (CP · UD ) = CP ·     .                        (28)
                                      dt    dt                    dt

#### 4.2.3 Voltage and Current Dependent Capacitor Model

Instead of a constant capacitor a voltage and current dependent capacitor acc. to [1] can be
selected, which consists of the junction capacitance Cj and the diffusion capacitance Cd .
<!-- p.15 -->

          Five Parameter Model                                           Bypass Model
          extended with Capacitor
                                                                𝑅s                      𝐼

                       𝐼D                         𝐼C                      𝐼BP

         𝐼pv                        𝑈D       𝑅p            𝐶p                               𝑈

Figure 4.1: Dynamic model of solar cell with optional bypass model, extension of five parameter
model

The junction capacitance Cj comes from the charge stored in the depletion region at the
semiconductor PN junction. It is voltage dependent and calculated as

                                                          C0
                                         Cj (UD ) =      q j         .                          (29)
                                                       NC 1 − NUCDϕ0

The zero-voltage capacitance Cj0 of the PV cell PN junction and the zero-voltage junction po-
tential ϕ0 are input parameters, while the total number NC of PV cells in series is estimated
based on the panel type data as described in section 3.3.1. The current through the junction
capacitor is
                             dQCj     d              dCj              dUD
                       ICj =      =     (Cj · UD ) =      · UD + Cj ·                    (30)
                               dt    dt               dt                dt
with
                  dCj     dCj dUD                     Cj0                   dUD
                       =      ·     =                                   ·              (31)
                   dt    dUD dt             2                          3
                                         2NC ϕ0 · (1 − UD /(NC · ϕ0 )) 2     dt

The diffusion capacitance Cd comes from the charge stored in the semiconductor neutral
region, outside the depletion region, and is current dependent. It is calculated as

                                                           τ · ID
                                              Cd (ID ) =                                        (32)
                                                            UT
with the mean carrier lifetime τ . Since the diode current is voltage dependent it can be rewritten
to                                                                     
                                        τ                τ        UD
                           Cd (UD ) =      · ID (UD ) =    · I0 e UT
                                                                     −1                        (33)
                                       UT               UT
Its current is
                                dQCd   d               dCd             dUD
                        ICd =        =    (Cd · UD ) =     · UD + Cd ·                          (34)
                                 dt    dt               dt              dt
<!-- p.16 -->

with
                              dCd   dCd dUD
                                  =       ·
                               dt   dUD dt
                                                                
                                      d       τ           UD           dUD
                                  =                · I0 e UT − 1     ·
                                    dUD UT                              dt
                                                      
                                       τ           UD      dU D
                                  =        · I0 (e UT ) ·       .                                (35)
                                      UT2                   dt

The total capacitor current results from the parallel grouping of junction and diffusion capac-
itances to CP = Cj + Cd and therefore is the sum of ICj and ICd :

                                              IC = ICj + ICd                                     (36)

#### 4.2.4 Inputs/Outputs/State Variables in EMT Simulation

                     Table 4.1: Input parameters on EMT Page (ElmPvpanel)

    Parameter       Unit       Default      Description                          Range     Symbol
    iopt useC                       0       Consider module capacitance
    iopt Cpmod                      0       Model of Cp
    Cp const        µF             50       Parallel capacitance                 CP ≥ 0    CP
    Cj0             µF           11.7       Zero-voltage junction capacitance    Cj0 ≥ 0   Cj0
    Phi0            V            0.82       Zero-voltage junction potential       ϕ0 ≥ 0   ϕ0
    tau             µs           5.76       Mean carrier lifetime                  τ ≥0    τ

                             Table 4.2: Input Signals in EMT Simulation

    Input Signal    Unit       Description                                                 Symbol
    Egpv            W/m2       Global irradiation on PV panel                              Eg,pv

                             Table 4.3: State variables in EMT Simulation

    State             Unit          Type       Description                                 Symbol
    BP BLOCKED                      discrete   Switching state of bypass diode
    UD                V             continuous Diode voltage                               UD
<!-- p.17 -->

## 5 References

[1] I. Grgić et al. Novel Dynamic Model of a Photovoltaic Module. In 3rd International Confer-
    ence on Smart and Sustainable Technologies (SpliTech), 2018.
[2] V. Lo Brano et al. An Improved Five-Parameter Model For Photovoltaic Modules. Solar
    Energy Materials and Solar Cells, 94:1358–1370, 2010.
[3] V. Stornelli et al. A New Simplified Five-Parameter Estimation Method for Single-Diode
    Model of Photovoltaic Panels. Energies 2019, Special Issue PV Systems: from Small- to
    Large-Scale, 2019.
