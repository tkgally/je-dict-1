"""樽 (taru): a sake cask as seen at shrines and celebrations (こもだる), about 30 cm across, wrapped
in woven straw matting with 酒 brushed on the front, bound round with thin cord and carried by a
thick straw rope that runs down the sides and crosses on the flat top. References: SOURCES.md (taru)."""
import math, sys
from bl import Scene, save, catmull, glyphs

prof = [(0, 0.0), (12.6, 0.0), (14.4, 2.2), (15.0, 6.0), (15.2, 22.0), (15.0, 26.6), (13.8, 29.6),
        (11.0, 30.6), (0, 30.9)]


def r_at(z):
    pts = prof[1:-1]
    for (r0, z0), (r1, z1) in zip(pts, pts[1:]):
        if z0 <= z <= z1:
            return r0 + (r1 - r0) * ((z - z0) / (z1 - z0) if z1 > z0 else 0)
    return pts[-1][0]


def surf(u, v):
    r = r_at(v)
    a = math.radians(u)
    return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), 0))


def build(U0):
    s = Scene()
    s.lathe("cask", prof, seg=120)
    # two thin cords bound round the matting
    for k, z in enumerate((5.6, 23.2)):
        r = r_at(z) + 0.15
        ring = [(r * math.cos(2 * math.pi * i / 90), r * math.sin(2 * math.pi * i / 90), z) for i in range(91)]
        s.tube(f"cord{k}", ring, 0.28, seg=10, caps=False)
    # carrying ropes: up each side and across the top
    for k, ang in enumerate((U0 - 72, U0 + 72)):
        a = math.radians(ang)
        half = [(r_at(z) + 0.55, z) for z in (0.9, 3.0, 6.0, 12.0, 18.0, 23.0, 26.6, 28.4)] + [(13.9, 30.0), (10.8, 31.15), (6.0, 31.35), (0.0, 31.45)]
        other = math.radians(ang + 180)
        path = [(r * math.cos(a), r * math.sin(a), z) for r, z in half]
        path += [(r * math.cos(other), r * math.sin(other), z) for r, z in half[-2::-1]]
        path = catmull(path, per=8)
        s.tube(f"rope{k}", path, 0.95, seg=16)
        # twist marks on the rope
        marks = []
        for i in range(4, len(path) - 4, 3):
            x, y, z = path[i]
            x2, y2, z2 = path[i + 3]
            rr = math.hypot(x, y) or 1.0
            ox, oy = (x / rr, y / rr) if z < 29 else (0.0, 0.0)
            oz = 0.0 if z < 29 else 1.0
            tx, ty = -math.sin(a), math.cos(a)
            marks.append([(x + ox * 1.02 + tx * 0.75, y + oy * 1.02 + ty * 0.75, z + oz * 1.02),
                          (x + ox * 1.02, y + oy * 1.02, z + oz * 1.02 + (0.5 if z < 29 else 0.02)),
                          (x2 + ox * 1.02 - tx * 0.75, y2 + oy * 1.02 - ty * 0.75, z2 + oz * 1.02)])
        s.lines(f"twist{k}", marks, "f")

    def cm(x, z):
        return U0 + math.degrees(x / r_at(z)), z

    # the brushed character
    s.surf_shapes("sake", lambda x, z: surf(*cm(x, z)), [[(x, 14.0 + y) for x, y in pl] for pl in glyphs("酒", 12.5)],
                  None, edge=None, lift_by=0.3, step=0.25)
    # the painted band near the top
    band = []
    for z in (25.2, 26.4):
        band.append([(U0 - 52 + 104 * i / 60, z) for i in range(61)])
    s.surf_lines("band", surf, band, weight="d", lift_by=0.08)
    zig = [(U0 - 52 + 104 * i / 26, 25.4 if i % 2 == 0 else 26.2) for i in range(27)]
    s.surf_lines("zig", surf, [zig], weight="f", lift_by=0.08)
    # loose straw ends below the bottom cord
    fr = []
    for i in range(72):
        u = 360 * i / 72
        fr.append([(u, 2.4), (u + 1.5, 4.6)])
    s.surf_lines("straw", surf, fr, weight="f", lift_by=0.08)
    return s


if __name__ == "__main__":
    U0 = float(sys.argv[2]) if len(sys.argv) > 2 else 262.0
    d = build(U0).render("taru", "樽 (taru, sake cask)", az=-8, el=24, ground=None, shade_at=0.05, margin=14)
    save(d, "taru", png=sys.argv[1] if len(sys.argv) > 1 else None)
