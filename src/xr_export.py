"""Intermediate Blender data for the offline lighting bake and WebXR runtime."""

import json

out = Path(os.environ["XR_CACHE"])
out.mkdir(exist_ok=True, parents=True)
bpy.context.view_layer.update()
actors = [o for o in S.objects if o.type == "ARMATURE"]
lights = []
for o in S.objects:
    if o.type == "LIGHT" and o.data.type != "SUN":
        lights.append([*o.location, *o.data.color, o.data.energy, getattr(o.data, "size", 0.4)])
palette = list(materials)


def readbuf(seq, prop, n, dt=np.float32):
    a = np.empty(len(seq) * n, dt)
    seq.foreach_get(prop, a)
    return a.reshape(-1, n)


def arraymesh(d):
    d.calc_loop_triangles()
    vs = readbuf(d.vertices, "co", 3)
    f = readbuf(d.loop_triangles, "vertices", 3, np.int32)
    slot = readbuf(d.loop_triangles, "material_index", 1, np.int32).ravel()
    return vs, f, slot


# Keep loops, quads and the palette associated with each connected component.
cache = {}
parts = []
for o in S.objects:
    if o.type != "MESH" or o.parent:
        continue
    d = o.data
    if d not in cache:
        p, f, i = arraymesh(d)
        idx = np.array([palette.index(m.name) for m in d.materials], np.int16)[i]
        smooth = readbuf(d.loop_triangles, "use_smooth", 1, np.bool_).ravel()
        normals = readbuf(d.vertices, "normal", 3)
        cache[d] = (p, f, idx, smooth, normals)
    p, f, i, smooth, normals = cache[d]
    mat4 = np.array(o.matrix_world, dtype=np.float32)
    xyz = p @ mat4[:3, :3].T + mat4[:3, 3]
    parts.append((xyz[f], i, smooth, (normals @ mat4[:3, :3].T)[f]))
np.savez(out / "scene.npz", **{k: np.concatenate(t) for k, t in zip(["p", "i", "s", "n"], zip(*parts))})
del parts, cache
print("Static scene complete", flush=True)
# One simplified skinned mesh per shared character design. Preserve UV seams and use
# the strongest two influences. Drivers, routes and gestures remain per actor.
chars = {}
cloth = []
images = []


def texture(m):
    if m.name in cloth:
        return cloth.index(m.name)
    cloth.append(m.name)
    im = next(n.image for n in m.node_tree.nodes if n.type == "TEX_IMAGE" and n.image)
    if im.name not in images:
        images.append(im.name)
        path = out / (f"skin{images.index(im.name)}.png")
        if im.packed_file:
            path.write_bytes(im.packed_file.data)
        else:
            im.save_render(str(path))
    hs = next(n for n in m.node_tree.nodes if n.type == "HUE_SAT")
    variants.append(
        [images.index(im.name), *[hs.inputs[x].default_value for x in ["Hue", "Saturation", "Value"]]]
    )
    return len(cloth) - 1


variants = []
chosen = {}
for actor in actors:
    body = next(c for c in actor.children if c.type == "MESH" and c.name.endswith("dressed"))
    chosen[body.data] = body
for body in chosen.values():
    body.modifiers.clear()
    dec = body.modifiers.new("Crowd LOD", "DECIMATE")
    dec.ratio = 0.129
    dec.use_collapse_triangulate = True
deps = bpy.context.evaluated_depsgraph_get()
for data, body in chosen.items():
    o = body.evaluated_get(deps)
    d = o.data
    who = len(chars)
    chars[data.name] = who
    p, f, i = arraymesh(d)
    normals = readbuf(d.vertices, "normal", 3)
    loops = readbuf(d.loop_triangles, "loops", 3, np.int32)
    uv = readbuf(d.uv_layers.active.data, "uv", 2)[loops.ravel()]
    slots = np.repeat(np.array([texture(m) for m in d.materials], np.int32)[i], 3)
    weights = np.zeros((len(p), 3))
    for v in d.vertices:
        w = sorted([(g.weight, g.group) for g in v.groups], reverse=True) + [(0, 0), (0, 0)]
        weights[v.index] = [w[0][1], w[1][1], w[0][0] / max(0.0001, w[0][0] + w[1][0])]
    tri = f.ravel()
    arr = np.c_[p[tri], normals[tri], uv, slots, weights[tri]].astype("f")
    np.save(out / (f"body{who}.npy"), arr)
    print("Rig", who, len(f), flush=True)


def keytrack(o, prop, ticks):
    fs = [o.animation_data.action.fcurves.find(prop, index=i) for i in range(3)]
    return [[round(f.evaluate(t), 5) for f in fs] for t in ticks]


people = []
for actor in actors:
    body = next(c for c in actor.children if c.type == "MESH" and c.name.endswith("dressed"))
    bones = [actor.data.bones[g.name] for g in body.vertex_groups]
    act = actor.animation_data.action
    duration = act.frame_range[1] - act.frame_range[0]
    steps = 16 if actor.parent else 8
    ticks = [1 + i * duration / steps for i in range(steps)]
    pose = []
    for b in bones:
        base = 'pose.bones["' + b.name + '"].'
        fs = [act.fcurves.find(base + "rotation_euler", index=i) for i in range(3)]
        pose.append(
            [[round(f.evaluate(t), 4) if f else 0 for f in fs] for t in ticks] if any(fs) else None
        )
    moves = act.fcurves.find('pose.bones["Pelvis"].location', index=0)
    route = None
    if actor.parent:
        a = actor.parent
        z = a.animation_data.action.fcurves.find("rotation_euler", index=2)
        ts = range(1, 962, 4)
        route = [
            [round(x, 4), round(y, 4), round(z.evaluate(t), 5)]
            for (x, y, _), t in zip(keytrack(a, "location", ts), ts)
        ]
    people.append(
        {
            "name": actor.name,
            "model": chars[body.data.name],
            "size": actor.scale.x,
            "base": list(actor.location),
            "yaw": actor.rotation_euler.z,
            "route": route,
            "joints": [[bones.index(b.parent) if b.parent else -1, *b.head_local] for b in bones],
            "rot": pose,
            "shift": keytrack(actor, 'pose.bones["Pelvis"].location', ticks) if moves else None,
            "steps": steps,
            "period": duration,
        }
    )


def surf(k):
    m = materials[k]
    b = m.node_tree.nodes["Principled BSDF"]
    return [
        k,
        *m.diffuse_color[:3],
        m.roughness,
        m.metallic,
        b.inputs["Emission Strength"].default_value,
    ]


(out / "meta.json").write_text(
    json.dumps(
        {
            "materials": list(map(surf, palette)),
            "labels": labels,
            "lights": lights,
            "people": people,
            "variants": variants,
            "images": images,
            "characters": len(chars),
        },
        separators=(",", ":"),
    )
)
print(len(labels), "labels", len(actors), "people", len(images), "images")
