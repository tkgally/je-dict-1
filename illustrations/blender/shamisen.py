"""三味線 (shamisen): a three-stringed instrument with a long thin neck and a small square body
covered with skin, played with a large plectrum (ばち). About 97 cm long. Shown lying flat with its
plectrum."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

BW, BL, BT = 19.0, 20.5, 9.6        # body: width (y), length (x), thickness (z)
TOP = BT
NZ = TOP + 0.35                     # top of the neck (the fingerboard)


def body_plan(grow=0.0, k=10):
    """Rounded square with gently bulging sides."""
    hx, hy, r = BL / 2 + grow, BW / 2 + grow, 2.6
    pts = []
    for cx, cy, a0 in ((hx - r, hy - r, 0), (-hx + r, hy - r, 90), (-hx + r, -hy + r, 180), (hx - r, -hy + r, 270)):
        for i in range(k + 1):
            a = math.radians(a0 + 90 * i / k)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    out = []
    for x, y in pts:                    # bulge: push the middle of each side outward
        out.append((x * (1 + 0.05 * (1 - (y / hy) ** 2)), y * (1 + 0.05 * (1 - (x / hx) ** 2))))
    return out


def build():
    s = Scene()
    s.prism("body", body_plan(), 0, TOP)
    # the skin: stretched over the top and glued down the sides a little way
    s.lines("skin_edge", [[(x, y, TOP - 1.3) for x, y in body_plan(0.02) + [body_plan(0.02)[0]]]], "f")
    # arm rest (胴掛け) over the side nearest the player
    s.prism("dokake", [(-6.8, BW / 2 - 1.6), (6.8, BW / 2 - 1.6), (6.8, BW / 2 + 0.75), (-6.8, BW / 2 + 0.75)], 2.2, TOP + 0.22,
            style={"fill": "hx", "shade": False})
    # neck: long and thin, through the body and out the far end as a short spike
    x0, x1 = BL / 2 - 0.5, 73.0
    s.box("neck", (x1 - x0, 2.6, 2.7), ((x0 + x1) / 2, 0, NZ - 1.35), style={"shadow": False})
    s.box("spike", (2.6, 1.6, 1.6), (-BL / 2 - 1.5, 0, TOP - 3.2))
    # peg box: an open frame, then the head curving back
    px0, px1 = x1, x1 + 11.0
    for sg in (-1, 1):
        s.box(f"cheek{sg}", (px1 - px0, 0.75, 2.9), ((px0 + px1) / 2, sg * 1.25, NZ - 1.75))
    head = catmull([(px1, NZ - 0.3), (px1 + 2.6, NZ - 0.5), (px1 + 5.0, NZ - 1.6), (px1 + 6.4, NZ - 3.4), (px1 + 6.6, NZ - 5.0)], per=6)
    under = catmull([(px1 + 4.6, NZ - 5.0), (px1 + 4.2, NZ - 3.9), (px1 + 2.8, NZ - 3.3), (px1, NZ - 3.2)], per=6)
    s.prism("head", head + under, -1.65, 1.65, M=rot("X", 90))
    s.box("nut", (0.5, 2.6, 0.5), (x1 - 0.25, 0, NZ + 0.2))
    # three pegs through the peg box: two heads on one side, one on the other
    for i, (px, sg) in enumerate(((px0 + 2.2, 1), (px0 + 5.5, -1), (px0 + 8.8, 1))):
        M = move(px, 0, NZ - 1.75) @ rot("X", -sg * 90)
        s.lathe(f"peg{i}", [(0, -2.6), (0.38, -2.6), (0.5, 2.0), (0.78, 2.6), (0.95, 9.4), (0.8, 9.9), (0, 10.0)], seg=6, M=M)
    # bridge on the skin, and the cord tailpiece
    bx = -5.4
    s.prism("bridge", [(bx - 0.35, -3.3), (bx + 0.35, -3.3), (bx + 0.35, 3.3), (bx - 0.35, 3.3)], TOP, TOP + 0.9)
    # strings: from the pegs over the nut, down the neck, over the bridge to the tailpiece
    strings = []
    for i, y in enumerate((-0.75, 0.0, 0.75)):
        strings.append([(px0 + 2.2 + 3.3 * i, y * 0.5, NZ - 0.9), (x1 - 0.25, y, NZ + 0.47), (bx, y * 1.5, TOP + 0.93),
                        (-BL / 2 + 1.2, y * 0.6, TOP + 0.3)])
    s.lines("strings", strings, "f")
    s.lines("tail", [[(-BL / 2 + 1.2, -0.45, TOP + 0.3), (-BL / 2 + 1.2, 0.45, TOP + 0.3)],
                     [(-BL / 2 + 1.2, y, TOP + 0.3) for y in (0.0,)] + [(-BL / 2 - 0.25, 0, TOP + 0.05), (-BL / 2 - 0.3, 0, TOP - 2.4)]], "d")
    # plectrum, lying beside the body: a square handle widening to a thin fan-shaped blade
    k = 18
    edge_l, edge_r = [], []
    for i in range(k + 1):
        t = i / k
        w = 1.3 + 4.6 * t ** 2.6
        edge_l.append((21.0 * t, w))
        edge_r.append((21.0 * t, -w))
    tip = [(21.0 + 0.5 * math.cos(a), 5.9 * math.sin(a)) for a in [math.pi / 2 - math.pi * i / 10 for i in range(1, 10)]]
    plan = edge_r + tip[::-1] + edge_l[::-1]
    Mb = move(22.0, -24.0, 0) @ rot("Z", 30)
    s.prism("bachi", plan, 0.0, lambda x, y: 2.4 - 2.15 * min(1.0, x / 21.0) ** 0.8, M=Mb)
    return s


if __name__ == "__main__":
    d = build().render("shamisen", "三味線 (shamisen)", az=-52, el=36, ground=0.0, shade_at=0.05, shadow_len=0.12, margin=10)
    save(d, "shamisen", png=sys.argv[1] if len(sys.argv) > 1 else None)
