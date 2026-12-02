"""新幹線 (shinkansen): side view of the lead car of an N700S-type train, long nose to the left."""
from kit import Drawing, poly, smooth, join, ellipse

# Model units are metres: x back from the tip of the nose, h above the rail.
PX, X0, RAIL = 13.4, 10, 134


def P(x, h):
    return (X0 + x * PX, RAIL - h * PX)


def PP(pts):
    return [P(*p) for p in pts]


def rect(x0, h0, x1, h1, r=0.0):
    (ax, ay), (bx, by) = P(x0, h1), P(x1, h0)
    r *= PX
    return (f"M{ax + r:.1f},{ay:.1f} H{bx - r:.1f} Q{bx:.1f},{ay:.1f} {bx:.1f},{ay + r:.1f} V{by - r:.1f} "
            f"Q{bx:.1f},{by:.1f} {bx - r:.1f},{by:.1f} H{ax + r:.1f} Q{ax:.1f},{by:.1f} {ax:.1f},{by - r:.1f} "
            f"V{ay + r:.1f} Q{ax:.1f},{ay:.1f} {ax + r:.1f},{ay:.1f} Z")


def draw():
    d = Drawing("shinkansen", "新幹線 (shinkansen, bullet train)", canvas="wide")
    frame = d.clip("M0,0 H320 V160 H0 Z")
    END = 23.6                                         # the frame cuts the train here
    with d.g(clip=frame):
        # ---- overhead line: mast and wires behind the train
        d.note("overhead line")
        mx = 17.2
        d.path(rect(mx, 0.9, mx + 0.42, 7.5), "i")
        d.path(poly(PP([(mx + 0.42, 6.75), (mx - 3.0, 6.75)])) + " " + poly(PP([(mx + 0.2, 7.3), (mx - 2.8, 6.75)])), "d")
        hang = mx - 2.8
        def sag(x):                                   # the carrying wire is highest at the mast, lowest in mid-span
            return 5.5 + 1.25 * ((25 - abs(x - hang)) / 25) ** 2
        d.path(poly(PP([(x / 2, sag(x / 2)) for x in range(-4, 53)])), "f")
        d.path(poly(PP([(-2, 5.0), (26, 5.0)])), "f")
        d.path(" ".join(poly(PP([(x, 5.0), (x, sag(x))])) for x in (0.4, 3.4, 6.4, 9.4, 12.4, 17.4, 20.4, 23.4)), "f")
        # ---- track
        d.note("track")
        d.hatch(f"M0,{RAIL + 3.2} H320 V{RAIL + 11} H0 Z", "l")
        d.path(f"M0,{RAIL + 3.2} H320", "f")
        d.path(f"M0,{RAIL + 0.6} H320", "l")
        # ---- wheels showing below the skirts
        for x in (7.35, 9.85, 19.6, 22.1):
            cx, cy = P(x, 0.43)
            d.circle(cx, cy, 0.43 * PX, "i")
            d.circle(cx, cy, 0.12 * PX, "k")
        # ---- body
        d.note("body")
        roof = [(0.0, 0.98), (0.5, 1.3), (1.6, 1.6), (3.2, 1.92), (5.0, 2.32), (6.6, 2.75), (8.2, 3.2), (9.6, 3.5),
                (10.9, 3.62), (12.5, 3.65)]
        under = [(12.5, 0.28), (3.0, 0.28), (1.4, 0.36), (0.45, 0.58), (0.0, 0.98)]
        body = join(("s", PP(roof)), ("p", PP([(12.5, 3.65), (END + 2, 3.65), (END + 2, 0.28), (12.5, 0.28)])), ("s", PP(under)))
        d.path(body, "o")
        bc = d.clip(body)
        with d.g(clip=bc):
            # shading under the nose and along the skirt
            d.hatch(join(("s", PP([(0.0, 0.98), (1.2, 0.86), (3.2, 0.74), (6, 0.7)])), ("p", PP([(6, 0.7), (END + 2, 0.7), (END + 2, 0.2), (0, 0.2), (0, 0.98)]))), "l")
            # livery: a broad band and a thin line below the windows, running out to a point on the nose
            d.path(join(("s", PP([(4.2, 1.5), (6.2, 1.66), (8.5, 1.78), (10.5, 1.8)])), ("p", PP([(10.5, 1.8), (END + 2, 1.8), (END + 2, 1.52), (10.5, 1.52)])),
                        ("s", PP([(10.5, 1.52), (8.5, 1.5), (6.2, 1.46), (4.2, 1.5)]))), "k")
            d.path(smooth(PP([(5.6, 1.3), (8, 1.36), (10.5, 1.38)])) + f" H{P(END + 2, 0)[0]:.1f}", "d")
            # roof line and panel lines
            d.path(smooth(PP([(8.6, 3.12), (9.8, 3.32), (11, 3.4), (12.5, 3.42)])) + f" H{P(END + 2, 0)[0]:.1f}", "f")
            d.path(smooth(PP([(0.3, 1.12), (2.2, 1.42), (4.4, 1.86), (6.0, 2.28)])), "f")
            d.path(poly(PP([(END - 0.55, 3.65), (END - 0.55, 0.28)])) + " " + poly(PP([(END - 0.25, 3.65), (END - 0.25, 0.28)])), "d")
        # ---- cab window, headlight
        d.note("cab window and headlight")
        d.path(smooth(PP([(6.15, 2.36), (7.2, 2.72), (8.35, 3.06), (8.75, 3.0), (8.7, 2.62), (7.6, 2.42)]), closed=True, k=0.7), "k")
        d.path(smooth(PP([(6.9, 2.52), (7.7, 2.76), (8.3, 2.92)])), "wl")
        d.path(smooth(PP([(2.5, 1.56), (3.3, 1.76), (4.1, 1.86), (3.6, 1.62)]), closed=True, k=0.7), "k")
        # ---- doors and windows
        d.note("doors and windows")
        for x in (9.75, 12.0):
            d.path(rect(x, 0.98, x + 0.8, 3.0, 0.08), "d")
            d.path(rect(x + 0.2, 2.05, x + 0.6, 2.7, 0.08), "k")
        x = 13.5
        while x < END - 1.2:
            d.path(rect(x, 2.05, x + 0.56, 2.68, 0.12), "k")
            x += 1.04
        # bogie covers
        for x0, x1 in ((6.4, 10.8), (18.7, 23.0)):
            d.path(rect(x0, 0.28, x1, 0.92, 0.1), "d", clip=bc)
    return d
