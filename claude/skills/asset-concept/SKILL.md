---
name: asset-concept
description: Use this skill when you make the concept of a 3D asset, a mood board in its asset sheet. It gives the workflow of one call.
---

# ASSET-CONCEPT

Read `.claude/conventions/asset-concept-conventions.md` and `.claude/conventions/mood-board-conventions.md` first. They describe the process.

## Workflow

One call covers the work up to the next step that needs the user.

1. Read the asset sheet and the art documents. No asset sheet: report it. `art-director` writes it with the `asset-spec` skill.
2. Find the step from the files of the board: no `candidates.json` is C1, images without a mark is C2, a marked board is C3. A request for a change is C1. A failed gate that the caller names is C1.
3. Do your part of the step. At C2, report the folder of the board as an absolute path: the main session shows the marking page.
   At a failed gate, report the missing part. The main session starts `concept-artist` again with "new search for <group>", or shows the page again if only marks must change.
4. Commit your files with the type `docs` and the scope `art`.
5. Report the step, what the user must do, and the next step. After C3, report the gate as passed.

A report after C1:

```text
AR5-A1, C1 done. 21 images wait for review.
Board folder: /path/to/game/.claude/worktrees/keeper/lore/art/assets/AR5-A1/board
```
