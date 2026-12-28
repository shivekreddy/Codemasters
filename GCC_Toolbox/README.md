# GCC Toolbox

PowerFactory 2025 (SP6) scripts for grid code compliance studies of Type D power park modules
and storage modules in the Netherlands: fault ride through, frequency response and reactive
power capability.

**Start with [USER_MANUAL.md](USER_MANUAL.md).**

For a new project you edit two files only:

- `Dynamic Studies\project_config.yaml` (FRT and frequency studies)
- `Reactive Power (EON)\eon_config.yaml` (reactive power capability)

Every field to fill in starts with `ENTER`. The scripts check both files when they start and stop,
without touching the model, until every field is filled in.
