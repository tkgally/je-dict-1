"""鈴 (suzu): a small round metal bell with a pellet inside. A hollow ball about 3 cm across with a
raised band round its middle, a loop on top for a cord, and a slit across the lower half that ends
in a small round hole at each end, through which the sound comes out."""
import math, sys
from bl import Scene, Vector, save, ellipsoid, circle2d, rot

R = 1.5


def build():
    s = Scene()
    bell = s.ball("bell", (0, 0, 0), R, seg=96)
    # hollow it, then cut the slit and its two round end holes through the shell (lesson 37)
    s.boolean(bell, s.ball("core", (0, 0, 0), R - 0.2, seg=96))
    s.boolean(bell, s.box("slab", (2.3, 0.32, R), center=(0, 0, -R)))
    for side in (-1, 1):
        hole = s.lathe("hole%d" % (side + 1), [(0, 0.6), (0.34, 0.6), (0.34, 2.2), (0, 2.2)], seg=48,
                       M=rot("Y", side * 130))
        s.boolean(bell, hole)
    # the dark hollow, seen through the slit
    s.ball("hollow", (0, 0, 0), R - 0.24, seg=96, style={"fill": "k", "shade": False, "shadow": False})
    # raised band round the middle, a closed ring profile (lesson 19)
    band = [(R - 0.05, -0.09), (R + 0.07, -0.07), (R + 0.09, 0.0), (R + 0.07, 0.07), (R - 0.05, 0.09), (R - 0.05, -0.09)]
    s.lathe("band", band, seg=128)
    # a small boss and the loop on top
    s.lathe("boss", [(0, R - 0.1), (0.38, R - 0.1), (0.4, R + 0.05), (0.3, R + 0.2), (0, R + 0.22)], seg=48)
    loop = [(0.5 * math.cos(a), 0, R + 0.65 + 0.5 * math.sin(a)) for a in [math.radians(-70 + i * 10) for i in range(33)]]
    s.tube("loop", loop, 0.12, seg=20, caps=True, style={"shadow": False})

    return s


if __name__ == "__main__":
    d = build().render("suzu", "鈴 (suzu, small bell)", az=0, el=-32, ground=None, shade_at=0.12)
    save(d, "suzu", png=sys.argv[1] if len(sys.argv) > 1 else None)
