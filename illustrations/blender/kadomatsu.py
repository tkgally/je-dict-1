"""門松 (kadomatsu): the New Year decoration stood beside an entrance: three bamboo stems of different
heights cut on the slant, pine round their feet, set in a straw-wrapped base tied with rope.
References: SOURCES.md (kadomatsu)."""
import math, random, sys
from bl import Scene, save

H = 15.0            # height of the base
R0, R1 = 9.6, 10.6  # base radius at the floor and the top


def r_out(z):
    return R0 + (R1 - R0) * z / H


def ring(r, z, n=72):
    return [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for i in range(n + 1)]


def bamboo(s, name, cx, cy, r, top, nodes):
    n = 48
    plan = [(cx + r * math.cos(2 * math.pi * i / n), cy + r * math.sin(2 * math.pi * i / n)) for i in range(n)]
    # the slanted cut faces the viewer (-y): the far side is higher
    s.prism(name, plan, H - 1.0, lambda x, y: top + 2.6 * (y - cy), style={"shadow": False})
    # the hollow of the stem, shown inside the cut face
    for k, f in enumerate((0.72,)):
        s.lines(f"{name}_cut{k}", [[(cx + f * r * math.cos(a / 48 * 2 * math.pi), cy + f * r * math.sin(a / 48 * 2 * math.pi) - 0.3,
                                     top + 2.6 * f * r * math.sin(a / 48 * 2 * math.pi) + 0.15) for a in range(49)]],
                weight="l" if k == 0 else "d")
    # the rim of the cut stands a little proud, so the tip is a solid edge with no gap
    s.tube(f"{name}_rim", [(cx + r * math.cos(i / 36 * 2 * math.pi), cy + r * math.sin(i / 36 * 2 * math.pi),
                            top + 2.6 * r * math.sin(i / 36 * 2 * math.pi)) for i in range(37)],
           0.22, seg=10, caps=False, style={"shadow": False})
    for k, z in enumerate(nodes):
        s.lines(f"{name}_node{k}", [[(cx + (r + 0.08) * math.cos(a / 24 * math.pi + math.pi),
                                       cy + (r + 0.08) * math.sin(a / 24 * math.pi + math.pi), z + dz)
                                      for a in range(25)] for dz in (0.0, 0.55)], weight="d")


def build():
    s = Scene()
    random.seed(7)
    s.lathe("base", [(0, 0), (R0, 0), (R1, H), (R1 - 0.6, H + 0.5), (0, H + 0.5)], seg=144)
    # straw wrapping: close upright strokes
    straw = []
    for i in range(52):
        a = 2 * math.pi * i / 52
        straw.append([((r_out(z) + 0.1) * math.cos(a), (r_out(z) + 0.1) * math.sin(a), z) for z in (0.3, H * 0.5, H - 0.2)])
    s.lines("straw", straw, weight="f")
    for k, z in enumerate((3.6, 10.6)):
        s.tube(f"rope{k}", ring(r_out(z) + 0.55, z), 0.65, seg=16, caps=False, style={"shadow": False})
    bamboo(s, "tall", 0.0, 2.2, 2.7, 49.0, (27.0, 38.0))
    bamboo(s, "mid", -4.6, -1.2, 2.5, 41.0, (25.0, 34.0))
    bamboo(s, "low", 4.6, -1.8, 2.5, 34.0, (23.0, 29.0))
    # a bow tied in the lower rope, at the front
    yf = -(r_out(3.6) + 1.4)
    for k, side in enumerate((-1, 1)):
        s.tube(f"loop{k}", [(side * 3.6 * math.sin(math.pi * t / 20), yf, 3.6 + 1.7 * math.sin(2 * math.pi * t / 20)) for t in range(21)],
               0.38, seg=12, caps=False, style={"shadow": False})
        s.tube(f"end{k}", [(0, yf, 3.6), (side * 1.6, yf, 2.2), (side * 2.0, yf, 1.0)], 0.38, seg=12, style={"shadow": False})
    s.ball("knot", (0, yf, 3.6), 0.95, style={"shadow": False})
    # pine: tufts of needles round the feet of the bamboo, in front and at the sides
    needles = []
    tufts = []
    # each tuft is an open fan of needles with a short twig, set so that neighbouring fans hardly cross
    for rad, z, degs in ((10.2, H + 0.9, (196, 232, 270, 308, 344)), (9.0, H + 5.6, (210, 251, 289, 330))):
        for deg in degs:
            a = math.radians(deg)
            x, y = rad * math.cos(a), rad * math.sin(a)
            for j in range(9):
                th = math.radians(-76 + 19 * j)
                ln = 4.6 if j % 2 else 5.4
                needles.append([(x, y, z), (x + ln * math.sin(th), y - 0.6, z + ln * math.cos(th))])
            needles.append([(x, y, z), (x * 0.82, y * 0.82, z - 1.6)])
    s.lines("pine", needles, weight="d")
    return s


if __name__ == "__main__":
    d = build().render("kadomatsu", "門松 (kadomatsu)", az=0, el=14, ground=None, canvas="tall",
                       shade_at=0.1, shadow_len=0.1, margin=14)
    save(d, "kadomatsu", png=sys.argv[1] if len(sys.argv) > 1 else None)
