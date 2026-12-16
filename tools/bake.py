"""Prepare a compact static mesh with per-vertex indirect occlusion and lamp visibility.
Execute after XR_CACHE=/tmp/pike-bake blender -b -P src/market.py.
"""

import gzip
import json
import os
from pathlib import Path

import numpy as np
from embreex import rtcore_scene
from embreex.mesh_construction import TriangleMesh
from scipy.spatial import cKDTree

cache = Path(os.environ.get("XR_CACHE", "/tmp/pike-bake"))
dst = Path(os.environ.get("XR_ASSETS", "docs/assets"))
dst.mkdir(exist_ok=True, parents=True)
meta = json.loads((cache / "meta.json").read_text())
mesh = np.load(cache / "scene.npz")
p, i, s, n = [mesh[k] for k in "pisn"]
scene = rtcore_scene.EmbreeScene()
geo = TriangleMesh(scene, p)


def length(v):
    return np.sqrt(np.einsum("...i,...i->...", v, v))


def unit(v):
    return v / np.maximum(length(v)[..., None], 1e-7)


def put(name, raw):
    with gzip.GzipFile(str(dst / (name + ".gzbin")), "wb", compresslevel=5, mtime=0) as stream:
        stream.write(raw)


def unique(a):
    structs = a.view(np.dtype((np.void, a.shape[1] * a.itemsize)))
    _, sel, idx = np.unique(structs, return_index=True, return_inverse=True)
    return a[sel], idx.ravel()


def rgb(v):
    return np.round(np.clip(v * 255, 0, 255)).astype("u1")


# Cache the 14 meshes with atlas coordinates for one draw per animated character.
bodies = []
data = bytearray()
for j in range(meta["characters"]):
    a = np.load(cache / (f"body{j}.npy"))
    v, idx = unique(np.ascontiguousarray(a))
    bodies.append([len(v), len(idx)])
    data.extend(v.astype("<f4").tobytes())
    data.extend(idx.astype("<u2").tobytes())
put("crowd", data)
meta["bodies"] = bodies
lights = np.asarray(meta["lights"], dtype="f")
tree = cKDTree(lights[:, :3])
# Surface subdivision for low-frequency contact shadows on large planes.
a, b, c = p.transpose(1, 0, 2)
face = np.cross(b - a, c - a)
size = length(face)
ok = (size > 1e-8) & (p.mean(axis=1)[:, 0] < 63)
p, i, n, s = p[ok], i[ok], n[ok], s[ok]
n[~s] = unit(face[ok][~s])[:, None, :]
n[s] = unit(n[s])
# Group long triangles by longest edge, splitting off position samples for the lighting.
limewash = next(idx for idx, m in enumerate(meta["materials"]) if m[0] == "limewash")
sel = np.where((size[ok] > 0.153) | (i == limewash))[0]
main = np.ones(len(p), dtype=bool)
main[sel] = False
q, j, h = p[sel], i[sel], n[sel]
for iteration in range(15):
    ar = length(np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]))
    split = ar > np.where((q[:, :, 2].mean(1) < 5) & (q[:, :, 1].mean(1) > -36), 0.42, 3.4)
    # Long thin pieces of the curved wall need more than two lighting samples
    # between floor and ceiling. Subdivide by span as well as face area.
    split |= (j == limewash) & (np.ptp(q[:, :, 2], axis=1) > 0.47)
    if not split.any():
        break
    pos = q[split]
    seq = np.argmax(length(pos - np.roll(pos, -1, axis=1)), axis=1)
    u, v, w = pos[np.arange(len(seq))[:, None], (seq[:, None] + np.arange(3)) % 3].transpose(1, 0, 2)
    mid = (u + v) * 0.5
    q = np.concatenate((q[~split], np.stack((u, mid, w), 1), np.stack((mid, v, w), 1)))
    j = np.concatenate((j[~split], j[split], j[split]))
    h = np.concatenate((h[~split], h[split], h[split]))
p = np.concatenate((p[main], q))
n = np.concatenate((n[main], h))
i = np.concatenate((i[main], j))
print("Triangulated", len(p), flush=True)
# Render through the first hit from a small offset, including nearby light occlusion.
rng = np.random.default_rng(427)


def trace(origin, direction):
    return scene.run(
        np.ascontiguousarray(origin, dtype="f"),
        np.ascontiguousarray(direction, dtype="f"),
        query="DISTANCE",
    )


def bake(x, normal):
    org = x + normal * 0.008
    ao = np.zeros(len(org), "f")
    sky = np.zeros_like(ao)
    rays = int(os.getenv("RAYS", "14"))
    # Low-discrepancy cosine-weighted probes rotated about each normal.
    ref = np.zeros_like(org)
    ref[:, 2] = 1
    ref[np.abs(normal[:, 2]) > 0.9] = [1, 0, 0]
    tangent = unit(np.cross(normal, ref))
    bitangent = np.cross(normal, tangent)
    phase = rng.uniform(0, 6.28, size=(len(org), 1)).astype("f")
    for k in range(rays):
        radius = np.sqrt((k + 0.5) / rays).astype("f")
        phi = phase + k * 2.39996323
        d = (tangent * np.cos(phi) + bitangent * np.sin(phi)) * radius + normal * np.sqrt(
            1 - radius * radius
        )
        hit = trace(org, d)
        ao += np.minimum(hit / 0.822, 1.0)
        sky += np.minimum(hit / 8, 1.0) * np.clip(0.35 + 0.79 * d[:, 2], 0, 1)
    ao = (ao / rays)[:, None]
    sky = (sky / rays)[:, None]
    value = (0.20 + 0.12 * normal[:, 2:]) * (0.39 + 0.61 * ao) * np.array(
        [1, 0.86, 0.749], dtype="f"
    ) + sky * np.array([0.634, 0.805, 1.045], "f")
    for target, energy in [([0.78, 0.49, 0.55], 0.76), ([0.65, -0.45, 0.74], 0.252)]:
        sun = unit(np.array(target, "f"))
        value += (
            (trace(org, np.broadcast_to(sun, org.shape)) > 30) * np.maximum(normal @ sun, 0) * energy
        )[:, None] * np.array([1, 0.869, 0.726], "f")
    _, indices = tree.query(x, k=6)
    for ids in indices.T:
        source = lights[ids]
        ray = source[:, :3] - org
        dist = length(ray)
        d = unit(ray)
        dot = np.clip(np.sum(d * normal, axis=1), 0, 1)
        fac = source[:, 6] / (39 * (dist * dist + 0.18 + 0.068 * source[:, 7] ** 2))
        visible = trace(org, d) > dist - 0.22
        value += (np.minimum(fac, 2.72) * (dot * 0.9 + 0.18) * (0.23 + 0.77 * visible))[
            :, None
        ] * source[:, 3:6]
    return rgb(np.sqrt(np.minimum(value * (0.48 + 0.52 * ao), 3.98) * 0.25))


# Cluster by area of the market. Each draw has an ordered prefix for each detail level.
centers = p.mean(1)
# Remove fine surfaces that are completely enclosed in stock or behind walls.
eyes = np.load(cache / "eyes.npy").astype("f")
eye_tree = cKDTree(eyes)
# Preserve whole channel letters and the clock as a unit. Per-triangle LOD
# otherwise drops a curved bowl before the longer straight stems beside it.
sign_ids = [k for k, mat in enumerate(meta["materials"]) if mat[0].startswith("Clock sign ")]
sign = np.isin(i, sign_ids)
vis = np.zeros(len(p), bool)
for start in range(0, len(p), 32000):
    sl = slice(start, start + 32000)
    loc = centers[sl]
    vs = p[sl]
    span = np.ptp(vs, axis=1).max(1)
    hit = sign[sl] | (span > 0.315) | np.isin(i[sl], [35, 36, 37, 38, 39, 40, 41, 42])
    _, near = eye_tree.query(loc, k=[1, 3, 8, 14, 22, 36, 62, 91, 120, 180, 250, 320])
    for j, ids in enumerate(near.T):
        todo = ~hit
        if not todo.any():
            break
        vv = loc[todo] * 0.54 + vs[todo, j % 3] * 0.46
        src = eyes[ids[todo]].copy()
        src[:, 2] += rng.uniform(-0.63, 0.49, len(src))
        delta = vv - src
        hit[todo] = trace(src, unit(delta)) > length(delta) - 0.014
    vis[sl] = hit
p, i, n, centers = p[vis], i[vis], n[vis], centers[vis]
print("Visible candidates", len(p), flush=True)
cells = np.floor((centers[:, :2] + np.array([0.0, 1])) / [5, 5]).astype(int)
codes = cells[:, 0] * 1000 + cells[:, 1] + (np.ptp(p, axis=1).max(1) > 5) * 1000000
# Combine sparse groups to reduce stereo draw calls without merging dense stands.
_, ids, num = np.unique(codes, return_inverse=True, return_counts=True)
sparse = num[ids] < 1200
blocks = np.floor(centers[sparse, :2] / 15).astype(int)
codes[sparse] = blocks[:, 0] * 1000 + blocks[:, 1] + 2000000
# The upper stories behind the sign cross several 5 m cells. If one cell
# drops out on First Avenue, sky shows through the windows and cornice.
# Draw the broad architectural surfaces together, leaving the stalls local.
x, y, z = centers.T
span = np.ptp(p, axis=1).max(1)
elevation = (x > -11) & (x < 7.1) & (y > -22) & (y < 26)
wall_ids = [
    k
    for k, mat in enumerate(meta["materials"])
    if mat[0] in {"masonry", "plaster", "windows", "sky glass", "fir", "rafters", "sage"}
]
architecture = ((z > 4.52) & (span > 0.47)) | ((z > 0) & (span > 0.6) & np.isin(i, wall_ids))
codes[elevation & architecture] = 2500000
# A separate draw lets the landmark stay in range across First Avenue without
# bringing all the nearby counters and merchandise into the stereo frustum.
sign_code = 3000000
codes[sign[vis]] = sign_code
order = np.argsort(codes)
groups = np.split(order, np.flatnonzero(np.diff(codes[order])) + 1)
table = []
content = bytearray()
for r, faces in enumerate(groups):
    loc = p[faces]
    extent = np.ptp(loc, axis=1).max(axis=1)
    area = length(np.cross(loc[:, 1] - loc[:, 0], loc[:, 2] - loc[:, 0]))
    scale = extent + np.sqrt(area)
    priority = np.where(scale > 0.47, 0, np.where(scale > 0.21, 1, np.where(scale > 0.087, 2, 3)))
    priority[np.isin(i[faces], [35, 36, 37, 38, 40, 41])] = 0
    if codes[faces[0]] == sign_code:
        priority.fill(0)
        meta["signCell"] = r
    faces = faces[np.argsort(priority)]
    counts = [int((priority <= l).sum()) * 3 for l in range(4)]
    vs = p[faces].reshape(-1, 3)
    norm = n[faces].reshape(-1, 3)
    # Quantize relative to each cell, with ample precision for small stencils.
    low = vs.min(0)
    scale = np.maximum(np.ptp(vs, axis=0) / 65533, 1e-7)
    quantized = np.rint((vs - low) / scale).astype("<u2")
    packed = np.concatenate(
        (
            quantized.view("u1"),
            np.rint(norm * 127).astype("i1").view("u1"),
            np.repeat(i[faces], 3)[:, None].astype("u1"),
        ),
        axis=1,
    )
    verts, idx = unique(np.ascontiguousarray(packed))
    v = verts[:, :6].copy().view("<u2") * scale + low
    vn = verts[:, 6:9].view("i1").astype("f") / 127
    light = bake(v, vn)
    # Smooth indirect lighting across the joints of adjacent plaster panels.
    # Keep opposing faces separate and do this offline to avoid per-frame work.
    wall = (verts[:, 9] == limewash) & (abs(vn[:, 2]) < 0.1)
    if wall.any():
        points = np.c_[v[wall], vn[wall] * 0.56]
        dist, ids = cKDTree(points).query(points, k=list(range(1, min(len(points), 16) + 1)))
        weights = np.exp(-((dist / 0.38) ** 2))
        weights /= weights.sum(axis=1, keepdims=True)
        light[wall] = np.rint((light[wall][ids] * weights[:, :, None]).sum(axis=1))
    content.extend(np.c_[verts, light].tobytes())
    content.extend(idx.astype("<u4" if len(v) > 65535 else "<u2").tobytes())
    table.append([low.tolist(), scale.tolist(), len(v), counts, centers[faces, :2].mean(0).tolist()])
    if r % 20 == 0:
        print("Cells", r, "/", len(groups), len(content), flush=True)
put("city", content)
meta["cells"] = table
meta["materials"] = [m[:1] + [round(v, 5) for v in m[1:]] for m in meta["materials"]]
# Keep movement tracks and rig data off the default download path.
poses = {key: meta.pop(key) for key in ("people", "bodies", "variants")}
del meta["images"], meta["characters"]
put("poses", json.dumps(poses, separators=(",", ":")).encode())
put("info", json.dumps(meta, separators=(",", ":")).encode())
print("Total per LOD", np.array([v[3] for v in table]).sum(0) // 3, flush=True)
