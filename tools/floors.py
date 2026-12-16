"""Trace small contact and sun shadows at walking height on both levels."""

import gzip
import os
from pathlib import Path

import numpy as np
from embreex import rtcore_scene
from embreex.mesh_construction import TriangleMesh
from scipy.ndimage import gaussian_filter

folder = Path(os.getenv("XR_CACHE", "/tmp/pike-bake"))
dst = Path(os.getenv("XR_ASSETS", "docs/assets"))
sc = rtcore_scene.EmbreeScene()
geo = TriangleMesh(sc, np.load(folder / "scene.npz")["p"])
y, x = np.mgrid[0:1152, 0:768].astype("f") / 12
x -= 16
y -= 48
u = (x - 6.45) * 0.961262 - (y + 4.45) * 0.275637
v = (x - 6.45) * 0.275637 + (y + 4.45) * 0.961262
results = []
for level in [0, 1]:
    if level:
        use = (v < -1.4) & (v > -41) & (u > -7) & (u < 33)
        z = -4.394 + np.clip(u, 0, 32) * 4.36 / 32 + np.minimum(v + 30.6, 0) * 0.04
    else:
        use = (x > -6) & (x < 43) & (y < 43) & (y > -19)
        z = np.zeros_like(x)
    pos = np.c_[x[use], y[use], z[use] + 0.069].astype("f")
    ao = np.zeros(len(pos), "f")
    sunlight = np.zeros_like(ao)

    def trace(p, d):
        return sc.run(p, np.broadcast_to(np.asarray(d, "f"), p.shape).copy(), query="DISTANCE")

    for j in range(28):
        t = j * 2.399963
        radius = np.sqrt((j + 0.5) / 28)
        hit = trace(pos, [np.cos(t) * radius, np.sin(t) * radius, np.sqrt(1 - radius**2)])
        ao += np.minimum(hit / 1.36, 1) / 28
        if j % 3 == 0:
            sunlight += (
                trace(pos, [0.78 + np.sin(t) * 0.051, 0.49 + 0.047 * np.cos(t), 0.55]) > 15
            ) * 0.1
    c = np.ones_like(x)
    c[use] = np.clip(0.144 + 0.71 * ao + 0.146 * sunlight, 0, 1)
    results.append((gaussian_filter(c, 0.72) * 255).astype("u1"))
with gzip.GzipFile(str(dst / "shadows.gzbin"), "wb", mtime=0) as f:
    f.write(np.stack(results, -1).tobytes())
