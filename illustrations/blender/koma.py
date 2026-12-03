"""独楽 (koma): a wooden spinning top with painted rings, spun by throwing it from a cord wound
round its body. A thick turned body on a tapering foot, with a small knob on top. Shown at rest,
lying over on its foot and its rim, with its cord."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

RIM = (4.5, 5.5)            # the lower edge of the body: radius, height above the tip


def build():
    s = Scene()
    tilt = math.degrees(math.atan2(RIM[1], RIM[0]))            # at rest the top lies on its tip and this edge
    M = rot("Y", tilt)
    foot = catmull([(0.35, 0.0), (0.8, 0.5), (1.15, 2.0), (1.35, 3.7)], per=6)
    under = catmull([(1.35, 3.7), (2.4, 4.2), (3.7, 4.9), RIM], per=6)
    side = catmull([RIM, (4.72, 6.4), (4.7, 7.5), (4.4, 8.2)], per=6)
    crown = catmull([(4.4, 8.2), (3.4, 8.55), (2.0, 8.75), (0.95, 8.8)], per=6)
    knob = [(0.9, 8.8), (0.95, 9.5), (0.7, 9.85), (0, 9.9)]
    s.lathe("top", [(0, 0)] + foot + under[1:] + side[1:] + crown[1:] + knob, seg=96, M=M)

    def on(curve, a, b, k=6, out=0.06):
        """Points a little outside a stretch of the profile, for painted bands."""
        pts = [p for p in curve if a <= p[1] <= b] if curve is side else [p for p in curve if b <= p[0] <= a]
        return [(r + (out if curve is side else 0), z + (0 if curve is side else out)) for r, z in pts]

    def ring(r, z, k=96):
        return [tuple(M @ Vector((r * math.cos(2 * math.pi * i / k), r * math.sin(2 * math.pi * i / k), z))) for i in range(k + 1)]

    def z_crown(r):
        for (ra, za), (rb, zb) in zip(crown, crown[1:]):
            if rb <= r <= ra:
                return za + (zb - za) * (ra - r) / max(1e-9, ra - rb)
        return 8.8
    # painted rings on the crown, and a dark band round the side
    s.lines("rings", [ring(r, z_crown(r) + 0.08) for r in (1.5, 2.1, 2.4, 3.2, 3.5)], "f")
    s.lathe("band", [(r + 0.05, z) for r, z in side if 6.0 <= z <= 7.7], seg=96, M=M,
            style={"fill": "hd", "shade": False, "shadow": False, "outline": False, "inside": None})
    def r_side(z):
        for (ra, za), (rb, zb) in zip(side, side[1:]):
            if za <= z <= zb:
                return ra + (rb - ra) * (z - za) / (zb - za)
    s.lines("band_edges", [ring(r_side(z) + 0.07, z) for z in (6.0, 7.7)], "f")
    # the cord, lying loosely on the ground
    cord = catmull([(3.0, -3.4, 0.3), (1.2, -4.8, 0.3), (-1.6, -5.0, 0.3), (-4.2, -4.0, 0.3), (-6.8, -4.4, 0.3), (-8.6, -6.0, 0.3),
                    (-7.8, -8.0, 0.3), (-5.2, -8.6, 0.3), (-2.4, -8.0, 0.3), (0.4, -8.8, 0.3), (3.2, -8.4, 0.3)], per=8)
    s.tube("cord", cord, 0.3, seg=10, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("koma", "独楽 (koma, spinning top)", az=30, el=20, ground=0.0, shade_at=0.08, shadow_len=0.12)
    save(d, "koma", png=sys.argv[1] if len(sys.argv) > 1 else None)
