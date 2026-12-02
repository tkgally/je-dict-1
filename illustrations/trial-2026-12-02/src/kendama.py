"""けん玉 (kendama): cup-and-ball toy. The handle (ken) with its spike and three cups, and the ball on its string."""
import math
from kit import Drawing, ellipse, smooth, poly, half_ellipse, join


def draw():
    d = Drawing("kendama", "けん玉 (kendama, cup-and-ball toy)")
    cx, tilt = 88, 0.22
    # string: from the hole in the cross-piece, hanging slack, to the top of the ball
    d.path(smooth([(cx + 6, 99), (cx + 14, 132), (cx + 22, 176), (cx + 40, 200), (cx + 58, 176), (cx + 66, 148),
                   (cx + 80, 132), (cx + 96, 131)]), "d")
    # handle below the cross-piece, flaring to the base cup
    ken = d.revolve(cx, [(104, 9), (132, 8), (156, 7.5), (176, 9.5), (194, 15), (206, 19), (214, 19.5)], tilt)
    ken.shade(frac=0.35, kind="l")
    ken.band(138).band(142, "f").band(190).band(194, "f")
    ken.band(208, "f")
    # spike
    d.note("spike")
    spike = [(cx - 7.5, 86), (cx - 7, 62), (cx - 5.5, 44), (cx - 2.2, 26), (cx, 20)]
    right = [(2 * cx - x, y) for x, y in spike[::-1]]
    d.path(join(("s", spike), ("s", right)), "o")
    d.hatch(join(("s", [(cx + 2.5, 30), (cx + 3, 50), (cx + 3.5, 86)]), ("p", [(cx + 3.5, 86), (cx + 8, 86)]),
                 ("s", [(cx + 8, 86), (cx + 7, 62), (cx + 5.5, 44), (cx + 2.5, 30)])), "l")
    # cross-piece: big cup on the left, small cup on the right
    d.note("cross-piece with the big cup (left) and small cup (right)")
    L, R, y0 = cx - 45, cx + 43, 96
    top = [(L, y0 - 23), (L + 12, y0 - 20.5), (cx - 12, y0 - 12), (cx, y0 - 11), (cx + 12, y0 - 12), (R - 11, y0 - 18), (R, y0 - 20)]
    bot = [(R, y0 + 20), (R - 11, y0 + 18), (cx + 12, y0 + 12), (cx, y0 + 11), (cx - 12, y0 + 12), (L + 12, y0 + 20.5), (L, y0 + 23)]
    body = join(("s", top), ("s", [(R, y0 - 20), (R + 3.2, y0), (R, y0 + 20)]), ("s", bot), ("p", [(L, y0 + 23), (L, y0 - 23)]))
    d.path(body, "o")
    cid = d.clip(body)
    d.hatch(join(("s", [(L + 6, y0 + 14), (cx - 12, y0 + 6.5), (cx + 12, y0 + 6.5), (R + 2, y0 + 13)]),
                 ("p", [(R + 2, y0 + 13), (R + 2, y0 + 24), (L, y0 + 26), (L + 6, y0 + 14)])), "l", clip=cid)
    for x, k in ((L + 13, 20.6), (L + 17, 18.6), (R - 12, 18.2), (R - 16, 16.4)):
        d.path(f"M{x},{y0 - k} Q{x + 2.4},{y0} {x},{y0 + k}", "f")
    # the mouth of the big cup, turned a little toward us
    d.path(ellipse(L, y0, 5.6, 23), "o")
    d.hatch(ellipse(L, y0, 3.4, 19.5), "d")
    d.path(ellipse(L, y0, 3.4, 19.5), "f")
    # string hole
    d.circle(cx + 6, 99, 1.3, "k")
    # ball, with the hole that fits over the spike
    d.note("ball")
    bx, by, r = 190, 168, 37
    d.hatch(ellipse(bx + 8, by + r + 1, 34, 5), "l")
    d.ball(bx, by, r)
    bc = d.clip(ellipse(bx, by, r, r))
    for k in (0, 6):
        d.path(smooth([(bx - r - 2, by - 12 + k), (bx - 14, by - 22 + k), (bx + 14, by - 22 + k), (bx + r + 2, by - 10 + k)]), "f", clip=bc)
    # A round hole on a sphere, seen off-centre, is an ellipse squeezed along the line from the
    # centre of the ball to the hole, by the cosine of how far round the ball it sits.
    hx, hy, a = -14.0, 15.0, 10.5
    rho = math.hypot(hx, hy)
    squeeze = math.sqrt(1 - (rho / r) ** 2)
    turn = math.degrees(math.atan2(hy, hx))
    for scale, cls in ((1.16, "f"), (1.0, "k")):
        d.path(ellipse(bx + hx, by + hy, a * scale * squeeze, a * scale), cls,
               transform=f"rotate({turn:.1f} {bx + hx:.1f} {by + hy:.1f})")
    return d
