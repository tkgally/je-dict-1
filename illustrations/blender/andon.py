"""行灯 (andon): an Edo-style floor lamp: a square wooden frame with paper stretched round it, standing
on its four posts over a small base box with a drawer, with a carrying bar across the top."""
import sys
from bl import Scene, Vector, save

W = 13.0       # half width of the frame
Z0, Z1 = 30.0, 68.0     # bottom and top of the paper


def build():
    s = Scene()
    s.eps = 0.08
    wood = {"fill": "hl"}
    T = 2.0
    # base box with a drawer
    s.box("base", (2 * W + 3, 2 * W + 3, 8), center=(0, 0, 4))
    y = -(W + 1.5) - 0.1
    s.lines("drawer", [[(-11, y, 1.6), (11, y, 1.6), (11, y, 6.4), (-11, y, 6.4), (-11, y, 1.6)]], weight="d")
    s.ball("pull", (0, y - 0.3, 4.0), 1.1, seg=16, style={"shadow": False})
    # four posts, running from the base up past the paper
    for i, (x, yy) in enumerate(((-W, -W), (W, -W), (W, W), (-W, W))):
        s.box(f"post{i}", (T, T, Z1 + 1 - 8), center=(x, yy, (Z1 + 1 + 8) / 2))
    # paper round the four sides, open at the top
    for i, (c, size) in enumerate((((0, -W, 0), (2 * W - T, 0.3)), ((0, W, 0), (2 * W - T, 0.3)),
                                   ((-W, 0, 0), (0.3, 2 * W - T)), ((W, 0, 0), (0.3, 2 * W - T)))):
        s.box(f"paper{i}", (size[0], size[1], Z1 - Z0), center=(c[0], c[1], (Z0 + Z1) / 2))
    # rails at the top and bottom of the paper
    for j, z in enumerate((Z0, Z1)):
        for i, (c, size) in enumerate((((0, -W), (2 * W - T, T * 0.8)), ((0, W), (2 * W - T, T * 0.8)),
                                       ((-W, 0), (T * 0.8, 2 * W - T)), ((W, 0), (T * 0.8, 2 * W - T)))):
            s.box(f"rail{j}_{i}", (size[0], size[1], T * 0.85), center=(c[0], c[1], z))
    # thin laths over the paper on the two faces seen
    f, r = -W - 0.3, W + 0.3
    s.lines("lathf", [[(0, f, Z0 + 1), (0, f, Z1 - 1)], [(-W + 1, f, 49), (W - 1, f, 49)]], weight="d")
    s.lines("lathr", [[(r, 0, Z0 + 1), (r, 0, Z1 - 1)], [(r, -W + 1, 49), (r, W - 1, 49)]], weight="d")
    # carrying bar: two uprights on opposite sides joined across the open top
    for i, x in enumerate((-W, W)):
        s.box(f"up{i}", (T * 0.7, T * 0.7, 10), center=(x, 0, Z1 + 5))
    s.box("bar", (2 * W + T, T, T), center=(0, 0, Z1 + 10))
    return s


if __name__ == "__main__":
    d = build().render("andon", "行灯 (andon, paper floor lamp)", az=29, el=23, canvas="square", ground=0.0, shadow_len=0.15)
    save(d, "andon", png=sys.argv[1] if len(sys.argv) > 1 else None)
