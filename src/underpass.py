"""Lower Pike looking uphill. Called inside the street frame in street.py.

Bohonus panoramas 1666, 2450, 0862, 3156 and 3826. Distances are interpreted
from the sequence of views. Use a local datum at the bottom of the ramp.
"""

mat("limewash", "e4daca", 0.87, mottle=0.169, grain=9)
mat("vitreous", "16352e", 0.28, 0.26, mottle=0.28, grain=16)
mat("vault", "666963", 0.56, 0.39, mottle=0.44, grain=18)
mat("amber pane", "bf6040", 0.22, 0.24, 0.22, mottle=0.51, grain=3.4)
mat("dull pane", "774c32", 0.24, 0.27, 0.28, mottle=0.54, grain=5)
mat("opal", "e3ffd1", 0.18, 0, 6.7)


def coffee_bay():
    # The entrance cuts a chord across the curve, facing both approaches.
    def arc(t):
        return V((-2.50 - 3.96 * cos(t), -7.92 + 3.96 * sin(t), 0))

    def wall(p, q):
        for z, w, h, key in [
            (1.975, 0.18, 4.02, "limewash"),
            (0.089, 0.225, 0.196, "vitreous"),
            (3.735, 0.28, 0.24, "vault"),
        ]:
            beam(p + V((0, 0, z)), q + V((0, 0, z)), w, key, h)

    lo, hi = 0.41, 1.30
    for a, b in [(0, lo), (hi, pi / 2)]:
        for j in range(6):
            wall(arc(a + (b - a) * j / 6), arc(a + (b - a) * (j + 1) / 6))
    wall(arc(pi / 2), V((2.12, -4.183, 0)))
    with frame((-1.756, -4.136, 1.818), -0.047):
        board((0, 0, 0), 0.389, 0.546, "slate", "brass", 0.013)
        label("HOURS", (0, -0.037, 0.157), 0.303, 0.076, "cream", "roman")
        for j in range(4):
            box((0, -0.04, 0.035 - 0.065 * j), (0.234, 0.015, 0.012), "paper")
    light((-0.228, -4.808, 3.257), 29, 1.872, "d4f7be", (-2.11, -3.906, 1.738))
    wall(V((2.09, -4.183, 0)), V((2.09, -1.67, 0)))
    p, q = arc(lo), arc(hi)
    with frame((p + q) / 2, pi / 2 - (lo + hi) / 2):
        # A shallow coffee hatch and a separate doorway up three risers.
        box((0, 0.13, 3.32), (3.45, 0.39, 1.36), "limewash")
        box((-0.654, 0.162, 0.495), (2.108, 0.425, 1.04), "limewash")
        box((-0.67, -0.045, 0.084), (2.158, 0.082, 0.174), "vitreous")
        for x in [-1.59, 0.415, 1.602]:
            box((x, 0.21, 1.31), (0.18, 0.63, 2.66), "vitreous", 0.008)
            box((x, -0.115, 1.32), (0.147, 0.052, 2.65), "fir", 0.005)
        box((0, -0.025, 2.712), (3.42, 0.32, 0.332), "vitreous", 0.012)
        box((0, -0.058, 2.901), (3.49, 0.384, 0.057), "fir", 0.008)
        label("GHOST ALLEY ESPRESSO", (0, -0.192, 2.7), 2.782, 0.173, "cream", "roman")
        for x in [-1.56, 1.56]:
            rod((x, -0.212, 2.705), (x, -0.18, 2.705), 0.037, "brass", 12)
        box((-0.543, 0.766, 1.97), (2.3, 0.143, 2.192), "slate")
        box((-0.57, 0.316, 2.481), (1.98, 0.939, 0.13), "fir")
        box((-0.57, 0.097, 1.043), (2.03, 0.682, 0.113), "pine", 0.01)
        box((-0.57, 0.27, 1.101), (1.9, 0.46, 0.044), "brass")
        # The iron sash sits behind the planter.
        for x in [-1.415, -0.632, 0.231]:
            box((x, 0.193, 1.791), (0.054, 0.079, 1.499), "fir")
        for z in [1.171, 2.119, 2.403]:
            box((-0.576, 0.197, z), (1.788, 0.074, 0.054), "fir")
        for i in range(4):
            cyl((-1.29 + i * 0.232, 0.397, 1.258), 0.086, 0.283, "maple", 12)
            cyl((-1.29 + i * 0.232, 0.397, 1.414), 0.09, 0.04, "tin", 12)
        board((-0.17, 0.542, 1.823), 0.659, 0.85, "slate", "maple", 0.02)
        for i, txt in enumerate(("Coffee", "ESPRESSO", "AMERICANO", "LATTE", "MOCHA")):
            label(
                txt,
                (-0.17, 0.498, 2.09 - i * 0.146),
                0.447,
                0.094 if i == 0 else 0.054,
                "cream",
                "script" if i == 0 else "sans",
            )
        light((-0.73, 0.306, 2.367), 12, 0.98, "ffd49d", (-0.53, 0.419, 1.178))
        box((-0.63, -0.201, 0.965), (1.725, 0.249, 0.209), "vitreous", 0.013)
        for j in range(43):
            x = U(-1.436, 0.173)
            end = (x + U(-0.083, 0.086), U(-0.429, -0.168), U(0.738, 1.307))
            rod((x, -0.268, 1.066), end, 0.009, "kelp", 5)
            egg(
                end,
                (0.042, 0.025, 0.117),
                pick(["kelp", "green", "harvest"]),
                6,
                4,
                (U(-1.6, 1.6), U(-0.86, 0.86), 0),
            )
            if j % 5 == 0:
                egg(end, (0.055, 0.049, 0.044), "bordeaux", 7, 4)
        for j in range(3):
            box((1.003, 0.079 + j * 0.302, 0.084 + j * 0.163), (1.021, 0.33, 0.168), "granite", 0.007)
            box((1.003, -0.053 + j * 0.302, 0.164 + j * 0.163), (1.019, 0.057, 0.022), "iron")
        for x in [0.449, 1.591]:
            box((x, 0.691, 1.423), (0.15, 0.963, 2.847), "limewash")
        box((1.02, 0.951, 1.46), (1.187, 0.185, 2.86), "fir")
        for z in (0.968, 1.98):
            box((1.02, 0.848, z), (0.785, 0.041, 0.8), "vitreous" if z < 1 else "windows", 0.012)
        rod((1.373, 0.042, 1.024), (1.373, 0.874, 1.491), 0.032, "iron")
        for y in [0.09, 0.712]:
            rod((1.379, y, 1.052 + y * 0.52), (1.575, y, 1.052 + y * 0.52), 0.021, "iron")
        rod((1.015, -0.47, 3.852), (1.015, -0.47, 3.25), 0.024, "iron")
        egg((1.015, -0.47, 3.142), (0.159, 0.159, 0.16), "opal", 18, 10)
        light((0.985, -0.607, 3.012), 94, 0.33, "adff99", name="Espresso globe", typ="POINT")
        light((-1.117, -1.571, 2.121), 48, 1.93, "d6ffbd", (-0.34, 0.33, 1.995))
    with frame(arc(0.211), pi / 2 - 0.211):
        board((0, -0.158, 1.786), 0.74, 0.792, "slate", "paper", 0.023)
        for j, txt in enumerate(["ALIBI", "ROOM"]):
            label(txt, (0, -0.192, 1.964 - 0.36 * j), 0.581, 0.245, "paper", "deco")
        board((0, -0.158, 1.185), 0.66, 0.156, "vitreous", "cream", 0.014)
        label("ENTRANCE", (0.057, -0.197, 1.185), 0.421, 0.084, "cream", "sans")
        poly([(-0.296, -0.199, 1.184), (-0.206, -0.199, 1.13), (-0.206, -0.199, 1.238)], "cream")
    # The bridge spans the lane, with the slope of the stair visible beyond it.
    for x in (-4.22, -2.52, -0.57, 1.666):
        box((x, -6.34, 3.791), (0.158, 6.263, 0.313), "vault")
        box((x, -6.34, 3.618), (0.318, 6.263, 0.053), "vault")
        beam((x, -3.734, 2.851), (x, -4.776, 3.643), 0.171, "vault", 0.181)
    for j in range(4):
        x = -1.47 - j * 0.112
        r = 0.034 if j else 0.069
        line(
            [(x, -3.66, 3.525), (x, -8.772, 3.525), (x + 0.316, -9.106, 3.525), (5.01, -9.106, 3.525)],
            r,
            "vault",
        )
    for y in (-4.979, -6.649, -8.391):
        box((-1.623, y, 3.422), (0.606, 0.044, 0.041), "tin")
        for x in (-1.903, -1.345):
            rod((x, y, 3.423), (x, y, 3.986), 0.013, "tin")


def theatre_entry():
    # West side of Post Alley, offset to the left of the espresso window.
    with frame((-6.458, -9.764, 0), pi / 2):
        box((0, 0.947, -0.22), (3.924, 2.96, 0.438), "cement")
        box((0, 1.979, 1.889), (3.94, 0.222, 4.24), "limewash")
        box((0, 0.74, 3.577), (3.99, 2.449, 0.58), "limewash")
        for side in [-1, 1]:
            x = side * 1.587
            box((x, 0.918, 1.794), (0.704, 2.103, 3.997), "limewash")
            box((x, -0.147, 0.151), (0.69, 0.099, 0.195), "paint")
            box((x, -0.158, 3.153), (0.79, 0.19, 0.16), "limewash")
            box((side * 0.558, 1.737, 1.996), (1.094, 0.162, 2.225), "paint")
            box((side * 0.558, 1.646, 2.271), (0.783, 0.061, 1.252), "windows")
            box((side * 0.558, 1.595, 1.887), (0.876, 0.062, 0.083), "tin")
            box((side * 0.558, 1.607, 2.371), (0.041, 0.06, 1.169), "iron")
        for j in range(5):
            box((0, 0.001 + j * 0.275, 0.087 + j * 0.179), (2.532, 0.282, 0.19), "cement", 0.009)
            box((0, -0.106 + j * 0.275, 0.176 + j * 0.179), (2.519, 0.063, 0.018), "granite")
        box((0, 1.48, 0.79), (2.512, 0.519, 0.21), "granite")
        for x in (-1.092, 0, 1.092):
            rod((x, -0.151, 1.067), (x, 1.169, 1.853), 0.031, "paint")
            for y in (-0.063, 1.091):
                rod((x, y, 0.165 + y * 0.653), (x, y, 1.11 + y * 0.612), 0.027, "paint")
        cyl((0, 0.529, 3.225), 0.217, 0.083, "opal")
        light((0, 0.521, 3.141), 86, 1.09, "ffefd2", name="Theater landing")
        box((0, -0.24, 3.438), (3.314, 0.172, 0.393), "paint", 0.017)
        label("MARKET THEATER", (0, -0.334, 3.442), 2.661, 0.22, "cream", "bold")
        light((0, -0.992, 2.81), 29, 1.56, "fff5cc", (0, 0, 3.39))


def brick_pier():
    # The inside corner breaks the long sightline into the alley. Keep the
    # industrial glazing and the gum on the same brick face, without a frame around the gum.
    box((-0.245, -11.223, 1.964), (1.422, 3.719, 4.132), "masonry")
    box((-0.493, -17.91, 1.951), (0.977, 9.717, 4.021), "masonry")
    box((-0.492, -23.15, 1.951), (0.965, 0.849, 4.021), "masonry")
    with frame((-0.982, -9.36, 0), -pi / 2):
        for center, w, z, h in [
            (1.693, 1.521, 2.382, 1.551),
            (4.182, 1.167, 2.379, 1.558),
            (10.619, 2.896, 1.882, 1.293),
        ]:
            cols = 5 if w < 2 else 10
            box((center, -0.009, z), (w + 0.193, 0.15, h + 0.178), "iron")
            for i in range(cols):
                for j in range(4):
                    x = center + ((i + 0.5) / cols - 0.5) * w
                    zz = z + ((j + 0.5) / 4 - 0.5) * h
                    material = (
                        pick(["dull pane", "amber pane", "dull pane", "windows"])
                        if center < 2
                        else "windows"
                    )
                    box((x, -0.095, zz), (w / cols - 0.032, 0.033, h / 4 - 0.031), material)
            for i in range(cols + 1):
                x = center + (i / cols - 0.5) * w
                box((x, -0.126, z), (0.025, 0.064, h + 0.031), "iron")
                if center > 8:
                    rod((x, -0.23, z - h / 2 - 0.119), (x, -0.23, z + h / 2 + 0.11), 0.019, "iron")
            for j in range(5):
                box((center, -0.122, z + (j / 4 - 0.5) * h), (w + 0.045, 0.067, 0.032), "iron")
            box((center, -0.117, z - h / 2 - 0.135), (w + 0.361, 0.304, 0.132), "granite", 0.009)
        for j in range(5):
            y = -0.079 - 0.063 * j
            rod((0.061, y, 3.173 + 0.082 * j), (14.08, y, 3.173 + 0.082 * j), 0.028, "vault")
        for x in [0.338, 3.438, 6.511, 9.156, 12.602]:
            rod((x, -0.034, 3.723), (x, -0.431, 3.124), 0.019, "tin")
            rod((x, -0.431, 3.124), (x, -0.034, 3.125), 0.019, "tin")
        # Small clumps with bare patches, accumulated on the brick and around the grilles.
        for j in range(11280):
            x = U(0.032, 13.325)
            z = U(0.213, 2.554) + 0.219 * sin(x * 1.91)
            if any(
                abs(x - center) < w and z > base
                for center, w, base in [
                    (1.693, 0.916, 1.383),
                    (4.182, 0.743, 1.373),
                    (10.619, 1.602, 1.031),
                ]
            ):
                continue
            if x < 5 and U(0, 1) < 0.24:
                continue
            r = U(0.009, 0.037)
            y = (0.026 if x < 3.734 else 0.001) - U(0.005, 0.022)
            rz = r * U(0.56, 1.61)
            color = pick(
                [
                    "rose",
                    "paper",
                    "white",
                    "aqua",
                    "red",
                    "butter",
                    "lilac",
                    "yellow",
                    "green",
                    "bordeaux",
                    "cream",
                    "aqua",
                    "paint",
                    "harvest",
                    "maple",
                    "ice",
                ]
            )
            if XR_BUILD:
                # A pentagonal patch at the brick surface costs three triangles.
                poly([(x + r * u, y, z + rz * v) for u, v in circle(5)], color)
            else:
                egg((x, y, z), (r, 0.014, rz), color, 5, 3)
        for j in range(79):
            x = U(5.17, 8.798)
            z = U(0.418, 2.24)
            with frame((x, -0.035, z), 0, 0, U(-0.7, 0.7)):
                box(
                    (0, 0, 0),
                    (U(0.055, 0.199), 0.023, U(0.064, 0.206)),
                    pick(["paper", "iron", "red", "white", "paint", "rose"]),
                )
        for x in [5.214, 12.554]:
            rod((x, -0.217, 0.082), (x, -0.217, 3.754), 0.078, "vault", 10)
            for z in [0.271, 1.114, 2.67]:
                cyl((x, -0.217, z), 0.102, 0.075, "iron")
        light((2.193, -1.513, 2.283), 34, 1.53, "ffbb89", (1.753, 0, 2.294))
        light((7.42, -1.885, 2.971), 92, 3.76, "fff2e5", (7.51, 0, 1.395))
    # Guardrail on the narrow ledge wraps onto the corner.
    box((-0.448, -8.932, 0.005), (1.124, 0.978, 0.177), "cement")
    for x in [-0.94, 0.082, 0.974, 1.72]:
        base = 0.086 + max(0, x) * 0.13625
        rod((x, -8.48, base - 0.069), (x, -8.48, base + 0.887), 0.03, "iron")
        cyl((x, -8.48, base + 0.013), 0.083, 0.046, "iron")
    for z in [0.39, 0.971]:
        line(
            [
                (-0.945, -9.385, z),
                (-0.945, -8.615, z),
                (-0.854, -8.48, z),
                (0.082, -8.48, z),
                (1.723, -8.48, z + 0.233),
                (2.269, -8.48, z + 0.27),
            ],
            0.035,
            "iron",
        )
    for y in [-8.479, -9.32]:
        box((-0.556, y, 0.099), (0.916, 0.067, 0.013), "gold")
    # Utility covers and drain bars break up the brick paving at the turn.
    for x, y, r in [(-3.28, -7.27, 0.308), (-4.463, -11.462, 0.354)]:
        cyl((x, y, 0.002), r, 0.025, "vault", 32)
        for k in (0.51, 0.82, 0.965):
            ring((x, y, 0.019), r * k, 0.008, "iron", 32)
        for j in range(-5, 6):
            box((x + 0.036 * j, y, 0.018), (0.015, 0.337, 0.008), "iron")
    box((-5.366, -7.781, 0.01), (0.456, 0.301, 0.023), "iron")
    for j in range(10):
        box((-5.564 + 0.044 * j, -7.781, 0.024), (0.014, 0.289, 0.01), "tin")


with frame((0, 0, -4.398)):
    coffee_bay()
    theatre_entry()
    brick_pier()
