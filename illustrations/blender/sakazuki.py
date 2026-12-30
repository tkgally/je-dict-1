"""盃 (sakazuki): a wide, shallow sake cup about 9 cm across and 4 cm high on a small round foot,
partly filled, with a tokkuri (sake flask) behind it. References: SOURCES.md (sakazuki)."""
import math, sys
from bl import Scene, save, move


def build():
    s = Scene()
    # outer wall from the foot ring up to the lip, then down the inside to the centre
    s.lathe("cup", [(0, 0.25), (1.5, 0.25), (1.6, 0.0), (2.0, 0.0), (1.8, 1.15),
                    (3.1, 1.85), (4.0, 2.6), (4.6, 3.55), (4.35, 3.6), (3.8, 2.85), (2.9, 2.15),
                    (1.6, 1.75), (0, 1.62)], seg=144)

    # the surface of the sake: a level ring inside the cup
    s.lines("surface", [[(3.55 * math.cos(math.radians(a)), 3.55 * math.sin(math.radians(a)), 2.72)
                         for a in range(0, 361, 4)]], weight="d")
    # the lower front edge of the bowl, which the edge finder leaves broken
    s.lines("belly", [[(3.14 * math.cos(math.radians(a)), 3.14 * math.sin(math.radians(a)), 1.84)
                       for a in range(236, 305, 4)]], weight="d")
    # a sake flask standing behind and to the right, to show the size and use of the cup
    s.lathe("flask", [(0, 0), (2.4, 0), (3.0, 1.2), (3.25, 3.6), (2.9, 6.0), (1.7, 8.0), (1.15, 9.3),
                      (1.2, 10.4), (1.75, 11.3), (1.45, 11.4), (0.9, 10.6), (0, 10.6)], seg=144,
            M=move(8.4, 3.6, 0))
    return s


if __name__ == "__main__":
    d = build().render("sakazuki", "盃 (sakazuki, sake cup)", az=0, el=24, ground=0.0, canvas="square",
                       shade_at=0.05, shadow_len=0.06, margin=12)
    save(d, "sakazuki", png=sys.argv[1] if len(sys.argv) > 1 else None)
