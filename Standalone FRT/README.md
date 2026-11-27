# Standalone FRT: export and check

Two single-file scripts for FRT studies outside the script suite, for example
studies set up and simulated by hand. They need no `gcc_common.py`, no project
config and no PyYAML.

| Script | Runs in | Does |
|---|---|---|
| `frt_standalone_export.py` | PowerFactory (ComPython) | Exports the results of every FRT study case to CSV, with the same files and layout as the suite's `frt_3_export_raw_data.py`. |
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
