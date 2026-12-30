"""Put views of an asset side by side, at one height and on one baseline.

asset.sh sheet <out.png> <view.png>... [--gray]
Each image shows one view on a plain background. Each view is completely inside a square cell. The parts of a correct design are at the same
height in all views. --gray removes the colors, to check that the focus is still clear.
"""
import os
import sys

import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
import assetlib

names = [a for a in assetlib.args() if a != "--gray"]
if len(names) < 2:
    sys.exit("Give the output file and one view or more.")
out, views = names[0], names[1:]
sheet = np.concatenate([rgb for rgb, _, _ in assetlib.outlines(views)], axis=1)
if "--gray" in assetlib.args():
    sheet = np.repeat((sheet @ np.array([0.2126, 0.7152, 0.0722], np.float32))[..., None], 3, axis=2)
h, w = sheet.shape[:2]
result = bpy.data.images.new("sheet", w, h, alpha=True)
result.pixels.foreach_set(np.dstack((sheet, np.ones((h, w)))).astype(np.float32).ravel())
result.filepath_raw = os.path.abspath(out)
result.file_format = "PNG"
result.save()
print("sheet", os.path.abspath(out))
