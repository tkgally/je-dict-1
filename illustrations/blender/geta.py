"""下駄 (geta): wooden clogs. A flat board on two cross-pieces ("teeth"), held on the foot by a
cloth thong that passes between the big toe and the second toe. Shown as a pair."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

L, W, T = 23.5, 9.6, 2.0          # board: length, width, thickness (cm)
TOOTH_H, TOOTH_T = 4.2, 2.0
Z0 = TOOTH_H


def rounded(w, l, r, k=8):
    """Plan of a board with rounded corners, centred on the origin, long side along y."""
    pts = []
    for cx, cy, a0 in ((w / 2 - r, l / 2 - r, 0), (-w / 2 + r, l / 2 - r, 90), (-w / 2 + r, -l / 2 + r, 180), (w / 2 - r, -l / 2 + r, 270)):
        for i in range(k + 1):
            a = math.radians(a0 + 90 * i / k)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def one(s, tag, M):
    s.prism(f"board{tag}", rounded(W, L, 2.2), Z0, Z0 + T, M=M)
    for j, y in enumerate((4.6, -5.6)):
        s.box(f"tooth{tag}{j}", (W, TOOTH_T, TOOTH_H), (0, y, TOOTH_H / 2), M=M)
    # wood grain along the board
    top = Z0 + T + 0.02
    grain = []
    for x, y0, y1 in ((-3.3, -9.5, 8.5), (-2.0, -10.6, 2.0), (-0.8, -4.0, 10.8), (0.5, -10.8, -1.0), (1.6, -6.5, 10.4), (2.9, -10.0, 5.5), (3.9, -3.0, 9.0)):
        grain.append([tuple(M @ Vector((x + 0.12 * math.sin(y * 0.5 + x), y, top))) for y in [y0 + (y1 - y0) * i / 16 for i in range(17)]])
    s.lines(f"grain{tag}", grain, "f")
    # thong: a short post between the toes, then two padded arms running back to the edges
    front = (0, 6.6)
    for sg in (-1, 1):
        path = catmull([(front[0], front[1], Z0 + T - 0.2), (sg * 0.25, front[1] - 0.25, Z0 + T + 1.3), (sg * 1.5, 4.2, Z0 + T + 2.5),
                        (sg * 3.2, 0.2, Z0 + T + 2.75), (sg * 4.0, -3.0, Z0 + T + 1.7), (sg * 4.05, -3.9, Z0 + T - 0.2)], per=8)
        k = len(path)
        rad = [0.42 + 0.26 * math.sin(math.pi * min(1.0, i / (k - 1) * 1.15)) for i in range(k)]
        s.tube(f"thong{tag}{sg}", [tuple(M @ Vector(p)) for p in path], rad, seg=18)


def build():
    s = Scene()
    one(s, "a", move(-5.6, 0.8, 0) @ rot("Z", 7))
    one(s, "b", move(5.9, -1.6, 0) @ rot("Z", -5))
    return s


if __name__ == "__main__":
    d = build().render("geta", "下駄 (geta, wooden clogs)", az=38, el=27, ground=0.0, shade_at=0.05, shadow_len=0.2)
    save(d, "geta", png=sys.argv[1] if len(sys.argv) > 1 else None)
