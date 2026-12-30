---
name: asset-concept
description: Use this skill when you make or check the concept of a 3D asset. It gives the steps of the user and the agents, the asset prompt for the image service, and the blockout and overlay checks.
---

# ASSET-CONCEPT

The user makes the images in an external image service. You do not send anything to it. The steps and their gates are in [guide.md](guide.md). The user pastes [process-prompt-a.md](process-prompt-a.md) and [process-prompt-b.md](process-prompt-b.md) into the service.

## Workflow

1. Find the step: look at the images in `lore/art/style/` or `lore/art/assets/<id>/`.
2. Do only the work of that step that the guide gives to Claude.
3. Tell the user the next step of the guide, and the prompt and the files that they need for it.

## Asset prompt (B1)

One prompt for each asset. It describes the whole asset and its style, because the image service cannot read the project.

Build it from the asset sheet `lore/art/assets/<id>.md` and the style guide. The sheet is the only place for the data of the asset. If the prompt needs a value that the sheet does not have, add it to the sheet first. Do not save the prompt as a second source.

No asset sheet: write it first, with these fields (name, class, height, camera distance, function, story, must-have items with reasons).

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

## Blockout (B5)

The blockout fixes size, proportions, and silhouette. It gives the image service an outline to paint on. It is not the model. Step 3 can start from it.

| Part of the asset | In the blockout |
|---|---|
| Body and large forms | Primitives (box, cylinder, sphere, capsule) with simple extrusions. The height is the height of the asset sheet |
| Each must-have item | A separate object with its correct size and place |
| Other parts smaller than 5% of the height | Left out. The paintover adds them |
| Face, fingers, folds, seams, buttons | Left out, unless a must-have item. A hand is a mitten shape |
| Moving parts | A separate object with its origin at the joint |
| Materials, textures, UVs, topology, rig | None. One gray material |

Wrong: a sculpted face and a strap with buckles. This is the work of step 3, and the user did not approve the design yet.
Right: the head is a sphere of the correct size. The strap is a flat band in the correct place.

Limit: one build and two correction rounds with the user. A request for more detail belongs in the paintover.

### Files

In `lore/art/assets/<id>/`:

| File | Content |
|---|---|
| `B5_blockout.blend` | The blockout. Each object has the name of its part |
| `B5_front.png`, `B5_back.png`, `B5_left.png` | Orthographic renders |
| `B5_right.png` | Only if the two sides differ |
| `B5_quarter.png` | Three-quarter render from the front, in the A-pose for a character |
| `B5_pose_<name>.png` | One three-quarter render for each pose test. Characters: run, climb, and crouch. Other assets: each end position of a moving part |

All renders: 1536 x 1536 px, one camera scale for all orthographic views, the ground on the same line, the asset in 80% of the image height, plain white background, flat light, no shadow. A character stands in an A-pose.

### Check before you show it

- Each must-have item is visible in one view or more.
- The height is equal to the asset sheet.
- No part passes through another part in a pose test.

## Overlay check (B8)

1. Lay each view of the reference sheet over the B5 render of the same view at 50%.
2. List each place where the outlines differ.
3. Write a correction prompt that names the view and the place, for example: `Side view: the backpack ends at the hips in my render. Yours ends at the knees. Keep my outline.`
4. After 3 failed tries, use the blockout for the proportions, and the image only for details and color. Write this in the asset sheet.

## Do

- Look at each image before you judge it.
- Keep the blockout files in `lore/art/assets/<id>/`.

## Do not

- Do not generate concept images.
- Do not pass a gate that needs a view that does not exist.
