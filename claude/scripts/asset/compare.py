"""Lay a reference image over a render and measure how well the outlines match.

asset.sh compare <render.png> <reference.png> <overlay.png>
Each image shows one view on a plain background. The script scales both outlines to the same
height, so that both fit completely into a square image, and puts their bottom centers together, because an image service does not keep the scale.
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

from assetlib import CELL

render, reference, out = assetlib.args()
(a_rgb, a, a_width), (b_rgb, b, b_width) = assetlib.outlines([render, reference])

mix = (a_rgb + b_rgb) / 2
mix[a & ~b] = (0.9, 0.2, 0.2)
mix[b & ~a] = (0.2, 0.3, 0.9)
result = bpy.data.images.new("overlay", CELL, CELL, alpha=True)
result.pixels.foreach_set(np.dstack((mix, np.ones((CELL, CELL)))).astype(np.float32).ravel())
result.filepath_raw = os.path.abspath(out)
result.file_format = "PNG"
result.save()

print("silhouette_overlap", round(float((a & b).sum() / (a | b).sum()), 3))
print("width_reference_to_render", round(b_width / a_width, 3))
print("overlay", os.path.abspath(out))
