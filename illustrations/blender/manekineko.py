"""招き猫 (maneki-neko): the "beckoning cat", a ceramic figure of a seated cat with one front paw
raised, kept in shops to bring in customers and money. Collar with a bell, and a gold coin (小判)
on the chest. The figure is moulded in one piece, so its parts are fused with soft joins."""
import math, sys
from bl import Scene, Vector, Matrix, catmull, save, rot, move, ellipsoid, plane, circle2d, glyphs


def build():
    s = Scene()
    parts = []
    BC, BR = (0, 0.2, 4.7), (4.5, 4.0, 5.0)              # body: centre, radii
    HC, HR = (0, -0.5, 11.6), (4.9, 4.0, 3.75)           # head
    parts.append(s.ball("body", BC, 1.0, scale=BR, seg=48))
    parts.append(s.ball("chest", (0, -0.4, 7.6), 1.0, scale=(3.6, 3.3, 3.0), seg=40))
    parts.append(s.ball("head", HC, 1.0, scale=HR, seg=48))
    # ears: upright, a little apart, thick at the base
    for sg in (-1, 1):
        M = move(sg * 3.0, -0.2, 13.6) @ rot("Y", sg * 16)
        parts.append(s.lathe(f"ear{sg}", [(0, -0.8), (1.9, -0.8), (1.75, 0.2), (0.9, 2.5), (0.3, 3.2), (0, 3.3)], seg=24,
                             M=M @ Matrix.Diagonal((1, 0.55, 1, 1))))
    # haunches and hind feet, either side
    for sg in (-1, 1):
        parts.append(s.ball(f"haunch{sg}", (sg * 3.3, -0.6, 2.9), 1.0, scale=(2.5, 3.2, 2.9), seg=32))
        parts.append(s.ball(f"hind{sg}", (sg * 3.5, -3.6, 1.0), 1.0, scale=(1.55, 2.2, 1.0), seg=24))
    # the front leg that stays down (the cat's left, our right): straight to the ground
    parts.append(s.tube("leg_dn", catmull([(1.7, -2.4, 8.2), (1.75, -3.3, 5.0), (1.7, -3.7, 1.6)], per=6), [1.5, 1.45, 1.4, 1.35, 1.3, 1.3,
                        1.3, 1.3, 1.3, 1.3, 1.3, 1.3, 1.3], seg=20))
    parts.append(s.ball("paw_dn", (1.7, -4.2, 0.95), 1.0, scale=(1.45, 1.7, 0.95), seg=24))
    cat = s.blend("cat", parts, voxel=0.13, smooth=14)
    # the raised front leg (the cat's right, our left): a long foreleg from low on the chest up past the
    # cheek, paw bent forward. Fused separately from the body, so its whole length is outlined against the torso.
    arm = catmull([(-2.6, -1.6, 5.6), (-3.9, -2.3, 7.6), (-4.9, -2.3, 10.2), (-5.3, -2.0, 12.6), (-5.3, -1.9, 14.2)], per=6)
    PC, PR = (-5.3, -2.7, 15.0), (1.4, 1.65, 1.35)
    leg = s.blend("leg_up", [s.tube("leg_up_t", arm, [1.5 - 0.012 * i for i in range(len(arm))], seg=20),
                             s.ball("paw_up", PC, 1.0, scale=PR, seg=24)], voxel=0.11, smooth=10)
    head = s.snap(cat, ellipsoid(HC, HR))
    body = s.snap(cat, ellipsoid(BC, BR))
    s.eps = 0.035
    # toes
    for name, ob, c, r, us, v0, v1 in (("paw_up", leg, PC, PR, (-22, 22), -45, 30),
                                       ("paw_dn", cat, (1.7, -4.2, 0.95), (1.45, 1.7, 0.95), (-24, 24), 5, 62),
                                       ("hindL", cat, (-3.5, -3.6, 1.0), (1.55, 2.2, 1.0), (-24, 24), 5, 62),
                                       ("hindR", cat, (3.5, -3.6, 1.0), (1.55, 2.2, 1.0), (-24, 24), 5, 62)):
        sf = s.snap(ob, ellipsoid(c, r))
        s.surf_lines("toes_" + name, sf, [[(u, v0 + (v1 - v0) * i / 8) for i in range(9)] for u in us], "d")
    # inside of the ears
    for sg in (-1, 1):
        Me = move(sg * 3.0, -0.2, 13.6) @ rot("Y", sg * 16)
        def front(a_, h_, Me=Me):
            return Me @ Vector((a_, -0.4, h_)), Me.to_3x3() @ Vector((0, -1, 0))
        s.surf_patch(f"earin{sg}", s.snap(cat, front), [(-0.95, 0.5), (0.95, 0.5), (0.12, 2.5), (-0.12, 2.5)], {"fill": "hd"}, rings=3, edge="f")
    # collar and bell
    cs = [(4.3 + 0.5 * math.cos(2 * math.pi * i / 32), 8.7 + 0.55 * math.sin(2 * math.pi * i / 32)) for i in range(33)]
    s.lathe("collar", cs, seg=72, M=move(0, -0.5, 0) @ rot("X", -6) @ Matrix.Diagonal((1.0, 0.9, 1, 1)), style={"fill": "hd", "shade": False})
    BLC = (0, -4.45, 7.75)
    s.ball("bell", BLC, 0.85, seg=32)
    bell = ellipsoid(BLC, (0.85, 0.85, 0.85))
    s.surf_lines("bell_slit", bell, [[(u, -12) for u in range(-70, 71, 10)], [(0, -12), (0, -62)]], "d", lift_by=0.02)
    # coin on the chest, under the bell
    plan = [(1.6 * math.cos(2 * math.pi * i / 48), 2.45 * math.sin(2 * math.pi * i / 48)) for i in range(48)]
    Mk = move(0, -4.25, 4.45) @ rot("X", 82)
    s.prism("koban", plan, 0, 0.35, M=Mk)
    face = plane(Mk @ Vector((0, 0, 0.36)), Mk.to_3x3() @ Vector((1, 0, 0)), Mk.to_3x3() @ Vector((0, 1, 0)))
    s.lines("koban_rim", [[tuple(face(1.33 * math.cos(2 * math.pi * i / 48), 2.16 * math.sin(2 * math.pi * i / 48))[0]) for i in range(49)]], "f")
    s.surf_shapes("koban_text", face, glyphs("千万両", 1.12, vertical=True, gap=0.05), lift_by=0.03, step=0.3)
    # face
    for sg in (-1, 1):
        eye = catmull([(sg * 8, 1), (sg * 17, 10), (sg * 30, 6), (sg * 20, -4)], per=7, closed=True)
        s.surf_patch(f"eye{sg}", head, eye, {"fill": None}, rings=3, edge="f", lift_by=0.05)
        s.surf_lines(f"lid{sg}", head, [catmull([(sg * 7, 0.5), (sg * 17, 10), (sg * 31, 6.5)], per=8)], "l", lift_by=0.09)
        s.surf_patch(f"pupil{sg}", head, circle2d(sg * 18.5, 3.4, 4.6, 6.3), rings=2, lift_by=0.08)
        s.surf_lines(f"whisk{sg}", head, [[(sg * (32 + 22 * t), v0 + dv * t) for t in (0, 0.25, 0.5, 0.75, 1)]
                                          for v0, dv in ((-10, 5), (-15, 0), (-20, -5))], "f")
    s.surf_patch("nose", head, [(-3.0, -8), (3.0, -8), (0, -12.5)], {"fill": "hd"}, rings=2, edge="d")
    s.surf_lines("mouth", head, [[(0, -12.5), (0, -16.5)], catmull([(-7.5, -17.5), (-4, -21.5), (0, -16.5), (4, -21.5), (7.5, -17.5)], per=6)], "d")
    # calico patches
    s.surf_patch("spot_head", head, catmull([(18, 62), (40, 52), (58, 38), (52, 26), (36, 32), (20, 46)], per=5, closed=True),
                 {"fill": "hx"}, rings=5, edge="f")
    s.surf_patch("spot_body", body, circle2d(64, -14, 13, 20), {"fill": "hx"}, rings=5, edge="f")
    return s


if __name__ == "__main__":
    d = build().render("manekineko", "招き猫 (maneki-neko, beckoning cat)", az=-8, el=9, ground=0.0, shade_at=-0.3, shadow_len=0.15, crease=100)
    save(d, "manekineko", png=sys.argv[1] if len(sys.argv) > 1 else None)
