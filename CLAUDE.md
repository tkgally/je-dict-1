# je-dict-1 — Japanese-English Learner's Dictionary

A dictionary for intermediate learners of Japanese who can read kana and are building
vocabulary. Live site: https://www.tkgje.jp/, a static site built by GitHub Actions from the
entry JSON and served by Cloudflare Workers (`wrangler.jsonc`; since 2026-12-12; the GitHub Pages
copy is still deployed alongside it). About 32,000 entries as of October 2026. Entries are
polished, verified, and connected to each other, and the dictionary keeps growing: new entries
define words it already uses (internal closure), words found by brainstorming outward from
its headwords and semantic fields (since 2026-10-23), and words that users of
[ezFurigana](https://www.ezfurigana.com/) looked up and did not find (since 2026-10-26; that
site links the words of its users' texts to this dictionary's entries, with Tom's permission,
and its owner sends lookup reports, `external/ezfurigana/`). Every word is vetted; none is
taken from another dictionary or word list.

Full command catalog: `build/COMMANDS.md`. Current numbers: `PROJECT_CONTEXT_BRIEF.md`
(run `python3 pipeline/update-brief.py` at session start). Recent history:
`PROJECT_STATUS.md`. Design of the current process:
`enhancement/assessment-2026-09-02.md`.

## Project structure

```
entries/            Source entries, JSON, 500 per directory by ID (entries/07000/07061_toraburu.json)
build/              Python build, validation, detectors, mechanical passes, review tooling
  build/schema.json           Entry schema
  build/data/                 Closed vocabularies and baselines (note_headers.json, semantic_fields.json, …)
  build/templates/            Site CSS and JS
  build/tests/                Unit tests (unittest)
  build/archive/              Retired scripts
  build/COMMANDS.md           Every command, grouped by job
kanji/              Kanji index JSON (tracked; rebuilt by update_kanji_index.py)
entries_index.json  Master index (rebuilt by update_indexes.py)
build/word_id_lookup.json   Word → entry ID lookup (rebuilt by update_indexes.py)
docs/               Generated site. NOT tracked since 2026-09-02; built by .github/workflows/pages.yml
articles/           Expository articles (JSON; ten as of 2026-09-09). See "Articles" below
explore/            Explore page sources: tags.json (names of the tag-level places), groups/<tag>.json (curated
                    groups). See "Explore page" below
audio/              Example audio, text only: config.json, manifest/ (recorded examples), needs_human.jsonl,
                    runs.jsonl, regression/ (163 known-answer clips), testset/. MP3s live in the audio repositories
                    (tkgally/je-dict-audio-1..4; served from Cloudflare R2 at audio.tkgje.jp), never here. See AUDIO_WORKFLOW.md
pipeline/           Routine selector (routine_next.py), config, metrics, ledgers
prompts/            Task prompts; prompts/routine2.md is the scheduled Routine
planning/wiki/      Knowledge base (research library + backlog); planning/maintain-knowledge-base.md
polishing/          Cursors (tasks/), priority lists (priority/), session logs (sessions/), observations.md
reviews/            decisions.jsonl (adjudications), accuracy_flags.jsonl, screening/screening_status.json,
                    queue.txt (appended by `make index`), needs_curator.txt. Per-entry review files are local
                    artifacts (gitignored).
candidate_words.json  Words queued for entry creation (closure, brainstorming, ezFurigana lookups; prompts/newcandidates.md)
external/ezfurigana/  Reports from ezFurigana (received/*.tsv: words not found, and spellings that did not
                    reach their entry) and the verdict ledger; build/ezfurigana_lookups.py
illustrations/      Code-drawn illustrations and diagrams: svg/ (drawings), catalog.json (which entries show which
                    drawing, and its status), queue.json (words waiting to be drawn). Start at illustrations/RESUME.md
.claude/skills/     Detailed guidelines (entry-guidelines, verb-entry, vocabulary-notes, inline-word-links, …)
.github/workflows/  validate.yml (PR gates + tests), pages.yml (site build + deploy to GitHub Pages, and to Cloudflare via wrangler.jsonc when the CLOUDFLARE_API_TOKEN secret is set)
archive/            Retired prompts, plans, old session logs and sweep snapshots (nothing reads them; archive/README.md)
```

## Entry rules

- Path `entries/{range}/{id}_{romaji}.json`; range = ID rounded down to 500. Use
  `python3 build/get_entry_path.py <id> <romaji>`.
- **IDs are live URLs: never renumber or reuse an ID, and never delete or rename an entry file by
  hand.** Get a fresh ID with `python3 build/get_next_id.py` immediately before each new entry.
  Retiring a bogus or duplicate entry, or correcting a reading that changes the romaji, is a
  curator decision; once made, `python3 build/retire_entry.py retire|rename` does it and records
  the old id in `build/data/retired_entries.json`, and the site build turns the old URL into a
  redirect.
- Romaji in IDs is the full reading with no internal underscores (`ketteisuru`, `kaowodasu`).
- POS tags are hyphenated (`verb-suru`, `adjective-na`); semantic tags come from the closed list in
  `build/validate_tags.py`; notes section headers come from `build/data/note_headers.json`.
- All kanji carry furigana `{漢字|かんじ}` in headword, examples, and notes. Readings are hiragana.
- Explanations are English; Japanese appears only in examples, collocations, patterns.
- Every verb and i-adjective entry carries a `conjugation` table
  (`python3 build/add_conjugations.py`, `python3 build/add_adjective_conjugations.py`).
- Every entry carries `formality`, `politeness`, and (verbs) `transitivity`; CI enforces this on
  changed entries.
- New entries: general tier, `"schema_version": "2.0"`, duplicate-checked first.
- Basic (801) and core (1,982) tiers are closed: do not add to them or modify their headwords.
- **Inline links are placed by `build/auto_link.py`**, never by hand except for a kana homophone the
  sentence makes certain. A kana word can name the wrong lexeme even when its reading has one
  entry (そうして the conjunction vs. the て-form of そうする): `build/data/kana_link_homophones.json`
  tiers every such base (`unique` / `verify` / `block`), the linker never links a `block` base,
  and `reviews/link_decisions.jsonl` records per-occurrence `keep` / `unlink` verdicts, which the
  linker and the CI gate (`check_link_homophones.py --gate`) honour. A hand link to a `block` base
  needs a `keep` line. **Cross-references named in notes are harvested by
  `build/harvest_crossrefs.py`.** Never write `noentry` markers; add the missing word as a
  candidate with `manage_candidates.py add "語" "ご" "gloss; seen in entry NNNNN"`.
- Notes ceiling: 1,200 characters single-sense, 2,000 multi-sense. Trim before adding.
- **An entry lists the other ways its word is written in real texts** (see "Search and
  alternate spellings" below): `alternate_forms`, shown on the page as "Also written" and used
  by the search form. When you create or polish an entry, add them with
  `python3 build/alternate_forms.py add <id> <form> [--reading <hiragana>] [--search-only]`.

## Search and alternate spellings

The home-page search (`build/templates/search.js`, index from `build/search_index_builder.py`)
finds an entry from its headword, its reading (hiragana, katakana or romaji), its English gloss
and its conjugated forms. A Japanese word is also written in other ways, and a reader types what
the text shows, so since 2026-12-04 the search reaches an entry from other spellings in two ways:

- **By rule, with no data** (in `search.js`): kana in place of kanji (ため息, けん制 → 溜息, 牽制),
  okurigana written longer or shorter (取扱い, 行なう, 入口 → 取り扱い, 行う, 入り口), old kanji
  shapes (驛, 龍 → 駅, 竜; `build/data/kanji_shape_variants.json`), 々 written out, 御 for お/ご,
  ずる for じる, katakana and small-kana variants (ウィルス, コンピュータ, ねぇ), conjugated forms in
  such spellings (行なった), and as a last resort a leading お/ご or a trailing particle
  (お通夜, わずかに).
- **From the entry's `alternate_forms`** (schema: a list of `{"form", "reading"?, "search_only"?}`),
  for what no rule can know: other kanji (身体 for 体, 捜す for 探す, 智慧 for 知恵), a kanji spelling
  of a kana headword (可成 for かなり, 綺麗 for きれい), variant forms (ばっかり for ばかり), another
  reading (ゆく for 行く, 明日 read あす).

**The entry page shows these forms** in an "Also written" line under the reading
(`also_written_html` in `build/entry_renderer.py`; since 2026-12-04, at Tom's request), as plain
text without furigana. So the field holds what a learner should know about how the word is
written, including a kana, mixed or okurigana spelling that is common in print even though a
search rule finds it (子ども for 子供, 行なう for 行う). A form marked `"search_only": true` is found
but not shown: rare, obsolete or nonstandard spellings (迚も for とても, 営養 for 栄養). Never listed:
the plain kana reading, old kanji shapes, a different word.

**The spellings sweep.** Most entries have never been read for their spellings. Every polish
cycle of the Routine reads a block of 300 entries for this, in ID order
(`python3 build/alternate_forms.py sweep next|record|status`, cursor in
`polishing/tasks/alternate-forms/progress.json`, rules in `prompts/comprehensive_polish.md`),
until every entry has been read once; new entries get their spellings when they are written.

```bash
python3 build/search_probe.py 身体 取扱い けん制       # what the real search form finds (runs search.js under Node)
python3 build/search_probe.py --expect 身体=00784     # exit 1 unless that entry is in the top three
python3 build/search_probe.py --ledger                # every spelling ezFurigana matched to an entry: all must be reached
python3 build/alternate_forms.py add 00784_karada 身体           # shown on the page; --search-only for a rare form
python3 build/alternate_forms.py sweep status                    # how far the spellings sweep has got
python3 build/alternate_forms.py check                # CI gate: no form repeats its headword or names another entry's headword
```

A form that is another entry's headword with the same reading is refused: that is a duplicate
entry, a question for `consolidate-entries`. A change to `alternate_forms` alone leaves
`metadata.modified` as it is and does not queue the entry for accuracy review. The duplicate
check (`manage_candidates.py`, `check_duplicate.py`) treats a listed spelling as the word itself,
so 身体(からだ) is not queued as a new word. After changing `search.js`, run
`python3 -m unittest build.tests.test_search` (it runs the script under Node) and
`search_probe.py --ledger`. A spelling that still finds nothing is a defect: add the form, or the
rule if a whole class is missing.

## Articles

`articles/*.json` are expository articles for learners (schema `build/article_schema.json`; ten as of
2026-09-09, listed on the site's Articles page). The body is markdown with the same furigana and
inline-link markup as entries, and the same rules apply: furigana on every kanji, English prose,
Japanese only in examples. `build/article_utils.py` reads and writes the files in the repository
layout. After writing or revising an article:

```bash
python3 build/link_articles.py --ids <id> --apply   # deterministic inline links (auto_link.py rules and guards)
python3 build/link_articles.py --ids <id> --list    # every link in the body; KANA marks kana-surface links to review
python3 build/link_articles.py --unlinked           # Japanese words left without a link
python3 build/validate_articles.py                  # schema, furigana, link targets, related entries (CI gate)
```

Hand-link what the linker leaves bare when the context makes it certain (a kana homophone such as
あげる, a verb stem the linker reads as a noun, a set phrase the tokenizer splits such as こちらこそ);
a word that has no entry gets an entry. The linker never touches an existing link; a string it must
never link goes in the article's optional `no_link` list. Articles link to one another with
`[text](other-id.html)`. `related_entries` is the curated list shown at the foot of the article and
on each listed entry's page; use the entry's own headword.

## Explore page

**On hold since 2026-12-03** (Tom was not satisfied with how it turned out and may return to it): no
page links to Explore, the Routine's `explore-groups` mode is disabled (`enabled_modes` in
`pipeline/routine-config.json`), and nothing here is to be updated for the time being. The page is still
built at `explore.html`, and the files, scripts, data and the `validate` gate stay as they are.

`explore.html` (linked from every header from 2026-11-12 to 2026-12-03; it replaced Browse, whose
alphabetical listing is now reached from the Lists page) shows the dictionary as a 3D word cloud:
*places*, each a sign with a dozen or so words around it, and lines between words that
cross-reference each other. It has no dependencies (`build/templates/explore.js`, one canvas).
The Explore link on an entry page opens the cloud around that entry (`explore.html?w=<id>`).
On a phone (or any window at most 760px wide or 520px high) the cloud fills the page: the site
header, the settings and the list of places open from buttons floating over it, and the selected
word is a sheet along the bottom that unfolds (`explore.css`, the media query at its foot;
`compactMQ` in `explore.js`).

- **Places.** Every semantic tag is a place (`explore/tags.json` names each in Japanese, with
  furigana, and in English). `explore/groups/<tag>.json` holds **curated groups**: finer places of
  about 6 to 40 entries that belong together. An entry in a curated group leaves the tag-level
  places; the rest stay, so the page always covers every entry.
- **Connections** are the entries' own `cross_references`; nothing about them is stored elsewhere.
- **Build.** `build/explore_data.py` (called by `build_flat.py`) writes `docs/explore/`: an index
  of places and one small file per shard of about 48 words. Generated, never tracked.
- **Curation.** `python3 build/explore_groups.py` (`next`, `worklist`, `apply`, `show`, `status`,
  `validate`; rules in `prompts/explore_groups.md`). `validate` is a CI gate: every tag has a name,
  group names carry furigana, every member is an entry, a group has 3 to 45 members, an entry is
  in at most three groups. `retire_entry.py` keeps memberships pointing at live entries.

## The Routine

`prompts/routine2.md` is the one scheduled task (every twelve hours, 00:15 and 12:15 UTC). A run lasts
about two hours (`pipeline/run_clock.py`) and is a series of cycles, each merged before the next starts. Run start:
pre-flight rescue and sweep. Each cycle: `python3 pipeline/routine_next.py` picks a mode → the
mode's prompt → mechanical pass on changed entries → independent-model self-check → metrics
snapshot → `make index` → commit → PR → CI → squash-merge → the branch restarts from `main`.
Modes and weights (`pipeline/routine-config.json`, reweighted 2026-11-12 when explore-groups
joined): polish 0.23 (each polish cycle also reads 300 entries for their other spellings, until that
sweep has covered the dictionary),
accuracy-review 0.21 (at most $10 of the $15 daily OpenRouter cap, plus a second review by
Claude Opus on the subscription since 2026-10-25), systemic-fix 0.16,
new-entries 0.14, explore-groups 0.12 (disabled since 2026-12-03 while the Explore page is on hold;
its share goes to the other modes), illustrations 0.08 (since 2026-12-03: about two code-drawn
illustrations a cycle; sleeps while 40 published drawings wait for Tom's review), audio 0.09 (only when
at least 150 new or edited examples wait, or three days
have passed with any waiting), candidates 0.05 (runs below 200 queued closure and brainstorm
candidates, or while an ezFurigana report has rows without a verdict; closure, brainstorming
from headwords, semantic fields and recorded gaps (`polishing/tasks/brainstorm/gap_seeds.json`),
ezFurigana), wiki (trigger-only), conjugation-check (trigger-only, every three days:
re-checks the conjugation tables). Mode prompts:
`audio.md`, `comprehensive_polish.md`, `newentries.md`, `newcandidates.md`, `explore_groups.md`,
`illustrations.md`,
`planning/maintain-knowledge-base.md`; the accuracy-review, systemic-fix and conjugation-check
playbooks are inside `routine2.md`.

## Sessions: start, work, finish

**Start**: `python3 pipeline/update-brief.py`, then read `PROJECT_CONTEXT_BRIEF.md`. Load the
skill for the entry type you touch.

**After changing entries**, in this order:

```bash
make mechanical IDS=<ids>      # normalize_notes → auto_link → harvest_crossrefs → validate each
python3 build/review_accuracy.py --ids <ids> --budget 0.40   # independent check (needs OPENROUTER_API_KEY)
python3 build/review_links.py --ids <ids> --skip-decided --budget 0.10   # kana links checked in context (Claude Opus)
```

Model ids of the form `claude:<model>` run headless Claude on the subscription
(`build/claude_backend.py`, with a usage guard); the others go to OpenRouter. Which job uses
which, and why: `enhancement/claude-backends-2026-10-25/REPORT.md`.

Adjudicate every surviving flag (apply / reject / flag to `reviews/needs_curator.txt`) and log each
decision to `reviews/decisions.jsonl`. Conventions and pure spelling duplicates are not curator
questions: settle them yourself (`prompts/routine2.md` §E, standing rule since 2026-10-23). A link flag is adjudicated with a `keep` or `unlink` line
in `reviews/link_decisions.jsonl`; `review_links.py --apply-decisions --ids <ids>` applies the
unlinks.

**Finish**: `make gate` (exactly the checks CI runs on a PR: unit tests, full validation, the
ratchet gates on changed entries; fix what it reports), then `make index` (`entries_index.json`,
`build/word_id_lookup.json`, `kanji/`, the examples' `has_audio` flags, this branch's changed entries in
`reviews/queue.txt`, and `PROJECT_CONTEXT_BRIEF.md`). Do not run `make build` and do not commit `docs/`: the site
is built and deployed by GitHub Actions when the PR merges. Commit everything else with
`git add -A`, push, open the PR, wait for CI, squash-merge. Push nothing more after opening the
PR: each push starts a new CI run.

## PR, CI, and merge workflow

PR titles and bodies are reports to Tom: plain, self-contained English per the `clear-reports`
skill. Keep the `routine(<mode>):` prefix on Routine PRs (the sweep parses it).

**MCP path (Routines and any session without `gh`).** Direct GitHub REST returns 403 here; only
the GitHub MCP tools reach GitHub.

1. `mcp__github__create_pull_request` (`owner: "tkgally"`, `repo: "je-dict-1"`, `head: <branch>`,
   `base: "main"`, title, body). Note the PR number.
2. Poll `mcp__github__pull_request_read` with `method: "get_check_runs"` (never `get_status`,
   which is blind to Actions checks). Green = `total_count >= 1` and every run `completed` with
   conclusion `success`, `neutral`, or `skipped`; failed = any other completed conclusion; pending
   = otherwise. While pending, wait in the foreground with `python3 pipeline/wait.py 60` via
   Bash, then re-poll; at most 15 polls (the check takes five to seven minutes). Never a
   backgrounded `sleep`: it returns immediately, so the loop finishes long before CI does.
   The list can be served stale: before treating a run as still pending after five polls, read it
   directly with `mcp__github__get_check_run` and trust that answer.
3. Green → `mcp__github__merge_pull_request` with `merge_method: "squash"`. Failed → read the
   failing step's log (`mcp__github__get_job_logs`, `failed_only: true`), fix, `make gate`, push
   once more and re-poll; if it fails again leave the PR open and report it (the next Routine
   run's pre-flight absorbs it). Pending at the cap → leave it open; the next Routine run's
   pre-flight rescues it.
4. Do not `enable_pr_auto_merge`, do not `git checkout main`, do not delete the branch (the repo
   deletes merged head branches automatically).

**`gh` path (interactive sessions with `gh` authorized).** Always pass `--repo tkgally/je-dict-1`:
`gh pr create --head <branch> --base main --title … --body …` → `gh pr checks <n> --watch
--fail-fast` (no hand-rolled polling loops) → `gh pr merge <n> --squash` → then `git checkout main
&& git pull origin main`, `git branch -d <branch>`.

**Sweep stranded PRs via MCP** (Routine pre-flight). For each open PR whose head starts with
`claude/` and whose title starts with `routine`: check runs all green, mergeable, no human comment
→ merge it (squash). Check run still pending → leave it (the next run rescues it). Check run
failed → take its content over into this session's branch with
`python3 pipeline/absorb_branch.py <head-branch> --pr <number>` (per-file merge policy: entries
and code merge normally, generated files and cursors keep main's version, ledgers take the union,
a colliding session log is renamed, the candidate queue is reconciled; an entry or code conflict
aborts the merge and names the files), run `make gate`, fix what it reports, and after this
session's own PR merges comment "absorbed into PR #N" on the old PR and close it. An aborted
absorb gets one line in `reviews/needs_curator.txt` and the PR stays open. Never close a routine
PR because the polishing frontier has moved past its entries; that rule lost a run's work on
2026-09-14.

**Sweep orphan `claude/*` branches via MCP.** `mcp__github__list_branches`; for each `claude/*`
branch that is neither this session's branch nor an open PR's head:
`python3 pipeline/absorb_branch.py --residue <branch>`. No residue → append
`<UTC> prune-branch <branch> — absorbed` to `reviews/needs_curator.txt` unless a line naming the
branch is already there (MCP cannot delete branches). Residue → absorb it as above, unless a person
closed its PR (find it with `mcp__github__list_pull_requests`, `state: "closed"`,
`head: "tkgally:<branch>"`; a closing comment that is not Claude-signed means a person decided):
then one line in `reviews/needs_curator.txt` and no action.

## Example audio

Examples get recorded MP3 readings (Gemini TTS, four AI checkers, `AUDIO_WORKFLOW.md`). A recording
is valid only while the example's text and furigana are unchanged (text hash in
`audio/manifest/`); the site then shows a play button, otherwise none. Editing an example
is always fine: the audio mode re-records stale examples first. Never commit an MP3 to je-dict-1
(`build/check_no_binaries.py` is a CI gate). Any change to the TTS model, prompt, checkers or
acceptance rule needs `python3 build/audio_regression.py` and a changelog entry in
`AUDIO_WORKFLOW.md` first.

## Parallel work

Two sessions may work non-overlapping 500-entry blocks on separate branches; only one session
runs `make index`. Never two sessions on the same entry file; never two new-entries sessions at
once (both modify `candidate_words.json`). Advisory locks: `python3 build/entry_lock.py`.

## Illustrations

Tom is adding code-drawn line illustrations to entries, in stages (`illustrations/ROADMAP.md`). Unlike
entry text, every illustration is reviewed by Tom. `illustrations/catalog.json` lists each drawing, the
entries whose pages show it and its status (`build/illustrations.py`; `validate` is a CI gate). The site
shows a drawing that is `published` (made by the Routine and passed a blind check by a fresh agent; Tom
has not looked yet), `approved` (only Tom's word sets this) or `revise` (he asked for changes: the next
illustration cycle redraws it first); `drafted` and `withdrawn` stay off. Entries carry no illustration
field, and a diagram goes on the page of every word it labels. The Lists page
links to `lists/illustrated.html`, which shows each drawing once beside links to the entries that carry
it and is rebuilt from the catalog (grouped by topic once there are more than 60 drawings). A click on a
drawing on an entry page enlarges it over the entry to the entry's width; a click anywhere shrinks it. Any session that touches illustrations
starts at `illustrations/RESUME.md` and loads the `illustrations` skill. Since 2026-12-03 the Routine's
`illustrations` mode (`prompts/illustrations.md`) makes about two drawings a cycle from
`illustrations/queue.json`. When Tom gives a verdict on a drawing, record it with
`python3 build/illustrations.py status <slug> approved|revise|withdrawn --note "…"`.

## Skills

`entry-guidelines` (start here), `verb-entry`, `verb-conjugations`, `adjective-entry`,
`particle-entry`, `other-entries`, `example-sentences`, `vocabulary-notes` (canonical headers),
`cross-reference-entry`, `inline-word-links`, `find-candidates`, `vocabulary-tiers`,
`kanji-index`, `revise-entries`, `polish-entries`, `consolidate-entries`, `delete-entry`,
`resolve-duplicates`, `illustrations`, `clear-reports` (every PR body and end-of-run summary).
