# References Index

Read this first. It catalogues every reference in this folder and contains the table of contents for each, so the lookup can route a question to a specific section without reading whole documents.

## Folder structure

References are organised by category:

```
references/
├── INDEX.md                       (this file)
├── grid-codes/                    (NC RfG implementations, VDE rules, SA Grid Code, NRS, etc.)
├── textbooks/
│   ├── power-systems/             (Kundur, Grainger/Stevenson, Bergen/Vittal, etc.)
│   ├── protection/                (Blackburn, Phadke, etc.)
│   └── ...                        (one folder per textbook category; create new folders as needed)
├── papers/
│   ├── restoration/               (CIGRE TBs and WG papers on restoration/blackstart)
│   ├── energization/             (transformer/line/cable energisation, inrush, EMT studies)
│   ├── overvoltage/              (TOV withstand, insulation coordination, resonance)
│   ├── grid-code/                 (compliance, NC RfG, NC ER papers)
│   ├── stability/                 (small-signal, transient, voltage stability papers)
│   └── ...                        (one folder per topic; create new folders as needed)
├── powerfactory/                  (PF Python Function Reference: scripting)
└── powerfactory-techref/          (PF Technical References: model equations and parameters, own INDEX.md)
```

Empty category folders are not pre-created; new folders appear as content is added.

## Lookup pattern

1. Scan the catalogue below for entries whose scope matches the current question.
2. Identify the specific file (with its full path) and the section number.
3. Open the file. Use `grep -n "<section heading>"` to find the line number. View only that line range.
4. Cite as `<source> §<section>` (e.g. "Padiyar §8.4", "CIGRE TB 911 §2.3.3.3", "PF Python Reference §5.2.35 (ElmTr3)", "PF TechRef Synchronous Machine §6.1.4"). Sources not in this index are cited as training data, per SKILL.md.
5. If no entry covers the question, answer from training-data knowledge and flag in the response that the references did not cover the topic directly.

---

## Grid codes

### grid-codes/

**Lookup rule for Dutch grid code questions: Dutch first, German fallback:**

For any question about NC RfG compliance, generator/IBR connection requirements, or grid code behaviour in a TenneT or Dutch DSO context, consult `rfg-compliance-nl.md` first. The Dutch document is the authoritative implementation of NC RfG for the Netherlands and references Netcode elektriciteit articles directly. If the Dutch document does **not** address the specific question, fall back to `vde-ar-n-4120.md`. The Dutch grid code framework draws from German VDE approaches in places, and where the Dutch document is silent the German rule often has detailed guidance.

**Storage vs generation: pick the right Dutch document:** For an **Electricity Storage Module (ESM / BESS)** question, use `esm-compliance-nl.md`. For a conventional **Power Generating Module (PGM)** question, use `rfg-compliance-nl.md`. The two are companion documents from Netbeheer Nederland (both v2.0, valid from 1 April 2024). The ESM document only spells out the storage-specific parts (ESM type definition, storage ONP, RMS/EMT storage-unit and controller model requirements, on-site testing for ESM ≥ 5 MW, and the LFSM-U-Storage requirement in full); for every other requirement it cross-references the RfG document by section (e.g. ESM §4.2.1 points to RfG §4.2.2 for the underlying LFSM-U test/simulation detail). So a full ESM answer often needs **both** files: start in `esm-compliance-nl.md`, then follow its cross-reference into `rfg-compliance-nl.md` for the shared test/simulation specification, and cite both.

**When using the German fallback, the citation must be explicit:** "Taken from VDE-AR-N 4120 §<chapter>.<section>; the Dutch RfG compliance document does not address this point directly." This is important for the user: they need to know when they're looking at a Dutch source versus a German source consulted as fallback. SA Grid Code material (when added) does not follow this fallback chain; it is independent.

#### rfg-compliance-nl.md: RfG Compliance Verification for Power Generating Modules type B, C and D (Netbeheer Nederland, v2.0, valid from 1 April 2024)

**Best for:** Dutch implementation of NC RfG. The authoritative document for what TenneT and the Dutch DSOs accept as compliance evidence. Covers Operational Notification Procedures (EON/ION/FON/LON for each PGM type), and requirement-by-requirement test and simulation specifications for the full RfG compliance set. References Netcode elektriciteit articles throughout, and links each requirement back to NC RfG articles.

**Contents:**
- §1 Scope
- §2 Definitions
  - 2.1 Abbreviations
  - 2.2 Definitions
- §3 Operational Notification Procedure for New Power Generating Modules
  - 3.1 RfG type definition (Type A/B/C/D thresholds)
  - 3.2 RfG Operational Notification Procedure (EON, ION, FON, LON, for Type A and Type B-D)
  - 3.3 Prototype generating units in PPM
  - 3.4 Type A documents
  - 3.5 Type B-D main documents
  - 3.6 Type B-D technical data
  - 3.7 Type B-D test reports
  - 3.8 Type B-D simulation model
- §4 Grid connection of generators (RfG)
  - 4.1 RfG compliance
  - 4.2 RfG compliance testing and simulation per PGM requirement:
    - 4.2.1 LFSM-O
    - 4.2.2 LFSM-U
    - 4.2.3 FSM
    - 4.2.4 Frequency restoration
    - 4.2.5 Black start capability (if applicable)
    - 4.2.6 Tripping to houseload
    - 4.2.7 Frequency range and Voltage range
    - 4.2.8 Reactive power capability (U-Q/Pmax and P-Q/Pmax profiles)
    - 4.2.9 Active power controllability
    - 4.2.10 Voltage control mode (sub-modes 1 and 2)
    - 4.2.11 Reactive power control mode
    - 4.2.12 Power factor control mode
    - 4.2.13 Island operation (if applicable)
    - 4.2.14 FRT (profiles for B, C and D)
    - 4.2.15 Reconnecting after disconnection
    - 4.2.16 Post-fault active power recovery
    - 4.2.17 Power Oscillation Damping control (POD)
    - 4.2.18 Fast fault current injection
    - 4.2.19 Synthetic inertia
    - 4.2.20 Power quality (flicker, harmonics)
    - 4.2.21 Insulation coordination

#### esm-compliance-nl.md: Electricity Storage Modules compliance verification for ESM type A, B, C and D (Netbeheer Nederland, v2.0, valid from 1 April 2024)

**Best for:** Dutch compliance for **Electricity Storage Modules (BESS / storage)**, the storage companion to `rfg-compliance-nl.md`. Covers the ESM type definition, the storage Operational Notification Procedure (preliminary ESMD submission timing, final PGMD/ESMD deadlines), storage-unit and controller **RMS and EMT simulation-model requirements**, the on-site testing rule for **ESM ≥ 5 MW**, the Type B simplification when unit and park-controller certificates are available, and the storage-specific **LFSM-U-Storage** requirement in full. For all other requirements it cross-references the RfG document by section, so pair it with `rfg-compliance-nl.md` for the shared test/simulation detail. References Netcode elektriciteit articles throughout.

**Contents:**
- §1 Scope
- §2 Definitions
  - 2.1 Abbreviations
  - 2.2 Definitions (incl. Connection capacity)
- §3 Operational Notification Procedure for New Electricity Storage Modules
  - 3.1 ESM type definition (Type A/B/C/D thresholds; type-identification diagram)
  - 3.2 Operational Notification Procedure (EON/ION/FON/LON; preliminary vs final ESMD/PGMD timing)
  - 3.3 Type A documents
  - 3.4 Type B to D main documents
  - 3.5 Type B to D technical data
  - 3.6 Type B to D test reports
  - 3.7 Type B to D simulation model (storage-unit and controller RMS/EMT model requirements)
- §4 Grid connection of electricity storage modules
  - 4.1 ESM compliance (on-site testing for ESM ≥ 5 MW; LFSM-O/U simulation deletion for Type B with certificates)
  - 4.2 Compliance testing and simulation for ESM
    - 4.2.1 LFSM-U-Storage (storage-specific; other requirements cross-reference the RfG document)

#### vde-ar-n-4120.md: VDE-AR-N 4120 (English translation): Technical Requirements for the Connection and Operation of Customer Installations to the HV Network (TCR high voltage), VDE Application Rule, November 2018

**Best for:** German HV connection requirements. **Use as fallback when `rfg-compliance-nl.md` does not address a specific question.** Strong on HV transfer station design, secondary equipment and protection at the connection point, network-side dynamic stability requirements for Type 2 power generating plants (§10.2.3.3), decoupling protection at generating units (§10.3.4.7), system perturbations (voltage variations, flicker, harmonics, unbalance, audio-frequency ripple control, carrier-frequency utilisation), instrument transformers and metering, and behaviour of power generating plants connected to HV.

**Contents:**
- §1 Scope
- §2 Normative references
- §3 Terms, definitions and abbreviations
  - 3.1 Terms and definitions (incl. power, voltage, current, transformer-related terms)
  - 3.2 Abbreviations
- §4 General principles
  - 4.1 Stipulations and regulations
  - 4.2 Connection process and documents relevant for connection
  - 4.3 Putting into service of the network connection
  - 4.4 Commissioning of the power generating plant
- §5 Network connection
  - 5.1 Connection point determination
  - 5.2 Rating of the network equipment
  - 5.3 Operating voltage and minimum short-circuit power (Type 1 installations)
  - 5.4 System perturbations (voltage variations, flicker, harmonics, unbalance, audio-frequency ripple control, carrier-frequency utilisation)
- §6 Transfer station
  - 6.1 Structural design
  - 6.2 Electrical design (including earthing)
  - 6.3 Secondary equipment (telecontrol, auxiliary supply, protection equipment)
  - 6.4 Disturbance recorder
- §7 Metering for billing purposes
- §8 Operation of the customer installation
  - 8.1 to 8.8 General operation, network control, works, access, on-site operation, maintenance, 110 kV coupling, disturbances
  - 8.9 Stand-by generators
  - 8.10 Storage units
  - 8.11 EV charging systems
- §9 Modification, decommissioning, and dismantling
- §10 Power generating plants
  - 10.1 General
  - 10.2 Behaviour connected to the network (incl. 10.2.3.3 Dynamic network stability for Type 2 plants)
  - 10.3 Protection (incl. 10.3.4.7 Decoupling protection at the generating units)
- §11 Certification (incl. 11.2 Unit certificate)
- Appendices (incl. set values for protection equipment at the network connection point)

---

## Textbooks

### textbooks/power-systems/

#### padiyar.md: Power System Dynamics: Stability and Control, K.R. Padiyar, 2nd Edition

**Best for:** classical dynamics with strong coverage of SSR (subsynchronous resonance) and energy-function methods for direct transient stability evaluation, both areas where Kundur is comparatively light. Also solid on small-signal SMIB theory (§7), PSS application with worked examples (§8), and discrete transient stability controllers (dynamic braking, fast valving, series-cap insertion, §14). Indian textbook tradition, slightly more mathematical/theoretical than Kundur in places.

**Contents:**
- Chapter 1: Basic Concepts
  - 1.1 General
  - 1.2 Power System Stability
  - 1.3 States of Operation and System Security
  - 1.4 System Dynamic Problems: current status and recent trends
- Chapter 2: Review of Classical Methods
  - 2.1 System Model (swing equation)
  - 2.2 Mathematical preliminaries (equilibrium points, stability)
  - 2.3 Steady-state stability
  - 2.4 Transient stability (point-by-point method, equal-area criterion)
  - 2.5 Simplified representation of excitation control
- Chapter 3: Modelling of Synchronous Machine
  - 3.1 Introduction
  - 3.2 Synchronous machine (flux linkage, voltage, torque equations)
  - 3.3 Park's transformation
  - 3.4 Steady-state performance
  - 3.5 Per-unit quantities
  - 3.6 Equivalent circuits
  - 3.7 Determination of equivalent-circuit parameters
  - 3.8 Measurements for obtaining data
  - 3.9 Saturation models
  - 3.10 Transient analysis
- Chapter 4: Excitation and Prime Mover Controllers
  - 4.1 Excitation system
  - 4.2 Excitation system modelling (transducer, exciters, ESS/TGR, PSS)
  - 4.3 Standard block diagrams (DC, AC, static excitation)
  - 4.4 State-equation representation
  - 4.5 Prime-mover control (hydraulic, steam turbines, speed-governing)
  - 4.6 Examples
- Chapter 5: Transmission Lines, SVC and Loads
  - 5.1 Transmission line modelling, D-Q transformation
  - 5.2 D-Q transformation using α-β variables
  - 5.3 Static var compensators (types, controllers, modelling)
  - 5.4 Loads (static and dynamic representation)
- Chapter 6: Dynamics of a Synchronous Generator Connected to Infinite Bus
  - 6.1 System model
  - 6.2 Synchronous machine model
  - 6.3 Application of Model 1.1
  - 6.4 Calculation of initial conditions
  - 6.5 System simulation
  - 6.6 Consideration of other machine models
  - 6.7 Inclusion of SVC model
- Chapter 7: Analysis of Single Machine System (Small Signal)
  - 7.1 Small-signal analysis with block diagram representation
  - 7.2 Characteristic equation and Routh-Hurwitz
  - 7.3 Synchronising and damping torques analysis
  - 7.4 Small-signal model: state equations
  - 7.5 Nonlinear oscillations and Hopf bifurcation
- Chapter 8: Application of Power System Stabilizers
  - 8.1 Introduction
  - 8.2 Basic concepts in applying PSS
  - 8.3 Control signals
  - 8.4 Structure and tuning of PSS
  - 8.5 Field implementation and operating experience
  - 8.6 Examples of PSS design and application
  - 8.7 Stabilisation through HVDC and SVC controllers
  - 8.8 Recent developments and future trends
- Chapter 9: Analysis of Multimachine System
  - 9.1 Simplified system model
  - 9.2 Detailed models, Case I
  - 9.3 Detailed models, Case II
  - 9.4 Inclusion of load and SVC dynamics
  - 9.5 Modal analysis of large power systems
  - 9.6 Case studies
- Chapter 10: Analysis of Subsynchronous Resonance (SSR)
  - 10.1 SSR in series-compensated systems
  - 10.2 Modelling of mechanical system
  - 10.3 Analysis of mechanical system
  - 10.4 Analysis of combined system
  - 10.5 Computation of Ye(s), simplified machine model
  - 10.6 Computation of Ye(s), detailed machine model
  - 10.7 Torsional interaction, physical reasoning
  - 10.8 State-space equations and eigenvalue analysis
  - 10.9 Simulation of SSR
  - 10.10 Case study
- Chapter 11: Countermeasures for SSR
  - 11.1 System planning considerations
  - 11.2 Filtering schemes
  - 11.3 Damping schemes
  - 11.4 Relaying and protection
- Chapter 12: Simulation for Transient Stability Evaluation
  - 12.1 Mathematical formulation
  - 12.2 Solution methods
  - 12.3 Formulation of system equations
  - 12.4 Solution of system equations
  - 12.5 Simultaneous solution
  - 12.6 Case studies
  - 12.7 Dynamic equivalents and model reduction
- Chapter 13: Application of Energy Functions for Direct Stability Evaluation
  - 13.1 Introduction
  - 13.2 Mathematical formulation
  - 13.3 Energy function analysis of a single-machine system
  - 13.4 Structure-preserving energy function
  - 13.5 Structure-preserving EF with detailed generator models
  - 13.6 Determination of stability boundary
  - 13.7 Extended Equal-Area Criterion (EEAC)
  - 13.8 Case studies
- Chapter 14: Transient Stability Controllers
  - 14.1 System design for transient stability
  - 14.2 Discrete supplementary controls
  - 14.3 Dynamic braking
  - 14.4 Discrete control of excitation systems
  - 14.5 Momentary and sustained fast valving
  - 14.6 Discrete control of HVDC links
  - 14.7 Series capacitor insertion
  - 14.8 Emergency control measures
- Chapter 15: Introduction to Voltage Stability
  - 15.1 What is voltage stability?
  - 15.2 Factors affecting voltage instability and collapse
  - 15.3 Comparison of angle and voltage stability
  - 15.4 Analysis of voltage instability and collapse
  - 15.5 Integrated analysis of voltage and angle stability
  - 15.6 Control of voltage instability

### textbooks/protection/

*(none yet)*

When a textbook is added, the entry follows this format:

```
#### <filename>.md: <Title>, <Author>, <Year>

**Best for:** <when to reach for this book>

**Contents:**
- Chapter 1: ...
  - 1.1 ...
  - 1.2 ...
...
```

---

## Papers

### papers/restoration/

#### cigre-tb-911.md: CIGRE TB 911: Power System Restoration accounting for a rapidly changing power system and generation mix (WG C2.26, 2023)

**Best for:** *modern* restoration practice: anything involving IBR (grid-following and grid-forming), HVDC use in restoration, DER, soft-energisation methodology, ferroresonance during restoration, BESS used for cranking, and real-world test cases (BIPS Brazil, UK, Finland, India, Australia). The classical restoration material from older textbooks doesn't cover IBR/GFM/HVDC contributions, so this is the go-to for low-inertia / inverter-rich systems. Also strong on modelling detail levels for restoration studies and case studies (§6).

**Contents:**
- §1 Background
  - 1.1 Functional requirements (black start generators; overall power system; substations)
  - 1.2 Overview of restoration strategies (bottom-up, top-down, hybrid; BIPS example; distribution-network restoration; UK strategies)
  - 1.3 Lessons learned from recent international experiences
  - 1.4 Relevant international activities (CIGRE WG C2.23, C2.25; PNNL; IEEE PES)
- §2 The use of different grid-scale generation technologies in system restoration
  - 2.1 Black start vs restoration support
  - 2.2 Synchronous machines during restoration
  - 2.3 IBR during restoration
    - 2.3.2 Grid-following inverters (general; SCR requirements; wind farms, BIPS experience)
    - 2.3.3 Grid-forming inverters (as cranking generator; as direct black start source; Newman off-grid mining; Dalrymple BESS)
  - 2.4 HVDC links (LCC and VSC; Belo Monte Bipole 1 procedures for transformer energisation and pole deblocking)
  - 2.5 Requirements for different generation technologies, Australian example (IBRs providing support; IBRs providing black start)
  - 2.6 Information required from different generation technologies (shutdown/restart; communications; synchronous; IBRs)
- §3 Distributed energy resources and loads
  - 3.1 Load types and challenges during restoration
  - 3.2 DER types (rotating, inverter-based)
  - 3.3 DER challenges (rotating-DER technical limitations; inverter-based DER challenges; DSO/TSO coordination)
  - 3.4 Positive contribution of DER during restoration
- §4 Networks
  - 4.1 General considerations (possible network modifications, control and protection schemes: negative-sequence current protection, impedance-based relays)
  - 4.2 Physical testing of black start capability with cranking from transmission network (soft-energisation methodology; Nemolink HVDC tests; ALEGro VSC top-down tests; ferroresonance in Finnish system; Indian black start tests; BESS-fed wind farm energisation)
  - 4.3 Restoration from distribution networks and microgrids (block load pickup; transformer energisation; circuit energisation; distribution island operations; anchor generator start-up; frequency/voltage stability; synchronising back to wider network; microgrids)
  - 4.4 Physical testing with cranking from distribution network
- §5 Communications and cybersecurity
  - 5.3 System restoration under cyber attacks
- §6 Data, models and tools
  - 6.2 Power system modelling and simulation tools
  - 6.3 Level of modelling detail per component for restoration studies
  - 6.4 Transmission line and cable energisation study
  - 6.5 Case studies
- §7 Conclusion
- §8 References

### papers/energization/

#### cigre-tb-568.md: CIGRE TB 568: Transformer Energization in Power Systems: A Study Guide (WG C4.307, February 2014)

**Best for:** everything on transformer energisation transients: inrush current physics and harmonic content, sympathetic interaction (parallel and series) between an energising and an already-energised transformer, pseudo-inrush on re-energisation, RMS-voltage drop, and resonant temporary overvoltages from network parallel resonances. The definitive reference for **EMT study set-up** of energisation events: study-zone extent, transformer models (STC, BCTRAN, topology-based), saturation-curve derivation, residual flux, line/cable/generator/load modelling, and network equivalents (power-frequency, single-resonance, FDNE). Also covers mitigation techniques (controlled/point-on-wave switching, pre-insertion resistors, sequential energisation, damping) and stochastic assessment of overvoltage probability. Annex C has validated case studies (simulation vs field measurement). Use this for any grid-code TOV/energisation compliance study, arrester/transformer stress evaluation, or PowerFactory EMT energisation modelling.

**Contents:**
- §1 Introduction
- §2 Inrush currents and transformer energization
  - 2.1 Transformer saturation and inrush currents
  - 2.2 Harmonic content of the inrush current
  - 2.3 Sympathetic interaction (2.3.1 parallel; 2.3.2 series)
  - 2.4 Pseudo-inrush due to re-energization
- §3 Transient voltage distortion due to transformer energization
  - 3.1 RMS-voltage drop
  - 3.2 Resonant overvoltages due to network parallel resonances
- §4 Mitigation techniques and best practices
  - 4.1 Mitigation of the inrush currents (controlled switching / point-on-wave; pre-insertion resistors; sequential energisation)
  - 4.2 Mitigation of the temporary overvoltages
- §5 Simulating transformer energization transients
  - 5.1 Modelling of the network for EMT studies (5.1.1 study zone; 5.1.2 transformers: physical aspects, STC/BCTRAN/topology-based models, practical modelling, saturation, air-core inductance, residual flux, hysteresis; 5.1.3 lines, cables, network equivalents, generators, loads, circuit breakers)
  - 5.2 Quantification of the overvoltage stress in transformers and surge arresters
  - 5.3 Parameter uncertainty assessment and stochastic simulation
- §6 Conclusions
- Annex A: Analytical calculation of inrush current
- Annex B: Calculation of the saturation curve from the no-load test
- Annex C: Case study examples & simulation results vs field measurements

### papers/overvoltage/

#### cigre-wg-33-10.md: CIGRE WG 33.10: Temporary Overvoltage Withstand Characteristics of Extra High Voltage Equipment (ELECTRA No. 179, August 1998), *bilingual FR/EN; use the English sections*

**Best for:** the classic **TOV withstand-versus-time curves** per equipment class at EHV (≥345 kV). Gives amplitude-vs-duration withstand characteristics for power transformers, shunt reactors, shunt capacitors, voltage/current transformers, circuit breakers, GIS, cables, and surge arresters, distinguishing magnetic-core equipment (over-excitation/thermal limited) from non-magnetic equipment (insulation limited). The go-to source for the **U/t TOV capability curve** used to check energisation and load-rejection overvoltage results against equipment limits. Appendix summarises manufacturer/utility questionnaire replies. Note it is EHV-focused (≥345 kV); flag when extrapolating to lower voltage levels.

**Contents (English text starts at the "TEMPORARY OVERVOLTAGE WITHSTAND CHARACTERISTICS…" heading):**
- Introduction
- Power transformers
- Shunt reactors
- Shunt capacitors
- Voltage and current transformers
- Circuit breakers
- Gas insulated substations (GIS)
- Cables
- Arresters
- References
- Appendix: Summary of the replies to the TOV questionnaire

---

## PowerFactory Python Reference

### powerfactory/

Scripting only: Python (and by extension DPL) methods, attributes and command options. For what a model parameter means or which equations PowerFactory solves, use the Technical References in the next section instead. The User Manual and DSL manual are not bundled yet; answer from training data and flag it.

#### python-reference.md: DIgSILENT PowerFactory 2025 Python Function Reference (r125728, September 2025)

**Best for:** any PowerFactory Python scripting question: application methods (`GetCalcRelevantObjects`, `GetAll`, project and study case handling, output window), file system, environment, mathematics, and class-specific methods. Most answers live in §5, one subsection per class. The methods are PF 2025; flag possible differences for older versions.

**Heading format and lookup.** Class subsections are headed `### 5.2.31 ### ElmSym`. A bare `grep -n "ElmSym"` returns every mention, so land on the subsection with:

```
grep -nE "^### [0-9.]+ ### ElmSym$" references/powerfactory/python-reference.md
```

Find the next `### ` heading to bound the range, then view only that range. Cite as "PF Python Reference §5.2.31 (ElmSym)".

**Contents:**
- §1 General Description
- §2 PowerFactory Module
- §3 Application Methods
  - 3.1 File System
  - 3.2 Date/Time
  - 3.3 Dialogue Boxes
  - 3.4 Environment
  - 3.5 Mathematics
  - 3.6 Output Window
- §4 Output Window
- §5 Object Methods
  - 5.1 General Methods (methods common to all objects: attribute get/set, contents, copy, delete, etc.)
  - 5.2 Network Elements (`Elm*`), including:
    - 5.2.2 ElmAsm (induction machine)
    - 5.2.9 ElmComp (composite model)
    - 5.2.10 ElmCoup (switch/coupling)
    - 5.2.12 ElmDsl (DSL model instance)
    - 5.2.15 ElmFilter
    - 5.2.16 ElmGenstat (static generator, typical IBR representation)
    - 5.2.18 ElmLne (line)
    - 5.2.22 ElmNet (grid)
    - 5.2.23 ElmPvsys (PV system)
    - 5.2.25 ElmRelay
    - 5.2.26 ElmRes (result file)
    - 5.2.27 ElmShnt (shunt)
    - 5.2.28 ElmStactrl (station controller)
    - 5.2.30 ElmSvs (SVS)
    - 5.2.31 ElmSym (synchronous machine)
    - 5.2.32 ElmTerm (terminal/busbar)
    - 5.2.34 ElmTr2 (two-winding transformer)
    - 5.2.35 ElmTr3 (three-winding transformer)
    - 5.2.36 ElmTr4 (four-winding transformer)
    - 5.2.43 ElmVscmono (VSC)
    - 5.2.44 ElmXnet (external grid)
    - (45 classes in all; use the grep above for any other)
  - 5.3 Station Elements (`Sta*`): 5.3.1 StaCt, 5.3.2 StaCubic (cubicle), 5.3.16 StaSwitch, and the external measurement classes `StaExt*mea` (5.3.3 to 5.3.15)
  - 5.4 Commands (`Com*`), including:
    - 5.4.13 ComContingency
    - 5.4.17 ComDpl
    - 5.4.23 ComInc (initial conditions for RMS/EMT)
    - 5.4.24 ComLdf (load flow)
    - 5.4.31 ComOutage
    - 5.4.35 ComPvcurves (P-V curves)
    - 5.4.36 ComPython
    - 5.4.37 ComRed (network reduction)
    - 5.4.43 ComRes (result export)
    - 5.4.44 ComShc (short circuit)
    - 5.4.46 ComSim (RMS/EMT simulation)
    - 5.4.47 ComSimoutage (contingency simulation)
    - 5.4.52 ComTasks (task automation, parallel runs)
    - (58 commands in all; classes with no special methods, such as ComMod, ComHldf, ComFsweep, have no subsection here)
  - 5.5 Settings (`Set*`): 5.5.13 SetPrj, 5.5.14 SetScenario, 5.5.15 SetSelect, 5.5.18 SetTime, and others
  - 5.6 Others, including:
    - 5.6.1 BlkDef (block definition), 5.6.2 BlkSig
    - 5.6.9 IntCase (study case), 5.6.16 IntEvt (events folder), 5.6.25 IntMat, 5.6.26 IntMon (result variables), 5.6.31 IntPrj (project), 5.6.37 IntScenario, 5.6.49 IntVec
    - 5.6.53 to 5.6.64 Plt* (plots)
    - 5.6.65 to 5.6.70 Rel* (relay characteristics and logic)
    - 5.6.71 to 5.6.76 Scn* (simulation scans: ScnFreq, ScnFrt, ScnSpeed, ScnSync, ScnVar, ScnVolt)
    - 5.6.82 to 5.6.87 Typ* (types: TypAsmo, TypCtcore, TypLne, TypMdl, TypQdsl, TypTr2)

---

## PowerFactory Technical References

### powerfactory-techref/ (116 documents, own index)

**Best for:** how PowerFactory models each element, type and protection block: model equations, parameter definitions and units, control modes, and behaviour per calculation (load flow, short circuit, RMS, EMT, harmonics, OPF). DIgSILENT PowerFactory 2025 Technical References, converted from the PDFs with the original section numbers and `<!-- p.N -->` page markers.

**Do not catalogue these here.** Open `references/powerfactory-techref/INDEX.md` (about 12 KB). It maps every class (`ElmSym`, `ElmGenstat`, `ElmVsc`, `ElmTr2`, `RelDispoly`, etc.) to its file, groups the 116 documents by category, and lists common topics with section pointers. Each file then carries its own Contents block above its first `---` line.

Coverage at a glance: rotating machines; converters, IBR and storage (static generator, PWM converter, battery, PV); FACTS and HVDC; external grid and sources; transformers and regulators; lines, cables and series elements; shunts, filters, arresters, switches; loads; station, frequency and tap controllers, Q(P)/Q(V) curves; measurement and signal blocks; protection blocks (distance, overcurrent, differential, starting units, fuses, logic); common result variables per calculation; thermal ratings; connection request.

Cite as "PF TechRef <Title> §<section>" (e.g. "PF TechRef Static Generator §3.2.1"), kept distinct from "PF Python Reference §5.2.x".

---

## Curated notes

*(none yet)*

When standalone curated notes are added (distilled clauses, equation summaries, lookup tables), the entry follows:

```
- `<path>/<filename>.md`: <one-line scope>. Best for: <when to use>.
```

---

## Adding new references

**Textbook in markdown:**
1. Choose the right category folder under `textbooks/` (`power-systems/`, `protection/`, etc.). Create a new category folder if none fits.
2. Save with a short hyphenated filename: `<author-or-shortname>.md`.
3. Add an entry under the appropriate `### textbooks/<category>/` heading above, with chapter and section headings (down to one decimal subsection level, e.g. 13.2, not 13.2.1).
4. Re-package the skill.

**Paper or CIGRE TB:**
1. Choose the right topic folder under `papers/` (`restoration/`, `grid-code/`, etc.). Create a new topic folder if none fits.
2. Save with a short hyphenated filename.
3. Add an entry under the appropriate `### papers/<topic>/` heading above.
4. Re-package.

**PowerFactory or other software documentation:**
1. Scripting documents (Python, DPL) go under `powerfactory/` with an entry under `## PowerFactory Python Reference`. A new Technical Reference goes under `powerfactory-techref/` with a row in `powerfactory-techref/INDEX.md` only. The User Manual or DSL manual, when added, gets its own folder and heading (`powerfactory-manual/`, `## PowerFactory User Manual`).
2. Keep section headings greppable (`## 29.3`, `### 29.3.2`) and keep the document's own numbering so citations match the PDF.
3. Re-package.

## Naming conventions

- Short, lowercase, hyphenated filenames: `kundur.md`, `cigre-tb-911.md`, `python-reference.md`.
- No spaces in filenames.
- For ambiguous textbooks (multiple Bergen books, multiple editions): include surname plus year, e.g. `bergen-vittal-1999.md`.
