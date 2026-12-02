# Session log

Newest last. One entry per working session on illustrations.

## 2026-12-02: the trial (Fable, with Tom)

**Aim.** Test whether drawings made by code can illustrate the dictionary, comparing three routes:
a 2D style kit, Blender, and labelled diagrams. Tom judged each phase.

**What was done, in order.**

1. *Setup.* Installed `rsvg-convert`, `bpy` (Blender 5.3 on Python 3.13), `cairosvg`; later
   `scikit-image`, `fonttools` and the Noto CJK fonts. Added them to the cloud environment's setup
   script. Found that Wikimedia's API returns 429 here but ordinary Commons pages work.
2. *Style kit.* Built `kit/` and redrew seven words Tom supplied baselines for: 火鉢, ぞうり,
   三味線, けん玉, 招き猫, 東京タワー, 新幹線.
3. *Tom's first ruling.* Drop 東京タワー and 新幹線, and as policy draw only objects that exist in
   typical or generic forms. He found the other five better than the baselines, and caught the
   火鉢 charcoal and tongs drawn in front of the rim. Fixed.
4. *Five more words*, chosen by Claude: 下駄, 急須, 提灯, だるま, 鳥居.
5. *Tom's corrections:* the けん玉 hole (wrong shape for its place on the ball, and a white streak
   across it); the 急須 handle joint (straight where it should curve); だるま left to Claude's
   judgement. Fixed. He then allowed characters that are an integral part of an object to be
   drawn, and noted that the 急須 spout was at an unnatural angle.
6. *Blender route* for all ten objects. Tom: "The Blender images look much better."
7. *Diagrams:* 伯父・伯母 / 叔父・叔母 as a family tree, and the parts of a kimono.
8. *Comparison page* of every version from every route.
9. *Tom's decisions:* Blender for objects and figurines, the kit for diagrams; readings beside the
   word, placement to be worked out case by case; burn text into the images. He set out the
   roadmap in `ROADMAP.md`. Label text was converted to outlines the same day.

**Where the results are.** `trial-2026-12-02/`: `svg/` (kit drawings and diagrams), `svg-blender/`,
`baseline/`, the scripts that made them, `compare/index.html`, and `SOURCES.md`. Frozen; not to be
reused.

**Verdicts at the end of the trial.**

| Word | Better route | Note |
|---|---|---|
| 火鉢 | Blender, narrowly | |
| ぞうり | about equal | |
| 三味線 | Blender | flat version is a thin line |
| けん玉 | Blender, narrowly | string hangs oddly |
| 招き猫 | kit | Blender version looks inflated |
| 下駄 | Blender | |
| 急須 | Blender | |
| 提灯 | about equal | |
| だるま | Blender | face slightly comic |
| 鳥居 | Blender | |

**Left undone.** Figurine modelling in Blender needs to improve (lesson 9 in `WORKFLOW.md`). The
setup script changes are unproven until a fresh session starts on the environment.
