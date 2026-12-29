# PowerFactory 2025 Technical Reference: Train, Train Line Model (ElmTrain, TypTrain)

Source: `TechRef_Train.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Connections (p.4)
  - 2.1 Connection to a line (p.4)
  - 2.2 Connection to a terminal (p.7)
  - 2.3 No Connection (p.7)
- 3 Load Flow Analysis (p.8)
  - 3.1 Voltage dependency (p.8)
    - 3.1.1 Composite (ZIP) (p.8)
    - 3.1.2 Exponent (p.8)
    - 3.1.3 Limitation acc. EN 50641 (p.9)
    - 3.1.4 Constant current reduction (p.12)
    - 3.1.5 Active power polygon (p.12)
    - 3.1.6 Current polygon (p.14)
  - 3.2 Power factor dependency (only for AC models) (p.14)
    - 3.2.1 constant (p.14)
    - 3.2.2 P, speed (p.14)
    - 3.2.3 U, speed (p.14)
  - Calculation Quantities (p.14)

---
<!-- p.4 -->

## 1 General Description

The train model can be used for train simulation (moving trains a long at a line). AC (PH-E
and PH-N model) and DC trains are supported. Further is the AC train model only available
for unbalanced load flow calculation and the DC train model for balanced and unbalanced load
flow.

## 2 Connections

The train could be connect in different ways

    • Terminal: This is the PowerFactory standard connection and it is only used when calcu-
      lating a load flow with disabled train simulation option (see load flow command, Advanced
      Option page → Advanced). When the train simulation option is enabled the connection of
      the train is ignored and the train model is isolated.

    • Location and Position: For the location either a terminal (busbar) or a line with a corre-
      sponding position in km can be selected. When calculating a load flow (with enabled train
      simulation option) the train will be automatically connected to the terminal or to the line at
      the entered position.

### 2.1 Connection to a line

When the train is connected to a line, the line model must be configured as model for train
simulation (see line element, Basic Data page → Advance: Line for train simulation).

               Figure 2.1: Example when two train models are connected at one line

The minimum resolution of train distance in m between two trains or between the terminal A,B
and the train is shown in the line dialog Basic Data page → Advance.
<!-- p.5 -->

When the distance between two trains are below the minimum resolution, both trains will be
connected on the same internal node at position pos = (pos(train1) + pos(train2))/2.

In case of the position at the line is zero or below the minimum resolution, the train position will
be internally increased to the minimum resolution.

The line model will be correspondingly adapted when one or more trains are connected. The
maximum number of trains at a line is limited to n = 10 trains. The standard PI-model of a line
will be then split into section as follow:

                                          Figure 2.2: Train line model

where

                                     Z[0] = Z · pos(1)/length
                                     Y [0] = Y · pos(1)/length
                                     Z[1] = Z · (pos(2) − pos(1))/length
                                     Y [1] = Y · (pos(2) − pos(1))/length
                                        ...
                                     Z[n] = Z · (length − pos(n))/length
                                     Y [n] = Y · (length − pos(n))/length

and with:

PH-E model         :

    • Z is the complex impedance in Ω of the line (R1 + j · X1])
    • Y is the complex admittance in S of the line (G1 + j · B1)
    • length is the length of the line in km
    • pos(1) ... pos(n) are the train positions in km at the line

DC model :

    • Z is the resistance in Ω of the line (R1)
    • Y is the complex conductance S of the line (G1)
<!-- p.6 -->

    • length is the length of the line in km

    • pos(1) ... pos(n) are the train positions in km at the line

PH-N model         :

In case of a PH-N model line, Z and Y are a complex impedance matrices:
                                                                 
                                 Z s Z pn                  Y s Y pn
                    [Z an ] =                  [Y an ] =                                            (1)
                                 Z pn Z n                  Y pn Y s

where the self impedance and admittance are:

                                    Zs = R1 + j · X1   Ys = G1 + j · B1                             (2)

The values Z n , Z pn , Y p and Y pn of the neutral conductor can be directly used in (1).

For details of a single-phase line with neutral conductor, see Technical Reference of the Over-
head Line Models.

Train model model :

The following quantities can be accessed from a train line model (ElmLne):

    • nconT rains: no of trains at the line
    • conT rain : i connected train object i, with 0 <= i < n or via scripting function e.g. via
      DPL line.GetVal(objectValue,’e:conTrain’,i)

    • conT rainP os : i position of the connected train i, with 0 <= i < n or via scripting function
      e.g. via DPL line.GetVal(doubleValue,’e:conTrainPos’,i)

further after a successful load flow calculation the following calculation quantities are available:

    • c : loadingseg : i is the loading in % of the line segment i, with 0 <= i < n

    • c : Isegi : i is the current in kA from side i (line begin) of the line segment i, with 0 <= i < n

    • c : Isegj : i is the current in kA from side j (line end) of the line segment i, with 0 <= i < n

    • c : loading is the max. loading in % from all line segment
<!-- p.7 -->

                                      Figure 2.3: Calculation Quantities

### 2.2 Connection to a terminal

When for the location of the train a terminal (busbar) is selected, when it is like for all other
PowerFactory elements e.g. load, the train model will be directly connected to the terminal.

### 2.3 No Connection

When for the location of the train nothing is selected, the train is still considered, but it is de-
energized, so the train is on a kind of parking position.
<!-- p.8 -->

## 3 Load Flow Analysis

The active power of the train model is split

    1. Traction/Recuperation active power (pini) in MW
    2. Auxiliary Active Power (paux) in MW

The active power at pantograph is:

                                               P pant = paux + pini                            (3)

For AC models, the power factor can be entered for the traction/recuperation (alternatively as
reactive power in Mvar) and for the auxiliary power. The reactive power at pantograph is:
                                     p                      q
                    Qpant = paux · 1/cos2aux − 1 + pini · 1/cos2ini − 1                     (4)

Note, then for the voltage dependency the option limitation acc. EN50641 is selected, only the
power factor at pantograph can be entered.

### 3.1 Voltage dependency

#### 3.1.1 Composite (ZIP)

For the Composite (ZIP) model, coefficient aP specifies the part of total active power which
is constant power, coefficient bP specifies the part of total active power load which is constant
current and coefficient cP = 1−aP −bP specifies the part of total active power which is constant
impedance. The voltage dependency of the train is given in (5) and (6).

                                                                                     2 !
                                                             v                     v
                               P = P pant aP + bP ·                   + cP ·                   (5)
                                                             v0                    v0
and only for AC models:
                                                                                     2 !
                                                             v                     v
                               Q = Qpant aQ + bQ ·                    + cQ ·                   (6)
                                                             v0                    v0

where v is the magnitude of the busbar voltage (in p.u.) and v0 is 1 p.u. and P pant, Qpant is the
entered power at pantograph, see equation (3) and (4). In case of a PH-N model is the voltage
v = uA − uN , the phase-neutral voltage.

The Composite (ZIP) model is only considered in the load flow when the corresponding option
Consider Voltage Dependency of Loads in the Load Flow Calculation command is enabled. If
the option is disabled, the train model is considered as constant power model.

#### 3.1.2 Exponent

For the Exponent model, coefficients eP and eQ specify the voltage dependency of the train
according to (7) and (8):
<!-- p.9 -->

                                                                       eP
                                                                   v
                                                P = P pant ·                          (7)
                                                                   v0
and only for AC models:
                                                                       eQ
                                                                   v
                                                Q = Qpant ·                           (8)
                                                                   v0

where P pant, Qpant is the entered power at pantograph, see equation (3) and (4).

The Exponent model is only considered in the load flow when the corresponding option Con-
sider Voltage Dependency of Loads in the Load Flow Calculation command is enabled. If the
option is disabled, the train model is considered as constant power model.

#### 3.1.3 Limitation acc. EN 50641

##### 3.1.3.1 Traction

                           Figure 3.1: Current limiting in case of traction power

where for AC models:
                                                   paux + P trmax
                                         Imax =
                                                 cosphitr,max · U nom
                                                       paux
                                          Iaux =
                                                 cosphiaux · U min2

for DC models:
                                                      paux + P trmax
                                               Imax =
                                                          U nom
                                                       paux
                                               Iaux =
                                                      U min2

and
<!-- p.10 -->

    • U knee = af actor · U nom

    • af actor is the knee point factor
    • U nom is the nominal voltage in kV of the train
    • P aux is the auxiliary power in MW

    • P trmax is the maximum traction power in MW

For AC models only :

The corresponding power factors (cosphitr,max and cosphiaux ) are dependent on if the power
factor is constant or power, voltage speed dependent. If the power factor is constant then:
cosphitr,max = cosphiaux = cosini where the cosini is the entered power factor at pantograph.
When a the power factor dependency is ’P, speed’, the cosphitr,max is dependent on the speed
and the maximum traction power. The corresponding power factor from the entered table will be
used.
The cosphiaux is also determined from the table, assuming that the traction power is zero.

The reactive power at pantograph is then:
                                                            p
                                  Qpant = (paux + pini) ·       1/cosphi2 − 1

In case of a dependency the power factor is either cosphi = f (Ptraction,recuperation , speed) or
cosphi = f (Upant , speed). Where Upant is the voltage at pantograph in kV and Ptraction,recuperation
is the traction or recuperation power in MW.

##### 3.1.3.2 Recuperation

                       Figure 3.2: Current limiting in case of recuperation power
<!-- p.11 -->

where for AC models:
                                                      paux + P remax
                                         Imax =
                                                    cosphire,max · U nom

and for DC models:
                                                        paux + P remax
                                               Imax =
                                                            U nom

and

    • U max1 is Umax 1 in kV
    • U max2 is Umax 2 in kV
    • U min2 is Umin 2 in kV

    • P aux is the auxiliary power in MW
    • P remax is the maximum recuperation power in MW (must be smaller than zero)

For AC models only :

The corresponding power factor (cosphire,max is dependent on if the power factor is constant
or power, voltage speed dependent. If the power factor is constant then: cosphire,max =
cosphiaux = cosini where the cosini is the entered power factor at pantograph.
When a the power factor dependency is ’P, speed’, the cosphire,max is dependent on the speed
and the maximum recuperation power. The corresponding power factor from the entered table
will be used.

The reactive power at pantograph is then:
                                                              p
                                  Qpant = (paux + pini) ·         1/cosphi2 − 1

In case of a dependency the power factor is either cosphi = f (Ptraction,recuperation , speed) or
cosphi = f (Upant , speed). Where Upant is the voltage at pantograph in kV and Ptraction,recuperation
is the traction or recuperation power in MW.
<!-- p.12 -->

#### 3.1.4 Constant current reduction

                     Figure 3.3: Constant current limiting in case of traction power

The traction power is reduced by a constant reduction factor (IredFactor in A/kV) when the
pantograph voltage is below the voltage threshold U red.

There is no limitation in case of recuperation.

For AC models only :

The reactive power at pantograph is then:

                                           p                         p
                       Qpant = paux ·       1/cosphi2aux − 1 + pini · 1/cosphi2 − 1

If no power dependency is enabled then cosphi = cosini. In case of a dependency the power
factor is either cosphi = f (Ptraction,recuperation , speed) or cosphi = f (Upant , speed). Where Upant
is the voltage at pantograph in kV and Ptraction,recuperation is the traction or recuperation power
in MW.

When the traction power is reduced by the limiting curve, the traction power factor is iteratively
determined in case of the power factor is power, speed dependent.

#### 3.1.5 Active power polygon

When the active power polygon is selected for the voltage dependency the active traction power
and recuperation power (in %) dependent on the voltage (in kV) at pantograph can be entered
in a table.

The percent values for the traction power are based on the max. traction power (Ptrmax) in
MW. The values for the recuperation power are based correspondingly to the max. recuperation
power (Premax) in MW. Note, the max. recuperation power must be entered as negative value.
<!-- p.13 -->

##### 3.1.5.1 Traction

Example:

                  Figure 3.4: Active power polygon limiting in case of traction power

##### 3.1.5.2 Recuperation

Example:

               Figure 3.5: Active power polygon limiting in case of recuperation power
<!-- p.14 -->

#### 3.1.6 Current polygon

When the current polygon is selected for the voltage dependency the traction current and re-
cuperation current (in %) dependent on the voltage (in kV) at pantograph can be entered in a
table.

The percent values for both currents are based on the rated current in A of the train.

                                           Irated = Sr/U nom ∗ 1000

where

    • Sr is the rated power in MVA
    • U nom is the nominal voltage in kV

### 3.2 Power factor dependency (only for AC models)

The power factor can be either defined as

    • ’constant’: constant power factor
    • ’P, speed’: power factor depends on the active power and the speed of the train

    • ’U, speed’: power factor depends on the voltage at pantograph and the speed of the train

Note, when the voltage dependency is according to EN 50641, the power factor dependency is
the power factor of the pantograph. For all other, the power factor is defined only for the traction,
recuperation.

#### 3.2.1 constant

When no power factor dependency is defined the power factor is kept constant for the auxiliary
power and for the traction/recuperation power.

#### 3.2.2 P, speed

For the active power, speed dependency, the power factor can be entered in a table.

The active power points (in MW) and the speed (in km/h) must be entered. Note, a negative
power factor is a Q injection, a positive power factor a Q consumption.

When for the train model the input mode ’P,speed’ is selected, the power factor will be determine
depended on the entered speed (linear interpolation between the entered ’speed’ points). In the
load flow model is then a cosphi = f (P ) characteristic used (smoothed linear interpolated).

#### 3.2.3 U, speed

### Calculation Quantities

For the voltage, speed dependency, the power factor can be entered in a table.
