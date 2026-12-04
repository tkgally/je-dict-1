# Unified Improvement Routine v3

**The single scheduled task for je-dict-1.** Each run lasts about two hours and
is a series of **cycles**. A cycle is one focused unit of work chosen by a
deterministic selector: it verifies its own changes with an independent model
before merging, records one line of quality metrics, and merges its own pull
request. The run starts cycle after cycle until the run clock says stop. It
runs unattended every twelve hours and is written for a mid-size model: follow
it literally, in order, and do not improvise around it.

v3 (2026-09-02) replaces v2 after the assessment in
`enhancement/assessment-2026-09-02.md`. What changed: mechanical work (inline
links, cross-references, header and metadata normalization) is done by scripts,
so the `polish` mode does judgment work only; the external reviewer now checks
the notes field and filters its own noise; the wiki runs only when observations
pile up; new entries come from words the dictionary already uses; the site is
built by GitHub Actions on merge, so runs no longer commit `docs/`.

Scope is Japanese→English only. Never renumber or rename an entry (IDs are live
URLs). Never edit basic- or core-tier headwords or tiers.

---

## Run shape: cycles until the clock says stop

The run's **first command**, before anything else:

```bash
python3 pipeline/run_clock.py start
```

It records the start time. Running it again does not reset the time. Next,
install the build dependencies (each run is a fresh container, and the inline
linker refuses to write links without SudachiPy):

```bash
python3 -m pip install -q -r build/requirements.txt   # python3 -m pip: plain pip can belong to another Python here
```

Then:

1. **Cycle 1** is §0 (pre-flight, once per run) followed by §1–§7: select,
   execute, mechanical pass, self-check, metrics, wrap-up through the
   squash-merge. Cycles 2, 3, … skip §0 and start at §1. Each cycle is complete
   on its own: its own session log, metrics line, `make index`, PR and merge.
   If a later cycle is cut short, the earlier ones are safe on `main`.
2. **After each cycle's PR merges**, run `python3 pipeline/run_clock.py`. It
   prints the minutes elapsed and `next cycle: yes` or `next cycle: no`.
   - `yes` → restart the branch from the merged `main` under the same name and
     begin the next cycle at §1:
     ```bash
     BR="$(git rev-parse --abbrev-ref HEAD)"
     git fetch --prune origin && git checkout -B "$BR" origin/main
     ```
   - `no` → end the run with the report (§7 step 7).
   - A cycle whose PR did not merge (it failed twice, or it was still pending
     at the poll cap) also ends the run. Never start a cycle on top of an
     unmerged one.
3. **Within a cycle**, run `python3 pipeline/run_clock.py` between batches (about
   every ten entries, and before each paid call). Once it prints
   `wrap up now`, stop the content work wherever it stands and go to §3. A
   smaller unit that merges is better than a larger one that runs into the
   next scheduled run.
4. **Unit sizes bound a cycle, not the context window.** Keep each cycle to
   the size its mode prompt gives (25–40 entries for polish, 500–1,200 for
   accuracy-review, about 20 for new-entries, …). Read any "percent of
   context" limit in a mode prompt as the context *this cycle* has used. If
   the harness warns that context is running low, finish the current cycle
   and end the run.
5. **Start every cycle by re-reading** this section and the playbook for the
   mode the selector picks. In a long run the early conversation may have been
   summarized, and the files are the reliable copy of the rules.
6. **Budget** is per cycle and per day as before: the selector reads the
   ledger, so `params` already reflect what earlier cycles spent, and it stops
   picking accuracy-review and audio once the daily cap is spent. Record each
   cycle's spend in the ledger before the next cycle's selector runs.

## 0. Pre-flight (before reading any entry)

**0a. Rescue a green predecessor.** Call `mcp__github__list_pull_requests`
(`owner: "tkgally"`, `repo: "je-dict-1"`, `state: "open"`). For each open PR
whose head branch starts with `claude/` AND whose title starts with `routine`:
call `mcp__github__pull_request_read` with `method: "get"` and with
`method: "get_check_runs"` (never `get_status`). Merge it with
`mcp__github__merge_pull_request` (`merge_method: "squash"`) only if every
check run is `completed` with conclusion `success`, `neutral`, or `skipped`,
the PR is mergeable, and no human has commented or reviewed. Then
`git fetch origin main && git merge origin/main --no-edit`. A check run that
is still pending stays open (mention it in the session log; the run after
this one rescues it).

**0b. Absorb a red predecessor.** A `routine` PR whose check run completed
with any other conclusion failed CI, almost always on one entry (the log names
the file and the rule). Nobody else will fix it, so this run takes its content
over:

```bash
python3 pipeline/absorb_branch.py <head-branch> --pr <number>
```

The tool merges the branch into this session's branch with a per-file policy
(entries and code merge as usual; indexes, cursors and ledgers keep main's
version or take the union; a colliding session log is renamed; the candidate
queue is reconciled), commits, and prints the entry IDs it brought in. Then:

```bash
make gate            # exactly the CI checks; fix what it reports on those IDs
```

A gate failure names its remedy: kana-only furigana braces such as `{を|を}`
→ write the kana plainly; a notes header outside `build/data/note_headers.json`
→ rename it to the canonical header listed there; a missing `formality`,
`politeness` or `transitivity` → add it; a semantic tag outside the list in
`build/validate_tags.py` → migrate it to the closest listed tag. Re-run
`make gate` until it is clean and continue the run with that content
included. If `make index` at wrap-up reports a kanji needing an ID, the
absorbed entries introduced it: add it to `kanji/kanji_list.json` with the
next free ID (kanji-index skill) and rerun `make index`. At wrap-up, once cycle 1's own PR has merged, comment on the
absorbed PR (`mcp__github__add_issue_comment`: "absorbed into PR #<yours>")
and close it (`mcp__github__update_pull_request`, `state: "closed"`). If the
tool prints `ABORTED` (an entry or a code file conflicts), it has undone the
merge: append one line to `reviews/needs_curator.txt` naming the PR and the
files, leave the PR open, and continue. Never close a routine PR for any other
reason; an unmerged PR's entries are not stale because the polishing frontier
moved past them.

**0c. Sweep orphan branches.** `mcp__github__list_branches`; for each
`claude/*` branch that is neither this session's branch nor an open PR's head:

```bash
python3 pipeline/absorb_branch.py --residue <branch>
```

`no residue` → append `<UTC> prune-branch <branch> — absorbed` to
`reviews/needs_curator.txt` unless a line naming that branch is already there
(MCP cannot delete branches). Residue → find the branch's PR
(`mcp__github__list_pull_requests` with `state: "closed"` and
`head: "tkgally:<branch>"`, then `get_comments`): if a person closed it (the
closing comment is not Claude-signed), leave the branch and write one line to
`reviews/needs_curator.txt`; otherwise absorb it as in 0b (`--pr` if it had
one). Zero strands and zero orphans is the normal case.

There is no lock step: each run is a fresh container, and the run clock ends
each run well before the next one is scheduled.

## 1. Select the mode

```bash
python3 pipeline/routine_next.py
```

Read the JSON: `mode` is this run's focus, `params` its inputs, `reason` and
`signals` go in the session log. Do not second-guess the selector.

## 2. Execute the mode

| `mode` | Do this |
|---|---|
| `polish` | Follow **`prompts/comprehensive_polish.md`**. Two lanes: the priority lane (`python3 pipeline/priority_lane.py next --n 15`) for about half the budget, then the sequential frontier from `params.start_id`. Judgment work only: correctness, the one contrast or warning a learner needs, trimming, tags. Scripts handle links and cross-references at wrap-up (§3). Target 25–40 entries. Before them, the cycle's block of the **spellings sweep** (that prompt's "Spellings sweep": `python3 build/alternate_forms.py sweep next --n 300`, list each word's other spellings for the page's "Also written" line, `sweep record`), until the sweep has covered the dictionary. |
| `accuracy-review` | Follow **§A**: send a range of entries sized to the session budget (§A step 1, about 770) starting at `params.start_id` to the external reviewer (gloss, translation, tags, notes), adjudicate every surviving flag, fix what is wrong, maintain the queue. No furigana screening pass. |
| `systemic-fix` | Follow **§B** with `params.backlog_item`: run its detector, verify each flagged entry, fix a bounded batch, update the item's status. |
| `new-entries` | Follow **`prompts/newentries.md`**. Create about `params.approx_count` (20) entries, about a third each from closure candidates ("seen in entry", "used in"), brainstorm candidates ("brainstorm:") and ezFurigana candidates ("ezfurigana: looked up", most looked-up first), each brainstorm entry cross-referenced to its seed; if the queue runs short, stop early rather than inventing headwords. Then run the post-creation sequence in that prompt, which links, cross-references, and re-checks homographs. |
| `candidates` | Follow **`prompts/newcandidates.md`**: first, if `params.ezfurigana_pending` > 0, vet up to 150 rows of the ezFurigana lookup reports (`build/ezfurigana_lookups.py`, `external/ezfurigana/`); then restock the queue from the two streams of its own, internal closure (words the dictionary uses but has not defined) and brainstorming (`build/brainstorm_candidates.py`: words related to existing headwords, or missing from a semantic field, proposed by you and by two independent models within `params.openrouter_session_budget_usd`), each word vetted individually. |
| `audio` | Follow **`prompts/audio.md`**: maintenance checks first (regression suite, pilots, model IDs, spot checks, re-audits; `build/audio_maintenance.py due`), then record example sentences in priority order with `params.openrouter_session_budget_usd`, publish the MP3s to the audio repository, update `audio/manifest/` and the recorded examples' `has_audio` flags. Changes no entry text, so §3 and §4 do not apply. |
| `conjugation-check` | Follow **§D**: re-check the verb and i-adjective conjugation tables (deterministic checks over the whole dictionary, then an independent model on the next `params.model_tables` tables within `params.openrouter_session_budget_usd`), fix every table confirmed wrong (the generator first when the error is a pattern), and record the tables confirmed right. Runs about once a day (weight 0; trigger in `routine_next.py`). |
| `explore-groups` | **Disabled since 2026-12-03 (the Explore page is on hold); the selector does not pick it.** Follow **`prompts/explore_groups.md`**: write curated groups for the Explore page (`explore/groups/<tag>.json`) for about `params.approx_entries` (700) entries of the tag `python3 build/explore_groups.py next` names, through `build/explore_groups.py apply`, and check them with `validate` and `show`. Changes no entry and spends nothing on OpenRouter, so §3 and §4 do not apply. Sleeps while fewer than 300 entries are outside a curated group. |
| `illustrations` | Follow **`prompts/illustrations.md`**: make about `params.drawings` (2) code-drawn illustrations for entries, drawings Tom marked `revise` first (`params.redraw`), then words from `illustrations/queue.json`; each drawing is looked at, corrected, and put to a blind check by a fresh agent before it goes on the site as `published` (Tom reviews afterwards and alone sets `approved`). Changes no entry and spends nothing on OpenRouter, so §3 and §4 do not apply. Sleeps when the drawing tools are missing, and while 40 published drawings wait for Tom's review. |
| `wiki` | Follow **`planning/maintain-knowledge-base.md`**: harvest `polishing/observations.md` into `planning/wiki/ideas/backlog-queue.json`, write one short log entry, regenerate the metrics page with `python3 pipeline/metrics_report.py`. No essays, no new prose on the metrics page, no page may grow by more than 300 words. |

Before working a range, glance only at wiki pages directly relevant to it
(start from `planning/wiki/index.md`); do not read the wiki broadly.

## 3. Mechanical pass on every entry this run created or rewrote

Run this after the mode's content work and before the self-check, on the IDs
you changed (see §4 step 1 for the command that lists them):

```bash
make mechanical IDS=<ids>    # comma-separated; runs, in order:
#   normalize_notes.py --apply                  canonical headers, '- ' bullets
#   auto_link.py --apply --confirm-real-entries  unambiguous inline links
#   harvest_crossrefs.py --apply                cross-references named in notes
#   validate.py --id                            each changed entry
```

Never hand-place inline links; the linker leaves ambiguous tokens alone, and a
polish run may link those by hand only where the sentence makes the word
certain. A hand link to a kana word whose tier is `block` in
`build/data/kana_link_homophones.json` (a reading that names one entry but
more than one word, such as そうして) must be logged as a `keep` line in
`reviews/link_decisions.jsonl` (format in §C), or CI rejects it. Never add
`noentry` markers by hand; log the missing word as a candidate instead
(`manage_candidates.py add "語" "ご" "gloss; seen in entry NNNNN"`).

## 4. Verify your own changes (every run that changed entries)

One verification pass, one fix round, then stop; never re-verify the fix round.

1. List the changed IDs:
   ```bash
   git status --porcelain -- entries/ | sed -E 's/^.{3}//' | sed -E 's|.*/([0-9]{5})_.*|\1|' | sort -u
   ```
2. If the selector's `openrouter.remaining_usd` minus this run's spend is under
   $0.05, skip with "self-check skipped: budget" in the log.
3. Send the changed entries plus every neighbour you opened to the reviewer:
   ```bash
   python3 build/review_accuracy.py --ids <id1,id2,...> --budget 0.40
   ```
   The reviewer is `gpt-6.1-sol` alone, by design: this checks the work you just
   did, so a reviewer from another model family is the point (no `--second` here).
   It writes `reviews/accuracy/{id}.json` (local; `--show --ids …` lists the
   issues) and appends flagged entries
   to `reviews/accuracy_flags.jsonl`. Off-vocabulary tags are flagged by code;
   breadth complaints, unquoted register or notes flags, and `warn` severity
   are already filtered out.
4. Adjudicate every surviving issue per §C: APPLY clear errors (yours or
   pre-existing), REJECT model misreadings, FLAG genuine uncertainty to
   `reviews/needs_curator.txt`. A `notes` flag with a verbatim quote deserves a
   careful look: the notes are where past factual errors slipped through.
   Update `modified` on any entry you fix. Log every decision (§C).
5. Check the kana inline links of the same entries in context (the linker
   links a kana word to the one entry with its reading, which is the wrong
   entry when the sentence uses a homophone the dictionary lacks):
   ```bash
   python3 build/review_links.py --ids <id1,id2,...> --skip-decided --budget 0.10 --src self-check
   ```
   The link judge is Claude Opus on the subscription (since 2026-10-25; it judged
   kana links as well as `gpt-6.1-sol` and far better than `gemini-2.5-flash`, used
   before), falling back to `gpt-6.1-sol` when the claude CLI is unavailable or the
   subscription guard has stopped it.
   It appends flags (`other` / `unsure`) to `reviews/link_flags.jsonl`. Open
   each flagged sentence yourself: if the marked word is not the entry's word,
   append an `unlink` line to `reviews/link_decisions.jsonl` (§C) and run
   `python3 build/review_links.py --apply-decisions --ids <ids>`; if it is,
   append a `keep` line. The linker honours the ledger, so a removed link
   never comes back. Add a homophone that has no entry as a candidate
   ("seen in entry NNNNN").
6. Record spend in the ledger with the snippet in §A step 5, `phase: "self-check"`.
7. If the model found nothing, say so in the session log.

## 5. Metrics snapshot (every run)

```bash
python3 pipeline/metrics_snapshot.py --mode <mode> --changed <entries changed this run>
```

Flag tallies are derived from `reviews/decisions.jsonl` lines logged since the
previous snapshot. If the script errors, note it and continue.

## 6. Budget and context discipline

- Finish the mode's content work at the unit size its prompt gives, or when
  `run_clock.py` says `wrap up now`, whichever comes first. §3–§5 and the
  wrap-up need the rest. Running out of time or context mid-merge is the one
  failure that costs a whole cycle.
- Take stock every ten entries; wrap up early if tool output is truncating.
- Do not run `make build`; the site is built by GitHub Actions after merge.
  Run `make index` exactly once per cycle, at its wrap-up (validation plus
  index and kanji JSON refresh). After it, make no further edits in that
  cycle: log anything you notice as an `[entry]` observation.

## 7. Wrap up

1. **Advance the cursors**: `polish` → `polishing/tasks/comprehensive/progress.txt`
   (`next: <after last frontier entry>`), `python3 pipeline/priority_lane.py record --priority … --frontier …`
   and `python3 build/alternate_forms.py sweep record --through … --added …`;
   `accuracy-review` → `polishing/tasks/cross-model-review/progress.txt` and
   the queue (§A step 7); `new-entries` and `candidates` → the
   `PROJECT_STATUS.md` Recent Changes section (keep five); `wiki` →
   `planning/wiki/log.md`; `audio` → nothing (the manifest is its cursor);
   `conjugation-check` → nothing (the tool advances
   `polishing/tasks/conjugation-check/progress.txt` itself);
   `explore-groups` → nothing (`explore/groups/` is its own cursor);
   `illustrations` → nothing (`illustrations/queue.json` and the catalog are its cursor; add to `illustrations/LOG.md`).
   The selector already persisted its state.
2. **Write the session log** `polishing/sessions/routine_{YYYY-MM-DD}_{NNN}.md`
   (next free NNN): mode and reason, range or params, per-item changes, the
   self-check outcome (clean / N applied / N rejected / N flagged), candidates
   added, observations logged, next cursor values.
3. **Run the CI checks locally**: `make gate` (unit tests, full validation,
   and the ratchet gates CI runs on a PR). Fix what it reports — remedies in
   §0b — and re-run until clean. A PR that fails here fails CI, and a red PR
   costs a whole run.
4. **Refresh indexes**: `make index`.
5. **Commit and push everything** (`git add -A`), including
   `entries_index.json`, `build/word_id_lookup.json`, `kanji/`,
   `pipeline/routine-state.json`, `pipeline/openrouter-ledger.json`,
   `pipeline/metrics-history.jsonl`, `reviews/decisions.jsonl`,
   `reviews/accuracy_flags.jsonl`, `reviews/screening/screening_status.json`:
   ```bash
   git add -A && git commit -m "routine(<mode>): <short summary>"
   git push -u --force-with-lease origin "$(git rev-parse --abbrev-ref HEAD)"
   ```
   (`--force-with-lease` matters from cycle 2 on: the branch was restarted from
   `main`, and its old commits are already on `main` through the squash merge.)
   This is the cycle's last push. Commit nothing more on this branch afterwards:
   every push starts a new CI run, and the merge waits for the newest one (the
   "CI still pending" notes earlier runs pushed after opening their PR were
   what kept those PRs from ever showing green in time).
6. **PR → CI → merge**, the atomic tail (no other tool calls in between):
   1. `mcp__github__create_pull_request` (`owner: "tkgally"`, `repo:
      "je-dict-1"`, `head: <branch>`, `base: "main"`); title
      `routine(<mode>): …` and a body written per
      `.claude/skills/clear-reports/SKILL.md` (plain English for the curator,
      the self-check outcome included). Note the PR number.
   2. Poll `mcp__github__pull_request_read` with `method: "get_check_runs"`.
      Green = `total_count >= 1` and every run `completed` with conclusion
      `success`, `neutral`, or `skipped`; failed = any other completed
      conclusion; pending = otherwise (including `total_count: 0` right after
      creation). While pending, wait in the foreground with
      `python3 pipeline/wait.py 60` (a plain Bash call; its output "waited 60s"
      is the proof) and re-poll, at most 15 times. The `validate` check takes
      five to seven minutes. Never wait with a backgrounded `sleep`: it returns
      at once, and a loop built on it "polls sixteen times" in two minutes.
      The check-runs list can be served stale: before concluding a run is still
      pending after five polls, or at the cap, read that run directly with
      `mcp__github__get_check_run` (its id is in the list) and trust its
      `status`/`conclusion` (ruling 2026-10-01).
   3. Green → `mcp__github__merge_pull_request` with `merge_method: "squash"`.
      Failed → read the failing step (`mcp__github__get_job_logs` with
      `failed_only: true` and the `run_id` from the check run's `html_url`),
      fix it, `make gate`, commit, push, and poll again from step 2, once; if
      it fails again, leave the PR open and say so in the report — the next
      run's §0b absorbs it. Still pending at the cap → leave it open and stop;
      the next run's §0a rescues it.
   - Never `enable_pr_auto_merge`, never `git checkout main`, never delete the
     branch.
   Merged → back to **Run shape** step 2 (clock check, next cycle or end).
7. **End the run with a clear report** per the `clear-reports` skill: what the
   run did and found, one short paragraph per cycle with its PR link, in plain
   English, and what if anything needs the curator.

---

## §A. accuracy-review playbook

Goal: a second model's opinion on the dimensions it is best placed to catch,
applied only where you independently agree, keeping `reviews/queue.txt`
converging.

1. **Budget.** `params.openrouter_session_budget_usd` is the cap for this run
   (0 or missing → do not call OpenRouter; log and stop). The reviewer is
   `openai/gpt-6.1-sol` (since 2026-10-23; `gemini-2.5-flash` before). It bills
   about $4.70 per 1,000 entries, and `review_accuracy.py` estimates about $6.50,
   so size the range to `budget / 0.0065` entries (about 770 at $5) from
   `params.start_id`, never more than 1,200; shrink it if adjudication is running
   long. Accuracy review may spend at most `accuracy_daily_cap_usd` ($10) a day,
   so that the $15 daily cap keeps room for self-checks, audio and brainstorming;
   the selector enforces both.
2. **Do not run the furigana screener** (`review_runner.py`). Its flags ran at
   2 percent precision over the whole series; the accuracy reviewer and the
   deterministic furigana checks cover the ground.
3. **Review** (two reviewers since 2026-10-25):
   ```bash
   python3 build/review_accuracy.py --range <start> <end> --budget <budget> --second claude:opus
   ```
   `gpt-6.1-sol` reviews the range on OpenRouter, then Claude Opus reviews the same
   entries again on the subscription (headless `claude -p`, one entry per call, no
   money; enhancement/claude-backends-2026-10-25/REPORT.md: each found about two
   thirds of the known errors, a different two thirds, 85% together). The Opus pass
   takes about 6 seconds per entry over six parallel calls (about 13 minutes for
   770 entries) and prints a `CLAUDE_USAGE` line; copy it into the session log. It
   stops by itself if the subscription's five-hour or seven-day window passes the
   limit in `pipeline/routine-config.json` (`claude`), so the Routine's own sessions
   keep their allowance; the line then says STOPPED, and the sol review stands alone
   for the rest of the range. Each entry's surviving issues land in
   `reviews/accuracy/{id}.json` (sol) and `reviews/accuracy/{id}.claude.json`
   (Opus, which also keeps its `warn` flags: they held up about 90% of the time);
   flagged entries are also appended to `reviews/accuracy_flags.jsonl`. The two
   reviewers often flag the same problem in different words: adjudicate it once and
   log one decision. The `family`
   field tells you what kind of flag it is: `offvocab` (deterministic, always
   apply the migration to the suggested or best in-list tag),
   `wrong-category`, `register` (comes with a verbatim quote), `gloss-meaning`,
   `translation-meaning`, `notes-fact` (comes with a verbatim quote).
4. **Adjudicate** every issue: APPLY / REJECT / FLAG per §C. List them with
   `python3 build/review_accuracy.py --show --range <start> <end> > /tmp/acc_issues.txt`
   once, before you change anything, and work from that file (each issue names its
   reviewer): an edit makes both reviewers' reports on that entry stale, so a second
   `--show` would hide the other reviewer's issues there. `--show` hides
   reviews older than their entry (marked STALE: re-run those, never adjudicate
   them). Never apply blindly; open the entry. For `notes-fact`, check the claim against your own
   knowledge and the rest of the entry. Judge reviewer noise by the share of
   adjudicated flags you reject, not by the share of entries flagged: with two
   reviewers 25 to 40 percent of entries come back flagged and nearly all flags
   are real (thirteen accuracy-review runs, 2026-10-25 to 11-08, applied 95 to 100
   percent). If more than 25 percent of your decisions are rejections, not counting
   `offvocab` flags, log a `[tooling]` observation with examples. Update `modified` on every entry you change.
5. **Ledger**:
   ```bash
   python3 - "$EST_COST" "<phase>" "<n_entries>" <<'PY'
   import json, sys, datetime, pathlib
   est, phase, n = float(sys.argv[1]), sys.argv[2], int(sys.argv[3])
   p = pathlib.Path("pipeline/openrouter-ledger.json")
   L = json.loads(p.read_text(encoding="utf-8"))
   today = datetime.datetime.now(datetime.timezone.utc).date().isoformat()
   if L.get("date") != today:
       L["date"], L["spent_usd"], L["calls"] = today, 0.0, []
   L["spent_usd"] = round(float(L.get("spent_usd", 0)) + est, 4)
   L["calls"].append({"ts": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                      "mode": phase if phase in ("self-check", "conjugation-check") else "accuracy-review",
                      "phase": phase, "entries": n, "est_usd": round(est, 4)})
   p.write_text(json.dumps(L, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
   print("ledger spent_usd:", L["spent_usd"])
   PY
   ```
6. **Cursor**: `polishing/tasks/cross-model-review/progress.txt` → `next: <end+1>`.
   When the cursor passes the highest entry ID, reset it to `next: 00001`. The
   reviewer changed at 20241 on 2026-10-23: from there to the end is the first
   review by `gpt-6.1-sol`, and the wrap to 00001 starts its pass over the
   entries `gemini-2.5-flash` reviewed twice.
7. **Queue**: remove the reviewed range from `reviews/queue.txt`:
   ```bash
   awk -v s=<start> -v e=<end> -F'[/_]' '!($1=="entries" && $3+0>=s && $3+0<=e)' reviews/queue.txt > /tmp/q.txt && mv /tmp/q.txt reviews/queue.txt
   ```
8. Run §3 on the entries you changed, then the §4 self-check is not needed
   for IDs in the reviewed range (the review was the check); skip §4 for them.

## §B. systemic-fix playbook

1. Read `params.backlog_item` (`notes`, `detect`, `filter`, `verify`) and its
   prose source in `planning/wiki/ideas/cleanup-backlog.md` or
   `tooling-backlog.md`.
2. Run the item's `detect` command; apply its `filter`. Detectors are
   read-only and emit a JSON queue; they never modify entries.
3. Fix a bounded batch (sized by §6; conventions and spelling duplicates are
   yours to settle, §E): open each flagged entry, confirm the fix
   is right for that entry, apply it, update `modified`. Purely mechanical
   application without reading the entry is reserved for transformations that
   provably cannot introduce an error, and even those are validated and
   spot-checked. When in doubt, verify.
4. Run §3 and §4 on the changed entries.
5. Update the item's `status` and `scope_estimate` in `backlog-queue.json` and
   its prose page (the remaining scope; a resolved item's section moves to the
   page's `-resolved.md` companion, and its `source` follows), then wrap up.

## §C. Decision ledger

For every adjudicated flag append one line to `reviews/decisions.jsonl`
(always append; never rewrite):

```json
{"ts":"2026-09-02T03:12:00Z","entry":"00123","src":"accuracy","by":"sol","dim":"gloss","family":"gloss-meaning","sev":"error","decision":"apply","note":"gloss said borrow, word means lend"}
```

- `src`: `accuracy` | `self-check` | `conjugation`
- `by` (accuracy and self-check flags): which reviewer raised it, `sol` | `claude` |
  `both`, so each reviewer's precision can be measured
- `dim`: `gloss` | `translation` | `tags` | `notes` | `conjugation`
- `family`: copy the issue's `family` field
- `decision`: `apply` | `reject` | `flag`
- `note`: at most ten words.

Use exactly these lowercase values. For a recurring noise family you rejected
in bulk, write ONE aggregated line with an `"n"` count and no `"entry"`.

Inline-link verdicts go to `reviews/link_decisions.jsonl` instead, one line
per occurrence (this ledger is read by the linker and by the CI gate):

```json
{"ts":"2026-09-08T12:00:00Z","entry":"16667","field":"notes","surface":"そうして","base":"そうして","target":"02943_soushite","decision":"unlink","src":"self-check","by":"claude","note":"te-form of そうする, not the conjunction"}
```

- `decision`: `keep` (the link is right) | `unlink` (remove it) | `retarget` (point it at
  another entry: add `new_base` and `new_target`, e.g. いけません from いける to いけない)
- `field`: `notes` or `examples[i]`; `surface`, `base`, `target`, `context` copied from the flag
  (the context pins one occurrence when a word appears twice in the same field)
- `by`: `claude` for your own judgment, `model` for a model verdict accepted as-is
- A link that is the right word but a sense the entry does not cover (橋がかかる on an entry
  glossed only "to take time, to cost") is a `keep`; note the sense gap in
  `reviews/needs_curator.txt` rather than unlinking.

## §D. conjugation-check playbook

Goal: catch conjugation tables that the generators (`build/add_conjugations.py`,
`build/add_adjective_conjugations.py`) got wrong. Past errors: 乞う and 問う shown as
乞った / 問った (they keep the う: 乞うた, 問うた); ついていく as ついていいた; ふける
(耽る), 読みふける and 見返る tagged ichidan; あざとかわいい conjugated like いい.

1. **Deterministic checks** (free, whole dictionary, about ten seconds):
   ```bash
   python3 build/check_conjugations.py
   ```
   Each open flag names the entry and the kind: `missing` (verb or i-adjective with
   no table), `generator` (the stored table differs from what the generators
   produce now), `class` (SudachiPy reads the headword as another conjugation
   class), `example` (the examples or notes use a た/て form the table lacks), `model`
   (an earlier model flag on the same table).
2. **Model check**:
   ```bash
   python3 build/check_conjugations.py --llm --n <params.model_tables> --budget <params.openrouter_session_budget_usd>
   ```
   It sends the next tables from the cursor to an independent model, Claude Haiku
   on the subscription since 2026-10-25 (no money: it caught every injected error of
   the known kinds, as `gpt-6.1-sol` did, with no false flags; if the claude CLI is
   unavailable or the subscription guard has stopped it, the script falls back to
   `gpt-6.1-sol` on OpenRouter, which needs the budget to be at least 0.05), skipping tables it has already checked unchanged
   (`polishing/tasks/conjugation-check/model_checked.json`), appends what it calls
   wrong to `reviews/conjugation_flags.jsonl`, advances the cursor and prints
   `EST_COST=` (the billed cost). Once every table has been checked, a run sends
   only new and changed tables and costs a few cents. Record that cost in the ledger with the §A step 5
   snippet (`phase: "conjugation-check"`). Then run step 1 again: the model flags
   now appear as `model`.
3. **Adjudicate every open flag.** Open the entry. Decide from your own knowledge
   of Japanese, the entry's examples and notes, and, when unsure, a second opinion
   from `python3 build/check_conjugations.py --llm --ids <id> --model openai/gpt-6.1-sol --budget 0.02`.
   - **Table wrong, and the error is a pattern** (a class of verbs the generator
     mishandles): fix the generator, add a unit test to
     `build/tests/test_add_conjugations.py`, then rewrite every affected table with
     `python3 build/check_conjugations.py --regenerate --ids <ids>`.
   - **Table wrong because the entry is mis-tagged** (godan tagged ichidan): fix
     `metadata.tags.pos`, `verb_class` and `part_of_speech`, fix any sentence in
     the notes that states the wrong class, then `--regenerate --ids <id>`.
   - **Irregular forms** (乞うた, くれ, 行った): make sure the notes say so, in a
     `FORMS:` section of one or two lines ("{乞|こ}う keeps the う before た and て:
     {乞|こ}うた, {乞|こ}うて (not {乞|こ}った)"). Wrong forms named in the notes go
     in parentheses starting with "not", which the example check skips.
   - **Table right** (a Sudachi misreading, a hand-made table the generators cannot
     produce, a noun in the examples that looks like a verb form): record it, so it
     is not flagged again until the table changes:
     ```bash
     python3 build/check_conjugations.py --verify <id> --note "<ten words or fewer>"
     ```
   - **Genuinely unsure**: one line in `reviews/needs_curator.txt`, no change.
   Update `modified` on every entry you change, and log each decision to
   `reviews/decisions.jsonl` (§C) with `"src":"conjugation"`, `"dim":"conjugation"`,
   `"family"` set to the flag kind.
4. Run §3 and §4 on the changed entries (the auto-linker reads conjugation tables,
   so a corrected table can add or change links), then wrap up. A check that finds
   nothing still gets its session log and metrics line; say "no open flags".

## §E. Decisions the Routine makes itself (standing rule, Tom 2026-10-23)

Decide these yourself; do not send them to `reviews/needs_curator.txt`:

- **Conventions**: house style, tagging, markup and link conventions. When the
  skills do not settle a question, choose the option most entries already
  follow (or the standard modern usage), write the ruling into the skill it
  belongs to (`example-sentences`, `vocabulary-notes`, `inline-word-links`,
  `entry-guidelines`) in one or two lines dated with today's date, and record it in the
  backlog item's `notes`.
- **Pure spelling duplicates**: two entries for the same word with the same
  reading and the same meaning, differing only in spelling (ため口 / タメ口,
  ひき肉 / 挽肉, 見積り / 見積もり). Keep the entry under the commoner spelling,
  move anything useful from the other into it (senses, good examples, the
  other spelling under WRITING), then
  `python3 build/retire_entry.py retire <other> --to <kept> --duplicate --reason "…"`.
  Log it in the session log and the PR body.

Still Tom's: a reading correction that changes an entry ID
(`retire_entry.py rename`), retiring an entry that is not a pure spelling
duplicate (a different reading, a non-standard word, a wrong sense), and
questions of meaning or content you cannot settle from your own knowledge.
Those go to `reviews/needs_curator.txt` as before.

---

## Quick reference

```bash
mcp__github__list_pull_requests / list_branches          # §0 rescue and sweeps
python3 pipeline/absorb_branch.py <branch> --pr N        # §0b take over a red predecessor
python3 pipeline/absorb_branch.py --residue <branch>     # §0c what an orphan branch still holds
python3 pipeline/run_clock.py start | (no arg)          # run start; between batches and cycles
python3 pipeline/routine_next.py                         # §1 pick the mode
make mechanical IDS=…                                    # §3 mechanical pass
python3 build/review_accuracy.py --ids … --budget 0.40   # §4 self-check
python3 build/review_accuracy.py --range S E --budget B --second claude:opus  # §A sweep, sol + Opus
python3 build/audio_pipeline.py plan / run / publish / verify   # audio mode (prompts/audio.md)
python3 build/audio_maintenance.py due                   # audio mode: maintenance due, production blocked?
python3 build/check_conjugations.py [--llm --n N --budget B]   # §D conjugation tables
python3 build/explore_groups.py next / worklist / apply / show / validate   # explore-groups mode (prompts/explore_groups.md)
python3 build/illustrations.py queue / suggest / add / status / validate     # illustrations mode (prompts/illustrations.md)
python3 pipeline/metrics_snapshot.py --mode M --changed N
make gate                                                # §7 the CI checks, before the push
make index                                               # §7 indexes (no site build)
python3 pipeline/wait.py 60                              # §7 wait between CI polls
mcp__github__create_pull_request → get_check_runs → merge_pull_request (squash)
```
