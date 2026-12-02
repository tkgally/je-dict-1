"""Diagram: 伯父・伯母 and 叔父・叔母. Both pairs are read おじ and おば; the kanji shows whether the
uncle or aunt is older or younger than one's parent."""
from kit import Drawing, STYLE

NOTE = STYLE["label"]["note"]


def node(d, x, y, female, strong=False):
    cls = "o" if strong else "i"
    if female:
        d.circle(x, y, 6.2, cls)
    else:
        d.path(f"M{x - 5.6},{y - 5.6} h11.2 v11.2 h-11.2 Z", cls)


def draw():
    d = Drawing("ojioba", "伯父・伯母 and 叔父・叔母: uncles and aunts older and younger than one's parent", canvas="wide",
                desc="Family tree. A parent's older brother and sister are written 伯父 and 伯母; a parent's younger "
                     "brother and sister are written 叔父 and 叔母. Both pairs are read oji and oba.")
    y1, y2, y3 = 15, 58, 132
    people = [(32, "伯父", "おじ", False, True), (82, "伯母", "おば", True, True), (140, "父", "ちち", False, False),
              (180, "母", "はは", True, False), (238, "叔父", "おじ", False, True), (288, "叔母", "おば", True, True)]
    # lines of descent
    d.note("lines of descent")
    d.path(f"M146,{y1 - 1.3} H174 M146,{y1 + 1.3} H174", "f")                      # grandparents, married
    d.path(f"M160,{y1 + 1.3} V40 M32,40 H288", "d")
    for x, _, _, _, _ in people:
        if x != 180:
            d.path(f"M{x},40 V{y2 - 6}", "d")
    d.path(f"M146,{y2 - 1.3} H174 M146,{y2 + 1.3} H174", "f")                      # parents, married
    d.path(f"M160,{y2 + 1.3} V{y3 - 6}", "d")
    # people
    d.note("people: square = male, circle = female")
    node(d, 140, y1, False)
    node(d, 180, y1, True)
    d.term(128, y1 + 4, "祖父", "そふ", "end", size=10)
    d.term(190, y1 + 4, "祖母", "そぼ", "start", size=10)
    for x, word, kana, female, strong in people:
        node(d, x, y2, female, strong)
        d.term(x, y2 + 21, word, kana, "middle", size=12 if strong else 10, below=True)
    d.path(f"M160,{y3 - 7} l7,7 l-7,7 l-7,-7 Z", "i")                                # myself: either sex
    d.term(172, y3 + 4, "私", "わたし", "start", size=10)
    # captions for the two pairs
    d.note("captions")
    for x0, x1, text in ((14, 100, "older than my parent"), (220, 306, "younger than my parent")):
        d.path(f"M{x0},{y2 + 36} v3 H{x1} v-3", "f")
        d.label((x0 + x1) / 2, y2 + 49, text, "middle", size=NOTE)
    d.label(316, 155, "The same words are used on the mother's side.", "end", size=NOTE)
    d.path("M5,147.6 h7 v7 h-7 Z", "i")
    d.label(15, 154, "male", "start", size=NOTE)
    d.circle(42, 151.1, 3.6, "i")
    d.label(48.5, 154, "female", "start", size=NOTE)
    return d
