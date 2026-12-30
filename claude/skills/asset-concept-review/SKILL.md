---
name: asset-concept-review
description: The checks of the concept step, its blockout, and its reference sheet. Start it through asset-review with the phase "concept".
---

# ASSET-CONCEPT-REVIEW

Look at each image before you judge it. A view that does not exist fails.

## Gate of the step

Find the current concept step from the images in `lore/art/style/` or `lore/art/assets/<id>/`. Its gate is the column "Continue when" in `.claude/conventions/asset-concept-conventions.md`.

## Blockout (B5)

- Each must-have item is visible in one view or more.
- The height is equal to the asset sheet.
- No part passes through another part in a pose test.
- The files and the detail level are as in "Blockout" of that file.

## Reference sheet (B8)

1. For each view, lay the reference over the B5 render:

   ```bash
   bash .claude/scripts/asset.sh compare B5_front.png B8_front.png reports/overlay_front.png
   ```

2. Look at the overlay. Red is only in the render. Blue is only in the reference. List each place where the outlines differ. Give each view a score for the outline match with the score scale of `asset-review`. It passes with 4 or more. The number `silhouette_overlap` only helps to compare two tries.
3. For each place, write a correction prompt that names the view, for example: `Side view: the backpack ends at the hips in my render. Yours ends at the knees. Keep my outline.`

The same file gives the limit of tries.
