"""急須 (kyūsu): a small Japanese teapot with a hollow handle on its side, at right angles to the
spout. Body about 11 cm across."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move


def horn(s, name, start, direction, length, r0, r1, flare, lift=0.0, seg=36, k=14, cast=True):
    """A tapering open tube that leaves the body along `direction`, widening where it meets the
    body (flare) so the join reads as a soft curve, and bending upward by `lift` along its length."""
    d = Vector(direction).normalized()
    path, radii = [], []
    for i in range(k + 1):
        t = i / k
        p = Vector(start) + d * (length * t) + Vector((0, 0, lift * t * t))
        path.append(tuple(p))
        radii.append(r0 + (r1 - r0) * t + flare * math.exp(-t * 7.0))
    return s.tube(name, path, radii, seg=seg, caps=False, style={"shadow": cast})


def build():
    s = Scene()
    # body: low and round, with a gallery for the lid
    wall = catmull([(3.4, 0.0), (4.2, 0.35), (5.5, 2.3), (5.7, 4.2), (5.0, 6.0), (3.9, 6.9), (3.6, 7.0)], per=10)
    s.lathe("body", [(0, 0.3), (3.0, 0.3), (3.2, 0.0)] + wall + [(3.6, 7.25), (3.25, 7.25), (3.25, 6.9), (0, 6.9)], seg=128)
    # lid: a shallow dome with a round knob
    dome = catmull([(3.15, 7.05), (2.9, 7.45), (1.9, 7.95), (0.75, 8.15)], per=8)
    knob = catmull([(0.5, 8.1), (0.45, 8.5), (0.85, 8.95), (0.9, 9.45), (0.5, 9.85)], per=8)
    s.lathe("lid", [(3.15, 6.95)] + dome + knob + [(0, 9.95)], seg=96)
    s.patch("vent", [(1.9 + 0.13 * math.cos(a), 0.7 + 0.13 * math.sin(a), 7.97) for a in [i * math.pi / 5 for i in range(10)]])
    # spout: from the upper belly, rising at about 40 degrees, tapering to a small mouth
    horn(s, "spout", (-4.3, 0, 4.4), (-1, 0, 0.85), 4.6, 1.15, 0.55, 0.55, lift=0.5)
    # handle: hollow, at a right angle to the spout, pointing slightly upward, wider toward its end
    horn(s, "handle", (0, -4.7, 4.4), (0.05, -1, 0.3), 7.0, 0.72, 1.05, 0.4, cast=False)
    return s


if __name__ == "__main__":
    d = build().render("kyusu", "急須 (kyūsu, teapot)", az=-45, el=24, ground=0.0, shade_at=0.12, shadow_len=0.12)
    save(d, "kyusu", png=sys.argv[1] if len(sys.argv) > 1 else None)
