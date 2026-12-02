"""火鉢 (hibachi): a round ceramic charcoal brazier with ash, charcoal and fire tongs."""
from kit import Drawing, ellipse, smooth, poly, half_ellipse


def draw():
    d = Drawing("hibachi", "火鉢 (hibachi, charcoal brazier)")
    cx, tilt = 116, 0.27
    # shadow on the floor
    d.hatch(ellipse(cx + 30, 200, 58, 7), "l")
    # body: (height, radius) from the rim down to the foot
    body = d.revolve(cx, [(76, 70), (84, 77), (106, 87), (136, 90), (168, 82), (188, 70), (198, 62)], tilt)
    body.shade(frac=0.5, kind="l", y_from=80)
    body.band(102).band(106.5, "f")
    body.band(178, "d")
    # mouth: rolled rim, shadowed inner wall, bed of ash
    mouth = body.opening(60, depth=1.5)
    with d.g(clip=mouth, comment="inside the mouth"):
        d.hatch(ellipse(cx, 77, 70, 22), "d")
        d.path(ellipse(cx, 91, 59, 14), "i")
        d.hatch(ellipse(cx, 91, 59, 14), "st")
    # charcoal
    d.note("charcoal")
    for pts in ([(92, 90), (89, 80), (97, 74), (108, 76), (112, 86), (104, 92)],
                [(110, 87), (112, 76), (121, 70), (133, 73), (135, 84), (124, 91)],
                [(131, 91), (134, 81), (144, 78), (152, 84), (150, 93), (139, 95)]):
        d.path(poly(pts, True), "k")
    d.path("M93,80 l5,4 l6,-1 M115,77 l6,4 l7,-2 M121,82 l3,5 M137,84 l6,3 l5,-1", "wl")
    # fire tongs (hibashi) standing in the ash
    d.note("fire tongs")
    d.rod("M150,90 L196,30", 3.6, "i")
    d.rod("M158,92 L203,35", 3.6, "i")
    d.circle(198.5, 27, 3.2, "i")
    d.circle(205.5, 32, 3.2, "i")
    return d
