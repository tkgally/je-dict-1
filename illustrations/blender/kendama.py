"""けん玉 (kendama): a wooden toy. A handle with a spike (けん), a cross-piece with a large cup and
a small cup, a third cup on the bottom of the handle, and a ball with a hole, tied on by a string."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def ring(r, z, k=96):
    return [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z) for i in range(k + 1)]


def build():
    s = Scene()
    # handle: bottom cup, slender waist, a shoulder where the cross-piece sits, then the spike
    body = catmull([(1.75, 0.0), (1.8, 0.5), (1.45, 1.5), (1.0, 3.2), (0.82, 5.2), (0.9, 7.2), (1.05, 8.6)], per=8)
    spike = catmull([(1.0, 11.2), (0.92, 12.4), (0.7, 14.2), (0.42, 15.6), (0.14, 16.3)], per=8)
    s.lathe("ken", [(0, 0.55), (1.35, 0.3), (1.6, 0.0)] + body + spike + [(0, 16.35)], seg=72)
    def r_at(z):
        for (ra, za), (rb, zb) in zip(body, body[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    s.lines("rings", [ring(r_at(z) * 1.012, z) for z in (1.9, 2.3, 6.6, 7.0)], "f")
    # cross-piece, turned about a horizontal axis: large cup on our left, small cup on our right
    def cup(rim, depth, z):
        sg = 1 if z > 0 else -1
        return [(0, z - sg * depth), (rim * 0.6, z - sg * depth * 0.75), (rim - 0.14, z), (rim, z)]
    waist = catmull([(2.15, 3.5), (2.0, 2.7), (1.45, 1.3), (1.25, 0.0), (1.4, -1.3), (1.8, -2.7), (1.9, -3.5)], per=8)
    prof = cup(2.15, 1.2, 3.5) + waist[1:] + cup(1.9, 1.0, -3.5)[::-1]
    M = move(0, 0, 9.9) @ rot("Y", -90)
    s.lathe("sarado", prof, seg=72, M=M)
    s.lines("stripes", [[tuple(M @ Vector(p)) for p in ring(rr * 1.012, zz)] for rr, zz in ((1.9, 2.5), (1.74, 2.1), (1.66, -2.5), (1.53, -2.1))], "f")
    # ball, resting on the ground beside the handle, its hole turned up toward the viewer
    Rb, hole_r = 3.0, 1.0
    zc = -math.sqrt(Rb * Rb - hole_r * hole_r)
    a0 = math.asin(hole_r / Rb)
    arc = [(Rb * math.sin(a), -Rb * math.cos(a)) for a in [a0 + (math.pi - a0) * i / 48 for i in range(49)]]
    arc[-1] = (0, Rb)
    Mb = move(7.0, -2.2, Rb) @ rot("Z", 28) @ rot("X", -118)
    s.lathe("ball", arc, seg=96, M=Mb)
    s.lathe("hole", [(0, zc + 2.2), (hole_r, zc + 2.2), (hole_r, zc)], seg=48, M=Mb, style={"fill": "k", "shade": False, "shadow": False})
    s.lines("ballstripes", [[tuple(Mb @ Vector(p)) for p in ring(math.sqrt(Rb * Rb - z * z) * 1.006, z)] for z in (0.2, 0.7)], "f")
    # string: out of the middle of the cross-piece, down to the ground in a slack curve, a loose
    # bend on the ground, and under the ball to the small hole opposite the big one
    end = Mb @ Vector((0, 0, Rb))
    path = catmull([(0.0, -1.27, 9.9), (0.25, -1.75, 8.6), (0.55, -2.3, 5.5), (0.9, -3.0, 2.2), (1.6, -3.9, 0.25), (3.0, -5.1, 0.06),
                    (5.0, -5.5, 0.06), (6.5, -4.6, 0.06), (7.0, -3.0, 0.06), (7.0, -2.2, 0.06), tuple(end)], per=10)
    s.lines("string", [path], "d")
    return s


if __name__ == "__main__":
    d = build().render("kendama", "けん玉 (kendama, cup-and-ball toy)", az=-12, el=20, ground=0.0, shade_at=0.08, shadow_len=0.2)
    save(d, "kendama", png=sys.argv[1] if len(sys.argv) > 1 else None)
