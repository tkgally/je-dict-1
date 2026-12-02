# Illustrations

Line drawings for dictionary entries, drawn entirely by code. Not yet used by the site.

**Starting a session? Read `RESUME.md` first.**

```
illustrations/
  RESUME.md            the resume prompt: what to read and where things stand
  ROADMAP.md           the stages Tom has laid out
  WORKFLOW.md          how a drawing is made, the rules, the lessons learned
  LOG.md               what happened in each session
  label-decisions.md   Tom's rulings on how readings appear in diagrams
  SOURCES.md           reference photographs consulted, with licenses
  kit/style.json       the look of every drawing: line weights, hatches, canvas sizes, label font
  kit/kit.py           the 2D kit: shapes, hatching, labels (used for diagrams, and by the Blender route for output)
  blender/bl.py        the Blender route: model builders, line extraction, shading
  blender/<slug>.py    one 3D scene script per object            -> svg/<slug>.svg
  src/<slug>.py        one script per diagram                    -> svg/<slug>.svg
  svg/                 finished drawings (built; never edited by hand)
  build.py             builds the kit drawings in src/
  trial-2026-12-02/    the first trial, frozen: drawings from both routes, baselines, comparison page
```

`blender/` holds only `bl.py`, and `src/` and `svg/` do not exist yet: stage 1 starts from scratch.

## Tools

```bash
apt-get install -y librsvg2-bin fonts-noto-cjk
pip install bpy scikit-image fonttools cairosvg
```

The cloud environment's setup script installs these.

## Build

```bash
python3 illustrations/build.py <slug> --png /tmp/out          # a diagram in src/
cd illustrations/blender && python3 <slug>.py /tmp/out        # an object; writes ../svg/<slug>.svg and a PNG
```

To rebuild something from the trial for reference:

```bash
python3 illustrations/build.py --dir trial-2026-12-02 ojioba
cd illustrations/trial-2026-12-02/blender && PYTHONPATH=../../blender python3 kyusu.py /tmp/out
```

PNGs are for looking at only and are never committed.

## Style

Three canvases: square 240 × 240, wide 320 × 160, tall 160 × 320. Three line weights (outline 1.6,
inner 1.0, fine 0.6). Three hatches (light, dark, cross) and a stipple. Solid black only for small
dark areas. To restyle everything, edit `kit/style.json` and rebuild: the style is stamped into
each file's own `<style>` block, with every id and class prefixed by the file's slug.

Label text is converted to outlines from Noto Sans CJK JP (SIL Open Font License), so it looks the
same on every device. Each label keeps its words in an `aria-label` for screen readers.

## Kit components

| Component | What it draws |
|---|---|
| `smooth`, `poly`, `join`, `dense` | Curves through points, straight runs, mixed outlines |
| `Drawing.term`, `Drawing.label`, `Drawing.leader` | A word with its kana reading, plain text, leader lines |
| `Drawing.hatch`, `Drawing.clip` | Hatching inside any outline |
| `Drawing.revolve`, `Drawing.ball`, `Drawing.rod`, `Drawing.prism`, `Proj` | 2D stand-ins for round objects, straps and blocks. Objects now go by the Blender route; these remain for simple shapes inside diagrams |

## Blender components (`blender/bl.py`)

| Component | What it builds |
|---|---|
| `Scene.lathe` | A turned shape from a profile of (radius, height) points |
| `Scene.tube` | A tube along a path, of constant or varying radius; open or capped |
| `Scene.prism`, `Scene.box` | Flat-sided solids from a plan outline |
| `Scene.ball` | A ball or ellipsoid |
| `Scene.lines`, `Scene.patch` | Loose lines and flat filled shapes in space |
| `Scene.surf_lines`, `Scene.surf_patch` | Lines and filled shapes painted on a curved surface (`ellipsoid`, `plane` give the surface) |
| `Scene.render` | Outlines, hatching and shadow for a chosen view, as a kit `Drawing` |
