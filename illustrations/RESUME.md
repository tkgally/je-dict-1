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
- **Stage 2 is done.** The same day Fable built the catalog (`illustrations/catalog.json`), its
  tool and checks (`build/illustrations.py`), the figure on entry pages and the list of illustrated
  entries (`lists/illustrated.html`). Tom approved the layout and ruled that a diagram appears on
  the page of every word it labels. "What stage 2 settled" in `ROADMAP.md` describes the design;
  "Putting a drawing on entry pages" in `WORKFLOW.md` gives the commands.
- **Current stage: 3, built and switched on.** Tom asked for it on 3 December 2026. The
  Routine's `illustrations` mode (`prompts/illustrations.md`) makes about two drawings a cycle
  from `illustrations/queue.json`; a drawing that passes a blind check goes on the site as
  `published`, and Tom reviews it afterwards on his iPhone 15. "How stage 3 works" in
  `ROADMAP.md` has the design. No Routine cycle had made a drawing yet when this was written.
- **Next action in an interactive session:** ask Tom for his verdicts on the drawings listed by
  `python3 build/illustrations.py list --status published`, and record each with
  `python3 build/illustrations.py status <slug> approved|revise|withdrawn --note "<his words>"`.
  Redraw the `revise` ones (or leave them to the Routine). If the Routine's first drawings are
  poor, tighten `prompts/illustrations.md` and the lessons in `WORKFLOW.md`, or lower the mode's
  weight in `pipeline/routine-config.json`. Do not start stage 4 (the review interface) until
  Tom says so.
- **2026-12-13:** the Routine redrew 茶碗 (`chawan`) after Tom's `revise` (rice now built of grains) and published it again; it waits for his verdict.
- **2026-12-15:** the Routine redrew 茶碗 a second time after Tom's 14 December note (packed, touching grains, larger in front, new angle) and published it; blind checks found the rice a dense texture at 240 px. 障子 (`shoji`) was drawn and left `drafted`: the gap beside the slid panel did not read as an opening.
- **2026-12-18:** the Routine drew 太鼓 (`taiko`) and 賽銭箱 (`saisenbako`); both were identified by blind checks but left `drafted` after three rounds (the drum's stand did not show how it holds the drum; the box's slatted top read as a grate or rails). Lessons 38 and 39.
- **2026-12-19:** the Routine drew やかん (`yakan`) and 蚊取り線香 (`katorisenkou`); both were identified by every blind check but left `drafted` after three rounds (the kettle's spout join and far handle mount; the coil read as wire and its centre support was unclear). Lesson 40.
- **2026-12-21:** the Routine drew 瓢箪 (`hyoutan`, published; identified in all three blind checks) and 桶 (`oke`), which was identified each time but left `drafted` after three rounds: its hoops read as stacked tiers (lesson 41).
- **2026-12-22:** the Routine redrew 湯呑み (`yunomi`, drafted since 2026-12-04) with a thick rim and 茶 on its side, and published it after the blind check named it a 湯呑み (lesson 42).
- **2026-12-22 (second cycle):** the Routine drew and published 暖簾 (`noren`) and 重箱 (`juubako`); both wait for Tom's review.
- **2026-12-22 (third cycle):** the Routine drew and published 絵馬 (`ema`, waits for Tom's review) and redrew 座布団 (`zabuton`), left `drafted`.
- **2026-12-23:** the Routine drew and published 柄杓 (`hishaku`) and 櫛 (`kushi`); both wait for Tom's review.
- **2026-12-23 (later cycle):** the Routine drew 算盤 (`soroban`) and 折り鶴 (`orizuru`); both were named by every blind check but left `drafted` for small visible faults (LOG.md).
- **2026-12-23:** Tom checked the eight published drawings (湯呑み, 土鍋, 瓢箪, 暖簾, 重箱, 絵馬, 柄杓, 櫛) and said they are good enough for now; all are `approved`. Do not raise them with him again. Earlier lines above saying one of them waits for review are history.
- **2026-12-23 (third cycle):** the Routine drew and published お守り (`omamori`) and 鯉のぼり (`koinobori`); both wait for Tom's review.
- **2026-12-23 (fourth cycle):** the Routine drew and published 羽子板 (`hagoita`, waits for Tom's review) and drew 硯 (`suzuri`), left `drafted`.
- **2026-12-23 (fifth cycle):** the Routine drew 凧 (`tako`) and 鼓 (`tsuzumi`); both were named by every blind check but left `drafted` for confirmable faults (LOG.md).
- **2026-12-24:** the Routine drew and published 竹箒 (`takeboki`, waits for Tom's review) and drew 門松 (`kadomatsu`), left `drafted`.
- **2026-12-24 (later cycle):** the Routine reworked 鈴 (slit cut through the shell) and drew 筆; both were named by the blind check but left `drafted` (LOG.md).
- **2026-12-25:** the Routine drew and published 刀 (`katana`, waits for Tom's review) and drew 足袋 (`tabi`), left `drafted`.
- **2026-12-25 (later cycle):** the Routine drew and published 簾 (`sudare`, waits for Tom's review) and drew 尺八 (`shakuhachi`), left `drafted`; お猪口 skipped (already on the 徳利 drawing).
- **2026-12-26:** the Routine drew and published 七輪 (`shichirin`, waits for Tom's review) and drew 行灯 (`andon`), left `drafted`.
- **2026-12-26 (later cycle):** the Routine drew and published 炬燵 (`kotatsu`) and 熊手 (`kumade`); both wait for Tom's review.
- **2026-12-27:** the Routine drew 竹刀 (`shinai`) and 風呂敷 (`furoshiki`); both left `drafted` (LOG.md).
- **2026-12-27 (later cycle):** the Routine drew 注連縄 (`shimenawa`) and 茶筅 (`chasen`); both left `drafted` (LOG.md).
- **2026-12-28:** the Routine drew and published 兜 (`kabuto`) and 盆栽 (`bonsai`); both wait for Tom's review.
- **2026-12-28 (second cycle):** the Routine drew and published 樽 (`taru`, waits for Tom's review) and drew 草鞋 (`waraji`), left `drafted`.
- **2026-12-29:** the Routine drew 琴 (`koto`) and お手玉 (`otedama`); both left `drafted` (LOG.md).
- **2026-12-31:** the Routine drew and published 巾着 (`kinchaku`) and 金魚鉢 (`kingyobachi`); both wait for Tom's review.
- **Points Fable still thinks weak in the drawings, which Tom did not raise:** けん玉 (the string
  on the ground), 三味線 (strings barely visible at 240 px), 風鈴 (glass drawn opaque), 独楽 (the
  cord lies flat and is seen edge-on).
- **Model:** stages 1 to 3 were built by Fable. The Routine's drawings are made by whichever model
  runs the Routine (Opus, by Tom's plan), so write everything down plainly enough for a different
  model to follow.
- **Open points:** none blocking. The reading sizes used in the two diagrams are approved for
  those diagrams (`label-decisions.md`); principles for all diagrams are still to be drawn out.
- **2026-12-30:** the Routine drew and published 盃 (`sakazuki`, waits for Tom's review) and drew 杓文字 (`shamoji`), left `drafted`.

- **2026-12-31 (later cycle):** the Routine drew and published 手裏剣 (`shuriken`, waits for Tom's review) and drew 釜 (`kama`), left `drafted`.

- **2027-01-01:** the Routine drew and published 鎌 (`kusakarigama`), which waits for Tom's review.
- **2027-01-02:** the Routine drew and published こけし (`kokeshi`) and 鋸 (`nokogiri`); both wait for Tom's review.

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
- **2026-12-14:** Tom sent the 13 December 茶碗 redraw back (`revise` again): the grains must be packed and touching across the whole surface, front included, slightly larger at the front and smaller at the back, with a slightly different viewing angle. Left to the Routine's next illustrations cycle. He also ruled that tall drawings keep enlarging only as far as fits the window (the 5 December behaviour stays).
- **2027-01-01 (second cycle):** the Routine redrew and published 桶 (`oke`, waits for Tom's review) and redrew 蚊取り線香, left `drafted`.

- **2027-01-02:** the Routine drew 将棋盤 (`shogiban`), left `drafted` (pieces too small to read at page size).
