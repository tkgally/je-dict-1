"""熊手 (kumade): a bamboo garden rake. Flat bamboo tines fan out from the end of a bamboo-and-wood
handle, held by a crossbar and a curved brace, their tips bent down into hooks."""
import math, sys
from bl import Scene, Vector, save

TURN = math.radians(38)   # the whole rake lies diagonally: head to the lower right, handle up left


def P(r, side, z):
    """r: distance from the neck along the rake, side: across it, z: height."""
    x, y = side, -r
    c, s = math.cos(TURN), math.sin(TURN)
    return Vector((c * x - s * y, s * x + c * y, z))


def height(r):
    return 7.5 - 4.0 * max(0.0, min(r, 40.0)) / 40.0


def build():
    s = Scene()
    s.eps = 0.08
    n = 11
    for i in range(n):
        t = i / (n - 1) * 2 - 1
        ang = math.radians(31) * t
        L = 42.0 - 2.0 * t * t
        pts = []
        for r in [2, 6, 12, 20, 28, 34, L - 3]:
            pts.append(P(r * math.cos(ang), r * math.sin(ang) + 1.2 * t * (1 - min(r, 8) / 8), height(r)))
        for r, dz in ((L - 0.8, -0.3), (L + 1.0, -2.0), (L + 0.2, -5.6)):
            pts.append(P(r * math.cos(ang), r * math.sin(ang), height(L) + dz))
        s.tube(f"tine{i}", [tuple(p) for p in pts], 0.72, seg=10, squash=0.6,
               style={"contour": "d", "shadow": False})
    # crossbar over the tines, near the neck
    w = 13 * math.tan(math.radians(31)) + 2.0
    s.tube("cross", [tuple(P(13, -w, height(13) + 1.3)), tuple(P(13, w, height(13) + 1.3))], 1.05, seg=14,
           style={"shadow": False})
    # curved brace further out
    R = 27.0
    arc = [tuple(P(R * math.cos(a), R * math.sin(a), height(R) + 1.1))
           for a in [math.radians(-34 + 68 * k / 30) for k in range(31)]]
    s.tube("brace", arc, 1.15, seg=14, squash=0.55, style={"shadow": False})
    for i in range(n):
        ang = math.radians(31) * (i / (n - 1) * 2 - 1)
        s.ball(f"tie{i}", tuple(P(R * math.cos(ang), R * math.sin(ang), height(R) + 1.75)), 0.45, seg=10,
               style={"fill": "k", "shadow": False, "outline": False})
    # handle: from the crossbar back to the end, with bamboo joints
    hz = lambda r: height(max(r, 0)) + 2.3
    s.tube("handle", [tuple(P(r, 0, hz(r))) for r in (14, 7, 0, -12, -26, -40)], 1.35, seg=18)
    for j, r in enumerate((-13, -29)):
        s.tube(f"joint{j}", [tuple(P(r + 0.7, 0, hz(r))), tuple(P(r - 0.7, 0, hz(r)))], 1.65, seg=18,
               style={"shadow": False})
    # binding at the neck
    for j, r in enumerate((0.0, 1.8)):
        s.tube(f"bind{j}", [tuple(P(r + 0.5, 0, hz(r))), tuple(P(r - 0.5, 0, hz(r)))], 1.8, seg=18,
               style={"fill": "hx", "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("kumade", "熊手 (kumade, bamboo rake)", az=0, el=52, ground=None)
    save(d, "kumade", png=sys.argv[1] if len(sys.argv) > 1 else None)
