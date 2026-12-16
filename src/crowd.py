"""Rigged vendors, customers and foot traffic. All motion is on native Blender actions."""

with bpy.data.libraries.load(str(AS / "Locals.blend"), link=False) as (data, to):
    to.objects = data.objects
rigs = {int(o.name.split()[1]): o for o in to.objects if o.type == "ARMATURE"}
bodies = {o.parent: o for o in to.objects if o.type == "MESH"}
# Separate the sewn trouser islands from the shirts before shifting fabric colours.
for guy, rig in rigs.items():
    m = bodies[rig].data
    # The tall sock meshes on the casual shoes otherwise intersect trouser cuffs.
    if "shoes03" not in m.materials[1].name:
        import bmesh

        bm = bmesh.new()
        bm.from_mesh(m)
        hidden = [
            face
            for face in bm.faces
            if face.material_index == 1 and all(v.co.z > 0.117 for v in face.verts)
        ]
        bmesh.ops.delete(bm, geom=hidden, context="FACES")
        bm.to_mesh(m)
        bm.free()
    if guy in [0, 13]:
        continue
    if guy in [7, 11]:
        h = next(n for n in m.materials[0].node_tree.nodes if n.type == "HUE_SAT")
        h.inputs["Hue"].default_value = 0.47 if guy == 7 else 0.53
        h.inputs["Value"].default_value = 0.53
        continue
    rootmap = list(range(len(m.vertices)))

    def root(i, rootmap=rootmap):
        while i != rootmap[i]:
            rootmap[i] = rootmap[rootmap[i]]
            i = rootmap[i]
        return i

    for e in m.edges:
        rootmap[root(e.vertices[0])] = root(e.vertices[1])
    hems = {root(v.index) for v in m.vertices if v.co.z < 0.25}
    ind = len(m.materials)
    denim = m.materials[0].copy()
    denim.name = "Denim • " + str(guy)
    denim.diffuse_color = (0.035, 0.065, 0.1, 1)
    h = next(n for n in denim.node_tree.nodes if n.type == "HUE_SAT")
    h.inputs["Hue"].default_value = 0.50
    h.inputs["Saturation"].default_value = 0.55
    h.inputs["Value"].default_value = [0.28, 0.55, 0.18, 0.37, 0.74][guy % 5]
    m.materials.append(denim)
    for f in m.polygons:
        if f.material_index == 0 and root(f.vertices[0]) in hems:
            f.material_index = ind
    m.materials[0] = m.materials[0].copy()
    m.materials[0].diffuse_color = (
        *rgb(["922c27", "ca7b47", "4b5b64", "788fa0", "183438"][guy % 5]),
        1,
    )
    if guy == 6:
        next(n for n in m.materials[0].node_tree.nodes if n.type == "HUE_SAT").inputs[
            "Hue"
        ].default_value = 0.02
with model("Waxed canvas • day pack"):
    egg((0, 0, 0), (0.173, 0.116, 0.236), "ink", 18, 10)
    egg((0, 0.068, -0.047), (0.156, 0.091, 0.135), "sage", 16, 10)
    box((0, 0.16, -0.023), (0.23, 0.011, 0.018), "ink")
    box((0, 0.16, -0.064), (0.062, 0.011, 0.04), "pack")
    line(
        [(-0.057, 0.005, 0.19), (-0.05, 0, 0.27), (0.05, 0, 0.27), (0.057, 0.005, 0.19)], 0.014, "iron"
    )
    for s in [-1, 1]:
        line(
            [
                (s * 0.1, 0, 0.15),
                (s * 0.123, -0.096, 0.241),
                (s * 0.111, -0.21, 0.26),
                (s * 0.122, -0.311, 0.197),
                (s * 0.15, -0.34, 0.058),
                (s * 0.186, -0.215, -0.114),
                (s * 0.132, 0, -0.128),
            ],
            0.024,
            "ink",
        )
with model("Twine • grocery bag"):
    for s in [-1, 1]:
        box((0, s * 0.14, -0.247), (0.145, 0.005, 0.293), "paper")
        box((s * 0.073, 0, -0.247), (0.005, 0.29, 0.293), "pack")
        box((s * 0.076, 0, -0.241), (0.005, 0.228, 0.095), "fir")
        line(
            [
                (s * 0.066, -0.065, -0.134),
                (s * 0.021, -0.058, -0.026),
                (s * 0.021, 0, 0),
                (s * 0.021, 0.051, -0.021),
                (s * 0.066, 0.066, -0.134),
            ],
            0.006,
            "cream",
        )
    box((0, 0, -0.383), (0.145, 0.29, 0.014), "paper")
    for j in range(6):
        leaf((0, 0.02, -0.179), 0.034, 0.23, U(0, tau), U(0.06, 0.6))
for k in ["blue", "bordeaux", "fir", "ink"]:
    with model("Peak cap • " + k):
        egg((0, 0, 0), (0.101, 0.117, 0.071), k, 20, 9)
        egg((0, -0.112, -0.016), (0.091, 0.09, 0.011), k, 16, 7, (0.11, 0, 0))
        egg((0, -0.109, 0.018), (0.021, 0.005, 0.021), "butter", 10, 5)
        cyl((0, 0, 0.07), 0.009, 0.008, k, 8)


def wear(actor, modelname, joint, location, size=1):
    obj = place(modelname, location, scale=size)
    obj.parent = actor
    obj.parent_type = "BONE"
    obj.parent_bone = joint
    obj.matrix_parent_inverse = Matrix.Translation(-actor.data.bones[joint].tail_local)


def person(i, label, x, y, angle, size=1, z=0.017):
    asset = rigs[i]
    mesh = bodies[asset].copy()
    actor = asset.copy()
    current.objects.link(actor)
    current.objects.link(mesh)
    mesh.parent = actor
    mesh.modifiers["Gait"].object = actor
    actor.name = label
    mesh.name = label + " • dressed"
    actor.location = (x, y, z)
    actor.rotation_euler.z = angle
    actor.scale = (size,) * 3
    actor.show_in_front = False
    actor.data.display_type = "WIRE"
    actor.hide_set(True)
    head = actor.data.bones["Head"].head_local
    if (i in [0, 2, 4, 5, 7, 8, 11, 13]) and (
        label.startswith(("Seller", "Fishmonger")) or i in [4, 11]
    ):
        wear(
            actor,
            "Peak cap • " + pick(["bordeaux", "blue", "fir", "ink"]),
            "Head",
            head + V((0, -0.014, 0.17)),
            1.08,
        )
    if label.startswith(("Walker", "Browser")) and i in [4, 6, 7]:
        wear(actor, "Waxed canvas • day pack", "Chest", head + V((0, 0.21, -0.225)), 0.93)
    if label.startswith("Browser") and i in [2, 3, 5, 7, 12]:
        hand = actor.data.bones["Hand.R"].head_local
        wear(actor, "Twine • grocery bag", "Hand.R", hand + V((-0.043, -0.058, -0.067)), 0.93)
    return actor


def key(rig, body, pose, t):
    p = rig.pose.bones[body]
    p.rotation_mode = "XYZ"
    p.rotation_euler = tuple(map(rad, pose))
    p.keyframe_insert(data_path="rotation_euler", frame=t, group=body)


def bob(rig, motion, t):
    p = rig.pose.bones["Pelvis"]
    p.location = motion
    p.keyframe_insert(data_path="location", frame=t, group="Pelvis")


def loop(rig, mode="REPEAT"):
    for curve in rig.animation_data.action.fcurves:
        m = curve.modifiers.new("CYCLES")
        m.mode_after = mode
        m.mode_before = mode


def idle(actor, task=False, carry=False):
    period = pick([96, 120, 160, 192, 240])
    offset = U(0, tau)
    lr = pick([-1, 1])
    tilt = U(-8, 9)
    for f in range(9):
        t = 1 + period * f / 8
        a = tau * f / 8 + offset
        wave = sin(a)
        bend = (0.5 + 0.5 * cos(a)) if task else 0
        key(actor, "Chest", (3 + 6 * bend, 1.6 * wave, tilt + 4 * wave), t)
        key(actor, "Head", (1 + 5 * bend + 6 * sin(2 * a), 3 * wave, 15 * lr * cos(a) + 3), t)
        for side, sign in [(".L", 1), (".R", -1)]:
            act = (0.5 + 0.5 * sign * wave) if task else 0
            key(actor, "Thigh" + side, (-3 if sign == 1 else 4, 4 * sign, 0), t)
            key(
                actor,
                "Arm" + side,
                (-6 - 24 * act + wave * 2, sign * (26 - 8 * act), -sign * 14 * act),
                t,
            )
            key(
                actor,
                "Forearm" + side,
                (14 - 38 * act - 4 * wave - 32 * (carry and sign == 1), -8 * sign, -9 * sign),
                t,
            )
            key(actor, "Hand" + side, (5 + act * 9, 0, 8 * sign), t)
        bob(actor, (0.013 * wave, 0, 0.003 * cos(a)), t)
    loop(actor)


def gait(actor, strides, offset):
    period = 960 / strides
    for j in range(17):
        t = 1 + j * period / 16
        a = tau * j / 16 + offset
        # Compress at double support and swing the opposite arm forward.
        bob(actor, (0.024 * sin(a), 0, -0.024 - 0.017 * cos(2 * a)), t)
        key(actor, "Pelvis", (0, 0, 3.7 * cos(a)), t)
        key(actor, "Chest", (4, 1.4 * sin(a), -8 * cos(a)), t)
        key(actor, "Head", (1.5 * cos(2 * a), -1.4 * sin(a), 3 * cos(a)), t)
        for side, sign in [(".L", 1), (".R", -1)]:
            phase = a if sign == 1 else a + pi
            hip = -17.8 * cos(phase) - 4.2
            knee = 5 + 33 * max(-sin(phase + 0.37), 0) ** 2
            key(actor, "Thigh" + side, (hip, 5.68 * sign, 0), t)
            key(actor, "Calf" + side, (knee, 0, 0), t)
            key(actor, "Foot" + side, (-hip - knee + 13 * max(0, -sin(phase + 0.44)), 0, 2 * sign), t)
            key(actor, "Arm" + side, (15 * cos(phase) - 6, 26 * sign, 2 * sign), t)
            key(actor, "Forearm" + side, (12 + 6 * cos(phase), 0, -4 * sign), t)
    loop(actor)


def circuit(i, index, x, y0, y1, r, progress, strides=38, z=0.013):
    # Closed path consisting of two straight lanes joined by half circles
    actor = person(i, f"Walker {index:02d}", 0, 0, 0, U(0.965, 1.034), z)
    anchor = link(f"Route {index:02d}", None)
    anchor.empty_display_size = 0.07
    actor.parent = anchor
    gait(actor, strides, U(0, tau))
    length = y1 - y0
    arc = pi * r
    total = 2 * (length + arc)
    for frame_no in range(0, 961, 4):
        dist = (progress + frame_no / 960) * total
        rev = math.floor(dist / total)
        d = dist % total
        if d < length:
            X, Y, turn = r, y0 + d, 0
        elif d < length + arc:
            a = (d - length) / r
            X, Y, turn = r * cos(a), y1 + r * sin(a), a
        elif d < 2 * length + arc:
            X, Y, turn = -r, y1 - (d - length - arc), pi
        else:
            a = pi + (d - 2 * length - arc) / r
            X, Y, turn = r * cos(a), y0 + r * sin(a), a
        anchor.location = (X + x, Y, 0)
        anchor.rotation_euler.z = pi + turn + rev * tau
        for field in ("rotation_euler", "location"):
            anchor.keyframe_insert(data_path=field, frame=frame_no + 1)
    for fc in anchor.animation_data.action.fcurves:
        for k in fc.keyframe_points:
            k.interpolation = "LINEAR"
    loop(anchor, "REPEAT_OFFSET")


section("07 | Merchants • counter service")
for j, (x, y, title, *_) in enumerate(vendors):
    # stand just behind the high edge of the sloping counter
    pos = y + [-0.79, 0.24, 0.7, 0.10, 0.4][j % 5]
    a = person(
        [0, 3, 13, 1, 8, 6, 2, 12, 9, 5, 6, 0, 7, 1, 3][j],
        "Seller • " + title,
        -3.73 if x < 0 else 3.73,
        pos,
        (pi / 2 if x < 0 else -pi / 2) + U(-0.16, 0.16),
    )
    idle(a, True)
idle(person(2, "Fishmonger • packing", -3.73, -1.54, pi / 2 + 0.23), True)
section("08 | Browsing • market regulars")
for j, (i, x, y, angle) in enumerate(
    [
        (7, -0.94, -3.93, -1.91),
        (12, -0.92, -1.22, -1.4),
        (3, 3.22, -1.83, 0.3),
        (5, 4.76, 0.62, -1.32),
        (4, -1.34, 5.7, -1.32),
        (11, -1.33, 11.46, -1.59),
        (9, 1.33, 12.02, 1.83),
        (2, -1.38, 16.36, -1.42),
        (11, 1.37, 19.27, 1.24),
        (3, -1.4, 22.04, -1.38),
        (1, 1.31, 29.07, 1.18),
        (5, -1.32, 33.84, -1.82),
        (6, 1.38, 35.12, 1.35),
        (9, 6.08, 8.04, -1.04),
        (10, 6.23, 7.31, -1.93),
        (11, 4.82, -5.43, -1.21),
        (6, 13.57, 3.77, 2.74),
        (5, 12.83, 4.1, 1.49),
        (3, 6.09, 14, -1.31),
        (8, 4.44, 26.72, 2.51),
    ]
):
    idle(person(i, f"Browser {j:02d}", x, y, angle, U(0.946, 1.054)), False, j % 2 == 0)
section("09 | Shopping • walking loops")
for j, (i, t) in enumerate(
    zip([4, 6, 11, 8, 7, 3, 9, 10], [0.016, 0.165, 0.265, 0.405, 0.594, 0.68, 0.754, 0.911])
):
    circuit(i, j, 0, 4.08, 25.42, 0.565, t)
for j, i in enumerate([12, 4, 2, 11, 6, 8, 3, 5, 9, 10]):
    circuit(
        i,
        j + 8,
        9.38,
        1.97,
        24.1,
        1.24,
        [0.028, 0.123, 0.225, 0.327, 0.416, 0.524, 0.677, 0.742, 0.784, 0.935][j],
        40,
        -0.01,
    )
for j, i in enumerate([5, 7, 1, 2]):
    circuit(i, j + 18, 0, 27.3, 39.8, 0.54, 0.25 * j + 0.081, 26)
