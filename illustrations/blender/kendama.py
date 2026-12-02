"""けん玉 (kendama), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def ring(r, z, k=96):
    return [(r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z) for i in range(k + 1)]


def build():
    s = Scene()
    # handle: base cup at the bottom, flaring body, then the spike, all one turned piece
    body = catmull([(1.9, 0.0), (1.95, 0.6), (1.5, 1.6), (0.95, 3.4), (0.75, 5.6), (0.8, 8.0), (0.9, 9.6)], per=8)
    spike = catmull([(0.9, 11.9), (0.85, 13.5), (0.68, 15.6), (0.4, 17.2), (0.12, 18.0)], per=8)
    s.lathe("ken", [(0, 0.5), (1.5, 0.25), (1.75, 0.0)] + body + spike + [(0, 18.05)], seg=64)
    def r_at(z):
        for (ra, za), (rb, zb) in zip(body, body[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    s.lines("rings", [ring(r_at(z) * 1.01, z) for z in (2.0, 2.5, 7.0, 7.5)], "f")
    # cross-piece: turned about a horizontal axis, big cup at one end and small cup at the other
    half = lambda rim, depth: [(0, 4.4 - depth), (rim * 0.55, 4.4 - depth * 0.8), (rim - 0.12, 4.4), (rim, 4.4)]
    waist = catmull([(2.25, 4.4), (2.05, 3.4), (1.45, 1.6), (1.2, 0.0), (1.38, -1.6), (1.85, -3.3), (2.0, -4.2)], per=8)
    prof = half(2.25, 1.3) + waist[1:] + [(1.88, -4.2), (1.0, -3.3), (0, -3.1)]
    M = move(0, 0, 10.75) @ rot("Y", -90)            # +z of the profile points to -x: big cup on the left
    s.lathe("sarado", prof, seg=64, M=M)
    s.lines("stripes", [[tuple(M @ Vector(p)) for p in ring(rr * 1.01, zz)] for rr, zz in ((1.93, 3.2), (1.75, 2.7), (1.72, -3.0), (1.58, -2.6))], "f")
    # ball, resting beside the handle, hole turned toward the viewer
    Rb = 3.0
    hole_r = 1.05
    zc = -math.sqrt(Rb * Rb - hole_r * hole_r)
    arc = [(Rb * math.sin(a), -Rb * math.cos(a)) for a in [math.asin(hole_r / Rb) + (math.pi - math.asin(hole_r / Rb)) * i / 40 for i in range(41)]]
    arc[-1] = (0, Rb)
    Mb = move(7.2, -1.2, Rb) @ rot("Z", 28) @ rot("X", -112)
    s.lathe("ball", arc, seg=72, M=Mb)
    s.lathe("hole", [(0, zc + 1.6), (hole_r, zc + 1.6), (hole_r, zc)], seg=48, M=Mb, style={"fill": "k", "shade": False, "shadow": False})
    s.lines("ballstripes", [[tuple(Mb @ Vector(p)) for p in ring(math.sqrt(Rb * Rb - z * z) * 1.005, z)] for z in (0.5, 1.0)], "f")
    # string from the cross-piece to the top of the ball
    top = Mb @ Vector((0, 0, Rb))
    s.lines("string", [catmull([(0.5, -1.25, 10.6), (1.0, -1.6, 7.0), (1.9, -2.4, 2.0), (3.0, -3.2, 0.1), (4.4, -3.9, 0.06),
                                (5.8, -3.0, 0.06), (6.6, -1.0, 0.05), (7.6, 1.2, 0.1), tuple(top)], per=10)], "d")
    return s


if __name__ == "__main__":
    d = build().render("kendama-b", "けん玉 (kendama, cup-and-ball toy)", az=-14, el=20, ground=0.0)
    save(d, "kendama", png=sys.argv[1] if len(sys.argv) > 1 else None)
