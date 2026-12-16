"""Main level south of the fish counter. The bridge crosses the falling
lane, then the Economy Market aisle returns east to the newsstand on First.
All dimensions are estimates, in metres in the street frame.
"""

random.seed(1916)
section("18 | Fish counter • south connection")
mat("coffee", "5c3220", 0.49, mottle=0.45, grain=14)
mat("quarry", "81573d", 0.42, mottle=0.18, grain=17)
mat("canopy", "a38a5a", 0.38, 0.56, mottle=0.11, grain=9)
mat("gilt", "dbb372", 0.32, 0.65, mottle=0.35, grain=12)
mat("wine", "64252c", 0.36)
mat("veal", "c34f49", 0.43, mottle=0.45, grain=34)
mat("tangerine", "fc802e", 0.25, 0, 0.15)
mat("schoolhouse", "ffdd9e", 0.32, 0, 3.8)


def cornice(w, z, k):
    for i, depth in enumerate([0.18, 0.23, 0.32]):
        box((0, 0, z + 0.058 * i), (w, depth, 0.059), k)


def serving_case(w, k):
    # Open-front refrigerator with a stepped, glazed display and a kick plate.
    box((0, 0.08, 0.46), (w, 0.85, 0.89), k, 0.012)
    for h in [0.11, 0.815]:
        box((0, -0.35, h), (w, 0.065, 0.112), "iron" if h < 0.4 else "tin")
    for h in [0.63, 0.91, 1.31]:
        box((0, -0.357, h), (w, 0.064, 0.042), "chrome")
    for side in [-1, 1]:
        box((side * (w / 2 - 0.022), 0.03, 1.105), (0.043, 0.78, 0.424), "chrome")
    box((0, 0.043, 1.326), (w, 0.788, 0.041), "tin")
    box((0, 0.07, 0.927), (w - 0.09, 0.781, 0.038), "white")
    box((0, -0.274, 1.281), (w - 0.09, 0.046, 0.032), "strip")
    muntins((0, -0.31, 1.113), w - 0.064, 0.376, "tin", 3, 1, clear=True)


def bottled(x, y, z, k, h=0.29):
    cyl((x, y, z + 0.38 * h), 0.047, 0.76 * h, k, 8)
    cyl((x, y, z + 0.82 * h), 0.047, 0.12 * h, k, 8, 0.019)
    cyl((x, y, z + 0.925 * h), 0.019, 0.09 * h, k, 8)
    cyl((x, y, z + 0.979 * h), 0.021, 0.058 * h, "brass", 8)
    cyl((x, y, z + 0.37 * h), 0.048, 0.33 * h, "cream", 8)


def grocer(w, deep, seed):
    # Back shelves kept shallow enough to see past the display from the aisle.
    box((0, deep + 0.17, 1.58), (w, 0.1, 2.47), "coffee")
    for row in range(5):
        z = 0.51 + row * 0.412
        box((0, deep, z), (w, 0.34, 0.049), "pine")
        box((0, deep - 0.17, z), (w, 0.024, 0.037), "gilt")
        for j in range(int(w / 0.175) - 1):
            x = 0.168 * j - w / 2 + 0.18
            k = ["wine", "green", "pack", "ink", "bordeaux", "fir", "maple"][(row + j // 5 + seed) % 7]
            if row == 3 and j % 5 != 0:
                bottled(x, deep - 0.05, z + 0.025, k, 0.31)
            elif j % 9 != 2:
                h = U(0.163, 0.328)
                box((x, deep - 0.012, z + 0.023 + h / 2), (0.146, 0.196, h), k)
                box((x, deep - 0.116, z + 0.02 + h / 2), (0.105, 0.014, h * 0.48), "paper")
                box((x, deep - 0.128, z + 0.036 + h / 2), (0.08, 0.012, h * 0.12), "paint")
        for i in (-1, 0, 1):
            box((i * w * 0.31, deep - 0.188, z), (0.16, 0.014, 0.063), "cream")
    for x in [-w / 2, 0, w / 2]:
        box((x, deep - 0.018, 1.48), (0.066, 0.31, 2.32), "maple")


with frame((-1.44, -9.47, 0), pi):
    grocer(5.95, 0.41, 2)
    board((0, -0.05, 2.882), 6.04, 0.79, "fir", "gilt")
    label("Don and Joe’s", (0, -0.101, 2.99), 3.01, 0.275, "cream", "italic")
    label("M E A T S", (0, -0.109, 2.69), 2.81, 0.214, "shade", "classic")
    for q in [-1, 1]:
        with frame((1.455 * q, -0.74, 0)):
            serving_case(2.88, "porcelain")
            for j in range(6):
                x = (j - 2.5) * 0.454
                box((x, 0.056, 0.97), (0.424, 0.62, 0.056), "slate")
                for i in range(4):
                    egg(
                        (x, 0.26 - 0.137 * i, 1.017),
                        (0.17, 0.094, 0.056),
                        pick(["veal", "crab", "wine"]),
                        9,
                        5,
                    )
                if j % 2 == 0:
                    tag(
                        ["BEEF", "LAMB", "PORK"][j // 2],
                        ["$12", "$18", "$10"][j // 2],
                        (x, -0.174, 1.111),
                        0.176,
                    )
    for x in [-2.42, -1.18, 0, 1.18, 2.42]:
        pendant(x, 2.38, -0.77, 0.142)
        light((x, -0.77, 2.28), 23, 0.46)
# White packing boxes and a low cart at the end of the fish stall.
with frame((-1.89, -5.362, 0), -0.19):
    for j in range(3):
        with frame((-0.684 * j, 0, 0), U(-0.12, 0.12)):
            for i in range(2 + j):
                box((0, 0, 0.135 + i * 0.258), (0.646, 0.434, 0.243), "snow", 0.012)
                box((0, 0, 0.244 + i * 0.258), (0.668, 0.455, 0.051), "white", 0.007)
                box((0, -0.224, 0.135 + i * 0.258), (0.287, 0.017, 0.112), "blue")
                label("WILD  •  WA", (0, -0.235, 0.132 + i * 0.258), 0.244, 0.05, "cream")
with frame((0.07, -5.42, 0), pi):
    board((0, 0, 3.07), 2.896, 0.571, "paint", "iron")
    label("LOWER LEVEL", (0, -0.054, 3.07), 2.16, 0.273, "neon", "thin")
    line([(1.122, -0.066, 3.245), (1.342, -0.066, 3.077), (1.122, -0.066, 2.91)], 0.026, "neon")
    for x in [-1.25, 1.25]:
        rod((x, 0, 3.37), (x, 0, 4.12), 0.012, "iron")
# A threshold of dark inlaid bands across the old tiled floor.
for j in range(4):
    box((1.34, -5.21 - 0.297 * j, 0.007), (7.97, 0.147, 0.008), "quarry")
with frame(PIVOT, ANGLE):
    section("19 | Over Market Theater • corner windows")
    # Cover both sides of the joint where the two building grids overlap.
    box((-0.038, -9.762, 0.002), (4.12, 11.64, 0.017), "tiles")
    box((-2.319, -11.431, 2.032), (0.24, 8.32, 4.16), "plaster")
    box((-2.14, -11.431, 0.445), (0.152, 8.32, 0.875), "pine")
    box((-2.032, -11.431, 0.946), (0.246, 8.32, 0.098), "coffee")
    for j in range(2):
        v = -8.332 - j * 1.97
        with frame((-2.128, v, 0), pi / 2):
            board((0, -0.014, 2.17), 1.81, 1.91, "fir", "maple")
            for q in range(3):
                flypost((-0.519 + q * 0.481, -0.054, 1.88 + U(-0.146, 0.146)), 0.416, 0.607)
            label(
                ["PIKE  PLACE", "MARKET NEWS", "SEATTLE", "EST.  1907"][j],
                (0, -0.06, 2.819),
                1.43,
                0.167,
                "cream",
                "roman",
            )
    # The butcher lettering faces down the long axis in the market interior view.
    with frame((-1.966, -12.828, 0), pi / 2):
        board((0, 0, 2.711), 3.664, 0.795, "fir", "gilt")
        label("Don and Joe’s", (0, -0.056, 2.88), 2.832, 0.264, "cream", "italic")
        label("M E A T S", (0, -0.056, 2.518), 2.773, 0.259, "schoolhouse", "classic")
        for j in range(3):
            x = (j - 1) * 1.112
            board((x, -0.042, 1.592), 1.066, 1.107, "slate", "maple")
            for i in range(4):
                label(
                    [
                        ["RIB EYE", "ROUND", "SIRLOIN", "CHUCK"],
                        ["PORK", "LOIN", "RIBS", "ROAST"],
                        ["LAMB", "CHOPS", "SHANKS", "LEG"],
                    ][j][i],
                    (x, -0.093, 1.91 - i * 0.214),
                    0.797,
                    0.128,
                    "white",
                    "slant",
                )
        for x in [-1.13, 1.13]:
            pendant(x, 3.077, -0.481, 0.12)
            light((x, -0.62, 2.93), 23, 0.38, "ffdbad", (x, 0, 1.58))
    with frame((0.23, -13.54, 0), pi):
        board((0, 0, 2.323), 2.287, 0.375, "fir", "brass")
        label("<    FIRST AVENUE", (0, -0.057, 2.321), 1.897, 0.171, "cream", "sans")
        for x in [-0.967, 0.967]:
            rod((x, 0, 2.49), (x, 0, 3.852), 0.012, "tin")
    with frame((2.467, -13.195, 0), pi / 2):
        board((0, 0, 2.994), 2.843, 0.451, "fir", "gilt")
        label("FISH MARKET    >", (0, -0.053, 2.993), 2.447, 0.206, "cream", "sans")
        for x in [-1.12, 1.12]:
            rod((x, 0, 3.228), (x, 0, 3.711), 0.012, "tin")
        with frame((0, 0.006, 0), pi):
            label("ECONOMY  MARKET", (0, -0.056, 2.993), 2.514, 0.222, "cream", "roman")
    # Pale cast-iron sash. An unobstructed view down toward Il Bistro.
    for v in [-9.54, -4.568]:
        box((1.956, v, 2.02), (0.184, 0.178, 4.06), "sage")
    box((1.871, -7.089, 0.804), (0.371, 4.94, 0.091), "maple")
    for i in range(5):
        with frame((1.692, -5.115 - i * 0.974, 0.854), pi / 2):
            for j in range(4):
                h = U(0.31, 0.62)
                x = 0.208 * j - 0.321
                box((x, 0, h * 0.5), (0.192, 0.165, h), pick(["paper", "pack", "paint", "pine"]))
                box((x, 0.092, h * 0.52), (0.126, 0.026, 0.157), "white")
    # Ceiling transitions from exposed beams at the fish counter to pendants.
    for j in range(8):
        v = -2.89 - j * 1.63
        box((-0.26, v, 3.962), (4.67, 0.143, 0.27), "sage")
        if j in (0, 3, 5):
            pendant(-0.16, 3.093, v, 0.185)
            light((-0.16, v, 2.97), 89, 0.86, "ffeac3")
    for u in [-1.557, 1.346]:
        for k in range(3):
            rod(
                (u + 0.142 * k, -13.82, 3.717),
                (u + 0.142 * k, -2.06, 3.717),
                0.031,
                "tin" if k else "paint",
            )
    with frame((-0.016, -4.955, 0), pi):
        board((0, 0, 3.155), 3.59, 0.64, "cream", "fir")
        label("ECONOMY  MARKET", (0, -0.061, 3.227), 3.127, 0.272, "fir", "roman")
        label("FIRST AVENUE    •    SHOPS & CAFÉS", (0, -0.061, 2.97), 2.523, 0.114, "wine", "sans")
        for x in [-1.47, 1.47]:
            rod((x, 0, 3.492), (x, 0, 4.17), 0.016, "iron")
    # The wall stops at the corner. Its return points down the aisle.
    with frame((-0.064, -15.24, 0), pi):
        box((0, 0.16, 2.08), (4.516, 0.321, 4.16), "masonry")
        grocer(3.97, -0.233, 5)
        board((0, -0.43, 2.986), 3.77, 0.776, "coffee", "gilt")
        label("MarketSpice", (0, -0.486, 3.036), 3.43, 0.358, "marigold", "italic")
        label("TEA  &  SPICES    •    SINCE 1911", (0, -0.485, 2.772), 2.48, 0.106, "cream")
        for j in range(5):
            x = (j - 2) * 0.734
            crate(x, -0.893, 0.02, 0.709, 0.735, 0.738)
            for i in range(9):
                xx, yy = x + (i % 3 - 1) * 0.199, -0.893 + (i // 3 - 1) * 0.197
                cyl(
                    (xx, yy, 0.897), 0.088, 0.262, ["crab", "green", "gold", "bordeaux", "maple"][j], 10
                )
                cyl((xx, yy, 0.894), 0.089, 0.103, "paper", 10)
                cyl((xx, yy, 1.036), 0.092, 0.026, "brass", 10)
            tag(["CHAI", "MINT", "CURRY", "CHILI", "CLOVE"][j], "$ 6", (x, -1.18, 1.105), 0.238, 3)
    light((-0.088, -13.12, 2.969), 112, 1.62, "ffddab", (0, -14.83, 1.584))


def bulb_strip(a, b, n, rad=0.036):
    a, b = V(a), V(b)
    beam(a, b, rad * 1.96, "gilt", 0.048)
    for i in range(n):
        p = a.lerp(b, (i + 0.5) / n)
        egg(p - V((0, 0, 0.041)), (rad, rad, rad * 1.32), "schoolhouse", 6, 4)


def return_aisle():
    box((17, -15.81, -0.151), (30.22, 12.72, 0.32), "quarry")
    box((17, -22.05, 2.05), (30.32, 0.28, 4.19), "masonry")
    box((17, -15.82, 4.068), (30.46, 12.67, 0.19), "rafters")
    box((17, -13.16, 3.842), (30.05, 4.331, 0.262), "canopy")
    # Rectangular quarry tiles, with long grout joints along the flow of traffic.
    for i in range(19):
        box((17, -15.656 + i * 0.28, 0.011), (30.17, 0.009, 0.004), "coffee")
    for i in range(67):
        box((2 + 0.454 * i, -13.164, 0.011), (0.009, 5.01, 0.004), "coffee")
    for v in [-15.208, -14.383, -12.06, -11.234]:
        bulb_strip((2.045, v, 3.641), (31.923, v, 3.641), 152, 0.042)
    for i in range(9):
        u = 3.3 + 3.4 * i
        with frame((u, -13.221, 3.598), pi / 4):
            box((0, 0, 0), (0.53, 0.53, 0.19), "gilt")
            box((0, 0, -0.076), (0.576, 0.576, 0.045), "coffee")
            for j in range(3):
                for k in range(3):
                    h = 0.132 if j == k == 1 else 0.077
                    egg(
                        ((j - 1) * 0.166, (k - 1) * 0.166, -0.154),
                        (0.056, 0.056, h),
                        "schoolhouse",
                        7,
                        5,
                    )
            light((0, 0, -0.312), 109, 1.43, "ffe7c0")
    for u in [2.09, 7.036, 12.022, 17.012, 22.023, 27.02, 31.992]:
        cyl((u, -11.029, 1.84), 0.088, 3.67, "fir")
        for h, r in [(0.087, 0.15), (1.162, 0.109), (3.32, 0.104), (3.55, 0.154)]:
            cyl((u, -11.029, h), r, 0.139, "sage")
        box((u, -10.303, 3.768), (0.162, 1.579, 0.328), "fir")
    box((17, -9.604, 0.806), (30, 0.391, 0.096), "maple")
    box((17, -9.52, 4.037), (30, 0.29, 0.252), "fir")
    # Open pediments between the small kitchens and a recessed atrium entrance.
    for side in [-1, 1]:
        anchor = 8.58 if side < 0 else 14.58
        box((anchor, -18.633, 2.03), (0.249, 7.09, 4.05), "plaster")
        for j in range(3):
            with frame((anchor - 0.154 * side, -16.71 - j * 1.655, 0), -side * pi / 2):
                muntins((0, 0, 1.81), 1.45, 2.1, "fir", 4, 4)
                box((0, -0.08, 0.702), (1.564, 0.19, 0.143), "maple")
    box((11.58, -15.39, 3.649), (6.1, 0.38, 0.671), "cream")
    for i in range(2):
        with frame((10.08 + i * 3, -15.38, 0), pi):
            for j in range(18):

                def arch(t, r):
                    return (cos(t * pi / 18) * r, -0.153, 2.041 + sin(t * pi / 18) * r * 0.871)

                beam(arch(j, 1.399), arch(j + 1, 1.399), 0.24, "cream")
                egg(
                    V(arch(j + 0.5, 1.395)) + V((0, -0.13, 0)),
                    (0.051, 0.052, 0.054),
                    "schoolhouse",
                    7,
                    4,
                )
            for x in [-1.413, 1.413]:
                box((x, 0, 1.028), (0.212, 0.424, 2.056), "cream")
                box((x, 0, 2.037), (0.29, 0.522, 0.139), "white")
                box((x, 0, 0.178), (0.271, 0.487, 0.356), "granite")
    with frame((11.58, -20.84, 0), pi):
        grocer(5.573, 0.84, 3)
        serving_case(5.28, "pine")
        board((0, -0.084, 2.823), 4.69, 0.601, "fir", "maple")
        label("ECONOMY   ATRIUM", (0, -0.141, 2.836), 4.021, 0.317, "cream", "roman")
        for x in [-1.88, -0.82, 0.82, 1.88]:
            pendant(x, 2.296, -0.22, 0.136)
            light((x, -0.456, 2.195), 43, 0.427)
    light((11.63, -18, 3.58), 181, 2.4, "f3f5ff")
    # Main storefronts. Shop windows sit behind the columns instead of closing off the aisle.
    for u, w, title, sub, k in [
        (5.34, 6.47, "Daily Dozen", "DOUGHNUT COMPANY", "paint"),
        (17.39, 5.58, "CHOCOLATES", "TRUFFLES   •   TOFFEE   •   CARAMELS", "wine"),
        (22.91, 5.46, "DELAURENTI", "FOOD  &  WINE", "slate"),
        (28.78, 6.24, "DELAURENTI", "CHEESE   •   CHARCUTERIE", "slate"),
    ]:
        with frame((u, -15.605, 0), pi):
            box((0, 2.424, 2.063), (w, 0.273, 4.16), "masonry")
            box((0, 0.056, 3.381), (w, 0.56, 1.308), "pine")
            for x in [-w / 2 + 0.038, w / 2 - 0.038]:
                box((x, 1.19, 1.438), (0.132, 2.897, 2.894), "fir")
                box((x, -0.252, 1.85), (0.179, 0.272, 3.7), "maple")
            grocer(w - 0.204, 1.967, int(u))
            board((0, -0.31, 3.007), w - 0.53, 0.876, k, "gilt")
            label(
                title,
                (0, -0.361, 3.124),
                min(w - 0.944, 3.58),
                0.344,
                "shade",
                "italic" if u < 6 else "classic",
            )
            label(sub, (0, -0.368, 2.792), 3.31, 0.136, "cream")
            cornice(w, 3.491, "maple")
            serving_case(w - 0.306, "pine" if u < 6 else "slate")
            for j in range(9):
                x = (j - 4) * (w - 0.715) / 9
                if u < 6:
                    box((x, 0, 0.976), (0.55, 0.651, 0.054), "tin")
                    for a in range(4):
                        for b in range(4):
                            ring(
                                (x + 0.126 * (a - 1.5), 0.136 * (b - 1.5), 1.033),
                                0.039,
                                0.026,
                                ["maple", "coffee", "butter"][j % 3],
                                8,
                            )
                elif u > 18:
                    for b in range(2):
                        cyl(
                            (x, 0.29 * b - 0.102, 1.031),
                            0.139,
                            0.121,
                            pick(["butter", "orange", "cream"]),
                            14,
                        )
                        cyl(
                            (x, 0.29 * b - 0.102, 1.105),
                            0.139,
                            0.031,
                            pick(["wine", "paper", "gold"]),
                            14,
                        )
                    if j % 3:
                        bottled(x, 0.114, 1.349, "kelp", 0.351)
                        bottled(x + 0.122, 0.152, 1.349, "wine", 0.312)
                else:
                    for b in range(3):
                        for a in range(4):
                            box(
                                (x + 0.103 * (a - 1.5), 0.144 * b - 0.087, 1.054),
                                (0.096, 0.127, 0.189),
                                pick(["gilt", "wine", "coffee", "pack"]),
                            )
                if j in [1, 4, 7]:
                    tag(
                        ["SUGAR", "GLAZED", "CINNAMON"][j // 3]
                        if u < 6
                        else ("TRUFFLE" if u < 18 else "CHEESE"),
                        "$ 5",
                        (x, -0.2, 1.175),
                        0.213,
                        3,
                    )
            for x in [-1.74, 0, 1.74]:
                pendant(x, 2.404, -0.47, 0.175)
                light((x, -0.507, 2.292), 43, 0.51, "ffddbb")
            if u in [5.34, 17.39]:
                for x in [-1.324, 1.324]:
                    chalk(
                        (x, 1.315, 1.961),
                        "Fresh daily",
                        ["ASSORTED", "HALF DOZEN", "ONE DOZEN", "TO GO"],
                        1.772,
                        1.093,
                    )
            else:
                for j in range(9):
                    x = 0.195 * j - 0.98
                    rod((x, 0.658, 2.733), (x, 0.658, 2.391), 0.008, "paper")
                    egg((x, 0.658, 2.127), (0.083, 0.087, U(0.25, 0.336)), "wine", 8, 5)
                    for z in [1.987, 2.104, 2.276]:
                        ring((x, 0.658, z), 0.081, 0.005, "paper", 8)
    # Small signs perpendicular to the storefronts mark the side openings.
    for u, text, k in [
        (7.746, "Daily Dozen", "paint"),
        (14.759, "TRUFFLES", "wine"),
        (23.377, "DELI", "fir"),
    ]:
        with frame((u, -14.434, 2.824), pi / 2):
            rod((-0.537, 0, 0.549), (0.342, 0, 0.549), 0.026, "iron")
            for x in [-0.272, 0.272]:
                rod((x, 0, 0.308), (x, 0, 0.856), 0.012, "brass")
            rod((0, -0.055, 0), (0, 0.055, 0), 0.441, k, 28)
            for side in [0, pi]:
                with frame((0, 0, 0), side):
                    ring((0, -0.064, 0), 0.392, 0.022, "gilt", 28, "y")
                    label(text, (0, -0.069, 0), 0.686, 0.141, "cream", "italic")
                    for z in [-0.161, 0.161]:
                        box((0, -0.068, z), (0.458, 0.012, 0.014), "gold")
    flush("South shops • arched passage")
    for i, title in enumerate(
        [
            "HOT  COFFEE",
            "FRESH  BAKED",
            "SEATTLE  BAGEL",
            "SQUEEZED  JUICE",
            "MARKET  GIFTS",
            "PIKE  PLACE  NEWS",
        ]
    ):
        # Glass behind each counter makes both legs visible from the head of Lower Pike.
        with frame((4.554 + i * 4.955, -11.17, 0)):
            box((0, 0.152, 0.538), (4.694, 0.875, 1.066), "pine")
            box((0, 0.13, 1.098), (4.78, 0.946, 0.093), "maple", 0.014)
            box((0, -0.321, 0.87), (4.711, 0.096, 0.096), "gilt")
            for x in [-2.264, -1.14, 0, 1.14, 2.264]:
                box((x, -0.31, 0.467), (0.063, 0.058, 0.71), "coffee")
            box((0, 0.178, 3.077), (4.909, 0.173, 0.606), "fir")
            board((0, 0.061, 3.073), 4.301, 0.55, "cream", "maple")
            label(title, (0, 0.017, 3.079), 3.443, 0.289, "wine" if i % 2 else "fir", "classic")
            for x in [-1.94, -1.151, -0.362, 0.401, 1.184, 1.967]:
                pendant(x, 2.51, -0.353, 0.132)
            light((0, -0.524, 2.366), 66, 1.19, "ffedca", length=3.495)
            # Register and two-deep sloped trays.
            box((-1.813, 0.102, 1.223), (0.531, 0.36, 0.143), "iron")
            with frame((-1.808, 0.118, 1.44), 0, 0.236):
                box((0, 0, 0), (0.377, 0.067, 0.249), "slate")
                box((0, -0.04, 0), (0.324, 0.017, 0.205), "sky glass")
            for j in range(3):
                with frame((-0.869 + j * 1.18, 0.071, 1.15)):
                    if i in (1, 2):
                        for row in range(2):
                            box((0, 0.061, 0.035 + 0.251 * row), (1.102, 0.619, 0.033), "tin")
                            for a in range(5):
                                for b in range(3):
                                    p = ((a - 2) * 0.196, (b - 1) * 0.19, 0.13 + row * 0.251)
                                    if i == 2:
                                        ring(p, 0.067, 0.032, "maple" if row else "pack", 9)
                                    else:
                                        egg(
                                            p,
                                            (0.091, 0.113, 0.076),
                                            pick(["pack", "maple", "coffee"]),
                                            8,
                                            5,
                                        )
                        for x in [-0.524, 0.524]:
                            box((x, 0.327, 0.263), (0.024, 0.033, 0.479), "tin")
                    elif i in (0, 3):
                        for b in range(3):
                            for a in range(6):
                                x, y = (a - 2.5) * 0.146, (b - 1) * 0.159
                                cyl(
                                    (x, y, 0.103),
                                    0.05,
                                    0.197,
                                    ["tangerine", "rose", "yellow"][j] if i == 3 else "cream",
                                    9,
                                    0.066,
                                )
                                cyl((x, y, 0.21), 0.069, 0.017, "white", 9)
                                if i == 3:
                                    rod((x, y, 0.199), (x + 0.03, y, 0.323), 0.007, "red")
                                else:
                                    cyl((x, y, 0.106), 0.062, 0.084, "pack", 9)
                    else:
                        crate(0, 0.02, 0, 1.096, 0.628, 0.246)
                        for a in range(6):
                            for b in range(3):
                                x, y = (a - 2.5) * 0.164, (b - 1) * 0.166
                                h = 0.378 + 0.097 * b
                                box(
                                    (x, y, h / 2),
                                    (0.151, 0.135, h),
                                    pick(["paper", "ink", "fir", "gold", "wine"]),
                                )
                                box((x, y - 0.072, h - 0.102), (0.112, 0.017, 0.089), "canvas")
                    tag(
                        ["DRIP", "ROLL", "BAGEL", "JUICE", "LOCAL", "PRINTS"][i],
                        "$ 4",
                        (0.173, -0.277, 0.32),
                        0.205,
                        i % 4,
                    )
            if i in [0, 3]:
                chalk(
                    (1.674, 0.832, 2.127),
                    "Takeaway",
                    ["SMALL   $4", "LARGE   $6", "SPECIALS", "ICED   $5"],
                    1.184,
                    1.183,
                )
            else:
                for j in range(5):
                    box((1.967 - 0.236 * j, 1.177, 1.117), (0.219, 0.326, 0.647), "pack")
    flush("Window shops • displays and lights")


with frame(PIVOT, ANGLE):
    section("20 | Economy Market • First Avenue aisle")
    return_aisle()


def newspapers():
    # Hinged covers, leaning wire racks and rows of offset postcard stock.
    for x in [-0.307, 0.307]:
        rod((x, 0, 0), (x, 0.303, 1.612), 0.019, "tin")
        rod((x, 0.303, 1.612), (x, 0.533, 0), 0.022, "iron")
    for i in range(5):
        with frame((0, 0.069 + i * 0.043, 0.223 + 0.265 * i), 0, -0.198):
            box((0, 0, 0), (0.65, 0.063, 0.294), "ink")
            for j in range(3):
                with frame(((j - 1) * 0.201, -0.064, 0.086), 0, 0, U(-0.08, 0.08)):
                    box((0, 0, 0), (0.193, 0.066, 0.263), "paper")
                    box(
                        (0, -0.034, -0.014),
                        (0.178, 0.012, 0.161),
                        pick(["fir", "aqua", "wine", "blue", "ink"]),
                    )
                    box((0, -0.036, 0.091), (0.166, 0.01, 0.047), pick(["red", "maple", "fir"]))
                    box((0.034, -0.041, -0.043), (0.066, 0.009, 0.044), "white")
            rod((-0.327, -0.158, -0.051), (0.327, -0.158, -0.051), 0.012, "tin")
    board((0, 0.269, 1.723), 0.713, 0.214, "cream", "fir", 0.019)
    label("SEATTLE", (0, 0.222, 1.72), 0.622, 0.124, "wine", "classic")


def avenue():
    # First Avenue runs along v. The arcade opens between two shopfronts.
    box((34.276, -19.96, -0.129), (4.476, 20.88, 0.235), "cement")
    for i in range(10):
        box((34.308, -9.61 - i * 1.912, -0.011), (4.367, 0.022, 0.012), "lead")
        box((36.517, -10.557 - i * 1.912, -0.064), (0.249, 1.894, 0.162), "granite", 0.009)
    box((32.181, -15.849, 3.963), (4.514, 12.87, 0.238), "fir")
    with frame((32.176, -12.986, 0), pi / 2):
        for x in [-9.072, -6.247, -3.31, -1.825, 1.81, 3.397]:
            box((x, 0.112, 1.87), (0.175, 0.32, 3.761), "fir")
            box((x, 0.112, 0.228), (0.265, 0.427, 0.456), "iron")
        for i in range(3):
            x = -7.881 + 2.478 * i
            window(x, 6.524, 1.756, 1.904, "iron", -0.026)
            muntins((x, 0.044, 1.62), 2.432, 2.914, "fir", 4, 3)
            box((x, 0.027, 0.221), (2.46, 0.18, 0.413), "fir")
        for x in [-2.537, 2.594]:
            muntins((x, 0.092, 1.547), 1.462, 2.713, "fir", 2, 4, clear=True)
            box((x, 0.042, 0.214), (1.493, 0.164, 0.425), "fir")
            window(x, 6.524, 1.433, 1.904, "iron", -0.026)
        for z, k in [(4.123, "cream"), (4.317, "sage"), (8.87, "iron"), (9.046, "cream")]:
            box((-2.947, -0.01, z), (12.892, 0.516, 0.159), k)
        box((-2.95, -1.038, 3.698), (12.87, 2.374, 0.16), "fir")
        box((-2.95, -2.216, 3.714), (12.87, 0.096, 0.359), "sage")
        bulb_strip((-9.366, -2.198, 3.522), (3.431, -2.198, 3.522), 58, 0.048)
        for j in range(9):
            x = 3.33 - j * 1.55
            box((x, -1.11, 3.613), (0.051, 2.12, 0.089), "iron")
            rod((x, -0.19, 4.422), (x, -2.146, 3.825), 0.021, "iron")
        board((-0.31, -0.268, 3.037), 6.43, 0.806, "fir", "gilt")
        label("Pike Place Market  Entrance", (-0.31, -0.32, 3.049), 5.829, 0.408, "cream", "classic")
        board((-6.344, -0.193, 3.024), 5.474, 0.634, "slate", "gilt")
        label("DELAURENTI", (-6.344, -0.25, 3.056), 3.213, 0.326, "cream", "classic")
        for q in [-1, 1]:
            with frame((q * 1.731, 0.571, 0), -q * 0.056):
                box((0, 0, 0.244), (0.105, 1.026, 0.489), "fir")
                for z in [0.521, 1.194, 2.469]:
                    box((0, 0, z), (0.113, 1.026, 0.087), "fir")
                box((0, 0.471, 1.33), (0.094, 0.083, 2.421), "fir")
                rod((-q * 0.076, -0.304, 1.058), (-q * 0.076, 0.294, 1.058), 0.024, "brass")
            with frame((2.965, -1.112, 2.941), q * pi / 2):
                board((0, 0, 0), 1.636, 0.575, "iron", "iron")
                label("NEWS", (0, -0.053, 0.062), 1.324, 0.294, "marigold", "thin")
                label("papers  •  magazines", (0, -0.053, -0.172), 1.292, 0.085, "cream")
        for j, x in enumerate([-3.011, -2.271, 2.316, 3.12]):
            with frame((x, -0.97 if j != 3 else -1.354, 0), [0.185, 0.42, -0.22, 0.472][j]):
                newspapers()
        for x in [-7.06, -4.27, 0.072, 2.65]:
            light((x, -1.024, 3.415), 72, 0.83, "ffcb93")
    # The rounded end of the outdoor canopy stands clear of the newsstand.
    with frame((28.923, -0.763, 0)):
        box((0, 0, 1.181), (4.42, 1.49, 2.363), "canvas")
        for h in [0.081, 0.873, 2.336, 2.581]:
            box((0, 0, h), (4.546, 1.607, 0.163), "fir")
        for side in [-1, 1]:
            with frame((0, 0.759 * side, 0), pi if side == 1 else 0):
                for j in range(7):
                    box((-2.19 + 0.73 * j, -0.046, 1.208), (0.069, 0.096, 2.419), "fir")
                muntins((0, -0.061, 1.619), 4.305, 1.28, "iron", 6, 2)
                box((0, -0.108, 0.921), (4.53, 0.247, 0.077), "sage")
                board((0, -0.046, 2.454), 3.63, 0.307, "fir", "sage")
                label("MARKET  INFORMATION", (0, -0.101, 2.458), 3.243, 0.18, "cream", "sans")
            with frame((side * 2.237, 0, 0), side * pi / 2):
                board((0, -0.036, 1.49), 1.237, 1.449, "cream", "fir")
                label("MARKET", (0, -0.093, 2.016), 0.954, 0.203, "fir", "roman")
                label("i", (0, -0.103, 1.372), 0.24, 0.803, "paint", "classic")
        box((0, 0, 2.713), (4.695, 1.649, 0.154), "sage")
    # Globes, a pedestrian signal and trolley wires frame the view back to the clock.
    for v in [-10.785, 16.44]:
        with frame((36.198, v, 0), pi / 2):
            cyl((0, 0, 2.568), 0.098, 5.156, "iron")
            for h, r, l in [
                (0.374, 0.237, 0.744),
                (0.802, 0.157, 0.194),
                (3.821, 0.162, 0.185),
                (4.732, 0.17, 0.218),
            ]:
                cyl((0, 0, h), r, l, "iron")
            for j in range(4):
                with frame((0, 0, 4.232), j * pi / 2):
                    rod((0, 0, 0), (0.482, 0, 0.198), 0.046, "iron")
                    cyl((0.482, 0, 0.237), 0.093, 0.106, "iron")
                    egg((0.482, 0, 0.452), (0.196, 0.196, 0.201), "shade", 12, 7)
            egg((0, 0, 5.231), (0.251, 0.251, 0.258), "shade", 14, 8)
            board((0.497, -0.128, 3.741), 1.368, 0.344, "fir", "cream", 0.013)
            label("Pike St", (0.473, -0.179, 3.75), 1.023, 0.229, "white", "thin")
            box((0, -0.203, 2.784), (0.545, 0.327, 0.635), "ink")
            label("WALK", (0, -0.389, 2.762), 0.461, 0.164, "strip", "bold")
            board((0, -0.125, 1.778), 0.469, 0.69, "white", "iron", 0.02)
            for j, title in enumerate(["ONE", "WAY", ">"]):
                label(title, (0, -0.169, 1.959 - 0.174 * j), 0.359, 0.141, "ink", "bold")
    for u in (37.38, 39.4, 46.2, 48.14):
        rod((u, -31, 7.13), (u, 32, 7.13), 0.018, "tar")
    for v in [-15.24, -6.05, 9.61, 21.42]:
        rod((31, v, 7.22), (56, v, 7.22), 0.014, "iron")
    for k in range(8):
        box((37.7 + 1.79 * k, -9.76, -0.029), (0.761, 3.261, 0.014), "canvas")
    front((55.22, -24, 0), -pi / 2, 16.44, 15.94, "masonry", "FIRST   &   PIKE", 4)
    front((55.43, 18.12, 0), -pi / 2, 19.56, 16.318, "plaster", "COFFEE   •   TEA", 4)
    front((31.97, -27.97, 0), pi / 2, 11.772, 9.056, "plaster", "PIKE  PLACE  MARKET", 2)


with frame(PIVOT, ANGLE):
    section("21 | First Avenue • newsstand and information booth")
    avenue()
