"""灯籠 (tōrō): a stone lantern of the kind that stands in shrine and temple grounds and gardens.
From the ground up: base, post, platform, the fire box where the light is set, roof and finial.
Six-sided, about 1.7 m tall."""
import math, sys
from bl import Scene, Vector, catmull, save, rot, move, plane, circle2d

T = rot("Z", 0)              # a six-sided lathe already has a flat face looking toward -y (the front)


def build():
    s = Scene()
    s.lathe("ground_stone", [(0, 0), (36, 0), (36, 5), (33, 7), (0, 7)], seg=6, flat=True, M=T)
    s.lathe("base", [(0, 7), (30, 7), (30, 13), (22, 21), (14, 23), (0, 23)], seg=6, flat=True, M=T)
    # post: round, with a raised band at the middle
    s.lathe("post", [(0, 23), (11.5, 23), (11.5, 25), (10.5, 26), (10.5, 52), (11.6, 53), (11.6, 56), (10.5, 57), (10.5, 83), (11.5, 84),
                     (11.5, 86), (0, 86)], seg=64)
    s.lathe("platform", [(0, 86), (15, 86), (25, 94), (30, 96), (30, 103), (0, 103)], seg=6, flat=True, M=T)
    s.lathe("firebox", [(0, 103), (19, 103), (19, 134), (0, 134)], seg=6, flat=True, M=T)
    # openings in the fire box: a square window in front, a round one on the face to its right
    ap = 19 * math.cos(math.radians(30))                       # distance from the axis to a flat face
    for k, shape in ((0, [(-5.5, 109), (5.5, 109), (5.5, 128), (-5.5, 128)]), (1, [(x, z + 118.5) for x, z in circle2d(0, 0, 5.2, 5.2, k=32)]),
                     (-1, None)):
        if shape is None:
            continue
        Mk = rot("Z", 60 * k)
        pts = [tuple(Mk @ Vector((x, -ap - 0.05, z))) for x, z in shape]
        s.patch(f"window{k}", pts, {"fill": "k" if k == 0 else "hd"})
        s.lines(f"window_edge{k}", [[tuple(Mk @ Vector((x, -ap - 0.08, z))) for x, z in shape + [shape[0]]]], "d")
    # roof: broad, sweeping up to the middle, with a thick eave
    s.lathe("roof", [(0, 134), (40, 134), (43, 137.5), (42, 141), (29, 145.5), (17, 152), (10, 160), (0, 160)], seg=6, flat=True, M=T)
    # finial: a pointed jewel on a small stand
    jewel = catmull([(5.5, 163), (8.5, 167), (8.0, 172), (4.0, 177), (0.6, 181)], per=8)
    s.lathe("finial", [(0, 160), (7.5, 160), (7.5, 163)] + jewel + [(0, 181.5)], seg=48)
    return s


if __name__ == "__main__":
    d = build().render("toro", "灯籠 (tōrō, stone lantern)", az=-22, el=10, ground=0.0, shade_at=0.05, shadow_len=0.1, canvas="tall", margin=12)
    save(d, "toro", png=sys.argv[1] if len(sys.argv) > 1 else None)
