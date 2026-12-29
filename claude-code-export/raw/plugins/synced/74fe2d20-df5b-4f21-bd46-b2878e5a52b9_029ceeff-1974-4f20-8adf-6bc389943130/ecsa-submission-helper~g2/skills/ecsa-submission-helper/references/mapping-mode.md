# Mapping Mode

> Start from the evidence plan in `claude/ER_Tracker.md`. Count an outcome as covered only by IDs that are PROVEN or CONFIRMED. Show STATED items separately as "waiting for proof".

Use when the candidate wants a coverage view across the 11 Outcomes for a complete document (TER, Engineering Report, or full submission package). This is the "where am I strong, where am I exposed" view a candidate needs before submission.

## Workflow

1. **Confirm the scope.** Is the user mapping a single Engineering Report or the full submission (CV + TER + all Engineering Reports)? The output structure is the same, but the coverage expectations differ.
2. **Read the entire document(s) first.** Mapping is meaningless without full context.
3. **For each outcome, locate the evidence.** Cite specific section references — not just "addressed throughout."
4. **Score the strength of evidence** using the four-level scale below.
5. **Produce the coverage matrix.**

## Scoring scale

- **Strong** — Multiple specific evidence points; a reviewer would recognise this outcome as clearly met. The candidate could defend it under questioning.
- **Adequate** — Evidence is present and would likely be judged sufficient, but is concentrated in one passage or lacks depth. Vulnerable to a tough reviewer.
- **Weak** — Evidence is gestured at but not demonstrated. The outcome name appears or the activity is described, but the engineering substance is missing.
- **Absent** — No evidence in the submitted material.

## Output template

```markdown
## Coverage matrix

| Outcome | Status | Primary evidence location | Notes |
|---|---|---|---|
| 1. Define, investigate, analyse complex problems | Strong / Adequate / Weak / Absent | [Section X.Y, paragraph Z] | [1-line note] |
| 2. Design or develop solutions | ... | ... | ... |
| 3. Comprehend & apply advanced/local knowledge | ... | ... | ... |
| 4. Manage engineering activities | ... | ... | ... |
| 5. Communicate & collaborate inclusively | ... | ... | ... |
| 6. Economic/social/cultural/environmental | ... | ... | ... |
| 7. Legal, regulatory, cultural, H&S | ... | ... | ... |
| 8. Ethical conduct | ... | ... | ... |
| 9. Sound judgement | ... | ... | ... |
| 10. Decision responsibility | ... | ... | ... |
| 11. IPD — maintain & extend competence | ... | ... | ... |

## Strengths

- [Outcomes scored Strong, with one sentence on why they're strong]

## Exposure — submission risks

- [Outcomes scored Weak or Absent. For each: what's missing, and how high the risk is.]
- Rank by risk: which gap is most likely to fail the candidate at panel?

## Concentration risk

[If evidence is concentrated in a small number of passages — e.g., Outcome 10 only appears in one paragraph — flag this. Reviewers look for evidence across the submission, not just one example.]

## Recommended next actions

A short prioritised list:

1. [Highest-risk gap → recommended mode: e.g., "Run Interview mode on Outcome 8 to surface an ethics-under-pressure example."]
2. ...
```

## Notes on scoring

- **Outcomes 1, 2, 3** are the knowledge-based problem-solving cluster — strong design narratives tend to evidence all three. Be careful: Outcome 1 = analysis (define + investigate + analyse), Outcome 2 = synthesis (design or develop), Outcome 3 = applied engineering/contextual knowledge. They're often confused.
- **Outcome 3 is the most commonly under-evidenced** — applicants treat it as "design" (which is Outcome 2) and end up with nothing for Outcome 3. Look for first-principles knowledge, specialist practice-area knowledge, and jurisdictional knowledge being *applied* (not just listed).
- **Outcome 4** is the most over-claimed. "I managed the project" is not evidence of *engineering* management. Look for technical interface ownership, technical risk decisions, peer review of others' work.
- **Outcomes 6 and 8** are the most often Absent. Many strong technical reports never address either.
- **Outcome 11** is often scored Strong on the basis of a CPD list, but a reviewer wants to see CPD *tied to work*. Distinguish "attended a course" from "applied learning to a project decision."
- **Outcome 10 deserves a strict bar.** A candidate using "I decided" once doesn't evidence Outcome 10 if the rest of the document is "the team decided." Look for *consistent* first-person decision language.

## If mapping a full submission (not just one report)

The candidate is not required to evidence every outcome in every Engineering Report. ECSA expects coverage across the *portfolio*. So:

- Map each Engineering Report individually
- Then produce a portfolio-level matrix showing which outcomes each report contributes to
- Flag any outcome that no report covers strongly — those are the submission's true exposure

A portfolio matrix:

```markdown
| Outcome | Report 1 | Report 2 | Report 3 | Best evidence |
|---|---|---|---|---|
| 1 | Strong | Adequate | Absent | Report 1 |
| ... | ... | ... | ... | ... |
```

The "Best evidence" column tells the candidate which report to point a reviewer at if asked about each outcome.
