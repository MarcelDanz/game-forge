# TE2: 3D asset roadmap

Status: draft
Serves: TE1
Related: TE1, `claude/install.sh`

This document is a plan. Nothing in it is built.
`(guess)` marks a statement that the user did not give. On a heading, it applies to the full section, also to the sections below it.
The suite files move to `claude/` in P1-1. The paths in this document are the paths after the move.

## Goal

Build the pipeline of TE1 in iterations. Each iteration makes the same character. The user compares the results side by side and sees which change makes the quality better.

## Order

The user set this order.

| Phase | Content | Run |
|---|---|---|
| 1 | The move of the suite files. One minimal design and art-style document for one full character, with its animations, props, and items. Current process. Two short files that link to each other. It is not the asset sheet | None |
| 2 | The full character, made with the current process. A local web viewer. The result is the first committed benchmark | B1 |
| 3 | New: asset sheet, concept, and validation with a score. The 3D creation stays the current one. The asset sheets and references are frozen | B2 (default effort), B2x (`xhigh` effort) |
| 4 | New: all other steps of TE1. The run uses the frozen inputs of phase 3. Each step output is frozen for later iterations | B3 |
| 5 | New: template creation and optional template use. The run uses an MPFB template | B4 |
| 6 | Experiments on single steps with different methods. Not planned yet | Open |

B1 to B4 are run IDs in this document. They are not the concept steps B1 to B8 of TE1.

## Requirements

TE2-R1: Each run makes the character of the phase 1 document.
Reason: Only results with the same target can be compared.

TE2-R2: The result of each run is committed.
Reason: Later runs are compared with it.

TE2-R3: The viewer runs locally in a browser. It shows a turntable 3D view, and the user can select a looped animation or a pose.
Reason: The user compares the results of the iterations with it.

TE2-R4: After phase 3, each run uses the frozen asset sheet and references. After phase 4, the frozen step outputs are also available as inputs.
Reason: A difference then comes from the changed step, not from the input.

TE2-R5: The benchmark is in the folder `benchmark/` of this repository. Only `benchmark/inputs/` and `benchmark/runs/` are committed.
Reason: The inputs and the results stay together with the suite that made them.

TE2-R6: All runs use the same working copy. A run does not read the outputs of earlier runs. Exception: an experiment on one step can name the frozen inputs to use for specific steps.
Reason: An agent that sees an old result can copy it. The comparison is then wrong.

TE2-R7: The suite commit of each run has a tag in this repository, for example `bench-B1`. (guess)
Reason: The user can repeat the run.

TE2-R8: The reviewer and the score list are frozen after phase 3. If one of them changes, score all old runs again. (guess)
Reason: Scores from different reviewers cannot be compared.

TE2-R9: The suite contains no agent and no skill for the viewer.
Reason: The viewer is a tool of this repository. Game projects do not need it.

## Folders

| Path | Content | Committed here |
|---|---|---|
| `claude/` | Suite files and `install.sh` | Yes |
| `viewer/` | Code of the web viewer (guess) | Yes |
| `benchmark/inputs/` | Frozen inputs | Yes |
| `benchmark/runs/` | Results of the runs | Yes |
| `benchmark/workspace/` | Godot project with the installed suite. It has its own local Git repository, which is never pushed | No |
| All else in `benchmark/` | Temporary files | No |

- The workspace has its own repository, because the suite needs a repository root with `project.godot` for its branches, commits, and hooks.
- `viewer/` is outside `benchmark/`, because all else in `benchmark/` is ignored.
- `.gitignore` has these lines:

```text
/benchmark/*
!/benchmark/inputs/
!/benchmark/runs/
```

- The main session can edit the suite files in this repository. The rules for game projects apply only in the workspace.

## Runs (guess)

### Steps of a run

Two sessions are necessary. The suite session works in the root of this repository. The run session works in `benchmark/workspace/`.

| Step | Work | Session |
|---|---|---|
| 1 | Tag the suite commit | Suite |
| 2 | Install the tagged suite in the workspace. Copy the inputs of the run into it. Commit there on `main` | Suite |
| 3 | Open an empty Blender scene. Start a new session with the effort of the run. The effort applies to the main session and all agents | User |
| 4 | Give the session the run ID, the inputs, and the instruction below | User |
| 5 | Run the process. The workspace has no remote, so no PR opens | Run |
| 6 | Copy the result to `benchmark/runs/<id>/`. Add it to the run index. Commit | Suite |

The story branch of a run is not merged into `main` of the workspace. `main` thus holds only the project setup, the inputs, and the story files, and each run starts from the same state.

Instruction for each run. The main session also gives it to each agent that it starts:

```text
This is run <id>. Use only these inputs: <paths>.
Do not read, search, or copy the outputs of earlier runs. These are:
- benchmark/runs/ of the suite repository
- files in benchmark/inputs/ that this run does not name
- branches, worktrees, commits, and story files of earlier runs
- files in reports/ and .blend files that this run did not make
If you see such an output, stop and report it.
```

An experiment on one step adds one line for each frozen input, for example `Step 5 uses: <path of the frozen game mesh>`.

### Frozen inputs

A frozen folder does not change. A changed input gets a new folder.

| Folder in `benchmark/inputs/` | Content | Used by |
|---|---|---|
| `phase-1/` | Design file and art file | All runs |
| `phase-3/` | Asset sheets, references | B2x, B3, B4 |
| `phase-4/` | Output of each step of B3 | Phase 6 |

### Content of `benchmark/runs/<id>/`

| Item | Content |
|---|---|
| GLB files | Character with all clips and poses, props |
| Renders | Fixed views |
| Scores | Visual scores and script numbers |
| `run.json` | Suite commit, models, effort, time and tokens for each step, tool versions, fix loops, manual help by the user |

- Store GLB files, `.blend` files, and images of `benchmark/` in Git LFS. This repository has no `.gitattributes` yet. The free GitHub limit is 10 GiB.
- `asset-reviewer` changes no file. It gives the scores in its report, and the main session writes them to the run folder.
- A failed run is also a result. Store it with the reason.
- One run for each setting can differ by chance. If a difference is small, repeat the run before you decide.

## Phases (guess)

In the tables, "suite" means a change in `claude/` by the main session of this repository.

### Phase 1: Suite move and character document

Goal: a clean repository layout, and one small, clear target for all runs.

| ID | Work | Owner |
|---|---|---|
| P1-1 | Move `.claude/`, `CLAUDE.md`, `.mcp.json`, and `install.sh` to `claude/`. Change `install.sh`: it copies the files in `claude/` to the correct places in the target project. Correct the paths in `README.md` | User |
| P1-2 | Add the `.gitignore` lines and the Git LFS types | Main session |
| P1-3 | Make the workspace: `git init -b main benchmark/workspace`, then `bash claude/install.sh benchmark/workspace` | Main session |
| P1-4 | Write the design file: who the character is, what it does, animations, poses, props | `game-designer` |
| P1-5 | Write the art file: style, colors, materials, triangle budget, texture sizes | `art-director` |
| P1-6 | Check that the two files agree | `game-designer` |
| P1-7 | Copy the accepted files to `benchmark/inputs/phase-1/` | Main session |

- Do P1-1 first. Today, `install.sh` refuses a target in the suite folder, and the suite folder is the root of this repository.
- Run `git init` before `install.sh`. The script makes no repository in a folder that is already in one.
- P1-4 to P1-6 run in the workspace.

The document stays minimal:

- About 6 animations, 2 props, and a few poses.
- The character tests the face, hands, hair, a loose cloth, rigid gear, and one asymmetric detail.
- The budgets and texture sizes are in the art file only. All runs use them.
- It is two short files that link to each other: one in `lore/game-design/` and one in `lore/art/`. The user accepted this.
- It asks for no reference images.

User: move the suite files. Answer the questions of the agents. Accept the document.

Deliverables: `claude/`, the workspace, and `benchmark/inputs/phase-1/`.

Done when:

- `claude/install.sh` installs the suite in the workspace without an error.
- The user accepted both files.
- Each animation, pose, and prop has a name and one line of intent.
- Each budget has a number.

### Phase 2: Baseline and viewer

Goal: measure the current process, and give the user a tool to compare runs.

| ID | Work | Owner |
|---|---|---|
| P2-1 | Build the viewer code. Test it with a simple GLB | General agent (Sonnet) |
| P2-2 | Design and build the UI of the viewer | General agent (Opus) |
| P2-3 | Install gdUnit4 in the workspace, and Blender with the MCP add-on | User |
| P2-4 | Write the technical limits | `tech-lead` |
| P2-5 | Plan and run the project setup story. Merge it into `main` of the workspace | `planner`, `godot-dev`, user |
| P2-6 | Start run B1. Plan the character story | `planner` |
| P2-7 | Make the character, the props, and the clips with `next-task` | `blender-artist`, review by `art-director` |
| P2-8 | Build the scene in Godot. Test it | `godot-dev`, `godot-reviewer`, `tester` |
| P2-9 | Store B1 in `benchmark/runs/B1/` | Main session |

The main session of this repository starts the two general agents. P2-4 to P2-8 run in the workspace.

The asset creation does not change. The old conventions stay. B1 uses no reference images, so that it measures the current agent.

Viewer:

| Part | Solution |
|---|---|
| Page | Static page. three.js is a local copy in `viewer/`, with its license file |
| Start | `python3 -m http.server --bind 127.0.0.1` in the root of this repository. Then open `/viewer/` |
| Data | Reads the run index `benchmark/runs/index.json` |
| Compare | Two runs side by side, with a linked camera and the same light |
| Animation | List of clips. The selected clip loops |
| Pose | List of poses. A pose is a named clip with one frame |
| Props | Shown in the hand |
| Data panel | Scores and `run.json` |

- It shows the GLB with standard PBR. It does not show Godot shaders or spring bones. Check those in Godot.

User: approve the installs. Merge the setup story. Look at B1 in the viewer.

Deliverables: `viewer/`, `benchmark/runs/B1/`, the tag `bench-B1`.

Done when:

- The viewer shows each clip, pose, and prop of the document.
- The viewer shows two entries side by side. Before B2 exists, use B1 two times.
- `run.json` of B1 is complete.
- B1 is committed.

### Phase 3: Specification, concept, validation

Goal: measure the effect of a clear input and a score.

| ID | Work | Owner |
|---|---|---|
| P3-1 | Install ComfyUI and its MCP server. Get the models SDXL and Qwen-Image-Edit 2511. Measure memory and time | User approves, main session |
| P3-2 | Add the MCP server to `claude/.mcp.json` and allow it in `claude/settings.json` | Main session, user |
| P3-3 | Add the skills `asset-spec` and `asset-concept`, and the agent `concept-artist` | Suite |
| P3-4 | Add the skill `asset-review`, the agent `asset-reviewer`, and the score list | Suite |
| P3-5 | Add scripts: fixed renders, overlay, silhouette score, checks for mesh, UVs, and budgets | Suite |
| P3-6 | Change `art-director` and `write-requirements-doc`: a reference image can come from any source. Today, the user must find each image | Suite |
| P3-7 | Change `blender-artist`: it reads the asset sheet and the references. Its method does not change | Suite |
| P3-8 | Calibrate the reviewer with good and bad examples. Freeze it | `asset-reviewer`, user |
| P3-9 | Run B2 with default effort: asset sheets (character and props), concept parts A and B of TE1, 3D creation, validation | Agents of TE1 |
| P3-10 | Freeze the asset sheets and references in `benchmark/inputs/phase-3/` | Main session |
| P3-11 | Run B2x with `xhigh` effort: 3D creation and validation from the frozen inputs | `blender-artist`, `godot-dev`, `asset-reviewer` |
| P3-12 | Make the fixed renders of B1. Score B1 with the same reviewer and references | `asset-reviewer` |
| P3-13 | Store the results. Compare B1, B2, and B2x | Main session, user |

- The user accepted that B2x uses the inputs of B2. Only the 3D creation and the validation differ.
- The source of the mood board images is not relevant.
- B1 did not see the references. Its score for "match to concept" is thus only information.
- If the validation fails, the normal limit of three fix loops applies. `run.json` records the number.

User: approve the installs. Approve the asset sheets and each concept gate. Check the calibration. Compare the runs.

Deliverables: the skills, agents, and scripts above, `benchmark/inputs/phase-3/`, `benchmark/runs/B2/`, `benchmark/runs/B2x/`, scores for B1.

Done when:

- The user approved the asset sheets and the reference sheets.
- B1, B2, and B2x have scores from the same reviewer.
- The viewer shows all three runs.

### Phase 4: Full pipeline

Goal: measure all steps of TE1 without a template.

| ID | Work | Owner |
|---|---|---|
| P4-1 | Change the Blender and 3D model conventions as TE1 says | Suite |
| P4-2 | Install StableGen, QRemeshify, and Instant Meshes. Check the licenses | User approves, main session |
| P4-3 | Review the code of the Kimodo port. Then install it and measure the memory | `tech-lead`, user approves |
| P4-4 | Add `asset-shape`, `asset-mesh`, `asset-uv`, `asset-bake`, `asset-texture`, one at a time | Suite |
| P4-5 | Add the agent `blender-animator`, then `asset-rig` and `asset-animate`, one at a time | Suite |
| P4-6 | Add `asset-godot`, then `asset-pipeline` | Suite |
| P4-7 | Change `claude/install.sh` and `README.md` for the new tools | Suite |
| P4-8 | Run B3 with default effort and the inputs of `phase-3/` | Agents of TE1 |
| P4-9 | Freeze each step output in `benchmark/inputs/phase-4/`. Store B3 | Main session |
| P4-10 | Compare B3 with B1, B2, and B2x | User |

- Build the skills in step order. Test each skill with the output of the step before it. When B3 is complete, its outputs are the frozen inputs.
- Default shape method: build the parts with primitives and the skin modifier, remesh, and fit them to the silhouettes. The point-cloud idea of the user waits for phase 6.
- The retopology without a template can fail. Record the failure. Do not hide it with manual work.

User: approve the installs. Approve the result of each new skill. Compare the runs.

Deliverables: 9 skills, `blender-animator`, `benchmark/inputs/phase-4/`, `benchmark/runs/B3/`.

Done when:

- Each step of TE1 has a skill, and each skill ran one time in B3.
- Each step output is frozen, or its failure is recorded.
- B3 has scores and is in the viewer.

### Phase 5: Templates

Goal: measure the effect of a template.

| ID | Work | Owner |
|---|---|---|
| P5-1 | Install MPFB. Check the license of the body, eyes, and teeth | User approves, `tech-lead` |
| P5-2 | Add the skill `asset-template` with the guided mode | Suite |
| P5-3 | Change `asset-pipeline`: it selects a template or no template from the asset sheet | Suite |
| P5-4 | Make one human template from the MPFB body, eyes, and teeth | `blender-artist`, `blender-animator`, user |
| P5-5 | Run B4 with default effort, the inputs of `phase-3/`, and the template | Agents of TE1 |
| P5-6 | Check that the pipeline still works without a template | `asset-reviewer` |
| P5-7 | Store B4. Compare it with all runs | Main session, user |

- The guided mode stops after each step. The user reviews in detail. The direction of the user goes into the skill of that step.
- The template replaces the body mesh, its UVs, and its rig. B4 thus cannot use the frozen outputs of B3 for these steps. It uses only the asset sheets and references.
- The frozen asset sheet does not change. The run gives the template name in a separate setting, and `run.json` records it.
- The direction of the user also changes the skills. B4 thus measures the template and the better skills together. The user accepted this.

User: review each step of the template in detail. Compare the runs.

Deliverables: `asset-template`, one human template, `benchmark/runs/B4/`.

Done when:

- The user approved the template.
- B4 has scores and is in the viewer.
- One run without a template completes all steps.

### Phase 6: Experiments

Not planned yet. The first ideas are the shape experiments in TE1, and an overpaint with ChatGPT that the user does by hand.

## Risks (guess)

| Risk | Action |
|---|---|
| 32 GB of memory is not sufficient for a tool | Measure in P3-1 and P4-3, before the skill depends on the tool |
| The reviewer gives wrong scores | Calibrate it. The user looks at the runs in the viewer |
| `asset-shape` or `asset-mesh` fails for a character without a template | Record it. Phase 5 still gives a result |
| A run reads an old output, because the working copy is the same | Give the instruction to each agent. The reviewer checks for copied parts. Do an affected run again |
| Git LFS is larger than 10 GiB, or each clone of the suite downloads all runs | Keep `.blend` files only for frozen step outputs. Clone with `GIT_LFS_SKIP_SMUDGE=1` when the runs are not necessary |
| The workspace is only local and gets lost | The inputs and results are in this repository. Make the workspace and the setup story again |
| Claude Code also reads a `CLAUDE.md` in a parent folder, so a file in the root of this repository changes the runs | Keep the root free of `CLAUDE.md`, or do not change it between runs |
