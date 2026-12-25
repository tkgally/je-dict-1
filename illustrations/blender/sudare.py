"""簾 (sudare): a hanging blind of thin split bamboo or reeds bound with thread, with a cloth
band at the top, two metal hooks, and the lower end rolled up and held by two cords.
About 88 cm wide."""
import math, sys
from bl import Scene, catmull, save

W = 20.0          # half width
TOP = 40.0
ROLL_Z, ROLL_R = 9.0, 3.2


def build():
    s = Scene()
    # the hanging sheet, with one line for each reed
    s.box("sheet", (2 * W, 0.4, TOP - ROLL_Z), center=(0, 0, (TOP + ROLL_Z) / 2), style={"shade": False})
    z = ROLL_Z + 1.6
    k = 0
    while z < TOP - 4.6:
        s.lines(f"reed{k}", [[(-W, -0.3, z), (W, -0.3, z)]], weight="f")
        z += 1.5
        k += 1
    # binding threads, in pairs
    for i, x in enumerate((-13.0, 0.0, 13.0)):
        s.lines(f"thread{i}", [[(x - 0.35, -0.36, ROLL_Z), (x - 0.35, -0.36, TOP - 4.4)],
                               [(x + 0.35, -0.36, ROLL_Z), (x + 0.35, -0.36, TOP - 4.4)]], weight="d")
    # cloth band across the top, with two round metal fittings and hooks
    s.box("band", (2 * W + 0.8, 0.9, 4.4), center=(0, 0, TOP - 2.2))
    s.lines("stitch", [[(-W - 0.4, -0.52, TOP - 3.4), (W + 0.4, -0.52, TOP - 3.4)],
                       [(-W - 0.4, -0.52, TOP - 1.0), (W + 0.4, -0.52, TOP - 1.0)]], weight="f")
    for i, x in enumerate((-13.0, 13.0)):
        hook = [(x, -0.9, TOP - 2.0), (x, -0.9, TOP + 2.2), (x + 0.5, -0.9, TOP + 3.3), (x + 1.4, -0.9, TOP + 3.5),
                (x + 2.0, -0.9, TOP + 2.7), (x + 1.8, -0.9, TOP + 1.9)]
        s.tube(f"hook{i}", catmull(hook, per=6), 0.32, seg=12, style={"shadow": False})
        ring = [(x + 1.0 * math.cos(a), -0.8, TOP - 2.2 + 1.0 * math.sin(a))
                for a in [math.radians(d) for d in range(0, 361, 20)]]
        s.tube(f"ring{i}", ring, 0.3, seg=10, caps=False, style={"shadow": False, "contour": "d"})
    # the rolled lower end: a cylinder lying across, with the spiral of the roll at each end
    s.tube("roll", [(-W, -1.6, ROLL_Z), (W, -1.6, ROLL_Z)], ROLL_R, seg=48, style={"shadow": False})
    for k, dz in enumerate((-2.2, -1.1, 0.0, 1.1, 2.2)):
        y = -1.6 - math.sqrt(ROLL_R ** 2 - dz ** 2) - 0.08
        s.lines(f"rollreed{k}", [[(-W, y, ROLL_Z + dz), (W, y, ROLL_Z + dz)]], weight="d")
    for side2, dx in enumerate((-0.35, 0.35)):
        s.lines(f"rollthread{side2}", [[(dx, -1.6 + (ROLL_R + 0.1) * math.cos(a), ROLL_Z + (ROLL_R + 0.1) * math.sin(a))
                                        for a in [math.radians(d) for d in range(90, 271, 10)]]], weight="d")
    for side, x in enumerate((-W - 0.08, W + 0.08)):
        spiral = []
        for i in range(90):
            a = i / 90 * 2.6 * 2 * math.pi
            r = 0.4 + (ROLL_R - 0.6) * i / 90
            spiral.append((x, -1.6 + r * math.cos(a), ROLL_Z + r * math.sin(a)))
        s.lines(f"spiral{side}", [spiral], weight="d")
    # the two cords that go round the roll and up to the band
    for i, x in enumerate((-13.0, 13.0)):
        loop = [(x, -1.6 + (ROLL_R + 0.3) * math.cos(a), ROLL_Z + (ROLL_R + 0.3) * math.sin(a))
                for a in [math.radians(d) for d in range(90, 361, 10)]]
        s.tube(f"cordloop{i}", loop, 0.36, seg=10, style={"shadow": False, "contour": "d"})
        s.tube(f"cord{i}", [(x, -1.0, TOP - 4.4), (x, -1.0, ROLL_Z), (x, -1.6, ROLL_Z + ROLL_R + 0.3)],
               0.36, seg=10, style={"shadow": False, "contour": "d"})
    return s


if __name__ == "__main__":
    d = build().render("sudare", "簾 (sudare, reed blind)", az=22, el=10, ground=None, shade_at=0.05, margin=14)
    save(d, "sudare", png=sys.argv[1] if len(sys.argv) > 1 else None)
