"""Diagram: parts of a kimono (着物), shown as worn, with the main parts labelled."""
from kit import Drawing, smooth, poly, join


def draw():
    d = Drawing("kimono", "着物 (kimono): its parts", desc="A kimono as worn, seen from the front, with labels for the "
                "collar (襟), sleeve (袖), sleeve opening (袖口), hanging part of the sleeve (袂), sash (帯) and hem (裾).")
    # ---- sleeves (behind the body)
    d.note("sleeves")
    for sgn in (-1, 1):
        x = lambda v: 120 + sgn * v
        d.path(f"M{x(30)},{49} L{x(84)},{58} V{120} Q{x(84)},{128} {x(76)},{128} H{x(36)} V{90} Z", "o")
        d.path(f"M{x(81)},{60} V{90} M{x(84)},{90} H{x(81)}", "f")     # the sleeve opening, where the hand comes out
    # ---- body
    d.note("body")
    body = "M92,46 Q120,54 148,46 L154,50 L158,92 L163,212 Q120,217 77,212 L82,92 L86,50 Z"
    d.path(body, "o")
    bc = d.clip(body)
    d.hatch("M150,132 L163,132 L166,216 L146,216 Z", "l", clip=bc)
    # front panels: the wearer's left side wraps over the right, so the upper edge runs from our right to our left
    d.path("M104,132 L98,214", "d", clip=bc)                                      # edge of the upper front panel
    d.path("M112,132 L109,214", "f", clip=bc)
    # collar: a band round the neck and down the front
    d.note("collar")
    under = "M105,47 L112,45 L126,78 L119,81 Z"            # the under side of the collar, hidden where they cross
    d.path(under, "i", clip=bc)
    over = "M135,45 L142,48 L108,108 L100,106 Z"
    d.path(over, "o")
    d.path("M112,45 Q123,50 135,45", "d")
    # sash (obi) and its cord
    d.note("sash")
    obi = "M82.5,104 H157.5 L158.5,132 H81.5 Z"
    d.path(obi, "o")
    d.hatch(obi, "x")
    d.path("M82,117.5 H158", "wl")
    d.path("M82,117.5 H158", "f")
    # ---- labels
    d.note("labels")
    d.term(150, 20, "襟", "えり")
    d.leader(152, 23, 136, 52)
    d.term(6, 30, "袖", "そで")
    d.leader(22, 34, 56, 72)
    d.term(4, 158, "袖口", "そでぐち")
    d.leader(22, 147, 37.5, 76)
    d.term(196, 158, "袂", "たもと")
    d.leader(204, 147, 192, 120)
    d.term(176, 186, "帯", "おび")
    d.leader(178, 176, 152, 124)
    d.term(186, 228, "裾", "すそ")
    d.leader(190, 218, 150, 208)
    return d
