"""巾着 (kinchaku): a cloth drawstring pouch with a gathered, frilled mouth, a cord round the neck
ending in two knots, and a printed pattern. References: SOURCES.md (kinchaku)."""
import math, sys
from bl import Scene, save, catmull, Vector
import bmesh

# (radius, height, pleat depth): the bag from the base up to the frill, then back down inside
PROFILE = [(0.0, 0.0, 0), (4.6, 0.1, 0), (6.6, 1.4, .01), (7.0, 3.4, .02), (6.2, 6.0, .04), (4.4, 8.4, .08),
           (2.5, 10.0, .13), (2.3, 10.6, .12), (3.2, 11.8, .15), (4.5, 13.2, .17), (4.1, 13.1, .17),
           (2.0, 10.9, .10), (0.0, 10.6, 0)]
FLAT = 0.72          # the bag is a little flattened front to back
FOLDS = 11


def radius(r, amp, a):
    return r * (1 + amp * math.cos(FOLDS * a))


def build():
    s = Scene()
    seg = 176
    bm = bmesh.new()
    rings = []
    smooth = [PROFILE[0]] + [tuple(p) for p in catmull(PROFILE[1:8], per=6)] + PROFILE[8:]
    for r, z, amp in smooth:
        if r <= 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            rings.append([bm.verts.new((radius(r, amp, t) * math.cos(t), FLAT * radius(r, amp, t) * math.sin(t), z))
                          for t in (2 * math.pi * i / seg for i in range(seg))])
    for a, b in zip(rings, rings[1:]):
        for i in range(seg):
            j = (i + 1) % seg
            if len(a) == 1:
                bm.faces.new((a[0], b[j], b[i]))
            elif len(b) == 1:
                bm.faces.new((a[i], a[j], b[0]))
            else:
                bm.faces.new((a[i], a[j], b[j], b[i]))
    s._obj("bag", bm, None)
    body = smooth[1:-5]

    def surf(u, v):
        """u: degrees round the bag, v: height."""
        for (r0, z0, a0), (r1, z1, a1) in zip(body, body[1:]):
            if z0 <= v <= z1:
                break
        f = (v - z0) / (z1 - z0)
        t = math.radians(u)
        r = radius(r0 + (r1 - r0) * f, a0 + (a1 - a0) * f, t)
        nz = -(r1 - r0) / (z1 - z0)
        return (r * math.cos(t), FLAT * r * math.sin(t), v), (math.cos(t), math.sin(t) / FLAT, nz)

    # creases running down from the gathered neck, in the valleys of the folds
    creases = []
    for k in range(FOLDS):
        u = 360 * (k + .5) / FOLDS
        if 205 < u < 335:
            low = 6.6 if k % 2 else 5.4
            creases.append([(u, low + (10.0 - low) * i / 12) for i in range(13)])
    s.surf_lines("creases", surf, creases, "d", lift_by=.06)

    # a print of five-petalled blossoms covering the lower half
    flowers = []
    for u, v in [(204, 3.6), (228, 1.9), (246, 4.6), (272, 2.3), (293, 4.9), (312, 2.0), (258, 1.3),
                 (262, 6.6), (222, 6.0), (320, 6.4)]:
        cm = math.degrees(1 / max(3.5, 6.8))
        pts = []
        for i in range(61):
            a = 2 * math.pi * i / 60
            q = .72 * (1 - .32 * (1 - abs(math.cos(2.5 * a))) )
            pts.append((u + q * math.cos(a) * cm, v + q * math.sin(a)))
        flowers.append(pts)
        flowers.append([(u + .15 * math.cos(a) * cm, v + .15 * math.sin(a))
                        for a in (2 * math.pi * i / 12 for i in range(13))])
    s.surf_lines("flowers", surf, flowers, "d", lift_by=.08)

    # the cord: round the neck, then a bow knot in front with two hanging ends
    ring = [(2.75 * math.cos(a), 2.75 * FLAT * math.sin(a), 10.3 + .1 * math.sin(2 * a))
            for a in (2 * math.pi * i / 72 for i in range(73))]
    s.tube("cord_ring", ring, .28, caps=False)
    front = -2.2
    s.ball("knot", (0, front - .25, 10.3), .62, scale=(1.1, .8, .9))
    for side in (-1, 1):
        loop = catmull([(0, front - .4, 10.4), (side * 1.9, front - 1.0, 11.0), (side * 2.9, front - 1.2, 10.1),
                        (side * 1.9, front - 1.3, 9.5), (side * .2, front - .6, 10.1)], per=10)
        s.tube(f"bow{side}", loop, .25)
        end = catmull([(side * .2, front - .6, 10.0), (side * 1.0, -4.2, 8.4), (side * 1.3, -5.3, 6.4),
                       (side * 1.9, -5.6, 4.9)], per=10)
        s.tube(f"end{side}", end, .25)
        x, y, z = end[-1]
        s.ball(f"tip{side}", (x, y, z - .15), .5, scale=(1, 1, 1.1))
        s.lines(f"tassel{side}", [[(x + d * .3, y - .1, z - .5), (x + d * .55, y - .1, z - 1.6)]
                                  for d in (-1, -.35, .35, 1)], "d")
    return s


if __name__ == "__main__":
    d = build().render("kinchaku", "巾着 (kinchaku, drawstring pouch)", az=0, el=16, ground=None, canvas="square",
                       shade_at=-0.3, shadow_len=0.08, margin=14)
    save(d, "kinchaku", png=sys.argv[1] if len(sys.argv) > 1 else None)
