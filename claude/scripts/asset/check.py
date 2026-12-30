"""Check the mesh, the UVs, and the budgets of an asset.

asset.sh check <file> [--sheet <asset sheet>] [--hide <name,name>]
With --sheet, the budgets and the height come from the asset sheet, and each gets PASS or FAIL.
The other lines are numbers for the reviewer to judge.
"""
import argparse
import math
import os
import re
import sys

import bmesh
import bpy
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(__file__))
import assetlib

HEIGHT_TOLERANCE = 0.05  # part of the sheet height

parser = argparse.ArgumentParser()
parser.add_argument("file")
parser.add_argument("--sheet")
parser.add_argument("--hide")
opt = parser.parse_args(assetlib.args())
sheet = open(opt.sheet).read() if opt.sheet else ""


def sheet_number(key):
    found = re.search(rf"^\s*{key}:\s*([\d.]+)", sheet, re.M)
    return float(found.group(1)) if found else None


def line(name, value, limit=None, passed=None):
    if limit is None:
        print(f"{name}: {value}")
    else:
        print(f"{name}: {value} (limit {limit}) {'PASS' if passed else 'FAIL'}")


assetlib.load(opt.file)
meshes = assetlib.meshes(opt.hide)

triangles, materials, heights, no_uv, outside, scaled, densities = 0, set(), [], [], [], [], []
loose = doubles = open_edges = flat_faces = 0
uv_grids = {}  # material name -> number of triangles on each UV pixel
GRID = 512

for o in meshes:
    mesh = o.data
    mesh.calc_loop_triangles()
    triangles += len(mesh.loop_triangles)
    materials |= {s.material.name for s in o.material_slots if s.material}
    heights += [(o.matrix_world @ v.co).z for v in mesh.vertices]
    if any(abs(s - 1) > 1e-4 for s in o.matrix_world.to_scale()):
        scaled.append(o.name)

    bm = bmesh.new()
    bm.from_mesh(mesh)
    before = len(bm.verts)
    # A glb splits vertices at seams. Merge them before the checks of the shape.
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=0.0001)
    if opt.file.endswith(".blend"):
        doubles += before - len(bm.verts)
    loose += sum(1 for v in bm.verts if not v.link_faces)
    open_edges += sum(1 for e in bm.edges if not e.is_manifold)
    flat_faces += sum(1 for f in bm.faces if f.calc_area() < 1e-10)
    bm.free()

    uv = mesh.uv_layers.active
    if not uv:
        no_uv.append(o.name)
        continue
    surface = uv_surface = 0.0
    texture = 0
    for t in mesh.loop_triangles:
        a, b, c = (np.array(uv.data[i].uv) for i in t.loops)
        va, vb, vc = (o.matrix_world @ mesh.vertices[i].co for i in t.vertices)
        surface += (vb - va).cross(vc - va).length / 2
        e1, e2 = b - a, c - a
        area = e1[0] * e2[1] - e1[1] * e2[0]
        uv_surface += abs(area) / 2
        corners = np.array((a, b, c))
        if corners.min() < -0.001 or corners.max() > 1.001:
            outside.append(o.name)
        if abs(area) < 1e-12:
            continue
        slot = o.material_slots[t.material_index].material if o.material_slots else None
        grid = uv_grids.setdefault(slot.name if slot else "", np.zeros((GRID, GRID), np.uint16))
        low = np.clip((corners.min(0) * GRID).astype(int), 0, GRID - 1)
        high = np.clip((corners.max(0) * GRID).astype(int) + 1, 1, GRID)
        xs, ys = np.meshgrid((np.arange(low[0], high[0]) + 0.5) / GRID, (np.arange(low[1], high[1]) + 0.5) / GRID)
        x, y = xs - a[0], ys - a[1]
        s = (x * e2[1] - y * e2[0]) / area
        r = (y * e1[0] - x * e1[1]) / area
        grid[low[1]:high[1], low[0]:high[0]] += ((s > 1e-6) & (r > 1e-6) & (s + r < 1 - 1e-6)).astype(np.uint16)
    for s in o.material_slots:
        if s.material and s.material.use_nodes:
            sizes = [n.image.size[0] for n in s.material.node_tree.nodes if n.type == "TEX_IMAGE" and n.image]
            texture = max([texture, *sizes])
    if texture and surface:
        densities.append((math.sqrt(uv_surface / surface) * texture, o.name))

height = max(heights) - min(heights)
used = sum(int((g > 0).sum()) for g in uv_grids.values())
overlap = sum(int((g > 1).sum()) for g in uv_grids.values())
textures = sorted({(i.name, tuple(i.size)) for i in bpy.data.images if i.size[0] and i.type == "IMAGE"})

limit = sheet_number("triangles")
line("triangles", triangles, limit and int(limit), limit is not None and triangles <= limit)
limit = sheet_number("materials")
line("materials", len(materials), limit and int(limit), limit is not None and len(materials) <= limit)
limit = sheet_number("height_m")
line("height_m", round(height, 3), limit, limit is not None and abs(height - limit) <= limit * HEIGHT_TOLERANCE)
line("meshes", len(meshes))
line("open_or_non_manifold_edges", open_edges)
line("loose_vertices", loose)
line("duplicate_vertices", doubles if opt.file.endswith(".blend") else "not checked on a glb")
line("zero_area_faces", flat_faces)
line("unapplied_scale", scaled or "none")
line("meshes_without_uv", no_uv or "none")
line("uv_outside_0_1", sorted(set(outside)) or "none")
line("uv_overlap_percent", round(100 * overlap / used, 1) if used else "no uv")
for name, size in textures:
    power = all(v & (v - 1) == 0 for v in size)
    line("texture", f"{name} {size[0]}x{size[1]}{'' if power else ' NOT A POWER OF TWO'}")
if densities:
    line("texel_density_px_per_m", f"min {min(densities)[0]:.0f} ({min(densities)[1]}), max {max(densities)[0]:.0f} ({max(densities)[1]})")
