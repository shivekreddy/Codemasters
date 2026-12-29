# PowerFactory 2025 Technical Reference: PV System (ElmPvsys, TypPvpanel)

Source: `TechRef_PV_System.pdf`, DIgSILENT PowerFactory 2025, 22 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
  - 1.1 Basic Data (p.5)
    - 1.1.1 Model for Active Power Calculation (p.5)
    - 1.1.2 Number of Parallel Inverters (p.6)
    - 1.1.3 Number of Panels Per Inverter (p.6)
- 2 Solar Calculation (p.6)
  - 2.1 Angle of Incidence (p.7)
  - 2.2 Tilt and Orientation Angle for Tracking Systems (p.8)
    - 2.2.1 Dual Axis Tracking System (p.9)
    - 2.2.2 Horizontal Single Axis Tracking System (p.9)
    - 2.2.3 Vertical Single Axis Tracking System (p.9)
  - 2.3 Extraterrestrial Irradiance on the Horizontal Plane (p.9)
  - 2.4 Global Irradiance on the Horizontal Plane (p.10)
    - 2.4.1 Estimation of Global Irradiance on the Horizontal Plane (p.10)
    - 2.4.2 Estimation of Diffuse Irradiance on the Horizontal Plane (p.11)
    - 2.4.3 Direct (Beam) Irradiance on Horizontal Plane (p.13)
  - 2.5 Global Irradiance on Inclined Surface (p.13)
    - 2.5.1 Direct (Beam) Irradiance on Inclined Surface (p.14)
    - 2.5.2 Sky Diffuse Irradiance on Inclined Surface (p.14)
    - 2.5.3 Ground Reflect Irradiance on Inclined Surface (p.15)
  - 2.6 Relative Efficiency of Solar Panel (p.15)
    - 2.6.1 Average Module Temperature (p.16)
    - 2.6.2 Efficiency Coefficients (p.16)
    - 2.6.3 Effective Irradiance (p.17)
  - 2.7 Required Input Parameters (p.18)
    - 2.7.1 In Basic Data Page (p.18)
    - 2.7.2 In Load Flow Page (p.18)
    - 2.7.3 In TypPvpanel (p.18)
    - 2.7.4 In SetTime (p.18)
- 3 References (p.20)

---
<!-- p.5 -->

## 1 General Description

The Photovoltaic System element (ElmPvsys) is an easy-to-use model based on the Static
Generator element (ElmGenstat). The PV System element models an array of photovoltaic
panels, connected to the grid through a single inverter. The main difference with the static
generator, is that the PV System provides an option to automatically estimate the active power
setpoint, given the geographical location, date and time.

The description of the following functions supported by PowerFactory can be found in the Tech-
nical Reference of the Static Generator:

    - Load Flow Analysis
    - Short-Circuit Analysis

    - Optimal Power Flow
    - Harmonics Analysis
    - Stability/Electromagnetic Transients Analysis

### 1.1 Basic Data

#### 1.1.1 Model for Active Power Calculation

The active power value can be specified directly by the user through the option Active Power
Input, or it can be automatically calculated, given the data of the solar panel type, the arrange-
ment of the solar array, the local time and date, and optionally irradiance data, with the option
Solar Calculation.

When the option Solar Calculation is used, the active power is calculated according to the
Section 2.

                                   Figure 1.1: Photovoltaic System
<!-- p.6 -->

#### 1.1.2 Number of Parallel Inverters

The number of parallel inverters can be entered, as well as the MVA rating of a single inverter.
In general, the total MW and Mvar outputs of the PV System will be the rating of a single PV
Array multiplied by the number of parallel inverters specified.

#### 1.1.3 Number of Panels Per Inverter

For each PV System, which contains a single inverter, a number of panels can be entered. The
panels can be connected either in parallel, series or in series-parallel combination. The PV
System models the solar array viewed from the grid side.

## 2 Solar Calculation

The active power output of a single PV System, i.e. an array of panels connected to the grid
through a single inverter is calculated based on irradiance input data and the local time and
date.

The following equations for the panel and system output are proposed in [6].

                                              Eg,pv · Ppk,panel · ηrel · ηinv
                                   Ppanel =                                                    (1)
                                                         ESTD

and

                                      Psystem = Ppanel · numpanels                             (2)

Where:

    • Ppanel is the active power output of the panel in kW
    • Psystem is the single system active power output in kW
    • numpanels is the number of panels per inverter

    • Eg,pv is the global irradiance on the plane of the array in W/m2 . See Sections 2.1 to 2.5
    • ESTD is the standard irradiance value of 1000 W/m2
    • Ppk,panel is the total rated peak power of the solar panel in kW

    • ηrel is the relative efficiency of the panel, unit-less. See Section 2.6
    • ηinv is the efficiency factor of the inverter, unit-less

The geometrical calculation of the global irradiance on an inclined surface is proposed in [1]
and[3].
<!-- p.7 -->

### 2.1 Angle of Incidence

The first step in the process of calculating the irradiance on the surface of the PV panel (Eg,pv ),
is to calculate the angle of incidence of the solar irradiance (ν(β,α)), which can be defined as
the angle between the solar rays and the line perpendicular to the surface of the solar panel.

This angle of incidence of the irradiance is calculated as follows:

                                              ′        J · 2π
                                             Jrad =                                              (3)
                                                       365.25

                                              ′        J · 360
                                             Jdeg =                                              (4)
                                                       365.25

                  δ = sin −1 0.3978 · sin [Jrad
                                            ′                           ′
                                                − 1400 + 0.0355 · sin (Jrad − 0.0489)]           (5)

                                        ′
                   EOT = −0.128 · sin (Jdeg − 2.8◦ ) − 0.165 · sin (2Jdeg
                                                                      ′
                                                                          + 19.7◦ )              (6)

                                                   (λ − λR )
                                   tLAT = tLMT +             + EOT − c                           (7)
                                                      15

                                          ω = 15 · (tLAT − 12)                                   (8)

                              sin γs = sin ϕ · sin δ + cos ϕ · cos δ · cos ω                     (9)

                                                 sin ϕ · sin γs − sin δ
                                      cos αs =                                                 (10)
                                                     cos ϕ · cos γs

                                                     cos δ · sin ω
                                          sin αs =                                             (11)
                                                        cos γs

                                      − cos −1 (cos αs )
                                     
                                                              if sin αs < 0
                             αs =                                                              (12)
                                         cos −1 (cos αs )     if sin αs > 0
                                     

                                              αF = αs − α                                      (13)

                        ν(β,α) = cos −1 (cos γs · cos αF · sin β + sin γs · cos β)             (14)

Where:

    • αF is the Julian day number (1 to 366)
       ′
    • Jrad is the day angle in radians
       ′
    • Jdeg is the day angle in degrees
    • δ is the declination angle in radians
<!-- p.8 -->

    • EOT is the Equation of Time in hours
    • λ is the longitude of the site in degrees, with east being positive
    • λR is the longitude of the local time zone, in degrees, east positive
    • c is the correction for summer time in hours
    • tLMT is the Local Mean Time in hours
    • tLAT is the solar time in hours
    • ω is the hour angle in degrees
    • ϕ is the latitude of the location in degrees
    • γs is the solar altitude angle in degrees
    • α is the azimuth angle of the surface in degrees
         – Measured from due south in the northern hemisphere and from due north in the
           southern hemisphere, i.e. facing equator is always zero degrees
         – Directions to the west of north-south are positive, east is negative (for both hemi-
           spheres)
    • αs is the solar azimuth angle in degrees
    • αF is the wall solar azimuth angle in degrees
         – If αF > 180◦ , then αF = αF − 360◦
         – If αF < 180◦ , then αF = αF + 360◦
    • β is the surface tilt angle from the horizontal plane in degrees
    • ν(β,α) is the angle of incidence of the solar irradiance

### 2.2 Tilt and Orientation Angle for Tracking Systems

It is possible to specify whether or not the panels have a fixed mounting or a tracking system.
When the panels are fixed, the user must specify the orientation and/or the tilt angles. If a track-
ing system is used, it is assumed that the angles are optimized. The optimization is calculated
according to the sections below.

Essentially, the most realistic way to find the angle optimization, is to maximize the direct irradi-
ance beam, as many sensors of solar panels work this way. If we look at the equation 42, we
can note that the values depend proportionally on the cosinus of the incidence angle. The solar
altitude can be disregarded since it does not depend on the tilt nor on the orientation. Therefore,
the tilt and the orientation must be found such that:

                      maximizef (β,α) = (cos γs · cos αF · sin β + sin γs · cos β)              (15)

subject to:

                                           −90◦ ≤ β ≤ 90◦
                                           −90◦ ≤ α ≤ 90◦

Derivating, in order to find the local maximum:
<!-- p.9 -->

                                       ∂f
                                           = k1 · cos β − sin β = 0                           (16)
                                       ∂β
                                        ∂f
                                           = k2 · sin (αs − α) = 0                            (17)
                                       ∂α

Where the constants k1 and k2 are defined as:

             cos γs · cos αF
    • k1 =
                  sin γs
    • k2 = −α · cos γs · sin β

#### 2.2.1 Dual Axis Tracking System

For this type of tracking system, both equations in 16 and 17 must be satisfied. Therefore,

                                        β = βtracking = 90◦ − γs                              (18)

                                           α = αtracking = αs                                 (19)

#### 2.2.2 Horizontal Single Axis Tracking System

For the horizontal tracking system, the equation 16 must be satisfied, and this can only be done
iteratively.

#### 2.2.3 Vertical Single Axis Tracking System

For the vertical tracking system, the equation 17 must be satisfied. Thus,

                                           α = αtracking = αs                                 (20)

### 2.3 Extraterrestrial Irradiance on the Horizontal Plane

The extraterrestrial irradiance value incident on a horizontal surface corrected by the day of the
year, E0 (J), is given by

                                           I0 = 1367 W/m2                                     (21)

                                                         ′
                                 ϵ = 1 + 0.03344 · cos (Jrad − 0.048869)                      (22)

                                            E0 = I0 · sin (γs )                               (23)
<!-- p.10 -->

                                         E0 (J) = I0 · ϵ · sin γs                             (24)

Where:

    • I0 is the solar constant, equal to 1367 W/m2
    • ϵ is the correction of the variation of the sun-earth distance from its mean value
    • E0 is the extraterrestrial irradiance on the horizontal plane
    • E0 (J) is the extraterrestrial irradiance on the horizontal plane corrected by the day of the
      year

### 2.4 Global Irradiance on the Horizontal Plane

The global irradiance is the sum of two components: direct or beam irradiance (Eb,hor ), diffuse
irradiance (Ed,hor ). Since the values of the global irradiance and its two components are nec-
essary to calculate the global irradiance on the inclined surface of the solar panels, the value of
two components will be needed as an input from the user.

                                       Eg,hor = Eb,hor + Ed,hor                               (25)

Where:

    • Eg,hor is the global irradiance at the surface falling on a horizontal plane in W/m2
    • Eb,hor is the direct or beam irradiance on the horizontal plane in W/m2
    • Ed,hor is the diffuse irradiance on the horizontal plane in W/m2

The values of these irradiance components can be in the form of historical or forecasted data, or
they can be estimated through simple or complex models. The simple ones use only geometrical
methods, whereas the complex models include atmospheric factors. Implemented here are only
the simple methods, which are described in Sections 2.4.1, 2.4.2 and 2.4.3.

#### 2.4.1 Estimation of Global Irradiance on the Horizontal Plane

The following models are referenced in [3] and [4].

Kasten-Czeplak Model

                                   Eg,hor = (910 · sin γs − 30) W/m2                          (26)

Haurwitz Model
                                                                                
                                                  2                     −0.057
                            Eg,hor = 1098 W/m · sin γs · exp                                  (27)
                                                                        sin γs
<!-- p.11 -->

Berges-Duffie Model

                                        Eg,hor = I0 · 0.70 · sin γs                         (28)

Adnot-Bourges-Campana-Gicquel Model

                                   Eg,hor = 951.39 W/m2 · (sin γs )1.15                     (29)

Robledo-Soler Model

                      Eg,hor = 1159.24 W/m2 · (sin γs )1.179 · exp (−0.0019 · γs )          (30)

Hourly Clearness Index Value

The Hourly Clearness Index values can be entered through a characteristic object. From the
clearness index, KT , the horizontal irradiance is calculated by

                                          Eg,hor = E0 (J) · KT                              (31)

Where:

    • KT is the clearness index. Daily values vary around 0.68 to 0.72 under cloudless condi-
      tions, with lower values at high latitudes in winter.

Inversely, the clearness index factor can be calculated from estimated or given irradiance data:

                                                       Eg,hor
                                              KT =                                          (32)
                                                       E0 (J)

Hourly Data, GHI

Normally given as Global Horizontal Irradiance (GHI) data. In the dialog, the data can be entered
with a characteristic object.

#### 2.4.2 Estimation of Diffuse Irradiance on the Horizontal Plane

The following models are referenced in [2] and [7].

Bugler Model

                                                       √
                                       Ed,hor = 16 ·       γs − 0.4 · γs                    (33)
<!-- p.12 -->

Erbs et al. Model

             
             
              Eg,hor · (1.0 − 0.09 · KT )                             for KT ≤ 0.22
             
             
             
             
               Eg,hor · (0.9511 − 0.1604 · KT − 4.388 · KT 2 −
             
    Ed,hor =                                                                                    (34)
             
                         16.638 · KT 3 + 12.336 · KT 4 )              for 0.22 < KT < 0.8
             
             
             
             
               Eg,hor · (0.165)                                        for KT ≥ 0.8
             

Reindl et al. Model

               
               
                Eg,hor · (1.02 − 0.254 · KT + 0.0123 · sin γs )     for KT ≤ 0.3
               
               
               
      Ed,hor =   Eg,hor · (1.4 − 1.749 · KT + 0.177 · sin γs )       for 0.3 < KT < 0.78        (35)
               
               
               
               
                 Eg,hor · (0.468 · KT − 0.182 · sin γs )             for KT ≥ 0.78
               

Liu and Jordan Model

                                          Eg,hor
                               Ed,hor =          · (0.384 − 0.416 · KT )                        (36)
                                           KT

Orgill and Holands Model

                         
                         
                          Eg,hor · (1.0 − 0.249 · KT )       for KT < 0.35
                         
                         
                         
                Ed,hor =   Eg,hor · (1.577 − 1.84 · KT )      for 0.35 ≤ KT ≤ 0.75              (37)
                         
                         
                         
                         
                           Eg,hor · (0.177)                   for KT > 0.75
                         

Spencer Model

         
         
          Eg,hor · (0.94 + 0.0118 · |ϕ| − (0.41475 + 0.004725 · |ϕ|))        for 0.35 < KT
         
         
         
Ed,hor =   Eg,hor · (0.94 + 0.0118 · |ϕ| − (1.185 + 0.0135 · |ϕ|) · KT )      for 0.35 ≤ KT ≤ 0.75
         
         
         
         
           Eg,hor · (0.94 + 0.0118 · |ϕ| − (0.88875 + 0.010125 · |ϕ|))        for KT > 0.75
         
                                                                                                (38)

Where:

    • ϕ is the latitude of the site in degrees
<!-- p.13 -->

Lam and Liu Model

                         
                         
                          Eg,hor · (0.977)                      for KT ≤ 0.15
                         
                         
                         
                Ed,hor =   Eg,hor · (1.237 − 1.361 · KT )        for 0.15 < KT ≤ 0.7            (39)
                         
                         
                         
                         
                           Eg,hor · (0.273)                      for KT > 0.7
                         

Louche et al. Model

                                    1
            Ed,hor = Eg,hor (1 −      · (−10.627 · KT 5 + 15.307 · KT 4 − 5.205 · KT 3 +
                                   KT                                                           (40)
                                                    0.994 · KT 2 − 0.059 · KT + 0.002))

#### 2.4.3 Direct (Beam) Irradiance on Horizontal Plane

Hourly Data, Horizontal (DHI)

In the dialog, the data can be entered with a characteristic object.

Hourly Data, Normal (DNI)

In the dialog, the normal direct irradiance data can be entered with a characteristic object.

From the normal direct irradiance, the direct horizontal irradiance can be calculated by

                                        Eb,hor = Eb,norm · sin γs                               (41)

Where

    • Eb,norm is the normal solar irradiance in W/m2

### 2.5 Global Irradiance on Inclined Surface

Finally, the global irradiance on an inclined surface, Eg,pv , is the sum of the direct (beam),
the diffuse and the ground reflected irradiance values, all of them on the plane of the inclined
surface, and affected by respective overshading factors.

                        Eg,pv = Eb,pv · (1 − Sdir ) + Ed,pv · (1 − Sdiff ) + Er,pv              (42)

Where:
<!-- p.14 -->

    • Eg,pv is the global solar irradiance at the surface on the inclined plane in W/m2

    • Eb,pv is the slope direct or beam component in W/m2
    • Ed,pv is the slope sky diffuse component in W/m2
    • Er,pv is the slope ground reflected component in W/m2

    • Sdir is the direct Irradiance shading factor, unit-less
    • Sdiff is the diffuse Irradiance shading factor, unit-less

#### 2.5.1 Direct (Beam) Irradiance on Inclined Surface

The direct or beam component Eb,pv can be calculated very easily with some of the values
calculated above in the following way

                                
                                  Eb,hor · cos ν(β,α)
                                                          for cos ν(β,α) > 0
                                
                                
                                
                        Eb,pv =          sin γs                                              (43)
                                
                                
                                           0             otherwise

Where:

    • Eb,hor is the direct (beam) irradiance on a horizontal plane
    • ν(β,α) is the angle of incidence in degrees
    • γs is the solar altitude in degrees

Note: Equation 43 uses the busbar coordinates and the study time to calculate the angles sin γs
     and cos ν(β,α). Therefore the busbar coordinates need to be specified.
        If the global irradiance Eg,hor on the horizontal plane is specified as hourly data
        (iopt glo = Hourly Data (GHI)), Eb,hor is limited to
                                                                            
                                                                      −0.057
                              Eb,hor,max = (I0 · sin γs − 30) · exp           .        (44)
                                                                      sin γs

        This is necessary because Equation 43 contains the sine of the solar altitude in the
        denominator. If Eg,hor is specified directly, for small solar angles the small denominator
        might lead to high values of Eb,pv in the early morning or late evening. This occurs
        if Eb,hor is higher than the theoretical value on the assumed smooth globe at a given
        time and location. This might occur due to terrain, interpolation errors, measurement
        inaccurracies or other reasons. The limiting equation (44) was formulated based on
        equations (26) and (27).

#### 2.5.2 Sky Diffuse Irradiance on Inclined Surface

The diffuse component Ed,hor can also be computed straight forward with
<!-- p.15 -->

                                                         
                                               1 + cos (β)                   1 + cos (β)
                                     E     ·                         for                 >0
                                   
                                    d,hor
                                   
                                   
                                                   2                             2
                       Ed,PV =                                                                                  (45)
                                   
                                   
                                   
                                   
                                                  0                  otherwise
                                   

Where:

     • β is the surface tilt angle from the horizontal plane in degrees

#### 2.5.3 Ground Reflect Irradiance on Inclined Surface

The ground reflected irradiance can be computed as a fraction of the global horizontal irradiance
with the following

                                                             
                                                   1 − cos (β)                   1 − cos (β)
                                 E       · ρ   ·                         for                 >0
                               
                                   g,hor     g
                               
                                                        2                             2
                               
                               
                               
                     Er,pv =                                                                                    (46)
                               
                               
                               
                               
                                                  0                      otherwise
                               

Where:

     • ρg is the ground albedo, unit-less
     • β is the surface tilt angle from the horizontal plane in degrees

### 2.6 Relative Efficiency of Solar Panel

The relative efficiency is calculated according to [6].

                                                                                                         
                                                 UT              Eg,pv           Rpv · Ipmax         Eg,pv
    ηrel = [1 + cT · 0.01 · (Tc − Tr )] · 1 +         · ln                   −               ·             −1   (47)
                                                Upmax            ESTD              Upmax             ESTD

Where:

     • ηrel is the relative efficiency of the solar panel, unit-less
     • cT is the temperature coefficient for module efficiency, in %/◦ C
     • Tc is the average module temperature in ◦ C
     • Tr is the reference temperature = 25◦ C
     • Upmax is the rated voltage at maximum power point in V
     • Ipmax is the rated current at maximum power point in A
<!-- p.16 -->

    • Uoc is the open circuit voltage in V

    • Isc is the short-circuit current in A
    • UT is the temperature voltage (of the diode)
    • M is the slope of the IV curve at I = 0

    • Rpv is the photovoltaic resistance in Ω
    • Eg,eff is the effective irradiance, in W/m2 . See Section 2.6.3 below.

#### 2.6.1 Average Module Temperature

The actual average cell temperature is calculated based on the nominal operating cell temper-
ature (NOCT) provided by the manufacturer, which is valid for open circuit conditions at 20 ◦ C
ambient temperature, 800 W/m2 irratiation and 1 m/s windspeed. Acc. to [5] the cell temperature
at any irradiation is estimated as

                                                                      Eg,pv
                    Tc = Ta + ∆T (Eg,pv ) = Ta + (N OCT − 20 K) ·            .               (48)
                                                                    800 W/m2

Where:

    • Ta is the ambient temperature in ◦ C
    • N OCT is the Nominal Operating Cell Temperature in ◦ C (typically in range 40. . . 55 ◦ C)

#### 2.6.2 Efficiency Coefficients

For the efficiency coefficients, the single-diode model is considered:

                                    Figure 2.1: Solar Cell Model
<!-- p.17 -->

                                    Figure 2.2: Solar Cell Curve

The efficiency coefficients are calculated as follows:

                                                                                    
                Uoc            Ipmax · Upmax           Upmax           Ipmax
          M=        · −5.411 ·               + 6.450 ·       + 3.417 ·       − 4.422           (49)
                Isc              Isc · Uoc              Uoc             Isc

                                                               
                                               Upmax
                                             Isc           Isc
                            Rpv = −M ·       +       · 1−                                      (50)
                                       Ipmax   Ipmax      Ipmax

                                      UT = −(M + Rpv ) · Isc                                   (51)

#### 2.6.3 Effective Irradiance

The effective irradiance is the irradiance measured at AM 1.5-conditions.

AM 1.5 applies, when for the solar altitude angle applies

                                                          1    1
                                       sin (γs ) =          =                                  (52)
                                                         AM   1.5

Therefore, the effective irradiance is calculated as the global horizontal irradiance (as calculated
in Section 2.4 with the following conditions:

                                                    
                                                  1
                               γs = arcsin                                                     (53)
                                                 1.5
                                                 
                                                  
                                               1
                                                                     
                                             1.5   −  sin ϕ · sin δ 
                               ω = − arccos                                                  (54)
                                                cos ϕ · cos δ       

These values will be used in equations 3 to 14 in order to calculate:
<!-- p.18 -->

                                          Eg,eff = Eg,hor                               (55)

### 2.7 Required Input Parameters

The required parameters to calculate the active power setpoint of the solar system are shown
in the following tables.

#### 2.7.1 In Basic Data Page

The parameters in the Basic Data page are shown in Table 2.1.

                   Table 2.1: Input parameters in Basic Data Page (ElmPvsys)

    Parameter    Unit      Default      Description                 Range       Symbol
                           Value
                                            General Tab
    typ id                              Type
    nnum                   1            No.of Parallel Inverters
    npnum                  1            No.of Panels per Inverter               numpanels
                                     System Configuration Tab
    cGPSLat      deg                    Latitude                                ϕ
    cGPSLon      deg                    Longitude                               λ
    timezone                            Local Time Zone                         λR
    mount                  0            Mounting System
    orient       deg       0            Orientation Angle                       α
    tilt         deg       30           Tilt Angle                              β
    inveff       %         95           Efficiency Factor                       ηinv

#### 2.7.2 In Load Flow Page

The parameters in the Load Flow page are shown in Table 2.2.

#### 2.7.3 In TypPvpanel

The parameters in the TypPvpanel dialog are shown in Table 2.3.

#### 2.7.4 In SetTime

The parameters in the object SetTime are shown in Table 2.4.
<!-- p.19 -->

                     Table 2.2: Input parameters in Load Flow Page (ElmPvsys)

    Parameter    Unit      Default     Description                 Range           Symbol
                                     Environment Factors Tab
    iopt rad               1           Specified     Components
                                       option
    iopt glo               0           Global Irradiance option
    kt                     0.6         Clearness Index             0 ≤ KT ≤ 1      KT
    ghi          W/m2      600         Global Horizontal Irradi-                   Eg,hor
                                       ance
    iopt dir                           Direct Irradiance option
    dhi          W/m2      400         Direct Horizontal Irradi-                   Eb,hor
                                       ance
    dni          W/m2      400         Direct Normal Irradiance                    Eb,norm
    iopt dif                           Diffuse Irradiance option
                 ◦
    Tamb             C     25          Ambient Temperature                         Ta
    shfdir                 0           Shadowing Factor (Di-       0 ≤ Sdir ≤ 1    Sdir
                                       rect)
    shfdif                 0           Shadowing Factor (Dif-      0 ≤ Sdiff ≤ 1   Sdiff
                                       fuse)
    albedo                 0.31        Albedo                                      ρg

                         Table 2.3: Input parameters in Type (TypPvpanel)

    Parameter    Unit      Default      Description                Range           Symbol
    Ppk          W         500          Rated Power of the Panel                   Ppk,panel
    Umpp         V         80           Rated Voltage at MPP                       Upmax
    Impp         A         6            Rated Current at MPP                       Ipmax
    Uoc          V         90           Open Circuit Voltage                       Uoc
    Isc          A         7            Short-Circuit Current                      Isc
    material               0            Material
    iusetval               1            Use default values
    dcT          %/◦ C     -0.4         Temperature coefficient    −100 ≤ βc ≤     βc
                                                                   0
                 ◦
    dnoct            C     45           Nominal Operating Cell                     N OCT
                                        Temperature

                         Table 2.4: Input parameters in Type (TypPvpanel)

    Parameter    Unit      Default      Description                Range           Symbol
    cTime                               Local Time                                 tLMT
    dayofyear                           Day of Year                                J
<!-- p.20 -->

## 3 References

[1] T. Markvart and L. Castaer. Practical Handbook of Photovoltaics: Fundamentals and Appli-
    cations. Elsevier Science, 2003.
[2] M. Paulescu, E. Paulescu, P. Gravila, and V. Badescu. Weather Modeling and Forecasting
    of PV Systems. Springer, 2013.
[3] V. Quaschning. Regenerative Energiesysteme. Hanser Verlag, 2013.

[4] M. J. Reno, C. W. hansen, and J. S. Stein. Global horizontal irradiance clear sky models:
    Implementation and analysis. Technical Report SAND2012-2389, Sandia National Labora-
    tories, March 2012.
[5] Vat Sun, Attakorn Asanakham, Thoranis Deethayat, and Tanongkiat Kiatsiriroat. A new
    method for evaluating nominal operating cell temperature (noct) of unglazed photovoltaic
    thermal module. Energy Reports, 6:1029–1042, 2020.
[6] A. Wagner. Photovoltaik Engineering. Springer, 2009.
[7] L. T. Wong and W. K. Chow. Solar radiation model. Applied Energy, 69(3):191–224, 2001.
