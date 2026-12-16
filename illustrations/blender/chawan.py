"""茶碗 (chawan): a Japanese rice bowl, about 11.5 cm across and 6 cm tall, turned stoneware on a
low foot ring, with painted bands and a scatter of small painted flowers, filled with a mound of
cooked rice. References: SOURCES.md (chawan)."""
import math, random, sys
from bl import Scene, catmull, save, move, rot


def wall_r(v):
    """Outer wall radius at height v (roughly, from the profile below)."""
    pts = [(0.6, 2.7), (1.5, 3.9), (3.0, 5.0), (4.5, 5.55), (5.9, 5.8)]
    for (z0, r0), (z1, r1) in zip(pts, pts[1:]):
        if z0 <= v <= z1:
            return r0 + (r1 - r0) * (v - z0) / (z1 - z0)
    return 5.8


AZ, EL = -40, 29


def build():
    s = Scene()
    foot = [(0, 0.3), (2.05, 0.3), (2.15, 0.0), (2.55, 0.0), (2.6, 0.45)]
    outer = catmull([(2.7, 0.6), (3.9, 1.5), (5.0, 3.0), (5.55, 4.5), (5.8, 5.9)], per=10)
    rim = [(5.82, 6.08), (5.68, 6.16), (5.5, 6.05)]
    inner = catmull([(5.4, 5.85), (5.15, 4.5), (4.5, 3.0), (3.2, 1.55), (1.8, 1.05)], per=10)
    s.lathe("bowl", foot + outer + rim + inner + [(0, 1.0)], seg=128)
    # cooked rice (redrawn 2026-12-13 at Tom's request): a mound built of the grains themselves.
    # A smooth core sits just under them, unshaded, so no other substance shows between grains, and
    # the grains form the outline of the heap (lesson 34).
    prof = catmull([(5.25, 5.5), (4.6, 6.45), (3.2, 7.2), (1.6, 7.55), (0.0, 7.65)], per=10)
    core = [(r, z - 0.12) for r, z in prof]
    s.lathe("rice", [(0, 3.0), (4.7, 3.0)] + core, seg=128, style={"shade": False, "shadow": False, "contour": "f"})
    pr = sorted(prof)                      # (r, z) by radius, the same points the lathe uses (lesson 32)
    def mz(r):
        for (r0, z0), (r1, z1) in zip(pr, pr[1:]):
            if r0 <= r <= r1:
                return z0 + (z1 - z0) * (r - r0) / (r1 - r0)
        return pr[-1][1] if r > pr[-1][0] else pr[0][1]
    def slope(r):
        h = 0.05
        return (mz(r + h) - mz(r - h)) / (2 * h)
    # Lines thinned 2026-12-16 (Tom chose it from a side-by-side preview): the grains' outlines and
    # the joins where grains meet are at the fine weight (0.6), so the packed heap reads as white
    # rice rather than a dark, gravelly texture at 240 px. In the published SVG the grain joins were
    # moved from the "d" pass to "f" by hand (strokes lying along the rice contours); a re-render from
    # this file puts those joins back at "d" until bl.py can give a solid's intersections its weight.
    # Redrawn again 2026-12-15 (Tom, 2026-12-14): grains packed and touching over the whole visible
    # surface, front included, and a little larger toward the viewer, smaller at the back, so the
    # heap shows its perspective. Spacing is less than a grain's length, so neighbours touch.
    va = math.radians(AZ)
    def near(x, y):                       # +5 at the front of the heap (toward the viewer), -5 at the back
        return x * math.sin(va) - y * math.cos(va)
    random.seed(11)
    placed = []
    for i in range(200000):
        if len(placed) >= 1300:
            break
        r = 5.15 * math.sqrt(random.random())
        a = random.uniform(0, 2 * math.pi)
        x, y = r * math.cos(a), r * math.sin(a)
        f = 1.0 + 0.2 * near(x, y) / 5.0      # 0.8 at the back to 1.2 at the front
        if any((x - q[0]) ** 2 + (y - q[1]) ** 2 < (0.33 * (f + q[2]) / 2) ** 2 for q in placed):
            continue
        placed.append((x, y, f))
        z = mz(r) - 0.03
        # tilt the grain to lie on the slope of the mound, then turn it at random about the normal
        tilt = math.degrees(math.atan(slope(r)))
        M = (move(x, y, z) @ rot("Z", math.degrees(a)) @ rot("Y", -tilt)
             @ rot("Z", random.uniform(0, 180)) @ rot("X", random.uniform(-25, 25)))
        s.ball(f"g{i}", r=0.40 * f, scale=(1.0, 0.45, 0.4), seg=12, M=M,
               style={"shade": False, "shadow": False, "contour": "f"})
    # painted decoration: a double band under the rim and one above the foot
    def surf(u, v):
        r = wall_r(v)
        a = math.radians(u)
        return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), -0.15))
    s.surf_lines("band", surf, [[(u, 5.35) for u in range(0, 361, 2)], [(u, 5.6) for u in range(0, 361, 2)],
                                [(u, 1.0) for u in range(0, 361, 3)]], weight="d", lift_by=0.07)
    # small five-petalled flowers scattered on the side, placed in centimetres (lesson 14)
    def flower(u0, v0, R=0.6):
        r = wall_r(v0)
        petals = []
        for p in range(5):
            a0 = 2 * math.pi * p / 5 + 0.3
            cx, cy = 0.55 * R * math.cos(a0), 0.55 * R * math.sin(a0)
            pts = [(u0 + math.degrees((cx + 0.33 * R * math.cos(t)) / r), v0 + cy + 0.33 * R * math.sin(t))
                   for t in [2 * math.pi * k / 10 for k in range(10)]]
            petals.append(pts)
        return petals
    k = 0
    for u0, v0 in [(u, 3.9 if (u // 36) % 2 else 2.6) for u in range(0, 360, 36)]:
        for pts in flower(u0, v0):
            s.surf_patch(f"fl{k}", surf, pts, lift_by=0.07)
            k += 1
    return s


if __name__ == "__main__":
    d = build().render("chawan", "茶碗 (chawan, rice bowl)", az=AZ, el=EL, ground=0.0, shade_at=0.12, shadow_len=0.04)
    save(d, "chawan", png=sys.argv[1] if len(sys.argv) > 1 else None)
