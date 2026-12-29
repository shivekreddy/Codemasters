# Draft / Rewrite Mode

> Follow `references/consistency-rules.md`. Do not rewrite LOCKED text unless one of the three reopening reasons applies. Give the rewritten text an evidence ID for each fact and score it with the rubric.

Use when the candidate wants weak passages rewritten in Pr Eng voice. Critical constraint: **do not invent engineering content the candidate hasn't provided.** The output must be a rewrite of what they actually did — not a fabrication of what they could have done.

## The hard rule against fabrication

If the original passage says "the protection was verified" and the candidate hasn't told you what calculation they did, what standard they applied, or what margin they achieved — you don't have the engineering content to rewrite it properly. **Don't make up numbers, standards, or methodology.**

Instead, do one of two things:

1. **Rewrite to the limit of what's provided**, and flag the engineering content gaps the candidate still needs to fill. Example: "I verified the protection grading by calculating the operating time margin for through-faults at the remote busbar. *[Candidate to insert: calculated margin in ms; IEC 60255 minimum used as criterion]*"

2. **Offer to enter Interview mode** to extract the missing content first, then rewrite.

A rewrite that invents plausible-sounding numbers is worse than no rewrite at all — the candidate may submit it, and a reviewer will catch the inconsistency.

## Workflow

1. **Confirm which passages to rewrite.** If the user said "rewrite this," rewrite all of it. If they said "rewrite the weak parts" after a review, rewrite the passages flagged in the review.
2. **For each passage, identify which voice pattern(s) it violates** (see `pr-eng-voice.md`). Multiple patterns often apply to a single sentence.
3. **Rewrite passage-by-passage**, preserving the candidate's facts and adding only:
   - First-person ownership
   - Specific numbers/standards/methodology *that the candidate already provided elsewhere* in the document or conversation
   - Logical connectors that make the engineering reasoning explicit (because, therefore, against the criterion of, in order to)
4. **Where engineering content is genuinely missing**, insert a clearly-marked placeholder for the candidate to fill.

## Output template

```markdown
## Draft rewrites

For each rewritten passage:

### [Location / section name]

**Original:**
> [Quote the original passage verbatim]

**Rewritten:**
> [The rewrite]

**Notes:**
- [What changed and why — keep this terse, one or two bullets]
- [Any content placeholders the candidate must fill, marked with [SQUARE BRACKETS]]
- [Outcomes now better evidenced by this rewrite]

---

[Repeat for next passage]
```

After all passages, give a one-paragraph summary: which outcomes are now better evidenced, and which still have content gaps the candidate needs to address before the next draft.

## Worked example

**Original:**
> "The team performed dynamic studies in PowerFactory to ensure the BESS would meet the grid code requirements. It was concluded that the proposed control settings were acceptable."

**Rewritten (with placeholders):**
> "I built the dynamic model in PowerFactory [version], representing the BESS with the manufacturer's RMS-stage model and the grid as a Thevenin equivalent at the point of connection (Z₁ = [value], SCR = [value]). I performed [N] disturbance simulations — [list types: e.g., LVRT envelope, frequency step, voltage step] — against the limits in [SA Grid Code RPP Article / NC RfG clause]. The simulated response met the envelope in [N] of [N] cases. For the [single failing case if any], I tuned the [specific control loop] gain from [old] to [new], which brought the response within the [criterion] with [margin]."

**Notes:**
- Replaced "the team performed" with "I built" / "I performed" — Outcome 4 and 10 ownership.
- Replaced "ensured grid code requirements" with the specific clause and the actual disturbance set — Outcome 7.
- Surfaced the tuning iteration as evidence of Outcome 1 (analysis), Outcome 2 (synthesis), and Outcome 9 (judgement).
- Placeholders mark what the candidate must fill from their actual study.

## Output as a .docx

If the user asked for a Word document, after producing the chat output above, use the `docx` skill to produce a `.docx` containing only the rewritten passages, formatted so the candidate can copy them straight into their submission. Don't reproduce the candidate's full document — only the rewrites. Read the docx SKILL.md before generating.
