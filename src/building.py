section("01 | Pike Street • paving")
box((0, 16, -0.135), (11.5, 53, 0.27), "tiles")
# The lower street passes beneath the upper arcade. Keep that void open.
box((6.36, 19.9, -0.136), (1.23, 45.22, 0.27), "cement")
box((11.30, 25, -0.221), (8.72, 55.38, 0.38), "cobbles")
box((24.72, 24, -0.16), (19, 35, 0.30), "cement")
box((0, -12, -0.15), (11.48, 5, 0.29), "cement")
for x in [6.95, 15.03]:
    for i in range(30):
        y = -12 + i * 2
        if y < 0 or (x > 10 and y < 10):
            continue
        box((x, y, -0.042), (0.25, 1.985, 0.10), "cement", 0.009)
        if i % 3 == 0:
            box((x + (0.32 if x < 10 else -0.32), y, -0.028), (0.38, 0.52, 0.009), "iron")
            for j in range(9):
                box(
                    (x + (0.32 if x < 10 else -0.32), y - 0.22 + 0.055 * j, -0.019),
                    (0.34, 0.017, 0.012),
                    "tin",
                )
for y in range(-10, 42, 5):
    for x in (-1.59, 1.59):
        box((x, y + 2.5, 0.002), (0.066, 5, 0.006), "bordeaux")
        box((x * 0.963, y + 2.5, 0.002), (0.021, 5, 0.007), "brass")
for y in [-2, 14, 34]:
    cyl((11, y, -0.021), 0.38, 0.021, "iron", 40)
    ring((11, y, -0.009), 0.31, 0.012, "tin", 36)
    for j in range(10):
        box((11, y - 0.19 + 0.042 * j, -0.008), (0.45, 0.012, 0.007), "tin")

section("02 | Main Arcade • fabric")
box((0, 16, 4.63), (11.9, 53, 0.26), "rafters")
box((-5.63, 16, 0.57), (0.33, 53, 1.14), "sage")
box((-5.63, 16, 3.95), (0.33, 53, 1.2), "plaster")
box((-5.63, -3, 2.2), (0.36, 15, 4.4), "masonry")
box((-1.72, -10.35, 2.2), (8.06, 0.33, 4.5), "masonry")
box((0, 42.44, 2.2), (11.5, 0.33, 4.5), "sage")
for row in range(10):
    y = -7.5 + row * 5
    if row >= 3:
        for i in range(5):
            yy = y - 2 + i
            box((-5.51, yy, 2.32), (0.10, 0.07, 2.55), "sage")
            for z in [1.23, 2.85, 3.36]:
                box((-5.51, yy, z), (0.14, 1, 0.084), "sage")
            box((-5.53, yy + 0.5, 2.34), (0.10, 0.032, 2.1), "white")
    if y >= 12 and y != 27.5:
        box((5.26, y, 0.62), (0.22, 5, 1.22), "fir")
        box((5.26, y, 3.7), (0.22, 5, 1.54), "sage")
        for i in range(6):
            yy = y - 2.08 + i * 0.833
            box((5.3, yy, 2.1), (0.052, 0.811, 1.93), "windows")
            box((5.35, yy - 0.416, 2.1), (0.13, 0.054, 1.96), "cream")
        for z in (1.15, 2.68, 3.05, 3.75):
            box((5.39, y, z), (0.17, 5, 0.075), "cream")
        with frame((5.45, y, 3.51), pi / 2):
            label(
                [
                    "MARKET GRILL",
                    "THE CREAMERY",
                    "FRESH FLOWERS",
                    "SEATTLE  •  WA",
                    "FRUIT & PRODUCE",
                    "MARKET SPICE",
                    "CITY FISH CO.",
                    "PIKE PLACE",
                    "ESPRESSO",
                    "FARM STAND",
                ][row],
                (0, -0.01, -0.09),
                3.52,
                0.28,
                "cream",
                "roman",
            )
        with frame((5.89, y, 3.16), 0, 0, 0.31):
            box((0, 0, 0), (1.25, 4.98, 0.047), "awning")
            for j in range(12):
                box((0, j * 0.41 - 2.25, 0.027), (1.26, 0.042, 0.015), "canvas")
        box((6.47, y, 2.87), (0.06, 5, 0.23), "awning")
    box((0, y, 4.22), (11.4, 0.16, 0.38), "fir")
    for i in range(4):
        box((0, y - 1.89 + i * 1.25, 4.4), (11.5, 0.10, 0.17), "sage")
    for x in (-5.34, -3.37, 3.43, 5.35):
        if (abs(x) < 4 and -5 < y < 5) or (x > 4 and y < -5):
            continue
        cyl((x, y, 2.02), 0.115, 4.04, "sage", 16)
        for z, r, h in [
            (0.19, 0.17, 0.38),
            (0.4, 0.15, 0.07),
            (3.62, 0.14, 0.08),
            (3.77, 0.17, 0.23),
            (3.93, 0.21, 0.085),
        ]:
            cyl((x, y, z), r, h, "fir", 16)
        box((x, y, 4), (0.63, 0.45, 0.13), "sage")
        for sign in [-1, 1]:
            beam((x, y, 3.59), (x, y + sign * 0.58, 4.03), 0.09, "sage")
        for i in range(3):
            cyl((x, y, 0.55 + 0.15 * i), 0.119, 0.018, "tin")
        if abs(x) < 4:
            with frame((x, y, 1.59), pi / 2 if x < 0 else -pi / 2):
                box((0, -0.118, 0), (0.16, 0.018, 0.24), "cream")
                label(str(100 + row * 3), (0, -0.131, 0), 0.127, 0.075, "bordeaux", "bold")
for x in [-4.2, -3.37, -1.44, 1.44, 3.43, 4.2]:
    box((x, 16, 4.04), (0.18, 52.8, 0.26), "sage")
    box((x, 16, 3.898), (0.26, 52.8, 0.055), "fir")
    if abs(x) < 2:
        for i in range(130):
            y = -9.95 + i * 0.4
            cyl((x, y, 3.828), 0.043, 0.12, "iron")
            egg((x, y, 3.755), (0.048, 0.048, 0.063), "bulb", 8, 5)
        for i in range(13):
            light((x, -8 + i * 4, 3.59), 26, 0.19, "ffca80", name="Arcade • marquee", length=3.6)
for x, z, r, key in [
    (-2.66, 3.85, 0.085, "iron"),
    (-2.45, 3.79, 0.051, "paint"),
    (-0.42, 4.01, 0.072, "tin"),
    (0.33, 4.02, 0.036, "iron"),
    (2.62, 3.76, 0.045, "tin"),
    (2.78, 3.83, 0.074, "paint"),
]:
    rod((x, -10, z), (x, 42, z), r, key, 12)
    for y in range(-9, 42, 2):
        rod((x, y, z), (x, y + 0.075, z), r + 0.016, "iron", 12)
for i in range(14):
    y = -8 + i * 3.7
    rod((0, y, 4.1), (0, y, 3.49), 0.018, "iron")
    cyl((0, y, 3.48), 0.105, 0.18, "iron")
    cyl((0, y, 3.34), 0.254, 0.095, "tin", 24, 0.115)
    egg((0, y, 3.24), (0.235, 0.235, 0.157), "shade", 20, 9)
    ring((0, y, 3.30), 0.235, 0.019, "iron")
    light((0, y, 3.02), 24, 0.34, "ffdcaa")
    if i % 2 == 0:
        for x in [-4.94, 4.86]:
            light(
                (x, y, 2.72),
                92,
                2.4,
                "dbeaff" if x < 0 else "ffc888",
                (0, y, 1.38),
                "Daylight / bounce",
            )
for y in [-7.5, 2.5, 12.5, 22.5, 32.5]:
    for x in [-4.5, 4.6]:
        box((x, y, 3.93), (0.32, 2.87, 0.09), "iron")
        for i in [-1, 1]:
            rod((x + 0.083 * i, y - 1.4, 3.86), (x + 0.083 * i, y + 1.4, 3.86), 0.037, "strip")
# Water, distant foothills, pier pilings seen through the west windows

for y in range(-12, 62, 4):
    cyl((-13, y, -5), 0.25, 10, "pine")
    box((-13, y, 0.15), (0.45, 4, 0.28), "rafters")
# Painted steel main canopy, flower rail and neighboring facades
section("03 | Pike Place • storefronts")


def window(x, z, w, h, wall="paint", depth=0):
    box((x, depth - 0.037, z), (w, 0.07, h), pick(["windows", "sky glass", "ink", "windows"]))
    for u in (-0.5, 0, 0.5):
        box((x + w * u, depth - 0.086, z), (0.054, 0.088, h + 0.08), wall)
    for v in (-0.5, 0.12, 0.5):
        box((x, depth - 0.089, z + v * h), (w + 0.06, 0.094, 0.065), wall)
    box((x, depth - 0.102, z - h * 0.5), (w + 0.21, 0.22, 0.09), "plaster")


def front(p, yaw, w, h, wall, name, stories, base=0):
    with frame(p, yaw):
        box((0, 0.88, (h + base) * 0.5), (w, 1.76, h - base), wall)
        for z, t in [(h - 0.4, 0.19), (h, 0.22), (h + 0.19, 0.08), (3.62 + base, 0.14)]:
            if z < h + 0.2:
                box((0, -0.16, z), (w + 0.24, 0.49, t), "plaster" if wall == "masonry" else "sage")
        count = int(w / 3.05)
        for i in range(count):
            x = -w / 2 + w / count * (i + 0.5)
            for j in range(stories):
                window(x, h - 1.88 - j * 2.94, 1.59, 1.68, "paint" if wall == "plaster" else "cream")
            if not base:
                window(x, 1.55, w / count - 0.34, 2.63, "fir")
            if i % 2 == 0:
                box((x - w / count * 0.5, -0.125, (h + base) / 2), (0.38, 0.27, h - base), wall)
                box((x - w / count * 0.5, -0.16, h - 0.63), (0.55, 0.35, 0.33), "plaster")
        if not base:
            box((0, -0.2, 3.13), (w, 0.33, 0.75), "fir")
            label(name, (0, -0.38, 3.15), min(len(name) * 0.31, w * 0.79), 0.37, "cream", "classic")
            with frame((0, -0.72, 2.56), 0, 0.25):
                box((0, 0, 0), (w, 1.45, 0.08), "awning")
                box((0, -0.7, -0.09), (w, 0.08, 0.23), "awning")


front((2.42, 8.56, 4.72), pi / 2, 17.2, 7.33, "plaster", "", 2, 0.01)
front((2.42, 31.5, 4.72), pi / 2, 28.55, 3.35, "masonry", "", 1, 0.01)
for _ in range(28):
    pick(["windows", "sky glass", "ink", "windows"])
for x, y, w, h, name in [
    (15.7, 10, 13, 11, "CORNER   MARKET"),
    (15.7, 23, 13, 14, "DAILY   DOZEN"),
    (15.7, 37, 15, 10, "COFFEE   •   TEA"),
    (15.7, -14, 14, 12, "ECONOMY   MARKET"),
]:
    if y == 10 or y < 0:
        for _ in range(12):
            pick(["windows", "sky glass", "ink", "windows"])
        continue
    front((x, y if y != -14 else -17.2, 0), -pi / 2, w, h, "masonry", name, 2 if h < 12 else 3)
front((8, 49, 0), 0, 30, 14, "masonry", "PIKE   PLACE", 3)


for _ in range(12):
    pick(["windows", "sky glass", "ink", "windows"])
for i in range(10):
    x = 78 + U(0, 13)
    y = i * 7 - 27
    h = U(13, 38)
    box((x, y, h / 2), (9, 9, h), "cement")
    for j in range(int(h / 3)):
        box((x - 4.54, y, j * 3 + 1), (0.1, 8.85, 1.76), "windows")
for y in [1.1, 13, 22.8, 29.4, 37.5]:
    x = 6.72
    cyl((x, y, 0.435), 0.073, 0.87, "paint", 12)
    cyl((x, y, 0.8), 0.078, 0.062, "cream")
    egg((x, y, 0.86), (0.073, 0.073, 0.055), "paint")
    cyl((x, y, 0.065), 0.122, 0.13, "iron")
for y in [9.6, 18.8, 33.1, 39.1]:
    x = 14.28
    cyl((x, y, 2.16), 0.083, 4.32, "fir", 12)
    cyl((x, y, 0.42), 0.22, 0.84, "iron", 12, 0.12)
    for j in [-1, 0, 1]:
        rod((x, y, 3.43), (x, y + j * 0.44, 3.94), 0.041, "iron")
        egg((x, y + j * 0.44, 4.08 + (j == 0) * 0.45), (0.208, 0.208, 0.242), "shade", 12, 8)
    # Hanging basket
    cyl((x, y, 3.2), 0.36, 0.29, "iron", 12, 0.44)
    for j in range(58):
        a = U(0, tau)
        r = U(0.21, 0.52)
        egg(
            (x + r * cos(a), y + r * sin(a), U(2.85, 3.49)),
            (0.132, 0.125, 0.13),
            pick(["kelp", "green", "harvest", "rose", "green", "lilac"]),
            7,
            4,
        )
for y in [16, 34]:
    line([(5.32 + i, y + 0.14 * i, 6.08 + 0.022 * (i - 5.3) ** 2) for i in range(12)], 0.012, "iron")
    for i in range(13):
        rod(
            (5.37 + i * 0.85, y + 0.12 * i, 6.08 + 0.022 * (i * 0.85 - 5.3) ** 2),
            (5.37 + i * 0.85, y + 0.12 * i, 5.97 + 0.022 * (i * 0.85 - 5.3) ** 2),
            0.025,
            "iron",
        )
        egg(
            (5.37 + i * 0.85, y + 0.12 * i, 5.94 + 0.022 * (i * 0.85 - 5.3) ** 2),
            (0.05, 0.05, 0.07),
            "bulb",
            8,
            5,
        )
# street-facing fascia; use +90 degrees so local right points up Pike Place
with frame((5.76, 0, 0), pi / 2):
    box((16, 0.1, 4.39), (52.4, 0.52, 0.69), "plaster")
    for z in [4.09, 4.23, 4.58, 4.74]:
        box((16, -0.16, z), (52.6, 0.089, 0.043), "sage")
    for i in range(52):
        cyl((i - 9.5, -0.25, 4.37), 0.056, 0.078, "iron")
    for y in [-5.8, 14.1, 26.3, 37.3]:
        box((y, 0, 4.875), (7.8, 0.4, 0.28), "fir")
        for j in range(207):
            u = y + U(-3.85, 3.85)
            z = U(5.06, 5.41)
            rod(
                (u, 0, 4.96),
                (u + U(-0.08, 0.08), 0, z),
                0.018,
                pick(["green", "kelp", "harvest"]),
                4,
                0.003,
            )
            if j % 3 == 0:
                egg(
                    (u, -0.027, z),
                    (0.05, 0.055, 0.046),
                    pick(["yellow", "rose", "white", "yellow"]),
                    6,
                    4,
                )
