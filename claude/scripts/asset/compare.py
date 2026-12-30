"""Lay a reference image over a render and measure how well the outlines match.

asset.sh compare <render.png> <reference.png> <overlay.png>
Each image shows one view on a plain background. The script scales both outlines to the same
height and puts their bottom centers together, because an image service does not keep the scale.
silhouette_overlap is the shared area divided by the joined area: 1.0 is the same outline.
In the overlay, red is only in the render and blue is only in the reference.
"""
import os
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
import assetlib

HEIGHT, WIDTH, CANVAS = 1000, 1600, 1100  # size of the outline and of the canvas
BACKGROUND_DISTANCE = 0.08  # color distance that separates the asset from the background


def outline(path):
    """Return the image and its mask, cropped to the asset and scaled to HEIGHT."""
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
    rgb, mask = rgb[ys.min():ys.max() + 1, xs.min():xs.max() + 1], mask[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    factor = HEIGHT / mask.shape[0]
    new_w = min(int(round(mask.shape[1] * factor)), WIDTH)
    yi = np.minimum((np.arange(HEIGHT) / factor).astype(int), mask.shape[0] - 1)
    xi = np.minimum((np.arange(new_w) / factor).astype(int), mask.shape[1] - 1)
    full_rgb = np.ones((CANVAS, WIDTH, 3), np.float32)
    full_mask = np.zeros((CANVAS, WIDTH), bool)
    left, bottom = (WIDTH - new_w) // 2, (CANVAS - HEIGHT) // 2
    full_rgb[bottom:bottom + HEIGHT, left:left + new_w] = rgb[yi][:, xi]
    full_mask[bottom:bottom + HEIGHT, left:left + new_w] = mask[yi][:, xi]
    return full_rgb, full_mask, new_w


render, reference, out = assetlib.args()
a_rgb, a, a_width = outline(render)
b_rgb, b, b_width = outline(reference)

mix = (a_rgb + b_rgb) / 2
mix[a & ~b] = (0.9, 0.2, 0.2)
mix[b & ~a] = (0.2, 0.3, 0.9)
result = bpy.data.images.new("overlay", WIDTH, CANVAS, alpha=True)
result.pixels.foreach_set(np.dstack((mix, np.ones((CANVAS, WIDTH)))).astype(np.float32).ravel())
result.filepath_raw = os.path.abspath(out)
result.file_format = "PNG"
result.save()

print("silhouette_overlap", round(float((a & b).sum() / (a | b).sum()), 3))
print("width_reference_to_render", round(b_width / a_width, 3))
print("overlay", os.path.abspath(out))
