"""臼 (usu) and 杵 (kine): the wooden mortar and long-handled mallet used for pounding steamed rice
into rice cakes (餅つき). The mortar is cut from a section of tree trunk, about 50 cm tall."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def build():
    s = Scene()
    # mortar: a trunk narrowed at the waist, with a round bowl hollowed out of the top
    outer = catmull([(23.5, 0.0), (24.0, 3.0), (22.0, 14.0), (20.5, 24.0), (22.5, 36.0), (26.5, 46.0), (27.0, 50.0)], per=10)
    bowl = catmull([(21.0, 50.0), (20.0, 44.0), (16.5, 36.5), (9.5, 31.5), (0.0, 30.0)], per=10)
    s.lathe("usu", [(0, 0)] + outer + [(27.0, 50.0), (21.0, 50.0)] + bowl[1:], seg=128, style={"inside": "l"})
    def r_out(z):
        for (ra, za), (rb, zb) in zip(outer, outer[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    # wood grain: a few broken upright lines following the waist
    grain = []
    for j, (a, z0, z1) in enumerate(((-150, 6, 40), (-128, 14, 47), (-104, 4, 30), (-84, 20, 46), (-62, 5, 36), (-40, 16, 47), (-20, 3, 26),
                                     (-2, 22, 44), (18, 8, 38), (36, 26, 47))):
        grain.append([((r_out(z) + 0.05) * math.cos(math.radians(a + 1.2 * math.sin(z * 0.3 + j))),
                       (r_out(z) + 0.05) * math.sin(math.radians(a + 1.2 * math.sin(z * 0.3 + j))), z) for z in
                      [z0 + (z1 - z0) * i / 10 for i in range(11)]])
    s.lines("grain", grain, "f")
    # mallet: propped against the mortar. The head lies on the rim with one end down in the bowl,
    # and the handle slopes down to the floor. Worked out in the upright plane through the axis:
    # the head's axis rises at 40 degrees, the handle (at right angles to it) drops at 50.
    ang = 40
    M = rot("Z", -14) @ move(16.2, 0, 53.9) @ rot("Y", -ang)     # local x = along the head, local -z = down the handle
    s.lathe("head", [(0, -20), (4.9, -20), (5.5, -18.6), (5.8, 0), (5.5, 18.6), (4.9, 20), (0, 20)], seg=48, M=M @ rot("Y", 90))
    s.tube("handle", [tuple(M @ Vector((7.0, 0, z))) for z in (9.0, 0.0, -38.0, -74.0)], [1.7, 1.9, 1.9, 1.8], seg=20)
    return s


if __name__ == "__main__":
    d = build().render("usukine", "臼と杵 (usu and kine, mortar and mallet)", az=18, el=22, ground=0.0, shade_at=0.08, shadow_len=0.15)
    save(d, "usukine", png=sys.argv[1] if len(sys.argv) > 1 else None)
