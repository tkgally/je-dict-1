"""Diagram: the parts of a kimono (着物), shown as worn and seen from the front, arms held out.
The one thing to make clear: which part each word names. Six words, all headwords."""
from kit import Drawing

CX = 120


def draw():
    d = Drawing("kimono", "着物 (kimono) and the names of its parts",
                desc="A kimono as worn, seen from the front with the arms held out. Labels: 襟 (eri, collar), 袖 (sode, sleeve), "
                     "袖口 (sodeguchi, the opening the hand comes out of), 袂 (tamoto, the hanging pouch of the sleeve), "
                     "帯 (obi, sash) and 裾 (suso, hem).")
    # ---- sleeves: a deep rectangle hanging from the arm, open at the wrist only part of the way down
    d.note("sleeves")
    for sg in (-1, 1):
        X = lambda v, sg=sg: CX + sg * v
        d.path(f"M{X(26)},56 L{X(82)},64 V126 Q{X(82)},133 {X(75)},133 H{X(38)} Q{X(32)},133 {X(32)},127 V96 Z", "o")
        d.path(f"M{X(79)},66.5 V92", "d")                              # the opening for the hand
        d.path(f"M{X(82)},92 H{X(77.5)}", "f")
    # ---- body
    d.note("body")
    body = f"M{CX - 27},53 L{CX - 33},58 L{CX - 36},100 L{CX - 41},218 Q{CX},224 {CX + 41},218 L{CX + 36},100 L{CX + 33},58 L{CX + 27},53 Q{CX},62 {CX - 27},53 Z"
    d.path(body, "o")
    bc = d.clip(body)
    # the front panels below the sash: the wearer's left panel lies on top, its edge running down our left of centre
    d.path(f"M{CX - 14},138 L{CX - 20},221", "d", clip=bc)
    # ---- collar: the wearer's left side crosses over the right
    d.note("collar")
    d.path(f"M{CX - 16},55.5 L{CX - 9},53.5 L{CX - 0.2},71.4 L{CX - 4.3},79.3 Z", "i", clip=bc)    # under side, hidden below the crossing
    d.path(f"M{CX + 9},53.5 L{CX + 16},55.5 L{CX - 12},112 L{CX - 20},110 Z", "o")                  # upper side
    d.path(f"M{CX - 9},53.5 Q{CX},57.5 {CX + 9},53.5", "d")                                         # back of the neck
    # ---- sash
    d.note("sash")
    obi = f"M{CX - 36.5},108 H{CX + 36.5} L{CX + 37.5},138 H{CX - 37.5} Z"
    d.path(obi, "o")
    d.hatch(obi, "x")
    d.path(f"M{CX - 37},123 H{CX + 37}", "wl")
    d.path(f"M{CX - 37},121.6 H{CX + 37} M{CX - 37},124.4 H{CX + 37}", "f")                         # the cord round the sash
    # ---- labels
    d.note("labels")
    d.term(148, 22, "襟", "えり")
    d.leader(150, 26, CX + 11, 60)
    d.term(8, 38, "袖", "そで")
    d.leader(22, 42, 62, 80)
    d.term(4, 160, "袖口", "そでぐち")
    d.leader(22, 149, CX - 80, 80)
    d.term(196, 160, "袂", "たもと")
    d.leader(204, 149, CX + 62, 124)
    d.term(184, 190, "帯", "おび")
    d.leader(186, 180, CX + 30, 130)
    d.term(190, 232, "裾", "すそ")
    d.leader(193, 221, CX + 30, 216)
    return d
