# Asset concept conventions

The concept of one 3D asset is a mood board in its asset sheet. No agent and no user draws the design. The 3D creation builds the model from the sheet and the board. The process is the same for each asset: characters, creatures, props, and environments.

The method of the board is in [Mood board conventions](mood-board-conventions.md).

## Workflow

| Step | Actor | Work | Output |
|---|---|---|---|
| C1 Collect | `concept-artist` | Search images for the asset, each with its [sentence](mood-board-conventions.md#the-sentence) | `candidates.json` and the images |
| C2 Review | User, on the marking page | Accept, reject, or change each image. Add own images | Marks and `photos.md` |
| C3 Board in the sheet | `concept-artist` | Check the gate, then add the board to the asset sheet | `## Reference board` and `references` |

**Input:** the asset sheet `lore/art/assets/<id>_<name>.md`, and the art style of the project, see [Style guide conventions](style-guide-conventions.md).\
**Folder of the board:** `lore/art/assets/<id>/board/`.

### Groups

| Group | Images of |
|---|---|
| `shape` | The full asset: outline and proportions |
| One for each part | A part, such as each must-have item and each moving part |
| One for each material | A surface and its wear |
| `use` | How the asset is held, worn, or moved |
| `never` | What to avoid. Optional |

Propose 3 to 5 images for each group. No agent draws the design, so look for images that show what the modeler cannot guess, such as the back of a coat.

### Gate

- `shape`, each part, each material, and `use` have an accepted image.
- The accepted images agree with each other. If two disagree, for example two different hat shapes, report it. The user decides on the page.

### The board in the sheet

In `## Reference board`, one heading for each group, then each accepted image with its sentence, copied exactly. The image path is relative to the sheet:

```markdown
## Reference board

### hat

![hat_02](AR5-A1/board/accepted/hat_02.jpg)
Take the wide, heavy brim, because the player knows the keeper by this outline from above.
```

Set `references` in the sheet to the paths of the accepted images from the project root, for example `lore/art/assets/AR5-A1/board/accepted/hat_02.jpg`.

## Change the board

A change to the asset after step C3 goes to step C1 or C2: search again, or let the user mark again. Then do step C3 again. The sheet and the board agree at all times.

## Use the board

The sheet and the board together are the design. The modeler and the reviewer follow these rules:

- Take from each image only what its sentence names.
- When the sheet and an image disagree, the sheet wins.
- For a part that no image and no sheet line describes, follow the art style, and report it.

Example: the sentence of `coat_01` names the cut of the coat. The coat in the image is red, and the style guide has no red. The model gets the cut, not the color.

## Do

- Change only `## Reference board`, `references`, and a value that the user gave.

## Do not

- Do not draw, generate, or paint over a design image.
- Do not model the asset in this step.
