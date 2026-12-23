"""羽子板 (hagoita): the flat wooden paddle of the New Year game 羽根突き, broad at the top and
narrowing to a handle, here with a plum blossom painted on it, and beside it the shuttlecock (羽根):
a hard black seed with a crown of feathers."""
import math, sys
from bl import Scene, save, catmull, rot

T = 1.2
OUT = [(-1.4, 0), (1.4, 0), (1.4, 8.5), (2.2, 11.0), (6.2, 27.0), (5.2, 29.0), (-5.2, 29.0), (-6.2, 27.0),
       (-2.2, 11.0), (-1.4, 8.5)]


def build():
    s = Scene()
    s.eps = 0.05
    s.prism("paddle", OUT, -T / 2, T / 2, M=rot("X", 90))
    y = -T / 2 - 0.06

    def surf(x, z):
        return ((x, y, z), (0, -1, 0))
    # grip binding on the handle
    s.surf_lines("grip", surf, [[(-1.35, z), (1.35, z + 0.9)] for z in (0.8, 2.2, 3.6, 5.0, 6.4)], "d")
    # one large plum blossom with two smaller ones
    for n, (cx, cz, r) in enumerate(((0.4, 21.0, 2.3), (-0.9, 15.4, 1.1))):
        for k in range(5):
            a = math.radians(90 + 72 * k)
            px, pz = cx + r * math.cos(a), cz + r * math.sin(a)
            s.surf_lines(f"petal{n}{k}", surf,
                         [[(px + r * 0.62 * math.cos(math.radians(t)), pz + r * 0.62 * math.sin(math.radians(t)))
                           for t in range(72 * k + 90 - 115, 72 * k + 90 + 116, 10)]], "d")
        s.ball(f"eye{n}", center=(cx, y, cz), r=r * 0.3, scale=(1, 0.2, 1), style={"fill": "k", "shadow": False})
    # the shuttlecock: black seed with four feathers
    bx, bz = 9.2, 3.0
    s.ball("seed", center=(bx, 0, bz), r=1.7, style={"fill": "k", "shadow": False})
    for k, ang in enumerate((-33, -11, 11, 33)):
        a = math.radians(ang)
        def P(u, v):
            return (bx + u * math.sin(a) + v * math.cos(a), bz + u * math.cos(a) - v * math.sin(a))
        half = [(1.5, 0.12), (4.0, 0.25), (5.5, 0.9), (8.0, 1.25), (9.6, 0.9), (10.4, 0.0)]
        pts = [P(u, v) for u, v in half] + [P(u, -v) for u, v in reversed(half[:-1])]
        yy = 0.3 * (k % 2)
        s.prism(f"feather{k}", pts, -0.1 - yy, 0.1 - yy, M=rot("X", 90))
        strokes = [(P(1.6, 0), P(9.6, 0))]
        for u in (5.4, 6.5, 7.6, 8.7):                 # barbs running out and up from the quill
            for side in (-1, 1):
                strokes.append((P(u - 0.6, 0), P(u + 0.35, side * 0.75)))
        s.lines(f"quill{k}", [[(p[0], -yy - 0.16, p[1]) for p in st] for st in strokes], "f")
    return s


if __name__ == "__main__":
    d = build().render("hagoita", "羽子板 (hagoita, battledore)", az=-14, el=9, ground=None, shade_at=0.2,
                       light=(0.55, 0.45, -0.6))
    save(d, "hagoita", png=sys.argv[1] if len(sys.argv) > 1 else None)
