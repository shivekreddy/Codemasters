# Magnum black-start study: naming convention (DRAFT v0.1)

Status: proposal for review. The engine creates every object and file listed here
automatically. The only names an engineer types are in the study config: the real
PowerFactory `loc_name` of each breaker, line, transformer and busbar, and the short code
each one gets in the study.

## 1. Rules for every generated name

1. **Characters:** `A-Z 0-9 _ -` only. No spaces, `/` or `.`. That way the same token
   works as a PowerFactory `loc_name` and as a Windows file name, with no extra cleaning.
2. **`_` separates fields and `-` joins words inside a field.** Any name can then be
   split back into its fields reliably.
3. **Numbers are zero-padded,** so names sort correctly in the PowerFactory tree and in
   Windows Explorer (`T02` before `T10`; `S02` before `S10`).
4. **Globally unique.** Every name repeats the study, source unit and sequence fields.
   Two source units can never produce identical names (the Central NL FL4/FL5 problem).
5. **PowerFactory names stay ≤ 40 characters.** The engine checks this in pre-flight and
   stops before creating anything if a name would be too long.
6. **No "POW" or "point-on-wave".** The term is "closing instant", tag `T`.

## 2. Fields

| Field | Format | Example | Meaning |
|---|---|---|---|
| Study | `MAG` | `MAG` | Fixed study code |
| Source | 2–4 chars, from config | `G1`, `G2` | Black-start source unit |
| Sequence | `A`, `B`, `C` ... | `A` | Energisation order. Phase-2 reorderings get a new letter, so they never overwrite earlier results |
| Step | `S01`..`S99` | `S03` | Position in the sequence (cumulative network state) |
| Kind | `TRF` / `OHL` / `CAB` | `TRF` | What is energised |
| Target | short code from config, ≤ 10 chars | `EEM-TR401` | Energised element |
| Closing instant | `T00`..`T20` (ms) | `T07` | Breaker closing instant in the sweep |
| Variant | `dt<step>` + `F<flux>` | `dt050u-F70` | Timestep and residual-flux tag (`dt010u`, `dt050u`, `dt100u`, `dt1m`; `F70`, `F00`) |

Composite tags reused below:

- `CASE` = `MAG_<Src>_<Seq>_S<nn>_<Kind>_<Target>`, e.g. `MAG_G1_A_S03_TRF_EEM-TR401`
- `RUN` = `<CASE>_T<tt>`, e.g. `MAG_G1_A_S03_TRF_EEM-TR401_T07`

## 3. PowerFactory objects (created by the engine)

| Object | Name | Example |
|---|---|---|
| Study case folder | `MAG_<Src>_<Seq>` | `MAG_G1_A` |
| Study case (IntCase) | `CASE` | `MAG_G1_A_S03_TRF_EEM-TR401` |
| Operational scenario (IntScenario) | `CASE` | same as the study case |
| Switch event (EvtSwitch) | `RUN` | `MAG_G1_A_S03_TRF_EEM-TR401_T07` |
| Result file (ElmRes) | `RUN` | same as the event. Pairing is a straight name match |

The ElmRes name carries no variant tag. A rerun at a different timestep therefore
overwrites the result inside PowerFactory, but on disk every run lands in a new folder
(section 4), so nothing exported is ever lost. See open question Q6.

## 4. Files on disk

```
<output_root>/MAG/
└── MAG_G1_A/                                        # source + sequence
    ├── MAG_G1_A_results_long.csv                    # every peak of every run (long format)
    ├── MAG_G1_A_summary.csv                         # worst case per step, margin to limit
    ├── MAG_G1_A_sequence_summary.png
    └── S03_TRF_EEM-TR401/                           # one folder per step
        └── 20261211-1430_dt050u-F70/                # one folder per run batch, never overwritten
            ├── MAG_G1_A_S03_TRF_EEM-TR401_peaks.csv        # wide, one row per closing instant
            ├── MAG_G1_A_S03_TRF_EEM-TR401_run.json         # metadata: settings, model, engine version, timestamps
            ├── MAG_G1_A_S03_TRF_EEM-TR401_closing_sweep.png
            ├── MAG_G1_A_S03_TRF_EEM-TR401_T07_waveform.png # worst closing instant
            ├── MAG_G1_A_S03_TRF_EEM-TR401_T07.parquet      # optional full waveform
            └── MAG_G1_A_S03_TRF_EEM-TR401_peaks_BACKUP_<hhmmss>.csv   # only if the CSV was locked
```

- Run batch folder: `<yyyymmdd-HHMM>_<Variant>`. It is never overwritten and is
  what makes stale or mixed-timestep results traceable.
- The study-level files (`results_long`, `summary`) are rebuilt from every `run.json`
  found. By default the summary uses the latest batch per step; the variant shows in
  a column.

## 5. Column names (CSV)

- `closing_ms`, `time_of_peak_s`, `pu_base_kV`
- Peak columns: `<side>_<quantity>_<phase>_pk`
  - side: `HV`, `MV`, `LV`, `SEND`, `RECV`
  - quantity: `Vpg` (phase-to-ground), `Vll` (line-to-line), `I` (current)
  - phase: `A`, `B`, `C`, `max`
  - e.g. `HV_Vpg_A_pk`, `HV_Vll_max_pk`, `MV_I_C_pk`
- Phase-to-ground and line-to-line are always separate columns. There is no unlabelled
  "max voltage" column.

## 6. Element short codes (engineer-defined in config)

Suggested pattern: `<substation 3 letters>-<element>`, e.g. `EEM-TR401`, `EEM-ZL1`
(OHL), `EEM-CB4A` (breaker). The config maps each short code to the exact PowerFactory
`loc_name` and, where names repeat, to its parent (grid or substation), so lookups never
rely on `loc_name` alone.
