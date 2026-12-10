"""徳利 (tokkuri): a ceramic sake flask holding about one gō (180 ml), with a full rounded body,
a narrow neck and a small flared mouth, about 14 cm tall. Shown with a small sake cup (お猪口)
in front of it, as it is served. References: SOURCES.md (tokkuri)."""
import math, sys
from bl import Scene, catmull, save, move


def build():
    s = Scene()
    # flask: foot ring, full belly low down, long taper to a narrow neck, small flared lip,
    # then down the inside of the neck
    foot = [(0, 0.3), (2.3, 0.3), (2.4, 0.0), (2.8, 0.0), (2.9, 0.35)]
    outer = catmull([(3.1, 0.7), (3.75, 2.2), (3.95, 4.0), (3.7, 6.2), (3.0, 8.2),
                     (1.9, 10.0), (1.2, 11.4), (1.0, 12.4), (1.05, 13.2), (1.35, 13.8)], per=10)
    lip = [(1.45, 13.95), (1.38, 14.05), (1.22, 13.98)]
    inner = catmull([(1.08, 13.7), (0.82, 13.0), (0.75, 12.3)], per=6)
    s.lathe("flask", foot + outer + lip + inner + [(0, 12.2)], seg=128)
    # painted decoration: a band under the shoulder and one above the foot, as in the references
    def surf(u, v):
        # outer wall radius by height, from the profile above (roughly)
        pts = [(0.7, 3.1), (2.2, 3.75), (4.0, 3.95), (6.2, 3.7), (8.2, 3.0), (10.0, 1.9)]
        for (z0, r0), (z1, r1) in zip(pts, pts[1:]):
            if z0 <= v <= z1:
                r = r0 + (r1 - r0) * (v - z0) / (z1 - z0)
                break
        else:
            r = 3.0
        a = math.radians(u)
        return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), 0.25))
    s.surf_lines("band", surf, [[(u, 7.1) for u in range(0, 361, 3)], [(u, 7.45) for u in range(0, 361, 3)],
                                [(u, 1.5) for u in range(0, 361, 3)]], weight="d", lift_by=0.07)
    # bamboo-leaf brushwork between the bands: clusters of three narrow dark leaves, placed in
    # centimetres on the surface (degrees = cm / radius, lesson 14)
    def leaf(u0, v0, ang, length=2.3, width=0.17):
        """A narrow pointed leaf from (u0, v0), at `ang` degrees from the horizontal, as a closed
        outline: out along one side, back along the other."""
        r = 3.85
        ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        side = [(length * i / 8, width * math.sin(math.pi * i / 8)) for i in range(9)]
        pts = side + [(x, -w) for x, w in reversed(side[1:-1])]
        return [(u0 + math.degrees((x * ca - w * sa) / r), v0 + x * sa + w * ca) for x, w in pts]
    leaves = []
    for k, u0 in enumerate([60, 240]):
        v0 = 3.0 + 0.6 * (k % 2)
        for ang in (18, 52, 88):
            leaves.append(leaf(u0, v0, ang))
    for i, o in enumerate(leaves):
        s.surf_patch(f"leaf{i}", surf, o, lift_by=0.07)
    # small sake cup in front: low, thick-walled, with a foot ring, a little sake inside
    M = move(5.4, -5.6, 0)
    cfoot = [(0, 0.25), (1.05, 0.25), (1.15, 0.0), (1.45, 0.0), (1.5, 0.3)]
    couter = catmull([(1.7, 0.6), (2.35, 1.6), (2.75, 2.8)], per=8)
    crim = [(2.78, 2.95), (2.62, 3.0), (2.5, 2.9)]
    cinner = catmull([(2.4, 2.7), (2.0, 1.6), (1.4, 0.95)], per=8)
    s.lathe("cup", cfoot + couter + crim + cinner + [(0, 0.85)], seg=96, M=M)
    s.lathe("sake", [(0, 2.2), (2.2, 2.2), (2.2, 2.1), (0, 2.1)], seg=96, M=M, flat=True)
    return s


if __name__ == "__main__":
    d = build().render("tokkuri", "徳利 (tokkuri, sake flask)", az=-30, el=22, ground=0.0,
                       shade_at=0.12, shadow_len=0.08)
    save(d, "tokkuri", png=sys.argv[1] if len(sys.argv) > 1 else None)
