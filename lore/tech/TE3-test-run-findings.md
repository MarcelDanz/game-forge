# TE3: Findings from the test runs

Status: draft
Serves: TE1
Related: TE2

## Goal

Collect what the test runs of TE2 show, so that the suite gets better. Add each new finding at the end. A finding does not change the suite until a task does the change.

## Findings

| ID | Found in | Finding | Change that is necessary | State |
|---|---|---|---|---|
| TE3-F1 | Phase 1 | No guideline says if an animation can move the character | Add an animation guideline to the suite: all animations stay in place. If an action moves the character, the game does this movement, not the animation | Open |
| TE3-F2 | Phase 1 | A story worktree gets only committed files. The workspace does not commit the suite, so a worktree has no `.claude/scripts/` | Make the scripts available in a worktree before P2-5 | Done: a `post-checkout` hook in the workspace (TE2, "Worktree hook") |
| TE3-F3 | Phase 1 | The viewer uses only white ambient light (AR1-R15). The normal map, the roughness, and the shine are almost not visible in it. The rule "metallic is 0" is not tested | Decide how to judge these maps. Test the metallic rule with the viewer in P2-1 | Open |
| TE3-F4 | Phase 1 | AR1 gives requirements for the viewer that TE2 does not have: ambient light only (AR1-R15) and the optional offsets in `props.json` (AR1-R13) | Add these requirements to the viewer of P2-1 and P2-2 | Open |
| TE3-F5 | Run B1 | The retry rule throws away the full story after three fix loops. For a long asset pipeline, this loses too much work | Retry only the failed step, from the commit of the last step that passed (TE1-R16 to TE1-R18). Add it to the suite with `asset-pipeline` in phase 3 | Open: the rule is in TE1, the suite is not changed |
| TE3-F6 | Run B1 | The command-line tools of the Blender MCP server did not find Blender. From task 3, the artists mostly ran the installed Blender from the command line | Give the MCP server the correct Blender path, or decide that the command line is the method | Open |
| TE3-F7 | Run B1 | The main session gave each new agent notes from earlier reports. `next-task` asks only for the task ID and the story file. The runs can thus differ in what the agents know | Say in `next-task` which information an agent gets | Open |
| TE3-F8 | Run B1 review | The viewer shows a prop only in the hand of the character. The user cannot examine a prop by itself | Add a dropdown for the props. The main view shows the prop | Done |
| TE3-F9 | Run B1 review | The game designer and the art director put much effort into the character description, more animations, and art style detail. In earlier use of the suite, this part was much shorter. The suite does not tell these agents what a style guide and a character specification must contain | Give the two agents this guidance, in their skills, in new skills, or in the convention files that they read with their skills | Open |
| TE3-F10 | Run B1 analysis | The run keeps no record of the time of each activity. The wait time for renders needs the transcripts of the agents (`benchmark/runs/B1/analysis.md`). A run with renders also builds, so the pure render time is not known | Record the time of each render in the scripts, and keep the transcripts until the analysis is done | Open |
