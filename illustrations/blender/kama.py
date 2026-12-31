"""釜 (kama): the flanged iron rice pot (羽釜) with its thick wooden lid and two bar handles, set standing
in a low ring stand. References: SOURCES.md (kama)."""
import math, sys
from bl import Scene, save


def build():
    s = Scene()
    # the rounded belly below the flange, resting in a low ring stand
    s.lathe("belly", [(0, 10.0), (5.0, 10.4), (8.8, 12.0), (11.6, 14.8), (13.0, 18.4), (13.2, 22.2), (0, 22.2)], seg=120,
            smooth_profile=True)
    s.lathe("stand", [(8.0, 9.0), (11.6, 9.0), (12.2, 10.4), (11.6, 12.6), (9.6, 13.0), (8.0, 12.0), (8.0, 9.0)], seg=96)
    # the pot: its flange stands out all round
    s.lathe("flange", [(0, 22.0), (16.6, 22.0), (17.0, 22.7), (16.4, 23.4), (12.6, 24.0), (0, 24.0)], seg=120)
    s.lathe("pot", [(0, 23.8), (12.4, 23.8), (11.9, 25.0), (11.6, 30.0), (12.2, 30.4), (12.2, 31.2), (0, 31.2)], seg=120)
    s.lathe("lid", [(0, 31.2), (13.3, 31.2), (13.5, 31.6), (13.5, 34.0), (13.0, 34.4), (0, 34.4)], seg=120)
    for k, y in enumerate((-4.6, 4.6)):
        s.box(f"bar{k}", (22.0, 2.8, 4.2), (0, y, 36.4))
    grain = []
    for k, y in enumerate((-4.6, 4.6)):
        for z in (35.5, 36.6, 37.6):
            grain.append([(-10.2, y - 1.45, z), (-2.0, y - 1.45, z + 0.15), (10.2, y - 1.45, z)])
    s.lines("grain", grain, "f")
    # the black iron of the pot
    iron = []
    for i in range(40):
        a = math.radians(225 + 2.7 * i)
        r = 11.75
        if i % 2 == 0 and i > 17:
            iron.append([(r * math.cos(a), r * math.sin(a), 25.2), (r * math.cos(a), r * math.sin(a), 29.6)])
    # (no extra strokes on the neck: they read as threads)
    ring = [(13.3 * math.cos(2 * math.pi * i / 90), 13.3 * math.sin(2 * math.pi * i / 90), 19.5) for i in range(91)]
    s.lines("seam", [ring], "f")
    # close the joins where two solids meet (the outline finder leaves breaks there)
    for name, r, z in (("neckfoot", 12.45, 24.05), ("seat", 10.35, 12.98)):
        s.lines(name, [[(r * math.cos(2 * math.pi * i / 180), r * math.sin(2 * math.pi * i / 180), z)
                        for i in range(181)]], "d")
    return s


if __name__ == "__main__":
    d = build().render("kama", "釜 (kama, iron rice pot)", az=-14, el=20, ground=None, shade_at=0.0, margin=14)
    save(d, "kama", png=sys.argv[1] if len(sys.argv) > 1 else None)
