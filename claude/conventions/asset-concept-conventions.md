# Asset concept conventions

The concept process of a 3D asset, from an idea to art that a modeler can use without guesses. This file is the only description of the process.

Part A finds one art style for the full game. A project that has a style does not run it, see [Part A or B1](#part-a-or-b1). Part B designs one asset. Repeat it for each important asset. The process stops at finished reference sheets.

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

The example images are simple drawings and 3D renders. They show the function of each step, not the final image quality.

## Part A or B1

Decide this before the first concept step. The project has an art style if an art document `lore/art/AR<n>-<name>.md` has one of these:

- The line `Status: accepted` at its top, and a section `## Style`.
- A section `## Style guide` with `Status: approved`.

**The project has a style:** start at B1. Do no step of part A, also if no step of part A is passed.\
**The project has no style, or the user wants to find a new one:** run part A.

Part B uses these sources for the results of part A:

| Part B needs | Part A ran | Part A did not run |
|---|---|---|
| Style guide | `## Style guide` | `## Style` and the other look rules of the same document, such as colors and materials |
| AI style block | In the style guide | Claude writes the `Style:` line of each prompt from these rules. It adds no trait, names no work or artist, and does not save the line |
| Style anchors | `A3_anchor<n>.png` | The images that the art document names as style images. None: upload no anchors, and put the `Style:` line into each prompt that would attach them |
| Never list | The A1 page and the style guide | What the art document forbids. Nothing: leave out the `Never:` line |

If a prompt needs a value that these sources do not give, ask the user. Do not invent it.

## How the steps run

Each action in a step names who does it:

- **Claude:** the `art-director` agent in part A and in B1, and the `concept-artist` agent in B2 to B8.
- **User:** makes all decisions and approvals, and operates the image service. The service is a tool, not an actor.
- **Main session:** starts each agent and names the step, shows the photo page, and keeps track of passed steps and tries. An agent cannot start an agent.

Rules:

- Do one step at a time. Each step has a gate. Do not start the next step until the gate is passed. The line **Gate** names who checks it.
- Give the user only the prompt and the files of the current step. Never give the prompts of later steps. With each prompt, name the files to upload and the file name to save each result as.
- A prompt for the image service holds only what this step needs, see [Asset description](#asset-description). The service cannot read the project. Do not paste a full document.
- The image service is ChatGPT or another service. No agent sends project content to a website. A web search uses only general words for a subject.
- Always continue from the approved image of the last gate, not from the newest image.
- Each step names its output files. The name starts with the step. Keep every image that the user saves.
- Do not name or imitate a living artist, and do not copy an existing game or character.
- "Left" and "right" are the sides of the asset, not of the viewer. In a front view, the left side of the asset is on the right of the image. Say this in each prompt that names a side.

### Where the files are

Part A, the style: `lore/art/style/` and the art document. The art document is the `lore/art/AR<n>-<name>.md` file that holds the style. If no file holds it, make `lore/art/AR<n>-style.md` with the next free number.

Part B, one asset: `lore/art/assets/<id>/` and the asset sheet.

The agent of a step commits the files that it made and the images that the user saved for this step.

### Passed steps and tries

The main session keeps track of them, not the documents. The ID of part A is `style`.

```bash
bash .claude/scripts/asset-status.sh log AR5-A1 B8 attempt   # a step starts
bash .claude/scripts/asset-status.sh log AR5-A1 B8 loop      # the gate failed, or the user asks for a correction
bash .claude/scripts/asset-status.sh log AR5-A1 B8 passed    # the gate is passed
bash .claude/scripts/asset-status.sh log AR5-A1 B8 void      # the user goes back before this step
bash .claude/scripts/asset-status.sh passed AR5-A1           # the passed steps
```

A step gets at most four fix loops in one attempt. After the fourth loop fails, the work of the step is thrown away: all approvals inside the step are void, and its files move to `old/<date>-<step>/` in the folder of the part. What the step wrote into the asset sheet or the art document is removed. Then a new attempt starts. After the third failed attempt, ask the user.

### Fresh check

At A1, a reader that did not write the page checks it. The main session starts `asset-reviewer` with the phase `concept` and the step, and names only the section `## Art direction`.

### Real photos

A2 and B2 use real photos from the web. Claude proposes them, and the user marks them on a page:

1. Claude writes `candidates.json` in the folder of the board: a list with `url`, `group`, `reason`, `source` (the page of the photo), `author`, and `license` for each photo. It takes only photos with a clear license.
2. Claude gets the files: `python3 .claude/scripts/photos.py fetch <folder> <step>`. Then it looks at each photo, removes the entries that are wrong, and runs `fetch` again, which moves their files to `rejected/`.
3. The main session starts the page in the background and gives the user the address: `python3 .claude/scripts/photos.py review <folder>`.
4. The user accepts or rejects each photo, adds own photos with their source, and presses Save. A rejected photo has an optional field "Why rejected?".

The folder of the board has `accepted/`, `rejected/`, and `photos.md`, which lists each accepted photo with reason, source, and license, and each rejected photo with the rejection reason. A later search reads the rejection reasons, also those in `old/`, and does not propose such photos again. No photo is deleted.

### Four image types

| Name | What the next person does with it | Where |
|---|---|---|
| Collected reference | Studies the real world | A2, B2 |
| Mood image | Understands the feeling | A2, A3, B7 |
| Design concept | Selects or approves a design | B3 to B7 |
| Reference sheet | Builds the asset | B8 |

Collected references are only input. They are real photos, never AI images, because AI images often repeat common ideas.

### Tools

| Tool | Work |
|---|---|
| Claude | Prompts, reference search, checks against the style guide, simple blockouts |
| Scripts | `photos.py` (photo page), `asset.sh render`, `compare`, and `sheet` |
| Blender | Rough blockout and gray renders |
| Image service | Options, paintover, color versions, final views |
| Krita or GIMP | Small exact corrections, overlay check, sheet layout |
| The user | All decisions and approvals |

## Part A: set the art direction

Part A gives three things that you use again for each asset:

- **Style block:** fixed text for each AI prompt.
- **Style anchors:** 3 to 5 approved images that you attach as references.
- **Never list:** things that must not appear.

An asset in another story starts only after the story with part A is merged into `main`.

The examples are from a third-person adventure in an old cliff monastery.

### A1. Art direction

**Input:** The game design documents and the ideas of the user.\
**Output:** The section `## Art direction` of the art document.

1. Claude: asks the user for what the documents do not answer.
2. Claude: writes one page of text: the mood in three words, the world in one sentence, the game camera and its distance, the detail level, and the never list. Use words that you can see in an image. Words such as "beautiful" or "cinematic" make AI results generic.
3. Main session: does the [fresh check](#fresh-check). The reader describes the game from the page only. Claude compares the answer with the design documents and corrects the page.
4. User: approves the page or asks for changes.

> **Mood:** calm, lonely, warm\
> **World:** old cliff monasteries, wind, few people\
> **Camera:** third person, 6 m behind the character\
> **Detail:** large shapes, readable from 30 m\
> **Never:** modern objects, neon colors, thin spikes, black shadows

![A1: camera test with the player character in front of the tower](asset-concept-images/a1-camera-test.png)

**Gate** (fresh check, then the user): another person can read the page and describe the same game.

### A2. Mood board

**Input:** The A1 page.\
**Output:** The board in `lore/art/style/A2/`: 12 to 20 accepted photos, the rejected photos, and `photos.md`.

1. Claude: searches the web for [real photos](#real-photos) in the groups shape, material, light, and never. It proposes more than it needs, each with a reason, for example "The building grows out of the rock."
2. User: accepts or rejects each photo on the page, changes reasons, and adds own photos.
3. Claude: checks that each group has 3 to 5 accepted photos, each with one reason, source, and license. It searches again for a group with less. Before that, it reads the rejection reasons in `photos.md` and does not propose such photos again.
4. Claude: reports accepted photos that disagree with each other. User: decides which one stays. The never group shows what to avoid, so it may disagree with the other groups.

![A2: mood board with the groups shape, material, light and never](asset-concept-images/a2-mood-board.png)

The tiles of the example are drawn placeholders. Use real photos on your board.

**Gate** (Claude, then the user): 12 to 20 accepted photos, and none of the shape, material, and light photos disagree.

### A3. Style tests

**Input:** The A1 page and the A2 mood board.\
**Output:** The test images `A3_test_<style>_<n>.png` and `A3_check_<n>.png`, and the 3 to 5 style anchors as `A3_anchor<n>.png`, in `lore/art/style/`.

1. Claude: writes one fixed scene text and 3 to 5 style texts, as prompts. It names the accepted photos to upload.
2. User: runs each prompt in the image service, makes 4 images for each style, and saves each as `A3_test_<style>_<n>.png`.
3. User: looks at them at thumbnail size. The main object must be immediately clear.
4. Claude: looks at the saved images, compares them with the A1 page, not with taste, and asks with the mood words, such as "Which version is the most lonely?"
5. User: selects the style.
6. Claude: writes the prompt that tests the selected style on a character and a prop. User: runs it and saves the images as `A3_check_<n>.png`.
7. User: names the best 3 to 5 images. Claude: copies them to `A3_anchor<n>.png`.

If the art document already fixes a style, the tests stay inside that style. They vary only what it leaves open, such as lines and shading. A game that must keep one look between versions needs this.

Fixed scene text, for example:

> A small stone tower with a wide roof on a cliff. A rope bridge connects from the left. Low sun at the upper left. Side view, full tower visible.

Style text, for example:

> **Test 1:** Rounded, thick shapes. Large roof. Few details. Warm, saturated colors.\
> **Test 2:** Flat facets, hard edges. No surface texture. Cool colors, orange roof.\
> **Test 3:** Natural proportions. Visible bricks and cracks. Muted gray-green colors.

![A3: the same scene in a rounded, a faceted and a natural style](asset-concept-images/a3-style-tests.png)

**Gate** (user): the scene, the character, and the prop look like one game.

### A4. Style guide

**Input:** The A3 style anchors, the A1 page, and the A2 mood board.\
**Output:** The section `## Style guide` of the art document, with the line `Status: draft` or `Status: approved` and the AI style block. The test images `A4_test_<n>.png` in `lore/art/style/`.

1. Claude: writes the selected style as rules that can be checked, with a correct and an incorrect example for each. Include shape, proportions, palette, materials, detail level, and light. The status is `draft`.
2. Claude: changes the rules into the style block, and writes prompts for 5 new subjects.
3. User: runs the prompts with the style block and the anchors in the image service, and saves the results as `A4_test_<n>.png`.
4. Claude: checks the results against the rules. If one fails, it corrects the rule, one or two things in each batch, and the user tests again.
5. User: approves the guide. Claude: sets `Status: approved`. Part A is done only with this status.

![A4: style guide with palette and correct and incorrect examples](asset-concept-images/a4-style-guide.png)

> Rounded, thick shapes with a wide base. Oversized roofs. Characters are 4 heads tall. Few large details, no small surface texture. Cream plaster, brown rock, muted green plants, teal roofs. Orange only for important objects. Warm sunlight, brown shadows.

**Gate** (Claude, then the user): all 5 subjects obey the guide.

## Part B: design one asset

Part B goes from many cheap options to one exact design. Use a new chat of the image service for each asset. The example asset is a hand lantern that opens.

### B1. Brief

**Input:** The game design documents and the style guide.\
**Output:** The asset sheet `lore/art/assets/<id>_<name>.md`. It is the only place for the data of the asset.

1. Claude: writes the sheet with the `asset-spec` skill: function before appearance, story, size, must-have items, moving parts, and the concept path (`full` or `simple`), see [Differences by asset type](#differences-by-asset-type).
2. User: approves it.

> **Asset:** hand lantern\
> **Function:** lights dark rooms; the player opens it to light the candle\
> **Story:** monks carried it for many years\
> **Size:** 45 cm, carried in one hand\
> **Must have:** handle, door, stable base

![B1: gray lantern block with size, handle, door and base labels](asset-concept-images/b1-brief.png)

The block shows size and parts only. It is not a design: explore the shapes in B3.

**Gate** (user): each must-have item has a reason.

### B2. References

**Input:** The asset sheet.\
**Output:** The board in `lore/art/assets/<id>/B2/`: accepted and rejected photos, and `photos.md`. The group of a photo is its part, its material, or `use`.

1. Claude: searches [real photos](#real-photos) of each part and material, and of how the object is used, for example how a hand holds a handle. A later search reads the rejection reasons in `photos.md` and does not propose such photos again.
2. User: accepts or rejects each one on the page, and adds more.

![B2: reference board with lantern, hand, copper and glass](asset-concept-images/b2-reference-board.png)

**Gate** (Claude): each part, each material, and the use have an accepted photo.

### B3. Thumbnails

**Input:** The asset sheet and the accepted B2 photos.\
**Output:** 10 to 50 silhouettes on the sheets `B3_batch<n>.png` in `lore/art/assets/<id>/`, and the numbers of the 2 or 3 selected shapes in `## Shape and materials` of the asset sheet.

1. Claude: writes the prompt for one batch of 8 or more solid black shapes with numbers on a plain background, because color and detail can hide a weak shape. One property changes in each batch: wide, tall, round, then unusual.
2. User: uploads the accepted B2 photos, not the style anchors, runs the prompt, and saves the sheet as `B3_batch<n>.png`.
3. User: stops after three batches or less, and names 2 or 3 shapes by batch and number. Claude: writes the numbers into the sheet.

![B3: eight black lantern silhouettes, three of them selected](asset-concept-images/b3-thumbnails.png)

**Gate** (user): you can recognize each selected shape at a very small size. If none passes after three batches, go back to B1.

### B4. Sketches

**Input:** The batch sheets, the selected numbers in the asset sheet, and the style anchors.\
**Output:** The sketches `B4_sketch<n>.png` and the selected one as `B4_selected.png` in `lore/art/assets/<id>/`. The section `## Shape and materials` of the asset sheet.

1. Claude: writes the prompt for sketches of the selected shapes in only three gray values: dark, middle, and light. The most important part gets the strongest contrast.
2. User: uploads the batch sheets and the style anchors, runs the prompt, and saves the sketches as `B4_sketch<n>.png`. User: can combine ideas, such as the roof of A with the body of B.
3. User: selects one sketch and says why, from the brief.
4. Claude: copies it to `B4_selected.png`, and writes the reason, the main forms, and the silhouette into `## Shape and materials`.

Sketch A wins in the example. The light is the focus, and the base is stable.

![B4: three lantern sketches in three gray values](asset-concept-images/b4-sketches.png)

**Gate** (user): the reason for the selection names a point of the brief. If it cannot, go back to B3.

### B5. Volume check

**Input:** `B4_selected.png`, the asset sheet, and the style anchors. A simple prop has no sketch: it uses the accepted B2 photos.\
**Output:** The blockout `B5_blockout.blend` and its renders, and one paintover for each render as `B5_paint_<view>.png`, in `lore/art/assets/<id>/`. A simple prop has no paintover, but its `## Shape and materials`.

1. Claude: builds the blockout in Blender, see [Blockout](#blockout). It checks the size with a simple human figure and tests the moving parts.
2. Claude: renders the fixed views in gray with soft light, see [Files](#files).
3. User: looks at the renders and approves the forms, or asks for a correction. For a simple prop, Claude then writes the shape, materials, and colors from the accepted B2 photos into `## Shape and materials`, the user approves them, and the step is done.
4. Claude: writes the paintover prompt for the three-quarter view. User: uploads `B5_quarter.png`, `B4_selected.png`, and the style anchors, asks for a paintover inside the same outline, and saves it as `B5_paint_quarter.png`.
5. User: approves this paintover. It sets the materials and details for all other views.
6. Claude: writes one prompt for each other render. User: uploads the render, `B5_paint_quarter.png`, and the style anchors, and saves each result as `B5_paint_<view>.png`.
7. Claude: checks that all paintovers show the same object. User: approves them.

![B5: gray blockout from several sides, with a hand test and a door test](asset-concept-images/b5-blockout.png)

**Gate** (Claude, then the user): the forms are approved, all views show the same object, and no part cuts another in an end position.

### B6. Color and materials

**Input:** The approved three-quarter paintover `B5_paint_quarter.png`.\
**Output:** The versions `B6_v<n>.png` and the selected one as `B6_selected.png` in `lore/art/assets/<id>/`. The materials and colors in `## Shape and materials` of the asset sheet.

1. Claude: writes 3 or 4 edit prompts. Each changes one thing, for example: "Edit this image. Change only the roof color to teal. Keep the shape, camera, light and all other parts the same." A new image from text is not permitted, because the shape can also change.
2. User: runs each prompt on the same approved image, and saves each result as `B6_v<n>.png`.
3. Claude: looks for unwanted changes, because the service makes a new, similar image. It makes a gray copy of each version: `bash .claude/scripts/asset.sh sheet reports/B6_gray.png --gray <versions>`.
4. User: selects one version.
5. Claude: copies it to `B6_selected.png` and writes its materials and colors into the sheet.

Version 2 wins in the example, because orange appears only on the important part.

![B6: four color versions of the same lantern](asset-concept-images/b6-colors.png)

**Gate** (Claude, then the user): the version obeys the style guide, and the focus is still clear in the gray copy.

### B7. Final concept

**Input:** `B6_selected.png` and `B5_quarter.png`.\
**Output:** The final concept as `B7_final.png` in `lore/art/assets/<id>/`.

1. Claude: writes the prompt for one clean three-quarter view from the front with mood light, without new ideas.
2. User: uploads both images, runs the prompt, and saves the result as `B7_final.png`.
3. Claude: lists each open design question, such as a part that the image shows unclearly.
4. User: answers them and approves the design.

![B7: the approved lantern in warm mood light](asset-concept-images/b7-final-concept.png)

**Gate** (Claude, then the user): the list of open design questions is empty.

### B8. Reference sheet

**Input:** For each view: the B5 render, its `B5_paint_<view>.png`, and `B6_selected.png`. Also `B7_final.png` and the style anchors. A simple prop uses the B5 render, the accepted B2 photos, and the style anchors.\
**Output:** One file for each view as `B8_<view>.png`, the close-ups as `B8_detail_<n>.png`, and the finished sheet `B8_sheet.png`, in `lore/art/assets/<id>/`.

1. Claude: writes one prompt for each view that has a render: flat light, plain background, no perspective, A-pose for a character, and the side of each part, for example "latch on the left side of the asset".
2. User: for each view, uploads the input files of that view, runs the prompt, and saves the result as `B8_<view>.png`. Do the front view first, and attach it to each later view. The render controls the shape. The paintover controls the shape and the details. `B6_selected.png` controls the colors, and wins when they differ. `B7_final.png` adds design only: its mood light must not change the colors.
3. Claude: puts each result over its render at 50% opacity: `bash .claude/scripts/asset.sh compare <render> <result> reports/overlay_<view>.png`. If the outlines do not agree, it writes a correction prompt, and the user runs it. Each correction is one [fix loop](#passed-steps-and-tries).
4. Claude: puts all views at one height on one baseline: `bash .claude/scripts/asset.sh sheet lore/art/assets/<id>/B8_views.png <B8 views>`. It checks that each part is at the same height in all views.
5. Claude: writes the prompt for the close-ups of the materials and small parts. User: runs it and saves them as `B8_detail_<n>.png`.
6. User: puts the close-ups, the text, the scale figure, and the material notes onto `B8_views.png` in Krita or GIMP, and saves it as `B8_sheet.png`.
7. Claude: sets `references` in the asset sheet to the `B8_*.png` files, `B7_final.png`, and `B5_blockout.blend`, and to nothing else.

The sheet explains the design to the modeler. It uses flat light, because shadows hide shapes.

![B8: reference sheet with four views, scale, materials and a latch close-up](asset-concept-images/b8-reference-sheet.png)

**Gate** (Claude, then the user): each view matches its render, and the finished sheet has the views and the close-ups.

## If a gate fails or the design changes

A step that fails is done again. Go further back only if the cause is earlier:

| Cause | Go back to |
|---|---|
| The function, a must-have item, or the size | B1 |
| The shape | B3, or B4 if the silhouette stays |
| A part does not work in 3D | B5, or B4 if the design must change |
| A color or material | B6 |
| A design change after B7 | B4 or B5 |

The user decides where to go back. The main session logs `void` for that step and each later step. Claude moves their files to `lore/art/assets/<id>/old/<date>-<step>/`, and removes what they wrote into `## Shape and materials` and `references`.

## Differences by asset type

Use the full process only for important assets. The sheet field `concept` is `full` or `simple`.

| Asset | Steps | Special points |
|---|---|---|
| Character, creature | B1 to B8 | Test run, climb, and crouch poses in B5. Use an A-pose in B8. Also render and paint the body without equipment |
| Environment | B1 to B8 | B3 shows small scene compositions, also as black shapes. B5 also renders the game camera, as `B5_game_quarter.png` with `--distance`. Claude adds the list of repeated parts to the sheet, as `## Repeated parts`, in B8 |
| Prop with moving parts | B1 to B8 | B5 and B8 also show each end position, in the views front, left, and three-quarter |
| Simple prop (`concept: simple`) | B1, B2, B5, B8 | B5 has the blockout and its renders, without a paintover. In B8, the B2 photos show the materials, and the style anchors control the style. A front and a three-quarter view with material notes can be sufficient |

## Main risks

- **AI images look correct before they are correct.** The B5 blockout and the B8 overlay check control this risk.
- **Exploration has no natural end.** Limit B3 to three batches.
- **Small errors add up.** Always start from the approved image of the last gate.
- **Rights can be unclear.** Check the license before you give a photo or artwork to an image service.

## Asset description

Each prompt of part B starts with the part of this description that its step needs. Build it from the asset sheet and the style guide, and do not save it as a second source.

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

Wrong: `A cool diver in the game style.` The service does not know the style and invents the gear.
Right: `Must have: one long fin on the left leg (because the player kicks with it).`

## Blockout

The blockout fixes size, proportions, and silhouette. It gives the image service an outline to paint on. It is not the model. The 3D creation step can start from it.

| Part of the asset | In the blockout |
|---|---|
| Body and large forms | Primitives (box, cylinder, sphere, capsule) with simple extrusions. The height is the height of the asset sheet |
| Each must-have item | A separate object with its correct size and place |
| Other parts smaller than 5% of the height | Left out. The paintover adds them |
| Face, fingers, folds, seams, buttons | Left out, unless a must-have item. A hand is a mitten shape |
| Moving parts | A separate object with its origin at the joint |
| Materials, textures, UVs, topology, rig | None. One gray material |

Wrong: a sculpted face and a strap with buckles. This is the work of the 3D creation step, and the user did not approve the design yet.
Right: the head is a sphere of the correct size. The strap is a flat band in the correct place.

A request for more detail belongs in the paintover, not in the blockout.

### Files

In `lore/art/assets/<id>/`:

| File | Content |
|---|---|
| `B5_blockout.blend` | The blockout. Each object has the name of its part. Build a character in an A-pose |
| `B5_front.png`, `B5_back.png`, `B5_left.png`, `B5_quarter.png` | The renders. The first three are orthographic |
| `B5_right.png` | Only if the two sides differ |
| `B5_pose_<name>.blend` and `B5_pose_<name>_quarter.png` | One copy of the blockout in each test pose, and its render. Characters: run, climb, and crouch. Other assets: each end position of a moving part |
| `B5_pose_<name>_front.png` and `_left.png` | Also for each end position of a moving part |
| `B5_body_<view>.png` | A character without equipment |
| `B5_game_quarter.png` | An environment from the game camera |

In `B5_paint_<view>.png` and `B8_<view>.png`, `<view>` is the name of the render without `B5_`, for example `B5_paint_pose_open_front.png` and `B8_body_back.png`.

A size figure and test hands must not be in the renders: hide them in renders (`hide_render`), so that the scale stays correct.

```bash
dir=lore/art/assets/<id>
bash .claude/scripts/asset.sh render $dir/B5_blockout.blend $dir --prefix B5 --soft --views front,back,left,quarter   # add right if the sides differ
bash .claude/scripts/asset.sh render $dir/B5_pose_run.blend $dir --prefix B5_pose_run --soft --views quarter
bash .claude/scripts/asset.sh render $dir/B5_blockout.blend $dir --prefix B5_body --soft --hide <equipment objects>
bash .claude/scripts/asset.sh render $dir/B5_blockout.blend $dir --prefix B5_game --soft --views quarter --distance <m>
```

The script gives: 1536 x 1536 px, one camera scale for all orthographic views of one call, the ground on the same line, the asset in 80% of the image height, plain white background, no cast shadow. `--soft` gives even light from no side, with shaded corners and edges, so that the form reads.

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

- [Concept Art for Clients: From Brief to Delivery](https://80.lv/articles/concept-art-for-clients-from-brief-to-delivery): steps, mood shots, and callout sheets
- [Twists and Turns in the Concept Pipeline](https://www.gamedeveloper.com/art/raw-crude-twists-and-turns-in-the-concept-pipeline): early 3D and movement tests
- [Using 3D Techniques in Video Game Concept Art](https://theseus.fi/bitstream/handle/10024/501432/Iida_Kontkanen.pdf): pipeline, blockouts, and review questions; the first three quarters were read
- [Designing Architecture for Video Games](https://www.therookies.co/blog/education/concept-art-survival-guide-a-step-by-step-approach-to-designing-architecture-for-video-games): blockout, paintover, and callouts
- [AI Game Assets That Match Your Art Style](https://virtuall.pro/blog/how-to-create-ai-game-assets-that-match-your-art-style): style rules and small batches
- [Character turnaround sheet](https://www.ui-skills.com/skills/mengto/character-turnaround-sheet): views, light, and A-pose
