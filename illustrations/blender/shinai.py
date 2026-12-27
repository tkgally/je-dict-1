"""竹刀 (shinai): the bamboo practice sword of kendō, about 118 cm long: a white leather grip, a
round guard, a shaft of four bamboo slats held by a leather tie, a cord along the back, and a
leather cap on the tip. Drawn thicker than life so it reads at page size."""
import math, sys
from bl import Scene, save, rot

TILT = 42.0                                   # degrees above the horizontal, tip to the upper left


def build():
    s = Scene()
    # built upright along z (grip at the bottom), then leaned over
    M = rot("Y", -(90 - TILT))
    s.lathe("grip", [(0, 0), (3.4, 0), (3.7, 1.2), (3.6, 32.0), (0, 32.0)], seg=48, M=M)
    s.lathe("guard", [(0, 31.6), (9.0, 31.6), (9.5, 32.6), (9.0, 33.6), (0, 33.6)], seg=64, M=M)
    # an almost even shaft, a little fuller again below the cap
    s.lathe("shaft", [(0, 33.6), (3.7, 33.6), (3.5, 60.0), (2.9, 98.0), (3.0, 108.0), (0, 108.0)], seg=48, M=M)
    s.lathe("tie", [(0, 85.0), (4.0, 85.0), (4.0, 92.0), (0, 92.0)], seg=48, M=M)
    s.lathe("cap", [(0, 104.0), (3.9, 104.0), (3.9, 117.0), (3.0, 120.0), (0, 120.0)], seg=48, M=M)
    s.lathe("collar", [(0, 33.6), (4.3, 33.6), (4.3, 39.0), (0, 39.0)], seg=48, M=M)
    # the cord: taut and clear of the back of the shaft, from the collar to the cap
    s.tube("cord", [(-4.7, 0, 38.0), (-4.3, 0, 85.0), (-3.6, 0, 106.0)], 0.5, seg=8, M=M,
           style={"shadow": False})
    s.tube("foot", [(-4.7, 0, 38.0), (-3.6, 0, 37.0)], 0.5, seg=8, M=M, style={"shadow": False})
    # one clean join between two slats down the front
    for run in ((40.5, 84.0), (93.5, 102.5)):
        s.lines(f"slat{int(run[0])}", [[(0.3, -(3.7 - 0.8 * (z - 34) / 70) - 0.12, z) for z in run]], "d", M=M)
    return s


if __name__ == "__main__":
    d = build().render("shinai", "竹刀 (shinai, bamboo sword)", az=0, el=16, ground=None, crease=30, shade_at=0.05)
    save(d, "shinai", png=sys.argv[1] if len(sys.argv) > 1 else None)
