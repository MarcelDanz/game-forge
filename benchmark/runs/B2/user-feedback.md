# Run B2: feedback of the user on the character (commit 86f525d), said in the B2 session
- The user accepts the run once all assets are properly exported.
- Better than B1: walk and run animations; the fins (not deformed now).
- Worse than B1: most poses; the design of the mask.
- The pouch is too big for the device when the hand is not in the pouch.
- "Modeling teeth is a completely wrong approach for this art style."
- The character looks like 15, not 13.
- The scarf does not fall close to the body; it hangs with a distance.
- Final review state: all scores 4, two medium findings open (mask strap through left forearm in put_on_mask 0-16; teeth slit in smirk_right). Step 3: 1 attempt, 4 fix loops.
- Textures look less painted than in the last run.
- Theory of the user: too many reference images confuse the agent (B2 board: 26 accepted images). Plan of the user: see how the next runs behave with the same references.

## Pipeline findings of run B2 (main session)
- Props were never made as files in the character task; story order left hands empty until the prop tasks. The user expected prop files from the character maker.
- The user accepted export of the prop files from the gear designs: no prop sheets, no prop boards (steps 1 and 2 skipped).
- Export changed the arm and finger poses of put_on_mask and pose_fins in the accepted character (hands did not hold the props).
- Maker note: the Blender glTF exporter drops the rotation of a bone with scale 0.
