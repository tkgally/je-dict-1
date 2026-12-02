"""ぞうり (zōri): a pair of flat thonged sandals, seen from above and in front."""
import math
from kit import Drawing, Proj, smooth, poly, dense

# half outline of one sole in plan (x across, y along; toe at +y), mirrored to close it
HALF = [(0, 50), (11, 47.5), (17.5, 38), (19.5, 18), (18.5, -8), (17.5, -30), (13, -44), (0, -50)]
PLAN = HALF + [(-x, y) for x, y in HALF[-2:0:-1]]


def thick(y):
    """Sole thickness: thicker at the heel than at the toe."""
    return 4.5 + 4.0 * (50 - y) / 100


def one(d, P, dx, turn):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    def place(x, y, z=0.0):
        return P(x * c - y * s + dx, x * s + y * c, z)
    plan = dense(PLAN, closed=True, per=12)
    top = [place(x, y, thick(y)) for x, y in plan]
    bot = [place(x, y, 0) for x, y in plan]
    # side wall: the near part of the outline, between its leftmost and rightmost points
    iL = min(range(len(top)), key=lambda i: top[i][0])
    iR = max(range(len(top)), key=lambda i: top[i][0])
    m = len(top)
    run = [(iL + k) % m for k in range((iR - iL) % m + 1)]
    if sum(top[i][1] for i in run) / len(run) < sum(p[1] for p in top) / m:      # that was the far side
        run = [(iL - k) % m for k in range((iL - iR) % m + 1)]
    wall = poly([top[i] for i in run] + [bot[i] for i in run[::-1]], True)
    d.path(wall, "o")
    d.hatch(wall, "d")
    d.path(poly(top, True), "o")
    # woven surface: fine lines across the footbed, inside a narrow plain border
    inner = [place(x * 0.84, y * 0.93, thick(y)) for x, y in plan]
    cid = d.clip(poly(inner, True))
    d.path(poly(inner, True), "f")
    rows = " ".join(f"M{place(-22, y, thick(y))[0]:.1f},{place(-22, y, thick(y))[1]:.1f} "
                    f"L{place(22, y, thick(y))[0]:.1f},{place(22, y, thick(y))[1]:.1f}"
                    for y in [v * 0.5 for v in range(-94, 95, 7)])
    d.path(rows, "f", clip=cid)
    # thong (hanao): from the toe post back to each side, arching over the foot
    def strap(side):
        pts = []
        for i in range(13):
            t = i / 12
            x = side * 17.2 * math.sin(t * math.pi / 2) ** 0.9
            y = 24 - 36 * t
            z = thick(y) + 2.5 * (1 - t) + 9.5 * math.sin(math.pi * t) ** 0.8
            pts.append(place(x, y, z))
        return smooth(pts)
    order = (-1, 1) if place(-17, 0)[1] < place(17, 0)[1] else (1, -1)   # far strap first
    for side in order:
        d.rod(strap(side), 6.2, "o")
    post = [place(0, 24, thick(24) - 0.5), place(0, 24, thick(24) + 3.2)]
    d.rod(poly(post), 4.4, "o")


def draw():
    d = Drawing("zori", "ぞうり (zōri, thonged sandals)")
    P = Proj(origin=(121, 136), scale=1.8, yaw=0, pitch=52)
    one(d, P, -27, 24)
    one(d, P, 27, 14)
    return d
