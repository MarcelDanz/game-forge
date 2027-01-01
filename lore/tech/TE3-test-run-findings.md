# TE3: Findings from the test runs

Status: draft
Serves: TE1
Related: TE2

## Goal

Collect what the test runs of TE2 show, so that the suite gets better. Add each new finding at the end. A finding does not change the suite until a task does the change.

## Findings

| ID | Found in | Finding | Change that is necessary | State |
|---|---|---|---|---|
| TE3-F1 | Phase 1 | No guideline says if an animation can move the character | Rule of the user: each baked clip starts and ends in the same place. It can move inside the clip. The art file of phase 3 uses this rule in place of AR1-R14 | Done in the suite, not in the art file |
| TE3-F2 | Phase 1 | A story worktree gets only committed files. The workspace does not commit the suite, so a worktree has no `.claude/scripts/` | Make the scripts available in a worktree before P2-5 | Done: a `post-checkout` hook in the workspace (TE2, "Worktree hook") |
| TE3-F3 | Phase 1 | The viewer uses only white ambient light (AR1-R15). The normal map, the roughness, and the shine are almost not visible in it. The rule "metallic is 0" is not tested | Decide how to judge these maps. Test the metallic rule with the viewer in P2-1 | Open |
| TE3-F4 | Phase 1 | AR1 gives requirements for the viewer that TE2 does not have: ambient light only (AR1-R15) and the optional offsets in `props.json` (AR1-R13) | Add these requirements to the viewer of P2-1 and P2-2 | Open |
| TE3-F5 | Run B1 | The retry rule throws away the full story after three fix loops. For a long asset pipeline, this loses too much work | Retry only the failed step, from the commit of the last step that passed (TE1-R16 to TE1-R18). Add it to the suite with `asset-pipeline` in phase 3 | Replaced by TE3-F16 |
| TE3-F6 | Run B1 | The command-line tools of the Blender MCP server did not find Blender. From task 3, the artists mostly ran the installed Blender from the command line | Give the MCP server the correct Blender path, or decide that the command line is the method | Done: headless Blender from the command line is the method. The open Blender is the exception |
| TE3-F7 | Run B1 | The main session gave each new agent notes from earlier reports. `next-task` asks only for the task ID and the story file. The runs can thus differ in what the agents know | Say in `next-task` which information an agent gets | Open |
| TE3-F8 | Run B1 review | The viewer shows a prop only in the hand of the character. The user cannot examine a prop by itself | Add a dropdown for the props. The main view shows the prop | Done |
| TE3-F9 | Run B1 review | The game designer and the art director put much effort into the character description, more animations, and art style detail. In earlier use of the suite, this part was much shorter. The suite does not tell these agents what a style guide and a character specification must contain | Give the two agents this guidance, in their skills, in new skills, or in the convention files that they read with their skills | Open |
| TE3-F10 | Run B1 analysis | The run keeps no record of the time of each activity. The wait time for renders needs the transcripts of the agents (`benchmark/runs/B1/analysis.md`). A run with renders also builds, so the pure render time is not known | Record the time of each render in the scripts, and keep the transcripts until the analysis is done | Open |
| TE3-F11 | Calibration P3-8 | `asset-reviewer` gave the original B1 character only 4 and 5. The user gave it 3, 3, 3 and 2 on silhouette, proportions, deformation and motion. A "small fault" nearly always gets 4 | Make the score scale strict, with the reasons of the user as examples. Calibrate again | Changed: close views of hands and joints, movement compared with real life, visible fault gives 3 or less. Second run on D: 6 of 8 scores equal to the user, 2 differ by 1 |
| TE3-F12 | Calibration P3-8 | The reviewer found the grain and the broken knee, but not the head that is 1.4 times too big. It saw the height of 1.771 m and judged the proportions by eye. No asset sheet and no reference existed | The reviewer must compare measured proportions with the specification. Calibrate with an asset sheet that has `height_m` and with references | Open |
| TE3-F13 | P2-5 | `task.sh next` fails on each `###` heading that is not a task. `plan-story` does not say this | Say it in `plan-story`, or make `task.sh` ignore other headings | Open |
| TE3-F14 | P2-4 | The Godot conventions name Godot 4.7. The test project uses 4.8 | Change the version in the conventions | Open |
| TE3-F15 | Calibration P3-8 | `render.py` showed the wrong facial expression in clips and poses | Assign all slots of a clip | Done, not committed |
| TE3-F16 | User, during run B2 | Asset work is much more iterative than code work. Each fix loop fixes more errors than it adds, which is not so for code. A limit of four loops and a new start throw away progress | One attempt for each step with 12 fix loops, only for the asset pipeline (TE1-R16 to TE1-R18) | Done in the suite. Used from the first run after B2fx |
