"""Bake a library of clothed adult vendors and shoppers using MakeHuman's CC0 data.
Run inside Blender, with MH_PACK pointing at the extracted MakeHuman system pack.
"""

import json
import math
import os
import re
from functools import lru_cache
from pathlib import Path

import bpy
import numpy as np

D = Path(__file__).resolve().parents[1] / "assets"
M = D / "mh"
P = Path(os.environ.get("MH_PACK", "/tmp/pack"))
bpy.ops.wm.read_factory_settings(use_empty=True)
C = bpy.context.collection


@lru_cache(None)
def obj(path, body=False):
    xyz = []
    uv = []
    faces = []
    uvs = []
    keep = True
    for line in path.read_text().splitlines():
        a = line.split()
        if not a:
            continue
        if a[0] == "v":
            xyz.append(list(map(float, a[1:4])))
        if a[0] == "vt":
            uv.append(list(map(float, a[1:3])))
        if a[0] == "g" and body:
            keep = a[1] == "body"
        if a[0] == "f" and keep:
            f = [tuple(int(i) - 1 for i in v.split("/")[:2]) for v in a[1:]]
            faces.append([v[0] for v in f])
            uvs.append([uv[v[1]] for v in f])
    return np.array(xyz), faces, uvs


base, faces, uvs = obj(M / "base.obj", True)
sk = json.loads((M / "default.mhskel").read_text())
raw_weights = json.loads((M / "default_weights.mhw").read_text())["weights"]
bones = {"Pelvis": ("root", None), "Chest": ("spine04", "Pelvis"), "Head": ("neck02", "Chest")}
for side in [".L", ".R"]:
    for label, source, parent in [
        ("Arm", "upperarm01", "Chest"),
        ("Forearm", "lowerarm01", "Arm"),
        ("Hand", "wrist", "Forearm"),
        ("Thigh", "upperleg01", "Pelvis"),
        ("Calf", "lowerleg01", "Thigh"),
        ("Foot", "foot", "Calf"),
    ]:
        bones[label + side] = (
            source + side,
            parent + (side if parent not in ["Chest", "Pelvis"] else ""),
        )
W = np.zeros((len(base), len(bones)))
for source, vals in raw_weights.items():
    cat = "Head"
    for match, kind in [
        ("root|pelvis|spine05", "Pelvis"),
        ("spine|shoulder|breast|clavicle|neck01", "Chest"),
        ("upperarm", "Arm"),
        ("lowerarm", "Forearm"),
        ("wrist|finger|metacarpal", "Hand"),
        ("upperleg", "Thigh"),
        ("lowerleg", "Calf"),
        ("foot|toe", "Foot"),
    ]:
        if re.match(match, source):
            cat = kind + (source[-2:] if kind not in ["Pelvis", "Chest"] else "")
            break
    for i, w in vals:
        W[i, list(bones).index(cat)] += w


@lru_cache(None)
def mat(path, alpha=False, hue=0.5, sat=1, val=1):
    path = str(path)
    m = bpy.data.materials.new(Path(path).stem)
    m.use_nodes = True
    n = m.node_tree.nodes
    l = m.node_tree.links
    b = n.get("Principled BSDF")
    b.inputs["Roughness"].default_value = 0.58
    t = n.new("ShaderNodeTexImage")
    t.location = (-620, 160)
    im = t.image = bpy.data.images.load(path, check_existing=True)
    if max(im.size) > 1024:
        im.scale(1024, 1024)
        im.pack()
    h = n.new("ShaderNodeHueSaturation")
    h.location = (-300, 180)
    for name, x in zip(("Hue", "Saturation", "Value"), (hue, sat, val)):
        h.inputs[name].default_value = x
    l.new(t.outputs[0], h.inputs["Color"])
    l.new(h.outputs[0], b.inputs[0])
    if alpha:
        test = n.new("ShaderNodeMath")
        test.operation = "GREATER_THAN"
        test.inputs[1].default_value = 0.28
        test.location = (-290, -120)
        l.new(t.outputs["Alpha"], test.inputs[0])
        l.new(test.outputs[0], b.inputs["Alpha"])
    m.diffuse_color = (
        (0.17, 0.12, 0.09, 1)
        if alpha
        else (0.52, 0.29, 0.19, 1)
        if "skin" in path
        else (0.09, 0.14, 0.20, 1)
    )
    return m


@lru_cache(None)
def binding(folder):
    lines = next(folder.glob("*.mhclo")).read_text()
    scale = []
    for ax in "xyz":
        m = re.search(ax + "_scale (.*)", lines)
        if m:
            a, b, d = m[1].split()
            scale.append((int(a), int(b), float(d)))
    hide = set()
    rem = lines.split("delete_verts")
    if len(rem) > 1:
        for first, last in re.findall(r"(\d+)(?:\s*-\s*(\d+))?", rem[1]):
            hide.update(range(int(first), 1 + int(last or first)))
    bindings = []
    for row in re.split(r"\nverts[^\n]*\n", rem[0])[1].splitlines():
        v = row.split()
        if v and v[0].isdigit():
            bindings.append(list(map(float, v)) if len(v) > 1 else [int(v[0])] * 3 + [1, 0, 0, 0, 0, 0])
    a = np.array(bindings)
    return a[:, :3].astype(int), a[:, 3:6], a[:, 6:9], hide, scale


def avatar(idx, race, sex, suit, hair, shoes, height, hue=0.5, sat=1, val=1, age="young"):
    name = f"Local {idx:02d}"
    race = {"c": "caucasian", "f": "african", "a": "asian"}[race]
    gender = "male" if sex == "m" else "female"
    d = np.loadtxt(M / (race + "-" + gender + "-young.target"))
    v = base.copy()
    v[d[:, 0].astype(int)] += d[:, 1:4]
    hide = set()
    parts = []
    clothes = "male_worksuit01" if suit == 0 else f"{gender}_casualsuit{suit:02d}"
    for group, it in [
        ("clothes", clothes),
        ("clothes", f"shoes{shoes:02d}"),
        ("eyes", "low-poly"),
        ("hair", hair),
        ("eyebrows", "eyebrow001"),
    ]:
        folder = P / group / it
        ids, factors, offset, hidden, scale = binding(folder)
        sc = [abs(v[a, i] - v[b, i]) / dist for i, (a, b, dist) in enumerate(scale)] or [1] * 3
        coords = (v[ids] * factors[:, :, None]).sum(1) + offset * sc
        weights = (W[ids] * factors[:, :, None]).sum(1)
        if group != "clothes":
            weights[:] = 0
            weights[:, 2] = 1
        if group == "clothes":
            hide.update(hidden)
        original, fs, uv = obj(next(folder.glob("*.obj")))
        assert len(original) == len(coords), (it, len(original), len(coords))
        if group == "eyes":
            texture = M / "brown_eye.png"
        else:
            texture = (
                folder
                / re.search(r"diffuseTexture\s+(\S+)", next(folder.glob("*.mhmat")).read_text())[1]
            )
        material = mat(
            texture,
            group in ["hair", "eyebrows"],
            *(
                (hue, sat, val)
                if it == clothes
                else (0.5, 0.85, 0.50)
                if group == "hair"
                else (0.5, 1, 1)
            ),
        )
        parts.append((coords, fs, uv, weights, material))
    skin = mat(next((P / "skins" / (age + "_" + race + "_" + gender)).glob("*diffuse*.png")))
    visible = [i for i, f in enumerate(faces) if not any(x in hide for x in f)]
    parts.append((v, [faces[i] for i in visible], [uvs[i] for i in visible], W, skin))
    ground = parts[1][0][:, 1].min()
    factor = height / (v[:13380, 1].max() - ground)

    def xyz(data):
        return ((data - [0, ground, 0]) * [1, 1, -1])[..., [0, 2, 1]] * factor

    ar = bpy.data.armatures.new(name)
    rig = bpy.data.objects.new(name, ar)
    C.objects.link(rig)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode="EDIT")
    for label, (joint, p) in bones.items():
        b = ar.edit_bones.new(label)
        b.head = xyz(v[sk["joints"][sk["bones"][joint]["head"]]].mean(0))
        b.tail = (b.head.x, b.head.y + 0.08, b.head.z)
        if p:
            b.parent = ar.edit_bones[p]
    bpy.ops.object.mode_set(mode="OBJECT")
    verts = []
    polys = []
    tex = []
    indices = []
    weights = []
    mesh = bpy.data.meshes.new(name + " • wardrobe")
    for j, (coords, fs, uv, w, mt) in enumerate(parts):
        mesh.materials.append(mt)
        used = np.unique(np.concatenate(fs))
        lookup = np.zeros(len(coords), int)
        lookup[used] = np.arange(len(used)) + len(verts)
        verts.extend(xyz(coords[used]).tolist())
        weights.extend(w[used])
        polys.extend(lookup[f].tolist() for f in fs)
        tex.extend(t for face in uv for t in face)
        indices += [j] * len(fs)
    mesh.from_pydata(verts, [], polys)
    mesh.polygons.foreach_set("material_index", indices)
    mesh.polygons.foreach_set("use_smooth", [True] * len(polys))
    mesh.uv_layers.new().data.foreach_set("uv", np.ravel(tex).astype(np.float32))
    mesh.update()
    body = bpy.data.objects.new(name + " • clothing and face", mesh)
    C.objects.link(body)
    body.parent = rig
    weight = np.maximum(0, np.array(weights))
    weight /= np.maximum(1.0e-5, weight.sum(axis=1))[:, None]
    for j, kind in enumerate(bones):
        g = body.vertex_groups.new(name=kind)
        for i in np.nonzero(weight[:, j] > 0.003)[0]:
            g.add([int(i)], float(weight[i, j]), "REPLACE")
    mod = body.modifiers.new("Gait", "ARMATURE")
    mod.object = rig
    mod.use_deform_preserve_volume = True
    print(
        name,
        clothes,
        round(height, 2),
        len(verts),
        "unbound",
        np.sum(weight.sum(axis=1) < 0.8),
        flush=True,
    )
    rig.location.x = (idx % 6) * 1.5
    rig.location.y = (idx // 6) * 2
    for side, sign in [(".L", 1), (".R", -1)]:
        for joint, angle in [("Arm", 32), ("Thigh", 7.2)]:
            b = rig.pose.bones[joint + side]
            b.rotation_mode = "XYZ"
            b.rotation_euler.y = math.radians(sign * angle)
        b = rig.pose.bones["Forearm" + side]
        b.rotation_mode = "XYZ"
        b.rotation_euler.x = math.radians(19)
    return rig


roster = [
    ("c", "m", 0, "short02", 3, 1.83, 0.05, 1.35, 1.1, "middleage"),
    ("a", "f", 1, "ponytail01", 5, 1.66, 0.27, 0.65, 1.15),
    ("f", "m", 6, "afro01", 4, 1.88, 0.51, 0.6, 0.45),
    ("c", "f", 1, "bob02", 2, 1.67, 0.49, 0.55, 1.45),
    ("a", "m", 5, "short01", 2, 1.76),
    ("c", "m", 3, "short04", 1, 1.81, 0.50, 0.9, 1.15, "middleage"),
    ("f", "f", 1, "braid01", 6, 1.73, 0.84, 0.9, 1.15),
    ("c", "m", 1, "short03", 5, 1.82, 0.13, 0.92, 1.15),
    ("a", "m", 6, "short04", 6, 1.71, 0.5, 0.7, 0.82, "middleage"),
    ("c", "f", 1, "long01", 4, 1.77, 0.68, 0.40, 0.60),
    ("f", "m", 5, "afro01", 3, 1.81, 0.59, 1.4, 1.6),
    ("c", "m", 1, "short02", 4, 1.75, 0.54, 0.64, 1.05),
    ("a", "f", 1, "bob01", 5, 1.61, 0.94, 1, 0.88, "middleage"),
    ("c", "m", 0, "short01", 3, 1.78, 0.51, 0.5, 0.37),
]
for j, params in enumerate(roster):
    avatar(j, *params)
bpy.ops.file.pack_all()
bpy.ops.wm.save_as_mainfile(filepath=str(D / "Locals.blend"), compress=True)
