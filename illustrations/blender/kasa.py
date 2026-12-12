"""傘 (kasa): an ordinary umbrella, open, with eight panels of cloth stretched over ribs, a metal
tip at the top, a straight shaft and a crook handle. Canopy about 95 cm across. References:
SOURCES.md (kasa)."""
import math, sys
from bl import Scene, Vector, catmull, save
import bmesh

N_RIBS = 8
R = 48.0          # canopy radius at the rib tips
APEX = 84.0       # height of the canopy's top
DROP = 21.0       # how far the rib tips hang below the apex
SCALLOP = 3.2     # how far the cloth edge rises between two rib tips
THICK = 0.35


def top(theta, t):
    """A point on the top of the canopy. theta in degrees round the shaft, t from 0 (apex) to 1
    (edge)."""
    frac = (theta % (360 / N_RIBS)) / (360 / N_RIBS)
    bow = math.sin(math.pi * frac)
    r = t * R * (1 - 0.06 * bow * t)                       # the edge pulls in a little between ribs
    z = APEX - DROP * (1.6 * t * t - 0.6 * t ** 3) + SCALLOP * bow * t ** 4
    z -= 1.2 * bow * math.sin(math.pi * t)                 # cloth sags a little between ribs
    a = math.radians(theta)
    return Vector((r * math.cos(a), r * math.sin(a), z))


def build():
    s = Scene()
    NT, NR = 26, N_RIBS * 24
    bm = bmesh.new()
    apex_t = bm.verts.new(top(0, 0))
    apex_b = bm.verts.new(top(0, 0) - Vector((0, 0, THICK)))
    T, B = [], []
    for j in range(1, NT + 1):
        t = j / NT
        T.append([bm.verts.new(top(360 * i / NR, t)) for i in range(NR)])
        B.append([bm.verts.new(top(360 * i / NR, t) - Vector((0, 0, THICK))) for i in range(NR)])
    for i in range(NR):
        k = (i + 1) % NR
        bm.faces.new((apex_t, T[0][i], T[0][k]))
        bm.faces.new((apex_b, B[0][k], B[0][i]))
        for j in range(NT - 1):
            bm.faces.new((T[j][i], T[j + 1][i], T[j + 1][k], T[j][k]))
            bm.faces.new((B[j][k], B[j + 1][k], B[j + 1][i], B[j][i]))
        bm.faces.new((T[-1][i], B[-1][i], B[-1][k], T[-1][k]))
    s._obj("canopy", bm, {"shadow": False}, None, smooth=True)
    # ribs seen on top as seams in the cloth, from the apex to each tip
    seams = []
    for r in range(N_RIBS):
        th = 360 * r / N_RIBS
        seams.append([tuple(top(th, j / 40) + Vector((0, 0, 0.25))) for j in range(1, 41)])
    s.lines("seams", seams, weight="d")
    # ribs under the cloth and the stretchers that hold them out from the runner
    for r in range(N_RIBS):
        th = 360 * r / N_RIBS
        rib = [tuple(top(th, j / 30) - Vector((0, 0, THICK + 0.35))) for j in range(2, 31)]
        s.lines(f"rib{r}", [rib], weight="d")
        a = top(th, 0.5) - Vector((0, 0, THICK + 0.35))
        s.lines(f"str{r}", [[(0, 0, 60.5), tuple(a)]], weight="d")
    # small caps on the rib tips
    for r in range(N_RIBS):
        p = top(360 * r / N_RIBS, 1.0)
        s.ball(f"tip{r}", tuple(p - Vector((0, 0, 0.3))), r=0.75, seg=24, style={"shadow": False})
    # ferrule at the top
    s.lathe("ferrule", [(0, APEX + 6.5), (0.35, APEX + 6.4), (0.55, APEX + 3.0), (1.3, APEX + 0.6), (1.3, APEX - 0.2), (0, APEX - 0.2)], seg=48, style={"shadow": False})
    # shaft and runner, from the handle up into the canopy
    s.tube("shaft", [(0, 0, 12.0), (0, 0, APEX - 0.5)], 0.6, seg=24, style={"shadow": False})
    s.lathe("runner", [(0, 57.0), (1.1, 57.0), (1.2, 57.6), (1.2, 63.0), (0.9, 63.5), (0, 63.5)], seg=48, style={"shadow": False})
    # crook handle: straight grip, then a J-shaped hook
    hook = catmull([(0, 0, 16.0), (0, 0, 6.0), (0.5, 0, 0.5), (3.2, 0, -3.4), (7.0, 0, -3.6),
                    (9.6, 0, -0.8), (10.0, 0, 3.0), (9.6, 0, 4.2)], per=10)
    s.tube("handle", hook, 1.45, seg=28, style={"shadow": False})
    return s


if __name__ == "__main__":
    az = float(sys.argv[2]) if len(sys.argv) > 2 else 20
    el = float(sys.argv[3]) if len(sys.argv) > 3 else -12
    d = build().render("kasa", "傘 (kasa, umbrella)", az=az, el=el, ground=None, shade_at=0.12)
    save(d, "kasa", png=sys.argv[1] if len(sys.argv) > 1 else None)
