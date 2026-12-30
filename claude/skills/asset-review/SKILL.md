---
name: asset-review
description: Use this skill to review a 3D asset or the output of one asset step, your own work or the work of another agent. Give the phase (specification, concept, or final) and the asset ID.
---

# ASSET-REVIEW

## Workflow

1. Take the phase and the asset ID from the arguments, for example `concept AR5-A1`. The phase `concept` can also name a step, for example `concept AR5-A1 B8`. The ID of the style guide is `style`. No phase: report that it is missing.
2. Start the skill of the phase with the Skill tool. It has the list and the method.
3. Report in the format below.

| Phase | Skill |
|---|---|
| `specification` | `asset-specification-review` |
| `concept` | `asset-concept-review` |
| `final` | `asset-final-review` |

A check of your own work does not replace the check of `asset-reviewer`.

## Rules for each phase

- The design documents of the game override a list and its pass score. Name the document and the ID when you use an override.
- Judge what you see or measure. A line that you cannot check: the verdict is `not assessed`.

## Score scale

| Score | Meaning | Example for Silhouette |
|---|---|---|
| 5 | A professional game artist would ship it | You name the character from the black shape alone |
| 4 | Small faults that a player does not see at game distance | One strap is a little thick |
| 3 | A player sees the fault | The backpack merges into the body |
| 2 | A large fault. The part needs new work | The legs read as one block |
| 1 | Missing or broken | Half of the outline is wrong |

An asset or a step passes only when each score is 4 or more and each number is in its limit. Do not use a half score. Do not average the scores.

## Report

Use the criticality levels and the verdicts of the `review-report` skill. A line that fails is a finding with the criticality `high`. For each finding, name the step to return to: the earliest step that can correct the fault.

```text
Verdict: changes needed
Scope: AR5-A1, final

| Criterion   | Result | Evidence |
|---|---|---|
| Silhouette  | 4      | three-quarter render: one strap is thick |
| Proportions | 3      | front render: the head is larger than in B8_front.png |
| Face        | n/a    | rigid prop |
| Mesh        | fail   | 34120 triangles, budget 30000 |

1. [high] Proportions
   Problem: the head is about 15% too high against the reference.
   Return to: step 3 Shape.
```
