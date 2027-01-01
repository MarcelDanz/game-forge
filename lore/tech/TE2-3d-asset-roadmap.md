# TE2: 3D asset roadmap

Status: draft
Serves: TE1
Related: TE1, `claude/install.sh`

This document is a plan. Phase 1 is done.
`(guess)` marks a statement that the user did not give. On a heading, it applies to the full section, also to the sections below it.

## Goal

Build the pipeline of TE1 in iterations. Each iteration makes the same character. The user compares the results side by side and sees which change makes the quality better.

## Order

The user set this order.

| Phase | Content | Run |
|---|---|---|
| 1 | The move of the suite files. One minimal design and art-style document for one full character, with its animations, props, and items. Current process. Two short files that link to each other. It is not the asset sheet | None |
| 2 | The full character, made with the current process. A local web viewer. The result is the first committed benchmark | B1 |
| 3 | New: asset sheet, concept, and validation with a score. The 3D creation stays the current one. The asset sheets and references are frozen | B2 (all agents `medium`). Then B2x, B2f, and B2fx, which change only the model or the effort of `blender-artist` |
| 4 | New: all other steps of TE1. The run uses the frozen inputs of phase 3. Each step output is frozen for later iterations | B3 |
| 5 | New: template creation and optional template use | B4 (MPFB template), B5 (no template) |
| 6 | Experiments on single steps with different methods. Not planned yet | Open |

## Requirements

TE2-R1: Each run makes the character of the phase 1 document.
Reason: Only results with the same target can be compared.

TE2-R2: Only the result of a run that passes (TE2-R10) is kept and committed.
Reason: A process that cannot make adequate quality is not worth keeping. The user then knows that it is not better.

TE2-R3: The viewer runs locally in a browser. It shows a turntable 3D view, and the user can select a looped animation or a pose.
Reason: The user compares the results of the iterations with it.

TE2-R4: After phase 3, each run uses the frozen asset sheets and references. After phase 4, the frozen step outputs are also available as inputs.
Reason: A difference then comes from the changed step, not from the input.

TE2-R5: The benchmark is in the folder `benchmark/` of this repository. Only `benchmark/inputs/` and `benchmark/runs/` are committed.
Reason: The inputs and the results stay together with the suite that made them.

TE2-R6: All runs use the same working copy. It is cleaned after each run. A run does not read the outputs of earlier runs. Exceptions: an experiment on one step can name the frozen inputs to use for specific steps. B2x, B2f, and B2fx run in the session of B2, without a clean-up between them (see "Runs with a different Blender step").
Reason: An agent that sees an old result can copy it. The comparison is then wrong.

TE2-R7: The suite commit of each stored run has a tag in this repository, for example `bench-B1`. (guess)
Reason: The user can repeat the run.

TE2-R8: "Frozen" applies only to the products that one pipeline step gives to the next step, such as the asset sheet and the reference images. The reviewer, its lists, and its effort are not frozen.
Reason: The reviewer is a part of the process that a run tests.

TE2-R9: The suite contains no agent and no skill for the viewer.
Reason: The viewer is a tool of this repository. Game projects do not need it.

TE2-R10: A run passes only when the reviewer scores are high enough (TE1-R10) and the user accepts the result in the viewer. For B1, the reviews of the current process replace the scores.
Reason: The user decided this.

TE2-R11: If B1 or B2 fails, stop and ask the user.
Reason: Without B1 no baseline exists. Without B2 no frozen inputs exist.

TE2-R12: A run ends with the reviewed assets. It builds no scene and no game tests in Godot. The last test of the asset creation loads the exported files into a scene in Godot, without an error (`asset.sh load`). After it, the asset is ready to use.
Reason: The benchmark compares how the assets are made. Their use in a game is not a part of the comparison.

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
- The workspace never commits the suite files (`.claude/`, `CLAUDE.md`, `.mcp.json`). They are in `.git/info/exclude`. Each run gets a fresh install, because the suite changes.
- The workspace is in the main checkout of this repository, not in a worktree.
- `viewer/` is outside `benchmark/`, because all else in `benchmark/` is ignored.
- The main session can edit the suite files in this repository. The rules for game projects apply only in the workspace.

## Sessions

| Session | Folder | Work |
|---|---|---|
| Suite | Root of this repository | Suite changes, viewer, installation, clean-up, storage of results and inputs |
| Run | `benchmark/workspace/` | Documents of the test game, project setup, and one benchmark run. Each run has a new session. Exception: B2x, B2f, and B2fx use the session of B2 |
| Score | `benchmark/workspace/` | Scores a stored result. New session |

The tables below use these names. "User" in the session column means work outside a session.

## Runs (guess)

### Steps of a run

| Step | Work | Session |
|---|---|---|
| 1 | Commit the suite changes. Set the tag `bench-<id>`. Check that `git status --porcelain claude/` is empty and that `claude/` is equal to the tag, because `install.sh` copies the files on the disk. If the clone skipped Git LFS, run `git lfs pull --include "claude/**"` | Suite |
| 2 | Clean the workspace. See "Clean state" | Suite |
| 3 | Install a fresh suite in the workspace. Do not commit it. Set `"autoMemoryEnabled": false` in `.claude/settings.json` of the workspace | Suite |
| 4 | Copy the inputs of the run into the workspace. Commit them there on `main` | Suite |
| 5 | Open an empty Blender scene. Start ComfyUI if the run uses it | User |
| 5a | Start the run session. Give it the run ID, the inputs, and the instruction below | Suite |
| 6 | Run the process with the normal fix loops and attempts of `next-task`. Asset tasks use the limits of the installed `asset-pipeline` skill. Stop when all reviews pass, before `story.sh finish`. The workspace has no remote, so skip the push and the PR | Run |
| 7 | If all reviews passed: copy the result from the story worktree to `benchmark/runs/<id>/`, write `run.json`, and add the run to the index. Do not commit | Suite |
| 8 | Look at the result in the viewer. Accept or reject it | User |
| 9 | If the user accepts: copy the files that are to be frozen to `benchmark/inputs/`. Commit | Suite |
| 10 | If the run reached a limit without a pass or the user rejects: remove the run folder and its index entry, and delete the tag. For B1 and B2, stop and ask the user | Suite |
| 11 | Clean the workspace | Suite |

B2x, B2f, and B2fx change some of these steps. See "Runs with a different Blender step".

Each pipeline step saves its output in its own file (TE1-R15). All files thus still exist in step 9, before the clean-up. A failed result is not kept, also not its asset sheets and references.

### Worktree hook

A story worktree gets only committed files, and the workspace does not commit the suite. The file `.git/hooks/post-checkout` of the workspace thus copies the suite into each new worktree. It is not committed. Make it again if you make the workspace again:

```bash
#!/bin/sh
# Copy the suite into a new story worktree. The workspace does not commit the suite (TE2).
main=$(git worktree list --porcelain | sed -n 's/^worktree //p' | head -n 1)
top=$(git rev-parse --show-toplevel)
if [ "$top" != "$main" ]; then
  mkdir -p "$top/.claude"
  for item in "$main"/.claude/*; do
    [ "${item##*/}" = worktrees ] || cp -R "$item" "$top/.claude/"
  done
  cp "$main/CLAUDE.md" "$main/.mcp.json" "$top/"
fi
git lfs post-checkout "$@"
```

### Clean state

The tag `clean` in the workspace marks the state for the next run. It holds the Git settings of the workspace and the documents of phase 1. When the Godot tasks of phase 2 are done, move the tag: it then also holds gdUnit4, the technical document, and the empty Godot project. To clean:

1. Close the run session and the Blender file.
2. Remove all story worktrees and all branches except `main`.
3. Reset `main` to the tag `clean`.
4. Delete all files that Git does not track, also the ignored files.
5. Stop ComfyUI. Delete its outputs and its copied inputs. Its history is empty after the next start.

Turn off the auto memory in each run and score session with `"autoMemoryEnabled": false` in `.claude/settings.json` of the workspace ([source](https://code.claude.com/docs/en/memory)). Claude Code keeps this memory for each repository in the home folder, so the clean-up does not remove it.

### Effort

Each agent file has `effort: medium`. The main session also uses `medium`. The suite session starts each run and score session in `benchmark/workspace/` with effort `medium`. The user does not start them by hand.

No run sets `CLAUDE_CODE_EFFORT_LEVEL`, because this variable overrides the agent files ([source](https://code.claude.com/docs/en/model-config)).

To test one agent at a different model or effort, the main session of the run gives `model` and `effort` in each call that starts this agent. The agent files do not change.

### Instruction

The main session of the run also gives this text to each agent that it starts:

```text
This is run <id>. Use only these inputs: <paths>.
Do not read, search, or copy the outputs of earlier runs. These are:
- benchmark/runs/ of the suite repository
- files in benchmark/inputs/ that this run does not name
- .blend files and renders that this run did not make and does not name as an input
- files of other story branches and worktrees of the workspace
If you see such an output, stop and report it.
Stop when all reviews pass. Do not run story.sh finish. Do not delete reports/.
Report the fix loops and the attempts for each task.
```

An experiment on one step adds one line for each frozen input, for example `Step 5 uses: <path of the frozen game mesh>`.

### Score of a stored result

1. Clean the workspace. Install the current suite.
2. Copy the stored result and the references into the workspace.
3. Start the score session. `asset-reviewer` uses the final list of TE1. It writes renders only to `reports/`.
4. The suite session copies the scores and the renders to `benchmark/runs/<id>/` and commits. Then it cleans the workspace.

### Frozen inputs

A frozen folder does not change. A changed input gets a new folder.

| Folder in `benchmark/inputs/` | Content | Used by |
|---|---|---|
| `phase-1/` | Design file and art file | B1 |
| `phase-1b/` | The files of `phase-1/`, without the hair side detail in the design file | B2, B2x, B2f, B2fx, B3, B4, B5 |
| `phase-2/` | Technical document | All runs |
| `phase-3/` | Asset sheets and their reference boards | B2x, B2f, B2fx, B3, B4, B5 |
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
| Effort | The effort of the run session, and `effort` in each agent file of the workspace. For B2x, B2f, and B2fx, also the `model` and `effort` of the `blender-artist` calls |
| Time | Commit times of the run. For each step: the status commits of the asset sheet |
| Tokens | Usage display of the run session. Values for each step are often not available. For the runs in the session of B2, the difference between the start and the end of each run (guess) |
| Tool versions | Version output of Claude Code, Godot, Blender, and ComfyUI |
| Fix loops, attempts | Report of the run session |
| Manual help | The user |

- The suite session writes `run.json`. Write "not available" when a source has no value. Do not guess.
- Store GLB files, `.blend` files, and images of `benchmark/` in Git LFS. The free GitHub limit is 10 GiB.
- `asset-reviewer` changes no project file. It gives the scores in its report.
- One run for each setting can differ by chance. If a difference is small, repeat the run before you decide. The repeated run has its own ID, for example `B2-r2`.

## Phases (guess)

In the owner column, "main session" is the main session of the named session. "Store" a run means steps 7 to 11 of "Steps of a run", with the check by the user.

### Phase 1: Suite move and character document

Status: done. The accepted files are in `benchmark/inputs/phase-1/`.

Goal: a clean repository layout, and one small, clear target for all runs.

The branch `docs/3d-asset-pipeline` is merged into `main` before P1-2 starts.

| ID | Work | Session | Owner |
|---|---|---|---|
| P1-1 | Done (commit `c7f138a`): move the suite files to `claude/` | Suite | Main session |
| P1-2 | Add the Git LFS types for `benchmark/`. Commit | Suite | Main session |
| P1-3 | Run `bash claude/install.sh benchmark/workspace` in the main checkout. Do not commit the suite files there | Suite | Main session |
| P1-4 | Done (commit `8fc35bb`): add `claudeMdExcludes` to `.claude/settings.json` in the root of this repository. See below | User | User |
| P1-5 | Test it: in a new suite session, read one file in `claude/` and one in `benchmark/workspace/`. No `Loaded` line shows an excluded file | Suite | Main session, user |
| P1-6 | Write the design file: who the character is, what it does, animations, poses, props. Commit | Run | `game-designer` |
| P1-7 | Write the art file: style, colors, materials, triangle budget, texture sizes, export format. Commit | Run | `art-director` |
| P1-8 | Check that the two files agree | Run | `game-designer` |
| P1-9 | Copy the accepted files to `benchmark/inputs/phase-1/`. Commit | Suite | Main session |

Claude Code loads the `CLAUDE.md` and the rules of a subfolder when it reads a file there. In the suite session, these instructions for game projects are wrong. The setting excludes them ([source](https://code.claude.com/docs/en/memory)):

```json
"claudeMdExcludes": ["**/claude/CLAUDE.md", "**/benchmark/workspace/**"]
```

Do not add it to the user settings. The run sessions need these files.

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
| Hand bones | `LeftHand` and `RightHand`. The names have no dot, because the three.js loader removes dots. For these bones, this format wins over rule 9 of `3d-model-conventions.md` |
| Prop in the hand | One line for each prop: the hand, and the clips that show it. The axes of the prop are equal to the axes of the hand bone, measured in the GLB |
| Scale | 1 unit is 1 m |
| Front | -Y in Blender, +Z in the GLB |

User: merge the branch. Answer the questions of the agents. Accept the document.

Deliverables: the workspace and `benchmark/inputs/phase-1/`.

Done when:

- `claude/install.sh` installs the suite in the workspace without an error.
- The suite session loads no instruction file of `claude/` or of the workspace.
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
| P2-9 | Not used. The benchmark measures the creation of assets, not their use in the game (TE2-R12) | | |
| P2-10 | Store B1 in `benchmark/runs/B1/`. Commit | Suite | Main session |

P2-7 and P2-8 are step 6 of "Steps of a run". The other steps also apply.

The asset creation does not change. The old conventions stay. B1 uses no reference images, so that it measures the current agent.

Viewer:

| Part | Solution |
|---|---|
| Page | Static page. three.js is installed with npm in `viewer/` (`npm ci --prefix viewer`) |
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
- B1 is committed. If B1 fails, the user decides.

### Phase 3: Specification, concept, validation

Goal: measure the effect of a clear input and a score.

| ID | Work | Session | Owner |
|---|---|---|---|
| P3-1 | Not used. ComfyUI is now a part of P4-2 | | |
| P3-2 | Not used. StableGen needs no ComfyUI MCP server | | |
| P3-3 | Add the skill `asset-spec` with its step list, and the agent `concept-artist`. The skill `asset-concept` and the concept conventions exist. Connect them to the agents | Suite | Main session |
| P3-4 | Add the skill `asset-review`, the review skills of specification and the finished asset (final list of TE1), and the agent `asset-reviewer` | Suite | Main session |
| P3-5 | Add scripts: fixed renders, checks for mesh, UVs, and budgets | Suite | Main session |
| P3-6 | Add the skill `asset-pipeline` with only these steps: specification, concept, current 3D creation, validation. Add the script for the status in the asset sheet | Suite | Main session |
| P3-7 | Change the other files that TE1 lists for assets: `art-director`, `blender-artist`, `write-requirements-doc`, `plan-story`, `next-task`, `orchestration-conventions`. The method of `blender-artist` does not change | Suite | Main session |
| P3-8 | Calibrate the reviewer with B1, copies of B1 with deliberate errors, and scores from the user | Score | `asset-reviewer`, user |
| P3-9 | Run B2, story plan: one task for each asset (character, then each prop) | Run | `planner` |
| P3-10 | Run B2, asset tasks | Run | Main session with `asset-pipeline`. It starts `art-director`, `concept-artist`, `blender-artist`, and `asset-reviewer` |
| P3-11 | Not used (TE2-R12) | | |
| P3-12 | Store B2. Freeze the asset sheets and the reference boards in `benchmark/inputs/phase-3/`. Set `status` in the frozen sheets to `2 passed`, so that later runs start at step 3. Commit | Suite | Main session |
| P3-13 | Run B2x, then B2f, then B2fx, as "Runs with a different Blender step" says. Store each run | Run, Suite | As P3-9 and P3-10, without `art-director` and `concept-artist` |
| P3-14 | Score B1 one time. Make its fixed renders first | Score | `asset-reviewer` |
| P3-15 | Compare B1, B2, B2x, B2f, and B2fx | User | User |

- `asset-pipeline` makes the asset sheet and the reference board in the asset task, in the story worktree.
- B2 adds only the concept step and the final review. The 3D creation stays the current one. A blockout step comes in a later run.
- The inputs of B2 are `phase-1b/` and `phase-2/`. Copy `phase-1b/` over the documents of the tag `clean`.
- The art file of `phase-1b/` gives the art style, so no run makes a style guide.
- B1 did not see the reference boards. Its score for the criterion "Concept" is thus only information. B1 stays stored with each score.

#### Runs with a different Blender step

The user decided these runs. They use the inputs from the concept step of B2. Only the 3D creation and the validation run again, and only `blender-artist` changes.

| Run | `blender-artist` model | `blender-artist` effort |
|---|---|---|
| B2 | Opus | `medium` |
| B2x | Opus | `xhigh` |
| B2f | Fable | `medium` |
| B2fx | Fable | `xhigh` |

- B2x, B2f, and B2fx start after B2 made all assets (character and props), passed, and P3-12 is done.
- They run in the session of B2, one after the other, with new subagents. They use the suite install of B2. Their tags `bench-<id>` are on the suite commit of B2.
- Do not clean the workspace before the last of these runs is stored. Steps 2, 3, and 5a of "Steps of a run" do not apply. The user opens an empty Blender scene before each run.
- Before B2x, commit the asset sheets and the boards of `phase-3/` on `main` of the workspace, with the status `2 passed`. `main` gets no B2 model, render, or review report.
- Each run has its own story with its own `Branch:` line, so `story.sh` makes a new branch from `main`. With the story of B2, it would use the branch of B2 again.
- Each run starts at the 3D creation.
- Before each of B2x, B2f, and B2fx starts, the suite session moves `reports/asset-pipeline/` of the workspace main checkout to `benchmark/runs/<id of the run before>/asset-pipeline/`. After B2fx, it moves the folder to `benchmark/runs/B2fx/asset-pipeline/`. If the run before is not stored, it deletes the folder. The runs use the same asset IDs, so a run would else get the loop and attempt counts of the run before.
- Each new `blender-artist` gets the same brief: only the asset sheet and its board. The main session gives it no hints about faults of earlier models. User comments on a model of one run do not go to other runs.
- User design decisions from B2 are in the asset sheets, so all runs get them.
- `asset-reviewer` has the same model and effort in all four runs. The limits are also the same.
- B2, B2x, B2f, and B2fx use the suite of the tag `bench-B2`: four fix loops in one attempt, and three attempts for each step. The later change of TE1-R16 (TE3-F16) does not apply to them, so that the comparison stays fair. Do not install a newer suite before B2fx is stored.
- B3 and later runs use the new limits. They thus differ from B2 also in this point.

User: approve the installs. Approve the asset sheets. Mark the images of each board. Check the calibration. Compare the runs.

Deliverables: the skills, agents, and scripts above, `benchmark/inputs/phase-3/`, `benchmark/runs/B2/`, `benchmark/runs/B2x/`, `benchmark/runs/B2f/`, `benchmark/runs/B2fx/`, scores for B1.

Done when:

- The user approved the asset sheets and the images of their boards.
- B2 passed and is stored. If B2 fails, the user decides.
- B2x, B2f, and B2fx each passed and are stored, or failed.
- B1 has scores.
- The viewer shows all stored runs.

### Phase 4: Full pipeline

Goal: measure all steps of TE1 without a template.

| ID | Work | Session | Owner |
|---|---|---|---|
| P4-1 | Change the Blender and 3D model conventions and the texture examples in `art-director`, as TE1 says | Suite | Main session |
| P4-2 | Install StableGen, QRemeshify, and Instant Meshes. Install ComfyUI and the StableGen models as in `README.md`, and connect StableGen to it. Check the licenses | Suite | Main session, user approves |
| P4-3 | Review the code of the Kimodo port and the license of its weights. Then install it | Suite | Main session, user approves |
| P4-4 | Add `asset-shape`, `asset-mesh`, `asset-uv`, `asset-bake`, `asset-texture`, one at a time | Suite | Main session |
| P4-5 | Add the agent `blender-animator`, then `asset-rig` and `asset-animate`, one at a time | Suite | Main session |
| P4-6 | Add `asset-godot` to the skills and to `godot-dev` | Suite | Main session |
| P4-7 | Change `claude/install.sh` and `README.md` for the new tools | Suite | Main session |
| P4-8 | Run B3 with all agents at `medium` and the inputs of `phase-3/`. Store B3 | Run, Suite | `planner` for one task for each asset. Main session with `asset-pipeline`, which starts the agents of steps 3 to 11 of TE1. |
| P4-9 | As part of the storage of B3, freeze each step output in `benchmark/inputs/phase-4/`. Commit | Suite | Main session |
| P4-10 | Compare B3 with the stored runs | User | User |
| P4-11 | Test the texturing step three times, in this sequence: ComfyUI with StableGen (B3), Blender only, Krita MCP. Keep the best method. If it is not ComfyUI, remove its setup | Run, User | Main session, user |

- Build the skills in step order. Each new skill brings its review skill, `asset-<step>-review`. Add it at once to `asset-pipeline` and to the agent file that TE1 names, with its MCP tools. The new steps replace the current 3D creation part by part.
- Test each skill with the output of the step before it, in a run session. The user can also ask for a full benchmark run after one new step, to measure its effect alone.
- Default shape method: build the parts with primitives and the skin modifier, remesh, and fit them to the reference board. The point-cloud idea of the user waits for phase 6.
- The retopology without a template can fail. Do not hide it with manual work. B3 then does not pass, and nothing is stored or frozen.

User: approve the installs. Approve the result of each new skill. Compare the runs.

Deliverables: 8 skills, the full `asset-pipeline`, `blender-animator`, `benchmark/inputs/phase-4/`, `benchmark/runs/B3/`.

Done when:

- Each step of TE1 has a skill, and `asset-pipeline` runs all steps.
- B3 passed and is stored, or failed.
- If B3 passed, each step output is frozen.

### Phase 5: Templates

Goal: measure the effect of a template.

| ID | Work | Session | Owner |
|---|---|---|---|
| P5-1 | Install MPFB. Check the license of the body, eyes, and teeth | Suite | Main session, user approves |
| P5-2 | Add the skill `asset-template` with the guided mode. Add it to `blender-artist` and `blender-animator` | Suite | Main session |
| P5-3 | Change `asset-pipeline`: it selects the template in this order: the setting of the run, the field `template` of the asset sheet, no template | Suite | Main session |
| P5-4 | Make one human template from the MPFB body, eyes, and teeth | Run | `blender-artist`, `blender-animator`, user |
| P5-5 | Copy the template and the direction of the user into `claude/`. Add the template files to Git LFS. Commit | Suite | Main session |
| P5-6 | Run B4 with all agents at `medium`, the inputs of `phase-3/`, and the setting `template: human`. Store B4 | Run, Suite | As P4-8 |
| P5-7 | Run B5 with the same suite commit, effort, and inputs as B4, and the setting `template: none`. Store B5 | Run, Suite | As P4-8 |
| P5-8 | Compare B4 and B5 with the stored runs | User | User |

- The guided mode stops after each step. The user reviews in detail. The direction of the user goes into the skill of that step.
- The template is in the folder of `asset-template`, so that `install.sh` copies it.
- The template replaces the body mesh, its UVs, and its rig. B4 thus cannot use the frozen outputs of B3 for these steps. It uses only the frozen art file, asset sheets, and references.
- The frozen asset sheet does not change. The setting of the run overrides its field.
- The direction of the user also changes the skills. B4 thus measures the template and the better skills together. The user accepted this. B5 uses the same skills and shows that the pipeline still works without a template.

User: review each step of the template in detail. Compare the runs.

Deliverables: `asset-template`, one human template, `benchmark/runs/B4/`, `benchmark/runs/B5/`.

Done when:

- The user approved the template.
- B4 and B5 each passed and are stored, or failed.

### Phase 6: Experiments

Not planned yet. The first ideas are the shape experiments in TE1, and a blockout step.

## Risks (guess)

| Risk | Action |
|---|---|
| A tool does not run well on the Mac | The benchmark shows it. Then select a smaller model or a different tool |
| The reviewer gives wrong scores | Calibrate it. The user looks at the runs in the viewer |
| `asset-shape` or `asset-mesh` fails for a character without a template | B3 and B5 do not pass. B4 can still pass |
| A run reads an old output | Clean the workspace, turn off the auto memory, and give the instruction to each agent. In the session of B2, the instruction and the separate branches are the only protection. Do an affected run again |
| Git LFS is larger than 10 GiB, or each clone of the suite downloads all runs | Keep `.blend` files only for frozen step outputs and templates. Clone with `GIT_LFS_SKIP_SMUDGE=1` when the runs are not necessary |
| The workspace is only local and gets lost | The inputs and results are in this repository. Make the workspace and the setup story again |
| The workspace gets lost, and with it the worktree hook | Make the hook again. See "Worktree hook" |
| Claude Code also reads a `CLAUDE.md` in a parent folder, so a file in the root of this repository changes the runs | Keep the root free of `CLAUDE.md` |
