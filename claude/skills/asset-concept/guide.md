# Concept process: your steps

You switch between two places: **Claude** (this project) and **ChatGPT** (or another image service). Follow the steps from top to bottom and tick them in a copy of this list.

Save each approved image as `<step>_<short name>.png`:

- Part A: in `lore/art/style/`
- Part B: in `lore/art/assets/<id>/`

Always continue from the approved image of the last step. Upload it to ChatGPT again if the chat does not have it.

## Part A: style guide (one time for each style)

Start a new ChatGPT chat. Paste [process-prompt-a.md](process-prompt-a.md) and the art document of the game.

| Done | Step | Where | What you do | Continue when |
|---|---|---|---|---|
| [ ] | A1 Art direction | Claude | Ask for the art direction page: mood, world, camera, detail level, "never" list | A fresh agent reads it and describes the same game |
| [ ] | A2 Mood board | ChatGPT | Make 12 to 20 images in the groups shape, material, light, never. Say why you keep each one | No images disagree |
| [ ] | A3 Style tests | ChatGPT | Make one scene in 3 to 5 styles. Keep 3 to 5 style anchors | A tower, a character, and a prop look like one game |
| [ ] | A4 Style guide | Claude | Upload the anchors. Ask for the style guide and its AI style block | 5 new subjects from ChatGPT obey it |

## Part B: one asset

Start a new ChatGPT chat for each asset. Paste [process-prompt-b.md](process-prompt-b.md), then the asset prompt from B1, then upload the style anchors.

| Done | Step | Where | What you do | Continue when |
|---|---|---|---|---|
| [ ] | B1 Brief | Claude | Ask for the asset sheet, if it does not exist, and then for the asset prompt that comes from it | Each must-have item has a reason |
| [ ] | B2 References | ChatGPT | Make one reference for each part and material | No part and no material is missing |
| [ ] | B3 Thumbnails | ChatGPT | Make 10 to 50 black silhouettes, 3 batches or less | You recognize it at a very small size |
| [ ] | B4 Sketches | ChatGPT | Make sketches in three grays and select one | The brief explains your selection |
| [ ] | B5 Blockout | Claude | Upload the selected sketch. Ask for the blockout and its renders. It is a gray model of simple forms, see "Blockout" in [SKILL.md](SKILL.md) | The proportions are correct. Moving parts work |
| [ ] | B5 Paintover | ChatGPT | Upload each render. Ask for a paintover inside the same outline | All views agree |
| [ ] | B6 Color | ChatGPT | Make 3 to 4 color versions as edits of the approved image | It obeys the style guide. The focus is clear in gray |
| [ ] | B7 Final concept | ChatGPT | Make a three-quarter view from the front | No design question is open |
| [ ] | B8 Reference sheet | ChatGPT | Make the same side views as the blockout, with flat light, then the close-ups | You saved all images |
| [ ] | B8 Overlay check | Claude | Ask for the overlay on the B5 renders at 50% | The outlines match, and a fresh agent can describe the back, the inside, and the size |

### If the overlay check fails

1. Claude writes a correction prompt. Paste it into ChatGPT with the render and the failed image.
2. After 3 failed tries, stop. The blockout controls the proportions. The image controls only details and color.

Characters: test run, climb, and crouch in the blockout. Use an A-pose on the reference sheet. Show the body without equipment.
