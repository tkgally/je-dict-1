"""湯呑み (yunomi): a tall Japanese teacup with no handle, for green tea. Turned stoneware, about
9 cm tall and 7 cm across at the rim, slightly narrower toward a low foot ring, with thick walls, a
rounded rim and the character 茶 brushed on the side, as on the cups of sushi shops and tea houses;
tea inside. (Redrawn 2026-12-22: the first version read as a drinking glass, lesson 29.)"""
import math, sys
from bl import Scene, catmull, save, glyphs


def build():
    s = Scene()
    # outer wall from the foot ring up to a thick, rounded rim, then down the inside to the floor
    foot = [(0, 0.35), (2.2, 0.35), (2.3, 0.0), (2.8, 0.0), (2.9, 0.5)]
    outer = catmull([(3.0, 0.65), (3.1, 1.5), (3.3, 4.5), (3.45, 7.5), (3.5, 8.7)], per=10)
    rim = catmull([(3.5, 8.75), (3.42, 9.1), (3.2, 9.22), (2.98, 9.1), (2.9, 8.75)], per=5)
    inner = catmull([(2.88, 8.6), (2.8, 7.5), (2.6, 4.5), (2.3, 1.8), (1.9, 1.25)], per=10)
    s.lathe("cup", foot + outer + rim + inner + [(0, 1.2)], seg=128)
    # green tea standing about 1.6 cm below the rim
    s.lathe("tea", [(0, 7.5), (2.78, 7.5), (2.78, 7.4), (0, 7.4)], seg=128, flat=True)

    def r_at(z):  # outer radius at height z, from the same profile points
        pts = outer
        for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
            if z0 <= z <= z1:
                return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return pts[-1][0]

    def surf(u, v):
        r = r_at(v)
        a = math.radians(u)
        return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), 0))

    U0 = float(sys.argv[2]) if len(sys.argv) > 2 else 228.0
    def cm(x, z):  # x in centimetres round the wall -> degrees, centred on U0
        return U0 + math.degrees(x / r_at(z)), z
    # 茶 brushed large on the side facing the viewer
    s.surf_shapes("cha", lambda x, z: surf(*cm(x, z)), [[(x, 4.9 + y) for x, y in pl] for pl in glyphs("茶", 3.6)],
                  None, edge=None, lift_by=0.06, step=0.2)
    return s


if __name__ == "__main__":
    d = build().render("yunomi", "湯呑み (yunomi, teacup)", az=-30, el=20, ground=0.0, shade_at=0.12, shadow_len=0.07)
    save(d, "yunomi", png=sys.argv[1] if len(sys.argv) > 1 else None)
