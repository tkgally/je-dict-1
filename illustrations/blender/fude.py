"""筆 (fude): a writing brush. A slender bamboo shaft with a short collar, a full tuft of
hair that swells and then draws to a fine point, and a small cord loop at the end
of the shaft for hanging it up to dry."""
import math, sys
from bl import Scene, save, rot, move, catmull


def build():
    s = Scene()
    # built along z with the tip at 0, then laid at a slant across the picture
    M = move(0, 0, 0) @ rot("Y", 45)
    # the tuft is one smooth body from the point to the collar, so no edge crosses the hair
    profile = [(0.0, 0.0), (0.2, 0.7), (0.45, 1.6), (0.7, 2.6), (0.88, 3.7), (0.84, 4.7), (0.68, 5.5)]
    s.lathe("tuft", catmull(profile, per=6) + [(0, 5.5)], seg=96, M=M)
    # hairs running the whole way into the point, bunched like a soft tuft
    hairs = []
    for deg, start in ((-135, 2), (-112, 0), (-90, 1), (-68, 0), (-45, 2)):
        a = math.radians(deg)
        hairs.append([((r + 0.02) * math.cos(a), (r + 0.02) * math.sin(a), z) for r, z in profile[start:]])
    s.lines("hairs", hairs, weight="d", M=M)
    s.lathe("collar", [(0, 5.5), (0.78, 5.5), (0.78, 7.0), (0.6, 7.0), (0, 7.0)], seg=96, M=M,
            style={"shadow": False})
    s.lathe("shaft", [(0, 7.0), (0.55, 7.0), (0.55, 20.0), (0, 20.0)], seg=96, M=M, style={"shadow": False})
    s.lathe("cap", [(0, 20.0), (0.62, 20.0), (0.62, 20.8), (0.3, 21.0), (0, 21.0)], seg=96, M=M,
            style={"shadow": False})
    # a soft cord loop, longer than wide, drawn as a single line
    cord = [(0.42 * math.sin(a) * (0.45 + 0.55 * (1 - math.cos(a)) / 2), 0, 22.4 - 1.45 * math.cos(a) * 1.0)
            for a in [i * math.pi / 24 for i in range(49)]]
    s.lines("loop", [cord], weight="d", M=M)
    return s


if __name__ == "__main__":
    d = build().render("fude", "筆 (fude, writing brush)", az=0, el=8, ground=None, shade_at=0.05)
    save(d, "fude", png=sys.argv[1] if len(sys.argv) > 1 else None)
