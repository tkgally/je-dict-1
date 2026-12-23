"""凧 (tako): a Japanese rectangular paper kite on a bamboo frame, with a large character painted
on it (龍, dragon), bridle strings (糸目) gathered into the flying line, and two long paper tails
(尾). References: SOURCES.md (凧)."""
import math, sys
from bl import Scene, Vector, save, plane, glyphs, move, rot

W, H = 22.0, 27.0


def build():
    s = Scene()
    # the whole kite leans a little, as it does in the wind
    T = move(0, 0, H / 2) @ rot("Y", 11) @ move(0, 0, -H / 2)
    def on(x, y, z):
        return tuple(T @ Vector((x, y, z)))
    s.box("sheet", (W, 0.3, H), (0, 0, H / 2), style={"shade": False, "shadow": False}, M=T)
    flat = plane((0, -0.15, H / 2), (1, 0, 0), (0, 0, 1))
    def face(u, v):
        p, nm = flat(u, v)
        return T @ p, T.to_3x3() @ nm
    def rect(dx, dz):
        return [(-dx, -dz), (dx, -dz), (dx, dz), (-dx, dz), (-dx, -dz)]
    s.surf_lines("border", face, [rect(W / 2 - 1.3, H / 2 - 1.3)], weight="d", lift_by=0.08)
    s.surf_shapes("ryu", face, glyphs("龍", 15.0), lift_by=0.08)
    # bridle: two strings from the top corners and one from the foot meet at a knot in front,
    # low on the kite; the flying line runs from the knot down to a wooden reel
    knot = on(-3.0, -10.0, 5.0)
    for i, (x, z) in enumerate([(-W / 2 + 1.3, H - 1.3), (W / 2 - 1.3, H - 1.3), (0.0, 1.3)]):
        s.lines(f"bridle{i}", [[on(x, -0.25, z), knot]], weight="f")
    s.ball("knot", knot, 0.45, style={"fill": "k", "shade": False, "shadow": False})
    end = Vector((-17.0, -10.0, -12.0))
    k = Vector(knot)
    s.lines("line", [[tuple(k), tuple((k + end) / 2 + Vector((1.2, 0, -1.2))), tuple(end)]], weight="d")
    R = move(*end) @ rot("Y", 40)
    wood = {"shadow": False}
    s.box("reel_a", (6.0, 0.8, 1.0), (0, 0, 2.0), style=wood, M=R)
    s.box("reel_b", (6.0, 0.8, 1.0), (0, 0, -2.0), style=wood, M=R)
    s.box("reel_c", (1.0, 0.8, 5.0), (-2.2, 0, 0), style=wood, M=R)
    s.box("reel_d", (1.0, 0.8, 5.0), (2.2, 0, 0), style=wood, M=R)
    s.lines("wound", [[tuple(R @ Vector((-1.7, -0.5, z))), tuple(R @ Vector((1.7, -0.5, z + 0.35)))]
                      for z in (-1.3, -0.65, 0.0, 0.65)], weight="d")
    # two long paper tails from the bottom corners, streaming to one side, not quite alike
    for side, drift, wave, length in ((-1, 2.5, 0.9, 19.0), (1, 4.0, 0.9, 19.0)):
        x0 = side * (W / 2 - 1.5)
        pts = []
        for i in range(61):
            f = i / 60
            x = x0 + drift * f * f + wave * math.sin(f * 2.6 * math.pi) * f ** 0.5
            pts.append(on(x, 0, 0.6 - length * f))
        s.tube(f"tail{side}", pts, 0.1, squash=10.0, style={"shade": False, "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("tako", "凧 (tako, Japanese kite)", az=16, el=6, canvas="square")
    save(d, "tako", png=sys.argv[1] if len(sys.argv) > 1 else None)
