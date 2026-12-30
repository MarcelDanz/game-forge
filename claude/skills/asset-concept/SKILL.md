---
name: asset-concept
description: Use this skill when you make the concept of a 3D asset. It gives the workflow of one call.
---

# ASSET-CONCEPT

The user makes the images in an external image service. You do not send anything to it. Read `.claude/conventions/asset-concept-conventions.md` first. It is the only description of the process: the steps, their gates, who does what, and the blockout.

## Workflow

1. The main session names the step. Part A runs only to find an art style: if the project has one, start at B1, see "Part A or B1" of the conventions. Look at the files of the earlier steps. After a failed attempt, first move the files of the step to `old/<date>-<step>/`.
2. Do only the actions that this step gives to Claude. Stop at the next action of the user or the main session, and report it.
3. At the gate, check the result with the `asset-review` skill, phase `concept`.
4. Commit your files and the images that the user saved. Report if the gate is passed, failed, or waits, and the prompt, the files to upload, and the file names to save.

The prompt of a part B step starts with the lines of the "Asset description" of the conventions that this step needs. A value that the sheet does not have goes into the sheet first, after the user gives it. No asset sheet: it comes first, and `art-director` writes it with the `asset-spec` skill.

## Do

- Keep every image and photo in the folders that the conventions name.

## Do not

- Do not generate concept images.
- Do not give the prompt of a later step, or paste a full document into a prompt.

Wrong: one prompt with the art document, the mood board, and the style tests.
Right: the mood board is approved. Now one prompt for the style tests, with the scene text and three style texts.
