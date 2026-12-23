"""柄杓 (hishaku): the long-handled dipper of a shrine's water basin. A small round wooden cup
about 9 cm across, open at the top, with a long thin handle that passes through its side."""
import math, sys
from bl import Scene, save


def build():
    s = Scene()
    R, H, W = 4.4, 5.6, 0.45
    s.lathe("cup", [(0, 0.0), (R, 0.0), (R, H), (R - W, H), (R - W, 0.7), (0, 0.7)], seg=128)
    # two bands round the cup
    for z in (0.75, 4.25):
        s.lines(f"band{int(z*100)}", [[((R + 0.03) * math.cos(a), (R + 0.03) * math.sin(a), z)
                                       for a in [i * math.pi / 64 for i in range(129)]]])
    # the handle: in through the near wall, across the inside, pegged in the far wall
    s.tube("handle", [(-R + 0.2, 0, 2.6), (0, 0, 2.9), (R, 0, 3.2), (16.0, 0, 4.4), (27.0, 0, 5.4)],
           0.66, seg=24, style={"shadow": False})
    # the cut end of the bamboo handle, and the node near it
    def ring(x, z, r):
        dz = math.atan2(z - 4.4, 11.0)
        return [(x - r * math.sin(a) * 0.09, r * math.cos(a), z + r * math.sin(a)) for a in
                [i * math.pi / 16 for i in range(33)]]
    s.lines("collar", [[(R + 0.08, 0.95 * math.cos(a), 3.2 + 0.95 * math.sin(a)) for a in
                       [i * math.pi / 16 for i in range(33)]]])
    s.lines("end", [ring(27.05, 5.4, 0.66)])
    s.lines("node", [ring(21.5, 4.9, 0.7), ring(21.9, 4.94, 0.7)])
    return s


if __name__ == "__main__":
    d = build().render("hishaku", "柄杓 (hishaku, dipper)", az=35, el=30, ground=0.0, shade_at=0.12, shadow_len=0.12)
    save(d, "hishaku", png=sys.argv[1] if len(sys.argv) > 1 else None)
