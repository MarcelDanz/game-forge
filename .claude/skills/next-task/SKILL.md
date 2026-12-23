---
name: next-task
description: Use this skill in the main session to run the next task from saga/. It gives the steps, the fix loop, and the steps at the end of a feature.
---

# NEXT-TASK

Only the main session uses this skill. It orchestrates. It does no project work. Run one task at a time.

## Before the task

1. Run `git status --porcelain`. The user can add files to `lore/*/references/` and `assets/audio/`. Start the owner of the folder to commit them: `art-director`, `game-designer`, or `sound-designer`. If other files are not committed, stop. Ask the user.
2. Find the task:

```bash
bash .claude/scripts/task.sh next saga/S3-player-dash.md
```

The output is the task ID and the story file, for example `S3-T2 saga/S3-player-dash.md`. Give the story file of the feature. Without it, the script reads all stories. If the output is `none`, all tasks are done: go to `End of the feature`. If the output starts with `blocked`, stop. Tell the user which tasks cannot start. Do not open a PR.

3. Switch to the branch that the story names. Create it if it does not exist.
4. Keep the base commit. The fix loop needs it.

```bash
git rev-parse HEAD
```

## The task

1. Set the status:

```bash
bash .claude/scripts/task.sh status S3-T2 "in progress"
```

2. Start the `Owner` agent of the task. Give it the task ID and the story file.
3. Start the `Reviewer` agent. Give it the scope "task S3-T2".
4. Act on the verdict:

| Verdict | Action |
|---|---|
| `approved` or `approved with suggestions` | Set the status to `done`. |
| `changes needed` | Run the fix loop. |
| `not assessed` | Set the status to `blocked`. Tell the user what did not run. |

If the owner reports that it is blocked, save its unfinished files with `git stash push -u -m "blocked S3-T2"`. Then set the status to `blocked`. Tell the user the blocker and the next action.

## Fix loop

1. Start a new `Owner` agent. Give it the task ID and the findings.
2. Start the `Reviewer` agent again.
3. Do this at most three times in one attempt.

If the findings stay after three loops, delete all work of the attempt. The second attempt starts from a clean state.

```bash
git reset --hard <base commit>
```

```bash
git clean -fd -e "references/" -e "assets/audio/"
```

`git clean` deletes the untracked files. It keeps the reference images and the audio files of the user. It is safe because the tree was clean before the task. Do not add other files by hand while a task runs.

Start the second attempt at `The task`. Give the new agents no information from the first attempt.

If the second attempt also fails, set the status to `blocked`. Stop. Ask the user. The task is not defined well enough.

## End of the feature

Do not use `git reset` here. A reset removes finished tasks. Fix findings with new commits only, at most three loops. If findings stay, stop. Ask the user.

1. Start the `godot-reviewer` agent with the scope "whole feature". For work outside Godot, start the reviewers that the tasks name.
2. If the verdict is `changes needed`, give the findings to the owner of the affected task. Then review again.
3. Start the `tester` agent with the story file. Treat its findings in the same way.
4. If a verdict is `not assessed`, tell the user what did not run. Do not open the PR.
5. Start `game-designer` to set the implemented documents to `implemented`.
6. Report the result to the user. Ask the user before you push or open the PR.
7. Open the PR as `git-conventions.md` says. The user merges it. Then switch to `main` and pull.
