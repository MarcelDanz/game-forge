# Asset concept conventions

The concept process of a 3D asset. The user follows the steps. The `asset-concept` and `asset-concept-review` skills read this file.

## Your steps

You switch between two places: **Claude** (this project) and **ChatGPT** (or another image service). Follow the steps from top to bottom and tick them in a copy of this list.

Save each approved image as `<step>_<short name>.png`:

- Part A: in `lore/art/style/`
- Part B: in `lore/art/assets/<id>/`

Always continue from the approved image of the last step. Upload it to ChatGPT again if the chat does not have it.

### Part A: style guide (one time for each style)

Start a new ChatGPT chat. Paste the [process prompt of part A](#process-prompt-part-a) and the art document of the game.

| Done | Step | Where | What you do | Continue when |
|---|---|---|---|---|
| [ ] | A1 Art direction | Claude | Ask for the art direction page: mood, world, camera, detail level, "never" list | A fresh agent reads it and describes the same game |
| [ ] | A2 Mood board | ChatGPT | Make 12 to 20 images in the groups shape, material, light, never. Say why you keep each one | No images disagree |
| [ ] | A3 Style tests | ChatGPT | Make one scene in 3 to 5 styles. Keep 3 to 5 style anchors | A tower, a character, and a prop look like one game |
| [ ] | A4 Style guide | Claude | Upload the anchors. Ask for the style guide and its AI style block | 5 new subjects from ChatGPT obey it |

### Part B: one asset

Start a new ChatGPT chat for each asset. Paste the [process prompt of part B](#process-prompt-part-b), then the asset prompt from B1, then upload the style anchors.

| Done | Step | Where | What you do | Continue when |
|---|---|---|---|---|
| [ ] | B1 Brief | Claude | Ask for the asset sheet, if it does not exist, and then for the asset prompt that comes from it | Each must-have item has a reason |
| [ ] | B2 References | ChatGPT | Make one reference for each part and material | No part and no material is missing |
| [ ] | B3 Thumbnails | ChatGPT | Make 10 to 50 black silhouettes, 3 batches or less | You recognize it at a very small size |
| [ ] | B4 Sketches | ChatGPT | Make sketches in three grays and select one | The brief explains your selection |
| [ ] | B5 Blockout | Claude | Upload the selected sketch. Ask for the blockout and its renders. It is a gray model of simple forms, see [Blockout](#blockout-b5) | The proportions are correct. Moving parts work |
| [ ] | B5 Paintover | ChatGPT | Upload each render. Ask for a paintover inside the same outline | All views agree |
| [ ] | B6 Color | ChatGPT | Make 3 to 4 color versions as edits of the approved image | It obeys the style guide. The focus is clear in gray |
| [ ] | B7 Final concept | ChatGPT | Make a three-quarter view from the front | No design question is open |
| [ ] | B8 Reference sheet | ChatGPT | Make the same side views as the blockout, with flat light, then the close-ups. Save one file for each view, for example `B8_front.png` | You saved all images |
| [ ] | B8 Overlay check | Claude | Ask for the overlay on the B5 renders at 50% | The outlines match, and a fresh agent can describe the back, the inside, and the size |

### If the overlay check fails

1. Claude writes a correction prompt. Paste it into ChatGPT with the render and the failed image.
2. After 3 failed tries, stop. The blockout controls the proportions. The image controls only details and color.

Characters: test run, climb, and crouch in the blockout. Use an A-pose on the reference sheet. Show the body without equipment.

## Process prompt, part A

Paste into a new chat of the image service.

```text
We make the style guide of a video game. I give you the art document. Work with me in the steps below. Do one step at a time. Stop after each step and wait until I approve it.

A2 Mood board: make images in four groups: shape, material, light, and "never". One image for each request. Write one sentence that says why the image belongs in its group. Aim for 12 to 20 images. Tell me when two images disagree.

A3 Style tests: draw the same scene, with a tower, a character, and a prop, in 3 to 5 different styles. Use the same camera and the same content each time, so that only the style changes. We keep 3 to 5 images as style anchors.

Rules:
- The camera and the detail level of the art document apply to each image.
- Draw nothing that is on the "never" list.
- Do not name or imitate a living artist, and do not copy an existing game or character.
- No text, logo, or watermark in an image.
- If the art document does not answer a question, ask me. Do not invent an answer.

Start with A2. First say in two sentences what game you understand, and wait for my answer.
```

## Process prompt, part B

Paste into a new chat of the image service. Then paste the asset prompt and upload the style anchors.

```text
We make the concept of one asset for a 3D model. I give you a description of the asset and images that show the style. Work with me in the steps below. Do one step at a time. Stop after each step and wait until I approve it. Always continue from the image that I approved last.

B2 References: one image for each part and material of the asset.
B3 Thumbnails: solid black silhouettes on white, several on one sheet. At most 3 sheets.
B4 Sketches: sketches of the best silhouettes in three gray values only.
B5 Paintover: I upload gray renders of a 3D blockout: front, back, left, sometimes right, and one three-quarter view from the front. The blockout has only simple forms. Paint the design onto each render, and add the small details inside the outline. Keep the outline, the proportions, the camera, and the pose exactly. All views must show the same design.
B6 Color: 3 to 4 color versions. Edit the approved image. Change only the colors.
B7 Final concept: one three-quarter view from the front.
B8 Reference sheet: the same views as my renders, each as an orthographic view without perspective. Flat light, plain light gray background, feet on the same baseline, same scale, A-pose for a character. Use the outlines of my renders. Then close-ups of the materials and small parts.

Rules:
- Obey the style images.
- Do not add, remove, or move a part without asking me.
- Do not name or imitate a living artist, and do not copy an existing game or character.
- No text, logo, or watermark in an image.
- If the description does not answer a question, ask me. Do not invent an answer.

First repeat the must-have items of the description as a list, and wait for my answer.
```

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

Make the renders with the script. For a pose test, pose the parts in the file, then render the three-quarter view:

```bash
bash .claude/scripts/asset.sh render lore/art/assets/<id>/B5_blockout.blend lore/art/assets/<id> --prefix B5
bash .claude/scripts/asset.sh render lore/art/assets/<id>/B5_blockout.blend lore/art/assets/<id> --prefix B5_pose_run --views quarter
```

The script gives: 1536 x 1536 px, one camera scale for all orthographic views, the ground on the same line, the asset in 80% of the image height, plain white background, flat light, no shadow. A character stands in an A-pose.
