# Blender conventions

These rules tell how to work in Blender. `3d-model-conventions.md` specifies 3D model conventions.

## Headless Blender

Use Blender headless, from the command line, if the work is possible that way. No window opens, and the user does not need to start Blender.

```bash
"${BLENDER_PATH:-/Applications/Blender.app/Contents/MacOS/Blender}" -b --factory-startup --python-exit-code 1 --python <script.py>
```

Keep the scripts of an asset in `blender/<name>/`. A script opens the `.blend` file and saves it, so that a run can be repeated.

## MCP tools

Use the `Blender` MCP server only for work that needs the open Blender, or when the user works in the same scene. Blender must then run with the MCP add-on. If the server does not answer, stop and report it.

Use a specific tool before you write code:

| Task | Tool (`mcp__Blender__` and the name) |
|---|---|
| See the objects of the scene | `get_objects_summary` |
| See one object | `get_object_detail_summary` |
| Find an operator or a property | `search_api_docs`, `get_python_api_docs` |
| Render a view to a file | `render_viewport_to_path` |
| All other work | `execute_blender_code` |

Return data from the code. Do not print it.

```python
result = {"objects": [o.name for o in bpy.context.scene.objects]}
```

## Work

### 1. Inspect the scene before you change it

Never assume object names, the mode, or the selection.

```python
import bpy

[(o.name, o.type, tuple(o.scale)) for o in bpy.context.scene.objects]
```

### 2. Set the mode, the selection, and the active object

```python
bpy.ops.object.mode_set(mode="OBJECT")
bpy.ops.object.select_all(action="DESELECT")
sword = bpy.data.objects["Sword"]
sword.select_set(True)
bpy.context.view_layer.objects.active = sword
```

### 3. Work non-destructively

Keep modifiers in the `.blend` file. Apply them only at export. Check the number of users before you change shared data.

```python
if sword.data.users > 1:
	sword.data = sword.data.copy()
```

## Files and names

### 4. Keep sources and exports apart

```text
blender/sword.blend          # Source. The folder has an empty .gdignore file.
assets/models/sword.glb      # Export. Godot imports this file.
reports/renders/sword_01.png # Renders for the review.
```

One asset has one `.blend` file.

### 5. Name objects and data

Use `PascalCase` for objects and materials. Give the mesh the name of its object. Do not keep default names.

```text
# Wrong: Cube.001, Material.003
# Right: Sword, SwordMetal
```

## Export and review

### 6. Export to glTF binary

```python
bpy.ops.export_scene.gltf(
	filepath="/absolute/path/to/project/assets/models/sword.glb",
	export_format="GLB",
	export_apply=True,  # Applies the modifiers. Do not use it for a mesh with shape keys.
)
```

### 7. Render images for the review

Render at least a front view, a side view, and a three-quarter view to `reports/renders/`.

### 8. Save before and after a large change

```python
bpy.ops.wm.save_mainfile()
```
