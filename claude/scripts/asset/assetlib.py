"""Shared code of the asset scripts."""
import os
import sys

import bpy
import numpy as np

BOX, CELL = 1000, 1100  # an outline fits into a box, in the middle of a square cell
BACKGROUND_DISTANCE = 0.08  # color distance that separates the asset from the background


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


def cropped(path):
    """Return the image and its mask, cropped to the asset."""
    image = bpy.data.images.load(os.path.abspath(path))
    w, h = image.size
    px = np.empty(w * h * 4, dtype=np.float32)
    image.pixels.foreach_get(px)
    px = px.reshape(h, w, 4)  # row 0 is the bottom of the image
    rgb = px[..., :3] * px[..., 3:] + (1 - px[..., 3:])
    border = np.concatenate((rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]))
    mask = np.linalg.norm(rgb - np.median(border, axis=0), axis=2) > BACKGROUND_DISTANCE
    ys, xs = np.nonzero(mask)
    if not len(ys):
        sys.exit(f"No asset found in {path}. The background must be plain.")
    box = (slice(ys.min(), ys.max() + 1), slice(xs.min(), xs.max() + 1))
    return rgb[box], mask[box]


def outlines(paths):
    """Scale all outlines to one height, so that each one is completely inside its square cell.

    Returns (image, mask, width) for each path.
    """
    crops = [cropped(path) for path in paths]
    height = min(min(BOX, BOX * mask.shape[0] // mask.shape[1]) for _, mask in crops)
    bottom = (CELL - height) // 2
    cells = []
    for rgb, mask in crops:
        factor = height / mask.shape[0]
        width = max(1, min(int(round(mask.shape[1] * factor)), BOX))
        yi = np.minimum((np.arange(height) / factor).astype(int), mask.shape[0] - 1)
        xi = np.minimum((np.arange(width) / factor).astype(int), mask.shape[1] - 1)
        full_rgb = np.ones((CELL, CELL, 3), np.float32)
        full_mask = np.zeros((CELL, CELL), bool)
        left = (CELL - width) // 2
        full_rgb[bottom:bottom + height, left:left + width] = rgb[yi][:, xi]
        full_mask[bottom:bottom + height, left:left + width] = mask[yi][:, xi]
        cells.append((full_rgb, full_mask, width))
    return cells
