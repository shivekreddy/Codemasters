# GCC Toolbox: User Manual

Grid code compliance studies in DIgSILENT PowerFactory 2025 (SP6) for Type D power park
modules and electricity storage modules in the Netherlands (NBNL PGMCV / ESMCVD 2.0, Dutch RfG).

This manual explains how to set up a project, run each script, and find and check the results.
You do not need to know Python to use the toolbox. You only edit one settings file per project,
plus an occasional setting at the top of a script.

---

## Contents

1. [What the toolbox does](#1-what-the-toolbox-does)
2. [Before you start (one time only)](#2-before-you-start-one-time-only)
3. [Step 1: fill in the project settings](#3-step-1-fill-in-the-project-settings)
4. [How to run a script in PowerFactory](#4-how-to-run-a-script-in-powerfactory)
5. [Fault ride through (FRT) study](#5-fault-ride-through-frt-study)
6. [Frequency study](#6-frequency-study)
7. [Reactive power capability study (EON)](#7-reactive-power-capability-study-eon)
8. [Where the results go](#8-where-the-results-go)
9. [Common changes, with examples](#9-common-changes-with-examples)
10. [Troubleshooting](#10-troubleshooting)
11. [What the toolbox does not do](#11-what-the-toolbox-does-not-do)
12. [Quick reference card](#12-quick-reference-card)

---

## 1. What the toolbox does

The toolbox covers three studies. Each study is a short chain of scripts that you run in order.

| Study | What it shows | Scripts, in run order |
|---|---|---|
| **Fault ride through (FRT)** | The plant stays connected during grid faults, injects reactive current, and recovers its active power afterwards (NBNL 4.2.14, 4.2.16, 4.2.18) | frt_1, (frt_2), frt_3, frt_4, frt_5 |
| **Frequency** | The plant changes its active power correctly when the grid frequency rises or falls (LFSM-O, LFSM-U, FSM; NBNL 4.2.1 to 4.2.3) | freq_1, freq_2, freq_3, freq_4 |
| **Reactive power capability (EON)** | The plant can deliver the required reactive power over the voltage and power range (load flow; NBNL 4.2.8) | eon_1 to eon_6 |

Each chain does the same four things:

1. **Build the study cases** in PowerFactory, and optionally run them.
2. **Export** the simulation results to CSV files.
3. **Export the plots** as images for the report.
4. **Check compliance** and write an Excel workbook with pass or fail per case and the report tables.

The number in each script name is its place in the run order.

**Location name.** The toolbox calls the point where the plant connects to the grid the
**connection point (CP)**. Plot legends and report tables say "CP". Some page and file names
inside PowerFactory and in the export folders still say "POC" (for example the plot page `POC`
and the file `POC.csv`). They mean the same point.

---

## 2. Before you start (one time only)

### 2.1 What you need

- DIgSILENT PowerFactory 2025 SP6, with Python scripting.
- The Python packages below, installed in the Python that PowerFactory uses.

| Package | Used for |
|---|---|
| PyYAML | reading the settings files (every script needs it) |
| numpy, pandas | the compliance checks and the EON workbooks |
| openpyxl | writing the Excel workbooks |
| matplotlib | the check plots and the EON report figures |

To install them, open a Command Prompt and run (change the path to your PowerFactory Python):

```
"C:\Program Files\DIgSILENT\Python\python.exe" -m pip install pyyaml numpy pandas openpyxl matplotlib
```

If you are not sure which Python installation PowerFactory uses, check the Python settings
in the PowerFactory configuration, or ask your PowerFactory administrator. The packages must be
installed in that same Python.

[SCREENSHOT: PowerFactory Python settings, showing the Python path]

### 2.2 Copy the toolbox

Copy the whole `GCC_Toolbox` folder to your PC, for example to `C:\GCC_Toolbox`.
**Keep the folder structure as it is.** The scripts look for their settings files one folder
up, so moving a single script out of its folder stops it from working.

```
GCC_Toolbox\
    USER_MANUAL.md                       this manual
    Dynamic Studies\
        project_config.yaml              YOUR PROJECT SETTINGS (edit this)
        netherlands_NC-RfG-TypeD.yaml    grid code requirements (do not edit per project)
        gcc_common.py                    shared code (never run on its own)
        FRT\
            frt_1_create_and_run_cases.py
            frt_2_set_fault_impedance.py
            frt_3_export_raw_data.py
            frt_4_export_plots.py
            frt_5_compliance_check.py
        Frequency\
            freq_1_create_and_run_cases.py
            freq_2_export_raw_data.py
            freq_3_export_plots.py
            freq_4_compliance_check.py
    Reactive Power (EON)\
        eon_config.yaml                  YOUR PROJECT SETTINGS FOR EON (edit this)
        netherlands_RfG_reactive_power.yaml   requirements (do not edit per project)
        eon_common.py                    shared code (never run on its own)
        eon_1_reactive_power_cases.py ... eon_6_sld_export.py
```

**Tip:** make a copy of the whole folder for each project. Then each project keeps its own
settings file, and you can always see which settings produced which results.

### 2.3 Prepare the PowerFactory model

The scripts build every study case from one **base case** in your project. Before you start:

- The base case solves a load flow and runs an RMS simulation without errors.
- The plant controller, inverters and protection are set as in the final design.
- You know the exact names (`loc_name`) of the elements listed in section 3.3. Copy them from
  PowerFactory to avoid typing errors: the names must match exactly, including spaces.

---

## 3. Step 1: fill in the project settings

All project data goes into **one file**: `Dynamic Studies\project_config.yaml`.
(The EON study has its own file; see section 7.) Open it with any text editor, such as Notepad
or Notepad++.

### 3.1 How the file works

Every field you must fill in starts with the word **ENTER**, followed by a description of what
to enter. Replace the whole text, including the quotes, with your value.

**Example.** The file arrives like this:

```yaml
plant:
  pmax_mw:        "ENTER plant size: rated active power at the CP [MW]"
  poc_voltage_kv: "ENTER nominal voltage at the CP [kV]"
  q_factor:       "ENTER reactive power factor: Qmax = q_factor x Pmax, e.g. 0.33"
```

After you fill it in:

```yaml
plant:
  pmax_mw:        120.0
  poc_voltage_kv: 150.0
  q_factor:       0.33
```

Rules:

- **Numbers** are written without quotes: `120.0`, not `"120.0"`.
- **Names** are written with quotes: `"Station Control"`.
- **Indentation matters.** Keep the spaces at the start of each line exactly as they are. Use
  spaces, never tabs.
- **Windows folders** need double backslashes inside double quotes:
  `"C:\\Projects\\Plant A\\GCC Results"`.
- `null` means "not used". Leave optional fields on `null` unless you need them.

### 3.2 The safety check

Every script checks the settings file first. If any field still says ENTER, or a number field
holds text, the script **stops before it touches your model** and lists every field to fix.
The list looks like this in the PowerFactory output window:

```
Project config not filled in (C:\GCC_Toolbox\Dynamic Studies\project_config.yaml):
  plant.pmax_mw                   : ENTER plant size: rated active power at the CP [MW]
  plant.poc_voltage_kv            : ENTER nominal voltage at the CP [kV]
  inverter.uv2_trip_ms            : ENTER undervoltage stage 2 time [ms], e.g. 800
Fill in these fields and run again.
```

Fill in the listed fields, save the file, and run the script again. The toolbox never falls back
on a stored value from an earlier project.

### 3.3 The fields, section by section

**Project** (text only; used in workbook headers)

| Field | Enter | Example |
|---|---|---|
| `project.name` | Project or plant name | `"Solar Park Example"` |
| `project.number` | Project number | `"P-12345"` |
| `project.client` | Client name | `"Example Energy B.V."` |
| `project.country` | Country | `"Netherlands"` |
| `project.author` | Engineer responsible | `"J. Jansen"` |
| `project.date` | Date of this configuration | `"2027-01-31"` |

**Plant**

| Field | Enter | Example |
|---|---|---|
| `plant.technology` | `pv`, `wind`, `storage` or `hybrid` | `"pv"` |
| `plant.plant_type` | `type_1` (synchronous) or `type_2` (converter based) | `"type_2"` |
| `plant.module_type` | NC RfG type: A, B, C or D | `"D"` |
| `plant.module_kind` | `PPM`, `OPPM`, `ESM` or `SPGM` | `"PPM"` |
| `plant.pmax_mw` | Rated active power at the CP [MW] | `120.0` |
| `plant.poc_voltage_kv` | Nominal voltage at the CP [kV] | `150.0` |
| `plant.q_factor` | Qmax as a fraction of Pmax | `0.33` |

**PowerFactory element names** (the exact `loc_name` in your model)

| Field | Element | Class |
|---|---|---|
| `elements.base_case` | Study case that every case is copied from | IntCase |
| `elements.poc_busbar` | CP busbar (the faults are applied here) | ElmTerm |
| `elements.poc_breaker` | CP breaker (P, Q and currents are measured here) | ElmCoup |
| `elements.gu_busbar1` | GU terminal of the plant, **the one furthest from the CP** | ElmTerm |
| `elements.inverter1` | Representative inverter of the plant | ElmGenstat or ElmSym |
| `elements.gu_busbar2`, `inverter2` | Second plant only; otherwise `null` | |
| `elements.external_grid` | External grid | ElmXnet |
| `elements.station_ctrl` | Station controller (Q setpoint) | ElmStactrl |
| `elements.pfc_ctrl` | Power frequency controller (P setpoint) | ElmSecctrl |
| `elements.freq_voltage_source` | AC voltage source that drives the frequency cases | ElmVac |

**Plot labels.** The names shown in the plot legends. `poc_busbar` and `poc_breaker` are set
to `"CP"`. Enter a short name for the GU terminal and the inverter, for example `"GU"` and
`"Inverter"`.

**Results folder**

| Field | Enter | Example |
|---|---|---|
| `paths.root` | Folder where all results are written. It is created if needed. | `"C:\\Projects\\Solar Park Example\\GCC Results"` |
| `paths.frt_run` | `null` = use the latest FRT run, or the name of an earlier run | `null` |
| `paths.freq_run` | The same for the frequency study | `null` |

**Run settings** (safe defaults are already filled in)

| Field | Meaning | Default |
|---|---|---|
| `simulation.setup_only` | `true` = build the cases but do not run them | `true` |
| `simulation.run_sim_only` | `true` = run the cases of the latest run again, without rebuilding | `false` |
| `simulation.sim_timeout_s` | Time limit per case [s] | `300` |
| `simulation.integration_step_s` | RMS integration step [s] | `0.001` |
| `simulation.frt_reduced_p_factor` | P factor for the FRT Qmax and Qmin cases (see below) | ENTER |
| `simulation.frt_stop_time_s` | Optional longer FRT stop time [s] | `null` |

`frt_reduced_p_factor`: in the FRT cases with full reactive power (Qmax, Qmin) the plant can run
at a reduced active power, to give priority to reactive power. Enter for example `0.93` for 93 %
of Pmax, or `1.0` for no reduction. The Q0 cases always run at 100 % Pmax. The workbook shows the
factor and the resulting MW.

**Controller settings and inverter limits** (from the controller settings and the inverter
datasheet)

| Field | Enter | Example |
|---|---|---|
| `controls.k_factor` | k-factor of the reactive current injection | `5` |
| `controls.fsm_droop_percent` | FSM droop [%] | `5` |
| `controls.fsm_deadband_mhz` | FSM deadband [mHz] | `0` |
| `controls.p_min_reg_mw` | Minimum regulating level [MW] | `0` |
| `inverter.max_current_pu` | Maximum phase current [p.u. of the element rating] | `1.08` |
| `inverter.max_iq_pu` | Maximum reactive current [p.u. of the element rating] | `1.07` |
| `inverter.ov1_pu`, `ov1_ms` | Overvoltage protection stage 1 | `1.25`, `100` |
| `inverter.uv1_pu`, `uv1_trip_ms` | Undervoltage protection stage 1 | `0.80`, `2400` |
| `inverter.uv2_pu`, `uv2_trip_ms` | Undervoltage protection stage 2 | `0.30`, `800` |

`inverter.element_rated_current_a` and `report_current_base_a` are only needed when the report
must show the GU currents on a different base from the PowerFactory element rating. Fill in both
values in A, or leave both on `null`.

**The grid code file** (`netherlands_NC-RfG-TypeD.yaml`) holds the TenneT requirements and
study settings: fault types, retained voltages, clearance times, frequency step sequences,
limits and the simulation times. **Do not edit it for a project.** Change it only when the grid
code changes, and have the change checked by a second engineer.

---

## 4. How to run a script in PowerFactory

You run each script through a Python script object (ComPython) in PowerFactory. You only need
to create each object once per project. After that, you double-click it to run.

1. Activate your project in PowerFactory.
2. Open the **Data Manager** and go to the project's **Library > Scripts** folder.
3. Create a new object of type **Python Script (ComPython)**.
4. Give it the script's name, for example `frt_1_create_and_run_cases`.
5. In the **Script** field, browse to the `.py` file in your toolbox folder.
6. Click **OK**.

[SCREENSHOT: Data Manager, Library > Scripts, with the new ComPython object]
[SCREENSHOT: ComPython dialog with the script file selected]

To run it: right-click the object and choose **Execute** (or open it and press **Execute**).
Watch the **output window**: every script prints what it does and ends with a summary.

**Good practice:** clear the output window before each run, and keep a copy of the output text
when a run gives an error. It shows exactly what went wrong.

Some scripts have a few settings at the very top of the file, for example `DRY_RUN = True`.
Open the `.py` file in a text editor to change them. You never need to change anything below
the settings block.

The compliance checks (frt_5, freq_4) and the EON evaluation scripts (eon_2, eon_4, eon_5) can
also run outside PowerFactory, from a Command Prompt. This is handy for re-checking results
without opening the model. See section 9.8.

---

## 5. Fault ride through (FRT) study

### 5.1 Overview

```
frt_1  build the cases  ->  run them  ->  (frt_2 adjust the fault impedance, optional)
       ->  frt_3 export the data  ->  frt_4 export the plots  ->  frt_5 compliance check
```

The grid code file defines **45 FRT cases**: 3 fault types (three phase, two phase to ground,
single phase to ground) x 5 retained voltages (5, 20, 40, 60 and 85 %) x 3 reactive power
points (Q0, Qmax, Qmin).

Case names in PowerFactory follow the pattern `FRT <n>PH <retained voltage> <Q>`, for example
`FRT 3PH 0.05 Q0`. In the report tables the same case is called `3P-5U-Q0`.

### 5.2 frt_1: build and run the cases

**What it does.** Copies the base case for every FRT case and adds the fault and clearance
events, the recorded variables, the plot pages (`POC` and `GU Terminal`) with fixed axes, and the
P and Q setpoints. All cases go into a new folder under Study Cases, named after the date and
time, for example `FRT_2027-01-31_09-15-00`.

**Settings.** In `project_config.yaml`, section `simulation`:

| You want to | Set |
|---|---|
| Build the cases and look at them first (recommended for the first run) | `setup_only: true` |
| Build and run all cases in one go | `setup_only: false` |
| Run the cases of the latest run again without rebuilding them (for example after frt_2) | `setup_only: false` and `run_sim_only: true` |

**Expected output.** The output window lists every case with its retained voltage, clearance
time and P and Q setpoints, then the preflight checks, and ends with a summary:

```
  GCC FRT SIMULATION SUMMARY
  Run       : FRT_2027-01-31_09-15-00
  Cases     : 45 / 45 solved
  All cases solved successfully.
```

With `setup_only: true` the summary says the cases were set up but not run, and how to run
them through **Study Cases > Task Automation**. A case that fails is listed under
`FAILED CASES` with the reason. Share that list with the inverter supplier if the model does not
converge.

**What to check in PowerFactory.** Open one case (for example `FRT 3PH 0.05 Q0`):

- the fault event starts at 10 s and clears at the time in the grid code file;
- the plot pages `POC` and `GU Terminal` exist and show the expected curves;
- after the run, the voltage at the CP during the fault is close to the retained voltage.

[SCREENSHOT: one FRT case, POC plot page after the simulation]

### 5.3 frt_2: adjust the fault impedance (optional)

**When to use it.** If the retained voltage at the CP during the fault is not on target (for
example you need 0.20 p.u. and get 0.17 p.u.), set a fault impedance per retained voltage.

**Settings at the top of the script:**

```python
FAULT_IMPEDANCE = {
    0.05: None,
    0.20: None,
    0.40: None,
    0.60: None,
    0.85: None,
}
DRY_RUN = True
RUN_TAG = None
```

**Example.** To set R = 2.10 ohm and X = 21.0 ohm for every 85 % case:

```python
    0.85: (2.10, 21.0),
```

`None` leaves that group unchanged.

1. Run once with `DRY_RUN = True`. The script only lists the current impedances and what it
   would change. **Nothing in the model is changed.**
2. Check the list. Then set `DRY_RUN = False` and run again to write the values.
3. Run frt_1 again with `run_sim_only: true` to simulate the cases with the new impedance.

`RUN_TAG = None` uses the latest FRT run. To update an earlier run, enter its folder name, for
example `RUN_TAG = "FRT_2027-01-31_09-15-00"`.

### 5.4 frt_3: export the simulation data

**What it does.** Writes one CSV file per plot page per case, plus `export_manifest.json`, a
list of what was exported. There is nothing to set in the script.

**Expected output.**

```
<paths.root>\FRT Raw Data\FRT_2027-01-31_09-15-00\
    FRT 3PH 0.05 Q0\
        POC.csv
        GU Terminal.csv
    FRT 3PH 0.05 Qmax\
    ...
    export_manifest.json
```

The output window ends with a summary: how many cases were exported, and which ones had no
results. A case without results was not simulated or failed; run it again before you continue.

### 5.5 frt_4: export the plots

**What it does.** Saves every plot page of every case as an image, and writes `captions.txt`
with a ready-to-paste caption per image.

**Settings at the top of the script:**

```python
FORMAT = "png"
```

**Expected output.**

```
<paths.root>\PowerFactory Plots\FRT\FRT_2027-01-31_09-15-00\
    FRT 3PH 0.05 Q0\
        POC.png
        GU Terminal.png
    ...
    captions.txt
```

### 5.6 frt_5: compliance check

**What it does.** Evaluates every case against the grid code: ride through (stays connected),
the k-factor of the reactive current, the response times Ti,90 and Ts, and the active power
recovery after the fault. Writes the results to an Excel workbook.

**Settings at the top of the script:**

```python
PF_PLOTS = True     # also draw a Ti,90 check plot per case
PF_TF = None        # fault start [s]; None = found from the voltages
PF_TC = None        # fault clearance [s]; None = found from the voltages
```

Leave `PF_TF` and `PF_TC` on `None`. The script finds the fault times from the CP voltages.

**Expected output.** The output window prints a summary per case:

```
SUMMARY
   3P-5U-Q0       PASS
   3P-5U-Qmax     PASS
   3P-20U-Q0      PASS
   ...
Written: frt_results.xlsx  (45 case(s) evaluated)
```

The workbook is written to `<paths.root>\FRT Results\<run>\frt_results.xlsx`, with the check
plots in a `plots` folder next to it.

**The workbook, tab by tab:**

| Tab | Contents |
|---|---|
| Summary | One row per case: overall result and the result per criterion. Start here. |
| 3P faults, 2P faults, 1P faults | The report tables (CP and GU), laid out as in the report |
| criteria | Pass or fail per criterion and the limits used |
| raw | Every value calculated per case, for checking |
| consistency | Cross-checks between the CP and GU results |
| warnings | Only when there is something to look at, such as a fault duration that differs from the grid code |
| basis | The values the check used: Pmax, CP voltage, CP and GU current bases, current limits, k-factor, P factor and P setpoints. Check this tab first on every new project. |

**How to read a FAIL.** Look at the Summary tab to see which criterion failed, then at the
`raw` tab and the case's check plot. A FAIL can be a real non-compliance or a set-up problem
(for example a wrong P setpoint). The `Flags` column says what the check noticed, for example
`fault duration 429 ms vs target 420 ms`.

---

## 6. Frequency study

### 6.1 Overview

```
freq_1 build the cases -> run them -> freq_2 export the data -> freq_3 export the plots
       -> freq_4 compliance check
```

The grid code file defines these cases:

| Case | Test |
|---|---|
| `LFSMO Step`, `LFSMO Ramp` | Limited frequency sensitive mode, overfrequency |
| `LFSMU Step`, `LFSMU Ramp` | Limited frequency sensitive mode, underfrequency |
| `FSM Step`, `FSM Ramp` | Frequency sensitive mode |
| `FSMINS Step` | FSM insensitivity |

In every case the CP is fed by the AC voltage source (`elements.freq_voltage_source`), the plant
runs at the P factor from the grid code file (70 % of Pmax) with Q = 0, and the frequency
changes are applied as events on that source.

### 6.2 freq_1: build and run the cases

**What it does.** The same as frt_1 for the frequency cases: a new folder under Study Cases
(for example `FREQ_2027-01-31_10-00-00`), one study case per test, the frequency step events,
the recorded variables and three plot pages per case (Plot 1 Main Results, Plot 2 Active power,
Plot 3 Active power zoomed).

**Settings.** The same `setup_only` and `run_sim_only` switches as for FRT (section 5.2).

**Ramp cases.** The step cases get their frequency events automatically. The **ramp cases are
created without the ramp**: you connect the frequency ramp by hand (a profile file on the voltage
source) before you run them. The output window reminds you of this for every ramp case. The
check (freq_4) evaluates the ramp cases automatically once they have been run.

**Expected output.** A summary like the FRT one:

```
  GCC FREQUENCY SIMULATION SUMMARY
  Run       : FREQ_2027-01-31_10-00-00
  Cases     : 7 / 7 solved
```

### 6.3 freq_2: export the simulation data

**What it does.** One CSV file and one `.json` file per case, plus `export_manifest.json`.
Nothing to set.

**Output:** `<paths.root>\Freq Raw Data\<run>\`

### 6.4 freq_3: export the plots

**What it does.** Saves Plot 1 to 3 of every case as images. Setting at the top of the script:
`FORMAT = "png"`.

**Output:** `<paths.root>\PowerFactory Plots\Frequency\<run>\`, files named
`<case> - Plot 1 - Main Results.png` and so on.

### 6.5 freq_4: compliance check

**What it does.** Checks the activation thresholds, the droop, the accuracy of the active power
change, the response delay Ti and the settling time Ts per frequency step, the insensitivity
test, and oscillations. Ramp cases are evaluated on the delay over the middle part of each ramp.

**Output:** `<paths.root>\Freq Results\<run>\freq_results.xlsx`

| Tab | Contents |
|---|---|
| Summary | One row per case: overall result and the result per criterion. Failed cells are red. |
| LFSM-O, LFSM-U, FSM | The report tables per mode (steps and ramps) |
| info | The settings the check used |
| flags | Anything the check noticed, per case |
| raw | Every calculated value, for checking |

---

## 7. Reactive power capability study (EON)

This load flow study is normally done first, before the dynamic studies. It has its own settings
file: `Reactive Power (EON)\eon_config.yaml`. It works the same way: fill in every field that
starts with ENTER, and the scripts stop with a list if you forget one.

### 7.1 The fields to fill in

| Field | Enter | Example |
|---|---|---|
| `project.name`, `number`, `author` | Project details | `"Solar Park Example"` |
| `plant.poc_voltage_kv` | Nominal voltage at the CP [kV] | `150.0` |
| `plant.module` | `esm`, `ppm` or `oppm` | `"ppm"` |
| `plant.module_type` | A, B, C or D | `"D"` |
| `elements.base_case` ... `pfc_ctrl` | Exact element names, as in section 3.3 | |
| `paths.root` | Results folder (can be the same as for the dynamic studies) | `"C:\\Projects\\Solar Park Example\\GCC Results"` |
| `reactive_power.inverter_u_range_pu` | Inverter terminal voltage band from the datasheet | `[0.85, 1.10]` |
| `reactive_power.inverter_imax_pu` | Inverter current limit [p.u. of rating] | `1.0` |
| `reactive_power.inverter_smax_pu` | Inverter apparent power limit [p.u. of rating] | `1.0` |

`plant.pmax_mw: null` lets eon_1 **find** the maximum capacity at the CP. Enter a value to use
and check a known Pmax instead.

For an **electricity storage module** (`module: esm`) every case is also run in charging mode.

### 7.2 The scripts

| Script | What it does | Output |
|---|---|---|
| **eon_1** reactive power cases | Checks the model first (inverters found, P follows the setpoint, voltages reachable). Finds Pmax, then runs every RfG case and checks every inverter's voltage band and current limit. Setting at the top: `SETUP_ONLY = False` (`True` = only build the cases). | `<root>\EON Reactive Power\<run>\eon_cases.csv` and `eon_manifest.json`; cases in Study Cases `EON_<date and time>` |
| **eon_2** check | Pass or fail per case | `<root>\EON Results\<run>\eon_reactive_power.xlsx` |
| **eon_3** element loading | Loading of every element per case. Run it before eon_5. | `eon_element_loading.csv` in the same folder |
| **eon_4** report figures | U-Q and P-Q overviews, inverter limits, one plot per case, `captions.txt` | `Report figures\` in the same folder |
| **eon_5** report tables | The report tables as CSV, and a draft summary text | `Report tables\` in the same folder |
| **eon_6** single line diagrams | The single line diagram with results, per case | `Single line diagrams\` in the same folder |

Run them in order: eon_1, eon_2, eon_3, eon_4, eon_5, eon_6. They use the latest EON run.
To use an earlier one, enter its folder name in `paths.eon_run` (eon_2, eon_4, eon_5) and in
`element_check.study_folder` (eon_3, eon_6).

**Check `draft_text.txt` before you use it.** It is a starting point for the report text, not
final wording.

---

## 8. Where the results go

Everything is written below the folder in `paths.root`. Each run has its own date and time in the
folder name, so earlier results are never overwritten.

```
<paths.root>\
    Run Manifests\                     record of every run built by frt_1 / freq_1
    FRT Raw Data\<FRT run>\            frt_3
    PowerFactory Plots\FRT\<FRT run>\  frt_4
    FRT Results\<FRT run>\             frt_5: frt_results.xlsx and plots\
    Freq Raw Data\<FREQ run>\          freq_2
    PowerFactory Plots\Frequency\<FREQ run>\   freq_3
    Freq Results\<FREQ run>\           freq_4: freq_results.xlsx
    EON Reactive Power\<EON run>\      eon_1
    EON Results\<EON run>\             eon_2 to eon_6
```

---

## 9. Common changes, with examples

### 9.1 Start a new project

1. Copy the whole `GCC_Toolbox` folder and rename the copy after the project.
2. Fill in `Dynamic Studies\project_config.yaml` (and `eon_config.yaml` for the EON study).
3. Create the ComPython objects in the new PowerFactory project (section 4).
4. Run frt_1 with `setup_only: true` and check one case before you run all of them.

### 9.2 Run the cases after checking them

You ran frt_1 with `setup_only: true`, looked at the cases and are happy. Now either:

- set `setup_only: false` and `run_sim_only: true`, and run frt_1 again (it runs the cases it
  already built), or
- run them from **Study Cases > Task Automation** in PowerFactory, as the output window
  describes.

**Afterwards, set `run_sim_only` back to `false`**, or the next run of frt_1 will rerun the old
cases instead of building new ones. The same applies to freq_1.

### 9.3 Re-check an earlier run

By default every export and check uses the **latest** run. To use an earlier one, enter its
folder name:

```yaml
paths:
  frt_run:  "FRT_2027-01-31_09-15-00"
  freq_run: null
```

Set it back to `null` afterwards, or the next new run will not be picked up.

### 9.4 Export the plots as PDF or SVG

At the top of frt_4 or freq_3, change:

```python
FORMAT = "pdf"
```

### 9.5 Reactive power cases at full active power

```yaml
simulation:
  frt_reduced_p_factor: 1.0
```

### 9.6 A longer FRT simulation

If the plant needs more time to settle after the fault:

```yaml
simulation:
  frt_stop_time_s: 20.0
```

It is only used when it is longer than the stop time in the grid code file.

### 9.7 Two plants on one connection point

Fill in the second plant's fields. All four must be filled in together:

```yaml
elements:
  gu_busbar2: "PV2 Inverter Terminal"
  inverter2:  "PV2 Inverter"
plot_labels:
  gu_busbar2: "GU 2"
  inverter2:  "Inverter 2"
```

frt_1 then creates the pages `GU Terminal 1` and `GU Terminal 2`, frt_3 exports
`GU Terminal 1.csv` and `GU Terminal 2.csv`, and frt_5 evaluates the GU terminal of each plant.

### 9.8 Run a check outside PowerFactory

Open a Command Prompt in the script's folder and run, for example:

```
python frt_5_compliance_check.py
python freq_4_compliance_check.py
```

Without arguments they use the latest run in `paths.root`. You can also point them at a folder
and choose the output file:

```
python frt_5_compliance_check.py "C:\...\FRT Raw Data\FRT_2027-01-31_09-15-00" --out "C:\temp\check.xlsx"
```

---

## 10. Troubleshooting

| Message or problem | Cause | What to do |
|---|---|---|
| `Project config not filled in ...` followed by a list | Fields still on ENTER, or text where a number is needed | Fill in every listed field (section 3) |
| `No module named 'yaml'` (or numpy, pandas, openpyxl, matplotlib) | Python package missing | Install it (section 2.1) |
| `Element not found: class: ..., loc_name: ...` | Name in the settings file does not match the model | Copy the exact name from PowerFactory, including spaces and capitals |
| `PF project folder ... not found. Is a project open?` | No active project | Activate the project and run again |
| `No Study Cases folder: activate the project first.` | The same | Activate the project |
| `No FRT_* run folder in Study Cases: nothing exported.` | frt_1 has not been run yet, or the run folder was renamed without the date | Run frt_1 first. A run folder may have text added after the date, but must start with `FRT_<date>` |
| A case is listed under `FAILED CASES` | Simulation did not converge or stopped early | Open the case and look at the PowerFactory messages; share the list with the inverter supplier |
| A case `without results` in the export | The case was not simulated | Run it again (section 9.2) |
| `fault duration ... vs target ...` in the Flags column | The fault lasted longer or shorter than the grid code requires | Check the case's fault events |
| `pre-fault operating point ... vs setpoint ...` in the Flags column | The plant did not reach its P or Q setpoint before the fault | Check the controller settings in the base case |
| `Could not write the output: is frt_results.xlsx open?` | The workbook is open in Excel | Close it and run again |
| Settings file error that mentions a line number | Indentation or quotes broken | Check the line it names: spaces, not tabs; quotes around text; `\\` in folders |

If the problem is not in this table, keep the full text of the output window and contact the
toolbox owner.

---

## 11. What the toolbox does not do

- **Frequency ramps** are not connected automatically. The ramp cases are created and evaluated,
  but you connect the ramp profile by hand (section 6.2).
- **Additional FRT tests** (long voltage dip, slow voltage ramp) are not part of the automatic
  case set.
- **LFSM-U for storage** (charging mode) is not included in the frequency study. For an ESM the
  frequency study is incomplete without it.
- **Hand-built FRT studies** (cases not created by frt_1) are not covered by this toolbox.
- The toolbox does not write the report. It gives you the tables, figures and captions to put in
  it, and the workbook to support the conclusions.

Results always need an engineer's review. The pass or fail in the workbooks follows the grid code
criteria in the settings files; a borderline result or a flag needs your judgement.

---

## 12. Quick reference card

**Every new project**

1. Copy the toolbox folder.
2. Fill in `project_config.yaml` (and `eon_config.yaml`).
3. Create the ComPython objects in PowerFactory.

**FRT**

| Step | Run | Result |
|---|---|---|
| 1 | frt_1 (`setup_only: true`) | Cases built; check one |
| 2 | frt_1 (`setup_only: false`, `run_sim_only: true`) | Cases simulated |
| 3 | frt_2 (optional, `DRY_RUN = True` first) | Fault impedances set; then repeat step 2 |
| 4 | frt_3 | CSV files |
| 5 | frt_4 | Plot images and captions |
| 6 | frt_5 | `frt_results.xlsx` |

**Frequency**

| Step | Run | Result |
|---|---|---|
| 1 | freq_1 (`setup_only: true`) | Cases built; connect the ramps by hand |
| 2 | freq_1 (`setup_only: false`, `run_sim_only: true`) | Cases simulated |
| 3 | freq_2 | CSV files |
| 4 | freq_3 | Plot images |
| 5 | freq_4 | `freq_results.xlsx` |

**EON:** eon_1, eon_2, eon_3, eon_4, eon_5, eon_6, in that order.

**Remember**

- Only edit the settings files and the settings at the top of a script.
- Numbers without quotes, names with quotes, spaces not tabs, `\\` in Windows folders.
- Any script that changes the model can be tried with `DRY_RUN = True` or `setup_only: true`
  first.
- Every run gets its own date-stamped folder; nothing is overwritten.
