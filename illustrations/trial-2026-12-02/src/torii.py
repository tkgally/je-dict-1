"""鳥居 (torii): the gate at the entrance to a Shinto shrine. Two pillars, a curved top lintel
on a second beam, and a tie beam below."""
from kit import Drawing, poly, smooth, join, ellipse


def draw():
    d = Drawing("torii", "鳥居 (torii, shrine gate)")
    G = 212                                      # ground
    d.path(f"M14,{G + 0.5} H226", "d")
    d.hatch(f"M60,{G + 1} H214 L226,{G + 9} H74 Z", "l")
    # tie beam (nuki): passes through both pillars, drawn first so the pillars cross it
    d.note("tie beam")
    d.path("M40,98 H200 V110 H40 Z", "o")
    d.hatch("M40,106 H200 V110 H40 Z", "l")
    # pillars, leaning slightly inward
    d.note("pillars")
    for s in (-1, 1):
        x = lambda v: 120 + s * v
        pil = poly([(x(43), 70), (x(55), 70), (x(59.5), G), (x(45.5), G)], True)
        d.path(pil, "o")
        pc = d.clip(pil)
        xl, xr = sorted((x(43), x(55)))          # shade the right-hand side of each pillar
        bl, br = sorted((x(45.5), x(59.5)))
        d.hatch(poly([(xl + 6.5, 70), (xr, 70), (br, G), (bl + 7.5, G)], True), "l", clip=pc)
        # wedges where the tie beam passes through
        d.path(poly([(x(41.5), 95), (x(46), 95), (x(46), 98), (x(41.5), 98)], True), "i")
        d.path(poly([(x(55.5), 95), (x(60), 95), (x(60), 98), (x(55.5), 98)], True), "i")
        # base stone
        d.path(f"M{x(42)},{G} Q{x(42)},{G - 9} {x(46)},{G - 9} H{x(59)} Q{x(63)},{G - 9} {x(63)},{G} Z", "o")
    # centre strut with tablet frame
    d.note("centre strut")
    d.path("M113,70 H127 V98 H113 Z", "o")
    d.path("M116,74 H124 V94 H116 Z", "f")
    # lower lintel (shimaki) and curved top lintel (kasagi)
    d.note("lintels")
    low = join(("s", [(30, 62), (75, 68.5), (120, 70), (165, 68.5), (210, 62)]), ("p", [(210, 62), (212, 53)]),
               ("s", [(212, 53), (165, 59.5), (120, 61), (75, 59.5), (28, 53)]), ("p", [(28, 53), (30, 62)]))
    d.path(low, "o")
    d.hatch(low, "l")
    top = join(("s", [(22, 53), (72, 59.5), (120, 61), (168, 59.5), (218, 53)]), ("p", [(218, 53), (224, 38)]),
               ("s", [(224, 38), (170, 47.5), (120, 49), (70, 47.5), (16, 38)]), ("p", [(16, 38), (22, 53)]))
    d.path(top, "o")
    d.path(smooth([(18, 42.5), (70, 51.5), (120, 53), (170, 51.5), (222, 42.5)]), "f")
    return d
