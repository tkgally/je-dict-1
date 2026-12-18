"""賽銭箱 (saisenbako): the wooden offertory box in front of a shrine or temple hall, about 90 cm wide,
with a raised rim round a top of tilted slats (the coins slide between them) and four square posts
that run down its sides to the ground."""
import math, sys
from bl import Scene, Vector, save, rot, move, plane, glyphs

W, D, Z0, Z1 = 45.0, 24.0, 6.0, 50.0      # half width, half depth, bottom and top of the body
T = 2.2                                      # board thickness


def build():
    s = Scene()
    s.eps = 0.08
    # the dark inside, seen between the slats
    s.box("inside", (2 * (W - T), 2 * (D - T), Z1 - Z0 - 8), center=(0, 0, (Z0 + Z1 - 8) / 2),
          style={"fill": "hd", "shade": False, "shadow": False, "outline": False})
    # four walls and a floor
    s.box("front", (2 * W, T, Z1 - Z0), center=(0, -D + T / 2, (Z0 + Z1) / 2))
    s.box("back", (2 * W, T, Z1 - Z0), center=(0, D - T / 2, (Z0 + Z1) / 2))
    s.box("left", (T, 2 * D - 2 * T, Z1 - Z0), center=(-W + T / 2, 0, (Z0 + Z1) / 2))
    s.box("right", (T, 2 * D - 2 * T, Z1 - Z0), center=(W - T / 2, 0, (Z0 + Z1) / 2))
    s.box("floor", (2 * W, 2 * D, T), center=(0, 0, Z0 + T / 2))
    # raised rim: four thick boards round the top, standing a little proud of the walls
    R, h = 3.6, 4.0
    zc = Z1 + h / 2 - 1.0
    s.box("rimF", (2 * W + 2.4, R, h), center=(0, -D - 1.2 + R / 2, zc))
    s.box("rimB", (2 * W + 2.4, R, h), center=(0, D + 1.2 - R / 2, zc))
    s.box("rimL", (R, 2 * D + 2.4 - 2 * R, h), center=(-W - 1.2 + R / 2, 0, zc))
    s.box("rimR", (R, 2 * D + 2.4 - 2 * R, h), center=(W - 1.2 + R / 2, 0, zc))
    # slats across the top, stepping down from the rims toward the middle and tilted inward, with gaps between them
    n = 6
    span = 2 * (D + 1.2 - R)
    for k in range(n):
        y = -span / 2 + span * (k + 0.5) / n
        depth = 9.0 * (1 - abs(y) / (span / 2))          # a funnel: low in the middle
        M = move(0, y, Z1 - 0.6 - depth) @ rot("X", 30 if y < 0 else -30)
        s.box(f"slat{k}", (2 * (W + 1.2 - R), 6.0, 1.2), style={"shadow": False}, M=M)
    # four square posts on the front and back faces, from the ground to the rim
    for i, (x, y) in enumerate(((-28, -D - 1.6), (28, -D - 1.6), (-28, D + 1.6), (28, D + 1.6))):
        s.box(f"post{i}", (5.0, 3.2, Z1 - 1.0), center=(x, y, (Z1 - 1.0) / 2))
    # boards of the front and side walls
    seams = []
    for z in (17.0, 28.0, 39.0):
        seams.append([(-W, -D - 0.1, z), (-30.5, -D - 0.1, z)])
        if z < 20:
            seams.append([(-25.5, -D - 0.1, z), (25.5, -D - 0.1, z)])
        seams.append([(30.5, -D - 0.1, z), (W, -D - 0.1, z)])
        seams.append([(-W - 0.1, -D, z), (-W - 0.1, D, z)])
    s.lines("seams", seams, weight="f")
    # 賽銭 written across the middle of the front, as on many boxes
    face = plane((0, -D - 0.05, 33.0), (1, 0, 0), (0, 0, 1))
    s.surf_shapes("text", face, glyphs("賽銭", 13.0, gap=0.15), lift_by=0.08, step=0.6)
    return s


if __name__ == "__main__":
    d = build().render("saisenbako", "賽銭箱 (saisenbako, offertory box)", az=-28, el=30, ground=0.0, shade_at=0.12, shadow_len=0.12, light=(0.55, 0.45, -0.6))
    save(d, "saisenbako", png=sys.argv[1] if len(sys.argv) > 1 else None)
