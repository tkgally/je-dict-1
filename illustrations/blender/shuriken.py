"""手裏剣 (shuriken): the flat four-pointed throwing star (十字手裏剣) with a hole in the middle and
ground edges. References: SOURCES.md (shuriken)."""
import math, sys
from bl import Scene, save


def star(rot, n=4, R=10.0, r=3.4):
    pts = []
    for i in range(2 * n):
        a = math.radians(rot + 180 * i / n)
        q = R if i % 2 == 0 else r
        pts.append((q * math.cos(a), q * math.sin(a)))
    return pts


def build(rot):
    s = Scene()
    blade = s.prism("star", star(rot), 0.0, 0.8)
    hole = s.lathe("hole", [(0, -1.0), (1.4, -1.0), (1.4, 2.0), (0, 2.0)], seg=48)
    s.boolean(blade, hole)
    z = 0.84
    ring = [(2.3 * math.cos(2 * math.pi * i / 60), 2.3 * math.sin(2 * math.pi * i / 60), z) for i in range(61)]
    s.lines("ring", [ring], "f")
    ridges, edges = [], []
    for i in range(4):
        a = math.radians(rot + 90 * i)
        ridges.append([(2.3 * math.cos(a), 2.3 * math.sin(a), z), (9.9 * math.cos(a), 9.9 * math.sin(a), z)])
        tip = (9.0 * math.cos(a), 9.0 * math.sin(a), z)
        for side in (-45, 45):
            b = a + math.radians(side)
            edges.append([tip, (2.8 * math.cos(b), 2.8 * math.sin(b), z)])
    s.lines("ridge", ridges, "d")
    s.lines("bevel", edges, "f")
    return s


if __name__ == "__main__":
    rot = float(sys.argv[2]) if len(sys.argv) > 2 else 22.0
    d = build(rot).render("shuriken", "手裏剣 (shuriken, throwing star)", az=0, el=55, ground=None, margin=18)
    save(d, "shuriken", png=sys.argv[1] if len(sys.argv) > 1 else None)
