"""提灯 (chōchin), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def ring(r, z, k=120):
    return [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z) for i in range(k + 1)]


def build():
    s = Scene()
    wall = catmull([(2.6, 0.0), (4.0, 1.2), (5.6, 3.6), (6.3, 6.5), (6.3, 8.5), (5.6, 11.4), (4.0, 13.8), (2.6, 15.0)], per=10)
    s.lathe("paper", wall, seg=96, style={"inside": None})
    def r_at(z):
        for (ra, za), (rb, zb) in zip(wall, wall[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    s.lines("ribs", [ring(r_at(z) * 1.004, z) for z in [0.7 + 0.62 * i for i in range(23)]], "f")
    blk = {"fill": "k", "shade": False, "inside": "d"}
    s.lathe("ring_top", [(2.75, 14.8), (2.75, 15.9), (2.55, 15.9), (2.55, 14.8)], seg=72, style=blk)
    s.lathe("ring_bot", [(2.75, -0.9), (2.75, 0.2), (2.55, 0.2), (2.55, -0.9)], seg=72, style=blk)
    # wire handle and hook
    s.lines("handle", [catmull([(-2.65, 0, 15.6), (-2.9, 0, 18.2), (-1.6, 0, 19.8), (0, 0, 20.2), (1.6, 0, 19.8), (2.9, 0, 18.2), (2.65, 0, 15.6)], per=10),
                       catmull([(0, 0, 20.2), (0, 0, 21.3), (0.25, 0, 21.9), (0.8, 0, 22.0)], per=6)], "l")
    # tassel
    s.lines("cord", [[(0, 0, -0.9), (0, 0, -1.9)]], "d")
    s.lathe("tassel", [(0, -1.8), (0.42, -1.9), (0.7, -3.9), (0, -3.9)], seg=24)
    return s


if __name__ == "__main__":
    d = build().render("chochin-b", "提灯 (chōchin, paper lantern)", az=-20, el=10, margin=14)
    save(d, "chochin", png=sys.argv[1] if len(sys.argv) > 1 else None)
