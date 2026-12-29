# B1: Run analysis

Compare this file with the `analysis.md` of other runs. Keep the same sections and rows.

## Key numbers

| Number | B1 |
|---|---|
| Run time | approximately 6 h |
| Agents | 48, one after the other |
| Agent time | 356 min |
| Fix loops | 8 |
| Attempts for each step | 1 |
| Agent tokens (without the main session) | 7.3 M |
| Time in Blender runs with renders | 79 min (22 %) |
| Time to study images | 71 min (20 %) |
| Tasks that used the Blender MCP server | 4 of 15 (T1 to T4) |

## Method

`python3 -I benchmark/analyze-run.py <session folder>` makes the time and MCP tables from the transcripts of the agents. The activities are:

- **Think and write:** the model works, and no tool runs. This includes to write and change scripts.
- **Study images:** the model time after the agent opened image files.
- **Blender run with renders:** a command that runs Blender and renders. It includes the wait for a detached job. The same command can also build, bake, or export, so the pure render time is less.
- **Blender run without renders:** build, paint, rig, animate, export, and measure.
- **Other shell command** and **Other tools and waits:** all other time.

## Time by process step, in minutes

B1 has no concept step. The concept documents GD1 and AR1 were fixed inputs.

| Process step | Tasks | Think and write | Study images | Blender with renders | Blender without renders | Other | All | Part |
|---|---|---|---|---|---|---|---|---|
| Story plan | - | 3 | 0 | 0 | 0 | 0 | 3 | 1 % |
| Model the character, face shape keys | T1, T2 | 18 | 15 | 3 | 22 | 2 | 59 | 17 % |
| Model and paint the props | T3 to T5 | 21 | 8 | 5 | 6 | 2 | 42 | 12 % |
| Paint the character | T6 | 7 | 7 | 22 | 8 | 2 | 48 | 13 % |
| Rig and gear copies | T7, T8 | 12 | 10 | 3 | 14 | 2 | 41 | 12 % |
| Animation and poses | T9 to T15 | 41 | 30 | 45 | 37 | 5 | 158 | 44 % |
| Final review | story | 1 | 1 | 1 | 2 | 0 | 5 | 1 % |

A cell can differ from the sum of its row by 1 because of rounding.

## Time by agent, in minutes

| Agent and work | Think and write | Study images | Blender with renders | Blender without renders | Other | All | Tokens |
|---|---|---|---|---|---|---|---|
| `blender-artist`, first work | 67 | 42 | 41 | 39 | 5 | 194 | 3.37 M |
| `blender-artist`, fix loops | 15 | 12 | 25 | 43 | 2 | 96 | 1.25 M |
| `art-director`, reviews | 19 | 17 | 13 | 7 | 7 | 63 | 2.62 M |
| `planner`, story | 3 | 0 | 0 | 0 | 0 | 3 | 0.07 M |

The tokens come from the task notifications. The main session added less than 10 minutes.

## Tasks, ranked by fix loops and fix time

| Rank | Task | Fix loops | Fix minutes | All minutes | Cause |
|---|---|---|---|---|---|
| 1 | T1 model | 2 | 23 | 46 | Loop 1: open mouth with teeth, hip ledge, hair tips, small hands. Loop 2: normals of the hands pointed in. Review 1 did not find this |
| 2 | T11 crouch | 1 | 35 | 51 | The left knee was inside the chest |
| 3 | T6 paint | 1 | 19 | 48 | The chin shadow looked like a beard |
| 4 | T7 rig | 1 | 9 | 25 | Parts went through each other in the test poses. The GLB did not change |
| 5 | T12 jump | 1 | 6 | 17 | A hair tip went through a fin |
| 6 | T2 face shape keys | 1 | 3 | 14 | The hair hid the raised eyebrow |
| 7 | T4 device | 1 | 1 | 13 | Three dots had a color that is not in the palette |

T3, T5, T8, T9, T10, T13, T14, T15, and the review of the story had no fix loop. The tasks T1, T11, and T6 used 77 of the 96 fix minutes.

## Blender MCP server

Calls of `execute_blender_code` (the calls that change or render):

| Task | First work | Fix loops | Then |
|---|---|---|---|
| T1 model | 9 | 12 and 14 | Also renders in a temporary scene of the open Blender window |
| T2 face shape keys | 8 | 3 | Renders from the command line |
| T3 mask | 4 | - | Build from the command line, because the MCP server could not start Blender in the background |
| T4 device | 0 | 0 | The server only read the open scene |
| T5 to T15 | 0 | 0 | Command line only (`Blender -b`) |

No reviewer used the server. The `..._for_cli` tools failed because `BLENDER_PATH` was not set (TE3-F6).

## Headless server

Checked: 564 scripts in the run scratchpad and the 8 scripts in the four `.blend` files.

| Feature | Use in B1 | On a headless server |
|---|---|---|
| Blender MCP add-on in an open window | T1 to T4. A T1 render script uses the window of the open Blender | Needs a change. The command line replaces it |
| EEVEE render engine | 48 scratch scripts | Needs a GPU or a software graphics driver on Linux. Not tested |
| Cycles render and texture bake | 23 scratch scripts, `paint_nerit.py` | Works on the CPU |
| Viewport render, screenshot, sculpt or paint with a brush | Not found | - |
| Path `/Applications/Blender.app` in scripts | 32 scratch scripts | The path must be a variable |

No script needs a person who operates the Blender window. From T5, all work ran in background mode on macOS. A run on a Linux server is not tested.
