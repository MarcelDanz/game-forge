---
name: review-report
description: Use this skill when you review work of any kind. It gives the criticality levels, the verdicts, and the report format.
---

# REVIEW-REPORT

The main session names the scope: one task or the whole feature. For one task, find its commits:

```bash
git log --reverse --format=%h --grep="^Triggered-by: S3-T2$"
```

## Criticality

Give each finding one criticality.

| Criticality | Meaning | Example |
|---|---|---|
| `critical` | The game crashes or loses data, or the build or a test fails. | A save overwrites the player data with an empty file. |
| `high` | The behavior is wrong, or a safeguard is broken. | A criterion has no good test. A test is weakened. A file outside `Files` changed. |
| `medium` | A convention is broken. The behavior is correct. | A magic number. A function with 60 lines. |
| `low` | A possible improvement. No rule is broken. | Two functions repeat the same input check. |

`critical`, `high`, and `medium` findings start a fix loop. `low` findings do not.

Report only findings that you can show in the code or in a command output. If you are not sure about an engine API, mark the finding `unverified`. Do not report it as a defect. An `unverified` finding does not start a fix loop.

```text
[unverified] scripts/player.gd:12
  Question: does `move_and_slide()` still apply `delta` in Godot 4.7?
```

## Verdict

Use the first verdict that fits.

1. `changes needed`: there is a `critical`, `high`, or `medium` finding.
2. `not assessed`: a check could not run. Name the check and the reason. Never approve in this case.
3. `approved with suggestions`: there are only `low` or `unverified` findings.
4. `approved`: there is no finding.

## Report

List the findings from `critical` to `low`.

```text
Verdict: changes needed
Scope: task S3-T2

1. [high] test/integration/test_player_dash.gd:8
   Rule: criterion S3-T2-AC2
   Problem: no test checks that the player takes no damage during the dash.

2. [medium] scripts/player.gd:42
   Rule: godot-conventions 2 (named constants)
   Problem: the dash speed is the number 20.0 in the code.

3. [low] scripts/player.gd:60
   Problem: two functions repeat the same input check.
```
