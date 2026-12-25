"""刀 (katana): the drawn sword above its scabbard. A curved single-edged blade with a slanted point,
a round guard, a handle wound so that a row of diamonds shows, and a plain dark scabbard with its
cord."""
import math, sys
from bl import Scene, Vector, catmull, save, move, rot

K = 0.0030           # curvature: y falls by K x^2 from the middle


def cy(x):
    return -K * x * x


def band(xs, half_lo, half_hi):
    """Plan outline of a curved strip between x values, half widths below and above the centre line."""
    lo = [(x, cy(x) - half_lo(x)) for x in xs]
    hi = [(x, cy(x) + half_hi(x)) for x in xs]
    return lo + hi[::-1]


def span(a, b, n=60):
    return [a + (b - a) * i / n for i in range(n + 1)]


def build():
    s = Scene()
    W = 2.3
    # blade: parallel sides, then the slanted point
    blade = [(x, cy(x) - W) for x in span(-22, 45)]
    blade += [(47, cy(47) - W * 0.8), (50, cy(50) - W * 0.25), (53.5, cy(53.5) + W * 0.95)]
    blade += [(x, cy(x) + W * (0.95 if x > 45 else 1.0)) for x in span(49, -22)]
    s.prism("blade", blade, 0.0, 0.8)
    # ridge line and the line where the point begins
    s.lines("ridge", [[(x, cy(x) + 0.55, 0.85) for x in span(-20, 46)]], "f")
    s.lines("yokote", [[(45.5, cy(45.5) - W + 0.2, 0.85), (46.5, cy(46.5) + 0.55, 0.85), (52.5, cy(52.5) + W * 0.85, 0.85)]], "f")
    # collar at the root of the blade
    s.prism("habaki", band(span(-22, -19.5, 4), lambda x: W + 0.25, lambda x: W + 0.25), -0.2, 1.1)
    # guard: an oval plate across the sword
    s.prism("tsuba", [(6.2 * math.cos(2 * math.pi * i / 48), 5.4 * math.sin(2 * math.pi * i / 48)) for i in range(48)],
            -0.7, 0.7, M=move(-23.2, cy(-23.2), 0.4) @ rot("Y", 90))
    # handle with diamonds left open by the winding
    h = 2.3
    s.prism("tsuka", band(span(-49, -24, 30), lambda x: h, lambda x: h), -0.8, 1.6)
    wraps = []
    step = 4.0
    x = -47.6
    while x < -25.5:
        x1 = x + step
        wraps.append([(x, cy(x) - h + 0.1, 1.66), (x1, cy(x1) + h - 0.1, 1.66)])
        wraps.append([(x, cy(x) + h - 0.1, 1.66), (x1, cy(x1) - h + 0.1, 1.66)])
        x = x1
    s.lines("wrap", wraps, "o")
    s.prism("kashira", band(span(-52, -49, 4), lambda x: h + 0.2, lambda x: h + 0.2), -0.9, 1.7)

    # scabbard, lying below and following the same curve
    off = -13.5
    sx = span(-19, 57, 70)
    say = [(x, cy(x) + off - 2.4) for x in sx]
    say += [(58.4, cy(58.4) + off - 1.5), (58.4, cy(58.4) + off + 1.5)]
    say += [(x, cy(x) + off + 2.4) for x in reversed(sx)]
    s.prism("saya", say, -0.6, 1.4, style={"fill": "k", "shade": False})
    s.lines("gloss", [[(x, cy(x) + off + 1.3, 1.5) for x in span(-2, 48)]], "d")
    mouth = [(x, cy(x) + off - 3.0) for x in span(-21, -18.5, 4)] + [(x, cy(x) + off + 3.0) for x in span(-18.5, -21, 4)]
    s.prism("koiguchi", mouth, -0.8, 1.6)
    # the cord: wound round the scabbard and hanging in a loop
    for i, x in enumerate((-10.5, -8.7, -6.9)):
        s.tube(f"turn{i}", [(x, cy(x) + off - 3.1, 0.4), (x, cy(x) + off - 2.3, 1.9), (x, cy(x) + off + 2.3, 1.9),
                            (x, cy(x) + off + 3.1, 0.4)], 0.75, seg=14, style={"shadow": False})
    # a tied bow: two loops and two tails hanging from the turns of cord
    for tag, pts in (("loopa", [(-9, -3.0), (-14, -6.0), (-15.5, -9.5), (-12, -9.0), (-9.3, -4.0)]),
                     ("loopb", [(-8.5, -3.0), (-3.5, -5.5), (-1.0, -9.0), (-5.0, -9.0), (-8.2, -4.0)]),
                     ("taila", [(-9, -3.0), (-10.5, -8.0), (-12, -13.0)]),
                     ("tailb", [(-8.5, -3.0), (-6.5, -8.0), (-5.5, -13.5)])):
        path = catmull([(x, cy(x) + off + dy, 0.5) for x, dy in pts], per=8)
        s.tube("sageo" + tag, path, 0.55, seg=12, style={"shadow": False})
    s.ball("knot", (-8.7, cy(-8.7) + off - 3.4, 1.0), 1.3, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("katana", "刀 (katana, sword)", az=-34, el=56, canvas="wide", margin=10, ground=None)
    save(d, "katana", png=sys.argv[1] if len(sys.argv) > 1 else None)
