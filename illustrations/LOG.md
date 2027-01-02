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

## 2026-12-03: stage 1, the first set and Tom's first review (Fable, with Tom)

**Aim.** A new first set of illustrations made from scratch with the settled workflow, including
the ten trial objects drawn anew.

**What was done.**

1. *Tools checked.* `rsvg-convert`, `bpy` 5.3, `skimage`, `fontTools` and the Noto CJK fonts were
   all present in a fresh session, so the setup script works.
2. *References.* Wrote `ref.py` to fetch Commons photographs and read their licenses, with waits
   for the rate limit. Looked again at 27 of the trial's photographs and 15 new ones; all 42 are
   in `SOURCES.md` with licenses read on this date.
3. *Ten trial objects redrawn* by the Blender route with new scene scripts: 火鉢, 急須, 下駄, 草履,
   提灯, けん玉, 三味線, 鳥居, だるま, 招き猫.
4. *Five new objects:* 風鈴, 鏡餅, 独楽, 灯籠, 臼 with 杵.
5. *Two diagrams redrawn* with the kit: the parts of a kimono; おじ and おば.
6. *Tools extended* (`blender/bl.py`): `blend` and `snap` for figurines with soft joins;
   `glyphs` and `surf_shapes` for writing on objects taken from the font (福, 千万両); seamless
   rings and flat-sided blocks in `lathe`; thin hatching and thin shadows dropped by the renderer.
7. *Contact sheet* of all 17 sent to Tom, with the weak ones named (listed in `RESUME.md`).

**What changed from the trial.** 招き猫 is one moulded figure, not balls and tubes (lesson 9 is
answered by the "Figurines" section of `WORKFLOW.md`). だるま's face follows the photographs. The
急須 spout and handle leave the body at measured angles and widen into it. The けん玉 string and
提灯 handle were planned as paths. Lessons 14 to 21 in `WORKFLOW.md` are from this session.

8. *Tom's review.* He approved both diagrams and the smaller readings. For the objects he asked
   for: a ground shadow in a different pattern from the shading on the object (he saw the lines
   run together on 火鉢 and 急須); a longer raised arm on 招き猫 with a longer line dividing it
   from the torso, no patch on the arm, and less bulk on the viewer's left; one eye of the だるま
   filled in; a thicker, longer cord for the 独楽; the 杵 repositioned with the end of its handle
   on the floor.
9. *Revisions.* All made. The ground shadow became a fine cross-hatch built into the renderer,
   so it changed on every drawing. A revised contact sheet was sent. Lessons 22 to 28.

**Left undone.** Tom's verdict on the revised set. Line weight is still machine-even (lesson 12).

## 2026-12-03 (later): Tom approves the first set; stage 2 built (Fable, with Tom)

**Tom's verdict on the revised set:** "These new versions are fine. Please move on to Stage 2 of
the roadmap." Stage 1 was merged.

**What was done for stage 2.**

1. *Catalog.* `illustrations/catalog.json` records each drawing: slug, kind, the word drawn, an
   English description for readers who cannot see it, the entries whose pages show it, an optional
   caption, status and a dated history. All 17 are recorded as approved.
2. *Tool and checks.* `build/illustrations.py` (`validate`, `list`, `show`, `add`, `status`),
   schema `build/illustration_schema.json`, tests `build/tests/test_illustrations.py`. `validate`
   joined `make gate` and the PR checks.
3. *Pages.* An approved drawing appears on each of its entries' pages; the build copies the SVG
   to `docs/illustrations/`. Objects sit beside the headword, diagrams under the header.
4. *Retiring entries.* `retire_entry.py` updates the catalog when an entry is retired or renamed.
5. *Shown to Tom:* screenshots of 火鉢, 風鈴, 杵, 着物, 襟 and おじ at desktop width and five pages
   at phone width, from a local build.

**Left undone.** Tom's approval of the layout; his answers on the kimono diagram's pages and the
family tree's size on a phone. The pull request stays open until then.

**Tom's verdict on stage 2 (same day):** the layout is acceptable; the kimono diagram stays on the
six parts' pages; the family tree goes on every labelled word's page too (祖父, 祖母, 父, 母, 私
added); it is readable enough on a phone. He will check added drawings on his iPhone 15. He also
asked for a prominent "Entries with illustrations" link on the Lists page, leading to a list with
thumbnails that updates itself and is later grouped by category (built: `lists/illustrated.html`),
and for the Explore page to be put on hold with its link removed from every page (done; see
`CLAUDE.md`). Then: "move on to Stage 3."

**Stage 3 built (same day).** A Routine mode, `illustrations` (weight 0.08; prompt
`prompts/illustrations.md`), draws about two illustrations a cycle from a queue
(`illustrations/queue.json`, seeded with 53 traditional objects). Because Tom now reviews after
the fact, a status `published` was added: a drawing goes on the site when a fresh agent, shown
only the picture, names the object and finds no confirmed fault. Only Tom's word sets `approved`;
`revise` sends a drawing back to be redrawn first; `withdrawn` takes it off the site. The mode
sleeps while 40 published drawings wait for him. Details: "How stage 3 works" in `ROADMAP.md`.
The first Routine drawings are the real test of the written workflow, since a different model
will be following it without Fable's memory of stage 1.

## 2026-12-04 — first Routine illustrations cycle (00:15 UTC run, cycle 8)

Drew one word, 湯呑み (04480), as `yunomi` (Blender, a turned cup with tea inside); three Commons
photographs consulted (SOURCES.md). **Not published: left `drafted`.** Two blind checks by fresh
agents both named it a drinking glass (コップ/グラス). The first render had a painted band that read
as a lid seam; it was replaced by tea inside, then by a wavy glaze edge above the foot, which the
second agent read as a water line. A plain turned cylinder does not read as ceramic (lesson 29).
Only one drawing was attempted because the cycle started late in the run. 扇子 and 団扇 remain at
the top of the queue; 湯呑み stays queued for a redraw.

## 2026-12-05 — list page and enlarging on click (interactive, at Tom's request)

`lists/illustrated.html` now shows each drawing once, on the left, with links to all the entries that
carry it on the right: headword (readings as furigana) and gloss, no separate reading line. Grouping by
topic now counts drawings, not entries. On entry pages a click on a drawing no longer opens the SVG;
it lifts the drawing above the entry and enlarges it over about one second to the entry's width, and a
click anywhere (or Escape) shrinks it back. A drawing taller than the window allows is enlarged only
as far as fits (風鈴, for example, on a desktop screen).

## 2026-12-05 — Routine illustrations cycle (12:15 UTC run, cycle 4)

Drew 団扇 (04544) as `uchiwa` (Blender): a flat paper face built as a thin plate, the ribs as lines
fanning from the top of the handle (bare below the paper, faint across it), a curved bamboo bow on
each side, and a flat split-bamboo handle; seen nearly face-on with no ground. Three Commons
photographs (SOURCES.md). First blind check: identified as an uchiwa, but the ribs on the paper
stopped well short of the rim and read as rays; they now run to just inside the rim. Second blind
check (new agent): identified as an uchiwa; its remarks were on the band of bare ribs below the
paper, which is how real uchiwa look in all three photographs. **Published.** Possibly weak: the
handle is a plain stick with no node or split shown. 扇子 was not drawn: the Commons search for it
returned only uchiwa pictures, and the cycle ended with one drawing; it stays at the top of the queue.

## 2026-12-06 — Routine illustrations cycle (00:15 UTC run, cycle 6)

Drew 扇子 (04039) as `sensu` (Blender): a pleated paper leaf built as a zigzag sheet (fold depth in
proportion to the radius, every fold also drawn as a fine line), 13 inner sticks bare between the
rivet and the leaf, a thicker guard stick at each edge, and a rivet; opened to about 120 degrees, seen
nearly face-on with no ground. Three blind checks, each by a new agent, all named a folding fan (扇子).
Round 1 asked for a visible rivet and thicker guard sticks (done); round 2 found the stick tips
poking past the lower edge of the paper as a jagged second arc (fixed: the sticks now stop at the
leaf); round 3 mentioned only things real fans have (two folds per stick, crowded sticks at the
pivot). **Left drafted, not published:** Commons returned HTTP 429 for every image download, so no
reference photograph was looked at (File:Sensu_by_Nathan_Berther.jpg, CC BY-SA 4.0, was found
but could not be opened). Before publishing, compare it with a photograph. Lesson for the leaf: an
open sheet built with bmesh can end up facing away from the viewer and then hatches as an
"inside"; `sensu.py` flips its faces toward the viewer.

## 2026-12-08 — Routine illustrations cycle (00:15 UTC run, cycle 6)

Drew 箸 (01026, also shown on 10275 お箸) as `hashi` (Blender): a pair of round chopsticks 23 cm long
that taper to fine Japanese-style points, with the upper 7 cm hatched light as lacquer, lying with
their tips on a small pillow-shaped 箸置き; seen from above at an angle, with no shadow from the sticks.
One Commons photograph was usable (a hashioki with waribashi; SOURCES.md); the other search hits
showed shop displays. First blind check: chopsticks on a chopstick rest; it noted the rest sat too far
from the tips, the sticks nearly touched and the grip hatching was heavy. All three were fixed (rest
moved toward the tips, wider gap, light hatch). Second blind check (new agent): chopsticks on a
chopstick rest; its remaining points (one stick not tapering, the sticks passing through the rest)
are not in the picture. **Published.** Possibly weak: the rest is small and reads as a bone or
peanut shape; it is secondary to the word.

Tried 座布団 (06120) as `zabuton`: a slab and a flattened dome fused with `blend`. Three renders all
read as a flat board or a mattress: a dome broad enough to show bulges the edges into lobes, and a
narrower one disappears inside the slab. **Left drafted, not blind-checked.** A stuffed cushion
probably needs its top built directly (a grid surface whose height falls off toward the edges,
then rounded over the sides) rather than blended from primitives.

## 2026-12-10 — Routine illustrations cycle (00:15 UTC run, cycle 7)

Drew 徳利 (19495; also shown on 18478 お猪口) as `tokkuri` (Blender): a one-gō ceramic flask, 14 cm tall, with a full low
belly, a long taper to a narrow neck and a small flared mouth, a painted band under the shoulder and one above the foot, and a
cluster of three dark bamboo leaves between them; a small thick-walled sake cup with sake in it stands in front, to the right.
Two Commons photographs (SOURCES.md). The painted decoration and the cup are there because a plain turned flask reads as a
vase (lesson 29). First version: the leaves were fat and merged into a tulip-shaped blob; made thinner and longer. First blind
check: sake flask (tokkuri) with a choko; it noted a leaf cluster cut off at the edge of the body and the cup nearly touching
the flask; both fixed (leaf clusters moved so one faces the viewer, the rest behind; cup moved away). Second blind check
(new agent): tokkuri and choko, "easy to identify"; its other points (the cup lacking an inner rim, the shading) are not in
the picture or are the renderer's house style. **Published.** Possibly weak: the neck may be a little short and wide; the leaf
cluster is small at 240 px. Only one drawing this cycle (the run was near its end). The entry pages were not built locally
to look at the figure (step 7) for lack of time.

## 2026-12-12 — Routine illustrations cycle (09:34 UTC run, cycle 2)

Drew 茶碗 (01019) as `chawan` (Blender): a stoneware rice bowl 11.5 cm across on a low foot ring, a double band under
the rim and one above the foot, ten small five-petalled flowers on the side, filled with a mound of cooked rice drawn
as about 200 small grain outlines in the fine line weight. Two Commons photographs (SOURCES.md). First version: the
grains were placed on a guessed surface and sank under the mound, so the rice read as a lid; the grains now follow the
mound's own profile, and are spaced so they do not overlap. First blind check: a bowl of rice (ご飯茶碗); it found the
mound too high and the grains too sparse (both fixed). Second blind check (new agent): rice in a 茶碗; its other points
(the ground shadow, the diagonal shading, the rim's thickness) are the house style or the real object. **Published.**
Possibly weak: the grains are evenly spaced outlines and could read as seeds.

Drew 傘 (00639) as `kasa` (Blender): an ordinary open umbrella, about 95 cm across, eight panels with a scalloped edge
(a custom canopy mesh, `top()` in `kasa.py`), seams over the ribs, rib-tip caps, a ferrule, a straight shaft, a runner
and a crook handle; seen from a little below (el -12) so the ribs, stretchers and the shaded inside of the canopy show.
Two Commons photographs. First version (from a little above): the blind check named it an umbrella but said the shaft
looked pasted on, with nothing joining it to the canopy; it is now drawn from below with the frame. Ribs and stretchers
are single lines: as thin tubes their two outlines merged into heavy black bars. Second blind check (new agent): an
umbrella (傘, 雨傘); it raised only clarity points. **Published.** Possibly weak: the lines meeting at the runner are
busy at 240 px; the hatching falls on some panels of the inside and not others (the light). The crook handle must lie
across the view: at az -90 it was edge-on.

Both entry pages were built locally and looked at, at 1100 and 390 px: each figure sits beside or above the headword as intended.

## 2026-12-13 — Tom reviews the five Routine drawings (interactive)

Tom looked at the five published drawings on a review page. **Approved:** 団扇 (`uchiwa`), 箸 (`hashi`),
徳利 (`tokkuri`), 傘 (`kasa`). **Revise:** 茶碗 (`chawan`). His words: it "needs to be redone so that it
seems to be full of rice; the current image looks as though rice grains are scattered on the surface of
another substance." The drawing stays on the site until the redraw replaces it. Lesson for rice and
similar fillings: separate grain outlines on a smooth mound read as seeds on a surface; the mass itself
has to look like heaped grains (lumpy edge and silhouette, grains overlapping and packed, no smooth
dome showing between them).

## 2026-12-13 — Routine redraw of 茶碗

Redrew `chawan` as Tom asked. The rice is now about 400 separate solid grains laid on the slope of the
mound (same profile points as before, lesson 32) over an unshaded core just beneath them, so the outline
of the heap is made of grains and nothing smooth shows between them. Grain outlines are drawn at the
inner line weight through a new opt-in style key in `bl.py` (`"contour": "d"`); at full outline weight the
rice was nearly black. The bowl is unchanged. Blind check (fresh agent, 240 px): "a rice bowl heaped
with cooked rice" (茶碗, ご飯); it also said the flowers look flat near the edges, the bowl's hatching runs
close to the cross-hatched shadow, and at 240 px the grains look a little like seeds. **Published.**
Possibly still weak: the grains are uniform in size. No new word was drawn this cycle (time), and the
entry page was not rebuilt locally: the slug, size and placement are unchanged.

## 2026-12-15 — Routine illustrations cycle (00:15 UTC run, cycle 3)

**茶碗 (`chawan`, 01019) redrawn a second time**, as Tom asked on 2026-12-14. The rice is now about
1,300 grains placed so that neighbours touch (centre spacing less than a grain's length) over the whole
mound, front included; each grain is scaled by its distance toward the viewer, about 20% larger at the
front and 20% smaller at the back; the view moved from az -30, el 24 to az -40, el 29; the heap is a
little higher (apex 7.65 cm, was 7.4). Three blind checks (each a fresh agent, 240 px) all named it a
rice bowl of cooked rice (茶碗, ご飯茶碗). All three said the packed grains read as a dense texture at
240 px ("seeds", "gravel"); between rounds the grains were made fewer and a little larger, which
lightened it. They contradicted each other on the heap (too flat; too high). **Published** in answer
to Tom's note. Possibly still weak: the dense texture of the rice at phone size, which follows from
packing the grains; Tom should judge whether it reads as rice.

**障子 (`shoji`, 04201) drawn, left drafted.** Two shōji in a sill and lintel between two posts, the
front one slid across the back one, lattice bars as single strokes over unshaded paper, a wooden kick
panel with a little grain, and the room beyond hatched dark in the gap. All three blind checks named
it a shōji, but the second and third still could not tell what the hatched gap was (an opening, a
wall, a third panel), and found the partly hidden back panel confusing. **Drafted, not published**
(three rounds). It stays in the queue. A next attempt might show the doors from inside a room with
the gap opening onto something legible (a veranda edge, a garden line), or show a single panel.

**Skipped** 風呂敷 for this cycle (knotted cloth is beyond this toolchain at present; left queued),
and 座布団 (an earlier drafted attempt; see 2026-12-08).

## 2026-12-16 — Tom's ruling on 茶碗 (interactive)

**茶碗 (`chawan`, 01019) approved with thinner grain lines.** Tom compared the 2026-12-14 drawing,
the 2026-12-15 redraw and a preview of the 2026-12-15 redraw with only the rice lines thinned, at
240 px and 120 px, and chose the thinned one. The packed grains drawn at the inner weight (1.0) made
the heap read dark and gravelly at 240 px; at the fine weight (0.6) it reads as white rice. In the
SVG the rice contour pass and the grain joins (strokes of the "d" crease/intersection pass lying
along the rice contours) moved to a new `chawan-f` class; bowl, rim, bands and foot keep their
weights. `blender/chawan.py` now asks for `contour: "f"` on the rice; its comment notes that a
re-render puts the grain joins back at "d" until `bl.py` can weight a solid's intersections.

## 2026-12-16 — Routine illustrations cycle

**土鍋 (`donabe`, 07949) drawn and published.** A wide, shallow earthenware pot about 21 cm across with
a thick rim and lid seat, two short ear handles curling up from the rim, and a high domed lid with
throwing ridges (rings following the dome's own profile), a small steam hole facing the viewer and a
hollow ring knob; az -20, el 22. One round of changes after the first render (the ears were thin sticks;
the body a little deep; the steam hole at the side). Blind check (fresh agent, 240 px): "an earthenware
cooking pot with a lid, the kind used for hot-pot dishes: a donabe (土鍋)", naming the side handles, ring
knob and steam hole; its remarks on the ridged lid, the busy rim and the hatching describe intended
features. Possibly weak: it does not look specifically like clay (the agent said it could pass for a
casserole); the ridges are the main cue.

**鈴 (`suzu`, 03890) drawn, left drafted.** A small round bell with a raised middle band, a loop on a
boss, and a slit with round end holes painted on the lower half. All three blind checks named it a
jingle bell (鈴), but each read the slit as a painted band, a seam or a mouth rather than an opening, and
the middle band as a lid edge. Drafted after three rounds; it stays in the queue. Lesson 37: cut the slit
into the shell next time.

## 2026-12-18 — Routine illustrations cycle

**太鼓 (`taiko`, 04049) drawn, left drafted.** A nagado-daiko about 58 cm long lying on its side on a low
stand of two saddle blocks and two rails, with hide heads turned over the edge, a row of 44 tacks at each
end, a ring handle (鐶) on the side and two drumsticks on the floor; az -35, el 20. All three blind checks
named it a taiko (nagado-daiko) at once. Between rounds the stand was raised and widened so both saddle
blocks show, and the rail ends were tucked in; each check still found the stand hard to read (the curved
cradle under the barrel is hidden from this view, so the drum seems to sit on flat blocks), and two found
the barrel's bulge slight. Drafted after three rounds; it stays in the queue. Next time: a lower view or
an end-on stand that shows the cradle curve, and a fuller bulge.

**賽銭箱 (`saisenbako`, 24468) drawn, left drafted.** A plank-built box about 90 cm wide with a raised rim,
slats across the top and four square posts down to the ground; az -28, el 30, lit from the right so the
long front stays white. The first blind check called it a wooden crate. With 賽銭 written on the front
(rule 5: writing that belongs to the object) the next two named it an offertory box, but the first read
the top as a flat grate and, after the slats were sunk into a funnel, the second read them as thin rails
with wide gaps. Drafted after three rounds; it stays in the queue. Lesson 38.

## 2026-12-19 — Routine illustrations cycle

**やかん (`yakan`, 02476) drawn, left drafted.** A round aluminium kettle about 24 cm across with a
stepped lid and black knob, a spout from the lower belly curving up, and a bail handle (wire arms, black
grip) hinged on lugs at the shoulder in the plane of the spout; az -38, el 20 (turned toward the spout
so its join reads as a curve). All three blind checks named it a kettle (やかん) at once. Between rounds
the spout was thickened and lengthened and the lugs enlarged; every check still called the spout thin or
stuck on and the far (right) handle mount hard to see at 240 px. Drafted after three rounds; it stays in
the queue. Next time: a fuller spout base that widens into the body, and a view that shows both lugs.

**蚊取り線香 (`katorisenkou`, 06751) drawn, left drafted.** A three-turn spiral of incense about 12 cm
across over a wider shallow metal dish, a wisp of smoke from the outer end; az -25, el 34. All three
blind checks named it a mosquito coil (蚊取り線香). The coil first lay on a small clip that read as a
blob, then was raised on a thin pin through its inner end, and a dark ember was added at the lit tip;
the checks still found the strand reads as wire or a spring (a round tube with even outlines) and the
centre support unclear. Drafted after three rounds; it stays in the queue. Lesson 40.

## 2026-12-21 — Routine illustrations cycle

Chosen as simple turned forms after four cycles whose drawings stayed drafted; the words above them in the queue were not skipped.

**瓢箪 (`hyoutan`, 13547) drawn and published.** A dried bottle gourd about 26 cm tall with a flat-sitting lower bulb, a narrow waist, a smaller upper bulb, a short neck with a lip and a wooden stopper, and a cord round the waist with a knot and two tasselled ends hanging over the lower bulb; az -20, el 14, tall canvas. All three blind checks named it a gourd (瓢箪). Round 1 found the knot a flat disc, the cord ends rod-like and the gourd floating: the knot was rebuilt as two beads facing the viewer, the ends spread apart, the tassels enlarged and the base flattened. Round 2 found the tassels rigid, like thimbles: fibre lines were painted down their skirts. Round 3 remarked on the short neck (as in the reference), the round knot (could pass for a button) and the shadow style, none a fault in the drawing. Possibly weak: the knot.

**桶 (`oke`, 13135) drawn, left drafted.** A low round bath tub (湯桶) of 26 staves, about 26 cm across, with two hoops; az -25, el 32. All three blind checks named it a wooden tub (桶). Each found the hoops hard to read: first as a moulded rim and foot, then, after they were moved in from the rim and base, as stacked tiers with the staves stopping at each ring; and the floor does not show. Drafted after three rounds; it stays in the queue. Lesson 41.

## 2026-12-22 — Routine illustrations cycle (00:15 UTC run, cycle 6)

Redrew 湯呑み (04480, `yunomi`), drafted on 2026-12-04 after two blind checks called it a glass. The
wavy glaze line (read as a water level) is gone; the cup now has thick walls, a rounded rim, and a large
茶 from the label font on the side facing the viewer. One blind check: a fresh agent named it a 湯呑み,
the tall handleless green-tea cup, and mentioned the 茶 as typical of sushi-shop cups. It thought the rim,
foot and shadow slightly uneven; I could not confirm these at 480 px (the far inner wall in perspective
and the standard ground hatch). **Published.** Only one drawing this cycle: it started at 100 minutes
into the run. References: the three photographs already in SOURCES.md (2026-12-04). Lesson 42.

## 2026-12-22 — Routine illustrations cycle (04:23 UTC run, cycle 7)

**暖簾 (`noren`, 05803) drawn and published.** A soba shop's curtain: one cloth about 118 cm wide, slit into three flaps, hung by loops from a bamboo pole, そば down the middle flap; az 0, el 10. The first version (three separate panels, turned view) was faulted by the blind check for slits that ran to the top and a tilted pole; the second, one cloth with slits cut from the hem, was identified at once with minor remarks (the loops look like clips at 240 px).

**重箱 (`juubako`, 22377) drawn and published.** Two closed tiers and an open one holding rolled omelette, kamaboko and black beans, plum blossoms on the front, the lid beside it; az -20, el 34. Identified as a 重箱 by both checks. Possibly weak: the foods are hard to name at 240 px, and the lid could pass for a tray.

The words above 暖簾 and between it and 重箱 in the queue were not skipped. Note for `ref.py`: its `--search` returned no files in this session (the media search page lists none without JavaScript); `index.php?title=Special:Search&ns6=1&fulltext=1` lists them. Lesson 43.

## 2026-12-22 — Routine illustrations cycle (09:23 UTC run, cycle 6)

**絵馬 (`ema`, 05957) drawn and published.** Five-sided board with roof strips, red-cord loop (drawn black), 合格 in the middle. Three blind checks all named it; a painted torii was removed after it was read as the character 开. Possibly weak: the roof strips meet a little unevenly at the peak.

**座布団 (`zabuton`, 06120) redrawn, left drafted.** A padded square with a bulging side, stitched tuft and corner tassels; az -24, el 34. Named 座布団 in all three blind checks, but the side still looks flat and the tuft can read as an insect. Small painted blossoms read as paw prints and were removed. References: the two 2026-12-08 photographs.

## 2026-12-23 — Routine illustrations cycle (01:15 UTC run, cycle 6)

**柄杓 (`hishaku`, 25493) drawn and published.** Wooden cup with the handle through its side and across to the far wall; az 35, el 30. A first blind check was discarded because the image's file name gave the word away; it did point out a handle that seemed to cross the rim, which was fixed by turning the view. The second, under a neutral name, identified it. Possibly weak: nothing says wood or bamboo, and the handle seen inside the cup may puzzle.

**櫛 (`kushi`, 03882) drawn and published.** Rounded-back wooden comb lying flat; az -14, el 56. Identified both times. Possibly weak: the tooth tips crowd at 240 px. A groove along the back was removed (it read as a second layer).

## 2026-12-23 — Tom's verdict

Tom checked the eight published drawings (湯呑み, 土鍋, 瓢箪, 暖簾, 重箱, 絵馬, 柄杓, 櫛): "good enough for now". All recorded as `approved`; he asked not to be reminded about them.

## 2026-12-23 (later Routine cycle)

**算盤 (`soroban`, 04400) drawn, left drafted.** Nine rods, bicone beads, az -7, el 74. All three blind checks named it a soroban; the last still saw bead tips and rod ends crossing the top rail. Try beads slightly smaller than the frame height.

**折り鶴 (`orizuru`, 12782) drawn, left drafted.** Closed flat solids; az -32, el 34. All checks named it; the last saw ragged slivers where the wing, neck and tail solids pass through the body. Build the body and flaps as one mesh sharing edges instead of overlapping solids.


## 2026-12-23 (third Routine cycle of the day)

**お守り (`omamori`, 05955) drawn and published.** Flat pouch with cut corners, double-loop cord knot, 御守; az -18, el 10. Named an omamori by both blind checks; a small bead on the loop, read as a stray mark, was removed. Possibly weak: the pouch looks rigid, like a card.

**鯉のぼり (`koinobori`, 05711) drawn and published.** Pole with wheel, ribbon streamer and three carp with eyes, scales and forked tails. Named at once by both checks; the bridle cords were lengthened after the first. Possibly weak: the top wheel reads like a flower. Reference images beyond one toy set were refused by Commons rate limits (lesson 47 records a drawing-tool trap).

## 2026-12-23 (fourth Routine cycle of the day)

**羽子板 (`hagoita`, 18151) drawn and published.** Paddle with wrapped handle and two plum blossoms, shuttlecock beside it; az -14, el 9. Named by both blind checks. Possibly weak: the feathers look like leaves.

**硯 (`suzuri`, 06124) drawn, left drafted.** Rectangular stone with rim, floor and well, ink stick beside it; az -24, el 50. Named in all three checks, but the ink read as a black pill or button (lesson 48).

凧 was passed over: the freely licensed photograph found showed only a kite far off in the sky.

## 2026-12-23 (Routine, fifth cycle)

- 凧 (`tako`): drafted. All three blind checks named it (凧, 角凧), but the bridle lines across 龍 were
  read as scratches and the reel as a box or tag.
- 鼓 (`tsuzumi`): drafted. All three blind checks named it (鼓, probably 小鼓), but the lacing was hard to
  follow and the rim knots read as pegs. A stiff hanging cord end added for the third check was
  removed afterwards.
- 筆 was not drawn: Commons refused the brush photographs (HTTP 429), so there was no reference to view.
  It stays queued.


## 2026-12-24 (Routine)

**竹箒 (`takeboki`, entries 34792 and 03910 箒) drawn and published.** Bamboo handle, sheaf tied twice, loose
twigs. Named a takebouki by all three blind checks; possibly weak: the twigs are thinner and straighter than a
real broom's.

**門松 (`kadomatsu`, 14522) drawn, left drafted.** Three slant-cut bamboo, pine fans, bound base. Named in all
three checks, but the cut ends read as rings or hand mirrors and the pine as starbursts. Try a slanted face with
a pointed upper tip (view turned to show it in profile) and pine with visible twigs, plus a straw mat on the base.

## 2026-12-24 (Routine): 鈴 and 筆, both left drafted

- 鈴: the slit is now cut through a hollow shell with `s.boolean` (lesson 37). One blind check named
  it at once, but said the slit is faint and reads as an inner band, and the middle band is heavy.
  The black core meant to darken the slit does not show in the render (cause not found).
- 筆: new scene. Named 筆 in all three blind checks. Faults: a hard line across the inked tip
  (removed), then an angular tuft outline with mechanical hair lines. The outline was smoothed
  after the third round and not re-checked, so it stays drafted.
No reference photographs were consulted for these two drafts; do so before publishing either.

## 2026-12-25 (Routine)

**刀 (`katana`, 02194) drawn and published.** Bare curved blade above its dark scabbard. Named a katana in all
three blind checks; minor wishes left: the guard is small and the cord bow busy.

**足袋 (`tabi`, 03730) drawn, left drafted.** A pair of split-toe socks, named in all three checks, but the
round openings read as pipes, the こはぜ as a vent or ladder, and the two socks look like copies. Next try:
show the back opening as an overlapping slit with hooks, and draw the pair from a view where the big toes
mirror each other.

## 2026-12-25 (Routine): 簾 published, 尺八 left drafted

**簾 (`sudare`, 10511) drawn and published.** Hanging blind with cloth band, two hooks, lower end rolled and
tied. Named すだれ in both blind checks; possibly weak: the spiral at the roll's end is small.

**尺八 (`shakuhachi`, 04465) drawn, left drafted.** Named 尺八 in all three checks, but the slant-cut mouthpiece
with its inlay reads as a dark blob. Next try: a larger top seen more from the front, or a separate enlarged view
of the mouthpiece. Round marks for rootlets read as extra holes; do without them.

お猪口 was skipped: the approved 徳利 drawing already shows it on 18478.

## 2026-12-26, Routine

- 七輪 (`shichirin`): published. Two blind checks named it a shichirin. The air door was given a track and
  the handle's lugs moved into view after the first. The second still said the lumps could be stones and
  the door a switch.
- 行灯 (`andon`): drafted. All three checks named it an andon. After the third, an enlargement showed
  broken lines where the top rails met the posts; fixed (lesson 51), but there was no check left.


## 2026-12-26, Routine (later cycle)

- 炬燵 (`kotatsu`): published. All three blind checks named it. After them: a padded hem, stems on the
  oranges, and no hatching on the quilt. The checkers still found the quilt could pass for a tablecloth.
- 熊手 (`kumade`): published (the bamboo rake, the first sense; not the festival charm). All three checks
  named it. After them: shadow strip removed, 11 tines instead of 13, deeper hooks. The last check still
  found the neck busy.
- One freely licensed photograph each (Commons refused the further downloads).

## 2026-12-27, Routine

- 竹刀 (`shinai`): drafted. The first two blind checks named it a shinai; the third, after the cord was moved
  well away from the shaft, read it as tweezers. The cord was moved back afterwards, unchecked (lesson 53).
- 風呂敷 (`furoshiki`): drafted. All three checks named it a furoshiki bundle, but each found the knot's ends
  stiff, like wings, which is true of the drawing (lesson 54).

## 2026-12-27, Routine (later cycle)

- 注連縄 (`shimenawa`): drafted. All three blind checks named it. Still open after the third: the two hanging
  cords end in mid-air (run them off the canvas or to a beam), and the tassels can read as small brooms.
- 茶筅 (`chasen`): drafted. All three checks named it. Still open: the tine tips look like capped tubes
  (taper them to points), and the inner cluster is not clearly separate from the outer ring (lesson 55).

## 2026-12-28, Routine

- 兜 (`kabuto`): published. Named a kabuto in all three checks (the first check's file path held the word,
  so it was not blind; later ones used neutral folders). After them: face-on view, horn mount, chin cord,
  wider neck guard of four tiers. Still weak: the chin cord can read as a ribbon tied under the brim.
- 盆栽 (`bonsai`): published. Named a pine bonsai in all three checks. After them: needle tips on the pad
  edges, bark marks, thicker branches. Still weak: the side branches look thin, little root flare.

## 2026-12-28, Routine (second cycle)

- 樽 (`taru`): published (the straw-wrapped sake cask). Two blind checks named it. After the first: cord
  ends that showed as bumps removed, ground shadow dropped. Still weak: little straw texture; the ropes
  over the top can look like a handle.
- 草鞋 (`waraji`): drafted. All three checks named it, but the cord routing stayed confusing (lesson 58).

## 2026-12-29, Routine

- 琴 (`koto`): drafted. All three blind checks named it a koto. Still open: the bridges read as pegs at
  240 px, the strings are faint, the end saddles can read as straps (lesson 59).
- お手玉 (`otedama`): drafted. Named in the first two checks; the third guessed sweets or buns first. The
  round pouch reads as a bun or onion beside the pieced bags (lesson 60).

## 2026-12-30, Routine

- 盃 (`sakazuki`): published. Drawn with a 徳利 beside it; alone it was read as a footed fruit bowl. The
  second blind check named a sake cup and flask.
- 杓文字 (`shamoji`): drafted. All three blind checks named a rice paddle, but the heap on it does not
  read as rice grains at 240 px (beans, then mashed food or cauliflower).
- Restocked: the queued words left are nearly all ones already drawn and left drafted; only 神輿 is untried.

## 2026-12-31, Routine

- 巾着 (`kinchaku`): published. Named a drawstring pouch in all three checks. Fixed along the way: a squashed
  flower at the edge, a ground shadow read as a mat. Still weak: the bow can look laid on the neck; flat print.
- 金魚鉢 (`kingyobachi`): published. Named a goldfish bowl in all three checks. Fixed: pebbles running into the
  foot, crowded fish. Still weak: pebbles in one row; the weed is barely rooted.
- Commons searches and downloads were rate-limited, so each drawing rests on one reference photograph.


## 2026-12-31, Routine (second cycle of the day's later run)

- 手裏剣 (`shuriken`): published. Named at once; remarks only on edge thickness and perspective.
- 釜 (`kama`): drafted. All blind checks named a flanged rice pot, but the ring stand it sits on was
  found odd twice, and iron does not look different from wood. Tried first on a round stove with firewood;
  the sticks read as rods, so the stove was dropped.
- Commons file search returned nothing; category pages worked, with some image downloads refused (429).

## 2027-01-01, Routine

- 鎌 (`kusakarigama`): published. All three blind checks named a sickle. Fixed along the way: a broad blunt blade, then a
  blade that ran on from the handle like a hook. Still weak: how the blade is fixed into the handle is not shown.
- 鍬 was chosen as well but not drawn: Commons refused the category pages (429) and no reference could be had.

## 2027-01-01, Routine (second illustrations cycle of the day)

- 桶 (`oke`): published. Thin solid-dark hoops instead of proud bands (answers lesson 41), floor boards, higher
  view. Named a wooden tub in three blind checks. Still weak: two checks said たらい is the closer word for
  so wide a tub; floor seams are faint.
- 蚊取り線香 (`katorisenkou`): redrawn, left drafted. The flat hatched strip now reads as a coil at once
  (all three checks), but the centre stand was still read as a key, knob or wick.

## 2027-01-02, Routine

- こけし (`kokeshi`): published. Named at once. A ground shadow that read as a scrap of netting was removed.
  Still weak: the flower could pass for a fan or insect; the hair is in hard black patches.
- 鋸 (`nokogiri`): published. Named a ryoba saw twice. Still weak: the winding can look like a threaded rod; the neck looks stubby.

## 2027-01-02, Routine (second illustrations cycle of the day)

- 将棋盤 (`shogiban`): drafted. Named a shogi board in all three blind checks, but each found the pieces
  hard to read at 240 px (dark blobs, pentagon shape barely visible). Fixed along the way: star dots, feet that
  looked stuck on, pieces all one size. A next try might show a few large pieces on one corner of the board.
- A soy sauce dispenser (醤油差し) was chosen as the second drawing but not drawn: Commons searches returned nothing.
