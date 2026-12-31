# Mood board conventions

How to make a mood board: images from the internet, each with one sentence that says why it was chosen and what to take from it. The [asset concept](asset-concept-conventions.md) and the [style guide](style-guide-conventions.md) use this method. Each of them gives its own groups, gate, and output.

## Workflow

1. **Collect** (agent). [Find the images](#find-an-image) and [save each one](#save-an-image). Propose more images than you need.
2. **Review** (main session, then user). The main session runs `python3 .claude/scripts/photos.py review <folder>` in the background and gives the user the address. The user accepts or rejects each image, changes sentences, adds own images, and presses Save. Each image needs a mark. A rejected image has an optional field "Why rejected?".
3. **Check** (agent). Read `photos.md`. Check the gate of your process. If it fails, report the missing part and stop.

A later round adds new entries to `candidates.json` and keeps the old ones, with their `mark`. Before a new search, read the rejection reasons in `photos.md` and do not propose such images again.

## Find an image

1. Search pages with `WebSearch`.
2. Read a page with `WebFetch`, and ask for the addresses of its image files.
3. If `WebFetch` does not give them, open the page in the built-in browser (`mcp__Claude_Browser__*`). Use the browser only to navigate and to find the addresses. Open your own tab. Do not navigate or close another tab: the user can have the marking page in it.

The rule "Automated steps" of `orchestration-conventions.md` applies. Example: a browser tool says that a site needs a permission. Do not call `request_access`. Take another source.

## Save an image

`WebFetch` is the only way to save an image.

1. Call `WebFetch` with the address of the image file. It saves the file and names its path in a note below its answer. The answer itself says nothing about the picture.
2. Look at the saved file with `Read`.
3. If it is right, copy it to `<folder>/candidates/<group>_<nn>.<ext>`. Use only letters, digits, `-`, and `_`.
4. Add `{"file": "<group>_<nn>.<ext>", "group": "<group>", "reason": "<sentence>"}` to the list in `candidates.json`.

If `WebFetch` saves no file, take another image.

## Files

| In the folder of the board | Content |
|---|---|
| `candidates.json` | The list of images with their marks |
| `accepted/`, `rejected/` | The images. `candidates/` holds the images without a mark |
| `photos.md` | The accepted images with their sentences, and the rejected images with the rejection reasons |

The agent of step 3 commits the full folder, also the images that the user added.

## The sentence

One sentence for each image. It says what to take and why. Only the part that it names applies. The rest of the image does not.

Example: `Take the wide, heavy brim, because the player knows the keeper by this outline from above.`\
Wrong: `Nice hat.` It names no part and no reason.

## Do

- Use images in any style: photos, game art, paintings, or renders.
- Use `jpg`, `png`, or `webp`.
- Search with general words for the subject. Example: `oil lantern brass handle`.

## Do not

- Do not send project content to a website.
- Do not collect the source, the author, or the license of an image. The repository is private.
- Do not delete an image file.
- Do not get an image with `curl`, `wget`, a script, or a browser download.
- Do not change a mark or a sentence of the user. The user changes them on the page.
- Do not generate images.
