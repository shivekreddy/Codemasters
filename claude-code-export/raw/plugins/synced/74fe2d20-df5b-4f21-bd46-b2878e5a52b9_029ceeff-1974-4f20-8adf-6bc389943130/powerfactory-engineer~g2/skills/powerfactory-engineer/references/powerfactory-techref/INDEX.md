# PowerFactory Technical References Index

DIgSILENT PowerFactory 2025 Technical References: the model documentation for each element, type and block (equations, parameter definitions, and how the model behaves in load flow, short circuit, RMS, EMT and harmonics). 116 documents, 2830 PDF pages.

These are separate from the PF Python Reference (`references/powerfactory/python-reference.md`), which covers scripting methods only. Use this set for "what does this parameter mean", "what equations does PF use for X", "how is X modelled in RMS vs EMT"; use the Python reference for "how do I script X".

## Lookup pattern

1. Find the class or topic below. `grep -n "ElmSym" references/powerfactory-techref/INDEX.md` works for any class name.
2. Read only the file's own Contents block, which sits above the first `---` line:
   `sed -n '1,/^---$/p' references/powerfactory-techref/<file>.md`
   It lists every chapter and section to three levels, with PDF page numbers.
3. Jump to the section: `grep -nF "## 6.1.4 Saturation" references/powerfactory-techref/<file>.md`, then view to the next heading of the same or higher level. Never read a whole file; the large ones run to 240 KB.
4. Cite as "PF TechRef <Title> §<section>", e.g. "PF TechRef Synchronous Machine §6.1.4", adding "(PDF p.N)" from the nearest `<!-- p.N -->` marker when the exact page helps.

**Conversion notes.** Headings carry the PDF's own section numbers. About 4% of headings (mostly unnumbered labels in relay documents) are placed at the nearest matching position rather than on the printed line. Equations are text-layout extractions: fractions span lines, equation numbers sit at the right margin, and multi-letter subscripts can be split (`xf d` is x_fd). Stacked primes and superscripts are the weakest point. Before quoting an equation in a deliverable, say it was taken from the text extraction and recommend checking the PDF page, or ask the user to confirm it.

## Common topics

- Grid-forming vs grid-following, load flow treatment: `static-generator.md` §3.2.1, `pwm-converter.md` §2.1.1. Dynamic behaviour: static generator RMS §6 and EMT §7; PWM converter RMS §5 and EMT §6
- Dynamic voltage support / fault current injection in short circuit: `static-generator.md` §4.2.2, `pwm-converter.md` §3.2.2
- Converter current controller and negative sequence (RMS/EMT): `pwm-converter.md` §5.3, §5.5, §6.10
- Synchronous machine RMS/EMT equations: `synchronous-machine.md` §6.1.2; saturation §6.1.4; capability curve §2.2.2; short circuit to IEC 60909 §3.2
- Transformer saturation and residual flux (energisation, inrush): `2-w-transformer-3phase.md` §3.4, §6.2.1, §6.3; tap changer model §2 and automatic control §3.3
- External grid: frequency control in load flow §2.1 to §2.2, short-circuit models §3, RMS/EMT §5 (`external-grid.md`)
- Local voltage/Q control modes (Const. V, Q-droop, Iq-droop, Q(P), Q(V), cosphi): `synchronous-machine.md` §2.1, `static-generator.md` §3.1, plant level in `station-controller.md`
- Result variable identification names (for example `m:u`, `m:u:A`) per calculation: the `common-result-variables-*.md` files

## Documents by category

Each row: file, title, PowerFactory classes, PDF pages.

### Rotating machines

| File | Title | Classes | Pages |
|---|---|---|---|
| `synchronous-machine.md` | Synchronous Machine | ElmSym, TypSym | 97 |
| `induction-machine.md` | Asynchronous Machine | ElmAsm, TypAsmo | 76 |
| `induction-machine-saturable.md` | Saturable Asynchronous Machine | ElmAsm, TypAsm1 | 32 |
| `doubly-fed.md` | Doubly-Fed Induction Machine | ElmAsmsc, TypAsmo | 17 |
| `dc-machine.md` | DC Machine | ElmDcm, ElmDcmbi | 22 |
| `motor-driven-machine.md` | Motor Driven Machine | ElmMdm | 11 |
| `softstarter.md` | Softstarter | ElmVar | 11 |

### Converters, IBR and storage

| File | Title | Classes | Pages |
|---|---|---|---|
| `static-generator.md` | Static Generator | ElmGenstat | 64 |
| `pwm-converter.md` | PWM Converter | ElmVsc, ElmVscmono | 105 |
| `battery.md` | Battery | ElmBattery, ElmBatterybi | 13 |
| `pv-system.md` | PV System | ElmPvsys, TypPvpanel | 22 |
| `pv-panel.md` | PV Panel | ElmPvpanel, TypPvpanel | 19 |
| `pv-mpp-tracker.md` | PV MPP Tracking Controller | ElmPvmpp | 14 |
| `rectifier.md` | Rectifier / Inverter | ElmRec, ElmRecmono, TypRec | 38 |
| `dcdc-converter.md` | DC-DC Converter | ElmDcdc, ElmDcdcbi | 23 |
| `mmc-valve.md` | MMC Valve | ElmMmcvalve | 13 |
| `dc-valve.md` | DC Valve | ElmValve | 13 |
| `ac-dc-connector.md` | AC/DC Connector | ElmConnectacdc | 4 |

### FACTS and HVDC

| File | Title | Classes | Pages |
|---|---|---|---|
| `static-var-system.md` | Static Var System (SVS) | ElmSvs, ElmSvsctrl | 28 |
| `mmc-statcom.md` | MMC STATCOM | ElmStatcom | 36 |
| `sssc.md` | Static Synchronous Series Compensation | ElmSssc | 24 |
| `tcsc.md` | Thyristor-Controlled Series Compensation | ElmTcsc | 15 |
| `hvdc-lcc.md` | HVDC LCC/CCC | ElmHvdclcc, TypHvdclcc | 24 |
| `series-capacitor.md` | Series Capacitor | ElmScap | 27 |

### Grid equivalents and sources

| File | Title | Classes | Pages |
|---|---|---|---|
| `external-grid.md` | External Grid | ElmXnet | 32 |
| `voltage-source.md` | AC Voltage Source | ElmVac, ElmVacbi | 44 |
| `ac-current-source.md` | AC Current Source | ElmIac, ElmIacbi | 21 |
| `dc-voltage-source.md` | DC Voltage Source | ElmDcu, ElmDcubi | 11 |
| `dc-current-source.md` | DC Current Source | ElmDci, ElmDcibi | 8 |
| `fourier-source.md` | Fourier Source | ElmFsrc | 10 |
| `impulse.md` | Impulse Source | ElmImpulse | 12 |
| `equivalent-data.md` | Frequency Dependent Network Equivalent Data | (general) | 7 |
| `common-impedance.md` | Common Impedance | ElmZpu | 13 |

### Transformers and regulators

| File | Title | Classes | Pages |
|---|---|---|---|
| `2-w-transformer-3phase.md` | Two-Winding Transformer (3-Phase) | ElmTr2, TypTr2 | 80 |
| `2-w-transformer-single-phase.md` | Single Phase Two Winding Transformer | ElmTr2, TypTr2 | 24 |
| `3-w-transformer-3phase.md` | Three-Winding Transformer | ElmTr3, TypTr3 | 46 |
| `3-w-transformer-1phase.md` | Single Phase Three Winding Transformer | ElmTr3, TypTr3 | 29 |
| `4-w-transformer-3phase.md` | Four-Winding Transformer | ElmTr4, TypTr4 | 31 |
| `multi-winding-transformer-3phase.md` | Multi-Winding Transformer | ElmTrmult, TypTrmult | 21 |
| `booster-transformer.md` | Booster Transformer | ElmTrb, TypTrb | 16 |
| `step-voltage-regulator.md` | Step-Voltage Regulator | ElmVoltreg, TypVoltreg | 26 |

### Lines, cables and series elements

| File | Title | Classes | Pages |
|---|---|---|---|
| `overhead-line-models.md` | Overhead Line Models | ElmLne, TypLne, TypGeo, TypTow | 67 |
| `overhead-line-constants.md` | Overhead Line Constants | TypGeo, TypTow, TypCon | 26 |
| `cable-system.md` | Cable System | ElmCabsys, TypCabsys | 40 |
| `mutual-data.md` | Frequency Dependent Mutual Data | ElmMut | 5 |
| `series-reactor.md` | Series Reactor | ElmSind | 28 |
| `series-filter.md` | Series RLC-Filter | ElmSfilt | 12 |
| `duplex-reactor.md` | Duplex Reactor | ElmDuplex | 10 |
| `dc-inductive-coupling.md` | DC Inductive Coupling | ElmMdc | 7 |
| `fault-current-limiter.md` | Fault Current Limiter | ElmFcl | 9 |
| `train.md` | Train, Train Line Model | ElmTrain, TypTrain | 17 |

### Shunts, filters, earthing and switching

| File | Title | Classes | Pages |
|---|---|---|---|
| `shunt.md` | Filter/Shunt | ElmShnt | 46 |
| `filter.md` | Harmonic Filter | ElmFilter | 26 |
| `earthing-reactor.md` | Neutral Earthing Reactor/Conductor | ElmNec | 7 |
| `surge-arrester.md` | Surge Arrester | StaSua, StaSuabi | 11 |
| `breaker-switch.md` | Breaker/Switch | ElmCoup, StaSwitch, TypSwitch, EvtSwitch | 17 |

### Loads

| File | Title | Classes | Pages |
|---|---|---|---|
| `general-load.md` | General Load | ElmLod, TypLod | 42 |
| `complex-load.md` | Complex Load | ElmLod, TypLodind | 18 |
| `wecc-load.md` | WECC Composite Load Model (CMPLDW) | ElmLod, TypLodwecc | 19 |
| `lvload.md` | Low-Voltage Load and Partial LV-Load | ElmLodlv, ElmLodlvp | 32 |
| `mvload.md` | MV Load | ElmLodmv, TypDistrf | 31 |
| `dc-load.md` | DC Load | ElmLoddc, ElmLoddcbi, TypLod | 12 |

### Plant and network controllers

| File | Title | Classes | Pages |
|---|---|---|---|
| `station-controller.md` | Station Controller | ElmStactrl | 33 |
| `power-frequency-controller.md` | Power Frequency Controller | ElmSecctrl | 7 |
| `tap-controller.md` | Tap-Controller | ElmTapctrl | 7 |
| `q-p-curve.md` | Q(P)-Curve | IntQpcurve | 7 |
| `q-v-curve.md` | Q(V)-Curve | IntQvcurve | 7 |

### Measurement and signal blocks

| File | Title | Classes | Pages |
|---|---|---|---|
| `current-measurement.md` | Current Measurement | StaImea | 17 |
| `voltage-measurement.md` | Voltage Measurement | StaVmea | 22 |
| `power-measurement.md` | Power Measurement | StaPqmea | 16 |
| `phase-measurement-device.md` | Phase Measurement Device | ElmPhi pll | 17 |
| `pll-measurement.md` | PLL Phase/Frequency Measurement | StaPll | 18 |
| `current-transformer.md` | Current Transformer | StaCt, StaCtcore, TypCt, TypCtcore | 29 |
| `voltage-transformer.md` | Voltage Transformer | StaVt, StaVtsec, TypVt, TypVtsec | 40 |
| `measurement-file.md` | Measurement File | ElmFile | 12 |
| `fast-fourier-transform.md` | Fast Fourier Transformation | ElmFft | 13 |
| `clock.md` | Clock | ElmClock | 10 |
| `pulse-generator.md` | Pulse Generator | ElmPulsegen | 12 |
| `sample-hold.md` | Sample and Hold | ElmSamp | 10 |
| `register.md` | Register | ElmReg | 10 |
| `trigger.md` | Trigger | ElmTrigger | 11 |

### Protection

| File | Title | Classes | Pages |
|---|---|---|---|
| `relbiasidiff.md` | Differential Protection | RelBiasidiff, TypBiasidiff | 17 |
| `relchar.md` | Common Time Characteristic | RelChar, TypChar | 23 |
| `relctadapt.md` | CT Adapter | RelCtadapt, TypCtadapt | 9 |
| `reldir.md` | Directional Determination | RelDir, TypDir | 15 |
| `reldisbl.md` | Distance Blinder | RelDisbl, TypDisbl | 22 |
| `reldisdir.md` | Distance Directional Determination | RelDisdir, TypDisdir | 10 |
| `reldisloadenc.md` | Distance Load Encroachment | RelDisloadenc, TypDisloadenc | 21 |
| `reldismho.md` | Distance Mho | RelDismho, TypDismho | 35 |
| `reldispoly.md` | Distance Polygon | RelDispoly, TypDispoly | 50 |
| `reldispspoly.md` | Power Swing | RelDispspoly, TypDispspoly | 23 |
| `relfdetabb.md` | ABB Starting | RelFdetabb, TypFdetabb | 37 |
| `relfdetaegalst.md` | AEG/Alstom starting unit | RelFdetaegalst, TypFdetaegalst | 22 |
| `relfdetalst.md` | Alstom EPAC starting unit | RelFdetalst, TypFdetalst | 19 |
| `relfdetect.md` | Starting/Fault Detector | RelFdetect, TypFdetect | 20 |
| `relfdetsie.md` | Siemens starting unit | RelFdetsie, TypFdetsie | 24 |
| `relfuse.md` | Fuse | RelFuse, TypFuse | 17 |
| `relioc.md` | Instantaneous Overcurrent | RelIoc, TypIoc | 20 |
| `rellogic.md` | Logic Block | RelLogic, TypLogic | 19 |
| `relmeasure.md` | Measurement Block | RelMeasure, TypMeasure | 16 |
| `relseldir.md` | SEL Directional | RelSeldir, TypSeldir | 24 |
| `reltimer.md` | Timer | RelTimer, TypTimer | 17 |
| `reltoc.md` | Time Overcurrent | RelToc, TypToc | 23 |
| `relulim.md` | Voltage Protection | RelUlim, TypUlim | 18 |
| `relzpol.md` | Distance Polarising | RelZpol, TypZpol | 21 |
| `recloser.md` | Recloser Block | RelRecl, TypRecl | 17 |
| `logic-dip.md` | Logic/DIP | RelLogdip, TypLogdip | 10 |
| `current-time-characteristic.md` | I-t Characteristic | TypChatoc | 15 |
| `c37-configuration.md` | C37 Configuration | ElmC37, TypC37 | 18 |

### Result variables and other

| File | Title | Classes | Pages |
|---|---|---|---|
| `common-result-variables-load-flow.md` | Common Result Variables: Load Flow | (general) | 61 |
| `common-result-variables-short-circuit.md` | Common Result Variables: Short Circuit | (general) | 55 |
| `common-result-variables-rms.md` | Common Result Variables: Rms | (general) | 38 |
| `common-result-variables-emt.md` | Common Result Variables: Emt | (general) | 19 |
| `common-result-variables-harmonics.md` | Common Result Variables: Harmonics | (general) | 74 |
| `thermal-ratings.md` | Thermal Ratings Definition | IntThrating | 15 |
| `connection-request.md` | Connection Request | ElmConreq | 27 |
