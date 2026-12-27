"""風呂敷 (furoshiki): a square wrapping cloth, shown as it is mostly met: tied round a box, its
corners drawn up into a knot on top with the two ends standing out. About 30 cm across."""
import math, sys
from bl import Scene, save, Vector, rot

W = 14.0                                       # half width of the wrapped box


def build():
    s = Scene()
    # the bundle: a soft cushion-shaped solid, rounder than a box, rising toward the knot
    parts = [s.box("box", (2 * W, 2 * W, 10.0), center=(0, 0, 5.0), M=rot("Z", 30)),
             s.ball("dome", center=(0, 0, 9.0), r=1.0, scale=(11.5, 11.5, 5.6))]
    body = s.blend("bundle", parts, voxel=0.35, smooth=24)
    turn = rot("Z", 30).to_3x3()

    def drape(pts):
        out = []
        for x, y in pts:
            p = turn @ Vector((x, y, 0))
            hit, loc, nm, _ = body.ray_cast(Vector((p.x, p.y, 40)), Vector((0, 0, -1)))
            if hit:
                out.append((loc.x, loc.y, loc.z + 0.15))
        return out

    # the two loose corners of the cloth laid over the front and the sides, and the folds they make
    s.lines("flap", [drape([(-3.0 - 9.6 * t, -2.0 - 11.4 * t) for t in [i / 10 for i in range(11)]]),
                     drape([(3.0 + 9.6 * t, -2.0 - 11.4 * t) for t in [i / 10 for i in range(11)]])], "d")
    s.lines("gather", [drape([(sx * (4.0 + 6.0 * t), sy + 2.0 * t * t) for t in [i / 6 for i in range(7)]])
                       for sx in (-1, 1) for sy in (-1.5, 2.5)], "d")
    front = [(0, -5.5 - 6.5 * t) for t in [i / 6 for i in range(7)]]
    s.lines("pleat", [drape(front)], "d")

    # the knot: one plump knot of cloth with a single crossing turn marked on it
    k = [s.ball("knot", center=(0, -0.5, 16.2), r=1.0, scale=(4.8, 4.0, 3.6))]
    # the two ends: broad soft triangles of cloth coming straight out of the knot
    for side in (-1, 1):
        path = [(side * 1.5, -0.5, 16.6), (side * 5.5, -0.8, 19.8), (side * 9.0, -1.0, 21.8),
                (side * 12.0, -1.2, 22.0), (side * 16.0, -1.4, 20.0)]
        k.append(s.tube(f"end{side}", path, [2.6, 3.0, 5.0, 4.2, 0.2], seg=32, squash=0.45))
    s.blend("tie", k, voxel=0.3, smooth=6)
    s.lines("cross", [[(-3.4, -4.3, 15.0), (-1.0, -4.8, 17.4), (2.0, -4.3, 19.2)],
                      [(-0.4, -4.8, 14.2), (1.8, -4.6, 16.0), (3.8, -3.9, 17.0)]], "d")
    for side in (-1, 1):
        s.lines(f"crease{side}", [[(side * 4.6, -3.6, 18.2), (side * 8.0, -3.6, 20.8), (side * 11.0, -3.6, 21.4)]], "d")
    return s


if __name__ == "__main__":
    d = build().render("furoshiki", "風呂敷 (furoshiki, wrapping cloth)", az=0, el=28, ground=0.0, shade_at=0.05,
                       shadow_len=0.12, crease=100)
    save(d, "furoshiki", png=sys.argv[1] if len(sys.argv) > 1 else None)
