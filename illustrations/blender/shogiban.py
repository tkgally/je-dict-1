"""将棋盤 (shogiban): the thick wooden shogi board on four short turned legs, ruled into nine by
nine squares, with the pentagon-shaped pieces set out, each pointing at the opponent.
References: SOURCES.md (将棋盤)."""
import math, sys
from bl import Scene, save, glyphs

W, D = 33.0, 36.0          # board width and depth, cm
Z0, Z1 = 9.0, 20.0         # underside and top of the block
CW, CD = 3.45, 3.8          # one square


SIZE = {"王": 1.1, "玉": 1.1, "飛": 1.06, "角": 1.06, "金": 0.97, "銀": 0.95, "桂": 0.88, "香": 0.84, "歩": 0.76}


def piece(s, name, col, row, far, ch):
    x, y = (col - 4) * CW, (row - 4) * CD
    sg = -1 if far else 1
    k = SIZE[ch]
    plan = [(x + sg * px * k, y + sg * py * k) for px, py in ((-1.35, -1.5), (1.35, -1.5), (1.05, 0.65), (0.0, 1.55), (-1.05, 0.65))]
    s.prism(name, plan, Z1, Z1 + 0.5, style={"contour": "d", "shadow": False})
    if ch in "王玉飛角":
        shapes = [[(x + u, y - 0.15 + v, Z1 + 0.53) for u, v in pl] for pl in glyphs(ch, 2.0 * k)]
        s.lines(name + "c", shapes, "f")


def build():
    s = Scene()
    s.eps = 0.05
    s.box("board", (W, D, Z1 - Z0), center=(0, 0, (Z0 + Z1) / 2))
    for i, (x, y) in enumerate(((-12, -13), (12, -13), (-12, 13), (12, 13))):
        prof = [(0, 0), (1.6, 0), (3.4, 2.4), (3.5, 4.0), (2.2, 6.0), (2.0, 7.0), (3.2, 8.0), (3.2, 9.0), (0, 9.0)]
        ob = s.lathe(f"leg{i}", prof, seg=64)
        ob.location = (x, y, 0)
    grid = []
    for i in range(10):
        x = (i - 4.5) * CW
        grid.append([(x, -4.5 * CD, Z1 + 0.04), (x, 4.5 * CD, Z1 + 0.04)])
        y = (i - 4.5) * CD
        grid.append([(-4.5 * CW, y, Z1 + 0.04), (4.5 * CW, y, Z1 + 0.04)])
    s.lines("grid", grid, "d")
    for i in (-1.5, 1.5):
        for j in (-1.5, 1.5):
            ring = [(i * CW + 0.34 * math.cos(a * math.pi / 8), j * CD + 0.34 * math.sin(a * math.pi / 8)) for a in range(16)]
            s.patch(f"star{i}{j}", [(x, y, Z1 + 0.06) for x, y in ring])
    back = "香桂銀金玉金銀桂香"
    for far in (False, True):
        r = (lambda k: 8 - k) if far else (lambda k: k)
        c = (lambda k: 8 - k) if far else (lambda k: k)
        for i in range(9):
            piece(s, f"b{far}{i}", c(i), r(0), far, back[i])
            piece(s, f"p{far}{i}", c(i), r(2), far, "歩")
        piece(s, f"k{far}", c(1), r(1), far, "角")
        piece(s, f"h{far}", c(7), r(1), far, "飛")
    return s


if __name__ == "__main__":
    d = build().render("shogiban", "将棋盤 (shogiban, shogi board)", az=-28, el=36, ground=None, shade_at=0.12, light=(0.55, 0.45, -0.6))
    save(d, "shogiban", png=sys.argv[1] if len(sys.argv) > 1 else None)
