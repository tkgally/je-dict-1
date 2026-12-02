"""火鉢 (hibachi), Blender route."""
import math, sys
from bl import Scene, catmull, save, rot, move


def ring(r, z, k=120):
    return [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z) for i in range(k + 1)]


def build():
    s = Scene()
    wall = catmull([(6.2, 0.0), (7.0, 1.0), (8.3, 3.2), (9.0, 6.2), (8.8, 9.0), (7.9, 11.2), (7.2, 12.2)], per=10)
    def r_at(z):
        for (ra, za), (rb, zb) in zip(wall, wall[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    prof = [(0, 0)] + wall + [(7.25, 12.7), (6.1, 12.7), (6.15, 12.1), (6.7, 10.9)]
    s.lathe("pot", prof, seg=128)
    s.lathe("ash", [(0, 11.0), (3.5, 11.0), (6.69, 10.9)], seg=96, style={"fill": "st", "shade": False, "shadow": False})
    # bands painted round the body
    s.lines("bands", [ring(r_at(9.6) * 1.004, 9.6), ring(r_at(2.4) * 1.004, 2.4)], "d")
    s.lines("band2", [ring(r_at(9.1) * 1.004, 9.1)], "f")
    # charcoal: three rough blocks
    for i, (x, y, a, t) in enumerate(((-1.9, 0.2, 20, 12), (0.3, 0.9, -15, -10), (1.9, -0.6, 40, 8))):
        plan = [(1.1 * math.cos(math.radians(q)) * f, 1.1 * math.sin(math.radians(q)) * f)
                for q, f in ((0, 1.0), (62, 0.92), (118, 1.08), (180, 0.95), (236, 1.05), (300, 0.9))]
        s.prism(f"coal{i}", plan, 0, 1.5, style={"fill": "k", "shade": False},
                M=move(x, y, 10.95) @ rot("Z", a) @ rot("X", t))
    # fire tongs standing in the ash
    for i, (a, b) in enumerate((((3.3, -0.4, 10.6), (9.2, 3.2, 22.0)), ((3.9, 0.5, 10.6), (10.3, 4.2, 21.6)))):
        s.tube(f"tong{i}", [a, b], 0.2, seg=12)
        s.ball(f"knob{i}", b, 0.42, seg=16)
    return s


if __name__ == "__main__":
    d = build().render("hibachi-b", "火鉢 (hibachi, charcoal brazier)", az=18, el=24, ground=0.0)
    save(d, "hibachi", png=sys.argv[1] if len(sys.argv) > 1 else None)
