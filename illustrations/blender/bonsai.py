"""盆栽 (bonsai): a small pine with a bent trunk and flat pads of needles in a shallow oval pot."""
import math, random, sys
from bl import Scene, Vector, catmull, save, rot, move, Matrix


def trunk(s, name, pts, r0, r1):
    path = catmull(pts, per=10)
    n = len(path)
    s.tube(name, path, [r0 + (r1 - r0) * (i / (n - 1)) ** 0.8 for i in range(n)], seg=24, style={"shade": True})


def pad(s, name, c, rx, rz, seed):
    """A flat cloud of pine needles: a scalloped dome with little fans of needles on it."""
    cx, cy, cz = c
    ry = rx * 0.62
    parts = [s.ball(f"{name}_core", c, 1.0, scale=(rx * 0.78, ry * 0.8, rz * 0.8))]
    random.seed(seed)
    for i in range(11):
        a = 2 * math.pi * i / 11
        parts.append(s.ball(f"{name}_{i}", (cx + rx * 0.68 * math.cos(a), cy + ry * 0.68 * math.sin(a), cz + random.uniform(-0.1, 0.2) * rz),
                            1.0, scale=(rx * 0.34, rx * 0.3, rz * 0.62)))
    for i in range(5):
        a = 2 * math.pi * i / 5 + 0.4
        parts.append(s.ball(f"{name}_t{i}", (cx + rx * 0.35 * math.cos(a), cy + ry * 0.35 * math.sin(a), cz + rz * 0.45),
                            1.0, scale=(rx * 0.33, rx * 0.3, rz * 0.6)))
    s.blend(name, parts, voxel=0.14, smooth=3, style={"shade": False, "shadow": False})
    # needle fans on the side toward the viewer
    fans = []
    placed = []
    tries = 0
    while len(placed) < int(rx * rz * 2.6) and tries < 3000:
        tries += 1
        x, z = random.uniform(-0.82, 0.82), random.uniform(-0.25, 0.6)
        if x * x + z * z > 0.8 or any((x - a) ** 2 * rx * rx + (z - b) ** 2 * rz * rz < 0.75 for a, b in placed):
            continue
        placed.append((x, z))
        px, pz = cx + x * rx, cz + z * rz
        y = cy - ry - 0.6
        for ang in (30, 60, 90, 120, 150):
            t = math.radians(ang)
            fans.append([(px, y, pz - 0.2), (px + 0.62 * math.cos(t), y, pz - 0.2 + 0.62 * math.sin(t))])
    # needle tips breaking the outline, so the pad reads as pine and not as a cloud
    for i in range(int(rx * 5) + 1):
        a = math.pi * i / int(rx * 5)
        px, pz = cx + rx * 0.97 * math.cos(a), cz + rz * 0.72 * math.sin(a)
        for d in (-22, 0, 22):
            t = a + math.radians(d)
            fans.append([(px, cy - ry - 0.6, pz), (px + 0.55 * math.cos(t), cy - ry - 0.6, pz + 0.55 * math.sin(t))])
    s.lines(f"{name}_needles", fans)


def build():
    s = Scene()
    # pot: shallow oval with a lip and short feet
    M = Matrix.Diagonal((1.0, 0.62, 1.0, 1.0))
    s.lathe("pot", [(0, 0.6), (5.6, 0.6), (6.4, 1.2), (6.8, 2.6), (7.4, 2.8), (7.4, 3.25), (6.6, 3.25), (6.4, 2.85), (0, 2.85)], seg=128, M=M)
    for x in (-4.3, 4.3):
        s.box(f"foot{x}", (1.7, 2.6, 0.7), (x, -1.6, 0.3))
    # soil mound
    s.lathe("soil", [(6.35, 2.8), (4.0, 3.15), (0, 3.35)], seg=96, M=M, style={"shade": True})
    # moss and grit on the soil
    random.seed(7)
    grit = []
    while len(grit) < 70:
        x, y = random.uniform(-5.6, 5.6), random.uniform(-3.4, 2.4)
        if (x / 5.8) ** 2 + (y / 3.6) ** 2 > 1 or abs(x) < 1.6:
            continue
        r = math.hypot(x, y / 0.62)
        z = 3.45 - 0.55 * min(r / 6.35, 1)
        grit.append([(x - 0.22, y, z), (x, y, z + 0.22), (x + 0.22, y, z)])
    s.lines("grit", grit)
    # trunk: out of the soil, a bend to the left, then back up to the crown
    trunk(s, "trunk", [(1.2, 0, 3.0), (0.4, 0, 4.8), (-2.2, 0, 6.3), (-2.8, 0, 8.2), (-1.2, 0, 9.8), (0.6, 0, 11.2), (0.4, 0, 13.0)], 1.15, 0.35)
    # bark: short curved scales along the trunk
    for x, z in [(0.7, 4.3), (-0.3, 5.2), (-1.5, 5.9), (-2.4, 6.8), (-2.9, 7.7), (-2.4, 8.9), (-1.4, 9.7), (-0.2, 10.6), (0.5, 11.5)]:
        s.lines(f"bark{z}", [[(x - 0.45, -1.5, z + 0.1), (x - 0.05, -1.5, z - 0.2), (x + 0.3, -1.5, z + 0.05)]])
    for x in (-1, 1):
        trunk(s, f"root{x}", [(1.2, -0.2, 3.9), (1.2 + x * 0.9, -0.5, 3.3), (1.2 + x * 2.1, -0.8, 3.0)], 0.55, 0.15)
    trunk(s, "branch_r", [(-1.3, 0, 9.6), (1.4, 0, 9.0), (3.8, 0, 8.0), (5.8, 0, 7.8)], 0.85, 0.35)
    trunk(s, "branch_l", [(-2.6, 0, 8.6), (-4.0, 0, 9.6), (-5.0, 0, 10.0)], 0.72, 0.32)
    pad(s, "top", (0.3, 0, 13.7), 4.2, 1.7, 1)
    pad(s, "left", (-5.3, 0, 10.6), 3.0, 1.25, 2)
    pad(s, "right", (6.0, 0, 8.4), 3.6, 1.4, 3)
    return s


if __name__ == "__main__":
    d = build().render("bonsai", "盆栽 (bonsai)", az=0, el=12, ground=None, shade_at=0.15)
    save(d, "bonsai", png=sys.argv[1] if len(sys.argv) > 1 else None)
