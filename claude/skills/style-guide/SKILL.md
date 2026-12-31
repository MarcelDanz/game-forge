---
name: style-guide
description: Use this skill when a project has no art style, or the user wants a new one, before the first art is made. It makes the mood board and the short written style guide.
---

# STYLE-GUIDE

Read `.claude/conventions/style-guide-conventions.md` and `.claude/conventions/mood-board-conventions.md` first. They describe the process.

## Workflow

One call covers the work up to the next step that needs the user.

1. Check "Does the project have a style". If it has one and the user asked for no new one and no change, report it and stop.
2. Find the step from the files: no `candidates.json` is S1, images without a mark is S2, a marked board is S3. A request for a new style or a change is S1. A failed gate that the caller names is S1.
3. Do your part of the step. At S2, report that the main session must run `python3 .claude/scripts/photos.py review <folder>` in the background, give the user the address, and then start `art-director` again. Give the folder as an absolute path.
   At a failed gate, report the missing part. The main session starts `art-director` again with "new search for <group>", or shows the page again if only marks must change.
4. Commit your files with the type `docs` and the scope `art`.
5. Report the step, what the user must do, and the next step.

A report after S1:

```text
S1 done. 24 images wait for review.
Main session: run `python3 .claude/scripts/photos.py review /path/to/game/lore/art/style/board`
in the background, give the user the address, then start art-director again.
```
