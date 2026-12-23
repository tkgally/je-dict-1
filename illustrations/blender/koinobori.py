"""鯉のぼり (koinobori): carp streamers flying from a pole, as for Children's Day. From the top: a
wheel on the pole tip, a streamer of long cloth ribbons (吹き流し), then three carp-shaped windsocks
of falling size, each open at the mouth, with a large round eye, scales and a forked tail."""
import math, sys
from bl import Scene, save, catmull

X0 = 6.0                                   # the mouths, clear of the pole so the bridle cords show


def wave(x, z0, amp, phase):               # the gentle ripple of cloth in the wind
    t = max(0.0, x - X0)
    return z0 + amp * math.sin(t / 4.2 + phase) * min(1.0, t / 8.0) - 0.04 * t


def carp(s, name, z0, L, R, phase):
    n = 60
    def rad(u):                            # u: 0 at the mouth, 1 at the root of the tail
        return R * (0.86 + 0.14 * math.sin(min(u / 0.3, 1.0) * math.pi / 2)) if u < 0.3 else R * (1.0 - 0.55 * ((u - 0.3) / 0.7) ** 1.4)
    xs = [X0 + L * i / n for i in range(n + 1)]
    s.tube(name, [(x, 0, wave(x, z0, 1.0, phase)) for x in xs], [rad(i / n) for i in range(n + 1)],
           seg=64, caps=False, squash=1.0)

    def surf(x, th):                       # th: degrees up from the side that faces the viewer
        u = min(max((x - X0) / L, 0.0), 1.0)
        r, a = rad(u), math.radians(th)
        return ((x, -r * math.cos(a), wave(x, z0, 1.0, phase) + r * math.sin(a)), (0, -math.cos(a), math.sin(a)))

    def circle(cx, cth, rr, k=28):         # a round mark of radius rr (scene units) on the skin
        r = rad((cx - X0) / L)
        return [(cx + rr * math.cos(2 * math.pi * i / k), cth + math.degrees(rr * math.sin(2 * math.pi * i / k) / r))
                for i in range(k)]

    ex = X0 + R * 1.15
    ring = circle(ex, 12, R * 0.52)
    s.surf_lines(name + "eye", surf, [ring + [ring[0]]], "d", lift_by=0.06)
    s.surf_patch(name + "pupil", surf, circle(ex + R * 0.05, 12, R * 0.26), lift_by=0.08)
    # the gill line behind the head, and the rim of the mouth
    s.surf_lines(name + "gill", surf, [[(X0 + R * 2.1 + R * 0.55 * math.cos(math.radians(t)), t) for t in range(-80, 81, 5)]],
                 "d", lift_by=0.06)
    s.surf_lines(name + "lip", surf, [[(X0 + R * 0.28, t) for t in range(-90, 91, 5)]], "d", lift_by=0.06)
    # scales: rows of half circles, convex toward the tail
    step, row = R * 0.95, 0
    x = X0 + R * 3.0
    while x < X0 + L - R * 0.8:
        r = rad((x - X0) / L)
        arcs = []
        for th in ((-48, -16, 16, 48) if row % 2 == 0 else (-32, 0, 32)):
            arcs.append([(x + step * 0.62 * math.cos(math.radians(t)), th + 16 * math.sin(math.radians(t)))
                         for t in range(-90, 91, 10)])
        s.surf_lines(f"{name}sc{row}", surf, arcs, "d", lift_by=0.05)
        x += step
        row += 1
    # forked tail
    xe = X0 + L
    ze, re = wave(xe, z0, 1.0, phase), rad(1.0)
    slope = (wave(xe, z0, 1.0, phase) - wave(xe - 1, z0, 1.0, phase))
    pts = [(-0.3, re), (R * 1.35, re + R * 0.6), (R * 0.55, 0), (R * 1.35, -re - R * 0.6), (-0.3, -re)]
    s.prism(name + "tail", [(xe + dx, ze + dz + slope * dx) for dx, dz in pts], -0.15, 0.15,
            M=__import__("bl").rot("X", 90))
    # the cord from the mouth to the pole
    zm = wave(X0, z0, 1.0, phase)
    s.tube(name + "tie", [(0, 0.2, zm - 0.45), (0, 0.2, zm + 0.45)], 0.95)
    s.lines(name + "cord", [[(0, 0, zm), (X0 + 0.1, 0, zm + R * 0.82)], [(0, 0, zm), (X0 + 0.1, 0, zm - R * 0.82)]], "d")


def build():
    s = Scene()
    s.eps = 0.05
    s.tube("pole", [(0, 0.2, 1.0), (0, 0.2, 45.0)], 0.55)
    # the wheel at the tip
    for i in range(8):
        a = math.radians(i * 45 + 10)
        s.tube(f"spoke{i}", [(0, -0.2, 45.6), (2.6 * math.cos(a), -0.2, 45.6 + 2.6 * math.sin(a))], 0.14, seg=8)
        s.ball(f"tip{i}", center=(2.6 * math.cos(a), -0.2, 45.6 + 2.6 * math.sin(a)), r=0.42, seg=24)
    s.ball("hub", center=(0, -0.3, 45.6), r=0.8)
    # the ribbon streamer: a short cloth ring and long strips
    zf = 39.5
    s.tube("ring", [(X0, 0, zf), (X0 + 2.6, 0, zf)], 2.4, seg=48, caps=False)
    s.tube("ftie", [(0, 0.2, zf - 0.45), (0, 0.2, zf + 0.45)], 0.95)
    s.lines("ringcord", [[(0, 0, zf), (X0 + 0.1, 0, zf + 2.0)], [(0, 0, zf), (X0 + 0.1, 0, zf - 2.0)]], "d")
    for k, dz in enumerate((1.75, 0.6, -0.55, -1.7)):
        xs = [X0 + 2.6 + i * 0.4 for i in range(46)]
        mid = [(x, wave(x, zf, 0.9, 0.5) + dz * (1 + (x - X0 - 2.6) * 0.016)) for x in xs]
        s.prism(f"rib{k}", [(x, z + 0.42) for x, z in mid] + [(x, z - 0.42) for x, z in reversed(mid)],
                -0.1, 0.1, M=__import__("bl").rot("X", 90))
    carp(s, "black", 31.0, 23.0, 3.7, 0.4)
    carp(s, "red", 21.0, 19.5, 3.1, 1.5)
    carp(s, "child", 12.4, 15.5, 2.5, 2.6)
    return s


if __name__ == "__main__":
    d = build().render("koinobori", "鯉のぼり (koinobori, carp streamers)", az=-18, el=6, ground=None, shade_at=-0.05,
                       light=(0.3, 0.6, -0.6))
    save(d, "koinobori", png=sys.argv[1] if len(sys.argv) > 1 else None)
