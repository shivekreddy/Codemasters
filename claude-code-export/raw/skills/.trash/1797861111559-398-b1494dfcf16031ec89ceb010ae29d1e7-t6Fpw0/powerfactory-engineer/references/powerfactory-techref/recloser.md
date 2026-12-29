# PowerFactory 2025 Technical Reference: Recloser Block (RelRecl, TypRecl)

Source: `TechRef_Recloser.pdf`, DIgSILENT PowerFactory 2025, 17 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Using the block (p.5)
- 3 Available recloser types (p.7)
  - 3.1 Cooper Power Systems Form 4C (p.8)
  - 3.2 Cooper Power Systems Form 5 (p.8)
  - 3.3 Cooper Power Systems FX-FXA-FXB (p.8)
  - 3.4 Cooper Power Systems SEF reclosing logic (p.9)
  - 3.5 Schweitzer reclosing logic (p.9)
  - 3.6 Standard (p.9)
  - 3.7 Standard 3 phase (p.10)
  - 3.8 Standard for Impedance relays (p.10)
- 4 Input Parameters definition (p.11)
  - 4.1 RecloserType (TypRecloser) (p.11)
  - 4.2 RecloserElement (RelRecloser) (p.12)
- 5 Input/output Signals definition (p.15)

---
<!-- p.4 -->

## 1 General Description

The recloser block has the ability to reclose the breaker after a trip and activate/deactivate the
associated protective blocks after each operation.

The recloser block allows modelling the reclosing feature of the distance protections, of the
overcurrent relays and of the distribution recloser devices. Such high flexibility is implemented
using different recloser types.

It’s possible to define up to 5 different reclosing times and up to 16 rules to activate/deactivate
the protective blocks during the different recloser operations.
<!-- p.5 -->

## 2 Using the block

The recloser type class name is TypRecl; the recloser element class name is RelRecl.

The recloser block must be used together with the normal protective blocks which must be con-
nected trough the C input signal to the block output signals of recloser. In this way the recloser
can be programmed to block some of the protective blocks accordingly with the protective device
characteristic and settings.

To control the breaker the recloser block must be connected though the Close output signal to
a Logic block having the Breaker Event property set equal to Close.

            Figure 2.1: Connection of the recloser block in the block definition diagram

More than one recloser block can be used in the same the block definition, it’s useful if the
device implement different reclosing logic for the phase and the ground protective elements. In
this case the recloser blocks must be aware of the presence of the other recloser blocks using
the prefblock variable in the recloser type dialogic. A circular loop of references must be created.

If Toc or Ioc protective blocks are connected to a Recloser block in their type dialogue the
Reclosing type must be set Normal or Lockout; the none value inhibits the recloser operation.

If the block definition of the device, whose the recloser block is part, is already too much com-
plicate it would be helpful adding the recloser connections to another layer and in the way to
be able to hide them whenever they aren’t useful to understand the device logic diagram. The
recloser block can be also used to open/close the breaker: setting CloseCommand equal to 1
the associated breaker will be closed and if it’s available the ColdLoad feature will be activated;
setting OpenCommand equal to 1 the associated breaker will be open.

For testing purposes is possible to set the current operation number using the starttimeframe
block parameter.
<!-- p.6 -->

        Figure 2.2: Connection of the recloser block inputs in the block definition diagram

The recloser block inputs can be connected to 3 Overcurrent blocks: the Phase and Ground
Threshold block and Zero current detection block. The purpose of the Threshold block is to
store a common starting current threshold for the protective blocks. The relevant protective
blocks must refer the current from such block in their Type dialogue; the Phase threshold block
must be connected to the phase start recloser block input signal; the Ground threshold block
must be connected to the ground start recloser block input signal. The zero current detection
block is used to detect exactly when the fault current has been interrupted to start the reclose
interval; it must be connected to the wOverMinI input signals (wOverMinI A, wOverMinI B and
wOverMinI C for the single phase trip devices)
<!-- p.7 -->

## 3 Available recloser types

The recloser type is set using the recloser Type parameter in the Recloser type dialogue.

8 different types of recloser are available:

    • Cooper Power Systems Form 4C

    • Cooper Power Systems Form 5
    • Cooper Power Systems FX-FXA-FXB
    • Cooper Power Systems SEF reclosing logic
    • Schweitzer reclosing logic

    • Standard
    • Standard 3 phases
    • Standard for Impedance relays

Due to wide range of different recloser model available in the market the recloser element dia-
logue is not showing a Reclosing Time input control if the relevant range definition input control
in the recloser type dialogue is void. In this way the user can configure the number of available
Reclosing Time simply not filling the relevant control in the recloser type dialogue.

                                    Figure 3.1: The recloser type dialogue
<!-- p.8 -->

### 3.1 Cooper Power Systems Form 4C

It fully supports the Cooper Power Systems Form 4C distribution recloser: it includes the Se-
quence Coordination and the Ground Trip Precedence. It’s possible to define the number of
operations using TCC1, the number of operations before the lockout, the reclosing times after
each operation (up to 3) and the recloser reset time. It’s possible to activate/deactivate each
High Current element and each High Current to Lockout element during each operation. The
ground recloser block allows defining a max number of operations of the Sensitive Earth Fault
block before the lockout.

### 3.2 Cooper Power Systems Form 5

It fully supports the Cooper Power Systems Form 5 distribution recloser except the Sensitive
Earth Fault reclosing features which are supported by a different recloser type: it includes the
Sequence Coordination, the Cold load feature, the Fast Trips disabled feature and the Ground
Trip Precedence. The Sequence Coordination can be inhibited after a given number of op-
erations and it’s possible to define a different of operations before the lockout when the Fast
Trips disabled feature is enabled. The Cold load page allows defining an Activation time of
the feature after that the breaker as been closed (during such time only the relevant Cold Load
TCC is activated), an independent number of trip before lockout and an independent reclosing
time. Besides that features it’s possible to define the number of operations before the lockout,
the reclosing time after each operation (up to 3) and the recloser reset time. It’s possible to
activate/deactivate each High Current element and each High Current to Lockout element dur-
ing each operation. Four independent TCCs for phase and four for the ground protection can
be controlled independently. Three different operation modes are available: Three phase trip
- Three phase lockout, Single phase trip - Three phase lockout and Single phase trip - Single
phase lockout.

                            Figure 3.2: The recloser Operation Mode page

### 3.3 Cooper Power Systems FX-FXA-FXB

It fully supports the Cooper Power Systems Form FX, FXA and FXB distribution recloser: it
includes the Sequence Coordination and the Ground Trip Precedence. The Cold load page
allows defining an Activation time of the feature after that the breaker as been closed (during
such time only the relevant Cold Load TCC is activated), an independent number of trip before
lockout. Besides that features it’s possible to define the number of operations before the lockout,
the reclosing time after each operation (up to 3) and the recloser reset time. It’s possible to
activate/deactivate each High Current element and each High Current to Lockout element during
each operation. Four independent TCCs for phase and four for the ground protection can be
controlled independently.
<!-- p.9 -->

### 3.4 Cooper Power Systems SEF reclosing logic

It fully supports the Cooper Power Systems Form5 Sensitive Earth Fault Logic feature: it’s
possible to define the number of operations before the lockout, the reclosing time after each
operation (up to 3) and the element reset time.

### 3.5 Schweitzer reclosing logic

This recloser type aim to reproduce the reclosing logic available in the Schweitzer (SEL) pro-
tective devices: it’s possible to define the number of operations before the lockout, the reclosing
time after each operation (up to 4) and the element reset time. The Sequence Coordination
feature is available as well. The block core is located in the Logic tab page where, using a
matrix, up to 16 rules can be defined to activate/deactivate the protective blocks accordingly
with the current operation number. The number of rows of the matrix is equal to the number
of Operations to lockout defined in the dialogue Basic Data page. The labels on the left of the
matrix naming each rule can be inserted in the Logic page of the recloser type dialogue

                                    Figure 3.3: The Logic page

### 3.6 Standard

It’s a standard reclosing type aiming to support a wide range of commercially available reclosing
features: it’s possible to define the number of operations before the lockout, the reclosing time
after each operation (up to 5), the element reset time and the duration of the closing command
sent to the breaker. The Logic page is available as well.
<!-- p.10 -->

### 3.7 Standard 3 phase

It’s a standard reclosing type aiming to support a wide range of commercially available reclos-
ing features: it has the same features of the Standard recloser plus the ability to define the
trip/reclosing logic accordingly with the rules defined in the operation mode page: such rules
allow defining if, depending upon the type of fault, the trip can be a single phase trip and if the
reclosing process is started after the trip.

### 3.8 Standard for Impedance relays

It’s a standard reclosing type for the impedance devices aiming to support a wide range of
reclosing features available in the distance protections. it’s possible to define the number of
operations before the lockout, the reclosing time after each operation (up to 5), the element
reset time and the duration of the closing command sent to the breaker. It’s also possible to
set the reclosing time after the first operation if such operation is a single phase trip. The Logic
page is available as well as the ability to define the trip/reclosing logic accordingly with the
rules defined in the operation mode page. This logic is based on the info coming from the trip
elements or, if the signal is connected, on the value of the wfaulttype signal (usually coming
from the distance protection starting element).
<!-- p.11 -->

## 4 Input Parameters definition

### 4.1 RecloserType (TypRecloser)

                                    Description                                               Unit
    Parameter
    Prefblock                       Pointer to another recloser block. It’s must filled if
                                    more than one reclosing block is used in the same
                                    block definition diagram (i.e. for the CPS reclosers).
    Groundlogic                     Flag defining if the recloser unit block is a phase or    Y/N
                                    a ground unit
    RTCC1op                         Range of the number of operations using TCC1 as
                                    tripping characteristic (CPS Form 4C only)
    Roplockout                      Range of the number of operations before the
                                    lockout
    Rresettime                      Range of the recloser reset time                          s
    Rrecltime1                      Range of the reclosing time after the first operation     s
    Rrecltime11ph                   Range of the reclosing time after the first operation     s
                                    for single phase faults (impedance device recloser
                                    only)
    Rrecltime2                      Range of the reclosing time after the second              s
                                    operation
    Rrecltime3                      Range of the reclosing time after the third operation     s
    Rrecltime4                      Range of the reclosing time after the 4th operation       s
    Rrecltime5                      Range of the reclosing time after the 5th operation       s
    Rclosingcomtime                 Range of the duration of the closing time                 s
                                    (impedance relay only)
    Rmaxseqcpsno                    Range of the maximum number of operations
                                    during which the sequence coordination is active
                                    (CPS Form 5 only)
    Rfasttripdislock                Range of the maximum number of operation before
                                    lockout when the fasttrips are disabled (CPS Form
                                    5 only)
    RSEFtriptolock                  Range of the maximum number of operation of the
                                    Sensitive Earth Fault element (CPS Form 4C)
    Rclactivationt                  Range of the Cold Load Element activation time            s
                                    (CPS Form 5 and FX-FXA-FXB)
    Rcltripstolockout               Range of the Cold Load Element number of
                                    operations before lockout (CPS Form 5 and
                                    FX-FXA-FXB)
    Rclrecloseinterval              Range of the Cold Load Element reclosing Interval         s
                                    (CPS Form 5 only)
    Rresettimeunit                  Unit of the range of the recloser reset time              (s/cycles)
    Rclosingcomtimeunit             Unit of the range of the duration of the closing time     (s/cycles)
                                    (impedance relay only)
    Rrecltime1unit                  Unit of the range of the reclosing time after the first   (s/cycles)
                                    operation
<!-- p.12 -->

    Parameter                       Description                                               Unit
    Rrecltime11phunit               Unit of the range of the reclosing time after the first   (s/cycles)
                                    operation for single phase faults (impedance device
                                    recloser only)
    Rrecltime2unit                  Unit of the range of the reclosing time after the         (s/cycles)
                                    second operation
    Rrecltime3unit                  Unit of the range of the reclosing time after the third   (s/cycles)
                                    operation
    Rrecltime4unit                  Unit of the range of the reclosing time after the 4th     (s/cycles)
                                    operation
    Rrecltime5unit                  Unit of the range of the reclosing time after the 5th     (s/cycles)
                                    operation
    Rclactivationtunit              Unit of the range of the Cold Load Element                (s/cycles)
                                    activation time (CPS Form 5 and FX-FXA-FXB)
    Rclrecloseintervalunit          Unit of the range of the Cold Load Element                (s/cycles)
                                    reclosing Interval (CPS Form 5 only)

### 4.2 RecloserElement (RelRecloser)

                                    Description                                               Unit
    Parameter
    Reclnotactive                   Flag to enable/disable the recloser operations            Y/N
    Grtripblock                     Flag to enable/disable the ground operations              Y/N
                                    (ground recloser only)
    SEFtripblock                    Flag to enable/disable the Sensitive Earth Fault          Y/N
                                    Element
    TCC1op                          Number of operations using TCC1 as tripping
                                    characteristic (CPS Form 4C only)
    Oplockout                       Number of operations before the lockout
    Resettime                       Recloser reset time                                       s
    Recltime1                       Reclosing time after the first operation                  s
    Recltime11ph                    Reclosing time after the first operation for single       s
                                    phase faults (impedance device recloser only)
    Recltime2                       Reclosing time after the second operation                 s
    Recltime3                       Reclosing time after the third operation                  s
    Recltime4                       Reclosing time after the 4th operation                    s
    Recltime5                       Reclosing time after the 5th operation                    s
    Closingcomtime                  Duration of the closing time (impedance relay only)       s
    Seqaccessory                    Flag to enable/disable the sequence accessory             Y/N
                                    features
    Maxseqcpsno                     Maximum number of operations during which the
                                    sequence coordination is active (CPS Form 5 only)
    Groundtripprec                  Flag to enable/disable the ground trip precedence         Y/N
                                    feature
    Fasttripdisabl                  Flag to enable/disable the Fast trip disabled feature     Y/N
<!-- p.13 -->

    Parameter                       Description                                               Unit
    Fasttripdislock                 Maximum number of operation before lockout when
                                    the fasttrips are disabled (CPS Form 5 only)
    SEFtriptolock                   Maximum number of operation of the Sensitive
                                    Earth Fault element (CPS Form 4C)
    Clenable                        Flag to enable/disable the Cold Load feature              Y/N
    Clactivationt                   Cold Load Element activation time (CPS Form 5             s
                                    and FX-FXA-FXB)
    Cltripstolockout                Cold Load Element number of operations before
                                    lockout (CPS Form 5 and FX-FXA-FXB)
    Clrecloseinterval               Cold Load Element reclosing Interval (CPS Form 5          s
                                    only)
    Hctrip1enable                   Flag to enable/disable the high current element           Y/N
                                    during the first operation (CPS reclosers only)
    Hctrip2enable                   Flag to enable/disable the high current element           Y/N
                                    during the second operation (CPS reclosers only)
    Hctrip3enable                   Flag to enable/disable the high current element           Y/N
                                    during the third operation (CPS reclosers only)
    Hctrip4enable                   Flag to enable/disable the high current element           Y/N
                                    during the 4th operation (CPS reclosers only)
    Hctrip5enable                   Flag to enable/disable the high current element           Y/N
                                    during the 5th operation (CPS reclosers only)
    hcl1active                      Flag to enable/disable the high current to lockout        Y/N
                                    element during the first operation (CPS reclosers
                                    only)
    hcl2active                      Flag to enable/disable the high current to lockout        Y/N
                                    element during the second operation (CPS
                                    reclosers only)
    hcl3active                      Flag to enable/disable the high current to lockout        Y/N
                                    element during the third operation (CPS reclosers
                                    only)
    hcl4active                      Flag to enable/disable the high current to lockout        Y/N
                                    element during the 4th operation (CPS reclosers
                                    only)
    Operationmode                   Reclooser Operation mode; if the recloser type is
                                    CPS Form 5 it can be Three Phase Trip - Three
                                    Phase Lockout or Single Phase Trip - Three Phase
                                    Lockout or Single Phase Trip - Single Phase
                                    Lockout.
                                    If the recloser type is Standard for Impedance
                                    relays it can be 3-pole auto reclosing for all types of
                                    faults or 1-pole auto reclosing for 1 phase faults, no
                                    reclosing for multi-phase faults or 1-pole auto
                                    reclosing for 1 phase faults and for 2-phases faults
                                    without earth, no reclosing for multi-phase faults or
                                    1-pole auto reclosing for 1 phase and 3 pole auto
                                    reclosing for multi-phase faults or 1-pole auto
                                    reclosing for 1 phase faults and for 2-phases faults
                                    without earth, 3-pole auto reclosing for other faults
    Starttimeframe                  Parameter allowing to set the recloser current
                                    operation
<!-- p.14 -->

    Parameter                       Description                                         Unit
    Ilogic                          Matrix containing the rules to enable/disable the
                                    associated protective blocks during each recloser
                                    operation
<!-- p.15 -->

## 5 Input/output Signals definition

    Input Signal                    Description                                     Unit
    wphase start                    Phase element start signal
    wphase start A                  Phase A element start signal
    wphase start B                  Phase B element start signal
    wphase start C                  Phase C element start signal
    wground start                   Ground element start signal
    wground start A                 Ground A element start signal
    wground start B                 Ground B element start signal
    wground start C                 Ground C element start signal
    wfaulttype                      The Fault type id (ABC = 1, AG=2, BG=3, CG=4,
                                    AB=5, BC=6, CA=7, ABG=8, BCG=9, CAG=10)
    wOverMinI                       Current present flag
    wOverMinI A                     Current phase A present flag
    wOverMinI B                     Current phase B present flag
    wOverMinI C                     Current phase C present flag

                                    Description                                     Unit
    Output Signal
    yblock TOC1                     TOC1 block signal
    yblock TOC1 A                   TOC1 Phase A block signal
    yblock TOC1 B                   TOC1 Phase B block signal
    yblock TOC1 C                   TOC1 Phase C block signal
    yblock TOC2                     TOC2 block signal
    yblock TOC2 A                   TOC2 Phase A block signal
    yblock TOC2 B                   TOC2 Phase B block signal
    yblock TOC2 C                   TOC2 Phase C block signal
    yblock TOC3                     TOC3 block signal
    yblock TOC3 A                   TOC3 Phase A block signal
    yblock TOC3 B                   TOC3 Phase B block signal
    yblock TOC3 C                   TOC3 Phase C block signal
    yblock TOC4                     TOC4 block signal
    yblock TOC4 A                   TOC4 Phase A block signal
    yblock TOC4 B                   TOC4 Phase B block signal
    yblock TOC4 C                   TOC4 Phase C block signal
    yblock TOC5                     TOC5 block signal
    yblock TOC5 A                   TOC5 Phase A block signal
    yblock TOC5 B                   TOC5 Phase B block signal
    yblock TOC5 C                   TOC5 Phase C block signal
    yblock CLTOC                    Cold Load TOC block signal
    yblock CLTOC A                  Cold Load TOC Phase A block signal
    yblock CLTOC B                  Cold Load TOC Phase B block signal
    yblock CLTOC C                  Cold Load TOC Phase C block signal
<!-- p.16 -->

    Output Signal                   Description                                        Unit
    yblock FTDTOC                   Fast Trip disabled TOC block signal
    yblock FTDTOC A                 Fast Trip disabled TOC Phase A block signal
    yblock FTDTOC B                 Fast Trip disabled TOC Phase B block signal
    yblock FTDTOC C                 Fast Trip disabled TOC Phase C block signal
    yblock HClockout                High current block signal
    yblock Hclockout A              High current Phase A block signal
    yblock Hclockout B              High current Phase B block signal
    yblock Hclockout C              High current Phase C block signal
    yblock Hclockout1               High current 1 block signal (Form 5 only)
    yblock Hclockout1 A             High current 1 Phase A block signal(Form 5 only)
    yblock Hclockout1 B             High current 1Phase B block signal(Form 5 only)
    yblock Hclockout1 C             High current 1 Phase C block signal(Form 5 only)
    yblock Hclockout2               High current 2 block signal (Form 5 only)
    yblock Hclockout2 A             High current 2 Phase A block signal(Form 5 only)
    yblock Hclockout2 B             High current 2Phase B block signal(Form 5 only)
    yblock Hclockout2 C             High current 2 Phase C block signal(Form 5 only)
    yblock Hclockout3               High current 3 block signal (Form 5 only)
    yblock Hclockout3 A             High current 3 Phase A block signal(Form 5 only)
    yblock Hclockout3 B             High current 3Phase B block signal(Form 5 only)
    yblock Hclockout3 C             High current 3 Phase C block signal(Form 5 only)
    yblock HC                       High Current block signal
    yblock HC A                     High Current Phase A block signal
    yblock HC B                     High Current Phase B block signal
    yblock HC C                     High Current Phase C block signal
    yblock SEFTOC                   Sensitive Earth Fault block signal
    yblock Logic1                   Block output associated to Logic1
    yblock Logic2                   Block output associated to Logic2
    yblock Logic3                   Block output associated to Logic3
    yblock Logic4                   Block output associated to Logic4
    yblock Logic5                   Block output associated to Logic5
    yblock Logic6                   Block output associated to Logic6
    yblock Logic7                   Block output associated to Logic7
    yblock Logic8                   Block output associated to Logic8
    yblock Logic9                   Block output associated to Logic9
    yblock Logic10                  Block output associated to Logic10
    yblock Logic11                  Block output associated to Logic11
    yblock Logic12                  Block output associated to Logic12
    yblock Logic13                  Block output associated to Logic13
    yblock Logic14                  Block output associated to Logic14
    yblock Logic15                  Block output associated to Logic15
    yblock Logic16                  Block output associated to Logic16
    yout                            Trip signal
    yout A                          Phase A Trip signal
<!-- p.17 -->

    Output Signal                   Description           Unit
    yout B                          Phase B Trip signal
    yout C                          Phase C Trip signal
