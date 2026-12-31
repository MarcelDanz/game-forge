---
name: asset-final-review
description: The final list and the method of the review of a finished 3D asset. Start it through asset-review with the phase "final".
---

# ASSET-FINAL-REVIEW

## Final list

| Criterion | Target | Check |
|---|---|---|
| Silhouette | Good silhouette and form | Score |
| Proportions | Match the asset sheet and the reference board | Score, height |
| Face | Clear and correct, also in motion | Score |
| Surface | Visible surface detail | Score |
| Materials | PBR textures with wear and a clear difference between materials | Score |
| Deformation | No clipping and no volume loss in the test poses | Score, numbers |
| Motion | Correct weight and timing, no foot slide | Score, numbers |
| Style | Obeys the style guide | Score |
| Concept | Has each must-have item, and each part that a sentence of the board names | Score |
| Texel density | Even. Mostly 2K to 4K textures | Numbers |
| Mesh | Clean topology and UVs, correct weights, in budget, with LODs | Numbers |

Use only the lines that apply. A rigid prop has no face, no deformation, and no motion. Write `n/a` for such a line, with the reason.

## Method

The script runs Blender in the background. It reads `.blend` and `.glb` files and changes none. Use `--hide <name,name>` when the file holds objects of two states, such as a mask on the face and a mask on the hip.

1. Read the asset sheet, the art documents that it names, and the style guide. Look at each image in `references`.
2. Render your own views. Do not use the renders of the maker. Add one render for each distance in `camera_distance_m`, each clip, and each test pose:

   ```bash
   bash .claude/scripts/asset.sh render <file> reports/renders/review
   bash .claude/scripts/asset.sh render <file> reports/renders/review --views quarter --distance 6
   bash .claude/scripts/asset.sh render <file> reports/renders/review --views quarter --action walk --frame 10
   ```

3. Compare the model with the asset sheet and the board, as "Use the board" of `.claude/conventions/asset-concept-conventions.md` says. For each sentence of the board, say if the model has the named part, and give the render that shows it.

4. Measure the numbers. The script gives PASS or FAIL for the triangles, the materials, and the height of the sheet. Judge the other numbers, such as open edges, UV overlap, and texel density:

   ```bash
   bash .claude/scripts/asset.sh check <file> --sheet lore/art/assets/<id>_<name>.md
   ```

5. Look closely at the parts where faults hide. Render close views, in the rest pose and in the deepest bend of each:

   - Hands and fingers.
   - Elbows, knees, hips, and shoulders.
   - The shape of the head, and how the hair joins it.
   - Each piece of gear: its shape, and how it is attached to the body.
   - The outline from each side: a limb or a part that sticks out and confuses the shape.

6. Judge each clip that moves the body, such as walk, run, swim, and jump. Search the web for how this movement looks in real life: its key poses, their order, and their timing. Search only for the name of the movement. Send no text or image of the project. Render a sequence of frames of the clip, from the side and from three-quarter, and compare pose by pose. A clip that a player would call unnatural gets 3 or less on Motion.
7. Give each line a score or a result, and the evidence. For each line, first list each fault that you saw, then give the score. A fault that a player can see gives 3 or less, also when you would call it small.
