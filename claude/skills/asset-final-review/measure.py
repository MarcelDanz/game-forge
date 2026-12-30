"""Print the numbers of one asset file (.blend or .glb). Changes no file.

blender -b --factory-startup --python-exit-code 1 --python measure.py -- <file>
"""
import os
import sys

import bpy

path = os.path.abspath(sys.argv[sys.argv.index("--") + 1])
if path.endswith(".blend"):
    bpy.ops.wm.open_mainfile(filepath=path)
else:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.gltf(filepath=path)

meshes = [o for o in bpy.context.scene.objects if o.type == "MESH" and not o.hide_render]
# The importer adds a helper object for bone shapes. It is not a part of the asset.
meshes = [o for o in meshes if not any(c.name.startswith("glTF_not_exported") for c in o.users_collection)]
for o in meshes:
    o.data.calc_loop_triangles()
heights = [(o.matrix_world @ v.co).z for o in meshes for v in o.data.vertices]

print("meshes", len(meshes))
print("triangles", sum(len(o.data.loop_triangles) for o in meshes))
print("materials", len({s.material.name for o in meshes for s in o.material_slots if s.material}))
print("height_m", round(max(heights) - min(heights), 3))
