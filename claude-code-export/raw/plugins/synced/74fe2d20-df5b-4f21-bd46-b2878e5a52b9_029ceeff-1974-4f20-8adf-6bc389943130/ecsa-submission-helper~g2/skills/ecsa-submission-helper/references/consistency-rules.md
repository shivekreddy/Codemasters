# Consistency rules (rubric version 1.0)

These rules exist so that two different models, months apart, reach the same result on the same text.

## 1. Evidence gate

Every factual claim carries an evidence ID in square brackets while drafting, for example `[NNWZ-E5]`. The IDs are removed only from the final submission copy.

| Status | Meaning | In a draft | Can it be locked? |
|---|---|---|---|
| PROVEN | A file shows it, and shows it was him | Yes | Yes |
| CONFIRMED | A named person confirmed it in writing | Yes | Yes |
| STATED | Only his own account so far | Yes | No |
| OPEN | Not checked, or files disagree | No | No |
| BLOCKED | Shown to be wrong, or not his work | Never | Never |

- Use `[REFLECT]` for a sentence that only gives his opinion, reasoning or plan and contains no new fact.
- A status changes only when a new file or a written confirmation arrives. Being told the same thing twice does not raise it.
- Where a log says "shared" or credits someone else, the text must say so too.

**ID prefixes.** Logs use short numbers. In drafts, add the prefix.

| Prefix | Project document |
|---|---|
| NNWZ- | `claude/NNWZ_Evidence_Log.md` |
| REST- | `claude/Network_Restoration_Evidence_Log.md` |
| ELIA- | `claude/ELIA_Evidence_Log.md` |
| SAFE- | `claude/Safety_Evidence_Log.md`, certificates |
| DENTOL- | `claude/Safety_Evidence_Log.md`, Den Tol |
| HAAR-, PONG-, CHILE-, TOOL-, DEV- | `claude/Other_Evidence_Log.md` |

## 2. The rubric: five tests, yes or no

Apply all five to each criterion. A test is "yes" only if you can quote the words that satisfy it. If you cannot quote them, the answer is "no".

| Test | Question | "Yes" needs |
|---|---|---|
| T1 Personal act | Does it say what he himself did? | "I" with a specific engineering verb, such as calculated, tested, rejected or recommended |
| T2 Evidence | Does every fact have a usable ID? | Every ID is PROVEN or CONFIRMED, and the text claims no more than the log does |
| T3 Specific | Is there a concrete anchor? | At least one of: a value with its unit, a standard with its clause, named equipment, or a date |
| T4 Answers the indicator | Does it do what this indicator asks? | The key verb of the verbatim indicator is met. See the table below |
| T5 Level | Is it complex work at the right responsibility? | One visible source of complexity (incomplete data, conflicting needs, no obvious solution, serious consequences) and his own responsibility stated |

**Score = number of "yes" answers.** 5 is ready to lock. 3 or 4 needs the named fix. 0 to 2 needs new evidence or a different example.

Always report in this form, with nothing in place of it:

| Test | Yes or no | Quoted words or what is missing |
|---|---|---|

Then one line: `Score X/5. Next action: ...`

**What does not affect the score:** sentence rhythm, word choice, whether you would have picked another example, or whether an earlier draft was better. Offer such points separately as "optional", three at most, and never as a reason to fail.

### What T4 looks for

| Criterion | The text must show |
|---|---|
| 1.1 | the problem defined, and the procedure he chose to solve it |
| 1.2 | information gathered from several sources and weighed, and the problem split into parts |
| 1.3 | assumptions, inputs and required outputs examined |
| 2.1 | a solution he developed, with theory, and with impacts or stakeholder views checked |
| 2.2 | alternatives, first principles, and assumptions tested |
| 2.3 | the final solution evaluated, documented, and a plan to implement it |
| 3.1 | principles and assumptions stated and applied |
| 3.2 | working knowledge of another discipline |
| 3.3 | standards, codes, law or finance applied, not listed |
| 4.1 | people, priorities, processes or resources managed |
| 4.2 | planning, organising, leading and controlling |
| 4.3 | a contract or agreement, and a professional relationship |
| 5.1 | clear technical writing, with an example |
| 5.2 | instructions or guidance adapted to the audience |
| 5.3 | an oral presentation suited to its audience |
| 6.1 | affected parties and their expectations, with economics and sustainability |
| 6.2 | a measure that reduces a negative effect |
| 7.1 | the laws, safety rules and standards that applied |
| 7.2 | safety rules applied to protect people |
| 7.3 | risks identified and how they were managed |
| 8.1 | knowledge of the ECSA Code of Conduct, applied |
| 8.2 | an ethical problem, the parties affected, and a systematic way to resolve it |
| 9.1 | options developed under real limits, including missing evidence |
| 9.2 | a whole view of risks, consequences and stakeholders |
| 10.1 | facts and inputs gathered and checked before deciding |
| 10.2 | the final decision, and advice sought where needed |
| 10.3 | the decision and its reasons recorded somewhere |
| 10.4 | responsibility accepted for consequences, good or bad |
| 11.1 | awareness of gaps, and his own strategy to develop |
| 11.2 | evidence of development in a chosen or new area |

## 3. Locking

A criterion is LOCKED when all of these are true:

1. the rubric gives 5/5
2. `scripts/check_draft.py` reports no FAIL and says "lockable"
3. the user approves the text

Record the text in `claude/ER_Draft.md`. Record the word count, rubric version and fingerprint in `claude/ER_Tracker.md`.

**Reopen locked text only if:**

1. a fact in it turns out to be wrong, or its evidence status drops
2. ECSA changes the requirement
3. the user asks for it

A different model preferring other wording is not a reason. If you think locked text is weak, write one line in the decision log and carry on. Do not raise it again unless it falls under reason 1 or 2.

## 4. Decision log

Every ruling goes in the tracker with the date and reason: which project anchors which outcome, word budget, wording about roles. Check the log before proposing a change. Do not bring back an idea it rejects unless there is new evidence.

## 5. When models or sessions disagree

Run the rubric again and compare the quotes, not the opinions. If the quotes are the same, the earlier result stands. If a test was scored wrongly, correct it and note why in the decision log.

A change to these tests is a new rubric version. It needs the user's approval, and locked text keeps the version it was locked under.
