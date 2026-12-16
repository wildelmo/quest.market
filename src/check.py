"""Read-back tests for the saved Blender file. Run with --python-exit-code 1."""

import bpy
import numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree

s = bpy.context.scene
frames = range(1, 961)
im = [i for i in bpy.data.images if i.source == "FILE"]
print("Scene", s.name, "objects", len(s.objects), "meshes", len(bpy.data.meshes), "images", len(im))
print("Missing images", [i.name for i in im if not i.packed_file])
assert im and all(i.packed_file for i in im)
assert not bpy.data.libraries
assert s.camera.name.startswith("00")
actors = [o for o in s.objects if o.type == "ARMATURE"]
routes = [o for o in s.objects if o.name.startswith("Route ")]
assert len(actors) == 104 and len(routes) == 22
assert all(o.animation_data and o.animation_data.action for o in actors)


def path(o):
    fs = o.animation_data.action.fcurves
    loc = [fs.find("location", index=i) for i in range(3)]
    return np.array([[a.evaluate(t) for a in loc] for t in frames])


tours = [s.camera] + [
    next(o for o in s.objects if o.type == "CAMERA" and o.name.startswith(prefix))
    for prefix in ("08 ", "16 ")
]
walks = [path(o) for o in tours]
characters = np.stack([path(a.parent) if a.parent else np.tile(a.location, (960, 1)) for a in actors])
gap = np.linalg.norm(characters[:, :, None, :2] - characters.transpose(1, 0, 2)[None, :, :, :2], axis=3)
for i, a in enumerate(actors):
    for j in range(i):
        if gap[i, :, j].min() < 0.49:
            print("Contact", a.name, actors[j].name, gap[i, :, j].min())

print(
    "Scene geometry",
    sum(len(o.data.polygons) for o in s.objects if o.type == "MESH"),
    "visible faces incl. linked displays",
)


def check_tour(camera, walk):
    print("Guided length", camera.name, np.linalg.norm(np.diff(walk, axis=0), axis=1).sum())
    dist = np.linalg.norm(characters[:, :, :2] - walk[:, :2], axis=2)
    print("Closest character origin in plan", dist.min())
    assert dist.min() > 0.38
    # Cull distant structures before building the static surface tree.
    verts = []
    polys = []
    for o in s.objects:
        if o.type != "MESH" or o.parent or o.users_collection[0].name.startswith(("07", "08", "09")):
            continue
        corners = np.array([o.matrix_world @ Vector(c) for c in o.bound_box])
        if any(
            corners[:, i].max() < walk[:, i].min() - 1.5 or corners[:, i].min() > walk[:, i].max() + 1.5
            for i in range(3)
        ):
            continue
        offset = len(verts)
        verts.extend([o.matrix_world @ v.co for v in o.data.vertices])
        polys.extend([[v + offset for v in p.vertices] for p in o.data.polygons])
    bvh = BVHTree.FromPolygons(verts, polys)
    clearance = np.array([bvh.find_nearest(p)[3] for p in walk])
    print("Camera to static mesh minimum", clearance.min(), "at frame", clearance.argmin() + 1)
    assert clearance.min() > 0.28


for camera, walk in zip(tours, walks):
    check_tour(camera, walk)
deps = bpy.context.evaluated_depsgraph_get()
for f in [1, 12, 181, 460, 640, 960]:
    s.frame_set(f)
    for camera, walk in zip(tours, walks):
        assert (camera.matrix_world.translation - Vector(walk[f - 1])).length < 0.001
    mesh = next(o for o in s.objects if o.name.startswith("Walker 01") and o.type == "MESH")
    obj = mesh.evaluated_get(deps)
    print("Frame", f, "floor of walker 01", min((obj.matrix_world @ v.co).z for v in obj.data.vertices))
print("OK")
