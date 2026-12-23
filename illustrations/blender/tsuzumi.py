"""鼓 (tsuzumi): a Japanese hand drum with an hourglass-shaped lacquered body, two round heads wider
than the body, held on by cords laced between them and drawn in at the waist by a second cord.
References: SOURCES.md (鼓)."""
import math, sys
from bl import Scene, catmull, save, move, rot, plane, circle2d, Vector

R = 10.5       # head radius
X = 12.5       # inner face of each head


def build():
    s = Scene()
    lay = rot("Y", 90)                      # build along z, then lay the drum on its side along x
    body = [(0, -X), (5.8, -X), (6.6, -X + 1.6), (6.3, -X + 4.5), (4.4, -X + 7.4), (2.5, -X + 9.0),
            (2.3, 0.0), (2.5, X - 9.0), (4.4, X - 7.4), (6.3, X - 4.5), (6.6, X - 1.6), (5.8, X), (0, X)]
    s.lathe("body", body, seg=96, M=lay, style={"fill": "hd"})
    for side in (-1, 1):
        disc = [(0, 0), (R - 0.3, 0), (R, 0.35), (R, 1.1), (R - 0.3, 1.45), (0, 1.45)]
        s.lathe(f"head{side}", disc, seg=96, M=move(side * X - (1.45 if side < 0 else 0), 0, 0) @ lay,
                style={"shade": False})
    # the painted rings on the outer face of the near (right-hand) head
    face = plane((X + 1.45, 0, 0), (0, 1, 0), (0, 0, 1))
    s.surf_lines("rings", face, [circle2d(0, 0, 8.6, k=72) + [circle2d(0, 0, 8.6, k=72)[0]],
                                 circle2d(0, 0, 5.4, k=72) + [circle2d(0, 0, 5.4, k=72)[0]]], weight="d", lift_by=0.08)

    def at(x, ang, r):
        a = math.radians(ang)
        return (x, r * math.cos(a), r * math.sin(a))
    # lacing: a zigzag from rim to rim, pulled inward at the middle
    n = 6
    step = 360 / (2 * n)
    for i in range(2 * n):
        a0, a1 = i * step + 8, (i + 1) * step + 8
        xa = X + 0.7 if i % 2 == 0 else -X - 0.7
        path = [at(xa, a0, R + 0.35), at(0.0, (a0 + a1) / 2, 4.6), at(-xa, a1, R + 0.35)]
        s.tube(f"cord{i}", path, 0.36, seg=10, style={"shade": False, "shadow": False})
    for i in range(2 * n):
        x = X + 0.7 if i % 2 == 0 else -X - 0.7
        s.ball(f"knot{i}", at(x, i * step + 8, R + 0.4), 0.6, seg=24, style={"shade": False, "shadow": False})
    # the waist cord that draws the lacing together
    for k, dx in enumerate((-1.3, 0.0, 1.3)):
        ring = [at(dx, a, 5.2) for a in range(0, 361, 8)]
        s.tube(f"waist{k}", ring, 0.62, seg=12, caps=False, style={"shade": False, "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("tsuzumi", "鼓 (tsuzumi, hand drum)", az=34, el=16)
    save(d, "tsuzumi", png=sys.argv[1] if len(sys.argv) > 1 else None)
