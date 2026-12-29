# Run comparison viewer

A local page that shows two benchmark runs side by side (TE2, phase 2).

## Start

Do these commands in the repository root.

```sh
npm ci --prefix viewer
python3 -m http.server --bind 127.0.0.1
```

Open <http://127.0.0.1:8000/viewer/>.

## Test data

```sh
/Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python viewer/test/make-test-data.py
```

Open <http://127.0.0.1:8000/viewer/?data=test/data>. `?data=<folder>` is relative to `viewer/`.
The default folder is `../benchmark/runs`.

## Data format

The session that stores a run writes these files.

```text
benchmark/runs/
  index.json
  <id>/
    character.glb
    prop_<name>.glb
    props.json      optional
    run.json
    scores.json     optional
```

The GLB files have the export format of AR1.

`index.json` gives the runs in the order of the lists:

```json
{ "runs": ["B1"] }
```

`run.json` is one object with these keys. A value can be a text, a number, a list, or an object.
Write `"not available"` when a source has no value. The viewer also shows this text for a key that is not there.
The viewer does not show other keys.

```json
{
  "suite_commit": "bench-B1 (1a2b3c4)",
  "inputs": ["benchmark/inputs/phase-1", "benchmark/inputs/phase-2"],
  "template": "none",
  "models": ["<model id>"],
  "effort": { "session": "medium", "blender-artist": "medium" },
  "time": "2 h 10 min",
  "tokens": "not available",
  "tool_versions": { "Claude Code": "<version>", "Godot": "<version>", "Blender": "<version>", "ComfyUI": "not available" },
  "fix_loops": 3,
  "attempts": 1,
  "manual_help": "none"
}
```

`scores.json` is a flat object, name to value:

```json
{ "silhouette": 0.82, "face": 7 }
```

`props.json` gives an offset for a prop in a hand: X, Y, Z in meters, in the axes of the hand bone (AR1-R13).

```json
{ "prop_mask": [0.0, 0.08, 0.02] }
```

## One prop by itself

The list "Prop" shows one prop file, without the offset, in place of the character on the two sides.
"Character", or a selection in "Animation" or "Pose", gives back the character and its last view.

## Props in the hand

`props.config.json` gives the hand and the clips of each prop. It applies to all runs.

## Light

The page uses only white ambient light and no tone mapping.
It removes the reflection of the ambient light (`removeAmbientReflection` in `main.js`):
a surface shows its base color, a little darker at flat view angles, and metal is black (AR1).
