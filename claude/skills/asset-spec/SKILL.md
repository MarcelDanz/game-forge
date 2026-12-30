---
name: asset-spec
description: Use this skill when you write, change, or check the asset sheet of a 3D asset in lore/art/assets/. It gives the format, an example, and the rules of the specification step.
---

# ASSET-SPEC

The asset sheet is the only place for the data of one asset, also for its status. Each later step reads it.

## Workflow

1. Read the design documents that name the asset, and the art documents.
2. Write `lore/art/assets/<id>_<name>.md` in the format below, for example `AR5-A1_keeper.md`. The sheets are the asset list. Take the next free ID from the file names.
3. Check the sheet with the `asset-review` skill, phase `specification`.
4. Report the sheet, and each value that the documents do not give.

## Format

````markdown
# AR5-A1: Lighthouse keeper

```yaml
id: AR5-A1
name: keeper              # snake_case, also the folder name in blender/
class: character          # character, creature, prop, or environment
role: quest giver
requirements: [AR2-R2]     # the art requirements that the asset must meet
template:                 # optional. Empty by default
height_m: 1.72            # the total height of the model, with hair and gear
concept: full             # full, or simple for a simple prop
moving_parts: []          # names of the parts that move
camera_distance_m: [2, 6] # nearest and farthest distance in the game
budget:                   # copy the values from the art document
  triangles: 30000
  materials: 3
  textures_px: {body: 2048, gear: 1024}
rig:                      # a rigid asset: rig: none
  skeleton: godot-humanoid
  weights_per_vertex: 4
  face_shapes: none
  secondary_motion: [coat]
animations: [idle, walk, talk] # a rigid asset: []
references: []            # the concept step adds the image paths
status: draft             # draft, "<step> in progress", "<step> passed", done
```

## Function
<!-- What the player does with it, or what it does for the player. -->
Gives the player the first quest at the harbor. The player finds it at night by its lamp.

## Story
<!-- Two sentences at most. Only what changes the look. -->
Has watched the lamp for forty years. The sea air bleached the coat.

## Must have
<!-- One line for each item: the item, its place, and the reason. A check must be able to say yes or no. -->
- A lamp in the left hand (because the player finds the keeper by its light).
- A long coat to the knees (because it gives the silhouette).

## Acceptance
<!-- What the finished asset must do, beyond the final list of the pipeline. -->
- The lamp is visible from 6 m.

## Shape and materials
<!-- Empty at first. The concept steps B3 to B6 fill it. -->
````

Wrong: `- Cool gear.` No check can answer yes or no, and there is no reason.
Right: `- A lamp in the left hand (because the player finds the keeper by its light).`

## Do

- Ask for a budget that the art document does not give. Report it as an open question.

## Do not

- Do not invent a design value. Mark a value that the documents do not give with `(guess)`.
- Do not copy the data of the sheet into a second file.
- Do not change `status`. The pipeline sets it, and `art-director` sets `done` in check mode.
