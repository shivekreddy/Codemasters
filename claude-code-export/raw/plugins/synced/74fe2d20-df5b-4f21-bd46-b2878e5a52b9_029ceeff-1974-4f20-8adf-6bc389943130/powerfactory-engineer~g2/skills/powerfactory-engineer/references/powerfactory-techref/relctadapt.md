# PowerFactory 2025 Technical Reference: CT Adapter (RelCtadapt, TypCtadapt)

Source: `TechRef_RelCtadapt.pdf`, DIgSILENT PowerFactory 2025, 9 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
  - 1.1 CT Adapter Type (TypCtadapt) (p.4)
  - 1.2 CT Adapter (RelCtadapt) (p.4)
  - 1.3 Connection Schemes (p.4)
    - 1.3.1 2-Winding Transformer and Lines (p.4)
    - 1.3.2 3-Winding Transformer (p.5)
    - 1.3.3 Restricted Earth Fault (p.6)
- 2 Calculation Models (p.7)
  - 2.1 3-phase (p.7)
  - 2.2 1-phase (p.8)
  - 2.3 Compensation Matrices (p.8)

---
<!-- p.4 -->

## 1 General Description

This document describes different configurations and the corresponding dynamic and steady-
state behaviour of the CT Adapter unit for protection devices in PowerFactory.

CT adapters are used to compensate different voltage levels, CT ratios or CT connections for
differential protection. The corresponding real world equivalents are auxiliary current transform-
ers used for electromechanical or static protection devices or the numerical compensation logic
in digital devices.

### 1.1 CT Adapter Type (TypCtadapt)

The CT Adapter Type defines the general characteristic and available ranges. The Type selec-
tion specifies the number of input and output signals available. The Reference Adapter selection
is used to define the reference system for the differential protection and to form groups of CT
Adapters. Please refer to Section 1.3 for additional information. For 3-phase adapters a config-
uration for zero-sequence current elimination is also available.

The nominal voltage and current transformer ratio ranges are optional, but this should be consis-
tent within a group, meaning that either all the CT Adapter Types should have ranges entered,
or none.

### 1.2 CT Adapter (RelCtadapt)

The CT Adapter is used to specify the actual settings of an adapter. The input fields correspond
to the ranges available in the type. In addition a current transformer connection and the corre-
sponding phase rotation can be entered for 3-phase adapters. Please refer to Section 2.3 for
additional information.

### 1.3 Connection Schemes

This section shows some typical connection schemes for differential protection applications and
how to form the adapter groups. A group of CT adapters is formed by assigning the CT Adapter
Type of the intended reference to the “Reference Adapter” field of all other CT Adapter Types
in the group. The “Reference Adapter” field of the reference itself remains empty. A group of
CT adapters can only have one reference to ensure that all output signals have the same frame
of reference. It is recommended to connect the reference adapter to the differential protection
as the first set of inputs, so that the differential protection uses the reference to form its internal
reference system.

#### 1.3.1 2-Winding Transformer and Lines

The following connection is the most common one and can be used for differential protection of
2-winding transformers. Although less common, it can also be used for line differential protection
to compensate different CT ratios on both line ends. As shown in Figure1.1 one adapter per
side is required. In most cases the HV side CT will be used as reference adapter, so the phase
shift of the transformer is entered on the LV side adapter.
<!-- p.5 -->

          Figure 1.1: Example connection for a 2-winding transformer or line protection

#### 1.3.2 3-Winding Transformer

The connection for 3-winding transformer, shown in Figure 1.2 is very similar to the 2-winding
transformer connection, but with one additional adapter. The HV side is commonly used as a
reference and both MV and LV adapters refer to the HV adapter. The phase shift between the
HV and MV windings is entered in the MV adapter and the phase shift between the HV and LV
winding entered in the LV adapter.

              Figure 1.2: Example connection for a 3-winding transformer protection
<!-- p.6 -->

#### 1.3.3 Restricted Earth Fault

Another common differential protection is the restricted earth fault which combines a 3-phase
adapter for the phase currents with a single phase adapter for the star point current. This
adapter configuration is mostly used to compensate for different CT ratios, as both CTs are
located on the same side of the transformer.

               Figure 1.3: Example connection for a restricted earth fault protection
<!-- p.7 -->

## 2 Calculation Models

This section describes the equations used for 3- and 1-phase CT adapters. For readability the
equations are shown with complex phasors, as these are used in the majority of calculations
within PowerFactory, but the equations are also valid when used with instantaneous values for
input and output.

### 2.1 3-phase

                                                  U     t
                                        Iout =       ·     · C · Iin                           (1)
                                                 Uref tref
Where:

Iout is the vector of the output currents in sec.A (s:Ir X + j · s:Ii X)
                                                             
                                                      I out,A
                                             Iout = I out,B 
                                                      I out,C

Iin is the vector of the input currents in sec.A (s:wIr X + j · s:wIi X)
                                                            
                                                      I in,A
                                             Iin = I in,B 
                                                      I in,C

C is the compensation matrix (see Section 2.3)

U , Uref are the nominal voltages of the adapter and reference adapter respectively (e:LLVolt)
t, tref are the CT ratios of the adapter and reference adapter respectively (e:CTratio)

If the CTs have different vector groups, the resulting amplitude error is compensated by an
                      1                                       √
additional factor of √ , if the reference adapter is delta, or 3 if the adapter is delta.
                       3

Note: For the reference adapter itself the following applies: U = Uref , t = tref and C = C0

If Remove earth current is enabled the input currents Iin are modified as follows:

                                       I 0 = (I in,A + I in,B + I in,C )/3                     (2)
                                                            
                                                I in,A − I 0
                                      Iin = I in,B − I 0                                     (3)
                                                I in,C − I 0

Where:

I in,X is the input current for phase X in sec.A (s:wIr X + j · s:wIi X)
<!-- p.8 -->

### 2.2 1-phase

                                                  U     t
                                       I out =       ·    ·I                                (4)
                                                 Uref tref in
Where:

I out is the vector of the output currents in sec.A (s:Ir X + j · s:Ii X)
I in is the vector of the input currents in sec.A (s:wIr X + j · s:wIi X)

U , Uref are the nominal voltages of the adapter and reference adapter respectively (e:LLVolt);
t, tref are the CT ratios of the adapter and reference adapter respectively (e:CTratio)

Note: For the reference adapter itself the following applies: U = Uref , t = tref

### 2.3 Compensation Matrices

The compensations matrices are used to compensate the phase shift caused by transformer
vector groups or different CT connections. The phase shift is always relative to the reference
adapter and includes the transformer phase shift and a potential phase shift from CT connec-
tions. The corresponding correction matrix for a (total) phase shift of n ∗ 30° is shown as Cn
below.

                                  
                            1  0 0
                      C0 = 0  1 0
                            0  0 1
                                                                            
                                 1 −1         0                1       −2    1
                            1                             1 
                     C1 = √ ·  0    1       −1     C2 = · 1           1   −2
                             3                            3
                                −1 0          1               −2        1    1
                                                                            
                                 0 −1         1               −1       −1    2
                            1                            1
                     C3 = √ · 1      0       −1     C4 = ·  2        −1   −1
                             3                            3
                                −1 1          0               −1        2   −1
                                                                            
                                −1 0          1               −2        1    1
                            1                            1
                     C5 = √ · 1 −1            0     C6 = ·  1        −2    1
                             3                            3
                                 0   1       −1                1        1   −2
                                                                            
                                −1 1          0               −1        2   −1
                            1                             1
                     C7 = √ ·  0 −1          1     C8 = · −1        −1    2
                             3                            3
                                 1   0       −1                2       −1   −1
                                                                            
                                 0   1       −1                1        1   −2
                            1                             1
                     C9 = √ · −1 0           1     C10 = · −2        1    1
                             3                            3
                                 1 −1         0                1       −2    1
                                                                            
                                 1   0       −1                2       −1   −1
                            1                             1
                     C11 = √ · −1 1          0     C12 = · −1        2   −1
                             3                            3
                                 0 −1         1               −1       −1    2
