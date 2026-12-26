"""炬燵 (kotatsu): a low square table with a quilt spread between the frame and the tabletop, the
quilt falling to the floor in soft folds, and a basket of mandarin oranges on top."""
import math, sys
from bl import Scene, Vector, catmull, save
import bmesh

TOP = 36.0


def ring(half, rad, n=25):
    """A rounded square of half-width half, sampled evenly: n points per side."""
    out = []
    for side in range(4):
        a = side * math.pi / 2
        for k in range(n):
            t = -1 + 2 * k / n
            x, y = t, -1.0
            # pull corners in to round them
            r = half
            c = 1.0 - rad * max(0.0, abs(t) - 0.6) / 0.4 * max(0.0, abs(t) - 0.6) / 0.4
            px, py = x * r * c, y * r * c
            out.append((px * math.cos(a) - py * math.sin(a), px * math.sin(a) + py * math.cos(a)))
    return out


def quilt(s):
    bm = bmesh.new()
    levels = [(TOP, 30.0, 0.0), (TOP - 3, 32.0, 0.1), (TOP - 12, 34.5, 0.45), (TOP - 22, 37.0, 0.8),
              (TOP - 30, 41.0, 1.0), (3.5, 48.0, 1.0), (0.6, 55.0, 0.9)]
    rows = []
    dense = catmull([(z, h, f) for z, h, f in levels], per=5)
    for z, half, fold in dense:
        pts = ring(half, 0.07)
        m = len(pts)
        row = []
        for i, (x, y) in enumerate(pts):
            u = i / m * 2 * math.pi
            w = fold * (2.3 * math.sin(11 * u + 0.6) + 1.3 * math.sin(19 * u + 2.0))
            d = Vector((x, y, 0)).normalized()
            row.append(bm.verts.new((x + d.x * w, y + d.y * w, max(0.2, z))))
        rows.append(row)
    for a, b in zip(rows, rows[1:]):
        m = len(a)
        for i in range(m):
            bm.faces.new((a[i], a[(i + 1) % m], b[(i + 1) % m], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    rows_hem = [v.co.copy() for v in rows[-1]]
    # creases where the cloth gathers, falling from below the tabletop toward the floor
    creases = []
    m = len(rows[0])
    n0 = len(rows)
    for side in range(4):
        for k, (lo, hi) in zip((5, 9, 13, 18, 21), ((0.25, 0.9), (0.45, 1.0), (0.2, 0.7), (0.4, 0.95), (0.3, 0.8))):
            i = side * m // 4 + k * m // 4 // 25
            line = []
            for j in range(int(lo * (n0 - 1)), int(hi * (n0 - 1)) + 1):
                v = rows[j][i % m].co.copy()
                d = Vector((v.x, v.y, 0)).normalized()
                line.append(tuple(v + d * 0.9 + Vector((0, 0, 0.5))))
            creases.append(line)
    s._obj("quilt", bm, {"shade": False}, None, smooth=True)
    s.lines("creases", creases, weight="d")
    # the thick padded edge of the quilt, lying on the floor
    hem = [tuple(c + Vector((0, 0, 1.6))) for c in rows_hem]
    s.tube("hem", hem + hem[:1], 2.1, seg=12, caps=False, style={"shadow": False, "contour": "d"})


def build():
    s = Scene()
    s.eps = 0.15
    quilt(s)
    s.box("top", (68, 68, 4.0), (0, 0, TOP + 2.1))
    s.box("edge", (66, 66, 0.8), (0, 0, TOP + 0.3), style={"fill": "k", "shadow": False})
    z = TOP + 4.1
    s.lathe("bowl", [(0, z), (8.5, z), (12.5, z + 4.0), (13.0, z + 5.0), (11.8, z + 5.0), (8.0, z + 1.5),
                     (0, z + 1.5)], seg=96)
    fruit = [(-5.6, -3.0, 6.2), (5.6, -3.2, 6.2), (0.3, 5.4, 6.2), (0.0, -0.6, 11.4)]
    for i, (x, y, dz) in enumerate(fruit):
        s.ball(f"mikan{i}", (x, y, z + dz), 5.6, scale=(1, 1, 0.82), seg=48, style={"shadow": False})
        top = Vector((x, y - 1.0, z + dz + 5.6 * 0.82 + 0.3))
        star = []
        for k in range(10):
            a = k / 10 * 2 * math.pi
            r = 2.4 if k % 2 == 0 else 1.0
            star.append(tuple(top + Vector((r * math.cos(a), r * math.sin(a), 0.05))))
        s.ball(f"stem{i}", tuple(top), 1.3, scale=(1, 1, 0.5), seg=16, style={"fill": "k", "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("kotatsu", "炬燵 (kotatsu, heated table)", az=28, el=27, ground=0.0, shadow_len=0.15)
    save(d, "kotatsu", png=sys.argv[1] if len(sys.argv) > 1 else None)
