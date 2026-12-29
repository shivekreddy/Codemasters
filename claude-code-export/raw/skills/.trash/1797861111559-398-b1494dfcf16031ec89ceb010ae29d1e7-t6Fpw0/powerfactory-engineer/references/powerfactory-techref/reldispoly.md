# PowerFactory 2025 Technical Reference: Distance Polygon (RelDispoly, TypDispoly)

Source: `TechRef_RelDispoly.pdf`, DIgSILENT PowerFactory 2025, 50 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.5)
- 2 Features & User interface (p.6)
  - 2.1 Distance Polygon (RelDispoly) (p.6)
    - 2.1.1 Basic data (p.6)
    - 2.1.2 Description (p.6)
  - 2.2 Distance Polygonal Type (TypDispoly) (p.6)
    - 2.2.1 Polygon Settings (p.6)
    - 2.2.2 Advanced Settings (p.28)
- 3 Integration in the relay scheme (p.29)
  - 3.1 Calculation method (p.30)
- 4 Logic (p.31)
  - 4.1 Single phase (p.31)
    - 4.1.1 Asea RAZFE (p.31)
    - 4.1.2 Block logic (p.32)
    - 4.1.3 Directional logic (p.32)
  - 4.2 3 phase (p.33)
    - 4.2.1 ABB (R,X) (p.34)
  - 4.3 6 phase (p.35)
    - 4.3.1 ABB (R,X) (p.35)
    - 4.3.2 Siemens (R,X) (p.36)
    - 4.3.3 Block logic (p.37)
    - 4.3.4 Directional logic (p.37)
    - 4.3.5 Phase/Ground Directional logic (p.38)
  - 4.4 Polygonal side calculation logic (p.39)
    - 4.4.1 Non directional (p.39)
    - 4.4.2 Directional) (p.39)
  - 4.5 Polygonal Siemens(R,X) calculation logic (p.40)
- A Parameter Definitions (p.41)
  - A.1 Distance Polygonal Type (TypDispoly) (p.41)
  - A.2 Distance Polygonal Element (RelDispoly) (p.42)
- B Signal Definitions (p.43)
  - B.1 Single phase (p.43)
    - B.1.1 RAZFE (p.43)
  - B.2 3 phase (p.44)
    - B.2.1 ABB (R,X) (p.44)
  - B.3 6 phase (p.45)
    - B.3.1 ABB (R,X) (p.45)
    - B.3.2 Siemens (R,X) (p.46)

---
<!-- p.5 -->

## 1 General Description

The Distance Polygonal “RelDispoly” block implements the typical polygonal and quadrilateral
impedance distance protection . The type of the distance shape can be one of the following:

    • Generic quadrilateral.                          • GE polygonal.
    • Generic polygonal.
                                                      • EPAC quadrilateral.
    • ABB polygonal.
    • Siemens polygonal.                              • Asea RAZFE.

The Quadrilateral types create in the R-X diagram a distance zone with a shape similar to the
shape represented here below in Figure 1.1:

                      Figure 1.1: The DIgSILENT Quadrilateral distance shape.

The Polygonal types create in the R-X diagram a distance zone with a shape similar to the
shape represented here below in Figure 1.2:

                         Figure 1.2: The DIgSILENT Polygon distance shape.

The Distance Polygonal “RelDispoly” block is operational during short circuit, load flow and
RMS/EMT simulations.
<!-- p.6 -->

## 2 Features & User interface

### 2.1 Distance Polygon (RelDispoly)

The user can change the block settings using the “Distance polygon” dialogue (“RelDispoly”
class). The dialogue consists of 2 tab pages: Basic Data, and Description. The main settings
are located in the Basic Data tab page.

#### 2.1.1 Basic data

The “Distance polygon” Basic data tab page provides a presentation area where the red text
shows some info regarding:

    • The international symbols used to represent the block protective function.
    • The protection zone number implemented by the block.
    • Which currents are measured by the block.
    • The type of polygonal/quadrilateral characteristic (i.e. “Polygonal (90°)”)

The block can be disabled using the “Out of service” check box. A directional feature can be
set using the “Tripping direction” combo box. Please notice that the directional logic relies on
a separate block (Distance Directional “RelDisdir” class). The controls are combo boxes for
ranges of discrete values or otherwise edit boxes. The settings representing impedances can
be entered in terms of primary impedance or in terms of secondary impedance. The selected
type of polygonal characteristic (see 2.2.1) defines which settings are available.

#### 2.1.2 Description

The Description tab page can be used to insert some information to identify the Distance Polyg-
onal protective element (both with a generic string and with an unique textual string similar to
the Foreign Key approach used in the relational databases) and to identify the source of the
data used to create it.

### 2.2 Distance Polygonal Type (TypDispoly)

The Distance Polygon block main characteristics must be configured in the “Distance Polygon
Type” dialogue (TypDispoly class). The dialogue contains two tab pages: Polygon Settings, and
Advanced settings.

#### 2.2.1 Polygon Settings

The Polygon Settings tab page contains most of the controls used to configure the Distance
Polygon block. The followings settings can be set:

    • The block IEC and ANSI symbol (the entered text is displayed in the Distance Polygon
      (RelDispoly) dialogue).
<!-- p.7 -->

    • The number of phases (“iphases” setting).
    • The unit type (Phase-Phase, Earth, 3-Phase, Multifunctional. “aunit” setting).
    • The number of the protective zone modelled by the Polygonal/Quadrilateral characteristic
      (“izone” setting).
    • The purpose for which the zone is used (Zone, Starting,Overreach zone, Power Swing,
      “iusage” setting).
    • A reference block (optional).
    • The Polygon type (“ichatp” setting).
    • Which directional features can be set (Forward, Reverse, None, “idirpos” setting).
    • The range and the step of the settings used to represent the quadrilateral/polygonal (see
      A.1)).

Please note that the shape (“isiemrx”) setting has been added to support manufacturer specific
shapes and is displayed only for some Types; when the Siemens (R,X) type is set the following
Shapes are available

    • R,X
    • R,X Z-red
    • R,X, rev. X

when the Quadrilateral (Z) type is set the following Shapes are available

    • Standard
    • REL 512

when the ABB (R,X) type is set the following Shapes are available

    • 5xx
    • 316
    • 6xx
    • 6xx series comp line

when the Quad (Beta) type is set the following Shapes are available

    • Standard
    • AEG/Alstom

##### Reference block

The Distance Polygon (“RelDispoly”) element has been conceived to work together with other
relay distance elements like other Distance Polygon (“RelDispoly”) elements and the Distance
Mho (“RelDismho”) elements: the distance settings can be set to depend upon the settings of a
master distance block specified in the Reference block (“prefblock” setting) control.
<!-- p.8 -->

When the master distance block has been set, the following settings are displayed:

    • dR (“dR” setting)

    • dX (“dX” setting)
    • kR (“kR” setting)
    • kX (“kX” setting)
    • dZ (“dZ” setting)

and all other setting are hidden.

##### Polygon types

The shape generated by the block can be configured using one of the following Types:

    • Quadrilateral
    • Quadrilateral Offset
    • Polygonal (+R, +X)

    • Polygonal (90°)
    • Polygonal (Beta)
    • Siemens (R,X)
    • Quadrilateral Z

    • ABB(R,X)
    • ASEA RAZFE
    • Quad (Beta)

    • Quad Offset (Siemens 7SL32)
    • EPAC Quadrilateral
    • Quadrilateral Z (2)

The following paragraphs shows the shape associated to each Type. The relationships between
the block settings and the graphical representation of the shape are displayed in the pictures.
<!-- p.9 -->

##### Quadrilateral

It represents a generic quadrilateral shape. The directional block settings are directly applied to
the trip zone shape , the -R Resistance (“Rmin”) variable creates a cut area on the left part of
the diagram. The block must be always directional controlled (forward or reverse).

                    Figure 2.1: The DIgSILENT “Quadrilateral” type characteristic

+R Resistance (“Rmax”), can be defined in:

    • sec. Ohm (secondary Ohm)
    • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

-R Reach (“Rmin”), can be defined in:

    • sec. Ohm (secondary Ohm) as positive value
    • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
    • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
    • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

Relay Angle (“phi”) and +X Angle (“beta”) are in degrees.
<!-- p.10 -->

##### Quadrilateral Offset

The “Quadrilateral Offset” type represents a generic quadrilateral shape. The block is non-
directional.

                Figure 2.2: The DIgSILENT “Quadrilateral offset” type characteristic

+R Reach (“Rmax”), can be defined in:

    • sec. Ohm (secondary Ohm)
    • R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

-R Reach (“Rmin”), can be defined in:

    • sec. Ohm (secondary Ohm) as positive value
    • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
    • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
    • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

-X Reach (“Xmin”), can be defined in:

    • sec. Ohm (secondary Ohm) as positive value
    • -R Ratio (-R/X): -R Resistance = -R Ratio * (+X Reach)
    • -R Ratio (-R/R): -R Resistance = -R Ratio * (+R Resistance)
    • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

Relay Angle, +X Angle and X Angle are in degrees
<!-- p.11 -->

##### Polygonal (+R, +X)

It is a simplified version of the Quadrilateral type: the main difference is that the -R resistance
(“Rmin”) variable is missing. The directional block settings are applied to the trip zone shape.
The block must be directional controlled (forward or reverse).

                Figure 2.3: The DIgSILENT “Polygonal (+R, +X)” type characteristic

+R Resistance (“Rmax”), can be defined in:

    • sec. Ohm (secondary Ohm)
    • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

Relay Angle (“phi”) and +X Angle (“beta”) are in degrees.
<!-- p.12 -->

##### Polygonal (90°)

It is a polygonal distance trip zone: an additional side is defined by the Tilt Resistance parame-
ter. The directional block settings are applied to the trip zone shape. The -X Reach parameter
is used if the characteristic is non-directional controlled.

                    Figure 2.4: The DIgSILENT “Polygonal (90°)” type characteristic

+R Resistance (“Rmax”), can be defined in:

     • sec. Ohm (secondary Ohm)
     • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

Tilt Resistance (“Rtilt”), can be defined in:

     • sec. Ohm (secondary Ohm)
     • Rt Ratio (R/X): Tilt Resistance = Rt Ratio * (+X Reach)
     • Rt Ratio (R/+R): Tilt Resistance = Rt Ratio*(+R Resistance)
     • “Relay Angle”: Tilt Resistance = +X Reach / tan(α)

-R Resistance (“Rmin”), can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -R Ratio (-R/X): -R Resistance = -R Ratio * (+X Reach)
     • -R Ratio (-R/R): -R Resistance = -R Ratio * (+R Resistance)
     • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

-X Reach (“Xmin”) is only valid if the “External Directional” parameter is disabled and can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -X/X Ratio: -X Reach = “-X/X Ratio” * (+X Resistance)

Relay Angle (“phi”) is in degree
<!-- p.13 -->

##### Polygonal (Beta)

It is a custom polygonal distance trip zone, similar to the “Polygonal (90°)” type: also in this case
the Tilt Resistance (“Rtilt”) parameter is present but the +X angle (“beta”) parameter allows to
define the angle of the upper right part of the zone. The directional block settings are applied
to the trip zone shape. The -X Reach (“Xmin”) parameter is used if the characteristic is non-
directional controlled.

                   Figure 2.5: The DIgSILENT “Polygonal (Beta)” type characteristic

Relay Angle (“phi”) and +X Angle (“beta”) are in degrees.
+R Resistance (“Rmax”), can be defined in:

     • sec. Ohm (secondary Ohm)
     • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

Tilt Resistance (“Rtilt”), can be defined in:

     • sec. Ohm (secondary Ohm)
     • Rt Ratio (R/X): Tilt Resistance = Rt Ratio * (+X Reach)
     • Rt Ratio (R/+R): Tilt Resistance = Rt Ratio*(+R Resistance)
     • “Relay Angle”: Tilt Resistance = +X Reach / tan(α)

-R Reach (“Rmin”), can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
     • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
     • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

-X Reach (“Xmin”), only valid if the External Directional parameter is disabled, can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -X/X Ratio: -X Reach = -X/X Ratio * (+X Reach)
<!-- p.14 -->

##### Siemens (R,X)

It implements the distance trip zone present in the Siemens relays (i.e. 7SAxxx family): it
is basically a “Polygonal (+R, +X)” zone but the same parameters, when the “+R resistance”
parameter is replaced by the “+R resistance (PH-E)” parameter, define also the ground trip
zone. When the “Siemens (R, X)” type is selected the Unit variable is set automatically equal to
Multifunctional; to guarantee a correct behaviour of the block this selection must be left as it is.
To handle the first zone (load reduction) or the fifth zone (reverse reactance) of the 7SA522 the
following Shape (“isiemrx”) are available:

    • R,X
    • R,X Z-red (first zone, additional parameter to define the X angle)

    • R,X rev.X (fifth zone, additional parameter to define the reverse reach)

Relay Angle and +X Angle are in degrees. Tilt Resistance (available only if shape type = “R,X,
Z-red.”) is equal to (+X Reach) / tan(α)

    Figure 2.6: The DIgSILENT “Siemens (R,X) R,X phase and ground” type characteristic
<!-- p.15 -->

 Figure 2.7: The DIgSILENT “Siemens (R,X) R,X Z-red phase and ground” type characteristic

 Figure 2.8: The DIgSILENT “Siemens (R,X) R,X rev.X phase and ground” type characteristic
<!-- p.16 -->

##### Quadrilateral Z

The “Quadrilateral Z” type is similar to the “Quadrilateral” type but the “X Reach” parameter is
replaced by the “Z Reach” (“Zmax”) parameter. The characteristic can be directional controlled
(forward or reverse). To handle the ABB REL 512 shape the following Shape (“isiemrx”) are
available:

    • Standard
    • REL 512

            Figure 2.9: The DIgSILENT “Quadrilateral Z Standard” type characteristic

+R Resistance (“Rmax”) can be defined in:

    • sec. Ohm (secondary Ohm)
    • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

Please notice that (+X Reach)= Z Reach * sin(α) -R Reach (“Rmin”) can be defined in:

    • sec. Ohm (secondary Ohm) as positive value
    • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
    • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
    • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

Relay Angle and +X Angle are in degrees.
<!-- p.17 -->

            Figure 2.10: The DIgSILENT “Quadrilateral Z REL 512” type characteristic
<!-- p.18 -->

##### ABB(R,X)

It implements the distance trip zone present in the ABB relays (i.e. REL5xx family): the name of
the parameters is exactly the same present in the ABB relay manuals. When the “ABB (R, X)”
type is selected the “Unit” variable is set automatically equal to “Phase-Phase”; please note that
different parameters are available when the “Earth” unit variable is set. To handle the different
ABB relay models the following Shape (“isiemrx” parameter) items are available:

    • 5xx
    • 316
    • 6xx

    • 6xx series comp line

    Figure 2.11: The DIgSILENT “ABB (R,X) “5xx” shape” phase-phase type characteristic
<!-- p.19 -->

    Figure 2.12: The DIgSILENT “ABB (R,X) “5xx” shape” phase-ground type characteristic

    Figure 2.13: The DIgSILENT “ABB (R,X) “316” phase-phase shape” type characteristic
<!-- p.20 -->

    Figure 2.14: The DIgSILENT “ABB (R,X) “316” phase-ground shape” type characteristic

    Figure 2.15: The DIgSILENT “ABB (R,X) “6xx” phase-phase shape” type characteristic
<!-- p.21 -->

    Figure 2.16: The DIgSILENT “ABB (R,X) “6xx” phase-ground shape” type characteristic

Figure 2.17: The DIgSILENT “ABB (R,X) “6xx” series comp line phase-phase shape” type
characteristic
<!-- p.22 -->

Figure 2.18: The DIgSILENT “ABB (R,X) “6xx” series comp line phase-ground shape” type
characteristic
<!-- p.23 -->

##### ASEA RAZFE

It implements the distance trip zone present in the Asea RAZFE relay. The internal logic to
detect the position of the power system working point models exactly the logic used by the
ASEA RAZFE relay.

                  Figure 2.19: The DIgSILENT “ASEA RAZFE” type characteristic

+R Resistance can be defined in:

    • sec. Ohm (secondary Ohm)
    • Ratio (+R/+X):+R Resistance = Ratio (+R/+X)*(+X Reach)
<!-- p.24 -->

##### Quad (Beta)

It represents a quadrilateral shape with a tilt resistance. The directional block settings are
directly applied to the trip zone shape, the “-R Resistance” variable creates a cut area on the
left part of the diagram and the “-X Reactance” a cut on the bottom part of the diagram.

                    Figure 2.20: The DIgSILENT “Quad (Beta)” type characteristic

+R Resistance can be defined in:

     • sec. Ohm (secondary Ohm)
     • +R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

Tilt Resistance can be defined in:

     • a) sec. Ohm (secondary Ohm)
     • Rt Ratio (R/X): Tilt Resistance = Rt Ratio * (+X Reach)
     • Rt Ratio (R/+R): Tilt Resistance = Rt Ratio*(+R Resistance)
     • “Relay Angle”: Tilt Resistance = +X Reach / tan(α)

-R Reach can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
     • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
     • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)

-X Reach is valid only if parameter: “External Directional” is disabled and can be defined in:

     • sec. Ohm (secondary Ohm) as positive value
     • -X/X Ratio: -X Reach = “-X/X Ratio” * (+X Reach)
<!-- p.25 -->

##### Quad Offset (Siemens 7SL32)

It models the quadrilateral starting distance zone available in the Siemens 7SL32 distance re-
lays.

        Figure 2.21: The DIgSILENT “Quad Offset (Siemens 7SL32)” type characteristic
<!-- p.26 -->

##### EPAC Quadrilateral)

It models the quadrilateral distance zone available in the Alstom EPAC distance relays. The
shape angle is calculated using the “R1”, “X1”, “R01”, and “X01” parameter which are part of
the Starting element of the Alstom EPAC relay models. The Starting element is an instance of
the“RelFdetalst” class; “R1”, and “X1” are part of the Basic Data tab page, “R01”, and “X01” are
part of the Underimpedance tab page.

           Figure 2.22: The DIgSILENT “EPAC Quadrilateral phase” type characteristic

          Figure 2.23: The DIgSILENT “EPAC Quadrilateral ground” type characteristic
<!-- p.27 -->

##### GE Quadrilateral (Z))

It’s a variant of the Quadrilateral Z type with some additional parameters. It has been added to
support the GE UR relay family. The additional parameters allow setting independently the right
and left side angle and position and the reverse impedance reach; both the Z reach and the
relay angle in the reverse direction can set with independent variables.The characteristic can be
directional controlled (forward or reverse).

          Figure 2.24: The DIgSILENT “GE Quadrilateral (Z) phase” type characteristic

+R Resistance can be defined in:

    • sec. Ohm (secondary Ohm)
    • R/X Ratio:+R Resistance = R/X Ratio*(+X Reach)

The Z Reach is equal to ZReach ∗ sin(α) -R Reach can be defined in:

    • sec. Ohm (secondary Ohm) as positive value
    • -R Ratio (-R/X): -R Reach = -R Ratio * (+X Reach)
    • -R Ratio (-R/R): -R Reach = -R Ratio * (+R Resistance)
    • -R Ratio (-R/-X): -R Reach = -R Ratio * (-X Reach)
<!-- p.28 -->

         Figure 2.25: The DIgSILENT “GE Quadrilateral (Z) ground” type characteristic

#### 2.2.2 Advanced Settings

The Advanced Settings tab page contains the settings which define the trip Pickup Time, the
trip Reset Time and the Reset Ratio. The Reset Ratio setting (“kr” variable) is a multiplier which
is used to define an impedance reset zone larger than the impedance trip zone. It is defined to
avoid any toggle effect for impedance values close to the trip zone boundary.
<!-- p.29 -->

## 3 Integration in the relay scheme

The Distance Polygon“RelDispoly” type class name is TypDispoly. The Distance Polygon dia-
logue class name is RelDispoly. As already shown, there are two main versions of the block:
a single phase and a three phase version. The number and the name of the input signals de-
pends upon which of these versions is used and up on the selected Type (“ichatp” variable).
The typical connection of a 3 phase Distance Polygon (“RelDispoly”class) block is showed in
Figure 3.1.

Figure 3.1: The DIgSILENT PowerFactory typical connection scheme of a 3 phase Distance
Polygon“RelDispoly” block.

The “Z1P” block models the first trip zone so usually no delay is present but, in this relay model,
a delay can be set for the first zone; for this reason the model includes the “Z1PD” block which
simulates the timer associated to the first zone. The “ZP2” block models the 2nd zone and the
delay is implemented by the “Z2PD” timer block. Identical scheme is used for the 3rd and the
4th zone blocks.
In an alternative configuration the trip of the polygonal block can be delayed connecting the
“wtimer” input of the polygonal block to the output of a timer block.

The Polygon“RelDispoly” element has been conceived to work together with the following ele-
ments:

    • Starting element (“RelFdetect” or “RelFdetsie”, or “RelFdetabb”, or “’RelFdetaegalst”, or
      “’RelFdetalst” class).
    • Polarizing element (“RelZpol” class).
    • Directional element (“RelDisdir” class).
    • Load encroachment element(“RelDisloadenc” class).
    • Power swing detection element (“RelDispspoly” class).
    • Reclosing element (“RelRecl” class).

The polygon blocks represented in Figure 3.1 are getting the input signals from the Polarizing
block (not shown in the picture), from the fault detector block (“Starting” block), from the di-
rectional block (“Dir-Z”) and the power swing detection block (“Power Swing”) : the Operating
<!-- p.30 -->

Currents(Iopr and Iopi) and Voltages(Uopr and Uopi) are coming from the Polarizing block.
The supervising signals (wsup and wloop) which enable the block to trip are provided by the
fault detector block. The directional signals (“fwdphph”, “revphph”, “fwdgnd”, and “revgnd”) are
provided by the directional block. The power swing block block inhibits the polygon block trip if a
power swing condition has been detected setting the “iblock” input signal of the polygon block.

To control a Polygon “RelDispoly” block with a reclosing element (“RelRecl” object) the “iblock”
input signal must be connected with an output signal of the reclosing element (yblock Tocx with
1 <= x <= 5 or yblock Logick with 1 <= k <= 16) . Please read the“RelRecl” documentation
for more details about the way to program a reclosing sequence.

If a reclosing element is not present the iblock signal (in the 3 phase version also iblock A,
iblock B and iblock C to act on each phase) can be used by any other element to block the
starting of the Distance polygon (“RelDispoly” class) element.

### 3.1 Calculation method

From a calculation point of view two families of polygonal/quadrilateral elements can be charac-
terized:

    • The Siemens (R,X) type

    • Any other type

When the Siemens (R,X ) type is set (“ichatp” setting) the block gets directly in the input signals
the impedance values (see B.3.2). When any other type is set the block gets the operating
current and the operating voltage value vectors.
For this reason the calculations performed by these two families of polygonal/quadrilateral ele-
ments to check if the power system working point is inside or is outside of the shape are made
using different principles:

    • the Siemens (R,X ) type block checks merely in a graphic way (even-odd algorithm) that
      the impedance point is inside the polygon.

    • Any other type block uses a vectorial approach: for each polygon (or quadrilateral) vertex
      a vector is generated; the angle between such vector multiplied by the operating current
      vector and the operating voltage vector must be smaller than 90° to declare the working
      point as internal to the shape.
<!-- p.31 -->

## 4 Logic

### 4.1 Single phase

                      Figure 4.1: The DIgSILENT Single phase Polygonal logic

#### 4.1.1 Asea RAZFE

              Figure 4.2: The DIgSILENT Single phase Asea RAZFE Polygonal logic
<!-- p.32 -->

#### 4.1.2 Block logic

                           Figure 4.3: The DIgSILENT Polygonal Block logic

#### 4.1.3 Directional logic

               Figure 4.4: The DIgSILENT Single phase Polygonal Directional logic
<!-- p.33 -->

### 4.2 3 phase

                         Figure 4.5: The DIgSILENT 3 phase Polygonal logic
<!-- p.34 -->

#### 4.2.1 ABB (R,X)

                         Figure 4.6: The DIgSILENT 3 phase ABB(R,X) logic
<!-- p.35 -->

### 4.3 6 phase

#### 4.3.1 ABB (R,X)

                         Figure 4.7: The DIgSILENT 6 phase ABB (R,X) logic
<!-- p.36 -->

#### 4.3.2 Siemens (R,X)

                      Figure 4.8: The DIgSILENT 6 phase Siemens (R,X) logic
<!-- p.37 -->

#### 4.3.3 Block logic

                    Figure 4.9: The DIgSILENT 3/6 phase Polygonal Block logic

#### 4.3.4 Directional logic

                Figure 4.10: The DIgSILENT 3/6 phase Polygonal Directional logic
<!-- p.38 -->

#### 4.3.5 Phase/Ground Directional logic

        Figure 4.11: The DIgSILENT 3/6 phase Phase/Ground Polygonal Directional logic
<!-- p.39 -->

### 4.4 Polygonal side calculation logic

When the impedance values are not provided but the operating current and the operating volt-
age values are available instead the calculation logic is based on a vectorial approach which is
different if the block is directional or not.

#### 4.4.1 Non directional

Figure 4.12: The DIgSILENT Non directional polygon side calculation logic (i.e. Quadrilateral
offset type)

#### 4.4.2 Directional)

Figure 4.13: The DIgSILENT Directional polygon side calculation logic (i.e. Quadrilateral type)
<!-- p.40 -->

### 4.5 Polygonal Siemens(R,X) calculation logic

When this polygonal type is selected the block get directly as input signal the impedance values
of the power system working point. To detect if the point is inside or outside the shape the
generic “even-odd” algorithm is used.
A general enunciation of the algorithm can be ”the rule determines the insideness of a point on
the canvas by drawing a ray from that point to infinity in any direction and counting the number
of path segments from the given shape that the ray crosses. If this number is odd, the point
is inside; if even, the point is outside”. Considering that our polygon is a simple polygon, the
DIgSILENT PowerFactory implementation of the ray casting algorithm consecutively checks in-
tersections of a ray with all sides of the polygon in turn.
More info about such algorithm can be found on Internet
(i.e. http://en.wikipedia.org/wiki/Point in polygon).

              Figure 4.14: The DIgSILENT Polygonal Siemens(R,X) calculation logic
<!-- p.41 -->

## A Parameter Definitions

### A.1 Distance Polygonal Type (TypDispoly)

                Table A.1: Input parameters of Distance Polygonal type (TypDispoly )

    Parameter        Description                                                                     Unit
    loc name         The name assigned by the user to the Polygonal type object                      Text
    sfiec            IEC symbol label displayed as info in the RelDispoly dialogue                   Text
    sfansi           ANSI symbol label displayed as info in the RelDispoly dialogue                  Text
    iphases          The number of phases                                                            Integer
    aunit            The type of trip block(it can be “Earth”, “Phase-Phase”, “3-Phase”, “Multi-     Text
                     functional”)
    izone            The number of the zone associated to the polygonal characteristic               Integer
    iusage           The usage of the polygonal characteristic (it can be 0 = “Starting zone” or 1   Integer
                     = “Zone”)
    prefblock        Reference block pointer                                                         Pointer
    ichatp           The type of polygonal block(“Quadilateral”,“Quadrilateral offset”,“Polygonal    Integer
                     (+R,+X)” etc)
    iextdir          External Directional flag                                                       Y/N
    isiemrx          Shape selector (available only when ichatp is “Siemens (R,X)”, “Quadrilateral   Integer
                     Z”, and “ABB (R,X)”
    idirpos          Available direction options (“None”, “None”, “Forward”, “None”, “Forward”,      Integer
                     “Reverse” etc)
    hsalgconf        High speed algorithm (available only when ichatp is “ABB (R,X)”)                Integer
    rXmax            Range of “+X Reach”                                                             Text
    rX1PP            Range of “X1PP”                                                                 Text
    rX1RvPP          Range of “X1RvPP”                                                               Text
    rX1PE            Range of “X1PE”                                                                 Text
    rX1RvPE          Range of “X1RvPE”                                                               Text
    rZmax            Range of “Z reach”                                                              Text
    rZmaxrev         Range of “-Z reach” (available only when ichatp is “GE Quadrilateral”           Text
    rRmax            Range of “+R Reach”                                                             Text
    iRmax            Unit used by Rmax (sec.Ohm, Ratio (+R/+X))                                      Integer
    rREmax           Range of “+R (PH-E) Reach”                                                      Text
    rkrmax           Range of “R/X Ratio”                                                            Text
    rXmin            Range of “-X Reach”                                                             Text
    iXmin            Unit used by Xmin (sec. Ohm, Ratio -X/X)                                        Integer
    rkxmin           Range of “-X/X Ratio”                                                           Text
    rRFPP            Range of “RFPP”                                                                 Text
    rRFRvPP          Range of “RFRvPP”                                                               Text
    rRFPE            Range of “RFPE”                                                                 Text
    rRFRvPE          Range of “RFRvPE”                                                               Text
    rR1PP            Range of “R1PP”                                                                 Text
    rR1PE            Range of “R1PE”                                                                 Text
    rRmin            Range of “-R Reach”                                                             Text
    iRmin            Unit used by Rmin (sec.Ohm, Ratio (-R/X), Ratio (-R/R), Ratio (-R/-X))          Integer
    rkrmin           Range of “-R Ratio”                                                             Text
    rX0PE            Range of “X0PE”                                                                 Text
    rX0RvPE          Range of “X0RvPE”                                                               Text
    rR0PE            Range of “R0PE”                                                                 Text
    rk0              Range of “k0”                                                                   Text
    rphik0           Range of “phik0”                                                                Text
    rtilt            Range of “Tilt Resistance”                                                      Text
    iRtilt           Unit used by Rtilt (sec.Ohm, Ratio (R/X), Ratio (R/+R))                         Integer
    rkrtilt          Range of “Rtilt Ratio”                                                          Text
    rphi             Range of “Relay Angle”                                                          Text
    rphi2            Range of “-Relay Angle” (available only when ichatp is“GE Quadrilateral (Z)”    Text
    ralpha           Range of “-X Angle”                                                             Text
    rbeta            Range of “+X Angle”                                                             Text
    rgamma           Range of “+R Angle” (available only when ichatp is“GE Quadrilateral (Z)”        Text
    rgamma2          Range of “-R Angle” (available only when ichatp is“GE Quadrilateral (Z)”        Text
    rdR              Range of “dR”                                                                   Text
    rdX              Range of “dX”                                                                   Text
    rkR              Range of “kR”                                                                   Text
    rkX              Range of “kX”                                                                   Text
    rdZ              Range of “dZ”                                                                   Text
<!-- p.42 -->

               Table A.1: Input parameters of Distance Polygonal type (TypDispoly )

    Parameter        Description                                                                Unit
    iz1loadcomp      Flag to enable the load compensation (ABB (R,X) type, 5xx shape only)      Integer
    rnonhomogang     Range of the non homogeneous angle (available only when ichatp is“GE       Text
                     Quadrilateral (Z)”)
    Ts               Pickup Time                                                                Seconds
    Tr               Reset Time                                                                 Seconds
    Kr               Reset Ratio                                                                Real

### A.2 Distance Polygonal Element (RelDispoly)

             Table A.2: Input parameters of Distance Polygonal element (RelDispoly))

 Parameter           Description                                                      Unit
 loc name            The name assigned by the user to the polygonal object            Text
 typ id              Pointer to the relevant TypDispoly object                        Pointer
 idir                Tripping Direction(it can be “Forward” = 0 or “Reverse” = 1 or   Integer
                     “None” = 2)
 outserv             Flag to put Out of service the element                           Integer
 Xmax                +X Reach                                                         Sec. Ohm
 cpXmax              +X Reach                                                         Primary Ohm
 Zmax                Z reach                                                          Sec. Ohm
 cpZmax              Z reach                                                          Primary Ohm
 Zmaxrev             Z reach (reverse direction)                                      Sec. Ohm
 cpZmaxrev           Z reach (reverse direction)                                      Primary Ohm
 X1PP                X1PP                                                             Sec. Ohm
 cpX1PP              X1PP                                                             Primary Ohm
 X1RvPP              X1RvPP (reverse direction)                                       Sec. Ohm
 cpX1RvPP            X1RvPP (reverse direction)                                       Primary Ohm
 X1PE                X1PE                                                             Sec. Ohm
 cpX1PE              X1PE                                                             Primary Ohm
 X1RvPE              X1RvPE (reverse direction)                                       Sec. Ohm
 cpX1RvPE            X1RvPE (reverse direction)                                       Primary Ohm
 Rmax                +R Reach                                                         Sec. Ohm / Real number
 cpRmax              +R Reach                                                         Primary Ohm / Real num-
                                                                                      ber
 Krmax               R/X Ratio                                                        Real number
 Xmin                -X Reach                                                         Sec. Ohm / Real number
 cpXmin              -X Reach                                                         Primary Ohm / Real num-
                                                                                      ber
 Kxmin               -X/X Ratio                                                       Real number
 RFPP                RFPP                                                             Sec. Ohm
 cpRFPP              RFPP                                                             Primary Ohm
 RFRvPP              RFRvPP (reverse direction)                                       Sec. Ohm
 cpRFRvPP            RFRvPP (reverse direction)                                       Primary Ohm
 RFPE                RFPE                                                             Sec. Ohm
 cpRFPE              RFPE                                                             Primary Ohm
 RFRvPE              RFRvPE (reverse direction)                                       Sec. Ohm
 cpRFRvPE            RFRvPE (reverse direction)                                       Primary Ohm
 R1PP                R1PP                                                             Sec. Ohm
 cpR1PP              R1PP                                                             Primary Ohm
 R1PE                R1PE                                                             Sec. Ohm
 cpR1PE              R1PE                                                             Primary Ohm
 Rmin                -R Reach                                                         Sec. Ohm / Real number
 cpRmin              -R Reach                                                         Primary Ohm / Real num-
                                                                                      ber
 Krmin               -R Ratio                                                         Real number
 X0PE                X0PE                                                             Sec. Ohm
 cpX0PE              X0PE                                                             Primary Ohm
 X0RvPE              X0RvPE (reverse direction)                                       Sec. Ohm
 cpX0RvPE            X0RvPE (reverse direction)                                       Primary Ohm
 R0PE                R0PE                                                             Sec. Ohm
 cpR0PE              R0PE                                                             Primary Ohm
 Rtilt               Tilt Resistance                                                  Sec. Ohm / Real number
 cpRtilt             Tilt Resistance                                                  Primary Ohm / Real num-
                                                                                      ber
<!-- p.43 -->

             Table A.2: Input parameters of Distance Polygonal element (RelDispoly))

 Parameter           Description                                                           Unit
 Krtilt              Rtilt Ratio                                                           Real number
 Phi                 Relay Angle                                                           Real number
 Phi2                Relay Angle in the reverse direction                                  Real number
 Alpha               -X Angle                                                              Real number
 Beta                +X Angle                                                              Real number
 gamma               +R Angle (available only when ichatp is“GE Quadrilateral (Z)”         Real number
 gamma2              -R Angle (available only when ichatp is“GE Quadrilateral (Z)”         Real number
 nonhomogang         Non homogeneous angle (ABB (R,X) ”6xx series comp lines”              Real number
                     shape, ph-ground)
 dR                  dR (resistance addictive factor)                                      Sec. Ohm
 cpdR                dR (resistance addictive factor)                                      Primary Ohm
 dX                  dX (reactance addictive factor)                                       Sec. Ohm
 cpdX                dX (reactance addictive factor)                                       Primary Ohm
 kR                  kR (resistance multiplicative factor)                                 Real number
 kX                  kX (reactance multiplicative factor)                                  Real number
 dZ                  dZ (impedance addictive factor)                                       Sec. Ohm
 cpdZ                dZ (impedance addictive factor)                                       Primary Ohm

## B Signal Definitions

### B.1 Single phase

 Table B.1: Input/output signals of the single phase Distance Impedance element (CalDispoly1p)

 Name         Description                                   Unit                                         Type   Model
 Iopr         Phase operating current real part             sec.A                                        IN     Any
 Iopi         Phase operating current imaginary part        sec.A                                        IN     Any
 Uopr         Operating voltage real part                   sec.V                                        IN     Any
 Uopi         Operating voltage imaginary part              sec.V                                        IN     Any
 fwd          Directional forward signal                    s (or 1/0 in dynamic simulation)             IN     Any
 rev          Directional reverse signal                    s (or 1/0 in dynamic simulation)             IN     Any
 wsup         Supervising Signal                            s (or 1/0 in dynamic simulation)             IN     Any
 wsupadd      Supervising additional signal (free signal)   s (or 1/0 in dynamic simulation)             IN     Any
 wtimer       Timer Signal(used to add an additional        s (or 1/0 in dynamic simulation)             IN     Any
              delay to the trip time)
 wldblock     Block signal coming from the Load en-                                                      IN     Any
              croachment element
 wpsblock     Block signal coming from the Power            s (or 1/0 in dynamic simulation)             IN     Any
              Swing element
 iblock       Blocking signal                               s (or 1/0 in dynamic simulation)             IN     Any
 yout         Tripping signal/time                          s (or 1/0 in dynamic simulation)             OUT    Any

#### B.1.1 RAZFE

 Table B.2: Input/output signals of the single phase RAZFE Distance Impedance element (CalD-
 ispoly1p)

 Name         Description                                   Unit                                         Type   Model
 Iopr         Phase operating current real part             sec.A                                        IN     Any
 Iopi         Phase operating current imaginary part        sec.A                                        IN     Any
 Igopr        Ground operating current real part            sec.A                                        IN     Any
 Igopi        Ground operating current imaginary part       sec.A                                        IN     Any
 Uopr         Operating voltage real part                   sec.V                                        IN     Any
 Uopi         Operating voltage imaginary part              sec.V                                        IN     Any
 Upolr        Polarizing voltage real part                  sec.V                                        IN     Any
 Upoli        Polarizing voltage imaginary part             sec.V                                        IN     Any
 fwd          Directional forward signal                    s (or 1/0 in dynamic simulation)             IN     Any
<!-- p.44 -->

 Table B.2: Input/output signals of the single phase RAZFE Distance Impedance element (CalD-
 ispoly1p)

 Name          Description                                   Unit                               Type   Model
 rev           Directional reverse signal                    s (or 1/0 in dynamic simulation)   IN     Any
 wsup          Supervising Signal                            s (or 1/0 in dynamic simulation)   IN     Any
 wsupadd       Supervising additional signal (free signal)   s (or 1/0 in dynamic simulation)   IN     Any
 wearthfault   Ground fault flag input signal                s (or 1/0 in dynamic simulation)   IN     Any
 wtimer        Timer Signal(used to add an additional        s (or 1/0 in dynamic simulation)   IN     Any
               delay to the trip time)
 iblock        Blocking signal                               s (or 1/0 in dynamic simulation)   IN     Any
 yout          Tripping signal/time                          s (or 1/0 in dynamic simulation)   OUT    Any

### B.2 3 phase

           Table B.3: Input/output signals of 3 phase Distance Polygonal element (CalDispoly )

 Name          Description                                   Unit                               Type   Model
 Iopr A        Operating current phase A real part           sec.A                              IN     Any
 Iopi A        Operating current phase A imaginary part      sec.A                              IN     Any
 Iopr B        Operating current phase B real part           sec.A                              IN     Any
 Iopi B        Operating current phase B imaginary part      sec.A                              IN     Any
 Iopr C        Operating current phase C real part           sec.A                              IN     Any
 Iopi C        Operating current phase C imaginary part      sec.A                              IN     Any
 Uopr A        Operating voltage phase A real part           sec.V                              IN     Any
 Uopi A        Operating voltage phase A imaginary part      sec.V                              IN     Any
 Uopr B        Operating voltage phase B real part           sec.V                              IN     Any
 Uopi B        Operating voltage phase B imaginary part      sec.V                              IN     Any
 Uopr C        Operating voltage phase C real part           sec.V                              IN     Any
 Uopi C        Operating voltage phase C imaginary part      sec.V                              IN     Any
 wsup A        Phase A supervising Signal                    s (or 1/0 in dynamic simulation)   IN     Any
 wsup B        Phase B supervising Signal                    s (or 1/0 in dynamic simulation)   IN     Any
 wsup C        Phase C supervising Signal                    s (or 1/0 in dynamic simulation)   IN     Any
 wsupadd       Supervising additional signal (free signal)   s (or 1/0 in dynamic simulation)   IN     Any
 wtimer        External timer input signal                   s (or 1/0 in dynamic simulation)   IN     Any
 wearth        Ground fault flag input signal                s (or 1/0 in dynamic simulation)   IN     Any
 fwd A         Phase A forward current signal                s (or 1/0 in dynamic simulation)   IN     Any
 fwd B         Phase B forward current signal                s (or 1/0 in dynamic simulation)   IN     Any
 fwd C         Phase C forward current signal                s (or 1/0 in dynamic simulation)   IN     Any
 rev A         Phase A reverse current signal                s (or 1/0 in dynamic simulation)   IN     Any
 rev B         Phase B reverse current signal                s (or 1/0 in dynamic simulation)   IN     Any
 rev C         Phase C reverse current signal                s (or 1/0 in dynamic simulation)   IN     Any
 iblock        Blocking signal                               s (or 1/0 in dynamic simulation)   IN     Any
 wldblock      Block signal coming from the Load en-                                            IN     Any
               croachment element
 wpsblock      Block signal coming from the Power            s (or 1/0 in dynamic simulation)   IN     Any
               Swing element
 yallout       3 ph tripping signal/time                     s (or 1/0 in dynamic simulation)   OUT    Any
 yout          Tripping signal/time                          s (or 1/0 in dynamic simulation)   OUT    Any
 yA            Phase A tripping signal/time                  s (or 1/0 in dynamic simulation)   OUT    Any
 yB            Phase B tripping signal/time                  s (or 1/0 in dynamic simulation)   OUT    Any
 yC            Phase C tripping signal/time                  s (or 1/0 in dynamic simulation)   OUT    Any

#### B.2.1 ABB (R,X)

    Table B.4: Input/output signals of the 3 phase ABB Distance Polygonal element (CalDisabbrx)

 Name          Description                                   Unit                               Type   Model
 wIr A         Operating current phase A real part           sec.A                              IN     Any
 wIi A         Operating current phase A imaginary part      sec.A                              IN     Any
 wIr B         Operating current phase B real part           sec.A                              IN     Any
 wIi B         Operating current phase B imaginary part      sec.A                              IN     Any
<!-- p.45 -->

    Table B.4: Input/output signals of the 3 phase ABB Distance Polygonal element (CalDisabbrx)

 Name         Description                                Unit                               Type    Model
 wIr C        Operating current phase C real part        sec.A                              IN      Any
 wIi C        Operating current phase C imaginary part   sec.A                              IN      Any
 wI0x3r       Operating ground current real part         sec.A                              IN      Any
 wI0x3i       Operating ground current imaginary part    sec.A                              IN      Any
 wUr A        Operating voltage phase A real part        sec.V                              IN      Any
 wUi A        Operating voltage phase A imaginary part   sec.V                              IN      Any
 wUr B        Operating voltage phase B real part        sec.V                              IN      Any
 wUi B        Operating voltage phase B imaginary part   sec.V                              IN      Any
 wUr C        Operating voltage phase C real part        sec.V                              IN      Any
 wUi C        Operating voltage phase C imaginary part   sec.V                              IN      Any
 wloop        Fault loop                                                                    IN      Any
 wsup         Supervising signal                         s (or 1/0 in dynamic simulation)   IN      Any
 wtimer       External timer input signal                s (or 1/0 in dynamic simulation)   IN      Any
 fwdgnd       Directional ground forward signal                                             IN      Any
 revgnd       Directional ground reverse signal                                             IN      Any
 fwdphph      Directional phase forward signal                                              IN      Any
 revphph      Directional phase reverse signal                                              IN      Any
 iblock       Blocking signal                            s (or 1/0 in dynamic simulation)   IN      Any
 wldblock     Block signal coming from the Load en-                                         IN      Any
              croachment element
 wpsblock     Block signal coming from the Power         s (or 1/0 in dynamic simulation)   IN      Any
              Swing element
 yallout      3 ph tripping signal/time                  s (or 1/0 in dynamic simulation)   OUT     Any
 yout         Tripping signal/time                       s (or 1/0 in dynamic simulation)   OUT     Any
 yA           Phase A tripping signal/time               s (or 1/0 in dynamic simulation)   OUT     Any
 yB           Phase B tripping signal/time               s (or 1/0 in dynamic simulation)   OUT     Any
 yC           Phase C tripping signal/time               s (or 1/0 in dynamic simulation)   OUT     Any
 hs out       High speed tripping signal/time            s (or 1/0 in dynamic simulation)   OUT     Any

### B.3 6 phase

#### B.3.1 ABB (R,X)

 Table B.5: Input/output signals of the 6 phase ABB Distance Polygonal element (CalDisabbrx6p)

 Name         Description                                    Unit                            Type   Model
 wIlr A       Ph-ph operating current phase A real part      sec.A                           IN     Any
 wIli A       Ph-ph operating current phase A imaginary      sec.A                           IN     Any
              part
 wIlr B       Ph-ph operating current phase B real part      sec.A                           IN     Any
 wIli B       Ph-ph operating current phase B imaginary      sec.A                           IN     Any
              part
 wIlr C       Ph-ph operating current phase C real part      sec.A                           IN     Any
 wIli C       Ph-ph operating current phase C imaginary      sec.A                           IN     Any
              part
 wIr A        Phase-grnd operating current phase A real      sec.A                           IN     Any
              part
 wIi A        Phase-grnd operating current phase A imagi-    sec.A                           IN     Any
              nary part
 wIr B        Phase-grnd operating current phase B real      sec.A                           IN     Any
              part
 wIi B        Phase-grnd operating current phase B imagi-    sec.A                           IN     Any
              nary part
 wIr C        Phase-grnd operating current phase C real      sec.A                           IN     Any
              part
 wIi C        Phase-grnd operating current phase C imagi-    sec.A                           IN     Any
              nary part
 wI0x3r       Operating ground current real part             sec.A                           IN     Any
 wI0x3i       Operating ground current imaginary part        sec.A                           IN     Any
 wUlr A       Ph-ph operating voltage phase A real part      sec.V                           IN     Any
 wUli A       Ph-ph operating voltage phase A imaginary      sec.V                           IN     Any
              part
<!-- p.46 -->

 Table B.5: Input/output signals of the 6 phase ABB Distance Polygonal element (CalDisabbrx6p)

 Name         Description                                     Unit                                Type   Model
 wUlr B       Ph-ph operating voltage phase B real part       sec.V                               IN     Any
 wUli B       Ph-ph operating voltage phase B imaginary       sec.V                               IN     Any
              part
 wUlr C       Ph-ph operating voltage phase C real part       sec.V                               IN     Any
 wUli C       Ph-ph operating voltage phase C imaginary       sec.V                               IN     Any
              part
 wUr A        Phase-grnd operating voltage phase A real       sec.V                               IN     Any
              part
 wUi A        Phase-grnd operating voltage phase A imagi-     sec.V                               IN     Any
              nary part
 wUr B        Phase-grnd operating voltage phase B real       sec.V                               IN     Any
              part
 wUi B        Phase-grnd operating voltage phase B imagi-     sec.V                               IN     Any
              nary part
 wUr C        Phase-grnd operating voltage phase C real       sec.V                               IN     Any
              part
 wUi C        Phase-grnd operating voltage phase C imagi-     sec.V                               IN     Any
              nary part
 wloop        Id containing the code of the faulted loop                                          IN     Any
 wsup         Supervising signal                              s (or 1/0 in dynamic simulation)    IN     Any
 fwdgnd       Directional ground forward signal                                                   IN     Any
 revgnd       Directional ground reverse signal                                                   IN     Any
 fwdphph      Directional phase forward signal                                                    IN     Any
 revphph      Directional phase reverse signal                                                    IN     Any
 wtimer       Timer Signal (used to add an additional delay   s (or 1/0 in dynamic simulation)    IN     Any
              to the trip time)
 wldblock     Block signal coming from the Load encroach-                                         IN     Any
              ment element
 wpsblock     Block signal coming from the Power Swing el-    s (or 1/0 in dynamic simulation)    IN     Any
              ement
 iblock       Blocking signal                                 s (or 1/0 in dynamic simulation)    IN     Any
 yout         Tripping signal/time                            s (or 1/0 in dynamic simulation)    OUT    Any
 yA           Phase A tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 yB           Phase B tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 yC           Phase C tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 y AB         Loop AB tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 y BC         Loop BC tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 y CA         Loop CA tripping signal/time                    s (or 1/0 in dynamic simulation)    OUT    Any
 hs out       High speed tripping signal/time                 s (or 1/0 in dynamic simulation)    OUT    Any
 yloop        Faulted loop ID                                                                     OUT    Any

#### B.3.2 Siemens (R,X)

    Table B.6: Input/output signals of 6 phase Siemens Distance Polygonal element (CalDissierx)

 Name         Description                                      Unit                               Type   Model
 RA           Resistance loop AE                               sec.Ohm                            IN     Any
 RB           Resistance loop BE                               sec.Ohm                            IN     Any
 RC           Resistance loop CE                               sec.Ohm                            IN     Any
 XA           Reactance loop AE                                sec.Ohm                            IN     Any
 XB           Reactance loop BE                                sec.Ohm                            IN     Any
 XC           Reactance loop CE                                sec.Ohm                            IN     Any
 Rl A         Resistance loop AB                               sec.Ohm                            IN     Any
 Rl B         Resistance loop BC                               sec.Ohm                            IN     Any
 Rl C         Resistance loop CA                               sec.Ohm                            IN     Any
 Xl A         Reactance loop AB                                sec.Ohm                            IN     Any
 Xl B         Reactance loop BC                                sec.Ohm                            IN     Any
 Xl C         Reactance loop CA                                sec.Ohm                            IN     Any
 fwdgnd       Directional ground forward signal                                                   IN     Any
 revgnd       Directional ground reverse signal                                                   IN     Any
 fwdphph      Directional phase forward signal                                                    IN     Any
 revphph      Directional phase reverse signal                                                    IN     Any
 wsup         Supervising signal                               s (or 1/0 in dynamic simulation)   IN     Any
 wloop        Id containing the code of the faulted loop                                          IN     Any
<!-- p.47 -->

    Table B.6: Input/output signals of 6 phase Siemens Distance Polygonal element (CalDissierx)

 Name         Description                                        Unit                               Type   Model
 wtimer       Timer Signal (used to add an additional delay to   s (or 1/0 in dynamic simulation)   IN     Any
              the trip time)
 wldblock     Block signal coming from the Load encroach-                                           IN     Any
              ment element
 wpsblock     Block signal coming from the Power Swing ele-      s (or 1/0 in dynamic simulation)   IN     Any
              ment
 iblock       Blocking signal                                    s (or 1/0 in dynamic simulation)   IN     Any
 yout         Tripping signal/time                               s (or 1/0 in dynamic simulation)   OUT    Any
 yA           Phase A tripping signal/time                       s (or 1/0 in dynamic simulation)   OUT    Any
 yB           Phase B tripping signal/time                       s (or 1/0 in dynamic simulation)   OUT    Any
 yC           Phase C tripping signal/time                       s (or 1/0 in dynamic simulation)   OUT    Any
 ys           Start signal (without directional check)           s (or 1/0 in dynamic simulation)   OUT    Any
 ysdir        Start signal (with directional check)              s (or 1/0 in dynamic simulation)   OUT    Any
