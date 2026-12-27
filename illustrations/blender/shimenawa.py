"""注連縄 (shimenawa): a sacred rope of twisted rice straw, thick in the middle and tapering to both
ends, hung across with four zigzag paper streamers (紙垂) and straw tassels between them."""
import math, sys
from bl import Scene, save

L = 100.0


def centre(t):                      # t in [0,1] along the rope; a gentle sag
    x = -L / 2 + L * t
    return x, 0.0, 60.0 - 9.0 * math.sin(math.pi * t)


def thick(t):                       # thick middle, thin ends
    return 1.0 + 4.6 * math.sin(math.pi * t) ** 0.9


def build():
    s = Scene()
    N = 220
    for k in range(3):              # three strands twisted together
        path, rad = [], []
        for i in range(N + 1):
            t = i / N
            x, y, z = centre(t)
            r = thick(t)
            a = 2 * math.pi * (6.5 * t + k / 3)
            path.append((x, y + 0.52 * r * math.cos(a), z + 0.52 * r * math.sin(a)))
            rad.append(0.62 * r)
        s.tube(f"strand{k}", path, rad, seg=28)
    for end, t in ((-1, 0.0), (1, 1.0)):     # the cords the rope hangs by
        x, y, z = centre(t)
        s.tube(f"hang{end}", [(x - end * 0.5, y, z), (x + end * 3.0, y, z + 5.0), (x + end * 5.0, y, z + 15.0)], 0.55)
    for n, t in enumerate((0.2, 0.4, 0.6, 0.8)):       # paper streamers
        x, y, z = centre(t)
        top = z - thick(t) * 0.9
        yy = -thick(t) - 0.6
        w, h = 4.4, 6.2
        pts = [(x - 1.2, top + 3.0), (x + 1.2, top + 3.0), (x + 1.2, top - h)]
        right = [(x + 1.2, top - h), (x + 1.2 + w, top - h), (x + 1.2 + w, top - 2 * h), (x + 1.2 + 2 * w, top - 2 * h),
                 (x + 1.2 + 2 * w, top - 3 * h), (x + 1.2 + w, top - 3 * h), (x + 1.2 + w, top - 2.0 * h - 2.2),
                 (x + 1.2, top - 2.0 * h - 2.2)]
        poly = [(x - 2.6, top + 1.0), (x + 1.0, top + 1.0), (x + 1.0, top - h), (x + 4.6, top - h),
                (x + 4.6, top - 2 * h), (x + 8.2, top - 2 * h), (x + 8.2, top - 3 * h - 1.5),
                (x + 3.4, top - 3 * h - 1.5), (x + 3.4, top - 2 * h - 2.6), (x - 0.2, top - 2 * h - 2.6),
                (x - 0.2, top - h - 2.6), (x - 2.6, top - h - 2.6)]
        sh = 2.0
        poly = [(px - sh, pz) for px, pz in poly]
        import bmesh
        bm = bmesh.new()
        a = [bm.verts.new((px, yy, pz)) for px, pz in poly]
        b = [bm.verts.new((px, yy + 0.25, pz)) for px, pz in poly]
        bm.faces.new(a)
        bm.faces.new(list(reversed(b)))
        for i in range(len(poly)):
            j = (i + 1) % len(poly)
            bm.faces.new((a[j], a[i], b[i], b[j]))
        s._obj(f"shide{n}", bm, {"shade": False}, smooth=False)
    for n, t in enumerate((0.3, 0.5, 0.7)):            # straw tassels
        x, y, z = centre(t)
        top = z - thick(t) * 0.7
        yy = -thick(t) * 0.6 - 0.8
        s.tube(f"tie{n}", [(x, yy, top - 0.5), (x, yy, top - 4.5)], 0.7)
        s.tube(f"knot{n}", [(x - 1.3, yy, top - 4.8), (x + 1.3, yy, top - 4.8)], 0.55)
        ends = (-3.6, -2.4, -1.2, 0.0, 1.2, 2.4, 3.6)        # loose straw, spreading
        s.lines(f"straw{n}", [[(x + dx * 0.15, yy - 0.8, top - 5.4), (x + dx, yy - 0.8, top - 17 - (k % 3) * 1.3)]
                              for k, dx in enumerate(ends)], "d")
    return s


if __name__ == "__main__":
    d = build().render("shimenawa", "注連縄 (shimenawa, sacred rope)", az=0, el=6, ground=None,
                       shade_at=0.05, light=(-0.4, 0.6, -0.6))
    save(d, "shimenawa", png=sys.argv[1] if len(sys.argv) > 1 else None)
