"""下駄 (geta), Blender route."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, plane, circle2d

L, W, R = 11.5, 4.8, 1.6
BOARD, TOOTH = 2.0, 5.2


def plan():
    pts = []
    for cx, cy, a0 in ((W - R, L - R, 0), (-(W - R), L - R, 90), (-(W - R), -(L - R), 180), (W - R, -(L - R), 270)):
        for i in range(9):
            a = math.radians(a0 + 90 * i / 8)
            pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    return pts


def one(s, tag, M):
    for i, (y0, y1) in enumerate(((3.2, 5.6), (-8.2, -5.8))):
        s.box(f"tooth{tag}{i}", (2 * W - 0.5, y1 - y0, TOOTH), (0, (y0 + y1) / 2, TOOTH / 2), M=M)
    z = TOOTH + BOARD
    s.prism("board" + tag, plan(), TOOTH, z, M=M)
    top = plane(M @ Vector((0, 0, z + 0.03)), M.to_3x3() @ Vector((1, 0, 0)), M.to_3x3() @ Vector((0, 1, 0)))
    grain = []
    for x, wob in ((-3.1, 0.3), (-1.2, -0.25), (0.9, 0.22), (2.9, -0.3)):
        grain.append([top(x + wob * math.sin(y / 4.0 + x), y)[0] for y in [-11 + 0.5 * i for i in range(45)]])
    s.lines("grain" + tag, grain, "f")
    for side in (-1, 1):
        s.patch(f"hole{tag}{side}", [top(u, v)[0] for u, v in circle2d(side * 3.5, -2.3, 0.5, k=12)])
        path = []
        for i in range(17):
            t = i / 16
            yy = 7.0 - 9.3 * t
            path.append(M @ Vector((side * 3.5 * math.sin(t * math.pi / 2) ** 0.9, yy,
                                    z + 0.5 * (1 - t) + 2.5 * math.sin(math.pi * t) ** 0.8 - 0.3 * t)))
        s.tube(f"strap{tag}{side}", path, 0.62, seg=14)
    s.tube("post" + tag, [M @ Vector((0, 7.0, z - 0.2)), M @ Vector((0, 7.0, z + 0.9))], 0.45, seg=12)


def build():
    s = Scene()
    one(s, "L", move(-6.6, 0, 0) @ rot("Z", -10))
    one(s, "R", move(6.6, 0.8, 0) @ rot("Z", 8))
    return s


if __name__ == "__main__":
    d = build().render("geta-b", "下駄 (geta, wooden clogs)", az=-32, el=30, ground=0.0)
    save(d, "geta", png=sys.argv[1] if len(sys.argv) > 1 else None)
