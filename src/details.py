section("06b | Arcade • neon & wayfinding")


# Hand-painted hanging blades visible on approach from either end
def blade(x, y, z, w, title, sub, c, shape=0):
    for s in [-1, 1]:
        rod((x + s * w * 0.35, y, z + 0.263), (x + s * w * 0.35, y, 4.01), 0.012, "iron")
    with frame((x, y, z)):
        board((0, 0, 0), w, 0.577, "ink", "iron", 0.049)
        for side in [0, pi]:
            with frame((0, 0, 0), side):
                for d in [-1, 1]:
                    rod((-w * 0.48, -0.067, d * 0.26), (w * 0.48, -0.067, d * 0.26), 0.012, c)
                    rod((w * 0.48 * d, -0.067, -0.26), (w * 0.48 * d, -0.067, 0.26), 0.012, c)
                label(
                    title,
                    (0, -0.076, 0.071),
                    w * 0.84,
                    0.21,
                    "neon" if c == "blue neon" else c,
                    "thin",
                    0.009,
                )
                label(
                    sub,
                    (0, -0.071, -0.145),
                    w * 0.69,
                    0.109,
                    c if c == "blue neon" else "strip",
                    "sans",
                    0.004,
                )
                if shape:
                    # outline of a leaping salmon
                    line(
                        [
                            (-0.36, -0.065, 0.318),
                            (-0.45, -0.065, 0.44),
                            (-0.32, -0.065, 0.41),
                            (-0.11, -0.065, 0.537),
                            (0.14, -0.065, 0.49),
                            (0.29, -0.065, 0.374),
                            (0.08, -0.065, 0.328),
                            (-0.13, -0.065, 0.383),
                            (-0.32, -0.065, 0.39),
                            (-0.36, -0.065, 0.318),
                        ],
                        0.016,
                        "blue neon",
                    )
                    egg((0.129, -0.066, 0.426), (0.02, 0.017, 0.017), "bulb")
    light(
        (x, y - 0.12, z),
        8,
        0.453,
        "ff9455" if c != "blue neon" else "acdeff",
        name="Blade sign • spill",
        typ="POINT",
    )


blade(-1.162, 11.64, 2.98, 1.47, "CITY FISH", "SEAFOOD", "blue neon", 1)
blade(1.14, 14.05, 3.02, 1.38, "Frank’s", "PRODUCE", "marigold")
blade(-1.15, 18.3, 3.1, 1.57, "FLOWERS", "LOCALLY GROWN", "neon")
blade(1.23, 22.04, 2.89, 1.79, "PURE FOOD", "FISH MARKET", "blue neon", 1)
blade(-1.21, 29.96, 2.95, 1.5, "YAKIMA", "FRUIT STAND", "marigold")
blade(1.2, 36.35, 3.09, 1.54, "RAINIER", "ORCHARDS", "neon")
blade(-1.1, 6.46, 3.05, 1.31, "LOCAL", "ORCHARDS", "neon")
with frame((0, 42.22, 0)):
    for x in [-3.56, 3.56]:
        window(x, 1.99, 2.18, 2.39, "cream")
    box((0, -0.11, 1.34), (2.95, 0.118, 2.68), "fir")
    for x in [-0.675, 0.675]:
        window(x, 1.72, 1.23, 1.58, "cream", -0.188)
        box((x, -0.315, 0.58), (1.17, 0.089, 0.646), "sage")
        box((x * 0.28, -0.39, 0.96), (0.042, 0.133, 0.324), "brass")
    board((0, -0.145, 3.247), 5.6, 0.723, "fir", "maple")
    label("NORTH ARCADE", (0, -0.2, 3.26), 3.87, 0.381, "strip", "deco")
    light((0, -1.85, 3.04), 78, 2, "ffcc93", (0, 0, 1.79))


# Chalk menu boards, string-hung price cards, cups, and bundled kraft sacks
def chalk(p, title, items, w=0.69, h=0.87):
    with frame(p, U(-0.06, 0.06), -0.053):
        board((0, 0, 0), w, h, "slate", "maple", 0.027)
        label(title, (0, -0.044, h * 0.313), w * 0.84, h * 0.148, "butter", "script", 0.002)
        box((0, -0.045, h * 0.185), (w * 0.88, 0.012, 0.009), "white")
        for i, item in enumerate(items):
            label(
                item,
                (U(-0.008, 0.008), -0.045, h * (0.085 - 0.129 * i)),
                w * U(0.64, 0.86),
                h * 0.063,
                pick(["white", "cream", "white", "butter"]),
                "slant",
                0.002,
                tilt=U(-0.032, 0.032),
            )


for j, (x, y, title, sub, kind, k) in enumerate(vendors):
    with frame((x, y, 0), pi / 2 if x < 0 else -pi / 2):
        if kind == "flowers":
            items = ["Spring stems  8", "Dahlias   15", "Market mix  20", "Large wrap  35"]
        elif kind == "sea":
            items = ["WILD KING    34.99", "SOCKEYE    24.99", "COHO    19.99", "WE SHIP  ON ICE"]
        else:
            items = ["Tree ripened", "PEACHES  5.99", "PLUMS  4.99", "ASK FOR A TASTE"]
        chalk(
            (-1.79, 0.169, 1.985),
            ["Fresh Today", "Farm Stand", "Our Picks"][j % 3],
            items,
            0.641,
            0.823,
        )
        for s in [-1, 1]:
            rod((-1.79 + s * 0.223, 0.17, 2.3), (-1.79 + s * 0.223, 0.17, 2.75), 0.009, "iron")
        for i in range(4):
            with frame((0.78 + 0.219 * i, 0.056, 2.425), U(-0.16, 0.16), -0.1, U(-0.15, 0.15)):
                box((0, 0, 0), (0.191, 0.008, 0.265), pick(["cream", "white", "paper"]))
                box((0, -0.006, 0.083), (0.142, 0.004, 0.035), pick(["red", "blue", "fir"]))
                for l in range(4):
                    box((0, -0.006, 0.016 - l * 0.023), (U(0.10, 0.15), 0.003, 0.008), "ink")
                box((0, -0.008, 0.11), (0.034, 0.012, 0.043), "tin")
        # till and roll of paper bags
        desk = 1.84 if j % 3 else -1.96
        box((desk, 0.554, 1.118), (0.51, 0.405, 0.102), "ink", 0.009)
        with frame((desk, 0.605, 1.29), 0, -0.35):
            box((0, 0, 0), (0.323, 0.095, 0.215), "dark", 0.01)
            box((0, -0.054, 0), (0.28, 0.014, 0.164), "windows")
            label("$  0.00", (0, -0.066, 0.01), 0.176, 0.06, "shade", "mono")
        for i in range(10):
            with frame((desk + 0.35, 0.638, 0.939 + i * 0.017), U(-0.063, 0.063)):
                box((0, 0, 0), (0.16, 0.324, 0.014), "paper" if i % 3 else "pack")
        for i in range(3):
            xx = -2.27 + i * 0.19
            cyl((xx, 0.48, 1.13), 0.058, 0.184, "cream", 10, 0.073)
            cyl((xx, 0.48, 1.15), 0.069, 0.079, "fir", 10)
            cyl((xx, 0.48, 1.235), 0.077, 0.026, "white", 10)
        if kind not in ["sea", "flowers"]:
            for i in range(3):
                for q in range(6):
                    with frame((-1.25 + i * 0.25, 0.68, 1.098 + 0.084 * q), U(-0.05, 0.05)):
                        box((0, 0, 0), (0.23, 0.223, 0.08), "pack")
                        box(
                            (0, -0.118, 0.018),
                            (0.157, 0.009, 0.033),
                            pick(["bordeaux", "cream", "fir"]),
                        )
        if kind == "sea":
            for i in [-1, 1]:
                with frame((i * 2.54, -0.27, 0)):
                    cyl((0, 0, 0.34), 0.246, 0.625, "tin", 24, 0.319)
                    for z in [0.04, 0.469, 0.638]:
                        ring((0, 0, z), 0.247 + 0.108 * z, 0.014, "chrome")
                    for p in range(94):
                        a = U(0, tau)
                        r = U(0.007, 0.27)
                        egg(
                            (r * sin(a), r * cos(a), 0.663 + U(-0.036, 0.05) - r * 0.13),
                            (0.048, 0.063, 0.037),
                            pick(["snow", "ice", "white"]),
                            6,
                            4,
                        )
                    place("Dungeness", (0, 0, 0.722), 0.8, 1.2)
                    tag("FRESH CRAB", "$16.99", (0, -0.181, 0.866), 0.25, 0)
        if j % 3 == 1:
            for q in range(3):
                place("Bouquet " + str((q + j) % 6), (-1.93 + q * 0.29, -0.869, 0.06), U(0, tau), 0.78)
        if j in [0, 2, 9, 11, 4]:
            for v in [-1, 1]:
                for q in range(6):
                    ring((v * 2.23, 0.43, 2.79 - q * 0.052), 0.077, 0.019, "cream", 12)
        if j in (0, 9, 11):
            for q in range(6):
                with frame((-1.92 + q * 0.68, -0.797, 0.427), 0, -0.052):
                    box((0, 0, 0), (0.453, 0.02, 0.217), "paper")
                    label(
                        ["WILD", "PACIFIC", "FRESH", "LOCAL", "MARKET", "SEATTLE"][q],
                        (0, -0.016, 0.046),
                        0.363,
                        0.076,
                        "bordeaux",
                        "classic",
                        0.002,
                    )
                    label("PIKE PLACE", (0, -0.017, -0.053), 0.24, 0.049, "ink", "bold", 0.002)
        flush(title + " • display fittings")
# south end retail and the old metal lower-floor arrow
section("06c | South arcade • entrance")
with frame((-5.36, 0.93, 0), pi / 2):
    board((0, 0, 1.48), 2.063, 2.96, "sage", "fir", 0.09)
    window(0, 1.57, 1.846, 2.254, "white", -0.056)
    for z in [1.09, 1.77, 2.55]:
        box((0, -0.202, z), (1.91, 0.272, 0.057), "maple")
        for x in range(10):
            cyl(
                (-0.829 + 0.18 * x, -0.21, z + 0.154),
                0.074,
                0.249,
                pick(["brass", "bordeaux", "cream", "gold", "fir"]),
                10,
            )
            cyl((-0.829 + 0.18 * x, -0.21, z + 0.288), 0.08, 0.027, "brass", 10)
    with frame((0, -0.486, 3.15)):
        board((0, 0, 0), 2.776, 0.632, "bordeaux", "iron", 0.057)
        label("LOWER FLOOR", (0, -0.059, 0), 2.52, 0.343, "neon", "thin", 0.014)
        line([(-1.382, -0.05, 0.48), (-1.92, -0.05, 0), (-1.382, -0.05, -0.48)], 0.036, "neon")
        for z in [-0.27, 0.27]:
            rod((-1.47, -0.072, z), (1.37, -0.072, z), 0.019, "aura")
    chalk(
        (0, -0.32, 1.46),
        "Market News",
        ["WELCOME", "PIKE PLACE", "OPEN DAILY", "9 am to 5 pm"],
        1.26,
        1.207,
    )
    light((0, -1, 2.88), 31, 1.327, "ff8d6e", (0, 0, 2))
with frame((0, -10.04, 0), pi):
    for x in [-3, 0, 3]:
        window(x, 1.49, 2.68, 2.33, "sage")
    board((0, -0.2, 3.23), 8.8, 0.81, "fir", "cream")
    label("PIKE   PLACE   MARKET", (0, -0.25, 3.23), 6.93, 0.42, "cream", "roman")
    for x in [-2.76, -0.93, 0.93, 2.76]:
        light((x, -0.34, 3.41), 32, 0.29, "ffc377", (x, -0.44, 1.01))
        crate(x, -0.553, 0.026, 1.65, 0.679, 0.76)
        for i in range(5):
            place("Bouquet " + str(RI(0, 5)), (x - 0.58 + i * 0.31, -0.55, 0.82), U(0, pi), 0.88)
with frame((-4.56, -7.26, 0), pi / 2):
    board((0, 0, 2.51), 3.66, 0.696, "fir", "brass")
    label("MARKET SPICE", (0, -0.047, 2.52), 3.34, 0.37, "marigold", "roman")
    box((0, -0.05, 0.544), (3.48, 1.1, 1.087), "pine")
    for q in range(3):
        for j in range(15):
            x = j * 0.21 - 1.47
            cyl(
                (x, q * 0.28 - 0.42, 1.23),
                0.089,
                0.288,
                pick(["crab", "green", "maple", "gold", "orange"]),
                12,
            )
            cyl((x, q * 0.28 - 0.42, 1.268), 0.091, 0.11, "cream", 12)
            cyl((x, q * 0.28 - 0.42, 1.385), 0.097, 0.032, "brass", 12)
    chalk((1.42, 0.23, 1.874), "Teas", ["ORANGE", "CHAI", "EARL GREY", "HERBAL"])
    for x in [-1.14, 0, 1.14]:
        pendant(x, 2.14, -0.57)
        light((x, -0.58, 2.014), 22, 0.36)
# suspended circular fish sign
with frame((-1.68, -0.139, 2.943), pi / 2 - 0.42):
    rod((0, 0, 0.37), (0, 0, 1.16), 0.014, "iron")
    rod((0, 0, 0), (0, -0.06, 0), 0.465, "fir", 36)
    ring((0, -0.075, 0), 0.441, 0.023, "gold", 36, "y")
    ring((0, -0.076, 0), 0.35, 0.012, "cream", 36, "y")
    with frame((0, -0.121, 0), 0, 0, -0.42):
        egg((0, 0, 0.005), (0.281, 0.046, 0.084), "salmon", 16, 8)
        poly([(0.18, 0, 0), (0.326, 0, 0.103), (0.302, 0, 0), (0.326, 0, -0.103)], "gold")
        egg((-0.197, -0.043, 0.026), (0.019, 0.011, 0.019), "ink")
    label("PIKE PLACE", (0, -0.109, 0.263), 0.475, 0.085, "cream", "roman")
    label("FISH CO.", (0, -0.109, -0.251), 0.46, 0.092, "cream", "roman")
    board((0, -0.13, -0.45), 0.94, 0.193, "paint", "cream", 0.014)
    label("WORLD FAMOUS", (0, -0.173, -0.449), 0.845, 0.097, "white", "bold")
# small scale tile grid on top of the worn, mottled floor
for i in range(-17, 18):
    box((i * 0.3125, 16, 0.00042), (0.0037, 52.42, 0.001), "slate")
for i in range(-32, 136):
    box((0, i * 0.3125, 0.00046), (10.86, 0.0037, 0.0011), "slate")
for i in range(22):
    x = pick([-1, 1]) * U(0.84, 1.71)
    y = U(4, 40)
    with frame((x, y, 0.002), U(-0.39, 0.39)):
        box((0, 0, 0), (0.183, 0.211, 0.002), "brass")
        box((0, 0, 0.001), (0.134, 0.177, 0.002), "patina")
        for j in range(4):
            box((0, j * 0.03 - 0.047, 0.003), (0.095, 0.004, 0.002), "brass")
# Street flower buckets, handwritten sandwich boards, painted storefront doors
section("06d | First Avenue • street furnishings")
for x, y, yaw in [
    (3.88, -8.91, pi / 2),
    (5.64, 11.6, pi / 2),
    (5.64, 19.3, pi / 2),
    (5.64, 34, pi / 2),
    (15.56, 7, -pi / 2),
    (15.55, 16, -pi / 2),
]:
    with frame((x, y, 0), yaw):
        crate(0, -0.207, 0.047, 1.85, 0.664, 0.343)
        for j in range(2):
            for i in range(5):
                place(
                    "Bouquet " + str(RI(0, 5)),
                    ((i - 2) * 0.372, -j * 0.38, 0.392),
                    U(-pi, pi),
                    U(0.98, 1.21),
                )
        tag("FLOWERS", "$ 15", (0.08, -0.594, 0.797), 0.327, 0)
        for j in [-1, 1]:
            beam((1.62 + j * 0.313, -0.601, 0.007), (1.62 + j * 0.313, -0.344, 1.22), 0.063, "maple")
            beam((1.62 + j * 0.313, -0.017, 0.007), (1.62 + j * 0.313, -0.344, 1.22), 0.063, "maple")
        chalk(
            (1.62, -0.506, 0.684),
            "Market Day",
            ["FRESH CUT", "BOUQUETS", "LOCAL FARMS", "OPEN DAILY"],
            0.60,
            0.845,
        )
        light((0, -0.47, 2.677), 42, 0.624, "ffd291")
for y in [11.71, 17.41, 21.9, 33.46, 38.7]:
    with frame((5.43, y, 0), pi / 2):
        box((0, 0.01, 1.27), (1.21, 0.12, 2.54), "fir", 0.019)
        window(0, 1.5, 0.928, 1.597, "cream", -0.074)
        label("OPEN", (0, -0.198, 1.423), 0.43, 0.151, "neon", "thin")
        box((0.381, -0.186, 1.02), (0.037, 0.143, 0.35), "brass")
        for s in (-1, 1):
            for z in [0.297, 0.802]:
                box((s * 1.67, -0.032, z), (1.86, 0.06, 0.378), "sage", 0.016)
for x, y in [(7.22, -1.83), (6.33, 9.07), (6.14, 24.1), (14.1, 4.21)]:
    cyl((x, y, 0.448), 0.291, 0.883, "iron", 20)
    for a, b in circle(26):
        rod((x + 0.3 * a, y + 0.3 * b, 0.12), (x + 0.3 * a, y + 0.3 * b, 0.811), 0.018, "sage")
    for z in [0.096, 0.811, 0.89]:
        ring((x, y, z), 0.31, 0.028, "iron")
    cyl((x, y, 0.904), 0.3, 0.018, "dark", 24)
# Recessed service doors, rosettes and brass number plates
with frame((5.91, 0, 0), pi / 2):
    for y in [2.113, 6.193]:
        for z in [3.4, 3.225]:
            rod((y - 1.34, -0.06, z), (y + 1.34, -0.06, z), 0.011, "iron")
        for i in range(5):
            egg((y - 1.19 + 0.6 * i, -0.08, 3.312), (0.054, 0.026, 0.053), "brass")
    for x in [2.1, 6.63]:
        light((x, -0.241, 3.413), 55, 1.74, "ffca8f", (x, 0.94, 0.88), "Canopy bounce")
