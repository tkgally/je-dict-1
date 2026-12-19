"""やかん (yakan): a stovetop kettle for boiling water. The common Japanese kind: a round aluminium
body about 24 cm across, a wide stepped lid with a small black knob, a spout that leaves the lower
belly and curves up, and a bail handle (wire arms and a black grip) that arches over the lid in
the same plane as the spout, hinged on two lugs at the shoulder."""
import math, sys
from bl import Scene, Vector, catmull, save


def interp(prof, y):
    """Radius of a (r, y) profile at height y (profile listed with y rising)."""
    for (r0, y0), (r1, y1) in zip(prof, prof[1:]):
        if y0 <= y <= y1 and y1 > y0:
            return r0 + (r1 - r0) * (y - y0) / (y1 - y0)
    return None


def build():
    s = Scene()
    # body: a flat base, a full round belly, a short neck with a rolled rim
    belly = catmull([(9.4, 0.35), (11.2, 2.2), (12.0, 5.6), (11.5, 9.4), (9.6, 12.2), (7.9, 13.4)], per=12)
    s.lathe("body", [(0, 0.0), (8.6, 0.0), (9.0, 0.1)] + belly + [(7.6, 13.9), (7.75, 14.15), (7.45, 14.3), (7.2, 14.0), (0, 14.0)], seg=144)
    # lid: a wide stepped disc with a low dome and a small black knob
    lid = [(7.55, 14.15), (7.65, 14.5), (7.2, 14.65), (6.9, 14.95), (5.6, 15.1), (5.3, 15.45), (3.2, 15.75), (1.5, 15.85)]
    s.lathe("lid", lid + [(0, 15.85)], seg=144)
    s.lathe("knob", [(1.45, 15.8), (1.55, 16.3), (1.7, 17.0), (1.35, 17.5), (0, 17.55)], seg=64, style={"fill": "k", "shadow": False})
    # spout: leaves the lower belly on -x, swells where it meets the body, curves up to a small mouth
    prof = [(r, y) for r, y in belly]
    path, radii = [], []
    k = 18
    for i in range(k + 1):
        t = i / k
        x = -(9.6 + 8.0 * math.sin(t * math.pi / 2) ** 0.9)
        z = 4.0 + 10.8 * t ** 1.35
        path.append((x, 0, z))
        radii.append(1.9 - 1.15 * t + 1.0 * math.exp(-t * 5.0))
    s.tube("spout", path, radii, seg=40, caps=False)
    # lugs: small plates on the shoulder at +x and -x, where the bail is hinged
    for side, name in ((1, "lugR"), (-1, "lugL")):
        s.box(name, (0.8, 2.8, 2.6), center=(side * 8.3, 0, 13.0), style={"shadow": False})
    # bail: wire arms from the lugs up to a black grip that arches over the lid
    for side, name in ((1, "armR"), (-1, "armL")):
        arm = []
        for i in range(13):
            t = i / 12
            x = side * (8.6 + 0.9 * math.sin(t * math.pi) - 2.0 * t * t)
            z = 13.2 + 10.0 * t
            arm.append((x, 0, z))
        s.tube(name, arm, 0.3, seg=16, caps=True, style={"shadow": False})
    grip = []
    for i in range(25):
        t = i / 24
        x = -6.4 + 12.8 * t
        z = 23.0 + 1.6 * math.sin(t * math.pi)
        grip.append((x, 0, z))
    s.tube("grip", grip, 0.85, seg=24, caps=True, style={"fill": "k", "shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("yakan", "やかん (yakan, kettle)", az=-38, el=20, ground=0.0, shade_at=0.12, shadow_len=0.1)
    save(d, "yakan", png=sys.argv[1] if len(sys.argv) > 1 else None)
