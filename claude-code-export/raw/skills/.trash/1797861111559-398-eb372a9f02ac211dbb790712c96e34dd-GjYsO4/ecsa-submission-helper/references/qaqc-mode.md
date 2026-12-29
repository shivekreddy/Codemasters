# QA/QC Mode — Pre-Submission Audit

Use on any complete or partial ER/TER before it is considered final. Output: a severity-ranked findings table with locations, then a one-line submission-readiness verdict. Run every check; do not sample.

## Checks, in severity order

### 1. VERBATIM CHECK (critical)
Every outcome and indicator definition quoted in the document matches `references/criteria.md` (R-02-STA-PE Rev 3) word-for-word. Flag any paraphrase, truncation, or re-numbering that conflicts with the form's own numbering.

### 2. CHRONOLOGY & ATTRIBUTION (critical)
Every project claim consistent with the evidence register dates and constraints. Specifically: no ELIA evidence stating or implying involvement before **August 2025**; Haarlemmermeer framed as reviewer, never designer; all dates consistent across ER, TERs, TES, and header block. Flag any evidence not traceable to a register entry.

### 3. UNVERIFIED CLAIMS (critical)
Any remaining `[VERIFY]` / `[GAP]` placeholders; any number, standard clause, or result with no register source. A submission with placeholders is not submittable.

### 4. WORD BUDGETS (major)
Per the ruling in SKILL.md: ER report body ~6,000 words (R-03 §4.1.5, Pr Eng); per-criterion ~150–200 words across 30 indicators; TERs ≤ 2,000 words total; diagrams/tables/pictures ≤ 4 A4 pages. Produce a count table. Flag any lingering use of the 2,800/28-criteria Technologist figure.

### 5. VOICE AUDIT (major)
Passive constructions and collective subjects ("we", "the team", "it was decided") per section; sections whose first-person density falls below the document norm; Level B/C verbs ("assisted", "supported", "was involved in") appearing in sections claiming Level E performance. Apply `references/pr-eng-voice.md` patterns.

### 6. CITATION AUDIT (major)
Every standard cited (BESF Grid Code v5.3, NRS 048-2/4, NC RfG Art. 14/20, Netcode Elektriciteit Art. 3.17/3.19, EU Reg 2017/2196, IEC references) named with consistent version/article numbers throughout — flag internal inconsistencies, not external correctness (which the applicant verifies).

### 7. INDICATOR COVERAGE (major)
Each criterion section actually answers its indicator: 10.3 shows a recorded decision with reasons; 9.1 shows options developed; 6.1 identifies interested and affected parties; etc. A well-written section that answers the wrong indicator is a finding.

### 8. CROSS-REFERENCING & STRUCTURE (minor)
Claims link to concrete examples (project ID, deliverable, date) per the form's cross-referencing requirement; TERs point to ER outcomes; heading/closure template present; logical development across the document (the ER doubles as Outcome 5 evidence).

## Output format

| # | Severity | Location | Finding | Fix |
|---|---|---|---|---|

Then: **Verdict:** SUBMITTABLE / SUBMITTABLE AFTER MINOR FIXES / NOT SUBMITTABLE — with the single highest-risk item named.
