"""Render fixed views of an asset on a white background. The front of the asset faces -Y.

asset.sh render <file> <out folder> [--views front,back,left,right,quarter] [--prefix B5]
    [--action <name> --frame <n>]   render a clip or a test pose. Without it: the rest pose
    [--pose]                        keep the pose that the .blend file has
    [--distance <m>]                perspective camera at this distance, for the game view
    [--hide <name,name>]            leave out objects, such as the gear of another state
All orthographic views have the same scale and the same ground line.
"""
import argparse
import math
import os

import bpy
import numpy as np
from mathutils import Vector

import sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
import assetlib

# Angle of the camera around the asset. 0 is in front. The left side of the asset is +X.
VIEWS = {"front": 0, "quarter": 45, "left": 90, "back": 180, "right": 270}
SIZE = 1536

parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("out")
parser.add_argument("--views", default="front,back,left,right,quarter")
parser.add_argument("--prefix", default="")
parser.add_argument("--action")
parser.add_argument("--frame", type=int, default=1)
parser.add_argument("--pose", action="store_true")
parser.add_argument("--distance", type=float)
parser.add_argument("--hide")
opt = parser.parse_args(assetlib.args())

assetlib.load(opt.file)
scene = bpy.context.scene

for rig in (o for o in scene.objects if o.type == "ARMATURE"):
    if opt.action:
        action = bpy.data.actions[opt.action]
        rig.data.pose_position = "POSE"
        data = rig.animation_data or rig.animation_data_create()
        data.action = action
        if getattr(action, "slots", None):
            data.action_slot = action.slots[0]
    elif not opt.pose:
        rig.data.pose_position = "REST"
scene.frame_set(opt.frame)

deps = bpy.context.evaluated_depsgraph_get()
points = []
for o in assetlib.meshes(opt.hide):
    ev = o.evaluated_get(deps)
    mesh = ev.to_mesh()
    points += [ev.matrix_world @ v.co for v in mesh.vertices]
    ev.to_mesh_clear()
low = Vector([min(p[i] for p in points) for i in range(3)])
high = Vector([max(p[i] for p in points) for i in range(3)])
size = high - low
center = (low + high) / 2
# The asset gets 80% of the image height. A wide asset gets a smaller scale, so that no view cuts it.
scale = max(size.z / 0.8, math.hypot(size.x, size.y) / 0.95)

camera = bpy.data.objects.new("review_camera", bpy.data.cameras.new("review_camera"))
scene.collection.objects.link(camera)
scene.camera = camera
if opt.distance:
    camera.data.angle = math.radians(50)
else:
    camera.data.type = "ORTHO"
    camera.data.ortho_scale = scale

scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "FLAT"
scene.display.shading.color_type = "TEXTURE"
scene.display.shading.show_object_outline = True
scene.view_settings.view_transform = "Standard"
scene.render.film_transparent = True
scene.render.resolution_x = scene.render.resolution_y = SIZE
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"

os.makedirs(opt.out, exist_ok=True)
for name in opt.views.split(","):
    angle = math.radians(VIEWS[name])
    direction = Vector((math.sin(angle), -math.cos(angle), 0))
    distance = opt.distance or max(size) * 3 + 1
    target = Vector((center.x, center.y, center.z if opt.distance else low.z + 0.4 * scale))
    camera.location = target + direction * distance
    camera.rotation_euler = (math.radians(90), 0, angle)

    stem = "_".join(p for p in (opt.prefix, name, opt.action) if p)
    path = os.path.abspath(os.path.join(opt.out, stem + ".png"))
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)

    # Put the transparent render on white.
    image = bpy.data.images.load(path)
    px = np.empty(SIZE * SIZE * 4, dtype=np.float32)
    image.pixels.foreach_get(px)
    px = px.reshape(-1, 4)
    px[:, :3] = px[:, :3] * px[:, 3:] + (1 - px[:, 3:])
    px[:, 3] = 1
    image.pixels.foreach_set(px.ravel())
    image.save()
    bpy.data.images.remove(image)
    print("rendered", path)
