# GD1: Test character

Status: accepted
Related: [AR1](../art/AR1-test-character.md)

This character is the fixed target for the comparison of asset pipeline versions. No game exists.
Left and right are the sides of the character, not of the viewer.

## Character

- Name: Nerit.
- Who: A cocky boy, 13 years old, who is a free diver.
- What: Nerit dives on one breath, finds things below, and shows off about it.
- Look: Wetsuit without a hood, wild hair, barefoot, and a loose neck scarf.
- Face: The face moves with shape keys.

Asymmetric details:

- Left wrist: shell cords.
- Left hip: the place where the dive mask is stored.
- Right thigh: the pouch. It is a part of the character and holds the handheld device.
- Hair: longer and wilder on the right side.

## Props

- `prop_mask.glb`: Dive mask. Intent: Show rigid gear that moves between the hip, the hand, and the face.
- `prop_device.glb`: Modern, rugged handheld device. Intent: Show a small, rigid object in the fingers.
- `prop_fins.glb`: The two fins in one file. Intent: Show large gear on the back, in a hand, and on the feet.

If a clip or a pose does not name a prop, the mask is on the left hip, the device is in the pouch, and the fins are vertical on the back.

## Animations

All animations stay in the same place. A game moves the character when an action needs it.

- `idle-loop`: Nerit stands with the weight on one leg, breathes, and smirks. Intent: Show the cocky character at rest.
- `walk-loop`: Nerit walks with a relaxed swagger. Intent: Show the bare feet and the weight of the body.
- `run-loop`: Nerit runs fast, and the hair and the scarf trail behind. Intent: Show large movement of the hair and the loose cloth.
- `swim-loop`: Nerit swims forward with the mask on the face and the fins on the feet. The face looks up, so that Nerit looks forward. Intent: Show the free diver in action with the gear on.
- `float-loop`: Nerit floats upright in the water with the mask on the face and the fins on the feet. The arms and the legs move slowly. Intent: Show slow drift of the hair and the scarf.
- `crouch-loop`: Nerit stays low on the two feet, breathes, and looks to the left and to the right. Intent: Show that the bent body stays clean while it moves.
- `jump`: Nerit bends the knees, jumps up, and lands on the bare feet. Intent: Show a fast stretch and a fast bend of the body.
- `check_device`: The right hand takes the device from the pouch. Nerit looks at it, raises an eyebrow, and puts it back. Intent: Show the fingers, the face, and the pouch.
- `put_on_mask`: The left hand takes the mask from the hip. The two hands put it on the face. Intent: Show the hands and rigid gear against the face and the hair.

## Poses

- `pose_boast`: Nerit winks, grins on one side of the mouth, and points a thumb at the chest. Intent: Show a strong expression and a clear hand shape.
- `pose_fins`: The right hand holds the two fins over the right shoulder. The left fist is on the waist, above the mask. Intent: Show the fins in a hand and the shell cords.
- `pose_crouch`: Nerit crouches low, with the left hand on the ground and the eyes forward. Intent: Show the deepest bend of the body and an open hand on the ground.

## Test coverage

| Feature | Shown in |
|---|---|
| Face | `idle-loop`, `swim-loop`, `check_device`, `pose_boast` |
| Hands | `check_device`, `put_on_mask`, `pose_boast` |
| Hair | `run-loop`, `float-loop`, `put_on_mask` |
| Loose cloth (scarf) | `run-loop`, `float-loop` |
| Rigid gear | `run-loop`, `swim-loop`, `float-loop`, `put_on_mask`, `pose_fins` |
| Asymmetric detail (shell cords) | `put_on_mask`, `pose_fins` |
| Mask in a hand | `put_on_mask` |
| Device in a hand | `check_device` |
| Fins in a hand | `pose_fins` |
