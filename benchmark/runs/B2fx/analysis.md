# B2fx: Run analysis

Compare this file with the `analysis.md` of other runs. Keep the same sections and rows.

## Key numbers

| Number | B2fx |
|---|---|
| Run time | 11 h 47 min from the start of the attempt to the last commit (2027-01-01 21:00 to 2027-01-02 08:47). It includes two usage limits |
| Agents | 11 calls (creation, 5 reviews, 4 fix loops, prop export) |
| Agent time | 561 min (creation and prop export possibly only in part) |
| Fix loops | 4 |
| Attempts for each step | 1 |
| Agent tokens (without the main session) | 2.88 M |
| Time in Blender runs with renders | not measured |
| Time to study images | not measured |
| Tasks that used the Blender MCP server | not measured |

## Method

Times and tokens come from `run-report.md`, the report of the run session. They are the numbers that the app reported. `analyze-run.py` did not run on this run, and the session of the storage did not read agent transcripts. Thus the split of the time into activities is "not measured". The creation and the prop export were resumed after a usage limit, and their numbers possibly cover only the part after the resume.

The 5-hour usage limit took about 37 min (about 21:55 to 22:32), during the creation. A Fable limit stopped the prop export (agent start 08:11, resumed before 08:41). Its length is not available. Neither limit is a fix loop or an attempt.

The renders in `renders/` were made at storage time from the stored GLB files (headless Blender, Workbench, flat light, base color). Each image shows the middle frame of a clip, or the pose. Views: front, both three-quarter views, back. A prop is in the hand in the clip or pose of `viewer/props.config.json`, with its offset of `props.json`.

The scores in `scores.json` are from review 5 of the character (3 for surface, deformation, motion, and concept, 4 for the other scores, the numbers pass). The review reports are not stored. The props have no scores, because no reviewer checked them.

Measured at storage time on `character.glb`, without the gear copies: 26,630 triangles (limit 30,000) and one material. The mesh is 1.55 m high with the hair. The gear copies have 290 (device), 920 (each fin), 1,840 (fins on the back), 1,040 (mask on the hip), and 1,280 (mask on the face) triangles.

## Time by process step, in minutes

| Process step | Tasks | All | Part |
|---|---|---|---|
| Story plan | - | not run | - |
| Specification (asset sheet and its review) | T1 | not run | - |
| Concept (reference board) | T1 | not run | - |
| Creation: model, paint, rig, clips | T1 | 71 | 13 % |
| Fix loops of the creation | T1 | 433 | 77 % |
| Reviews of the character | T1 | 45 | 8 % |
| Export of the props, without review | T2 to T4 | 12 | 2 % |

The story, the sheet, and the board were frozen inputs.

## Time by agent, in minutes

| Agent and work | All | Tokens |
|---|---|---|
| `blender-artist`, first work (character and prop export) | 83 | 0.64 M |
| `blender-artist`, fix loops | 433 | 0.95 M |
| `asset-reviewer`, 5 reviews | 45 | 1.29 M |
| `art-director`, asset sheet | not run | - |
| `concept-artist`, board | not run | - |
| `planner`, story | not run | - |

## Tasks, ranked by fix loops and fix time

| Rank | Task | Fix loops | Fix minutes | All minutes | Cause |
|---|---|---|---|---|---|
| 1 | T1 character | 4 | 433 | 549 | See the table below |

T2 to T4 had no fix loop and no review. One agent exported the three props in one call (12 min, 0.35 M).

The findings come from the commit messages of the fixes.

| Fix loop | Minutes | Main findings of the review before it |
|---|---|---|
| 1 | 121 | Wink on the wrong eye; skin and gear through other parts; harness does not hold the fins; weak jump, run, walk, and swim; flat hair, stiff scarf, rough lines |
| 2 | 107 | Hands through the head, waist, and thighs; no grip on the device; high crouch; fins and hair cut other parts in the swim; paint marks and spots; flat sole, open foot pocket, two mask meshes |
| 3 | 134 | Hair and scarf do not trail in the run; body covers the belt in the crouches; fins do not lie on the back; mask, fins, and paint against the board |
| 4 | 72 | Mask on the hip flips in the run; arms snap in the jump; mask without head strap; closed hand shows no fingers; light line in the shadow below the jaw |

## Open faults at the end of the run

Character (review 5: changes needed; the load test passes). Review 5 found 6 High faults and 4 Low faults:

| Severity | Fault |
|---|---|
| High | The right hand and the left forearm flip in one frame of `put_on_mask` |
| High | The shoulders fold when the arms are up |
| High | The harness makes a sack below each armpit |
| High | In `run-loop`, the scarf goes into the hair and the straps go into the arms |
| High | The suit is flat, with no folds |
| High | The sole and the heel have a wrong form (flat sole, angular heel) |
| Low | The grin is small |
| Low | The mask cord is stiff |
| Low | White patches in the eyes |
| Low | The knee snaps in `jump` |

Props (reported by the artist, not reviewed):

| Prop | Fault |
|---|---|
| All | The fingers hold the prop, not the palm (against S4-T2-AC3, S4-T3-AC2, S4-T4-AC3) |
| Mask | The prop has no head strap, but `GearMaskFace` has one (240 more triangles). S4-T2-AC4 fails in part |
| Fins | The artist chose the place of the fins in the hand. 2 triangles of `GearFinsBack` are different |
| All | No Godot scene tests the offsets |

The comments of the user are in `user-feedback.md`.

## Differences from the plan

- The story, the asset sheet, and the board were frozen inputs. Steps 1 and 2 did not run.
- The props have no review. S4-T2 to S4-T4 are `done` because the user accepted the outcome.
- The user accepted the character with open High faults. S4-T1-AC1 fails; AC2 to AC9 passed in review 5.
- The asset sheet AR1-A1 names criteria of another story. The criteria of S4 were used.
- A safety check denied one delete command of the creation agent. The agent ran it again with the literal path and deleted 73 of its own old renders.
- The story branch is not merged, and the story is not finished.

## Blender MCP server

Not measured.

## Headless server

Checked: the Python and shell scripts in `blender/` of the story branch (commit d6dc89f), with a text search. The scratch scripts of the agents were not checked.

| Feature | Use in B2fx | On a headless server |
|---|---|---|
| Blender MCP add-on in an open window | not measured | - |
| EEVEE render engine | Not found | - |
| Cycles render and texture bake | Not found | - |
| Workbench render | `character/preview.py` | Needs a GPU context. Not tested on a server |
| Viewport render, screenshot, sculpt or paint with a brush | Not found | - |
| Path `/Applications/Blender.app` in scripts | Default in `character/run_all.sh` | `BLENDER_PATH` replaces it |

## Comparison with B2f and B2

All three runs used the old limits (4 fix loops for each attempt, 3 attempts). The Blender step was `opus` with medium effort in B2, `fable` with medium effort in B2f, and `fable` with `xhigh` effort in B2fx. There is one run for each setting, thus a difference can also be chance.

| Number | B2 | B2f | B2fx |
|---|---|---|---|
| Agent time for creation, fix loops, reviews, and props | 317 min | 293 min | 561 min |
| Agent tokens for the same work | 2.9 M | 2.6 M | 2.88 M |
| First creation of the character | 62 min | 54 min | 71 min (possibly in part) |
| Fix loops and fix time | 4, 185 min | 4, 185 min | 4, 433 min |
| Character scores of 4 | 9 of 9 | 6 of 9 | 5 of 9 (surface, deformation, motion, concept: 3) |
| State of the character | passed | accepted by the user, changes needed | accepted by the user, changes needed |
| State of the props | all passed | mask and device approved, fins blocked | done, not reviewed |
| Character triangles without gear | 28,196 | 28,402 | 26,630 |

Compared with B2f, the user sees B2fx as worse in texturing, animations, and modelling, and better in rigging (weights). `xhigh` effort took 1.9 times the agent time for a similar number of tokens. The user did not compare B2fx with B2.
