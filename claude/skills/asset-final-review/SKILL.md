---
name: asset-final-review
description: The final list, the score scale, and the measurements of a finished 3D asset. Start it through asset-review with the phase "final".
---

# ASSET-FINAL-REVIEW

## Final list

| Criterion | Target | Check |
|---|---|---|
| Silhouette | Good silhouette and form | Score, silhouette overlap |
| Proportions | Match the asset sheet and the references | Score, height |
| Face | Clear and correct, also in motion | Score |
| Surface | Visible surface detail | Score |
| Materials | PBR textures with wear and a clear difference between materials | Score |
| Deformation | No clipping and no volume loss in the test poses | Score, numbers |
| Motion | Correct weight and timing, no foot slide | Score, numbers |
| Style | Obeys the style guide | Score |
| Concept | Matches the references | Score |
| Texel density | Even. Mostly 2K to 4K textures | Numbers |
| Mesh | Clean topology and UVs, correct weights, in budget, with LODs | Numbers |

Use only the lines that apply. A rigid prop has no face, no deformation, and no motion. Write `n/a` for such a line, with the reason.

## Score scale

| Score | Meaning | Example for Silhouette |
|---|---|---|
| 5 | A professional game artist would ship it | You name the character from the black shape alone |
| 4 | Small faults that a player does not see at game distance | One strap is a little thick |
| 3 | A player sees the fault | The backpack merges into the body |
| 2 | A large fault. The part needs new work | The legs read as one block |
| 1 | Missing or broken | Half of the outline is wrong |

The asset passes only when each score is 4 or more and each number is in its limit. Do not use a half score. Do not average the scores.

## Method

1. Read the asset sheet, the art documents that it names, and the style guide.
2. Render your own views to `reports/renders/review/`: front, back, left, right, three-quarter, one view at each distance in `camera_distance_m`, each clip, and each test pose. Do not use the renders of the maker.
3. Compare each render with the references side by side.
4. Measure the numbers with the script. It takes a `.blend` or a `.glb` file:

   ```bash
   "${BLENDER_PATH:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 --python .claude/skills/asset-final-review/measure.py -- <file>
   ```

5. Give each line a score or a result, and the evidence.
