"""風鈴 (fūrin): a wind chime hung under the eaves in summer. A small glass bell, open at the
bottom, with a clapper inside on a string; a strip of paper on the end of the string catches the
wind and makes the clapper strike the rim."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, ellipsoid, circle2d

R = 3.6


def build():
    s = Scene()
    # the glass: a round globe with a wide mouth at the bottom and a small knob at the top
    k0 = math.asin(3.0 / 3.9)
    wall = [(3.9 * math.sin(a), 3.2 - 3.9 * math.cos(a)) for a in [k0 + (math.pi - k0 - 0.14) * i / 40 for i in range(41)]]
    top = wall[-1][1]
    s.lathe("glass", wall + [(0.5, top + 0.25), (0.62, top + 0.6), (0.4, top + 0.95), (0, top + 1.0)], seg=96, style={"inside": "l"})
    z0 = wall[0][1]
    s.lathe("rim", [(3.0, z0), (3.16, z0 - 0.1), (3.2, z0 + 0.25), (3.05, z0 + 0.4)], seg=96)
    # a simple painted pattern: two wavy lines of water and a few round petals
    glass = ellipsoid((0, 0, 3.2), (3.9, 3.9, 3.9))
    s.surf_lines("wave", glass, [catmull([(u, -22 + 6 * math.sin(math.radians(u * 4.5))) for u in range(-80, 81, 10)], per=4),
                                 catmull([(u, -8 + 6 * math.sin(math.radians(u * 4.5 + 60))) for u in range(-80, 81, 10)], per=4)], "f", lift_by=0.03)
    for j, (u, v) in enumerate(((-34, 24), (0, 34), (36, 20))):
        s.surf_patch(f"dot{j}", glass, circle2d(u, v, 8.5, 8.5, k=16), {"fill": "hd"}, rings=2, edge="f", lift_by=0.03)
    # the string: up to the eaves, and down through the globe to the paper
    s.tube("cord_up", [(0, 0, top + 0.9), (0, 0, top + 3.0), (0, 0, top + 5.0)], 0.07, seg=6)
    s.tube("cord_dn", [(0, 0, 3.0), (0, 0, -2.0), (0, 0, -5.4)], 0.07, seg=6)
    # the clapper: a glass bead on the string, level with the rim it strikes
    s.ball("clapper", (0, 0, z0 - 0.5), 0.75, scale=(1, 1, 1.25), seg=24)
    # the paper strip
    Mp = move(0, 0, -5.4) @ rot("Z", 30)
    s.box("paper", (3.9, 0.06, 12.0), (0, 0, -6.0), M=Mp, style={"shade": False})
    s.lines("paper_tie", [[tuple(Mp @ Vector((0, -0.05, -0.2))), tuple(Mp @ Vector((0, -0.05, -0.9)))]], "f")
    return s


if __name__ == "__main__":
    d = build().render("furin", "風鈴 (fūrin, wind chime)", az=-15, el=-12, ground=None, canvas="tall", shade_at=0.05, margin=16)
    save(d, "furin", png=sys.argv[1] if len(sys.argv) > 1 else None)
