# Style guide conventions

The art style of a game is one mood board and a short written style guide. `art-director` makes them one time, at the start of a project. All later art follows them.

The method of the board is in [Mood board conventions](mood-board-conventions.md).

## Does the project have a style

The project has an art style if an art document `lore/art/AR<n>-<name>.md` has one of these:

- The line `Status: accepted` at its top, and a section `## Style`.
- A section `## Style guide` with `Status: approved`.

**The project has a style:** do not run this process.\
**The project has no style, or the user wants a new one:** run it before the first asset.

## Workflow

| Step | Actor | Work | Output |
|---|---|---|---|
| S1 Collect | `art-director` | Read the design documents, ask the user what they do not answer, then search images, each with its [sentence](mood-board-conventions.md#the-sentence) | `candidates.json` and the images |
| S2 Review | User, on the marking page | Accept, reject, or change each image. Add own images | Marks and `photos.md` |
| S3 Style guide | `art-director`, then the user | Check the board, write the style guide, and ask the user to approve it | The art document with `Status: accepted` |

**Art document:** the file that holds the style. If no file holds it, make `lore/art/AR<n>-style.md` with the next free number.\
**Folder of the board:** `lore/art/style/board/`.

### Groups

| Group | Images of |
|---|---|
| `shape` | Forms and proportions |
| `material` | Surfaces and colors |
| `light` | Light and mood |
| `never` | What must not appear |

### Gate of the board

- 12 to 20 accepted images, with 3 to 5 in each group.
- The images of `shape`, `material`, and `light` agree with each other. If two disagree, report it. The user decides on the page.

### The written style guide

Keep it to about one page. Use words that you can see in an image. Words such as "beautiful" or "cinematic" say nothing. Write it in these sections of the art document:

| Section | Content |
|---|---|
| `## Style` | The visual identity, the world in one sentence, the game camera and its distance, the detail level. Each principle has a design test ("When X and Y conflict, we choose X") and names a pillar |
| `## Mood` | The mood in three words, and the look and light of each game state, such as calm and danger |
| `## Shapes` | Shape language and proportions. Characters and objects have a readable silhouette |
| `## Colors` | The palette. Each color has a meaning. A backup for color-blind players, such as shape or brightness |
| `## Materials` | The surfaces and their detail |
| `## Never` | What must not appear |
| `## Mood board` | Each accepted image with its sentence, by group. The path is relative to the art document, for example `style/board/accepted/shape_01.jpg` |

Each rule in `## Shapes`, `## Colors`, and `## Materials` can be checked. It has a correct and an incorrect example.

Example rule: `Roofs are wider than the walls under them. Correct: the roof covers the door. Incorrect: a flat roof flush with the wall.`\
Wrong: `Cozy, charming roofs.`

## Do not

- Do not make test images of the style. The board and the guide are the output.
- Do not write a rule that no accepted image or design document supports.
- Do not change the budgets or the export format of the art document.
