"""足袋 (tabi): split-toe socks, a pair. Each is an ankle-high sock with the big toe in its own stall,
a flat sole seam, and small metal hooks (こはぜ) closing the opening at the back."""
import math, sys
from bl import Scene, Vector, catmull, save, move, rot


def one(s, tag, M, big):
    """big = +1 or -1: the side (x) on which the big toe lies."""
    def ball(n, c, r, sc):
        return s.ball(n + tag, c, r, scale=sc, seg=48, M=M)
    parts = [
        ball("heel", (0, -6.5, 3.0), 3.4, (1.0, 1.0, 0.95)),
        s.tube("foot" + tag, [(0, -6.0, 2.9), (0, -2.0, 2.8), (0, 2.0, 2.4), (0, 4.0, 2.1)],
               [3.3, 3.4, 3.5, 3.4], seg=40, M=M, squash=0.7),
        s.tube("big" + tag, [(big * 2.2, 2.5, 1.8), (big * 2.45, 6.0, 1.6), (big * 2.45, 9.2, 1.5)],
               [1.45, 1.35, 1.2], seg=32, M=M),
        ball("bigtip", (big * 2.45, 9.2, 1.5), 1.2, (1, 1, 1)),
        s.tube("toes" + tag, [(-big * 1.2, 2.5, 1.8), (-big * 1.6, 5.5, 1.6), (-big * 1.75, 7.6, 1.4)],
               [2.65, 2.55, 1.85], seg=32, M=M, squash=0.75),
        ball("toetip", (-big * 1.75, 7.6, 1.4), 1.8, (1.45, 1.0, 0.85)),
        s.tube("ankle" + tag, [(0, -5.6, 3.0), (0, -5.9, 6.5), (0, -6.0, 9.8)], [3.4, 2.9, 3.05], seg=48, M=M),
    ]
    s.blend("sock" + tag, parts, voxel=0.13, smooth=16)
    # the opening: a soft double edge
    for r, w in ((3.0, "o"), (2.6, "d")):
        s.lines(f"hem{tag}{w}", [[tuple(M @ Vector((r * math.cos(math.radians(t)), -6.0 + r * math.sin(math.radians(t)), 10.08)))
                                  for t in range(0, 361, 8)]], w)
    # the closing edge down the inner side of the ankle, with its metal hooks
    side = -big
    seam = [(side * r, -5.8 + 0.7, z) for r, z in ((3.02, 9.5), (2.85, 8.0), (2.85, 6.5), (2.98, 5.0))]
    s.lines("seam" + tag, [[tuple(M @ Vector(p)) for p in seam]], "o")
    for i, z in enumerate((8.8, 7.3, 5.8)):
        s.box(f"kohaze{tag}{i}", (0.35, 1.5, 0.55), center=(side * 3.0, -5.9, z), M=M, style={"shadow": False})


def build():
    s = Scene()
    one(s, "a", move(-5.0, 0, 0) @ rot("Z", 16), 1)
    one(s, "b", move(5.2, -1.0, 0) @ rot("Z", 2), -1)
    return s


if __name__ == "__main__":
    d = build().render("tabi", "足袋 (tabi, split-toe socks)", az=135, el=46, crease=70, ground=0.0, shade_at=0.02, shadow_len=0.18)
    save(d, "tabi", png=sys.argv[1] if len(sys.argv) > 1 else None)
