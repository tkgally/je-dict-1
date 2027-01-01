"""鎌 (kama): a grass sickle lying flat, a curved single-edged steel blade set in a straight wooden
handle with a metal ferrule at the neck. The edge is the inner, concave side, facing the handle.
References: SOURCES.md (鎌)."""
import math, sys
from bl import Scene, catmull, save, rot as R

SPINE = [(2.4, 1.6), (0.0, 1.7), (-1.5, 0.9), (-1.9, -1.5), (-2.1, -6.0), (-1.7, -11.0), (0.0, -15.8), (3.2, -20.0), (7.4, -23.0)]
EDGE = [(7.4, -23.0), (4.2, -18.6), (2.6, -14.0), (2.0, -9.4), (2.0, -5.0), (2.3, -2.4), (2.4, -1.6)]


def build(turn):
    s = Scene()
    M = R("Z", turn)
    sp = catmull([(x, y, 0) for x, y in SPINE], per=10)
    ed = catmull([(x, y, 0) for x, y in EDGE], per=10)
    plan = [(p[0], p[1]) for p in sp] + [(p[0], p[1]) for p in ed[1:]]
    s.prism("blade", plan, -0.25, 0.25, style={"fill": "hl"}, M=M)
    # the ground bevel along the inner edge, and a rib beside the spine
    def inner(pts, dx):
        return [(p[0] - dx, p[1], 0.3) for p in pts]
    s.lines("bevel", [inner(ed[3:-8], 0.9)], "d", M=M)
        # ferrule and handle
    s.tube("ferrule", [(1.6, 0, 0), (5.0, 0, 0)], 1.65, M=M)
    s.tube("handle", [(5.0, 0, 0), (10, 0, 0), (18, 0, 0), (25.5, 0, 0), (27, 0, 0)],
           [1.35, 1.25, 1.35, 1.6, 1.4], M=M)
    return s


if __name__ == "__main__":
    turn = float(sys.argv[2]) if len(sys.argv) > 2 else -32.0
    d = build(turn).render("kusakarigama", "鎌 (kama, sickle)", az=0, el=58, ground=None, margin=14, shade_at=0.05)
    save(d, "kusakarigama", png=sys.argv[1] if len(sys.argv) > 1 else None)
