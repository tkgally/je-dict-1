"""硯 (suzuri): a rectangular inkstone with a raised rim, a flat floor for grinding (陸) and a deeper
well at the far end (海) holding ink, with a stick of ink (墨) lying beside it."""
import math, sys
from bl import Scene, save, glyphs


def rounded(w, y0, y1, r, k=8):
    pts = []
    for cx, cy, a0 in ((w - r, y1 - r, 0), (-w + r, y1 - r, 90), (-w + r, y0 + r, 180), (w - r, y0 + r, 270)):
        pts += [(cx + r * math.cos(math.radians(a0 + 90 * i / k)), cy + r * math.sin(math.radians(a0 + 90 * i / k)))
                for i in range(k + 1)]
    return pts


def build():
    s = Scene()
    s.eps = 0.04
    stone = s.prism("stone", rounded(5.0, -8.0, 8.0, 0.9), 0.0, 2.2)
    floor = s.prism("floor", rounded(4.0, -7.0, 2.8, 0.6), 1.55, 3.0)
    s.boolean(stone, floor)
    well = s.prism("well", rounded(4.0, 2.4, 7.0, 1.8), 0.6, 3.0)
    s.boolean(stone, well)
    s.patch("ink", [(x, y, 1.2) for x, y in rounded(3.97, 2.45, 6.97, 1.78)])
    # the ink stick lying beside the stone
    s.prism("stick", rounded(1.25, -6.0, 3.0, 0.35), 0.0, 1.5, M=__import__("bl").move(7.6, -1.0, 0))

    def surf(x, y):
        return ((7.6 + x, -1.0 + y, 1.5), (0, 0, 1))
    s.surf_shapes("sumi", surf, [[(x, -1.0 + v) for x, v in pl] for pl in glyphs("墨", 2.1)],
                  None, edge=None, lift_by=0.05, step=0.06)
    return s


if __name__ == "__main__":
    d = build().render("suzuri", "硯 (suzuri, inkstone)", az=-24, el=50, ground=0.0, shade_at=-0.05, shadow_len=0.2)
    save(d, "suzuri", png=sys.argv[1] if len(sys.argv) > 1 else None)
