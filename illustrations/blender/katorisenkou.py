"""蚊取り線香 (katori senkō): a mosquito coil. A flat spiral of incense about 12 cm across, held on a
thin pin over a shallow metal dish that catches the ash; the outer end is lit and a thin line of smoke
rises from it."""
import math, sys
from bl import Scene, Vector, catmull, save


def build():
    s = Scene()
    # dish: shallow and wider than the coil, with a low rounded rim, to catch the ash
    s.lathe("dish", [(0, 0.0), (6.8, 0.0), (7.5, 0.25), (8.1, 0.95), (8.35, 1.15), (8.15, 1.2), (7.7, 0.55), (6.9, 0.3), (0, 0.3)], seg=144)
    # a thin metal pin, standing on a small plate, that holds the coil up off the dish
    s.tube("clip", [(0.9, 0, 0.3), (0.9, 0, 3.9)], 0.28, seg=16, caps=True, style={"shadow": False})
    s.box("foot", (1.6, 1.6, 0.25), center=(0.9, 0, 0.42), style={"shadow": False})
    # coil: a round strand wound in three turns, held flat on the pin above the dish
    turns = 3.0
    n = 520
    path = []
    for i in range(n + 1):
        t = i / n
        a = t * turns * 2 * math.pi
        r = 0.9 + 5.4 * t
        path.append((r * math.cos(a), r * math.sin(a), 3.6))
    s.tube("coil", path, 0.36, seg=18, caps=True, style={"shadow": True})
    # the lit tip: a small dark ember at the outer end
    s.ball("ember", path[-1], r=0.55, seg=24, style={"fill": "k", "shadow": False})
    # smoke: a thin wavering line rising from the lit outer end
    end = Vector(path[-1])
    smoke = []
    for i in range(40):
        t = i / 39
        smoke.append((end.x + 0.6 * math.sin(t * 9.0) * t, end.y + 0.3 * math.cos(t * 7.0) * t, end.z + 0.4 + 9.0 * t))
    s.lines("smoke", [smoke], weight="f")
    return s


if __name__ == "__main__":
    d = build().render("katorisenkou", "蚊取り線香 (katori senkō, mosquito coil)", az=-25, el=34, ground=0.0, shade_at=0.12, shadow_len=0.06)
    save(d, "katorisenkou", png=sys.argv[1] if len(sys.argv) > 1 else None)
