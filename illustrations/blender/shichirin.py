"""七輪 (shichirin): a small round charcoal grill of diatomaceous earth, about 25 cm across, with a
thick rim, two thin metal bands, a sliding air door at the foot, a wire carrying handle and a wire
grill net over glowing charcoal."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

H = 20.0


def radius(z):
    return 9.6 + 3.0 * (z / H)


def side(u, v):
    """u: degrees round the axis (0 = toward -y), v: height."""
    a = math.radians(u)
    d = Vector((math.sin(a), -math.cos(a), 0))
    p = d * radius(v) + Vector((0, 0, v))
    return tuple(p), tuple(d)


def build():
    s = Scene()
    s.eps = 0.06
    R = radius(H)
    prof = [(0, 0), (radius(0) - 0.5, 0), (radius(0), 0.5), (radius(H - 2.2), H - 2.2), (R + 0.7, H - 2.0),
            (R + 0.7, H), (R - 2.9, H), (R - 3.3, H - 4.5), (0, H - 4.5)]
    s.lathe("body", prof, seg=144)
    # two thin metal bands, each two close lines
    for i, z in enumerate((2.2, 3.1, 15.0, 15.9)):
        s.surf_lines(f"band{i}", side, [[(u, z) for u in range(-180, 181, 4)]], weight="d")
    # air door at the foot: an opening with the sliding plate drawn half across it
    def rect(u0, u1, v0, v1, n=8):
        us = [u0 + (u1 - u0) * i / n for i in range(n + 1)]
        return [(u, v0) for u in us] + [(u, v1) for u in reversed(us)]
    s.surf_patch("vent", side, rect(-15, 2, 6.6, 10.4), style={"fill": "k"}, edge="l")
    s.surf_patch("door", side, rect(2, 18, 6.6, 10.4), style={"fill": None}, edge="d", lift_by=0.2)
    # the raised track the door slides in, above and below the opening
    for i, v in enumerate((5.9, 11.1)):
        path = [tuple(Vector(side(u, v)[0]) + Vector(side(u, v)[1]) * 0.35) for u in range(-19, 22, 2)]
        s.tube(f"track{i}", path, 0.5, seg=10, style={"shadow": False, "contour": "d"})
    s.surf_lines("grip", side, [[(10, 7.4), (10, 9.6)]], weight="l", lift_by=0.4)
    # charcoal in the hollow: broken lengths of stick charcoal lying at different angles
    sticks = [(-4.5, -2.0, 25), (-0.5, -5.0, -15), (4.0, -2.8, 60), (4.8, 2.2, -40), (0.8, 4.6, 10),
              (-4.0, 3.4, 100), (0.0, 0.0, -65), (-6.2, 0.8, 75), (1.8, -1.6, 35)]
    for i, (x, y, a) in enumerate(sticks):
        dx, dy = 2.5 * math.cos(math.radians(a)), 2.5 * math.sin(math.radians(a))
        z = H - 3.2 + (0.6 if i in (6, 8) else 0.0)
        s.tube(f"coal{i}", [(x - dx, y - dy, z), (x, y, z + 0.25), (x + dx, y + dy, z)], [1.15, 1.35, 1.05], seg=8,
               style={"fill": "hx", "shadow": False, "contour": "d"})
    # grill net resting on the rim: a wire ring and two sets of wires
    net = R - 0.9
    ring = [(net * math.cos(2 * math.pi * k / 72), net * math.sin(2 * math.pi * k / 72), H + 0.45) for k in range(73)]
    s.tube("ring", ring, 0.38, seg=10, caps=False, style={"shadow": False, "contour": "d"})
    wires = []
    for c in [-9.0, -6.0, -3.0, 0.0, 3.0, 6.0, 9.0]:
        h = math.sqrt(net * net - c * c)
        wires.append([(c, -h + 2 * h * i / 40, H + 0.55) for i in range(41)])
        wires.append([(-h + 2 * h * i / 40, c, H + 0.5) for i in range(41)])
    s.lines("wires", wires, weight="d")
    # wire handle: from two lugs, hanging down across the front-left
    lugs = [(-58, H - 3.3), (52, H - 3.3)]
    path = []
    for i in range(41):
        t = i / 40
        u = lugs[0][0] + (lugs[1][0] - lugs[0][0]) * t
        v = lugs[0][1] - 3.9 * math.sin(math.pi * t)
        p, n = side(u, v)
        path.append(tuple(Vector(p) + Vector(n) * (0.5 + 1.1 * math.sin(math.pi * t))))
    s.tube("handle", path, 0.3, seg=10, style={"shadow": False, "contour": "d"})
    for i, (u, v) in enumerate(lugs):
        p, n = side(u, v)
        s.ball(f"lug{i}", tuple(Vector(p) + Vector(n) * 0.3), 1.25, seg=16, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("shichirin", "七輪 (shichirin, charcoal grill)", az=12, el=31, ground=0.0, shadow_len=0.18)
    save(d, "shichirin", png=sys.argv[1] if len(sys.argv) > 1 else None)
