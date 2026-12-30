# TE1: Technical limits

Status: accepted
Serves: [GD1](../game-design/GD1-test-character.md)
Related: [AR1](../art/AR1-test-character.md)

## Goal

The project shows one character, Nerit, with his clips, poses, and props in one scene, and tests this scene. It is not a full game. Each limit keeps the project small and lets a script check it.

`(measured)` marks a result of the headless probe in "Measured facts".

## Platform

TE1-R1: The project runs on macOS on a Mac M1 Max with 32 GB of memory. No other platform is supported.
Reason: This is the only computer of the test.

TE1-R2: The project uses Godot 4.8 stable.
Reason: The task needs 4.7 or newer, and 4.8 is the installed version.

TE1-R3: The project uses the `Forward+` renderer.
Reason: The user chose it. The Mac is fast enough, and an outline in post processing stays possible.

TE1-R4: The user starts the scene from the Godot project. No export preset exists.
Reason: Nobody receives a build.

TE1-R5: The only addon is gdUnit4 v6.2.3, in `addons/gdUnit4/`. It is installed.
Reason: The tests need it. The scene needs no other addon.

## Project structure

TE1-R6: The files are in these folders.
Reason: Each agent owns its own folders.

| Path | Content |
|---|---|
| `project.godot` | Settings, with the main scene `scenes/main.tscn` |
| `scenes/main.tscn` | Camera, white ambient light, ground, and the character scene |
| `scenes/character.tscn` | The character, its props in the hands, and its script |
| `scripts/`, `resources/` | GDScript, and data in `Resource` files |
| `assets/models/` | The four GLB files of AR1 and `props.json` |
| `test/integration/`, `test/e2e/`, `test/fixtures/` | Tests and their scenes |

TE1-R7: `character.tscn` works without `main.tscn`.
Reason: An integration test loads the character alone.

TE1-R8: The project has no autoload.
Reason: One scene has no global state.

TE1-R9: No agent edits an imported model in Godot. A change comes from a new GLB file.
Reason: A new pipeline version must replace the old files with no manual work.

## Character

TE1-R10: One `AnimationPlayer`, from the GLB, plays all clips and poses. The project has no `AnimationTree`.
Reason: The scene shows one clip at a time.

TE1-R11: The clips change with no cross-fade.
Reason: In a cross-fade the scale of a gear copy goes from 1 to 0, and the gear shrinks on the screen (measured).

TE1-R12: The gear and the face that a clip shows do not depend on the clip before it. The `AnimationPlayer` has `deterministic` on.
Reason: If a clip has no track for a bone, the bone keeps the scale of the last clip. Then the gear stays hidden (measured).

TE1-R13: The code and the tests use the clip names without `-loop`, for example `idle`.
Reason: The import sets the loop and removes the suffix from the name (measured).

TE1-R14: A clip that does not loop stops on its last frame. A pose stays until the next change.
Reason: The end of `put_on_mask` must stay visible.

TE1-R15: A prop file is visible only in the clips that AR1-R9 names, on the named hand bone.
Reason: At all other times `character.glb` shows its own gear copy.

TE1-R16: The scene reads the offset of each prop from `props.json` when it starts. No file, or no entry, means no offset.
Reason: The offset has one source, and each pipeline version has its own values.

TE1-R17: In `jump`, the scene moves the character node up at the takeoff and back to the ground at the landing. In all other clips and poses, the node does not move.
Reason: GD1 and AR1-R14 say that the game adds the height. The user chose this.

TE1-R28: The scene reads the time of the takeoff and of the landing from the movement of the hips in the clip `jump`. No time is written in the code or in a data file.
Reason: Each pipeline version has its own timing, and a new GLB file must work with no manual work.

- The takeoff is the first time that the hips go up through their start height.
- The landing is the last time that the hips go down through their start height.
- The height of the character at the time `t` after the takeoff is `0.5 * g * t * (T - t)`. `T` is the time from the takeoff to the landing, and `g` is 9.8 m/s². Example: 0.5 seconds in the air give a jump of 0.31 m.

TE1-R29: If the clip has no takeoff before a landing, the character stays on the ground and the scene writes an error to the log.
Reason: A wrong clip must be visible and must not stop the scene.

TE1-R18: The scene has two input actions, `next_clip` and `previous_clip`, on two keys. After the last clip or pose comes the first one.
Reason: The user must see each clip, and a test can send an action in headless mode (measured).

## Limits

TE1-R19: The scene runs at 60 frames each second or more at 1920 x 1080 on the target Mac.
Reason: Fast clips such as `run` must look smooth.

TE1-R20: The character and its props have 43,000 triangles or fewer in one frame.
Reason: This is the sum of the AR1 budgets: 30,000 for the character, 10,000 for all gear copies, and 3,000 for the largest prop in a hand.

TE1-R21: The scene has one instance of the character. Its only light is white ambient light. It has no shadow, no toon shader, and no outline.
Reason: The user chose the look of the comparison viewer (AR1-R15).

TE1-R22: The project saves no data.
Reason: Nothing must stay after the scene closes.

## Tests

TE1-R23: All tests pass in a window and in headless mode.
Reason: The gate script opens a window. A computer without a screen needs headless mode.

TE1-R24: No test uses the mouse, a click on the UI, or an image of the screen.
Reason: gdUnit4 does not support UI interaction in headless mode, and headless mode gives no image (measured).

TE1-R25: The look of the scene has only `check` criteria.
Reason: See TE1-R24. A person or a reviewer must see the picture.

TE1-R26: Tests check these results: each clip and pose of GD1 exists, each loop repeats, each shape key of AR1-R8 exists, each prop is in the correct hand, each gear copy is visible in the clips of AR1-R11, the root bone does not move, and the character node is above the ground only between the takeoff and the landing of `jump`.
Reason: These are the points that a new GLB file can break.

TE1-R27: The full test run takes 120 seconds or less.
Reason: It runs at each commit, and the gate script stops at 540 seconds.

### Commands

The gate, in a window:

```bash
bash .claude/scripts/run-tests.sh
```

Headless:

```bash
bash .claude/scripts/godot.sh --headless --path . --import
bash .claude/scripts/godot.sh --headless --path . -s -d --remote-debug tcp://127.0.0.1:0 res://addons/gdUnit4/bin/GdUnitCmdTool.gd --ignoreHeadlessMode -a res://test -c
```

Without `--ignoreHeadlessMode`, gdUnit4 stops with an error. `run-tests.sh` cannot send this option.

## Decisions

### TE1-D1: Renderer
- Context: The scene has one character. It needs no effects now (TE1-R21).
- Decision: `Forward+`.
- Other options: `Mobile` is lighter, but it has no normal buffer. `Compatibility` is the nearest to a web viewer, but it has no normal buffer and fewer effects.
- Result: An outline is possible later. Until then, a change is one project setting.

### TE1-D2: Play of the clips
- Context: 9 clips and 3 poses, one at a time. Bone scales show and hide the gear.
- Decision: `AnimationPlayer` with `deterministic` on and no cross-fade.
- Other options: `AnimationTree` with a state machine is for blends that we do not need. A script that hides the gear is a second source for the table of AR1-R11.
- Result: The change between two clips is a hard cut.

### TE1-D3: Props in the hands
- Context: Each prop is a file with its origin at the grip. AR1-R13 gives an offset in the axes of the hand bone.
- Decision: One `BoneAttachment3D` for each hand, with the props below it. The script shows and hides them.
- Other options: Load and free the prop at each change. This is more code and makes tests slower.
- Result: The axes of the GLB and of Godot are equal, so the values of `props.json` need no conversion.

### TE1-D4: Test mode
- Context: gdUnit4 blocks headless mode by default, because UI interaction does not work there.
- Decision: The tests use only frames, actions, and public values. Thus they work in the two modes.
- Other options: Only a window needs a screen. Only headless does not run the real renderer.
- Result: The gate script stays as it is.

### TE1-D5: Height of the jump
- Context: The clip `jump` stays in place. The scene adds the height, with the times from the clip.
- Decision: Read the height of the hips from the clip one time at the start, and calculate the height of the jump from the time in the air.
- Other options: Times written in a data file must change with each GLB file. Markers in the clip do not exist in the GLB format. A fixed height does not agree with the time in the air.
- Result: The scene needs no input from `art-director`. A clip in which the hips do not go through their start height gives no jump (TE1-R29).

## Measured facts

A probe outside the project used Godot 4.8 stable in headless mode, with a small GLB made by a script. It had two bones, one shape key, one transparent material, two loops, one clip, and one pose.

- `--import` works in headless mode.
- `idle-loop` becomes `idle` with a linear loop. `pose_boast` keeps its name and becomes 0.001 seconds long.
- Bone names with `_` and shape key names stay the same.
- A bone scale of 0 imports and plays with no error.
- In the middle of a cross-fade from scale 1 to 0, the scale is about 0.5.
- With `deterministic` off, a bone with no track keeps the scale 0 of the last clip. With it on, the bone goes back to 1.
- `Input.action_press()` works. The image of the screen is empty.
- gdUnit4 v6.2.3 runs on Godot 4.8 stable with the headless command above. Exit code 0: all tests pass. 100: a test fails. 103: `--ignoreHeadlessMode` is missing.
- `scene_runner()` loads a `.tscn` file, but not a `.glb` file.

## Checks in the first stories

These points need the real files or the finished scene. If one fails, `tech-lead` changes this document.

1. The real `character.glb` imports as the small GLB of the probe does.
2. The hips in the real `jump` clip give the correct takeoff and landing (TE1-R28).
3. The finished scene holds 60 frames each second (TE1-R19).

## References

- [gdUnit4 v6.2.3, README](https://github.com/godot-gdunit-labs/gdUnit4/blob/v6.2.3/README.md): the supported Godot versions.
- [Godot, renderers](https://docs.godotengine.org/en/stable/tutorials/rendering/renderers.html): the buffers and effects of each renderer.
- [Godot, upgrade to 4.8](https://docs.godotengine.org/en/stable/tutorials/migrating/upgrading_to_godot_4.8.html): the changes after 4.7.
