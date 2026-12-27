"""茶筅 (chasen): the bamboo tea whisk: a short round handle with a node, a thread tied round the neck,
and many fine tines that open out in a bulb and curl in at the tips, round a tighter inner cluster."""
import math, sys
from bl import Scene, save

S = 6.0           # draw at six times life size (Line Art loses edges on very small solids)
R = 1.25 * S      # handle radius


def outer(a):
    pts = []
    for z, r in ((4.3, 1.18), (5.2, 1.6), (6.5, 2.5), (8.0, 3.15), (9.4, 3.2), (10.4, 2.75), (10.9, 2.15), (10.7, 1.75)):
        pts.append((S * r * math.cos(a), S * r * math.sin(a), S * z))
    return pts


def inner(a):
    pts = []
    for z, r in ((4.6, 0.8), (6.5, 0.8), (8.4, 0.95), (10.0, 0.75), (10.9, 0.35)):
        pts.append((S * r * math.cos(a + 0.25 * (z - 4.6) / 6), S * r * math.sin(a + 0.25 * (z - 4.6) / 6), S * z))
    return pts


def build():
    from bl import catmull
    s = Scene()
    s.lathe("handle", [(0, 0), (R - 0.7, 0), (R, 0.15 * S), (R, 2.0 * S), (R + 0.6, 2.15 * S), (R, 2.3 * S), (R, 4.2 * S), (R - 0.9, 4.4 * S), (0, 4.4 * S)])
    s.lathe("band", [(R + 0.36, 3.65 * S), (R + 0.96, 3.75 * S), (R + 0.96, 4.35 * S), (R + 0.36, 4.45 * S), (R + 0.36, 3.65 * S)],
            style={"shade": False})
    for sx in (-1, 1):              # the handle's two sides
        x = sx * (R + 0.15)
        s.lines(f"side{sx}", [[(x, 0, 0.15 * S), (x, 0, 2.0 * S), (sx * (R + 0.65), 0, 2.15 * S), (x, 0, 2.3 * S), (x, 0, 3.7 * S)]], "l")
    n = 22
    for i in range(n):
        a = 2 * math.pi * i / n + 0.07
        path = catmull(outer(a), per=6)
        m = len(path)
        s.tube(f"o{i}", path, [S * (0.17 - 0.1 * j / (m - 1)) for j in range(m)], seg=10, style={"shadow": False, "shade": False, "contour": "d"})
    for i in range(7):             # the inner cluster: single strokes, so it stays light
        a = 2 * math.pi * i / 7 + 0.2
        s.lines(f"i{i}", [catmull(inner(a), per=6)], "d")
    # the thread woven round the foot of the tines
    s.lathe("thread", [(1.7 * S, 5.0 * S), (1.84 * S, 5.0 * S), (2.08 * S, 5.4 * S), (1.94 * S, 5.4 * S), (1.7 * S, 5.0 * S)],
            style={"fill": "k", "shade": False, "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("chasen", "茶筅 (chasen, tea whisk)", az=0, el=20, ground=None)
    save(d, "chasen", png=sys.argv[1] if len(sys.argv) > 1 else None)
