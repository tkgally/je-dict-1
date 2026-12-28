"""草鞋 (waraji): straw sandals. A long oval sole of straw woven across two warp cords, a thick
straw rim, a loop at each side and at the heel, and cords that run from the toe through the loops
to tie round the ankle. Shown as a pair. References: SOURCES.md (waraji)."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

L, W, T = 24.0, 10.0, 1.4


def oval(grow=0.0, k=96):
    pts = []
    for i in range(k):
        a = 2 * math.pi * i / k
        c, sn = math.cos(a), math.sin(a)
        x = (W / 2 + grow) * (abs(c) ** 0.6) * (1 if c >= 0 else -1) * (1.0 + 0.07 * sn)
        y = (L / 2 + grow) * (abs(sn) ** 0.8) * (1 if sn >= 0 else -1)
        pts.append((x, y))
    return pts


def one(s, tag, M):
    P = lambda p: tuple(M @ Vector(p))
    s.prism(f"sole{tag}", oval(-0.4), 0.0, T - 0.2, M=M)
    ring = [P((x, y, T * 0.55)) for x, y in oval(-0.35)]
    s.tube(f"rim{tag}", ring + ring[:2], 0.75, seg=14, caps=False)
    # straw twisted round the rim
    pts = oval(-0.35, k=72)
    wraps = []
    for i, (x, y) in enumerate(pts):
        x2, y2 = pts[(i + 1) % len(pts)]
        r = math.hypot(x, y) or 1.0
        nx, ny = x / r, y / r
        wraps.append([P((x - nx * 0.6, y - ny * 0.6, T * 0.55 + 0.6)), P(((x + x2) / 2, (y + y2) / 2, T * 0.55 + 0.79)),
                      P((x2 + nx * 0.6, y2 + ny * 0.6, T * 0.55 + 0.5))])
    s.lines(f"wrap{tag}", wraps, "f")
    # rows of woven straw across the sole
    rows = []
    n = 24
    big = oval(-1.15, k=720)
    for i in range(1, n):
        y = -L / 2 + 1.2 + (L - 2.4) * i / n
        xs = [x for x, yy in big if abs(yy - y) < 0.12]
        if not xs:
            continue
        x0, x1 = min(xs), max(xs)
        rows.append([P((x0 + (x1 - x0) * j / 12, y + 0.22 * math.sin(math.pi * j / 6), T - 0.15)) for j in range(13)])
    s.lines(f"weave{tag}", rows, "d")

    def cord(name, pts, r=0.5, fray=False):
        path = catmull(pts, per=8)
        s.tube(f"{name}{tag}", [P(p) for p in path], r, seg=12)
        # the twist of the straw rope
        marks = []
        for i in range(2, len(path) - 3, 3):
            a, b = Vector(path[i]), Vector(path[i + 2])
            side = (b - a).normalized().cross(Vector((0, 0, 1))).normalized() * r * 0.75
            top = Vector((0, 0, r * 0.75))
            marks.append([P(a + side + top * 0.6), P((a + b) / 2 + top * 1.35), P(b - side + top * 0.6)])
        s.lines(f"twist{name}{tag}", marks, "f")
        if fray:  # loose straws at a free end
            end = Vector(path[-1])
            d = (end - Vector(path[-4])).normalized()
            sd = d.cross(Vector((0, 0, 1))).normalized()
            s.lines(f"fray{name}{tag}", [[P(end), P(end + d * 1.6 + sd * k)] for k in (-0.8, -0.25, 0.35, 0.9)], "d")

    for sg in (-1, 1):
        # side loops (ち) standing up from the rim
        x = sg * W / 2
        cord(f"loop{sg}", [(x * 0.96, 1.6, T), (x * 1.02, 0.9, T + 2.3), (x * 1.02, -0.1, T + 2.7),
                           (x * 1.02, -1.0, T + 2.3), (x * 0.96, -1.7, T)], 0.45)
        # from the toe, through the side loop, to the heel loop
        cord(f"strap{sg}", [(sg * 0.7, L / 2 - 2.0, T - 0.1), (sg * 1.6, 6.6, T + 1.9), (sg * 3.2, 3.2, T + 2.7),
                            (x * 0.98, 0.4, T + 2.7), (sg * 2.6, -3.6, T + 3.4), (sg * 1.0, -7.4, T + 3.2)])
    # heel loop (かえし) rising from the back of the sole
    cord("heel", [(-2.4, -L / 2 + 0.8, T), (-2.1, -9.6, T + 3.4), (0, -8.4, T + 4.6), (2.1, -9.6, T + 3.4),
                  (2.4, -L / 2 + 0.8, T)], 0.55)
    # the tie ends, brought together and knotted over the instep, hanging to the sides
    for sg in (-1, 1):
        cord(f"end{sg}", [(sg * 0.9, -7.0, T + 3.2), (sg * 3.6, -7.6, T + 2.6), (sg * 5.8, -9.4, 0.8),
                          (sg * 5.2, -12.6, 0.5), (sg * 2.0, -14.6, 0.5)], 0.45, fray=True)


def build():
    s = Scene()
    one(s, "a", move(-7.4, 0.4, 0) @ rot("Z", 8))
    one(s, "b", move(7.4, -0.6, 0) @ rot("Z", -8))
    return s


if __name__ == "__main__":
    d = build().render("waraji", "草鞋 (waraji, straw sandals)", az=16, el=48, ground=None, shade_at=0.05, margin=12)
    save(d, "waraji", png=sys.argv[1] if len(sys.argv) > 1 else None)
