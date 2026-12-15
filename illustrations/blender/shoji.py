"""障子 (shōji): sliding doors of translucent paper on a wooden lattice. Two panels about 90 cm wide
and 180 cm tall run in the two grooves of a wooden sill; the front one is slid partly across the
back one, leaving a gap at the right of the opening, which is framed by two posts and a lintel. Each has a plain frame, a solid wooden kick panel (腰板) at the foot, and above it a grid
of thin lattice bars (組子) with the paper pasted on the far side. References: SOURCES.md (shoji)."""
import sys
from bl import Scene, save

W, H = 90.0, 180.0        # one panel
T = 3.0                   # depth of the frame
STILE, TOP, BOT = 3.2, 3.6, 3.2
KICK = 24.0               # height of the kick panel above the bottom of the panel
COLS, ROWS = 4, 9         # the lattice: four columns, nine rows of paper panes
AZ, EL = -24, 9


def panel(s, name, x0, y0):
    """One shōji panel. x0 its left edge, y0 the middle of its depth (smaller y is nearer the viewer)."""
    yf, yb = y0 - T / 2, y0 + T / 2
    # frame: two stiles, top rail, the rail above the kick panel, bottom rail
    s.box(f"{name}_sl", (STILE, T, H), (x0 + STILE / 2, y0, H / 2))
    s.box(f"{name}_sr", (STILE, T, H), (x0 + W - STILE / 2, y0, H / 2))
    s.box(f"{name}_rt", (W - 2 * STILE, T, TOP), (x0 + W / 2, y0, H - TOP / 2))
    s.box(f"{name}_rk", (W - 2 * STILE, T, BOT), (x0 + W / 2, y0, KICK + BOT / 2))
    s.box(f"{name}_rb", (W - 2 * STILE, T, BOT), (x0 + W / 2, y0, BOT / 2))
    # kick panel: a board set a little back from the face of the frame
    s.box(f"{name}_kp", (W - 2 * STILE, 1.0, KICK - BOT), (x0 + W / 2, y0 + 0.4, BOT + (KICK - BOT) / 2),
          style={"shade": False, "shadow": False})
    # wood grain on the kick panel: a few long, gently wavy fine lines
    import math
    yk = y0 + 0.4 - 0.5 - 0.15
    grain = []
    for g, (zc, amp, ph) in enumerate([(BOT + 5.5, 0.5, 0.0), (BOT + 10.0, 0.7, 1.3), (BOT + 15.5, 0.45, 2.1)]):
        grain.append([(x0 + STILE + 2 + (W - 2 * STILE - 4) * k / 30, yk,
                       zc + amp * math.sin(ph + 6.0 * k / 30)) for k in range(31)])
    s.lines(f"{name}_gr", grain, weight="f")
    # paper: a thin unshaded sheet at the back of the frame
    xa, xb = x0 + STILE, x0 + W - STILE
    za, zb = KICK + BOT, H - TOP
    yp = yb - 0.4
    s.box(f"{name}_pp", (xb - xa, 0.3, zb - za), ((xa + xb) / 2, yp, (za + zb) / 2),
          style={"shade": False, "shadow": False})
    # lattice bars on the near side of the paper: single strokes (lesson 33), hidden where covered
    yl = yp - 0.6
    bars = []
    for i in range(1, COLS):
        x = xa + (xb - xa) * i / COLS
        bars.append([(x, yl, za + (zb - za) * k / 20) for k in range(21)])
    for j in range(1, ROWS):
        z = za + (zb - za) * j / ROWS
        bars.append([(xa + (xb - xa) * k / 10, yl, z) for k in range(11)])
    s.lines(f"{name}_ku", bars, weight="d")


def build():
    s = Scene()
    s.eps = 0.3
    # the opening: a sill (敷居) and lintel (鴨居) with two grooves each, between two square posts (柱).
    # The opening is two panels wide; the front panel is slid left, so a gap shows at the right.
    OW = 2 * W - 6.0
    s.box("sill", (OW, 9.0, 2.0), (OW / 2, 0.0, -1.0))
    s.box("lintel", (OW, 9.0, 5.0), (OW / 2, 0.0, H + 2.5))
    s.box("postl", (10.5, 10.5, H + 25.0), (-5.25, 0.0, (H + 25.0) / 2 - 2.0))
    s.box("postr", (10.5, 10.5, H + 25.0), (OW + 5.25, 0.0, (H + 25.0) / 2 - 2.0))
    # the room beyond, seen through the gap: a surface facing away from the viewer, so the renderer
    # hatches it dark as an inside; the paper hides it everywhere else. Shifted right to match the
    # parallax at this view, so it fills the gap and does not show beside the posts
    s.patch("beyond", [(10.0, 20.0, -6.0), (10.0, 20.0, H + 1.5), (OW + 8.5, 20.0, H + 1.5), (OW + 8.5, 20.0, -6.0)],
            style={"fill": None, "shade": True, "inside": "d", "outline": False})
    panel(s, "back", 0.0, 2.2)          # back groove, closed against the left post
    panel(s, "front", 38.0, -2.2)       # front groove, slid most of the way across the back panel
    return s


if __name__ == "__main__":
    d = build().render("shoji", "障子 (shōji, paper sliding doors)", az=AZ, el=EL, ground=None, shade_at=0.12)
    save(d, "shoji", png=sys.argv[1] if len(sys.argv) > 1 else None)
