"""Late morning. Rain on the street and worn surfaces under the canopy."""

section("17 | Rain • joinery, service lines and street detail")
random.seed(424)
mat("patinated copper", "527466", 0.55, 0.48, mottle=0.68, grain=9)
mat("tar", "393736", 0.83, mottle=0.52, grain=21)
mat("oak", "976842", 0.64, mottle=0.33, grain=19)
mat("lead", "766e65", 0.62, 0.71, mottle=0.5, grain=46)
mat("chipped enamel", "ddb97c", 0.61, 0.22, mottle=0.51, grain=19)

# Sheltered windows have a heavy wood sash and a pale putty line.
with frame((2.42, 8.56, 4.72), pi / 2):
    for i in range(5):
        x = (i - 2) * 3.44
        for z in [5.45, 2.51]:
            for side in [-1, 1]:
                box((x + side * 0.867, -0.071, z), (0.104, 0.194, 1.822), "oak", 0.007)
                box((x + side * 0.748, -0.123, z), (0.017, 0.014, 1.58), "chipped enamel")
            box((x, -0.08, z + 0.911), (1.93, 0.29, 0.123), "plaster", 0.01)
            for u in [-0.393, 0.393]:
                box((x + u, -0.093, z + 0.536), (0.022, 0.023, 0.621), "paint")
            box((x, -0.179, z - 0.92), (1.998, 0.44, 0.063), "lead")
    for j in range(61):
        box(((j - 30) * 0.28, -0.226, 6.813), (0.101, 0.209, 0.254), "sage")
    for v in [-8.17, 7.92]:
        cyl((v, -0.453, 3.533), 0.079, 6.959, "patinated copper", 14)
        for z in [1.5, 3.1, 4.7, 6.3]:
            cyl((v, -0.453, z), 0.098, 0.085, "tin")
    for x in [-5.158, -1.718, 1.718, 5.158]:
        box((x, -0.072, 3.275), (0.403, 0.155, 6.482), "plaster")
        box((x, -0.146, 6.36), (0.549, 0.297, 0.112), "sage")
        box((x, -0.146, 6.46), (0.623, 0.323, 0.11), "plaster")
    for j in range(3):
        box((0, -0.201, 7.1 + j * 0.135), (17.42, 0.523, 0.043), "lead")
# Low curb with expansion joints, catch-basins, tactile wear, and utility covers.
with frame(PIVOT, ANGLE):
    for j in range(38):
        x = j * 0.848 + 0.4
        box((x, 1.827, -0.018), (0.842, 0.211, 0.079), "granite", 0.009)
        if j % 7 == 2:
            box((x, 2.15, -0.024), (0.48, 0.374, 0.016), "iron")
            for i in range(10):
                box((x - 0.216 + 0.048 * i, 2.15, -0.01), (0.016, 0.363, 0.021), "lead")
    for x, y in [(12.29, 10.6), (28.7, 12.14), (30.88, 8.98)]:
        cyl((x, y, -0.023), 0.401, 0.017, "lead", 36)
        for r in [0.108, 0.274, 0.287, 0.362, 0.392]:
            ring((x, y, -0.014), r, 0.008, "tar", 36)
        for j in range(13):
            d = (j - 6) * 0.039
            box((x + d, y, -0.011), (0.011, 2 * math.sqrt(0.066 - d * d), 0.006), "iron")
    # Door lamps, tie rods and a festoon cable on the high wall beside Lower Pike.
    for j in range(8):
        x = 1.74 + 4 * j
        rod((x, -9.17, 4.34), (x, -8.36, 4.26), 0.034, "iron")
        rod((x, -9.19, 5.021), (x, -8.35, 4.263), 0.019, "iron")
        if j == 7:
            continue

        def cable(t, x=x):
            return (x + t * 4, -8.361, 4.26 - 1.52 * t * (1 - t))

        line([cable(i / 16) for i in range(17)], 0.015, "tar", 5)
        for i in range(5):
            a, b, c = cable(0.09 + 0.2 * i)
            cyl((a, b, c - 0.054), 0.043, 0.102, "iron")
            egg((a, b, c - 0.141), (0.05, 0.05, 0.071), "shade")
    # Cable conduits along the arcade glazing and riveted metal panels.
    for side in [-1, 1]:
        for j in range(57):
            x = 0.298 + j * 0.551
            rod((x, side * 1.779, 4.109), (x, side * 1.816, 4.109), 0.018, "lead")
        for z in [3.847, 3.893]:
            rod((0.45, side * 1.365, z), (31.467, side * 1.365, z), 0.024, "lead")
    for j in range(15):
        x = 1.11 + 2.11 * j
        rod((x, -9.19, 0.6), (x, -9.19, 3.838), 0.038, "patinated copper")
    # Neon transformer and weathered leads above the central walk.
    for i in range(3):
        box((-1.2 + i * 0.78, 0.45, 4.904), (0.62, 0.286, 0.385), "iron", 0.024)
        for j in range(6):
            box((-1.2 + i * 0.78, 0.294, 4.792 + j * 0.044), (0.466, 0.054, 0.015), "tin")
# Cross braces, joint hardware, drip rails and scattered leaves along the stalls.
for x in [-1.76, 1.76]:
    for y in range(4, 42, 5):
        for z in [3.786, 3.927]:
            box((x, y, z), (0.148, 4.995, 0.032), "lead")
        for j in range(3):
            a = y - 2.024 + j * 1.671
            box((x, a, 3.861), (0.201, 0.047, 0.193), "iron")
            rod((x - 0.105, a, 3.867), (x + 0.105, a, 3.867), 0.029, "tin")
for x, y, *_ in vendors:
    with frame((x, y, 0), pi / 2 if x < 0 else -pi / 2):
        for i in range(12):
            xx = (i - 5.5) * 0.38
            rod((xx, -0.76, 0.548), (xx, -0.795, 0.548), 0.014, "tin")
        for j in range(RI(1, 6)):
            xx = U(-2, 2)
            with frame((xx, U(-1.122, -0.864), 0.014), U(0, tau), pi * 0.5):
                leaf((0, 0, 0), 0.021, 0.076, 0, 0, pick(["harvest", "green", "gold"]))
# Vary both the reflective lobe and albedo independently. Preserve normal maps.
wet = {"cobbles", "clinker", "granite", "cement"}
grainy = {
    "oak",
    "maple",
    "paint",
    "sage",
    "fir",
    "cream",
    "white",
    "paper",
    "plaster",
    "ink",
    "iron",
    "tin",
    "brass",
    "dark",
    "kelp",
    "tar",
    "lead",
    "chipped enamel",
    "canvas",
    "pack",
    "bronze",
    "patinated copper",
    "slate",
}
for k, m in materials.items():
    isfruit = any(k.startswith(f[0]) for f in fruits)
    if (
        k not in wet | grainy | set(tiles) | {"windows", "sky glass", "ice", "salmon", "scales", "crab"}
        and not isfruit
    ):
        continue
    nodes = m.node_tree.nodes
    connect = m.node_tree.links.new
    bs = nodes["Principled BSDF"]

    def fx(t, x, y, nodes=nodes):
        a = nodes.new("ShaderNode" + t)
        a.location = (x, y)
        return a

    co = fx("TexCoord", -1500, -825)
    noise = fx("TexNoise", -1250, -757)
    connect(co.outputs["Object"], noise.inputs[0])
    noise.inputs["Scale"].default_value = 1.62 if k in wet else 3.86 if not isfruit else 117
    noise.inputs["Detail"].default_value = 7
    noise.inputs["Roughness"].default_value = 0.71
    rough = fx("MapRange", -415, -678)
    connect(noise.outputs[0], rough.inputs[0])
    lo, hi = (
        (0.269, 0.688)
        if k == "clinker"
        else (0.117, 0.515)
        if k in wet
        else (0.153, 0.383)
        if k == "tiles"
        else (max(0.081, m.roughness - 0.149), min(0.96, m.roughness + 0.182))
    )
    rough.inputs[1].default_value = 0.344
    rough.inputs[2].default_value = 0.623
    rough.inputs[3].default_value = lo
    rough.inputs[4].default_value = hi
    connect(rough.outputs[0], bs.inputs["Roughness"])
    if k in wet or k == "tiles":
        bs.inputs["Coat Weight"].default_value = 0.158 if k in wet else 0.083
        connect(rough.outputs[0], bs.inputs["Coat Roughness"])
    tone = fx("MixRGB", -80, 605)
    tone.blend_type = "MULTIPLY"
    tone.inputs[0].default_value = 0.61 if not isfruit else 0.41
    base = bs.inputs["Base Color"]
    if base.is_linked:
        connect(base.links[0].from_socket, tone.inputs[1])
    else:
        tone.inputs[1].default_value = base.default_value
    color = fx("ValToRGB", -608, -1002)
    for p, c in zip(color.color_ramp.elements, [0.347, 1.18]):
        p.position = 0.339 if c < 1 else 0.651
        p.color = (c, c * 0.983, c * 0.96, 1)
    connect(noise.outputs[0], color.inputs[0])
    connect(color.outputs[0], tone.inputs[2])
    connect(tone.outputs[0], base)
    fine = fx("TexNoise", -984, -1260)
    fine.inputs["Scale"].default_value = 497 if isfruit else 145
    fine.inputs["Detail"].default_value = 3
    connect(co.outputs["Object"], fine.inputs[0])
    bumpnode = fx("Bump", -69, -973)
    normal = bs.inputs["Normal"]
    if normal.is_linked:
        connect(normal.links[0].from_socket, bumpnode.inputs["Normal"])
    connect(fine.outputs[0], bumpnode.inputs["Height"])
    bumpnode.inputs["Strength"].default_value = 0.295
    bumpnode.inputs["Distance"].default_value = 0.00053 if isfruit else 0.0016
    connect(bumpnode.outputs[0], normal)
    if isfruit or k in ["salmon", "crab"]:
        bs.inputs["Subsurface Weight"].default_value = 0.063
        bs.inputs["Subsurface Scale"].default_value = 0.0037
    bs.location = (172, 302)
    nodes.get("Material Output").location = (522, 352)
for m in bpy.data.materials:
    if not m.use_nodes or "skin" not in m.name:
        continue
    bs = m.node_tree.nodes.get("Principled BSDF")
    if bs:
        bs.inputs["Subsurface Weight"].default_value = 0.176
        bs.inputs["Subsurface Scale"].default_value = 0.003
        bs.inputs["Roughness"].default_value = 0.424
for o in S.objects:
    if o.type == "LIGHT" and o.data.type == "AREA":
        o.data.energy *= 0.81
# Cloud break from across the street.
light((28, 22, 19), 1.51, 0.105, "ffe4cc", (0, 0, 0), "Sun • side light", "SUN")
world.node_tree.nodes["Background"].inputs[1].default_value = 0.666
