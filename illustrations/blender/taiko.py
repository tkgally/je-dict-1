"""太鼓 (taiko): a nagado-daiko, the barrel-bodied Japanese drum about 50 cm long, with cowhide heads
nailed on with a row of large tacks, a metal ring handle on the side, lying on its side on a low
wooden stand, with a pair of drumsticks (撥) on the floor in front."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

H = 37.0       # height of the drum's axis above the floor
L = 29.0       # half the drum's length


def body_r(z):
    """Radius of the wooden barrel at distance z from its middle."""
    return 26.0 - 2.2 * (z / 25.3) ** 2


def build():
    s = Scene()
    s.eps = 0.06
    lay = move(0, 0, H) @ rot("Y", 90)          # the lathe's axis becomes the world x axis
    # barrel: flat hide head, the hide turned over the edge, a small step where it ends, then the wood
    head = [(0, L), (22.4, L), (23.6, L - 0.5), (24.3, L - 1.6), (24.5, L - 3.5), (24.45, L - 3.8), (23.75, L - 3.8)]
    wood = [(body_r(z) - 0.1, z) for z in [25.3 - i * 25.3 / 14 for i in range(15)]]
    half = head + wood
    prof = half + [(r, -z) for r, z in reversed(half[:-1])]
    prof = [(r, z) for r, z in prof]
    s.lathe("drum", list(reversed(prof)), seg=144, M=lay)
    # the row of tacks round each head, on the turned-over hide
    for side in (1, -1):
        for k in range(44):
            a = 2 * math.pi * k / 44
            r = 24.6
            x = side * (L - 2.3)
            s.ball(f"tack{side}_{k}", (x, r * math.cos(a), H + r * math.sin(a)), 0.62, seg=12,
                   style={"shadow": False})
    # ring handle (鐶) on the side facing the viewer, on a round mount
    phi = math.radians(14)
    d = Vector((0, -math.cos(phi), math.sin(phi)))
    P = Vector((0, 0, H)) + d * 26.0
    s.ball("mount", tuple(P), 1.5, scale=(1, 0.45, 1), seg=24, style={"shadow": False})
    down = Vector((0, -math.sin(phi), -math.cos(phi)))       # along the surface, downward
    out = d
    c = P + down * 4.4 + out * 0.9
    ring = [tuple(c + Vector((1, 0, 0)) * 4.2 * math.cos(2 * math.pi * k / 40) + down * 4.2 * math.sin(2 * math.pi * k / 40))
            for k in range(41)]
    s.tube("ring", ring, 0.42, seg=12, caps=False, style={"shadow": False})
    # stand: two saddle blocks joined by two rails
    for i, x in enumerate((-16.5, 16.5)):
        blk = s.box(f"block{i}", (7, 46, 20), center=(x, 0, 10))
        cut = s.lathe(f"cut{i}", [(0, -40), (25.4, -40), (25.4, 40), (0, 40)], seg=96, M=lay)
        s.boolean(blk, cut)
    for i, y in enumerate((-19.0, 19.0)):
        s.box(f"rail{i}", (37, 4, 3.5), center=(0, y, 1.75))
    # drumsticks on the floor in front
    for i, (a, b) in enumerate((((-16, -38, 1.4), (19, -36, 1.4)), ((-14, -42, 1.4), (21, -40.5, 1.4)))):
        A, B = Vector(a), Vector(b)
        s.tube(f"bachi{i}", [A, A.lerp(B, 0.5), B], [1.25, 1.35, 1.45], seg=16, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("taiko", "太鼓 (taiko, Japanese drum)", az=-35, el=20, ground=0.0, shade_at=0.12, shadow_len=0.12)
    save(d, "taiko", png=sys.argv[1] if len(sys.argv) > 1 else None)
