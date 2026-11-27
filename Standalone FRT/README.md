# Standalone FRT: export and check

Two single-file scripts for FRT studies outside the script suite, for example
studies set up and simulated by hand. They need no `gcc_common.py`, no project
config and no PyYAML.

| Script | Runs in | Does |
|---|---|---|
| `frt_standalone_export.py` | PowerFactory (ComPython) | Exports the results of every FRT study case to CSV, with the same files and layout as the suite's `frt_3_export_raw_data.py`. |
| `frt_recovery_times.py` | PowerFactory (ComPython) | Prints the rise and settling time of the GU active power and active current after fault clearance, one line per case, read straight from the result files. Use it to compare against PSS/E and PSCAD. |
| `frt_standalone_check.py` | PowerFactory (ComPython) or the command line | The suite's `frt_5_compliance_check.py` in one file. It does the same evaluation and writes the same workbook (Summary first, then the chapter 5.4 report tables) and the same plots. |

## 1. Export

Set these at the top of `frt_standalone_export.py`:

- `OUTPUT_DIR` and `CASE_FOLDER`. `CASE_FOLDER` is the folder under Study Cases holding the FRT cases; all its subfolders are searched.
- `POC_BUSBAR`, `POC_BRANCH`, and per plant `(GU busbar, inverter)` in `PLANTS`, with names in `PLANT_NAMES`.

Case folders are named `FRT <n>PH <Uret> <Q>`, read from the study case name and the names of
its folders:
- `FRT 2PH 0.05pu_420ms Q0` becomes `FRT 2PH 0.05 Q0`;
- `1P-60U-Qmax` becomes `FRT 1PH 0.6 Qmax`;
- a case `Uret 20%` in folder `2PH\Q_0` becomes `FRT 2PH 0.2 Q0`.

Names it cannot read are listed and skipped; map them in `CASE_NAMES`.

The case must have recorded these variables in its result file:
- busbars: `m:u:A`, `m:u:B`, `m:u:C`, `m:u1`, `m:u2`;
- POC branch and inverter: `m:Psum`, `m:Qsum`, `m:i1P`, `m:i1Q`, `m:i2Q` on bus1. If the POC branch has them on bus2 only, they are taken with the sign flipped.

Variables that are missing are left blank and listed.

## 2. Check

Set these at the top of `frt_standalone_check.py`:

- `INPUT_DIR`: the export folder, e.g. `<OUTPUT_DIR>\FRT`. `OUTPUT_FILE`: None writes `frt_results.xlsx` in `INPUT_DIR`.
- **The project values in `CONFIG` for the plant being checked:**
  - `pmax_MW`;
  - POC and GU current bases (`i_base_A`, `i_scale`, `i_report_base_A`, current limits);
  - `setpoints` (P, Qmax, Qmin);
  - `fault_duration_ms` per retained voltage;
  - `k_set`;
  - inverter protection settings.

  The defaults are the NNWZ Novar values.

Command line: `python frt_standalone_check.py "<export folder>" --out results.xlsx --plots`.

## 3. Recovery times (`frt_recovery_times.py`)

Set these at the top: `CASE_FOLDER` and the `SIGNALS` (element name and variable, e.g. the
inverter's `m:Psum:bus1` and `m:i1P:bus1`). Add the POC breaker if you want it too. The fault and
clearance times are read from each case's short-circuit events. The results appear in the output
window only:

```
  3P-5U-Q0     t_c  10.420 s  GU P   : rise 90 % 225 ms | settling 237 ms | 10-90 % 200 ms (6.52 MW/s) | 0.698 -> 2.328 MW (100.0 % of pre-fault)
                              GU Ip1 : rise 90 % 225 ms | settling 237 ms | ...
```

All times are measured from the clearance t_c:

| Value | Definition |
|---|---|
| rise | Time until the signal reaches 90 % of its change and holds there for 20 ms, so a spike at the clearance is not counted. |
| settling | Time until the signal stays within ±5 % of the change around its final value. The final value is the mean over the last 1 s of the run. |
| 10-90 % | Duration of the ramp, with the average ramp rate. |

All of these limits can be changed in the settings.
