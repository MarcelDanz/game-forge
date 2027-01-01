# B2: Run analysis

Compare this file with the `analysis.md` of other runs. Keep the same sections and rows.

## Key numbers

| Number | B2 |
|---|---|
| Run time | approximately 6 h 30 min, without the wait of 24 h 49 min for the marks of the user on the board |
| Agents | 21 |
| Agent time | 335 min |
| Fix loops | 4 |
| Attempts for each step | 1 |
| Agent tokens (without the main session) | 3.5 M |
| Time in Blender runs with renders | not measured |
| Time to study images | not measured |
| Tasks that used the Blender MCP server | not measured |

## Method

Times and tokens come from the task notifications of the run session. `analyze-run.py` did not run on this run: the session of the storage could not read the agent transcripts, which are outside its working folders. Thus the split of the time into activities is "not measured".

The renders in `renders/` were made at storage time from the stored GLB files (Workbench, flat light, base color). The run made no final set of renders of all clips. Views: front, both three-quarter views, back.

The scores in `scores.json` are from the last reviews. The character scores are for commit 86f525d, before the export of the props changed `put_on_mask` and `pose_fins`. The review of the props then approved the changed file.

## Time by process step, in minutes

| Process step | Tasks | All | Part |
|---|---|---|---|
| Story plan | - | 2 | 1 % |
| Specification (asset sheet and its review) | T1 | 2 | 1 % |
| Concept (reference board) | T1 | 14 | 4 % |
| Creation: model, paint, rig, clips | T1 | 62 | 18 % |
| Fix loops of the creation | T1 | 185 | 55 % |
| Reviews of the character | T1 | 36 | 11 % |
| Export and review of the props | T2 to T4 | 34 | 10 % |

## Time by agent, in minutes

| Agent and work | All | Tokens |
|---|---|---|
| `blender-artist`, first work (character and prop export) | 90 | 0.54 M |
| `blender-artist`, fix loops | 185 | 0.81 M |
| `asset-reviewer`, reviews | 42 | 1.56 M |
| `art-director`, asset sheet | 3 | 0.24 M |
| `concept-artist`, board | 14 | 0.22 M |
| `planner`, story | 2 | 0.10 M |

## Tasks, ranked by fix loops and fix time

| Rank | Task | Fix loops | Fix minutes | All minutes | Cause |
|---|---|---|---|---|---|
| 1 | T1 character | 4 | 185 | 299 | See the table below |

T2 to T4 had no fix loop. One agent exported the three props from the gear of the character, and one review checked them.

| Fix loop | Minutes | Main findings of the review before it |
|---|---|---|
| 1 | 44 | Hair goes into the head in `jump` and `run-loop`; hands sunk into the face and a collapsed forearm in `put_on_mask`; hair and scarf move against the water in `swim-loop` and `float-loop` |
| 2 | 59 | Fringe spikes in `put_on_mask`; the hand floats in `pose_crouch`; the swept hair looks like a cap; the hair is not wild from the side |
| 3 | 46 | A knee goes through the ankle in `pose_crouch`; the mask ends 36 mm off in `put_on_mask`; the fin straps stretch |
| 4 | 36 | Fingers go through the device in `check_device`; the mask hangs in the air in `crouch-loop` |

## Open faults at the end of the run

- `put_on_mask`: the stiff mask strap goes through the top of the hair for a short time.
- `smirk_right`: a white slit of the teeth shows in the closed mouth.
- `pose_fins`: the fins float approximately 20 mm above the shoulder.
- The last character review also reported the mask strap through the left forearm in `put_on_mask` (medium). The export of the props then changed the hold of the mask; the prop review did not report this fault again.

The comments of the user are in `user-feedback.md`.

## Differences from the plan

- The props have no asset sheets and no boards. The user accepted the export from the gear of the character. Steps 1 and 2 did not run for T2 to T4.
- The export of the props changed `put_on_mask` and `pose_fins` of the accepted character.

## Blender MCP server

Not measured.

## Headless server

Checked: the 14 Python scripts in `blender/` of the story branch. The scratch scripts of the agents were not checked.

| Feature | Use in B2 | On a headless server |
|---|---|---|
| Blender MCP add-on in an open window | not measured | - |
| EEVEE render engine | Not found | - |
| Cycles render and texture bake | `character/bake.py` | Works on the CPU |
| Viewport render, screenshot, sculpt or paint with a brush | Not found | - |
| Path `/Applications/Blender.app` in scripts | Only in the usage text of `props.py` and `character/make.py` | No change of the code necessary |
