"""だるま (daruma): a round papier-mâché doll of the monk Bodhidharma, weighted so that it rights
itself when pushed over. Sold with blank eyes: one is painted in when a wish is made, the other
when it comes true. Shown with the first eye painted. Red body, white face, heavy black eyebrows and beard, 福 (good fortune) in gold
on the belly."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, ellipsoid, circle2d, glyphs

W, H = 7.4, 16.6                  # greatest radius; height


def profile():
    return catmull([(5.4, 0.0), (5.9, 0.5), (6.0, 1.4), (6.9, 3.6), (7.4, 6.6), (7.2, 9.8), (6.3, 13.0), (4.6, 15.4),
                    (2.4, 16.4), (0.0, 16.6)], per=10)


def build():
    s = Scene()
    prof = profile()
    s.lathe("body", [(0, 0)] + prof, seg=128, style={"fill": "hl"})
    # a surface map for the doll: u = degrees round from the front, v = height
    def r_at(z):
        for (ra, za), (rb, zb) in zip(prof, prof[1:]):
            if za <= z <= zb + 1e-9:
                t = (z - za) / max(1e-9, zb - za)
                return ra + (rb - ra) * t, (zb - za, -(rb - ra))
        return prof[-1][0], (0, 1)
    def skin(u, z):
        r, (nr, nz) = r_at(z)
        a = math.radians(u)
        return Vector((r * math.sin(a), -r * math.cos(a), z)), Vector((nr * math.sin(a), -nr * math.cos(a), nz))
    def cm(pts):
        """Points given as (cm round the body from the front, height) -> (degrees, height)."""
        return [(math.degrees(x / r_at(z)[0]), z) for x, z in pts]
    # the face: a broad white window
    s.eps = 0.03
    face = catmull([(-5.6, 13.5), (-2.8, 14.3), (0, 14.5), (2.8, 14.3), (5.6, 13.5), (6.7, 11.0), (6.4, 8.3), (4.0, 7.2), (0, 6.9),
                    (-4.0, 7.2), (-6.4, 8.3), (-6.7, 11.0)], per=6, closed=True)
    s.surf_patch("face", skin, cm(face), {"fill": None}, rings=8, edge="d")
    for sg in (-1, 1):
        # eye: large, round and blank
        s.surf_patch(f"eye{sg}", skin, cm(circle2d(sg * 2.55, 10.85, 1.5, 1.5, k=40)), {"fill": None}, rings=4, edge="d", lift_by=0.09)
        if sg == 1:      # the doll's left eye, on our right: the one painted in when the wish is made
            s.surf_patch("pupil", skin, cm(circle2d(sg * 2.55, 10.85, 0.9, 0.9, k=32)), rings=3, lift_by=0.12)
        # eyebrow: a heavy brush stroke from above the nose, over the eye and down its outer side
        up = catmull([(sg * 0.35, 12.3), (sg * 1.4, 13.2), (sg * 3.0, 13.6), (sg * 4.7, 13.0), (sg * 5.7, 11.6), (sg * 5.9, 10.4)], per=6)
        lo = catmull([(sg * 5.2, 10.6), (sg * 4.7, 11.9), (sg * 3.7, 12.7), (sg * 2.5, 12.9), (sg * 1.4, 12.6), (sg * 0.6, 11.9)], per=6)
        s.surf_patch(f"brow{sg}", skin, cm(up + lo), rings=3, lift_by=0.07)
        # beard: a crescent from beside the mouth, under the eye and up the cheek
        outer = catmull([(sg * 0.75, 8.6), (sg * 1.7, 7.75), (sg * 3.4, 7.6), (sg * 5.0, 8.2), (sg * 5.9, 9.3)], per=6)
        inner = catmull([(sg * 5.0, 9.4), (sg * 4.2, 8.9), (sg * 3.0, 8.75), (sg * 1.8, 8.95), (sg * 1.0, 9.5)], per=6)
        s.surf_patch(f"beard{sg}", skin, cm(outer + inner), rings=3, lift_by=0.07)
    s.surf_patch("mouth", skin, cm(catmull([(-0.8, 8.5), (0, 8.62), (0.8, 8.5), (0, 8.36)], per=4, closed=True)), rings=2, lift_by=0.07)
    # gold: 福 on the belly, and brush strokes fanning down the sides (left white against the red)
    def cm1(x, z):
        return math.degrees(x / r_at(z)[0]), z
    s.surf_shapes("fuku", lambda x, z: skin(*cm1(x, z)), [[(x, 3.9 + y) for x, y in pl] for pl in glyphs("福", 4.6)],
                  {"fill": None}, edge="d", lift_by=0.06, step=0.2)
    for sg in (-1, 1):
        for j, (x0, top, bot) in enumerate(((3.6, 6.2, 2.2), (4.9, 6.5, 2.6), (6.2, 6.9, 3.2), (7.5, 7.5, 4.0))):
            w = 0.36
            st = catmull([(sg * (x0 - 0.1), top), (sg * (x0 + w), (top + bot) / 2 + 0.3), (sg * (x0 + 0.15), bot),
                          (sg * (x0 - w), (top + bot) / 2 - 0.2)], per=5, closed=True)
            s.surf_patch(f"gold{sg}{j}", skin, cm(st), {"fill": None}, rings=3, edge="f", lift_by=0.05)
    return s


if __name__ == "__main__":
    d = build().render("daruma", "だるま (daruma doll)", az=-12, el=8, ground=0.0, shade_at=-0.2, shadow_len=0.15)
    save(d, "daruma", png=sys.argv[1] if len(sys.argv) > 1 else None)
