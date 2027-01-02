# Illustrations

Line drawings for dictionary entries, drawn entirely by code. The site shows the ones marked
`approved` in `catalog.json` on their entries' pages and on the "Entries with illustrations" list
(stage 2, 3 December 2026; layout approved by Tom).

**Starting a session? Read `RESUME.md` first.**

```
illustrations/
  RESUME.md            the resume prompt: what to read and where things stand
  ROADMAP.md           the stages Tom has laid out
  WORKFLOW.md          how a drawing is made, the rules, the lessons learned
  LOG.md               what happened in each session
  label-decisions.md   Tom's rulings on how readings appear in diagrams
  SOURCES.md           reference photographs consulted, with licenses
  catalog.json         every drawing: the entries whose pages show it, its status, its history (tool: build/illustrations.py)
  ref.py               finds reference photographs on Wikimedia Commons, reads their licenses, saves copies to look at
  kit/style.json       the look of every drawing: line weights, hatches, canvas sizes, label font
  kit/kit.py           the 2D kit: shapes, hatching, labels (used for diagrams, and by the Blender route for output)
  blender/bl.py        the Blender route: model builders, line extraction, shading
  blender/<slug>.py    one 3D scene script per object            -> svg/<slug>.svg
  src/<slug>.py        one script per diagram                    -> svg/<slug>.svg
  svg/                 finished drawings (built; never edited by hand)
  build.py             builds the kit drawings in src/
  trial-2026-12-02/    the first trial, frozen: drawings from both routes, baselines, comparison page
```

The stage 1 first set (3 December 2026, revised once after Tom's review, then approved by him) is 15 objects in `blender/` and 2
diagrams in `src/`, built into `svg/`:

| Slug | Word | Entry |
|---|---|---|
| `hibachi` | 火鉢 | 06121_hibachi |
| `kyusu` | 急須 | 04980_kyuusu |
| `geta` | 下駄 | 03984_geta |
| `zori` | 草履 | 04048_zouri |
| `chochin` | 提灯 | 05800_chouchin |
| `kendama` | けん玉 | 06523_kendama |
| `shamisen` | 三味線 | 04464_shamisen |
| `torii` | 鳥居 | 05956_torii |
| `daruma` | だるま | 06539_daruma |
| `manekineko` | 招き猫 | 06538_manekineko |
| `furin` | 風鈴 | 09929_fuurin |
| `kagamimochi` | 鏡餅 | 19469_kagamimochi |
| `koma` | 独楽 | 10104_koma |
| `toro` | 灯籠 | 13409_tourou |
| `usukine` | 臼 and 杵 | 26038_usu, 26037_kine |
| `uchiwa` | 団扇 | 04544_uchiwa (drawn by the Routine 2026-12-05; approved by Tom 2026-12-13) |
| `sensu` | 扇子 | 04039_sensu (drafted by the Routine, 2026-12-06: not yet checked against a photograph) |
| `hashi` | 箸 | 01026_hashi, 10275_ohashi (drawn by the Routine 2026-12-08; approved by Tom 2026-12-13) |
| `tokkuri` | 徳利 (with お猪口) | 19495_tokkuri, 18478_ochoko (drawn by the Routine 2026-12-10; approved by Tom 2026-12-13) |
| `chawan` | 茶碗 | 01019_chawan (published by the Routine 2026-12-12; Tom asked for a redraw 2026-12-13 and again 2026-12-14; redrawn and published again 2026-12-13 and 2026-12-15, see LOG.md) |
| `kasa` | 傘 | 00639_kasa (drawn by the Routine 2026-12-12; approved by Tom 2026-12-13) |
| `zabuton` | 座布団 | 06120_zabuton (drafted: redrawn 2026-12-22, recognised but still looks flat) |
| `shoji` | 障子 | 04201_shouji (drafted by the Routine, 2026-12-15: the gap beside the slid panel is not clearly an opening) |
| `donabe` | 土鍋 | 07949_donabe (published by the Routine 2026-12-16; approved by Tom 2026-12-23) |
| `suzu` | 鈴 | 03890_suzu (drafted by the Routine, redrawn 2026-12-24: the slit is still faint) |
| `hyoutan` | 瓢箪 | 13547_hyoutan (published by the Routine 2026-12-21; approved by Tom 2026-12-23) |
| `yunomi` | 湯呑み | 04480_yunomi (drafted 2026-12-04; redrawn and published by the Routine 2026-12-22; approved by Tom 2026-12-23) |
| `noren` | 暖簾 | 05803_noren (published by the Routine 2026-12-22; approved by Tom 2026-12-23) |
| `juubako` | 重箱 | 22377_juubako (published by the Routine 2026-12-22; approved by Tom 2026-12-23) |
| `ema` | 絵馬 | 05957_ema (published by the Routine 2026-12-22; approved by Tom 2026-12-23) |
| `hishaku` | 柄杓 | 25493_hishaku (published by the Routine 2026-12-23; approved by Tom 2026-12-23) |
| `kushi` | 櫛 | 03882_kushi (published by the Routine 2026-12-23; approved by Tom 2026-12-23) |
| `omamori` | お守り | 05955_omamori (published by the Routine 2026-12-23) |
| `koinobori` | 鯉のぼり | 05711_koinobori (published by the Routine 2026-12-23) |
| `hagoita` | 羽子板 | 18151_hagoita (published by the Routine 2026-12-23) |
| `takeboki` | 竹箒 | 34792_takebouki, 03910_houki (published by the Routine 2026-12-24) |
| `katana` | 刀 | 02194_katana (published by the Routine 2026-12-25) |
| `shakuhachi` | 尺八 | 04465_shakuhachi (drafted 2026-12-25) |
| `sudare` | 簾 | 10511_sudare (published by the Routine 2026-12-25) |
| `shichirin` | 七輪 | 28597_shichirin (published by the Routine 2026-12-26) |
| `andon` | 行灯 | 20055_andon (drafted 2026-12-26) |
| `kotatsu` | 炬燵 | 05070_kotatsu (published by the Routine 2026-12-26) |
| `kumade` | 熊手 | 13513_kumade (published by the Routine 2026-12-26) |
| `shinai` | 竹刀 | 27833_shinai (drafted by the Routine 2026-12-27) |
| `furoshiki` | 風呂敷 | 05798_furoshiki (drafted by the Routine 2026-12-27) |
| `tabi` | 足袋 | 03730_tabi (drafted 2026-12-25: rigid-looking openings, unclear clasps) |
| `fude` | 筆 | 03601_fude (drafted by the Routine, 2026-12-24: the tuft looks angular and mechanical) |
| `kadomatsu` | 門松 | 14522_kadomatsu (drafted 2026-12-24) |
| `suzuri` | 硯 | 06124_suzuri (drafted by the Routine, 2026-12-23: the ink reads as a solid black shape, not liquid) |
| `tako` | 凧 | 33686_tako (drafted by the Routine, 2026-12-23: the bridle lines read as scratches) |
| `tsuzumi` | 鼓 | 25981_tsuzumi (drafted by the Routine, 2026-12-23: the lacing is hard to follow) |
| `oke` | 桶 | 13135_oke (drafted by the Routine, 2026-12-21: the proud hoops read as stacked tiers) |
| `shogiban` | 将棋盤 | 24835_shougiban (drafted 2027-01-02: pieces too small to read at page size) |
| `kimono` (diagram) | 着物 and 襟, 袖, 袖口, 袂, 帯, 裾 | 01309_kimono and the six parts' entries |
| `ojioba` (diagram) | おじ, おば and 祖父, 祖母, 父, 母, 私 | 00979_oji, 00978_oba and the five other labelled words' entries |
| `soroban` | 算盤 | 04400_soroban (drafted by the Routine, 2026-12-23: bead tips and rod ends cross the top rail) |
| `orizuru` | 折り鶴 | 12782_orizuru (drafted by the Routine, 2026-12-23: ragged slivers where wings, neck and body meet) |
| `kabuto` | 兜 | 11625_kabuto (published by the Routine 2026-12-28) |
| `bonsai` | 盆栽 | 06985_bonsai (published by the Routine 2026-12-28) |
| `taru` | 樽 | 33216_taru (published by the Routine 2026-12-28) |
| `waraji` | 草鞋 | 29127_waraji (drafted 2026-12-28) |
| `koto` | 琴 | 02152_koto (drafted by the Routine 2026-12-29) |
| `otedama` | お手玉 | 06556_otedama (drafted 2026-12-29) |
| `sakazuki` | 盃 | 13677_sakazuki (published by the Routine 2026-12-30) |
| `shamoji` | 杓文字 | 05288_shamoji (drafted 2026-12-30, not on the site) |
| `kinchaku` | 巾着 | 32666_kinchaku (published by the Routine 2026-12-31) |
| `kingyobachi` | 金魚鉢 | 27379_kingyobachi (published by the Routine 2026-12-31) |
| `shuriken` | 手裏剣 | 12851_shuriken (published by the Routine 2026-12-31) |
| `kusakarigama` | 鎌 | 16402_kama (published by the Routine 2027-01-01) |
| `kokeshi` | こけし | 34254_kokeshi (published by the Routine 2027-01-02) |
| `nokogiri` | 鋸 | 05477_nokogiri (published by the Routine 2027-01-02) |
| `kama` | 釜 | 03880_kama (drafted) |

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
python3 illustrations/ref.py /tmp/ref --search "風鈴"          # reference photographs: candidates on Commons
python3 illustrations/ref.py /tmp/ref "File:Glass_windchime.JPG"   # save a copy, print author and licenses
```

To rebuild something from the trial for reference:

```bash
python3 illustrations/build.py --dir trial-2026-12-02 ojioba
cd illustrations/trial-2026-12-02/blender && PYTHONPATH=../../blender python3 kyusu.py /tmp/out
```

PNGs are for looking at only and are never committed. The trial's Blender scenes run on the current
`bl.py`, whose shading has changed since (thin hatching is dropped), so a rebuilt trial drawing
differs slightly from the frozen SVG.

## Style

Three canvases: square 240 × 240, wide 320 × 160, tall 160 × 320. Three line weights (outline 1.6,
inner 1.0, fine 0.6). Three hatches (light, dark, cross), a fine cross-hatch kept for shadows on the ground, and a stipple. Solid black only for small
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
| `Scene.lathe` | A turned shape from a profile of (radius, height) points. A profile that ends where it began makes a seamless ring; `seg=6, flat=True` makes a six-sided block |
| `Scene.tube` | A tube along a path, of constant or varying radius; open or capped |
| `Scene.prism`, `Scene.box` | Flat-sided solids from a plan outline |
| `Scene.ball` | A ball or ellipsoid |
| `Scene.lines`, `Scene.patch` | Loose lines and flat filled shapes in space |
| `Scene.surf_lines`, `Scene.surf_patch` | Lines and filled shapes painted on a curved surface (`ellipsoid`, `plane` give the surface) |
| `Scene.blend` | Several solids fused into one skin with soft joins, for figurines |
| `Scene.snap` | A surface map that lands on the real skin of a fused figure, for painting on it |
| `Scene.surf_shapes` | Filled shapes with holes painted on a surface (characters from `glyphs`) |
| `glyphs` | Outlines of characters from the label font, for writing that is part of an object |
| `Scene.render` | Outlines, hatching and shadow for a chosen view, as a kit `Drawing` |
| `oke` | 桶 | 13135_oke (published by the Routine 2027-01-01) |
| `shogiban` | 将棋盤 | 24835_shougiban (drafted 2027-01-02: pieces too small to read at page size) |
