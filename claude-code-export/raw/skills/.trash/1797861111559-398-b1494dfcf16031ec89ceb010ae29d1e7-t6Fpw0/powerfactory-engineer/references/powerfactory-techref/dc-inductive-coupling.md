# PowerFactory 2025 Technical Reference: DC Inductive Coupling (ElmMdc)

Source: `TechRef_Mdc.pdf`, DIgSILENT PowerFactory 2025, 7 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Load flow analysis (p.5)
  - 2.1 Model Equations (p.5)
- Time domain simulation (p.5)
  - Model Equations (p.5)

---
<!-- p.4 -->

## 1 General Description

The DC Inductive Coupling element is used for modelling the DC inductive coupling between
two DC inductances. The ElmMdc is a four-port element and can be connected to DC terminals
only.

The element is considered only by the load flow calculation and by the RMS and EMT simu-
lations. The same load flow model is used in the balanced and in the unbalanced load flow
calculation. Furthermore, the same dynamic model is used for the balanced/unbalanced RMS
and EMT simulations.
<!-- p.5 -->

## 2 Load flow analysis

For load flow analysis, the DC Inductive Coupling is element is considered as resistance without
any mutual coupling effects. For the load flow analysis the model corresponds to the equivalent
circuit shown in 2.1.

                                   Figure 2.1: Load flow model

### 2.1 Model Equations

### Model Equations

## Time domain simulation

The model of the ElmMdc is represented by the following equations:

                                    Udc11 − Udc12 = R1 · Idc11
                                                                                             (1)
                                    Udc21 − Udc22 = R2 · Idc21

where:

    • Udc11 , Udc12 , Udc21 , Udc22 are the terminal DC voltages of the element in kV;
    • Idc11 , Idc21 are the DC currents flowing through the element in kA;
    • R1 , R2 are the internal resistances in Ω.
