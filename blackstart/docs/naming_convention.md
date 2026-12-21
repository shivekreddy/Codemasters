# Magnum black-start study: naming convention (DRAFT v0.2)

Status: proposal for review. The engine creates every object and file listed here
automatically. The only names an engineer types are in the study config: the real
PowerFactory `loc_name` of each breaker, line, transformer and busbar, and the short code
each one gets in the study.

## 1. Rules for every generated name

1. **Characters:** `A-Z 0-9 _ -` only. No spaces, `/` or `.`. The same token works as a
   PowerFactory `loc_name` and as a Windows file name.
2. **`_` separates fields and `-` joins words inside a field.** Any name can be split back
   into its fields reliably.
3. **Numbers are zero-padded,** so names sort correctly in PowerFactory and in Explorer.
4. **Globally unique.** Every name repeats the study, source unit and sequence fields.
5. **PowerFactory names stay ≤ 40 characters.** The engine checks this in pre-flight and
   stops before creating anything if a name would be too long.
6. **Nothing is ever overwritten,** in PowerFactory or on disk (section 4).
7. **No "POW" or "point-on-wave".** The term is "closing instant", tag `T`.

## 2. Fields

| Field | Format | Example | Meaning |
|---|---|---|---|
| Study | `MAG` | `MAG` | Fixed study code |
| Source | 2–4 chars, from config | `G1` | Black-start source unit |
| Sequence | `A`, `B`, `C` ... | `A` | Energisation order. A different order gets a new letter |
| Step | `S01`..`S99` | `S03` | Position in the sequence. One step = one switching operation |
| Kind | `TRF`, `OHL` | `OHL` | Transformer HV breaker close; line energisation by the sending-end breaker |
| Target | element name with spaces as `-` | `VVL-TR421` | Energised element |
| Closing instant | `T00`..`T20` (ms) | `T07` | Breaker closing instant in the sweep |
| Revision | `r01`..`r99` | `r02` | Run batch number for this step (section 4) |
| Variant | `dt<step>-F<flux>` | `dt050u-F70` | Timestep and residual flux (`dt010u`, `dt050u`, `dt1m`; `F70`, `F00`) |

Composite tags:

- `CASE` = `MAG_<Src>_<Seq>_S<nn>_<Kind>_<Target>`, e.g. `MAG_G1_A_S03_TRF_EEM-TR401`
- `EVT` = `<CASE>_T<tt>`, e.g. `MAG_G1_A_S03_TRF_EEM-TR401_T07`
- `RES` = `<EVT>_r<nn>`, e.g. `MAG_G1_A_S03_TRF_EEM-TR401_T07_r02`

Worst-case length: 4-character source, `OHL`, 10-character target, `T` and `r` tags
give 39 characters, inside the 40-character limit.

## 3. PowerFactory objects (created by the engine)

| Object | Name | Example |
|---|---|---|
| Study case folder | `MAG_<Src>_<Seq>` | `MAG_G1_A` |
| Study case | set by you (`study_case` in the YAML) | `Transformer energisation case` |
| Operational scenario | `CASE` | same as the study case |
| Switch event (EvtSwitch) | `EVT` | `MAG_G1_A_S03_TRF_EEM-TR401_T07` |
| Result file (ElmRes) | `RES` | `MAG_G1_A_S03_TRF_EEM-TR401_T07_r02` |

The engine creates the events once per case and reuses them, because they never change.
Each new batch of runs creates **new** ElmRes objects with the next revision.

## 4. Never overwrite: revisions

- **Each batch gets a revision.** Every time a step is run (the full sweep or a subset),
  the engine takes the next free revision for that step: the highest existing `r<nn>`
  in PowerFactory or on disk, plus 1.
- **The revision makes names unique,** never the clock. Two batches started in the same
  minute or second still get different names.
- **The timestamp and variant go in the disk folder name,** for readability only:
  `r<nn>_<yyyymmdd-HHMMSS>_<Variant>`.
- **All files are opened in exclusive-create mode.** If a file with that name already
  exists, the engine stops rather than overwrite it, so this is enforced rather than
  just assumed.
- **Study-level files** (long table, summary, plots) are regenerated with a timestamp in
  the name and never replaced.

## 5. Files on disk

```
<output_root>/MAG/
└── MAG_G1_A/                                              # source + sequence
    ├── MAG_G1_A_results-long_20261211-153012.csv          # every peak of every run
    ├── MAG_G1_A_summary_20261211-153012.csv               # worst case per step, margin
    ├── MAG_G1_A_sequence-summary_20261211-153012.png
    └── S03_TRF_EEM-TR401/                                 # one folder per step
        └── r02_20261211-143005_dt050u-F70/                # one folder per revision
            ├── MAG_G1_A_S03_TRF_EEM-TR401_r02_peaks.csv           # one row per closing instant
            ├── MAG_G1_A_S03_TRF_EEM-TR401_r02_run.json            # settings, model, engine version, times
            ├── MAG_G1_A_S03_TRF_EEM-TR401_r02_closing-sweep.png
            ├── MAG_G1_A_S03_TRF_EEM-TR401_T07_r02_waveform.png    # worst closing instant
            └── MAG_G1_A_S03_TRF_EEM-TR401_r02_peaks_BACKUP.csv    # only if the CSV was locked
```

## 6. Column names (CSV)

- `closing_ms`, `time_of_peak_s`, `pu_base_kV`, `limit_pu`, `margin_pct`
- Peak columns: `<side>_<quantity>_<phase>_pk`
  - side: `HV`, `MV` (transformers); `BUS_A` (sending busbar), `LINE_B` (receiving-end line node) (lines)
  - quantity: `Vpg` (phase-to-ground), `Vll` (line-to-line), `I` (current)
  - phase: `A`, `B`, `C`, `max`
  - e.g. `HV_Vpg_A_pk`, `MV_Vll_max_pk`, `HV_I_C_pk`
- Phase-to-ground and line-to-line are always separate columns. There is no unlabelled
  "max voltage" column.

## 7. Element codes

The code is made from the PowerFactory name in the YAML: anything other than letters,
digits, `_` and `-` becomes `-` (`VVL-EOS380 P` -> `VVL-EOS380-P`, `VVL TR421` ->
`VVL-TR421`). Names that exist more than once are resolved by connection to the line or
transformer, so the YAML only holds names.
