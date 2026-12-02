#!/usr/bin/env python3
"""Build the comparison page: python3 illustrations/compare/build_page.py [--fragment FILE]

Writes compare/index.html in this trial folder, one self-contained page that shows every drawing from
every route side by side. Each SVG is embedded as an <img> data URI, which is also how the site
would most simply use them. --fragment also writes the page without its outer <html> wrapper."""
import base64, html, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

WORDS = [
    # slug, headword, reading, gloss, entry id, has baseline, verdict
    ("hibachi", "火鉢", "ひばち", "charcoal brazier", None, True,
     "Both routes work. The Blender one cannot make the mistake Tom caught in the kit drawing (charcoal in front of the rim)."),
    ("zori", "ぞうり", "", "thonged sandals", None, True,
     "The best kit drawing, because it already uses a small 3D projection. Blender matches it and adds a true shadow."),
    ("shamisen", "三味線", "しゃみせん", "shamisen", None, True,
     "Blender is clearly better: body thickness, pegs and the head curving back all read. The kit version is a thin flat line."),
    ("kendama", "けん玉", "けんだま", "cup-and-ball toy", None, True,
     "Close. Blender gets the hole and cups right automatically; its string hangs oddly."),
    ("manekineko", "招き猫", "まねきねこ", "beckoning cat", None, True,
     "Kit is better. Built from balls and tubes, the Blender cat looks like a balloon figure. Soft modelled forms are that route's limit."),
    ("geta", "下駄", "げた", "wooden clogs", "03984_geta", False,
     "Blender is better: both teeth show and the boards sit convincingly on the ground."),
    ("kyusu", "急須", "きゅうす", "teapot", "04980_kyuusu", False,
     "Blender is better. The kit spout leaves the body at an unnatural angle (noted by Tom); in 3D the angle is simply correct."),
    ("chochin", "提灯", "ちょうちん", "paper lantern", "05800_chouchin", False,
     "About equal. A symmetrical turned shape is easy either way."),
    ("daruma", "だるま", "", "daruma doll", "06539_daruma", False,
     "Blender is better and carries 福 on the belly. Its face is slightly comic."),
    ("torii", "鳥居", "とりい", "shrine gate", "05956_torii", False,
     "Blender is better: the beams and pillars read as solid from a slight angle. The kit version is a flat elevation."),
]
DIAGRAMS = [
    ("ojioba", "伯父・伯母／叔父・叔母", "おじ・おば", "uncles and aunts, older or younger than one's parent",
     "For the おじ and おば entries. Reads comfortably at about 480 px wide; legible but small at 300."),
    ("kimono", "着物", "きもの", "parts of a kimono",
     "Six labelled parts, all existing headwords. Schematic and flat; a labelled Blender drawing would look better."),
]


def uri(path):
    with open(path, "rb") as f:
        return "data:image/svg+xml;base64," + base64.b64encode(f.read()).decode()


def tile(folder, slug, label, alt):
    p = os.path.join(ROOT, folder, slug + ".svg")
    if not os.path.exists(p):
        return f'<figure class="tile none"><div class="blank">none</div><figcaption>{label}</figcaption></figure>'
    kb = os.path.getsize(p) / 1024
    return (f'<figure class="tile"><img src="{uri(p)}" alt="{html.escape(alt)}">'
            f'<figcaption>{label} <span class="kb">{kb:.0f} KB</span></figcaption></figure>')


def body():
    rows = []
    for slug, hw, rd, gloss, eid, base, verdict in WORDS:
        name = f'<span class="hw">{hw}</span>' + (f'<span class="rd">{rd}</span>' if rd else "")
        rows.append(f'''<section class="word" id="{slug}">
  <header><h3>{name}</h3><p class="gloss">{gloss}</p></header>
  <div class="tiles">
    {tile("baseline", slug, "Baseline", hw + " baseline drawing")}
    {tile("svg", slug, "Kit (2D)", hw + " kit drawing")}
    {tile("svg-blender", slug, "Blender (3D)", hw + " Blender drawing")}
  </div>
  <p class="verdict">{verdict}</p>
</section>''')
    diags = []
    for slug, hw, rd, gloss, note in DIAGRAMS:
        diags.append(f'''<section class="word diagram" id="{slug}">
  <header><h3><span class="hw">{hw}</span><span class="rd">{rd}</span></h3><p class="gloss">{gloss}</p></header>
  <div class="tiles">{tile("svg", slug, "Diagram (kit)", hw + " diagram")}</div>
  <p class="verdict">{note}</p>
</section>''')
    return f'''<div class="page">
<header class="top">
  <p class="eyebrow">je-dict-1 · illustration experiment · 2 December 2026</p>
  <h1>Illustration routes compared</h1>
  <p class="lede">Ten Japan-specific objects drawn by code in two ways, with the earlier hand-coded baselines where they exist, and two labelled diagrams. Every drawing is a self-contained SVG placed here as an ordinary image.</p>
</header>

<div class="bar" role="group" aria-label="Drawing size">
  <span class="barlabel">Drawing size</span>
  <button type="button" data-size="200">200 px</button>
  <button type="button" data-size="260" aria-pressed="true">260 px</button>
  <button type="button" data-size="300">300 px</button>
  <button type="button" data-size="480">480 px (enlarged)</button>
</div>

<h2>Objects</h2>
<p class="note">Baselines exist for the first five words only. Tokyo Tower and the Shinkansen were dropped: each is one particular thing that readers can check against the original, so any simplification reads as a mistake.</p>
{"".join(rows)}

<h2>Diagrams</h2>
<p class="note">Labels are real text in the reader's own Japanese font, with each word's kana reading beside or under it.</p>
{"".join(diags)}

<h2>The routes</h2>
<div class="scroll">
<table>
  <thead><tr><th></th><th>Kit (2D)</th><th>Blender (3D)</th><th>Diagram</th></tr></thead>
  <tbody>
  <tr><th>How it is made</th>
    <td>A script places curves and shapes on a flat canvas, using generators for round objects, blocks and straps.</td>
    <td>A script builds a simple 3D model. Blender finds the visible outlines; a small renderer adds hatching and the shadow.</td>
    <td>A script places symbols, lines and text labels.</td></tr>
  <tr><th>Effort per drawing</th>
    <td>One draft, then one to three rounds of looking and fixing. Faces and free curves take longest.</td>
    <td>One model and a choice of viewing angle. Usually one adjustment round. About five seconds to build.</td>
    <td>One draft and one small fix.</td></tr>
  <tr><th>Where it failed</th>
    <td>Depth and overlap are faked by hand, and I got them wrong several times: contents drawn in front of a rim, a hole the wrong shape for its place on a ball, a handle joined by a straight line, a spout at the wrong angle. Hatching in narrow strips looked like ruler ticks. Slender objects came out weak.</td>
    <td>Soft forms: the cat built from balls and tubes looks inflated. Shadows are sometimes too large. Lines are machine-even. Small painted characters are hard to read at this size. Needs Blender and two Python packages installed.</td>
    <td>Furigana set above the kanji would be about 5 px high at this size, so readings sit beside the word instead. The look depends on the reader's font. The kinship tree is tight at 300 px.</td></tr>
  <tr><th>Best for</th>
    <td>Flat or front-view objects, figurines and faces.</td>
    <td>Anything with depth, attached parts or openings. Changing the view is two numbers.</td>
    <td>Relationships and named parts.</td></tr>
  <tr><th>Size of a file</th>
    <td>8 to 31 KB</td><td>13 to 36 KB</td><td>5 to 6 KB</td></tr>
  </tbody>
</table>
</div>

<h2>What I would do next</h2>
<ul class="next">
  <li>Use the Blender route by default for objects, and the kit for diagrams and for figures like the cat.</li>
  <li>Label Blender drawings with the kit's label helpers, to get parts diagrams that are not flat.</li>
  <li>Shorten or drop the ground shadow case by case.</li>
  <li>Decide how readings should appear in diagrams: beside the word as here, or true furigana at a larger display size.</li>
</ul>

<footer><p>Reference photographs and their licenses are listed in <code>illustrations/SOURCES.md</code>. Nothing was traced or copied; every line is drawn by code.</p></footer>
</div>'''


CSS = '''
/* layout: one reading column; each word is a band of three paper tiles side by side */
:root {
  --bg: #f6f5f1; --surface: #fffefb; --ink: #1d1f24; --muted: #5d6068; --rule: #d9d6cc; --accent: #2b4a7a; --paper: #ffffff;
  --display: "Noto Serif JP", "Hiragino Mincho ProN", "Yu Mincho", serif;
  --text: system-ui, -apple-system, "Segoe UI", "Noto Sans JP", "Hiragino Sans", sans-serif;
  --size: 260px;
}
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) {
  --bg: #17191d; --surface: #1f2227; --ink: #e9e7e1; --muted: #a3a59f; --rule: #363a41; --accent: #9db8e6; --paper: #ffffff; color-scheme: dark } }
:root[data-theme="dark"] {
  --bg: #17191d; --surface: #1f2227; --ink: #e9e7e1; --muted: #a3a59f; --rule: #363a41; --accent: #9db8e6; --paper: #ffffff; color-scheme: dark }
body { background: var(--bg); color: var(--ink); font-family: var(--text); font-size: 15px; line-height: 1.55; margin: 0 }
.page { max-width: 1560px; margin: 0 auto; padding-block: 28px 56px;
  padding-left: max(16px, env(safe-area-inset-left, 0px)); padding-right: max(16px, env(safe-area-inset-right, 0px)) }
.eyebrow { color: var(--muted); font-size: 12px; letter-spacing: .06em; text-transform: uppercase; margin: 0 0 6px }
h1 { font-family: var(--display); font-weight: 600; font-size: 30px; line-height: 1.2; margin: 0 0 10px; text-wrap: balance }
h2 { font-family: var(--display); font-weight: 600; font-size: 21px; margin: 44px 0 6px; padding-top: 18px; border-top: 1px solid var(--rule) }
.lede, .note, .verdict, .next, footer p { max-width: 68ch }
.lede { margin: 0; font-size: 16px }
.note { color: var(--muted); margin: 0 0 8px }
.bar { position: sticky; top: env(safe-area-inset-top, 0px); z-index: 5; display: flex; flex-wrap: wrap; gap: 6px; align-items: center;
  margin: 22px 0 0; padding: 10px 0; background: var(--bg) }
.barlabel { color: var(--muted); font-size: 13px; margin-right: 6px }
.bar button { font: inherit; font-size: 13px; padding: 5px 11px; border: 1px solid var(--rule); border-radius: 4px; background: var(--surface); color: var(--ink); cursor: pointer }
.bar button[aria-pressed="true"] { background: var(--accent); border-color: var(--accent); color: var(--bg) }
.bar button:focus-visible { outline: 2px solid var(--accent); outline-offset: 2px }
.word { padding: 22px 0 20px; border-bottom: 1px solid var(--rule) }
.word header { display: flex; flex-wrap: wrap; align-items: baseline; gap: 4px 14px; margin-bottom: 12px }
h3 { margin: 0; font-weight: 600; display: flex; align-items: baseline; gap: 10px }
.hw { font-family: var(--display); font-size: 24px }
.rd { font-size: 13px; color: var(--muted); font-weight: 400 }
.gloss { margin: 0; color: var(--muted) }
.tiles { display: flex; flex-wrap: wrap; gap: 14px; align-items: flex-start }
.tile { margin: 0; width: var(--size); max-width: 100% }
.diagram .tile { width: calc(var(--size) * 1.33) }
.tile img, .blank { display: block; width: 100%; background: var(--paper); border: 1px solid var(--rule) }
.blank { aspect-ratio: 1; display: grid; place-items: center; color: #8a8a8a; font-size: 13px; background: transparent; border-style: dashed }
figcaption { font-size: 12px; color: var(--muted); margin-top: 5px; display: flex; justify-content: space-between; letter-spacing: .02em }
.kb { font-variant-numeric: tabular-nums }
.verdict { margin: 12px 0 0 }
.scroll { overflow-x: auto; margin-top: 10px }
table { border-collapse: collapse; min-width: 720px; width: 100%; font-size: 14px }
th, td { text-align: left; vertical-align: top; padding: 10px 12px; border-bottom: 1px solid var(--rule) }
thead th { font-size: 12px; letter-spacing: .05em; text-transform: uppercase; color: var(--muted) }
tbody th { width: 9.5em; font-weight: 600 }
.next { padding-left: 1.2em; margin: 8px 0 0 }
.next li { margin: 4px 0 }
footer { margin-top: 40px; color: var(--muted); font-size: 13px }
code { font-family: ui-monospace, "SF Mono", Menlo, monospace; font-size: .92em }
'''

JS = '''
(function () {
  var root = document.documentElement, buttons = document.querySelectorAll(".bar button");
  function set(px) {
    root.style.setProperty("--size", px + "px");
    buttons.forEach(function (b) { b.setAttribute("aria-pressed", b.dataset.size === String(px) ? "true" : "false"); });
    try { localStorage.setItem("illus-size", px); } catch (e) {}
  }
  buttons.forEach(function (b) { b.addEventListener("click", function () { set(b.dataset.size); }); });
  try { var s = localStorage.getItem("illus-size"); if (s) set(s); } catch (e) {}
})();
'''

HEAD = ('<title>Illustration Routes Compared</title>\n<meta name="claude:viewport-fit-sides" content="cover">\n'
        '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+JP:wght@500;600&display=swap">\n'
        f'<style>{CSS}</style>\n')


def main():
    frag = HEAD + body() + f"\n<script>{JS}</script>\n"
    full = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">\n' + HEAD + "</head>\n<body>\n"
            + body() + f"\n<script>{JS}</script>\n</body>\n</html>\n")
    out = os.path.join(HERE, "index.html")
    open(out, "w", encoding="utf-8").write(full)
    print("wrote", os.path.relpath(out), f"{len(full) / 1024:.0f} KB")
    if "--fragment" in sys.argv:
        f = sys.argv[sys.argv.index("--fragment") + 1]
        open(f, "w", encoding="utf-8").write(frag)
        print("wrote", f)


if __name__ == "__main__":
    main()
