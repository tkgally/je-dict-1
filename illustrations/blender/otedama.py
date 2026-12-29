"""お手玉 (otedama): small cloth bags filled with azuki beans or beads, used for juggling. Two
common shapes: a rounded bag pieced from four cloths of different patterns, and a round pouch
gathered and tied at the top. Each about 6 cm across."""
import math, sys
from bl import Scene, Vector, save, ellipsoid, move
import bmesh


def pieced(s, name, c, turn):
    """A soft bag of four pieces, roughly square seen from above and slumped on the bottom; the seams
    cross on top. Two opposite pieces are a check cloth, the other two a flower print."""
    cx, cy, cz = c
    rx, rz = 3.5, 2.6

    def shape(lon, lat, lift=0.0):
        """lon: degrees round from the first seam; lat: degrees up from the equator."""
        a, b = math.radians(lon), math.radians(lat)
        ca, sa = math.cos(a), math.sin(a)
        # corners stand out midway between the seams; the sides sag in at the seams
        sq = (ca ** 4 + sa ** 4) ** (-1 / 4)
        r = rx * max(0.0, math.cos(b)) ** 0.8 * (0.88 + 0.9 * (sq - 1))
        z = rz * math.sin(b)
        if z < 0:
            z *= 0.7
        w = math.radians(turn) + a
        return Vector((cx + (r + lift) * math.cos(w), cy + (r + lift) * math.sin(w), cz + z + lift * math.sin(b)))

    bm = bmesh.new()
    seg, rings = 96, 40
    bottom = bm.verts.new(shape(0, -90))
    top = bm.verts.new(shape(0, 90))
    V = [[bm.verts.new(shape(360 * i / seg, -90 + 180 * j / rings)) for i in range(seg)] for j in range(1, rings)]
    for i in range(seg):
        k = (i + 1) % seg
        bm.faces.new((bottom, V[0][k], V[0][i]))
        bm.faces.new((top, V[-1][i], V[-1][k]))
        for a, b in zip(V, V[1:]):
            bm.faces.new((a[i], a[k], b[k], b[i]))
    s._obj(name, bm, None)
    L = 0.08
    lines = [[tuple(shape(q, lat, L)) for lat in range(-20, 91, 3)] for q in (0, 90, 180, 270)]
    s.lines(name + "_seams", lines, "l")
    # a darker cloth on two opposite pieces, so that the four pieces read as patchwork
    for q in (0, 180):
        pm = bmesh.new()
        G = [[pm.verts.new(shape(q + lon, lat, 0.05)) for lon in range(1, 90, 4)] for lat in list(range(-30, 87, 4)) + [88]]
        for r0, r1 in zip(G, G[1:]):
            for i in range(len(r0) - 1):
                pm.faces.new((r0[i], r0[i + 1], r1[i + 1], r1[i]))
        s._obj(f"{name}_cloth{q}", pm, {"fill": "hx", "shade": False, "shadow": False, "outline": False, "inside": None})
    # small five-petal flowers on the other two
    flowers = []
    for q in (90, 270):
        for lon, lat in ((45, 60), (27, 32), (63, 32), (45, 7)):
            o = shape(q + lon, lat, L)
            nm = (shape(q + lon + 1, lat, L) - o).cross(shape(q + lon, lat + 1, L) - o).normalized()
            az, el = math.radians(-8), math.radians(38)
            toward = Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))
            if nm.dot(toward) < 0.5:          # a flower at the edge of the bag shows as a bump: leave it off
                continue
            e1 = (shape(q + lon + 1, lat, L) - o).normalized()
            e2 = (shape(q + lon, lat + 1, L) - o).normalized()
            ring = []
            for i in range(41):
                th = math.tau * i / 40
                rr = 0.5 * (0.6 + 0.4 * abs(math.sin(2.5 * th)))
                ring.append(tuple(o + (e1 * math.cos(th) + e2 * math.sin(th)) * rr))
            flowers.append(ring)
    s.lines(name + "_flowers", flowers, "d")


def pouch(s, name, c):
    """A round bag drawn shut with a thread: pleats run into the gathered mouth, a frill above."""
    cx, cy, cz = c
    radii = (3.3, 3.3, 2.7)
    s.ball(name, center=c, r=1.0, scale=radii, seg=96)
    surf = ellipsoid(c, radii)
    pleats = [[(u + 7 * math.sin((v - 40) / 14), v) for v in range(84, 34, -4)] for u in range(0, 360, 30)]
    s.surf_lines(name + "_pleats", surf, pleats, "d", lift_by=0.08)
    top = cz + radii[2]
    bm = bmesh.new()
    seg = 60
    levels = ((0.8, -0.35, 0.0), (0.6, 0.15, 0.0), (0.9, 0.55, 0.08), (1.15, 0.8, 0.16))
    R = [[bm.verts.new((cx + r * (1 + amp * math.sin(7 * math.tau * i / seg)) * math.cos(math.tau * i / seg),
                        cy + r * (1 + amp * math.sin(7 * math.tau * i / seg)) * math.sin(math.tau * i / seg),
                        top + z + amp * 0.4 * math.cos(5 * math.tau * i / seg))) for i in range(seg)]
         for r, z, amp in levels]
    for a, b in zip(R, R[1:]):
        for i in range(seg):
            bm.faces.new((a[i], a[(i + 1) % seg], b[(i + 1) % seg], b[i]))
    s._obj(name + "_frill", bm, None)
    s.lines(name + "_thread", [[(cx + 0.68 * math.cos(a / 20 * math.tau), cy + 0.68 * math.sin(a / 20 * math.tau), top + 0.05)
                                for a in range(21)]], "l")


def build():
    s = Scene()
    s.eps = 0.06
    pieced(s, "a", (-4.0, -1.2, 2.6), 20)
    pouch(s, "b", (3.9, -2.0, 2.7))
    pieced(s, "c", (1.0, 5.0, 2.6), 62)
    return s


if __name__ == "__main__":
    d = build().render("otedama", "お手玉 (otedama, juggling beanbags)", az=-8, el=38, ground=None, shade_at=0.02)
    save(d, "otedama", png=sys.argv[1] if len(sys.argv) > 1 else None)
