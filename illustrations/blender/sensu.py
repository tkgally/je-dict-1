"""扇子 (sensu): a Japanese folding fan, shown open. Thin bamboo sticks fan out from a rivet (要,
kaname) at the bottom; a pleated paper leaf is pasted over their outer part, and the two thicker
outer sticks (親骨, oyabone) run up over the face of the leaf to its top edge. About 22 cm long,
opened to about 120 degrees.

Built flat in the (x, y) plane, the rivet at the origin and the fan opening upward, then stood
upright."""
import math, sys
from bl import Scene, Vector, save, rot

UP = rot("X", 90)            # stand the plan up: plan y becomes height
L = 22.0                     # length of a stick, rivet to the top edge of the leaf
R_IN = 9.5                   # where the paper leaf begins
HALF = 60.0                  # half the opening angle, degrees from straight up
N = 14                       # gaps between sticks; the leaf has two pleats per gap
DK = 0.022                   # depth of a pleat, front to back, per cm of radius


def polar(r, deg, z=0.0):
    a = math.radians(90.0 - deg)   # deg measured from straight up, positive to the viewer's right
    return Vector((r * math.cos(a), r * math.sin(a), z))


def stick_plan(deg, r0, r1, w0, w1):
    """A flat stick from radius r0 to r1 along angle deg, w0 wide at r0 and w1 at r1."""
    a = math.radians(90.0 - deg)
    ux, uy = math.cos(a), math.sin(a)
    nx, ny = -uy, ux
    return [(ux * r0 - nx * w0 / 2, uy * r0 - ny * w0 / 2), (ux * r1 - nx * w1 / 2, uy * r1 - ny * w1 / 2),
            (ux * r1 + nx * w1 / 2, uy * r1 + ny * w1 / 2), (ux * r0 + nx * w0 / 2, uy * r0 + ny * w0 / 2)]


def build():
    import bmesh
    s = Scene()
    s.eps = 0.06
    # ---- the pleated leaf: fold lines alternate front and back, every half gap
    folds = 2 * N
    bm = bmesh.new()
    radii = [R_IN + (L - R_IN) * k / 6 for k in range(7)]
    grid = []
    for i in range(folds + 1):
        deg = -HALF + 2 * HALF * i / folds
        sg = 1 if i % 2 == 0 else -1
        grid.append([bm.verts.new(UP @ polar(r, deg, sg * DK * r / 2)) for r in radii])
    for i in range(folds):
        for j in range(len(radii) - 1):
            bm.faces.new((grid[i][j], grid[i + 1][j], grid[i + 1][j + 1], grid[i][j + 1]))
    leaf = s._obj("leaf", bm, {"shade": True}, smooth=False)
    # an open sheet: make its faces point toward the viewer (-y once stood up), or it hatches as an inside
    me = leaf.data
    if sum((leaf.matrix_world.to_3x3() @ p.normal).y for p in me.polygons) > 0:
        b2 = bmesh.new()
        b2.from_mesh(me)
        bmesh.ops.reverse_faces(b2, faces=b2.faces)
        b2.to_mesh(me)
        b2.free()
    # every fold drawn as a fine line, lifted a little toward the viewer
    creases = []
    for i in range(1, folds):
        deg = -HALF + 2 * HALF * i / folds
        sg = 1 if i % 2 == 0 else -1
        creases.append([tuple(UP @ polar(r, deg, sg * DK * r / 2 + s.eps)) for r in (R_IN, L)])
    s.lines("creases", creases, "f")
    # ---- the inner sticks, bare between the rivet and the leaf, stacked one behind another
    for k in range(1, N):
        deg = -HALF + 2 * HALF * k / N
        z = 0.03 * (k - N / 2)
        s.prism(f"stick{k}", stick_plan(deg, 0.6, R_IN - 0.05, 0.35, 0.6), z - 0.06, z + 0.06,
                M=UP, style={"shadow": False})
    # ---- the two guard sticks: thicker, over the front and back of the whole fan
    for sg, z in ((-1, DK * L / 2 + 0.15), (1, -DK * L / 2 - 0.15)):
        s.prism(f"guard{sg}", stick_plan(sg * HALF, 0.0, L, 1.5, 1.1), z - 0.2, z + 0.2, M=UP)
    # ---- the rivet
    s.lathe("rivet", [(0.0, 0.75), (0.75, 0.68), (0.8, 0.0), (0.75, -0.68), (0.0, -0.75)], seg=48,
            M=UP)
    return s


if __name__ == "__main__":
    d = build().render("sensu", "扇子 (sensu, folding fan)", az=8, el=10, ground=None, canvas="wide",
                       shade_at=float(sys.argv[2]) if len(sys.argv) > 2 else 0.1, margin=10)
    save(d, "sensu", png=sys.argv[1] if len(sys.argv) > 1 else None)
