"""提灯 (chōchin): a paper lantern. Paper over a spiral of thin bamboo ribs, a black ring at top
and bottom, and a wire handle to hang it by."""
from kit import Drawing, ellipse, smooth, poly, half_ellipse


def draw():
    d = Drawing("chochin", "提灯 (chōchin, paper lantern)")
    cx, tilt = 120, 0.2
    # handle: wire loop from the top ring up to a hook
    d.note("handle")
    d.path(f"M{cx - 25},62 C{cx - 30},36 {cx - 12},24 {cx},24 C{cx + 12},24 {cx + 30},36 {cx + 25},62", "l")
    d.path(f"M{cx},24 V15 q0,-5 5,-5", "l")
    # paper body
    d.note("paper body with ribs")
    prof = [(64, 27), (74, 39), (92, 53), (112, 60), (132, 61), (152, 56), (172, 45), (186, 33), (192, 27)]
    body = d.revolve(cx, prof, tilt)
    y = 70.0
    while y < 190:
        body.band(y, "f")
        y += 5.4
    body.shade(frac=0.6, kind="l", y_from=70, y_to=188)
    # black rings at top and bottom
    d.note("rings")
    for y0, y1 in ((56, 65), (191, 201)):
        r = 27.5
        ring = (f"M{cx - r},{y0} V{y1} A{r},{r * tilt} 0 0 0 {cx + r},{y1} V{y0} A{r},{r * tilt} 0 0 1 {cx - r},{y0} Z")
        d.path(ring, "k")
        d.path(ellipse(cx, y0, r, r * tilt), "o" if y0 < 100 else "k")
        d.path(half_ellipse(cx, y0 + 2.6, r - 0.6, (r - 0.6) * tilt), "wl")
    d.hatch(ellipse(cx, 56, 23, 23 * tilt), "d")
    # tassel
    d.note("tassel")
    d.path(f"M{cx},206 V214", "d")
    d.path(f"M{cx - 4},214 h8 l2,16 h-12 Z", "i")
    d.path(f"M{cx - 2.5},217 l-1.2,13 M{cx},217 v13 M{cx + 2.5},217 l1.2,13", "f")
    return d
