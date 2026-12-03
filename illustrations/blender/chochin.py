"""提灯 (chōchin): a paper lantern. Paper over a spiral of thin bamboo ribs, a black wooden ring
at top and bottom, and a wire handle to hang it by."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

H, R, RN = 40.0, 14.0, 7.6            # height of the paper body, greatest radius, radius at the rings


def r_at(z):
    """Radius of the paper body at height z (0 to H): a long barrel."""
    t = z / H
    return RN + (R - RN) * (math.sin(math.pi * t) ** 0.62)


def build():
    s = Scene()
    prof = [(r_at(H * i / 60), H * i / 60) for i in range(61)]
    s.lathe("paper", [(0, 0)] + prof + [(0, H)], seg=128, style={"shade": False})
    # ribs: close horizontal rings
    ribs = []
    n = 30
    for i in range(1, n):
        z = H * i / n
        r = r_at(z) + 0.03
        ribs.append([(r * math.cos(2 * math.pi * k / 128), r * math.sin(2 * math.pi * k / 128), z) for k in range(129)])
    s.lines("ribs", ribs, "f")
    # black rings top and bottom
    for name, z0, z1 in (("ring_top", H - 0.4, H + 3.0), ("ring_bottom", -3.0, 0.4)):
        s.lathe(name, [(RN - 1.3, z0), (RN + 0.5, z0), (RN + 0.5, z1), (RN - 1.3, z1), (RN - 1.3, z0)], seg=96,
                style={"fill": "k", "shade": False, "inside": "k"})
    s.lathe("top_inside", [(0, H + 1.2), (RN - 1.3, H + 1.2)], seg=48, style={"fill": "hd", "shade": False, "shadow": False})
    # wire handle: an arch from one side of the top ring to the other, with a hook at its top
    arch = [((RN + 0.1) * math.cos(a), 0.0, H + 2.2 + 11.5 * math.sin(a)) for a in [math.pi * i / 40 for i in range(41)]]
    s.tube("handle", arch, 0.28, seg=10, style={"shadow": False})
    for sg in (-1, 1):
        s.ball(f"pin{sg}", (sg * (RN + 0.5), 0, H + 2.0), 0.55, seg=16, style={"fill": "k", "shade": False})
    hook = catmull([(0, 0, H + 13.6), (0, 0, H + 15.4), (1.2, 0, H + 16.9), (2.5, 0, H + 15.9), (2.3, 0, H + 14.9)], per=8)
    s.tube("hook", hook, 0.28, seg=10, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("chochin", "提灯 (chōchin, paper lantern)", az=22, el=14, ground=None, shade_at=0.1, margin=12)
    save(d, "chochin", png=sys.argv[1] if len(sys.argv) > 1 else None)
