---
name: asset-pipeline
description: Use this skill in the main session to run a task whose owner is asset-pipeline. It runs the steps of one 3D asset, the review after each step, the fix loops, and the resets.
---

# ASSET-PIPELINE

Only the main session uses this skill. It orchestrates. It does no project work. One task is one asset. All steps run in the story worktree.

## Steps

| Step | Agent | Input | Output |
|---|---|---|---|
| 1 Specification | `art-director` | Design and art documents | Asset sheet |
| 2 Concept | Part A: `art-director`. Part B: `concept-artist` | Asset sheet | Reference images in the sheet |
| 3 Creation | `blender-artist` | Asset sheet and references | `blender/<name>/03_create.blend` and `assets/models/<name>.glb` |
| 11 Acceptance | `asset-reviewer` | Sheet, references, model | Scores of the final list |

The steps 4 to 10 do not exist yet. Step 3 makes the full model.

Part A runs only when the art documents have no AI style block.

## Workflow of one step

1. Read `status` in the asset sheet, and the counts. A restarted session continues from them:

   ```bash
   bash .claude/scripts/asset-status.sh count AR5-A1 3
   ```

2. Set the status and count the attempt:

   ```bash
   bash .claude/scripts/asset-status.sh set lore/art/assets/AR5-A1_keeper.md 3 "in progress"
   bash .claude/scripts/asset-status.sh log AR5-A1 3 attempt
   ```

3. Start the agent of the step. Give it the asset ID, the sheet, and the task ID. It commits its output.
4. Review. Start `asset-reviewer` with the phase and the asset ID:

   | Step | Phase |
   |---|---|
   | 1 | `specification` |
   | 2 | `concept` |
   | 3 and 11 | `final` |

5. Act on the verdict:

| Verdict | Action |
|---|---|
| `approved` or `approved with suggestions` | Ask the user to approve the output. Then set the step to `passed` |
| `changes needed`, the cause is this step | Run a fix loop |
| `changes needed`, the cause is an earlier step | Reset to before that step, and do it again |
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

## The user in step 2

The user makes the images. `concept-artist` or `art-director` stops each time it needs the user, and reports the prompt and the files.

1. Show the user the prompt, and the files to upload.
2. Give the folder for the new images as an absolute path in the worktree, for example `/path/to/game/.claude/worktrees/keeper/lore/art/assets/AR5-A1/`.
3. Wait for the user. Then start a new agent. Give it the asset ID and what the user said.

## Fix loop and reset

1. Count the loop, then start a new agent of the step with the findings. Review again.

   ```bash
   bash .claude/scripts/asset-status.sh log AR5-A1 3 loop
   ```

2. A step gets at most four fix loops in one attempt. After the fourth, reset the step and start a new attempt:

   ```bash
   bash .claude/scripts/asset-status.sh reset lore/art/assets/AR5-A1_keeper.md 3
   ```

3. A new agent does the new attempt. Give it no information from the failed attempt.
4. A step has three attempts. After the third failed attempt, stop and ask the user.

Steps 1 and 2 have no automatic reset. Step 1 has no passed step before it, and a reset of step 2 removes the images of the user. After the fourth loop, stop and ask the user.

## Do not

- Do not edit a project file. Only `asset-status.sh` writes the status.
- Do not set a step to `passed` without the approval of the user.
- Do not give a reviewer the report of the maker.
