# QA mode

Use before a section, a TER or the full report is treated as final. Run every check.

1. **Run the script** on the whole draft with the tracker:
   `python3 scripts/check_draft.py ER_Draft.md --index references/evidence-index.md --banned references/banned-claims.txt --tracker ER_Tracker.md`
   It checks word counts, em dashes, team wording, placeholders, evidence status, banned claims, junior-role evidence and changes to locked text.
2. **Verbatim check:** quoted indicator wording matches `criteria.md`.
3. **Overclaim check (critical):** open the log entry for each ID and compare it with the sentence. The text may not claim more than the log. This is the check a script cannot do.
4. **Dates and roles:** the same in the ER, TERs, TES and referee briefings.
5. **Range:** no example carries more than four criteria. Both South African and Dutch work appear.
6. **Rubric:** any criterion not yet locked is scored. Locked criteria are not re-scored.
7. **Confidentiality:** permission to use DNV, Zutari and client material is on record. No prices, rates, margins or internal disputes.
8. **Consistency of numbers:** the same quantity has the same value everywhere.

## Output

| # | Severity (critical, major, minor) | Location | Finding | Fix |
|---|---|---|---|---|

Then one line: READY, READY AFTER MINOR FIXES or NOT READY, with the one finding that decides it. Any critical finding means NOT READY.
