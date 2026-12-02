"""ぞうり (zōri), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

HALF = [(0, 12), (2.6, 11.4), (4.2, 9.1), (4.7, 4.3), (4.45, -1.9), (4.2, -7.2), (3.1, -10.6), (0, -12)]
PLAN = catmull(HALF + [(-x, y) for x, y in HALF[-2:0:-1]], per=10, closed=True)


def thick(y):
    return 1.1 + 1.0 * (12 - y) / 24


def one(s, tag, M):
    s.prism("sole" + tag, PLAN, 0, lambda x, y: thick(y), style={"inside": None}, M=M)
    e = 0.03
    inner = [(x * 0.84, y * 0.93) for x, y in PLAN]
    def top(x, y):
        return tuple(M @ Vector((x, y, thick(y) + e)))
    s.lines("border" + tag, [[top(x, y) for x, y in inner + inner[:1]]], "f")
    rows = []
    y = -10.6
    while y < 10.8:
        xs = [x for (x, yy), (x2, y2) in zip(inner, inner[1:] + inner[:1]) if (yy - y) * (y2 - y) <= 0 for x in (x,)]
        if len(xs) >= 2:
            rows.append([top(min(xs), y), top(max(xs), y)])
        y += 0.8
    s.lines("weave" + tag, rows, "f")
    for side in (-1, 1):
        path = []
        for i in range(17):
            t = i / 16
            yy = 5.8 - 8.8 * t
            path.append(M @ Vector((side * 4.15 * math.sin(t * math.pi / 2) ** 0.9, yy,
                                                           thick(yy) + 0.5 * (1 - t) + 2.3 * math.sin(math.pi * t) ** 0.8 - 0.25 * t)))
        s.tube(f"strap{tag}{side}", path, 0.5, seg=14)
    s.tube("post" + tag, [M @ Vector((0, 5.8, thick(5.8) - 0.2)),
                           M @ Vector((0, 5.8, thick(5.8) + 0.75))], 0.36, seg=12)


def build():
    s = Scene()
    one(s, "L", move(-6.2, 0, 0) @ rot("Z", -12))
    one(s, "R", move(6.2, 0.6, 0) @ rot("Z", 6))
    return s


if __name__ == "__main__":
    d = build().render("zori-b", "ぞうり (zōri, thonged sandals)", az=-18, el=48, ground=0.0)
    save(d, "zori", png=sys.argv[1] if len(sys.argv) > 1 else None)
