# PowerFactory 2025 Technical Reference: Booster Transformer (ElmTrb, TypTrb)

Source: `TechRef_Booster-Transformer.pdf`, DIgSILENT PowerFactory 2025, 16 pages. Headings carry the PDF's own section numbers; `<!-- p.N -->` marks PDF page N. Equations and tables are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split by a space (`xf d` is x_fd, `if d` is i_fd). Confirm exact form against the PDF page before quoting an equation.

## Contents

- 1 General Description (p.4)
- 2 Three-phase model (p.4)
- 3 Single-phase model (p.5)
- 4 Model description (p.6)
  - 4.1 Three-phase model (p.6)
  - 4.2 Single-phase model (p.7)
  - 4.3 Input and equivalent circuit parameters (p.8)
    - 4.3.1 Positive- and negative sequence (p.9)
    - 4.3.2 Zero sequence (p.9)
    - 4.3.3 Positive-, negative- and zero sequence for the EMT simulation (p.10)
- 5 Harmonics (p.11)
  - 5.1 K-Factor, Factor-K and FHL (p.11)
    - 5.1.1 K-Factor (p.12)
    - 5.1.2 Factor-K (p.12)
    - 5.1.3 FHL (p.12)
    - 5.1.4 Input data (p.12)
- 6 Inputs/Outputs/State variables of the dynamic models (p.13)
  - 6.1 EMT-Model (p.13)
- References (p.13)

---
<!-- p.4 -->

## 1 General Description

PowerFactorycomes with a built-in model for three-phase and single-phase booster transform-
ers. The model of the booster transformer is presented in this document.

The transformer model in PowerFactory consists of the booster transformer element (ElmTrb),
and the booster transformer type (TypTrb). The transformer element allows input of data relating
to the control of the transformer under steady-state conditions, and the transformer type allows
input of the physical properties of the transformer.

The Technology field in the type must agree with the No. of Phases field in the element.

Saturation can be defined in the booster transformer type and it is modelled in the same way as
for the three-phase transformer model. Hysteresis is not supported for the booster transformer.

## 2 Three-phase model

Three-phase booster transformers are also called phase angle regulating transformers or phase-
shifters.

The single-line representation of the three-phase booster transformer is shown in Figure 2.1.

          Figure 2.1: Single-line representation of the three-phase booster transformer

The three-phase booster transformer is a three-port element connecting three cubicles in the
network.

The three-phase booster transformer can be used to control the flow of active and reactive
power through the HV sides by modifying the voltage in magnitude and angle at the LV side. For
example, this can be done by connecting a regulating transformer or power electronic equipment
at the LV side.

The three phase circuit diagrams for a LV YN and a LV delta connection are shown in Figure 2.2.

The LV side neutral can be connected to the LV terminal neutral or to a separate neutral bus. The
transformer LV side can be grounded via a grounding impedance. These settings are defined
on the Basic Data - Grounding/Neutral Conductor page.
<!-- p.5 -->

             HV i                                  HV j         HV i                             HV j

                                      NLV
                    LV                                                  LV

Figure 2.2: Circuit diagram of the booster transformer (left YN connection, right ∆ connection)

## 3 Single-phase model

The single-phase booster transformer is a four-port element connecting four cubicles in the
network.

The single-line representation of the three-phase booster transformer is shown in Figure 3.1.

                                            HV i                       HV j

                                            LV                         LV j

          Figure 3.1: Single-line representation of the single-phase booster transformer

                                                          ihv   zshv               zslv   ilv
                                       HVi is named ”LV”. Only the positive sequence
Note that the left side low voltage terminal                                  LV     data in
the booster transformer type are required for the single-phase model.
                                                 Δuhv                         ym                Δulv

                                              HVj                                               LVj
<!-- p.6 -->

## 4 Model description

### 4.1 Three-phase model

The detailed positive- and negative-sequence model with impedances in per-unit is shown in
Figure 4.1.

      Figure 4.1: Positive-sequence equivalent circuit of the three-phase booster transformer

In Figure 4.2, the zero-sequence equivalent circuits in per-unit are shown for Y and ∆ LV con-
nection groups.

Figure 4.2: Zero-sequence equivalent circuits of the three-phase booster transformer, Y and ∆
LV connection groups

In Figure 4.3, the zero-sequence equivalent circuit in per-unit is shown for YN LV connection
group.
<!-- p.7 -->

                                       i0hv            i0hv·|t|      zs0hv                   zs0lv        ilv
                           HVi                                                                                  LV

                                 Δu0hv                   Δu0hv/|t|               ym0

                                               |t|:1                                                            u0lv
                            HVj                                                                           NLV

                                                                                     3·ze

Figure 4.3: Zero-sequence equivalent circuits of the three-phase booster transformer, YN LV
connection group

                           HV i                               HV j

### 4.2 Single-phase model

                           LV                                     LV j
The detailed model with impedances in per-unit is shown in Figure 4.4.

                                              ihv      zshv                   zslv          ilv
                             HVi                                                                     LV

                                Δuhv                                     ym                          Δulv

                             HVj                                                                     LVj

               Figure 4.4: Equivalent circuit of the single-phase booster transformer
<!-- p.8 -->

### 4.3 Input and equivalent circuit parameters

Using the transformer input data, the impedances used by the booster transformer model are
calculated.

The nominal power of the booster transformer in PowerFactory is the full nominal power (in-
put parameter strn) multiplied by the number of parallel booster transformers (input parameter
ntnum):

                                           Snom = ntnum · strn                              (1)

An impedance in Ω as seen from one of the connection sides, referred to the voltage of that
connection side, needs to be divided by the base impedance to get the p.u. value and then
multiplied with 100 to get the value in %:
                                                     ZΩ
                                           uktr =         · 100 %                           (2)
                                                    Zbase
where the base impedance is calculated depending on which side ZΩ is measured:
                              2
                     
                      uktr h
                     
                                   Ω    when ZΩ is measured at the HV side
                      strn
                     
             Zbase =                                                                        (3)
                              2
                      uktr l
                     
                     
                                   Ω    whenZΩ is measured at the LV side
                     
                         strn
where uktr h is the nominal voltage difference of the HV connection sides and uktr l is the
nominal voltage of the LV winding.

The no-load current curmg in %, based on the apparent power of the transformer, is calculated
from the measured no-load current I0 in kA at the LV winding as:
                                                          I0
                                          curmg =                · 100                      (4)
                                                      Ibase lv

where

                                                           strn
                                           Ibase lv = √                                     (5)
                                                          3 · utrn l

for the three-phase booster and

                                                           strn
                                             Ibase lv =                                     (6)
                                                          utrn l

for the single-phase booster.

The nominal voltage difference of the HV connection sides utrn h is used when calculating the
per-unit value of the HV side voltage difference (shown in Figure 4.1):
                                      U bus HV i · uhvi − U bus HV j · uhvj
                            ∆uhv =                                            p.u.          (7)
                                                     utrn h
where U bus HV i and U bus HV j are the nominal voltages of the connected terminals (uknom) and
uHV i and uHV j are the actual voltage per-unit values. The negative and zero sequence voltage
differences are calculated similarly.
<!-- p.9 -->

For the three-phase booster transformer, the per-unit value of the LV voltage is calculated as:
                                                  U bus LV · ulv
                                          ulv =                    p.u.                       (8)
                                                      utrn l

For the single-phase booster transformer, the per-unit value of the LV side voltage difference is
calculated as:
                                         U bus LV · ulv − U bus LV j · ulvj
                              ∆ulv =                                          p.u.            (9)
                                                      utrn l

#### 4.3.1 Positive- and negative sequence

Having the short-circuit voltages uktr and copper losses pcutr, the positive sequence impedance
z can be calculated and then using the distribution of the short circuit impedance itrdz also the
impedances of the HV and LV sides:
                                     pcutr
                            z.r =                                               p.u.        (10)
                                   s · strn
                                   1000
                                     uktr 2
                             z.i =          − z.r2                              p.u.        (11)
                                     100
                           z shv = z · itrdz                                    p.u.        (12)
                           z slv = z · (1 − itrdz)                              p.u.        (13)

The magnetising admittance ym is calculated using the no-load current in % curmg (no-load
losses are neglected):
                                  curmg
                       y m = −ȷ ·                              p.u.                   (14)
                                   100

The complex winding ratio of the LV-HV side is calculated only using the phase shift nt2ag of
the transformer:
                                                                  
                                   nt2ag · π               nt2ag · π
                         t = cos               − ȷ · sin                                 (15)
                                      6                       6

#### 4.3.2 Zero sequence

Using the zero sequence short-circuit voltages uk0tr and the resistive part ur0tr, the zero
sequence impedance z 0 can be calculated:
                                      ur0tr
                          z 0 .r =                                              p.u.        (16)
                                      s100
                                        uk0tr 2
                           z 0 .i =             − z.r2                          p.u.        (17)
                                         100
The HV zero sequence impedance is calculated using the zero-seq. distribution factor as:
                            z s0hv = z 0 · zx0hl h                             p.u.         (18)

The LV zero sequence impedance is calculated using the zero-seq. distribution factor as:
                       
                        z 0 · zx0hl l + 3 · z elv p.u. for YN connection
              z s0lv =                                                                   (19)
                                    0              p.u. for Y and D connections
                       
<!-- p.10 -->

where the earthing impedance z elv is calculated using the LV-side internal grounding impedances
and is based on the apparent power of the transformer and the LV winding nominal voltage
utrn l:
                                                                       strn
                                  z elv = (re0tr l + ȷ · xe0tr l) ·                            (20)
                                                                      utrn l2

The zero-sequence magnetising admittance y m0 is calculated using the zero-sequence magne-
tizing reactance to uk0tr ratio zx0hl n:
                                       1
                      
                        −ȷ ·                   p.u. for Y and YN connections
                               uk0tr
                      
                      
                                      · zx0hl n
                      
               y m0 =           100                                                   (21)
                      
                      
                      
                      
                                    0           p.u. for D connections

The absolute value of the complex winding ratio |t| is always 1 since it is calculated only by using
the phase shift nt2ag of the transformer.

#### 4.3.3 Positive-, negative- and zero sequence for the EMT simulation

The resistances and inductances used for the EMT model are obtained from the complex
impedance values calculated above as follows:

                                              r = z.r                                          (22)
                                                      z.i
                                              l=                                               (23)
                                                 2 · π · Fnom
                                                                                               (24)

where Fnom is the nominal frequency in Hz.

The magnetising susceptance is calculated using the no-load current curmg as:
                                 curmg
                          bm =         · 2 · π · fnom                           p.u.           (25)
                                  100

The zero-sequence magnetising susceptance is calculated using the zero-sequence magnetiz-
ing reactance to uk0tr ratio zx0hl n:

                              2 · π · fnom
                       
                                            p.u. for Y and YN connections
                        uk0tr
                       
                       
                 bm0 =             · zx0hl n                                        (26)
                            100
                       
                       
                       
                                    0        p.u. for D connections
<!-- p.11 -->

## 5 Harmonics

For the three-phase model, it is possible to define a frequency characteristic for the following
quantities: positive sequence impedance (r1 and l1), zero sequence impedance (r0 and l0) and
positive sequence magnetizing admittance (1/lm and gm).

For the three-phase model, it is possible to define a frequency characteristic for the following
quantities: positive sequence impedance (r1 and l1) and positive sequence magnetizing admit-
tance (1/lm and gm).

### 5.1 K-Factor, Factor-K and FHL

Transformers experience increased losses in the presence of power system harmonic currents.
In the worst-case, excessive losses can lead to transformer overheating and subsequent failure.
To assist in the selection of an appropriate transformer, various factors are available:

    • K-factor (UL 1562); mainly used in the US
    • Factor-K (BS 7821); mainly used in Europe
    • Harmonic Loss Factor (FHL) (IEEE C.57.110-1998)

These factors are indicators of the ability of a transformer to handle harmonic loads. Non-linear
loads in the power system produce harmonic currents which are capable of causing unwanted
side-effects, including increased transformer losses. Transformer losses are comprised of:

    • Stray magnetic losses in the transformer core; and

    • Eddy current and ohmic losses in the transformer windings.

In the presence of harmonic currents, eddy current losses can become large because they
increase with the square of the frequency. The winding eddy current losses (due to the skin
effect) at harmonic order h are given by:

                                         P e h = P e f 1 · Ih 2 · h2                        (27)

where P e f 1 represents the rated eddy current losses (based solely on data from the trans-
former type); P e h is the eddy current loss at harmonic order h; and Ih is the fraction of total
rms load current at harmonic order h. The calculation variable Po f1 represents the rated ohmic
losses (also based solely on data from the transformer type).

In terms of PowerFactory transformer type data, the rated eddy current losses, Pe f1, are cal-
culated in kW as follows:

                            P e f 1 = (zshv:r + zslv:r) · strn · 1000 · eddypc              (28)

The total eddy current loss, P e tot, is given by the following summation:
                                                            hX
                                                             max

                                      P e tot = P e f 1 ·          Ih 2 · h2                (29)
                                                            h=1
<!-- p.12 -->

#### 5.1.1 K-Factor

The K-Factor accounts for the increased eddy current losses due to harmonic currents. Math-
ematically, it is the ratio of eddy current losses in the presence of non-linear and linear loads
[2]:
                                                    hX
                                                     max
                                          P e tot
                                     K=           =      Ih 2 · h2                            (30)
                                          Pe f1
                                                                   h=1

Following the calculation of the K-Factor, an appropriate K-transformer can then be selected
which has a higher K-rating.

#### 5.1.2 Factor-K

The factor-K was introduced in [1] and is described mathematically by:
                                  "                      2       hX
                                                                    max                     2 !#0.5
                                    e                I1                         q       Ih
                            K = 1+                             ·           h                            (31)
                                   1+e               I                                  I1
                                                                   h=2

where e is the eddy current loss at the fundamental frequency divided by the loss due to a dc
current equal to the rms values of the sinusoidal current, both at reference temperature. The
harmonic order is represented by h, and the exponential constant, q, depends on the type of
winding and the frequency. Typical values are 1.7 for transformers utilising round/rectangular
cross-section conductors in both windings, and 1.5 for transformers which use foil-type low
voltage windings. This value should be available from the transformer manufacturer. I is the
rms value of the sinusoidal current including all harmonics, and is given by:

                                      hX
                                                     !0.5            "h         2 #0.5
                                       max                             max 
                                                 2
                                                                       X     Ih
                               I=            (Ih )          = I1                                        (32)
                                                                                    I1
                                      h=1                                 h=1

#### 5.1.3 FHL

The FHL is described mathematically by [2]:

                                              Phmax Ih 2 2
                                                    
                                               h=1         ·h
                                                     I1
                                       F HL =                                                           (33)
                                               Phmax Ih 2
                                                      
                                                 h=1
                                                        I1

#### 5.1.4 Input data

For the calculation of any of these factors, the ratio of winding eddy current losses to copper
losses should be entered in the transformer type (Harmonics/Power Quality page) using input
parameter Ratio: winding eddy current-/copper losses.

Additionally, for the calculation of Factor-K, the exponent q (from (31)) must be entered in the
Harmonic Load Flow command (ComHldf ) via input parameter Calculation of Factor-K for Trans-
formers (Exponent).

By default, the value of the input parameter Ratio: winding eddy current-/copper losses is set to
0.
<!-- p.13 -->

## 6 Inputs/Outputs/State variables of the dynamic models

### 6.1 EMT-Model

## References

                Table 6.1: State variables definition of the three-phase EMT-model

                    Parameter         Description                         Unit
                    psimd             Magnetising Flux, alpha component   p.u.
                    psimq             Magnetising Flux, beta component    p.u.
                    psim0             Magnetising Flux, gamma component   p.u.

                Table 6.2: State variables definition of the single-phase EMT-model

                                 Parameter     Description        Unit
                                 psim          Magnetising Flux   p.u.
