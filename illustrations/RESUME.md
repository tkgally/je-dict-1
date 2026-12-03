# Resume prompt: illustrations for je-dict-1

Tom points a new session at this file. Read it, then the files it names, before doing anything.

## What this is

Tom is adding illustrations to the dictionary: black-and-white line drawings in the manner of a
paper dictionary, drawn entirely by code. A first trial on 2 December 2026 settled the method.
The work now proceeds in stages, and Tom reviews and approves illustrations personally at every
stage (unlike entry text, which is produced without his detailed input), because his eye is needed
to make the drawings look natural.

## Read these, in this order

1. `illustrations/ROADMAP.md`: the stages Tom has laid out, and which stage is current.
2. `illustrations/WORKFLOW.md`: how a drawing is made, the rules, and every lesson learned so far.
3. `illustrations/LOG.md`: what happened in each session, newest last.
4. `illustrations/label-decisions.md`: Tom's rulings on how readings are shown in diagrams.
5. `illustrations/README.md`: the layout of the directory and how to run the tools.
6. Skim one scene script in `illustrations/trial-2026-12-02/blender/` (for example `kyusu.py`) and
   one diagram in `illustrations/trial-2026-12-02/src/` (`ojioba.py`) to see what the code looks like.

## Where things stand (update this section at the end of every session)

- **Stage 1 is done.** On 3 December 2026 Tom approved the first set: 15 objects and 2 diagrams
  (list in `README.md`; all 17 are `approved` in `catalog.json`).
- **Current stage: 2, built, waiting for Tom's approval of the page layout.** The same day Fable
  added the catalog (`illustrations/catalog.json`), its tool and checks (`build/illustrations.py`),
  the figure on entry pages (`build/entry_renderer.py`, `build/templates/styles.css`) and the copy
  step in the site build. "What stage 2 settled" in `ROADMAP.md` describes the design;
  "Putting a drawing on entry pages" in `WORKFLOW.md` gives the commands. Screenshots of seven
  illustrated pages at desktop and phone width were sent to Tom. **The pull request for this work
  is left open on purpose: merging it puts the 17 drawings on the live site, and that waits for
  Tom's approval of the layout.**
- **Next action:** take Tom's verdict on the layout and on the two questions put to him: whether
  the kimono diagram should appear on the six parts' pages (襟, 袖, 袖口, 袂, 帯, 裾) as well as on
  着物 (the catalog lists all seven now), and whether the おじ・おば diagram is readable enough on a
  phone (its labels are small at 345 px; a tap opens it full size). Change what he names, show him
  again, and merge when he approves. Do not start stage 3 until he says so.
- **Points Fable still thinks weak in the drawings, which Tom did not raise:** けん玉 (the string
  on the ground), 三味線 (strings barely visible at 240 px), 風鈴 (glass drawn opaque), 独楽 (the
  cord lies flat and is seen edge-on).
- **Model:** this session was Fable's. Regular creation and revision later will be done by Opus,
  so write everything down plainly enough for a different model to follow.
- **Open points:** none blocking. The reading sizes used in the two diagrams are approved for
  those diagrams (`label-decisions.md`); principles for all diagrams are still to be drawn out.

## Before working

- Check the tools: `rsvg-convert --version`; `python3 -c "import bpy, skimage, fontTools"`;
  `fc-list | grep -i "Noto Sans CJK JP"`. If any is missing, install it as `README.md` says and
  tell Tom the environment's setup script did not provide it.
- Wikimedia's API refuses this cloud environment (HTTP 429). Ordinary Commons pages and image
  downloads work but are rate-limited in bursts. Use `python3 illustrations/ref.py` (it waits and
  retries); allow several minutes for a dozen photographs and run it in the background.
- You can open PNG files and see them. Render every drawing and look at it before showing Tom.

## How to work with Tom on this

- Show drawings as a contact sheet (PNG sent to him) and say plainly which you think are weak.
- Pause for his judgement after each batch. Do not move to the next stage until he says so.
- When he corrects a drawing, fix it, and ask yourself whether the correction is general. If it
  is, add it to the lessons in `WORKFLOW.md` and, where possible, build it into the tools so the
  mistake cannot recur.
- At the end of the session, update "Where things stand" above, add an entry to `LOG.md`, and
  open or update the pull request.
