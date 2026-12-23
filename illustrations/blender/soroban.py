"""算盤 (soroban): a Japanese abacus. A long shallow frame, a beam dividing it, and on each rod one
bead above the beam and four bicone beads below."""
import math, sys
from bl import Scene, save, move, rot

RODS, DX = 9, 2.6
W = RODS * DX / 2 + 0.35                  # inner half width
YB, YT, YBEAM = -7.4, 5.2, 1.6
B = 0.95                                  # frame bar width
H = 2.1                                   # frame height
TH, R = 1.3, 1.18                         # bead thickness along the rod, bead radius


def build():
    s = Scene()
    s.eps = 0.05
    dark = {"fill": None}
    s.box("top", (2 * W + 2 * B, B, H), center=(0, YT + B / 2, H / 2), style=dark)
    s.box("bot", (2 * W + 2 * B, B, H), center=(0, YB - B / 2, H / 2), style=dark)
    s.box("left", (B, YT - YB, H), center=(-W - B / 2, (YT + YB) / 2, H / 2), style=dark)
    s.box("right", (B, YT - YB, H), center=(W + B / 2, (YT + YB) / 2, H / 2), style=dark)
    s.box("beam", (2 * W, 0.6, 0.5), center=(0, YBEAM, H - 0.25))
    s.box("backing", (2 * W, YT - YB, 0.15), center=(0, (YT + YB) / 2, -0.1))
    # how many lower beads are pushed up to the beam on each rod, and whether the top bead is down
    low = [0, 0, 0, 1, 3, 2, 0, 0, 0]
    five = [0, 0, 0, 0, 0, 0, 0, 0, 0]
    bead = [(0.28, -TH / 2), (R, 0.0), (0.28, TH / 2)]
    for i in range(RODS):
        x = (i - (RODS - 1) / 2) * DX
        s.tube(f"rod{i}", [(x, YB - 0.4, 0.95), (x, YT + 0.4, 0.95)], 0.24, seg=10, style={"shadow": False})
        ys = []
        top_of_low = YBEAM - 0.3 - TH / 2
        for k in range(low[i]):
            ys.append(top_of_low - k * TH)
        for k in range(4 - low[i]):
            ys.append(YB + TH / 2 + k * TH)
        ys.append(YBEAM + 0.3 + TH / 2 if five[i] else YT - TH / 2 - 0.25)
        for k, y in enumerate(ys):
            s.lathe(f"bead{i}_{k}", bead, seg=24, M=move(x, y, 0.95) @ rot("X", 90),
                    style={"shadow": False, "contour": "d"}, flat=False)
    # unit marks on the beam
    dots = []
    for i in (1, 4, 7):
        x = (i - (RODS - 1) / 2) * DX
        dots.append([(x + 0.13 * math.cos(t * math.pi / 6), YBEAM + 0.13 * math.sin(t * math.pi / 6), H + 0.06)
                     for t in range(13)])
    s.lines("dots", dots, weight="d")
    return s


if __name__ == "__main__":
    d = build().render("soroban", "算盤 (soroban, abacus)", az=-7, el=74, ground=0.0, shadow_len=0.1)
    save(d, "soroban", png=sys.argv[1] if len(sys.argv) > 1 else None)
