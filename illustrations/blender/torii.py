"""鳥居 (torii): the gate at the entrance to a Shinto shrine. Two pillars leaning slightly inward,
a curved top lintel in two layers, a straight tie beam through the pillars held by wedges, and a
short strut between them. A generic gate of the common 明神 (myōjin) type, in metres."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move

SPAN, HT = 3.0, 3.55           # between pillar centres at the ground; height of the pillar tops
LEAN = 2.2                     # degrees the pillars lean inward


def beam(s, name, half, z_mid, depth, thick, rise, slant, style=None):
    """A lintel whose ends curve upward: a side profile in (x, z) extruded front to back."""
    k = 40
    def zc(x):
        return z_mid + rise * (abs(x) / half) ** 2.4
    top = [(-half - slant + (2 * half + 2 * slant) * i / k) for i in range(k + 1)]
    bot = [(-half + 2 * half * i / k) for i in range(k + 1)]
    plan = [(x, zc(x) - thick / 2) for x in bot] + [(x, zc(min(abs(x), half) * (1 if x > 0 else -1)) + thick / 2) for x in reversed(top)]
    # prism extrudes along z; turn it so the extrusion runs front to back (y)
    return s.prism(name, plan, -depth / 2, depth / 2, M=rot("X", 90), style=style)


def build():
    s = Scene()
    for sg in (-1, 1):
        M = move(sg * SPAN / 2, 0, 0) @ rot("Y", -sg * LEAN)
        s.lathe(f"pillar{sg}", [(0, 0), (0.17, 0), (0.15, HT), (0, HT)], seg=48, M=M)
        s.lathe(f"base{sg}", [(0, 0), (0.31, 0), (0.31, 0.10), (0.25, 0.22), (0.18, 0.24)], seg=48, M=move(sg * SPAN / 2, 0, 0))
    top_x = SPAN / 2 - math.tan(math.radians(LEAN)) * HT
    beam(s, "shimaki", 2.18, HT + 0.10, 0.34, 0.22, 0.20, 0.05)
    beam(s, "kasagi", 2.42, HT + 0.33, 0.46, 0.24, 0.24, 0.10)
    # tie beam, passing through the pillars and sticking out a little
    zn = 2.72
    s.box("nuki", (3.95, 0.16, 0.30), (0, 0, zn))
    # wedges where the tie beam passes through each pillar
    xn = SPAN / 2 - math.tan(math.radians(LEAN)) * zn
    for sg in (-1, 1):
        for side in (-1, 1):
            s.box(f"wedge{sg}{side}", (0.10, 0.20, 0.07), (sg * xn + side * 0.215, 0, zn + 0.185))
    # strut between tie beam and lintel
    s.box("gakuzuka", (0.24, 0.14, HT - 0.01 - (zn + 0.15)), (0, 0, (zn + 0.15 + HT - 0.01) / 2))
    return s


if __name__ == "__main__":
    d = build().render("torii", "鳥居 (torii, shrine gate)", az=24, el=7, ground=0.0, shade_at=0.05, shadow_len=0.12, margin=14)
    save(d, "torii", png=sys.argv[1] if len(sys.argv) > 1 else None)
