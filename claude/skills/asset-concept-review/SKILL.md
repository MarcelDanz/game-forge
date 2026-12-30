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

1. Lay each view of the reference sheet over the B5 render of the same view at 50%.
2. List each place where the outlines differ.
3. For each place, write a correction prompt that names the view, for example: `Side view: the backpack ends at the hips in my render. Yours ends at the knees. Keep my outline.`

The same file gives the limit of tries.
