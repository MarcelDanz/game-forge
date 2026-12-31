# AR1: Test character

Status: accepted
Serves: [GD1](../game-design/GD1-test-character.md)

## Goal

Each version of the asset pipeline makes the same Nerit. GD1 gives the design, the clips, and the poses.
This file is the only source of the style, the budgets, the texture sizes, and the export format.
Left and right are the sides of the character.

## Style

AR1-R1: The look is painted anime, similar to Bloomwalker and Princess Mononoke. The character is original. Copy no character and no design from these works.
Reason: The user chose this style.

The traits of the style:

- **Shapes:** Large, simple shapes with clean curves. The silhouette comes first. Small detail is rare on the body and is permitted on the gear.
- **Shading:** Two flat tones for each surface, light and shadow, with a hard edge between them. A soft gradient is permitted in a tone. The body has no grain and no photo texture. The gear can show brush marks.
- **Shadow color:** A shadow changes the hue and is not gray. Skin shadows are warmer and redder. Shadows on light cloth are cooler.
- **Lines:** Thin, dark brown ink lines, with small changes in width and some gaps. They show seams, folds, fingers, ears, and the edges of hair clumps.
- **Colors:** Clear, warm colors as in sunlight. Each part has one main color.
- **Face:** Smooth and almost flat. Large, wide eyes with a thick dark upper lid line, a large iris that is lighter at the bottom, and one small white highlight. The nose is one small mark. The mouth is one thin line, or one flat shape when it is open. The eyebrows are thin and have the color of the hair.
- **Hair:** One large mass, cut into broad clumps with pointed, curved ends. A few hard-edged light patches show the shine. No thin strands.

AR1-R15: The comparison viewer uses only white ambient light. It has no toon shader and no outline. The game does everything else in post processing.
Reason: The user judges only the work of the pipeline.

With ambient light, only the textures and the silhouette are visible. Thus the work is divided:

- **The pipeline version paints in the base color:** the two tones, the ink lines, and the highlights of the eyes and the hair. The shadow tone is on surfaces that point down or are covered, such as below the hair, the chin, and the scarf, and in the folds. It is not on one side only, as from a lamp or the sun.
- **The game adds:** light from a direction, cast shadows, light on the edges, and the outline around the silhouette.
- The files contain no outline mesh and no toon shader. `3d-model-conventions.md` permits only `Principled BSDF` and normals that point out.
- The metallic value is 0 on all surfaces, because metal is black in ambient light.

AR1-R2: Nerit looks like a 13-year-old boy. He is 1.55 m high without the hair, and 5.5 heads high. He is slim, with slightly large hands and feet.
Reason: All versions must have the same size and age.

AR1-R3: The wetsuit covers the body from the neck to the wrists and the ankles. It has thick panels and a plain, age-appropriate cut.
Reason: Nerit is a child.

AR1-R16: The scarf is plain, narrow, and wrapped around the neck, with two loose ends. It is not a cape, and it has no large knot and no pattern.
Reason: Nerit must stay original.

## Colors

AR1-R4: The base color uses this palette. Darker and lighter tones of each color are permitted.
Reason: All versions must have the same colors.

| Part | Color |
|---|---|
| Skin | Warm tan `#C68A5E` |
| Hair | Dark brown `#4A2E22`, sun-bleached tips `#B8743A` |
| Eyes | Sea green `#3F8F7A` |
| Wetsuit | Deep teal `#1F4E5A`, dark panels `#22303A` |
| Scarf | Cream `#F0E3C8` |
| Shell cords | White shells `#FAF6EC`, brown cord `#7A5236` |
| Pouch | Gray-brown `#6B5A48` |
| Mask, device, fins (the accent) | Yellow `#F2B632`, dark rubber `#2A2D30` |
| Device screen | Pale cyan `#7FE0D0` |
| Mask lens | Pale blue `#BFE3E6`, 30% opaque |

## Materials

AR1-R5: The character has one opaque material. The device and the fins have one opaque material each. The mask has two: one opaque, and one transparent for the lens.
Reason: The eyes must be visible through the lens. Other parts do not need transparency.

AR1-R6: The surfaces are matte. Only the lens and the device screen have a soft shine. The normal map shows only large folds and panels, with no fine grain.
Reason: Reflections and fine grain break the flat tones.

## Budgets

AR1-R7: Each file stays in these limits. Triangles are counted in the GLB.
Reason: A comparison needs equal limits.

| File | Maximum triangles | Texture size |
|---|---|---|
| `character.glb` | 30,000 | 2048 x 2048 |
| `prop_mask.glb` | 1,500 | 1024 x 1024 |
| `prop_device.glb` | 3,000 | 1024 x 1024 |
| `prop_fins.glb` | 2,000 for the two fins | 1024 x 1024 |

- The 30,000 triangles include the body, hair, scarf, shell cords, and pouch. They do not include the gear copies of AR1-R11.
- Each file has one texture set: base color, normal, and roughness with metallic. Each map has the size in the table. The lens has no texture.

## Face

AR1-R8: The face has these shape keys, with these names. The value goes from 0 to 1.
Reason: The face moves with shape keys, and all versions must show the same expressions.

| Shape key | Used in |
|---|---|
| `blink_left`, `blink_right` | Blink in the clips. `blink_left` is the wink in `pose_boast` |
| `smirk_right` (closed mouth) | `idle-loop` |
| `grin_right` (teeth visible) | `pose_boast` |
| `brow_up_left` | `check_device` |
| `look_left`, `look_right` | `crouch-loop` |
| `look_down` | `check_device` |
| `look_up` | `swim-loop`, to look forward |

`look_up` moves the irises and the upper eyelids up. It does not turn the head. In `swim-loop`, the neck and head bones also bend back if this is necessary to look forward.

## Export format

AR1-R9: The export has this format.
Reason: One viewer must load the files of all versions.

| Item | Format |
|---|---|
| Character file | `character.glb`, with all clips and poses |
| Prop files | `prop_<name>.glb`. The origin is at the grip |
| Looped clip | `<name>-loop` |
| Other clip | `<name>` |
| Pose | `pose_<name>`, a clip with one frame |
| Hand bones | `LeftHand` and `RightHand`. The names have no dot, because the three.js loader removes dots. For these bones, this format wins over rule 9 of `3d-model-conventions.md` |
| Prop in the hand | One line for each prop: the hand, and the clips that show it. The axes of the prop are equal to the axes of the hand bone, measured in the GLB |
| Scale | 1 unit is 1 m |
| Front | -Y in Blender, +Z in the GLB |

Props in the hand:

- `prop_mask`: `LeftHand`, in `put_on_mask`.
- `prop_device`: `RightHand`, in `check_device`.
- `prop_fins`: `RightHand`, in `pose_fins`.

AR1-R10: A prop in the hand stays in that hand from the first frame to the last frame of the clip.
Reason: The format has no time for a prop to appear or go away.

- `check_device` starts and ends with the right hand on the device in the pouch.
- `put_on_mask` starts with the left hand on the mask at the hip. It ends with the left hand on the mask on the face.

AR1-R11: `character.glb` contains copies of the props for the states that are not in a hand.
Reason: The format attaches prop files to the hands only.

- Each copy has the mesh and the materials of its prop file. Each copy on a foot is one of the two fins: the left fin or the right fin. The copy on the back has the two fins. A copy follows only its own bone in the table.
- Each clip and each pose sets the scale of all six bones: 1 shows the copy, 0 hides it. The scale does not change in a clip.

| Bone | Parent | Scale is 1 in |
|---|---|---|
| `gear_mask_hip` | Hips | All clips and poses, except `swim-loop`, `float-loop`, `put_on_mask` |
| `gear_mask_face` | Head | `swim-loop`, `float-loop` |
| `gear_device` | Right thigh | All clips and poses, except `check_device` |
| `gear_fin_left`, `gear_fin_right` | Foot of the same side | `swim-loop`, `float-loop` |
| `gear_fins_back` | Upper spine | All clips and poses, except `swim-loop`, `float-loop`, `pose_fins` |

The fins on the back are vertical. The blades point up, and two dark loops on the wetsuit hold them. Each fin is 0.55 m long, so that the fins do not touch the legs in a crouch.
The fins on the back do not go through the head, the hair, or the scarf in any clip or pose.

AR1-R12: Bones move the hair and the scarf, and the clips contain this movement.
Reason: A GLB file cannot contain a cloth simulation.

AR1-R13: In the viewer, each prop in a hand sits in the palm, not at the wrist. The artist of each version selects the best method for each prop.
Reason: The origin of a hand bone is usually at the wrist, and the best method is different for each character and prop.

- If the viewer needs an offset, the artist records it in `props.json`, in the same folder as the GLB files.
- Example: `{"prop_mask": [0.0, 0.08, 0.02]}`. The values are X, Y, and Z in meters, in the axes of the hand bone in the GLB. A prop with no entry has no offset.

AR1-R14: All clips stay in the same place. The game moves the character.
Reason: The user chose this rule for all animations.

- The root bone does not move in any clip or pose.
- The hips can move a small distance for the weight of the body, but they do not travel. In a looped clip, they come back to their start position.
- In `jump`, the hips go down for the bend, up for the stretch, and down for the landing. The clip does not contain the height of the jump, because the game adds it. The clip starts and ends in the same place.
