"""暖簾 (noren): the split cloth curtain hung in a shop entrance, here a soba shop's: a length of cloth
about 118 cm wide and 68 cm long, joined across the top and slit into three flaps below, hung by cloth
loops from a bamboo pole, with そば written down the middle flap."""
import math, sys
from bl import Scene, save, glyphs

W, H = 118.0, 68.0                     # width and length of the cloth
TOP = 80.0                             # top edge of the cloth
SLIT_TOP = TOP - 19.0                  # the flaps are joined above this
SLIT_X = (-W / 6, W / 6)


def wave(x):                           # the soft folds of hanging cloth, front to back
    return 2.4 * math.sin(x / 5.6) + 0.4 * math.sin(x / 2.9 + 1.0)


def build():
    s = Scene()
    xs = [-W / 2 + W * i / 236 for i in range(237)]
    cloth = s.prism("cloth", [(x, wave(x)) for x in xs] + [(x, wave(x) + 0.6) for x in reversed(xs)],
                    TOP - H, TOP)
    for i, x in enumerate(SLIT_X):     # the two slits, open to the hem
        cut = s.box(f"slit{i}", (3.6, 24.0, SLIT_TOP - (TOP - H) + 6), center=(x, 0, (SLIT_TOP + TOP - H - 6) / 2))
        s.boolean(cloth, cut)
    # cloth loops running from the top edge up and over the pole
    for i, x in enumerate((-55, -33, -11, 11, 33, 55)):
        s.box(f"loop{i}", (3.8, 4.8, 9.6), center=(x, wave(x), TOP + 3.6))
    # bamboo pole with its joints
    z = TOP + 6.0
    s.tube("pole", [(-69, wave(0), z), (69, wave(0), z)], 1.9)
    for x in (-63, 22.0, 63):
        s.tube(f"joint{x}", [(x - 0.7, wave(0), z), (x + 0.7, wave(0), z)], 2.5)

    def surf(x, z):
        return ((x, wave(x) - 0.05, z), (0, -1, 0))
    for ch, zc in (("そ", TOP - 27), ("ば", TOP - 51)):
        s.surf_shapes(f"t{ord(ch)}", surf, [[(x, zc + y) for x, y in pl] for pl in glyphs(ch, 22.0)],
                      None, edge=None, lift_by=0.8, step=0.3)
    return s


if __name__ == "__main__":
    d = build().render("noren", "暖簾 (noren, shop curtain)", az=0, el=10, ground=None, shade_at=0.2, light=(0.55, 0.45, -0.6))
    save(d, "noren", png=sys.argv[1] if len(sys.argv) > 1 else None)
