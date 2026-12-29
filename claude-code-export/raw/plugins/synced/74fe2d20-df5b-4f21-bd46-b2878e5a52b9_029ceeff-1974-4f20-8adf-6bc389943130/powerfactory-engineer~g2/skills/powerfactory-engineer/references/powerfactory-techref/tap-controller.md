# PowerFactory 2025 Technical Reference: Tap-Controller (ElmTapctrl)

Source: `TechRef_TapController.pdf`, DIgSILENT PowerFactory 2025, 7 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load Flow Analysis (p.4)
  - 2.1 Load Flow Data (p.4)
  - 2.2 Topology and Controlling Groups (p.4)
    - 2.2.1 Local Controlled (p.4)
    - 2.2.2 Bus Target Voltage Controlled (p.5)
  - 2.3 Controlling Logic (p.5)
    - 2.3.1 Max. Tap Deviation = 0 (p.5)
    - 2.3.2 Max. Tap Deviation = 1 (p.6)

---
<!-- p.4 -->

## 1 General Description

The Tap-Controller object is used in Load Flow calculations to model complex ”Master” - ”Fol-
lower” tap controlling logic for a group of transformers.

## 2 Load Flow Analysis

### 2.1 Load Flow Data

The Load Flow Data page contains the following options:

Automatic Tap Changing (parameter name: isAutoT ap) When this option is enabled, it ac-
    tivates the automatic tap adjustment of the selected transformers in load flow analysis.
    When disabled, it is equivalent to being out of service, and all others controls are also
    inactive.
Setpoint (parameter name : uset mode) It has two options:
          • local: The voltage setpoint and voltage range settings (upper and lower limits) must
            be entered in the dialogue. See Section 2.2.1.
          • bus target voltage: The voltage setpoint and voltage range settings (upper and lower
            limits) are taken from the controlled busbar (topological search). See Section 2.2.2.
Phase (parameter name: ilcph) For unbalanced load flow analysis, the controlled phase needs
    to be additionally defined.

Controlled Node (parameter name: iCtrlN ode) This control has the following options:
          • HV : Tap controls the HV side.
          • MV : Tap controls the MV side. Only available when there is a three-winding trans-
            former selected.
          • LV : Tap controls the LV side.
Controlled Node (parameter name: rembar) The busbar whose voltage is to be controlled.
Upper/Lower Voltage Limit (parameter name: usetp mx and usetp mn) Upper and lower bound
    of the voltage. The tap-controller object can only work as a discrete tap changer, that is,
    the tap control can drive the voltage into a permitted band.

Controller Time Constant (parameter name : T ctrl): Time Constant of the controller in sec-
     onds.
Max. Tap Deviation (parameter name : iDeltaT apM ax): Maximal allowed tap deviation be-
     tween individual transformers taps. Values allowed are 0 or 1. See Section 2.3.

### 2.2 Topology and Controlling Groups

#### 2.2.1 Local Controlled

The selected busbar (rembar ) is used as the controlled node and all transformers are automat-
ically in one controlling logic group.
<!-- p.5 -->

#### 2.2.2 Bus Target Voltage Controlled

For each in-service transformer, a search routine starts from the corresponding internal node
(HV, MV, LV) depending on the Controlled Node setting, and stops until a busbar is found, which
is in the same equipotential area of the transformer terminal. This search routine will stop if any
open switch or another transformer is found.

The busbar with the lowest voltage priority (≥ 0) number is used for the controlled busbar and the
corresponding target voltage. If no busbar was found (because of an open breaker, for example),
the transformer tap-adjustment for the corresponding transformer will be automatically disabled.

All transformers controlling the same busbar are grouped in a controlling logic group.

### 2.3 Controlling Logic

#### 2.3.1 Max. Tap Deviation = 0

All transformers in a group must have the same tap position (relative tap-position) and are
stepped simultaneously. If a flat start load flow is calculated and for all transformers is the
Automatic Tap Changing option is enabled, the tap-positions are first set to an averagage tap
position as follow:

                                                       n
                                                       P
                                                           T ap(i)
                                       T apaverage = i=1                                        (1)
                                                            n

Where:

    • n is the number of in-service transformers of the controlling group.
    • T ap(i) is the actual tap position of transformer i.
    • T apaverage is the average tap position.

                                   T apinit (i) = Round(T apaverage )                           (2)

Where:

    • T apinit (i) is the new initial tap position for transformer i.

The tap positions of the transformers are then adapted in the outer loop of the load flow as
follows:

                                                (usetp − um ) · hctrl
                                 ∆T aptotal =                          ·n                       (3)
                                                 istep · 0.01 · T ctrl

Where:
<!-- p.6 -->

    • usetp is the voltage setpoint in p.u.

    • um is the voltage at controlled busbar.
    • istep is the step direction (1 or -1).
    • T ctrl is the controller time constant in seconds.

    • hctrl is the global relaxation factor = krelax · T (min).
    • T (min) is the fastest controller time constant of all automatic adjusted tap-changer, tap
      controller and shunts.
    • krelax: is the min. controller relaxation factor parameter in the load-flow command (/’Ad-
      vanced Options/’ page).

    • n is the number of in-service transformers of the controlling group.

The new total tap for all transformers of the group is:

                              T aptotal,new = Round(T aptotal,old + ∆T aptotal )              (4)

The tap change of one transformer is then:

                                                 (T aptotal,new − T aptotal,old )
                                ∆T apnew (i) =                                                (5)
                                                                n

The tap position of transformer i. is then changed by ∆T apnew (i).

Note: The tap position is not changed for those transformers in a controlling group, whose
Automatic Tap Changing option is disabled.

#### 2.3.2 Max. Tap Deviation = 1

Under this logic, the transformers do not necessarily must have the same tap position; however,
they can have up to one tap position deviation from each other. This allows a finer tuning of the
voltage control, given that the control of the transformers taps is discrete.
<!-- p.7 -->
