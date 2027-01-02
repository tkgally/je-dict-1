"""鋸 (nokogiri): a Japanese ryoba saw: a thin blade that widens toward the tip, with teeth along both
edges, on a long straight handle wound with rattan. It cuts on the pull.
References: SOURCES.md (鋸)."""
import math, sys
from bl import Scene, save, rot as R


def build():
    s = Scene()
    M = R("Z", 38)
    x0, x1 = -25.0, -4.0                       # tip and heel of the blade

    def half(x):                               # half width of the blade
        return 4.6 - 1.9 * (x - x0) / (x1 - x0)

    def teeth(sign, pitch, depth):
        n = int((x1 - x0) / pitch)
        pts = []
        for i in range(n):
            a = x0 + (x1 - x0) * i / n
            b = x0 + (x1 - x0) * (i + 1) / n
            pts += [(a, sign * (half(a) - depth)), (a + (b - a) * 0.2, sign * (half(a) + 0.15))]
        pts.append((x1, sign * (half(x1) - depth)))
        return pts

    lower = teeth(-1, 1.4, 0.95)
    upper = teeth(1, 0.8, 0.45)
    plan = lower + [(-2.6, -1.3), (1.5, -0.8), (1.5, 0.8), (-2.6, 1.3)] + upper[::-1]
    s.prism("blade", plan, -0.12, 0.12, style={"fill": "hl"}, M=M)
    s.ball("rivet", (-2.4, 0, 0.25), 0.55, scale=(1, 1, 0.5), M=M)
    s.tube("grip", [(1.2, 0, 0), (12, 0, 0), (24, 0, 0)], [1.35, 1.35, 1.5], M=M)
    s.tube("butt", [(24, 0, 0), (25.8, 0, 0)], 1.15, M=M)
    windings = []
    x = 2.4
    while x < 23.4:
        r = 1.35 + max(0, x - 12) / 12 * 0.15 + 0.04
        windings.append([(x, r * math.cos(math.pi * k / 24), r * math.sin(math.pi * k / 24)) for k in range(0, 25)])
        x += 0.95
    s.lines("rattan", windings, "f", M=M)
    return s


if __name__ == "__main__":
    d = build().render("nokogiri", "鋸 (nokogiri, saw)", az=0, el=62, ground=None, margin=12, shade_at=0.05)
    save(d, "nokogiri", png=sys.argv[1] if len(sys.argv) > 1 else None)
