"""座布団 (zabuton): a square floor cushion about 55 cm across, plump toward the edges' middles, pinched
in at the centre where a tuft of thread holds the filling, with a small tassel at each corner."""
import math, sys
from bl import Scene, save
import bmesh                            # after bl, which imports bpy

A = 27.5                                # half width
TOPH, BOTH = 7.5, 2.0                   # rise of the top and of the underside from the seam
SEAM = 2.6                              # height of the seam above the floor


def outline(u, v):                      # u, v in -1..1; sides drawn in a little between the corners
    pinch_x = 1.0 - 0.07 * (1 - v * v)
    pinch_y = 1.0 - 0.07 * (1 - u * u)
    return A * u * pinch_x, A * v * pinch_y


EDGE = 6.5                              # thickness of the padded side at the edge


def rise(u, v):
    edge = max(0.0, (1 - abs(u) ** 6) * (1 - abs(v) ** 6)) ** 0.45
    d = math.hypot(u, v)
    return edge * (1.0 - 0.62 * math.exp(-(d / 0.3) ** 2))


def top(u, v):
    x, y = outline(u, v)
    return (x, y, SEAM + EDGE + TOPH * rise(u, v))


def build():
    s = Scene()
    s.eps = 0.12
    n = 96
    bm = bmesh.new()
    grid = [-math.cos(math.pi * i / n) for i in range(n + 1)]
    hi, lo = {}, {}
    for i, u in enumerate(grid):
        for j, v in enumerate(grid):
            x, y = outline(u, v)
            hi[i, j] = bm.verts.new(top(u, v))
            if i in (0, n) or j in (0, n):
                lo[i, j] = bm.verts.new((x, y, SEAM))
            else:
                lo[i, j] = bm.verts.new((x, y, SEAM - BOTH * max(0.0, (1 - abs(u) ** 4) * (1 - abs(v) ** 4)) ** 0.5))
    for i in range(n):
        for j in range(n):
            bm.faces.new((hi[i, j], hi[i + 1, j], hi[i + 1, j + 1], hi[i, j + 1]))
            bm.faces.new((lo[i, j], lo[i, j + 1], lo[i + 1, j + 1], lo[i + 1, j]))
    border = [(i, 0) for i in range(n)] + [(n, j) for j in range(n)] + [(i, n) for i in range(n, 0, -1)] + [(0, j) for j in range(n, 0, -1)]
    # the padded side bulges outward in a smooth round
    R = 8
    rings = [{k: lo[k] for k in border}]
    for r in range(1, R):
        t = r / R
        g = 1.0 + 0.06 * math.sin(math.pi * t)
        rings.append({k: bm.verts.new((hi[k].co.x * g, hi[k].co.y * g, SEAM + EDGE * t)) for k in border})
    rings.append({k: hi[k] for k in border})
    for r0, r1 in zip(rings, rings[1:]):
        for a, b in zip(border, border[1:] + border[:1]):
            bm.faces.new((r0[a], r0[b], r1[b], r1[a]))
    s._obj("cushion", bm, None, None, smooth=True)
    # the seam piping round the edge
    ring = []
    for k in range(4):
        for i in range(n):
            t = grid[i]
            u, v = [(t, -1), (1, t), (-t, 1), (-1, -t)][k]
            x, y = outline(u, v)
            ring.append((x * 1.062, y * 1.062, SEAM + EDGE * 0.5))
    s.lines("seam", [ring + [ring[0]]], weight="d")
    # tuft: two crossed stitches of thread at the bottom of the dimple
    zc = SEAM + EDGE + TOPH * rise(0, 0)
    for k, ang in enumerate((40, 130)):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        s.tube(f"tuft{k}", [(-2.8 * c, -2.8 * sn, zc + 1.1), (0, 0, zc + 0.9), (2.8 * c, 2.8 * sn, zc + 1.1)], 0.3,
               style={"fill": "k", "shadow": False})
    # creases running toward the tuft
    lines = []
    for ang in (45, 135, 225, 315):
        c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        lines.append([top(c * t, sn * t) for t in [0.11 + 0.03 * i for i in range(12)]])
    s.lines("crease", [[(x, y, z + 0.3) for x, y, z in pl] for pl in lines], weight="d")
    # corner tassels: a bunch of strands at each corner, the far ones lifted so they show
    for k, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
        x, y = outline(sx, sy)
        hz = SEAM + EDGE * 0.7
        far = 2.0 if sy > 0 else 0.0
        for m, spread in enumerate((-28, -10, 10, 28)):
            ang = math.atan2(sy, sx) + math.radians(spread)
            s.lines(f"tas{k}{m}", [[(x, y, hz), (x + 2.8 * math.cos(ang), y + 2.8 * math.sin(ang), hz + far * 0.4),
                                    (x + 5.4 * math.cos(ang), y + 5.4 * math.sin(ang), hz - 3.5 + far)]], weight="d")
    return s


if __name__ == "__main__":
    d = build().render("zabuton", "座布団 (zabuton, floor cushion)", az=-24, el=34, ground=None, shade_at=-0.12, light=(-0.55, 0.6, -0.55), crease=100)
    save(d, "zabuton", png=sys.argv[1] if len(sys.argv) > 1 else None)
