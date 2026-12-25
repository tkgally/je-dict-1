"""尺八 (shakuhachi): an end-blown flute of thick-walled bamboo, about 55 cm, with a slant-cut
mouthpiece at the top, four finger holes in front, raised nodes, and a root end that swells and
curves forward. References: SOURCES.md (尺八)."""
import math, sys
from bl import Scene, Vector, catmull, save


def radius(z):
    """Outer radius along the pipe; z from the root end (0) to the mouthpiece."""
    pts = [(0, 3.3), (0.8, 4.1), (2.5, 3.8), (5, 2.8), (10, 2.3), (25, 2.05), (54, 2.0)]
    for (a, r0), (b, r1) in zip(pts, pts[1:]):
        if a <= z <= b:
            return r0 + (r1 - r0) * (z - a) / (b - a)
    return 2.0


def bend(z):
    """The root end turns forward (toward -y)."""
    return -4.2 * max(0.0, 1 - z / 14.0) ** 2


def centre(z):
    return Vector((0, bend(z), z))


def build():
    s = Scene()
    zs = [54 * i / 90 for i in range(91)]
    s.tube("pipe", [tuple(centre(z)) for z in zs], [radius(z) for z in zs], seg=64, caps=False,
           style={"shadow": False})
    # nodes: thin raised rings
    for k, z in enumerate((3.0, 6.0, 9.5, 24.7, 39.0, 47.0)):
        r = radius(z)
        path = [tuple(centre(z - 0.35)), tuple(centre(z)), tuple(centre(z + 0.35))]
        s.tube(f"node{k}", path, [r + 0.02, r + 0.2, r + 0.02], seg=64, caps=False, style={"shadow": False})

    def surf(u, v):
        a = math.radians(u)
        n = Vector((math.cos(a), math.sin(a), 0))
        return (tuple(centre(v) + n * radius(v)), tuple(n))

    # four finger holes down the front
    for k, z in enumerate((15.5, 20.7, 29.0, 34.2)):
        out = [(270 + math.degrees(0.8 * math.cos(t) / radius(z)), z + 0.85 * math.sin(t))
               for t in [i * 2 * math.pi / 24 for i in range(24)]]
        s.surf_patch(f"hole{k}", surf, out, lift_by=0.08)
    # mouthpiece: the top is cut obliquely down toward the front, with the dark bore showing
    n = 64
    rim_o, rim_i = [], []
    for i in range(n + 1):
        a = 2 * math.pi * i / n
        x, y = math.cos(a), math.sin(a)
        z = 56.0 + 1.9 * min(0.0, y + 0.3)     # flat at the back, cut obliquely away in front
        rim_o.append((2.0 * x, 2.0 * y, z))
        rim_i.append((1.25 * x, 1.25 * y, z + 0.02))
    import bmesh
    for name, lo, hi, st in (
            ("lip_wall", [(p[0], p[1], 54.0) for p in rim_o], rim_o, {"shadow": False}),
            ("lip_face", rim_o, rim_i, {"shadow": False, "shade": False}),
            ("lip_bore", rim_i, [(p[0], p[1], 53.0) for p in rim_i], {"shadow": False, "fill": "k", "shade": False})):
        bm = bmesh.new()
        A = [bm.verts.new(p) for p in lo[:-1]]
        B = [bm.verts.new(p) for p in hi[:-1]]
        for i in range(n):
            j = (i + 1) % n
            bm.faces.new((A[i], A[j], B[j], B[i]))
        s._obj(name, bm, st, None, smooth=False)
    # the inlay set into the blowing edge (utaguchi), a small dark wedge at the front of the cut
    s.surf_patch("inlay", surf, [(244, 54.6), (270, 54.75), (296, 54.6), (282, 52.6), (258, 52.6)], lift_by=0.09)
    return s


if __name__ == "__main__":
    d = build().render("shakuhachi", "尺八 (shakuhachi, bamboo flute)", az=40, el=16, ground=None,
                       canvas="tall", shade_at=0.05, margin=14)
    save(d, "shakuhachi", png=sys.argv[1] if len(sys.argv) > 1 else None)
