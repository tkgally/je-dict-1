# Roadmap

Laid out by Tom on 2 December 2026. Each stage ends when Tom says it has.

| Stage | What happens | Status |
|---|---|---|
| 0 | Trial: test whether code-drawn illustrations can work, and by which route. | Done 2026-12-02 (`trial-2026-12-02/`) |
| 1 | A new first set of illustrations, made from scratch with the settled workflow. Tom suggests changes; Claude makes them and writes the general ones into the workflow. | Next |
| 2 | After Tom approves the first set: prepare what is needed to put illustrations into real entries (schema, build, page layout, scripts). Tom and Claude check and approve the layout of entries that carry illustrations. | Not started |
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

## Things stage 2 will have to settle (notes, not decisions)

- Where an illustration appears on an entry page and at what size (drawings were judged at 200 to
  300 px; diagrams read better nearer 480 px).
- How an entry refers to its illustration (a schema field; the file's location and name).
- Where finished SVGs live. `docs/` is generated and untracked, so they must be tracked sources
  that the site build copies. SVG is text, so the no-binaries gate allows it.
- Dark mode: the drawings are black on transparent and need a paper-coloured ground.
- A record per illustration of its status (drafted, approved by Tom, revised), which stage 4's
  review interface will read.
