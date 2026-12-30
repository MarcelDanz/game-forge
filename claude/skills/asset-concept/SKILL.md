---
name: asset-concept
description: Use this skill when you make the concept of a 3D asset. It gives the workflow and the asset prompt for the image service.
---

# ASSET-CONCEPT

The user makes the images in an external image service. You do not send anything to it. Read `.claude/conventions/asset-concept-conventions.md` first. It has the steps and their gates, the process prompts that the user pastes into the service, and the blockout.

## Workflow

1. Find the step: look at the images in `lore/art/style/` or `lore/art/assets/<id>/`.
2. Do only the work of that step that the steps give to Claude.
3. Check the result with the `asset-review` skill, phase `concept`.
4. Report the next step, and the prompt and the files that the user needs for it.

## Asset prompt (B1)

One prompt for each asset. It describes the whole asset and its style, because the image service cannot read the project.

Build it from the asset sheet `lore/art/assets/<id>_<name>.md` and the style guide. The sheet is the only place for the data of the asset. If the prompt needs a value that the sheet does not have, add it to the sheet first. Do not save the prompt as a second source.

No asset sheet: it comes first. `art-director` writes it with the `asset-spec` skill.

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Function: <what it does in the game>.
Story: <two sentences at most>.
Must have: <item> (because <reason>); <item> (because <reason>).
Shape: <main forms and silhouette>.
Materials and colors: <list>.
Style: <the AI style block of the style guide, complete>.
Never: <the "never" list>.
```

Wrong: `A cool diver in the game style.` The service does not know the style and invents the gear.
Right: `Must have: one long fin on the left leg (because the player kicks with it).`

## Do

- Keep the blockout files in `lore/art/assets/<id>/`.

## Do not

- Do not generate concept images.
