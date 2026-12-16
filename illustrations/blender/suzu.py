"""鈴 (suzu): a small round metal bell with a pellet inside. A hollow ball about 3 cm across with a
raised band round its middle, a loop on top for a cord, and a slit across the lower half that ends
in a small round hole at each end, through which the sound comes out."""
import math, sys
from bl import Scene, Vector, save, ellipsoid, circle2d, rot

R = 1.5


def build():
    s = Scene()
    s.ball("bell", (0, 0, 0), R, seg=96)
    # raised band round the middle, a closed ring profile (lesson 19)
    band = [(R - 0.05, -0.09), (R + 0.07, -0.07), (R + 0.09, 0.0), (R + 0.07, 0.07), (R - 0.05, 0.09), (R - 0.05, -0.09)]
    s.lathe("band", band, seg=128)
    # a small boss and the loop on top
    s.lathe("boss", [(0, R - 0.1), (0.38, R - 0.1), (0.4, R + 0.05), (0.3, R + 0.2), (0, R + 0.22)], seg=48)
    loop = [(0.5 * math.cos(a), 0, R + 0.65 + 0.5 * math.sin(a)) for a in [math.radians(-70 + i * 10) for i in range(33)]]
    s.tube("loop", loop, 0.12, seg=20, caps=True, style={"shadow": False})

    # the slit: a dark band across the lower half, from one round hole to the other. Painted on the
    # ball through a sphere map turned so that its equator runs down through the bottom of the bell.
    sph = ellipsoid((0, 0, 0), (R, R, R), M=rot("X", 90))
    slit = [(u, -2.2) for u in range(-48, 49, 2)] + [(u, 2.2) for u in range(48, -49, -2)]
    s.surf_patch("slit", sph, slit, rings=3, lift_by=0.05)
    for side in (-1, 1):
        s.surf_patch("hole%d" % (side + 1), sph, circle2d(side * 50, 0, 12, k=28), rings=3, lift_by=0.06)
    return s


if __name__ == "__main__":
    d = build().render("suzu", "鈴 (suzu, small bell)", az=0, el=-32, ground=None, shade_at=0.12)
    save(d, "suzu", png=sys.argv[1] if len(sys.argv) > 1 else None)
