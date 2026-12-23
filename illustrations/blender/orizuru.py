"""折り鶴 (orizuru): a folded paper crane. A pointed body, two triangular wings held out, a long neck
with the head bent down, and a long pointed tail."""
import sys

from bl import Scene, save, Vector
import bmesh


def solid(s, name, pts, faces, style=None):
    """A closed flat-faced solid from corner points."""
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pts]
    for f in faces:
        bm.faces.new([vs[i] for i in f])
    return s._obj(name, bm, style, None, smooth=False)


def tetra(s, name, a, b, c, tip):
    return solid(s, name, [a, b, c, tip], [(0, 1, 2), (0, 3, 1), (1, 3, 2), (2, 3, 0)])


def sheet(s, name, a, b, c, t=0.07):
    """A thin triangular leaf of paper."""
    A, B, C = Vector(a), Vector(b), Vector(c)
    n = (B - A).cross(C - A).normalized() * t
    return solid(s, name, [A, B, C, A - n, B - n, C - n],
                 [(0, 1, 2), (5, 4, 3), (0, 3, 4, 1), (1, 4, 5, 2), (2, 5, 3, 0)])


def build():
    s = Scene()
    s.eps = 0.05
    top, keel = (0, 0, 4.6), (0, 0, 0.0)
    front, back = (2.6, 0, 3.0), (-2.6, 0, 3.0)
    left, right = (0, -1.5, 2.9), (0, 1.5, 2.9)
    pts = [top, keel, front, back, left, right]
    solid(s, "body", pts, [(0, 4, 2), (0, 2, 5), (0, 3, 4), (0, 5, 3), (1, 2, 4), (1, 5, 2), (1, 4, 3), (1, 3, 5)])
    # wings: two leaves each, slightly folded along the middle crease
    for side, sg in (("l", -1), ("r", 1)):
        root_f, root_b, mid = (2.5, sg * 0.7, 3.1), (-2.5, sg * 0.7, 3.1), (0, sg * 1.0, 3.8)
        tip = (0, sg * 9.0, 4.0)
        sheet(s, side + "w1", root_f, tip, mid)
        sheet(s, side + "w2", mid, tip, root_b)
    # neck and tail: long thin spikes
    tetra(s, "neck", (1.4, -0.75, 2.1), (1.4, 0.75, 2.1), (2.6, 0, 3.0), (7.2, 0, 9.6))
    tetra(s, "tail", (-1.4, 0.75, 2.1), (-1.4, -0.75, 2.1), (-2.6, 0, 3.0), (-7.4, 0, 12.0))
    # the head, folded down from the tip of the neck
    tetra(s, "head", (6.75, -0.2, 9.05), (6.75, 0.2, 9.05), (7.2, 0, 9.6), (9.6, 0, 7.7))
    return s


if __name__ == "__main__":
    d = build().render("orizuru", "折り鶴 (orizuru, paper crane)", az=-32, el=34, ground=None, shade_at=0.45, light=(0.75, 0.35, -0.45))
    save(d, "orizuru", png=sys.argv[1] if len(sys.argv) > 1 else None)
