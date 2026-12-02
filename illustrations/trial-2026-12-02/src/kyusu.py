"""急須 (kyūsu): a small teapot for Japanese tea, with the handle sticking out at the side."""
from kit import Drawing, ellipse, smooth, poly, join, half_ellipse


def draw():
    d = Drawing("kyusu", "急須 (kyūsu, teapot)")
    cx, tilt = 112, 0.3
    d.hatch(ellipse(cx + 22, 188, 74, 9), "l")
    # spout: behind the body, to the left
    d.note("spout")
    d.path(join(("s", [(cx - 40, 112), (cx - 62, 108), (cx - 78, 98), (cx - 88, 88)]),
                ("p", [(cx - 88, 88), (cx - 98, 97)]),
                ("s", [(cx - 98, 97), (cx - 86, 116), (cx - 66, 134), (cx - 40, 146)])), "o")
    d.path(ellipse(cx - 93, 92.5, 7.2, 3.6), "i", transform=f"rotate(-42 {cx - 93} 92.5)")
    d.hatch(ellipse(cx - 93, 92.5, 4.6, 1.9), "d")
    d.path(ellipse(cx - 93, 92.5, 4.6, 1.9), "k", transform=f"rotate(-42 {cx - 93} 92.5)")
    # body
    d.note("body")
    body = d.revolve(cx, [(92, 38), (98, 50), (112, 61), (132, 65), (154, 58), (172, 44), (180, 40)], tilt)
    body.shade(frac=0.55, kind="l", y_from=98)
    body.band(116, "f").band(119.5, "f")
    # lid: a low dome sitting in the mouth, with a knob
    d.note("lid")
    d.path(ellipse(cx, 92, 34, 34 * tilt), "i")
    d.path(f"M{cx - 31},{91} C{cx - 26},{74} {cx + 26},{74} {cx + 31},{91} A31,{31 * tilt:.1f} 0 0 1 {cx - 31},{91} Z", "o")
    d.path(f"M{cx + 12},{80} C{cx + 22},{82} {cx + 28},{86} {cx + 31},{91} A31,{31 * tilt:.1f} 0 0 1 {cx + 14},{99.5} "
           f"C{cx + 20},{92} {cx + 19},{86} {cx + 12},{80} Z", "hl")
    d.path(f"M{cx - 7},{78.5} C{cx - 10},{70} {cx - 9},{65} {cx},{65} C{cx + 9},{65} {cx + 10},{70} {cx + 7},{78.5} "
           f"A7,2.2 0 0 1 {cx - 7},{78.5} Z", "o")
    d.circle(cx + 15, 86.5, 1.1, "k")
    # handle: a hollow tube pointing out to the right and a little toward us
    d.note("handle")
    # where the tube meets the rounded body the joint is a curve, not a straight line
    joint = [(cx + 49, 141), (cx + 44.5, 135), (cx + 43.5, 127), (cx + 46, 119.5), (cx + 51, 115.5)]
    d.path(join(("s", [(cx + 51, 115.5), (cx + 68, 118), (cx + 88, 121), (cx + 104, 123)]),
                ("p", [(cx + 104, 123), (cx + 99, 152)]),
                ("s", [(cx + 99, 152), (cx + 82, 146), (cx + 66, 141.5), (cx + 49, 141)]),
                ("s", joint)), "o")
    d.hatch(join(("s", [(cx + 46, 134), (cx + 76, 138), (cx + 100, 145)]), ("p", [(cx + 100, 145), (cx + 99, 152)]),
                 ("s", [(cx + 99, 152), (cx + 82, 146), (cx + 66, 141.5), (cx + 49, 141)])), "l")
    d.path(ellipse(cx + 101.5, 137.5, 6.4, 14.8), "o", transform=f"rotate(10 {cx + 101.5} 137.5)")
    d.path(ellipse(cx + 101.5, 137.5, 3.6, 11), "k", transform=f"rotate(10 {cx + 101.5} 137.5)")
    return d
