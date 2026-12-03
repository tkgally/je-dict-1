"""鏡餅 (kagami-mochi): the New Year offering of two round rice cakes, the smaller on the larger,
with a bitter orange (だいだい) on top, set out on a plain wooden stand (三方) covered with paper."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, ellipsoid, plane, circle2d


def cake(r, h, z0):
    """Profile of a round rice cake: flat underneath, softly domed, fullest low down."""
    pts = [(0, z0), (r * 0.82, z0), (r * 0.97, z0 + h * 0.14), (r, z0 + h * 0.36), (r * 0.9, z0 + h * 0.66), (r * 0.62, z0 + h * 0.9),
           (r * 0.3, z0 + h * 0.985), (0, z0 + h)]
    return [pts[0]] + catmull(pts[1:], per=8)


def build():
    s = Scene()
    # stand: a box base with a cut-out on each visible side, and a shallow square tray
    s.box("base", (15, 15, 12), (0, 0, 6))
    for name, M in (("front", move(0, -7.52, 6.3) @ rot("X", 90)), ("side", move(-7.52, 0, 6.3) @ rot("Z", -90) @ rot("X", 90))):
        # the cut-out (眼象): a rounded opening, wider at the top
        hole = catmull([(-2.0, -1.5), (-2.3, 0.3), (-1.2, 1.7), (0, 1.1), (1.2, 1.7), (2.3, 0.3), (2.0, -1.5), (0, -1.8)], per=5, closed=True)
        s.patch("hole_" + name, [tuple(M @ Vector((x, y, 0))) for x, y in hole], {"fill": "hd"})
        s.lines("hole_edge_" + name, [[tuple(M @ Vector((x, y, 0.02))) for x, y in hole + [hole[0]]]], "d")
    s.box("tray", (23, 23, 0.9), (0, 0, 12.45))
    for i, (sx, sy, cx, cy) in enumerate(((23, 0.7, 0, -11.15), (23, 0.7, 0, 11.15), (0.7, 23, -11.15, 0), (0.7, 23, 11.15, 0))):
        s.box(f"wall{i}", (sx, sy, 2.6), (cx, cy, 13.75))
    # paper: a square sheet laid cornerwise, its corners hanging over the sides of the tray
    zt = 15.1
    s.prism("paper", [(-11.5, 0), (0, -11.5), (11.5, 0), (0, 11.5)], zt - 0.05, zt, style={"shadow": False})
    for i, (dx, dy) in enumerate(((0, -1), (-1, 0), (1, 0), (0, 1))):
        a = Vector((dx * 11.55 - dy * 5.0, dy * 11.55 + dx * 5.0, zt))
        b = Vector((dx * 11.55 + dy * 5.0, dy * 11.55 - dx * 5.0, zt))
        c = Vector((dx * 12.6, dy * 12.6, zt - 5.2))
        s.patch(f"flap{i}", [tuple(a), tuple(b), tuple(c)], {"fill": None, "outline": True, "inside": None})
    # the two cakes and the orange
    s.lathe("mochi1", cake(9.2, 6.0, zt), seg=96)
    s.lathe("mochi2", cake(6.9, 4.8, zt + 5.6), seg=96)
    OC = (0, 0, zt + 5.6 + 4.5 + 2.2)
    s.ball("daidai", OC, 1.0, scale=(2.75, 2.75, 2.45), seg=48)
    s.tube("stem", [(0, 0, OC[2] + 2.3), (0.1, 0, OC[2] + 2.9)], 0.22, seg=8)
    # one leaf beside the stem
    leaf = catmull([(0.0, 0.0), (1.2, 0.95), (2.9, 1.05), (4.6, 0.0), (2.9, -1.05), (1.2, -0.95)], per=5, closed=True)
    Ml = move(0.15, 0, OC[2] + 2.55) @ rot("Z", 28) @ rot("Y", -14)
    s.patch("leaf", [tuple(Ml @ Vector((x, y, 0.25 * math.sin(x * 0.68)))) for x, y in leaf], {"fill": "hd", "outline": True, "inside": "d"})
    s.lines("leaf_rib", [[tuple(Ml @ Vector((x, 0, 0.25 * math.sin(x * 0.68) + 0.03))) for x in (0.2, 1.2, 2.4, 3.6, 4.4)]], "f")
    # dimples on the orange
    orange = ellipsoid(OC, (2.75, 2.75, 2.45))
    s.surf_lines("pores", orange, [[(u, v), (u + 1.5, v - 1.5)] for u, v in ((-30, 10), (-8, -14), (14, 16), (30, -8), (-44, -20), (2, 34), (-20, 40))],
                 "f", lift_by=0.02)
    return s


if __name__ == "__main__":
    d = build().render("kagamimochi", "鏡餅 (kagami-mochi, New Year rice cakes)", az=28, el=17, ground=0.0, shade_at=0.08, shadow_len=0.15)
    save(d, "kagamimochi", png=sys.argv[1] if len(sys.argv) > 1 else None)
