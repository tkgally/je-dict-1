"""だるま (daruma): a round papier-mâché good-luck doll. One eye is painted in when a wish is
made, the other when it comes true; here one eye is still blank."""
from kit import Drawing, ellipse, smooth, poly, join


def draw():
    d = Drawing("daruma", "だるま (daruma doll)")
    d.hatch(ellipse(132, 216, 70, 6), "l")
    body = smooth([(120, 30), (154, 38), (180, 66), (192, 108), (190, 152), (172, 194), (140, 214), (100, 214),
                   (68, 194), (50, 152), (48, 108), (60, 66), (86, 38)], closed=True)
    d.path(body, "o")
    bc = d.clip(body)
    # the red robe: hatched all over, leaving the face and the gold markings white
    d.note("robe")
    d.hatch("M0,0 H240 V240 H0 Z", "l", clip=bc)
    d.hatch(smooth([(176, 60), (194, 108), (192, 154), (172, 198), (136, 218), (176, 222), (206, 160), (204, 90)], closed=True), "l", clip=bc)
    # gold stripes at the sides and on the belly
    d.note("gold markings")
    for s in (-1, 1):
        for x0, y0, x1, y1 in ((63, 150, 76, 196), (79, 158, 92, 205), (96, 162, 107, 210)):
            xa, xb = 120 + s * (x0 - 120), 120 + s * (x1 - 120)
            ym = (y0 + y1) / 2
            d.path(f"M{xa},{y0} Q{xa + s * 9},{ym} {xb},{y1} Q{xa - s * 5},{ym} {xa},{y0} Z", "i", clip=bc)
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
