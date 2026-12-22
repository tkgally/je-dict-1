"""絵馬 (ema): a small wooden votive tablet with a gabled top like a roof, about 15 cm wide, hung by a
red cord, with a wish written on it (here 合格, passing an examination) in the middle of the board."""
import math, sys
from bl import Scene, save, glyphs, catmull

W, H, PEAK, T = 7.5, 8.0, 11.5, 0.9      # half width, height of the sides, height of the ridge, thickness
OUT = [(-W, 0), (W, 0), (W, H), (0, PEAK), (-W, H)]


def build():
    s = Scene()
    s.eps = 0.05
    M = None
    # the board, standing upright in the x-z plane
    from bl import rot
    s.prism("board", OUT, -T / 2, T / 2, M=rot("X", 90))
    y = -T / 2 - 0.05
    # the roof strips along the two top edges
    for i, sx in enumerate((-1, 1)):
        strip = [(sx * (W + 0.7), H - 0.25), (0, PEAK + 0.2), (0, PEAK + 1.4), (sx * (W + 0.7), H + 0.95)]
        if sx > 0:
            strip = strip[::-1]
        s.prism(f"roof{i}", strip, -T / 2 - 0.5, T / 2 + 0.5, M=rot("X", 90))
    def surf(x, z):
        return ((x, y, z), (0, -1, 0))
    for ch, zc in (("合", 6.4), ("格", 2.4)):
        s.surf_shapes(f"t{ord(ch)}", surf, [[(x, zc + v) for x, v in pl] for pl in glyphs(ch, 3.9)],
                      None, edge=None, lift_by=0.05, step=0.1)
    # a torii painted on the left half
    # the hole and the cord looped up from it
    s.ball("hole", center=(0, -T / 2, 9.7), r=0.3, scale=(1, 0.2, 1), style={"fill": "k", "shadow": False})
    for i, sx in enumerate((-1, 1)):
        s.tube(f"cord{i}", catmull([(0, -T / 2 - 0.6, 9.8), (sx * 1.7, -0.9, 12.8), (sx * 2.1, -0.6, 14.8),
                                    (sx * 1.3, -0.3, 16.3), (0, -0.3, 16.7)]), 0.07, style={"fill": "k", "shadow": False})
    s.ball("knot", center=(0, -T / 2 - 0.6, 9.8), r=0.3, style={"fill": "k", "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("ema", "絵馬 (ema, votive tablet)", az=-16, el=8, ground=None, shade_at=0.2, light=(0.55, 0.45, -0.6))
    save(d, "ema", png=sys.argv[1] if len(sys.argv) > 1 else None)
