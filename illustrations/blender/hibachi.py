"""火鉢 (hibachi): a round porcelain charcoal brazier, about 32 cm across, with ash, a few pieces
of glowing charcoal and a pair of metal fire chopsticks (火箸) standing in the ash."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def build():
    s = Scene()
    # body: foot ring, full belly, shoulder turning in to a thick rolled rim
    outer = catmull([(10.5, 0.0), (11.2, 0.8), (14.6, 6.0), (16.2, 12.5), (15.6, 18.5), (13.4, 22.6), (12.6, 23.6)], per=10)
    rim = catmull([(12.6, 23.6), (12.5, 24.5), (11.6, 25.0), (10.7, 24.5), (10.6, 23.4)], per=6)
    s.lathe("body", [(0, 0.6), (9.6, 0.6), (9.9, 0.0)] + outer + rim[1:] + [(11.6, 21.0), (0, 21.0)], seg=128)
    # ash, a little below the rim, slightly heaped
    s.lathe("ash", [(0, 21.9), (5.0, 21.7), (9.5, 21.2), (11.5, 20.9)], seg=64,
            style={"fill": "st", "shade": False, "shadow": False})
    # charcoal: short split logs lying on the ash
    for i, (x, y, turn, tilt, L, r) in enumerate(((-2.6, 0.8, 25, 8, 6.4, 1.5), (2.2, -1.6, -40, -6, 5.6, 1.35),
                                                  (0.6, 2.9, 100, 14, 5.0, 1.25))):
        M = move(x, y, 22.6 + 0.2 * i) @ rot("Z", turn) @ rot("Y", 90 + tilt)
        s.lathe(f"coal{i}", [(0, -L / 2), (r * 0.85, -L / 2), (r, -L / 2 + 0.3), (r, L / 2 - 0.3), (r * 0.85, L / 2), (0, L / 2)],
                seg=9, M=M, style={"fill": "hd", "shade": False})
    # fire chopsticks: two thin rods pushed into the ash, leaning on the rim, with ring heads
    for i, (bx, by, tx, ty) in enumerate(((5.6, 3.6, 13.6, 9.0), (6.6, 2.4, 15.0, 7.2))):
        a, b = Vector((bx, by, 21.0)), Vector((tx, ty, 37.0))
        s.tube(f"stick{i}", [a, a.lerp(b, 0.5), b], [0.22, 0.26, 0.3], seg=12, style={"shadow": False})
        s.ball(f"head{i}", tuple(b + (b - a).normalized() * 0.5), 0.62, seg=20, style={"shadow": False})
    # a painted band below the shoulder
    def ring(r, z):
        return [(r * math.cos(2 * math.pi * k / 128), r * math.sin(2 * math.pi * k / 128), z) for k in range(129)]
    def r_at(z):
        for (ra, za), (rb, zb) in zip(outer, outer[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    s.lines("bands", [ring(r_at(z) + 0.03, z) for z in (17.4, 18.3, 3.2)], "f")
    return s


if __name__ == "__main__":
    d = build().render("hibachi", "火鉢 (hibachi, charcoal brazier)", az=-20, el=30, ground=0.0, shade_at=0.12, shadow_len=0.2)
    save(d, "hibachi", png=sys.argv[1] if len(sys.argv) > 1 else None)
