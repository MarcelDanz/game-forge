# Run B2s: end state (2027-01-02). Do not give this file to an agent.

## User findings (the user's own words)
"My findings:
It is the worst of all of them. This doesn't even remotely cover our criteria.

I accept it as this run's result."

## State
- Branch feat/nerit-assets-b2s, worktree .claude/worktrees/nerit-assets-b2s, head c060ea7. Not merged, not finished.
- Art commits: character 68b27e8, props bfe5044.
- S5-T1 to S5-T4: done (user acceptance). Load test: LOAD PASS for the 4 GLB files (12 animations on the character).
- Log: benchmark/workspace/reports/asset-pipeline/AR1-A1.log (also AR1-A2, A3, A4 .log).

## Loops and attempts
- Character: 1 attempt, 4 fix loops. Review 5 "changes needed": Silhouette 4, Proportions 4, Face 3, Surface 4, Materials 4, Deformation 3, Motion 2, Style 4, Concept 3. Texel and mesh pass. AC2-AC9 pass, AC1 fails.
- Props: 1 attempt, 0 loops, no prop review.
- Note: the reviewer gave 5 of 9 lines a score of 4; the user rates this the worst run.

## Agents (blender-artist: sonnet, medium). Tokens and time as the app reported them
| Agent | Tokens | Minutes |
|---|---|---|
| creation | 296,756 | 22.8 |
| review 1 | 234,626 | 5.0 |
| fix loop 1 | 200,154 | 40.2 |
| review 2 | 239,811 | 5.9 |
| fix loop 2 | 354,928 | 32.6 |
| review 3 | 252,916 | 10.6 |
| fix loop 3 | 339,456 | 36.2 |
| review 4 | 282,352 | 8.4 |
| fix loop 4 | 113,589 | 55.2 |
| review 5 | 312,133 | 8.6 |
| prop export | 96,420 | 1.8 |
Sum: 2,723,141 tokens (blender-artist 1,401,303; asset-reviewer 1,321,838). Main session not included.

## Time
2027-01-02 08:49 to 12:47 (+07). No usage limit stop.

## Open faults
Character (review 5): front scarf end jitters (up to 159 mm in one frame); scarf goes through the chest and itself; iris leaves the eye in check_device blinks; mask does not hang from the belt loop; open fin heels; left sole floats in idle-loop; wrist skin through the sleeve in check_device; thumb hidden in pose_boast; cut mask strap ends in bind pose; device copy cuts the thigh.
Props (artist report, not reviewed): first gear copies as they are; mask 10 mm and 5 degrees off the hip copy in put_on_mask frame 0; no long head strap on the mask prop; fin place chosen by the artist, crowded, overlap not measured.

## Other
- The user asked for the props before the decision ("it again didn't export the props"). For later runs: export the props right after the character, before the user review.
- Viewer: scratchpad viewer-site, runs/B2s, http://127.0.0.1:8137/viewer/?data=../runs (server task bygcvrn5r).
