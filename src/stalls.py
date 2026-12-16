# Linked display trays. Build each type of fruit, flower or fish once per variant.
stock = {}


@contextmanager
def model(name):
    global buffers, origin, orient
    prev = buffers, origin, orient
    buffers = {}
    origin = V((0, 0, 0))
    orient = Matrix.Identity(3)
    yield
    stock[name] = buf().build(name)
    buffers, origin, orient = prev


def place(name, p, spin=0, scale=1, rx=0, ry=0):
    o = link(name, stock[name])
    o.location = wp(p)
    o.rotation_euler = (orient @ Euler((rx, ry, spin)).to_matrix()).to_euler()
    o.scale = (scale,) * 3 if isinstance(scale, (int, float)) else scale
    return o


def pendant(x, z, y=0, size=0.22):
    rod((x, y, z + 0.25), (x, y, 3.84), 0.012, "iron")
    cyl((x, y, z + 0.216), 0.064, 0.195, "iron")
    cyl((x, y, z + 0.11), size, 0.16, "porcelain", 24, 0.074)
    cyl((x, y, z + 0.025), size + 0.01, 0.04, "tin", 24)
    cyl((x, y, z + 0.001), size - 0.006, 0.01, "strip", 24)
    egg((x, y, z), (0.064, 0.064, 0.069), "bulb")


def board(p, w, h, k, edge, trim=0.033):
    x, y, z = p
    box(p, (w, 0.058, h), k, 0.008)
    for d in [-0.5, 0.5]:
        box((x + d * w, y - 0.024, z), (trim, 0.049, h + trim), edge, 0.005)
        box((x, y - 0.023, z + d * h), (w, 0.049, trim), edge, 0.005)


def tag(name, price, p, w=0.234, style=0):
    with frame(p, U(-0.13, 0.13), -0.175, U(-0.105, 0.105)):
        rod((0, 0, -0.22), (0, 0, 0.04), 0.008, "maple")
        a, b, c = [
            ("white", "ink", "paint"),
            ("gold", "ink", "bordeaux"),
            ("slate", "white", "cream"),
            ("cream", "bordeaux", "ink"),
            ("red", "cream", "white"),
        ][style]
        box((0, 0, 0), (w, 0.008, w * 0.73), a)
        label(name, (0, -0.006, w * 0.19), w * 0.89, w * 0.203, b, "slant", 0.00055)
        label(price, (0, -0.007, -w * 0.111), w * 0.76, w * 0.266, c, "italic", 0.0007)
        box((0, -0.006, w * 0.048), (w * 0.87, 0.003, 0.004), b)
        egg((0, -0.008, w * 0.331), (0.009, 0.004, 0.009), "tin", 6, 4)


def crate(x, y, z, w, d, h, k="pine"):
    box((x, y, z + 0.022), (w, d, 0.044), "rafters")
    for u in (-1, 1):
        for v in (-1, 1):
            box((x + u * (w / 2 - 0.039), y + v * (d / 2 - 0.039), z + h * 0.5), (0.06, 0.062, h), k)
        for i in range(3):
            ht = z + h * (0.17 + i * 0.337)
            box((x, y + u * d / 2, ht), (w, 0.023, h * 0.265), k)
            box((x + u * w / 2, y, ht), (0.024, d, h * 0.265), k)


def leaf(p, w, h, ang, lean, k="harvest"):
    with frame(p, ang, lean):
        verts = [
            (0, 0, 0),
            (-w, 0.008, h * 0.43),
            (0, -0.018, h * 0.52),
            (w, 0.008, h * 0.43),
            (-w * 0.61, 0.012, h * 0.80),
            (w * 0.61, 0.012, h * 0.8),
            (0, -0.032, h),
        ]
        buf().add(
            [wp(a) for a in verts],
            [(0, 1, 2), (2, 3, 0), (1, 4, 2), (3, 2, 5), (4, 6, 2), (2, 6, 5)],
            k,
            True,
        )


fruits = [
    ("Honeycrisp", "3.49 lb", "c3281a", "ee4824", 0.048),
    ("Lemons", "99¢ ea", "ffce0b", "efad04", 0.041),
    ("Avocados", "2 / $5", "243523", "45472a", 0.05),
    ("Oranges", "1.89 lb", "f66604", "ff9310", 0.051),
    ("Tomatoes", "4.99 lb", "eb2610", "ad1612", 0.054),
    ("Bartlett", "2.99 lb", "b6bb21", "d7cd39", 0.047),
    ("Granny Smith", "3.29 lb", "87ad1e", "b9d422", 0.046),
    ("Peaches", "5.99 lb", "e6631f", "e7913e", 0.052),
    ("Eggplant", "3.95 lb", "301635", "4e2152", 0.05),
    ("Limes", "3 / $2", "68a41e", "52900c", 0.036),
    ("Cherries", "8.99 lb", "94151e", "560d1a", 0.024),
    ("Plums", "4.99 lb", "972542", "532045", 0.042),
    ("Onions", "1.99 lb", "d99640", "a36426", 0.051),
    ("Carrots", "2.99 lb", "ed5a0e", "fc7704", 0.038),
    ("Zucchini", "2.49 lb", "29562a", "174e1b", 0.043),
    ("Cabbage", "2.29 lb", "8bab48", "507637", 0.084),
]
for idx, (name, price, col, col2, r) in enumerate(fruits):
    for j, colr in enumerate([col, col2]):
        mat(
            name + str(j),
            colr,
            0.28 if idx in (0, 4, 6, 8, 10, 11) else 0.43,
            mottle=0.39,
            grain=52 if idx == 2 else 24,
            bump=0.44,
        )
    with model("Tray • " + name):
        box((0, 0, 0), (0.637, 0.462, 0.058), "kelp")
        for s in [-1, 1]:
            box((s * 0.314, 0, 0.062), (0.016, 0.464, 0.126), "maple")
            box((0, s * 0.224, 0.055), (0.63, 0.017, 0.101), "maple")
        plant = idx in (8, 13, 14)
        nx = max(3, int(0.615 / (1.90 * r)))
        ny = 1 if plant else max(2, int(0.409 / (1.87 * r)))
        for layer in range(2 if idx != 15 else 1):
            for i in range(nx - layer):
                for j in range(ny - layer if not plant else 2):
                    x = (i - (nx - layer - 1) / 2) * 0.59 / nx + U(-0.008, 0.008)
                    y = (
                        (j - (ny - layer - 1) / 2) * 0.408 / ny + U(-0.01, 0.01)
                        if not plant
                        else (j - 0.5) * 0.19
                    )
                    z = 0.034 + r * (0.92 + 1.50 * layer) + U(-0.005, 0.009)
                    size = r * U(0.91, 1.12)
                    k = name + str(RI(0, 1))
                    if plant:
                        if idx == 13:
                            rod((x, y - 0.107, z), (x, y + 0.108, z), 0.011, k, 9, 0.036)
                        else:
                            egg(
                                (x, y, z),
                                (r * 0.88, 0.111, r * 0.82),
                                k,
                                10,
                                6,
                                (U(-0.15, 0.15), 0, U(-0.21, 0.21)),
                            )
                        for a in range(3):
                            leaf((x, y + 0.061, z), 0.017, 0.079, a * tau / 3, U(-1, 1), "kelp")
                        continue
                    with frame((x, y, z), U(-pi, pi), U(-0.5, 0.5), U(-0.4, 0.4)):
                        if idx in (2, 5):
                            egg((0, 0, -r * 0.12), (size, size, r * 1.11), k)
                            egg((0, 0, r * 0.55), (size * 0.69, size * 0.69, r * 0.92), k)
                        else:
                            egg(
                                (0, 0, 0),
                                (size, size, r * (1.25 if idx == 1 else 0.961)),
                                k,
                                10 if idx != 10 else 7,
                                6 if idx != 10 else 4,
                            )
                        if idx in (0, 4, 5, 6, 10, 11, 12):
                            rod(
                                (0, 0, r * 0.82),
                                (0.009, 0, r * (1.69 if idx == 5 else 1.34)),
                                0.0025,
                                "kelp" if idx in (4, 10) else "maple",
                                5,
                            )
                            if idx == 4 or RI(0, 5) == 0:
                                for l in range(4 if idx == 4 else 1):
                                    leaf((0, 0, r * 0.95), r * 0.175, r * 0.69, l * 1.55, 1.84, "green")
                        if idx == 15:
                            for j in range(7):
                                leaf(
                                    (0, 0, -0.03),
                                    0.045,
                                    0.148,
                                    j * tau / 7,
                                    0.81,
                                    pick(["green", "harvest", "lime"]),
                                )
# bunches in paper sleeves
for j, (petal, shade, heart) in enumerate(
    [
        ("yellow", "orange", "bordeaux"),
        ("rose", "red", "yellow"),
        ("white", "butter", "gold"),
        ("lilac", "rose", "butter"),
        ("orange", "yellow", "bordeaux"),
        ("white", "lilac", "yellow"),
    ]
):
    with model("Bouquet " + str(j)):
        cyl((0, 0, 0.135), 0.08, 0.27, "iron", 12, 0.126)
        ring((0, 0, 0.263), 0.125, 0.008, "tin", 14)
        cyl((0, 0, 0.295), 0.066, 0.254, pick(["paper", "canvas", "pack"]), 11, 0.157)
        for i in range(29):
            a = U(0, tau)
            r = U(0.01, 0.15)
            leaf(
                (r * cos(a), r * sin(a), 0.34),
                U(0.016, 0.046),
                U(0.135, 0.355),
                a + pi / 2,
                U(0.03, 0.88),
                pick(["green", "lime", "kelp", "harvest"]),
            )
        for i in range(16):
            a = i * 2.399
            r = math.sqrt(i) * 0.042
            x = cos(a) * r
            y = sin(a) * r
            z = U(0.627, 0.706) - r * 0.65
            rod((0, 0, 0.27), (x, y, z), 0.004, "green", 5)
            size = U(0.66, 1.17)
            with frame((x, y, z), a + pi / 2, U(0.35, 1.18)):
                for l in range(14):
                    b = tau * l / 14
                    with frame((0, 0, 0), b, U(-0.19, 0.19), U(-0.48, 0.13)):
                        w = U(0.010, 0.017)
                        length = U(0.047, 0.067)
                        verts = []
                        for step, radius in [(0, 0.19), (0.38, 0.67), (0.8, 1), (1, 0.55)]:
                            for sign in (-1, 0, 1):
                                verts.append(
                                    wp(
                                        (
                                            step * length * size,
                                            sign * w * radius * size,
                                            (step**2 * 0.011 + abs(sign) * 0.006) * size,
                                        )
                                    )
                                )
                        if XR_BUILD:
                            if l % 2 == 0:
                                buf().add(
                                    [verts[t] for t in [1, 6, 10, 8]],
                                    [(0, 1, 2, 3)],
                                    petal if l % 3 else shade,
                                    True,
                                )
                            continue
                        buf().add(
                            verts,
                            [(i, i + 3, i + 4, i + 1) for i in [0, 1, 3, 4, 6, 7]],
                            petal if l % 3 else shade,
                            True,
                        )
                egg((0, 0, 0.007), (0.019 * size, 0.019 * size, 0.014), heart, 8, 5)
                for ca, sa in circle(8):
                    egg(
                        (0.012 * ca * size, 0.012 * sa * size, 0.017),
                        (0.0038, 0.0038, 0.005),
                        "gold",
                        5,
                        3,
                    )
# Seafood laid on chipped ice
with model("Pacific • king salmon"):
    profile = [
        (-0.42, 0.009, 0.009),
        (-0.36, 0.043, 0.044),
        (-0.28, 0.073, 0.068),
        (-0.14, 0.107, 0.089),
        (0.07, 0.092, 0.087),
        (0.23, 0.053, 0.046),
        (0.327, 0.025, 0.026),
        (0.36, 0.015, 0.022),
    ]
    body = [(x, w * a, h * b) for x, w, h in profile for a, b in circle(16)]
    for i, f in enumerate(sides(16, len(profile))):
        k = (
            "scales"
            if i % 16 in (0, 1, 2, 13, 14, 15)
            else "snow"
            if i % 16 in (7, 8, 9, 6)
            else "salmon"
        )
        buf().add([wp(body[j]) for j in f], [(0, 1, 2, 3)], k)
    for s in [-1, 1]:
        poly(
            [(0.30, 0, 0.012), (0.47, 0.107 * s, 0.01), (0.432, 0, 0.015), (0.32, -0.014 * s, 0.01)],
            "scales",
        )
        egg((-0.319, 0.034 * s, 0.051), (0.015, 0.016, 0.008), "brass")
        egg((-0.319, 0.034 * s, 0.056), (0.011, 0.009, 0.006), "dark")
        line(
            [(-0.268, 0.012 * s, 0.069), (-0.242, 0.049 * s, 0.054), (-0.224, 0.084 * s, 0)],
            0.004,
            "scales",
        )
        poly([(-0.20, 0.06 * s, 0.043), (-0.083, 0.144 * s, 0.022), (-0.13, 0.08 * s, 0.035)], "scales")
    for i in range(36):
        x = U(-0.24, 0.19)
        y = U(0.001, 0.048)
        egg((x, y, 0.087 - 0.61 * x * x - 4.1 * y * y), (0.003, 0.004, 0.002), "ink", 5, 3)
with model("Dungeness"):
    egg((0, 0, 0.039), (0.097, 0.078, 0.043), "crab", 14, 8)
    for s in [-1, 1]:
        for i in range(5):
            y = i * 0.031 - 0.064
            line(
                [
                    (s * 0.06, y, 0.031),
                    (s * 0.127, y * 1.67, 0.062),
                    (s * 0.155, y * 2, 0.021),
                    (s * 0.179, y * 2.1, 0.015),
                ],
                0.0085,
                "crab",
                7,
            )
            egg((s * 0.132, y * 1.75, 0.06), (0.014, 0.014, 0.014), "butter", 6, 4)
        egg((s * 0.139, -0.13, 0.029), (0.024, 0.056, 0.025), "crab", 9, 6)
with model("Flake ice"):
    for i in range(318):
        x = U(-0.30, 0.30)
        y = U(-0.66, 0.66)
        egg(
            (x, y, U(0.001, 0.057)),
            (U(0.016, 0.041), 0.043, U(0.024, 0.048)),
            pick(["snow", "ice", "white"]),
            5,
            3,
            (U(0, pi), U(0, pi), 0),
        )


def seafood_display():
    for j in range(7):
        x = (j - 3) * 0.67
        place("Flake ice", (x, 0, 0.047))
        for side in [-1, 1]:
            box((x + 0.33 * side, 0, 0.076), (0.02, 1.37, 0.151), "tin")
        if j in [0, 3, 4, 6]:
            for q in range(3):
                place(
                    "Pacific • king salmon",
                    (x + (q - 1) * 0.20, U(-0.15, 0.13), 0.206),
                    pi / 2 + U(-0.1, 0.1),
                    U(0.98, 1.23),
                )
        elif j == 2:
            for i in range(2):
                for q in range(5):
                    place(
                        "Dungeness",
                        (x + (i - 0.5) * 0.29, (q - 2) * 0.255, 0.163),
                        U(-0.43, 0.43),
                        U(0.84, 1.15),
                    )
        elif j == 1:
            for q in range(89):
                a = U(-0.266, 0.266)
                b = U(-0.602, 0.60)
                egg(
                    (x + a, b, 0.23 - 0.13 * abs(b) + U(-0.03, 0.03)),
                    (0.056, 0.091, 0.026),
                    pick(["scales", "salmon", "ink", "tin"]),
                    8,
                    5,
                    (0.2, 0.36, U(0, pi)),
                )
        else:
            for q in range(47):
                a = U(-0.266, 0.266)
                b = U(-0.602, 0.60)
                z = 0.26 - 0.13 * abs(b) + U(-0.025, 0.018)
                with frame((x + a, b, z), U(0, tau), U(-0.16, 0.16)):
                    line(
                        [(0.05 * cos(t * 0.46), 0.05 * sin(t * 0.46), 0.01 * t) for t in range(7)],
                        0.014,
                        "crab",
                    )
                    egg((0.05, 0, 0), (0.019, 0.028, 0.021), "crab", 7, 4)
        tag(
            ["Chinook", "Oysters", "Dungeness", "Coho", "Sockeye", "Prawns", "King Salmon"][j],
            ["34.99 lb", "18 / doz", "16.99 lb", "19.99 lb", "24.99 lb", "21.95 lb", "36.99 lb"][j],
            (x, -0.33, 0.398),
            0.31,
            0,
        )
        for l in range(5):
            egg(
                (x + U(-0.26, 0.26), -0.58, 0.178),
                (0.044, 0.038, 0.04),
                pick(["Lemons0", "Lemons1", "green", "green"]),
            )


def fullcase(kind, row):
    if kind == "sea":
        seafood_display()
    elif kind == "flowers":
        for i in range(12):
            for j in range(3):
                place(
                    "Bouquet " + str((row + i // 2 + j) % 6),
                    ((i - 5.5) * 0.384, (j - 1) * 0.447, 0.03),
                    U(-pi, pi),
                    U(0.71, 0.98),
                    -0.12,
                )
            if i % 3 == 1:
                tag(
                    pick(["Dahlias", "Fresh cut", "Bouquets", "Seasonal"]),
                    pick(["$15", "$20", "$25"]),
                    ((i - 5.5) * 0.38, -0.64, 0.328),
                    0.234,
                    2,
                )
    else:
        for j in range(3):
            for i in range(7):
                x = (i - 3) * 0.668
                y = (j - 1) * 0.47
                idx = (
                    (i + j * 7 + row * 5) % 16
                    if kind != "veg"
                    else [14, 4, 8, 13, 15, 2, 4, 0, 3, 6, 7, 9, 15, 1, 4, 5, 11, 14, 12, 8, 13][
                        j * 7 + i
                    ]
                )
                name, price = fruits[idx][:2]
                place("Tray • " + name, (x, y, 0.043))
                if j == 0 or (i + j) % 3 == 0:
                    tag(name, price, (x, y - 0.212, 0.261), U(0.183, 0.254), pick([0, 0, 0, 1, 3, 4]))


def shelves(seed):
    for i in range(4):
        x = (i - 1.5) * 1.157
        box((x, 1.837, 1.03), (1.142, 0.18, 2.06), "rafters")
        for j in range(5):
            z = 0.54 + j * 0.36
            box((x, 1.6, z), (1.155, 0.44, 0.044), "pine")
            for q in range(8):
                xx = x + (q - 3.5) * 0.133
                if (seed + j + i) % 3 == 0:
                    box(
                        (xx, 1.511, z + 0.15),
                        (0.12, 0.17, 0.261),
                        ["pack", "paper", "kelp", "bordeaux"][i],
                    )
                    box((xx, 1.419, z + 0.15), (0.092, 0.014, 0.137), "cream")
                    box((xx, 1.41, z + 0.15), (0.076, 0.006, 0.035), "paint")
                else:
                    k = ["kelp", "bordeaux", "orange", "brass", "ink"][(j + i) % 5]
                    cyl((xx, 1.523, z + 0.122), 0.058, 0.197, k, 10)
                    cyl((xx, 1.523, z + 0.151), 0.059, 0.081, "cream", 10)
                    cyl((xx, 1.523, z + 0.148), 0.06, 0.018, k, 10)
                    cyl((xx, 1.523, z + 0.221), 0.061, 0.025, "brass", 10)
        box((x - 0.57, 1.6, 1.31), (0.04, 0.44, 1.71), "sage")


def stall(x, y, num, title, tagline, kind, accent):
    section("06 | " + title)
    with frame((x, y, 0), pi / 2 if x < 0 else -pi / 2):
        for i in range(6):
            xx = (i - 2.5) * 0.774
            crate(xx, -0.33, 0.015, 0.747, 0.64, 0.48)
            box((xx, -0.656, 0.295), (0.32, 0.012, 0.133), "paper")
            label(
                ["LOCAL", "YAKIMA", "WA GROWN", "ORGANIC", "PIKE PLACE", "SEATTLE"][i],
                (xx, -0.667, 0.294),
                0.271,
                0.056,
                "bordeaux",
                "classic",
                0.001,
            )
            box((xx, 0.298, 0.372), (0.74, 0.67, 0.73), "rafters")
        box((0, -0.735, 0.559), (4.7, 0.095, 0.15), "sage", 0.008)
        for v in [-1, 1]:
            box((v * 2.33, 0.06, 0.577), (0.063, 1.53, 1.066), "fir")
        # Three tiers, sloped up from the aisle
        with frame(
            (0, -0.025, 0.792 if kind != "flowers" else 0.702), 0, 0.31 if kind != "flowers" else 0.095
        ):
            box((0, 0, -0.061), (4.704, 1.498, 0.125), "tin" if kind == "sea" else "fir", 0.01)
            fullcase(kind, num)
            box((0, -0.726, 0.074), (4.7, 0.047, 0.156), "chrome" if kind == "sea" else "fir", 0.01)
            box((0, -0.761, 0.038), (4.7, 0.024, 0.018), "brass")
        if x > 0 or kind in ("sea", "veg"):
            shelves(num)
        else:
            for i in range(6):
                crate((i - 2.5) * 0.76, 1.91, 0.018, 0.732, 0.42, 0.81)
                if kind == "flowers":
                    for q in range(2):
                        place(
                            "Bouquet " + str((i + q) % 6),
                            ((i - 2.5) * 0.76 + q * 0.34 - 0.17, 1.92, 0.84),
                            U(0, pi),
                            0.92,
                        )
        for i in (-1, 1):
            box((2.324 * i, 0.26, 1.8), (0.073, 0.079, 3.56), "sage")
            rod((2.129 * i, 0.1, 2.54), (2.129 * i, 0.1, 4.3), 0.018, "iron")
            rod((2.324 * i, -0.79, 2.6), (2.324 * i, 0.54, 2.91), 0.021, "iron")
        box((0, 0.09, 3.27), (4.85, 0.41, 0.166), "pine")
        signcolor = "cream" if accent != "cream" else "fir"
        board((0, 0.135, 2.884), 4.58, 0.695, accent, "maple", 0.061)
        label(
            title,
            (0, 0.092, 2.974),
            min(4.14, len(title) * 0.293),
            0.317,
            signcolor,
            "roman" if num % 2 == 0 else "classic",
            0.007,
        )
        label(
            tagline,
            (0, 0.092, 2.675),
            min(3.8, len(tagline) * 0.117),
            0.112,
            "gold" if accent != "cream" else "paint",
            "sans",
        )
        for i in range(5):
            xx = (i - 2) * 0.917
            pendant(xx, 2.426, -0.499, 0.19)
            light(
                (xx, -0.5, 2.33),
                18 if kind != "sea" else 24,
                0.34,
                "ffe3b7" if kind != "sea" else "fff4d6",
                (xx, 0, 1.0),
                "Enamel task light",
            )
        light((0, 0.99, 2.51), 18, 0.82, "ffd6a1", (0, 0.61, 1.22), "Counter light")
        light((0, -1.27, 3.19), 19, 1.69, "ffe6bb", (0, 0.1, 2.8), "Header wash", length=0.42)
        if kind != "flowers":
            # Hanging produce scale and brass pan
            xx = 1.75
            yy = -0.39
            rod((xx, yy, 2.75), (xx, yy, 2.24), 0.013, "iron")
            rod((xx, yy + 0.09, 2.13), (xx, yy - 0.04, 2.13), 0.146, "red", 24)
            rod((xx, yy - 0.04, 2.13), (xx, yy - 0.05, 2.13), 0.121, "white", 24)
            for a, b in circle(20):
                rod(
                    (xx + 0.091 * a, yy - 0.061, 2.13 + 0.091 * b),
                    (xx + 0.11 * a, yy - 0.061, 2.13 + 0.11 * b),
                    0.004,
                    "ink",
                    5,
                )
            rod((xx, yy - 0.063, 2.13), (xx + 0.075, yy - 0.063, 2.16), 0.006, "ink")
            for a, b in circle(3):
                rod((xx, yy, 2.0), (xx + 0.191 * a, yy + 0.191 * b, 1.675), 0.005, "tin", 5)
            cyl((xx, yy, 1.632), 0.106, 0.086, "chrome", 18, 0.202)
        flush(title + " • counters")


vendors = [
    (
        -2.56,
        -2.5,
        "PIKE PLACE FISH CO.",
        "WORLD FAMOUS    •    WILD ALASKAN SALMON    •    SINCE 1930",
        "sea",
        "fir",
    ),
    (-2.56, 5, "Martin Family Orchards", "ORONDO   •   CASHMERE   •   WASHINGTON", "fruit", "cream"),
    (-2.56, 10, "CITY FISH CO.", "EST. 1917    •    FRESH NORTHWEST SEAFOOD", "sea", "blue"),
    (-2.56, 15, "MARKET FLOWERS", "FRESH CUT   •   SKAGIT VALLEY   •   LOCAL FARMS", "flowers", "fir"),
    (-2.56, 20, "WASHINGTON GROWN", "FROM OUR FARM TO YOU   •   SINCE 1974", "veg", "cream"),
    (
        -2.56,
        25,
        "The Flower Garden",
        "HAND TIED BOUQUETS    •    GROWN IN WASHINGTON",
        "flowers",
        "bordeaux",
    ),
    (-2.56, 30, "YAKIMA VALLEY", "TREE RIPENED FRUIT    •    LOCAL HONEY", "fruit", "fir"),
    (
        -2.56,
        35,
        "PIKE PLACE BLOOMS",
        "BUNCHES     •     BOUQUETS     •     FRESH CUT",
        "flowers",
        "cream",
    ),
    (-2.56, 40, "BERRY PATCH", "LOCAL FRUIT   •   WASHINGTON", "fruit", "bordeaux"),
    (
        2.56,
        10,
        "SOSIO’S FRUIT & PRODUCE",
        "THE FINEST IN SEASON    •    PIKE PLACE MARKET",
        "veg",
        "bordeaux",
    ),
    (
        2.56,
        15,
        "Frank’s Quality Produce",
        "FAMILY OWNED   •   SEATTLE   •   WASHINGTON",
        "fruit",
        "cream",
    ),
    (2.56, 20, "PURE FOOD FISH", "FRESH SEAFOOD     •     SHIPPING NATIONWIDE", "sea", "blue"),
    (2.56, 30, "SOUND PRODUCE", "GROWN IN THE PACIFIC NORTHWEST", "veg", "fir"),
    (2.56, 35, "RAINIER FRUIT", "APPLES   •   PEARS   •   CHERRIES", "fruit", "cream"),
    (2.56, 40, "FLOWER MARKET", "LOCAL   •   SEASONAL", "flowers", "bordeaux"),
]
for idx, (x, y, title, sub, kind, k) in enumerate(vendors):
    stall(x, y, idx, title, sub, kind, k)
