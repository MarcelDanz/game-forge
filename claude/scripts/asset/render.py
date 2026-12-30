"""Render fixed views of an asset on a white background. The front of the asset faces -Y.

asset.sh render <file> <out folder> [--views front,back,left,right,quarter] [--prefix B5]
    [--action <name> --frame <n>]   render a clip or a test pose. Without it: the rest pose.
                                    The default frame is the first frame of the action
    [--pose]                        keep the pose that the .blend file has
    [--distance <m>]                perspective camera at this distance, for the game view
    [--hide <name,name>]            leave out objects, such as the gear of another state
    [--soft]                        even light from no side, with shaded corners and edges, so that
                                    the form of a gray blockout reads. Default: the flat colors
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
parser.add_argument("--frame", type=int)
parser.add_argument("--pose", action="store_true")
parser.add_argument("--distance", type=float)
parser.add_argument("--hide")
parser.add_argument("--soft", action="store_true")
opt = parser.parse_args(assetlib.args())

# The glTF importer puts the values of the first clip on the objects. With this property, it also
# keeps the transform of each object without a clip.
bpy.types.Object.gltf2_animation_rest = bpy.props.FloatVectorProperty(size=[4, 4], subtype="MATRIX")
assetlib.load(opt.file)
scene = bpy.context.scene

def find_slot(action, owner, only_one):
    """The slot of the action for an object or a set of shape keys, or None."""
    # The glTF importer makes one NLA strip per clip, and the strip knows its slot.
    for track in owner.animation_data.nla_tracks:
        for strip in track.strips:
            if strip.action == action and strip.action_slot:
                return strip.action_slot
    slots = [s for s in action.slots if s.target_id_type == owner.id_type]
    named = [s for s in slots if s.name_display == owner.name]
    if named:
        return named[0]
    return slots[0] if only_one and len(slots) == 1 else None


action = None
frame = opt.frame
if opt.action:
    action = bpy.data.actions.get(opt.action)
    if not action:
        sys.exit(f"No action with this name: {opt.action}. Actions: {', '.join(bpy.data.actions.keys()) or 'none'}")
    first, last = math.ceil(action.frame_range[0] - 0.001), math.floor(action.frame_range[1] + 0.001)
    frame = first if frame is None else frame
    if not first <= frame <= last:
        sys.exit(f"Frame {frame} is outside {opt.action}. Valid frames: {first} to {last}")

if action or not opt.pose:
    rigs = [o for o in scene.objects if o.type == "ARMATURE"]
    keys = list({k for o in scene.objects if (k := getattr(o.data, "shape_keys", None))})
    # Remove the old clip and its values first, so that nothing stays from it.
    for owner in [*scene.objects, *keys]:
        if owner.animation_data:
            owner.animation_data.action = None
            owner.animation_data.use_nla = False
            if owner.id_type == "OBJECT" and owner.is_property_set("gltf2_animation_rest"):
                owner.matrix_basis = owner.gltf2_animation_rest
    for key in keys:
        for block in key.key_blocks:
            block.value = 0
    for rig in rigs:
        rig.data.pose_position = "POSE" if action else "REST"
        for bone in rig.pose.bones:
            bone.matrix_basis.identity()
    if action:
        # With one armature or one set of shape keys, the only slot of that type is for it.
        alone = [group[0] for group in (rigs, keys) if len(group) == 1]
        for owner in [*scene.objects, *keys]:
            data = owner.animation_data or owner.animation_data_create()
            slot = find_slot(action, owner, owner in alone)
            if slot:
                data.action = action
                data.action_slot = slot
if frame is not None:
    scene.frame_set(frame)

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
if opt.soft:
    # One soft gray that gets darker where a face points away from the camera, and marked edges.
    shading = scene.display.shading
    shading.light = "MATCAP"
    shading.studio_light = "basic_bright.exr"
    shading.color_type = "SINGLE"
    shading.single_color = (0.62, 0.62, 0.62)
    shading.show_cavity = True
    shading.cavity_type = "BOTH"
    shading.cavity_ridge_factor = shading.cavity_valley_factor = 1.0
    shading.curvature_ridge_factor = shading.curvature_valley_factor = 1.0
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
