"""だるま (daruma): a round papier-mâché good-luck doll. One eye is painted in when a wish is
made, the other when it comes true; here one eye is still blank."""
from kit import Drawing, ellipse, smooth, poly, join


def draw():
    d = Drawing("daruma", "だるま (daruma doll)")
    d.hatch(ellipse(132, 216, 70, 6), "l")
    # squat and bottom-heavy, so that it rights itself when pushed over
    side = [(120, 34), (152, 40), (178, 64), (192, 104), (194, 146), (182, 184), (158, 208), (132, 214)]
    body = smooth(side + [(240 - x, y) for x, y in side[-1:0:-1]], closed=True)
    d.path(body, "o")
    bc = d.clip(body)
    # the red robe: a light tone all over, deeper down the right side
    d.note("robe")
    d.hatch("M0,0 H240 V240 H0 Z", "l", clip=bc)
    d.hatch(smooth([(176, 56), (196, 104), (198, 150), (184, 190), (150, 216), (172, 190), (180, 150), (176, 104)], closed=True), "d", clip=bc)
    # gold bands that follow the curve of the body on each side of the belly
    d.note("gold bands")
    arc = ((192, 132), (191, 156), (183, 180), (168, 199))
    def ring(s, k):
        return [(120 + s * (x - 120) * k, 150 + (y - 150) * (0.5 + 0.5 * k) + (1 - k) * 26) for x, y in arc]
    for s in (-1, 1):
        for k0, k1 in ((0.82, 0.70), (0.56, 0.44)):
            outer, inner = ring(s, k0), ring(s, k1)
            d.path(join(("s", outer), ("p", [outer[-1], inner[-1]]), ("s", inner[::-1]), ("p", [inner[0], outer[0]])), "i", clip=bc)
    # the robe's opening below the face
    d.path("M84,138 Q120,166 156,138", "d")
    # face
    d.note("face")
    face = smooth([(120, 62), (146, 58), (168, 70), (176, 96), (166, 122), (142, 136), (120, 138), (98, 136),
                   (74, 122), (64, 96), (72, 70), (94, 58)], closed=True)
    d.path(face, "o")
    # eyebrows: bold sweeping strokes
    for s in (-1, 1):
        x = lambda v: 120 + s * v
        d.path(f"M{x(8)},{84} C{x(18)},{66} {x(40)},{64} {x(50)},{80} C{x(40)},{73} {x(22)},{74} {x(8)},{84} Z", "k")
        d.path(f"M{x(44)},{74} q{s * 5},{-6} {s * 9},{-3} M{x(48)},{79} q{s * 5},{-3} {s * 8},{1}", "d")
        d.circle(x(27), 94, 11.5, "i")
    d.circle(120 - 27, 94, 5.2, "k")
    # nose, moustache, mouth
    d.path("M114,102 Q120,96 126,102 M112,108 Q120,112 128,108", "d")
    for s in (-1, 1):
        x = lambda v: 120 + s * v
        d.path(f"M{x(6)},{116} C{x(18)},{110} {x(34)},{112} {x(44)},{122} C{x(32)},{120} {x(18)},{120} {x(6)},{116} Z", "k")
        d.path(f"M{x(30)},{122} q{s * 6},{4} {s * 10},{9} M{x(22)},{123} q{s * 5},{5} {s * 7},{9}", "d")
    d.path("M112,124 Q120,128 128,124", "l")
    return d
