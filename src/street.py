"""Pike Street and Lower Post Alley are oblique to the linear market arcade.
Street coordinates put the back of the theater marquee at the origin.
"""

random.seed(1912)
PIVOT = (6.45, -4.45, 0)
ANGLE = rad(-16)


def street_pos(a, b, c):
    return (PIVOT[0] + a * cos(ANGLE) - b * sin(ANGLE), PIVOT[1] + b * cos(ANGLE) + a * sin(ANGLE), c)


section("11 | Lower Pike • ramp, Market Theater and Post Alley")
mat("granite", "d3cccc", 0.80, 0, 0, "concrete_floor_worn_001", 2.8, 0.75)
mat("clinker", "97897e", 0.72, 0, 0, "red_brick_floor", 2.9, 0.96)
mat("tilewhite", "f2e3c7", 0.39)


def rail(a, b, h=1.04):
    a, b = V(a), V(b)
    up = V((0, 0, 1))
    steps = max(1, math.ceil((b - a).length / 0.9))
    for j in range(steps + 1):
        x = a.lerp(b, j / steps)
        rod(x, x + up * h, 0.038, "iron")
        rod(x, x + up * 0.116, 0.065, "fir")
    for j in range(steps * 5):
        x = a.lerp(b, (j + 0.5) / (5 * steps))
        rod(x + up * 0.11, x + up * (h - 0.08), 0.012, "iron", 6)
    for t in (0.12, h - 0.11, h):
        rod(a + t * up, b + t * up, 0.037, "iron", 10)


def muntins(p, w, h, k="sage", nx=7, ny=4):
    x, y, z = p
    box(p, (w, 0.078, h), "windows")
    for u in range(nx + 1):
        box((x + (u / nx - 0.5) * w, y - 0.069, z), (0.035, 0.064, h), k)
    for v in range(ny + 1):
        box((x, y - 0.07, z + (v / ny - 0.5) * h), (w, 0.079, 0.043), k)


def flypost(p, w, h):
    with frame(p, 0, 0, U(-0.18, 0.18)):
        k = pick(["cream", "gold", "bordeaux", "paper", "white", "ink"])
        box((0, 0, 0), (w, 0.012, h), k)
        label(
            pick(["LIVE", "JAZZ", "SHOW", "ART", "PIKE", "FILM", "IMPROV"]),
            (0, -0.009, h * 0.29),
            w * 0.87,
            h * 0.173,
            "ink" if k not in ["ink", "bordeaux"] else "white",
            "sans",
            0.001,
        )
        box(
            (0, -0.009, -0.024),
            (w * 0.81, 0.006, h * 0.38),
            pick(["red", "iron", "tin", "slate", "sage"]),
        )
        for j in range(2):
            box((0, -0.011, h * (-0.316 - 0.065 * j)), (w * 0.81, 0.005, 0.012), "iron")


with frame(PIVOT, ANGLE):
    # The raised walkway remains at market level while Lower Pike drops by about 4.3m.
    length = 32
    drop = 4.36
    slope = math.atan(drop / length)
    with frame((16, -5.69, -drop / 2 - 0.034), 0, 0, -slope):
        box((0, 0, -0.116), (math.hypot(length, drop) + 0.09, 7.87, 0.232), "clinker")
        box((0, -3.36, -0.016), (32.38, 1.30, 0.183), "cement")
        for j in range(19):
            box((-15.4 + j * 1.7, -2.74, 0.047), (1.669, 0.17, 0.13), "granite", 0.009)
        for x in (-11, -3, 6, 12):
            box((x, 3.52, 0.007), (0.42, 0.46, 0.014), "iron")
            for i in range(7):
                box((x + 0.05 * i - 0.15, 3.52, 0.018), (0.016, 0.414, 0.011), "tin")
    box((16, -1.744, -2.32), (32, 0.194, 4.62), "cement")
    for x in range(0, 31, 3):
        box((x, -1.87, -2.3), (0.17, 0.18, 4.65), "sage")
    rail((2.15, -1.665, 0.01), (31.83, -1.665, 0.01))
    for i in range(154):
        x = U(0.6, 13.24)
        z = U(-2.28, -0.24)
        with frame((x, -1.86 - 0.002 * i / 36, z), 0, 0, U(-0.24, 0.24)):
            box(
                (0, 0, 0),
                (U(0.055, 0.24), 0.008, U(0.08, 0.304)),
                pick(["ink", "cream", "paper", "red", "white", "granite", "iron"]),
            )
    for i in range(14):
        flypost((0.41 + i * 0.67, -1.90, U(-1.48, -0.51)), 0.34, 0.49)
    # Tunnel and the 90-degree turn toward the Gum Wall
    box((-3.41, -6.14, -4.528), (6.95, 8.09, 0.26), "clinker")
    box((-3.36, -19.85, -4.531), (6.92, 21.84, 0.26), "clinker")
    for x in [-6.36, -0.4]:
        box((x, -19.95, -4.384), (0.84, 21.89, 0.168), "cement")
    box((-6.81, -16.11, -0.31), (0.34, 29.18, 9.12), "masonry")
    box((-0.018, -20.2, -0.21), (0.29, 21.45, 9.02), "masonry")
    box((-3.34, -16.85, -0.259), (6.7, 27.61, 0.32), "rafters")
    for y in range(-29, -7, 2):
        box((-3.38, y, -0.562), (6.85, 0.203, 0.382), "fir")
        if y % 4 == -1 % 4:
            egg((-2.94, y, -0.826), (0.23, 0.23, 0.14), "bulb")
            light((-2.94, y, -0.99), 74, 0.45, "ffd292", name="Underpass")
    for x in [-5.83, -4.69, -1.28]:
        rod((x, -30, -0.578), (x, -7.32, -0.578), 0.096, "tin", 10)
    for j in range(10):
        y = -12 - j * 1.856
        with frame((-6.57, y, -2.39), pi / 2):
            if j % 3:
                muntins((0, 0, 0), 1.46, 2.092, "iron", 4, 4)
            else:
                box((0, -0.04, -0.39), (1.632, 0.097, 2.727), "fir")
                window(0, 0.034, 1.25, 1.45, "cream", -0.114)
            box((0, -0.056, 1.31), (1.81, 0.182, 0.122), "granite")
            rod((0.83, -0.22, -1.94), (0.83, -0.22, 1.68), 0.054, "iron")
            if j % 3 == 0:
                label("POST ALLEY", (0, -0.226, 1.545), 1.43, 0.20, "strip", "bold")
                light((0, -0.75, 0.84), 36, 0.39, "ffca78", (0, 0, -0.21))
    # Small service counter next to the bend
    with frame((-6.51, -7.06, -4.364), pi / 2):
        box((0, -0.065, 1.18), (3.73, 0.27, 2.71), "fir")
        muntins((0, -0.24, 1.57), 3.31, 1.823, "cream", 6, 3)
        board((0, -0.31, 2.808), 3.76, 0.514, "ink", "brass")
        label("GHOST ALLEY ESPRESSO", (0, -0.37, 2.816), 3.47, 0.26, "strip", "roman")
        box((0, -0.381, 0.941), (3.64, 0.623, 0.135), "pine")
        for j in range(9):
            cyl((-0.84 + j * 0.191, -0.53, 1.128), 0.059, 0.218, "cream", 10, 0.079)
        light((0, -0.784, 2.49), 57, 1.3, "ffc17c", (0, -0.42, 0.92))
    # A compact patch of modeled gum in the brick recesses down the alley
    with frame((-0.197, -17.8, -4.27), -pi / 2):
        for i in range(2258):
            xx = U(-5.21, 5.21)
            z = U(0.42, 2.24) + 0.175 * sin(xx * 2.1)
            egg(
                (xx, -U(0.006, 0.033), z),
                (U(0.019, 0.057), 0.031, U(0.02, 0.068)),
                pick(["rose", "white", "aqua", "red", "butter", "lilac", "yellow", "green"]),
                6,
                4,
            )
        for z in [0.25, 2.72]:
            box((0, -0.08, z), (11.12, 0.183, 0.125), "iron")
        light((0, -1.8, 2.81), 85, 4, "fff5ed", (0, 0, 1.46), length=1.04)
    # Curve at the foot of the bridge. The theater fascia hangs over the outer radius.
    box((-3.5, -2.035, -2.18), (7.18, 0.435, 4.41), "plaster")
    radius = 3.03
    curve = [
        (-radius + radius * cos(t * pi / 24), -5.17 + radius * sin(t * pi / 24), 0) for t in range(13)
    ]
    for a, b in pairwise(curve):
        beam((a[0], a[1], -2.14), (b[0], b[1], -2.14), 0.226, "plaster", 4.286)
        beam((a[0], a[1], -0.48), (b[0], b[1], -0.48), 0.33, "sage", 0.24)
        beam((a[0], a[1], -3.98), (b[0], b[1], -3.98), 0.279, "iron", 0.54)
    # Skybridge grid over the marquee connects to Economy Market on the south.
    box((-2.54, -8.95, -0.224), (9.014, 14.2, 0.443), "cement")
    box((-2.54, -8.97, 4.29), (9.042, 14.28, 0.36), "cement")
    with frame((2.074, -7.09, 0), pi / 2):
        box((0, 0, 0.381), (5.01, 0.22, 0.762), "sage")
        muntins((0, 0, 2.38), 5.0, 3.258, "cream", 8, 5)
        box((0, -0.059, 3.99), (4.91, 0.167, 0.22), "fir")
        board((0, -0.27, 0.23), 4.153, 0.574, "bordeaux", "iron")
        label("MARKET  THEATER", (0, -0.311, 0.242), 3.836, 0.351, "shade", "deco", 0.016)
        board((0, -0.27, -0.659), 4.023, 1.092, "white", "paint", 0.056)
        for j, line1 in enumerate(
            ["THEATRESPORTS   10 30", "IMPROV COMEDY   8 30 PM", "IMPROV HAPPY HOUR   7 PM"]
        ):
            label(line1, (0, -0.331, -0.577 - 0.204 * j), 2.98, 0.135, "ink", "mono", 0.004)
            box((0, -0.326, -0.661 - 0.204 * j), (3.773, 0.019, 0.01), "tin")
        box((0, -0.328, -0.273), (1.104, 0.029, 0.21), "ink")
        label("UNEXPECTED", (0, -0.351, -0.269), 0.997, 0.13, "red", "bold")
        for xx in [-1.48, 1.48]:
            rod((xx, -0.25, -0.07), (xx, -0.744, 0.018), 0.035, "iron")
            cyl((xx, -0.722, -0.073), 0.142, 0.167, "tin", 16, 0.054)
            light((xx, -0.72, -0.175), 3, 0.21, "ffe0bf", (xx, -0.129, -0.89))
        cyl((-1.93, -0.257, -2.275), 0.104, 4.32, "iron")
        with frame((-1.93, -0.392, -1.546), 0, 0, pi / 4):
            box((0, 0, 0), (0.687, 0.056, 0.687), "gold", 0.021)
        label("11' 3”", (-1.93, -0.437, -1.541), 0.606, 0.157, "ink", "bold")
        board((-1.93, -0.42, -2.254), 0.96, 0.212, "fir", "cream", 0.017)
        label("Post Alley", (-1.93, -0.473, -2.254), 0.816, 0.14, "white", "thin")
        light((0, -2.05, 2.74), 46, 1.961, "ffdfba", (0, 0, 0.38))
    light((-0.621, -7.25, -0.796), 93, 2.2, "ffe6c3", (-3.27, -5.36, -3.2), "Bend • bounce")
    # Glazed upper facade and stepped storefronts on the left of the descent
    with frame((16, -9.59, 0), pi):
        box((0, 0.92, 2), (32.43, 1.87, 14), "plaster")
        for i in range(8):
            x = -14 + 4 * i
            window(x, 6.571, 2.53, 1.941, "iron")
            muntins((x, -0.128, 2.388), 4.012, 3.198, "cream", 7, 5)
            box((x, -0.164, 0.37), (4, 0.22, 0.761), "sage")
            if i >= 3:
                base = -drop * (i + 0.5) / 8
                box((x, -0.113, base / 2), (3.934, 0.184, abs(base)), "fir")
                if i >= 5:
                    window(x, base * 0.5, 3.42, min(2.76, abs(base) * 0.795), "iron", -0.223)
                    box((x, -0.466, -0.342), (3.82, 0.765, 0.13), "fir")
                    label(
                        ["DINNER", "WINE", "IL BISTRO"][i - 5],
                        (x, -0.872, -0.352),
                        2.21,
                        0.148,
                        "strip",
                        "roman",
                    )
                    light((x, -0.892, -0.494), 26, 0.408, "ffc18d")
        for z, k in [
            (0, "fir"),
            (0.16, "cream"),
            (4.19, "fir"),
            (4.39, "cream"),
            (8.83, "iron"),
            (9.06, "cream"),
        ]:
            box((0, -0.17, z), (32.22, 0.61, 0.157), k)
        box((0, 6.6, 5.29), (32.33, 12.04, 7.33), "plaster")
        for x in range(-14, 15, 5):
            box((x, 3.6, 9.31), (1.65, 2.5, 0.692), "cement")
            cyl((x, 5.63, 9.72), 0.28, 1.58, "tin")
            cyl((x, 5.63, 10.6), 0.39, 0.197, "iron")
    front((-10, -11.8, 0), pi, 22, 13.91, "plaster", "LA SALLE HOTEL", 3)
    box((-10, -16.3, 6.8), (21.902, 7.999, 13.72), "plaster")
    with frame((-1.94, -11.02, 0), pi / 2):
        board((0, 0, 8.299), 0.838, 6.802, "ink", "cream")
        for i, ch in enumerate("LASALLE HOTEL"):
            if ch != " ":
                label(ch, (0, -0.05, 11.31 - i * 0.501), 0.55, 0.397, "white", "classic")
    # Upright supports of the steel neon frame and a roof service ladder
    for side in [-1, 1]:
        for i in range(16):
            box((-1.98, side * 3.77, 5.08 + i * 0.277), (0.61, 0.047, 0.036), "iron")
    for z in (5.17, 9.48):
        box((-1.965, 0, z), (0.07, 8.015, 0.052), "iron")
section("12 | Pike Street • covered walk and Corner Market")
with frame(PIVOT, ANGLE):
    box((21.2, 11.43, -0.229), (42.4, 19.31, 0.393), "cobbles")
    box((37.57, -4.02, -0.186), (11.19, 11.9, 0.31), "clinker")
    box((16.026, 0.001, -0.157), (32.12, 3.566, 0.312), "cement")
    box((-0.619, -0.098, -0.161), (1.252, 3.657, 0.319), "cement")
    # Narrow canopy continues west to the clock. Flower baskets line its roof.
    box((15.65, 0, 4.185), (31.4, 3.48, 0.293), "fir")
    box((15.65, 0, 4.382), (31.4, 3.43, 0.129), "cement")
    cyl((31.39, 0, 4.256), 1.738, 0.394, "fir", 40)
    cyl((31.39, 0, 0.001), 1.749, 0.055, "cement", 40)
    for j in range(7):
        x = 1.09 + j * 4.69
        cyl((x, 0.291, 1.951), 0.135, 3.94, "fir", 16)
        cyl((x, 0.291, 0.261), 0.215, 0.53, "iron", 16)
        for z, r in [(0.55, 0.162), (3.56, 0.164), (3.702, 0.205), (3.87, 0.301)]:
            cyl((x, 0.291, z), r, 0.151, "sage")
        box((x, 0, 3.907), (0.182, 3.41, 0.193), "sage")
        for q in [-1, 1]:
            beam((x, 0.291, 3.506), (x, 1.66 * q, 3.918), 0.077, "sage")
            beam((x, 0.291, 3.571), (x + q * 0.86, 0.291, 3.95), 0.074, "sage")
        egg((x + 1.46, 0.021, 3.657), (0.188, 0.188, 0.15), "shade", 16, 8)
        light((x + 1.46, 0.021, 3.4), 52, 0.3, "ffd895")
    for s in [-1, 1]:
        for z, k in [(4.045, "cream"), (4.257, "plaster"), (4.465, "sage")]:
            box((15.59, s * 1.74, z), (31.71, 0.112, 0.143), k)
        box((15.555, s * 1.46, 4.619), (31.64, 0.429, 0.284), "fir")
        for j in range(68):
            x = j * 0.457
            rod((x, s * 1.783, 4.211), (x, s * 1.844, 4.211), 0.045, "iron")
            egg((x, s * 1.577, 3.954), (0.046, 0.046, 0.054), "bulb", 7, 5)
        for j in range(765):
            x = U(0.081, 31.32)
            y = 1.46 * s + U(-0.181, 0.181)
            egg(
                (x, y, 4.758), (0.104, 0.132, U(0.135, 0.291)), pick(["green", "kelp", "harvest"]), 6, 4
            )
            if j % 3 == 0:
                egg(
                    (x, y, U(4.84, 5)),
                    (0.074, 0.081, 0.08),
                    pick(["yellow", "lilac", "rose", "white"]),
                    7,
                    4,
                )
    for i in range(46):
        box((0.69 * i, 0, 4.005), (0.069, 3.37, 0.097), "sage")
    for i in range(6):
        x = 5.179 + i * 4.31
        cyl((x, -1.661, 4.902), 0.187, 0.752, "iron", 10, 0.264)
        for j in range(4):
            cyl((x, -1.661, 5.36 + 0.213 * j), 0.38 - j * 0.063, 0.53, "kelp", 10, 0.028)
    # Roof garden on Economy Market, then the white arches across the brick plaza.
    box((19.72, 20.18, 5.17), (22.68, 3.816, 10.41), "masonry")

    def facade(w, bays):
        dx = w / bays
        for i in range(bays):
            x = dx * (i + 0.5) - w * 0.5
            with frame((x, 0, 0)):
                r = (dx - 0.65) / 2
                box((0, 0.01, 5.185), (dx, 1.16, 10.362), "masonry")
                box((-dx * 0.5, -0.62, 5.22), (0.48, 0.293, 10.569), "plaster")
                for z in [3.58, 4.03, 5.42, 6.03, 10.241]:
                    box((0, -0.649, z), (dx, 0.247, 0.177), "plaster")
                muntins((0, -0.70, 1.69), dx - 0.4, 2.686, "fir", 6, 3)
                muntins((0, -0.7, 4.699), dx - 0.64, 1.083, "paint", 4, 2)
                muntins((0, -0.71, 6.861), 2 * r, 1.36, "paint", 6, 2)
                for j in range(24):
                    a = j * pi / 24
                    b = (j + 1) * pi / 24
                    p = (r * cos(a), -0.719, 7.54 + r * sin(a))
                    q = (r * cos(b), -0.719, 7.54 + r * sin(b))
                    poly([(0, -0.719, 7.535), p, q], "windows")
                    rod(p, q, 0.156, "plaster", 10)
                    if j % 4 == 0:
                        rod((0, -0.738, 7.536), p, 0.028, "paint")
                for s in [-1, 1]:
                    box((s * r, -0.714, 6.826), (0.277, 0.319, 1.526), "plaster")
                box((0, -1.724, 3.322), (dx, 2.45, 0.099), "sage")
                for j in range(9):
                    box((dx * (j / 9 - 0.5), -1.74, 3.41), (0.033, 2.476, 0.075), "cream")
                for j in range(3):
                    box((0, -0.753 - j * 1.07, 3.396), (dx, 0.039, 0.093), "cream")
                rod((-0.35 * dx, -0.62, 4.585), (-0.35 * dx, -2.84, 3.387), 0.018, "iron")
                box((0, -2.93, 3.17), (dx, 0.106, 0.269), "fir")
                light((0, -1.71, 3.091), 33, 0.41, "ffe2b0")
        box((0, -0.76, 10.393), (w + 0.49, 0.58, 0.192), "cream")

    with frame((19.72, 18.86, 0)):
        facade(22.68, 5)
    with frame((8.65, 27.5, 0), -pi / 2 - 0.279):
        facade(18.4, 4)
    box((19.72, 25, 10.11), (22.7, 13.69, 0.47), "cement")
    for i in range(10):
        box((U(11, 29), U(20.2, 28.3), 10.67), (1.36, 1.51, 0.737), "tin")
    # Pike Place flag
    cyl((13.36, 18.31, 11.1), 0.057, 7.86, "iron")
    egg((13.36, 18.31, 15.042), (0.088, 0.088, 0.088), "brass")

    def fabric(u, v):
        return (
            13.36 + 0.238 * sin(9 * u) * u,
            18.31 + 3.26 * u,
            14.88 - 0.45 * u + 0.138 * sin(8 * u) * u - 1.79 * v,
        )

    for j in range(13):
        for i in range(38):
            a = i / 38
            b = (i + 1) / 38
            poly(
                [
                    fabric(a, j / 13),
                    fabric(b, j / 13),
                    fabric(b, (j + 1) / 13),
                    fabric(a, (j + 1) / 13),
                ],
                "blue" if i < 16 and j < 7 else "white" if j % 2 else "paint",
            )
    for j in range(9):
        for i in range(6 - j % 2):
            egg(
                fabric((i + 0.5 + 0.5 * (j % 2)) * 0.07, (j + 0.5) * 0.058),
                (0.027, 0.024, 0.023),
                "white",
                6,
                4,
            )
    # Service corner at First Ave
    box((40.9, 0, 0), (4, 64, 0.062), "cement")
    front((54.9, -6.2, 0), -pi / 2, 19.4, 13.05, "masonry", "FIRST AVENUE", 3)
    for i in range(7):
        box((34.59, -0.2 + i * 2.23, -0.024), (3.72, 1.184, 0.012), "canvas")
section("13 | Market Theater • stair and landings")
with frame(PIVOT, ANGLE):
    # Curved flight from the covered walk at the theater to the cobbled ramp.
    def flight(t):
        return V((2.07 + 5.79 * t, -3.578 + 0.961 * sin(t * pi / 2), -3.317 * t))

    steps = 20
    for j in range(steps):
        start = flight(j / steps)
        end = flight((j + 1) / steps)
        box(((start.x + end.x) / 2, end.y, end.z - 0.108), (0.327, 1.684, 0.222), "cement", 0.009)
        box((end.x - 0.039, end.y, end.z + 0.001), (0.071, 1.687, 0.008), "cream")
        for side in [-1, 1]:
            a = start + V((0, side * 0.809, 0))
            b = end + V((0, side * 0.809, 0))
            beam(a - V((0, 0, 0.162)), b - V((0, 0, 0.162)), 0.124, "granite", 0.452)
            for h in [0.16, 0.57, 0.937]:
                rod(a + V((0, 0, h)), b + V((0, 0, h)), 0.036 if h > 0.9 else 0.016, "tin", 10)
            rod(a, a + V((0, 0, 0.936)), 0.017, "iron", 7)
    rail((2.07, -2.75, 0), (2.07, -1.725, 0))
    rail((2.081, -4.53, 0), (2.081, -4.385, 0))
    box((2.06, -4.524, 1.99), (0.198, 0.157, 4.1), "fir")
    # A readable gantry above the turn
    with frame((2.113, -7.09, 0), pi / 2):
        for s in [-1, 1]:
            box((2.362 * s, -0.046, 2.229), (0.094, 0.16, 3.664), "cream")
        for z in [0.547, 3.933]:
            box((0, -0.057, z), (5.032, 0.226, 0.086), "cream")
        for j in range(4):
            box((0, -0.144, 1.336 + j * 0.611), (4.82, 0.049, 0.031), "tin")
        box((-2.255, -0.006, -0.378), (0.394, 0.51, 0.764), "sage")
        light((0, -2.46, 0.605), 75, 2.1, "ffdbae", (0, -0.255, -0.441))
    with frame((11.7, -9.331, 0), pi):
        for j in range(10):
            xx = j * 1.15 - 4.94
            box((xx, -0.036, -1.589), (0.083, 0.155, 2.237), "iron")
            box((xx, -0.039, -1.636), (1.16, 0.06, 0.069), "iron")
        box((0.149, -0.028, -2.447), (10.34, 0.14, 0.673), "iron")
        for i in range(18):
            egg((i * 0.54 - 4.734, -0.375, -0.496), (0.047, 0.047, 0.069), "bulb", 8, 4)
        board((0.49, -0.523, -0.19), 3.51, 0.584, "slate", "iron")
        label("Il Bistro", (-0.167, -0.574, -0.161), 1.612, 0.452, "gold", "script")
        label("RISTORANTE", (1.467, -0.567, -0.213), 1.11, 0.156, "cream", "roman")
        rail((-3.73, -0.941, -2.386), (1.58, -0.941, -2.984), 0.81)
    with frame((7.139, -8.166, -0.694), pi / 2):
        board((0, 0, 0), 0.965, 0.777, "slate", "brass")
        label("Il Bistro", (0, -0.044, 0.073), 0.858, 0.367, "marigold", "script")
        label("DINNER", (0, -0.045, -0.218), 0.58, 0.126, "aura", "sans")
        rod((0, 0, 0.33), (0, 0, 0.767), 0.02, "iron")
    with frame((-6.432, -6.85, -4.275), pi / 2):
        box((0, 0.021, 1.874), (7.822, 0.031, 3.841), "plaster")
        box((1.211, -0.25, 1.211), (1.126, 0.214, 2.376), "iron")
        box((1.165, -0.37, 1.331), (0.821, 0.053, 1.728), "maple")
        box((1.158, -0.415, 1.709), (0.745, 0.04, 0.831), "windows")
        for j in range(39):
            x = pick([U(-3.36, -1.91), U(2.09, 3.536)])
            flypost((x, -0.041 - 0.002 * j, U(0.346, 2.571)), U(0.191, 0.454), U(0.278, 0.619))
        egg((0.64, -0.52, 3.238), (0.21, 0.21, 0.211), "marigold")
        chalk((1.911, -0.63, 0.532), "Espresso", ["AMERICANO", "LATTE", "MOCHA", "COLD BREW"])
    # Additional underpass signs and light spilling in from the south
    with frame((-6.568, -10.297, -2.486), pi / 2):
        for i, (txt, k) in enumerate([("BARQUE", "blue"), ("ALIBI ROOM", "slate")]):
            board((0, -0.29, 0.651 - 0.92 * i), 1.21, 0.802, k, "paper")
            label(txt, (0, -0.336, 0.657 - 0.92 * i), 1.02, 0.21, "cream", "roman")
    light((-3.8, -13.51, -1.136), 334, 2.585, "fff3da", (-5, -10, -3.16), "Alley • daylight")
    light((-3.886, -26, -1.048), 575, 3.281, "dadfff", (-3.89, -20, -2.661), "Alley • south")
    light((3.2, -7.5, -0.88), 31, 1.039, "ffe1c0", (-6.41, -7.5, -2.14))
    # A round corner on the canopy and the edge of the paved plaza
    for s in [-1, 1]:
        pts = [
            (31.39 + 1.733 * cos(i * pi / 24), s * 1.733 * sin(i * pi / 24), 4.193) for i in range(13)
        ]
        line(pts, 0.094, "cream")
section("14 | The bend • customers and shop windows")
# A separate set of pedestrians at the lower shopfronts
for i, (x, y, angle, who) in enumerate(
    [
        (6.15, -8.13, 3.02, 8),
        (10.12, -8.31, -2.48, 1),
        (10.99, -7.93, -1.19, 11),
        (5.37, -3.98, -0.23, 4),
        (-5.18, -7.49, -1.28, 6),
        (-4.851, -6.385, -1.89, 7),
        (-1.12, -15.73, 1.15, 2),
        (-5.18, -18.32, -0.74, 5),
        (-4.31, -19.42, 2.78, 9),
        (-1.21, -21.17, 1.73, 3),
        (-1.39, -20.36, 1.3, 12),
        (2.38, 0.56, 1.52, 7),
        (3.54, 0.94, -1.37, 9),
        (9.15, -0.79, -0.39, 3),
        (15.68, -0.52, 0.21, 4),
        (20.51, 0.72, 2.39, 2),
        (26.74, -0.418, 0.319, 11),
        (13.67, 14.12, 2.57, 6),
        (14.09, 15.137, -0.71, 8),
        (16.76, 16.88, 2.7, 7),
        (22.03, 16.79, -2.79, 5),
        (22.82, 16.51, -1.86, 12),
        (19.68, 12.44, 2.394, 1),
        (28.14, 10.218, 1.263, 9),
        (29.115, 10.026, -1.41, 8),
        (32.612, 7.596, 1.261, 4),
        (33.478, 7.982, -1.296, 1),
        (23.146, 8.897, 1.34, 12),
        (24.012, 9.145, -1.834, 3),
    ]
):
    z = (-4.376 + max(0, x) * 4.36 / 32) if y < -1.81 or x < 0 else (0.012 if y < 1.73 else -0.012)
    X, Y, Z = street_pos(x, y, z)
    idle(
        person(who, "At the bend " + str(i), X, Y, angle + ANGLE, U(0.941, 1.073), Z), False, i % 4 == 0
    )
with frame(PIVOT, ANGLE):
    # A deep coffee counter inset under the landing
    with frame((-6.142, -7.06, -4.36), pi / 2):
        for l in range(10):
            xx = l * 0.187 - 1.55
            cyl((xx, -0.085, 1.149), 0.069, 0.274, pick(["paper", "brass", "cream", "bordeaux"]), 10)
            cyl((xx, -0.085, 1.18), 0.072, 0.095, "ink", 10)
            cyl((xx, -0.085, 1.293), 0.072, 0.036, "tin", 10)
        box((-0.512, -0.083, 0.963), (2.314, 0.366, 0.136), "pine")
        box((0.639, -0.174, 0.783), (0.37, 0.331, 1.386), "fir")
        chalk(
            (-0.271, -0.261, 1.879),
            "House Blend",
            ["ESPRESSO", "VANILLA", "CARDAMOM", "OAT MILK"],
            0.601,
            0.833,
        )
        box((1.371, -0.353, 0.191), (1.096, 0.83, 0.241), "cement")
        box((1.371, -0.474, 0.066), (1.251, 1.133, 0.117), "granite")
        for j in range(17):
            t = U(-1.675, -1.055)
            with frame((t, -0.084 - j * 0.0005, U(1.435, 2.28)), 0, 0, U(-0.27, 0.27)):
                box((0, 0, 0), (0.156, 0.015, 0.207), pick(["gold", "cream", "paper", "ink", "red"]))
                for q in range(4):
                    box((0, -0.011, 0.048 - 0.029 * q), (0.111, 0.012, 0.011), "tin")
    # Small hanging sign and poster rail
    with frame((-1.43, -9.92, -0.679), 0):
        board((0, 0, 0), 2.32, 0.566, "fir", "tin", 0.035)
        label("POST ALLEY", (0, -0.073, 0), 2.014, 0.315, "cream", "roman")
        for m in [-1, 1]:
            rod((0.89 * m, 0, 0.181), (0.89 * m, 0, 0.674), 0.021, "iron")
    with frame((-6.466, -13.03, -2.451), pi / 2):
        for i in range(29):
            flypost((U(-1.77, 1.64), -0.122 - i * 0.0028, U(-1.39, 1.028)), 0.373, 0.483)
    for j in range(9):
        with frame((24.0 + 1.34 * j, 10.104, -0.012), 0):
            box((0, 0, 0), (0.632, 2.544, 0.024), "canvas")
section("15 | Pike Street • public seating")
# Two runs of red umbrellas and a white picket enclosure appear in photos 2.01 and 2.04.
mat("parasol", "ea201a", 0.76, mottle=0.16, grain=24)


def fence(size):
    for z in [0.22, 0.716]:
        box((0, 0, z), (size, 0.054, 0.076), "paper")
    count = round(size / 0.112)
    for i in range(count):
        x = size * ((i + 0.5) / count - 0.5)
        box((x, -0.04, 0.469), (0.055, 0.033, 0.918), "porcelain")
        cyl((x, -0.04, 0.965), 0.037, 0.092, "porcelain", 4, 0.002)
    for x in [-size / 2, size / 2]:
        box((x, 0, 0.533), (0.107, 0.107, 1.063), "white")
        cyl((x, 0, 1.113), 0.08, 0.116, "tin", 4, 0.016)


def parasol():
    cyl((0, 0, 1.406), 0.028, 2.812, "iron")
    cyl((0, 0, 1.88), 0.057, 0.132, "dark")
    egg((0, 0, 2.794), (0.047, 0.047, 0.057), "dark")
    for i in range(8):
        with frame((0, 0, 0), i * pi / 4):
            p = (1.311, -0.543, 2.18)
            q = (1.311, 0.543, 2.18)
            a = (0.244, -0.101, 2.542)
            b = (0.244, 0.101, 2.542)
            poly([p, q, b, a], "parasol")
            poly([p, (1.311, -0.543, 2.121), (1.311, 0.543, 2.121), q], "awning")
            poly([(0, 0, 2.78), (0.309, -0.128, 2.639), (0.309, 0.128, 2.639)], "parasol")
            rod((0, 0, 2.593), p, 0.014, "maple")
            rod((0, 0, 1.902), (0.738, -0.305, 2.328), 0.012, "iron")
    for i in range(6):
        box((0, (i - 2.5) * 0.134, 0.746), (1.964, 0.13, 0.054), "maple", 0.005)
    for side in [-1, 1]:
        for v in [0.63, 0.785]:
            box((0, side * v, 0.441), (1.964, 0.149, 0.056), "maple", 0.005)
        x = side * 0.771
        box((x, 0, 0.394), (0.112, 1.718, 0.094), "pine")
        for sign in [-1, 1]:
            beam((x, 0.63 * sign, 0.035), (x, 0.18 * sign, 0.711), 0.099, "maple", 0.139)
            rod(
                (x + side * 0.041, sign * 0.383, 0.401),
                (x + side * 0.067, sign * 0.383, 0.401),
                0.024,
                "tin",
            )
    for i in range(RI(1, 4)):
        x = U(-0.702, 0.702)
        y = pick([0.24, -0.24])
        cyl((x, y, 0.837), 0.037, 0.126, "paper", 12, 0.049)
        cyl((x, y, 0.903), 0.05, 0.015, "ink", 12)


def seated(idx, who, x, y, sign):
    xx, yy, z = street_pos(x + sign * 0.704, y, -0.031)
    angle = ANGLE - sign * pi * 0.5
    actor = person(who, "Patio guest " + str(idx), xx, yy, angle)
    actor.location.z = z + 0.552 - actor.data.bones["Thigh.L"].head_local.z
    phase = U(0, tau)
    for j in range(9):
        f = 1 + j * 20
        wave = sin(j * pi / 4 + phase)
        key(actor, "Chest", (10 + 3 * wave, 0, 5 * wave), f)
        key(actor, "Head", (-6 + 8 * wave, 4 * wave, 17 * cos(j * pi / 4 + phase)), f)
        for side, d in [(".L", 1), (".R", -1)]:
            key(actor, "Thigh" + side, (-86, d * 5, d * 7), f)
            key(actor, "Calf" + side, (92, 0, 0), f)
            key(actor, "Foot" + side, (-6, 0, 0), f)
            key(actor, "Arm" + side, (-29 + 3 * wave, d * 22, -d * 8), f)
            key(actor, "Forearm" + side, (-39 - 7 * d * wave, -d * 5, -d * 8), f)
    loop(actor)


with frame(PIVOT, ANGLE):
    for y in [1.978, 8.447]:
        with frame((22.653, y, -0.031)):
            fence(17.012)
    for x in [14.13, 31.17]:
        for y in [3.248, 7.172]:
            with frame((x, y, -0.031), pi / 2):
                fence(2.508)
    for i in range(5):
        for j in range(2):
            with frame((15.81 + 3.394 * i, 3.364 + j * 3.664, -0.031), pi / 2):
                parasol()
    for i, (row, col, side, who) in enumerate(
        [
            (0, 1, 1, 7),
            (0, 1, -1, 1),
            (1, 0, 1, 4),
            (1, 0, -1, 12),
            (2, 1, 1, 9),
            (2, 1, -1, 5),
            (3, 1, -1, 11),
            (3, 0, 1, 8),
            (3, 0, -1, 3),
            (4, 1, 1, 2),
            (4, 1, -1, 4),
        ]
    ):
        seated(i, who, 15.81 + row * 3.394, 3.364 + col * 3.664 + 0.462, side)
    for x in [31.83, 14.022]:
        for y in [3.214, 7.129]:
            box((x, y, 0.289), (0.532, 2.16, 0.583), "fir", 0.023)
            box((x, y, 0.578), (0.574, 2.18, 0.081), "sage", 0.008)
            for j in range(110):
                z = U(0.61, 0.835)
                egg(
                    (x + U(-0.189, 0.189), y + U(-1.01, 1.01), z),
                    (0.079, 0.066, 0.091),
                    pick(["kelp", "green", "harvest"])
                    if z < 0.78
                    else pick(["yellow", "rose", "green", "cream"]),
                    6,
                    4,
                )
    # Rooftop equipment on the LaSalle building and metalwork above the canopy
    box((-9, -15.621, 14.31), (4.33, 3.36, 2.38), "plaster")
    for x, y in [(-4, -14), (-8, -11.87), (-10, -18)]:
        box((x, y, 13.918), (2.214, 1.596, 0.92), "zinc")
        for j in range(6):
            box((x, y + 0.82, 13.602 + j * 0.109), (1.96, 0.138, 0.055), "iron")
        cyl((x, y, 14.553), 0.371, 0.41, "tin")
    for j in range(30):
        box((0.569 + 1.06 * j, 0, 4.458), (0.043, 2.631, 0.048), "tin")
    for side in [-1, 1]:
        box((15.71, 1.036 * side, 4.479), (31.41, 0.046, 0.045), "iron")
section("16 | South sightline and rooflines")
with frame(PIVOT, ANGLE):
    # Continue into daylight, visible through the opening in ref 1.13.
    with frame((-3.361, -47.45, -5.127), 0, 0.04):
        box((0, 0, -0.15), (7.46, 33.97, 0.296), "clinker")
        for side in [-1, 1]:
            box((side * 3.24, 0, -0.04), (0.766, 33.97, 0.235), "cement")
    for side in [-1, 1]:
        with frame((-3.36 + 3.621 * side, -46.815, -6.018), -side * pi / 2):
            box((0, 0.435, 8.4), (32.22, 0.974, 16.8), "masonry" if side > 0 else "plaster")
            for j in range(9):
                x = (j - 4) * 3.45
                for z in [5.94, 9.54, 13.14]:
                    muntins((x, -0.092, z), 1.474, 2.155, "iron", 3, 4)
                box((x, -0.063, 2.59), (1.392, 0.107, 2.962), "fir")
                muntins((x, -0.149, 3.241), 1.356, 1.423, "sage", 3, 3)
                box(
                    (x - 1.695, -0.092, 7.623),
                    (0.254, 0.194, 15.77),
                    "iron" if not j % 5 else "plaster",
                )
                if j % 2:
                    rod((x, 0, 4.566), (x, -0.683, 4.566), 0.026, "tin")
                    egg((x, -0.698, 4.453), (0.18, 0.18, 0.18), "shade")
    front((-6.25, -82.8, -6.42), pi, 30.812, 10.2, "plaster", "", 2)
    box((-3.395, -73.5, -5.933), (27.4, 22.714, 0.35), "clinker")
    light((-3.414, -33.5, 3.328), 2700, 5.6, "cce4ff", (-3.392, -31, -4.2))
    # Brick gable above the arched Corner Market windows
    with frame((15.187, 18.042, 10.33)):
        for side in [-1, 1]:
            poly([(0, 0, -0.103), (side * 5.28, 0, -0.103), (0, 0, 2.33)], "masonry")
            beam((0, 0, 2.404), (side * 5.28, 0, 0.068), 0.599, "plaster", 0.272)
        rod((0, -0.02, 1.087), (0, -0.11, 1.087), 0.619, "windows", 32)
        ring((0, -0.133, 1.087), 0.636, 0.131, "plaster", 36, "y")
        for x in [-0.21, 0, 0.21]:
            box((x, -0.136, 1.078), (0.027, 0.039, 1.135), "iron")
        box((0, -0.138, 1.078), (1.255, 0.039, 0.034), "iron")
    for x in [10.73, 15.18, 19.7, 24.2, 28.79]:
        for side in [-1, 1]:
            box((x + side * 1.52, 18.087, 5.797), (0.182, 0.055, 0.178), "paint")
            rod((x + side * 1.776, 18.14, 9.671), (x + side * 1.679, 17.62, 9.687), 0.023, "tin")
            egg((x + side * 1.679, 17.62, 9.687), (0.155, 0.155, 0.155), "shade", 12, 8)
        box((x, 18.113, 5.797), (2.726, 0.099, 0.288), "paint")
    # Low-contrast distant ferry in the port
    mat("fog hull", "7a8b94", 0.73, 0, 0.22)
    mat("fog glass", "657984", 0.45, 0, 0.22)
    mat("fog deck", "cbd4d8", 0.63, 0, 0.22)
    with frame((-173, 6, -1.69), 0.13):
        box((0, 0, 0.743), (6, 30, 1.486), "fog hull", 0.655)
        box((0, 0, 1.802), (5.21, 21, 0.862), "fog glass")
        box((0, 0, 2.297), (6.25, 27, 0.222), "fog deck")
        box((0, 0, 3.01), (5.804, 23.3, 1.331), "fog deck")
        for side in [-1, 1]:
            for i in range(21):
                box((side * 2.917, i - 10, 3.222), (0.117, 0.834, 0.628), "fog glass")
            box((0, side * 8.4, 4.574), (5.54, 3.798, 1.857), "fog deck")
            box((0, side * 8.4, 4.911), (5.673, 3.952, 0.518), "fog glass")
            box((0, side * 3.02, 4.673), (3.2, 1.561, 2.678), "fog hull")
            cyl((0, side * 8.4, 6.431), 0.077, 3.138, "fog glass")
    light((-3.414, -56, 5.48), 17800, 10, "f5faff", (-3.2, -49, -5.2))
    light((-3.414, -72, 3.41), 31000, 11, "ffe4c2", (-3.2, -82, -2.2))
    with frame((-3.32, -57, -0.684), pi):
        board((0, 0, 0), 4.82, 0.784, "fir", "sage")
        label("POST ALLEY", (0, -0.04, 0), 3.584, 0.525, "cream", "roman")
        for s in [-1, 1]:
            rod((s * 2.24, 0, 0), (s * 3.645, 0, 0.588), 0.112, "iron")
    with frame((-0.196, -26.44, -2.623), -pi / 2):
        for j in range(3):
            x = j * 1.821 - 1.82
            box((x, -0.047, 0.16), (1.56, 0.099, 1.927), "iron")
            box((x, -0.123, 0.16), (1.356, 0.052, 1.736), "windows")
            box((x, -0.147, -0.856), (1.726, 0.297, 0.164), "cement")
            for ix in range(7):
                box((x + 0.211 * ix - 0.633, -0.177, 0.164), (0.046, 0.077, 1.925), "iron")
        for j in range(28):
            flypost((U(-3.893, -2.884), -0.128 - 0.002 * j, U(-1.353, 1.335)), 0.316, 0.391)
        for x in [-3.811, 2.952]:
            rod((x, -0.265, -1.681), (x, -0.265, 2.31), 0.112, "tin")
    for x, y in [(-5.49, -38.7), (-5.55, -40.31), (-0.98, -50.321)]:
        z = -5.127 + (y + 47.45) * 0.04
        box((x, y, z + 0.672), (1.073, 1.295, 1.218), "fir", 0.039)
        box((x, y, z + 1.328), (1.149, 1.33, 0.138), "dark", 0.022)
        for s in [-1, 1]:
            rod(
                (x - 0.472, y + s * 0.477, z + 0.139),
                (x + 0.472, y + s * 0.477, z + 0.139),
                0.138,
                "iron",
                12,
            )
        for j in range(11):
            box((x - 0.442 + 0.09 * j, y, z + 1.407), (0.036, 1.292, 0.047), "iron")
for i, (x, y, who, yaw) in enumerate(
    [
        (-4.35, -34, 1, 0.35),
        (-3.46, -33.626, 7, -0.46),
        (-2.44, -44, 11, 3.11),
        (-1.13, -37.39, 9, 1.271),
        (-5.57, -26.47, 3, -0.37),
        (-5.249, -27.43, 12, 2.85),
    ]
):
    xx, yy, z = street_pos(x, y, -5.111 + (y + 47.45) * 0.04 if y < -30 else -4.381)
    idle(person(who, "Alley visitor " + str(i), xx, yy, ANGLE + yaw, 1, z), False, True)
for o in to.objects:
    bpy.data.objects.remove(o, do_unlink=True)
