# je-dict-1 command catalog

Every maintained script, grouped by job. CLAUDE.md holds only the essentials;
this file is the reference. Run everything from the repository root.

## Search and alternate spellings

```bash
python3 build/search_probe.py 身体 取扱い けん制            # What the real search form finds for each query (search.js under Node)
python3 build/search_probe.py --expect 身体=00784          # Exit 1 unless the entry is in the top three results
python3 build/search_probe.py --tsv spellings.tsv          # A TSV with surface and entry_id columns: which rows are not reached
python3 build/search_probe.py --ledger                     # Every spelling ezFurigana matched to an entry (all must be reached)
python3 build/alternate_forms.py add 00784_karada 身体      # List another spelling on an entry (--reading for a form read differently)
python3 build/alternate_forms.py add 00593 迚も --search-only   # A rare spelling: found by search, not shown in "Also written"
python3 build/alternate_forms.py hide 00593 迚も            # Mark a listed form search-only (show reverses it)
python3 build/alternate_forms.py add-batch forms.json      # [{"entry_id", "form", "reading"?, "search_only"?}]
python3 build/alternate_forms.py sweep next --n 300        # Next block of entries to read for their spellings (polish mode)
python3 build/alternate_forms.py sweep record --through 00300 --added 41   # Advance the sweep
python3 build/alternate_forms.py sweep status
python3 build/alternate_forms.py remove 00784_karada 身体
python3 build/alternate_forms.py list --ids 00784,00119    # Entries and their listed forms
python3 build/alternate_forms.py check                     # CI gate: every form is valid and is no other entry's headword
python3 -m unittest build.tests.test_search                # The search rules, on a made-up dictionary (needs Node)
```

## Validation, indexes, site

```bash
python3 build/validate.py                          # Validate all entries against schema
python3 build/validate.py --id 01234               # One entry (links and cross-refs checked against the whole dictionary)
python3 build/validate.py --range 10000 10499      # An ID range
python3 build/validate.py --changed-only           # Entries changed vs origin/main (fast)
python3 build/validate.py --changed-only --ratchet # CI gate: register tags, verb transitivity, furigana braces on changed entries (baseline: build/data/ratchet_baseline.json)
python3 build/validate.py --write-ratchet-baseline   # Regenerate the ratchet baseline (only right after a mechanical sweep)
python3 build/validate_tags.py                     # Semantic/POS tag consistency
python3 build/validate_tags.py --check-no-new-unknown   # CI ratchet: no new off-vocabulary semantic tag
python3 build/validate_tags.py --write-unknown-baseline # Regenerate build/data/unknown_semantic_baseline.json
python3 build/check_note_headers.py --summary      # Non-canonical notes headers
python3 build/check_note_headers.py --gate         # CI ratchet: no new non-canonical header
python3 build/check_note_headers.py --write-baseline    # Regenerate build/data/unknown_header_baseline.json
python3 build/check_link_targets.py                # Inline links whose target entry does not exist
python3 build/check_link_baseform.py --gate        # CI ratchet: link target is the entry for its own base form
python3 build/check_link_homophones.py --gate      # CI gate: block-tier kana links need a keep decision; unlinked links stay gone
python3 build/validate_articles.py                 # CI gate: articles/*.json — schema, furigana, link targets, related entries
python3 build/explore_groups.py validate           # CI gate: Explore page tag names and curated groups
make gate                                          # Exactly the CI checks on a PR (tests, validation, ratchet gates); run before every push
python3 build/update_indexes.py                    # entries_index.json, candidate sync, word lookup
python3 build/update_kanji_index.py                # Rebuild kanji JSON; --check-new lists kanji needing IDs
python3 build/build_flat.py                        # Full site build into docs/ (CI does this on merge)
python3 build/build_flat.py --quick                # Incremental site build (local preview)
make index                                         # validate + indexes + kanji JSON + has_audio flags + review queue + brief (the wrap-up step)
python3 build/queue_reviews.py [--dry-run]         # Append this branch's changed entries to reviews/queue.txt (run by make index)
python3 pipeline/update-brief.py                   # Regenerate PROJECT_CONTEXT_BRIEF.md (run by make index)
make build                                         # index + full site build (local preview only)
make test                                          # unit tests (build/tests)
make install-hooks                                 # activate .githooks/pre-commit
make priorities                                    # regenerate polishing/priority/*.txt
python3 pipeline/priority_lane.py next --n 15      # polish: next priority-lane entries (skips polished ≤30 days)
python3 pipeline/priority_lane.py record --priority … --frontier …   # polish wrap-up: ledger + cursor
make metrics-page                                  # regenerate planning/wiki/topics/quality-metrics.md
```

## Mechanical passes (safe, deterministic; --dry-run by default)

```bash
make mechanical IDS=01234,01235                             # The pass after changing entries: normalize_notes, auto_link, harvest_crossrefs (all --apply), validate each
python3 build/auto_link.py --ids 01234,01235 --apply        # Inline links for unambiguous tokens (honours the kana homophone list and the link ledger)
python3 build/auto_link.py --range 20000 20499 --report     # Dry-run statistics for a block
python3 build/review_links.py --apply-decisions --ids 01234 # Strip links the ledger says to unlink, then re-link the entry
python3 build/link_articles.py --ids keigo --apply          # Inline links in article bodies (auto_link.py rules); --list reviews them, --unlinked lists bare words, --strip re-links from scratch
python3 build/harvest_crossrefs.py --ids 01234 --apply      # Cross-references from SIMILAR/RELATED bullets
python3 build/normalize_notes.py --ids 01234 --apply        # Canonical headers, '- ' bullets
python3 build/normalize_pos.py --range 1 30999 --apply      # Canonical part_of_speech display strings
python3 build/backfill_register.py --range 1 30999 --apply  # politeness/formality defaults with guards
python3 build/fix_furigana_format.py --range 1 30999 --apply # Safe furigana wrapper repairs
python3 build/add_conjugations.py                            # Conjugation tables for verbs (skips existing)
python3 build/add_adjective_conjugations.py                  # Conjugation tables for i-adjectives
python3 build/check_conjugations.py                          # Re-check all tables (missing, stale, class, examples)
python3 build/check_conjugations.py --llm --n 1000 --budget 1   # Independent model check from the cursor (Claude Haiku; sol fallback)
python3 build/check_conjugations.py --regenerate --ids <ids> # Rewrite named tables from the generators
python3 build/check_conjugations.py --verify <id> --note "…" # Record a flagged table as checked and correct
```

## Detectors (read-only review queues)

```bash
python3 build/check_link_newcomers.py --since 2026-09-01 --json  # Links whose word gained a homograph
# judged pairs (kept links) go in build/data/link_newcomer_judgments.json; kanji surfaces that exclude a competitor are cleared automatically
python3 build/check_link_homophones.py                  # Kana-base links by tier (unique / verify / block / unscreened)
python3 build/check_link_homophones.py --unscreened     # Kana bases the curated list does not know yet
python3 build/check_link_homophones.py --json --tier verify --sample 60   # Occurrence queue for review_links.py
python3 build/check_link_homophones.py --retier --write # Re-derive tiers from reviews/link_decisions.jsonl
python3 build/check_link_homophones.py --json --kanji-base --sample 40    # Hand links きて→来る (kana surface, kanji base)
python3 build/review_links.py --screen --budget 1.00    # Model screen of unscreened kana bases -> build/data/kana_link_homophones.json
python3 build/review_links.py --ids 01234,01235 --skip-decided --budget 0.10   # Model check of an entry's kana links in context (self-check)
python3 build/review_links.py --tier verify --sample 60 --budget 2.00     # Sweep: occurrences of ambiguous bases
python3 build/review_links.py --ledger-from reviews/links/review_<stamp>.jsonl   # keep lines for model-confirmed links
python3 build/check_stale_noentry.py --summary          # noentry markers whose word now has an entry
python3 build/check_stale_noentry.py --class A1 A2 --json   # The mechanical classes
python3 build/check_furigana_format.py --summary        # Malformed furigana wrappers
python3 build/check_artifacts.py --summary              # Batch-creation artifacts
python3 build/check_tag_drift.py --summary              # sole-general, off-vocabulary, semantic mismatch
python3 build/check_example_headword.py --summary       # Noun examples that never contain the headword
python3 build/check_consistency.py                      # Note structure, transitivity, example counts
python3 build/check_semantic_clusters.py --summary      # Transitivity/antonym/keigo cluster completeness
python3 build/find_missing_furigana.py                  # Kanji lacking furigana (JSON)
python3 build/verify_furigana.py 01234                  # One entry's furigana coverage
python3 build/find_missing_transitivity.py              # Verbs missing transitivity
python3 build/find_merge_candidates.py --asymmetry-only # One-way cross-references
python3 build/score_note_quality.py --summary           # Note score distribution; --rubric prints the rubric
python3 build/report.py                                 # Health dashboard
```

## Entry creation helpers

```bash
python3 build/get_next_id.py                                    # Next free ID (run before EACH new entry)
python3 build/check_duplicate.py "word" "reading"               # Duplicate check (add --skip-candidates when creating from the queue)
python3 build/check_duplicate.py --batch 'w1:r1' 'w2:r2'        # Bulk probe
python3 build/get_entry_path.py <id> <romaji>                   # File path for an entry
python3 build/get_timestamp.py                                  # UTC timestamp for metadata
python3 build/manage_candidates.py add "word" "reading" "gloss; seen in entry NNNNN"
python3 build/manage_candidates.py add-batch proposed.json      # Many, duplicate-checked
python3 build/manage_candidates.py remove C00123
python3 build/manage_candidates.py sync                         # Drop candidates that now exist
python3 build/manage_candidates.py stats
python3 build/brainstorm_candidates.py next > b.json         # Brainstorm batch: 20 seed headwords, one semantic field, or one recorded gap
python3 build/brainstorm_candidates.py gaps                   # Kinds of word the dictionary lacks (gap seeds) and their rounds left
python3 build/brainstorm_candidates.py add-gap ID "what is missing" --examples 語,語 --rounds 3   # Record a new gap to brainstorm from
python3 build/brainstorm_candidates.py ask b.json --out m.json --budget 0.40   # Proposals from two independent models
python3 build/brainstorm_candidates.py filter own.json m.json --out new.json  # Merge, drop existing/rejected, flag variants
python3 build/brainstorm_candidates.py record b.json verdicts.json            # Log verdicts, advance the lens cursor
python3 build/ezfurigana_lookups.py ingest report.tsv        # File an ezFurigana lookup report under external/ezfurigana/received/
python3 build/ezfurigana_lookups.py pending --n 150 > ez.json   # Report rows still to vet (drops entries, candidates, decided rows)
python3 build/ezfurigana_lookups.py record verdicts.json      # Log a verdict for every vetted row; a `variant` is also made findable by search
python3 build/ezfurigana_lookups.py spellings                 # Alternate-spelling rows still to vet (each: does search already reach the entry?)
python3 build/ezfurigana_lookups.py variants --store          # Add every accepted variant that search cannot find to its entry's alternate_forms
python3 build/ezfurigana_lookups.py stats                     # Rows and verdicts by category
python3 build/ezfurigana_lookups.py queue --n 40              # Queued ezFurigana candidates, most looked-up first
python3 build/ezfurigana_lookups.py variants                  # Report rows that are forms of existing entries (TSV)
python3 build/retire_entry.py retire OLD_ID --to NEW_ID --reason "..."   # Delete an entry; old URL redirects (curator decision)
python3 build/retire_entry.py rename OLD_ID NEW_ID --reason "..."        # New romaji, same number; old URL redirects
```

## External review (OPENROUTER_API_KEY, or the Claude subscription for claude: models)

A model id `claude:<model>` (`claude:opus`, `claude:haiku`) runs headless Claude on the
subscription instead of OpenRouter (`build/claude_backend.py`): no money, a guard that stops
the calls before the plan's usage windows pass the limits in `pipeline/routine-config.json`
(`claude`), and a `CLAUDE_USAGE` line at the end. Since 2026-10-25 the kana-link review uses
`claude:opus` and the conjugation model check `claude:haiku` by default, each falling back to
`openai/gpt-6.1-sol` when Claude is unavailable.

```bash
python3 build/review_accuracy.py --range 5800 5900 --budget 1.00   # gloss, translation, tags, notes
python3 build/review_accuracy.py --range 5800 5900 --budget 1.00 --second claude:opus   # sweep: sol, then Opus on the same entries
python3 build/review_accuracy.py --ids 05907 --budget 0.40         # self-check of specific entries
python3 build/review_accuracy.py --ids 05907 --dimensions notes --dry-run
python3 build/review_accuracy.py --report
python3 build/review_accuracy.py --show --range 5800 5900      # stored issues to adjudicate; STALE = entry changed since review, re-run
python3 build/review_transitivity.py --all-missing --budget 1.00   # transitivity proposals for untagged verbs
python3 build/review_runner.py --pass screening --range 1 100      # furigana screener (manual use only; 2% precision)
python3 build/review_runner.py --pass deep --ids 00123 --max-minutes 20   # deep furigana pass (manual; drops a model slower than 90s/call, stops at the time limit)
```

## Example audio (requires OPENROUTER_API_KEY; AUDIO_WORKFLOW.md)

```bash
make audio-deps                                        # fugashi + unidic-lite (MeCab), lameenc, miniaudio
python3 build/audio_pipeline.py status                 # coverage by tier, stale, undetermined, needs-human, store use
python3 build/audio_pipeline.py plan --budget 2.30     # choose examples in priority order → audio_work/plan.json
python3 build/audio_pipeline.py run --workers 12       # generate → check → regenerate; stage accepted MP3s in audio_work/
python3 build/audio_pipeline.py publish                # push MP3s to the audio repository, then write audio/manifest/ and has_audio
python3 build/sync_audio_flags.py [--check]            # set examples' has_audio from audio/manifest/ (also run by make index)
python3 build/audio_pipeline.py testset --voice Aoede  # voice pilot on the 100-sentence test set
python3 build/audio_pipeline.py undetermined --reason bare-kanji malformed   # examples whose reading is not determined
python3 build/audio_regression.py                      # the 163 regression clips; required before any workflow change
python3 build/audio_pipeline.py verify                 # wait until GitHub Pages serves the new recordings
python3 build/audio_maintenance.py due                 # maintenance due; exit 2 = production blocked (regression/pilot)
python3 build/audio_maintenance.py check-models        # configured model IDs alive; new TTS/audio models
python3 build/audio_maintenance.py drift               # first-pass rate and cost of recent runs vs baseline
python3 build/audio_maintenance.py spotcheck --n 30    # listening page for Tom (published by the next publish)
python3 build/audio_maintenance.py import-ratings audio/spotchecks/*.json   # Tom's ratings → regression suite
python3 build/audio_maintenance.py reaudit --sample 100 --budget 0.40       # re-check existing recordings
python3 build/audio_needs_human_triage.py [--summary]  # examples left for a human, most consistent mishearing first (systemic-fix)
python3 build/audio_digit_readings.py status|generate|confirm|sample|approve   # readings for examples with digits or Latin letters (§3.1)
python3 build/check_no_binaries.py                     # CI gate: no audio files in je-dict-1
```

## Illustrations (illustrations/; start at illustrations/RESUME.md)

```bash
python3 build/illustrations.py validate             # CI gate: the catalog's and the queue's drawings and entries exist; approvals and blind checks are recorded
python3 build/illustrations.py list [--status drafted]   # Every drawing: status, kind, word, entries
python3 build/illustrations.py show <slug>          # One catalog record in full
python3 build/illustrations.py add <slug> --kind object --word 風鈴 --alt "…" --entries <id> [<id> …]   # New drawing, as drafted
python3 build/illustrations.py status <slug> drafted|published|approved|revise|withdrawn [--note "…"]   # A blind check passed (published), Tom's verdict, or a redraw
python3 build/illustrations.py queue                # What the next illustration cycle works on: redraws first, then queued words
python3 build/illustrations.py queue add 扇子 --entries 04039_sensu --kind object   # Queue a word (also: queue done <word> --slug <slug>, queue skip <word> --reason "…")
python3 build/illustrations.py suggest --n 120      # Noun entries from concrete fields without a drawing: raw material for restocking the queue
```

## Explore page (explore.html; data in explore/, prompts/explore_groups.md)

```bash
python3 build/explore_groups.py status              # Entries in curated groups and still at tag level, tag by tag
python3 build/explore_groups.py next                # The tag to curate next (a tag already begun first, then most basic and core entries left)
python3 build/explore_groups.py worklist weather --limit 700   # A tag's ungrouped entries: id, headword, reading, gloss, tier, POS, cross-references
python3 build/explore_groups.py apply plan.txt      # Write groups from a plan ("tag: …", "== id | ja | en", entry ids); --dry-run
python3 build/explore_groups.py show weather        # A tag's groups with each member's headword and gloss
python3 build/explore_groups.py validate            # CI gate: explore/tags.json and explore/groups/*.json (names, sizes, members exist)
python3 build/explore_data.py --stats               # Places, shards and curated groups the site build would write
python3 build/explore_data.py --out /tmp/site       # Write /tmp/site/explore/ (index.json, s/, w/) without building the site
```

## Routine and pipeline

```bash
python3 pipeline/routine_next.py --explain          # Why the next run would pick a mode
python3 pipeline/routine_next.py --simulate 60      # Mode mix over 60 runs
python3 pipeline/routine_next.py --force-mode polish
python3 pipeline/metrics_snapshot.py --mode polish --changed 16
python3 pipeline/metrics_report.py                  # Regenerate the quality-metrics page
python3 pipeline/update-brief.py                    # Refresh PROJECT_CONTEXT_BRIEF.md
python3 pipeline/absorb_branch.py <branch> --pr N   # Merge a stranded Routine branch with the per-file policy (entries/code merge, indexes keep main, ledgers union)
python3 pipeline/absorb_branch.py --residue <branch> # What a claude/* branch still holds that main lacks (empty = safe to prune)
#   pipeline/absorbed-branches.jsonl records every absorbed branch tip; a recorded branch never reports residue
python3 pipeline/wait.py 60                         # Foreground wait between CI polls (a backgrounded sleep does not wait)
python3 pipeline/run_clock.py start                 # First command of a Routine run: record its start time
python3 pipeline/run_clock.py                       # Elapsed minutes; may another cycle start; wrap up now?
```

## Coverage analysis

```bash
python3 build/audit_semantic_field.py --summary
python3 build/analyze_scenarios.py --summary
python3 build/audit_tiers.py --outliers
make audit-fields / make audit-scenarios / make audit-tiers
```

## Parallel sessions (interactive only)

```bash
python3 build/entry_lock.py lock --range 10000 10499 --session "s1"
python3 build/parallel_coordinator.py branch1 branch2
```
