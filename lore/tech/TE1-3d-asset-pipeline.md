# TE1: 3D asset pipeline

Status: draft
Serves: the suite itself (no design document exists)
Related: `claude/conventions/blender-conventions.md`, `claude/conventions/3d-model-conventions.md`, TE2 (roadmap)

This document is a plan. Nothing in it is built or tested. The user accepted the decisions and the criteria. The document stays `draft` until the unverified assumptions are checked.

## Goal

The suite makes 3D assets at AAA level. AI does all the work. The user reviews and approves. The first case is the main character of a game.

The current results of `blender-artist` have low quality for these reasons:

- No concept step and no reference images exist.
- No high-poly, retopology, or bake steps exist.
- The conventions ask for the "fewest polygons", textures of 256 to 1024, and one palette texture.
- The agent reviews its own renders and has no score list.

## Requirements

TE1-R1: AI makes each asset. The pipeline uses no asset library and no human artist. Exception: the user can overpaint a concept image by hand (D4).
Reason: The user decided this.

TE1-R2: The pipeline can use Blender add-ons and integrations. From MPFB, it uses only the body, the eyes, and the teeth.
Reason: The user permits them. Skin, hair, and clothing come from our process.

TE1-R3: Each process step works without a template.
Reason: Templates are products of the process, also when they use an MPFB base. They do not exist at the start.

TE1-R4: Each process step is one skill.
Reason: The suite can then improve each step alone. Fine tuning for each asset class comes later.

TE1-R5: The user gives the final approval of each asset.
Reason: The user reviews. AI does the work.

TE1-R6: A check follows each step.
Reason: An error in an early step makes all later steps worse.

TE1-R7: The maker and the reviewer of a step are different agents. The reviewer uses the list of the step. A separate final list scores the finished asset.
Reason: An agent that reviews its own work finds too few errors.

TE1-R8: Each asset type can use a different solution for a step.
Reason: One method does not fit all shapes.

TE1-R9: Scripts measure. Agents judge.
Reason: Agents are still weak at 3D spatial judgment ([source](https://arxiv.org/pdf/2610.23986)).

TE1-R10: An asset passes only when each score of the final list is 4 or more, on a scale of 1 to 5, and each number is in its limit. The same rule applies to a step and its list.
Reason: One weak area lowers the quality of the full asset.

TE1-R11: Each tool runs on an Apple M1 Max with 32 GB of memory, without an NVIDIA GPU.
Reason: This is the Mac of the user.

TE1-R12: Only one heavy tool runs at a time: ComfyUI, Blender, or Kimodo.
Exception: In step 7, Blender and ComfyUI run together, with SDXL only and a small scene.
Reason: The tools share the 32 GB of memory. StableGen needs Blender and ComfyUI at the same time.

TE1-R13: The design documents of a game project override the final list and the pass score.
Reason: Each style has different needs. A heavily stylized style can need only 512 px textures and still a very high mesh topology.

TE1-R14: One asset is one task in `saga/`. The task runs the full `asset-pipeline`.
Reason: The order and the returns between the steps are then in one place.

TE1-R15: Each step saves its output in its own file. No step overwrites the output of an earlier step.
Reason: All outputs still exist at the end, so that they can be frozen or used again.

TE1-R16: A step gets at most four fix loops in one attempt. If it still fails, the pipeline resets to the commit of the last step that passed, and only this step starts again. A new agent does it and gets no information from the failed attempt. A step has three attempts. After the third failed attempt, stop and ask the user.
Reason: A failure then loses only one step, not the full asset.
<!-- This rule replaces the fix loop and attempt rules of `orchestration-conventions.md` and `next-task`, only for the asset pipeline. -->

TE1-R17: If the reviewer names an earlier step as the cause, the pipeline resets to the commit before that step. This reset uses one attempt of that step.
Reason: A bad mesh can show only in the rig. A new try of the rig cannot correct it.

TE1-R18: The number of fix loops and attempts of each step is in a log that a reset does not remove.
Reason: A reset removes the commits of the failed attempt. The benchmark needs these numbers.

## AAA criteria: the final list

These criteria are defaults. They are not an industry standard. See TE1-R13. `asset-review` uses this list in step 11. Use only the lines that apply: a rigid prop has no face, no deformation, and no motion.

| Criterion | Target | Check |
|---|---|---|
| Silhouette | Good silhouette and form | Score, silhouette overlap |
| Proportions | Match the asset sheet and the references | Score |
| Face | Clear and correct, also in motion | Score |
| Surface | Visible surface detail | Score |
| Materials | PBR textures with wear and a clear difference between materials | Score |
| Deformation | No clipping and no volume loss in the test poses | Score, numbers |
| Motion | Correct weight and timing, no foot slide | Score, numbers |
| Style | Obeys the style guide | Score |
| Concept | Matches the references | Score |
| Texel density | Even. Mostly 2K to 4K textures | Numbers |
| Mesh | Clean topology and UVs, correct weights, in budget, with LODs | Numbers |

Hard-surface assets made by code can possibly come near this level. Organic assets are the main risk.

## Process

A check follows each step. The list of a step is in the review skill of that step, `asset-<step>-review`. The details are in "Step lists".

| Step | Input | Output | Skill | Agent |
|---|---|---|---|---|
| 1 Specification | Game design and art documents | Asset sheet | `asset-spec` | `art-director` |
| 2 Concept | Asset sheet | Approved multi-view references | `asset-concept` | A: `art-director`, B: `concept-artist` |
| 3 Shape | References | High-detail model | `asset-shape` | `blender-artist` |
| 4 Game mesh | High-detail model | Low-poly mesh with clean topology | `asset-mesh` | `blender-artist` |
| 5 UV | Game mesh | UV layout | `asset-uv` | `blender-artist` |
| 6 Bake | High and low meshes | Normal and occlusion maps | `asset-bake` | `blender-artist` |
| 7 Texture and material | Maps, references | PBR materials | `asset-texture` | `blender-artist` |
| 8 Rig (moving assets) | Textured mesh | Rigged model | `asset-rig` | `blender-animator` |
| 9 Animation (moving assets) | Rigged model | Clips | `asset-animate` | `blender-animator` |
| 10 Godot integration | Model and clips | Scene with materials, collision, LODs | `asset-godot` | `godot-dev` |
| 11 Acceptance | Scene | Pass, or return to a named step | `asset-review` | `asset-reviewer` |

### Step lists

| Step | First version of the list |
|---|---|
| 1 Specification | Each field has a value. Each must-have item has a reason. The budgets are equal to the art document |
| 2 Concept | The gates of parts A and B |
| 3 Shape | Silhouette overlap, proportions, all must-have parts, surface detail |
| 4 Game mesh | Triangle budget, silhouette equal to the high model, clean mesh, edge loops at the joints |
| 5 UV | Overlap, stretch, texel density, island margin |
| 6 Bake | No visible errors. The low mesh with maps looks like the high model |
| 7 Texture and material | Match to the references, difference between materials, wear, no visible seams |
| 8 Rig | Weights for each vertex, clipping and volume loss in the pose test |
| 9 Animation | All clips exist. Foot slide, loop seam, clipping, timing |
| 10 Godot integration | Import without errors. Materials, clips, loop flags, collision, and LODs are correct |

## Step details

### 1 Specification

Each asset has one text file. The top part is machine-readable. Prose follows: function, story, must-have items, and acceptance criteria.

- The sheet is `lore/art/assets/<id>_<name>.md`. It is the only place for the data of an asset, also for its status. The sheets are the asset list. There is no index file.
- The ID has the format that `art-director` uses today, for example `AR5-A1`.
- `status` is `draft`, a step and its state such as `5 in progress` or `5 passed`, or `done`. An interrupted session continues from it.
- The art document is the source of the budgets. The sheet copies the values.
- `template` is empty by default. The setting of a run can override it.

```yaml
id: AR5-A1
name: <name>
class: character
role: <role>
template:                 # optional
height_m: 1.72
camera_distance_m: [2, 6]
budget:
  triangles: 70000
  materials: 4            # skin, hair, cloth, gear
  textures_px: {body: 4096, gear: 2048}
rig:
  skeleton: godot-humanoid
  weights_per_vertex: 4
  face_shapes: arkit-52
  secondary_motion: [hair, scarf]
animations: [idle, walk, run, sprint, jump, fall, land, climb, crouch, interact, hit, die]
references: []
status: draft
```

### 2 Concept

The user makes the concept images with an external image generation service. No agent sends project content to the service.

1. `concept-artist` builds one prompt for each asset from the asset sheet and the style guide. It describes the whole asset and its style.
2. The user gives the service a process prompt, which explains the process to the image model. Part A and part B each have one process prompt.
3. The image model follows the process. The user saves the approved images in the project.
4. `art-director` (part A) or `concept-artist` (part B) checks the images. If one fails, it writes a corrected prompt.
5. The artist models from the approved images.

In B5, the agent makes the Blender blockout. The user gives its renders to the service for the paintover. If the outlines of the reference sheet still do not match after 3 tries, the blockout controls the proportions, and the image controls only details and color.

The steps of the user, the process prompts, and the blockout are in `claude/conventions/asset-concept-conventions.md`.

Source: [the brainstorm of the user](https://claude.ai/artifact/GGCx1JEpmmUQ4KQHhMLcU7).

Part A runs one time for each style, for the first asset. It improves the existing art direction and makes a tested style guide from it. It changes the art document, but not the budgets and not the export format. All later assets that fit this style guide use it and start at part B.

| Step | Work | Gate |
|---|---|---|
| A1 Art direction | One page: mood, world, camera, detail level, "never" list | An agent with a clean context describes the same game |
| A2 Mood board | 12 to 20 images from any source, with reasons. Groups: shape, material, light, never | No images disagree |
| A3 Style tests | The same scene in 3 to 5 styles. Keep 3 to 5 style anchors | A tower, a character, and a prop look like one game |
| A4 Style guide | Rules that a person can check, and an AI style block | 5 new subjects obey it |

Part B, for each important asset:

| Step | Work | Gate |
|---|---|---|
| B1 Brief | Function, story, size, must-have items | Each item has a reason |
| B2 References | Find references | One for each part and material |
| B3 Thumbnails | 10 to 50 black silhouettes, 3 batches or less | Recognizable at a very small size |
| B4 Sketches | Sketches in three grays | The brief explains the selection |
| B5 Volume check | Blender blockout, fixed cameras, orthographic front, side, and back, gray renders, AI paintover | All views agree. Moving parts work |
| B6 Color | 3 to 4 versions, made by edits of the approved image | Obeys A4. The focus is clear in gray |
| B7 Final concept | Three-quarter view from the front | No design question is open |
| B8 Reference sheet | Flat light, plain background, no perspective, one baseline, scale, materials, close-ups. Overlay check at 50% on the B5 renders | An agent with a clean context can describe the back, the inside, and the size |

- The images and the blockout are in `lore/art/assets/<id>/`.
- Always continue from the approved image of the last gate.
- Check the licenses of the inputs. Do not use the name of a living artist as a style.
- Make small corrections by overpaint. See D4.
- Characters: test run, climb, and crouch in B5. Use an A-pose in B8. Show the body without equipment.

### 3 Shape

Work in Blender in this loop: plan, read the Blender documents, write code, render fixed views, overlay the references, list the differences, fix one group, verify. [LL3M](https://threedle.github.io/ll3m/) does a multi-agent form of this loop. Measure the silhouette overlap. Do not only look.

- Without a template: the methods are experiments. See "Shape experiments".
- With a human template (MPFB body, eyes, and teeth):
  - Body: fit the proportions by silhouette overlap, then fit the landmarks.
  - Clothing: separate shells with cloth simulation.
  - Gear: hard-surface modifiers.
  - Hair: cards from curves.
  - Detail: displacement and masks.
- The face and the hair are the main risks.

### 4 Game mesh

| Free tool | Note |
|---|---|
| Blender Decimate, QuadriFlow | Built in |
| Instant Meshes | No updates since 2019 |
| QRemeshify | Blender add-on |
| AutoRemesher | MIT license |
| Godot automatic LODs | Built in |

- With a template: keep the topology of the body.
- Without a template: the retopology of a character is the hardest open problem.
- Check the license of each tool.

### 5 UV

- With a template: make the UVs of the body one time.
- Without a template: set seams by script on hard edges and hidden sides, unwrap, then pack.
- Mirror only where wear can repeat. Give the face more space.
- Checks: overlap, stretch, texel density, island margin.

### 6 Bake

Bake from high to low with a cage in Cycles, one part at a time. Maps: normal, occlusion, curvature, thickness, material ID. Compare the renders.

### 7 Texture and material

- Use the Blender add-on [StableGen](https://github.com/sakalond/StableGen) with a local ComfyUI server and an SDXL checkpoint. AI projects images from several views and estimates the PBR maps. See D2.
- Test three methods, in this sequence: ComfyUI with StableGen, then Blender only, then the Krita MCP. Compare the results, and keep the best one. If the ComfyUI results are bad, remove ComfyUI.
- Make wear and dirt from the baked maps.
- Video memory: about 8 GB for SDXL, 16 GB or more for larger models. SDXL should fit on the Mac of the user.
- StableGen lists macOS on Apple Silicon as supported. It prefers an NVIDIA GPU.
- StableGen has the license GPL-3.0. The models and nodes in ComfyUI have their own licenses.

### 8 Rig

- Use a skeleton with the Godot humanoid bone names. Export only the deform bones.
- Make automatic weights, then correct and test them. Use 4 weights or less for each vertex.
- Add corrective shapes at the shoulders, elbows, hips, and knees.
- Add eye bones, a jaw bone, and face shapes.
- Use Rigify only when control handles are necessary.
- With a template: move the joints by defined vertex groups. Transfer the weights to the clothing. Attach rigid gear to one bone.
- Hair and scarf: bones with `SpringBoneSimulator3D` in Godot.
- Pose test: arms up, deep crouch, long step, torso twist, open mouth. Measure clipping and volume loss.

### 9 Animation

| Source | Use | Limits |
|---|---|---|
| Key poses by script | Idle and simple clips | Stiff |
| Text-to-motion with Kimodo, community Apple Silicon port | Most clips | See D3 |
| Motion capture from AI video | Special actions | Jitter, depth errors |

For each clip: make several candidates, retarget, lock the feet, close the loop, select in-place or root motion, and set the timing. Check foot slide, loop seam, and clipping by numbers. Check the timing by frame strips.

### 10 Godot integration

1. Export a GLB with the deform bones, the face shapes, and the clips.
2. Set the import options by script: humanoid bone map, A-pose correction, loop flags.
3. Set the shaders in a post-import script.
4. Build the scene: skeleton, spring bones, collision capsule, `AnimationTree`.
5. Build a test scene with the light and the camera of the game.

### 11 Acceptance

| Check | Content |
|---|---|
| Numbers | The number checks of the final list, by script |
| Visual | Fixed cameras beside the references. Scores of 1 to 5 of the final list |
| In game | Turntable, all clips, gameplay distance, frame time |
| Load test | The last test: the exported files load into a Godot scene without an error (`asset.sh load`). After it, the asset is ready to use |

Calibrate the reviewer with good and bad examples. A failure names the step to return to.

## Suite parts

### One task for one asset

A task has one owner, and a subagent cannot start subagents. The main session thus runs `asset-pipeline` in the task:

1. The task has `Owner: asset-pipeline` and `Reviewer: asset-reviewer`.
2. The main session starts the agent of the step. The agent saves and commits the output of the step.
3. The main session starts `asset-reviewer` with the list of the step.
4. If the step passes, the next step starts. Its commit is the checkpoint for a reset. If not, a new agent repeats the step, or the pipeline returns to the earlier step that the reviewer names. TE1-R16 to TE1-R18 give the limits and the reset.
5. The main session sets `status` in the asset sheet with a script that also commits it, as `task.sh` does for `saga/`.
6. Step 11 is the review of the task.

The outputs of steps 3 to 9 are `blender/<asset name>/<step number>_<step>.blend`, for example `blender/player/05_uv.blend`.

### Agents

| Agent | State | Work | New skills | New MCP tools |
|---|---|---|---|---|
| `art-director` | Change | Step 1, A1 to A4 | `asset-spec`, `asset-concept` | None |
| `concept-artist` | New. It owns `lore/art/assets/<id>/` | Step 2, part B | `asset-concept` | Blender |
| `blender-artist` | Change | Steps 3 to 7 | `asset-shape`, `asset-mesh`, `asset-uv`, `asset-bake`, `asset-texture`, `asset-template` | None. It has Blender |
| `blender-animator` | New. It owns the files of steps 8 and 9 | Steps 8 and 9 | `asset-rig`, `asset-animate`, `asset-template` | Blender |
| `godot-dev` | Change | Step 10 | `asset-godot` | None |
| `asset-reviewer` | New | All gates and step 11. It changes no project file and writes only renders to `reports/`, as `tester` does | `asset-review` with the phase of the step | None. Its scripts run Blender in the background |
| `tester` | Exists | Check in the game | None | None |

Each new agent file has `effort: medium`, as all agent files have.

### Skills

The suite needs the 11 skills in "Process", one review skill for each step, and these two:

| Skill | Work |
|---|---|
| `asset-pipeline` | Used by the main session. Runs the steps, the gates, and the returns. It starts with the steps that exist and grows with each new step |
| `asset-template` | Makes a template from an approved asset or from an MPFB base. The guided mode stops after each step for a user review and records the direction in the skill of that step |

`asset-shape` holds several methods. `asset-review` takes a phase and starts the review skill of that phase. It holds the report format. Each step has its own review skill with its list, so that a maker and a reviewer use the same one. `asset-final-review` holds the final list and the score scale.

### Scripts

Scripts that more than one skill uses are in `claude/scripts/`. `asset.sh` renders, checks, and compares. A script of one skill is in its folder:

- Render fixed views and contact sheets.
- Make overlays and a silhouette score.
- Check mesh, UVs, weights, and budgets.
- Bake and export.
- Test poses and foot slide.
- Godot post-import.

### MCP servers and tools

| Part | State | Note |
|---|---|---|
| Blender MCP | Exists | |
| Blender add-ons | New | MPFB, StableGen, Rigify, QRemeshify |
| Instant Meshes, Kimodo Mac port | New | |
| Godot command line | Exists | No MCP |

### Changes to existing files

| File | Change |
|---|---|
| `claude/conventions/blender-conventions.md`, `claude/conventions/3d-model-conventions.md` | Remove "fewest polygons", the low texture sizes, and the palette preference. Budgets come from the art document, and the asset sheet copies them |
| `claude/conventions/3d-model-conventions.md` | Change the bone names in rule 9 to the Godot humanoid names |
| `claude/conventions/blender-conventions.md` | Change rule 4: one asset has one `.blend` file for each step |
| `claude/agents/art-director.md` | Change the texture examples (256, 512, 1024). Remove `assets.md`. The asset sheets are the asset list. Reference images can come from any source |
| `claude/agents/blender-artist.md`, `claude/agents/godot-dev.md` | Add the skills of the table "Agents". `blender-artist` reads the asset sheet and the references |
| `claude/skills/write-requirements-doc/SKILL.md` | Reference images can come from any source |
| `claude/skills/plan-story/SKILL.md` | One asset is one task. Permit `asset-pipeline` as the owner, with the reviewer `asset-reviewer` |
| `claude/skills/next-task/SKILL.md` | For the owner `asset-pipeline`, the main session runs this skill and starts no owner agent |
| `claude/rules/orchestration-conventions.md` | Add this exception for asset tasks. The asset sheets and concept images are made in the story worktree, not on `main` |
| `claude/install.sh`, `README.md` | Add the setup of the add-ons and ComfyUI |
| `claude/settings.json` | The user allows the new MCP server |

## Decisions

### D1: No template is the default

- Context: A template raises the quality of assets in its category, but none exists.
- Decision (user): The process works without templates. Later, it makes templates from approved assets or from an MPFB base, for a handful of common shapes. During this work, the user reviews in more detail and gives direction.
- Other option: Require a template for each asset.
- Result: The hard problems of steps 3 and 4 stay in scope. The human template can use MPFB.

### D2: ComfyUI runs locally

- Context: Step 7 needs an image model that Blender can control. Step 2 uses an external service, because the local images were not good enough (user decision).
- Decision: Run ComfyUI locally for step 7 only, with SDXL. It is free and open source (GPL-3.0), and supports Apple Silicon. Remove it if the test of step 7 fails.
- Settings (tested on the M1 Max with 32 GB): use `--fp32-vae`. Do not use `--fp16-vae` or `--fp16-unet`, because the images are then black.
- Test result: one SDXL image took about 65 s. One Qwen-Image-Edit 2511 edit with 4 steps took about 13 minutes.
- Other options: Comfy Cloud and API partner nodes cost money.

### D3: Kimodo through an Apple Silicon port

- Context: The user has no NVIDIA GPU and asked for a replacement for the NVIDIA setup of Kimodo.
- Decision: Use a community port with a streaming or small text encoder. Test [ch1ppyone/kimodo-mlx](https://github.com/ch1ppyone/kimodo-mlx) first. It reports low peak memory with its Qwen encoder path on an M4 Max with 48 GB.
- Other options: [NomaDamas/kimodo-mlx](https://github.com/NomaDamas/kimodo-mlx) and [waylake/kimodo-macos](https://github.com/waylake/kimodo-macos). HY-Motion is rejected. Its license excludes the EU, the UK, and South Korea.
- Result: The ports are unofficial and untested. Review the code before the installation. Check the license of the weights. No port publishes a minimum for 32 GB. A resident text encoder is tight: that path suits 64 GB, not 16 GB. The benchmark shows if a port runs on the Mac of the user.

### D4: Overpaint with the external image service

- Context: A concept image can need small corrections.
- Decision (user): The user corrects concept images in the same external service that makes them. This is a preference: other tools are also permitted.
- Result: The security rules do not change. No agent sends project content to a website.

## Benchmark

The benchmark is in the folder `benchmark/` of this repository. TE2 describes the runs, the frozen inputs, and the stored results.

The subject is one human that tests the face, hands, hair, a loose cloth, rigid gear, and one asymmetric detail.

### Shape experiments

These are for phase 6 of TE2:

| ID | Method | Template | Expectation |
|---|---|---|---|
| a | Idea of the user: the LLM places vertices as a point cloud. Each point becomes a sphere. Take the outer surface of the merged spheres, then fix and remesh | No | Risk: fingers, thin parts, and sharp edges merge |
| b | Intersection of the front and side silhouettes | No | Cheap baseline |
| c | Primitives, skin modifier, remesh | No | Near the current method |
| d | MPFB fit | Yes | Quality reference |

## Build order

See TE2.

## Unverified assumptions

- An agent can control StableGen by script.
- The numbers in this document fit a real character. No number is tested.
- StableGen and ComfyUI give sufficient quality and speed on the M1 Max with 32 GB. No texture test ran yet.
- A Kimodo port runs in 32 GB, and the license of its weights permits use in a game.
- The licenses are as reported: the models of StableGen, the tools of step 4, and MPFB (code GPL, bundled assets CC0, [source](https://static.makehumancommunity.org/about/license.html)).
- At least one method without a template gives a usable character shape and topology.
