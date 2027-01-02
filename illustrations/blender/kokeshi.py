"""こけし (kokeshi): a wooden doll from Tohoku, turned on a lathe: a round head on a slim body with
no arms or legs, the face painted with a few fine strokes and the body with flowers and bands.
References: SOURCES.md (こけし)."""
import math, sys
from bl import Scene, Vector, catmull, save, circle2d

BODY = [(2.75, 0.0), (2.8, 0.5), (2.5, 3.0), (2.25, 6.0), (2.4, 9.0), (2.7, 11.0), (2.55, 11.9), (1.5, 12.5), (1.0, 12.8)]
HEAD = [(1.0, 12.8), (2.3, 13.1), (3.25, 14.1), (3.55, 15.8), (3.5, 17.6), (3.0, 19.1), (1.8, 20.0), (0.0, 20.3)]


def surface(prof):
    def r_at(z):
        for (ra, za), (rb, zb) in zip(prof, prof[1:]):
            if za <= z <= zb + 1e-9:
                t = (z - za) / max(1e-9, zb - za)
                return ra + (rb - ra) * t, (zb - za, -(rb - ra))
        return prof[-1][0], (0, 1)

    def skin(x, z):
        """x: cm round from the front; z: height."""
        r, (nr, nz) = r_at(z)
        a = x / max(r, 0.6)
        return Vector((r * math.sin(a), -r * math.cos(a), z)), Vector((nr * math.sin(a), -nr * math.cos(a), nz))
    return skin, r_at


def build():
    s = Scene()
    s.eps = 0.05
    body = catmull(BODY, per=8)
    head = catmull(HEAD, per=10)
    s.lathe("body", [(0, 0)] + body, seg=128)
    s.lathe("head", head, seg=128)
    bk, _ = surface(body)
    hd, _ = surface(head)

    def ring(z, w="d"):
        s.surf_lines(f"ring{z}", bk, [[(x / 4, z) for x in range(-40, 41)]], w)

    def band(name, z0, z1, fill="hl"):
        pts = [(x / 4, z0) for x in range(-36, 37, 2)] + [(x / 4, z1) for x in range(36, -37, -2)]
        s.surf_patch(name, bk, pts, {"fill": fill}, rings=10, edge="d", lift_by=0.16)

    band("low", 0.6, 1.5, "k")
    band("high", 10.1, 10.9, "k")
    ring(2.0)
    ring(9.6)
    # a chrysanthemum on the front: long petals fanning from a low centre
    cx, cz = 0.0, 4.6
    for k, ang in enumerate((-78, -52, -26, 0, 26, 52, 78)):
        a = math.radians(ang)
        L = 3.4 - abs(ang) / 100
        d = (math.sin(a), math.cos(a))
        nrm = (d[1], -d[0])

        def pt(t, w):
            return (cx + d[0] * t * L * 0.72 + nrm[0] * w, cz + d[1] * t * L + nrm[1] * w)
        pts = catmull([pt(0.15, 0), pt(0.55, 0.3), pt(0.85, 0.28), pt(1.0, 0), pt(0.85, -0.28), pt(0.55, -0.3)], per=5, closed=True)
        s.surf_patch(f"petal{k}", bk, pts, {"fill": "hl"}, rings=3, edge="d", lift_by=0.07)
    s.surf_patch("heart", bk, circle2d(cx, cz, 0.55, 0.42, k=24), {"fill": "k"}, rings=3, lift_by=0.12)
    for sg in (-1, 1):
        leaf = catmull([(sg * 0.2, 4.0), (sg * 1.1, 3.9), (sg * 2.1, 3.0), (sg * 1.0, 3.0)], per=6, closed=True)
        s.surf_patch(f"leaf{sg}", bk, leaf, {"fill": "k"}, rings=3, lift_by=0.08)
    # hair: a short fringe on the forehead and a long lock at each side
    fringe = [(-1.7, 18.5), (-1.2, 19.4), (0, 19.75), (1.2, 19.4), (1.7, 18.5), (1.25, 18.75), (0.9, 18.15), (0.55, 18.7),
              (0.2, 18.1), (-0.2, 18.7), (-0.55, 18.15), (-0.9, 18.75), (-1.25, 18.25)]
    s.surf_patch("fringe", hd, fringe, rings=5, lift_by=0.09)
    for sg in (-1, 1):
        lock = [(sg * x, z) for x, z in ((2.6, 18.2), (3.6, 18.0), (4.1, 16.6), (4.0, 14.9), (3.65, 15.5), (3.45, 14.7),
                                          (3.1, 15.4), (2.85, 14.9), (2.65, 16.4))]
        s.surf_patch(f"lock{sg}", hd, lock, rings=6, lift_by=0.09)
        # eyebrow and eye: single fine strokes
        s.surf_lines(f"brow{sg}", hd, [[(sg * x, z) for x, z in catmull([(0.35, 17.1), (1.0, 17.55), (1.8, 17.35), (2.15, 16.95)], per=8)]], "d", lift_by=0.07)
        eye = catmull([(0.55, 16.1), (1.1, 16.5), (1.65, 16.4), (2.05, 16.05)], per=8)
        s.surf_lines(f"eye{sg}", hd, [[(sg * x, z) for x, z in eye]], "l", lift_by=0.07)
        s.surf_patch(f"iris{sg}", hd, circle2d(sg * 1.25, 16.2, 0.24, 0.24, k=20), rings=2, lift_by=0.09)
    s.surf_lines("nose", hd, [[(x, z) for x, z in catmull([(-0.05, 16.0), (-0.15, 15.2), (0.0, 14.9), (0.22, 15.05)], per=8)]], "d", lift_by=0.07)
    s.surf_patch("mouth", hd, catmull([(-0.42, 14.3), (0, 14.42), (0.42, 14.3), (0, 14.0)], per=5, closed=True), rings=2, lift_by=0.08)
    return s


if __name__ == "__main__":
    d = build().render("kokeshi", "こけし (kokeshi doll)", az=0, el=8, canvas="tall", ground=None, shade_at=-0.2)
    save(d, "kokeshi", png=sys.argv[1] if len(sys.argv) > 1 else None)
