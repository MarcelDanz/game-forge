---
name: godot-review
description: Use this skill when you review Godot work. It gives the two review scopes (one task or the whole feature), the checks, the criticality levels, and the report format.
reads: [.claude/conventions/godot-conventions.md, .claude/conventions/godot-shader-conventions.md, .claude/conventions/tdd-conventions.md]
---

# GODOT-REVIEW

## Scope

The main session names the scope.

**One task.** Review all commits of the task. Skip the status commits of the type `chore(saga)`.

```bash
git log --reverse --format=%h --grep="^Triggered-by: S3-T2$"
```

```bash
git show <commit>
```

**Whole feature.** Review the full change of the branch. Look for problems between the tasks, such as duplicate code and signals that nothing connects.

```bash
git diff main...HEAD
```

## Checks

Do all checks. Do not stop at the first finding.

1. **Tests run.** Run all tests with the `run-tests` skill. Run `gdformat --check` and `gdlint` on the changed `.gd` files.
2. **Criteria.** Each acceptance criterion in scope has one test. The test follows `tdd-conventions.md`. The test can fail: it asserts the result of the criterion, not only that the code runs.
3. **Test changes.** No test is deleted, skipped, or weakened.
4. **Code.** The code follows `godot-conventions.md`. Check the part `Easy to miss` with care. Shaders follow `godot-shader-conventions.md`.
5. **Files.** Each changed file is in the `Files` field of its task.
6. **Design.** The behavior matches the mechanics and the intent that the task names.
7. **Bugs.** Look for errors that the tests do not cover, such as a freed node, a signal connected two times, or a missing edge case from the design document.
8. **Commits.** Each commit follows `git-conventions.md`.
9. **Plan.** The code matches the architecture notes of the story in `saga/`: signals, resource fields, and interfaces. A different shape is a finding.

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
