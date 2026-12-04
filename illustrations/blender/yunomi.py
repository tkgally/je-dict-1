"""湯呑み (yunomi): a tall Japanese teacup with no handle, for green tea. Turned stoneware, about
9 cm tall and 7 cm across at the rim, slightly narrower toward a low foot ring, glazed down to\na wavy edge above the bare clay of the foot, with tea inside."""
import math, sys
from bl import Scene, catmull, save


def build():
    s = Scene()
    # outer wall from the foot ring up to the rim, then down the inside to the inner floor
    foot = [(0, 0.35), (2.2, 0.35), (2.35, 0.0), (2.75, 0.0), (2.85, 0.45)]
    outer = catmull([(2.95, 0.6), (3.05, 1.5), (3.3, 4.5), (3.5, 7.5), (3.55, 8.9)], per=10)
    rim = [(3.52, 9.08), (3.38, 9.15), (3.18, 9.08)]
    inner = catmull([(3.1, 8.9), (3.02, 7.5), (2.8, 4.5), (2.5, 1.6), (2.1, 1.05)], per=10)
    s.lathe("cup", foot + outer + rim + inner + [(0, 1.0)], seg=128)
    # green tea standing about 1.6 cm below the rim: a flat disc just inside the inner wall
    s.lathe("tea", [(0, 7.4), (2.98, 7.4), (2.98, 7.3), (0, 7.3)], seg=128, flat=True)
    # the glaze stops in a wavy edge above the unglazed foot, as on hand-glazed stoneware
    def surf(u, v):
        r = 2.95 + (3.3 - 2.95) * (v - 0.6) / 3.9
        a = math.radians(u)
        return ((r * math.cos(a), r * math.sin(a), v), (math.cos(a), math.sin(a), 0))
    s.surf_lines("glaze", surf, [[(u, 1.25 + 0.18 * math.sin(math.radians(u) * 7) + 0.08 * math.sin(math.radians(u) * 3)) for u in range(0, 361, 3)]], weight="d", lift_by=0.06)
    return s


if __name__ == "__main__":
    d = build().render("yunomi", "湯呑み (yunomi, teacup)", az=-30, el=22, ground=0.0, shade_at=0.12, shadow_len=0.07)
    save(d, "yunomi", png=sys.argv[1] if len(sys.argv) > 1 else None)
