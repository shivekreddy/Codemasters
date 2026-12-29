# PowerFactory 2025 Technical Reference: Distance Load Encroachment (RelDisloadenc, TypDisloadenc)

Source: `TechRef_RelDisloadenc.pdf`, DIgSILENT PowerFactory 2025, 21 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Features & User interface (p.5)
  - 2.1 Distance Load Encroachment (RelDisloadenc) (p.5)
    - 2.1.1 Basic data (p.5)
    - 2.1.2 Description (p.6)
  - 2.2 Distance Load Encroachment Type(TypDisloadenc) (p.6)
    - Reference block (p.6)
    - 2.2.1 Load Encroachment types (p.7)
- 3 Integration in the relay scheme (p.11)
- 4 Logic (p.13)
  - 4.1 Single phase (p.13)
    - 4.1.1 Analog (p.13)
    - 4.1.2 Digital (p.13)
  - 4.2 3 phase (p.14)
    - 4.2.1 Analog (p.14)
    - 4.2.2 Digital (p.14)
  - 4.3 6 phases (p.15)
    - 4.3.1 Analog (p.15)
    - 4.3.2 Digital (p.15)
- A Parameter Definitions (p.16)
  - A.1 Distance Load Encroachment Type (TypDisloadenc) (p.16)
  - A.2 Distance Load Encroachment Element (RelDisloadenc) (p.17)
- B Signal Definitions (p.18)
  - B.1 Single phase (p.18)
  - B.2 3 phase (p.18)
  - B.3 6 phase (p.19)

---
<!-- p.5 -->

## 1 General Description

The Distance Load Encroachment implements in the RX diagram a zone which can be entered
by the system impedance working point under normal operation conditions without tripping a
distance relay. It’s typically useful in case of distance relays protecting long heavily loaded lines
and can be set in many commercially available relays.

The PowerFactory Distance Load Encroachment (“RelDisloadenc” class) implements different
shapes and different signal configurations for the single phase, three phases, and six phases
Distance Load Encroachment type. Its output signal is usually used in the distance relay models
to block the distance relay trip zones.

The Distance Load Encroachment block is operational during short circuit, load flow and RMS/EMT
simulations.

## 2 Features & User interface

### 2.1 Distance Load Encroachment (RelDisloadenc)

The user can change the block settings using the “Distance load Encroachment” dialogue
(“RelDisloadenc” class). The dialogue consists of two tab pages: Basic Data, and Description.
The main settings are located in the Basic Data tab page.

#### 2.1.1 Basic data

The “Distance Load Encroachment”Basic data tab page provides a presentation area where the
red text shows some info regarding:

    • The input quantities (Unit text box which can be Earth, Phase-Phase, Multifunctional,
      Positive Sequence.
    • The load encroachment characteristic (it can be one of the following: Schweitzer, Siemens,
      ABB, GE, Toshiba 1, and Toshiba 2)

The “Basic Data” dialogue contains the following controls:

    • An editbox which allows to insert a name to identify the Load Encroachment element.
    • A pointer to a “Load Encroachment type” object which defines the Load Encroachment
      type and setting ranges.
    • A check box to disable the Load Encroachment element.
    • A set of graphical controls which allow to define the load encroachment shape.

The selected Distance Load Encroachment type (“ichatp” parameter in the “Distance load En-
croachment - Type” dialogue see 2.2.1) defines which settings are available. The settings rep-
resenting impedances can be entered in terms of primary or secondary impedance.
The graphical controls are combo boxes for ranges of discrete values (as defined in the “Dis-
tance Load Encroachment Type” dialogue, see 2.2 ) otherwise edit boxes.
The block can be disabled using the “Out of service” (“outserv” parameter) check box.
<!-- p.6 -->

#### 2.1.2 Description

The Description tab page can be used to insert some information to identify the Distance Load
Encroachment protective element (both with a generic string and with an unique textual string
similar to the Foreign Key approach used in the relational databases) and to identify the source
of the data used to create it.

### 2.2 Distance Load Encroachment Type(TypDisloadenc)

The Distance Load Encroachment block main characteristics must be configured in the “Dis-
tance Load Encroachment Type” dialogue (TypDisloadenc class). The dialogue contains an
unique page.

The followings settings can be set:

    • A name which identifies the Load Encroachment type (“loc name” parameter).
    • The number of phases (“iphases” parameter).
    • The Load Encroachment type (“ichatp”parameter).
    • The Unit type (it can be Earth, Phase-Phase, Multifunctional, Positive Sequence) (“aunit”
      setting).
    • A pointer to a Reference Block (“prefblock” parameter) which can be used to parametrize
      the impedance settings.
    • The range and the step of the variables used to represent the load encroachment shape
      (Reach (“rReach” parameter), Angle (“rAngle” parameter), RLdFw (“RLdFw” parameter),
      RLdRv (“RLdRv” parameter) etc).

#### Reference block

##### Advanced Settings

The Distance Load Encroachment element has been conceived to work also together with an-
other relay distance load encroachment element: the distance settings can be set to depend
upon the settings of a master distance block specified in the Reference block (“prefblock”setting)
control. When the master distance block has been set, the kR(“kR” parameter), the dR (“dR”
parameter), the kRFw (“kRFw” parameter), and the kRRv (“kRFw” parameter) are displayed .
The block uses the master block Relay Angle setting values which depend up on the master
load encroachment type; the impedances are calculated b For instance the resistance reach is
equal

for the GE type: “Reach′′ = “Reach′′master ∗ “kR′′ + “dR′′

for the ABB type:

                          “RLdF w′′ = “RLdF wmaster
                                             ′′
                                                    ∗ “kRF w′′ + “dR′′
                           “RLdRv = “RLdRvmaster ∗ “kRRv ′′ + “dR′′
                                  ′′         ′′

Advanced Settings The settings which define the Measurement Time (“Ts” parameter), the
Reset Time (“Tr” parameter) and the Reset Ratio (“Kr” parameter) can be found at the bottom
of the dialogue. The Reset Ratio setting is a multiplier which is used to define an impedance
reset zone smaller than the load encroachment trip zone. It is defined to avoid any toggle effect
for impedance values close to the trip zone boundary.
<!-- p.7 -->

#### 2.2.1 Load Encroachment types

The block can be configured using the “Type” (“ichatp” parameter)setting as:

##### Schweitzer

    • Siemens
    • ABB

    • GE
    • Toshiba 1
    • Toshiba 2

The following paragraphs shows the shape associated to each Type. The relationships between
the block settings and the graphical representation of the shape are displayed in the pictures.

Schweitzer :

           Figure 2.1: The DIgSILENT “Schweitzer” load encroachment characteristic
<!-- p.8 -->

##### Siemens

        Figure 2.2: The DIgSILENT “Siemens” Phase load encroachment characteristic

         Figure 2.3: The DIgSILENT “Siemens” Earth load encroachment characteristic
<!-- p.9 -->

##### ABB

               Figure 2.4: The DIgSILENT “ABB” load encroachment characteristic

##### GE

               Figure 2.5: The DIgSILENT “GE” load encroachment characteristic
<!-- p.10 -->

##### Toshiba 1

            Figure 2.6: The DIgSILENT “Toshiba 1” load encroachment characteristic

##### Toshiba 2

            Figure 2.7: The DIgSILENT “Toshiba 2” load encroachment characteristic
<!-- p.11 -->

## 3 Integration in the relay scheme

An instance of Distance Load Encroachment element (RelDisloadenc class) must be put in the
relay scheme. As already shown, there are three main versions of the block: a single phase,
a three phases version and a six phases version. The selection of the type is done by the
“No. of Phases” (“iphases” parameter) in the Distance Load Encroachment Type (“TypDisload-
enc” class). The number and the name of the input signals depends only upon which of these
versions is used. The typical connection of a 3 phase Distance Load Encroachment (“RelDis-
loadenc”class) block is showed in Figure 3.1.

Figure 3.1: The DIgSILENT PowerFactory typical connection scheme of a 3 phase Distance
Load Encroachment (“RelDisloadenc” class) block.

The “yloop” output signal of the “Load Encroachment” block is connected to the “wldblock”input
signal of the “Ph-Ph Mho 1” block which represents the first trip zone of a distance relay. The
“Load Encroachment” block calculates the phase impedances using the phase currents (“wIr A”,
“wIi A”,“wIr B”, “wIi B”, “wIr C”, “wIi C”) and the voltages (“wUr A”, “wUi A”,“wUr B”, “wUi B”,
“wUr C”, “wUi C”)provided by the “Measurement” block. The “Load Encroachment” block in-
hibits selectively the operation of the phases of the mho element identified by the value of its
“yloop” output signal.
<!-- p.12 -->

Loop signal definition

The loop signal transmits the information of the involved measurement loops with a single
binary-encoded value to avoid the need for excessive signal connections.

                                Bit      0 1 2         3      4     5
                                Loop A B C AB BC CA
                             Table 3.1: Bit-wise layout of the loop signal

The numerical value of the loop signal can then be calculated as:
                                                  5
                                                  X
                                         loop =       (bit(n) · 2n )
                                                  n=0

For example, a combination of the A, B and AB loops can be expressed as 001011 (binary is
written from right to left) and therefore results in a loop value of:

                          1 · 20 + 1 · 21 + 0 · 22 + 1 · 23 + 0 · 24 + 0 · 25 = 11

Note: This calculation can also be performed by the Microsoft Windows calculator application
     when it is set to Programmer.

Notable values of the loop signal:

0: None

7: A, B, C
56: AB, BC, CA
63: A, B, C, AB, BC, CA
<!-- p.13 -->

## 4 Logic

### 4.1 Single phase

#### 4.1.1 Analog

               Figure 4.1: The DIgSILENT Single phase Load Encroachment logic

#### 4.1.2 Digital

            Figure 4.2: The DIgSILENT Single phase Digital Load Encroachment logic
<!-- p.14 -->

### 4.2 3 phase

#### 4.2.1 Analog

             Figure 4.3: The DIgSILENT 3 phases Analog Load Encroachment logic

#### 4.2.2 Digital

             Figure 4.4: The DIgSILENT 3 phases Digital Load Encroachment logic
<!-- p.15 -->

### 4.3 6 phases

#### 4.3.1 Analog

             Figure 4.5: The DIgSILENT 6 phases Analog Load Encroachment logic

#### 4.3.2 Digital

             Figure 4.6: The DIgSILENT 6 phases Digital Load Encroachment logic
<!-- p.16 -->

## A Parameter Definitions

### A.1 Distance Load Encroachment Type (TypDisloadenc)

         Table A.1: Input parameters of Distance Load Encroachment type (TypDisloadenc)

 Parameter          Description                                                                  Unit
 loc name           The name assigned by the user to the Load Encroachment type object           Text
 iphases            Number of phases (it can be 1, 3, 6)                                         Integer
 ichatp             Load encroachment type (it can be Schweitzer, Siemens, ABB, GE,              Integer
                    Toshiba 1, Toshiba 2)
 aunit              Type of load encroachment unit (Earth, Phase-Phase, Multi-functional,        Text
                    Positive Sequence)
 prefblock          Reference block (used for a parametrized representation of the load en-      Pointer
                    croachment shape)
 rdR                Load encroachment range of the resistance additive factor with the Refer-    Text
                    ence block
 rkR                Load encroachment range of the resistance multiplicative factor with the     Text
                    Reference block
 rkRFw              Load encroachment range of the forward resistance multiplicative factor      Text
                    with the Reference block
 rkRRv              Load encroachment range of the reverse resistance multiplicative factor      Text
                    with the Reference block
 rRloadphph         Phase-Phase load encroachment resistance lower limit range (Siemens)         Text
 rRloadphe          Phase-Earth load encroachment resistance lower limit range (Siemens)         Text
 rphiloadphph       Phase-Phase load encroachment sector angle range (Siemens)                   Text
 rphiloadphe        Phase-Earth load encroachment sector angle range (Siemens)                   Text
 rZLF               Load encroachment forward direction impedance lower limit range              Text
                    (Schweitzer)
 rZLR               Load encroachment reverse direction impedance lower limit range              Text
                    (Schweitzer)
 rPLAF              Load encroachment sector forward direction positive angle range              Text
                    (Schweitzer)
 rNLAF              Load encroachment sector forward direction negative angle range              Text
                    (Schweitzer)
 rPLAR              Load encroachment sector reverse direction positive angle range              Text
                    (Schweitzer)
 rNLAR              Load encroachment sector reverse direction negative angle range              Text
                    (Schweitzer)
 rReach             Load encroachment resistance lower limit range (GE)                          Text
 rAngle             Load encroachment sector angle range (GE)                                    Text
 rRloadfw           Load encroachment forward direction resistance lower limit range (ABB)       Text
 rRloadrev          Load encroachment reverse direction resistance lower limit range (ABB)       Text
 rphiload           Load encroachment sector angle range (ABB)                                   Text
 rBFR               Load encroachment resistance lower limit range in the I quadrant (Toshiba    Text
                    1)
 rBFL               Load encroachment resistance lower limit range in the II quadrant (Toshiba   Text
                    1)
 rBRR               Load encroachment resistance lower limit range in the III quadrant           Text
                    (Toshiba 1)
 rBRL               Load encroachment resistance lower limit range in the IV quadrant            Text
                    (Toshiba 1)
 rBFLang            Load encroachment II quadrant sector angle range                             Text
 rBRLang            Load encroachment IV quadrant sector angle range                             Text
 rBND               Load encroachment resistance lower limit range (Toshiba 2)                   Text
 rBNDang            Load encroachment angle range (Toshiba 2)                                    Text
 Ts                 Measurement time                                                             Seconds
 Tr                 Reset time                                                                   Seconds
 Kr                 Reset ratio                                                                  Real number
<!-- p.17 -->

### A.2 Distance Load Encroachment Element (RelDisloadenc)

    Table A.2: Input parameters of Distance Load Encroachment element (RelDisloadenc))

 Parameter          Description                                                                Unit
 loc name           The name assigned by the user to the Load Encroachment object              Text
 typ id             Pointer to the relevant TypDisloadenc object                               Pointer
 dR                 Load encroachment resistance additive factor with the Reference block      Real number
 kR                 Load encroachment resistance multiplicative factor with the Reference      Real number
                    block
 kRFw               Load encroachment forward resistance multiplicative factor with the Ref-   Real number
                    erence block
 kRRv               Load encroachment reverse resistance multiplicative factor with the Ref-   Real number
                    erence block
 Rloadphph          Phase-Phase load encroachment resistance lower limit (Siemens)             Sec.Ohm
 Rloadphe           Phase-Earth load encroachment resistance lower limit (Siemens)             Sec.Ohm
 philoadphph        Phase-Phase load encroachment sector angle (Siemens)                       Deg
 philoadphe         Phase-Earth load encroachment sector angle (Siemens)                       Deg
 ZLF                Load encroachment forward direction impedance lower limit (Schweitzer)     Sec.Ohm
 ZLR                Load encroachment reverse direction impedance lower limit (Schweitzer)     Sec.Ohm
 PLAF               Load encroachment sector forward direction positive angle (Schweitzer)     Deg
 NLAF               Load encroachment sector forward direction negative angle (Schweitzer)     Deg
 PLAR               Load encroachment sector reverse direction positive angle (Schweitzer)     Deg
 NLAR               Load encroachment sector reverse direction negative angle (Schweitzer)     Deg
 Reach              Load encroachment resistance lower limit (GE)                              Sec.Ohm
 Angle              Load encroachment sector angle (GE)                                        Deg
 Rloadfw            Load encroachment forward direction resistance lower limit (ABB)           Sec.Ohm
 Rloadrev           Load encroachment reverse direction resistance lower limit (ABB)           Sec.Ohm
 phiload            Load encroachment sector angle range (ABB)                                 Deg
 BFR                Load encroachment resistance lower limit in the I quadrant (Toshiba 1)     Sec.Ohm
 BFL                Load encroachment resistance lower limit in the II quadrant (Toshiba 1)    Sec.Ohm
 BRR                Load encroachment resistance lower limit in the III quadrant (Toshiba 1)   Sec.Ohm
 BRL                Load encroachment resistance lower limit in the IV quadrant (Toshiba 1)    Sec.Ohm
 BFLang             Load encroachment II quadrant sector angle                                 Deg
 BRLang             Load encroachment IV quadrant sector angle                                 Deg
 BND                Load encroachment resistance lower limit range (Toshiba 2)                 Sec.Ohm
 BNDang             Load encroachment angle range (Toshiba 2)                                  Deg
<!-- p.18 -->

## B Signal Definitions

### B.1 Single phase

 Table B.1: Input/output signals of the single phase Load Encroachment element (CalDisload-
 enc1p )

 Name          Description                                  Unit                                  Type   Model
 Ir            Operating Current real part                  Sec Amps                              IN     Any
 Ii            Operating Current imaginary part             Sec Amps                              IN     Any
 Ur            Polarizing Voltage real part                 Sec Volt                              IN     Any
 Ui            Polarizing Voltage imaginary part            Sec Volt                              IN     Any
 R             Resistance                                   Sec Ohm                               IN     Any
 X             Inductance                                   Sec Ohm                               IN     Any
 wsupadd       Supervisioning signal                        Seconds( or 1/0 RMS/EMT simulation)   IN     Any
 yout          Tripping signal/time                         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any

### B.2 3 phase

        Table B.2: Input/output signals of 3 phase Load Encroachment element (CalDisloadenc)

 Name          Description                                  Unit                                  Type   Model
 Ir A          Operating current phase A-Phase B real       Sec Amps                              IN     Any
               part
 Ii A          Operating current phase A-Phase B imag-      Sec Amps                              IN     Any
               inary part
 Ir B          Operating current phase B-Phase C real       Sec Amps                              IN     Any
               part
 Ii B          Operating current phase B-Phase C            Sec Amps                              IN     Any
               imaginary part
 Ir C          Operating current phase C-Phase A real       Sec Amps                              IN     Any
               part
 Ii C          Operating current phase C-Phase A            Sec Amps                              IN     Any
               imaginary part
 Ur A          Polarizing voltage phase A-Phase B real      Sec V                                 IN     Any
               part
 Ui A          Polarizing voltage phase A-Phase B           Sec V                                 IN     Any
               imaginary part
 Ur B          Polarizing voltage phase B-Phase C real      Sec V                                 IN     Any
               part
 Ui B          Polarizing voltage phase B-Phase C           Sec V                                 IN     Any
               imaginary part
 Ur C          Polarizing voltage phase C-Phase A real      Sec V                                 IN     Any
               part
 Ui C          Polarizing voltage phase C-Phase A           Sec V                                 IN     Any
               imaginary part
 Rl A          Resistance phase A-Phase B                   Sec Ohm                               IN     Any
 Xl A          Inductance phase A-Phase B                   Sec Ohm                               IN     Any
 Rl B          Resistance phase B-Phase C                   Sec Ohm                               IN     Any
 Xl B          Inductance phase B-Phase C                   Sec Ohm                               IN     Any
 Rl C          Resistance phase C-Phase A                   Sec Ohm                               IN     Any
 Xl C          Inductance phase C-Phase A                   Sec Ohm                               IN     Any
 wsupadd       Supervisioning signal                        Seconds( or 1/0 RMS/EMT simulation)   IN     Any
 yout          Tripping signal/time                         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout A        Phase A Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout B        Phase B Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout C        Phase C Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yloop         ID of the loop impedances in the trip zone   Integer                               OUT    Any
<!-- p.19 -->

### B.3 6 phase

    Table B.3: Input/output signals of 6 phase Load Encroachment element (CalDisloadenc6p)

 Name        Description                                  Unit                                  Type   Model
 Ir A        Operating current phase A-Phase B real       Sec Amps                              IN     Any
             part
 Ii A        Operating current phase A-Phase B imag-      Sec Amps                              IN     Any
             inary part
 Ir B        Operating current phase B-Phase C real       Sec Amps                              IN     Any
             part
 Ii B        Operating current phase B-Phase C            Sec Amps                              IN     Any
             imaginary part
 Ir C        Operating current phase C-Phase A real       Sec Amps                              IN     Any
             part
 Ii C        Operating current phase C-Phase A            Sec Amps                              IN     Any
             imaginary part
 Igr A       Operating current phase A real part          Sec Amps                              IN     Any
 Igi A       Operating current phase A imaginary part     Sec Amps                              IN     Any
 Igr B       Operating current phase B real part          Sec Amps                              IN     Any
 Igi B       Operating current phase B imaginary part     Sec Amps                              IN     Any
 Igr C       Operating current phase C real part          Sec Amps                              IN     Any
 Igi C       Operating current phase C imaginary part     Sec Amps                              IN     Any
 Ur A        Polarizing voltage phase A-Phase B real      Sec V                                 IN     Any
             part
 Ui A        Polarizing voltage phase A-Phase B           Sec V                                 IN     Any
             imaginary part
 Ur B        Polarizing voltage phase B-Phase C real      Sec V                                 IN     Any
             part
 Ui B        Polarizing voltage phase B-Phase C           Sec V                                 IN     Any
             imaginary part
 Ur C        Polarizing voltage phase C-Phase A real      Sec V                                 IN     Any
             part
 Ui C        Polarizing voltage phase C-Phase A           Sec V                                 IN     Any
             imaginary part
 Ugr A       Polarizing voltage phase A real part         Sec V                                 IN     Any
 Ugi A       Polarizing voltage phase A imaginary part    Sec V                                 IN     Any
 Ugr B       Polarizing voltage phase B real part         Sec V                                 IN     Any
 Ugi B       Polarizing voltage phase B imaginary part    Sec V                                 IN     Any
 Ugr C       Polarizing voltage phase C real part         Sec V                                 IN     Any
 Ugi C       Polarizing voltage phase C imaginary part    Sec V                                 IN     Any
 RA          Resistance phase A                           Sec Ohm                               IN     Any
 XA          Inductance phase A                           Sec Ohm                               IN     Any
 RB          Resistance phase B                           Sec Ohm                               IN     Any
 XB          Inductance phase B                           Sec Ohm                               IN     Any
 RC          Resistance phase C                           Sec Ohm                               IN     Any
 XC          Inductance phase C                           Sec Ohm                               IN     Any
 Rl A        Resistance phase A-Phase B                   Sec Ohm                               IN     Any
 Xl A        Inductance phase A-Phase B                   Sec Ohm                               IN     Any
 Rl B        Resistance phase B-Phase C                   Sec Ohm                               IN     Any
 Xl B        Inductance phase B-Phase C                   Sec Ohm                               IN     Any
 Rl C        Resistance phase C-Phase A                   Sec Ohm                               IN     Any
 Xl C        Inductance phase C-Phase A                   Sec Ohm                               IN     Any
 wsupadd     Supervisioning signal                        Seconds( or 1/0 RMS/EMT simulation)   IN     Any
 yout        Tripping signal/time                         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout A      Phase A Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout B      Phase B Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout C      Phase C Tripping signal/time                 Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout AB     Phase A-Phase B Tripping signal/time         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout BC     Phase B-Phase C Tripping signal/time         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yout CA     Phase C-Phase A Tripping signal/time         Seconds( or 1/0 RMS/EMT simulation)   OUT    Any
 yloop       ID of the loop impedances in the trip zone   Integer                               OUT    Any
