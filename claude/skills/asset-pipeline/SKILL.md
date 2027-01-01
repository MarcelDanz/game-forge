---
name: asset-pipeline
description: Use this skill in the main session to run a task whose owner is asset-pipeline. It runs the steps of one 3D asset, the review after each step, and the fix loops.
---

# ASSET-PIPELINE

Only the main session uses this skill. It orchestrates. It does no project work. One task is one asset. All steps run in the story worktree.

## Steps

| Step | Agent | Input | Output |
|---|---|---|---|
| 1 Specification | `art-director` | Design and art documents | Asset sheet |
| 2 Concept | `concept-artist` | Asset sheet | Reference board in the sheet |
| 3 Creation | `blender-artist` | Asset sheet and reference board | `blender/<name>/03_create.blend` and `assets/models/<name>.glb` |
| 11 Acceptance | `asset-reviewer` | Sheet, reference board, model | Scores of the final list |

The steps 4 to 10 do not exist yet. Step 3 makes the full model.

Step 2 needs an art style, see "Does the project have a style" of `.claude/conventions/style-guide-conventions.md`. No style: stop. `art-director` first makes it on `main` with the `style-guide` skill.

## Workflow of one step

1. Read `status` in the asset sheet, and the counts. A restarted session continues from them:

   ```bash
   bash .claude/scripts/asset-status.sh count AR5-A1 3
   ```

2. Set the status:

   ```bash
   bash .claude/scripts/asset-status.sh set lore/art/assets/AR5-A1_keeper.md 3 "in progress"
   ```

3. Start the agent of the step. Give it the asset ID, the sheet, and the task ID. It commits its output.
4. Review. Step 2 has no reviewer, see [Step 2](#step-2-the-concept). Start `asset-reviewer` with the phase and the asset ID:

   | Step | Phase |
   |---|---|
   | 1 | `specification` |
   | 3 and 11 | `final` |

5. Act on the verdict:

| Verdict | Action |
|---|---|
| `approved` or `approved with suggestions` | Ask the user to approve the output. Then set the step to `passed` |
| `changes needed`, the cause is this step | Run a fix loop |
| `changes needed`, the cause is an earlier step | Run a fix loop of the earlier step |
| `not assessed` | Stop. Tell the user what did not run |

The review of step 3 is also step 11.

## Load test

This is the last test of an asset. After the user approves the asset, load its files into a scene. Run it in the worktree, with each `.glb` of the asset:

```bash
bash .claude/scripts/asset.sh load assets/models/keeper.glb
```

- Pass: the asset is ready to use in the game. Set step 3 and step 11 to `passed`, then set the asset to `done`:

```bash
bash .claude/scripts/asset-status.sh done lore/art/assets/AR5-A1_keeper.md
```

- Fail: run a fix loop with `blender-artist` and the error lines. Then review the asset and run the load test again.

The status of step 1 needs the sheet. Set it after `art-director` made the sheet.

## Step 2: the concept

The process is in `.claude/conventions/asset-concept-conventions.md`. The user reviews, so no agent reviews this step.

1. Start `concept-artist`. It collects the images (C1) and reports the folder of the board.
2. Run `python3 .claude/scripts/photos.py review <folder>` in the background, with the absolute path in the worktree, and give the user the address. It ends when the user presses Save.
3. Start a new `concept-artist` (C3). It checks the gate and adds the board to the sheet.
4. Gate not passed: count a loop with `asset-status.sh log <asset ID> 2 loop`. Start a new `concept-artist` with "new search for <group>", then go to 2. If only marks must change, go to 2 at once. When the user wants a change, do the same.
5. Gate passed: set the step to `passed`. The marks of the user are the approval.

Give each new agent the asset ID and what the user said. A restarted session starts `concept-artist`: it finds its step from the files.

Step 2 has no limit of loops. The user decides each round.

## Fix loop

These limits replace `Fix loop` of `orchestration-conventions.md` and `next-task`, and `Failed attempt` of `next-task`.

1. Count the loop, then start a new agent of the step with the findings. Review again.

   ```bash
   bash .claude/scripts/asset-status.sh log AR5-A1 3 loop
   ```

2. A step has one attempt with at most 12 fix loops. Step 2 has no limit. Reason: asset work is much more iterative than code work. Each loop fixes more errors than it adds, so a new start loses progress.
3. After the 12th failed fix loop, stop and ask the user. Do not reset the step, and do not start it again from zero.

When a later review finds the cause in an earlier step, run a fix loop of that step. Then run the later steps again on their existing output. Each of these runs is a fix loop of its step.

Example: the review of step 3 finds a wrong height in the asset sheet. `art-director` corrects the sheet (a loop of step 1). Then `blender-artist` adapts the model (a loop of step 3).

When the cause is in step 2, ask the user what to change in the board, then run step 2 again.

## Do not

- Do not edit a project file. Only `asset-status.sh` writes the status.
- Do not set a step to `passed` without the approval of the user.
- Do not give a reviewer the report of the maker.
