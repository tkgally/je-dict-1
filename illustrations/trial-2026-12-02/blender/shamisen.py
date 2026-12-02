"""三味線 (shamisen), Blender route. Units are centimetres; the instrument lies on its back."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, plane


def rrect(w, h, bulge, r, k=6):
    a, b = w / 2, h / 2
    pts = [(-a + r, -b), (0, -b - bulge), (a - r, -b), (a, -b + r), (a + bulge, 0), (a, b - r),
           (a - r, b), (0, b + bulge), (-a + r, b), (-a, b - r), (-a - bulge, 0), (-a, -b + r)]
    return catmull(pts, per=k, closed=True)


def build():
    s = Scene()
    T = 9.0                                            # body thickness
    s.prism("body", rrect(19.6, 21.4, 0.8, 2.4), 0, T)
    top = plane((0, 0, T + 0.03), (1, 0, 0), (0, 1, 0))
    skin = rrect(17.8, 19.6, 0.7, 2.0)
    s.lines("skin", [[top(x, y)[0] for x, y in skin + skin[:1]]], "f")
    s.lines("patch", [[top(x, y)[0] for x, y in catmull([(-5.2, 9.6), (-4.0, 6.8), (0, 5.4), (4.0, 6.8), (5.2, 9.6)], per=8)]], "f")
    # neck: runs from the body up to the pegbox, its face a little above the skin
    nz0, nz1 = T - 2.4, T + 0.5
    nut = 10.9 + 62
    s.box("neck", (2.6, nut - 10.2, nz1 - nz0), (0, (nut + 10.2) / 2, (nz0 + nz1) / 2))
    s.box("spike", (1.6, 2.2, 1.4), (0, -11.6, T - 2.4))
    # pegbox and head: a side profile (y, z) given width, the head curving back and down
    side = [(nut, nz0), (nut, nz1 + 0.3), (nut + 12.5, nz1 + 0.3), (nut + 14.5, nz1 - 0.3), (nut + 16.3, nz1 - 2.0),
            (nut + 17.0, nz1 - 4.2), (nut + 15.6, nz1 - 4.6), (nut + 14.6, nz0 - 0.4), (nut + 12.5, nz0)]
    M = Vector  # placeholder to keep linters quiet
    from bl import Matrix
    Mside = Matrix(((0, 0, 1, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1)))       # profile x->y, y->z, depth->x
    s.prism("head", side, -1.55, 1.55, M=Mside)
    s.patch("slot", [(-0.55, nut + 2.0, nz1 + 0.33), (0.55, nut + 2.0, nz1 + 0.33), (0.55, nut + 12.0, nz1 + 0.33), (-0.55, nut + 12.0, nz1 + 0.33)])
    # tuning pegs: long tapered six-sided handles, two to one side and one to the other
    for i, (y, sg) in enumerate(((nut + 3.6, -1), (nut + 6.9, 1), (nut + 10.2, -1))):
        z = (nz0 + nz1) / 2 + 0.2
        s.tube(f"peg{i}", [(sg * -2.6, y, z), (sg * 1.5, y, z), (sg * 9.8, y, z)], [0.36, 0.5, 0.85], seg=6)
    # bridge, tail cord, strings
    s.box("bridge", (5.6, 0.5, 0.8), (0, -7.2, T + 0.4))
    s.tube("tail", [(-1.3, -10.6, T - 0.4), (0, -11.3, T - 0.2), (1.3, -10.6, T - 0.4)], 0.32, seg=10)
    strings = []
    for x in (-0.75, 0, 0.75):
        strings.append([(x * 0.85, nut + 2.2, nz1 + 0.36), (x * 0.9, nut, nz1 + 0.08), (x * 1.5, -7.2, T + 0.86), (x * 1.0, -10.7, T + 0.1)])
    s.lines("strings", strings, "f")
    # plectrum lying beside the instrument
    left = catmull([(-1.5, -9.5), (-1.45, -2), (-1.9, 3), (-3.4, 7.2), (-5.4, 9.6)], per=6)
    plan = left + catmull([(-5.4, 9.6), (0, 10.3), (5.4, 9.6)], per=6)[1:] + [(-x, y) for x, y in left[::-1]][1:]
    s.prism("bachi", plan, 0, 1.2, M=move(26, 14, 0) @ rot("Z", 150))
    return s


if __name__ == "__main__":
    d = build().render("shamisen-b", "三味線 (shamisen)", az=38, el=42, ground=0.0)
    save(d, "shamisen", png=sys.argv[1] if len(sys.argv) > 1 else None)
