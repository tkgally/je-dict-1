"""三味線 (shamisen): three-stringed lute with its plectrum (bachi)."""
from kit import Drawing, smooth, poly, xf, join, dense

# The instrument is laid out upright in centimetres (x across, y down, origin at the centre of the
# body), then turned and scaled onto the canvas, so that hatching keeps one direction.
ROT, SCALE, MOVE = 43, 2.32, (64, 176)


def T(pts):
    return xf(pts, ROT, SCALE, MOVE)


def rrect(w, h, bulge, r, cy=0.0):
    """A square with rounded corners and gently bulging sides (the shape of the body)."""
    a, b = w / 2, h / 2
    return [(-a + r, cy - b), (0, cy - b - bulge), (a - r, cy - b), (a, cy - b + r), (a + bulge, cy), (a, cy + b - r),
            (a - r, cy + b), (0, cy + b + bulge), (-a + r, cy + b), (-a, cy + b - r), (-a - bulge, cy), (-a, cy - b + r)]


def draw():
    d = Drawing("shamisen", "三味線 (shamisen)")
    top = -10.8                     # top edge of the body
    nut = top - 62                  # where the neck meets the pegbox
    # ---- body: side face (shows as a band along the lower edges), then the skin
    d.note("body")
    side = dense(rrect(19.6, 21.4, 0.9, 2.6), closed=True)
    d.path(poly([(x + 4.5, y + 5) for x, y in T(side)], True), "o")
    d.hatch(poly([(x + 4.5, y + 5) for x, y in T(side)], True), "d")
    d.path(poly(T(side), True), "o")
    d.path(poly(T(dense(rrect(17.6, 19.4, 0.8, 2.2), closed=True)), True), "f")
    # patch where the plectrum strikes
    d.path(smooth(T([(-5.4, top + 1.1), (-4.2, top + 4.2), (0, top + 5.8), (4.2, top + 4.2), (5.4, top + 1.1)])), "f")
    # ---- neck
    d.note("neck and pegbox")
    neck = [(-1.3, top + 0.3), (-1.25, nut), (1.25, nut), (1.3, top + 0.3)]
    d.path(poly(T(neck), True), "o")
    d.hatch(poly(T([(0.45, top + 0.3), (0.45, nut), (1.25, nut), (1.3, top + 0.3)]), True), "l")
    # pegs: long tapered handles, two to one side and one to the other
    for y, sgn in ((nut - 4.2, -1), (nut - 7.6, 1), (nut - 11.0, -1)):
        peg = [(sgn * 1.2, y - 0.55), (sgn * 9.6, y - 1.0), (sgn * 10.2, y), (sgn * 9.6, y + 1.0), (sgn * 1.2, y + 0.55)]
        tip = [(-sgn * 1.2, y - 0.45), (-sgn * 2.8, y - 0.4), (-sgn * 2.8, y + 0.4), (-sgn * 1.2, y + 0.45)]
        d.path(poly(T(tip), True), "i")
        d.path(poly(T(peg), True), "o")
    # pegbox and the head curving back at the top
    head = [(-1.25, nut), (-1.5, nut - 3), (-1.6, nut - 12.5), (-2.3, nut - 15.2), (-1.5, nut - 17.3), (0, nut - 17.9),
            (1.5, nut - 17.3), (2.3, nut - 15.2), (1.6, nut - 12.5), (1.5, nut - 3), (1.25, nut)]
    d.path(smooth(T(head)) + " Z", "o")
    d.path(poly(T([(-0.55, nut - 2.2), (-0.55, nut - 12.4), (0.55, nut - 12.4), (0.55, nut - 2.2)]), True), "k")
    d.path(smooth(T([(-2.0, nut - 14.6), (0, nut - 15.6), (2.0, nut - 14.6)])), "d")
    d.path(poly(T([(-1.4, nut), (1.4, nut)])), "l")
    # ---- tail cord, bridge, strings
    d.note("tail cord, bridge and strings")
    bottom = 10.7
    d.path(poly(T([(-0.9, bottom + 0.6), (-0.9, bottom + 2.6), (0.9, bottom + 2.6), (0.9, bottom + 0.6)]), True), "i")
    d.path(smooth(T([(-1.6, bottom - 0.6), (-1.9, bottom + 0.9), (0, bottom + 1.5), (1.9, bottom + 0.9), (1.6, bottom - 0.6)])), "d")
    bridge_y = bottom - 3.6
    for x in (-0.75, 0, 0.75):
        d.path(poly(T([(x * 0.85, nut - 2.4), (x * 1.5, bridge_y), (x * 1.1, bottom + 0.7)])), "f")
    d.path(poly(T([(-3.1, bridge_y + 0.45), (-2.6, bridge_y - 0.45), (2.6, bridge_y - 0.45), (3.1, bridge_y + 0.45)]), True), "i")
    # ---- plectrum (bachi)
    d.note("plectrum")
    def B(pts):
        return xf(pts, -20, 2.32, (184, 190))
    left = [(-1.5, 9.5), (-1.45, 2), (-1.9, -3), (-3.4, -7.2), (-5.4, -9.6)]
    edge = [(-5.4, -9.6), (0, -10.3), (5.4, -9.6)]
    right = [(-x, y) for x, y in left[::-1]]
    d.path(join(("s", B(left)), ("s", B(edge)), ("s", B(right))), "o")
    d.hatch(join(("s", B([(5.4, -9.6), (3.4, -7.2), (1.9, -3), (1.45, 2), (1.5, 9.5)])), ("p", B([(1.5, 9.5), (0.1, 9.5)])),
                 ("s", B([(0.1, 9.5), (0.1, 2), (0.2, -3), (0.9, -7.4), (2.2, -10.0)]))), "l")
    d.path(smooth(B([(-1.9, -3), (0, -2.3), (1.9, -3)])), "f")
    return d
