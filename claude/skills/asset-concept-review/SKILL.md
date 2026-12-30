---
name: asset-concept-review
description: The checks of the concept step, its blockout, and its reference sheet. Start it through asset-review with the phase "concept".
---

# ASSET-CONCEPT-REVIEW

Look at each image before you judge it. A view that does not exist fails.

## Gate of the step

The caller names the step. No step: report that it is missing. Check the **Gate** of that step in `.claude/conventions/asset-concept-conventions.md`. The files that a gate needs differ by step and asset type: a file that the path does not have does not fail.

## Fresh check (A1)

Read only the section `## Art direction`, and nothing before it. Describe the game in your words, and list each question that you cannot answer from the page.

## Blockout (B5)

- Each must-have item is visible in one view or more.
- The height is equal to the asset sheet.
- No part passes through another part in a pose test.
- The files and the detail level are as in "Blockout" of that file.

## Reference sheet (B8)

1. For each view, lay the reference over the B5 render, with `<dir>` = `lore/art/assets/<id>`:

   ```bash
   bash .claude/scripts/asset.sh compare <dir>/B5_front.png <dir>/B8_front.png reports/overlay_front.png
   ```

2. Look at the overlay. Red is only in the render. Blue is only in the reference. List each place where the outlines differ. Give each view a score for the outline match with the score scale of `asset-review`. It passes with 4 or more. The number `silhouette_overlap` only helps to compare two tries. The overlay scales both images to one height, so it does not find a wrong total height.
3. For each place, write a correction prompt that names the view, for example: `Side view: the backpack ends at the hips in my render. Yours ends at the knees. Keep my outline.`

The conventions give the limit of tries.
