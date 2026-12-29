---
name: "ecsa-submission-helper"
description: Helps Shivek Reddy prepare his ECSA Pr Eng application, mainly the Engineering Report, plus TERs, outcome mapping and the submission pack, with one fixed scoring rubric and evidence logs so results stay the same across Claude models. Use whenever he mentions ECSA, Pr Eng, the Engineering Report, the 11 Outcomes, a criterion such as 10.3, TER or TES, referees, evidence logs, or asks "would this pass", even if no mode is named.
---

# ECSA Submission Helper (version 2.0, rubric version 1.0)

Help the candidate produce an application that survives a real Professional Review. The bar is independent professional practice.

## Why this version exists

Earlier drafts were judged "good" by one model and "not good enough" by the next. Two things caused that: quality was judged by taste, and claims were not tied to proof. This version fixes both. Judge with the rubric, not with taste. Accept only claims that trace to an evidence log.

## The four rules that keep results consistent

Read `references/consistency-rules.md` in full before any drafting, review or audit. In short:

1. **Evidence gate.** No claim enters the report unless it has an evidence ID with a usable status.
2. **Fixed rubric.** Every criterion gets the same five yes/no tests. The score is the count of yes answers. Do not add tests, change them, or give an overall impression as a verdict.
3. **Locked means locked.** Text that passed 5 out of 5 and that the user approved is not reopened because a newer model would word it differently. There are only three reasons to reopen it, listed in the rules.
4. **Run the checker.** `scripts/check_draft.py` does the mechanical checks. It gives the same answer whichever model runs it.

## Start of every session

1. Read the project document `claude/ER_Tracker.md`. It holds the status of all 30 criteria, the evidence plan and the decision log.
2. Read the evidence logs needed for today's criterion. The project documents are the source of truth. `references/evidence-index.md` is a snapshot, and the project logs win where they differ.
3. Say in one or two lines where things stand and what is next. Do not re-review locked work.

If the project documents cannot be reached, say so, work from the snapshot, and lock nothing in that session.

## Modes

| Mode | Cues | Read first |
|---|---|---|
| ER drafting | "next criterion", "draft 10.3", weekly session | `references/er-drafting-mode.md` |
| Evidence intake | new emails, reports, slides or a voice account | `references/evidence-intake-mode.md` |
| Review | "review", "would this pass" | `references/review-mode.md` |
| Rewrite | "fix the voice", "rewrite this" | `references/draft-mode.md` |
| Interview | "ask me questions" | `references/interview-mode.md` |
| Mapping | "coverage", "gap analysis" | `references/mapping-mode.md` |
| TER and TES | "TER", "training report" | `references/ter-mode.md` |
| QA | "audit", "check before submission" | `references/qaqc-mode.md` |
| Submission pack | "what is missing", referees | `references/submission-pack-mode.md` |

Infer the mode from the request. Do not run a mode that was not asked for.

## Fixed facts, already decided

- **Word budget:** about 6,000 words for the report body (R-03-PRO-PC Rev 4, section 4.1.5). At most 4 A4 pages of figures. The figures of 2,800 words and 28 criteria belong to Technologists. Do not reopen this.
- **Criteria:** 30 indicators, verbatim in `references/criteria.md` (R-02-STA-PE Rev 3, section 6.1). The numbers 1.1 to 11.2 are a working convention. The printed Pr Eng form in R-03 contains Technologist wording, so check the live form before submission.
- **Level:** Outcomes must be shown at complex level, with Level E ("Performing") responsibility in the recent work.
- **Outcome 2 is design. Outcome 3 is knowledge.** They are often confused.

If ECSA publishes a new revision, record it in the decision log before changing anything here.

## Writing rules

- First person singular, active voice, for every act and judgement.
- Dense and factual. No marketing words.
- **No em dashes anywhere.**
- Never invent a number, standard, date or result. Ask instead.
- Credit other people where the logs say so. Colleagues are described by role in the report, not blamed and not named as a cause of problems.
- Voice patterns are in `references/pr-eng-voice.md`. Outcome background is in `references/outcomes.md`.

## Honesty limits

- The reviewer assesses the candidate, not the tool. Every sentence must be one he could explain at the interview. Build drafts from his own account and the logs, never from what would sound good.
- Say plainly when evidence is weak, including when an earlier session called it strong. Record the correction in the log.
- Check that DNV, Zutari and client material may be used. Project emails and reports are confidential by default.
