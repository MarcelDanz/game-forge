# TE2: 3D asset roadmap

Status: draft
Serves: TE1
Related: TE1, `install.sh`, `.claude/rules/security-conventions.md`

This document is a plan. Nothing in it is built.
`(guess)` marks a statement that the user did not give. On a heading, it applies to the full section, also to the sections below it.

## Goal

Build the pipeline of TE1 in iterations. Each iteration makes the same character. The user compares the results side by side and sees which change makes the quality better.

## Order

The user set this order.

| Phase | Content | Run |
|---|---|---|
| 1 | One minimal design and art-style document for one full character, with its animations, props, and items. Current process. It is not the asset sheet | None |
| 2 | The full character, made with the current process. A local web viewer. The result is the first committed benchmark | B1 |
| 3 | New: asset sheet, concept, and validation with a score. The 3D creation stays the current one. The asset sheets and references are frozen | B2 (default effort), B2x (`xhigh` effort) |
| 4 | New: all other steps of TE1. The run uses the frozen inputs of phase 3. Each step output is frozen for later iterations | B3 |
| 5 | New: template creation and optional template use. The run uses an MPFB template | B4 |
| 6 | Experiments on single steps with different methods. Not planned yet | None |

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

TE2-R5: The benchmark is a game project in a separate repository, for example the sibling folder `claude-game-forge-benchmark`. (guess)
Reason: `install.sh` refuses a target in the suite folder. It also removes all files in `.claude/` of the target that the suite does not have.

TE2-R6: Each run starts in a new clone with no result of an earlier run, and with an empty Blender scene. (guess)
Reason: An agent that sees an old result can copy it. The comparison is then wrong.

TE2-R7: The suite commit of each run has a tag, for example `bench-B1`. (guess)
Reason: The user can repeat the run.

TE2-R8: The reviewer and the score list are frozen after phase 3. If one of them changes, score all old runs again. (guess)
Reason: Scores from different reviewers cannot be compared.

## Runs (guess)

### Steps of a run

1. Tag the suite commit.
2. Make a shallow clone of the benchmark repository at the input tag, in a new folder. Make the branch `main` there and remove the remote.
3. Install the tagged suite. Commit on `main` of the clone.
4. Set the effort of the session. The effort applies to the main session and all agents.
5. Run the process. The clone has no remote, so no PR opens. The user merges the story branch in the clone.
6. Copy the result to `runs/<id>/` of the benchmark repository. Add it to the run index. Commit.

The inputs are on the branch `input`, which has no `runs/` folder. The results are on `main`.

| Input tag | Content | Used by |
|---|---|---|
| `input-1` | Phase 1 document, project setup | B1, B2 |
| `input-2` | `input-1`, asset sheets, references | B2x, B3, B4 |
| `input-3` | `input-2`, output of each step of B3 | Phase 6 |

### Content of `runs/<id>/`

| Item | Content |
|---|---|
| GLB files | Character with all clips and poses, props |
| Renders | Fixed views |
| Scores | Visual scores and script numbers |
| `run.json` | Suite commit, models, effort, time and tokens for each step, tool versions, fix loops, manual help by the user |

- Store GLB files and images in Git LFS. The free GitHub limit is 10 GiB.
- `tool-dev` commits the run folder. `asset-reviewer` changes no file and gives the scores in its report.
- A failed run is also a result. Store it with the reason.
- One run for each setting can differ by chance. If a difference is small, repeat the run before you decide.

## Phases (guess)

The suite folder has no owner agent today. In the tables, "suite" means a change in the suite repository by the main session, as in the earlier suite commits. See "Open questions".

### Phase 1: Character document

Goal: one small, clear target for all runs.

| ID | Work | Owner |
|---|---|---|
| P1-1 | Create the benchmark repository. Install the suite | User, main session |
| P1-2 | Write the design part: who the character is, what it does, animations, poses, props | `game-designer` |
| P1-3 | Write the art part: style, colors, materials, triangle budget, texture sizes | `art-director` |
| P1-4 | Check that the two parts agree | `game-designer` |

The document stays minimal:

- About 6 animations, 2 props, and a few poses.
- The character tests the face, hands, hair, a loose cloth, rigid gear, and one asymmetric detail.
- The budgets and texture sizes are in the art part only. All runs use them.
- The owners have different folders. "Unified" thus means two short files that link to each other: one in `lore/game-design/` and one in `lore/art/`.
- It asks for no reference images.

User: answer the questions of the agents. Accept the document.

Deliverables: the benchmark repository, and the accepted document.

Done when:

- The user accepted both parts.
- Each animation, pose, and prop has a name and one line of intent.
- Each budget has a number.

### Phase 2: Baseline and viewer

Goal: measure the current process, and give the user a tool to compare runs.

| ID | Work | Owner |
|---|---|---|
| P2-1 | Add the agent `tool-dev`. It owns the viewer. No current agent owns web code | Suite |
| P2-2 | Build the skill `asset-viewer`. Test it with a simple GLB | `tool-dev` |
| P2-3 | Install gdUnit4, Blender, and the MCP add-on | User |
| P2-4 | Write the technical limits | `tech-lead` |
| P2-5 | Plan and run the project setup story. Then set the tag `input-1` | `planner`, `godot-dev` |
| P2-6 | Start run B1. Plan the character story in the clone | `planner` |
| P2-7 | Make the character, the props, and the clips with `next-task` | `blender-artist`, review by `art-director` |
| P2-8 | Build the scene in Godot. Test it | `godot-dev`, `godot-reviewer`, `tester` |
| P2-9 | Store B1 in `runs/B1/` | `tool-dev` |

The asset creation does not change. The old conventions stay. B1 uses no reference images, so that it measures the current agent.

Viewer:

| Part | Solution |
|---|---|
| Page | Static page. three.js is a local copy in the skill, with its license file |
| Start | `python3 -m http.server`, bound to `127.0.0.1` |
| Data | Reads the run index in `runs/` |
| Compare | Two runs side by side, with a linked camera and the same light |
| Animation | List of clips. The selected clip loops |
| Pose | List of poses. A pose is a named clip with one frame |
| Props | Shown in the hand |
| Data panel | Scores and `run.json` |

- The viewer is in a suite skill, so that games can also use it.
- It shows the GLB with standard PBR. It does not show Godot shaders or spring bones. Check those in Godot.

User: approve the installs. Merge the stories. Look at B1 in the viewer.

Deliverables: `tool-dev`, `asset-viewer`, `runs/B1/`, the tag `bench-B1`.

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
| P3-2 | Allow the MCP server in `.claude/settings.json` | User |
| P3-3 | Add the skills `asset-spec` and `asset-concept`, and the agent `concept-artist` | Suite |
| P3-4 | Add the skill `asset-review`, the agent `asset-reviewer`, and the score list | Suite |
| P3-5 | Add scripts: fixed renders, overlay, silhouette score, checks for mesh, UVs, and budgets | Suite |
| P3-6 | Change `art-director` and `write-requirements-doc`: AI can make the reference images. Today, the user must find them | Suite |
| P3-7 | Change `blender-artist`: it reads the asset sheet and the references. Its method does not change | Suite |
| P3-8 | Calibrate the reviewer with good and bad examples. Freeze it | `asset-reviewer`, user |
| P3-9 | Run B2 with default effort: asset sheets (character and props), concept parts A and B of TE1, 3D creation, validation | Agents of TE1 |
| P3-10 | Freeze the asset sheets and references. Set the tag `input-2` | Main session |
| P3-11 | Run B2x with `xhigh` effort: 3D creation and validation from the frozen inputs | `blender-artist`, `godot-dev`, `asset-reviewer` |
| P3-12 | Make the fixed renders of B1. Score B1 with the same reviewer and references | `asset-reviewer` |
| P3-13 | Store the results. Compare B1, B2, and B2x | `tool-dev`, user |

- The mood board uses images that AI makes.
- B1 did not see the references. Its score for "match to concept" is thus only information.
- If the validation fails, the normal limit of three fix loops applies. `run.json` records the number.

User: approve the installs. Approve the asset sheets and each concept gate. Check the calibration. Compare the runs.

Deliverables: the skills, agents, and scripts above, `input-2`, `runs/B2/`, `runs/B2x/`, scores for B1.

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
| P4-7 | Change `install.sh` and `README` for the new tools | Suite |
| P4-8 | Run B3 with default effort and the inputs of `input-2` | Agents of TE1 |
| P4-9 | Freeze each step output. Set the tag `input-3`. Store B3 | `tool-dev`, main session |
| P4-10 | Compare B3 with B1, B2, and B2x | User |

- Build the skills in step order. Test each skill with the output of the step before it. When B3 is complete, its outputs are the frozen inputs.
- Default shape method: build the parts with primitives and the skin modifier, remesh, and fit them to the silhouettes. The point-cloud idea of the user waits for phase 6.
- The retopology without a template can fail. Record the failure. Do not hide it with manual work.

User: approve the installs. Approve the result of each new skill. Compare the runs.

Deliverables: 9 skills, `blender-animator`, `input-3`, `runs/B3/`.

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
| P5-5 | Run B4 with default effort, the inputs of `input-2`, and the template | Agents of TE1 |
| P5-6 | Check that the pipeline still works without a template | `asset-reviewer` |
| P5-7 | Store B4. Compare it with all runs | `tool-dev`, user |

- The guided mode stops after each step. The user reviews in detail. The direction of the user goes into the skill of that step.
- The template replaces the body mesh, its UVs, and its rig. B4 thus cannot use the frozen outputs of B3 for these steps. It uses only the asset sheets and references.
- The frozen asset sheet does not change. The run gives the template name in a separate setting, and `run.json` records it.
- The direction of the user also changes the skills. B4 thus measures the template and the better skills together.

User: review each step of the template in detail. Compare the runs.

Deliverables: `asset-template`, one human template, `runs/B4/`.

Done when:

- The user approved the template.
- B4 has scores and is in the viewer.
- One run without a template completes all steps.

### Phase 6: Experiments

Not planned yet. TE1 lists the first ideas in "Shape experiments".

## Risks (guess)

| Risk | Action |
|---|---|
| 32 GB of memory is not sufficient for a tool | Measure in P3-1 and P4-3, before the skill depends on the tool |
| The reviewer gives wrong scores | Calibrate it. The user looks at the runs in the viewer |
| `asset-shape` or `asset-mesh` fails for a character without a template | Record it. Phase 5 still gives a result |
| The repository is larger than 10 GiB | Keep `.blend` files only for frozen step outputs |
| The mood board from AI images looks generic | The user approves it before the style tests |

## Open questions

1. Can the pipeline use ChatGPT for overpaint? Security rule 2 forbids sending project content to a website. Options: ComfyUI only (recommended), a manual step by the user, or a rule change by the user.
2. Does B2x use the frozen asset sheets and references of B2? Options: yes, so that only the 3D creation and the validation differ (recommended), or no, so that `xhigh` also makes its own inputs. The second option measures the full process, but the targets are different.
3. Is a mood board from AI images only correct, or does the user also want to give images?
4. Is the new agent `tool-dev` accepted?
5. Is a separate repository for the benchmark accepted? Is it private on GitHub, or only local?
6. Who changes the suite files? Options: the main session as before (recommended for now), or a new agent. The rule in `orchestration-conventions.md` says that the main session never edits project files.
