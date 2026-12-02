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
    # Things standing in the bowl: hidden by the near rim, free to rise above the far one.
    inside = d.clip(f"M0,0 H240 V77.5 H{cx + 60} A60,16.2 0 0 1 {cx - 60},77.5 H0 Z")
    with d.g(clip=inside, comment="charcoal"):
        for pts in ([(88, 85), (86, 76), (93, 70), (104, 72), (107, 81), (100, 87)],
                    [(105, 83), (107, 72), (116, 66), (127, 69), (129, 80), (119, 87)],
                    [(124, 87), (126, 78), (135, 75), (143, 80), (141, 88), (132, 90)]):
            d.path(poly(pts, True), "k")
        d.path("M90,76 l5,4 l6,-1 M110,73 l6,4 l7,-2 M116,78 l3,5 M129,80 l6,3 l4,-1", "wl")
    # fire tongs (hibashi) standing in the ash, leaning on the far rim
    with d.g(clip=inside, comment="fire tongs"):
        d.rod("M146,86 L192,26", 3.6, "i")
        d.rod("M153,88 L199,31", 3.6, "i")
        d.circle(194.5, 23, 3.2, "i")
        d.circle(201.5, 28, 3.2, "i")
    return d
