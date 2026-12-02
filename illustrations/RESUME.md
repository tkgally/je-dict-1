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

- **Current stage: 1, not yet started.** The trial is finished and frozen in
  `illustrations/trial-2026-12-02/`. Its drawings will not be reused.
- **Next action:** when Tom asks, make a new first set of illustrations from scratch with the
  settled workflow, including 火鉢 and the other trial objects drawn anew. Show them to Tom. Apply
  his corrections, and write each correction into `WORKFLOW.md` as a general lesson where it is one.
- **Model:** the next illustration session is run by Fable. Later, regular creation and revision
  will be done by Opus, so write everything down plainly enough for a different model to follow.
- **Open points:** none blocking. Where and how large readings sit in diagrams is decided case by
  case with Tom for now (`label-decisions.md`).

## Before working

- Check the tools: `rsvg-convert --version`; `python3 -c "import bpy, skimage, fontTools"`;
  `fc-list | grep -i "Noto Sans CJK JP"`. If any is missing, install it as `README.md` says and
  tell Tom the environment's setup script did not provide it.
- Wikimedia's API refuses this cloud environment (HTTP 429). Ordinary Commons pages and image
  downloads work. Find photographs through category and search pages, and read each license from
  the file's own page.
- You can open PNG files and see them. Render every drawing and look at it before showing Tom.

## How to work with Tom on this

- Show drawings as a contact sheet (PNG sent to him) and say plainly which you think are weak.
- Pause for his judgement after each batch. Do not move to the next stage until he says so.
- When he corrects a drawing, fix it, and ask yourself whether the correction is general. If it
  is, add it to the lessons in `WORKFLOW.md` and, where possible, build it into the tools so the
  mistake cannot recur.
- At the end of the session, update "Where things stand" above, add an entry to `LOG.md`, and
  open or update the pull request.
