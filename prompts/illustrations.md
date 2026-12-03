# Illustrations (Routine mode `illustrations`)

Some entries carry a line drawing or a labelled diagram, drawn entirely by code
(`illustrations/`). This mode adds a few more each time it runs: about
`params.drawings` (2) per cycle. It is stage 3 of `illustrations/ROADMAP.md`.

Nothing in this mode changes an entry, so §3 (mechanical pass) and §4
(self-check of entries) of `prompts/routine2.md` do not apply, and it spends
nothing on OpenRouter. Its own check is the blind check in step 5.

**Tom reviews every drawing, but afterwards.** A drawing you make goes on the
site as `published` once it passes the blind check. Tom looks at published
drawings on his phone when he chooses and marks each `approved`, `revise` (with
what to change) or `withdrawn`. So a weak drawing is seen by readers before he
sees it: when in doubt, do not publish. Leave it `drafted` and say why.

## Before the first drawing

1. Load the `illustrations` skill. Read `illustrations/RESUME.md`, then
   `illustrations/WORKFLOW.md` in full: the rules, the method for each route,
   and the numbered lessons. Do not work from memory of them. Read
   `illustrations/label-decisions.md` if you will draw a diagram.
2. Check the tools as `RESUME.md` says ("Before working"). If one is missing,
   stop the mode: write one line to `reviews/needs_curator.txt`, log it, and
   end the cycle without a drawing. (The selector normally keeps this mode
   asleep when the tools are missing.)
3. Look at two or three finished drawings so you know the standard: render
   `illustrations/svg/kyusu.svg`, `daruma.svg` and `usukine.svg` to PNG with
   `rsvg-convert -w 480` into a scratch directory outside the repository and
   open them. Read one scene script (`illustrations/blender/kyusu.py`).

## One cycle

### 1. Choose what to draw

```bash
python3 build/illustrations.py queue
```

- **`REDRAW` lines come first.** Tom marked these `revise`; the note says what
  he wants. Redraw each before anything new (step 6 says how to record it).
- Then take `QUEUED` words from the top. Before drawing one, read its entry:
  the drawing must show the sense the entry defines (鈴 the bell, not a
  doorbell; 釜 the pot). Apply the rule in `WORKFLOW.md`: **only objects that
  exist in many variations, where a typical example is a fair picture.** If the
  word fails that rule, or you cannot find a freely licensed reference
  photograph, or the object is too intricate to draw honestly in the time,
  skip it with a reason and take the next:
  `python3 build/illustrations.py queue skip 神輿 --reason "…"`
- **If fewer than 10 words are queued, restock first** (about 20 words):
  `python3 build/illustrations.py suggest --n 120` prints noun entries from
  concrete semantic fields that have no drawing. It is raw material, not a
  recommendation: most lines are unsuitable. Choose those a learner would
  understand better from a picture than from the gloss, with a typical form.
  Japanese things without an English equivalent are the best subjects. Add
  each with
  `python3 build/illustrations.py queue add 扇子 --entries 04039_sensu --kind object --note "…"`.
  A diagram is worth queuing when several entries are parts of one thing or
  one system (the parts of a 着物; which kanji for which おじ): list every
  labelled word's entry under `--entries`, and say in `--note` what the
  diagram shows.

### 2. Reference photographs

`python3 illustrations/ref.py <dir outside the repository> --search "<word>"`,
run in the background (Commons is rate-limited). Use only photographs that are
public domain or freely licensed; add each one you consult to
`illustrations/SOURCES.md` with its license, read from the file's own page.
Look at several: you are drawing the typical object, not copying one photograph.
**Never trace or copy an image.**

### 3. Draw

- An object or figurine: a new scene script `illustrations/blender/<slug>.py`,
  built with `blender/bl.py` (the method and lessons are in `WORKFLOW.md`).
- A diagram: `illustrations/src/<slug>.py`, built with `kit/kit.py`; label
  sizes and placement as `label-decisions.md` records.
- The slug is the word's romaji in lower case, letters and digits only
  (`sensu`, `koinobori`).

### 4. Look at it, and fix it

Render to PNG and open it at 480 px and at 240 px (the size on a page; a
diagram at 360 px, and at 345 px, its width on a phone). Compare it with the
photographs. Go through "Checks before showing Tom" in `WORKFLOW.md`. Expect several rounds:
the stage 1 drawings each took three or more. The commonest faults are a part
drawn in front of something that should hide it, a joint that meets at the
wrong angle, hatching that runs into the ground shadow, and a thin part that
vanishes at 240 px.

### 5. Blind check

Start a fresh agent that knows nothing about the task (the Agent tool, a
general-purpose agent). Give it only the PNG at 240 px wide and this question:
"This is a line drawing from a dictionary. What object does it show? Name it
in English, and in Japanese if you can. Then list anything that looks wrong,
odd or unclear in the drawing." Do not tell it the word.

- **Pass:** it names the object (or, for something obscure, describes it so
  that the right word is plain) and reports no fault that you can confirm in
  the picture.
- **A fault you can confirm:** fix it and run the check again with a new
  agent. At most three rounds.
- **Not identified, or still faulty after three rounds:** do not publish. Add
  it to the catalog and leave it `drafted`.
- For a diagram, ask instead: "What does this diagram explain? Is any label
  hard to read, misplaced or ambiguous?"
- If you have no way to start a fresh agent, no drawing can be published this
  cycle: leave each `drafted` and say so in the session log and the PR.

### 6. Record it

```bash
python3 build/illustrations.py add sensu --kind object --word 扇子 \
    --alt "A sensu: a folding fan of paper on thin bamboo ribs, opened to a half circle." \
    --entries 04039_sensu
python3 build/illustrations.py status sensu published \
    --note "blind check: identified as a folding fan (sensu); no faults reported"
python3 build/illustrations.py queue done 扇子 --slug sensu
```

- `--alt`: one English sentence that says what the picture shows, for readers
  who cannot see it.
- `--entries`: every entry whose page should show it. **A diagram goes on the
  page of every word it labels** (Tom, 2026-12-03). An object that shows two
  headwords (臼 and 杵) goes on both, with a `--caption`.
- `--caption` only when the picture shows more than the page's own word; kanji
  as `{漢字|かな}`.
- The `published` note must begin `blind check:` and say what the agent
  answered; the validator refuses a `published` drawing without one.
- **A redraw of a `revise` drawing:** rebuild the SVG under the same slug, run
  the blind check, then
  `python3 build/illustrations.py status <slug> published --note "blind check: …; redrawn: <what changed, in answer to Tom's note>"`.
- **Never set `approved`.** Only Tom's word does that, and only an interactive
  session with him records it.
- Add the drawing to the table in `illustrations/README.md`, and if you learned
  something general, add a numbered lesson to `illustrations/WORKFLOW.md`.

### 7. See it on the page

Build the site locally and look at each new drawing's entry page at 1100 px
and 390 px wide (`WORKFLOW.md`, "Putting a drawing on entry pages"), and at
`docs/lists/illustrated.html`. `docs/` is not tracked: run
`git checkout -- kanji` after the build and commit nothing from `docs/`. Never
commit a PNG.

## Wrap-up (routine2.md §7 applies; mode-specific points)

- `python3 build/illustrations.py validate` must pass (it is part of `make gate`).
- Add a short entry to `illustrations/LOG.md`: the date, what was drawn, what
  was skipped and why, what the blind checks said.
- Session log and PR body: list each drawing with its word, entry id and
  status (published, or drafted with the reason), each word skipped with the
  reason, and anything you think is still weak in a published drawing. Tom
  reads this list to know what to look at on his phone. Title:
  `routine(illustrations): N drawings (word, word)`.
- Cursor: none (`illustrations/queue.json` and the catalog are the cursor).
