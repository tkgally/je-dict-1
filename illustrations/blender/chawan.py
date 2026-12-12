"""茶碗 (chawan): a Japanese rice bowl, about 11.5 cm across and 6 cm tall, turned stoneware on a
low foot ring, with painted bands and a scatter of small painted flowers, filled with a mound of
cooked rice. References: SOURCES.md (chawan)."""
import math, random, sys
from bl import Scene, catmull, save


def wall_r(v):
    """Outer wall radius at height v (roughly, from the profile below)."""
    pts = [(0.6, 2.7), (1.5, 3.9), (3.0, 5.0), (4.5, 5.55), (5.9, 5.8)]
    for (z0, r0), (z1, r1) in zip(pts, pts[1:]):
        if z0 <= v <= z1:
            return r0 + (r1 - r0) * (v - z0) / (z1 - z0)
    return 5.8


def build():
    s = Scene()
    foot = [(0, 0.3), (2.05, 0.3), (2.15, 0.0), (2.55, 0.0), (2.6, 0.45)]
    outer = catmull([(2.7, 0.6), (3.9, 1.5), (5.0, 3.0), (5.55, 4.5), (5.8, 5.9)], per=10)
    rim = [(5.82, 6.08), (5.68, 6.16), (5.5, 6.05)]
    inner = catmull([(5.4, 5.85), (5.15, 4.5), (4.5, 3.0), (3.2, 1.55), (1.8, 1.05)], per=10)
    s.lathe("bowl", foot + outer + rim + inner + [(0, 1.0)], seg=128)
    # cooked rice: a soft mound that meets the inner wall a little below the rim
    mound = catmull([(5.25, 5.5), (4.6, 6.4), (3.2, 7.0), (1.6, 7.3), (0.0, 7.4)], per=10)
    s.lathe("rice", [(0, 3.0), (4.7, 3.0)] + mound, seg=128)
    # rice grains: small closed outlines scattered over the visible top of the mound
    random.seed(7)
    def rsurf(u, v):
        # v: radius on the mound (0..5); height follows the mound roughly
        r = v
        prof = [(0.0, 7.4), (1.6, 7.3), (3.2, 7.0), (4.6, 6.4), (5.25, 5.5)]
        z = 5.4
        for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
            if r0 <= r <= r1:
                z = z0 + (z1 - z0) * (r - r0) / (r1 - r0)
                break
        a = math.radians(u)
        n = (0.15 * r * math.cos(a), 0.15 * r * math.sin(a), 1.0)
        return ((r * math.cos(a), r * math.sin(a), z), n)
    grains, placed = [], []
    for i in range(6000):
        if len(placed) >= 200:
            break
        r = 4.6 * math.sqrt(random.random())
        u0 = random.uniform(0, 360)
        xy = (r * math.cos(math.radians(u0)), r * math.sin(math.radians(u0)))
        if any(math.dist(xy, q) < 0.5 for q in placed):
            continue
        placed.append(xy)
        ang = random.uniform(0, math.pi)
        L, W = 0.3, 0.13
        pts = []
        for k in range(13):
            t = 2 * math.pi * k / 12
            dx, dy = L * math.cos(t), W * math.sin(t)
            x = dx * math.cos(ang) - dy * math.sin(ang)
            y = dx * math.sin(ang) + dy * math.cos(ang)
            rr = max(0.05, r + y)
            pts.append((u0 + math.degrees(x / max(r, 0.5)), rr))
        grains.append(pts)
    s.surf_lines("grains", rsurf, grains, weight="f", lift_by=0.12)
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
    az = float(sys.argv[2]) if len(sys.argv) > 2 else -30
    d = build().render("chawan", "茶碗 (chawan, rice bowl)", az=az, el=24, ground=0.0, shade_at=0.12, shadow_len=0.04)
    save(d, "chawan", png=sys.argv[1] if len(sys.argv) > 1 else None)
