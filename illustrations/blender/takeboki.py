"""竹箒 (takebouki): the Japanese yard broom: a long bamboo handle with a sheaf of bare bamboo twigs
tied round its end in two or three places, the twig tips spreading loose. References: SOURCES.md (竹箒)."""
import math, random, sys
from bl import Scene, save

TOP = 40.0   # where the sheaf is first tied


def build():
    s = Scene()
    random.seed(11)
    # handle with its joints
    s.tube("handle", [(0, 0, TOP - 2), (0, 0, 92)], [1.5, 1.35], seg=32, caps=True, style={"shadow": False})
    for k, z in enumerate((52.0, 68.0, 83.0)):
        s.tube(f"joint{k}", [(1.68 * math.cos(2 * math.pi * i / 36), 1.68 * math.sin(2 * math.pi * i / 36), z) for i in range(37)],
               0.3, seg=10, caps=False, style={"shadow": False})
    # the tied part of the sheaf: a narrow cone of twig butts
    def r_at(z):
        return 2.6 + (TOP - z) * 0.2
    s.lathe("neck", [(0, 27.0), (r_at(27) - 0.3, 27.0), (r_at(TOP), TOP), (0, TOP)], seg=96, style={"shadow": False})
    for i in range(17):
        a = math.radians(188 + 164 * i / 16)
        s.lines(f"butt{i}", [[((r_at(z) + 0.1) * math.cos(a), (r_at(z) + 0.1) * math.sin(a), z) for z in (27.0, TOP + random.uniform(0.3, 2.6))]], weight="d")
    for k, z in enumerate((36.5, 29.0)):
        s.tube(f"tie{k}", [((r_at(z) + 0.45) * math.cos(2 * math.pi * i / 48), (r_at(z) + 0.45) * math.sin(2 * math.pi * i / 48), z) for i in range(49)],
               0.5, seg=12, caps=False, style={"shadow": False})
    # loose twigs, spreading to the floor, with a few side shoots
    twigs = []
    n = 47
    for i in range(n):
        t = i / (n - 1) * 2 - 1                      # -1 (left) .. 1 (right)
        y = -random.uniform(0.5, 4.0)
        end = (t * 17.5 + random.uniform(-0.8, 0.8), y, random.uniform(0.0, 7.0))
        path = [(t * r_at(27), y, 27.5)]
        for f in (0.35, 0.68):                       # a slight crook on the way down, as twigs have
            bow = t * 2.0 * f * (1 - f)
            path.append((t * r_at(27) + f * (end[0] - t * r_at(27)) - bow + random.uniform(-0.45, 0.45), y,
                         27.5 + f * (end[2] - 27.5)))
        twigs.append(path + [end])
    s.lines("twigs", twigs, weight="d")
    return s


if __name__ == "__main__":
    d = build().render("takeboki", "竹箒 (takebouki, bamboo broom)", az=0, el=10, ground=None, canvas="tall",
                       shade_at=-1.0, margin=14)
    save(d, "takeboki", png=sys.argv[1] if len(sys.argv) > 1 else None)
