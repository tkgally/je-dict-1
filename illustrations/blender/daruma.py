"""だるま (daruma), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, ellipsoid, circle2d

# 福 (good fortune), the character painted on the belly: strokes in a 10 x 10 box, y downward
FUKU = [[(2.2, 0.6), (2.9, 1.5)], [(0.7, 2.6), (3.9, 2.6), (2.6, 4.4), (0.8, 6.0)], [(2.5, 4.3), (2.5, 9.6)], [(3.0, 5.0), (4.0, 6.0)],
        [(5.0, 1.1), (9.5, 1.1)], [(5.7, 2.6), (8.9, 2.6), (8.9, 4.5), (5.7, 4.5), (5.7, 2.6)],
        [(5.0, 5.7), (9.5, 5.7), (9.5, 9.5), (5.0, 9.5), (5.0, 5.7)], [(7.25, 5.7), (7.25, 9.5)], [(5.0, 7.6), (9.5, 7.6)]]


def dense(pl, step=0.25):
    out = []
    for a, b in zip(pl, pl[1:]):
        k = max(1, int(math.dist(a, b) / step))
        out += [(a[0] + (b[0] - a[0]) * i / k, a[1] + (b[1] - a[1]) * i / k) for i in range(k)]
    return out + [pl[-1]]


def build():
    s = Scene()
    R = (5.3, 5.0, 6.0)
    C = (0, 0, 5.6)
    s.ball("body", C, 1.0, scale=R, seg=96, style={"fill": "hl"})
    surf = ellipsoid(C, R)
    paper = {"fill": None}
    # face: a white window
    face = catmull([(0, 44), (16, 46), (34, 38), (44, 22), (40, 6), (22, -4), (0, -6), (-22, -4), (-40, 6), (-44, 22), (-34, 38), (-16, 46)], per=6, closed=True)
    s.surf_patch("face", surf, face, paper, rings=8, edge="l")
    s.eps = 0.05
    for sg in (-1, 1):
        brow = catmull([(sg * 4, 30), (sg * 12, 38), (sg * 26, 39), (sg * 37, 30), (sg * 26, 34), (sg * 13, 33)], per=5, closed=True)
        s.surf_patch(f"brow{sg}", surf, brow, rings=3)
        s.surf_patch(f"eye{sg}", surf, circle2d(sg * 19, 22, 8.2, 7.6), paper, rings=3, edge="d")
        tash = catmull([(sg * 4, 5), (sg * 14, 9), (sg * 27, 8), (sg * 36, 1), (sg * 26, 3), (sg * 13, 3)], per=5, closed=True)
        s.surf_patch(f"tash{sg}", surf, tash, rings=3)
    s.eps = 0.08
    s.surf_patch("pupil", surf, circle2d(-19, 22, 3.6, 3.4), rings=2)
    s.surf_lines("nose", surf, [catmull([(-4, 14), (0, 18), (4, 14)], per=6), catmull([(-5, 9.5), (0, 7.5), (5, 9.5)], per=6),
                                catmull([(-6, 0), (0, -2.5), (6, 0)], per=6)], "d")
    # gold bands on each side of the belly
    s.eps = 0.03
    for sg in (-1, 1):
        for i, (u0, u1) in enumerate(((52, 62), (36, 45))):
            band = [(sg * u, v) for u, v in [(u0, -8), (u0 - 2, -24), (u0 - 9, -40), (u1 - 9, -40), (u1 - 2, -24), (u1, -8)]]
            s.surf_patch(f"band{sg}{i}", surf, catmull(band, per=4, closed=True), paper, rings=3, edge="d")
    # 福 on the belly
    s.eps = 0.05
    k = 3.3
    strokes = [[((x - 5) * k, -14 - (y - 0) * k * 0.95) for x, y in dense(st)] for st in FUKU]
    s.surf_lines("fuku", surf, strokes, "l")
    return s


if __name__ == "__main__":
    d = build().render("daruma-b", "だるま (daruma doll)", az=-16, el=10, ground=0.25, shade_at=-0.2)
    save(d, "daruma", png=sys.argv[1] if len(sys.argv) > 1 else None)
