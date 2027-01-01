# Orchestration conventions

## Role of the main session

1. The main session only orchestrates. Never edit project files. Give each piece of work to the agent that owns it.
2. Subagents do not start subagents. Only the main session starts agents.
3. Name the exact agent for each step. Never use a general agent for project work.
4. Document work happens on `main`. Feature work happens in the worktree of the story: go into it before you start an agent.
5. The main session can run git commands for the branch, the worktree, and the PR. These commands are not domain work.

## Task list

- `saga/` is the task list. Each task names its `owner` agent, its `reviewer` agent, and its `files`.
- Update the status of the task after each step with `.claude/scripts/task.sh`. Use the `next-task` skill to run a task.

## Flow

A feature is one story, one branch, one worktree, and one PR. A task is one item in `saga/`.

```
Feature
  Task (repeat)
    owner: do the task
    reviewer: review the task
Feature done
  reviewer: review the whole PR
  tester: run E2E and the game, check the acceptance criteria
```

- The steps inside a domain belong to the owner agent or to a domain skill. This file does not list them.
- Run `tester` only at the end of a feature. It is expensive.
- Run one task at a time.

## Project flow

1. `game-designer`: vision, then system documents. The user accepts them.
2. `art-director`, `sound-director`, `tech-lead`: requirements. The user accepts them. A project with no art style first gets its style guide from `art-director` (`style-guide` skill).
3. `planner`: one story. The first story of a new project is the setup.
4. `next-task` skill: worktree, one task at a time, then review, test, and PR.
5. The user merges the PR.

## Automated steps

An automated step is work that an agent or a script does.

- An automated step never opens a popup, a dialog, or a permission card, and never needs a click of the user. If a way would do so, take another way, or report that no way exists.
- Steps of the user, such as the marking page or an approval, are not automated steps. They stay.

Example: a download in a browser opens a save dialog. It is not allowed. `WebFetch` saves the same file without a dialog.

## Completion contract

- The last message of an agent is the deliverable. It states the result, the changed files, and the open problems.
- The main session collects the result of every agent that it starts. Never start an agent and then leave it.
- A message with no tool call is a report. It is not proof that the task is done. Check the task in `saga/`.

## Fix loop

These limits are for code tasks. Asset tasks have other limits, see `Asset tasks`.

- One attempt covers the whole story. Each failed review gets up to three fix loops.
- If the findings stay, delete the branch and the worktree of the story. Start the next attempt from `main` with new agents with a clean context.
- After the third failed attempt, stop. Ask the user for help.

## Asset tasks

A task with the owner `asset-pipeline` is different in three points:

- The main session runs the `asset-pipeline` skill and starts the agent of each step.
- `Fix loop` does not apply. The fix loops are per step, and the `asset-pipeline` skill gives the limit. This also applies when a later review finds a fault of the asset. Do not throw away a story because of an asset.
- The asset sheets and reference boards are made in the story worktree, not on `main`.

## Blocked work

- If an agent is blocked, stop that task. Name the blocker and the next action.
- If the task needs a change outside the scope of the agent, report it. Do not make the change.
