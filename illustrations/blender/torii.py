"""鳥居 (torii), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def build():
    s = Scene()
    H = 30.0                                   # height to the underside of the lower lintel
    for i, sx in enumerate((-1, 1)):
        M = move(sx * 13.5, 0, 0) @ rot("Y", sx * -2.2)        # pillars lean slightly inward
        s.lathe(f"pillar{i}", [(0, 0), (1.75, 0), (1.45, H + 1), (0, H + 1)], seg=40, M=M)
        s.lathe(f"base{i}", [(0, 0), (2.9, 0), (2.9, 0.7), (2.3, 2.0), (1.75, 2.2), (0, 2.2)], seg=40, M=move(sx * 13.5, 0, 0))
    # tie beam through both pillars, with wedges
    s.box("nuki", (37, 1.5, 3.0), (0, 0, 22.0))
    for i, x in enumerate((-14.9, -10.2, 10.2, 14.9)):
        s.box(f"wedge{i}", (0.9, 1.9, 0.6), (x, 0, 23.8))
    s.box("strut", (3.0, 1.6, 7.0), (0, 0, 27.0))
    # the two lintels curve up toward the ends: drawn as front profiles and given depth
    def beam(name, half_len, z_mid, th, rise, depth, slant):
        xs = [half_len * (i / 20 - 1) for i in range(41)]
        zf = lambda x: z_mid + rise * (abs(x) / half_len) ** 2.2
        lower = [(x, zf(x)) for x in xs]
        upper = [(x * (1 + slant / half_len) if abs(x) == half_len else x, zf(x) + th) for x in xs][::-1]
        s.prism(name, lower + upper, -depth / 2, depth / 2, M=rot("X", 90))
    beam("shimaki", 18.0, H, 2.2, 1.6, 2.6, 0.0)
    beam("kasagi", 20.5, H + 2.2, 2.6, 2.3, 3.6, 0.9)
    return s


if __name__ == "__main__":
    d = build().render("torii-b", "鳥居 (torii, shrine gate)", az=-24, el=9, ground=0.0, crease=150)
    save(d, "torii", png=sys.argv[1] if len(sys.argv) > 1 else None)
