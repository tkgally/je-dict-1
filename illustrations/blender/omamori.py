"""お守り (omamori): a flat brocade amulet pouch about 5 cm wide and 8.5 cm tall with its top
corners cut off, tied near the top with a white cord in a double-loop knot, with a hanging loop of
the same cord above it and 御守 written down the front."""
import math, sys
from bl import Scene, save, glyphs, catmull, rot

W, H, CUT, T = 2.8, 9.0, 1.3, 0.9          # half width, height, cut corner, thickness
OUT = [(-W, 0), (W, 0), (W, H - CUT), (W - CUT, H), (-W + CUT, H), (-W, H - CUT)]
Y = -T / 2 - 0.22                          # where the cord runs, just in front of the face


def build():
    s = Scene()
    s.eps = 0.04
    s.prism("pouch", OUT, -T / 2, T / 2, M=rot("X", 90))
    y = -T / 2 - 0.04

    def surf(x, z):
        return ((x, y, z), (0, -1, 0))
    for ch, zc in (("御", 4.6), ("守", 1.9)):
        s.surf_shapes(f"t{ord(ch)}", surf, [[(x, zc + v) for x, v in pl] for pl in glyphs(ch, 2.6)],
                      None, edge=None, lift_by=0.04, step=0.08)
    cord = {"shadow": False}
    z0 = 7.2                               # the knot
    for i, sx in enumerate((-1, 1)):
        # one loop of the knot on each side, and a short end hanging from the middle
        s.tube(f"loop{i}", catmull([(0, Y, z0), (sx * 0.8, Y, z0 + 0.75), (sx * 1.9, Y, z0 + 0.45),
                                    (sx * 1.9, Y, z0 - 0.45), (sx * 0.8, Y, z0 - 0.7), (0, Y, z0)]), 0.19, style=cord)
    s.ball("knot", center=(0, Y - 0.1, z0), r=0.5, scale=(1, 0.7, 1), style=cord)
    # the hanging loop: two strands up from the knot, round the top, closed by a small knot
    s.tube("hang", catmull([(-0.2, Y, z0 + 0.4), (-0.35, -0.5, H + 0.8), (-1.6, -0.3, H + 3.0),
                            (-1.3, -0.3, H + 4.7), (0, -0.3, H + 5.3), (1.3, -0.3, H + 4.7),
                            (1.6, -0.3, H + 3.0), (0.35, -0.5, H + 0.8), (0.2, Y, z0 + 0.4)], per=12),
           0.15, style=cord)
    return s


if __name__ == "__main__":
    d = build().render("omamori", "お守り (omamori, amulet)", az=-18, el=10, ground=None, shade_at=0.2,
                       light=(0.55, 0.45, -0.6))
    save(d, "omamori", png=sys.argv[1] if len(sys.argv) > 1 else None)
