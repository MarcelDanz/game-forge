"""Shared code of the asset scripts."""
import os
import sys

import bpy


def args():
    return sys.argv[sys.argv.index("--") + 1:]


def load(path):
    """Open a .blend file, or import a .glb file into an empty scene."""
    path = os.path.abspath(path)
    if path.endswith(".blend"):
        bpy.ops.wm.open_mainfile(filepath=path)
    else:
        bpy.ops.wm.read_factory_settings(use_empty=True)
        bpy.ops.import_scene.gltf(filepath=path)


def meshes(hide=None):
    """The mesh objects of the asset. hide: object names, separated by commas, to leave out."""
    hidden = set(hide.split(",")) if hide else set()
    missing = hidden - set(bpy.context.scene.objects.keys())
    if missing:
        sys.exit(f"No object with this name: {', '.join(sorted(missing))}")
    found = []
    for o in (o for o in bpy.context.scene.objects if o.type == "MESH"):
        # The glTF importer adds a helper object for bone shapes. It is not a part of the asset.
        if o.name in hidden or any(c.name.startswith("glTF_not_exported") for c in o.users_collection):
            o.hide_render = True
        if not o.hide_render:
            found.append(o)
    return found
