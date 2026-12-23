---
name: godot-review
description: Use this skill when you review Godot work. It gives the two review scopes (one task or the whole feature), the checks, the criticality levels, and the report format.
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
2. **Criteria.** Each `integration` or `e2e` criterion in scope has one test. Check a `[check]` criterion by inspection. The test follows `tdd-conventions.md`. The test can fail: it asserts the result of the criterion, not only that the code runs.
3. **Test changes.** No test is deleted, skipped, or weakened.
4. **Code.** The code follows `godot-conventions.md`. Check the part `Easy to miss` with care. Shaders follow `godot-shader-conventions.md`.
5. **Files.** Each changed file is in the `Files` field of its task. Generated `.import` and `.uid` files of those files are correct. Skip `saga/` and `lore/` in this check.
6. **Design.** The behavior matches the mechanics and the intent that the task names.
7. **Bugs.** Look for errors that the tests do not cover, such as a freed node, a signal connected two times, or a missing edge case from the design document.
8. **Commits.** Each commit follows `git-conventions.md`.
9. **Plan.** The code matches the architecture notes of the story in `saga/`: signals, resource fields, and interfaces. A different shape is a finding.

## Report

Use the criticality levels, the verdicts, and the report format of the `review-report` skill.
