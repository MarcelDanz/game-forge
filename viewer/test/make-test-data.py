"""Writes a simple test set in the export format to viewer/test/data/.

Run from the repository root:
  /Applications/Blender.app/Contents/MacOS/Blender -b --factory-startup --python viewer/test/make-test-data.py
"""
import json
import math
from pathlib import Path

import bpy
from mathutils import Vector

DATA = Path(__file__).resolve().parent / "data"
LOOPS = ["idle-loop", "walk-loop", "run-loop", "swim-loop", "float-loop", "crouch-loop"]
CLIPS = LOOPS + ["jump", "check_device", "put_on_mask", "pose_boast", "pose_fins", "pose_crouch"]
SKIN, TEAL, DARK, YELLOW = "C68A5E", "1F4E5A", "22303A", "F2B632"

# name: (parent, head, tail, box size, color). The left side of the character is +X.
BONES = {
    "Root": (None, (0, 0, 0), (0, 0, 0.1), None, None),
    "Hips": ("Root", (0, 0, 0.8), (0, 0, 0.95), (0.28, 0.16, 0.15), DARK),
    "Spine": ("Hips", (0, 0, 0.95), (0, 0, 1.25), (0.32, 0.18, 0.3), TEAL),
    "Head": ("Spine", (0, 0, 1.27), (0, 0, 1.55), (0.24, 0.24, 0.27), SKIN),
}
for side, x in (("Left", 1), ("Right", -1)):
    BONES[side + "Arm"] = ("Spine", (0.2 * x, 0, 1.22), (0.32 * x, 0, 0.95), (0.09, 0.09, 0.28), TEAL)
    BONES[side + "Hand"] = (side + "Arm", (0.32 * x, 0, 0.95), (0.35 * x, 0, 0.85), (0.08, 0.05, 0.1), SKIN)
    BONES[side + "Leg"] = ("Hips", (0.1 * x, 0, 0.8), (0.1 * x, 0, 0.08), (0.12, 0.12, 0.72), TEAL)
    BONES[side + "Foot"] = (side + "Leg", (0.1 * x, 0, 0.06), (0.1 * x, -0.15, 0.03), (0.11, 0.22, 0.07), SKIN)
# Gear copies: the scale of the bone shows or hides them.
BONES.update({
    "gear_mask_hip": ("Hips", (0.17, 0, 0.82), (0.17, 0, 0.9), (0.05, 0.16, 0.1), YELLOW),
    "gear_mask_face": ("Head", (0, -0.14, 1.44), (0, -0.14, 1.5), (0.2, 0.05, 0.09), YELLOW),
    "gear_device": ("RightLeg", (-0.18, 0, 0.6), (-0.18, 0, 0.7), (0.04, 0.09, 0.14), YELLOW),
    "gear_fin_left": ("LeftFoot", (0.1, -0.25, 0.03), (0.1, -0.35, 0.03), (0.14, 0.3, 0.03), YELLOW),
    "gear_fin_right": ("RightFoot", (-0.1, -0.25, 0.03), (-0.1, -0.35, 0.03), (0.14, 0.3, 0.03), YELLOW),
    "gear_fins_back": ("Spine", (0, 0.13, 0.95), (0, 0.13, 1.1), (0.26, 0.04, 0.55), YELLOW),
})


def material(color):
    found = bpy.data.materials.get(color)
    if found:
        return found
    new = bpy.data.materials.new(color)
    new.use_nodes = True
    srgb = [int(color[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in srgb]
    shader = new.node_tree.nodes["Principled BSDF"]
    shader.inputs["Base Color"].default_value = (*linear, 1)
    shader.inputs["Roughness"].default_value = 0.8
    return new


def box(name, center, size, color):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    cube = bpy.context.object
    cube.name = name
    cube.scale = size
    bpy.ops.object.transform_apply(location=True, rotation=False, scale=True)
    cube.data.materials.append(material(color))
    return cube


def export(name):
    bpy.ops.export_scene.gltf(
        filepath=str(DATA / run / (name + ".glb")), export_format="GLB",
        export_animation_mode="NLA_TRACKS", export_morph_normal=False)


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def make_character():
    reset()
    rig = bpy.data.objects.new("Armature", bpy.data.armatures.new("Armature"))
    bpy.context.collection.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for name, (parent, head, tail, _, _) in BONES.items():
        bone = rig.data.edit_bones.new(name)
        bone.head, bone.tail = head, tail
        if parent:
            bone.parent = rig.data.edit_bones[parent]
    bpy.ops.object.mode_set(mode="OBJECT")

    parts = []
    for name, (_, head, tail, size, color) in BONES.items():
        if not size:
            continue
        center = Vector(head) if name.startswith("gear_") else (Vector(head) + Vector(tail)) / 2
        part = box(name, center, size, color)
        part.vertex_groups.new(name=name).add(range(len(part.data.vertices)), 1, "REPLACE")
        parts.append(part)
    # A mouth, so that the front side and the morph target are visible.
    mouth = box("mouth", (0, -0.125, 1.36), (0.08, 0.01, 0.012), DARK)
    mouth.vertex_groups.new(name="Head").add(range(8), 1, "REPLACE")
    parts.append(mouth)

    bpy.ops.object.select_all(action="DESELECT")
    for part in parts:
        part.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]
    bpy.ops.object.join()
    body = bpy.context.object
    body.name = "Body"
    body.parent = rig
    body.modifiers.new("Armature", "ARMATURE").object = rig

    body.shape_key_add(name="Basis")
    grin = body.shape_key_add(name="grin_right", from_mix=False)
    group = body.vertex_groups["Head"].index
    for vertex in body.data.vertices:
        in_group = any(g.group == group for g in vertex.groups)
        if in_group and vertex.co.y < -0.119 and abs(vertex.co.z - 1.36) < 0.01:
            grin.data[vertex.index].co.z += (vertex.co.z - 1.36) * 6  # Opens the mouth.

    keys = body.data.shape_keys
    for clip in CLIPS:
        animate(rig, keys, clip)
    export("character")


def push_to_track(owner, clip):
    action = owner.animation_data.action
    action.name = f"{owner.name}_{clip}"
    track = owner.animation_data.nla_tracks.new()
    track.name = clip  # Tracks with one name become one glTF animation.
    track.strips.new(clip, 0, action)
    track.mute = True
    owner.animation_data.action = None


def shown_gear(clip):
    swim = clip in ("swim-loop", "float-loop")
    return {
        "gear_mask_hip": not swim and clip != "put_on_mask",
        "gear_mask_face": swim,
        "gear_device": clip != "check_device",
        "gear_fin_left": swim,
        "gear_fin_right": swim,
        "gear_fins_back": not swim and clip != "pose_fins",
    }


def angles(clip, wave):
    """Bone angles in degrees about the X axis of the world. wave goes from -1 to 1."""
    swing = {"walk-loop": 25, "run-loop": 50, "swim-loop": 20, "float-loop": 10}.get(clip, 0)
    result = {"LeftLeg": swing * wave, "RightLeg": -swing * wave,
              "LeftArm": -swing * wave, "RightArm": swing * wave,
              "Spine": 2 * wave, "Head": 0}
    if clip in ("crouch-loop", "pose_crouch", "jump"):
        bend = 40 if clip != "jump" else 30 * (1 - wave)
        result.update(Spine=bend, LeftLeg=-bend, RightLeg=-bend)
    if clip in ("check_device", "put_on_mask"):
        arm = "RightArm" if clip == "check_device" else "LeftArm"
        result[arm] = -70 - 15 * wave
    if clip == "pose_fins":
        result["RightArm"] = -120
    if clip == "pose_boast":
        result["LeftArm"] = -90
    return result


def animate(rig, keys, clip):
    pose = clip.startswith("pose_")
    frames = [1] if pose else [1, 7, 13, 19, 25]
    rig.animation_data_create()
    keys.animation_data_create()
    for i, frame in enumerate(frames):
        wave = 0 if pose else (0, 1, 0, -1, 0)[i]
        turn = angles(clip, wave)
        for bone in rig.pose.bones:
            bone.rotation_mode = "QUATERNION"
            axis = bone.bone.matrix_local.to_3x3().inverted() @ Vector((1, 0, 0))
            bone.rotation_quaternion = (math.cos(math.radians(turn.get(bone.name, 0)) / 2),
                                        *(axis * math.sin(math.radians(turn.get(bone.name, 0)) / 2)))
            bone.keyframe_insert("rotation_quaternion", frame=frame)
            scale = 1 if shown_gear(clip).get(bone.name, True) else 0
            bone.scale = (scale, scale, scale)
            bone.keyframe_insert("scale", frame=frame)
        grin = keys.key_blocks["grin_right"]
        grin.value = 1 if clip == "pose_boast" else (abs(wave) if clip == "idle-loop" else 0)
        grin.keyframe_insert("value", frame=frame)
    push_to_track(rig, clip)
    push_to_track(keys, clip)


def make_prop(name, parts):
    reset()
    for i, (center, size, color) in enumerate(parts):
        box(f"{name}_{i}", center, size, color)
    export(name)


# Two runs, so that the two sides can differ. B-test2 has no jump clip and an offset.
for run in ("B-test1", "B-test2"):
    (DATA / run).mkdir(parents=True, exist_ok=True)
    if run == "B-test2":
        CLIPS.remove("jump")
        BONES["Spine"] = (*BONES["Spine"][:4], DARK)
    make_character()
    make_prop("prop_mask", [((0, 0, 0), (0.2, 0.05, 0.09), YELLOW)])
    make_prop("prop_device", [((0, 0, 0), (0.09, 0.04, 0.14), YELLOW)])
    make_prop("prop_fins", [((-0.08, 0, 0.2), (0.12, 0.03, 0.55), YELLOW),
                            ((0.08, 0, 0.2), (0.12, 0.03, 0.55), YELLOW)])

(DATA / "index.json").write_text(json.dumps({"runs": ["B-test1", "B-test2"]}))
(DATA / "B-test1" / "run.json").write_text(json.dumps({
    "suite_commit": "abc1234", "inputs": ["phase-1", "phase-2"], "template": "none",
    "models": ["model-a"], "effort": {"session": "medium", "blender-artist": "medium"},
    "time": "1 h 20 min", "tokens": 123456, "tool_versions": {"blender": bpy.app.version_string},
    "fix_loops": 2, "attempts": 1, "manual_help": "none"}, indent=2))
(DATA / "B-test1" / "scores.json").write_text(json.dumps({"silhouette": 0.82, "face": 7}))
(DATA / "B-test2" / "run.json").write_text(json.dumps({"suite_commit": "def5678"}))
(DATA / "B-test2" / "props.json").write_text(json.dumps({"prop_mask": [0.0, 0.08, 0.02]}))
