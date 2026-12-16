"""Rasterize two levels from the Blender model, preserving vertical overlap at the bridge."""

import gzip
import os
from pathlib import Path

import numpy as np
from embreex import rtcore_scene
from embreex.mesh_construction import TriangleMesh
from scipy.ndimage import distance_transform_edt, label

folder = Path(os.environ.get("XR_CACHE", "/tmp/pike-bake"))
out = Path(os.environ.get("XR_ASSETS", "docs/assets"))
scene = rtcore_scene.EmbreeScene()
geo = TriangleMesh(scene, np.load(folder / "scene.npz")["p"])
# Global x = -12 ... 43, y = -44 ... 44. Street coordinates use a rotated frame.
y, x = np.mgrid[-550:550, -150:540] * 0.08
c = np.cos(np.radians(16))
s = np.sin(np.radians(16))
u = (x - 6.45) * c - (y + 4.45) * s
v = (y + 4.45) * c + (x - 6.45) * s


def box(a, b, x0, x1, y0, y1):
    return (a > x0) & (a < x1) & (b > y0) & (b < y1)


def ray(o, vec):
    d = np.broadcast_to(np.array(vec, "f"), o.shape).copy()
    return scene.run(np.ascontiguousarray(o, "f"), d, query="DISTANCE")


def layer(valid, z, stair=False):
    p = np.c_[x[valid], y[valid], z[valid]]
    eye = p + [0, 0, 1.82]
    delta = 1.82 - ray(eye, [0, 0, -1])
    free = (delta < 0.187) & (delta > -0.135) & (ray(p + [0, 0, 0.18], [0, 0, 1]) > 1.58)
    for angle in np.arange(0, np.pi * 2, np.pi / 4):
        free &= ray(p + [0, 0, 0.92], [np.cos(angle), np.sin(angle), 0]) > 0.209
    usable = np.zeros(x.shape, bool)
    usable[valid] = free
    # Expand only true obstructions, allowing the two levels to meet at their boundaries.
    usable &= distance_transform_edt(usable | ~valid) >= 2.28
    if stair:
        t = (u - 2.07) / 5.79
        stairline = -3.578 + 0.961 * np.sin(np.clip(t, 0, 1) * np.pi / 2)
        steps = (abs(v - stairline) < 0.543) & (t > -0.046) & (t < 1.066)
        usable |= steps
        z[steps] = -3.317 * np.clip(t[steps], 0, 1)
    grid = np.full(x.shape, -32768, dtype="<i2")
    grid[usable] = np.rint(1000 * z[usable])
    return grid


upper = (
    box(x, y, -1.82, 1.82, -4.93, 41.56)
    | box(x, y, -1.789, 7.94, -4.75, 7.54)
    | box(x, y, 1.28, 7.1, 22.57, 27.41)
    | box(x, y, 5.96, 15.12, -2.39, 41.67)
    | box(u, v, 0.04, 37.47, -1.49, 17.26)
    | box(u, v, 32.09, 37.6, -21.72, 0)
    # Across the theater and back along the glazed Economy Market wing.
    | box(x, y, -3.58, 5.48, -8.96, -4.42)
    | box(u, v, -2.14, 2.06, -14.89, -1.24)
    | box(u, v, 1.5, 32.53, -15.71, -11.19)
    | box(u, v, 8.6, 14.55, -19.75, -15.4)
)
Z = np.where((x > 7) & (v > 1.7), -0.026, 0)
U = layer(upper, Z, True)
lower = box(u, v, -6.18, 32.449, -9.131, -2.047) | box(u, v, -6.05, -0.634, -34, -8.49)
# Exclude the enclosed coffee shop and the inaccessible space behind the stair wall.
lower &= (u >= 7.86) | (v < -3.96 + np.clip((u - 2.07) / 5.79, 0, 1) * 0.54)
Z = np.where(u < 0, -4.392 + np.minimum(0, v + 30.6) * 0.04, -4.394 + np.minimum(32, u) * 4.36 / 32)
L = layer(lower, Z)
# Suppress isolated pockets of floor behind counters.
for A in [U, L]:
    island, count = label(A != -32768)
    A[np.bincount(island.ravel())[island] < 65] = -32768
    print(A.shape, len(A[A != -32768]), count)
with gzip.GzipFile(str(out / "walk.gzbin"), "wb", mtime=0) as f:
    f.write(np.stack([U, L]).tobytes())
g = np.stack([U, L])
pos = []
for grid in g:
    keep = (
        (grid != -32768)
        & (np.arange(x.shape[1])[None, :] % 10 == 0)
        & (np.arange(x.shape[0])[:, None] % 10 == 0)
    )
    pos.append(np.c_[x[keep], y[keep], grid[keep] * 0.001 + 1.58])
np.save(folder / "eyes.npy", np.vstack(pos))
