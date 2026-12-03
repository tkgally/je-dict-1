"""Style kit for dictionary line drawings (route 1) and labelled diagrams (route 3).

A drawing is a short Python script that creates a Drawing, adds shapes, and saves a
self-contained SVG. Every id and CSS class in the file is prefixed with the drawing's
slug ("zori-hatch-light", "zori-o"), so several drawings can be inlined on one page.
The look (line weights, hatch patterns, fonts) lives in style.json and is stamped into
each file's own <style> block at build time: change style.json, rebuild, and every
drawing is restyled.

Classes (written here without the prefix):
  o   outlined shape: white fill, heavy outline        l   heavy line, no fill
  i   inner shape: white fill, medium line             d   detail line, medium, no fill
  f   fine line, no fill                               k   solid black (small dark areas only)
  w   white fill, no stroke (to mask what is behind)   wl  white line (highlight on black)
  hl / hd / hx   light / dark / cross hatching         st  stipple (dots)
  t   label text                                       ld  leader line
"""
import json, math, os, sys
from contextlib import contextmanager

HERE = os.path.dirname(os.path.abspath(__file__))
STYLE = json.load(open(os.path.join(HERE, "style.json"), encoding="utf-8"))


# ---------------------------------------------------------------- geometry helpers
def n(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def pt(p):
    return f"{n(p[0])},{n(p[1])}"


def poly(pts, closed=False):
    """Straight segments through pts."""
    return "M" + " L".join(pt(p) for p in pts) + (" Z" if closed else "")


def smooth(pts, closed=False, k=1.0, start=True):
    """A smooth curve through pts (Catmull-Rom converted to cubic Beziers)."""
    pts = [tuple(p) for p in pts]
    m = len(pts)
    if m < 3 and not closed:
        return poly(pts)
    def P(i):
        return pts[i % m] if closed else pts[max(0, min(m - 1, i))]
    d = ("M" + pt(pts[0])) if start else ""
    for i in range(m if closed else m - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 6, p1[1] + (p2[1] - p0[1]) * k / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 6, p2[1] - (p3[1] - p1[1]) * k / 6)
        d += f" C{pt(c1)} {pt(c2)} {pt(p2)}"
    return d + (" Z" if closed else "")


def dense(pts, closed=False, per=10, k=1.0):
    """Many points along the same smooth curve that smooth() draws (for clipping, finding
    extremes, or offsetting a curve)."""
    pts = [tuple(p) for p in pts]
    m = len(pts)
    def P(i):
        return pts[i % m] if closed else pts[max(0, min(m - 1, i))]
    out = []
    for i in range(m if closed else m - 1):
        p0, p1, p2, p3 = P(i - 1), P(i), P(i + 1), P(i + 2)
        c1 = (p1[0] + (p2[0] - p0[0]) * k / 6, p1[1] + (p2[1] - p0[1]) * k / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) * k / 6, p2[1] - (p3[1] - p1[1]) * k / 6)
        for j in range(per):
            t = j / per
            a, b, c, e = (1 - t) ** 3, 3 * t * (1 - t) ** 2, 3 * t * t * (1 - t), t ** 3
            out.append((a * p1[0] + b * c1[0] + c * c2[0] + e * p2[0], a * p1[1] + b * c1[1] + c * c2[1] + e * p2[1]))
    if not closed:
        out.append(pts[-1])
    return out


def join(*parts, closed=True):
    """Join several point runs / 'smooth' flags into one closed outline.
    Each part is ('s', pts) for a smooth run or ('p', pts) for straight segments;
    consecutive runs share their end point."""
    d = ""
    for i, (kind, pts) in enumerate(parts):
        if kind == "s":
            seg = smooth(pts, start=(i == 0))
        else:
            seg = ("M" if i == 0 else " L") + " L".join(pt(p) for p in (pts if i == 0 else pts[1:]))
        d += seg
    return d + (" Z" if closed else "")


def ellipse(cx, cy, rx, ry):
    return (f"M{n(cx - rx)},{n(cy)} A{n(rx)},{n(ry)} 0 1 0 {n(cx + rx)},{n(cy)} "
            f"A{n(rx)},{n(ry)} 0 1 0 {n(cx - rx)},{n(cy)} Z")


def half_ellipse(cx, cy, rx, ry, front=True):
    """Half of an ellipse from its left end to its right end; front = the lower (near) half."""
    return f"M{n(cx - rx)},{n(cy)} A{n(rx)},{n(ry)} 0 0 {0 if front else 1} {n(cx + rx)},{n(cy)}"


def arc_pts(cx, cy, rx, ry, a0, a1, steps=24, rot=0):
    """Points along an ellipse from angle a0 to a1 (degrees, 0 = +x, 90 = down the page)."""
    out = []
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(steps + 1):
        a = math.radians(a0 + (a1 - a0) * i / steps)
        x, y = rx * math.cos(a), ry * math.sin(a)
        out.append((cx + x * cr - y * sr, cy + x * sr + y * cr))
    return out


def mirror(pts, cx):
    return [(2 * cx - x, y) for x, y in pts]


def xf(pts, rot=0, scale=1, move=(0, 0)):
    """Rotate (degrees, clockwise on the page), scale, then move a list of points."""
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    sx, sy = scale if isinstance(scale, tuple) else (scale, scale)
    return [((x * c - y * s) * sx + move[0], (x * s + y * c) * sy + move[1]) for x, y in pts]


def lerp(a, b, t):
    return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)


class Proj:
    """Parallel projection of 3D points for objects that lie flat (sandals, trays, boards).
    Model axes: x to the right, y away from the viewer, z up. yaw turns the object on the
    table; pitch is how far the viewer looks down (90 = plan view)."""
    def __init__(self, origin, scale=1.0, yaw=0, pitch=40):
        self.o, self.s = origin, scale
        self.cy, self.sy = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        self.sp, self.cp = math.sin(math.radians(pitch)), math.cos(math.radians(pitch))

    def __call__(self, x, y=0.0, z=0.0):
        if not isinstance(x, (int, float)):
            x, y, z = (list(x) + [0.0])[:3]
        xr, yr = x * self.cy - y * self.sy, x * self.sy + y * self.cy
        return (self.o[0] + self.s * xr, self.o[1] - self.s * (yr * self.sp + z * self.cp))

    def pts(self, pts3):
        return [self(*p) for p in pts3]


# ---------------------------------------------------------------- text as outlines
_FONT = {}


def _font():
    """The label font (style.json), loaded once. None if it or fontTools is missing."""
    if "f" not in _FONT:
        _FONT["f"] = None
        L = STYLE["label"]
        if L.get("outline"):
            try:
                from fontTools.ttLib import TTCollection, TTFont
                path = L["outline_font"]
                f = TTCollection(path).fonts[L.get("outline_index", 0)] if path.endswith(".ttc") else TTFont(path)
                _FONT["f"] = (f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm)
            except Exception as e:                                   # noqa: BLE001
                print(f"kit: label font not available ({e}); labels stay as live text", file=sys.stderr)
    return _FONT["f"]


def text_width(text, size):
    f = _font()
    if not f:
        return sum(size if ord(c) > 0x2E7F else size * 0.55 for c in text)
    gs, cmap, upm = f
    return sum(gs[cmap.get(ord(c), 0) and cmap[ord(c)] or ".notdef"].width for c in text) * size / upm


def text_outline(text, x, y, size):
    """The glyph outlines of text as one SVG path, baseline starting at (x, y). Text set this way
    looks the same on every device, whatever fonts the reader has."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    gs, cmap, upm = _font()
    k = size / upm
    pen = SVGPathPen(gs, ntos=lambda v: n(v))
    for c in text:
        g = gs[cmap[ord(c)] if ord(c) in cmap else ".notdef"]
        g.draw(TransformPen(pen, (k, 0, 0, -k, x, y)))
        x += g.width * k
    return pen.getCommands()


# ---------------------------------------------------------------- the drawing
class Drawing:
    def __init__(self, slug, title, canvas="square", desc=None):
        self.slug, self.title, self.desc = slug, title, desc
        self.w, self.h = STYLE["canvas"][canvas] if isinstance(canvas, str) else canvas
        self.body, self.defs, self._nclip, self._ind = [], [], 0, 1
        self.used = set()

    # -- names
    def c(self, cls):
        return " ".join(f"{self.slug}-{x}" for x in cls.split())

    def id(self, name):
        return f"{self.slug}-{name}"

    # -- low level
    def raw(self, s):
        self.body.append("  " * self._ind + s)
        return self

    def _attrs(self, kw):
        return "".join(f' {k.rstrip("_").replace("_", "-")}="{v}"' for k, v in kw.items() if v is not None)

    def path(self, d, cls="o", clip=None, **kw):
        if clip:
            kw["clip-path"] = f"url(#{clip})"
        return self.raw(f'<path class="{self.c(cls)}" d="{d}"{self._attrs(kw)}/>')

    def circle(self, cx, cy, r, cls="o", **kw):
        return self.raw(f'<circle class="{self.c(cls)}" cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}"{self._attrs(kw)}/>')

    def clip(self, d):
        self._nclip += 1
        cid = self.id(f"clip{self._nclip}")
        self.defs.append(f'<clipPath id="{cid}"><path d="{d}"/></clipPath>')
        return cid

    @contextmanager
    def g(self, clip=None, transform=None, comment=None, **kw):
        if comment:
            self.raw(f"<!-- {comment} -->")
        if clip:
            kw["clip-path"] = f"url(#{clip})"
        if transform:
            kw["transform"] = transform
        self.raw(f"<g{self._attrs(kw)}>")
        self._ind += 1
        yield self
        self._ind -= 1
        self.raw("</g>")

    def note(self, text):
        return self.raw(f"<!-- {text} -->")

    # -- components
    def hatch(self, d, kind="l", clip=None):
        """Hatch the area inside path d. kind: l light, d dark, x cross, st stipple."""
        return self.path(d, "st" if kind == "st" else "h" + kind, clip=clip)

    def rod(self, d, width, cls="o", cap="round"):
        """An outlined rod, strap or cord along path d: an ink stroke with a paper stroke inside."""
        line = STYLE["weights"]["outline" if cls == "o" else "inner"]
        self.raw(f'<path class="{self.c("rod")}" d="{d}" stroke-width="{n(width)}" stroke-linecap="{cap}"/>')
        return self.raw(f'<path class="{self.c("rodin")}" d="{d}" stroke-width="{n(width - 2 * line)}" '
                        f'stroke-linecap="{cap}"/>')

    def ball(self, cx, cy, r, shade="l", light=(-0.45, -0.5)):
        """A sphere: outline plus a crescent of hatching on the side away from the light."""
        self.circle(cx, cy, r)
        if shade:
            cid = self.clip(ellipse(cx, cy, r, r))
            off = r * 0.5
            # crescent = circle minus a circle shifted toward the light
            d = ellipse(cx, cy, r, r) + " " + ellipse(cx + light[0] * off, cy + light[1] * off, r * 1.02, r * 1.02)
            self.raw(f'<path class="{self.c("h" + shade)}" d="{d}" fill-rule="evenodd" clip-path="url(#{cid})"/>')
        return self

    def revolve(self, cx, profile, tilt=0.25, cls="o"):
        """A round object (bowl, jar, brazier, cup) seen from slightly above.
        profile: (y, radius) pairs from the top rim down to the base. Returns a Revolved
        helper with methods for the rim opening, bands and side shading."""
        return Revolved(self, cx, profile, tilt, cls)

    def prism(self, P, plan, z0, z1, cls="o", wall=None, corners=True, top=True):
        """A flat-topped solid seen from above: the plan outline (model x, y points, convex)
        raised from height z0 to z1 under projection P. Draws the near side wall and the top face.
        wall = hatch kind for the wall; corners=True adds an edge line at each sharp corner.
        Returns (clip id of the top face, top face points)."""
        topf = [P(x, y, z1) for x, y in plan]
        bot = [P(x, y, z0) for x, y in plan]
        m = len(plan)
        iL = min(range(m), key=lambda i: topf[i][0])
        iR = max(range(m), key=lambda i: topf[i][0])
        run = [(iL + k) % m for k in range((iR - iL) % m + 1)]
        if sum(topf[i][1] for i in run) / len(run) < sum(q[1] for q in topf) / m:      # that was the far side
            run = [(iL - k) % m for k in range((iL - iR) % m + 1)]
        w = poly([topf[i] for i in run] + [bot[i] for i in run[::-1]], True)
        self.path(w, cls)
        if wall:
            self.hatch(w, wall)
        if corners:
            for i in run[1:-1]:
                a, b, c = plan[i - 1], plan[i], plan[(i + 1) % m]
                v1, v2 = (b[0] - a[0], b[1] - a[1]), (c[0] - b[0], c[1] - b[1])
                l1, l2 = math.hypot(*v1) or 1, math.hypot(*v2) or 1
                if (v1[0] * v2[0] + v1[1] * v2[1]) / (l1 * l2) < 0.5:                    # a turn sharper than 60 degrees
                    self.path(poly([topf[i], bot[i]]), "d")
        if top:
            self.path(poly(topf, True), cls)
        return self.clip(poly(topf, True)), topf

    # -- labels (real fonts, never drawn letterforms)
    def label(self, x, y, text, anchor="start", ruby=None, size=None, cls="t"):
        """A text label; ruby = small reading set above it. With "outline" on in style.json the
        text is converted to glyph outlines, so it does not depend on the reader's fonts; the
        words stay available to screen readers through aria-label."""
        size = size or STYLE["label"]["size"]
        if ruby:
            self.label(x, y - size * 0.98, ruby, anchor, size=STYLE["label"]["ruby"])
        if _font():
            w = text_width(text, size)
            x0 = x - (w if anchor == "end" else w / 2 if anchor == "middle" else 0)
            esc = text.replace("&", "&amp;").replace('"', "&quot;")
            return self.raw(f'<path class="{self.c("tp")}" role="img" aria-label="{esc}" d="{text_outline(text, x0, y, size)}"/>')
        return self.raw(f'<text class="{self.c(cls)}" x="{n(x)}" y="{n(y)}" text-anchor="{anchor}"'
                        + (f' font-size="{n(size)}"' if size != STYLE["label"]["size"] else "") + f'>{text}</text>')

    def term(self, x, y, word, reading, anchor="start", size=11, below=False):
        """A Japanese label with its reading in kana, large enough to read at display size.
        The reading follows the word on the same line, or sits under it with below=True."""
        rs = STYLE["label"]["reading"]
        if below:
            self.label(x, y, word, anchor, size=size)
            return self.label(x, y + rs * 1.25, reading, anchor, size=rs)
        w, rw = text_width(word, size), text_width(reading, rs)
        if anchor == "start":
            self.label(x, y, word, "start", size=size)
            return self.label(x + w + 2.5, y, reading, "start", size=rs)
        if anchor == "end":
            self.label(x, y, reading, "end", size=rs)
            return self.label(x - rw - 2.5, y, word, "end", size=size)
        total = w + 2.5 + rw
        self.label(x - total / 2, y, word, "start", size=size)
        return self.label(x - total / 2 + w + 2.5, y, reading, "start", size=rs)

    def leader(self, x1, y1, x2, y2, dot=True):
        """A leader line from a label (x1,y1) to a point on the object (x2,y2)."""
        self.path(f"M{n(x1)},{n(y1)} L{n(x2)},{n(y2)}", "ld")
        if dot:
            self.circle(x2, y2, 1.1, "k")
        return self

    # -- output
    def _style(self):
        S, p = STYLE, self.slug
        W, ink, paper = S["weights"], S["ink"], S["paper"]
        rj = "stroke-linejoin:round;stroke-linecap:round"
        rules = [
            f".{p}-o{{fill:{paper};stroke:{ink};stroke-width:{W['outline']};{rj}}}",
            f".{p}-l{{fill:none;stroke:{ink};stroke-width:{W['outline']};{rj}}}",
            f".{p}-i{{fill:{paper};stroke:{ink};stroke-width:{W['inner']};{rj}}}",
            f".{p}-d{{fill:none;stroke:{ink};stroke-width:{W['inner']};{rj}}}",
            f".{p}-f{{fill:none;stroke:{ink};stroke-width:{W['fine']};{rj}}}",
            f".{p}-k{{fill:{ink};stroke:{ink};stroke-width:{W['fine']};{rj}}}",
            f".{p}-w{{fill:{paper};stroke:none}}",
            f".{p}-wl{{fill:none;stroke:{paper};stroke-width:{W['inner']};{rj}}}",
            f".{p}-rod{{fill:none;stroke:{ink};stroke-linejoin:round}}",
            f".{p}-rodin{{fill:none;stroke:{paper};stroke-linejoin:round}}",
            f".{p}-hl{{fill:url(#{p}-hatch-light);stroke:none}}",
            f".{p}-hd{{fill:url(#{p}-hatch-dark);stroke:none}}",
            f".{p}-hx{{fill:url(#{p}-hatch-cross);stroke:none}}",
            f".{p}-hg{{fill:url(#{p}-hatch-ground);stroke:none}}",
            f".{p}-st{{fill:url(#{p}-stipple);stroke:none}}",
            f".{p}-hs{{stroke:{ink};fill:none}}",
            f".{p}-t{{font-family:{S['label']['font']};font-size:{S['label']['size']}px;fill:{ink}}}",
            f".{p}-rb{{font-family:{S['label']['font']};font-size:{S['label']['ruby']}px;fill:{ink}}}",
            f".{p}-tp{{fill:{ink};stroke:none}}",
            f".{p}-ld{{fill:none;stroke:{ink};stroke-width:{W['fine']}}}",
        ]
        return "\n    ".join(rules)

    def _patterns(self):
        out = []
        for name, h in STYLE["hatch"].items():
            g, wd = h["gap"], h["width"]
            lines = f'<line class="{self.slug}-hs" x1="0" y1="0" x2="0" y2="{g}" stroke-width="{wd}"/>'
            if h.get("cross"):
                lines += f'<line class="{self.slug}-hs" x1="0" y1="0" x2="{g}" y2="0" stroke-width="{wd}"/>'
            out.append(f'<pattern id="{self.slug}-hatch-{name}" width="{g}" height="{g}" patternUnits="userSpaceOnUse" '
                       f'patternTransform="rotate({h["angle"]})">{lines}</pattern>')
        s = STYLE["stipple"]
        g, r = s["gap"], s["r"]
        out.append(f'<pattern id="{self.slug}-stipple" width="{g}" height="{g}" patternUnits="userSpaceOnUse">'
                   f'<circle cx="{g * .25}" cy="{g * .25}" r="{r}" fill="{STYLE["ink"]}"/>'
                   f'<circle cx="{g * .75}" cy="{g * .75}" r="{r}" fill="{STYLE["ink"]}"/></pattern>')
        return out

    def svg(self):
        text = "\n".join(self.body)
        # keep only the patterns this drawing uses
        used = []
        for d in self._patterns():
            pid = d.split('id="')[1].split('"')[0]
            cls = {"hatch-light": "hl", "hatch-dark": "hd", "hatch-cross": "hx", "hatch-ground": "hg", "stipple": "st"}[pid[len(self.slug) + 1:]]
            if f"{self.slug}-{cls}" in text:
                used.append(d)
        style = "\n    ".join(r for r in self._style().split("\n    ")
                              if r.split("{")[0][1:] in text or r.split("{")[0][1:] == f"{self.slug}-hs" and used)
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" '
                f'height="{self.h}" role="img" aria-labelledby="{self.slug}-title">\n'
                f'  <title id="{self.slug}-title">{self.title}</title>\n')
        if self.desc:
            head += f"  <desc>{self.desc}</desc>\n"
        head += "  <defs>\n    " + "\n    ".join(used + self.defs) + "\n  </defs>\n"
        head += f"  <style>\n    {style}\n  </style>\n"
        return head + text + "\n</svg>\n"

    def save(self, path):
        with open(path, "w", encoding="utf-8") as f:
            f.write(self.svg())
        return path


class Revolved:
    """Outline and details of a solid of revolution. Built by Drawing.revolve()."""
    def __init__(self, dr, cx, profile, tilt, cls):
        self.dr, self.cx, self.prof, self.tilt = dr, cx, list(profile), tilt
        (y0, r0), (y1, r1) = self.prof[0], self.prof[-1]
        right = [(cx + r, y) for y, r in self.prof]
        left = mirror(right, cx)
        # silhouette: down the left side, round the front of the base, up the right side, over the back of the rim
        d = smooth(left) + f" A{n(r1)},{n(r1 * tilt)} 0 0 0 {pt(right[-1])}" + smooth(right[::-1], start=False)
        d += f" A{n(r0)},{n(r0 * tilt)} 0 0 0 {pt(left[0])} Z"
        self.outline = d
        dr.path(d, cls)
        dr.path(ellipse(cx, y0, r0, r0 * tilt), cls)

    def r_at(self, y):
        p = self.prof
        for (ya, ra), (yb, rb) in zip(p, p[1:]):
            if ya <= y <= yb:
                # follow the same smooth curve the outline uses, closely enough, by cosine easing
                t = (y - ya) / (yb - ya)
                return ra + (rb - ra) * t
        return p[-1][1]

    def opening(self, r, depth=0.0, cls="i"):
        """The mouth of the vessel: an inner ellipse of radius r, set `depth` below the rim.
        Returns the clip id of the opening so contents can be drawn inside it."""
        y0 = self.prof[0][0] + depth
        d = ellipse(self.cx, y0, r, r * self.tilt)
        self.dr.path(d, cls)
        return self.dr.clip(d)

    def inside(self, r=None, depth=0.0):
        """Clip id for things standing in the vessel (charcoal, tongs, a ladle): they are hidden
        by the near rim but free to rise above the far one."""
        y0 = self.prof[0][0] + depth
        r = r or self.prof[0][1]
        return self.dr.clip(f"M0,0 H{self.dr.w} V{n(y0)} H{n(self.cx + r)} A{n(r)},{n(r * self.tilt)} 0 0 1 "
                            f"{n(self.cx - r)},{n(y0)} H0 Z")

    def band(self, y, cls="d", dy=0.0):
        """A line running round the body at height y (the visible front half)."""
        r = self.r_at(y)
        self.dr.path(half_ellipse(self.cx, y + dy, r, r * self.tilt), cls, clip=self.clipid())
        return self

    def clipid(self):
        if not hasattr(self, "_clip"):
            self._clip = self.dr.clip(self.outline)
        return self._clip

    def shade(self, frac=0.7, kind="l", side=1, y_from=None, y_to=None, steps=40):
        """Hatching down one side of the body, from the silhouette in to `frac` of the radius."""
        ya = y_from if y_from is not None else self.prof[0][0]
        yb = y_to if y_to is not None else self.prof[-1][0]
        outer, inner = [], []
        for i in range(steps + 1):
            y = ya + (yb - ya) * i / steps
            r = self.r_at(y)
            outer.append((self.cx + side * r * 1.02, y - 1))
            f = frac + (1 - frac) * abs(2 * i / steps - 1) ** 2.4   # crescent: runs out to the edge at both ends
            inner.append((self.cx + side * r * f, y + r * self.tilt * math.sqrt(max(0, 1 - f * f))))
        d = join(("s", outer), ("p", [outer[-1], inner[-1]]), ("s", inner[::-1]))
        self.dr.hatch(d, kind, clip=self.clipid())
        return self
