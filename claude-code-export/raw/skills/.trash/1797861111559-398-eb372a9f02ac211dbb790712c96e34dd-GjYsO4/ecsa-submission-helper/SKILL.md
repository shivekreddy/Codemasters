---
name: ecsa-submission-helper
description: Helps Pr Eng candidates prepare ECSA (Engineering Council of South Africa) registration submissions — Training and Experience Reports (TERs), Engineering Reports, and Outcome statements — against the 11 Outcomes in R-02-STA-PE / R-08-CS-GUIDE. Use this skill whenever the user shares engineering report text (pasted or as a .docx/.pdf) and asks for ECSA review, Pr Eng voice rewriting, outcome mapping/coverage analysis, or interview-style elicitation to surface engineering evidence. Also use when the user mentions ECSA, R-02-STA-PE, R-08-CS-GUIDE, Pr Eng / Professional Engineer registration, the 11 Outcomes, Groups A-E, TER, Commitment and Undertaking, or asks "would this pass an ECSA review panel" — even if they don't name a specific mode. The skill is calibrated for senior engineering disciplines (power systems, civil, mechanical, etc.) and assumes the candidate is targeting independent professional practice.
---

# ECSA Submission Helper

Help the candidate produce ECSA submission material that would survive a real Professional Reviewer panel. The bar is "independent professional practice" — not "competent technician." Default to that bar in every mode.

## When to use this skill

Trigger whenever the user is working on ECSA registration material:

- They paste report text or upload a .docx/.pdf of a TER, Engineering Report, or Outcome statement and ask for feedback, rewriting, or mapping
- They mention ECSA, R-02-STA-PE, R-08-CS-GUIDE, Pr Eng, "the 11 Outcomes," TER, "Group A/B/C/D/E," Commitment and Undertaking
- They ask whether something "would pass ECSA" or "reads like a Pr Eng"
- They want to extract more engineering evidence out of a project they worked on

If the user has uploaded a file, read it first using the appropriate tool for the file type before responding.

## The modes

Pick the mode that matches the user's request. If ambiguous, ask briefly — but lean toward inferring from cues:

| Mode | Trigger cues | Reference file |
|---|---|---|
| **ER Drafting** | "draft criterion", "next criterion", "ER body", "criterion 10.3" | `references/er-drafting-mode.md` |
| **Review** | "review", "critique", "would this pass", "feedback on" | `references/review-mode.md` |
| **Draft / rewrite** | "rewrite", "make this Pr Eng", "fix the voice" | `references/draft-mode.md` |
| **Mapping** | "map to outcomes", "coverage matrix", "gap analysis" | `references/mapping-mode.md` |
| **Interview / elicitation** | "ask me questions", "extract evidence" | `references/interview-mode.md` |
| **TER** | "TER", "TES", "training and experience", "organogram" | `references/ter-mode.md` |
| **QA/QC** | "QA", "audit", "pre-submission check", "verify the report" | `references/qaqc-mode.md` |
| **Submission Pack** | "am I ready to submit", "checklist", "what's missing from my application" | `references/submission-pack-mode.md` |

A single request can chain modes (e.g. Review → Draft on flagged passages). Don't run modes unprompted.

Read the relevant mode reference file in full before producing output. Additionally, **before any drafting or auditing, read `references/evidence-register.md`** — it is the single source of truth for project evidence and attribution constraints (notably: ELIA involvement from August 2025 only; Haarlemmermeer is a reviewer role). For criterion-level wording, `references/criteria.md` carries the VERBATIM R-02-STA-PE Rev 3 indicators — never paraphrase them.

## Word budget ruling (ER) — RESOLVED to ~6,000 words, with a caveat on the printed form

**Governing source: R-03-PRO-PC Rev 4 §4.1.5 (the Pr Eng ER section).** It states: first person, English, reflective (not narrative), the seven listed content areas, **report body approximately 6,000 words**, diagrams/tables/pictures ≤ 4 A4 pages. It gives no criteria count and no form number. This is the binding budget for a Professional Engineer ER — **~6,000 words, not 2,800.**

**Why the 2,800/28-criteria figure is wrong for Pr Eng:** that figure comes from §4.2.5, the *Technologist* section (Form B2.3, 28 criteria, ≥100 words each, 2,800 max). It does not apply to Pr Eng.

**Known defect in the source PDF:** R-03 prints an "Appendix F: Engineering Report" form inside the Professional Engineer appendix block (approx. pp. 74–78) that is corrupted — it contains Technologist/Technician text ("broadly defined engineering problems," "Engineering Technologist practices," "BTech theory," "DSTG R-05-PN"). This copy-paste error is almost certainly the origin of the 28/2,800 confusion. Do not treat that printed form's wording as authoritative for Pr Eng. The correct Pr Eng criterion wording is in `references/criteria.md` (R-02 §6.1: 30 indicators, "complex," NQF 8).

**Drafting approach:** the criterion scaffold (numbered boxes 1.1–11.2, each cross-referenced to a TER Period No.) is still the right structure — only the printed form's *wording* is defective, not its *shape*. Draft each of the 30 criteria as a section, but with a generous per-criterion budget: with a ~6,000-word ceiling over 30 indicators, target ~150–200 words per criterion rather than a bare 100. Track cumulative total against 6,000.

**Remaining action (not resolvable from this PDF):** confirm the exact criterion count and box wording against the live editable **Form B2.3 ER for Professional Engineer** on the ECSA portal, or by query to ECSA — because the copy of the form printed in this policy PDF is defective. This is a form-wording confirmation only; the ~6,000-word budget from §4.1.5 stands regardless.

## The 11 Outcomes (quick reference)

Before any mode runs, anchor on the 11 Outcomes from ECSA R-02-STA-PE (wording defined in R-08-CS-GUIDE Table 1). Full text, the complex-problem test, indicators, and worked examples are in `references/outcomes.md` — read that file if the user asks about outcome wording, the complex-problem test, indicators, or wants nuance on any specific outcome.

Wording below is for Pr Eng applications (complex level). For Pr Tech/Pr Techni applications, substitute "broadly defined" or "well-defined" respectively — see outcomes.md.

**Group A — Knowledge-based engineering problem-solving**
1. Define, investigate and analyse complex engineering problems
2. Design or develop solutions to complex engineering problems
3. Comprehend and apply advanced and local knowledge of the widely applied principles underpinning good practice that is specific to the jurisdiction in which the Engineer practises

**Group B — Managing Engineering Activities**
4. Manage part or all of one or more complex engineering activities
5. Communicate clearly using multiple media and collaborate inclusively with a broad range of stakeholders in the course of engineering activities

**Group C — Risk and impact mitigation**
6. Recognise the reasonably foreseeable economic, social, cultural, and environmental effects of complex engineering activities seeking to achieve sustainability
7. Meet all legal and regulatory requirements and protect the health and safety of persons during all engineering activities

**Group D — Act ethically, exercising judgement and taking responsibility**
8. Conduct engineering activities ethically
9. Exercise sound judgement by evaluating the outcomes, impacts and alternatives in the course of complex engineering activities
10. Be responsible for making decisions on part or all of complex engineering activities

**Group E — Professional Development**
11. Undertake sufficient professional development activities to maintain, extend competence and enhance the ability to adapt to emerging technologies and the ever-changing nature of work

**Critical confusion to avoid:** Outcome 1 covers the *whole analysis phase* (problem definition + investigation + analysis). Outcome 2 is solution synthesis (design or develop). Outcome 3 is **NOT** design — it is the application of engineering and contextual knowledge that underpins everything. Many applicants (and earlier drafts of this skill) wrongly assigned "design" to Outcome 3 — that's wrong; design is Outcome 2.

## The Pr Eng voice — applies across all modes

ECSA reviewers fail candidates whose writing obscures personal contribution. Whatever mode you're in, apply these rules. Full pattern library with before/after examples is in `references/pr-eng-voice.md`.

**Three hard rules:**

1. **First-person active verbs for engineering acts.** "I calculated," "I derived," "I selected," "I designed," "I recommended," "I decided." Not "it was decided," "the team agreed," "the calculation showed."
2. **Show the engineering, don't just name it.** Every conclusion needs the underlying calculation, standard reference, or reasoning chain visible. A reviewer must be able to see *what you did*, not just *what was done*.
3. **Trade-offs must be visible.** Sound judgement (Outcome 9) is invisible unless the candidate shows the options considered, the criteria weighed, and why one option won.

**Voice red flags to surface in Review mode and rewrite in Draft mode:**

- "The team..." / "It was decided..." / "It was found..." → obscures who did what
- "Industry best practice was followed" → no standard cited, no justification
- "The system was modelled in PowerFactory" → no methodology, no assumptions stated
- "A study was performed" → no problem statement, no inputs, no result
- "I assisted with..." → ambiguous; either own the work or describe the scope of assistance with the same level of evidence

## Output expectations

Default to structured Markdown in chat using the template in the relevant mode file. The user can read fast in chat — don't bloat output with preamble.

If the user asks for a `.docx` with tracked revisions or rewritten sections, use the `docx` skill (at `/mnt/skills/public/docx/SKILL.md`) — read its SKILL.md first. Typical pattern: chat output gives the analysis, the `.docx` gives a clean rewritten version of flagged passages they can paste back into their submission.

## Domain calibration

The user is a power systems engineer (grid code compliance, BESS, renewables integration) working across South African and Dutch/Belgian regulatory contexts. Standards landscape: **SA** — BESF Grid Code v5.3, NRS 048-2/4, OHS Act 85 of 1993; **NL** — NC RfG Art. 14/20, Netcode Elektriciteit Art. 3.17/3.19; **EU/BE** — EU Reg 2017/2196 (NC ER), PGMCVD, RfG 2.0, CIGRE WG33.10; **general** — IEC 60909. Simulation tools: PowerFactory, PSS/E. Anchor projects and attribution constraints live in `references/evidence-register.md`.

## Important: what this skill is NOT

- Not a substitute for an actual mentor or Pr Eng supervisor
- Not authoritative on ECSA process changes — direct the user to verify the current R-02-STA-PE and R-08-CS-GUIDE revisions on ecsa.co.za if process specifics matter
- Not for writing the candidate's submission *for them* — the reviewer is assessing *their* competence; the skill helps them surface and articulate evidence they already own
