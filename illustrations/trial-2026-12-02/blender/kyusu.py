"""急須 (kyūsu), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def build():
    s = Scene()
    wall = catmull([(3.6, 0.0), (4.1, 0.5), (5.6, 2.6), (6.0, 4.6), (5.5, 6.6), (4.2, 8.0), (3.5, 8.4)], per=10)
    s.lathe("body", [(0, 0)] + wall + [(3.5, 8.6), (3.1, 8.6), (3.1, 8.2), (0, 8.2)], seg=96)
    lid = catmull([(3.0, 8.4), (2.7, 8.9), (1.6, 9.5), (0.6, 9.75)], per=8)
    knob = catmull([(0.55, 9.7), (0.5, 10.2), (0.85, 10.75), (0.8, 11.3), (0.4, 11.6)], per=8)
    s.lathe("lid", [(3.0, 8.3)] + lid + knob + [(0, 11.65)], seg=64)
    s.patch("vent", [(1.7 + 0.12 * math.cos(a), 0.9 + 0.12 * math.sin(a), 9.52) for a in [i * math.pi / 4 for i in range(8)]])
    # spout: an open tube rising from the shoulder (to the left)
    sp = catmull([(-4.4, 0, 4.9), (-6.3, 0, 5.9), (-7.7, 0, 7.4), (-8.7, 0, 9.0)], per=6)
    s.tube("spout", sp, [1.25 - 0.62 * i / (len(sp) - 1) for i in range(len(sp))], seg=28, caps=False)
    # handle: a hollow tube sticking out at right angles to the spout, tilted a little upward
    ca, sa = math.cos(math.radians(15)), math.sin(math.radians(15))      # a little more than a right angle from the spout
    hd = [(d * sa, -d * ca, z) for d, z in ((4.6, 5.2), (7.0, 5.9), (9.4, 6.6), (11.3, 7.15))]
    s.tube("handle", hd, [1.0, 1.05, 1.2, 1.38], seg=32, caps=False)
    return s


if __name__ == "__main__":
    d = build().render("kyusu-b", "急須 (kyūsu, teapot)", az=-22, el=24, ground=0.0)
    save(d, "kyusu", png=sys.argv[1] if len(sys.argv) > 1 else None)
