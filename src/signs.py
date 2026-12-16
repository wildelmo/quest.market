from mathutils.geometry import tessellate_polygon

section("04 | Public Market Center • neon & clock")
# Reconstructed from the straight-on clock photo and the oblique view by LaSalle.
# All distances in each glyph are in hundredths of the cap height, +Z up.
# Each pair is a corner. Six numbers give two control points and a cubic endpoint.
# The three columns hold perimeter, cutouts and the glass tube runs.
bowl = "0,0 0,100 17,100 73,100,73,24,17,24 16,24 16,0"
counter = "16,40 51,40,51,84,16,84"
loop = "8,6 8,92 17,92 62,92,62,32,17,32 8,32"
glyphs = {
    "P": (bowl, [counter], [loop]),
    "U": (
        "0,100 0,29 0,-12,60,-12,60,29 60,100 44,100 44,29 44,9,16,9,16,29 16,100",
        [],
        ["8,94 8,29 8,-1,52,-1,52,29 52,94"],
    ),
    "B": (
        "0,0 0,100 18,100 42,100,52,76,41,58 70,48,62,0,27,0",
        ["16,61 20,61 36,61,36,84,18,84 16,84", "16,16 27,16 49,16,49,46,27,46 16,46"],
        ["8,53 8,92 18,92 45,92,45,53,20,53 8,53 8,8 27,8 60,8,60,53,27,53 20,53"],
    ),
    "L": ("0,100 0,0 50,0 50,16 16,16 16,100", [], ["8,94 8,8 44,8"]),
    "I": ("0,0 0,100 16,100 16,0", [], ["8,94 8,6"]),
    "C": (
        "64,98 28,109,0,84,0,50 0,16,28,-9,64,2 64,19 38,8,16,25,16,50 16,75,38,92,64,81",
        [],
        ["58,91 29,98,8,76,8,50 8,24,29,2,58,9"],
    ),
    "M": (
        "0,0 0,100 16,100 35,50 54,100 70,100 70,0 55,0 55,59 35,8 15,59 15,0",
        [],
        ["7.5,6 7.5,92 10,92 35,29 60,92 62.5,92 62.5,6"],
    ),
    "A": (
        "0,0 26,100 43,100 69,0 53,0 49,16 20,16 16,0",
        ["24,31 45,31 34.5,73"],
        ["8,5 32,92 37,92 61,5", "13,23.5 56,23.5"],
    ),
    "R": (
        "0,0 0,100 17,100 60,100,74,50,41,30 58,0 40,0 26,25 16,24 16,0",
        [counter],
        [loop, "30,34 48,6"],
    ),
    "K": (
        "0,0 0,100 15,100 15,56 45,100 63,100 36,60 63,0 46,0 26,45 15,29 15,0",
        [],
        ["7.5,6 7.5,94", "8,32 51,94", "28,57 52,6"],
    ),
    "E": (
        "0,0 0,100 49,100 49,84 16,84 16,58 48,58 48,42 16,42 16,16 49,16 49,0",
        [],
        ["43,92 8,92 8,8 43,8", "8,50 42,50"],
    ),
    "T": ("0,100 62,100 62,84 39,84 39,0 23,0 23,84 0,84", [], ["6,92 56,92", "31,92 31,6"]),
    "N": (
        "0,0 0,100 16,100 45,37 45,100 60,100 60,0 44,0 15,63 15,0",
        [],
        ["7.5,6 7.5,92 11,92 49,8 52.5,8 52.5,94"],
    ),
    "F": (
        "0,0 0,100 49,100 49,84 16,84 16,58 46,58 46,42 16,42 16,0",
        [],
        ["43,92 8,92 8,6", "8,50 40,50"],
    ),
    "S": (
        "54,94 30,110,1,97,1,73 1,44,44,45,44,27 44,12,23,11,1,23 1,6 32,-10,60,3,60,28 60,58,17,57,17,73 17,86,35,90,54,77",
        [],
        ["49,88 29,100,9,91,9,73 9,50,52,51,52,27 52,9,32,1,7,13"],
    ),
}


def curve_points(path):
    result = []
    for command in path.split():
        args = [float(v) for v in command.split(",")]
        if len(args) == 2:
            result.append(V(args))
            continue
        a, b, c, d = result[-1], V(args[:2]), V(args[2:4]), V(args[4:])
        steps = 10 if XR_BUILD else 24
        for j in range(1, steps + 1):
            t = j / steps
            s = 1 - t
            result.append(s**3 * a + 3 * s * s * t * b + 3 * s * t * t * c + t**3 * d)
    return result


def channel_letter(letter, x, y, z, width, height, depth):
    perimeter, holes, runs = glyphs[letter]
    outline = curve_points(perimeter)
    scale = width / max(p.x for p in outline), height / 100

    def scaled(pts):
        return [V((x + p.x * scale[0], z + p.y * scale[1])) for p in pts]

    # A single perforated, flat red face with separate folded metal returns.
    # Concave corners and the two holes in B survive the WebXR triangulation.
    loops = [scaled(outline)] + [scaled(curve_points(path)) for path in holes]
    points = [p for contour in loops for p in contour]
    front = [wp((a, y, b)) for a, b in points]
    back = [wp((a, y + depth, b)) for a, b in points]
    faces = []
    for i, j, k in tessellate_polygon(loops):
        if (points[j] - points[i]).cross(points[k] - points[i]) < 0:
            j, k = k, j
        faces.append((i, j, k))
    buf().add(front, faces, "Clock sign enamel")
    buf().add(back, [(k, j, i) for i, j, k in faces], "Clock sign return")
    for index, contour in enumerate(loops):
        edges = list(pairwise(contour + contour[:1]))
        if (sum(p.cross(q) for p, q in edges) < 0) != bool(index):
            edges = [(q, p) for p, q in edges]
        for (a, b), (c, d) in edges:
            poly([(a, y, b), (a, y + depth, b), (c, y + depth, d), (c, y, d)], "Clock sign return")

    # The thin hot line sits proud of the red face. Use one ribbon per run in
    # stereo, and round glass with a metal fixing at either end in Cycles.
    for run in runs:
        pts = scaled(curve_points(run))
        r = height * 0.0105
        if not XR_BUILD:
            line([(a, y - r, b) for a, b in pts], r, "Clock sign tube", 8)
            for a, b in (pts[0], pts[-1]):
                rod((a, y, b), (a, y - 1.8 * r, b), 1.23 * r, "ruby", 10)
            continue
        normals = [(b - a).normalized() for a, b in pairwise(pts)]
        normals = [V((-t.y, t.x)) for t in normals]
        stripe = []
        for p, n, m in zip(pts, normals[:1] + normals, normals + normals[-1:]):
            offset = 1.22 * r * (n + m) / max(0.24, 1 + n.dot(m))
            stripe.extend(wp((a, y - 1.6 * r, b)) for a, b in [p + offset, p - offset])
        buf().add(
            stripe, [(j, j + 1, j + 3, j + 2) for j in range(0, len(stripe) - 2, 2)], "Clock sign tube"
        )


mat("Clock sign enamel", "cc081e", 0.33, 0.09, 0.45)
mat("Clock sign return", "771121", 0.42, 0.27)
mat("Clock sign tube", "ff4336", 0.2, 0, 3.1)
mat("Clock sign steel", "344044", 0.55, 0.5)
mat("Clock sign face", "f3f4ee", 0.43, 0, 0.31)
mat("Clock sign ink", "980817", 0.41, 0.1, 0.13)


# Limit glare reflected from the broad street skylight on the painted faces.
for painted in ["Clock sign enamel", "Clock sign ink"]:
    shader = materials[painted].node_tree.nodes["Principled BSDF"]
    shader.inputs["Specular IOR Level"].default_value = 0.13


def clock_dial():
    # Radial profile of the black rim, pale outer dial and dished center.
    # The normal rod primitive is capped at 14 segments on Quest.
    profile = [
        (0, 1.04),
        (1.17, 1.04),
        (1.17, 0.565),
        (1.107, 0.543),
        (0.698, 0.543),
        (0.67, 0.568),
        (0, 0.60),
    ]
    for j, ((r, y), (s, v)) in enumerate(pairwise(profile)):
        pts = circle(72 if XR_BUILD else 144)
        for (c, d), (a, b) in pairwise(pts + pts[:1]):
            edge = [(a * r, y, b * r), (c * r, y, d * r), (c * s, v, d * s), (a * s, v, b * s)]
            if not r:
                edge = edge[1:]
            if not s:
                edge = edge[:-1]
            poly(edge[::-1], "Clock sign steel" if j < 3 else "Clock sign face")
    for i in range(60):
        a = i * tau / 60
        with frame(ry=a):
            poly(
                [
                    (x, 0.532, z)
                    for x, z in [(-0.012, 1.107), (0.012, 1.107), (0.012, 1.17), (-0.012, 1.17)]
                ],
                "Clock sign face",
            )
        if i % 5 == 0:
            label(
                str(i // 5 or 12),
                (0.925 * sin(a), 0.521, 0.925 * cos(a)),
                0.146 if 0 < i < 50 else 0.245,
                0.209,
                "Clock sign ink",
                "bold",
            )
    # Set both hands to the same time, 1:47.
    for a, r, y in [(tau * (1 + 47 / 60) / 12, 0.64, 0.479), (tau * 47 / 60, 0.93, 0.421)]:
        with frame(ry=a):
            beam((0, y, -0.31), (0, y, r - 0.04), 0.047, "Clock sign ink", 0.123)
            rod((0, y, r - 0.048), (0, y, r + 0.044), 0.070, "Clock sign ink", 12, 0.01)
            rod((0, y - 0.034, -0.25), (0, y - 0.034, r - 0.064), 0.014, "Clock sign enamel")
    rod((0, 0.337, 0), (0, 0.609, 0), 0.122, "Clock sign ink", 32)
    rod((0, 0.314, 0), (0, 0.34, 0), 0.056, "Clock sign enamel", 24)


with frame((6.9, -0.30, 0), pi / 2 - 0.274):
    steel = "Clock sign steel"
    # Three principal uprights with rear stays and a single crossed pair of ties.
    # The cross rails coincide with the shoulders and baselines of the letters.
    for x in [-8.16, -3.66, -0.44]:
        box((x, 1, 7.872), (0.076, 0.092, 6.376), steel)
        beam((x, 1, 11.023), (x, 3.51, 4.729), 0.065, steel)
        beam((x, 1, 7.817), (x, 2.61, 4.729), 0.042, steel)
        for z in [6.02, 7.84, 10.10]:
            beam((x, 0.99, z), (x, 1.52, z), 0.046, steel)
    for z, t in [
        (4.99, 0.072),
        (5.96, 0.04),
        (6.73, 0.019),
        (7.84, 0.072),
        (9.16, 0.026),
        (10.10, 0.041),
        (11.02, 0.074),
    ]:
        box((-4.27, 0.934, z), (8.51, 0.065, t), steel)
    for left, right in [(-8.16, -0.44), (-0.44, -8.16)]:
        beam((left, 1.037, 11.02), (right, 1.037, 5.88), 0.021, steel)
    for x in [-7.23, -5.41, -2.41, -1.75]:
        box((x, 0.974, 8.471), (0.017, 0.021, 5.1), steel)
    # Ladder belongs to the right post. Anchor both rails to the actual frame.
    for x in [-0.77, -0.445]:
        box((x, 1.072, 7.874), (0.029, 0.043, 6.35), steel)
    for i in range(24):
        box((-0.607, 1.049, 4.96 + i * 0.257), (0.333, 0.041, 0.024), steel)
    flush("Roof sign | steelwork")

    # Fit the three unequal rows in one elevation. Left offsets, widths,
    # cap heights and baselines share a single grid with the dial.
    unit = 0.017
    for word, baseline, caps, spans in [
        ("PUBLIC", 126, 80, [(267, 47), (332, 48), (400, 49), (466, 40), (518, 13), (548, 53)]),
        ("MARKET", 251, 91, [(170, 59), (242, 54), (309, 48), (379, 50), (447, 40), (497, 53)]),
        ("CENTER", 364, 81, [(247, 54), (321, 40), (381, 49), (445, 53), (513, 39), (571, 46)]),
    ]:
        for char, (left, width) in zip(word, spans, strict=True):
            channel_letter(
                char,
                (left - 675) * unit,
                0.716,
                5.916 + (364 - baseline) * unit,
                width * unit,
                caps * unit,
                0.188,
            )
        flush("Roof sign | " + word)
    with frame(((623 - 675) * unit, 0, 5.916 + (364 - 203) * unit)):
        clock_dial()
    flush("Roof sign | dial and hands")


def farmers_market():
    widths = {
        "F": 0.39,
        "A": 0.52,
        "R": 0.47,
        "M": 0.58,
        "E": 0.396,
        "S": 0.441,
        "K": 0.481,
        "T": 0.491,
        " ": 0.329,
    }
    text = "FARMERS MARKET"
    gap = (7.94 - sum(widths[ch] for ch in text)) / (len(text) - 1)
    x = 4.45 - 7.94 / 2
    for ch in text:
        if ch != " ":
            channel_letter(ch, x, -0.826, 4.067, widths[ch], 0.703, 0.078)
        x += widths[ch] + gap


with frame((5.63, 0, 0), pi / 2):
    for x in [0, 4.45, 8.9]:
        box((x, -0.23, 2.13), (0.31, 0.5, 4.26), "sage", 0.014)
        for i in range(6):
            box((x - 0.14 + i * 0.055, -0.497, 2.10), (0.022, 0.048, 4.2), "fir")
        for z, w, h in [(0.25, 0.43, 0.5), (3.42, 0.43, 0.13), (3.61, 0.52, 0.19)]:
            box((x, -0.23, z), (w, 0.61, h), "fir", 0.012)
        box((x, -0.55, 1.67), (0.27, 0.022, 0.385), "white")
        label("NO", (x, -0.572, 1.771), 0.14, 0.074, "red", "bold")
        label("STOPPING", (x, -0.572, 1.68), 0.25, 0.045, "red", "bold")
        label("ANY TIME", (x, -0.572, 1.58), 0.22, 0.05, "red", "sans")
    box((4.45, -0.32, 4.42), (9.31, 0.72, 1.46), "fir", 0.035)
    box((4.45, -0.71, 4.42), (8.69, 0.077, 1.085), "shade", 0.018)
    for x in (-0.04, 8.95):
        for i in range(8):
            box((x - 0.134 + 0.038 * i, -0.74, 4.4), (0.022, 0.052, 1.57), "sage")
        box((x, -0.77, 4.95), (0.35, 0.063, 0.49), "paint", 0.025)
        label("*", (x, -0.82, 4.98), 0.21, 0.21, "cream", "roman")
    farmers_market()
    for z in [3.83, 5.035]:
        rod((0.095, -0.77, z), (8.78, -0.77, z), 0.013, "neon")
    for x in [0.53, 1.62, 2.71, 3.8, 4.89, 5.98, 7.07, 8.16]:
        egg((x, -0.41, 3.65), (0.051, 0.051, 0.064), "bulb")
    box((8.6, 3.09, 12.65), (16.3, 0.225, 0.99), "fir")
    label("MEET THE PRODUCER", (8.57, 2.95, 12.65), 14.76, 0.655, "cream", "deco")
    for x in [-6, -2]:
        light((x, 0.19, 6.8), 4, 1, "ff3925", (x, 1, 7), "Neon spill")
# Rachel, the bronze piggy bank. Nose faces the street.
section("05 | Rachel • bronze")
with frame((3.51, -0.66, 0), -0.38):
    egg((-0.15, 0, 0.544), (0.67, 0.308, 0.358), "bronze", 28, 16)
    egg((0.402, 0, 0.544), (0.37, 0.289, 0.316), "bronze", 24, 16, (0, 0.26, 0))
    egg((0.671, 0, 0.446), (0.231, 0.184, 0.165), "bronze", 24, 12)
    rod((0.811, 0, 0.427), (0.903, 0, 0.439), 0.14, "bronze", 24, 0.119)
    for s in [-1, 1]:
        egg((0.904, s * 0.047, 0.46), (0.014, 0.022, 0.032), "iron")
        egg((0.59, s * 0.229, 0.615), (0.035, 0.02, 0.027), "iron")
        egg((0.402, s * 0.24, 0.74), (0.15, 0.074, 0.175), "bronze", 16, 10, (s * 0.65, -0.26, 0))
        egg((0.435, s * 0.301, 0.729), (0.093, 0.036, 0.12), "patina", 12, 7, (s * 0.65, -0.26, 0))
        for x in [-0.57, 0.253]:
            egg((x, s * 0.187, 0.361), (0.139, 0.104, 0.223), "bronze", 16, 10)
            rod((x + 0.054 * s, s * 0.18, 0.038), (x, s * 0.189, 0.392), 0.068, "bronze", 12, 0.109)
            egg((x + 0.047 * s + 0.028, s * 0.18, 0.05), (0.098, 0.083, 0.048), "bronze", 12, 6)
    line(
        [
            (-0.738 - 0.036 * i / 21, 0.083 * cos(i * 0.32), 0.56 + 0.088 * sin(i * 0.32))
            for i in range(22)
        ],
        0.021,
        "bronze",
    )
    box((-0.08, 0, 0.902), (0.123, 0.017, 0.006), "iron")
    box((0, 0, 0.012), (1.83, 0.863, 0.024), "iron", 0.012)
    label("RACHEL", (0, -0.43, 0.046), 0.36, 0.057, "brass", "roman")
