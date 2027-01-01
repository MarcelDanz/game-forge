# AR1-A1: Nerit

```yaml
id: AR1-A1
name: character
class: character
role: fixed target for the comparison of asset pipeline versions
requirements: [AR1-R1, AR1-R2, AR1-R3, AR1-R4, AR1-R5, AR1-R6, AR1-R7, AR1-R8, AR1-R9, AR1-R10, AR1-R11, AR1-R12, AR1-R14, AR1-R15, AR1-R16]
template:
height_m: 1.55                 # decision of the user. It replaces only the height of AR1-R2
moving_parts: []
camera_distance_m: [1.5, 4]    # nearest: the face. Farthest: the full body
budget:                        # without the gear copies
  triangles: 30000
  materials: 1
  textures_px: {character: 2048}
rig:
  skeleton: godot-humanoid     # it has the names LeftHand and RightHand of AR1-R9
  weights_per_vertex: 4
  face_shapes: [blink_left, blink_right, smirk_right, grin_right, brow_up_left, look_left, look_right, look_down, look_up]
  secondary_motion: [hair, scarf]
animations: [idle-loop, walk-loop, run-loop, swim-loop, float-loop, crouch-loop, jump, check_device, put_on_mask, pose_boast, pose_fins, pose_crouch]
references:
  - lore/art/assets/AR1-A1/board/accepted/feet_02.jpg
  - lore/art/assets/AR1-A1/board/accepted/wetsuit_03.jpg
  - lore/art/assets/AR1-A1/board/accepted/scarf_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/scarf_04.jpg
  - lore/art/assets/AR1-A1/board/accepted/hair_03.png
  - lore/art/assets/AR1-A1/board/accepted/face_04.jpg
  - lore/art/assets/AR1-A1/board/accepted/shell_cords_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/shell_cords_02.jpg
  - lore/art/assets/AR1-A1/board/accepted/pouch_01.png
  - lore/art/assets/AR1-A1/board/accepted/mask_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/mask_04.jpg
  - lore/art/assets/AR1-A1/board/accepted/fins_01.webp
  - lore/art/assets/AR1-A1/board/accepted/neoprene_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/neoprene_02.jpg
  - lore/art/assets/AR1-A1/board/accepted/neoprene_03.jpg
  - lore/art/assets/AR1-A1/board/accepted/neoprene_04.jpg
  - lore/art/assets/AR1-A1/board/accepted/use_05.jpg
  - lore/art/assets/AR1-A1/board/accepted/never_02.jpg
  - lore/art/assets/AR1-A1/board/accepted/user_hair_01.png
  - lore/art/assets/AR1-A1/board/accepted/user_face_01.png
  - lore/art/assets/AR1-A1/board/accepted/user_fins-back_01.png
  - lore/art/assets/AR1-A1/board/accepted/user_device_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/user_painted_01.png
  - lore/art/assets/AR1-A1/board/accepted/user_painted_02.png
  - lore/art/assets/AR1-A1/board/accepted/user_hands_01.jpg
  - lore/art/assets/AR1-A1/board/accepted/user_shape_01.png
status: 2 passed
```

Left and right are the sides of the character. AR1 gives the style, the colors, and the export format. GD1 gives the content of each clip and pose.

## Function

Nerit is the same target for each version of the asset pipeline. The user compares the face, the hands, the hair, the scarf, and the gear in the clips and poses.

## Story

Nerit is a cocky boy, 13 years old, who dives on one breath and shows off about the things that he finds. The sun bleached the tips of his hair.

## Must have

Body and clothes:

- The body of a slim 13-year-old boy, 1.55 m high and 5.5 heads high, thus a head of 0.28 m (because all versions must have the same size and age).
- Slightly large hands and feet (because AR1-R2 gives this shape to the boy).
- Five separate fingers on each hand (because the hands hold gear and `pose_boast` points a thumb).
- Bare feet with visible toes (because `walk-loop` shows the bare feet).
- A wetsuit from the neck to the wrists and the ankles, with no hood, thick panels, and a plain cut (because Nerit is a child and a free diver).
- A cream scarf, plain and narrow, wrapped around the neck, with two loose ends and no large knot (because it shows loose cloth and Nerit must stay original).

Head:

- Wild hair in one large mass of broad clumps with pointed, curved ends, dark brown with sun-bleached tips (because the hair gives the silhouette and shows large movement).
- Large, wide eyes with a sea green iris, a thick dark upper lid line, and one small white highlight (because the face must be readable in the painted anime style).

Asymmetric details:

- Shell cords on the left wrist only: white shells on brown cord (because `put_on_mask` and `pose_fins` show this detail).
- One pouch on the right thigh only, in the color of the wetsuit, held with straps around the thigh, open at the top, with space for the device and the fingers (because the right hand takes the device from it in `check_device`). Decision of the user: this color replaces the pouch color of AR1-R4.
- A dark belt on the wetsuit with one loop on the left hip, and the mask hangs from this loop (because the mask is stored there and needs a visible holder).

Gear (AR1-R11):

- A dark shoulder harness with two straps with buckles across the fins, as in `user_fins-back_01` (because it holds the fins on the back). Decision of the user: it replaces the two loops of AR1-R11.
- A mask of dark rubber with yellow accents, in a pattern that is original to Nerit (because AR1-R4 gives these colors and AR1-R1 asks for an original design).
- The six gear bones, each with a finished copy of its prop: mask on the hip, mask on the face, device, left fin, right fin, and the two fins on the back (because `character.glb` shows the gear that is not in a hand).
- Fins on the back that are vertical, with the blades up, and 0.55 m long (because they must not touch the legs in a crouch).

## Acceptance

- The criteria S2-T1-AC2 to S2-T1-AC10 pass.
- The height, the triangles, and the materials are in the limits when the gear copies are hidden. The command is in the architecture notes of S2.
- The finished character is 1.55 m high and 5.5 heads high.
- The two tones, the ink lines, and the highlights are visible in white ambient light only (AR1-R15).
- From 4 m, the black silhouette shows the wild hair, the scarf, and the fins on the back.
- From 1.5 m, the smirk in `idle-loop` and the raised left eyebrow in `check_device` are visible.
- In `run-loop`, the hair and the scarf trail behind and do not go through the fins on the back.
- In `crouch-loop` and `pose_crouch`, the wetsuit has no hole, and the body does not go through itself.
- In `swim-loop` and `float-loop`, the eyes are visible through the lens, and the hair does not go through the lens.

## Reference board

### shape

![user_shape_01](AR1-A1/board/accepted/user_shape_01.png)
take the 13yo boy body, head to body ratio. Don't take cape or clothes.

### hands

![user_hands_01](AR1-A1/board/accepted/user_hands_01.jpg)
bent and movement of hands and fingers. 

### feet

![feet_02](AR1-A1/board/accepted/feet_02.jpg)
Take the sole, the arch, and the heel, because the walk shows the bottom of the foot.

### wetsuit

![wetsuit_03](AR1-A1/board/accepted/wetsuit_03.jpg)
Take the panel lines in the front and back views and the ends at the wrist and the ankle, because the suit stops there and the feet are bare; do not take the adult body.

### scarf

![scarf_01](AR1-A1/board/accepted/scarf_01.jpg)
Take the plain cream cloth and the narrow width, because the scarf has no pattern and no other decoration.

![scarf_04](AR1-A1/board/accepted/scarf_04.jpg)
Take the overlaps of the cloth around the neck, because they show where the layers go; do not take the large knots.

### hair

![hair_03](AR1-A1/board/accepted/hair_03.png)
Take the side and back views of the messy hair, because they show how the clumps cover the back of the head.

![user_hair_01](AR1-A1/board/accepted/user_hair_01.png)
hair shading, and shape. 

### face

![face_04](AR1-A1/board/accepted/face_04.jpg)
Take the simple changes of the eyebrows and the mouth, because the smirk and the raised eyebrow must be visible from 1.5 m.

![user_face_01](AR1-A1/board/accepted/user_face_01.png)
eye, mouth and nose design.

### shell_cords

![shell_cords_01](AR1-A1/board/accepted/shell_cords_01.jpg)
Take the white shells on the brown cord with small knots, because Nerit has these colors on his left wrist.

![shell_cords_02](AR1-A1/board/accepted/shell_cords_02.jpg)
Take the size of the shells on the wrist, because the shells must be visible but must not stop the bend of the hand.

### pouch

![pouch_01](AR1-A1/board/accepted/pouch_01.png)
Take the open top with a hand in it, because the right hand takes the device from the pouch in check_device.

![user_fins-back_01](AR1-A1/board/accepted/user_fins-back_01.png)
fin attachment on back, mask attachment with belt, thigh pouch.

### loops

![user_fins-back_01](AR1-A1/board/accepted/user_fins-back_01.png)
fin attachment on back, mask attachment with belt, thigh pouch.

### mask

![mask_01](AR1-A1/board/accepted/mask_01.jpg)
Take the single lens and the thick skirt, because the eyes must be visible through one large lens. Don't take the yellow pattern.

![mask_04](AR1-A1/board/accepted/mask_04.jpg)
Take the eyes that are visible through the tinted lens, because swim-loop and float-loop show the eyes behind the lens.

### device

![user_device_01](AR1-A1/board/accepted/user_device_01.jpg)
Take asymmetrical, rugged design. Don't take antenna sticking out of device.

### fins

![fins_01](AR1-A1/board/accepted/fins_01.webp)
Take the short blade and the closed foot pocket, because the fins are only 0.55 m long and go on bare feet.

### fins_back

![user_fins-back_01](AR1-A1/board/accepted/user_fins-back_01.png)
fin attachment on back, mask attachment with belt, thigh pouch.

### neoprene

![neoprene_01](AR1-A1/board/accepted/neoprene_01.jpg)
Take the matte blue-green surface with the dark seam, because the suit has thick panels and no shine. Adjust the colours to our agreed-upon colours.

![neoprene_02](AR1-A1/board/accepted/neoprene_02.jpg)
Take the raised edges next to the seam, because they show the thickness of the panels; paint no grain.

![neoprene_03](AR1-A1/board/accepted/neoprene_03.jpg)
Take the visible thick edge of the cut sheet, because the panels must look thick at the neck, the wrists, and the ankles; use deep teal.

![neoprene_04](AR1-A1/board/accepted/neoprene_04.jpg)
Take the wide, soft folds with no shine, because thick neoprene bends in few large folds; use a darker teal.

### painted

![user_painted_01](AR1-A1/board/accepted/user_painted_01.png)
folds and shadows on the cape.

![user_painted_02](AR1-A1/board/accepted/user_painted_02.png)
light and shadows on the body.

### use

![use_05](AR1-A1/board/accepted/use_05.jpg)
Take the bare feet and the fins in one hand, because pose_fins shows how a diver holds the pair by the foot pockets.

### never

![never_02](AR1-A1/board/accepted/never_02.jpg)
Do not take the thin, straight spikes, because the hair has broad and curved clumps.
