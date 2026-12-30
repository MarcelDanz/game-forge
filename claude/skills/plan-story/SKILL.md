---
name: plan-story
description: Use this skill when you plan a user story. It gives the file format, the ID format, and the rules for the architecture notes, the tasks, and the acceptance criteria in saga/.
---

# PLAN-STORY

Use this skill to write the architecture notes and the task list for one user story. Only `planner` edits `saga/`.

## Files and IDs

- One story is one file: `saga/S<number>-<short-name>.md`. Example: `saga/S3-player-dash.md`.
- Use the next free story number.
- Task ID: `S<number>-T<number>`. Example: `S3-T2`.
- Criterion ID: `S<number>-T<number>-AC<number>`. Example: `S3-T2-AC1`.
- The `Triggered-by` footer of a commit uses the task ID. The `# Criterion:` header of a test uses the criterion ID.

Commit the story file on `main`. The task status changes on the story branch and comes to `main` with the PR.

## Format

```markdown
# S3: <story title>

Source: lore/<document>.md
Branch: feat/<short-name>

## Architecture notes
<Signals, resource fields, and interfaces. Define the shapes before the code.>

## Tasks

### S3-T1: <title>
- Status: open | in progress | done | blocked
- Owner: <agent>
- Reviewer: <agent>
- Files: <paths that the task can change>
- Depends on: <task ID or none>
- Acceptance criteria:
  - S3-T1-AC1 [integration]: Given <state>, when <action>, then <result>.
  - S3-T1-AC2 [e2e]: Given <state>, when <action>, then <result>.
```

## Rules

In a new project, the first story is the project setup: `godot-dev` creates `project.godot` and `scenes/main.tscn`.

1. Make each task small. One task has one owner and one logical change.
2. Name the `Owner` and the `Reviewer` as agents from `.claude/agents/`. Use these pairs:

| Owner | Reviewer |
|---|---|
| `godot-dev` | `godot-reviewer` |
| `level-designer` | `game-designer` |
| `blender-artist` | `art-director` |
| `sound-designer` | `sound-director` |
| `art-director`, `sound-director`, `tech-lead` | `game-designer` |
| `asset-pipeline` | `asset-reviewer` |

A task that makes a 3D asset has the owner `asset-pipeline`. It is a skill of the main session, not an agent. One asset is one task, with its concept and its model:

```markdown
### S3-T1: Lighthouse keeper
- Status: open
- Owner: asset-pipeline
- Reviewer: asset-reviewer
- Files: lore/art/, blender/keeper/, assets/models/, assets/textures/
- Depends on: none
- Acceptance criteria:
  - S3-T1-AC1 [check]: Given the finished asset, when it is reviewed, then each score of the final list is 4 or more.
```

Wrong: one task for the concept and one for the model of the same asset.
Right: one `asset-pipeline` task for the asset. A scene that uses it is a second task of `godot-dev`.

3. In `Files`, list every path that the task can change. The paths must be in the owned paths of the owner. The owner must not change other paths.
4. Write each criterion so that one test or one inspection can check it. Use one When in each criterion.
5. Mark each criterion `integration`, `e2e`, or `check`. Use `check` only when no test is possible: art, audio files, documents, and look. The reviewer checks it by inspection. For the other two, use the levels in `.claude/conventions/tdd-conventions.md`.
6. Write criteria for behavior that a player or a user can see. Do not write criteria for the code structure.
7. Put the shape of each signal, resource field, and interface in the architecture notes. Do this before you write tasks.
8. Do not edit a task with the status `done`. Make a new task.
