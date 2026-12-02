"""下駄 (geta): wooden clogs. A board on two teeth, with a cloth thong. One stands upright; the
other lies tipped over to show the teeth."""
import math
from kit import Drawing, Proj, smooth, poly

L, W, R = 50, 21, 7          # half length, half width, corner radius of the board (plan units)
BOARD, TOOTH = 8, 25         # thickness of the board, height of the teeth


def board_plan():
    pts = []
    for cx, cy, a0 in ((W - R, L - R, 0), (-(W - R), L - R, 90), (-(W - R), -(L - R), 180), (W - R, -(L - R), 270)):
        for i in range(7):
            a = math.radians(a0 + 90 * i / 6)
            pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
    return pts


def one(d, P, dx, dy, turn):
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    def Q(x, y, z=0.0):
        return P(x * c - y * s + dx, x * s + y * c + dy, z)
    # teeth, far one first
    teeth = [(14, 24), (-36, -26)]
    teeth.sort(key=lambda t: Q(0, (t[0] + t[1]) / 2)[1])
    for y0, y1 in teeth:
        d.prism(Q, [(W - 1, y1), (-(W - 1), y1), (-(W - 1), y0), (W - 1, y0)], 0, TOOTH, wall="d")
    cid, top = d.prism(Q, board_plan(), TOOTH, TOOTH + BOARD, wall="l", corners=False)
    z = TOOTH + BOARD
    # wood grain
    grain = []
    for x, wob in ((-13, 1.2), (-5, -1.0), (4, 0.9), (12, -1.2)):
        grain.append(smooth([Q(x + wob * math.sin(y / 17.0 + x), y, z) for y in range(-50, 51, 10)]))
    d.path(" ".join(grain), "f", clip=cid)
    # thong: toe post in front, the two ends passing through holes at the sides
    def strap(side):
        pts = []
        for i in range(13):
            t = i / 12
            pts.append(Q(side * 15.5 * math.sin(t * math.pi / 2) ** 0.9, 30 - 40 * t,
                         z + 2.5 * (1 - t) + 10.5 * math.sin(math.pi * t) ** 0.8))
        return smooth(pts)
    order = (-1, 1) if Q(-15, 0)[1] < Q(15, 0)[1] else (1, -1)
    for side in order:
        d.circle(*Q(side * 15.5, -10, z), 2.2, "k")
    for side in order:
        d.rod(strap(side), 7.4, "o")
    d.rod(poly([Q(0, 30, z - 0.5), Q(0, 30, z + 3.4)]), 5.0, "o")


def draw():
    d = Drawing("geta", "下駄 (geta, wooden clogs)")
    P = Proj(origin=(124, 140), scale=1.45, yaw=0, pitch=35)
    one(d, P, -36, 0, 28)
    one(d, P, 34, 0, 16)
    return d
