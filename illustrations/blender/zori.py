"""ぞうり (zōri): flat sandals with an oval sole, thicker at the heel, a woven or padded footbed
and a thong. Shown as a pair."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

L, W = 24.0, 8.8


def oval(l, w, k=72, grow=0.0):
    """Sole outline: a rounded oblong, slightly narrower at the heel (-y)."""
    pts = []
    for i in range(k):
        a = 2 * math.pi * i / k
        c, sn = math.cos(a), math.sin(a)
        x = (w / 2 + grow) * (abs(c) ** 0.75) * (1 if c >= 0 else -1) * (1.0 + 0.05 * sn)
        y = (l / 2 + grow) * (abs(sn) ** 0.85) * (1 if sn >= 0 else -1)
        pts.append((x, y))
    return pts


def height(y):
    """Top of the sole: 3.4 cm at the heel sloping to 1.5 cm at the toe."""
    t = (y + L / 2) / L
    return 3.4 - 1.9 * t ** 1.1


def one(s, tag, M):
    plan = oval(L, W)
    s.prism(f"sole{tag}", plan, 0.0, lambda x, y: height(y), M=M)
    # layers of the sole, seen on its edge
    edge = []
    for f in (0.36, 0.7):
        edge.append([tuple(M @ Vector((x * 1.004, y * 1.004, height(y) * f))) for x, y in oval(L, W) + [oval(L, W)[0]]])
    s.lines(f"layers{tag}", edge, "f")
    # footbed: a border and close woven rows across
    inner = oval(L, W, grow=-0.75)
    s.lines(f"border{tag}", [[tuple(M @ Vector((x, y, height(y) + 0.03))) for x, y in inner + [inner[0]]]], "d")
    rows = []
    n = 26
    for i in range(1, n):
        y = -L / 2 + 0.75 + (L - 1.5) * i / n
        xs = [x for x, yy in oval(L, W, k=360, grow=-0.75) if abs(yy - y) < 0.12]
        if not xs:
            continue
        x0, x1 = min(xs), max(xs)
        rows.append([tuple(M @ Vector((x0 + (x1 - x0) * j / 8, y, height(y) + 0.03))) for j in range(9)])
    s.lines(f"weave{tag}", rows, "f")
    # thong: flatter and broader than on geta
    fy = 6.2
    for sg in (-1, 1):
        zf = height(fy)
        path = catmull([(0, fy, zf - 0.2), (sg * 0.3, fy - 0.3, zf + 1.1), (sg * 1.6, 3.6, height(3.6) + 2.0),
                        (sg * 3.1, -0.4, height(-0.4) + 2.0), (sg * 3.75, -3.4, height(-3.4) + 1.0), (sg * 3.8, -4.3, height(-4.3) - 0.2)], per=8)
        k = len(path)
        rad = [0.4 + 0.3 * math.sin(math.pi * min(1.0, i / (k - 1) * 1.12)) for i in range(k)]
        s.tube(f"thong{tag}{sg}", [tuple(M @ Vector(p)) for p in path], rad, seg=18)


def build():
    s = Scene()
    one(s, "a", move(-5.2, 0.6, 0) @ rot("Z", 6))
    one(s, "b", move(5.4, -1.2, 0) @ rot("Z", -6))
    return s


if __name__ == "__main__":
    d = build().render("zori", "ぞうり (zōri, sandals)", az=35, el=38, ground=0.0, shade_at=0.05, shadow_len=0.2)
    save(d, "zori", png=sys.argv[1] if len(sys.argv) > 1 else None)
