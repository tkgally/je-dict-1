"""重箱 (juubako): square lacquered food boxes that stack, here two closed tiers and an open third
tier holding New Year food (rolled omelette, red-and-white kamaboko, black beans), with the lid lying
flat beside the stack. Each tier is about 20 cm square and 6 cm deep."""
import math, sys
from bl import Scene, save, move, rot

A, H, T = 10.0, 6.0, 0.7               # half width of a tier, its height, wall thickness


def tier(s, name, z0, z1):
    s.box(name + "f", (2 * A, T, z1 - z0), center=(0, -A + T / 2, (z0 + z1) / 2))
    s.box(name + "b", (2 * A, T, z1 - z0), center=(0, A - T / 2, (z0 + z1) / 2))
    s.box(name + "l", (T, 2 * A - 2 * T, z1 - z0), center=(-A + T / 2, 0, (z0 + z1) / 2))
    s.box(name + "r", (T, 2 * A - 2 * T, z1 - z0), center=(A - T / 2, 0, (z0 + z1) / 2))
    s.box(name + "floor", (2 * A - 2 * T, 2 * A - 2 * T, 0.6), center=(0, 0, z0 + 0.3))


def build():
    s = Scene()
    s.eps = 0.05
    for k in range(2):
        s.box(f"closed{k}", (2 * A, 2 * A, H - 0.25), center=(0, 0, k * H + (H - 0.25) / 2))
        s.box(f"lip{k}", (2 * A - 0.5, 2 * A - 0.5, 0.25), center=(0, 0, k * H + H - 0.125))
    z0 = 2 * H
    tier(s, "top", z0, z0 + H)
    zf = z0 + H - 2.6                   # the food stands on a bed just below the rim
    s.box("bed", (2 * A - 2 * T, 2 * A - 2 * T, 0.4), center=(0, 0, zf - 0.2))
    # a divider across the middle and another across the back half
    s.box("divx", (2 * A - 2 * T, 0.25, 2.8), center=(0, 0.2, zf + 1.4))
    s.box("divy", (0.25, A - T - 0.2, 2.8), center=(0.6, (A - T + 0.2) / 2, zf + 1.4))
    # rolled omelette: three thick slices stood with their cut faces to the front, each with its spiral
    spirals = []
    for i, x in enumerate((-7.3, -4.1, -0.9)):
        r, zc = 1.55, zf + 2.0
        s.tube(f"egg{i}", [(x, 3.0, zc), (x, 5.8, zc)], r, seg=40)
        spirals.append([(x + (0.15 + 0.035 * t) * math.cos(t * 0.45), 2.95, zc + (0.15 + 0.035 * t) * math.sin(t * 0.45))
                        for t in range(31)])
    s.lines("spiral", spirals, weight="f")
    # black beans heaped in the back right corner
    n = 0
    for j, (cz, side) in enumerate(((0.8, 4), (2.0, 3))):
        for a in range(side):
            for b in range(side):
                n += 1
                s.ball(f"bean{n}", center=(2.4 + a * 1.7 + 0.8 * j, 2.2 + b * 1.7 + 0.8 * j, zf + cz), r=0.95,
                       scale=(1.1, 0.9, 0.85), seg=24, style={"fill": "k", "shadow": False, "contour": "d"})
    # kamaboko: half-moon slices leaning in a row along the front, with a solid outer skin
    arc = [(2.7 * math.cos(math.radians(a)), 3.4 * math.sin(math.radians(a))) for a in range(0, 181, 10)]
    for i in range(6):
        x = -6.6 + i * 2.65
        M = move(x, -4.6, zf) @ rot("Y", 16)
        s.tube(f"kskin{i}", [M @ __import__("bl").Vector((px, -0.1, pz)) for px, pz in arc], 0.28,
               style={"fill": "k"} if i % 2 == 0 else None)
        s.prism(f"kama{i}", [(px, pz) for px, pz in arc], -0.55, 0.55, M=M @ rot("X", 90))
    # the lid lying beside the stack, a little in front
    M = move(A + 10.5, -5.0, 0) @ rot("Z", 18)
    s.box("lid", (2 * A + 0.5, 2 * A + 0.5, 2.0), center=(0, 0, 1.0), M=M)
    s.box("lidtop", (2 * A - 2.6, 2 * A - 2.6, 0.4), center=(0, 0, 2.2), M=M)
    # plum blossoms in the lacquer on the front of the closed tiers
    def blossom(cx, cz, r):
        out = [[(cx + r * math.cos(a) + 0.55 * r * math.cos(t), cz + r * math.sin(a) + 0.55 * r * math.sin(t))
                for t in (i * math.pi / 8 for i in range(17))]
               for a in (math.radians(90 + 72 * k) for k in range(5))]
        return [[(x, -A - 0.08, z) for x, z in pl] for pl in out]
    s.lines("plum", blossom(-4.6, 9.0, 1.2) + blossom(1.4, 3.0, 1.2) + blossom(5.2, 8.9, 0.85), weight="f")
    return s


if __name__ == "__main__":
    d = build().render("juubako", "重箱 (juubako, tiered food box)", az=-20, el=34, ground=0.0, shade_at=0.12, shadow_len=0.1, light=(0.55, 0.45, -0.6))
    save(d, "juubako", png=sys.argv[1] if len(sys.argv) > 1 else None)
