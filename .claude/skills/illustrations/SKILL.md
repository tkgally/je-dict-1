---
name: illustrations
description: Making or revising code-drawn illustrations and labelled diagrams for dictionary entries (illustrations/ directory). Use whenever a session creates, revises, reviews or incorporates an illustration.
---

# Illustrations

Line drawings and diagrams for entries, drawn entirely by code, in `illustrations/`.

**Read `illustrations/RESUME.md` first.** It names the files to read and says which stage of
`illustrations/ROADMAP.md` is current. The method, rules and lessons are in
`illustrations/WORKFLOW.md`; do not work from memory of them.

The points most easily got wrong:

- **Never trace or copy an image.** Reference photographs must be public domain or freely
  licensed, with the license read from the file's own page and recorded in
  `illustrations/SOURCES.md`.
- **Only typical objects.** Nothing with one specific real shape (a landmark, a named vehicle).
- **Objects and figurines go by the Blender route; diagrams by the kit.**
- **Render every drawing to PNG and look at it** before showing it.
- **Tom reviews every illustration.** In a session with him: show a contact sheet, say which are weak,
  and wait. In the Routine (`prompts/illustrations.md`): a drawing goes on the site as `published` only
  after a blind check by a fresh agent, and Tom reviews it afterwards. Never set `approved` yourself.
  When he corrects something general, add it to the lessons in `WORKFLOW.md`.
- **Record his rulings on diagram readings** in `illustrations/label-decisions.md`.
- **A drawing reaches the site through `illustrations/catalog.json`** (`python3 build/illustrations.py`),
  not through entry files, and only when its status is `published`, `approved` or `revise`.
- At the end of a session, update "Where things stand" in `RESUME.md` and add to `LOG.md`.
