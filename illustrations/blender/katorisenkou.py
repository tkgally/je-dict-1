"""蚊取り線香 (katori senkō): a mosquito coil. A flat spiral of incense about 12 cm across, held on a
thin pin over a shallow metal dish that catches the ash; the outer end is lit and a thin line of smoke
rises from it."""
import math, sys
from bl import Scene, Vector, catmull, save


def build():
    s = Scene()
    # dish: shallow and wider than the coil, with a low rounded rim, to catch the ash
    s.lathe("dish", [(0, 0.0), (6.8, 0.0), (7.5, 0.25), (8.1, 0.95), (8.35, 1.15), (8.15, 1.2), (7.7, 0.55), (6.9, 0.3), (0, 0.3)], seg=144)
    # the usual tin stand: a foot on the dish and a broad upright tab that passes up through
    # the slot in the centre of the coil
    s.box("tab", (0.7, 0.2, 1.9), center=(0, -0.05, 4.4), style={"shadow": False})
    # coil: a flat strip, wider than it is thick, wound in three turns from a broad centre piece
    turns = 3.0
    n = 520
    path = []
    for i in range(n + 1):
        t = i / n
        a = t * turns * 2 * math.pi
        r = 1.05 + 5.3 * t
        path.append((r * math.cos(a), r * math.sin(a), 3.75))
    s.tube("coil", path, 0.62, seg=8, caps=True, squash=0.45, style={"shadow": True, "fill": "hl"})
    s.ball("heart", (0.35, 0, 3.75), r=0.85, scale=(1.1, 0.8, 0.34), seg=32, style={"shadow": False, "fill": "hl"})
    # the lit tip: a small dark ember at the outer end
    s.ball("ember", path[-1], r=0.46, seg=24, style={"fill": "k", "shadow": False})
    # smoke: a thin wavering line rising from the lit outer end
    end = Vector(path[-1])
    smoke = []
    for i in range(40):
        t = i / 39
        smoke.append((end.x + 0.6 * math.sin(t * 9.0) * t, end.y + 0.3 * math.cos(t * 7.0) * t, end.z + 0.4 + 9.0 * t))
    s.lines("smoke", [smoke, [(x + 0.55, y, z + 0.5) for x, y, z in smoke[4:32]]], weight="f")
    return s


if __name__ == "__main__":
    d = build().render("katorisenkou", "蚊取り線香 (katori senkō, mosquito coil)", az=-20, el=40, ground=0.0, shade_at=0.12, shadow_len=0.06)
    save(d, "katorisenkou", png=sys.argv[1] if len(sys.argv) > 1 else None)
