# TE2: 3D asset roadmap

Status: draft
Serves: TE1
Related: TE1, `claude/install.sh`

This document is a plan. Only the move of the suite files (P1-1) is done.
`(guess)` marks a statement that the user did not give. On a heading, it applies to the full section, also to the sections below it.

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
| 5 | New: template creation and optional template use | B4 (MPFB template), B5 (no template) |
| 6 | Experiments on single steps with different methods. Not planned yet | Open |

B1 to B5 are run IDs in this document. They are not the concept steps B1 to B8 of TE1.

## Requirements

TE2-R1: Each run makes the character of the phase 1 document.
Reason: Only results with the same target can be compared.

TE2-R2: Only the result of a run that passes its review is kept and committed.
Reason: A process that cannot make adequate quality is not worth keeping. The user then knows that it is not better.

TE2-R3: The viewer runs locally in a browser. It shows a turntable 3D view, and the user can select a looped animation or a pose.
Reason: The user compares the results of the iterations with it.

TE2-R4: After phase 3, each run uses the frozen asset sheets and references. After phase 4, the frozen step outputs are also available as inputs.
Reason: A difference then comes from the changed step, not from the input.

TE2-R5: The benchmark is in the folder `benchmark/` of this repository. Only `benchmark/inputs/` and `benchmark/runs/` are committed.
Reason: The inputs and the results stay together with the suite that made them.

TE2-R6: All runs use the same working copy. It is cleaned after each run. A run does not read the outputs of earlier runs. Exception: an experiment on one step can name the frozen inputs to use for specific steps.
Reason: An agent that sees an old result can copy it. The comparison is then wrong.

TE2-R7: The suite commit of each stored run has a tag in this repository, for example `bench-B1`. (guess)
Reason: The user can repeat the run.

TE2-R8: "Frozen" applies only to the products that one pipeline step gives to the next step, such as the asset sheet and the reference images. The reviewer, its lists, and its effort are not frozen.
Reason: The reviewer is a part of the process that a run tests.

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

- The workspace has its own repository, because the suite needs a repository root with `project.godot` for its branches, commits, and hooks. `install.sh` makes this repository.
- The workspace is in the main checkout of this repository, not in a worktree.
- `viewer/` is outside `benchmark/`, because all else in `benchmark/` is ignored.
- The main session can edit the suite files in this repository. The rules for game projects apply only in the workspace.

## Sessions

| Session | Folder | Work |
|---|---|---|
| Suite | Root of this repository | Suite changes, viewer, installation, clean-up, storage of results and inputs |
| Run | `benchmark/workspace/` | Documents of the test game, project setup, and one benchmark run. Each run has a new session |
| Score | `benchmark/workspace/` | Scores a stored result. New session |

The tables below use these names. "User" in the session column means work outside a session.

## Runs (guess)

### Steps of a run

| Step | Work | Session |
|---|---|---|
| 1 | Commit the suite changes. Set the tag `bench-<id>`. Check that `git status --porcelain claude/` is empty and that `claude/` is equal to the tag, because `install.sh` copies the files on the disk | Suite |
| 2 | Clean the workspace. See "Clean state" | Suite |
| 3 | Install the suite in the workspace. Commit there on `main` | Suite |
| 4 | Copy the inputs of the run into the workspace. Commit there on `main` | Suite |
| 5 | Open an empty Blender scene. Start the run session with the correct effort. Give it the run ID, the inputs, and the instruction below | User |
| 6 | Run the process with the normal fix loops and attempts of `next-task`. Stop when all reviews pass, before `story.sh finish`. The workspace has no remote, so skip the push and the PR | Run |
| 7 | If the run passed: copy the result from the story worktree to `benchmark/runs/<id>/`, write `run.json`, add the run to the index, and commit | Suite |
| 8 | If the run did not pass after three attempts: store nothing and delete the tag | Suite |
| 9 | Clean the workspace | Suite |

Do step 7 before each clean-up. The renders are in `reports/`, which Git ignores, and `story.sh finish` removes the worktree with them.

### Clean state

The tag `clean` in the workspace marks the state after the project setup story of phase 2. It holds the suite, gdUnit4, the documents of phases 1 and 2, and the empty Godot project. To clean:

1. Close the run session and the Blender file.
2. Remove all story worktrees and all branches except `main`.
3. Reset `main` to the tag `clean`.
4. Delete all files that Git does not track, also the ignored files.

Turn off the auto memory in each run and score session with `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1`. Claude Code keeps this memory for each repository in the home folder, so the clean-up does not remove it ([source](https://code.claude.com/docs/en/memory)).

### Effort

| Run | Start of the session in `benchmark/workspace/` |
|---|---|
| Default | `env -u CLAUDE_CODE_EFFORT_LEVEL CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude` |
| B2x | `CLAUDE_CODE_EFFORT_LEVEL=xhigh CLAUDE_CODE_DISABLE_AUTO_MEMORY=1 claude` |

With the variable, each agent runs at `xhigh`. Without it, a subagent on a different model does not get the effort of the session ([source](https://code.claude.com/docs/en/model-config)).

### Instruction

The main session of the run also gives this text to each agent that it starts:

```text
This is run <id>. Use only these inputs: <paths>.
Do not read, search, or copy the outputs of earlier runs. These are:
- benchmark/runs/ of the suite repository
- files in benchmark/inputs/ that this run does not name
- .blend files and renders that this run did not make and does not name as an input
If you see such an output, stop and report it.
Stop when all reviews pass. Do not run story.sh finish. Do not delete reports/.
Report the fix loops and the attempts for each task.
```

An experiment on one step adds one line for each frozen input, for example `Step 5 uses: <path of the frozen game mesh>`.

### Score of a stored result

1. Clean the workspace. Install the current suite.
2. Copy the stored result and the references into the workspace.
3. Start the score session. `asset-reviewer` uses the final list of TE1.
4. The suite session writes the scores to `benchmark/runs/<id>/`. Then it cleans the workspace.

### Frozen inputs

A frozen folder does not change. A changed input gets a new folder.

| Folder in `benchmark/inputs/` | Content | Used by |
|---|---|---|
| `phase-1/` | Design file and art file | All runs |
| `phase-2/` | Technical document | All runs |
| `phase-3/` | Style guide, asset sheets, references | B2x, B3, B4, B5 |
| `phase-4/` | Output of each step of B3 | Phase 6 |

### Content of `benchmark/runs/<id>/`

| Item | Content |
|---|---|
| GLB files | Character with all clips and poses, props |
| Renders | Fixed views |
| Scores | Scores and numbers of the final list |
| `run.json` | See the table below |

| Field of `run.json` | Source |
|---|---|
| Suite commit | The tag `bench-<id>` |
| Input folders, template | The start text of the run |
| Models | `Agent-Model` footers of the commits in the workspace |
| Effort | The start command of the session |
| Time | Commit times of the run. For each step: the status commits of its task |
| Tokens | Usage display of the run session. Values for each step are often not available |
| Tool versions | Version output of Claude Code, Godot, Blender, and ComfyUI |
| Fix loops, attempts | Report of the run session |
| Manual help | The user |

- The suite session writes `run.json`. Write "not available" when a source has no value. Do not guess.
- Store GLB files, `.blend` files, and images of `benchmark/` in Git LFS. The free GitHub limit is 10 GiB.
- `asset-reviewer` changes no file. It gives the scores in its report.
- One run for each setting can differ by chance. If a difference is small, repeat the run before you decide.

## Phases (guess)

In the owner column, "main session" is the main session of the named session.

### Phase 1: Suite move and character document

Goal: a clean repository layout, and one small, clear target for all runs.

The branch `docs/3d-asset-pipeline` is merged into `main` before P1-2 starts.

| ID | Work | Session | Owner |
|---|---|---|---|
| P1-1 | Done (commit `c7f138a`): move the suite files to `claude/` | Suite | Main session |
| P1-2 | Add the Git LFS types for `benchmark/`. Commit | Suite | Main session |
| P1-3 | Run `bash claude/install.sh benchmark/workspace` in the main checkout. Commit in the workspace on `main` | Suite | Main session |
| P1-4 | Write the design file: who the character is, what it does, animations, poses, props. Commit | Run | `game-designer` |
| P1-5 | Write the art file: style, colors, materials, triangle budget, texture sizes, export format. Commit | Run | `art-director` |
| P1-6 | Check that the two files agree | Run | `game-designer` |
| P1-7 | Copy the accepted files to `benchmark/inputs/phase-1/`. Commit | Suite | Main session |

The document stays minimal:

- About 6 animations, 2 props, and a few poses.
- The character tests the face, hands, hair, a loose cloth, rigid gear, and one asymmetric detail.
- The art file is the source of the budgets and texture sizes. All runs use them.
- It is two short files that link to each other: one in `lore/game-design/` and one in `lore/art/`. The user accepted this.
- It asks for no reference images.

The art file has this export format, so that each run gives the same files to the viewer:

| Item | Format |
|---|---|
| Character file | `character.glb`, with all clips and poses |
| Prop files | `prop_<name>.glb`. The origin is at the grip |
| Looped clip | `<name>-loop` |
| Other clip | `<name>` |
| Pose | `pose_<name>`, a clip with one frame |
| Hand bones | `LeftHand` and `RightHand`. The names have no dot, because the three.js loader removes dots |
| Prop in the hand | One line for each prop: the hand, and the clips that show it. The axes of the prop are equal to the axes of the hand bone |
| Scale | 1 unit is 1 m |
| Front | -Y in Blender, +Z in the GLB |

User: merge the branch. Answer the questions of the agents. Accept the document.

Deliverables: the workspace and `benchmark/inputs/phase-1/`.

Done when:

- `claude/install.sh` installs the suite in the workspace without an error.
- The user accepted both files.
- Each animation, pose, and prop has a name and one line of intent.
- Each budget and each line of the export format has a value.

### Phase 2: Baseline and viewer

Goal: measure the current process, and give the user a tool to compare runs.

| ID | Work | Session | Owner |
|---|---|---|---|
| P2-1 | Build the viewer code. Test it with a simple GLB in the export format. Commit | Suite | General agent (Sonnet) |
| P2-2 | Design and build the UI of the viewer. Commit | Suite | General agent (Opus) |
| P2-3 | Install gdUnit4 in the workspace and commit it there. Install Blender and the MCP add-on | User | User |
| P2-4 | Write the technical limits. Commit | Run | `tech-lead` |
| P2-5 | Plan and run the project setup story. Merge it into `main` of the workspace | Run | `planner`, `godot-dev`, user |
| P2-6 | Copy the technical document to `benchmark/inputs/phase-2/`. Commit. Set the tag `clean` in the workspace | Suite | Main session |
| P2-7 | Run B1, story plan | Run | `planner` |
| P2-8 | Run B1, character, props, and clips | Run | `blender-artist`, review by `art-director` |
| P2-9 | Run B1, scene in Godot and tests | Run | `godot-dev`, `godot-reviewer`, `tester` |
| P2-10 | Store B1 in `benchmark/runs/B1/`. Commit | Suite | Main session |

P2-7 to P2-9 are step 6 of "Steps of a run". The other steps also apply.

The asset creation does not change. The old conventions stay. B1 uses no reference images, so that it measures the current agent.

Viewer:

| Part | Solution |
|---|---|
| Page | Static page. three.js is a local copy in `viewer/`, with its license file |
| Start | `python3 -m http.server --bind 127.0.0.1` in the root of this repository. Then open `/viewer/` |
| Data | Reads the run index `benchmark/runs/index.json` |
| Compare | Two runs side by side, with a linked camera and the same light |
| Animation | List of clips. The selected clip loops |
| Pose | List of the clips with the prefix `pose_` |
| Props | Shown in the hand, as the export format says |
| Data panel | Scores and `run.json` |

- It shows the GLB with standard PBR. It does not show Godot shaders or spring bones. Check those in Godot.

User: approve the installs. Merge the setup story. Look at B1 in the viewer.

Deliverables: `viewer/`, `benchmark/inputs/phase-2/`, `benchmark/runs/B1/`, the tag `bench-B1`.

Done when:

- The viewer shows each clip, pose, and prop of the document.
- The viewer shows two entries side by side. Before B2 exists, use B1 two times.
- `run.json` of B1 has a value or "not available" in each field.
- B1 is committed.

### Phase 3: Specification, concept, validation

Goal: measure the effect of a clear input and a score.

| ID | Work | Session | Owner |
|---|---|---|---|
| P3-1 | Install ComfyUI and its MCP server. Get the models SDXL and Qwen-Image-Edit 2511 | Suite | Main session, user approves |
| P3-2 | Add the MCP server to `claude/.mcp.json` and allow it in `claude/settings.json` | Suite | Main session, user |
| P3-3 | Add the skills `asset-spec` and `asset-concept` with their step lists, and the agent `concept-artist` | Suite | Main session |
| P3-4 | Add the skill `asset-review` with the final list of TE1, and the agent `asset-reviewer` | Suite | Main session |
| P3-5 | Add scripts: fixed renders, overlay, silhouette score, checks for mesh, UVs, and budgets | Suite | Main session |
| P3-6 | Add the skill `asset-pipeline` with only these steps: specification, concept, current 3D creation, validation | Suite | Main session |
| P3-7 | Change `art-director` and `write-requirements-doc`: a reference image can come from any source, and `assets.md` is the index of the asset sheets | Suite | Main session |
| P3-8 | Change `blender-artist`: it reads the asset sheet and the references. Its method does not change | Suite | Main session |
| P3-9 | Calibrate the reviewer with good and bad examples | Score | `asset-reviewer`, user |
| P3-10 | Run B2 with default effort, first part: asset sheets (character and props), concept parts A and B | Run | `art-director`, `concept-artist`, `asset-reviewer`, user |
| P3-11 | Freeze the approved style guide, asset sheets, and references in `benchmark/inputs/phase-3/`. Commit | Suite | Main session |
| P3-12 | Run B2, second part: 3D creation, Godot scene, validation. Store B2 | Run, Suite | `blender-artist`, `godot-dev`, `asset-reviewer` |
| P3-13 | Run B2x with `xhigh` effort: 3D creation, Godot scene, validation, from the frozen inputs. Store B2x | Run, Suite | `blender-artist`, `godot-dev`, `asset-reviewer` |
| P3-14 | Score B1 one time. Make its fixed renders first | Score | `asset-reviewer` |
| P3-15 | Compare B1, B2, and B2x | User | User |

- The asset sheets, the style guide, and the references are documents. The run commits them on `main` of the workspace before the 3D story starts, so a new attempt of the story does not delete them.
- The approved inputs stay frozen when the 3D creation of B2 fails later. They passed their own review.
- Concept part A runs only in B2, because its character is the first asset of the style. It changes the art direction. The style difference between B1 and B2 is a part of the measured improvement.
- The user accepted that B2x uses the inputs of B2. Only the 3D creation and the validation differ.
- The source of the mood board images is not relevant.
- B1 did not see the references. Its score for the criterion "Concept" is thus only information. B1 stays stored with each score.

User: approve the installs. Approve the asset sheets and each concept gate. Check the calibration. Compare the runs.

Deliverables: the skills, agents, and scripts above, `benchmark/inputs/phase-3/`, `benchmark/runs/B2/`, `benchmark/runs/B2x/`, scores for B1.

Done when:

- The user approved the style guide, the asset sheets, and the reference sheets.
- B2 and B2x each passed and are stored, or failed after three attempts.
- B1 has scores.
- The viewer shows all stored runs.

### Phase 4: Full pipeline

Goal: measure all steps of TE1 without a template.

| ID | Work | Session | Owner |
|---|---|---|---|
| P4-1 | Change the Blender and 3D model conventions and the texture examples in `art-director`, as TE1 says | Suite | Main session |
| P4-2 | Install StableGen, QRemeshify, and Instant Meshes. Check the licenses | Suite | Main session, user approves |
| P4-3 | Review the code of the Kimodo port and the license of its weights. Then install it | Suite | Main session, user approves |
| P4-4 | Add `asset-shape`, `asset-mesh`, `asset-uv`, `asset-bake`, `asset-texture`, one at a time | Suite | Main session |
| P4-5 | Add the agent `blender-animator`, then `asset-rig` and `asset-animate`, one at a time | Suite | Main session |
| P4-6 | Add `asset-godot` | Suite | Main session |
| P4-7 | Change `claude/install.sh` and `README.md` for the new tools | Suite | Main session |
| P4-8 | Run B3 with default effort and the inputs of `phase-3/`. Store B3 | Run, Suite | Agents of steps 3 to 11 of TE1 |
| P4-9 | Freeze each step output of B3 in `benchmark/inputs/phase-4/`. Commit | Suite | Main session |
| P4-10 | Compare B3 with the stored runs | User | User |

- Build the skills in step order. Each new skill brings its step list and goes into `asset-pipeline` at once. The new steps replace the current 3D creation part by part.
- Test each skill with the output of the step before it, in a run session. The user can also ask for a full benchmark run after one new step, to measure its effect alone.
- Default shape method: build the parts with primitives and the skin modifier, remesh, and fit them to the silhouettes. The point-cloud idea of the user waits for phase 6.
- The retopology without a template can fail. Do not hide it with manual work. B3 then does not pass, and `phase-4/` gets only the outputs of the steps that passed their own review.

User: approve the installs. Approve the result of each new skill. Compare the runs.

Deliverables: 8 skills, the full `asset-pipeline`, `blender-animator`, `benchmark/inputs/phase-4/`, `benchmark/runs/B3/`.

Done when:

- Each step of TE1 has a skill, and `asset-pipeline` runs all steps.
- B3 passed and is stored, or failed after three attempts.
- Each step output that passed its review is frozen.

### Phase 5: Templates

Goal: measure the effect of a template.

| ID | Work | Session | Owner |
|---|---|---|---|
| P5-1 | Install MPFB. Check the license of the body, eyes, and teeth | Suite | Main session, user approves |
| P5-2 | Add the skill `asset-template` with the guided mode | Suite | Main session |
| P5-3 | Change `asset-pipeline`: it selects the template in this order: the setting of the run, the field `template` of the asset sheet, no template | Suite | Main session |
| P5-4 | Make one human template from the MPFB body, eyes, and teeth | Run | `blender-artist`, `blender-animator`, user |
| P5-5 | Copy the template and the direction of the user into `claude/`. Add the template files to Git LFS. Commit | Suite | Main session |
| P5-6 | Run B4 with default effort, the inputs of `phase-3/`, and the setting `template: human`. Store B4 | Run, Suite | Agents of steps 3 to 11 of TE1 |
| P5-7 | Run B5 with the same suite, effort, and inputs, and the setting `template: none`. Store B5 | Run, Suite | Agents of steps 3 to 11 of TE1 |
| P5-8 | Compare B4 and B5 with the stored runs | User | User |

- The guided mode stops after each step. The user reviews in detail. The direction of the user goes into the skill of that step.
- The template is in the folder of `asset-template`, so that `install.sh` copies it.
- The template replaces the body mesh, its UVs, and its rig. B4 thus cannot use the frozen outputs of B3 for these steps. It uses only the frozen style guide, asset sheets, and references.
- The frozen asset sheet does not change. The setting of the run overrides its field.
- The direction of the user also changes the skills. B4 thus measures the template and the better skills together. The user accepted this. B5 uses the same skills and shows that the pipeline still works without a template.

User: review each step of the template in detail. Compare the runs.

Deliverables: `asset-template`, one human template, `benchmark/runs/B4/`, `benchmark/runs/B5/`.

Done when:

- The user approved the template.
- B4 and B5 each passed and are stored, or failed after three attempts.

### Phase 6: Experiments

Not planned yet. The first ideas are the shape experiments in TE1, and an overpaint with ChatGPT that the user does by hand.

## Risks (guess)

| Risk | Action |
|---|---|
| A tool does not run well on the Mac | The benchmark shows it. Then select a smaller model or a different tool |
| The reviewer gives wrong scores | Calibrate it. The user looks at the runs in the viewer |
| `asset-shape` or `asset-mesh` fails for a character without a template | B3 and B5 do not pass. B4 can still pass |
| A run reads an old output | Clean the workspace, turn off the auto memory, and give the instruction to each agent. Do an affected run again |
| Git LFS is larger than 10 GiB, or each clone of the suite downloads all runs | Keep `.blend` files only for frozen step outputs and templates. Clone with `GIT_LFS_SKIP_SMUDGE=1` when the runs are not necessary |
| The workspace is only local and gets lost | The inputs and results are in this repository. Make the workspace and the setup story again |
| Claude Code also reads a `CLAUDE.md` in a parent folder, so a file in the root of this repository changes the runs | Keep the root free of `CLAUDE.md` |
