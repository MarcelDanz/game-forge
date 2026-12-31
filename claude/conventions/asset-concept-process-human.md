# Asset concept process for people

This file is for people. Agents do not follow it. Agents follow [asset-concept-conventions.md](asset-concept-conventions.md).

This process takes a 3D asset from an idea to art that a modeler can use without guesses. You do each step by hand. You make each decision and you check each gate.

Part A finds one art style for the full game. Part B designs one asset. Do part B again for each important asset. The process stops at finished reference sheets.

| Step | Question |
|---|---|
| A1 Art direction | How must the game feel? |
| A2 Mood board | What do we want to use from reality? |
| A3 Style tests | Which style is correct? |
| A4 Style guide | Which rules keep the style constant? |
| B1 Brief | What must the asset do? |
| B2 References | What is it like in reality? |
| B3 Thumbnails | Which shape? |
| B4 Sketches | Which design? |
| B5 Volume check | Does it work in 3D? |
| B6 Color | Which colors and materials? |
| B7 Final concept | Is this the design? |
| B8 Reference sheet | Can someone build it? |

The example images are simple drawings and 3D renders. They show the function of each step. They do not show the final image quality.

## Part A or B1

Decide this before the first step. The project has an art style if an art document `lore/art/AR<n>-<name>.md` has one of these:

- The line `Status: accepted` at its top, and a section `## Style`.
- A section `## Style guide` with `Status: approved`.

**The project has a style:** start at B1. Do no step of part A.\
**The project has no style, or you want to find a new one:** do part A.

Part B uses these sources for the results of part A:

| Part B needs | You did part A | You did not do part A |
|---|---|---|
| Style guide | `## Style guide` | `## Style` and the other look rules of the same document, such as colors and materials |
| AI style block | In the style guide | Write the `Style:` line of each prompt from these rules. Add no trait. Name no work or artist |
| Style anchors | `A3_anchor<n>.png` | The images that the art document names as style images. If there are none, upload no anchors. Then put the `Style:` line into each prompt that would attach them |
| Never list | The A1 page and the style guide | What the art document forbids. If it forbids nothing, delete the `Never:` line |

If a prompt needs a value that these sources do not give, decide the value. Write it into the art document or the asset sheet. Then use it.

## General rules

### Steps and gates

- Do one step at a time.
- Each step has a gate. Do not start the next step before you pass the gate.
- Always continue from the approved image of the last gate. Do not continue from the newest image.
- Each step names its output files. The file name starts with the step.
- Keep every image that you save.

### The image service

The image service is ChatGPT or another service. It is a tool. It cannot read your project.

- Put into a prompt only what this step needs. See [Asset description](#asset-description).
- Do not paste a full document into the service.
- Give the service only the files of the current step.
- Save each result with the file name of the step.
- "Left" and "right" are the sides of the asset, not of the viewer. In a front view, the left side of the asset is on the right of the image. Say this in each prompt that names a side.
- Do not name or imitate a living artist.
- Do not copy an existing game or character.

The prompt templates in this file are a start. Replace each `<...>` field with your text.

### Where the files are

| Work | Folder | Text goes into |
|---|---|---|
| Part A, the style | `lore/art/style/` | The art document |
| Part B, one asset | `lore/art/assets/<id>/` | The asset sheet |

The art document is the `lore/art/AR<n>-<name>.md` file that holds the style. If no file holds it, make `lore/art/AR<n>-style.md` with the next free number.

### Real photos

Steps A2 and B2 use real photos from the web.

1. Search for photos. Use only general words for a subject.
2. Take only photos with a clear license.
3. For each photo, write the group, the reason, the source page, the author and the license into `photos.md`.
4. Put each photo that you accept into `accepted/`.
5. Put each photo that you reject into `rejected/`. Write into `photos.md` why you rejected it.

Before you search again, read the rejection reasons, also those in `old/`. Do not collect such photos again. Do not delete a photo.

### Four image types

| Name | What the next person does with it | Where |
|---|---|---|
| Collected reference | Studies the real world | A2, B2 |
| Mood image | Understands the feeling | A2, A3, B7 |
| Design concept | Selects or approves a design | B3 to B7 |
| Reference sheet | Builds the asset | B8 |

Collected references are only input. They are real photos. Never use AI images as collected references, because AI images often repeat common ideas.

### Tools

| Tool | Work |
|---|---|
| Web search | Reference photos |
| Image service | Options, paintover, color versions, final views |
| Blender | Rough blockout and gray renders |
| Krita or GIMP | Small exact corrections, overlay check, gray copy, sheet layout |

## Part A: set the art direction

Part A gives three things that you use again for each asset:

- **Style block:** fixed text for each AI prompt.
- **Style anchors:** 3 to 5 approved images that you attach as references.
- **Never list:** things that must not appear.

If an asset belongs to a different story than part A, start it only after the story with part A is merged into `main`.

The examples are from a third-person adventure in an old cliff monastery.

### A1. Art direction

**Input:** The game design documents and your ideas.\
**Output:** The section `## Art direction` of the art document.

1. Read the game design documents.
2. Decide what the documents do not answer.
3. Write one page of text. Include the mood in three words, the world in one sentence, the game camera and its distance, the detail level, and the never list.
4. Use words that you can see in an image. Words such as "beautiful" or "cinematic" make AI results generic.
5. Ask a second person, who did not write the page, to read it. Ask this person to describe the game from the page only.
6. Compare the description with the design documents. Correct the page.
7. Approve the page.

> **Mood:** calm, lonely, warm\
> **World:** old cliff monasteries, wind, few people\
> **Camera:** third person, 6 m behind the character\
> **Detail:** large shapes, readable from 30 m\
> **Never:** modern objects, neon colors, thin spikes, black shadows

![A1: camera test with the player character in front of the tower](asset-concept-images/a1-camera-test.png)

The example is a camera test. It shows the player character in front of the tower.

**Gate:** another person can read the page and describe the same game.

### A2. Mood board

**Input:** The A1 page.\
**Output:** The board in `lore/art/style/A2/`: 12 to 20 accepted photos, the rejected photos, and `photos.md`.

1. Collect [real photos](#real-photos) in the groups shape, material, light and never. Collect more than you need.
2. Give each photo one reason, for example "The building grows out of the rock."
3. Accept or reject each photo.
4. Make sure that each group has 3 to 5 accepted photos. Search again for a group with fewer photos.
5. Find accepted photos that disagree with each other. Decide which one stays. The never group shows what to avoid, so it can disagree with the other groups.

![A2: mood board with the groups shape, material, light and never](asset-concept-images/a2-mood-board.png)

The example shows the board with its four groups. Its tiles are drawn placeholders. Use real photos on your board.

**Gate:** you have 12 to 20 accepted photos, and no shape, material or light photos disagree.

### A3. Style tests

**Input:** The A1 page and the A2 mood board.\
**Output:** The test images `A3_test_<style>_<n>.png` and `A3_check_<n>.png`, and 3 to 5 style anchors as `A3_anchor<n>.png`, in `lore/art/style/`.

1. Write one fixed scene text.
2. Write 3 to 5 style texts.
3. For each style, upload the accepted photos that fit it. Run the prompt. Make 4 images for each style. Save each as `A3_test_<style>_<n>.png`.
4. Look at the images at thumbnail size. The main object must be immediately clear.
5. Compare the images with the A1 page, not with your taste. Ask with the mood words, such as "Which version is the most lonely?"
6. Select the style.
7. Test the selected style on a character and on a prop. Save the images as `A3_check_<n>.png`.
8. Select the best 3 to 5 images. Copy them to `A3_anchor<n>.png`.

If the art document already fixes a style, stay inside that style. Change only what it leaves open, such as lines and shading. A game that must keep one look between versions needs this.

Prompt template:

```text
<fixed scene text>
Style: <one style text>.
Never: <the never list>.
```

Template for the character and prop test:

```text
<a character, or a prop>, plain background.
Style: <the selected style text>.
Never: <the never list>.
```

Fixed scene text, for example:

> A small stone tower with a wide roof on a cliff. A rope bridge connects from the left. Low sun at the upper left. Side view, full tower visible.

Style text, for example:

> **Test 1:** Rounded, thick shapes. Large roof. Few details. Warm, saturated colors.\
> **Test 2:** Flat facets, hard edges. No surface texture. Cool colors, orange roof.\
> **Test 3:** Natural proportions. Visible bricks and cracks. Muted gray-green colors.

![A3: the same scene in a rounded, a faceted and a natural style](asset-concept-images/a3-style-tests.png)

The example shows the same scene in a rounded, a faceted and a natural style.

**Gate:** the scene, the character and the prop look like one game.

### A4. Style guide

**Input:** The A3 style anchors, the A1 page and the A2 mood board.\
**Output:** The section `## Style guide` of the art document, with the line `Status: draft` or `Status: approved` and the AI style block. The test images `A4_test_<n>.png` in `lore/art/style/`.

1. Write the selected style as rules that you can check. Give a correct and an incorrect example for each rule.
2. Include shape, proportions, palette, materials, detail level and light.
3. Set `Status: draft`.
4. Change the rules into the style block. The style block is a short text for prompts.
5. Choose 5 new subjects.
6. Run one prompt for each subject. Attach the style anchors. Save the results as `A4_test_<n>.png`.
7. Check the results against the rules. If a result fails, correct the rule. Correct only one or two things in each batch. Then test again.
8. Approve the guide. Set `Status: approved`. Part A is done only with this status.

Prompt template:

```text
<one new subject>.
Style: <the AI style block>.
Never: <the never list>.
Use the attached images only as style references.
```

![A4: style guide with palette and correct and incorrect examples](asset-concept-images/a4-style-guide.png)

The example shows a palette and correct and incorrect examples.

Style block, for example:

> Rounded, thick shapes with a wide base. Oversized roofs. Characters are 4 heads tall. Few large details, no small surface texture. Cream plaster, brown rock, muted green plants, teal roofs. Orange only for important objects. Warm sunlight, brown shadows.

**Gate:** all 5 subjects obey the guide.

## Part B: design one asset

Part B goes from many cheap options to one exact design. Use a new chat of the image service for each asset. The example asset is a hand lantern that opens.

Read [Differences by asset type](#differences-by-asset-type) before you start. Some assets do not use all steps.

### B1. Brief

**Input:** The game design documents and the style guide.\
**Output:** The asset sheet `lore/art/assets/<id>_<name>.md`. It is the only place for the data of the asset.

1. Write the function of the asset before its appearance.
2. Write the story, the size, the must-have items and the moving parts. Give a reason for each must-have item.
3. Set the field `concept` to `full` or `simple`. See [Differences by asset type](#differences-by-asset-type).
4. Approve the sheet.

> **Asset:** hand lantern\
> **Function:** lights dark rooms; the player opens it to light the candle\
> **Story:** monks carried it for many years\
> **Size:** 45 cm, carried in one hand\
> **Must have:** handle, door, stable base

![B1: gray lantern block with size, handle, door and base labels](asset-concept-images/b1-brief.png)

The example block shows size and parts only. It is not a design. Explore the shapes in B3.

**Gate:** each must-have item has a reason.

### B2. References

**Input:** The asset sheet.\
**Output:** The board in `lore/art/assets/<id>/B2/`: accepted and rejected photos, and `photos.md`. The group of a photo is its part, its material, or `use`.

1. Collect [real photos](#real-photos) of each part and each material.
2. Collect real photos of how the object is used, for example how a hand holds a handle.
3. Accept or reject each photo.

![B2: reference board with lantern, hand, copper and glass](asset-concept-images/b2-reference-board.png)

The example board has photos of a lantern, a hand, copper and glass.

**Gate:** each part, each material and the use have an accepted photo.

### B3. Thumbnails

**Input:** The asset sheet and the accepted B2 photos.\
**Output:** 10 to 50 silhouettes on the sheets `B3_batch<n>.png` in `lore/art/assets/<id>/`, and the numbers of the 2 or 3 selected shapes in `## Shape and materials` of the asset sheet.

1. Write the prompt for one batch of 8 or more shapes. Use solid black shapes with numbers on a plain background, because color and detail can hide a weak shape.
2. Change one property in each batch: wide, tall, round, then unusual.
3. Upload the accepted B2 photos. Do not upload the style anchors.
4. Run the prompt. Save the sheet as `B3_batch<n>.png`.
5. Stop after three batches or fewer. Select 2 or 3 shapes by batch and number.
6. Write the numbers into the asset sheet.

Prompt template (lines from the [asset description](#asset-description): Asset, Function, Must have, Never):

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Function: <what it does in the game>.
Must have: <item> (because <reason>).
Never: <the never list>.

Draw 8 different solid black silhouettes of this asset. Give each one a number. Use a plain background. No color, no inner detail. In this batch, vary <the one property>.
```

![B3: eight black lantern silhouettes, three of them selected](asset-concept-images/b3-thumbnails.png)

The example shows eight black lantern silhouettes. Three of them are selected.

**Gate:** you can recognize each selected shape at a very small size. If none passes after three batches, go back to B1.

### B4. Sketches

**Input:** The batch sheets, the selected numbers and the style anchors.\
**Output:** The sketches `B4_sketch<n>.png` and the selected one as `B4_selected.png` in `lore/art/assets/<id>/`. The section `## Shape and materials` of the asset sheet.

1. Write the prompt for sketches of the selected shapes. Use only three gray values: dark, middle and light. Give the most important part the strongest contrast.
2. Upload the batch sheets and the style anchors. Run the prompt. Save the sketches as `B4_sketch<n>.png`.
3. You can combine ideas, such as the roof of shape A with the body of shape B.
4. Select one sketch. Say why, from the brief.
5. Copy it to `B4_selected.png`.
6. Write the reason, the main forms and the silhouette into `## Shape and materials`.

Prompt template (lines: Asset, Function, Must have, Never, and only the style rules for shape and proportions):

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Function: <what it does in the game>.
Must have: <item> (because <reason>).
Style: <only the rules for shape and proportions>.
Never: <the never list>.

Make sketches of the shapes <numbers> on the attached sheets. Use only three gray values: dark, middle and light. Give <most important part> the strongest contrast.
```

In the example, sketch A wins. The light is the focus, and the base is stable.

![B4: three lantern sketches in three gray values](asset-concept-images/b4-sketches.png)

**Gate:** the reason for the selection names a point of the brief. If it cannot, go back to B3.

### B5. Volume check

**Input:** `B4_selected.png`, the asset sheet and the style anchors. A simple prop has no sketch. It uses the accepted B2 photos.\
**Output:** The blockout `B5_blockout.blend` and its renders, and one paintover for each render as `B5_paint_<view>.png`, in `lore/art/assets/<id>/`. A simple prop has no paintover, but its `## Shape and materials`.

1. Build the blockout in Blender. See [Blockout](#blockout).
2. Check the size with a simple human figure.
3. Test the moving parts.
4. Render the fixed views in gray with soft light. See [Files](#files).
5. Look at the renders. Approve the forms, or correct the blockout.

For a simple prop, do this and stop:

- Write the shape, materials and colors from the accepted B2 photos into `## Shape and materials`. Approve them.

For other assets, continue:

6. Upload `B5_quarter.png`, `B4_selected.png` and the style anchors. Ask for a paintover inside the same outline. Save it as `B5_paint_quarter.png`.
7. Approve this paintover. It sets the materials and details for all other views.
8. For each other render, upload the render, `B5_paint_quarter.png` and the style anchors. Save each result as `B5_paint_<view>.png`.
9. Check that all paintovers show the same object. Approve them.

Prompt template for the three-quarter paintover (lines: Asset, Must have, Shape, Style, Never):

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Must have: <item> (because <reason>).
Shape: <main forms and silhouette>.
Style: <the AI style block>.
Never: <the never list>.

Paint over the gray render. Stay inside the same outline. Keep the camera. Take the design from the sketch and the style from the other images.
```

Prompt template for each other view (same lines):

```text
<the lines above>

Paint over this gray render of the <view> view. It is the same object as in the painted three-quarter view. Stay inside the same outline. Use the same materials and details.
```

![B5: gray blockout from several sides, with a hand test and a door test](asset-concept-images/b5-blockout.png)

The example shows the gray blockout from several sides, with a hand test and a door test.

**Gate:** you approved the forms, all views show the same object, and no part cuts another part in an end position.

### B6. Color and materials

**Input:** `B5_paint_quarter.png`.\
**Output:** The versions `B6_v<n>.png` and the selected one as `B6_selected.png` in `lore/art/assets/<id>/`. The materials and colors in `## Shape and materials`.

1. Write 3 or 4 edit prompts. Each prompt changes one thing.
2. Do not make a new image from text only, because the shape can then change.
3. Run each prompt on the same approved image. Save each result as `B6_v<n>.png`.
4. Look for unwanted changes. The service makes a new, similar image.
5. Make a gray copy of each version in Krita or GIMP. Put the copies side by side.
6. Select one version.
7. Copy it to `B6_selected.png`. Write its materials and colors into the sheet.

Prompt template:

```text
Edit this image. Change only <one thing>. Keep the shape, camera, light and all other parts the same.
```

For example: "Edit this image. Change only the roof color to teal. Keep the shape, camera, light and all other parts the same."

In the example, version 2 wins, because orange appears only on the important part.

![B6: four color versions of the same lantern](asset-concept-images/b6-colors.png)

**Gate:** the version obeys the style guide, and the focus is still clear in the gray copy.

### B7. Final concept

**Input:** `B6_selected.png` and `B5_quarter.png`.\
**Output:** The final concept as `B7_final.png` in `lore/art/assets/<id>/`.

1. Write the prompt for one clean three-quarter view from the front with mood light, without new ideas.
2. Upload both images. Run the prompt. Save the result as `B7_final.png`.
3. List each open design question, such as a part that the image shows unclearly.
4. Answer the questions. Approve the design.

Prompt template (lines: Asset, Must have, Materials and colors, Style, Never):

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Must have: <item> (because <reason>).
Materials and colors: <list>.
Style: <the AI style block>.
Never: <the never list>.

Make one clean three-quarter view from the front with <mood> light. Use the colored image for the design and the gray render for the shape. Add no new ideas.
```

![B7: the approved lantern in warm mood light](asset-concept-images/b7-final-concept.png)

The example shows the approved lantern in warm mood light.

**Gate:** your list of open design questions is empty.

### B8. Reference sheet

**Input:** For each view: the B5 render, its `B5_paint_<view>.png` and `B6_selected.png`. Also `B7_final.png` and the style anchors. A simple prop uses the B5 render, the accepted B2 photos and the style anchors.\
**Output:** One file for each view as `B8_<view>.png`, the close-ups as `B8_detail_<n>.png`, and the finished sheet `B8_sheet.png`, in `lore/art/assets/<id>/`.

The inputs control these things:

| Input | Controls |
|---|---|
| Render | The shape |
| Paintover | The shape and the details |
| `B6_selected.png` | The colors. It wins when the images differ |
| `B7_final.png` | Added design only. Its mood light must not change the colors |

1. Write one prompt for each view that has a render. Ask for flat light, a plain background and no perspective. Ask for an A-pose for a character. Name the side of each part, for example "latch on the left side of the asset".
2. Make the front view first. Upload its input files, run the prompt, and save the result as `B8_front.png`.
3. Make each later view the same way. Attach the front view to each one. Save each result as `B8_<view>.png`.
4. Put each result over its render at 50% opacity in Krita or GIMP. Compare the outlines. If they do not agree, write a correction prompt and run it.
5. Put all views at one height on one baseline. Save the layout as `B8_views.png`. Check that each part is at the same height in all views.
6. Run the prompt for the close-ups of the materials and small parts. Save them as `B8_detail_<n>.png`.
7. Put the close-ups, the text, the scale figure and the material notes onto `B8_views.png`. Save it as `B8_sheet.png`.
8. Set `references` in the asset sheet to the `B8_*.png` files, `B7_final.png` and `B5_blockout.blend`. Put nothing else into `references`.

Prompt template for a view (lines: Asset, Must have, Materials and colors, the style block without its light rules, Never):

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Must have: <item> (because <reason>).
Materials and colors: <list>.
Style: <the AI style block without its light rules>.
Never: <the never list>.

Make the <view> view of this asset. Use flat light, a plain background and no perspective. <For a character: A-pose.> <Part> is on the <left or right> side of the asset. In a front view, the left side of the asset is on the right of the image. Keep the outline of the gray render.
```

Prompt template for a correction:

```text
Edit this image. The outline does not agree with the gray render at <place>. Change only that place so that it agrees. Keep all other parts the same.
```

Prompt template for the close-ups:

```text
<the lines of the view prompt>

Show close-ups of these materials and small parts: <list>. Use flat light and a plain background.
```

The sheet explains the design to the modeler. It uses flat light, because shadows hide shapes.

![B8: reference sheet with four views, scale, materials and a latch close-up](asset-concept-images/b8-reference-sheet.png)

The example sheet has four views, a scale, materials and a latch close-up.

**Gate:** each view matches its render, and the finished sheet has the views and the close-ups.

## If a gate fails or the design changes

If a step fails, do it again. Go back further only if the cause is in an earlier step:

| Cause | Go back to |
|---|---|
| The function, a must-have item or the size | B1 |
| The shape | B3, or B4 if the silhouette stays |
| A part does not work in 3D | B5, or B4 if the design must change |
| A color or material | B6 |
| A design change after B7 | B4 or B5 |

You decide where to go back. When you go back:

1. Treat the approvals of that step and of each later step as void.
2. Move their files to `old/<date>-<step>/` in the folder of the part.
3. Remove what these steps wrote into `## Shape and materials`, `references` or the art document.

## Differences by asset type

Use the full process only for important assets. The sheet field `concept` is `full` or `simple`.

| Asset | Steps | Special points |
|---|---|---|
| Character, creature | B1 to B8 | Test run, climb and crouch poses in B5. Use an A-pose in B8. Also render and paint the body without equipment |
| Environment | B1 to B8 | B3 shows small scene compositions, also as black shapes. B5 also renders the game camera, as `B5_game_quarter.png`. In B8, add the list of repeated parts to the sheet, as `## Repeated parts` |
| Prop with moving parts | B1 to B8 | B5 and B8 also show each end position, in the views front, left and three-quarter |
| Simple prop (`concept: simple`) | B1, B2, B5, B8 | B5 has the blockout and its renders, without a paintover. In B8, the B2 photos show the materials, and the style anchors control the style. A front and a three-quarter view with material notes can be sufficient |

## Main risks

- **AI images look correct before they are correct.** The B5 blockout and the B8 overlay check control this risk.
- **Exploration has no natural end.** Make no more than three batches in B3.
- **Small errors add up.** Always start from the approved image of the last gate.
- **Rights can be unclear.** Check the license before you give a photo or artwork to an image service.

## Asset description

Each prompt of part B starts with the part of this description that its step needs. Build it from the asset sheet and the style guide. Do not save it as a second source.

```text
Asset: <name>, <class>. Height <height> m. Seen in the game from <distance> m.
Function: <what it does in the game>.
Story: <two sentences at most>.
Must have: <item> (because <reason>); <item> (because <reason>).
Shape: <main forms and silhouette>.
Materials and colors: <list>.
Style: <the AI style block of the style guide>.
Never: <the never list>.
```

| Step | Lines to use |
|---|---|
| B3 | Asset, Function, Must have, Never. No style and no color |
| B4 | Asset, Function, Must have, Never. Of the style block, only the rules for shape and proportions. The selected silhouettes give the shape |
| B5 | Asset, Must have, Shape, Style, Never |
| B6 | Only the one change |
| B7 | Asset, Must have, Materials and colors, Style, Never |
| B8 | Asset, Must have, Materials and colors, the style block without its light rules, Never. Add "flat light" |

Wrong: `A cool diver in the game style.` The service does not know the style and invents the gear.\
Right: `Must have: one long fin on the left leg (because the player kicks with it).`

## Blockout

The blockout fixes size, proportions and silhouette. It gives the image service an outline to paint on. It is not the model. The 3D creation step can start from it.

| Part of the asset | In the blockout |
|---|---|
| Body and large forms | Primitives (box, cylinder, sphere, capsule) with simple extrusions. The height is the height of the asset sheet |
| Each must-have item | A separate object with its correct size and place |
| Other parts smaller than 5% of the height | Left out. The paintover adds them |
| Face, fingers, folds, seams, buttons | Left out, unless it is a must-have item. A hand is a mitten shape |
| Moving parts | A separate object with its origin at the joint |
| Materials, textures, UVs, topology, rig | None. One gray material |

Wrong: a sculpted face and a strap with buckles. This is the work of the 3D creation step, and you did not approve the design yet.\
Right: the head is a sphere of the correct size. The strap is a flat band in the correct place.

A request for more detail belongs in the paintover, not in the blockout.

### Files

In `lore/art/assets/<id>/`:

| File | Content |
|---|---|
| `B5_blockout.blend` | The blockout. Give each object the name of its part. Build a character in an A-pose |
| `B5_front.png`, `B5_back.png`, `B5_left.png`, `B5_quarter.png` | The renders. The first three are orthographic |
| `B5_right.png` | Only if the two sides differ |
| `B5_pose_<name>.blend` and `B5_pose_<name>_quarter.png` | One copy of the blockout in each test pose, and its render. Characters: run, climb and crouch. Other assets: each end position of a moving part |
| `B5_pose_<name>_front.png` and `_left.png` | Also for each end position of a moving part |
| `B5_body_<view>.png` | A character without equipment |
| `B5_game_quarter.png` | An environment from the game camera, at the camera distance |

In `B5_paint_<view>.png` and `B8_<view>.png`, `<view>` is the name of the render without `B5_`, for example `B5_paint_pose_open_front.png` and `B8_body_back.png`.

### Render settings

- Size 1536 x 1536 px.
- One camera scale for all orthographic views.
- The ground is on the same line in all views.
- The asset fills 80% of the image height.
- Plain white background and no cast shadow.
- Even light from no side, with shaded corners and edges, so that you can read the form.
- Hide the size figure and the test hands in renders, so that the scale stays correct.

## Examples on ArtStation

The images stay on ArtStation because the artists own the rights. The descriptions come from the text of the pages.

| Type | Example | What to study |
|---|---|---|
| Mood image | [City Environment, Martin M. Barbudo](https://www.artstation.com/artwork/J9gn5R) | One city in snow, morning sun and night rain; also mood references and a Blender blockout |
| Mood image | [The Aftermath, Chloe Harrison](https://www.artstation.com/artwork/xJ22e1) | Color explorations of one scene |
| Design concept | [Kerosene Lantern, Anthony O Donnell](https://www.artstation.com/artwork/29ANPY) | A lantern for gameplay use |
| Design concept | [Staff of Healing, Bryan Vidal](https://www.artstation.com/artwork/o2Ow8B) | Thumbnails, then material variations |
| Collected reference | [Free photo references, Nomad](https://www.artstation.com/marketplace/p/17JK/bundle-free-photo-references) | Free samples of many real subjects |

## Sources

There is no single standard process. This one combines the sources below. The gates and most quantities are recommendations, so adjust them after the first test asset.

- [Concept Art for Clients: From Brief to Delivery](https://80.lv/articles/concept-art-for-clients-from-brief-to-delivery): steps, mood shots and callout sheets
- [Twists and Turns in the Concept Pipeline](https://www.gamedeveloper.com/art/raw-crude-twists-and-turns-in-the-concept-pipeline): early 3D and movement tests
- [Using 3D Techniques in Video Game Concept Art](https://theseus.fi/bitstream/handle/10024/501432/Iida_Kontkanen.pdf): pipeline, blockouts and review questions
- [Designing Architecture for Video Games](https://www.therookies.co/blog/education/concept-art-survival-guide-a-step-by-step-approach-to-designing-architecture-for-video-games): blockout, paintover and callouts
- [AI Game Assets That Match Your Art Style](https://virtuall.pro/blog/how-to-create-ai-game-assets-that-match-your-art-style): style rules and small batches
- [Character turnaround sheet](https://www.ui-skills.com/skills/mengto/character-turnaround-sheet): views, light and A-pose
