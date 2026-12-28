"""兜 (kabuto): a samurai helmet as it is displayed for 端午の節句: a ribbed bowl, a brim, a tiered
neck guard with turned-back side flaps, and a pair of tall flat horns (鍬形) with a disc between."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, bmesh


def band(s, name, r0, r1, z0, z1, a0, a1, th=0.28, k=72, sy=1.0):
    """One tier of the neck guard: a sloping strip from radius r0 at z0 down to r1 at z1, running
    from angle a0 to a1 (degrees; 270 is the front)."""
    bm = bmesh.new()
    rows = []
    for i in range(k + 1):
        a = math.radians(a0 + (a1 - a0) * i / k)
        c, sn = math.cos(a), math.sin(a) * sy
        rows.append([bm.verts.new((r0 * c, r0 * sn, z0)), bm.verts.new((r1 * c, r1 * sn, z1)),
                     bm.verts.new(((r1 - th) * c, (r1 - th) * sn, z1 - th)),
                     bm.verts.new(((r0 - th) * c, (r0 - th) * sn, z0 - th))])
    for p, q in zip(rows, rows[1:]):
        for j in range(4):
            bm.faces.new((p[j], p[(j + 1) % 4], q[(j + 1) % 4], q[j]))
    bm.faces.new(rows[0][::-1])
    bm.faces.new(rows[-1])
    return s._obj(name, bm, None, None, smooth=False)


def build():
    s = Scene()
    s.eps = 0.06
    # bowl
    wall = catmull([(5.0, 4.0), (5.0, 5.4), (4.55, 7.1), (3.4, 8.4), (1.7, 9.1), (0.9, 9.2)], per=10)
    s.lathe("bowl", [(0, 3.9)] + wall + [(0.9, 9.45), (0.5, 9.5), (0, 9.3)], seg=128, style={"shade": False})
    def dome(u, v):
        for (r0, z0), (r1, z1) in zip(wall, wall[1:]):
            if z0 <= v <= z1:
                t = (v - z0) / (z1 - z0 or 1)
                r = r0 + (r1 - r0) * t
                nr, nz = (z1 - z0), (r0 - r1)
                break
        else:
            r, nr, nz = wall[-1][0], 0.4, 1.0
        a = math.radians(u)
        return (r * math.cos(a), r * math.sin(a), v), (nr * math.cos(a), nr * math.sin(a), nz)
    zs = [4.35 + i * (9.0 - 4.35) / 24 for i in range(25)]
    s.surf_lines("ribs", dome, [[(u, z) for z in zs] for u in range(0, 360, 24)])
    s.surf_lines("rim", dome, [[(u, 4.5) for u in range(0, 361, 4)]])
    # neck guard: three flaring tiers, open at the front
    for i, (r0, r1, z0, z1) in enumerate([(5.0, 6.6, 4.4, 3.0), (6.2, 7.9, 3.2, 1.7), (7.4, 9.1, 1.9, 0.4), (8.6, 10.3, 0.6, -0.9)]):
        band(s, f"tier{i}", r0, r1, z0, z1, -55 - i * 2, 235 + i * 2)
        # lacing: short upright stitches along each tier
        for a in range(-40, 225, 9):
            c, sn = math.cos(math.radians(a)), math.sin(math.radians(a))
            p = lambda t: ((r0 + (r1 - r0) * t + 0.08) * c, (r0 + (r1 - r0) * t + 0.08) * sn, z0 + (z1 - z0) * t + 0.08)
            s.lines(f"lace{i}_{a}", [[p(0.3), p(0.75)]])
    # visor over the brow
    band(s, "visor", 4.9, 6.8, 4.6, 3.0, 228, 312, th=0.45)
    # turned-back flaps at the front ends of the neck guard
    for side in (-1, 1):
        plate = catmull([(4.6, 1.4), (6.4, 1.3), (8.4, 2.3), (8.9, 4.4), (8.3, 5.7), (6.9, 5.2), (5.4, 4.6), (4.7, 3.6), (4.6, 1.4)], per=8)[:-1]
        pts = [(side * x, z) for x, z in plate]
        if side < 0:
            pts = pts[::-1]
        s.prism(f"flap{side}", pts, 3.0, 3.35, M=rot("X", 90))
        # a row of rivets and an inner border, as on the leather-covered flaps
        cx, cz = sum(x for x, z in pts) / len(pts), sum(z for x, z in pts) / len(pts)
        inner = [(cx + (x - cx) * 0.68, -3.42, cz + (z - cz) * 0.68) for x, z in pts]
        s.lines(f"border{side}", [inner + [inner[0]]])
        for k in (0,):
            x0, z0 = cx + k * 0.7 * side, cz + k * 0.25
            s.lines(f"stud{side}_{k}", [[(x0 - 0.55, -3.43, z0), (x0, -3.43, z0 + 0.55), (x0 + 0.55, -3.43, z0),
                                         (x0, -3.43, z0 - 0.55), (x0 - 0.55, -3.43, z0)]])
    # chin cords, tied in a bow just below the brim
    for side in (-1, 1):
        s.tube(f"cord{side}", catmull([(side * 4.9, -2.2, 4.3), (side * 3.0, -5.0, 2.4), (0, -5.9, 1.9)], per=10), 0.2, seg=12)
        s.tube(f"loop{side}", catmull([(0, -6.0, 1.9), (side * 1.5, -6.0, 2.4), (side * 1.8, -6.0, 1.6), (0, -6.1, 1.8)], per=10), 0.2, seg=12)
        s.tube(f"end{side}", catmull([(0, -6.1, 1.8), (side * 0.7, -6.2, 0.8), (side * 1.0, -6.2, -0.2)], per=10), 0.2, seg=12)
    s.ball("knot", (0, -6.2, 1.9), 0.42)
    # horns: two tall flat blades with forked tips
    for side in (-1, 1):
        outline = catmull([(0.5, 5.7), (2.4, 6.5), (3.9, 8.3), (4.5, 10.8), (4.6, 13.4)], per=8) \
            + [(5.6, 14.9), (5.8, 13.2)] + [(6.5, 14.2)] \
            + catmull([(6.4, 12.6), (6.0, 9.8), (4.9, 7.3), (3.0, 5.6), (0.5, 4.9)], per=8)
        pts = [(side * x, z) for x, z in outline]
        if side > 0:
            pts = pts[::-1]
        s.prism(f"horn{side}", pts, 5.35, 5.65, M=rot("X", 90))
    mount = [(-2.6, 4.3), (2.6, 4.3), (1.8, 5.3), (1.4, 6.2), (-1.4, 6.2), (-1.8, 5.3)]
    s.prism("mount", mount, 5.62, 5.8, M=rot("X", 90))
    for x in (-1.6, 0.0, 1.6):
        s.lines(f"rivet{x}", [[(x + 0.22 * math.cos(t), -5.85, 4.72 + 0.22 * math.sin(t)) for t in [i * math.pi / 8 for i in range(17)]]])
    disc = [(1.55 * math.cos(t), 6.0 + 1.55 * math.sin(t)) for t in [i * math.pi / 24 for i in range(48)]]
    s.prism("disc", disc, 5.85, 6.25, M=rot("X", 90))
    s.lines("disc_ring", [[(1.05 * math.cos(t), -6.32, 6.0 + 1.05 * math.sin(t)) for t in [i * math.pi / 20 for i in range(41)]]])
    return s


if __name__ == "__main__":
    d = build().render("kabuto", "兜 (kabuto, samurai helmet)", az=0, el=24, ground=None, shade_at=0.2)
    save(d, "kabuto", png=sys.argv[1] if len(sys.argv) > 1 else None)
