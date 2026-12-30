# 3D model conventions

These rules apply to each model that goes into the game. The art documents in `lore/art/` give the style, the polygon budgets, and the texture sizes.

## Transforms

### 1. Use real size

1 Blender unit is 1 meter. A person is about 1.8 units high.

### 2. Apply rotation and scale

```python
bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
```

### 3. Put the origin where the game needs it

| Model | Origin |
|---|---|
| Character, prop on the ground | Between the feet, or at the center of the base |
| Weapon, item in a hand | At the grip |
| Door | At the hinge |

### 4. Face the front to -Y in Blender

In Godot the model then faces +Z (`Vector3.MODEL_FRONT`).

## Mesh

### 5. Keep the mesh clean

No duplicate vertices, no inside faces, no loose geometry. The normals point out.

```python
import bmesh

mesh = bpy.data.objects["Sword"].data
bm = bmesh.new()
bm.from_mesh(mesh)
bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
bm.to_mesh(mesh)
bm.free()
```

### 6. Stay in the polygon budget

Use the fewest polygons that keep the silhouette.

## UV and materials

### 7. Unwrap each textured mesh

UV islands do not overlap, except for mirrored parts that share a texture on purpose. Texture sizes are powers of two (256, 512, 1024).

### 8. Use few materials

Use the `Principled BSDF` shader only. The glTF export does not keep other node setups. Prefer one palette texture for many props.

## Rig and animation

### 9. Name bones and clips

```text
Bones: hips, spine, upper_arm.L, upper_arm.R
Clips: idle-loop, run-loop, dash, attack_light
```

Godot makes a clip with the suffix `-loop` repeat.

## Godot import

Each clip that is baked into a model starts and ends in the same place. The model can move inside the clip, when it is back at the end.

- Right: a dodge steps one meter to the side and returns in the same clip.
- Wrong: a walk ends one meter in front of its start. The game moves the character, not the clip.

### 10. Mark collision meshes with a name suffix

| Object name | Result in Godot |
|---|---|
| `Crate-col` | Mesh with a static collision body |
| `Crate-colonly` | Static collision body only, no mesh |
| `Crate-convcolonly` | Convex collision body only, no mesh |

Use simple shapes for collision.
