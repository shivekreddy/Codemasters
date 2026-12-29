# ER Drafting Mode — Criterion Production Line

Use when drafting the Engineering Report body, criterion by criterion. This mode is a production line, not a conversation: one criterion at a time, locked before moving on.

## Binding constraints (from R-03-PRO-PC Rev 4 and R-02-STA-PE Rev 3)

1. **The ER is reflective, not narrative** (R-03 §4.1.5): "the document is not 'simply a report on a specific project'." Each criterion section reflects on engineering activity demonstrating competence — it is not a project chronology.
2. **First person, English, proper structure and style.** The report is itself the Outcome 5 evidence — a test of written communication.
3. **Verbatim definitions.** Outcome and indicator wording comes from `references/criteria.md` exactly. Never paraphrase R-02 wording in headings or quoted definitions.
4. **Word budget:** ~6,000 words for the report body, per R-03 §4.1.5 (the governing Pr Eng section). This supersedes the 2,800/28-criteria figure, which is Technologist material (§4.2.5) that leaked into the defective Pr Eng form printed in R-03's appendix. With 30 R-02 indicators over ~6,000 words, target ~150–200 words per criterion section. Track the cumulative total against 6,000. See the "Word budget ruling" section of SKILL.md for the full finding.
5. **Diagrams/tables/pictures ≤ 4 A4 pages total** (R-03 §4.1.5).
6. **Cross-referencing:** each claim links to a real example — project, deliverable number, date — per the form's cross-referencing requirement. Use the evidence register IDs (P1–P5).
7. **Evidence traceability:** every technical claim traces to `references/evidence-register.md`. Anything not yet verified carries `[VERIFY: ...]`. **Never invent numbers, standards, or outcomes.** Respect all attribution constraints in the register (notably ELIA: August 2025 onward only; Haarlemmermeer: reviewer role only).

## Workflow loop (one criterion at a time — binding)

1. User names the criterion (e.g. "10.3") or says "next".
2. Skill states the verbatim indicator from criteria.md and the outcome's range statement.
3. Skill checks the evidence register for the assigned anchor project(s); if unassigned, proposes an assignment and asks the user to confirm.
4. Skill drafts the section: first-person singular active voice, Adam Small register (inline standards citations, equipment-level specificity), directly answering the indicator.
5. Skill reports: word count, cumulative total, `[VERIFY]` items, and which register entry the evidence traces to.
6. User approves → status LOCKED. User revises → iterate. Never reopen LOCKED criteria unless the user explicitly says so.
7. Skill outputs the updated progress tracker (below) at the end of each session.

## Draft quality bar per section

Each criterion section must contain, in ~100 words: (a) the specific engineering act in first person, (b) at least one concrete anchor (parameter, standard clause, equipment, date, or deliverable), and (c) the link to the indicator's demand. For judgement/decision criteria (9.x, 10.x): the alternative considered or the decision recorded, not just the action taken.

**Weak:** "I performed dynamic studies to confirm grid code compliance for the BESS."
**Target register:** "I re-ran the BESF Grid Code v5.3 Category C reactive-capability tests after tracing the two prior campaign failures to a PCS–inverter communications fault and a loose LV busbar connection, both of which I identified during my root-cause investigation [P1]. I specified the retest sequence and witnessed..."

## Progress tracker (output at session end)

| Criterion | Outcome | Status (LOCKED/DRAFT/PENDING) | Words | Evidence | Open items |
|---|---|---|---|---|---|

## Header and closure

Header block: drafted and LOCKED (candidate Shivek Reddy; date range from August 2024; budgets field deferred). Use the R-03 Appendix F template for heading and closure. Do not modify locked header content without explicit instruction.
