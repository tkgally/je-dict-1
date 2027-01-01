"""桶 (oke): a round wooden tub of the kind used for scooping water in a Japanese bath (湯桶), about
26 cm across and 13 cm deep, built of narrow staves held by two hoops, the staves running a little
below the floor so the tub stands on their ends. References: SOURCES.md (oke)."""
import math, sys
from bl import Scene, save

H = 13.0           # height of the staves
R0, R1 = 11.4, 13.0  # outer radius at the foot and at the rim
T = 0.9            # wall thickness
FLOOR = 1.6        # top of the floor board


def r_out(z):
    return R0 + (R1 - R0) * z / H


def build():
    s = Scene()
    prof = [(R0 - T, 0.0), (R0, 0.0), (R1, H), (R1 - T, H), (r_out(FLOOR) - T, FLOOR), (0, FLOOR)]
    s.lathe("tub", prof, seg=144)
    # the floor board seen from below is hidden; the inside floor is part of the profile above
    # hoops: narrow dark bands barely proud of the staves, so the joints run visibly up to them
    for k, (z0, z1) in enumerate(((2.6, 3.25), (9.2, 9.85))):
        a, b = r_out(z0), r_out(z1)
        s.lathe(f"hoop{k}", [(a - 0.05, z0), (a + 0.14, z0), (b + 0.14, z1), (b - 0.05, z1), (a - 0.05, z0)],
                seg=144, style={"fill": "k"})
    # stave joints: vertical lines on the outside and on the inside wall, 26 staves
    n = 26
    def outer(u, v):
        a = math.radians(u)
        r = r_out(v)
        return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), -0.12))
    def inner(u, v):
        a = math.radians(u)
        r = r_out(v) - T
        return ((r * math.cos(a), r * math.sin(a), v), (-math.cos(a), -math.sin(a), 0.12))
    out_lines = [[(360 * i / n, z / 4) for z in range(0, int(H * 4) + 1)] for i in range(n)]
    in_lines = [[(360 * i / n + 180 / n, FLOOR + (H - FLOOR) * j / 40) for j in range(41)] for i in range(n)]
    s.surf_lines("joints_out", outer, out_lines, weight="d", lift_by=0.06)
    s.surf_lines("joints_in", inner, in_lines, weight="d", lift_by=0.06)
    # the floor is made of boards: joints across it
    rf = r_out(FLOOR) - T - 0.1
    boards = []
    for y in (-5.4, -1.2, 3.0, 7.2):
        x = math.sqrt(rf * rf - y * y)
        boards.append([(-x + 2 * x * i / 40, y, FLOOR + 0.08) for i in range(41)])
    s.lines("floor", boards, weight="f")
    return s


if __name__ == "__main__":
    d = build().render("oke", "桶 (oke, wooden tub)", az=-25, el=41, ground=0.0, canvas="square",
                       shade_at=0.05, shadow_len=0.12, margin=12)
    save(d, "oke", png=sys.argv[1] if len(sys.argv) > 1 else None)
