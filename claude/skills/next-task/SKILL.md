---
name: next-task
description: Use this skill in the main session to run the next task from saga/. It gives the story worktree, the task steps, the fix loop, and the steps at the end of a feature.
---

# NEXT-TASK

Only the main session uses this skill. It orchestrates. It does no project work. Run one task at a time. One story is one feature, one branch, and one worktree.

## Start the story

Do this in the main checkout, on `main`.

1. The documents and the story file must be committed on `main`. If they are not, start their owner to commit them.
2. If the project has a remote, run `git pull --ff-only` and `git push`.
3. Make the worktree:

```bash
bash .claude/scripts/story.sh start saga/S3-player-dash.md
```

The output is the attempt number and the worktree path. A restarted session gets the same attempt.

4. Go into the worktree. Each agent that you start after this works there.

```bash
cd <worktree path>
```

## Find the task

Run this in the worktree:

```bash
bash .claude/scripts/task.sh next saga/S3-player-dash.md
```

The output is the task ID and the story file, for example `S3-T2 saga/S3-player-dash.md`. If the output is `none`, all tasks are done: go to `End of the feature`. If the output starts with `blocked`, stop. Tell the user which tasks cannot start. Do not open a PR.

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

If the owner reports that it is blocked, set the status to `blocked`. Tell the user the blocker and the next action. Keep the worktree.

Then find the next task. If no task is left, go to `End of the feature`.

## Asset task

A task with the owner `asset-pipeline` makes one 3D asset. Set its status, then run the `asset-pipeline` skill in this session. Start no owner agent and no separate reviewer: the skill does both for each step. It also has its own fix loop. `Fix loop` and `Failed attempt` do not apply to this task, also when a later review finds a fault of the asset.

When the asset is done, set the task to `done`. If the skill stops for the user, keep the task `in progress`. If the asset cannot pass, set it to `blocked`.

## Fix loop

This loop is for each failed review: a task, the whole feature, or the tester. A fault of an asset uses the fix loop of `asset-pipeline` instead.

1. Start a new `Owner` agent. Give it the task ID and the findings. For a finding of the whole feature, give it to the owner of the affected task.
2. Review again with the same scope.
3. Do this at most three times.

If the findings stay after three loops, the attempt failed.

## Failed attempt

Throw away the whole story. Do not keep or repair a part of it.

1. Go back to the main checkout.

```bash
cd <main checkout path>
```

2. Delete the attempt and start the next one:

```bash
bash .claude/scripts/story.sh retry saga/S3-player-dash.md
```

3. Go into the new worktree. Start again at `Find the task`, with new agents. Give them no information from the failed attempt.

A story has three attempts. If the output starts with `stop`, stop. Ask the user for help. The story is not defined well enough.

## End of the feature

Do all steps in the worktree.

1. Start the `godot-reviewer` agent with the scope "whole feature". For work outside Godot, start the reviewers that the tasks name.
2. Start the `tester` agent with the story file.
3. If a verdict is `changes needed`, use the fix loop.
4. If a verdict is `not assessed`, stop. Tell the user what did not run.
5. Start `game-designer` to set the implemented documents to `implemented`.
6. Push the branch and open the PR as `git-conventions.md` says.
7. Go back to the main checkout and remove the worktree:

```bash
bash .claude/scripts/story.sh finish saga/S3-player-dash.md
```

8. Report the PR to the user. The user merges it.
