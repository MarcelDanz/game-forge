# B2s: Run analysis

Compare this file with the `analysis.md` of other runs. Keep the same sections and rows.

## Key numbers

| Number | B2s |
|---|---|
| Run time | 3 h 58 min from the start of the attempt to the last commit (2027-01-02 08:49 to 12:47). The wait for the user is not available |
| Agents | 11 calls (creation, 5 reviews, 4 fix loops, prop export) |
| Agent time | 227 min |
| Fix loops | 4 |
| Attempts for each step | 1 |
| Agent tokens (without the main session) | 2.72 M |
| Time in Blender runs with renders | not measured |
| Time to study images | not measured |
| Tasks that used the Blender MCP server | not measured |

## Method

Times and tokens come from `run-report.md`, the report of the run session. They are the numbers that the app reported. `analyze-run.py` did not run on this run, and the session of the storage did not read agent transcripts. Thus the split of the time into activities is "not measured".

The renders in `renders/` were made at storage time from the stored GLB files (headless Blender, Workbench, flat light, base color). Each image shows the middle frame of a clip, or the pose. Views: front, both three-quarter views, back. A prop is in the hand in the clip or pose of `viewer/props.config.json`, with its offset of `props.json`. The figure is smaller in these images than in the images of B2fx.

The scores in `scores.json` are from review 5 of the character (2 for motion, 3 for face, deformation, and concept, 4 for the other scores, the numbers pass). The review reports are not stored. The props have no scores, because no reviewer checked them.

Measured at storage time on `character.glb`, without the gear copies: 29,688 triangles (limit 30,000) and one material. The mesh is 1.55 m high with the hair. The gear copies have 696 (device), 924 (each fin), 1,848 (fins on the back), and 1,368 (each mask) triangles.

## Time by process step, in minutes

| Process step | Tasks | All | Part |
|---|---|---|---|
| Story plan | - | not run | - |
| Specification (asset sheet and its review) | T1 | not run | - |
| Concept (reference board) | T1 | not run | - |
| Creation: model, paint, rig, clips | T1 | 23 | 10 % |
| Fix loops of the creation | T1 | 164 | 72 % |
| Reviews of the character | T1 | 39 | 17 % |
| Export of the props, without review | T2 to T4 | 2 | 1 % |

The story, the sheet, and the board were frozen inputs.

## Time by agent, in minutes

| Agent and work | All | Tokens |
|---|---|---|
| `blender-artist`, first work (character and prop export) | 25 | 0.39 M |
| `blender-artist`, fix loops | 164 | 1.01 M |
| `asset-reviewer`, 5 reviews | 39 | 1.32 M |
| `art-director`, asset sheet | not run | - |
| `concept-artist`, board | not run | - |
| `planner`, story | not run | - |

## Tasks, ranked by fix loops and fix time

| Rank | Task | Fix loops | Fix minutes | All minutes | Cause |
|---|---|---|---|---|---|
| 1 | T1 character | 4 | 164 | 226 | See the table below |

T2 to T4 had no fix loop and no review. One agent exported the three props in one call (1.8 min, 0.10 M).

The findings come from the commit messages of the fixes.

| Fix loop | Minutes | Main findings of the review before it |
|---|---|---|
| 1 | 40 | Skin through the fins and the suit; contacts and sliding feet in the clips; gear does not lie on the body; head and hair do not match the references |
| 2 | 33 | Hair, face, gear and cloth that go through the body, grip of the hands, swagger and run do not reach the sheet |
| 3 | 36 | Buttocks through the fins, thumbs through the mask, strap does not reach the mask, scarf does not trail in the run, thin straight hair ends, wrong walk, mask clip, and crouch pose |
| 4 | 55 | Limbs and cloth that cross, stiff scarf and mask strap, flat hair, weak jump stretch, dark toes, loose belt loop |

## Open faults at the end of the run

Character (review 5: changes needed; the load test passes). `run-report.md` gives no severity:

- The front end of the scarf jitters (up to 159 mm in one frame).
- The scarf goes through the chest and through itself.
- The iris leaves the eye in the blinks of `check_device`.
- The mask does not hang from the belt loop.
- The heels of the fins are open.
- The left sole floats in `idle-loop`.
- Skin of the wrist shows through the sleeve in `check_device`.
- The thumb is hidden in `pose_boast`.
- The ends of the mask strap are cut in the bind pose.
- The copy of the device cuts the thigh.

Props (reported by the artist, not reviewed):

| Prop | Fault |
|---|---|
| All | They are the first gear copies as they are |
| Mask | 10 mm and 5 degrees off the copy on the hip in the first frame of `put_on_mask` (against S5-T2-AC3) |
| Mask | The prop has no long head strap |
| Fins | The artist chose the place of the fins in the hand. The place is crowded, and the overlap is not measured |

The comments of the user are in `user-feedback.md`.

## Differences from the plan

- The story, the asset sheet, and the board were frozen inputs. Steps 1 and 2 did not run.
- The props have no review. S5-T2 to S5-T4 are `done` because the user accepted the outcome.
- The user accepted the character with open faults. S5-T1-AC1 fails; AC2 to AC9 passed in review 5.
- The user had to ask for the export of the props before the decision.
- The story branch is not merged, and the story is not finished.

## Blender MCP server

Not measured.

## Headless server

Checked: the Python scripts in `blender/` of the story branch (commit c060ea7), with a text search. The scratch scripts of the agents were not checked.

| Feature | Use in B2s | On a headless server |
|---|---|---|
| Blender MCP add-on in an open window | not measured | - |
| EEVEE render engine | Not found | - |
| Cycles render and texture bake | Not found. `character/paint.py` paints the textures with its own code | - |
| Workbench render | `prop_mask/export_props.py` | Needs a GPU context. Not tested on a server |
| Viewport render, screenshot, sculpt or paint with a brush | Not found | - |
| Path `/Applications/Blender.app` in scripts | Not found | - |

## Comparison with B2, B2f, and B2fx

All four runs used the old limits (4 fix loops for each attempt, 3 attempts). The Blender step was `opus` with medium effort in B2, `fable` with medium effort in B2f, `fable` with `xhigh` effort in B2fx, and `sonnet` with medium effort in B2s. There is one run for each setting, thus a difference can also be chance.

| Number | B2 | B2f | B2fx | B2s |
|---|---|---|---|---|
| Agent time for creation, fix loops, reviews, and props | 317 min | 293 min | 561 min | 227 min |
| Agent tokens for the same work | 2.9 M | 2.6 M | 2.88 M | 2.72 M |
| First creation of the character | 62 min | 54 min | 71 min (possibly in part) | 23 min |
| Fix loops and fix time | 4, 185 min | 4, 185 min | 4, 433 min | 4, 164 min |
| Character scores of 4 | 9 of 9 | 6 of 9 | 5 of 9 (surface, deformation, motion, concept: 3) | 5 of 9 (face, deformation, concept: 3; motion: 2) |
| State of the character | passed | accepted by the user, changes needed | accepted by the user, changes needed | accepted by the user, changes needed |
| State of the props | all passed | mask and device approved, fins blocked | done, not reviewed | done, not reviewed |
| Character triangles without gear | 28,196 | 28,402 | 26,630 | 29,688 |

B2s was the fastest run, but not the one with the fewest tokens. The user says that it is the worst of all runs and that it does not cover the criteria. The reviewer gave it the only score of 2 of the four runs (motion), but as many scores of 4 as B2fx.
