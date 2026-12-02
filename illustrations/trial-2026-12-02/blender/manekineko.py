"""招き猫 (maneki-neko), Blender route: a figurine built from rounded forms, with painted details."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, ellipsoid, plane, circle2d

# 千万両 ("ten million ryō"), the writing on the coin: strokes in a 10 x 10 box each, y downward
SEN = [[(7.5, 1.0), (2.5, 2.4)], [(1, 5), (9, 5)], [(5, 2.0), (5, 9.8)]]
MAN = [[(1, 2), (9, 2)], [(4.2, 2), (3.6, 6), (1.2, 9.6)], [(3.9, 4.8), (8, 4.8), (7.6, 8.6), (6.2, 9.4)]]
RYO = [[(1, 1.2), (9, 1.2)], [(1.6, 3.2), (1.6, 9.6)], [(1.6, 3.2), (8.4, 3.2), (8.4, 9.2), (7.4, 9.6)], [(5, 1.2), (5, 7.6)],
       [(3.3, 5.0), (3.3, 7.6), (6.7, 7.6), (6.7, 5.0)]]


def build():
    s = Scene()
    BC, BR = (0, 0, 4.7), (4.7, 4.1, 4.9)
    HC, HR = (0, -0.3, 11.3), (4.8, 4.0, 3.7)
    s.ball("body", BC, 1.0, scale=BR, seg=72)
    s.ball("head", HC, 1.0, scale=HR, seg=72)
    head, body = ellipsoid(HC, HR), ellipsoid(BC, BR)
    # ears
    for sg in (-1, 1):
        M = move(sg * 2.9, 0.1, 13.3) @ rot("Y", sg * 20)
        s.lathe(f"ear{sg}", [(1.75, 0), (0.3, 2.9), (0, 3.0)], seg=32, M=M)
        s.patch(f"earin{sg}", [tuple(M @ Vector(p)) for p in ((-0.85, -1.38, 0.5), (0.85, -1.38, 0.5), (0, -0.62, 2.2))], {"fill": "hd"})
    # haunches and hind feet
    for sg in (-1, 1):
        s.ball(f"haunch{sg}", (sg * 3.5, -0.9, 2.7), 1.0, scale=(2.3, 3.0, 2.7), seg=40)
        FC, FR = (sg * 2.8, -3.9, 0.95), (1.7, 2.1, 0.95)
        s.ball(f"foot{sg}", FC, 1.0, scale=FR, seg=32)
        s.surf_lines(f"toes{sg}", ellipsoid(FC, FR), [[(u, v) for v in range(8, 62, 6)] for u in (-22, 22)], "d")
    # raised paw (the cat's right, our left), bent forward at the wrist
    s.tube("arm_up", catmull([(-3.6, 0.2, 7.2), (-5.9, 0.4, 9.4), (-6.8, 0.3, 12.0), (-6.7, -0.3, 14.3)], per=5),
           [1.4 - 0.012 * i for i in range(16)], seg=24)
    PC, PR = (-6.6, -1.3, 15.0), (1.45, 1.7, 1.3)
    s.ball("paw_up", PC, 1.0, scale=PR, seg=32)
    s.surf_lines("toes_up", ellipsoid(PC, PR), [[(u, v) for v in range(-40, 31, 7)] for u in (-24, 24)], "d")
    # lowered paw, resting on the coin
    s.tube("arm_dn", catmull([(3.3, -1.5, 8.1), (4.4, -2.8, 6.4), (3.9, -3.9, 4.9)], per=6), [1.45 - 0.015 * i for i in range(13)], seg=24)
    QC, QR = (3.5, -4.3, 4.5), (1.4, 1.3, 1.45)
    s.ball("paw_dn", QC, 1.0, scale=QR, seg=32)
    s.surf_lines("toes_dn", ellipsoid(QC, QR), [[(u, v) for v in range(-50, 11, 6)] for u in (-45, -5)], "d")
    # coin (koban), leaning against the belly
    plan = [(2.0 * math.cos(2 * math.pi * i / 48), 3.0 * math.sin(2 * math.pi * i / 48)) for i in range(48)]
    Mk = move(0.2, -4.45, 4.7) @ rot("Z", 6) @ rot("X", 80) @ rot("Z", -6)
    s.prism("koban", plan, 0, 0.4, M=Mk)
    face = plane(Mk @ Vector((0, 0, 0.44)), Mk.to_3x3() @ Vector((1, 0, 0)), Mk.to_3x3() @ Vector((0, 1, 0)))
    s.lines("koban_rim", [[tuple(face(1.62 * math.cos(2 * math.pi * i / 48), 2.6 * math.sin(2 * math.pi * i / 48))[0]) for i in range(49)]], "f")
    k = 0.135
    marks = []
    for j, ch in enumerate((SEN, MAN, RYO)):
        for st in ch:
            marks.append([tuple(face((x - 5) * k, 1.0 - j * 1.55 + (5 - y) * k)[0]) for x, y in st])
    s.lines("koban_text", marks, "f")
    # collar and bell
    cs = [(3.25 + 0.5 * math.cos(2 * math.pi * i / 16), 8.25 + 0.5 * math.sin(2 * math.pi * i / 16)) for i in range(17)]
    s.lathe("collar", cs, seg=64, M=move(0, -0.2, 0), style={"fill": "hd", "shade": False})
    BLC = (0, -3.95, 7.55)
    s.ball("bell", BLC, 0.95, seg=32)
    bell = ellipsoid(BLC, (0.95, 0.95, 0.95))
    s.surf_lines("bell_slit", bell, [[(u, -8) for u in range(-70, 71, 10)], [(0, -8), (0, -60)]], "d")
    # face
    s.eps = 0.04
    for sg in (-1, 1):
        eye = catmull([(sg * 9, 2), (sg * 20, 12), (sg * 32, 4), (sg * 21, -3)], per=7, closed=True)
        s.surf_patch(f"eye{sg}", head, eye, {"fill": None}, rings=3, edge="d")
        s.surf_lines(f"lid{sg}", head, [catmull([(sg * 9, 2), (sg * 20, 12), (sg * 32, 4)], per=8)], "l", lift_by=0.07)
        s.surf_patch(f"pupil{sg}", head, circle2d(sg * 20.5, 4.5, 3.6, 6.0), rings=2, lift_by=0.09)
        s.lines(f"whisk{sg}", [[tuple(head(sg * 30, v0)[0]), tuple(Vector(head(sg * 30, v0)[0]) + Vector((sg * 3.0, -0.5, dz * 0.7)))]
                               for v0, dz in ((-12, 0.7), (-18, 0.0), (-24, -0.7))], "f")
    s.surf_patch("nose", head, [(-3.2, -9), (3.2, -9), (0, -14.5)], rings=2)
    s.surf_lines("mouth", head, [[(0, -14.5), (0, -19)], catmull([(-7, -21), (-3.5, -25), (0, -19), (3.5, -25), (7, -21)], per=6)], "d")
    # calico patches
    s.eps = 0.03
    s.surf_patch("spot_head", head, catmull([(20, 62), (42, 50), (62, 34), (56, 22), (38, 30), (22, 44)], per=5, closed=True), {"fill": "hx"}, rings=5, edge="f")
    s.surf_patch("spot_body", body, circle2d(62, -8, 15, 24), {"fill": "hx"}, rings=5, edge="f")
    return s


if __name__ == "__main__":
    d = build().render("manekineko-b", "招き猫 (maneki-neko, beckoning cat)", az=-14, el=10, ground=0.0, shade_at=-0.25)
    save(d, "manekineko", png=sys.argv[1] if len(sys.argv) > 1 else None)
