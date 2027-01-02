# Workflow: making an illustration

Settled in the trial of 2 December 2026. Revise this file whenever Tom's feedback teaches something
general. It must be plain enough for a different model to follow without this session's history.

## Target style

Black-and-white line drawings in the manner of traditional paper-dictionary illustrations: clean
outlines, diagonal hatching for shading, solid black only for small dark areas. Output is SVG,
shown on the site at roughly 200 to 300 px (diagrams may need more).

## Rules (Tom's; do not bend them)

1. **Everything is drawn by code.** Never trace, vectorize or copy any existing image, whether a
   photograph, an old illustration or clip art.
2. **References** may be consulted for shape, proportion and detail, but only images that are in
   the public domain or freely licensed (Wikimedia Commons, or Wikipedia images under a free
   license). Read the license on each image's own file page; some Wikipedia images are non-free
   "fair use" files and must not be used. Record the URL, author and license of every reference in
   `SOURCES.md`. Do not look at existing line drawings of the object as references.
3. **Only typical objects.** Draw objects that exist in many variations, so that a representative
   example is a fair picture (a brazier, a sandal, a teapot). Do not draw one particular thing with
   a specific shape that readers can check against the original (Tokyo Tower, the Shinkansen).
4. **Self-contained files.** Each SVG stands alone, and every id and class is prefixed with the
   file's slug, so several can share a page.
5. **Text.** Labels are real text from a real font, converted to outlines at build time so they do
   not depend on the reader's fonts. Never hand-draw letterforms for labels. Exception: characters
   that are an integral part of the object itself (福 on a だるま, 千万両 on a 招き猫's coin) may be
   drawn as part of the drawing.
6. **Look before showing.** Render every SVG to PNG, look at it, and revise before Tom sees it.
7. **Image-model pictures** are a backup only. If a drawing still fails after a few rounds, tell
   Tom; he may supply one as a rough composition guide. Never trace it.
8. **Tom approves.** Nothing counts as finished until he has seen it.

## Which route

| Subject | Route | Tool |
|---|---|---|
| Objects and figurines | Blender (3D model, outlines found by Blender) | `blender/bl.py` |
| Diagrams (relationships, named parts, positions) | Kit (2D) | `kit/kit.py` |

A parts diagram of an object can combine them: a Blender drawing with kit labels on top.

## Steps for an object (Blender route)

1. **Choose the word.** It must be an existing headword, a physical thing a picture explains
   better than words, and pass rule 3. Check `build/word_id_lookup.json` (`by_reading`).
2. **Gather three or so reference photographs** from Wikimedia Commons, showing the object from
   different sides. `python3 illustrations/ref.py <dir outside the repo> --search "<word>"` lists
   candidates; `ref.py <dir> "File:…" …` saves a copy to look at and prints each file's author and
   licenses as a row for `SOURCES.md`. Open every photograph and look at it: a search result can
   show the event and not the object (the first 餅つき photographs showed no mortar). List only
   photographs you looked at and used.
3. **Decide what a learner needs to see**: the parts that define the object and distinguish it
   from near neighbours (下駄 needs its two teeth; 急須 its side handle). Choose the view for that.
4. **Write the scene script** `blender/<slug>.py`. Build the object from real proportions in
   centimetres: `lathe` for turned shapes, `tube` for handles, straps and spouts, `prism` and `box`
   for flat-sided parts, `ball` for rounded masses. Paint surface detail with `surf_lines` and
   `surf_patch` (or `lines` and `patch` on flat faces). Leave tubes open-ended where the real
   object is hollow, so the inside shows as dark. For a figurine or anything moulded in one piece,
   build the parts and fuse them with `blend` (see "Figurines" below). Writing that belongs to the
   object comes from the font: `glyphs()` with `surf_shapes`.
5. **Render** with `Scene.render(slug, title, az=…, el=…, ground=0.0)`. `az` is where the viewer
   stands round the object and `el` how far above. Try two or three views and keep the one that
   shows the defining parts best. Objects usually sit well at `el` 20 to 30; tall or front-facing
   things at 8 to 12; flat things at 40 to 50.
6. **Look at the PNG** at 480 px and again at about 260 px. Check against the list below.
7. **Show Tom** a contact sheet and say which drawings you think are weak and why.

## Figurines (Blender route)

Worked out on 招き猫 in stage 1; it answers lesson 9.

1. Build the figure from overlapping rounded parts (`ball`, `tube`, a squashed `lathe` for ears),
   each a little larger than it looks, and collect them in a list.
2. `cat = s.blend("cat", parts, voxel=0.13, smooth=14)` fuses them into one skin and rounds every
   seam. On a figure about 17 units tall, voxel 0.13 and 14 rounds of smoothing gave joins like
   moulded ceramic. More smoothing softens joins and also blunts ears and paws.
3. Paint on the fused skin through `s.snap(cat, surf)`, where `surf` is a rough guide surface
   (`ellipsoid(...)` round the head, or a small function that gives a point and an outward
   direction). The paint lands on the real skin wherever blending moved it.
4. Render with `crease=100`. With the default the soft seams throw short broken lines.
5. Things worn or held (collar, bell, coin) stay separate solids added after the blend. Check that
   no limb buries them: the cat's raised arm first hid half the collar.

A fused figure takes about 25 seconds to render, against 5 for a turned object.

## Steps for a diagram (kit route)

1. Decide the one thing the diagram must make clear, and leave out everything else.
2. Write `src/<slug>.py`: a `draw()` function that returns a `Drawing`. Use `term()` for a word
   with its reading, `label()` for plain text, `leader()` for leader lines.
3. Build with `python3 illustrations/build.py <slug> --png <dir>` and look at it at the size it
   will be shown.
4. Readings: follow `label-decisions.md`. Show Tom, and record his ruling there.

## Checks before showing Tom

- Does anything overlap in a way that could not happen in the real object?
- Are attached parts (handles, spouts, straps) at a natural angle, and do they join in a curve
  where the surface is curved?
- Is every hatched area at least about 8 units wide? Narrow hatching looks like ruler ticks.
- Is the ground shadow modest? Shorten it (`shadow_len`) or drop it (`ground=None`) if it runs off
  the canvas or forms a long band.
- Is solid black confined to small areas?
- Does it read at 260 px, not only enlarged?
- Would a learner who has never seen the object understand what it is and what its parts are?

## Lessons learned (add to this list)

From Tom's corrections in the trial:

1. **Contents of a vessel sit behind its near rim.** In the kit drawing of 火鉢 the charcoal and
   tongs were drawn in front of the rim, "which is not feasible". In 3D this cannot happen; in the
   kit, use `Revolved.inside()`.
2. **A hole on a ball is not a plain ellipse placed by eye.** Seen off-centre it is squeezed
   toward the centre of the ball. Also keep other markings clear of it (a white streak crossed the
   けん玉 hole).
3. **Where a handle or spout meets a rounded body, the joint is a curve**, not a straight line
   (急須 handle).
4. **Attached parts must leave the body at a natural angle** (the kit 急須 spout did not). Check
   against the references.
5. **Specific landmarks and vehicles invite comparison with the real thing** and are out of scope
   (rule 3).
6. **Tom found the Blender drawings "much better"** than the kit drawings for objects. Depth,
   overlap and joins come out right without being faked.

From Tom's corrections to the stage 1 first set (3 December 2026):

22. **The shadow on the ground is a different pattern from the shading on the object.** With the
    same diagonal hatch on both, the lines ran straight on from the dark side of the 火鉢 onto the
    floor and the two merged. The ground shadow is now a fine cross-hatch at an angle to the
    object's hatch (`ground` in `kit/style.json`, class `hg`); the renderer applies it to every
    drawing, so a scene script cannot get this wrong.
23. **A limb must read as a limb for its whole length.** The 招き猫's raised arm, fused into the
    body, looked too short because only its upper part had an outline. It is now fused as a
    separate piece that starts low on the chest, so a line divides it from the torso all the way
    up. Fuse the body as one piece and a raised or free limb as another.
24. **Check the balance of a figure's masses.** The same cat was too heavy on the viewer's left
    (arm, haunch and a three-quarter view all on one side). Keep a raised limb close to the body
    and turn the figure nearer to face-on.
25. **Leave out markings that do not help.** The cross-hatched patch on the cat's arm was
    unnecessary. One or two patches say "calico"; more is clutter.
26. **Tools are shown resting naturally.** The 杵 stood with its handle in the air, which no one
    would leave it doing. It is now propped on the 臼 with the end of its handle on the floor.
    Before posing a second object, ask how a person would actually put it down.
27. **Cords and strings need body.** The 独楽's cord as a single line was too thin and too short.
    Draw a cord as a thin tube (two outlines) and give it enough length to be noticed.
28. **だるま has one eye painted in.** Tom's choice over both eyes blank.

From my own review during the trial:

7. Accurate proportions make slender objects (三味線) look weak when drawn flat. A 3D view with
   visible thickness fixes this.
8. Hatching the whole of a coloured object (the red だるま) is acceptable when the colour contrast
   is what makes the object recognisable; keep the hatch light.
9. A figure built from plain balls and tubes looks inflated (the Blender 招き猫: hard seams where
   limbs meet the body, ears as plain cones). Figurines are on the Blender route by Tom's decision,
   so they need better modelling: blended joins, shaped ears and paws, more reference to real
   figurines. This is the main unsolved problem going into stage 1.
10. Faces drawn from simple geometric marks come out slightly comic (the Blender だるま). Study the
    references' brushwork and proportions.
11. Small painted characters (千万両 on the coin) are illegible at display size if drawn at true
    scale. Enlarge them slightly or simplify.
12. Lines from Blender are machine-even. Nothing has been done about this yet; if Tom wants more
    life in the line, varying weight along a stroke is the place to start.
13. Loose details in space, such as a hanging string or a wire handle, need their path planned as
    carefully as the solid parts (the けん玉 string and 提灯 handle both came out odd).

From my own work on the stage 1 first set (3 December 2026); Tom has seen the results and did not object:

14. **Painted marks are placed in centimetres, not degrees.** On a turned body a mark given in
    degrees round the axis is squeezed or stretched as the radius changes (the first だるま had
    tall oval eyes and a 福 half its proper width). Convert: degrees = centimetres ÷ radius at that
    height (`cm()` in `daruma.py`).
15. **A face painted on a doll follows the photographs' brushwork, shape for shape**, and leaves
    out anything the photographs do not show. The comic look of the trial だるま came from an
    invented U-shaped nose and a diamond mouth; real ones have blank round eyes ringed by the
    eyebrow and beard strokes, and a small bar for a mouth.
16. **Choose the view by what each part does to the outline.** A part pointing at the viewer
    shrinks to a stub (the 急須 handle at az -33, the 三味線 pegs seen along their length); a
    flat object seen face-on hides its other parts (the 独楽 seen from above showed no foot).
    Turn the object until every defining part runs across the picture.
17. **A thin shadow is worse than none.** The shadow of a rod, string or neck hatches as a row of
    ticks. The renderer now drops strips of shadow narrower than about 6 units, and long thin
    parts can be told to cast none (`style={"shadow": False}`).
18. **Paint must sit clear of the surface in proportion to the scene.** A band 0.015 above a
    surface vanished in places on a 10-unit object; 0.05 to 0.1 is safe. Scenes measured in
    metres or with large numbers need `s.eps` raised to match.
19. **A ring is a closed profile.** `lathe` closes a profile that ends where it began without a
    seam; before this, the collar showed a dashed line along the seam.
20. **Check which way a many-sided block faces before painting its faces.** A six-sided `lathe`
    has a flat face toward -y already; turning it 30 degrees put a corner there and the window
    patch disappeared into the stone.
21. **Glass cannot be shown as transparent.** The 風鈴 is drawn as an opaque globe seen from a
    little below, so the mouth and clapper show.

From the first Routine cycle (4 December 2026):

29. **A plain turned cup reads as a drinking glass.** Two blind checks named the first 湯呑み a
    tumbler (コップ). Smooth even walls, a clean rim and light side hatching all say "glass". A
    ceramic cup needs cues that glass never has: a visibly thick, slightly uneven rim, a bare
    clay foot ring seen from a little below, throwing ridges, a painted motif. A wavy glaze line
    alone reads as a water level.
30. **An open sheet can face the wrong way.** A single-sided mesh (the pleated leaf of the 扇子)
    gets its normals from `recalc_face_normals`, which may point them away from the viewer; the
    renderer then hatches the whole sheet dark as an inside. Check the summed normal after
    building and reverse the faces if it points away (`sensu.py`).

From the Routine cycle of 10 December 2026:

31. **Find which way a painted motif faces before placing it.** On a turned body the angle `u` of a
    painted mark is not simply related to the camera's `az`: on the 徳利 at az -30, a leaf cluster at
    u 15 sat at the right edge and one at u 170 at the left, and the one facing the viewer was near
    u 60. A motif at the silhouette reads as clipped (the blind check said so). Render once with a
    single test mark, see where it lands, then place the motif.

From the Routine cycle of 12 December 2026:

32. **Paint on a surface must follow that surface's own profile.** The 茶碗's rice grains were placed
    on a guessed formula for the mound and sank beneath it, so the rice read as a lid; interpolate the
    same profile points the `lathe` uses.
33. **Thin frame members are lines, not tubes.** The umbrella's ribs and stretchers as tubes 0.25 cm
    thick drew two outlines that merged into heavy black bars at 240 px; `s.lines(...)` gives one clean
    stroke, still hidden where the canopy covers it.

From the Routine redraw of 13 December 2026:

34. **A heaped filling is built of its pieces, not painted on a dome.** Grain outlines painted on a smooth
    mound read as seeds scattered over another substance (Tom, on the first 茶碗). The redraw builds the
    rice from about 400 small solid grains over an unshaded core set just beneath them, so the heap's
    silhouette is itself lumpy with grains. Give such small parts `style={"contour": "d"}` (new in
    `bl.py`): their outlines are then drawn at the inner weight, not the heavy outline weight, which
    otherwise turns a mass of grains black.

From the Routine cycle of 15 December 2026:

35. **Perspective in a mass of small parts comes from their size.** The renderer is orthographic, so
    grains of one size look equally near. Scale each piece by its distance toward the viewer (about ±20%
    across the 茶碗), and space them closer than their length so they touch (Tom, 2026-12-14).
36. **A dark-hatched gap does not say "opening".** Seen through the gap beside a slid 障子, a hatched
    surface was read as a wall, a shadow or a third panel. An opening needs something recognisable
    beyond it, or a view that shows its depth.

From the Routine cycle of 16 December 2026:

37. **A slit painted black reads as a stroke, not an opening.** Three blind checks of the 鈴 called its
    slit (a black band painted on the ball, with round holes at its ends) a painted band, a seam or a
    mouth, and its raised middle band a lid edge. An opening probably has to be cut into the shell
    (`s.boolean` with a thin slab and two cylinders) so the renderer hatches the inside dark and the cut
    edges draw as outlines; the view also has to show both end holes well inside the outline (about
    az 0, el -32 for a slit in the x-z plane).

From the Routine cycle of 18 December 2026:

38. **A slatted top reads only when the slats' tilted faces show and the gaps stay narrow.** On the
    賽銭箱, flat-lying slats read as a grate, and slats sunk into a funnel showed only their edges and
    read as rails over an open box. Set the boards close (gaps about a third of their width) and choose a
    view high enough to see their sloping faces. Writing that belongs to the object (賽銭) turned "a crate"
    into a correct identification at once.
39. **A support must show how it holds the thing.** The 太鼓's saddle blocks were cut to the barrel's
    curve, but from above the curve was hidden, and every blind check said the drum sat loose on flat
    blocks. Pick a view (lower, or turned toward the end of the stand) that shows the cradle.

From the Routine cycle of 19 December 2026:

40. **A strip of incense is not a round wire.** The 蚊取り線香 built as a round tube with even outlines
    was read as a wire, a spring or a heating element in all three blind checks. A flat strip with a
    visible top face (a squashed or rectangular section, wider than tall) and the real holder (a metal
    stand gripping the centre tab) are probably what the eye needs.

From the Routine cycle of 21 December 2026:

41. **A hoop standing proud of the staves cuts them into tiers.** On the 桶, hoops built as bands 0.3 to
    0.4 cm proud hid the stave lines across their height, and all three blind checks read the tub as
    stacked rings or a moulded rim and foot. Try a hoop that is thin and dark (a narrow band, or two close
    lines painted on the staves) so the stave joints visibly run under it, and a higher view (el 40 or
    more) that shows the floor, which also settles the tub's depth.

From the Routine cycle of 22 December 2026:

42. **A character that belongs to the object settles a plain shape.** The 湯呑み, read twice as a glass,
    was identified at once when given a thick rounded rim and a large 茶 on its side, as on sushi-shop
    cups. Place the character with lesson 31's test render (on this lathe at az -30, u about 230 faces
    the viewer) and convert centimetres to degrees (lesson 14).

From the second Routine cycle of 22 December 2026:

43. **Hanging cloth with slits is one solid with the slits cut out.** Three separate panels read as three
    boards with seams; one cloth with `s.boolean` slits from the hem read as a 暖簾 at once. A face-on
    view (az 0) keeps the pole level.

From the third Routine cycle of 22 December 2026:

44. **A painted emblem competes with the writing beside it.** A torii on the 絵馬 was read as the
    character 开; the plain board with 合格 read at once. On the 座布団, small painted blossoms read as
    paw prints. A cushion also needs its side thickness visible on more than the front edge, which is
    still unsolved.

From the Routine cycle of 23 December 2026:

45. **Give the blind check a file name that says nothing** (`drawing.png` in its own directory). A name
    such as `hishaku240.png` tells the agent the word.

From the second Routine cycle of 23 December 2026:

46. **Folded paper is one mesh, not overlapping solids.** The 折り鶴 built as separate closed solids for
    body, wings, neck and tail showed slivers and doubled edges wherever one passed through another.
    Let flaps share their edges with the body.

From the third Routine cycle of 23 December 2026:

47. **Line weights are `"l"`, `"d"` and `"f"` only.** `s.lines` or `surf_lines` given any other name
    (such as `"c"`) is filled solid black: rings become discs and curves become half-moons.

From the fourth Routine cycle of 23 December 2026:

48. **A solid black pool is read as an object lying on the stone.** The 硯's ink, painted solid, was
    called a pill, pad or button in all three blind checks. Try a water line with a highlight, or a
    view that shows the slope from the grinding floor down into the well.

From the fifth Routine cycle of 23 December 2026:

49. **Strings across a picture read as scratches.** The 凧's bridle, drawn as hairlines over the painted
    character, was noted by all three blind checks. Lead the strings so they miss the painting, or show
    the kite from the side far enough that the bridle stands clear of the face.

From the Routine cycle of 24 December 2026:

50. **A slant cut seen from the front reads as a ring.** On the 門松 the bamboo cut faces, facing the viewer,
    were read as hoops or hand mirrors. Turn the cut so the slant shows in profile, with its pointed upper tip.

From the Routine cycle of 26 December 2026:

51. **Boxes joined face to face lose lines.** Where the 行灯's rails met its posts with faces in the same
    plane, outlines broke into stray strokes. Make the joining member slightly thinner than the one it
    meets (0.8 to 0.85 of its size), so one clearly stands proud of the other. Enlarge to 1200 px to look
    at joints.

From the Routine cycle of 27 December 2026:

53. **A cord drawn well clear of a blade reads as a second arm.** The 竹刀 with its string standing off the
    shaft was read as tweezers or a syringe. Keep the cord close along the back.
54. **Knotted cloth ends made from squashed tubes read as wings or a propeller.** The 風呂敷 was named each
    time, but its ends stayed stiff. Draped, creased cloth probably needs a mesh of its own.

From the Routine cycle of 31 December 2026:

62. **Draw clear glass as lines only.** A goldfish bowl with no solid body (silhouette, rim and water
    rings as `s.lines`) shows its contents and was named at once in every check.

## Technical notes

- Blender is used as a Python module (`pip install bpy`), headless, about five seconds a drawing
  (a fused figurine, about 25).
- Light-hatch areas narrower than about 4 units and ground-shadow strips narrower than about 6 are
  dropped by the renderer, so hatching never appears as ticks.
- Line Art settings that gave clean, unbroken lines are in `Scene._lineart` in `bl.py`: tight
  chaining threshold, no fuzzy intersections, three passes for three line weights. Use fine meshes
  (96 or more segments round a turned shape).
- Stroke points are read directly from the Grease Pencil data and projected with our own
  orthographic camera. Blender's SVG exporter is not used.
- Hatching and shadows come from a small z-buffer renderer in `bl.py`, not from Blender.
- Painted details sit a hair above the surface (`Scene.eps`); raise it for a detail painted on top
  of another.
- Surfaces seen from behind (the inside of an open tube or cup) are hatched dark automatically.
- `import bpy` must come before `mathutils` or `bmesh`; scene scripts import `Vector` and `Matrix`
  from `bl`.

## Putting a drawing on entry pages

A drawing reaches the site through `illustrations/catalog.json`, never through the entry files.

```bash
python3 build/illustrations.py add furin --kind object --word 風鈴 \
    --alt "A glass wind chime shaped like a small bowl upside down, with a strip of paper hanging from its clapper." \
    --entries 09929_fuurin                               # recorded as drafted: not on the site yet
python3 build/illustrations.py status furin revise --note "Tom: paper strip too short"   # he asked for changes
python3 build/illustrations.py status furin published --note "blind check: identified as a wind chime; no faults"   # the Routine
python3 build/illustrations.py status furin approved     # only after Tom has said so
python3 build/illustrations.py list --status drafted     # what is waiting for him
python3 build/illustrations.py validate                  # the CI gate
```

- **Statuses.** `drafted`: not on the site. `published`: on the site after a blind check
  (`prompts/illustrations.md`, step 5), waiting for Tom's review; the note must begin
  `blind check:`. `approved`: Tom has said so, and **only his word sets it**. `revise`: he asked
  for changes; it stays on the site and is redrawn first. `withdrawn`: he took it off.
- **In a session with Tom**, show him the drawing and record his verdict; a drawing he has seen
  and accepted goes straight from `drafted` to `approved`.
- **`--alt`** is one English sentence that says what the picture shows, for readers who cannot
  see it. **`--caption`** is optional and is for a drawing that shows more than the page's own
  word (臼 and 杵 together; the parts of a kimono); write kanji as `{漢字|かな}`.
- **Several entries** may share a drawing: list them all after `--entries`.
- **Size and place** follow from the kind and the canvas (object: 240 px square or 160 × 320,
  beside the headword; diagram: 360 px square or 480 px wide, under the header). `--width` and
  `--placement side|block` override them when a drawing needs it.
- **To see the page:** `python3 build/build_flat.py` builds the site into `docs/` (untracked; it
  also rewrites `kanji/`, so run `git checkout -- kanji` afterwards), then open
  `docs/entries/<range>/<id>.html` with Playwright and take a screenshot at 1100 px and at 390 px.

From the second Routine cycle of 26 December 2026:

52. **Draped cloth needs no hatching, but it needs an edge and creases.** The 炬燵's quilt read well with
    `style={"shade": False}`, a few crease lines and a tube round the hem for padded thickness; the
    renderer's shading lay on the folds as an odd grey patch.

From the second Routine cycle of 27 December 2026:

55. **Fine tines drawn as tubes end in little caps and read as wire.** On the 茶筅, taper each tine to a
    point, and draw an inner cluster as single strokes (tubes there merge into a black mass). Small solids
    (a few units across) lost their side outlines; `s.lines` down each side restores them.

From the Routine cycle of 28 December 2026:

56. **A symmetrical object with flared sides reads best face-on.** At az -24 the 兜's neck guard looked
    lopsided, one side a fan and the other a strap; at az 0, el 24 both sides and every tier showed.
    Small needle strokes standing out past a foliage pad's outline turn a cloud shape into pine (盆栽).

From the second Routine cycle of 28 December 2026:

57. **Painted writing on a curved body needs more lift than lines do.** 酒 on the 樽 showed white slits
    at `lift_by=0.08`; 0.3 with `step=0.25` gave solid strokes.
58. **Crossing cords seen from above read as a tangle.** The 草鞋 was named every time, but its straps
    could not be followed. A knot made of a ball read as a face or button. Try a view from the side,
    or one sandal lacing only, with fewer crossings.


From the Routine cycle of 29 December 2026:

59. **Very small repeated parts read as pegs.** The 琴 was named in all three checks, but its thirteen
    inverted-Y bridges, about 10 px tall at 240 px, were read as pegs, pins or teeth, and the strings as
    too faint. Try bridges about half as large again, or a closer view of one end that runs off the canvas.
    A ground shadow under a long thin object read as a stray second outline; it is off.
60. **A soft bag needs its cloth, not only its shape.** Smooth pieced お手玉 with hatched panels and small
    flowers were taken for buns or sweets. Try creases at the seams, a print that covers each piece, and
    two or three bags of the same kind rather than two different kinds side by side.

From the Routine cycle of 30 December 2026:

61. **A plain dish needs a neighbour that says what it is for.** A 盃 alone was taken for a footed bowl;
    with a 徳利 behind it, it was named at once. Where the edge finder leaves part of a lathed outline
    broken, draw that arc with `s.lines`.

From the Routine cycle of 1 January 2027:

63. **A hoop can be a narrow solid-dark band barely proud of the staves** (`fill: "k"`, 0.14 proud); the stave
    joints then run visibly up to it and the tub no longer reads as stacked tiers (桶, answers lesson 41).
64. **A light hatch fill (`fill: "hl"`) makes a strip of material stand out from what lies under it.** The
    蚊取り線香 as a flat hatched strip was never again taken for a wire (answers lesson 40).

From the Routine cycle of 2 January 2027:

65. **A full shogi set is too fine for 240 px.** Forty pieces about 18 px tall read as dark blobs. Draw part of
    the board with a few large pieces, so the pointed shape and the writing show.
