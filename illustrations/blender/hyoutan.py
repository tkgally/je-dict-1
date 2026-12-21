"""瓢箪 (hyōtan): a dried bottle gourd, about 26 cm tall: a large round lower bulb, a narrow waist,
a smaller upper bulb and a short neck closed with a stopper, with a cord tied round the waist and
its two ends hanging down the front, as gourds are kept for sake or as good-luck ornaments.
References: SOURCES.md (hyoutan)."""
import math, sys
from bl import Scene, catmull, save

# outer profile (radius, height), shared by the body and by anything laid on its surface
PROFILE = catmull([(0.0, 0.0), (4.4, 0.05), (6.4, 1.3), (7.4, 4.2), (7.6, 6.6), (6.8, 9.4),
                   (4.6, 11.9), (3.0, 13.1), (3.15, 14.0), (4.2, 15.4), (4.55, 16.9),
                   (4.1, 18.6), (2.6, 20.3), (1.55, 21.6), (1.45, 22.3), (1.6, 22.45), (1.6, 22.7)], per=10)


def radius_at(z):
    for (r0, z0), (r1, z1) in zip(PROFILE, PROFILE[1:]):
        if z0 <= z <= z1 and z1 > z0:
            return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
    return 0.0


def build():
    s = Scene()
    s.lathe("gourd", PROFILE + [(1.15, 22.7), (0, 22.6)], seg=128)
    # stopper: a short wooden plug, a little wider at the top, in the cut neck
    s.lathe("stopper", [(0, 22.3), (1.05, 22.3), (1.12, 23.4), (1.3, 24.4), (1.35, 24.7),
                        (1.2, 24.95), (0, 25.0)], seg=64)
    # cord: a loop round the waist, a knot at the front, two ends hanging over the lower bulb
    zc = 13.35
    rc = radius_at(zc) + 0.32
    ring = [(rc * math.cos(math.radians(a)), rc * math.sin(math.radians(a)), zc) for a in range(0, 361, 6)]
    s.tube("loop", ring, 0.34, seg=14, caps=False, style={"shadow": False})
    front = -108.0                                  # the knot faces -y (toward the viewer)
    fa = math.radians(front)
    kx, ky = (rc + 0.3) * math.cos(fa), (rc + 0.3) * math.sin(fa)
    s.ball("knot", (kx, ky, zc - 0.15), r=0.62, scale=(1.0, 1.0, 1.25))
    s.ball("knot2", (kx * 1.02, ky * 1.02, zc - 0.95), r=0.45, scale=(1.0, 1.0, 1.1))
    for k, du in enumerate((-7.0, 9.0)):
        path = []
        for i in range(13):
            z = zc - 0.9 - i * (0.58 if k else 0.5)
            u = math.radians(front + du * (0.3 + 1.9 * i / 12))
            r = radius_at(z) + 0.34
            path.append((r * math.cos(u), r * math.sin(u), z))
        s.tube(f"end{k}", path, 0.3, seg=12, style={"shadow": False})
        # a small tassel at each end
        x, y, z = path[-1]
        tx, ty, tz = x * 1.05, y * 1.05, z - 3.3
        s.lathe(f"tassel{k}", [(0, 0.0), (1.15, 0.0), (1.05, 0.7), (0.72, 2.1), (0.55, 2.7), (0.68, 2.9), (0.68, 3.3), (0.4, 3.42), (0, 3.5)],
                seg=32, M=__import__("bl").move(tx, ty, tz))
        # loose fibres: strands down the tassel's skirt, ragged at the foot
        def skirt(u, v, tx=tx, ty=ty, tz=tz):
            r = 1.15 - (1.15 - 0.55) * v / 2.7 if v <= 0.7 else 1.05 - (1.05 - 0.55) * (v - 0.7) / 2.0
            r = 1.15 if v < 0.05 else r
            a = math.radians(u)
            return ((tx + r * math.cos(a), ty + r * math.sin(a), tz + v), (math.cos(a), math.sin(a), 0.2))
        s.surf_lines(f"fibres{k}", skirt, [[(u, 0.02), (u, 2.6)] for u in range(0, 360, 24)], weight="d", lift_by=0.04)
    return s


if __name__ == "__main__":
    d = build().render("hyoutan", "瓢箪 (hyōtan, gourd)", az=-20, el=14, ground=0.0, canvas="tall",
                       shade_at=0.05, shadow_len=0.12, margin=12)
    save(d, "hyoutan", png=sys.argv[1] if len(sys.argv) > 1 else None)
