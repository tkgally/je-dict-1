"""箸 (hashi): a pair of Japanese chopsticks, about 23 cm long, round in section and tapering to
fine pointed tips (Japanese chopsticks are pointed, unlike blunt Chinese ones), resting with their
tips on a small ceramic 箸置き (chopstick rest) shaped like a pillow with a dip in the middle.

The chopsticks lie along +x, tips toward +x; the rest lies across them along y."""
import math, sys
from bl import Scene, save, rot, move

L = 23.0          # chopstick length
R0 = 0.42         # radius at the top end
RT = 0.10         # radius just short of the tip
REST_X = 18.6     # where the tips rest, measured along the chopstick from its top end
GAP = 0.8        # half the distance between the two chopsticks


def stick_profile():
    """(radius, height) along the chopstick: a flat top end, a straight grip with a lacquer band,
    then a long even taper to a fine rounded point."""
    p = [(0.0, 0.0), (R0 * 0.85, 0.0), (R0, 0.15), (R0, 7.0), (R0 * 0.96, 7.05), (R0 * 0.96, 7.6), (R0, 7.65)]
    n = 24
    for i in range(1, n + 1):
        z = 7.65 + (L - 0.4 - 7.65) * i / n
        r = R0 + (RT - R0) * i / n
        p.append((r, z))
    p += [(RT * 0.7, L - 0.15), (0.0, L)]
    return p


def rest_profile():
    """The rest, spun round its long axis: fuller at each end, a shallow dip in the middle."""
    return [(0.0, -2.6), (0.5, -2.55), (0.8, -2.25), (0.86, -1.7), (0.7, -0.9), (0.6, 0.0),
            (0.7, 0.9), (0.86, 1.7), (0.8, 2.25), (0.5, 2.55), (0.0, 2.6)]


def build():
    s = Scene()
    s.eps = 0.03
    # the rest: lying on the ground along y, centred at x = REST_X
    rc = 0.86                                  # its centre height = its largest radius
    s.lathe("rest", rest_profile(), seg=64, M=move(REST_X, 0.0, rc) @ rot("X", 90), smooth_profile=True)
    top_mid = rc + 0.6                          # height of the dip
    prof = stick_profile()
    grip = [q for q in prof if q[1] <= 7.0] + [(0.0, 7.0)]
    rest = [(0.0, 7.0)] + [q for q in prof if q[1] >= 7.0]
    # each chopstick: top end on the ground, resting on the dip near its tip
    for k, y in enumerate((-GAP, GAP)):
        h_rest = top_mid + (R0 + (RT - R0) * (REST_X - 7.65) / (L - 0.4 - 7.65))
        a = math.degrees(math.atan2(h_rest - R0, REST_X))
        M = move(0.0, y, R0) @ rot("Y", 90 - a)
        # the upper part lacquered dark, the lower part plain wood
        s.lathe(f"grip{k}", grip, seg=48, M=M, style={"shadow": False, "fill": "hl"})
        s.lathe(f"stick{k}", rest, seg=48, M=M, style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("hashi", "箸 (hashi, chopsticks)", az=34, el=40, ground=0.0, canvas="square", margin=12,
                       shadow_len=0.15)
    save(d, "hashi", png=sys.argv[1] if len(sys.argv) > 1 else None)
