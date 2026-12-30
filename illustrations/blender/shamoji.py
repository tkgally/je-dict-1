"""杓文字 (shamoji): a wooden rice paddle about 21 cm long, a broad rounded blade about 8 cm wide
narrowing to a flat handle, lying at a slant, with a small heap of cooked rice on the blade.
References: SOURCES.md (shamoji)."""
import math, random, sys
from bl import Scene, save, move

T = 0.9  # thickness


def outline():
    # half-width along the length x, from handle end (0) to blade tip (21)
    half = [(0.0, 0.0), (0.15, 0.7), (0.6, 1.15), (1.4, 1.35), (4.0, 1.3), (7.0, 1.15), (9.5, 1.2),
            (11.0, 1.8), (12.5, 2.9), (14.0, 3.7), (15.8, 4.1), (17.6, 4.0), (19.2, 3.4), (20.3, 2.3),
            (20.9, 1.1), (21.0, 0.0)]
    return [(x, -w) for x, w in half] + [(x, w) for x, w in half[-2:0:-1]]


def build():
    s = Scene()
    s.prism("paddle", outline(), 0.0, T)
    # one packed mound of cooked rice on the blade, with grains marked on its skin
    mound = [s.ball("base", center=(16.6, 0.2, T), r=2.4, scale=(1.05, 1.0, 1.0), seg=32)]
    rnd = random.Random(7)
    for k in range(46):
        a, q = rnd.uniform(0, math.tau), math.sqrt(rnd.uniform(0, 1))
        x, y = 16.6 + 2.7 * q * math.cos(a), 0.2 + 2.55 * q * math.sin(a)
        z = T + 2.3 * math.sqrt(max(0.0, 1 - q * q * 0.9))
        mound.append(s.ball(f"g{k}", center=(x, y, z), r=0.42, scale=(1.25, 0.85, 0.8), seg=16))
    for k in range(18):  # grains round the foot of the mound, so that its edge is not a smooth ring
        a = math.tau * k / 18 + rnd.uniform(-0.1, 0.1)
        mound.append(s.ball(f"e{k}", center=(16.6 + 2.6 * math.cos(a), 0.2 + 2.45 * math.sin(a), T + 0.25),
                            r=0.45, scale=(1.3, 0.9, 0.8), seg=16))
    rice = s.blend("rice", mound, voxel=0.09, smooth=2)

    def top(u, v):
        return ((u, v, T + 4.0), (0.0, 0.0, 1.0))
    on = s.snap(rice, top)
    grains = []
    placed = []
    for _ in range(3000):
        x, y = 16.6 + rnd.uniform(-2.4, 2.4), 0.2 + rnd.uniform(-2.3, 2.3)
        if (x - 16.6) ** 2 + (y - 0.2) ** 2 > 5.3 or any((x - a) ** 2 + (y - b) ** 2 < 0.6 for a, b in placed):
            continue
        placed.append((x, y))
        t = rnd.uniform(0, math.pi)
        grains.append([(x + 0.36 * math.cos(u) * math.cos(t) - 0.19 * math.sin(u) * math.sin(t),
                        y + 0.36 * math.cos(u) * math.sin(t) + 0.19 * math.sin(u) * math.cos(t))
                       for u in (math.pi * i / 6 for i in range(8))])
    s.surf_lines("grains", on, grains, weight="d", lift_by=0.05)
    return s


if __name__ == "__main__":
    d = build().render("shamoji", "杓文字 (shamoji, rice paddle)", az=-38, el=36, ground=0.0, canvas="square",
                       shade_at=0.05, shadow_len=0.1, margin=12)
    save(d, "shamoji", png=sys.argv[1] if len(sys.argv) > 1 else None)
