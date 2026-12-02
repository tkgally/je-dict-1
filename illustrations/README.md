# Illustrations (experiment)

A test of whether drawings made by code can illustrate dictionary entries: black-and-white line
drawings in the manner of a paper dictionary. Nothing here is used by the site yet.

```
illustrations/
  kit/style.json     the look of every drawing: line weights, hatch patterns, canvas sizes, label font
  kit/kit.py         the drawing kit: shapes, hatching, rods, round objects, flat objects in perspective, labels
  src/<slug>.py      one script per drawing
  svg/<slug>.svg     the finished drawings (built; do not edit by hand)
  build.py           builds every drawing, and renders PNGs to look at
  baseline/          earlier hand-coded versions, kept unchanged for comparison
  SOURCES.md         every reference photograph consulted, with its license
```

## What gets a drawing

Only objects that exist in many variations, so that a typical, representative example is a fair
picture of the word: a brazier, a sandal, a lucky-cat figurine. Not one particular thing with a
specific shape that readers can check against the original (Tokyo Tower, the Shinkansen): any
simplification there reads as a mistake. (Decided by Tom, 2026-12-02.)

## Rules

- Everything is drawn by code. Never trace, vectorize or copy an image.
- Reference photographs must be public domain or freely licensed. Read the license on the file's
  own page and record it in `SOURCES.md`.
- Each SVG is self-contained. Its ids and CSS classes carry the drawing's slug as a prefix
  (`zori-hatch-light`, `zori-o`), so several drawings can sit on one page.
- Labels are real text in a real font, never drawn letterforms.
- Look at every drawing before showing it: build with `--png` and open the PNG.

## Build

```bash
python3 illustrations/build.py                      # all drawings
python3 illustrations/build.py zori --png /tmp/out  # one drawing, and a PNG to look at
```

Needs `rsvg-convert` (`apt-get install librsvg2-bin`) for the PNGs only.

## Style

Three canvases: square 240 × 240, wide 320 × 160, tall 160 × 320. Three line weights (outline 1.6,
inner 1.0, fine 0.6). Three hatches (light, dark, cross) and a stipple. Solid black only for small
dark areas. To restyle the whole set, edit `kit/style.json` and rebuild: the kit stamps the style
into each file's own `<style>` block.

## Kit components

| Component | What it draws |
|---|---|
| `smooth`, `poly`, `join`, `dense` | Curves through points, straight runs, mixed outlines |
| `Drawing.revolve` | A round object from its side profile: outline, rim, mouth, bands, side shading, and a clip for things standing inside it (火鉢, 急須, 提灯) |
| `Drawing.prism` | A flat-topped block seen from above: near wall and top face (the board and teeth of 下駄) |
| `Drawing.ball` | A sphere with a crescent of shading |
| `Drawing.rod` | An outlined rod, strap or cord along any path (tongs, sandal thongs) |
| `Proj` | Flat objects seen at an angle, from plan coordinates plus height (ぞうり) |
| `xf` | Lay an object out upright in real units, then turn and scale it onto the canvas (三味線) |
| `Drawing.hatch`, `Drawing.clip` | Hatching inside any outline |
| `Drawing.label`, `Drawing.leader` | Text labels with furigana, and leader lines (for diagrams) |
