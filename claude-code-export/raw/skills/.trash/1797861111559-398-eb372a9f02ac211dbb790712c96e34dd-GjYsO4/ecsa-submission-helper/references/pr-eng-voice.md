# The Pr Eng Voice — Pattern Library

ECSA reviewers fail candidates whose writing makes personal contribution invisible. The candidate may have done outstanding engineering work — but if the report reads like a department status update, the panel cannot grant Pr Eng. This file gives the patterns to surface in Review mode and apply in Draft mode.

## The three diagnostic questions

When reading any passage of a candidate's report, ask:

1. **Who did this?** Can the reviewer point to the candidate as the agent?
2. **What did they do, specifically?** Is the engineering act visible (calculation, decision, design choice, judgement) or hidden behind a verb like "performed," "conducted," "addressed"?
3. **What was the basis?** Is there a standard, calculation, data point, or chain of reasoning behind the conclusion?

If any answer is "no," the passage needs work.

## Voice transformation patterns

### Pattern 1 — Anonymous passive → owned active

| Weak (anonymous passive) | Strong (Pr Eng voice) |
|---|---|
| "It was decided to use a 2-out-of-3 protection scheme." | "I selected a 2-out-of-3 protection scheme over a 1-out-of-2 arrangement because the calculated unavailability under the worst-case maintenance window exceeded the client's reliability target of 99.97%." |
| "The model was developed in PowerFactory." | "I built the load-flow and dynamic models in PowerFactory 2023, populating generator parameters from manufacturer datasheets and validating against the commissioning test reports for units G1–G4." |
| "Studies were performed to confirm compliance." | "I performed seven steady-state contingency studies (N-1, N-1-1 for the three credible double contingencies, and one N-2 stress case) to confirm voltage and thermal compliance against the Grid Code Article 5 limits." |
| "Industry best practice was followed." | "I followed IEC 60909-0:2016 for the short-circuit calculation, with the voltage factor c set to 1.10 for the 132 kV maximum-current case per Table 1." |

### Pattern 2 — Collective subject → individual subject

| Weak (collective) | Strong (individual) |
|---|---|
| "The team decided to..." | "I recommended... and the engineering manager accepted my recommendation." |
| "We coordinated with TenneT to..." | "I led the technical coordination with TenneT's grid connection engineer over four review iterations to..." |
| "It was agreed that..." | "I proposed... and after challenging questions from the senior engineer regarding [specific concern], I provided the additional analysis that supported the proposal." |

A team subject is appropriate when accurately describing collective action. The test: would a reviewer be able to tell what *the candidate* specifically contributed? If not, the sentence is hiding the candidate.

### Pattern 3 — Conclusion-only → conclusion + basis

| Weak (conclusion only) | Strong (basis visible) |
|---|---|
| "The transformer was correctly sized." | "I confirmed the transformer rating by calculating the peak load at 92 MVA against the nameplate rating of 100 MVA ONAN / 125 MVA ONAF, leaving an 8% headroom on ONAN that the client's planning criterion required." |
| "The protection settings were verified." | "I verified the protection grading by computing the operating times for through-faults at the remote busbar; the calculated time margin of 287 ms exceeded the IEC 60255 minimum of 250 ms." |
| "Stability was confirmed." | "I confirmed transient stability by simulating the three credible critical contingencies; the largest rotor angle swing was 78° (against a 90° threshold) and damped within four cycles." |

### Pattern 4 — Compound verbs that hide engineering

These verbs are reviewer red flags because they describe activity without describing engineering content:

- **"performed"** ("performed studies") — what studies, with what inputs, against what criterion, with what result?
- **"conducted"** ("conducted analysis") — same problem
- **"undertook"** ("undertook a review") — same
- **"addressed"** ("addressed the issue") — addressed how?
- **"ensured"** ("ensured compliance") — ensured how, against which clause?
- **"assisted with"** ("assisted with design") — describe the scope of assistance with the same level of specificity as you would describe your own work
- **"was involved in"** — almost always replaceable with a specific verb that names the contribution

Don't ban these words globally — they're useful in summary contexts. But every instance should be checked: does the next sentence supply the engineering content the verb implies?

### Pattern 5 — Naming a tool ≠ describing the work

| Weak (tool name only) | Strong (tool + methodology) |
|---|---|
| "Simulated in PSCAD." | "I built the EMT model in PSCAD with a 50 µs time step, representing the converter as a detailed switched model with the manufacturer's control IP imported as a black-box DLL. The model was validated against the factory acceptance test waveforms for three transient events." |
| "Used PowerFactory." | (see Pattern 1 example above) |

## Accountability markers — the verbs that signal Pr Eng

When the candidate is describing their own work, these verbs (and their first-person form) signal ownership clearly:

- **Analysis & design:** I calculated, I derived, I modelled, I sized, I selected, I specified, I dimensioned
- **Judgement:** I recommended, I proposed, I rejected, I revised, I escalated, I deferred to
- **Decision:** I decided, I authorised, I approved, I committed
- **Ownership:** I led, I owned, I was accountable for, I signed off
- **Verification:** I verified, I validated, I tested, I reviewed, I cross-checked

Use the verb that actually fits — don't upgrade "I assisted with the modelling" to "I built the model" if that's not what happened. Reviewers smell exaggeration, and a single overclaim damages credibility across the whole submission.

## When passive voice is fine

Passive voice is appropriate when:

- The agent is genuinely unknown or irrelevant ("the line was commissioned in 2019")
- Describing a piece of equipment or a phenomenon ("the fault was cleared in 80 ms")
- Quoting a standard or a third-party result ("the IEC 60909 voltage factor is defined as...")

The problem is passive voice *applied to the candidate's own engineering acts*. That's where it hides accountability.

## A sanity check for any rewritten passage

After rewriting, the candidate should be able to point at a sentence and say: "If a reviewer asked me to explain that, I could open my calculations and walk them through it." If they can't, the rewrite has over-claimed and needs scaling back.
