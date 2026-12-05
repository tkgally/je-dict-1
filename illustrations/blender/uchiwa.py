"""団扇 (uchiwa): a flat, non-folding round fan. Thin split-bamboo ribs fan out from the top of a
bamboo handle; paper is pasted over their upper part, and the bare ribs show below it, held by a
curved bamboo bow that runs from the handle out to the corners of the paper. About 38 cm long.

Built flat in the (x, y) plane, y up, then stood upright."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

HUB = (0.0, 13.0)           # top of the handle, where the ribs split
T = 0.18                    # thickness of the paper face
UP = rot("X", 90)           # stand the plan up: plan y becomes height


def face_outline():
    """The paper: wider above, rounded at the top, with an arched lower edge."""
    side = catmull([(11.2, 16.2), (12.4, 21.0), (12.5, 26.5), (11.2, 31.8), (8.4, 35.9), (4.4, 38.0), (0.0, 38.6)], per=10)
    right = side
    left = [(-x, y) for x, y in reversed(side)][1:]
    arch = catmull([(-11.2, 16.2), (-6.0, 18.4), (0.0, 19.4), (6.0, 18.4), (11.2, 16.2)], per=10)[1:-1]
    # go round: up the right side, over the top, down the left side, then along the arch back to the right
    return right + left + arch


def arch_point(t):
    """A point on the paper's lower edge, t from -1 (left corner) to 1 (right corner)."""
    pts = catmull([(-11.2, 16.2), (-6.0, 18.4), (0.0, 19.4), (6.0, 18.4), (11.2, 16.2)], per=40)
    i = (t + 1) / 2 * (len(pts) - 1)
    a = pts[int(math.floor(i))]
    b = pts[min(len(pts) - 1, int(math.floor(i)) + 1)]
    f = i - math.floor(i)
    return (a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)


def build():
    s = Scene()
    s.eps = 0.06
    plan = face_outline()
    s.prism("face", plan, -T / 2, T / 2, M=UP, style={"shade": False})
    # the ribs: bare between the hub and the paper, and faintly seen through the paper above it
    n = 31
    bare, under = [], []
    for k in range(n):
        t = -1 + 2 * k / (n - 1)
        ex, ey = arch_point(t * 0.985)
        hx, hy = HUB[0] + 0.5 * t, HUB[1] + 0.35
        bare.append([tuple(UP @ Vector((hx + (ex - hx) * u, hy + (ey - hy) * u, 0.0))) for u in (0.0, 1.0)])
        # on the paper the rib carries on outward, to just short of the rim
        ang = math.atan2(ey - HUB[1], ex - HUB[0])
        far = 0.0
        for r in [i * 0.2 for i in range(60, 160)]:
            px, py = HUB[0] + r * math.cos(ang), HUB[1] + r * math.sin(ang)
            if inside(plan, px, py):
                far = r
        near = math.hypot(ex - HUB[0], ey - HUB[1]) + 0.6
        if far > near + 2:
            stop = far - 0.7
            for zz in (T / 2 + s.eps, -T / 2 - s.eps):
                under.append([tuple(UP @ Vector((HUB[0] + r * math.cos(ang), HUB[1] + r * math.sin(ang), zz)))
                              for r in (near, stop)])
    s.lines("ribs", bare, "d")
    s.lines("ribs_paper", under, "f")
    # the bow: a thin bent strip of bamboo from the hub out to each corner of the paper
    for sg in (-1, 1):
        path = catmull([(0.0, HUB[1] + 0.2), (sg * 3.5, 13.0), (sg * 7.5, 13.6), (sg * 10.3, 15.0), (sg * 11.0, 16.3)], per=10)
        s.tube(f"bow{sg}", [tuple(UP @ Vector((x, y, 0.0))) for x, y in path], 0.17, seg=12, style={"shadow": False})
    # the handle: a flat stick of split bamboo with a rounded end
    hw, ht = 0.85, 0.45
    stick = [(-hw, 0.6), (-hw * 0.7, 0.0), (hw * 0.7, 0.0), (hw, 0.6), (hw * 0.9, HUB[1] + 0.4), (-hw * 0.9, HUB[1] + 0.4)]
    s.prism("handle", stick, -ht, ht, M=UP)
    return s


def inside(poly, x, y):
    c = False
    j = len(poly) - 1
    for i in range(len(poly)):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi + 1e-12) + xi:
            c = not c
        j = i
    return c


if __name__ == "__main__":
    d = build().render("uchiwa", "団扇 (uchiwa, round fan)", az=6, el=6, ground=None, canvas="square", shade_at=0.1, margin=12)
    save(d, "uchiwa", png=sys.argv[1] if len(sys.argv) > 1 else None)
