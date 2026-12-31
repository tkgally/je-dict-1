"""金魚鉢 (kingyobachi): a round glass goldfish bowl with a frilled rim, water, two goldfish, water
weed and pebbles. The glass is drawn as lines only, so what is inside shows.
References: SOURCES.md (kingyobachi)."""
import math, sys
from bl import Scene, save, catmull

# the glass: (radius, height) from the foot to the neck
WALL = [(4.3, 1.1), (5.7, 1.9), (7.0, 3.4), (7.5, 5.2), (7.2, 7.2), (6.1, 9.0), (4.9, 10.2), (4.7, 10.8),
        (5.1, 11.4), (6.0, 12.0)]


def ring(r, z, a0=0, a1=360, n=120):
    return [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a)), z)
            for a in (a0 + (a1 - a0) * i / n for i in range(n + 1))]


def rim_point(a, dr=0.0, dz=0.0):
    t = math.radians(a)
    w = math.cos(9 * t + math.pi / 2)
    r = 6.2 + .45 * w + dr
    return (r * math.cos(t), r * math.sin(t), 12.25 + .5 * w + dz)


def fish(s, name, cx, cz, size, face, tilt=0.0):
    """A goldfish seen from the side; face = 1 looks right, -1 looks left."""
    c, sn = math.cos(math.radians(tilt)), math.sin(math.radians(tilt))

    def P(x, z, y=0.0):
        x, z = x * size, z * size
        return (cx + face * (x * c - z * sn), -1.0 + y, cz + x * sn + z * c)

    def curve(pts, closed=False):
        return catmull([P(x, z) for x, z in pts], per=10, closed=closed)

    body = curve([(2.0, 0.05), (1.5, .72), (.4, 1.0), (-.7, .72), (-1.45, .22)])
    belly = curve([(2.0, 0.05), (1.55, -.55), (.5, -.92), (-.65, -.66), (-1.45, -.2)])
    tail = curve([(-1.45, .22), (-2.1, .85), (-3.1, 1.25), (-2.75, .55), (-2.3, .05), (-2.85, -.55),
                  (-3.0, -1.2), (-2.1, -.8), (-1.45, -.2)])
    fin = curve([(.7, .96), (.1, 1.6), (-.55, 1.55), (-.55, .8)])
    low = curve([(.55, -.9), (.15, -1.45), (-.3, -1.35), (-.1, -.86)])
    s.lines(name + "outline", [body, belly, tail, fin, low], "l")
    detail = [curve([(1.0, .82), (.72, .2), (.8, -.3), (1.05, -.72)])]                    # gill
    detail.append(curve([(1.98, -.03), (1.7, -.14)]))                                     # mouth
    for x, z in [(.3, .45), (-.15, .15), (.3, -.2), (-.55, .42), (-.6, -.18), (-.15, -.5), (-1.0, .08)]:
        detail.append(curve([(x, z + .24), (x - .2, z), (x, z - .24)]))                   # scales
    for z in (.55, .22, -.22, -.55):
        detail.append(curve([(-1.6, z * .25), (-2.6, z * 1.5)]))                          # tail rays
    s.lines(name + "detail", detail, "d")
    s.patch(name + "eye", [P(1.42 + .22 * math.cos(a), .2 + .22 * math.sin(a), -.05)
                           for a in (2 * math.pi * i / 16 for i in range(16))])


def build():
    s = Scene()
    s.lathe("foot", [(0, 0.15), (3.9, 0.15), (4.5, 0.0), (4.9, 0.3), (4.3, 1.1), (0, 1.1)], seg=128,
            style={"shade": False, "shadow": True})
    wall = catmull(WALL, per=12)
    s.lines("glass", [[(side * r, 0, z) for r, z in wall] for side in (-1, 1)], "l")
    s.lines("rim", [[rim_point(a) for a in range(0, 361, 2)]], "l")
    s.lines("rimlip", [[rim_point(a, -.35, -.12) for a in range(0, 361, 2)]], "d")
    s.lines("neck", [ring(4.7, 10.8, 180, 360)], "d")
    s.lines("water", [ring(6.05, 9.05, 180, 360)], "d")
    s.lines("waterback", [ring(6.05, 9.05, 0, 180)], "f")
    # two streaks of light on the glass
    s.lines("gleam", [[(6.5 * math.cos(math.radians(a)), 6.5 * math.sin(math.radians(a)), z)
                       for a, z in zip((214, 210, 209, 210, 213), (7.9, 7.1, 6.2, 5.3, 4.5))]], "d")
    fish(s, "a", 1.3, 7.2, 1.3, 1, tilt=6)
    fish(s, "b", -2.3, 4.6, 1.0, -1, tilt=-6)
    # water weed rising from the pebbles on the right
    weed = []
    for x0, pts in [(3.6, [(3.7, 3.1), (4.3, 3.9), (3.9, 5.2), (4.7, 7.4)]),
                    (4.0, [(5.0, 3.4), (5.6, 4.0), (5.8, 4.8)])]:
        stem = catmull([(x, 0, z) for x, z in pts], per=8)
        weed.append(stem)
        for i in range(3, len(stem), 3):
            x, _, z = stem[i]
            for dx, dz in [(-.75, .35), (-.5, .7), (.75, .35), (.5, .7)]:
                weed.append([(x, 0, z), (x + dx, 0, z + dz)])
    s.lines("weed", weed, "d")
    pebbles = []
    for x, z, rx, rz in [(-3.7, 2.85, .8, .46), (-2.2, 2.6, .72, .42), (-.7, 2.7, .85, .48), (.9, 2.6, .7, .4),
                         (2.3, 2.7, .72, .44), (3.7, 2.8, .65, .42), (5.0, 3.1, .55, .38), (-5.0, 3.35, .55, .36), (-.1, 3.4, .55, .32)]:
        pebbles.append([(x + rx * math.cos(a), -1.5, z + rz * math.sin(a))
                        for a in (2 * math.pi * i / 24 for i in range(25))])
    s.lines("pebbles", pebbles, "d")
    return s


if __name__ == "__main__":
    d = build().render("kingyobachi", "金魚鉢 (kingyobachi, goldfish bowl)", az=0, el=12, ground=None,
                       canvas="square", margin=14)
    save(d, "kingyobachi", png=sys.argv[1] if len(sys.argv) > 1 else None)
