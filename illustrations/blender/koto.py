"""琴 (koto): a long zither of paulownia wood with an arched top, thirteen strings, one movable
bridge (柱) under each string, set in a slanting row, a fixed saddle at each end and short feet.
About 180 cm long and 25 cm wide (drawn a little wider, so the strings stay apart)."""
import math, sys
from bl import Scene, Vector, catmull, save
from mathutils import Matrix

L, HW = 170.0, 16.0                  # length, half width
Z0, ZE, ARCH = 6.0, 11.0, 5.0        # underside, top at the edges, rise of the arch
X_HEAD, X_TAIL = 150.0, 12.0         # the two fixed saddles
ALONG = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))   # (across, up, along) -> x, y, z


def top(y):
    return ZE + ARCH * (1 - (y / HW) ** 2)


def section(grow=0.0, base=Z0, k=24):
    pts = [(-HW - grow, base), (HW + grow, base)]
    for i in range(k + 1):
        y = HW - 2 * HW * i / k
        pts.append((y * (1 + grow / HW), top(y) + grow))
    return pts


def build():
    s = Scene()
    s.eps = 0.25
    s.prism("body", section(), 0, L, M=ALONG)
    # saddles: raised arched ridges near the two ends, the strings pass over them
    for name, x in (("head", X_HEAD), ("tail", X_TAIL)):
        s.prism(name, section(0.4, base=ZE - 1.0), x - 1.3, x + 1.3, M=ALONG)
        s.prism(name + "_ridge", [(y, z + 2.2) for y, z in section(0, base=ZE - 2.5)][2:] +
                [(y, top(y)) for y in (-HW + HW * 2 * i / 24 for i in range(25))],
                x - 0.8, x + 0.8, M=ALONG, style={"shade": False, "shadow": False})
    # feet: a pair under the head end, one broad block under the tail
    for sg in (-1, 1):
        s.box(f"foot{sg}", (7.0, 6.0, Z0 + 3.4), (L - 7, sg * (HW - 3), Z0 / 2 - 1.5), style={"shadow": False})
    s.box("footing", (9.0, 2 * HW - 4, Z0 + 3.4), (11, 0, Z0 / 2 - 1.5), style={"shadow": False})
    strings = []
    for i in range(13):
        y = -HW + 2.4 + i * (2 * HW - 4.8) / 12
        bx = 34.0 + i * 8.4                         # the slanting row of bridges
        z = top(y)
        h = 9.0
        # a bridge: an inverted Y, legs astride, standing across the string
        shape = [(y - 3.4, z - 0.2), (y - 1.7, z - 0.2), (y, z + 4.8), (y + 1.7, z - 0.2), (y + 3.4, z - 0.2),
                 (y + 0.7, z + h), (y - 0.7, z + h)]
        s.prism(f"bridge{i}", shape, bx - 0.6, bx + 0.6, M=ALONG, style={"shadow": False, "contour": "d"})
        strings.append([(X_TAIL - 6, y, z + 0.3), (X_TAIL, y, z + 2.4), (bx, y, z + h + 0.15),
                        (X_HEAD, y, z + 2.4), (X_HEAD + 7, y, z + 0.3)])
    s.lines("strings", strings, "f")
    return s


if __name__ == "__main__":
    d = build().render("koto", "琴 (koto)", az=-38, el=36, ground=None, shade_at=0.05,
                       canvas="wide", margin=8)
    save(d, "koto", png=sys.argv[1] if len(sys.argv) > 1 else None)
