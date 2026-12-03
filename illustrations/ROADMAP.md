# Roadmap

Laid out by Tom on 2 December 2026. Each stage ends when Tom says it has.

| Stage | What happens | Status |
|---|---|---|
| 0 | Trial: test whether code-drawn illustrations can work, and by which route. | Done 2026-12-02 (`trial-2026-12-02/`) |
| 1 | A new first set of illustrations, made from scratch with the settled workflow. Tom suggests changes; Claude makes them and writes the general ones into the workflow. | Done 2026-12-03 (17 illustrations, approved by Tom) |
| 2 | After Tom approves the first set: prepare what is needed to put illustrations into real entries (schema, build, page layout, scripts). Tom and Claude check and approve the layout of entries that carry illustrations. | Done 2026-12-03 (layout approved by Tom) |
| 3 | When that runs smoothly: add the creation and incorporation of illustrations to the project's regular workflow, so the scheduled Routine adds illustrations from time to time alongside polishing. | Not started |
| 4 | Once illustrations are being added automatically: build Tom an interface for reviewing and commenting on illustrations added in recent days or weeks. Claude revises as he directs. These review sessions are Tom's, held when he chooses, separate from the scheduled runs. | Not started |

## Standing arrangements

- **Tom keeps approving illustrations**, including ones already added to the dictionary once the
  workflow is mature. This differs from entry text on purpose.
- **Routes** (decided 2026-12-02): Blender for objects and figurines; the kit for diagrams.
- **What gets a drawing:** objects that exist in many variations, where a typical example is a
  fair picture. Not one particular thing readers can check against the original.
- **Text in diagrams** is burned into the image as outlines, so it does not depend on the
  reader's fonts. Readings sit beside or under the word; exact placement and size are Tom's call,
  case by case for now, to become principles later (`label-decisions.md`).
- **Models:** the next illustration session is Fable's. Regular creation and revision afterwards
  is Opus's.
- **Trial drawings are not reused.** Everything in stage 1 is drawn anew.

## What stage 2 settled (2026-12-03; layout approved by Tom the same day)

- **How an entry gets its illustration.** Entries carry no illustration field. One record,
  `illustrations/catalog.json`, lists each drawing with the entries whose pages show it, so one
  drawing can serve several entries and the closed basic and core tiers are not edited.
- **Where finished SVGs live.** `illustrations/svg/<slug>.svg`, tracked. The site build copies the
  approved ones to `docs/illustrations/`.
- **Status.** Each catalog record has a status (`drafted`, `approved`, `revise`) and a dated
  history. Only `approved` drawings appear on the site. Stage 4's review interface will read this.
- **Place and size on the page.** An object sits to the right of the headword on a wide screen
  (240 px square, 160 × 320 tall) and under the headword block on a phone. A diagram is a centred
  block between the header and the definitions (360 px square, 480 px wide). A click opens the
  drawing alone at full size.
- **Ground.** The site has no dark mode today. The figure sets a white ground behind the drawing
  all the same, so a dark theme added later cannot make the lines vanish.
- **Checks.** `python3 build/illustrations.py validate` is a CI gate. `retire_entry.py` keeps the
  catalog pointing at live entries.
- **A diagram goes on the page of every word it labels** (Tom, 2026-12-03): the kimono diagram on
  着物 and its six parts; the family tree on おじ, おば, 祖父, 祖母, 父, 母 and 私.
- **A list of illustrated entries.** `lists/illustrated.html`, linked prominently from the Lists
  page, shows every illustrated entry with a thumbnail. It is built from the catalog, and groups
  the entries by topic once there are more than 60.
- **Tom checks on his phone.** Once drawings are being added he looks at them on an iPhone 15 and
  asks for changes where needed. He found the family tree readable enough there.
