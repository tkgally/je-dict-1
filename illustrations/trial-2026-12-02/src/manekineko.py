"""招き猫 (maneki-neko): the beckoning cat figurine, one paw raised, holding a gold coin (koban)."""
from kit import Drawing, ellipse, smooth, poly


def draw():
    d = Drawing("manekineko", "招き猫 (maneki-neko, beckoning cat)")
    d.hatch(ellipse(132, 225, 66, 5.5), "l")
    # ---- body
    d.note("body, hind legs and feet")
    body = smooth([(90, 126), (72, 156), (63, 192), (70, 216), (98, 225), (146, 225), (174, 216), (181, 192),
                   (172, 156), (154, 126)], closed=True)
    d.path(body, "o")
    bc = d.clip(body)
    d.hatch(ellipse(176, 190, 15, 21), "x", clip=bc)
    d.path(ellipse(176, 190, 15, 21), "f", clip=bc)
    d.hatch(smooth([(170, 150), (181, 185), (176, 214), (150, 226), (182, 232), (192, 190), (180, 150)], closed=True), "l", clip=bc)
    d.path("M68,176 Q70,198 84,208 M176,176 Q174,198 160,208", "d")
    for x in (90, 154):
        d.path(smooth([(x - 17, 220), (x - 13, 209), (x, 205), (x + 13, 209), (x + 17, 220), (x, 225)], closed=True), "o")
        d.path(f"M{x - 5},{207} v7 M{x + 5},{207} v7", "d")
    # ---- coin (koban)
    d.note("koban coin")
    with d.g(transform="rotate(-7 122 184)"):
        d.path(ellipse(122, 184, 19, 29), "o")
        d.path(ellipse(122, 184, 15.5, 25.5), "f")
        d.path(" ".join(f"M{122 - w},{y} h{2 * w}" for y, w in
                        ((164, 7), (168, 10), (172, 12), (176, 13), (192, 13), (196, 12), (200, 10), (204, 7))), "f")
    # ---- the paw that holds the coin
    d.note("lowered paw")
    d.path(smooth([(152, 134), (166, 141), (173, 158), (170, 176), (160, 188), (147, 187), (141, 177), (146, 162),
                   (147, 146)], closed=True), "o")
    d.path("M147,174 q-4,2 -2,7 M152,180 q-3,3 0,7", "d")
    # ---- raised paw
    d.note("raised paw")
    arm = smooth([(94, 150), (80, 150), (63, 128), (52, 100), (47, 78), (50, 62), (62, 54), (75, 59), (79, 74),
                  (82, 96), (90, 112), (100, 128)], closed=True)
    d.path(arm, "o")
    ac = d.clip(arm)
    d.hatch(ellipse(60, 112, 9, 12), "x", clip=ac)
    d.path(ellipse(60, 112, 9, 12), "f", clip=ac)
    d.path("M48,80 Q62,86 79,78", "d")
    d.path("M57,57 q-1,8 1,14 M66,55 q0,8 2,15", "d")
    # ---- collar
    d.note("collar")
    collar = "M84,122 Q124,152 164,122 L167,133 Q124,164 81,133 Z"
    d.path(collar, "o")
    d.hatch(collar, "d")
    # ---- ears and head
    d.note("ears and head")
    for pts, inner in (([(80, 76), (82, 33), (116, 54)], [(86, 66), (87, 42), (105, 55)]),
                       ([(168, 76), (166, 33), (132, 54)], [(162, 66), (161, 42), (143, 55)])):
        d.path(poly(pts, True), "o")
        d.hatch(poly(inner, True), "d")
        d.path(poly(inner, True), "f")
    head = smooth([(124, 47), (150, 51), (170, 66), (179, 92), (171, 116), (151, 130), (124, 134), (97, 130),
                   (77, 116), (69, 92), (78, 66), (98, 51)], closed=True)
    d.path(head, "o")
    hc = d.clip(head)
    spot = smooth([(140, 44), (160, 50), (176, 66), (170, 76), (154, 70), (142, 58)], closed=True)
    d.hatch(spot, "x", clip=hc)
    d.path(spot, "f", clip=hc)
    # ---- face
    d.note("face")
    for x in (102, 146):
        d.path(f"M{x - 13},{92} Q{x},{75} {x + 13},{91} Q{x + 1},{100} {x - 13},{92} Z", "i")
        d.path(f"M{x - 13},{92} Q{x},{75} {x + 13},{91}", "l")
        d.path(ellipse(x, 89, 4.4, 6.4), "k")
        d.circle(x - 1.5, 86.5, 1.3, "w")
    d.path("M120,102 L128,102 L124,107 Z", "k")
    d.path("M124,107 V110 M115,113 Q120,118 124,110 Q128,118 133,113", "d")
    d.path("M108,106 L80,100 M108,110 L78,110 M108,114 L81,120 M140,106 L168,100 M140,110 L170,110 M140,114 L167,120", "f")
    # ---- bell
    d.note("bell")
    d.circle(124, 151, 9.5, "o")
    d.path("M115,148.5 Q124,152.5 133,148.5", "d")
    d.circle(124, 155, 1.7, "k")
    d.path("M124,156 V160", "d")
    return d
