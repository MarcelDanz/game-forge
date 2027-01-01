# B2f: Run analysis

Compare this file with the `analysis.md` of other runs. Keep the same sections and rows.

## Key numbers

| Number | B2f |
|---|---|
| Run time | 5 h 13 min from the first to the last commit (e31854d to ef2a944, 2027-01-01). The wait for the user is not available |
| Agents | 12 |
| Agent time | 293 min |
| Fix loops | 4 |
| Attempts for each step | 1 |
| Agent tokens (without the main session) | 2.6 M |
| Time in Blender runs with renders | not measured |
| Time to study images | not measured |
| Tasks that used the Blender MCP server | not measured |

## Method

Times and tokens come from the final report of the run session. `analyze-run.py` did not run on this run, and the session of the storage did not read agent transcripts. Thus the split of the time into activities is "not measured".

The renders in `renders/` were made at storage time from the stored GLB files (headless Blender, Workbench, flat light, base color). Each image shows the middle frame of a clip, or the pose. Views: front, both three-quarter views, back. A prop is in the hand in the clip or pose of `viewer/props.config.json`, with its offset of `props.json`.

The scores in `scores.json` are from review 5 of the character. The review reports are not stored. The scores of the props are not available. The numbers for texel density and mesh are not available.

Measured at storage time on `character.glb`, without the gear copies: 28,402 triangles (limit 30,000) and one material. The mesh is 1.60 m high with the hair (the sheet says 1.55 m). The gear copies have 744 (device), 748 (each fin), 1,496 (fins on the back), and 1,068 (each mask) triangles.

## Time by process step, in minutes

| Process step | Tasks | All | Part |
|---|---|---|---|
| Story plan | - | not run | - |
| Specification (asset sheet and its review) | T1 | not run | - |
| Concept (reference board) | T1 | not run | - |
| Creation: model, paint, rig, clips | T1 | 54 | 18 % |
| Fix loops of the creation | T1 | 185 | 63 % |
| Reviews of the character | T1 | 38 | 13 % |
| Export and review of the props | T2 to T4 | 16 | 5 % |

The story, the sheet, and the board were frozen inputs from B2.

## Time by agent, in minutes

| Agent and work | All | Tokens |
|---|---|---|
| `blender-artist`, first work (character and prop export) | 61 | 0.25 M |
| `blender-artist`, fix loops | 185 | 0.84 M |
| `asset-reviewer`, reviews | 47 | 1.55 M |
| `art-director`, asset sheet | not run | - |
| `concept-artist`, board | not run | - |
| `planner`, story | not run | - |

## Tasks, ranked by fix loops and fix time

| Rank | Task | Fix loops | Fix minutes | All minutes | Cause |
|---|---|---|---|---|---|
| 1 | T1 character | 4 | 185 | 277 | See the table below |

T2 to T4 had no fix loop. One agent exported the three props (6.7 min), and one review checked them (9.1 min). The review approved the mask and the device with suggestions. The fins did not pass.

The findings come from the commit messages of the fixes.

| Fix loop | Minutes | Main findings of the review before it |
|---|---|---|
| 1 | 51 | Gear copies not visible in the water clips; hair, toes, chin, and painted shadows; hands do not hold the props; arms, scarf, and gear go through each other; weak walk, jump, and idle |
| 2 | 62 | Hair not wild, head not 0.28 m, face keys and paint not clean, thin neoprene, mask strap not visible; hands in the mask, collapsed fists, foot slide, jump without height |
| 3 | 36 | Hair without points, scarf does not look like cloth, mask does not rest on the hip, fins do not hold the feet, no look at the device, jumps in clips |
| 4 | 37 | Shoulders, face, hairline, harness, mask, scarf, and gear places against the sheet; collisions and wrist bends in the clips |

## Open faults at the end of the run

Character (review 5: changes needed; the load test passes):

| Severity | Fault |
|---|---|
| High | The shoulders collapse in `jump` |
| High | Without the fins, a bare board hangs from the back |
| High | The wetsuit is almost one flat tone |
| High | The lower edge of the hair shows as a headband |
| Medium | The fists in `pose_fins` and `pose_boast` are not correct |
| Low | The mask can jump 11.6 mm |
| Low | The left arm swings wide in `walk-loop` |
| Low | The ends of the scarf spread in `run-loop` |

Props:

| Prop | Severity | Fault |
|---|---|---|
| Fins | High | Skin shows through the foot pockets in `swim-loop` |
| Fins | not given | One blade has a brown shadow patch |
| Mask | Low | The fingertips do not touch the mask |
| Mask | Low | The strap goes through the skirt |
| Mask | Low | The head strap appears only in later clips |
| Device | Low | The fingertips go into its back |
| Device | Low | Some painted details are not clean |

The comments of the user are in `user-feedback.md`.

## Differences from the plan

- The story, the asset sheet, and the board came from B2. Steps 1 and 2 did not run.
- The props have no asset sheets and no boards. One agent exported them from the gear of the character.
- S3-T4 is `blocked`: the fins did not pass, and the user kept the faults.
- The user accepted the character with open High faults.

## Blender MCP server

Not measured.

## Headless server

Checked: the Python scripts in `blender/` of the story branch (commit ef2a944), with a text search. The scratch scripts of the agents were not checked.

| Feature | Use in B2f | On a headless server |
|---|---|---|
| Blender MCP add-on in an open window | not measured | - |
| EEVEE render engine | Not found | - |
| Cycles render and texture bake | Not found. `character/paint.py` paints the textures with its own code | - |
| Workbench render | `character/preview.py`, `character/sheet.py` | Needs a GPU context. Not tested on a server |
| Viewport render, screenshot, sculpt or paint with a brush | Not found | - |
| Path `/Applications/Blender.app` in scripts | Not found | - |

## Comparison with B2

B2 and B2f used the same suite (28edf35) and the same old limits (4 fix loops for each attempt, 3 attempts). The model of the Blender step changed from `opus` to `fable`, both with medium effort. B2f started from the frozen story, sheet, and board of B2. There is one run for each model, thus a difference can also be chance.

| Number | B2 | B2f |
|---|---|---|
| Agent time for creation, fix loops, reviews, and props | 317 min | 293 min |
| Agent tokens for the same work | 2.9 M | 2.6 M |
| First creation of the character | 62 min | 54 min |
| Fix loops and fix time | 4, 185 min | 4, 185 min |
| Character scores of 4 | 9 of 9 | 6 of 9 (surface, deformation, concept: 3) |
| State of the character | passed | accepted by the user, changes needed |
| State of the props | all passed | mask and device approved, fins blocked |
| Character triangles without gear (measured now) | 28,196 | 28,402 |

The B2 numbers for the same work are 90 min and 0.54 M (first work), 185 min and 0.81 M (fix loops), and 42 min and 1.56 M (reviews).

The user sees B2f as worse in rigging and texturing, a little better in modelling, and mixed in the animations ("a hit or a miss").
