# Run B2fx: end state (2027-01-02). Do not give this file to an agent.

## User findings (the user's own words)
"I reviewed the props and the model with all animations.
My findings:
The texturing is worse than the medium-effort fable. Animations are worse than the medium fable. Modelling is worse than the medium fable. Rigging (weights) is better than the medium fable."

The user accepted the run outcome: "export the full model and props as the final result. We will accept this as the run outcome".

## State
- Branch feat/nerit-assets-b2fx, worktree .claude/worktrees/nerit-assets-b2fx, head d6dc89f. Not merged, not finished.
- Art commits: character 27dbc8d, props d1aa491.
- S4-T1 to S4-T4: done. Load test: LOAD PASS for the 4 GLB files (12 animations on the character).
- Log: benchmark/workspace/reports/asset-pipeline/AR1-A1.log (also AR1-A2, A3, A4 .log).

## Loops and attempts
- Character: 1 attempt, 4 fix loops. Review 5: "changes needed" (Surface, Deformation, Motion, Concept = 3; other scores 4; numbers pass; AC2-AC9 pass; AC1 fails).
- Props: 1 attempt, 0 loops, no prop review. The tasks are done by user acceptance.

## Agents (blender-artist: fable, xhigh). Tokens and time as the app reported them
| Agent | Tokens | Minutes |
|---|---|---|
| creation | 294,094 | 70.7 (possibly only the part after the resume) |
| review 1 | 245,635 | 10.0 |
| fix loop 1 | 157,926 | 120.9 |
| review 2 | 247,337 | 11.3 |
| fix loop 2 | 225,364 | 106.9 |
| review 3 | 274,455 | 6.5 |
| fix loop 3 | 363,627 | 133.9 |
| review 4 | 262,126 | 7.1 |
| fix loop 4 | 202,307 | 71.7 |
| review 5 | 260,342 | 10.2 |
| prop export | 347,199 | 12.1 (only the part after the resume) |
Sum: 2,880,412 tokens (blender-artist 1,590,517; asset-reviewer 1,289,895). Main session tokens not included.

## Time
Attempt start 2027-01-01 21:00 (+07). Last art commit 2027-01-02 08:41.
Waits: 5-hour usage limit about 37 min (about 21:55 to 22:32). Fable limit during the prop export (agent start 08:11, resumed by the user before 08:41). Both are not attempts or loops.

## Open faults
Character (review 5): 6 high (put_on_mask hand and forearm flip in one frame; shoulder fold with raised arms; harness sack below the armpits; run-loop scarf in hair and straps in arms; flat suit with no folds; flat sole and angular heel), 4 low (small grin, stiff mask cord, white patches in eyes, knee snap in jump).
Props (artist report, not reviewed): held in the fingers, not the palm; mask prop has no head strap but GearMaskFace has one (240 more triangles, S4-T2-AC4 fails in part); fin place in the hand is the artist's design; 2 triangles of GearFinsBack differ; offsets not tested in a Godot scene.

## Other
- The prop artist reported a direct message from the user: "don't fix just export the props with the model so this model is done." The main session did not see this message.
- A safety check denied one delete command of the creation agent (shell variable). The agent ran it again with the literal path and deleted 73 of its own old renders.
- The sheet AR1-A1 names criteria of another story. S4 criteria were used.
- Viewer: scratchpad viewer-site, runs/B2fx, http://127.0.0.1:8137/viewer/?data=../runs (server task b4ror10ch).
