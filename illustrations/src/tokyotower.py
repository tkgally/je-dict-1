"""東京タワー (Tokyo Tower): front elevation, generated from the tower's real proportions."""
from kit import Drawing, poly, smooth

# Heights in metres above the ground; the tower is 333 m tall.
GROUND_Y, PX = 306, 0.885          # canvas y of the ground, pixels per metre
CX = 80


def Y(h):
    return GROUND_Y - h * PX


def half(h):
    """Half-width of the tower at height h (metres): wide splayed legs, slender shaft."""
    return 4.6 + 43.0 * (1 - min(h, 250) / 250) ** 2.25


def leg(h):
    """Width of one leg as seen from the front."""
    return max(3.0, 13.5 - 0.075 * h)


def X(m):
    return CX + m * PX


def draw():
    d = Drawing("tokyotower", "東京タワー (Tokyo Tower)", canvas="tall")
    hs = [i * 2.5 for i in range(0, 101)]
    outer = [(half(h), h) for h in hs]
    sil = poly([(X(-w), Y(h)) for w, h in outer] + [(X(w), Y(h)) for w, h in outer[::-1]], True)
    d.path(sil, "w")
    tc = d.clip(sil)
    # paint bands: the orange sections of the upper tower are hatched, the white ones left plain
    d.note("orange paint bands (hatched)")
    for a, b in ((150, 172), (192, 212), (232, 250)):
        d.hatch(poly([(X(-half(a)), Y(a)), (X(half(a)), Y(a)), (X(half(b)), Y(b)), (X(-half(b)), Y(b))], True), "l", clip=tc)
    # lattice: levels, cross bracing
    d.note("lattice")
    levels, h, step = [0.0], 0.0, 19.0
    while h + step < 250:
        h += step
        levels.append(h)
        step = max(7.5, step * 0.93)
    levels.append(250.0)
    ARCH = 58.0                                       # the legs join above this height
    fine, mid = [], []
    for a, b in zip(levels, levels[1:]):
        wa, wb = half(a), half(b)
        if b <= ARCH + 1:                             # separate legs
            for s in (-1, 1):
                ia, ib = wa - leg(a), wb - leg(b)
                fine.append(f"M{X(s * wa):.1f},{Y(a):.1f} L{X(s * ib):.1f},{Y(b):.1f} M{X(s * ia):.1f},{Y(a):.1f} L{X(s * wb):.1f},{Y(b):.1f}")
                mid.append(f"M{X(s * wb):.1f},{Y(b):.1f} L{X(s * ib):.1f},{Y(b):.1f}")
        else:
            bays = 4 if b < 125 else 2
            for i in range(bays):
                xa0, xa1 = -wa + 2 * wa * i / bays, -wa + 2 * wa * (i + 1) / bays
                xb0, xb1 = -wb + 2 * wb * i / bays, -wb + 2 * wb * (i + 1) / bays
                fine.append(f"M{X(xa0):.1f},{Y(a):.1f} L{X(xb1):.1f},{Y(b):.1f} M{X(xa1):.1f},{Y(a):.1f} L{X(xb0):.1f},{Y(b):.1f}")
                if 0 < i:
                    fine.append(f"M{X(xa0):.1f},{Y(a):.1f} L{X(xb0):.1f},{Y(b):.1f}")
            mid.append(f"M{X(-wb):.1f},{Y(b):.1f} L{X(wb):.1f},{Y(b):.1f}")
    d.path(" ".join(fine), "f")
    d.path(" ".join(mid), "d")
    # inner edges of the legs and the arch between them
    for s in (-1, 1):
        d.path(poly([(X(s * (half(h) - leg(h))), Y(h)) for h in hs if h <= ARCH]), "d")
    w0 = half(0) - leg(0)
    wt = half(ARCH) - leg(ARCH)
    d.path(f"M{X(-w0 + 4):.1f},{Y(0):.1f} C{X(-w0 + 6):.1f},{Y(40):.1f} {X(-wt * 0.9):.1f},{Y(ARCH - 4):.1f} {X(0):.1f},{Y(ARCH - 4):.1f} "
           f"C{X(wt * 0.9):.1f},{Y(ARCH - 4):.1f} {X(w0 - 6):.1f},{Y(40):.1f} {X(w0 - 4):.1f},{Y(0):.1f}", "d")
    d.path(f"M{X(-wt):.1f},{Y(ARCH):.1f} L{X(wt):.1f},{Y(ARCH):.1f}", "d")
    # outline
    d.path(poly([(X(-w), Y(h)) for w, h in outer]), "l")
    d.path(poly([(X(w), Y(h)) for w, h in outer]), "l")
    # main deck (two floors, about 120-150 m) and top deck (about 250 m)
    d.note("observation decks")
    a, b, w = 124, 150, 17.5
    d.path(poly([(X(-w + 1.5), Y(a)), (X(-w), Y(a + 5)), (X(-w), Y(b)), (X(w), Y(b)), (X(w), Y(a + 5)), (X(w - 1.5), Y(a))], True), "o")
    for h0 in (128.5, 139.5):
        d.path(poly([(X(-w + 1.8), Y(h0)), (X(-w + 1.8), Y(h0 + 6.5)), (X(w - 1.8), Y(h0 + 6.5)), (X(w - 1.8), Y(h0))], True), "k")
        d.path(" ".join(f"M{X(x):.1f},{Y(h0):.1f} V{Y(h0 + 6.5):.1f}" for x in (-10.5, -5.2, 0, 5.2, 10.5)), "wl")
    a, b, w = 246, 258, 8.2
    d.path(poly([(X(-w + 1.5), Y(a)), (X(-w), Y(a + 3)), (X(-w), Y(b)), (X(w), Y(b)), (X(w), Y(a + 3)), (X(w - 1.5), Y(a))], True), "o")
    d.path(poly([(X(-w + 1.6), Y(249.5)), (X(-w + 1.6), Y(255)), (X(w - 1.6), Y(255)), (X(w - 1.6), Y(249.5))], True), "k")
    # antenna mast
    d.note("antenna")
    for a, b, w, hatched in ((258, 276, 4.0, True), (276, 292, 3.0, False), (292, 306, 2.0, True)):
        box = poly([(X(-w), Y(a)), (X(-w), Y(b)), (X(w), Y(b)), (X(w), Y(a))], True)
        d.path(box, "i")
        if hatched:
            d.hatch(box, "l")
        else:
            d.path(f"M{X(-w):.1f},{Y((a + b) / 2):.1f} H{X(w):.1f}", "f")
    d.path(f"M{X(0):.1f},{Y(306):.1f} V{Y(333):.1f}", "l")
    # ground
    d.path(f"M14,{GROUND_Y + 0.5} H146", "d")
    return d
