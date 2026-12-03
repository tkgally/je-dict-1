"""Diagram: おじ and おば. Both words are written two ways. 伯父 and 伯母 are a parent's older brother
and sister; 叔父 and 叔母 are a parent's younger brother and sister. The reading is the same.
The one thing to make clear: the kanji depends on whether the person is older or younger than
one's parent."""
from kit import Drawing, STYLE

NOTE = STYLE["label"]["note"]


def person(d, x, y, female, strong=False):
    cls = "o" if strong else "i"
    if female:
        d.circle(x, y, 6.2, cls)
    else:
        d.path(f"M{x - 5.6},{y - 5.6} h11.2 v11.2 h-11.2 Z", cls)


def married(d, x0, x1, y):
    d.path(f"M{x0},{y - 1.3} H{x1} M{x0},{y + 1.3} H{x1}", "f")


def draw():
    d = Drawing("ojioba", "おじ and おば: 伯父・伯母 are older than one's parent, 叔父・叔母 younger", canvas="wide",
                desc="A family tree. My grandparents' children, from oldest on the left to youngest on the right: an uncle "
                     "and an aunt older than my parent (written 伯父 and 伯母), my father and mother, and an uncle and an aunt "
                     "younger than my parent (written 叔父 and 叔母). Both kinds of uncle are read oji and both kinds of aunt oba.")
    y1, y2, y3 = 16, 62, 134
    bar = 42
    sibs = [(34, "伯父", "おじ", False), (84, "伯母", "おば", True), (142, "父", "ちち", False), (238, "叔父", "おじ", False),
            (288, "叔母", "おば", True)]
    mother = 182
    # ---- lines of descent
    d.note("lines of descent")
    married(d, 148, 176, y1)
    d.path(f"M162,{y1 + 1.3} V{bar} M34,{bar} H288", "d")
    for x, *_ in sibs:
        d.path(f"M{x},{bar} V{y2 - 6}", "d")
    married(d, 148, 176, y2)
    d.path(f"M162,{y2 + 1.3} V{y3 - 7}", "d")
    # ---- people
    d.note("people: square = male, circle = female")
    person(d, 142, y1, False)
    person(d, 182, y1, True)
    d.term(130, y1 + 4, "祖父", "そふ", "end", size=10)
    d.term(192, y1 + 4, "祖母", "そぼ", "start", size=10)
    for x, word, kana, female in sibs:
        strong = len(word) == 2
        person(d, x, y2, female, strong)
        d.term(x, y2 + 22, word, kana, "middle", size=12 if strong else 10, below=True)
    person(d, mother, y2, True)
    d.term(mother, y2 + 22, "母", "はは", "middle", size=10, below=True)
    d.path(f"M162,{y3 - 7} l7,7 l-7,7 l-7,-7 Z", "i")                    # myself: a diamond, either sex
    d.term(174, y3 + 4, "私", "わたし", "start", size=10)
    # ---- older and younger
    d.note("captions")
    for x0, x1, text in ((16, 102, "older than my parent"), (220, 306, "younger than my parent")):
        d.path(f"M{x0},{y2 + 38} v3 H{x1} v-3", "f")
        d.label((x0 + x1) / 2, y2 + 51, text, "middle", size=NOTE)
    # ---- key
    d.path("M6,148.4 h7 v7 h-7 Z", "i")
    d.label(16, 154.8, "male", "start", size=NOTE)
    d.circle(43, 151.9, 3.6, "i")
    d.label(49.5, 154.8, "female", "start", size=NOTE)
    d.label(314, 154.8, "The mother's brothers and sisters are named the same way.", "end", size=NOTE)
    return d
