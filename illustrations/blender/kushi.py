"""櫛 (kushi): a wooden hair comb with a rounded back and a row of fine teeth, as made of
boxwood (柘植). About 11 cm wide, lying flat."""
import math, sys
from bl import Scene, save


def build():
    s = Scene()
    W, T = 5.5, 0.85                      # half width, thickness
    base, tip = 0.0, -2.9                 # where the teeth start and end (y)
    pts = []
    # rounded back, left to right
    for i in range(41):
        a = math.pi - math.pi * i / 40
        pts.append((W * math.cos(a), 0.9 + 2.3 * math.sin(a)))
    # right end tooth, then the fine teeth going left, then the left end tooth
    end, n, gap = 0.75, 19, 0.19
    inner = 2 * (W - end)
    tooth = (inner - gap * (n + 1)) / n
    pts += [(W, tip + 0.25), (W - 0.25, tip), (W - end + 0.15, tip), (W - end, tip + 0.3), (W - end, base)]
    x = W - end
    for _ in range(n):
        x -= gap
        pts += [(x, base), (x, tip + 0.3), (x - 0.06, tip), (x - tooth + 0.06, tip), (x - tooth, tip + 0.3), (x - tooth, base)]
        x -= tooth
    x -= gap
    pts += [(x, base), (x, tip + 0.3), (x - 0.15, tip), (-W + 0.25, tip), (-W, tip + 0.25)]
    s.prism("comb", pts[::-1], 0.0, T)
    return s


if __name__ == "__main__":
    d = build().render("kushi", "櫛 (kushi, comb)", az=-14, el=56, ground=0.0, shade_at=0.12, shadow_len=0.1)
    save(d, "kushi", png=sys.argv[1] if len(sys.argv) > 1 else None)
