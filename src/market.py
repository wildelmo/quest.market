"""Architectural study of Pike Place Market. Blender units are meters. Arcade runs north (+Y)."""

import math
import os
import random
from contextlib import contextmanager
from functools import lru_cache
from itertools import pairwise
from math import atan2, cos, pi, sin, tau
from math import radians as rad
from pathlib import Path
from random import choice as pick
from random import randint as RI
from random import uniform as U

import bpy
import numpy as np
from mathutils import Euler, Matrix
from mathutils import Vector as V

ROOT = Path(__file__).resolve().parents[1]
AS = ROOT / "assets"
XR_BUILD = bool(os.getenv("XR_CACHE"))
random.seed(1907)
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
S.name = "Pike Place  |  Seattle, WA"
S.unit_settings.system = "METRIC"
S.render.engine = "CYCLES"
S.render.fps = 24
S.frame_start = 1
S.frame_end = 960
S.cycles.samples = 72
S.cycles.max_bounces = 5
S.cycles.diffuse_bounces = 2
S.cycles.glossy_bounces = 3
S.cycles.sample_clamp_indirect = 4
S.cycles.use_denoising = True
S.cycles.use_adaptive_sampling = True
S.cycles.caustics_reflective = False
S.cycles.caustics_refractive = False
S.render.resolution_x = 1920
S.render.resolution_y = 1080
S.render.resolution_percentage = 100
S.view_settings.view_transform = "AgX"
S.view_settings.look = "AgX - Medium High Contrast"
S.view_settings.exposure = 0.15
S.render.film_transparent = False
bpy.context.preferences.filepaths.save_version = 0


def rgb(col):
    return tuple((int(col[i : i + 2], 16) / 255) ** 2.2 for i in (0, 2, 4))


def img(name, raw=False):
    im = bpy.data.images.load(str(AS / "tex" / name), check_existing=True)
    if raw:
        im.colorspace_settings.name = "Non-Color"
    return im


world = bpy.data.worlds.new("Elliott Bay  /  cool marine sky")
S.world = world
world.use_nodes = True
n = world.node_tree.nodes
l = world.node_tree.links
t = n.new("ShaderNodeTexEnvironment")
t.image = img("ouchy_pier_2k.hdr")
t.location = (-440, 0)
skycoord = n.new("ShaderNodeTexCoord")
skycoord.location = (-915, 0)
rotation = n.new("ShaderNodeMapping")
rotation.location = (-685, 0)
rotation.inputs["Rotation"].default_value[2] = 0.665
l.new(skycoord.outputs["Generated"], rotation.inputs["Vector"])
l.new(rotation.outputs["Vector"], t.inputs[0])
l.new(t.outputs[0], n["Background"].inputs[0])
n["Background"].inputs[1].default_value = 0.57
materials = {}
tiles = {}


def mat(key, col, r=0.55, metal=0, glow=0, texture=None, scale=2, bump=0.4, mottle=0, grain=8):
    m = bpy.data.materials.new(key)
    m.use_nodes = True
    m.diffuse_color = (*rgb(col), 1)
    materials[key] = m
    m.roughness = r
    m.metallic = metal
    n = m.node_tree.nodes
    link = m.node_tree.links.new

    def node(typ, x, y):
        q = n.new("ShaderNode" + typ)
        q.location = (x, y)
        return q

    b = n["Principled BSDF"]
    b.inputs["Base Color"].default_value = m.diffuse_color
    b.inputs["Metallic"].default_value = metal
    b.inputs["Roughness"].default_value = r
    if glow:
        b.inputs["Emission Color"].default_value = m.diffuse_color
        b.inputs["Emission Strength"].default_value = glow
        m.cycles.emission_sampling = "NONE"
    if texture:
        tiles[key] = scale

        def tex(ch, y):
            a = node("TexImage", -920, y)
            a.image = img(texture + "_" + ch + "_1k.jpg", ch != "diff")
            return a.outputs[0]

        mix = node("MixRGB", -420, 440)
        mix.blend_type = "MULTIPLY"
        mix.inputs[0].default_value = 1
        link(tex("diff", 450), mix.inputs[1])
        mix.inputs[2].default_value = (*rgb(col), 1)
        link(mix.outputs[0], b.inputs[0])
        a = node("NormalMap", -390, -240)
        link(tex("nor_gl", -230), a.inputs[1])
        a.inputs[0].default_value = bump
        link(a.outputs[0], b.inputs["Normal"])
        a = node("Math", -380, 120)
        a.operation = "MULTIPLY"
        a.inputs[1].default_value = r
        link(tex("rough", 120), a.inputs[0])
        link(a.outputs[0], b.inputs["Roughness"])
    if mottle:
        coord = node("TexCoord", -1100, 220)
        a = node("TexNoise", -850, 220)
        link(coord.outputs["Object"], a.inputs[0])
        a.inputs["Scale"].default_value = grain
        a.inputs["Detail"].default_value = 4
        ramp = node("ValToRGB", -460, 330)
        for i, amt in enumerate((1 - mottle, 1 + mottle)):
            el = ramp.color_ramp.elements[i]
            el.position = 0.27 + 0.46 * i
            el.color = (*[k * amt for k in rgb(col)], 1)
        link(a.outputs[0], ramp.inputs[0])
        link(ramp.outputs[0], b.inputs[0])
        if bump:
            norm = node("Bump", -350, -130)
            norm.inputs["Strength"].default_value = 0.24
            norm.inputs["Distance"].default_value = bump * 0.002
            link(a.outputs[0], norm.inputs["Height"])
            link(norm.outputs[0], b.inputs["Normal"])
    return key


for spec in [
    ("masonry", "f9e5d3", 0.94, 0, 0, "red_brick", 2.4),
    ("cobbles", "f7dee0", 0.42, 0, 0, "red_brick_floor", 3.6, 0.64),
    ("tiles", "efecee", 0.53, 0, 0, "concrete_tiles", 3.2, 0.45),
    ("cement", "f7f6f1", 0.75, 0, 0, "concrete_floor_worn_001", 4),
    ("rafters", "d4c5b6", 0.97, 0, 0, "old_planks_02", 2.6),
    ("pine", "fff0d4", 0.75, 0, 0, "weathered_brown_planks", 1.6),
    ("zinc", "bdc4d1", 0.65, 0.48, 0, "rusty_corrugated_iron", 3),
    ("oxblood", "ffdbd0", 0.83, 0.23, 0, "rusty_painted_metal", 2),
    ("iron", "283631", 0.43, 0.68),
    ("tin", "849390", 0.32, 0.78),
    ("chrome", "c7ccca", 0.21, 0.85),
    ("brass", "d8a862", 0.31, 0.77),
    ("windows", "45616a", 0.15, 0.64),
    ("sky glass", "8094a0", 0.12, 0.65),
    ("dark", "17181a"),
    ("cream", "f7e5be"),
    ("white", "fff6e8"),
    ("ink", "142531"),
    ("blue", "153766"),
    ("gold", "df922b"),
    ("bordeaux", "871b26"),
    ("paper", "decba4"),
    ("red", "d12a22"),
    ("aqua", "549185"),
    ("kelp", "183c2a"),
    ("green", "3a6c21"),
    ("lime", "77952a"),
    ("orange", "ee7e18"),
    ("rose", "d92352"),
    ("lilac", "b44cb9"),
    ("yellow", "ffc721"),
    ("pack", "b5814c"),
    ("ice", "c4dce0", 0.19, 0.09),
    ("butter", "fdecbd"),
    ("snow", "e6f2f3", 0.25, 0.08),
    ("neon", "ff1711", 0.24, 0.1, 5.8),
    ("aura", "ff4843", 0.22, 0.15, 3.1),
    ("marigold", "ffae27", 0.28, 0, 4),
    ("blue neon", "25bcff", 0.26, 0, 4),
    ("bulb", "ffc477", 0.19, 0, 9),
    ("strip", "ffe4ad", 0.25, 0, 5),
    ("shade", "fff0ce", 0.36, 0, 0.72),
    ("ruby", "a12624", 0.24, 0.39),
    ("porcelain", "ece8d6", 0.21, 0.15),
]:
    mat(*spec)
for key, c, r, me, k, g in [
    ("sage", "45655b", 0.5, 0.16, 0.42, 4),
    ("fir", "254b41", 0.5, 0.23, 0.36, 6),
    ("plaster", "d2bfa0", 0.81, 0, 0.24, 2.8),
    ("canvas", "e5d2ac", 0.82, 0, 0.24, 23),
    ("paint", "8d2a22", 0.46, 0.17, 0.38, 6),
    ("awning", "bb3422", 0.71, 0, 0.20, 18),
    ("slate", "202828", 0.83, 0, 0.45, 19),
    ("maple", "bc8351", 0.56, 0, 0.40, 11),
    ("bronze", "b88646", 0.34, 0.81, 0.50, 9),
    ("harvest", "497836", 0.64, 0, 0.52, 35),
    ("salmon", "acb6b2", 0.23, 0.45, 0.5, 85),
    ("scales", "334748", 0.31, 0.49, 0.63, 58),
    ("crab", "d45425", 0.36, 0.05, 0.68, 36),
    ("patina", "567464", 0.45, 0.56, 0.55, 13),
]:
    mat(key, c, r, me, mottle=k, grain=g)
cols = {}


def coll(name):
    if name not in cols:
        c = bpy.data.collections.new(name)
        S.collection.children.link(c)
        cols[name] = c
    return cols[name]


def link(name, data):
    o = bpy.data.objects.new(name, data)
    current.objects.link(o)
    return o


def section(name):
    global current
    flush()
    current = coll(name)
    print("Building", name, flush=True)


# Geometry batches use local frames. Front faces point toward local -Y.
origin = V((0, 0, 0))
orient = Matrix.Identity(3)


def wp(p):
    return origin + orient @ V(p)


@contextmanager
def frame(p=(0, 0, 0), yaw=0, rx=0, ry=0):
    global origin, orient
    prev = origin, orient
    origin = wp(p)
    orient = orient @ Euler((rx, ry, yaw)).to_matrix()
    yield
    origin, orient = prev


class Buffer:
    def __init__(self):
        self.v = []
        self.f = []
        self.mi = []
        self.smooth = []
        self.m = {}
        self.uv = []

    def add(self, vs, fs, key, smooth=False, uvs=None):
        idx = len(self.v)
        self.v.extend(vs)
        self.f.extend(tuple(idx + i for i in f) for f in fs)
        self.mi.extend([self.m.setdefault(key, len(self.m))] * len(fs))
        self.smooth.extend([smooth] * len(fs))
        if uvs:
            self.uv.append((len(self.f) - len(fs), uvs))

    def build(self, name):
        mesh = bpy.data.meshes.new(name)
        mesh.from_pydata(self.v, [], self.f)
        for k in self.m:
            mesh.materials.append(materials[k])
        mesh.polygons.foreach_set("material_index", self.mi)
        mesh.polygons.foreach_set("use_smooth", self.smooth)
        if self.uv:
            lens = np.cumsum([0] + [len(f) for f in self.f])
            plane = np.zeros((lens[-1], 2), np.float32)
            for i, uv in self.uv:
                plane[lens[i] : lens[i] + len(uv)] = uv
            mesh.uv_layers.new().data.foreach_set("uv", plane.ravel())
        mesh.update()
        return mesh


buffers = {}


def buf(bevel=0):
    return buffers.setdefault(bevel, Buffer()) if bevel not in buffers else buffers[bevel]


def flush(name=None):
    for bevel, b in buffers.items():
        if not b.f:
            continue
        n = name or current.name.split(" | ")[-1]
        o = link(n, b.build(n))
        if bevel:
            mod = o.modifiers.new("Worn edges", "BEVEL")
            mod.width = bevel
            mod.segments = 2
            mod.harden_normals = True
    buffers.clear()


cubeF = [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]


def box(p, d, k, b=0):
    x, y, z = (i * 0.5 for i in d)
    cen = wp(p)
    vs = [
        cen + orient @ V(q)
        for q in (
            (-x, -y, -z),
            (x, -y, -z),
            (x, y, -z),
            (-x, y, -z),
            (-x, -y, z),
            (x, -y, z),
            (x, y, z),
            (-x, y, z),
        )
    ]
    uv = None
    if k in tiles:
        sc = tiles[k]
        uv = []
        for f, (a, c) in zip(cubeF, [(0, 1)] * 2 + [(0, 2)] * 2 + [(1, 2)] * 2):
            uv.extend([(vs[i][a] / sc, vs[i][c] / sc) for i in f])
    buf(b).add(vs, cubeF, k, False, uv)


@lru_cache(None)
def circle(n):
    return [(cos(i * tau / n), sin(i * tau / n)) for i in range(n)]


@lru_cache(None)
def sides(n, rows):
    return [
        (j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i)
        for j in range(rows - 1)
        for i in range(n)
    ]


def rod(a, b, r, k, n=8, r2=None):
    if XR_BUILD:
        n = min(n, 4 if r < 0.077 else 7 if r < 0.21 else 14)
    a = wp(a)
    b = wp(b)
    w = b - a
    if w.length < 0.00001:
        return
    w.normalize()
    x = w.orthogonal().normalized()
    y = w.cross(x)
    rings = [x * c + y * s for c, s in circle(n)]
    vs = [a + q * r for q in rings] + [b + q * (r if r2 is None else r2) for q in rings]
    buf().add(vs, sides(n, 2) + [tuple(reversed(range(n))), tuple(range(n, n * 2))], k)


def cyl(p, r, h, k, n=16, r2=None):
    x, y, z = p
    rod((x, y, z - h / 2), (x, y, z + h / 2), r, k, n, r2)


def line(points, r, k, n=7):
    for a, b in pairwise(points):
        rod(a, b, r, k, n)


def ring(p, r, t, k, n=24, axis="z"):
    x, y, z = p
    pts = [
        (x + r * a, y + (r * b if axis == "z" else 0), z + (r * b if axis != "z" else 0))
        for a, b in circle(n)
    ]
    line(pts + [pts[0]], t, k, 6)


@lru_cache(None)
def sphere(n, m):
    vs = [
        (cos(v) * a, cos(v) * b, sin(v))
        for v in [(j / m - 0.5) * pi for j in range(1, m)]
        for a, b in circle(n)
    ]
    i = len(vs)
    vs.extend([(0, 0, -1), (0, 0, 1)])
    return vs, sides(n, m - 1) + [(i, (q + 1) % n, q) for q in range(n)] + [
        (i + 1, i - n + q, i - n + (q + 1) % n) for q in range(n)
    ]


def egg(p, d, k, n=10, m=6, rot=None):
    if XR_BUILD:
        r = max(d)
        if r < 0.009:
            return
        n, m = (4, 2) if r < 0.042 else (5, 3) if r < 0.145 else (9, 5)
    vs, fs = sphere(n, m)
    cen = wp(p)
    mat = orient
    if rot:
        mat = mat @ Euler(rot).to_matrix()
    mat = mat @ Matrix.Diagonal(V(d))
    buf().add([cen + mat @ V(v) for v in vs], fs, k, True)


def beam(a, b, w, k, h=None):
    a = V(a)
    b = V(b)
    d = b - a
    with frame((a + b) * 0.5, atan2(d.y, d.x), 0, -atan2(d.z, math.hypot(d.x, d.y))):
        box((0, 0, 0), (d.length, w, h or w), k)


def poly(pts, k):
    buf().add([wp(p) for p in pts], [tuple(range(len(pts)))], k)


fonts = {}
labels = []


def label(text, p, w, h, k="cream", style="sans", depth=0.003, tilt=0):
    if XR_BUILD:
        mat = orient @ Euler((pi / 2, tilt, 0)).to_matrix()
        labels.append(
            [
                text,
                list(wp(p) + mat @ V((0, 0, depth + 0.001))),
                list(mat @ V((w, 0, 0))),
                list(mat @ V((0, h, 0))),
                k,
                style,
            ]
        )
        return
    names = {
        "sans": "NimbusSansNarrow-Bold",
        "thin": "NimbusSans-Regular",
        "bold": "NimbusSans-Bold",
        "roman": "NimbusRoman-Bold",
        "classic": "URWBookman-Demi",
        "slant": "NimbusSansNarrow-BoldOblique",
        "italic": "URWBookman-DemiItalic",
        "deco": "URWGothic-Demi",
        "script": "Z003-MediumItalic",
        "mono": "NimbusMonoPS-Bold",
    }
    if style not in fonts:
        fonts[style] = bpy.data.fonts.load(
            str(
                Path(os.getenv("URW_FONTS", "/usr/share/fonts/opentype/urw-base35"))
                / (names[style] + ".otf")
            )
        )
    d = bpy.data.curves.new(text, "FONT")
    d.body = text
    d.font = fonts[style]
    d.align_x = "CENTER"
    d.align_y = "CENTER"
    d.resolution_u = 5
    d.extrude = depth
    d.materials.append(materials[k])
    o = link(text, d)
    o.location = wp(p)
    o.rotation_euler = (orient @ Euler((pi / 2, tilt, 0)).to_matrix()).to_euler()
    labels.append((o, w, h))
    return o


def fit():
    bpy.context.view_layer.update()
    for o, w, h in labels:
        bb = np.array(o.bound_box)
        lo = bb.min(0)
        hi = bb.max(0)
        o.scale.x = w / max(0.001, hi[0] - lo[0])
        o.scale.y = h / max(0.001, hi[1] - lo[1])
        o.location -= o.rotation_euler.to_matrix() @ V((0, o.scale.y * (lo[1] + hi[1]) / 2, 0))
    labels.clear()


def light(p, watts, size, col="ffd9ac", target=None, name="Shop light", typ="AREA", length=None):
    d = bpy.data.lights.new(name, typ)
    d.energy = watts
    d.color = rgb(col)
    if typ == "AREA":
        d.shape = "RECTANGLE" if length else "DISK"
        d.size = size
        if length:
            d.size_y = length
    elif typ == "POINT":
        d.shadow_soft_size = size
    else:
        d.angle = size
    o = link(name, d)
    o.location = wp(p)
    if target:
        o.rotation_euler = (wp(target) - o.location).to_track_quat("-Z", "Y").to_euler()
    return o


def build(mod):
    file = ROOT / "src" / (mod + ".py")
    exec(compile(file.read_text(), str(file), "exec"), globals())  # noqa: S102 - local build stages below


for part in [
    "building",
    "signs",
    "stalls",
    "details",
    "crowd",
    "street",
    "daylight",
    "economy",
    "xr_export" if XR_BUILD else "finish",
]:
    build(part)
    flush()
