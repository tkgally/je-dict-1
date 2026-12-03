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

- **Current stage: 1, first set revised once, waiting for Tom's second look.** On 3 December 2026
  Fable drew 15 objects and 2 diagrams from scratch (list in `README.md`; scripts in `blender/`
  and `src/`, drawings in `svg/`). Tom reviewed them the same day and asked for six changes, all
  made (lessons 22 to 28 in `WORKFLOW.md`): a separate pattern for ground shadows, on every
  drawing; 招き猫's raised arm longer, its patch removed, the body rebalanced; one eye of the
  だるま painted; a thicker, longer cord for the 独楽; the 杵 propped with its handle on the floor.
  **He approved the two diagrams.** A revised contact sheet was sent to him.
- **Next action:** take Tom's verdict on the revised objects. Fix what he names and write each
  general point into `WORKFLOW.md`. Do not start stage 2 until he says the first set is approved.
- **Points Fable still thinks weak, which Tom did not raise:** けん玉 (the string on the ground),
  三味線 (strings barely visible at 260 px; plectrum stubbier than the photograph), 風鈴 (glass
  drawn opaque), 独楽 (the cord lies flat and is seen edge-on).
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
