"""土鍋 (donabe): a Japanese earthenware pot for one-pot dishes and rice. A wide, shallow, thick-walled
clay body about 21 cm across with two small ear handles at the rim, and a high domed lid with
throwing ridges, a small steam hole and a hollow ring knob."""
import math, sys
from bl import Scene, Vector, catmull, save


def interp(prof, y):
    """Radius of a (r, y) profile at height y (profile listed with y rising)."""
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
        if y0 <= y <= y1 and y1 > y0:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return None


def build():
    s = Scene()
    # body: a low foot, a full rounded belly, and a thick rim with a seat for the lid
    outer = catmull([(7.2, 0.0), (9.0, 0.5), (10.3, 2.0), (10.65, 3.9), (10.35, 5.9), (10.0, 7.6)], per=10)
    rim = [(10.05, 7.95), (9.75, 8.15), (9.35, 8.1), (9.3, 7.6)]
    inner = catmull([(9.2, 7.4), (9.4, 5.0), (8.6, 2.3), (6.5, 1.2)], per=10)
    s.lathe("body", [(0, 0.3), (6.4, 0.3), (6.5, 0.0)] + outer + rim + inner + [(0, 1.1)], seg=144)
    # lid: sits inside the rim, rises in a high dome to a hollow ring knob
    dome_pts = [(9.6, 7.75), (9.3, 8.6), (8.2, 10.4), (6.2, 12.2), (3.8, 13.3), (2.4, 13.6)]
    dome = catmull(dome_pts, per=10)
    knob = [(2.55, 13.7), (2.75, 14.6), (2.6, 14.85), (2.15, 14.8), (2.05, 14.2), (1.6, 13.75), (0, 13.75)]
    s.lathe("lid", [(9.25, 7.6), (9.6, 7.6)] + dome + knob, seg=144)
    # throwing ridges on the dome, as rings that follow the dome's own profile (lesson 32)
    prof = sorted([(r, y) for r, y in dome], key=lambda p: p[1])
    rings = []
    for k in range(9):
        y = 9.1 + k * 0.48
        r = interp(prof, y)
        if r is None:
            continue
        r += 0.05
        rings.append([(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), y) for a in range(0, 361, 3)])
    s.lines("ridges", rings, weight="f")
    # steam hole on the side of the dome, toward the viewer
    yh = 11.6
    rh = interp(prof, yh)
    a0 = math.radians(-100)
    c = Vector((rh * math.cos(a0), rh * math.sin(a0), yh))
    n = Vector((math.cos(a0), math.sin(a0), 0.9)).normalized()
    t1 = Vector((-math.sin(a0), math.cos(a0), 0))
    t2 = n.cross(t1)
    hole = [tuple(c + n * 0.08 + t1 * 0.32 * math.cos(b) + t2 * 0.32 * math.sin(b)) for b in [i * math.pi / 8 for i in range(16)]]
    s.patch("hole", hole)
    # ear handles: short flattened lugs leaving the rim and curling up
    for side, name in ((1, "earR"), (-1, "earL")):
        path = []
        for i in range(9):
            t = i / 8
            x = side * (9.7 + 1.7 * math.sin(t * math.pi / 2))
            z = 6.6 + 2.0 * t * t
            path.append((x, 0, z))
        radii = [1.25 - 0.3 * (i / 8) + 0.4 * math.exp(-i / 8 * 6) for i in range(9)]
        s.tube(name, path, radii, seg=28, caps=True, squash=0.7, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("donabe", "土鍋 (donabe, earthenware pot)", az=-20, el=22, ground=0.0, shade_at=0.12, shadow_len=0.08)
    save(d, "donabe", png=sys.argv[1] if len(sys.argv) > 1 else None)
