# ER drafting mode

One criterion at a time. The report is reflective, not a project story (R-03 section 4.1.5).

## Weekly rhythm

- **Weekday evenings, about an hour:** collect and check evidence for this week's outcome.
- **Weekend, about four hours:** draft, score and lock.

Suggested order: start where the evidence is PROVEN, and leave outcomes that wait on other people until their proof arrives. The tracker shows both.

## Loop

1. State the verbatim indicator from `criteria.md` and the planned evidence IDs from the tracker.
2. Show the status of each ID. If the main one is OPEN or BLOCKED, stop and propose another, or say what is needed.
3. **Ask for his account** of this example in his own words, unless he has already given it. Do not draft a section without it.
4. Draft 150 to 200 words, with evidence IDs in the text.
5. Give the output in this order:
   - `[REFINED ECSA TEXT]` the paragraph
   - `[ECSA OUTCOME FOCUS]` one line on which indicator it meets and why
   - the rubric table and score
   - questions that block a lock, if any
6. Save the text to a file and run the checker:
   `python3 scripts/check_draft.py draft.md --index references/evidence-index.md --banned references/banned-claims.txt`
   Correct every FAIL. Update the index copy first if the project logs have changed.
7. When he approves and the lock conditions are met, update `claude/ER_Draft.md` and `claude/ER_Tracker.md`.

## Draft file format

```
## 1.3
I calculated the propagation speed implied by the client's line data ... [REST-R2]
```

## Good and bad

**Weak:** "Studies were done to confirm the inverter model was compliant."

**Good:** "I tested the model at 80% retained voltage, because at deeper faults the current limit would have hidden the error. I calculated a K-factor of 4.13 against a set value of 5 [NNWZ-E5]. I traced this to a fixed 1.0 pu voltage reference, where the model should have used the pre-fault voltage [NNWZ-E5]."

The second version names the act, the reason, the result and the cause.

## Budget

Total about 6,000 words over 30 criteria. Spend more on Outcomes 1, 2, 9 and 10, and less on 5 and 11. Do not use one example for more than four criteria, because assessors look for range.

## Header

The header block is locked: Shivek Reddy, date range starting August 2024 with Pongola, budgets field deferred.
