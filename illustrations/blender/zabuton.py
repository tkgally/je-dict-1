"""座布団 (zabuton): a square floor cushion for sitting on tatami, about 55 x 59 cm and 8 to 10 cm
thick, stuffed so that the top bulges and the edges round over. A tuft of thread (綴じ糸) is tied
through the centre, pulling it into a slight dimple with small puckers round it, and the corners
carry small tufts of thread.

Built from a slab and a flattened dome fused into one soft skin; the thread is painted on."""
import math, sys
from bl import Scene, save, ellipsoid, catmull

W, D = 55.0, 59.0          # width (x) and depth (y)


def build():
    s = Scene()
    s.eps = 0.25
    slab = s.box("slab", (W - 2, D - 2, 6.0), center=(0, 0, 3.4))
    dome = s.ball("dome", center=(0, 0, 4.0), r=1.0, scale=(W * 0.4, D * 0.4, 6.0), seg=64)
    cush = s.blend("cushion", [slab, dome], voxel=0.5, smooth=24)
    top = s.snap(cush, ellipsoid((0, 0, 2.0), (W * 0.45, D * 0.45, 8.0)))

    def on_top(x, y):
        """The skin above (x, y)."""
        r = math.hypot(x / (W * 0.45), y / (D * 0.45))
        b = math.degrees(math.acos(min(1.0, r))) if r > 1e-6 else 90.0
        a = math.degrees(math.atan2(x / (W * 0.45), -y / (D * 0.45)))
        return top(a, b)

    def surf(u, v):
        return on_top(u, v)

    # the centre tuft: a cross of thread with short loose ends, and puckers radiating from it
    cross = [[(-1.6, -1.6), (1.6, 1.6)], [(-1.6, 1.6), (1.6, -1.6)]]
    s.surf_lines("tie", surf, [catmull(c, per=3) for c in cross], "d", lift_by=0.3)
    s.surf_patch("knot", surf, [(1.0 * math.cos(t), 1.0 * math.sin(t)) for t in [i * math.pi / 8 for i in range(16)]],
                 rings=2, lift_by=0.35)
    puckers = []
    for k in range(6):
        t = math.radians(k * 60 + 15)
        puckers.append([(2.6 * math.cos(t), 2.6 * math.sin(t)), (7.5 * math.cos(t), 7.5 * math.sin(t))])
    s.surf_lines("puckers", surf, puckers, "f", lift_by=0.2)
    # small tufts of thread at the four corners
    for sx in (-1, 1):
        for sy in (-1, 1):
            cx, cy = sx * (W / 2 - 2.4), sy * (D / 2 - 2.4)
            for j in range(3):
                t = math.radians(45 + j * 25 - 25) * 1.0
                dx, dy = sx * math.cos(t), sy * math.sin(t)
                s.tube(f"tuft{sx}{sy}{j}", [(cx, cy, 3.6), (cx + dx * 1.6, cy + dy * 1.6, 3.0)], 0.2, seg=8,
                       style={"shadow": False})
    return s


if __name__ == "__main__":
    d = build().render("zabuton", "座布団 (zabuton, floor cushion)", az=28, el=22, ground=0.0, canvas="square",
                       margin=12, shadow_len=0.12)
    save(d, "zabuton", png=sys.argv[1] if len(sys.argv) > 1 else None)
