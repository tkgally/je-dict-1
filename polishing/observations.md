# Long-Term Observations

Append-only log of observations from comprehensive-polish sessions that go beyond the entry currently being polished. The daily wiki-maintenance session harvests this file: it files actionable items into `planning/wiki/`, schedules concrete work, and prunes entries that have been acted on.

## Format

Each session appends a section. Within each section, prefix observations with a tag:

- `[pattern]` — systemic issue across multiple entries (e.g., "many 〜的 entries lack notes on adjective vs adverbial use")
- `[wiki]` or `[wiki:page-name]` — content that belongs in the knowledge base
- `[article]` — possible expository article topic
- `[tooling]` — possible script or tool improvement
- `[skill]` — possible skill update needed
- `[entry]` — a specific entry that needs work beyond what fits a single session

## Template

```
## YYYY-MM-DD — comprehensive polish session NNN (entries XXXXX–YYYYY)
- [pattern] ...
- [wiki:topic-name] ...
- [article] ...
- [tooling] ...
```

---

_(All observations through 2026-06-09 session 050 and accuracy-review session 001 have been harvested by the wiki maintenance session of 2026-06-09. Session 045: semantic tag drift in 05784–05804 range; 05747_kirisuteru body-part tag filed to Entry Follow-ups. Session 049: tag drift in 05891–05915; 08116_rokku missing lock sense filed to Entry Follow-ups. Session 050: tag drift in 05936–05953; 空前絶後/史上初/悪事 filed to Entry Follow-ups and added as candidates C21844/C21845/C21846. Accuracy-review session 001: formality over-tagging in early entries added as Cleanup Backlog P17; semantic over-application patterns noted in P11 update.)_

_(2026-06-10 wiki (Routine v2) harvest: processed all observations from the four 2026-06-10 Routine runs — polish session 007, accuracy-review session 002, and the routine v2 polish/new-entries/systemic-fix sessions. Filed: Cleanup Backlog P11 update (05970–05990 medical/aviation clusters + 00201–00450 low-ID fixes), P17 update (formality to 00450), new P18 ('descriptive' catch-all), P4 notes-level sub-pattern (06xxx compound verbs + detector gap); Tooling Backlog items 11 (validate.py inline-link gate), 12 (review_runner deep-range scoping), 13 (review_runner response-parsing robustness); Entry Follow-ups (01385/02485 気持ち duplicate, 〜込む/掛かる morpheme gaps); deepened topics/schema-tag-reliability.md (undefined-tag-semantics: `descriptive` + `body-internal`; empirical flag precision); created topics/quality-metrics.md. The review-queue-convergence `[pattern]` is fully reflected in topics/quality-metrics.md (finding #5 + implications) and in topics/content-pipeline.md (review-queue section); no additional wiki page needed.)_

_(2026-06-11 wiki (Routine v2) harvest: processed all observations from the 2026-06-10/11 accuracy-review sessions. Filed: Tooling Backlog item 14 (accuracy-review prompt: valid-tag list + semantically-plausible guidance — addresses `[pattern]` gemini false "invalid tag" claims + `[tooling]` 27.5% false-positive rate + `[tooling]` "too narrow/broad" flagging from sessions 002–003); Entry Follow-ups 06917_zo (wrong formality/semantic tags on sentence-final particle ぞ). All four observations cleared.)_

_(2026-06-11 curator session harvest: acted on the `[tooling]` 37%-flag-rate observation from the 1651–2100 accuracy-review pass. Root cause was the tag-vocabulary drift (17,762 out-of-taxonomy instances), not reviewer noise alone. Fixes: curator tag-policy decision (VALID_SEMANTIC expanded with 30 established tags), review_accuracy.py prompt v3 (no "too narrow/broad" nits, formality flags only on unambiguous contradictions), standing adjudication rule in routine2.md §A, Cleanup Backlog P20 migration item with `check_tag_drift.py --check unknown-semantic` detector. See topics/schema-tag-reliability.md → "The tag-vocabulary contradiction and its resolution".)_

_(2026-06-11 wiki (Routine v2, run 2) harvest: processed 2 observations from the 2026-06-11 routine v2 polish session (entries 06038–06047). `[pattern]` compound verb inline-link gaps → Cleanup Backlog P21 (unlinked 自動詞/他動詞 labels and particles in compound-verb notes). `[tooling]` lint rule for unlinked 自動詞/他動詞 → Tooling Backlog item 15. Both items cleared.)_

_(2026-06-12 wiki (Routine v2) harvest: processed 2 observations from the 2026-06-11 routine v2 polish session (entries 06048–06067). `[pattern]` compound/suru-verb object-category semantic tag errors → Cleanup Backlog P11 update 2026-06-12. `[pattern]` general inline-link absence across 06000 cohort → Cleanup Backlog P21 update + compound-verbs.md polishing-findings section. Both items cleared.)_

_(2026-06-12 wiki (Routine v2, run 2) harvest: processed 2 observations from the 2026-06-12 systemic-fix and accuracy-review runs. `[tooling]` UTF-8 replacement characters (U+FFFD) in 246 furigana wrappers → Tooling Backlog item 16. `[tooling]` 54.6% flag rate on 03301–03800 accuracy-review driven by `general`-tag false positives → Tooling Backlog item 17 + documented in topics/quality-metrics.md Finding §8. Both items cleared.)_

_(2026-06-13 wiki harvest: processed 4 observations from the 2026-06-13 accuracy-review and polish sessions. `[tooling]` accuracy-review 03801–04300 `general`-tag noise (50% flag rate, 88% of tag flags = `general` flagged as "too broad") → Tooling Backlog item 17 update + schema-tag-reliability.md new subsection on reverse-direction noise. `[pattern]` `transportation` tag on 06107_junshu → Cleanup Backlog P11 update 2026-06-13. `[pattern]` `general`-instead-of-specific on 06101_hakumai/06106_katsuo → same P11 update. `[entry]` 06109_karorii needs inline links → Entry Follow-ups. All four observations cleared.)_

_(2026-06-15 wiki (Routine v2) harvest: processed the orphaned 4301-4800 accuracy-review `[tooling]` note plus all observations from the 2026-06-14 routine polish session 004 and the two 2026-06-15 routine polish runs — 15 observations total. Filed:
- **Cleanup Backlog P11 update 2026-06-15**: frontier tag errors (06129 geography/work→business, 06130 action→money; 06139 body-part→movement, 06140 occupation→proverb, 06142 communication/furniture→proverb) + the 05000–05300 pocket of genuine wrong tags (26 fixed: 柱, 箪笥, ベランダ/わさび, コック/ウェイター, mimetic adverbs).
- **Cleanup Backlog P17 update 2026-06-15**: `formal` over-applied to everyday 06xxx compound action verbs (06135 突き飛ばす, 06136 投げ捨てる contradicting their own "Neutral" REGISTER notes) + the 05000–05300 register pocket (茶漬け honorific, 羊羹 formal); mechanically-detectable slice = tag contradicts REGISTER note.
- **Cleanup Backlog P21 update 2026-06-15**: zero inline links across the 06129–06149 frontier cohorts + new **hiragana-base-form** orthography sub-pattern (claude-opus-4-6 entries use `→さかな` instead of `→魚`; cosmetic, links resolve).
- **Tooling Backlog item 17 update 2026-06-15**: `general`-noise confirmed continuous across 03301–05482 (4301-4800 44% / 4983-5482 ~120 flags); genuine-error rate ~4–8%.
- **Tooling Backlog new item 18**: check_example_headword.py false-positive reduction (skip U+FFFD, strip ～/〜 prefix, accept katakana-of-reading).
- **Tooling Backlog new item 19**: stale-`noentry` inline-link detector (00012_batsu→27329, 05528/05530→28923/28925 are stale; deterministic self-healing scan against word_id_lookup.json).
- **Tooling Backlog new item 20**: notes-priority ranking staleness filter (exclude recently-modified / structurally-adequate notes; 5 of 7 priority-lane entries were no-ops).
- **Entry Follow-ups**: 06131_toiawase noun-headword-vs-verb-lemma restructure.
- **Cleared as already RESOLVED**: the two U+FFFD mojibake `[tooling]`/`[entry]` observations (05528/05530 + the dictionary-wide 244-entry note) — Tooling Backlog item 16 shipped 2026-06-15 (`build/check_mojibake.py` + a sweep to zero U+FFFD + a validate.py guard); confirmed 0 remaining this session.
All 15 observations cleared.)_

_(2026-06-16 wiki (Routine v2) harvest: processed the 3 observations from the 2026-06-15 routine polish/accuracy-review runs. Filed: **Cleanup Backlog P11 update 2026-06-16** (in-list-but-wrong-category tag drift across 0552x–0570x: yojijukugo→furniture/leisure, 〜的/〜性→time-general/education, concrete nouns 天秤/苦楽/頷く mis-tagged — needs accuracy-review `tags` pass, not the P20 unknown-semantic detector, since the tags are in-list); **Cleanup Backlog P21 update 2026-06-16** (06143–06149 yojijukugo cohort, e.g. 06143_oninikanabou, zero inline links — same pre-inline-link creation batch as the 06137–06149 cohort already noted); **Tooling Backlog item 17 update 2026-06-16** (accuracy-review tags noise confirmed continuous up to 05703: 5521–5703 ran 39% flagged, mostly in-list narrowness nits — fifth consecutive sweep with the same profile). All 3 observations cleared.)_

_(2026-06-17 wiki (Routine v2) harvest: processed all 9 observations from the 2026-06-16 routine polish / accuracy-review / systemic-fix runs. Filed:
- **Cleanup Backlog P11 update 2026-06-17**: the heavy semantic tag-drift across the 5700–6340 block — ~50 wrong/out-of-taxonomy concrete-domain tags in 5700–6100 (incl. missing `onomatopoeia` and invalid `payment`/`body`/`death`) and ~30% garbage tags in 6140–6340 (61 fixed in one accuracy-review run; 朱肉→animal-mammal, proverbs→clothing/animal-insect). Recommends a semantic-tag-vs-headword detector.
- **Cleanup Backlog P9 update 2026-06-17**: new no-pipe brace-span + stray-trailing-brace sub-pattern (06147_jiboujiki `{やけになる}`, `{投|な}げやりになる}`), likely across the 06140s yojijukugo batch.
- **Cleanup Backlog P21 update 2026-06-17**: partial backfill progress — 06147–06150 inline-linked, 06151+ pending.
- **Tooling Backlog item 6 update**: proverb/yojijukugo-lacking-`proverb`/`idiom` as a high-precision drift signal for `check_tag_drift.py`'s semantic-mismatch heuristic.
- **Tooling Backlog item 8 enhancement**: extend `check_furigana_format.py` to flag no-pipe `{...}` spans and unbalanced braces (the shipped regex requires a pipe and misses them).
- **Tooling Backlog item 17 update 2026-06-17**: sixth confirmation of the in-list-narrowness `tags` noise family (5704–6139, 31% flagged).
- **Tooling Backlog item 20 update 2026-06-17 (structured-field blind spot)**: notes-quality scorer ranks comprehensive particle/function entries (が/は/ぐらい) as "worst notes" because it only measures the `notes` string and ignores structured fields.
- **Tooling Backlog new item 21**: chunk review_runner/screening into ~50–100-ID sub-ranges (two timeout truncations this week: 118-ID self-check and 6140–6650 screen).
- **Entry Follow-ups**: stale `noentry` links 05803 創業者→29027 and 05720 ぼりぼり→28996.
All 9 observations cleared.)_

_(2026-06-18 wiki (Routine v2) harvest: processed all observations from the 2026-06-17 routine polish / new-entries / accuracy-review / systemic-fix runs and the 2026-06-18 new-entries run. Filed:
- **Cleanup Backlog P11 update 2026-06-18**: the wrong-category tag residue quantified above the 5700–6340 block — 6341–6540 (~50 single-sole-wrong tags, 50 applied) and 6541–6840 (104/300 wrong-category tags applied); recommends a proactive accuracy-review `tags` sweep of 6157–~7500 ahead of the polish frontier.
- **Cleanup Backlog P13 update 2026-06-18**: the recurring `general`→clearly-correct-specific suggestions (~51+28 across the two sweeps) recorded as a **curator policy question** (lazy-default `general` on single-domain nouns vs. the current reject-all-narrowness policy); no Routine action until policy is set.
- **Cleanup Backlog P17 update 2026-06-18**: slang/colloquial neologisms (陰キャ/陽キャ/リア充/コミュ障) mis-tagged `formality: formal` — the inverse of the early-entry over-tag; mechanically detectable as gloss-slang-marker vs `formal`.
- **Cleanup Backlog P21 update 2026-06-18**: 06154–06160 zero-inline-link frontier (examples linked per-entry, notes glossaries still pending; 06156 modified 2026-06-16 yet unlinked).
- **Tooling Backlog item 17 update 2026-06-18**: the `tags` signal/noise flips on un-polished ranges (51.2% apply runs 61–77) — fix still worth shipping to keep a proactive sweep high-precision.
- **Tooling Backlog item 20 update 2026-06-18**: third/fourth confirmation of the particle/function no-op recurrence (7/8 and 3/4 clean); recommends excluding the closed particle set from the notes ranking.
- **Tooling Backlog item 21 update 2026-06-18**: third screener truncation, now hitting the §4 self-check (24/51); batch into ~25-ID sub-ranges.
- **Tooling Backlog new item 22**: particle structured-field furigana-completeness sweep (00484_も had unwrapped 数量/一 in `fixed_patterns`/`notes`).
- **Tooling Backlog new item 23**: candidate-pool pre-filter rejecting numeral+counter / single-suffix / proper-noun junk.
- **Open Issues → Candidate list quality**: rewritten with the quantified <10%-signal finding and the new-entries throughput impact.
- **Already filed (no new action)**: the `by_reading` homophone-false-match caveat is already documented in Cleanup P2 update 2026-06-17; the 28 lazy-default `general` observation folded into the P13 policy question above.
- **Activity H (metrics trend)**: refreshed `topics/quality-metrics.md` to 77 runs / 3,863 flags (tags apply 51.2% runs 61–77, queue −3,980 from peak).
All observations cleared.)_

_(2026-06-18 wiki (Routine v2, second run) harvest: processed the 4 observations from the 2026-06-18 routine accuracy-review / polish / new-entries runs. Filed:
- **Cleanup Backlog P11 update 2026-06-18 (second)**: tag contamination extends to 6925 (concrete-topic tags on unrelated words; 30 fixes applied 6840–6925) — confirmed dense band 6157–6925.
- **Cleanup Backlog P17 update 2026-06-18 (second)**: casual sentence-final particles/fillers/idioms (ぞ/なんて/やっぱ/よね/かしら/っていう/えーと) mis-tagged `formality: formal` — same gloss/notes-slang-marker-vs-`formal` detector slice as the slang-neologism sub-family.
- **Cleanup Backlog P21 update 2026-06-18 (second)**: the 06169–06176 〜的 cluster created Jan-2026 with zero inline links (examples + notes); working hypothesis that most 06000–07000 entries need full tier-1 inline linking as the frontier climbs the Jan-2026 band.
- **Tooling Backlog item 20 update 2026-06-18 (scorer-bug root cause)**: `score_note_quality.py` `has_bare_kanji` counts inline-link baseforms as un-furiganaed kanji (entries with links in notes score furigana=0) and the `required_sections` matcher misses valid headers — systematically depressing fully-polished entries' scores. The concrete bug behind the recurring notes-priority no-ops; strip ⟦…⟧ link baseforms before the bare-kanji check.
- **Tooling Backlog item 23 update 2026-06-18**: two more candidate-junk families (non-lexical compound fragments 倍率差/機成り/些道; decomposable/ad-hoc phrases 給水槽/排水処理/あらかじめ準備する/用につき) — reconfirms <10% signal and the new-entries throughput hit (13 curated rather than padded). The candidate-quality finding itself was already filed (item 23 + Open Issues, 2026-06-18); this is reinforcement only.
All 4 observations cleared.)_

_(2026-06-19 wiki (Routine v2) harvest: processed all observations from the 2026-06-18 accuracy-review session 007 and the three 2026-06-19 routine polish / systemic-fix runs. Filed:
- **Cleanup Backlog P21 update 2026-06-19**: 06177–06189 frontier blocks (onomatopoeia adverbs + tech loanwords + Jan-2026 batch) have zero inline-link coverage in examples *and* notes despite some recent `modified` timestamps — gap not self-healing through ordinary polishing; dedicated ~06150–07000 inline-link sweep recommendation restated (still gated on Tooling item 15 detector).
- **Tooling Backlog item 13 update 2026-06-19**: `review_runner.py --pass deep` aborted after the first entry (06930) with exit 0, no result files, no error — silent-drop failure escalated to an aborted pass; per-entry try/except hardening would fix it.
- **Tooling Backlog item 21 update 2026-06-19**: measured screening rate ~10 entries/min (gemini-2.5-flash) ⇒ size furigana-screening ranges to ~200 IDs/run.
- **Tooling Backlog new item 24**: non-hiragana-reading lint (deterministic catch for the screener's one true-positive class — Latin "uu" in 06952) + the screener's pair-extraction reading-truncation false-positive family (39/40 FP this range, ~2.5% precision; truncation is a `review_runner.py` extraction bug, not a model error).
- **Tooling Backlog new item 25**: cross-reference target-id resolution cluster — (a) `check_artifacts.py --issue missing-target-id` over-counts intentional target-less refs (homophone/contrast display labels for entry-less words; ~96 permanent re-flags); (b) build-time by-reading fallback resolves to the wrong homophone sense (04026 〜着→27655 着 counter), should require a surface match; (c) vestigial `id`-instead-of-`target_id` field (26 promoted this run, 4 stale pre-renumber) + entry-creation may still emit `id`.
- **[skill] recommendation (session log only)**: check the entry-creation skill/templates for emitting `id` instead of `target_id` on cross-references (knowledge-base session does not modify skills).
- **Tooling Backlog item 20 update 2026-06-19**: a fresh (post-regeneration) priority file still produced all-no-ops on line 57's basic/core content words (01092 億, 02350 良い, 00642 金曜日, 01003 隣, 01006 腕, 02006 ばかり, 02007 まま, 00765 優しい) — reinforces that the `score_note_quality.py` scorer-bug fix, not the ranking filters, is the binding fix.
- **Activity H (metrics trend)**: refreshed `topics/quality-metrics.md` (12 new metrics lines, 77→89 runs).
All observations cleared.)_

_(2026-06-20 wiki (Routine v2) harvest: processed all observations from the 2026-06-19 routine polish session 006 and the two 2026-06-20 routine polish / systemic-fix runs. Filed:
- **Cleanup Backlog P21 update 2026-06-20**: the zero-inline-link frontier band is now confirmed **unbroken from ~06150 (idiom cohort) through 06209** — 06190–06196 (nouns/proverbs) and 06204–06209 (general nouns 車掌/序文/付録/栄養素/炭水化物/太陽光) both had zero `⟦...⟧` links in examples *and* notes despite being schema-valid + furigana-complete; both runs hand-linked their frontier entries. The same session's priority/notes lane ran 6/6 no-op, so the notes ranking is pointing away from the real frontier deficit (inline-link coverage). Dedicated ~06150–07000 inline-link-sweep recommendation restated.
- **Cleanup Backlog P9 update 2026-06-20**: the 06xxx Jan-2026 creation batch carries cosmetic o-prefix-inside + pure-kana wrappers (detector dict-wide: o-go-prefix=228, pure-kana=888) plus a previously-unlisted **empty-reading `{X|}` degenerate** (kanji left, nothing after the pipe). The o-prefix/pure-kana sub-patterns are detector-caught, so a scoped 06000–06400 mechanical sweep (validated vs. word_id_lookup.json) is a ready systemic-fix candidate; flagged an open tooling question on whether `check_furigana_format.py` catches the empty-reading form (else extend Tooling item 8).
- **Tooling Backlog item 20 update 2026-06-20**: seventh consecutive priority-lane 6/6 no-op (00025/00533/00304/01092/00642/01003), now juxtaposed against the same run's zero-link 06190s/06204–06209 frontier — clearest single-session evidence the notes scorer is anti-correlated with real need; the `score_note_quality.py` scorer-bug fix remains binding.
- **Tooling Backlog item 25 update 2026-06-20**: missing-target-id trajectory quantified across four runs (190→136→96→82); queue hovering near 80, not converging, because the residual ~80 are intentional permanent homophone/contrast pointers — exactly what fix (1) (exclude type=homophone/contrast/labeled no-entry refs) addresses. Already filed; quantitative reinforcement only.
- **Already filed (no new action)**: the [entry] 気持ち duplicate (01385/02485) is already in [Entry Follow-ups](../planning/wiki/ideas/entry-followups.md) (§ "01385_kimochi & 02485_kimochi"); the [tooling] missing-target-id detector-exclusion request is already Tooling item 25(1) + Cleanup P2 update 2026-06-20.
- **Activity A (light sync)**: refreshed the General-tier count on `project/overview.md` (~26,370 of 29,155 total). Activity H (metrics trend) not due — only 8 new metrics lines since the page's 89-run refresh (threshold ≥10).
All observations cleared.)_

_(2026-06-21 wiki (Routine v2) harvest: processed all observations from the 2026-06-20 routine(polish) session and the 2026-06-21 accuracy-review / polish (routine_002) / new-entries (routine_003) runs. Filed:
- **Cleanup Backlog P20 update 2026-06-21**: the headline finding — a **new 7815–8037 creation cohort with 73% (163/223) out-of-taxonomy semantic tags**, a denser and different cohort from the 01490–06925 P11 batch. The 2026-06-21 accuracy-review migrated the 43 error-severity flags; **120 entries still carry invalid tags**. Enumerated the large 1:1-mappable drift families (free-form domain words `career`/`lifestyle`/`place`/`document`/`accommodation`/`commerce`/`accounting`/`employment`/`logistics`/`personnel`; `daily_life`/`daily life`→`daily-life`; `Japanese_cuisine`→drop; `body`→`body-part`, `sleep`/`injury`→`health`). Recommended a systemic-fix sweep over 7815–8037 + the adjacent ~7000–8500 cohort after expanding the migration map.
- **Tooling Backlog item 6 update 2026-06-21**: the migration-map expansion that makes the P20 7000–8500 sweep deterministic (the scalable instrument vs. the per-pass accuracy reviewer).
- **Tooling Backlog new item 26**: embed the valid `formality` enum (formal/neutral/informal/vulgar) + `politeness` enum in `review_accuracy.py`'s tags/register prompt — the formality analogue of the resolved item-14 `VALID_SEMANTIC` gap (reviewer suggested out-of-enum "colloquial" for a formality flag = guaranteed false positive).
- **Cleanup Backlog P21 update 2026-06-21**: the zero-inline-link frontier band now confirmed unbroken ~06150→06214+ (06210–06213 compound verbs + the 06214+ proverb/yojijukugo block, again with recent-but-unlinked `modified` timestamps); 06200–06250 backfill-as-a-block recommendation.
- **Tooling Backlog item 20 update 2026-06-21**: eighth consecutive 6/6 priority-lane no-op (two runs), again juxtaposed against genuine zero-link frontier gaps; scorer-bug fix remains binding, plus a recency/coverage guard in `prioritize_polishing.py`.
- **Tooling Backlog item 23 update 2026-06-21**: two consecutive new-entries runs (2026-06-20, 2026-06-21) skipped the oldest-first junk fallback lane entirely and stayed under target; recommends running `clean_up_candidates_list.md` to purge the pre-March junk (curator side) alongside the pre-filter.
- **Entry Follow-ups**: 00304_nandemo sense 3 ("by all means / at any cost") rests on 何でも alone carrying an adverbial meaning that is dubious standard usage (natural forms are 何が何でも / どうしても) — flagged for a sense-level editorial decision.
- **Reinforcement only (no new action)**: the 2026-06-21 furigana-screener ~0% precision over the structured 7815–8037 range is the documented known-noise family (calibration_report + Tooling item 24); the candidate-backlog-junk `[pattern]` is the already-filed <10%-signal finding (item 23 + Open Issues).
- **Activity H (metrics trend)**: seventh refresh of `topics/quality-metrics.md` (14 new metrics lines, 89→103 runs / 4,431 adjudicated flags) — range-state thesis held a fourth period (`tags` 49.4% on the densest contamination yet), review queue reached its structural floor (range-bound 15,298–15,436). No metric judged to be moving the wrong way, so no new `[pattern]` observation logged.
All observations cleared.)_

_(2026-06-22 wiki (Routine v2) harvest: processed all observations from the 2026-06-21 accuracy-review (8038–8237) / polish runs and the 2026-06-22 accuracy-review furigana phase (8238–8458). Filed:
- **Cleanup Backlog P21 update 2026-06-22**: zero-inline-link frontier band extends through ~06222–06230 (with `・` nakaguro bullets in notes, the older bullet convention) — band now unbroken ~06150→06230; dedicated ~06150–07000 inline-link sweep recommendation stands.
- **Tooling Backlog item 20 update 2026-06-22 (ninth confirmation)**: two 6/6 and 12/12 priority-lane no-op runs, plus the concrete header strings behind scorer-bug #2 — `score_note_quality.py`'s `required_sections` matcher misses descriptive headers (TWO MEANINGS / FORMS / DEGREES OF LIKING / PATTERN 1/2/3), scoring complete adjective/particle/noun notes at 50–58 (00025/00533/02355/00765/02006/02007); broaden `find_sections` variant matching.
- **Tooling Backlog item 21 update 2026-06-22 (fourth truncation)**: review_runner screening over 8238–8838 (601 IDs) SIGKILLed at 221/601 (~6 s/entry); cursor advanced only to 8459, no work lost; reconfirms the ~200-IDs-per-furigana-screen sizing.
- **Tooling Backlog item 24 update 2026-06-22**: (a) the pair-extraction truncation false-positive family reached 100% (all 30 flags FP over 8238–8458; e.g. 昇格→しょ, 視聴率→しちょうり; some show stray `)` for `}`) — send fields untruncated; (b) NEW true-positive class the LLM screener *misses* — furigana *grouping* errors ({全部食|ぜんぶた}, {メガ盛|も}) — a deterministic multi-token/leading-kana-orphan detector would catch them.
- **Already filed (no new action)**: the P20 88% 8038–8237 cohort finding is already in [Cleanup Backlog](../planning/wiki/ideas/cleanup-backlog.md) → P20 update 2026-06-21; the check_artifacts missing-target-id convergence + RESOLVED status is already in Cleanup P2 (RESOLVED) and is now reflected in Tooling item 25 (fix (1) IMPLEMENTED) and `backlog-queue.json` (`artifact-missing-target-id: resolved`); the review_accuracy `tags`-dimension reliability/hallucination caveat is covered by the existing dimension-precision findings (Tooling item 17 / quality-metrics).
- **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (110 total) since the page's last refresh at 103 runs (threshold ≥10).
All observations cleared.)_

_(2026-06-23 wiki (Routine v2) harvest: processed all observations from the 2026-06-22 routine polish / systemic-fix runs and the 2026-06-23 accuracy-review (8633–9239) / polish runs. Filed:
- **Cleanup Backlog P21 update 2026-06-23**: zero-inline-link frontier band extended through 06246 (06231–06236 nouns + 06241–06244 〜的 na-adjectives + 06245–06246 four-char idioms, all zero `⟦...⟧` in examples and notes), now unbroken ~06150→06246; bulk 06000+ inline-link sweep recommendation stands (gated on Tooling item 15).
- **Cleanup Backlog P9 update 2026-06-23**: 06231 frontier instance carrying kana-inside-kanji-group (`{お吸|す}い{物|もの}`, o-prefix-inside) + nested braces (`{とん{汁|じる}}`), both detector-caught → reconfirms the scoped 06000–06400 mechanical wrapper sweep.
- **Cleanup Backlog P20 update 2026-06-23**: dict-wide unknown-semantic now 8,698 flags (8459–8632 ~55% off-list); the 8633–9239 long tail (496 tags/323 entries) has no 1:1 map, so the run applied 102 safe migrations + escalated 394 judgment-dependent tags to curator (635 →curator this window total). Recommends a dedicated curated-migration systemic-fix/curator pass + promoting unknown-semantic to a CI error.
- **Tooling Backlog item 20 update 2026-06-23 (tenth/eleventh confirmation)**: 2026-06-22 (6/6) and 2026-06-23 (8/8) priority-lane all-no-op; regeneration proven not to help (file regenerated 06-22, same basic/function words re-top 06-23) — the `score_note_quality.py` scorer-bug fix is the binding fix, not ranking freshness.
- **Tooling Backlog item 21 update 2026-06-23 (fifth truncation)**: 8459–8632 furigana screen killed at 174/500 by the 20-min wrapper (~7 s/entry); reconfirms ~200-ID sizing.
- **Tooling Backlog item 24 update 2026-06-23**: 22/174 screen flags over 8459–8632 all FP except one real お-prefix case (08474) — the screener's whole net value on a polished range was a single deterministic-detectable hit.
- **Tooling Backlog new item 27**: promote unknown-semantic from a `validate_tags.py` warning to a CI error/gate (8,698 dict-wide flags; accuracy-review cannot outpace new-entry inflow). Sequenced after the curated-migration P20 drain.
- **Tooling Backlog new item 28**: systemic-fix selector should skip scope-0 standing checks (`tag-conjugation-no-verb-pos`, `proverb-idiom-mismatch` sit atop the queue with 0 scope; the 2026-06-22 systemic-fix run had to hand-cascade) — give standing checks a skipped status or sort open items by `scope_estimate>0` before priority.
- **Entry Follow-ups**: 00642_kinyoubi (Friday) has no `cross_references` to the other six weekday entries — recommended a six-way thematic-cluster back-link pass (Cleanup P3).
- **Activity H (metrics trend) — eighth refresh** of `topics/quality-metrics.md` (15 new metrics lines, 103→118 runs / ~5,520 adjudicated flags). Headline: **the first large curator-escalation event** — runs 104–118 escalated 635 tag flags (240 + 394) on the unknown-semantic long tail that has no 1:1 map; apply-among-decided stayed ~90% on the un-polished 7815–9239 cohort, but the dimension's disposition is shifting from "fix" to "triage". Review queue dipped to a new low of 15,024. The escalation backlog is the metric to watch; it is already captured as Cleanup P20 + Tooling item 27 (so no separate `[pattern]` observation logged — it is being acted on, not deferred).
All observations cleared.)_

_(2026-06-24 wiki (Routine v2) harvest: processed all unharvested observations from the 2026-06-23 routine_005 / frontier-6250 polish runs, the 2026-06-23 accuracy-review (9240–9456), and the 2026-06-24 new-entries (29443–29462) run. Filed:
- **Cleanup Backlog P20 update 2026-06-24**: the free-form pre-March general-tier tag cohort continues unbroken into **9240–9456** (~121/217 = 56% out-of-list; 35 error-flags migrated this run, ~86 residual — location×11, behavior×10, urban×5, …); dict-wide ~8,698 flags, per-range accuracy-review can't drain it — reinforces the dictionary-wide check_tag_drift sweep + Tooling item 27 CI gate. Mirrored in `backlog-queue.json` (`unknown-semantic-tags` notes).
- **Cleanup Backlog new Priority 22** + **Tooling Backlog new item 29** + **backlog-queue.json `part_of_speech-normalize` (batch_ready:false, needs-detector)**: the free-text `part_of_speech` display field is inconsistent dict-wide (`adjective (i-adjective)` 98 vs `i-adjective` 256; four suru-verb spellings) while `tags.pos` is canonical — file a normalizer/detector driven by `tags.pos`, gated on a curator-agreed canonical display map.
- **Tooling Backlog item 20 update 2026-06-24 (twelfth/thirteenth confirmation)**: two 2026-06-23 polish runs ran priority lanes 0/8 and 0/4 no-op on closed basic/core function words; reinforces both the binding `score_note_quality.py` scorer-bug fix and the `prioritize_polishing.py` <30-day recency pre-filter.
- **Tooling Backlog item 24 update 2026-06-24**: the `review_runner.py` pair-extraction truncation FP family reconfirmed on the never-reviewed 9240–9456 (駐輪場→ちゅうり, 分岐点→ぶんきて, 実体経済→じった — ~8 verified, all FP); not range-state-dependent, a pure extraction bug — send reading fields untruncated.
- **Tooling Backlog item 23 update 2026-06-24** + **Open Issues candidate-quality update**: the selector's `seen_in_entry_count` reached **0** (both candidate lanes now exhausted); new junk families (place-name readings mis-glossed as common words 尾張/三重; niche jargon 尾椎/腋窩/網点; coinages 権使/個尊/些道) added to the pre-filter spec; curator restock + `clean_up_candidates_list.md` raised in priority ahead of the next new-entries run.
- **No action (session log only)**: the `[tooling] find_missing_furigana.py correctly flags cited Japanese terms in explanation/notes prose` observation confirmed the tool working as intended (cited terms need furigana too) — no tool change, recorded as a creation-time reminder in the session log.
- **Activity A (light sync)**: refreshed Open Issues candidate count (~1,232) and the candidate-junk family list. **Activity H (metrics trend) not due**: only 6 new `metrics-history.jsonl` lines (124 total) since the page's last refresh at 118 runs (threshold ≥10).
All observations cleared.)_

_(2026-06-25 wiki (Routine v2) harvest: processed all 6 observations from the 2026-06-24 routine polish / new-entries / systemic-fix runs and the 2026-06-25 routine polish run. Filed:
- **Tooling Backlog item 20 update 2026-06-25 (fourteenth/fifteenth confirmation)**: two more priority-lane no-op runs + the new diagnosis that the recency-skip and the scorer bug now *stack* against the lane — the 2026-06-24-generated notes.txt is topped by basic-tier adjectives/particles modified <30 days ago, so §2's 30-day skip thins the eligible set to a handful that are *also* no-ops (だって/低い/遅い/隣). Binding fix unchanged (`score_note_quality.py` scorer-bug pair) + generation-time recency/coverage down-weight in `prioritize_polishing.py`.
- **Tooling Backlog item 28 update 2026-06-24 (second confirmation)**: a 2026-06-24 systemic-fix run again landed on scope-0 `tag-conjugation-no-verb-pos` and flipped it to `resolved` in `backlog-queue.json`; `tag-proverb-idiom-mismatch` (priority 12) remains open/scope-0 and is the next latent no-op. Reinforces the selector skip-scope-0 / mark-guards-resolved fix.
- **Cleanup Backlog P20 update 2026-06-25**: a denser daily-life/errands sub-batch at ~9657–9740 (48/84 = 57% out-of-taxonomy tags: daily_life underscore form + restaurant/delivery/medical/housing/payment/service/lifestyle/real_estate/device/phone), migrated this run; recommends a confirming `check_tag_drift.py --check unknown-semantic` sweep over 9600–9800 (same `unknown-semantic-tags` item; the cohort is themed in contiguous blocks).
- **Entry Follow-ups**: 29452_sarujin 猿人 created with reading さるじん vs standard えんじん (parallel to 原人/旧人/新人); candidate C22059 added the correct reading — curator to reconcile (reading is ID/filename-romaji-affecting, needs sign-off).
- **Tooling Backlog new item 30**: `pipeline/sweep-stranded-prs.py` fails HTTP 403 hitting api.github.com directly under the agent proxy (`get_progress_next_from_main` → `gh_api`); the strand-sweep safety net silently never fires from the Routine env. No-op this run (zero open PRs, confirmed via the §0a MCP rescue check) but would mask a real strand. Fix: route through HTTPS_PROXY/MCP, or at least fail loudly.
- **Activity H (metrics trend) — ninth refresh** of `topics/quality-metrics.md` (14 new metrics lines, 118→132 runs / ~5,726 adjudicated flags). Headline: **the curator-escalation event ended** — runs 119–132 escalated **0** flags (vs 635 in runs 104–118), and the `tags` dimension returned to high precision on the 9240–9800 general-tier free-form cohort (apply-among-decided 119/207 = 57%; tags alone 111/149 = 74.5%). Furigana screening stayed pure noise (1/45). Review queue drained to a new low (~14,915 intraday, settling 14,981). No metric judged to be moving the wrong way, so no new `[pattern]` observation logged.
All 6 observations cleared.)_
_(2026-06-26 wiki (Routine v2) harvest: processed all 12 unharvested observations from the 2026-06-25 accuracy-review (9741–9814) / tooling-fix / new-entries runs and the 2026-06-26 routine polish run (frontier 06275–06281). Filed:
- **Cleanup Backlog P20 — two updates 2026-06-26**: (a) the daily-life/errands free-form tag cohort continues into 9741–9814 (14/70 = 20%, two themed blocks: subscriptions/services 9741–9748 + civil-paperwork 9809–9814, migrated) and a *new* shopping/tech cohort at **9815–9849** (21/35 = 60%, migrated by the new-entries run); recommends a new-entry-skill note since creation kept using off-vocab tags. (b) **enforce-side shipped** — the off-vocab baseline ratchet (`validate_tags.py --check-no-new-unknown` + `unknown_semantic_baseline.json`, now a CI step; live scope re-measured 8,267 instances / 6,759 entries / 1,109 distinct tags) gates *new* drift while leaving the legacy tail to the gradual lane.
- **Cleanup Backlog P21 update 2026-06-26**: the zero-inline-link create-era band reaches the **06271–06281** mimetic/yojijukugo/拝〜-keigo cohort (not just onomatopoeia — 06275–06281 had fully naked examples AND notes); band now confirmed unbroken ~06150→06281; recommends a dedicated ~06275–06600 inline-link sweep.
- **Tooling Backlog item 30 RESOLVED**: strand-sweep + CI-gate routed through MCP (`list_pull_requests`/`get_files`/`update_pull_request`-close + `pull_request_read method=get_check_runs`); both legacy scripts now exit cleanly on the platform-policy 403 instead of crashing. **Latent rescue bug fixed in the same session**: `get_status` (blind to Actions check-runs) → `get_check_runs` across §0a and the prompts. Updated CLAUDE.md + five prompts.
- **Tooling Backlog item 27 PARTIAL**: the inflow gate shipped as the item-30-session baseline ratchet (the correctly-sequenced step-1.5 — new entries can't add off-list tags; the full hard-error flip waits on the curated-migration P20 drain).
- **Tooling Backlog item 21 update 2026-06-26 (sixth truncation)**: a 560-ID furigana screen (9741–10300) timed out at ~74 entries in ~9 min (~7 s/entry) → tighten to ≤~100 IDs/run, or add batching/concurrency.
- **Tooling Backlog item 20 update 2026-06-26 (sixteenth no-op confirmation)**: 5/6 priority-lane entries no-op; the lone non-no-op (00304 何でも) was a *cross-reference* fix the notes scorer doesn't measure — the ranking is measuring the wrong axis. >half no-op → priorities regenerated + cursor reset per §2.
- **Entry Follow-ups**: **29452 猿人 RESOLVED** (reading corrected さるじん→えんじん, file renamed 29452_sarujin→29452_enjin by the new-entries run; drop redundant candidate C22059); **new** 書き替える (C22065) — 替-variant of 08225 書き換える, fold as alternate orthography (don't create a fresh entry).
- **Reinforcement only (no new action)**: the candidate-quality `[pattern]` (non-"seen in entry" tail dominated by transparent compounds / conjugated forms / wrong readings; ~8 safe words/run) is the already-filed <10%-signal finding (Tooling item 23 + Open Issues) — recommends a `clean_up_candidates_list.md` purge, curator side.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (~26,496 of 29,279 total). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (139 total) since the page's last refresh at 132 runs (threshold ≥10).
All 12 observations cleared.)_

_(2026-06-26 wiki (Routine v2, second run) harvest: processed all 5 observations from the two 2026-06-26 routine polish runs (frontier 06282–06287 and session 007 over 06288–06293). Filed:
- **Cleanup Backlog P21 update 2026-06-26 (second)**: the zero-inline-link create-era band reaches the casual/slang & conjunction cohort (06282–06287: とはいえ/とはいうものの/てか/ワンチャン/エモ/界隈) and the cultural-noun + proverb cohort (06288–06300), both with completely naked examples AND notes; band now confirmed unbroken ~06150→06300; concrete next target restated as a dedicated ~06294–06600 inline-link sweep (gated on Tooling item 15).
- **Cleanup Backlog P9 update 2026-06-26** + **Tooling Backlog item 8 enhancement 2026-06-26**: the nested-honorific wrapper `{お{香|こう}}` / `{お{土産|みやげ}}` at 06295/06296 (the `nested` + `o-go-prefix` classes together, likely recurring across the 06200s–06300s お-prefixed batch) has a single provably-safe rewrite `{お{KANJI|reading}}` → `お{KANJI|reading}` — filed as a candidate `--fix` mode for `check_furigana_format.py` (the cleanest auto-fixable P9 sub-pattern).
- **Tooling Backlog item 20 update 2026-06-26 (seventeenth/eighteenth confirmation)**: two more priority/notes lanes ran 5/5 and 8/8 no-op on already-polished basic/core function words; regeneration reproduces the same ordering; one run framed the binding generation-time filter as "skip if note already at structural floor for POS" — the closed-set/structural-adequacy exclusion already filed. Binding fix unchanged (`score_note_quality.py` scorer-bug pair + `prioritize_polishing.py` recency/structural-floor down-weight).
- **Activity H (metrics trend) — tenth refresh** of `topics/quality-metrics.md` (12 new metrics lines, 132→144 runs). Headline: the escalation event stays closed (runs 133–144 escalated **0**), `tags` ran 60.7% apply-among-decided on the 9741–9849 free-form cohort (fix-mode held), furigana screening stayed pure noise (0/54), and the review queue set a new floor at **14,622**. No metric moving the wrong way, so no new `[pattern]` observation logged.
All 5 observations cleared.)_


_(2026-06-28 wiki (Routine v2) harvest: processed all unharvested observations from the 2026-06-27 routine polish / accuracy-review / new-entries / systemic-fix runs (the 2026-06-27 loose bullets), and **swept 6 orphan bullets** that the 2026-06-25 harvest marker recorded as cleared but a prior session left in the file (the two 2026-06-24 tooling notes-priority/scope-0 items, the 09689–09740 daily-life tag pattern, the 29452 猿人 reading entry, and the two 2026-06-25 sweep-403/priority-lane items — all already filed). Filed this run:
- **Cleanup Backlog P20 update 2026-06-28**: the free-form out-of-taxonomy tag cohort reaches the **10400–10700 band** (~50/100 invalid in 10450–10549, batch-created onomatopoeia/adverbs/adjectives with texture-quality/degree-extent/emotion-feeling/etc.), pushing the mapped cohort far above the prior ~9849 ceiling; and the key new diagnostic — a 10550–10715 accuracy-review **migrated 64 but missed ~9** off-vocab tags, proving the reviewer-driven mode leaves residue even in "reviewed" ranges, so the deterministic `check_tag_drift` sweep is still needed there (reinforces the dict-wide sweep + Tooling item 27 CI gate over per-range review).
- **Cleanup Backlog P21 update 2026-06-28**: the zero-inline-link create-era band reaches the heavy **06294–06308** cultural/medical/finance cohort (06294–06300 traditional culture 15–30 lookups/entry, 06298–06303 medical-symptom + finance 30–50 links/entry, much of it `noentry`); band now unbroken ~06150→06308; the new datum is these are the heaviest slices yet, strengthening the dedicated ~06304–06600 sweep case.
- **Cleanup Backlog P17 update 2026-06-28**: a third over-applied-`formal` sub-family — **verb-suru** entries carrying a template-default `formality: formal` contradicting their own register notes/examples (06307 仲直りする, Gemini-flagged at §4 self-check); mechanically-detectable as `formal` tag vs neutral/casual REGISTER note.
- **Cleanup Backlog P13 update 2026-06-28**: the under-specified `general`/`work` tags on the 06298–06303 medical/finance batch are themselves a create-era batch signature (general→health matching sibling 06298, 収益 work→finance); **4/5 applied** as clearly-correct single-domain — a concrete data point for the open curator policy question on `general`→clearly-correct-specific.
- **Tooling Backlog item 8 enhancement 2026-06-28**: two more degenerate wrapper sub-patterns masked as `pure-kana` — **English/Latin-text-after-pipe** (`{ゴマフアザラシ|spotted seal}` at 06561, renders a gloss as ruby, severity=error) and **katakana-only-no-pipe** (`{ビル}`/`{モード}` at 06308, renders literal braces); both detector-cheap and `--fix`-able.
- **Tooling Backlog item 20 update 2026-06-28 (nineteenth/twentieth confirmation)**: two priority/notes lanes ran 6/6 and 5/5 no-op on identical basic/core function words, and the regenerate+reset loop now demonstrably **repeats within a single day** (the 5/5 set matched an earlier same-day run); binding fix unchanged (`score_note_quality.py` scorer-bug pair + `prioritize_polishing.py` recency/structural-floor down-weight).
- **Tooling Backlog item 21 update 2026-06-28 (seventh truncation-class)**: `review_runner.py` screening+deep furigana ~160 entries/~20 min exceeds one run's wall budget on a full ~450-entry directory; same ≤~100–200 IDs/run prescription, or a faster screening model.
- **Reinforcement only (no new action)**: the candidate_words.json corpus-harvest-noise `[pattern]` (transparent compounds / numerals / dubious coinages, ~5 "seen in entry" picks/run) is the already-filed <10%-signal finding (Tooling item 23 + Open Issues); curator restock + `clean_up_candidates_list.md` purge remains the standing recommendation.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (~26,519 of 29,322 total). **Activity H (metrics trend) not due**: only 9 new `metrics-history.jsonl` lines (153 total) since the page's last refresh at 144 runs (threshold ≥10).
All observations cleared.)_

_(2026-06-28 wiki (Routine v2, second run) harvest: processed all 5 unharvested observations from the 2026-06-28 accuracy-review (10716–10947 furigana/tags) and routine polish session 003 (frontier 06309–06315) runs. Filed:
- **Cleanup Backlog P20 update 2026-06-28 (second)**: the free-form out-of-taxonomy tag cohort reaches the **10700–11000 katakana/slang/loanword band** — 10716–10887 (45/67 flags off-vocab: housing-architecture/discourse-connector/food-sweets/shopping-product) + a dense 10905–10934 pocket (a 2026-02 claude-opus-4-6 batch, 25/60 entries: abstract-concept/people-personality/food-*/nature-*/place-description/…), all migrated; cohort now confirmed contiguous through ~10947. Both observing runs recommend a single scoped `check_tag_drift.py --check unknown-semantic` sweep over 10700–11000 (the deterministic sweep also caught that the 10550–10715 accuracy-review *missed* ~9 off-vocab tags in a nominally-reviewed range). Mirrored in `backlog-queue.json` (`unknown-semantic-tags`).
- **Cleanup Backlog P13 update 2026-06-28**: the placeholder-`general`/`science` create-era signature continues at the **06309–06340 frontier** (general→nature/tool "too broad" on 4 concrete nouns — astronomy 06310/06311/06312, stepladder 06315 — rejected as in-list narrowness nits per policy, but the underlying lazy-default is real); another data point for the open 2026-06-18 curator-policy question on `general`→clearly-correct-single-domain, fixable by a curator-led bulk migration not per-entry review.
- **Tooling Backlog item 8 enhancement 2026-06-28**: the detector's `o-go-prefix` *suggestion* assumes a leading お/ご is a separable honorific and mis-rewrites fixed kana words (`{おむつ替|か}` → wrongly `お{むつ替|か}`; correct おむつ{替|か} at 07140) — the flag is valid but the suggested replacement is unreliable for this sub-family and must be hand-verified; an argument against an unguarded `o-go-prefix` `--fix`.
- **Tooling Backlog item 20 — twenty-first confirmation 2026-06-28**: routine polish session 003 hit the identical 5/5 no-op set (だって/まあ/低い/小さい/遅い) a *third* time same-day and chose not to regenerate (advanced the cursor instead) — appended to the existing 2026-06-28 item-20 update.
- **Activity H (metrics trend) — eleventh refresh** of `topics/quality-metrics.md` (16 new metrics lines, 144→160 runs). Headline: `tags` back to high apply-among-decided (191 applied / 60 rejected = 76.1%) on the un-reviewed 10xxx free-form cohort, **zero curator escalations** for a third consecutive refresh, furigana screening pure noise (2/34), review queue set a new floor at **14,572**, OpenRouter ≤$0.52/day. No metric moving the wrong way → no new `[pattern]` logged.
All observations cleared.)_

_(2026-06-29 wiki (Routine v2) harvest: processed all 5 unharvested observations from the 2026-06-29 routine polish / accuracy-review runs (the two loose 2026-06-29 tooling bullets + the 2026-06-29 routine-polish session block). Filed:
- **Cleanup Backlog P21 update 2026-06-29**: the zero-inline-link create-era band reaches the **06323–06328** playground/gardening/car-parts frontier cohort (zero `⟦...⟧` in examples *and* notes); the new datum is the not-self-healing signature reconfirmed on entries with **recent `modified` dates** (06327 剪定 2026-06-25; 06331 ハンドル / 06332 アクセル 2026-06-16, all still fully naked — the late touches were tag/metadata edits, not linking). Band now unbroken ~06150→06328; dedicated ~06320–06600 inline-link sweep recommendation stands.
- **Cleanup Backlog P13 update 2026-06-29**: the placeholder-`general` create-era signature continues into the **06323–06340** playground/gardening/car-parts cluster (concrete single-domain nouns with sole `general`; self-check flagged 06324–06328 `general`-too-broad, rejected as in-list narrowness nits per the standing policy). Third concrete cohort (06298–06340) for the open 2026-06-18 curator-policy question; the efficient fix is a curator-led bulk migration / deliberate systemic-fix P13 pass, not per-entry accuracy-review.
- **Tooling Backlog item 17 update 2026-06-29 (seventh confirmation; now range-independent)**: a 2026-06-29 accuracy-review over **11088–11187** ran 23% flagged, **19/23 = `general`-too-broad in-list nits** (11106 窒素→science, 11107/11108→change, 11161/11102→action); the noise family appears wherever the legitimate `general` fallback tag is used, not just on already-polished low ranges. Reinforces the unshipped fallback-tag-exception + severity-rule prompt fix.
- **Tooling Backlog item 20 update 2026-06-29 (twenty-second/twenty-third confirmation)**: two 2026-06-29 polish runs ran their priority lanes 5/6 and 6/6 no-op on the same closed-tier basic/function set (ない/など/小さい/だって/まあ/低い/遅い/隣/曜日); both restated **scorer-bug #1's mechanism** — the note scorer penalizes inline-link-dense notes (`has_bare_kanji` counts link baseforms as un-furiganaed kanji → links score furigana=0), ranking the most-polished entries at the bottom; one run juxtaposed the no-op lane against the genuine zero-link 06323–06328 frontier gap. Binding fix unchanged (scorer-bug pair + generation-time recency/structural-floor down-weight).
- **Activity H (metrics trend) not due**: only 5 new `metrics-history.jsonl` lines (165 total) since the page's last refresh at 160 runs (threshold ≥10). `backlog-queue.json` needed no edits — all harvested items were incremental updates under existing open entries with unchanged status/batch-readiness.
All 5 observations cleared.)_

_(2026-06-30 wiki (Routine v2) harvest: processed all 8 unharvested observations from the 2026-06-29 accuracy-review/polish runs and the 2026-06-30 systemic-fix/accuracy-review/polish/new-entries runs. Filed:
- **Cleanup Backlog P20 update 2026-06-30**: the free-form/off-vocab semantic-tag cohort reaches the **11300s** (不-/中-/下-/両- compounds) — recurring 1:1-mappable families `quality`→`descriptive`, `position-direction`→`direction`, `people`→`person`, `place`→`geography`, plus one-offs (`information`→`cognition`, `emotion-feeling`→`emotion`, `rank`→`society`, `nature-water`); the 2026-06-30 06:29 accuracy-review migrated the genuine cluster (24 applied / 11 rejected). Recommends folding these into `check_tag_drift.py`'s migration map for a deterministic sweep — same `unknown-semantic-tags` item.
- **Cleanup Backlog P21 update 2026-06-30**: the zero-inline-link create-era band reaches the **06338–06343** four-character-idiom/compound-verb cohort (2026-01-17 batch) — naked Japanese in examples AND notes; band now confirmed unbroken ~06150→06343; concrete next target a ~06338–06500 inline-link sweep.
- **Tooling Backlog item 17 update 2026-06-30 (eighth confirmation; range-independent into the 11000s)**: a 2026-06-29 accuracy-review over **11188–11300** flagged 20/113 entries (~18%), all in-list→in-list `general`/`work`-too-broad narrowness substitutions rejected per §A tag policy (上場 work→finance, メロディ leisure→music, リピーター work→business). Reinforces the unshipped fallback-tag-exception + severity-rule prompt fix.
- **Tooling Backlog item 20 update 2026-06-30 (twenty-fourth/twenty-fifth confirmation)**: two more polish runs (2026-06-29, 2026-06-30) ran their priority/notes lanes effectively all-no-op on recently-modified basic/core entries (痛い/同じ/まで/兄弟/高い …; だって/ひくい/ちいさい …) — 3/4 and 6/6 no-op; restates the scorer-bug pair + a `prioritize_polishing.py` recency down-weight as the binding fix.
- **Tooling Backlog new item 31**: `review_runner.py` (screening) and `review_accuracy.py` can hang indefinitely on a single OpenRouter request and *survive the outer `timeout` wrapper* (child workers in a separate process group) — a 2026-06-30 screening stalled at ~33/500 and needed a SIGKILL by name. Distinct from item 21 (range sizing): the root fix is a per-request HTTP timeout + a hard retry cap in the OpenRouter client.
- **Tooling Backlog item 23 update 2026-06-30 (reinforcement)**: a 2026-06-30 new-entries run created the 12 seen-in-entry candidates (29581–29592, all good) but found the oldest-first fallback pool unusable (derived/inflected forms, compound numbers, proper-noun fragments, OCR/coinage artifacts, mislabeled glosses) — reconfirms the <10%-signal finding; curator `clean_up_candidates_list.md` purge remains the standing rec.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (~26,580 of 29,363 total).
- **Activity H (metrics trend) — twelfth refresh** of `topics/quality-metrics.md` (14 new metrics lines, 160→174 runs).
All 8 observations cleared.)_

_(2026-07-01 wiki (Routine v2) harvest: processed all 4 loose observations from the 2026-06-30 routine_008 polish run and the 2026-07-01 new-entries / accuracy-review / polish runs. Filed:
- **Tooling Backlog item 20 update 2026-07-01 (twenty-sixth no-op confirmation)**: routine_008 priority `notes.txt` lane ran 0/6 and triggered regeneration; same recency-stacking diagnosis (top band modified <30d, §2 30-day skip thins the eligible set to no-ops). Reinforcement of the `prioritize_polishing.py` recency down-weight; no new diagnosis.
- **Tooling Backlog item 23 update 2026-07-01 (reinforcement)**: the oldest non-"seen in entry" candidates (C05xxx–C14xxx block) named as the worst pocket — compositional phrases (図書センター/情報提供者), bare numbers/counters (二通/六歳/四桁), typos, dialect fragments (どういうことや); recommends a scoped `clean_up_candidates_list.md` purge of that block. No new junk family; <10%-signal finding reconfirmed.
- **Cleanup Backlog P11 update 2026-07-01** + **Tooling Backlog item 6 update 2026-07-01**: 06355 どうせ (adverb) carried `furniture` (nonsensical for a function word) + a contradictory `formal`; both fixed on that entry. Filed the cleanup pattern (wrong-category concrete-domain drift reaches function words) to P11 and the new deterministic signal — a physical-object tag on an adverb/particle/conjunction/interjection POS, single tag sufficient, cleaner than `concrete-noun-domain-mismatch` — as a `function-word-concrete-domain` check under item 6.
- **Cleanup Backlog P20 update 2026-07-01**: off-vocab semantic tags cluster densely at 11515–11553 (26/72 entries) — a granular hyphenated tag set (`action-*`/`religion-*`/`quality-*`/`person-occupation`/`location`/`behavior`/…) from a ~Feb-2026 claude-opus-4-6 batch, migrated 1:1 this run; recommends a targeted 11500–12500 `validate_tags.py --check-no-new-unknown` sweep since the tag vocabulary shifts by creation batch.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,600 of 29,403 total as of 2026-07-01). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (181 total) since the page's last refresh at 174 runs (threshold ≥10).
All 4 observations cleared.)_

_(2026-07-02 wiki (Routine v2) harvest: processed all 3 unharvested observations from the 2026-07-01 routine polish session 006 and the 2026-07-02 polish run. Filed:
- **Tooling Backlog item 20 update 2026-07-02 (twenty-seventh/twenty-eighth confirmation — the sharpest scorer-not-recency evidence)**: session 006's priority lane processed the first 6 *eligible* entries past the §2 30-day skip (03423 だって, 03728 まあ, 02947 低い, 00025 小さい, 00533 遅い, 03877 曜日) and found all 6 already fully polished yet scored 30–70 — so the note scorer yields false positives on well-structured basic/core notes *independent of recency* (it scores structured FORMS/COLLOCATIONS/CONTRAST blocks + inline-link-dense notes low). New recommendation folded into item 20: add a **"structured-note credit"** (recognize ・-bulleted forms/collocation blocks and inline links as quality signal). One run advanced the cursor without regenerating (deterministic scorer → identical ordering); the 2026-07-02 run regenerated + reset. Binding fix still the scorer-bug pair + the new structured-note credit + `prioritize_polishing.py` recency/structural-floor down-weight.
- **Cleanup Backlog P11 update 2026-07-02**: an 11573–11646 accuracy-review ran 5/14 genuine tag flags (≈36%) — in-list-but-wrong-category drift on abstract/loanword nouns (トレード/作画→`leisure`, 入浴→`consumption`), invisible to P20/`concrete-noun-domain-mismatch`; recommends a targeted katakana/suru-noun `tags` sweep. Furigana-screener FPs all the model's reading-truncation family (already-filed Tooling item 24).
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,617 of 29,420 total as of 2026-07-02).
- **Activity H (metrics trend) — thirteenth refresh** of `topics/quality-metrics.md` (12 new metrics lines, 174→186 runs / ~6,392 adjudicated flags): `tags` apply-among-decided recovered to 57.1%, fifth near-zero-escalation refresh (1 escalated), furigana screening pure noise (0/29), review queue new floor 14,553. No metric moving the wrong way → no new `[pattern]` observation.
All 3 observations cleared.)_

_(2026-07-03 wiki (Routine v2) harvest: processed all loose observations from the 2026-07-02 accuracy-review / routine polish sessions 004 and 007, the 2026-07-03 new-entries note, and the 2026-07-03 routine polish session 008. Filed:
- **Tooling Backlog item 17 update 2026-07-02 (ninth confirmation)**: the 11647–11765 accuracy-review ran 29/118 (~25%) flagged, ~23 in-list "too broad/narrow" swaps rejected per policy (13 = "`general` too broad" alone); only genuine applies were off-list migrations (time→time-general ×2, death→law) + one category error (education→grammatical on 代名詞). Prescription sharpened to "flag only off-list tags + clear category errors."
- **Cleanup Backlog P21 update 2026-07-03**: the zero-inline-link create-era band reaches **06376–06388** — three consecutive frontier runs (sessions 004/007/008 over 06370–06388) all shipped fully naked examples AND notes; band now unbroken ~06150→06388, the 06300–06400+ range confirmed a contiguous un-linked zone → dedicated ~06300–06500 sweep restated.
- **Tooling Backlog item 20 update 2026-07-03 (twenty-ninth/thirtieth/thirty-first confirmation)**: three 2026-07-02/03 priority-lane runs all-no-op on the same closed-tier set (だって/まあ/低い/小さい/遅い/曜日/転職, all fully polished, scored 30–70); sessions 007 and 008 both **advanced the cursor** (line 35, then 35→71) instead of the futile regenerate+reset — the advance-past-examined-lines workaround is now de-facto standing practice. Binding fix unchanged (scorer-bug pair + structured-note credit + `prioritize_polishing.py` recency/structural-floor down-weight).
- **Tooling Backlog item 21 update 2026-07-03 (eighth truncation-class)**: a 11766–11893 furigana screen overran the 900 s wrapper at ~126 entries at ~9 entries/min → size furigana screening ranges to ~150 IDs/run.
- **compound-verbs.md topic deepened** (activity C/D): added "Bound suffix morphemes in decomposition prose" — the convention to leave bound V2 suffixes like 込む unlinked in COMPOUND VERB / RELATED ～X prose, since the compound suffix sense has no standalone entry (both 込む entries gloss "to be crowded", so linking to 00719_komu would be semantically wrong); consistent with 拝/的 morpheme handling. From session 008's [pattern]+[skill] observation.
- **Entry Follow-ups**: **07105 遠視** — no inline links + weak sole `general` tag where siblings 近視/乱視 use `health`, needs a full frontier polish; **06372 引き伸ばす** — dubious 書き伸ばす/押し伸ばす in its RELATED ～伸ばす note, revise to standard compounds.
- **[skill] recommendation (session log only)**: add a note to the `inline-word-links` skill on how to treat bound compound-verb suffixes in decomposition prose (leave unlinked) — knowledge-base session does not modify skills; recorded in compound-verbs.md and here.
- **Reinforcement only (no new action)**: the candidate_words.json corpus-harvest-pollution `[pattern]` (compositional compounds / bare numerals / fabricated coinages / wrong glosses / typos; only ~1 "seen in entry"; ~13 responsibly-sourceable for a new-entries run) is the already-filed <10%-signal finding (Tooling item 23 + Open Issues → Candidate list quality); curator restock + `clean_up_candidates_list.md` purge remains the standing recommendation. The 14 "seen in entry 0638x" candidates session 008 added (流し込む/吹き流す/飲食代/… ) were captured by that run.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,642 of 29,425 total as of 2026-07-03). **Activity H (metrics trend) not due**: only 9 new `metrics-history.jsonl` lines (195 total) since the page's thirteenth refresh at 186 runs (threshold ≥10).
All observations cleared.)_

_(2026-07-04 wiki (Routine v2) harvest: processed all 5 loose observations from the 2026-07-03 accuracy-review / routine polish runs. Filed:
- **Tooling Backlog item 17 update 2026-07-04 (tenth/eleventh confirmation — into the low 12000s + a formality-register sub-fix)**: two 2026-07-03 accuracy-review sweeps carried the `general`-too-broad in-list-narrowness family into 11894–11923 (general→action/law nits rejected) and 11924–12001 (20/78 flagged, 6 applied); the 11924–12001 run also surfaced a **formality `formal→neutral` downgrade sub-family** (厨房/名高い/厭う/原案/喜ばしい) where the reviewer ignored the entries' own formal-register notes — sharpens the register sub-fix (consult the entry's register notes before any formality flag; genuine applies were off-list migrations + 助数詞 education→grammatical / 古びる existence→change category errors).
- **Tooling Backlog item 20 update 2026-07-04 (thirty-second/thirty-third confirmation + a POS-misclassification detail)**: two 2026-07-03 priority `notes.txt` lanes ran all-no-op on already-polished entries (02007/04376/04767/02355/00765 and だって/まあ/低い/小さい/遅い); one run found **score_note_quality.py misclassifies POS** (まあ scored as `verb-godan`, wrong section template applied) — a separately-fixable facet of scorer-bug #2 (derive POS from `tags.pos` before choosing the template), alongside the standing inline-link-markup-stripping fix.
- **Cleanup Backlog P21 update 2026-07-04**: the zero-inline-link create-era band reaches the **06389–06393** four-character-idiom cluster (壊滅的/抱腹絶倒/傍若無人/意気投合/厚顔無恥, all furigana-complete but zero `⟦...⟧` links, some despite recent `modified` dates); band now unbroken ~06150→06393, inline-link completion still lagging other edits across 06000+.
- **Activity H (metrics trend) — fourteenth refresh** of `topics/quality-metrics.md` (16 new metrics lines, 186→202 runs).
All 5 observations cleared.)_

_(2026-07-04 wiki (Routine v2, second run) harvest: processed all 6 loose observations from the 2026-07-04 routine polish / accuracy-review / new-entries runs. Filed:
- **Cleanup Backlog P21 update 2026-07-04 (second)**: the zero-inline-link create-era band **crosses into the 6400s modern-vocab/loanword cluster** — 06398–06401 (マインドセット/ワークショップ/仮想通貨/ブロックチェーン) + 06402–06404 (電子決済/QRコード/ロボット), a Jan-2026 batch, zero `⟦...⟧` in examples *and* notes; 06402–06404 hand-linked at the frontier (cursor → next:6405); band now unbroken ~06150→06404, its character shifting from four-char idioms to loanword/tech vocab; loanword ranges above the frontier remain the highest-value contiguous target.
- **Cleanup Backlog new Priority 23** + **backlog-queue.json `entry-missing-vocabulary-tier` (batch_ready:true, scope 20)**: a light-sync tier count surfaced a 20-entry block **29181–29200 (a 2026-06-12 new-entries batch) missing `metadata.vocabulary_tier` entirely** — schema-optional (null-permissive enum, not in metadata.required) so all 20 validate and CI never caught them; audit_tiers.py buckets them `unknown` (under-counting General by 20). All 20 are ordinary general-tier vocabulary → a bounded mechanical-safe systemic-fix (set `general`, bump `modified`); durable follow-up = a validate.py/pre-commit warn on missing `vocabulary_tier`. Not an ongoing regression (surrounding batches carry the field).
- **Tooling Backlog item 17 update 2026-07-04 (second) (twelfth confirmation)**: a 12002–12134 accuracy-review ran 43/133 = 32% flagged, almost entirely in-list `general`→narrower REJECTs (増税→economics, 国政→politics, 変容→change); genuine applies were off-vocab migrations + one wago education→language + one 回忌 counting-offset translation fix — same prompt-suppression prescription; family now continuous through 12134, range-independent.
- **Tooling Backlog item 20 update 2026-07-04 (second) (thirty-fourth/thirty-fifth confirmation)**: two priority `notes.txt` lanes again all-no-op on the same closed-tier set (01118_nai/03423_datte/02947_hikui/00025_chiisai/00533_osoi/03877_youbi/03728_maa, scored 33–57 yet content-complete with full inline links); one lane 5/6 clean + regenerate/reset, the other restated the rigid-POS-template root cause and the cross-run-loop risk. Binding fix unchanged (scorer-bug pair + structured-note credit + prioritize_polishing recency/structural-floor down-weight).
- **Reinforcement only (no new action)**: the candidate_words.json fallback-pool contamination `[pattern]` (typos/coinages/wrong glosses — 権使/些道, 三年前/引越センター, アンパッサン mis-glossed "sundae", おどりこ mis-glossed "squid sashimi") is the already-filed <10%-signal finding (Tooling item 23 + Open Issues → Candidate list quality); curator `clean_up_candidates_list.md` purge remains the standing recommendation.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,669 tagged `general` + the 20 untiered 29181–29200, of 29,472 total as of 2026-07-04). **Activity H (metrics trend) not due**: only 5 new `metrics-history.jsonl` lines (207 total) since the fourteenth refresh at 202 runs (threshold ≥10).
All 6 observations cleared.)_

_(2026-07-06 wiki (Routine v2) harvest: processed all 4 loose observations from the two 2026-07-05 routine polish runs. Filed:
- **Tooling Backlog item 20 update 2026-07-06 (thirty-sixth/thirty-seventh confirmation)**: two 2026-07-05 priority `notes.txt` lanes ran all-no-op on the same closed-tier basic/core set (01118_nai/03095_nado/02947_hikui/00025_chiisai/00533_osoi/03877_youbi/01003_tonari/04376, fully polished with structured notes + full inline links) — 5/5 and 8/8 no-change, one run regenerated priorities at wrap-up; restates the notes heuristic over-ranking inherently-long grammatical entries and the recency+completeness discount, the same fix already filed as the scorer-bug pair + structured-note credit + `prioritize_polishing.py` down-weight.
- **Cleanup Backlog P21 update 2026-07-06**: the zero-inline-link create-era band reaches the **06405–06417 early-2026 loanword/business cohort** (06405–06410 ノマド/コワーキング/イノベーション/ベンチャー/ソリューション/脱炭素 + 06411–06417 further recent loanword/business vocab, zero `⟦...⟧` in examples *and* notes, several carrying sole-`general` semantic tags); band now unbroken ~06150→06417.
- **Cleanup Backlog P13 + systemic-fix recommendation 2026-07-06**: the 06405–06410 katakana business/tech entries pair the naked-link gap with the placeholder sole-`general` tag signature — recommends a targeted link-completeness + sole-`general` retag sweep over the ~06400+ early-2026 katakana business/tech band as higher-yield than the sequential frontier crawl (which advances only a handful of these per run).
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,678 tagged `general` + the 20 untiered 29181–29200, of 29,481 total as of 2026-07-06). **Activity H (metrics trend) — fifteenth refresh** of `topics/quality-metrics.md` (12 new metrics lines, 202→214 runs / ~6,666 adjudicated flags): first fully escalation-free window since the tenth refresh (runs 203–214 escalated 0), `tags` apply-among-decided recovered to 42.2% on the genuinely-contaminated 12300s–12500s cohort, furigana screening pure noise (0/55), review queue new floor 14,242. No metric moving the wrong way → no new `[pattern]` observation.
All 4 observations cleared.)_

_(2026-07-08 wiki (Routine v2) harvest: processed all loose observations from the 2026-07-06 routine polish / accuracy-review / new-entries runs, the 2026-07-07 routine polish run, and the 2026-07-08 accuracy-review run — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup P21 update 2026-07-08**: the zero-inline-link create-era band confirmed unbroken **~06150 → 06430** (06418–06422 保活/泡立てる/ハッシュタグ/インフルエンサー/飼育, ~6423–6426 academic+construction nouns, 06427–06430 断熱/防水/灌漑/害虫), all hand-linked at the frontier as the comprehensive cursor advanced to next:6431; new datum — frontier link **yield is high** (dense collocation/composition note blocks full of domain compounds that now have entries). Bound component kanji (断/灌/漑/潅) + headword variant 潅漑 in COMPOSITION lines marked `noentry` without candidates → **[skill] carve-out** recorded (the `inline-word-links` "always pair `noentry` with a candidate" rule should except bound morphemes / kanji-citation glosses; extends the 2026-07-03 compound-verb-suffix carve-out; knowledge-base session does not edit skills).
- **Cleanup P20 update 2026-07-08**: off-vocab tag cohort reaches **12507–13199** (12520–12577 systematic compound off-vocab tags action-*/thought-*/society-*/culture-*; 12674–13199 65/526 genuinely off-list place/war/degree/quality/material/crime/information/sensation); two accuracy-review runs migrated 39+28 provably-safe hyponym→parent tags, escalated **37** judgment-dependent to `reviews/needs_curator.txt`; recommends a systemic-fix pass with an expanded migration map (degree→quantity/general, place→geography/building, quality→evaluation, information→cognition/communication). Mirrored in `backlog-queue.json` (`unknown-semantic-tags`).
- **Cleanup P13 update 2026-07-08**: sole-`general` placeholder on concrete nouns applied **at the frontier** (06420→technology, 06430 害虫→animal-insect); recommends a `check_tag_drift` sweep over 06427–06600.
- **Tooling item 17 update 2026-07-08 (thirteenth confirmation)**: `general`-too-broad in-list noise into 12507–13199; the 12674–13199 run ran ~23% precision (28 apply / 121 flagged) — on a genuinely-contaminated band the reviewer overstates work ~4×, so the deterministic migration map, not the reviewer, must drive the P20 sweep.
- **Tooling item 20 update 2026-07-08 (thirty-eighth–fortieth no-op confirmation)**: 2026-07-06 5-entry lane (only 05432 じゃん a real note-link fix) + 2026-07-07 8-entry lane (6 no-op, 2 fixes: 04376 洗面 stale-`noentry`, 02355 好き naked です); the two genuine gaps are of a kind the notes scorer does not measure — more evidence the ranking is on the wrong axis. Same binding fix (scorer-bug pair + structured-note credit + `prioritize_polishing.py` down-weight).
- **Tooling item 23 / Open Issues (reinforcement)**: a 2026-07-06 new-entries run reconfirmed the <10%-signal fallback-pool noise (derived compounds 発足後/他人の力/集客効果, bare numerals/counters, phrase fragments, mis-glosses & typos 三重「みえ」/怒燥); standing `clean_up_candidates_list.md` purge recommendation.
- **Reinforcement only (no new action)**: the accuracy-review furigana deep pass ran **0/16** precision on 12674–13199 (okurigana/compound-split/rendaku/see-also FPs) — the documented calibration / Tooling item 24 known-noise family.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,707 tagged `general` + the 20 untiered 29181–29200, of 29,510 total). **Activity H (metrics trend) not due**: only 9 new `metrics-history.jsonl` lines (223 total) since the page's fifteenth refresh at 214 runs (threshold ≥10).
All observations cleared.)_

_(2026-07-09 wiki (Routine v2) harvest: processed all 3 loose observations from the 2026-07-08/09 accuracy-review and 2026-07-09 routine polish runs — all reinforcements of well-established, already-filed patterns. Filed:
- **Tooling Backlog item 6 update 2026-07-09** + **Cleanup Backlog P20 update 2026-07-09** + **backlog-queue.json `unknown-semantic-tags` note**: the 13200–13299 death/crime/martial-arts accuracy-review surfaced six clean, context-independent 1:1 tag mappings NOT yet in `check_tag_drift.py`'s `TAG_MIGRATION` (`death`→existence, `crime`→law, `martial-arts`→sports, `writing`→language, `sport`→sports; `body`→body-part already listed 2026-06-21) — fold into the migration map so the systemic-fix mode can auto-migrate them dict-wide (recurred across 13224/13225/13226/13236/13237/13240/13241/13243/13244/13247/13248).
- **Tooling Backlog item 20 update 2026-07-09 (forty-first no-op confirmation)**: the notes-priority lane (`priority/notes.txt`, gen 2026-07-06) surfaced richly-structured core adjectives as "worst notes" — 3/5 eligible at lines 100–107 (05337 映える, 00039 偉い, 01133 臭い) needed no change; >half clean → regenerated + reset. Notable that the no-op set has moved off the closed function-word band onto content adjectives, showing scorer-bug #1 (inline-link-baseform bare-kanji miscount) hits ordinary well-structured adjective notes too. Binding fix unchanged.
- **Cleanup Backlog P21 update 2026-07-09**: the zero-inline-link create-era band reaches 06433–06434 (renewable/nuclear-energy compound nouns, zero `⟦...⟧` in examples AND dense notes); the notes list nuclear-policy vocab with no entries (再稼働/廃炉/揚水) → added as candidates C22260–C22262. Energy/infrastructure 06xxx clusters need both the inline-link sweep and paired candidate harvesting.
- **Activity H (metrics trend) — sixteenth refresh** of `topics/quality-metrics.md` (14 new metrics lines, 214→228 runs / ~6,932 adjudicated flags): the escalation-free streak ended as expected (runs 215–228 escalated 21, all from the 12674–13199 no-1:1-map judgment-dependent tail — documented P20/item-6 work, not a new problem), `tags` apply-among-decided rose to 48.3% on the genuinely-contaminated 12507–13299 cohort, furigana screening pure noise (0/55), review queue new floor 13,906, OpenRouter peaked ~$0.92/day. No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,742 tagged `general` + the 20 untiered 29181–29200, of 29,525 total).
All 3 observations cleared.)_

_(2026-07-10 wiki (Routine v2) harvest: processed all 6 loose observations from the 2026-07-09 accuracy-review/polish runs and the 2026-07-10 routine polish session 002 + accuracy-review 13350–13549 run — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P20 update 2026-07-10** (+ `backlog-queue.json` `unknown-semantic-tags` note): two accuracy-review runs measured the **13300–13549** block at a uniform high off-vocab semantic-tag density — 13300–13349 20/50 (40%) and 13350–13549 46/200 (23%) — all 1:1-mappable to in-list tags this window (motion→movement, nature-*→nature, house→building, season→time-season, action-general→action, quality→abstract/descriptive, spatial→size, conflict→action, food-cooking→food, *-concept/*-speech families); both runs independently conclude the whole 13xxx block is a single mostly-1:1-mappable off-vocab creation batch a dedicated `check_tag_drift --check unknown-semantic` systemic-fix sweep would clear faster than incremental per-range accuracy-review; cohort now confirmed contiguous through 13549.
- **Cleanup Backlog P21 update 2026-07-10**: the zero-inline-link create-era band reaches **06438–06440** (手の甲/経理/タイムライン, zero `⟦...⟧` in examples AND dense notes, ~20–40 links/entry yield once hand-linked); paired candidate harvest ひび割れ/足の甲/仕訳/マネージャー/フィード/もごもご (C22275–C22280); band now unbroken ~06150→06440.
- **Cleanup Backlog P13 update 2026-07-10**: the frontier-applied high-precision sole-`general`→specific family persists past 06430 (06438 手の甲→body-part, 06439 経理→business, both applied in-run) — distinct from the accuracy-review lane's rejected too-broad narrowness noise.
- **Tooling Backlog item 17 update 2026-07-10 (fourteenth confirmation)**: on the genuinely-contaminated 13350–13549 block the ~32% flag rate is mostly *legitimate* off-vocab drift (44 not-in-list flags applied 1:1) with only ~18/200 `general`-too-broad noise rejected — net genuine-error well under 20%; the tuned-prompt prescription cleanly separates the two regimes.
- **Tooling Backlog item 20 update 2026-07-10 (forty-second confirmation)** + **item 19 reinforcement**: priority lane lines 36–83 ran 4/6 no-op on 遅い/涼しい/曜日/隣 (two of them the *identical* 2026-07-09 no-ops → regeneration proven futile again); the 2 real fixes were stale-`noentry` markers in mimetic entries (05766 にやにや→29117, 05775 もぐもぐ→candidate C22280), off the notes-scorer's axis and filed as item-19 detector reinforcement.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,734 tagged `general` + the 20 untiered 29181–29200, of 29,537 total). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (235 total) since the sixteenth refresh at 228 runs (threshold ≥10).
All 6 observations cleared.)_

_(2026-07-11 wiki (Routine v2) harvest: processed all 9 loose observations from the 2026-07-10 routine polish runs 004/006, the 2026-07-11 new-entries run, and the 2026-07-10/11 accuracy-review runs — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P21 update 2026-07-11**: the zero-inline-link create-era band extends through **06441–06447** across two 2026-07-10 polish runs (06441–06444 陰キャ/陽キャ/アナログ/投げ銭 + 06445–06447 不祝儀/クーポン/延長, all zero `⟦...⟧` in examples AND dense notes at birth, Jan-2026 create-era, ~15–40 links/entry once hand-linked; both runs hand-linked their frontier entries); band now unbroken ~06150→06447; paired candidate harvest ネットショッピング/大道芸人/ギターケース/スーパーチャット/スパチャ (C22281–C22285) + 関係性/薄墨/御仏前/ホームチーム (C22286–C22289).
- **Cleanup Backlog P20 update 2026-07-11** (+ `backlog-queue.json` `unknown-semantic-tags` note, scope_estimate refreshed 9,036→7,689 from the 2026-07-11 detector sample): off-list semantic tags cluster densely in **13650–13724** (a 2026-07-11 accuracy-review flagged 20/75 entries with tags outside `VALID_SEMANTIC`: body/transport/thought/character/quality/household/symbols/stationery/government/document/space/shape/academic/perception/relationship, migrated in-run); the whole **13650–14149** block likely predates closed-vocabulary enforcement and is the next contiguous `check_tag_drift --check unknown-semantic` systemic-fix target above the already-mapped 13xxx cohort.
- **Tooling Backlog item 17 update 2026-07-11 (fifteenth confirmation)**: a 13550–13649 accuracy-review ran 26/99 = 26% flagged, dominant family the rejected `general`-too-broad in-list narrowness noise (n=12), only genuine applies the two not-in-list migrations (legal→law 13640, body→body-part 13649) + one existence→health mismatch (病む 13611) — reconfirms the unshipped fallback-tag-exception prompt fix separates the two regimes.
- **Tooling Backlog item 20 update 2026-07-11 (forty-third/forty-fourth no-op confirmation)**: two 2026-07-10 polish runs ran priority lanes 5/6 and 4/4 no-op on the same closed-tier basic/function set (ない/など/いろいろ/一緒/黄色/ぐらい, then 03728_maa/02947_hikui/00025_chiisai/00533_osoi); the lone non-no-op (02900_gurai naked examples) was off the notes-scorer's axis; priorities were regenerated twice earlier the same day yet the same words re-ranked to the top — regeneration proven deterministically futile a third time, so both runs advanced the priority cursor past the examined no-ops instead of resetting. Binding fix unchanged (scorer-bug pair + structured-note credit + `prioritize_polishing.py` recency/structural-floor down-weight).
- **Tooling Backlog item 21 / item 31 update 2026-07-11**: `review_runner.py` furigana screening remains very slow/unreliable in the Routine env (~8 s/entry with intermittent multi-minute stalls; scoped to a 27-entry sub-range this run while `review_accuracy.py` ran steadily) — reinforces item 21's ≤~150-ID range-sizing and item 31's per-request HTTP timeout + retry cap; argues for a faster/cheaper screening model.
- **Tooling Backlog item 23 update 2026-07-11 (reinforcement)**: a 2026-07-11 new-entries run surveyed ~600 candidates to hand-pick ~12 genuine standalone lexemes; candidate_words.json heavily diluted with number+counter combos (二通/四十五), transparent compounds (排水処理), particle-phrases (明かりを消す), and outright errors (アンパッサン glossed "ice cream sundae") — the standing `clean_up_candidates_list.md` purge / stricter find-candidates filter remains the recommendation.
- **No follow-up (cleaned in-run)**: the [entry] 06444 nagesen をする/する duplicate artifact was cleaned to をする during linking.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,761 tagged `general` + the 20 untiered 29181–29200, of 29,564 total, per `build/audit_tiers.py`).
- **Activity H (metrics trend) — seventeenth refresh** of `topics/quality-metrics.md` (16 new metrics lines, 228→244 runs / ~7,136 adjudicated flags): the escalation-free window resumes (runs 229–244 escalated **0** after the sixteenth refresh's one-off 21-flag blip), `tags` apply-among-decided recovered to **62.8%** (93/148) on the genuinely-contaminated 13xxx off-vocab batch, furigana screening broke its pure-noise streak with **3 applied of 42** (frontier お-prefix true positives), review queue set a new floor at **13,830**, detectors 2026-07-11 `furigana_format` 1,284 / `artifacts` 13 / `tag_drift` unknown-semantic 7,689. No metric moving the wrong way → no new `[pattern]` observation logged.
All 9 observations cleared.)_

_(2026-07-12 wiki (Routine v2) harvest: processed all 8 loose observations from the 2026-07-11 routine v2 polish run (priority lines 5–61 + frontier 06451–06452) and the 2026-07-12 routine polish run (priority lines 63–76 + frontier 06453–06456) — reinforcements of already-filed patterns plus one genuinely-new tooling item. Filed:
- **Tooling Backlog new item 32**: `add_adjective_conjugations.py` mishandles **slash-variant i-adjective headwords** (`{速|はや}い／{早|はや}い`) — it treats the whole string as one stem and conjugates only the trailing variant, freezing the first variant in dictionary form across every inflected form (`--force` reproduces it). Only 2 slash i-adjectives exist (00475_yasashii, 00514_hayai); both were buggy and hand-fixed in-run. Fix: split the headword on `／`, conjugate each variant independently, rejoin. Low scope now but any future slash i-adjective the tool touches inherits the bug (live-site conjugation-table feature).
- **Tooling Backlog item 20 update 2026-07-12 (forty-fifth/forty-sixth no-op confirmation)**: the 2026-07-11 priority lane examined 7 (ない/速い/軽い/まあ/執筆/一切/視聴) with only 2 real fixes, both **off the notes-scorer's axis** — 速い's slash-variant conjugation bug (item 32) and 執筆's stale `者：noentry` (者 = 04662_sha); the 2026-07-12 priority lane ran **7/7 clean** (4 no-change, 3 incidental stale-`noentry` fixes only) and regenerated + reset the cursor per the >half-no-op rule. Both runs restate that the scorer surfaces content-complete closed-tier entries while the genuine defects (conjugation table, stale links) are structural, not note-length. Binding fix unchanged (`score_note_quality.py` scorer-bug pair + structured-note credit + `prioritize_polishing.py` recency/structural-floor down-weight).
- **Tooling Backlog item 19 update 2026-07-12 (three more stale markers in already-polished entries)**: 06484 噛み殺す→29106, 06731 御影石→29109, 07006 ビハインド→29128 — all `⟦…：noentry⟧` whose base now resolves in `word_id_lookup.json`; observing run estimates "likely hundreds dictionary-wide" and restates the read-only detector (scan `：noentry⟧` markers, report any base that now resolves) as a cheap systemic-fix batch. Reinforces the still-unbuilt `check_noentry_links.py`.
- **Tooling Backlog item 17 update 2026-07-12 (sixteenth confirmation)**: a 13725–13874 accuracy-review ran 37/150 = ~25% flagged (above the 20% noise line), dominated by the rejected `general`-too-broad in-list narrowness family (21 entries) plus formality nits on entries whose own notes support `formal`; applicable rate 4/37 (all not-in-list tag migrations). Reconfirms the unshipped fallback-tag-exception + register-note-check prompt fix; furigana-screener FPs all the model's reading-truncation family (item 24).
- **Cleanup Backlog P21 update 2026-07-12**: the zero-inline-link create-era band extends unbroken through **06451–06456** across two runs (06451 自動運転 / 06452 蛇の目傘 zero `⟦...⟧` at birth, hand-linked ~22/~19 links; 06453–06456 hand-linked at the frontier, cursor → next:06457); band now unbroken ~06150→06456. Paired candidate harvest 実用化/移動手段/センサー (C22295–C22297) + 唐傘/写真撮影 (C22298–C22299). **Throughput datum**: fully linking a dense-note 06450s entry is ~15–25 lookups → realistic ~4–5 entries/run on unlinked dense-note frontier ranges (vs 20–25 on already-partially-linked ranges) — a budgeting note for future frontier runs.
- **Reinforcement only (no new action)**: the candidate_words.json fallback-pool noise `[pattern]` (transparent compounds 三年前/図書センター/カルシウム不足, phrase fragments, wrong-kanji/dubious glosses 剥れる→はぐれる, アンパッサン="ice cream sundae", proper nouns — ~10 genuine per several-hundred scanned) is the already-filed <10%-signal finding (Tooling item 23 + Open Issues → Candidate list quality); curator restock + `clean_up_candidates_list.md` purge remains the standing recommendation.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,779 tagged `general` + the 20 untiered 29181–29200, of 29,582 total as of 2026-07-12, per `build/audit_tiers.py`). **Activity H (metrics trend) not due**: only 5 new `metrics-history.jsonl` lines (249 total) since the page's seventeenth refresh at 244 runs (threshold ≥10).
All 8 observations cleared.)_

_(2026-07-13 wiki (Routine v2) harvest: processed all 4 loose observations from the 2026-07-12 routine polish run (frontier 06457–06462) and the 2026-07-12/13 accuracy-review furigana runs — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P21 update 2026-07-13** + **Tooling Backlog item 15 update 2026-07-13**: the create-era inline-link gap is now characterized precisely as **notes-only** — the 06457–06462 frontier cohort (and the create-era band generally) carries bare `{漢字|かな}` furigana in notes collocation/pattern/related-terms lists with no `⟦...⟧` links *while its examples are fully linked*; band now unbroken ~06150→06462. The embedded `[tooling]` detector idea (a dedicated "notes contain furigana tokens outside `⟦…⟧`" scan) is filed to item 15 as the highest-signal generalization of its option-2 standalone detector — the single highest-leverage unblock for both P21 (`batch_ready:false→true`) and the item-20 notes-ranking no-op loop.
- **Tooling Backlog item 20 update 2026-07-13**: scorer-bug #1 (`has_bare_kanji` counts inline-link base forms as bare kanji → inline-link-dense notes lose the furigana credit and rank as "worst") reproduced on three fresh basic-i-adjective IDs (00335, 00464, 00617); pure reinforcement, binding fix unchanged (strip `⟦…⟧` markup before the bare-kanji test).
- **Tooling Backlog item 21 update 2026-07-13 (ninth truncation-class confirmation)**: a 526-ID furigana screen (13975–14500) SIGTERM-killed at 214/526 after 25 min (~9 entries/min); partial results kept, cursor advanced to 14186; reconfirms the ~150–200-ID sizing / per-entry-checkpoint prescription.
- **Tooling Backlog item 24 update 2026-07-13**: furigana-screener precision on the already-polished 13975–14186 ran ~4.5% (1/22 genuine — only 14102 衣装替え いしょ→いしょう, applied), matching the documented 0–5% calibration figure; the rest were the truncation/rendaku/model-misread FP family. Reinforcement of the untruncated-field fix + the deterministic-lint thesis.
- **Activity H (metrics trend) — eighteenth refresh** of `topics/quality-metrics.md` (12 new metrics lines, 244→256 runs / ~7,244 adjudicated flags): escalation-light steady state holds (runs 245–256 escalated **1** — the 13843 ungrammatical-example translation flag); `tags` apply-among-decided fell to **25.8%** (17/66) as the window's accuracy sweeps re-worked the already-reviewed 13725–14186 bands (residual flags dominated by the standing in-list `general`-too-broad narrowness noise); furigana screening returned to documented polished-range precision (3/38 ≈8%); review queue set a new floor at **13,632**; detectors 2026-07-13 `furigana_format` 1,263 / `artifacts` 13 / `tag_drift` unknown-semantic 7,677 across 6,268 entries. No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,791 tagged `general` + the 20 untiered 29181–29200, of 29,594 total as of 2026-07-13, per `build/audit_tiers.py`).
All 4 observations cleared.)_

_(2026-07-14 wiki (Routine v2) harvest: processed all 20 loose observations from four 2026-07-13/14 routine polish runs (sessions 004/007 + the frontier-06471–06474 and 06475–06479 runs), the 2026-07-13 furigana-cosmetic-wrappers systemic-fix run, and the 2026-07-13 accuracy-review sweeps — all reinforcements of well-established, already-filed patterns plus one genuinely-new cluster. Filed:
- **Cleanup Backlog P11 update 2026-07-14 (new cluster)**: the ～ハラ/harassment noun cluster carries four inconsistent (mostly wrong) tag treatments — 08788 マタハラ off-vocab `social-issues` (→`society`, P20), 06466 モラハラ wrong-category `emotion` (behavior/social-issue noun, caught by §4 self-check), 05904 パワハラ / 05905 セクハラ both placeholder `general`; recommends a targeted harassment-cluster `tags`-dimension pass settling on `society`.
- **Cleanup Backlog P21 update 2026-07-14**: the zero-inline-link create-era band runs unbroken through **06465–06479** across four runs (06465–06470 slang/loanword coinages チルい/モラハラ/ガチ勢/KY, 06471–06474 堆肥/果樹園/アンチ/プロフィール, 06475–06479 ユーチューバー/画面共有/プッシュ通知/入会金/添加物, all naked in examples AND notes at birth, hand-linked at the frontier); the whole 06400–06500 confirmed a contiguous unlinked zone; band now unbroken ~06150→06479.
- **Cleanup Backlog P20 update 2026-07-14**: the free-form/off-vocab semantic-tag cohort confirmed contiguous into the **14000s** (a systemic-fix run migrated 19 legacy off-vocab tags over 14387–14899, all 1:1-mappable); dict-wide residue ~**6,235 entries** → the deterministic `check_tag_drift --check unknown-semantic` sweep still beats per-range review (reinforces Tooling item 27).
- **Cleanup Backlog P17 update 2026-07-14**: a fourth formality sub-family — everyday **katakana loanwords** auto-tagged `informal`/`formal` against their own neutral register (06474 プロフィール `informal`→neutral, 06475 `formal` vs its "REGISTER: Neutral" note); mechanically-detectable as formality-tag-contradicts-REGISTER-note; targeted katakana-noun formality review recommended.
- **Cleanup Backlog P13 update 2026-07-14**: the placeholder sole-`general` + occasional plain-wrong tag (入会金→`education` should be `money`) reaches the 06475–06479 early-2026 tech/loanword cohort; cross-model `tags` review flags these reliably at `error` severity → a ~06400–07000 tags-dimension sweep pairs with the P21 link sweep.
- **Cleanup Backlog P9 update 2026-07-14**: the cosmetic-furigana-wrapper backlog thins sharply above ID ~11000 (~8 flags/500-ID block in 11000–12999 vs 18–33 in 06000–10999); remaining bulk in the 23000–29999 new-entry blocks (36–110 each) + the pre-06000 backlog → reprioritize wrapper sweeps by density, not sequential ID order.
- **Tooling Backlog item 20 update 2026-07-14 (forty-seventh/forty-eighth no-op confirmation)**: two priority lanes ran 8/8 and 7/7 no-op on closed-tier basic/core adjectives + particles; folded in session 007's consolidated root-cause statement of both `score_note_quality.py` scorer bugs (inline-link-baseform bare-kanji miscount + literal-header `usage` matcher) with the concrete IDs/header strings; regeneration proven deterministically futile.
- **Tooling Backlog item 17 update 2026-07-14 (seventeenth/eighteenth confirmation)**: three 14187–14899 accuracy-review sweeps ran ~17–24.5% flag rate, 33/48 and 84/114 tag flags the in-list-narrowness/formality-nit noise (rejected), genuine applies all off-vocab migrations; two-regime split now range-independent into the 14000s.
- **Tooling Backlog item 21/31 update 2026-07-14 (tenth truncation-class)**: `review_runner.py` screening hits a ~2-min wall-clock ceiling on 20–30-entry batches → a systemic-fix §4 self-check now needs 2+ invocations; recommends a `--resume`/skip-already-screened flag + faster model.
- **Tooling Backlog item 23 update 2026-07-14 (reinforcement)**: the C06000–C14000 corpus-harvested block enumerated as OCR/hallucination non-words (権使/些道/個尊/怒燥/試戦/発炭/…) + compositional phrases; scoped `clean_up_candidates_list.md` purge + intake plausibility heuristic remain the recommendations.
- **Tooling Backlog item 6 update 2026-07-14**: the 14387–14899 migration (19 tags, all 1:1-mappable via the accumulated map) confirms the off-vocab cohort stays deterministic-migratable into the 14000s.
- **Activity H (metrics trend) not due**: only 9 new `metrics-history.jsonl` lines (265 total) since the page's eighteenth refresh at 256 runs (threshold ≥10). `backlog-queue.json` needed no status/batch-readiness changes — all harvested items were incremental updates under existing open entries.
All 20 observations cleared.)_

_(2026-07-15 wiki (Routine v2) harvest: processed all 7 loose observations from the two 2026-07-14 routine polish runs (frontier 06480–06486 and priority-lane 03095–02900 + frontier 06487–06489) and the 2026-07-14 accuracy-review run — six reinforcements of well-established, already-filed patterns plus one genuinely-new entry follow-up. Filed:
- **Cleanup Backlog P21 update 2026-07-15**: the zero-inline-link create-era band reaches **06480–06489**, with two new data points — (a) coverage is **spotty per-entry** in the 06480s (06480–06483/06486 fully naked, but neighbors 06484 あくび / 06485 まばたき already linked), unlike the solid 06400–06479 zone; (b) the ~06400–06500 concrete-noun notes-glossary residue (袖/裾/丸襟 under 襟/裾/チャック etc.) is **mostly a cross-ref/link opportunity, not a candidate gap** — most listed compounds (襟元/襟足/裾野) already have entries and will resolve against `word_id_lookup.json` in a link sweep. Band now unbroken ~06150→06489.
- **Entry Follow-ups (new)**: **04265_kakato (踵, heel)** carries `clothing` where its siblings 足首/爪先/踝 all use `body-part` — trivial single-entry re-tag, and a `check_tag_drift` semantic-mismatch candidate (clothing tag on a body-part word).
- **Tooling Backlog item 17 update 2026-07-15 (nineteenth confirmation)**: a 14900–15099 accuracy-review ran 32/199 on `tags`, 21 in-list `general`-too-broad narrowness + 5 formality nits (both rejected), only 6 genuine (off-list migrations + `body-part` on 舌打ち); two-regime split now range-independent into the 15000s. Reviewer still treats valid in-list `general` as an error.
- **Tooling Backlog item 20 update 2026-07-15 (forty-ninth/fiftieth confirmation)**: two priority lanes ran all-no-op on already-polished closed-tier entries (03095/02352/02900/02870/05432 scoring ~50; and 8/8 clean on 00335/00464/00647/00785/03728/00788/00922/02947) — pure reinforcement of the two `score_note_quality.py` scorer bugs; priorities regenerated at wrap-up.
- **Tooling Backlog item 24 update 2026-07-15**: the 14900–15099 furigana screen ran 21/200 at **0% precision** — every flag a display-truncation/rendaku/okurigana-split/name-reading FP; reconfirms the untruncated-field fix + the deterministic-lint thesis on already-polished ranges.
- **Activity H (metrics trend) — nineteenth refresh** of `topics/quality-metrics.md` (14 new metrics lines, 256→270 runs).
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count.
All 7 observations cleared.)_

_(2026-07-15 wiki (Routine v2) harvest: processed all 9 loose observations from the two 2026-07-15 routine polish runs (frontier 06490–06494 and frontier 06495–06499 + priority-lane 7 basics) and the 2026-07-15 accuracy-review run — eight reinforcements of well-established, already-filed patterns plus one genuinely-new tool bug. Filed:
- **Cleanup Backlog P20 update 2026-07-15**: the free-form/off-vocab semantic-tag creation-batch cohort reaches the **15100s** — a 15100–15153 accuracy-review found ~30/54 entries carrying off-vocab tags (people/body/degree/sensation/manner/behavior/place/state/substance/classification/housing + compound coinages administrative-procedure/achievement-success/social-behavior) and migrated them in-run; recommends a confirming `check_tag_drift.py --check unknown-semantic` sweep over 15000–15500. Mirrored in `backlog-queue.json` `unknown-semantic-tags` notes.
- **Cleanup Backlog P21 update 2026-07-15**: the zero-inline-link create-era band reaches **06490–06499**, adding the tractability datum that **example-linking is uniformly cheap across the band while notes-linking cost tracks each cohort's note density** — 06490–06494 (加湿器/除湿機/踏切) got examples linked but deferred their dense 式-appliance/single-kanji-COMPOSITION notes glossaries, whereas 06495–06499 (地下道/処方箋/てんとう虫/しつこい/健気, zero links in examples OR notes at birth) completed notes linking too with manageable `noentry` churn (candidates 調剤薬局/院内処方/院外処方/ナナホシテントウ/涙ぐましい added). Band now unbroken ~06150→06499; still gated on Tooling item 15.
- **Cleanup Backlog P17 update 2026-07-15** (+ **Tooling Backlog item 6** detector cut): a fifth formality sub-family — everyday **colloquial i-adjectives** auto-tagged `formality: formal` (06498 しつこい `formal`→`neutral`, caught by §4 self-check). Filed the cheap high-precision `adjective-i` POS + `formal` deterministic drift cut to item 6 (single-tag test, cleaner than the register-note-contradiction slice).
- **Tooling Backlog item 17 update 2026-07-15 (twentieth confirmation)**: the `general`-too-broad in-list-narrowness noise family now surfaces on the **create-era frontier §4 self-check** too (3/5 rejected over 06490–06494: 加湿器→electronics/tool, 除湿機→electronics, 踏切→transportation), not just the whole-range accuracy sweeps; prescription unchanged.
- **Tooling Backlog item 20 update 2026-07-15 (fifty-first/fifty-second no-op confirmation)**: two priority lanes ran all-no-op on already-fully-polished closed-tier basics (00335/00464/00647 older-than-30d i-adjectives with symmetric back-links; then 7/7 clean on 黄色/大きい/安い/暗い/軽い/黄色い/まあ); both regenerated priorities + reset the cursor per §2. Pure reinforcement of the two `score_note_quality.py` scorer bugs; one run reframed the durable fix as a recently-polished/has-full-notes damping term (the structural-floor down-weight already filed).
- **Tooling Backlog new item 33**: `build/prioritize_polishing.py --task notes` crashes with `KeyError: 'furigana'` — the single-task branch indexes the hard-coded `results['furigana']` instead of the requested task key, so only the arg-less `make priorities` path works and the per-task flag documented in `CLAUDE.md` is broken. Suggested fix: index `results[task]` + a per-task smoke test.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,863 tagged `general` + the 20 untiered 29181–29200, of 29,666 total as of 2026-07-15, per `build/audit_tiers.py`). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (277 total) since the page's nineteenth refresh at 270 runs (threshold ≥10).
All 9 observations cleared.)_

_(2026-07-17 wiki (Routine v2) harvest: processed all 5 loose observations from the 2026-07-16 routine polish run (priority lane 00335–00959 + frontier 06500–06508) — four reinforcements of well-established, already-filed patterns plus one genuinely-new escalation. Filed:
- **Tooling Backlog item 20 update 2026-07-17 (fifty-third confirmation — and a new escalation: the notes priority lane is now *exhausted*)**: a 2026-07-16 priority lane ran 7/8 no-op on the same closed-tier basic i-adjective set (kiiro/ookii/yasui/kurai/karui/yowai/kiiroi, scored ~50–57), the lone real fix off the scorer's axis (00763 うるさい stale-`noentry` なあ→29262_naa, an item-19 fix); same two `score_note_quality.py` scorer bugs + the 03728_maa POS-misdetection restated. **The genuinely-new datum (independently confirmed this wiki session): `score_note_quality.py --below 30` now returns *nothing* dictionary-wide** — the lane's top IDs all score ~50–53 and need no work, so it is no longer merely re-surfacing settled entries, it has hit its floor with only scorer false-positives left. Escalates the scorer-bug-pair fix and adds a recommendation to **retire/repurpose the notes lane toward cross_refs/links** (where the real frontier gaps — Cleanup P21 inline links + item-19 stale `noentry` — actually are, and which the notes scorer does not measure).
- **Cleanup Backlog P21 update 2026-07-17**: the zero-inline-link create-era band crosses into the **06500 Jan-2026 creation block** (06500 ペンギン / 06501 路地 / 06502 横断歩道 / 06503 ねじ回し / 06508 鍋敷き, zero `⟦...⟧` in examples AND notes despite complete furigana); band now unbroken ~06150→06508; dedicated 06500–06999 inline-link sweep restated. Paired [entry] datum: the 06500/06501/06508 notes glossaries cite katakana species/material names with no entries (アデリーペンギン等/シリコン/籐/コースター/ナチュラル) — lexical items added as candidates, species/material citations correctly left `noentry` per the 2026-07-03/07-08 carve-out (not a candidate gap; will not block the link sweep).
- **Activity H (metrics trend) — twentieth refresh** of `topics/quality-metrics.md` (16 new metrics lines, 270→286 runs / ~7,839 adjudicated flags): the escalation-free window holds a **second consecutive refresh** (runs 271–286 escalated **0**), `tags` apply-among-decided **recovered to 62.5%** (115/184) as the four accuracy sweeps hit the genuinely-contaminated **15xxx off-vocab creation batch** (15100–15563) with real 1:1 not-in-list migrations, furigana screening **pure noise (0/75)**, review queue **held just above its 13,227 floor** (range-bound 13,239–13,330 — first refresh in several with no new floor, new-entry inflow +50 balancing the drain), OpenRouter peaked ~$0.21/day, detectors `furigana_format` 1,195 / `artifacts` 12 / `tag_drift` unknown-semantic 7,505 (down from 7,637). No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,893 tagged `general` + the 20 untiered 29181–29200, of 29,696 total as of 2026-07-16, per `build/audit_tiers.py`).
All 5 observations cleared.)_

_(2026-07-18 wiki (Routine v2) harvest: processed all 3 loose observations from the 2026-07-17 routine polish run (frontier 06517–06520 + notes priority lane) and the 2026-07-17 accuracy-review (15567–15766) — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P21 update 2026-07-18**: the sequential frontier begins **draining** the flagged 06500 Jan-2026 creation block — 06517 ガードレール / 06518 足場 / 06519 応急処置 / 06520 じゃんけん received full `⟦...⟧` coverage in examples AND notes (first entries of the 06500 block to be linked, previously flagged naked 2026-07-16), ~15 candidates harvested from their `noentry` glossaries (中央分離帯, 単管, 心肺蘇生, 救命講習, グー/チョキ/パー, 後出し, …); band now drained sequentially from the cursor though the dedicated 06500–06999 sweep remains higher-throughput (gated on Tooling item 15).
- **Cleanup Backlog P20 update 2026-07-18** + **Tooling Backlog item 17 update 2026-07-18 (twenty-first confirmation)**: the 15567–15766 accuracy-review flagged 56/200 = 28% on `tags`, the standard two-regime split — ~45 genuine off-vocab semantic-tag migrations (object/legal/behavior/medical/housing/description) in this ~2026-03 pre-closed-vocabulary creation band vs ~15 rejected in-list `general`-too-broad narrowness nits; extends the contiguous off-vocab cohort into the 15700s.
- **Tooling Backlog item 24 update 2026-07-18**: the 15567–15766 furigana screen ran 19/191 at 100% FP (all documented okurigana-split/truncation/contextual-reading families; deep pass skipped per the known-noise shortcut) — tag drift and furigana quality confirmed independent per range (tags contaminated, furigana clean on the same never-reviewed band).
- **Tooling Backlog item 20 update 2026-07-18 (fifty-fourth no-op confirmation)**: the priority lane ran 5/6 no-op on closed-tier basics (00825/00959/01136/03728/00504/01253; lone fix 00959 an off-scorer-axis kana-in-furigana wrapper), priorities regenerated + cursor reset to line 1 per §2; plus a precise per-POS restatement of scorer-bug #2 (`adjective-i` `required_sections=['usage']` misses an unheadered opening usage paragraph → make `find_sections` credit it, or drop `'usage'` from `adjective-i` required sections).
- **Activity H (metrics trend) not due**: only 5 new `metrics-history.jsonl` lines (291 total) since the twentieth refresh at 286 runs (threshold ≥10).
All 3 observations cleared.)_

_(2026-07-18 wiki (Routine v2, second run) harvest: processed all 7 loose observations from the two 2026-07-18 accuracy-review runs (15767–15966, 15967–16166) and the 2026-07-18 routine polish session 006 (priority notes 1–13 + frontier 06527–06532) — six reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P20 update 2026-07-18 (second)** (+ `backlog-queue.json` `unknown-semantic-tags` note, scope refreshed 7,689→7,323): the free-form off-vocab semantic-tag creation-batch cohort runs contiguous through **16166** — a 15767–15966 accuracy-review migrated **85 off-vocab tags across 76/197 entries (~39%)** and a 15967–16166 run migrated **~30% (60/199)**, both all-1:1-mappable `claude-opus-4-6` pre-enforcement bands; recommends the dedicated **15000–17000 `check_tag_drift.py --check unknown-semantic` systemic-fix sweep** over per-range review. Detector 2026-07-18: unknown-semantic **7,323** (down from 7,505 on 2026-07-16).
- **Cleanup Backlog P21 update 2026-07-18 (second)**: the sequential frontier drains through **06527–06532** (背泳ぎ/満潮/干潮/空腹) — examples inline-linked and sole-`general` tags fixed in-run, but NOTES deliberately deferred (dense morphology/domain-jargon glossaries need candidate triage first); sharpens the "notes-only residue" into the frontier lane's two-phase workflow (examples+tags cheap at the frontier, dense-note linking deferred). `modified` bumped → §2 30-day skip now applies to these four.
- **Cleanup Backlog P13 update 2026-07-18**: the frontier-applied high-precision sole-`general`→specific family reaches the 06527–06532 swimming/tide/appetite cohort (背泳ぎ→`sports`, 満潮/干潮→`nature`, 空腹→`health`, all applied in-run) — continuous into the 06500 block, reinforcing the ~06400–07000 `check_tag_drift` sweep.
- **Tooling Backlog item 20 update 2026-07-18 (second) (fifty-fifth/fifty-sixth confirmation)**: two independent 2026-07-18 modes (accuracy-review + polish session 006) each surfaced and diagnosed the notes-priority no-op loop in the same run-day, both landing on **inline-link-coverage as the missing signal** — the accuracy-review lane ran 4/4 no-op, session 006's lane ran on the same closed-tier basic-adjective band; both recommend a link-coverage credit / `prioritize_polishing.py` full-`⟦⟧`-coverage down-weight. First window with two separate modes independently reaching the same root cause.
- **Tooling Backlog item 23 update 2026-07-18 (reinforcement)**: the 2026-07-18 new-entries run sampled ~600 of 1,116 candidates and found only ~12–15 usable, the seen-in-entry lane near-empty (3) — pure reconfirmation of the <10%-signal finding; standing `clean_up_candidates_list.md` purge (much of C11xxx–C19xxx) + restock recommendation, now doubly urgent.
- **Activity H (metrics trend) — twenty-first refresh** of `topics/quality-metrics.md` (12 new metrics lines, 286→298 runs / ~8,130 adjudicated flags): third consecutive fully escalation-free refresh (runs 287–298 escalated **0**), `tags` apply-among-decided a series-high **81.3%** (183/225) on the genuinely-contaminated 15767–16166 batch (85-tag/76-entry bulk migration), furigana screening near-pure noise (1/58 ≈1.7%), review queue new floor **13,076**, OpenRouter peaked ~$0.52/day, detectors `furigana_format` 1,169 / `artifacts` 12 / `tag_drift` unknown-semantic 7,323. No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,923 tagged `general` + the 20 untiered 29181–29200, of 29,726 total as of 2026-07-18, per `build/audit_tiers.py`).
All 7 observations cleared.)_

_(2026-07-19 wiki (Routine v2) harvest: processed all 3 loose observations from the 2026-07-18 routine polish session 009 and the 2026-07-19 routine polish frontier run — all reinforcements of well-established, already-filed patterns. Filed:
- **Tooling Backlog item 20 update 2026-07-18 (third) (fifty-seventh confirmation)**: session 009's priority notes-lane ran **8/8 no-op** on the mixed closed-tier basic/core particle+adjective band (03728 まあ / 00504 から / 01253 大事 / 00788 汚い / 00922 茶色い / 02947 低い / 00484 も / 00512 と — all fully-linked/well-noted, scoring low only on the known `score_note_quality.py` false positives); the particle+adjective mix reconfirms the scorer floats *any* content-complete closed-tier entry. Priorities regenerated + cursor reset to line 1 per §2. Pure reinforcement of the standing notes-lane-retirement / inline-link-coverage-credit escalation (2026-07-16 update).
- **Cleanup Backlog P21 update 2026-07-19**: two runs drained the 06500 frontier further — session 009 through **06533–06536** (満腹/眠気/図々しい/気まずい, full examples+notes linking in one pass, contra session-006's "defer dense notes" pacing; trade-off ~4 entries/run full-link vs ~6 examples-only, same end state) and the 2026-07-19 run through **06542–06545** (打席/完封/バタフライ/クロール baseball+swimming cluster, full examples+notes in one pass). New characterization datum: **06542/06543/06547 were tag-touched 2026-06-17 but never inline-linked** — a metadata-only touch that left examples/notes naked, pinning the not-self-healing "recent-`modified` but unlinked" signature to a specific batch. Band now drained sequentially through 06545; ~16 noentry lexical gaps harvested across both runs.
- **Cleanup Backlog P13 update 2026-07-19**: the frontier-applied sole-`general`→specific family continues onto the 06544 バタフライ / 06545 クロール swimming loanwords (both migrated general→`sports`), continuous with the 06527–06532 swimming/tide cohort; the ~06400–07000 `check_tag_drift` sweep remains the higher-throughput fix than the frontier crawl.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count. **Activity H (metrics trend) not due**: only 8 new `metrics-history.jsonl` lines (306 total) since the twenty-first refresh at 298 runs (threshold ≥10). `backlog-queue.json` needed no status/batch-readiness changes — all harvested items were incremental updates under existing open entries.
All 3 observations cleared.)_

_(2026-07-20 wiki (Routine v2) harvest: processed all 10 loose observations from the 2026-07-19 routine polish session (frontier 06546–06552), the 2026-07-20 accuracy-review (16424–16623), and the 2026-07-20 routine polish session (frontier 06553–06558) — nine reinforcements of well-established, already-filed patterns plus one genuinely-new thematic cross-reference cluster. Filed:
- **Cleanup Backlog P21 update 2026-07-20**: the zero-inline-link create-era band drains through **06546–06558** across two frontier runs (06546–06552 tool/car-parts; 06553–06558 traditional games + folklore-yōkai クラッチ/あみだくじ/くじ引き/お手玉/竹馬/座敷童), all naked in examples AND notes at birth, hand-linked at the frontier; band now unbroken ~06150→06558, contiguous unlinked ranges continue above (06559 onward). Dedicated 06500–06999 notes-linking sweep restated (gated on Tooling item 15).
- **Cleanup Backlog P20 update 2026-07-20**: the free-form/off-vocab semantic-tag cohort reaches the **16424–16623** band — a 2026-07-20 accuracy-review found a dense 92/200 (46%) off-list pocket (social/medical/linguistics/food-drink/sport/body-part) from an older batch-creation cohort, migrated 1:1 in-run; adjacent ranges above the polish frontier likely carry the same drift → the deterministic `check_tag_drift --check unknown-semantic` sweep still beats per-range review (reinforces Tooling item 27). Detector 2026-07-20: unknown-semantic **7,211** (down from 7,323).
- **Cleanup Backlog P17 update 2026-07-20**: the `formal`-template-default artifact reconfirmed at the frontier on everyday katakana car-part loanwords (06550 ウインカー / 06551 ダッシュボード → neutral) and now an everyday native game noun (06555 くじ引き → neutral) — same register-neutral-word-tagged-`formal` family; recommends a template-default sweep over the leisure/game-noun + katakana-loanword clusters.
- **Cleanup Backlog P13 update 2026-07-20**: the high-precision frontier-applied sole-`general`→specific family reaches the 06546–06558 tool + traditional-games cohort (06546 のみ→`tool`, 06556 お手玉 / 06557 竹馬→`leisure` matching siblings 06554/06555), applied in-run; continuous through the 06500 block, reinforcing the ~06400–07000 `check_tag_drift` sweep.
- **Cleanup Backlog P3 update 2026-07-20 (genuinely-new thematic cluster)**: the traditional children's-games entries (お手玉 06556, けん玉 06523, 竹馬 06557, 独楽 10104, 凧揚げ 07128, あみだくじ 06554, くじ引き 06555) co-cite each other in notes but carry few/no mutual `related` cross_references — a bounded one-shot cross-reference back-link pass over the seven (member list enumerated in P3) would improve navigability at low risk.
- **Tooling Backlog item 20 update 2026-07-20 (fifty-eighth/fifty-ninth no-op confirmation)**: two priority-lane runs ran all-clean — the 2026-07-19 run 8/8 on closed-tier particles/function words, the 2026-07-20 run on basic-tier content adjectives/adverbs (00025 小さい / 00530 近い / 00533 遅い / 00674 涼しい, ordinals 16–21), the latter advancing the cursor to line 22 rather than the deterministically-futile regenerate+reset. The no-op set's move off particles onto ordinary well-structured adjectives reconfirms scorer-bug #1 hits any concise-but-complete entry; binding fix unchanged (scorer-bug pair + structured-note credit + `prioritize_polishing.py` recency/full-link-coverage down-weight); reinforces the standing notes-lane-retirement escalation.
- **Tooling Backlog item 23 update 2026-07-20 (the seen-in-entry lane is now effectively exhausted)**: only バタ足 / ノーヒットノーラン remain unbuilt (seen in 06542/06543); `seen_in_entry_count` has read 0 since ~2026-06-24, so new-entries mode must fall back on the <10%-signal corpus pool — curator restock + `clean_up_candidates_list.md` purge now more urgent.
- **Activity H (metrics trend) — twenty-second refresh** of `topics/quality-metrics.md` (14 new metrics lines, 298→312 runs / ~8,290 adjudicated flags): fourth consecutive fully escalation-free refresh (runs 299–312 escalated **0**), `tags` apply-among-decided a new series high **82.1%** (101/22) driven by the single 2026-07-20 accuracy-review over the genuinely-contaminated 16424–16623 off-vocab batch, furigana screening pure noise (0/29), review queue new floor **12,875**, OpenRouter ≤$0.57/day, detectors `furigana_format` 1,143 / `artifacts` 12 / `tag_drift` unknown-semantic 7,211. No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (26,980 tagged `general` + the 20 untiered 29181–29200, of 29,783 total as of 2026-07-20, per `build/audit_tiers.py`).
All 10 observations cleared.)_

_(2026-07-21 wiki (Routine v2) harvest: processed all loose observations from the 2026-07-21 accuracy-review (16624–16900) and the two 2026-07-20 routine polish runs (frontier 06559–06568 + priority lanes) — all reinforcements of well-established, already-filed patterns plus one genuinely-new tooling gap. Filed:
- **Cleanup Backlog P20 update 2026-07-21**: the off-vocab creation-batch cohort runs contiguous through **16900**, and 16711–16900 is the densest pocket the chain has measured — 16624–16710 (44/87 ~51%, migrated) + 16711–16900 (92/173 ~53%; 54 auto-migrated via safe 1:1 synonym renames, **47 judgment-dependent off-vocab tags with no clean 1:1 target** needing per-entry systemic-fix). Recommends a targeted **16700–17250** systemic-fix sweep (expanded map for the 1:1 families + per-entry judgment for the residue); reinforces Tooling item 27.
- **Cleanup Backlog P21 update 2026-07-21**: the frontier drains through **06568** (06559–06562 animal/plant/science nouns + 06563–06568 baseball/music/construction), all zero `⟦...⟧` at birth; **06563–06600 confirmed all-38 zero-linked**. Two data points: (1) a **genuinely-new open tooling gap** — note-field furigana can carry outright *reading* errors (06563 投手 `{中継|ちゅうけい}ぎ` → なかつぎ + malformed `{クローザー}` wrapper, both fixed in-run), and **no automated check validates readings inside `notes`** (verify_furigana + review_runner scan headword/examples only) — distinct from P9 format wrappers and Tooling item 22 completeness; (2) reconfirms every un-polished new-entry range is expected link-empty (new-entries defers linking).
- **Tooling Backlog item 20 update 2026-07-21 (sixtieth/sixty-first no-op confirmation + concrete kana-headword root cause)**: two priority notes-lanes ran effectively all-no-op again; the genuinely-new datum is the precise mechanism for the 03728_maa mis-score — `score_note_quality.py` **infers POS from the romaji/headword shape** (まあ→"maa"→godan-looking) and scores the interjection/adverb as `verb-godan`=30, the file's lowest, so the fix's concrete first step is **derive the section template from `tags.pos` before choosing `required_sections`**.
- **Tooling Backlog item 31 update 2026-07-21**: two more indefinite hangs in one run-window (screening stalled after ~370 entries at 16624→16993; wedged on entry 17046, SIGKILLed keeping 259 results) — the bug is live and recurring, the outer `timeout` wrapper the only mitigation; per-request timeout + skip-and-continue remains the top hardening.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (27,000 tagged `general` + the 20 untiered 29181–29200, of 29,803 total as of 2026-07-21). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (319 total) since the twenty-second refresh at 312 runs (threshold ≥10). `backlog-queue.json` `unknown-semantic-tags` scope refreshed to match the current detector reading.
All observations cleared.)_

_(2026-07-22 wiki (Routine v2) harvest: processed all 9 loose observations from the two 2026-07-21 routine polish frontier runs (06569–06574 + priority notes-lanes), the 2026-07-21 accuracy-review (16901–16935), and the 2026-07-22 routine accuracy-review (16936–17085) / polish runs — eight reinforcements of well-established, already-filed patterns plus one genuinely-new tooling datum. Filed:
- **Cleanup Backlog P21 update 2026-07-22**: the zero-inline-link create-era band drains through **06574** at the frontier and is reconfirmed uniformly link-empty **~06150 → ~06600**; the **06578–06582 finance/legal/construction block pinned to a 2026-01-18 creation batch** (naked examples *and* notes) — a date-stamped-cohort datum arguing a `created`-date-keyed sweep could beat the ID-sequential crawl. Also folded in the **note-field malformed-wrapper** recurrence during the link sweep (`{プロ野球|やきゅう}` 06573 whole-span mis-wrap; no-pipe `コーラス{グループ}`/`コーラス{パート}` 06574) — the *format*-wrapper counterpart to the 2026-07-21 note-field *reading*-error gap; both reconfirm the open recommendation that `check_furigana_format.py`'s systemic-fix sweep scan `notes`, not just headwords/examples.
- **Cleanup Backlog P20 update 2026-07-22**: the off-vocab creation-batch cohort runs contiguous into **16936–17085** (45/150 ~30% off-list — food-drink×8/body×4/social×3 + architecture/service/community/writing/commerce/mathematics; migrated in-run), a confirmed second dense block inside the proposed 16700–17250 systemic-fix window; detector `unknown-semantic` **7,103 → 7,041** (5,718 entries).
- **Tooling Backlog item 17 update 2026-07-22 (twenty-second confirmation)**: the in-list `general`→specific narrowness family again on the 16901–16935 frontier accuracy-review (3/6 tag flags: general→culture/law/media, rejected per §A); prescription unchanged (suppress in-list narrowness; flag only off-list tags + clear category errors).
- **Tooling Backlog item 20 update 2026-07-22 (sixty-second/sixty-third confirmation)**: two more all-no-op priority notes-lanes (2026-07-21 cursor lines 27–38 all 8 clean; 2026-07-22 all 4 eligible clean), the latter explicitly recommending an inline-link-coverage / already-polished damper — pure reinforcement of the scorer-bug pair + notes-lane-retirement escalation.
- **Tooling Backlog item 21 update 2026-07-22 (eleventh confirmation + a genuinely-new state-integrity datum)**: `review_runner.py --pass screening` reconfirmed ~8 s/entry (400–600-ID ranges impractical/run), and — new — it processes entries **out of ID order**, leaving non-contiguous partial state on interruption, with **file mtime ≠ internal `screened_at`**, so "which entries did this run screen" must be filtered by `screened_at`, not mtime (a small self-contained result-attribution robustness fix, alongside items 21/31 truncation hardening).
- **Activity H — twenty-third metrics-trend refresh** of `topics/quality-metrics.md` (15 new metrics lines, 312→327 runs / ~8,613 adjudicated flags): the four-refresh escalation-free window **ends** with **48 escalations** (a single 47-flag aggregated line — the 16711–16900 judgment-dependent off-vocab tail routed to systemic-fix, plus one 06569 sole-`general` — documented P20/item-27 work, not a new problem); **`tags` apply-among-decided set a new series high 86.5%** [154/178] on the genuinely-contaminated 16624–17085 off-vocab cohort; furigana screening pure noise [0/93]; review queue held just above its 12,875 floor (min 12,878, no new floor). No metric judged to be moving the wrong way, so no new `[pattern]` observation logged.
All 9 observations cleared.)_

_(2026-07-23 wiki (Routine v2) harvest: processed all 9 loose observations from the 2026-07-22 accuracy-review (17086–17202), new-entries, and two routine polish runs (priority notes-lanes + frontier 06583–06592) — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P20 update 2026-07-23**: the off-vocab creation-batch cohort runs contiguous into **17086–17202** (53/117 = ~45% off-list, migrated in-run: human-relations/motion/disaster/environment/medical/industry/competition/hobby/literature/house/object/material/place/social/body/sensation/grammar/keigo/behavior/…); adjacent ~16000–18000 batch likely carries the same drift → the dedicated `check_tag_drift --check unknown-semantic` systemic-fix sweep still beats per-range review. Mirrored in `backlog-queue.json`.
- **Tooling Backlog item 6 update 2026-07-23**: the 17086–17202 migration supplies more clean 1:1 mappings for `check_tag_drift.py`'s `TAG_MIGRATION` — `grammar`→`grammatical`, `literature`→`media`, `environment`→`daily-life`, `hobby`→`leisure`, `house`→`furniture`, `object`→`tool`, `sensation`→`health` (+ already-listed motion/body/place/industry) — folding them in makes the 16000–18000 sweep deterministic.
- **Cleanup Backlog P21 update 2026-07-23**: the frontier drains through **06588** (soccer-position loanword cluster 06585–06588 hand-linked); the 06583–06592 general-tier band (炭素/ファウル/スタメン/ビート/怨念/開墾, Jan-2026 create-era) reconfirmed zero-linked in examples — invisible to the notes-quality scorer, so the sequential frontier sweep remains the effective inline-link instrument; band uniformly zero-linked ~06150→~06600.
- **Cleanup Backlog P13 update 2026-07-23**: 06585 ゴールキーパー sole-`general`→`sports` migrated at the frontier to match its three siblings — same high-precision frontier-apply family as the 06544/06545 swimming loanwords.
- **Tooling Backlog item 17 update 2026-07-23 (twenty-third confirmation)**: the 06583/06584 §4 self-check flagged in-list `general`→`science`/`music` at `error` severity (both rejected per §A/§C); the recurring error-severity mis-classification argues for damping the reviewer prompt so a valid in-list `general` is never flagged just for breadth.
- **Tooling Backlog item 20 update 2026-07-23 (sixty-fourth/sixty-fifth confirmation)**: two 2026-07-22 priority notes-lanes ran 6/6 and 6/6 no-op on the same closed-tier basics; the genuinely-new datum is that the §2 regenerate+reset-to-1 backstop **actively loops within a single day** (a run reset to line 1, the next started at line 1 and hit the identical no-ops → advanced the cursor to line 13 to escape), reinforcing the notes-lane-retirement / inline-link-coverage-credit escalation; the 03728 まあ POS-from-romaji mis-score (`verb-godan`=30) restated as scorer-bug #2's concrete first fix.
- **Tooling Backlog item 23 update 2026-07-23 (reinforcement)**: the 2026-07-22 new-entries run had to cherry-pick across many date-batches because the 2026-02/03 corpus dumps are largely unusable (怒燥/アンパッサン/三年前/三重-mislabel families); standing `clean_up_candidates_list.md` bulk-prune + intake plausibility heuristic recommendation unchanged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count. **Activity H (metrics trend) not due**: only 6 new `metrics-history.jsonl` lines (333 total) since the page's twenty-third refresh at 327 runs (threshold ≥10).
All 9 observations cleared.)_

_(2026-07-24 wiki (Routine v2) harvest: processed all loose observations from the 2026-07-23 accuracy-review (17203–17560) and the three 2026-07-23/24 routine polish runs (frontier 06589–06613 + priority notes-lanes) — all reinforcements of well-established, already-filed patterns. Filed:
- **Cleanup Backlog P20 update 2026-07-24**: the off-vocab creation-batch cohort runs contiguous through **17203–17560** — 17203–17301 (30 migrated in-run: time/thinking/decision/learning/body/people/relationships/space/behavior/news/vehicle/transport/cleaning/manufacturing/life-stage/documents/energy/infrastructure/writing/calligraphy/academic/martial-arts/hospitality/position/place/house/sensation/time-frequency) and 17374–17560 (56 entries/76 invalid tags in one 250-ID range: medicine/culture-tradition/social-interaction/stationery/body-sensation/commerce/writing/place/degree); reconfirms the whole ~16000–18000 band predates closed-vocabulary enforcement → dedicated `check_tag_drift --check unknown-semantic` systemic-fix sweep of 17000–17999 over per-range review. Detector `unknown-semantic` **6,875** (down from 6,983). Mirrored in `backlog-queue.json`.
- **Cleanup Backlog P21 update 2026-07-24**: the zero-inline-link create-era band drains through **06599–06613** across two frontier runs (deep-learning/USB-memory/hard-disk/track-and-field/processed-food + tech/loanword/legal/directional nouns created 2026-01-18, all zero `⟦...⟧` in examples AND notes at birth, hand-linked in-run); band now unbroken ~06150→06613; glossary-style notes resolve cleanly against `word_id_lookup.json`. Dedicated 06500–06999 notes-linking sweep restated (gated on Tooling item 15).
- **Cleanup Backlog P13 update 2026-07-24**: the frontier-applied sole-`general`→specific family continues across **06589–06605** (06589 スタメン→sports, 06590 ビート→music, 06591 怨念→emotion applied in-run; 06600–06605 tech/food `general`→science/technology/sports flagged by §4 self-check as "too broad", rejected per §A in-list-narrowness policy but the lazy-default is real); continuous through the 06500–06600 block, reinforcing the ~06400–07000 `check_tag_drift` sole-`general` sweep.
- **Cleanup Backlog P17 update 2026-07-24 (sixth sub-family)**: compound nouns whose OWN notes contrast them against a *more*-formal variant carry a template-default `formality: formal` — 06607 ビデオ通話 (vs ビデオ会議), 06609 でいり (vs しゅつにゅう), 06611 おもてうら (vs ひょうり), all corrected formal→neutral by the §4 self-check; filed the sharper "`formal` while notes describe this word as less-formal-than-<named variant>" deterministic detector cut to Tooling item 6.
- **Tooling Backlog item 13 update 2026-07-24**: `review_accuracy.py` hit `Failed to parse response` on 06602 despite a well-formed JSON array — extractor intolerant of a leading bare `[` array / prose preamble, silently dropping a single-entry tag flag; harden the response extractor.
- **Tooling Backlog item 20 update 2026-07-24 (sixty-sixth–sixty-eighth no-op confirmation)**: three 2026-07-23/24 priority `notes.txt` lanes ran effectively all-no-op on the same closed-tier basic particles/adjectives (から/大事/茶色い/低い/も/と/必要/小さい, scored ~50 yet content-complete), the third same-day recurrence of the identical head-of-list set; regeneration proven deterministically futile again. Pure reinforcement of the two `score_note_quality.py` scorer bugs + the notes-lane-retirement / inline-link-coverage-credit escalation (the genuine frontier gap is the zero-linked 06599–06613 band the scorer does not measure).
- **Tooling Backlog item 24 update 2026-07-24**: the 17311–17560 furigana screen ran 37/241 at **0% precision** — all screener context-truncation (reading display cut off, e.g. `変化球|へんかき`) + okurigana/rendaku FPs, deep pass correctly skipped; reconfirms the documented 0–5% polished-range precision + the untruncated-field fix.
- **Activity H (metrics trend) — twenty-fourth refresh** of `topics/quality-metrics.md` (14 new metrics lines, 327→341 runs / ~8,767 adjudicated flags): the **escalation-free window resumes** (runs 328–341 escalated **0** after the twenty-third refresh's one-off 48-flag judgment tail), `tags` apply-among-decided **60.6%** (60/99) on the genuinely-contaminated 17086–17560 off-vocab cohort, furigana screening pure noise (0/51), review queue set a **new floor at 12,748**, OpenRouter ≤$0.22/day, detectors `furigana_format` 1,057 / `artifacts` 12 / `tag_drift` unknown-semantic 6,875. No metric moving the wrong way → no new `[pattern]` observation logged.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count.
All observations cleared.)_

_(2026-07-25 wiki (Routine v2) harvest: processed all 4 loose observations from the 2026-07-24 accuracy-review (17561–17760) and the 2026-07-24/25 routine polish runs (frontier 06614–06617 + priority notes-lanes) — three reinforcements of well-established patterns plus one genuinely-important counter-datum. Filed:
- **Cleanup Backlog P20 update 2026-07-25**: the off-vocab creation-batch cohort runs contiguous into **17561–17760** (75 entries migrated in-run: celestial/ability/memory/martial-arts/culture-tradition/location/place/land/property/equipment/audio/housing/rooms); broader 17000–17700 band needs the same dedicated `check_tag_drift --check unknown-semantic` systemic-fix sweep. Detector `unknown-semantic` **6,721** (down from 6,875); mirrored in `backlog-queue.json` (scope 6,875→6,721).
- **Cleanup Backlog P21 update 2026-07-25**: the create-era zero-link band drains into the **06614–06617** agricultural block (恥辱/精米/脱穀/耕作); the new sub-signature is **examples-linked, notes-deferred** — the notes are dense with rare technical compounds (胚芽米/精米歩合/大吟醸/糠/千歯こき/足踏み脱穀機/籾摺り/耕作放棄地) that each need candidate creation before they can be linked, so even a notes-linking sweep stalls here until the domain vocabulary is harvested. Band unbroken ~06150→06617.
- **Tooling Backlog item 20 update 2026-07-25 (an important counter-datum — two priority notes-lanes were NOT no-op)**: two 2026-07-24/25 polish notes-lanes broke the long all-no-op streak on the same head-of-list basics (から/大事/茶色い/低い/も/と, +further basics) — all had a **real, template-required FUNCTIONS/USAGE overview section missing** (大事 also mixed-case headers); adding a concise, inline-linked overview raised scores **40–57→80–92**. Refines (does not overturn) the scorer-retirement debate: the low scores were **partly a real structural gap, not purely scorer noise** — the lane surfaces BOTH genuine missing-section gaps AND scorer-bug #1/#2 false positives, so the escalation becomes "fix the scorer + add a structured-note/section-presence credit," not "remove the lane."
- **§3 always-on capture**: コンバイン (seen in 06614 block) already exists as entry 30081; **雪ぐ すすぐ** "to cleanse (a disgrace); to vindicate", seen in 06614 恥辱, added as candidate C22531.
- **Activity A (light sync)**: refreshed `project/overview.md` General-tier count (27,077 tagged `general` + the 20 untiered 29181–29200, of 29,880 total as of 2026-07-25). **Activity E**: synced `backlog-queue.json` `unknown-semantic-tags` scope to the current detector reading (6,721). **Activity H (metrics trend) not due**: only 7 new `metrics-history.jsonl` lines (348 total) since the twenty-fourth refresh at 341 runs (threshold ≥10).
All 4 observations cleared.)_

_(2026-07-25 wiki (Routine v2, second run) harvest: processed all 15 unharvested observations from the 2026-07-25 new-entries, accuracy-review (17911–18345) and routine polish (frontier 06618–06631 + priority lane) runs. An unusually high-signal batch — **four genuinely new findings** rather than the usual reinforcement tail. Filed:
- **Tooling item 11 update 2026-07-25 (the strongest evidence yet, and it indicts the documented procedure)**: a polish run wrote **nine inline links with nonexistent target IDs** (00478_tomodachi, 09048_koukyuu, 09502_noni, …) and **all nine passed `validate.py` clean**; they surfaced only via an ad-hoc scan the run improvised against the set of entry filenames. The documented check — `validate.py --id X | grep -i "word link"`, prescribed in BOTH `CLAUDE.md` and `comprehensive_polish.md` — verifies nothing about target existence, so the sessions whose job is to improve linking are the ones silently introducing dead links. Item priority raised from "worth running once" to the cheapest high-value gate outstanding.
- **NEW Cleanup Priority 25 + NEW Tooling item 35 (fabricated conjugation tables from a mis-assigned verb class)**: 06624 甘える (ichidan) was tagged `verb-godan`, so its ENTIRE conjugation table was invented godan morphology (甘えらない/甘えります/甘えった); a dictionary-wide scan found a second real case in 09361 バックレる, contradicted by its own example (バックレた). Both fixed in-run via `add_conjugations.py --force`. The reading-shape heuristic has a permanent **31-entry** false-positive family (入る/返る compounds, 炒る/煎る — re-measured this run), so item 35 specifies the **self-contradiction detector** instead: flag a verb entry whose own examples contain a conjugated form its declared class cannot produce. No FP family, since the entry disagrees with itself. Queued `verb-class-fabricated-conjugation` as `needs-detector` (NOT batch-ready).
- **NEW Cleanup Priority 24 (inline-link base forms written with furigana braces)**: **39 entries** (verified this run) write `⟦{来|き}て→{来|く}る：00254_kuru⟧` instead of a plain-kanji base form. Genuinely mechanical-safe — the regex is anchored on both sides (`→` … `：`) so it cannot escape the base-form slot or touch the surface slot where braces are correct. Queued `inline-link-braced-base-form` (priority 24, batch_ready, scope 39).
- **NEW Cleanup Priority 26 (kanji-written auxiliary verbs in examples)**: 01092_oku wrote 〜て{置|お}く in 5 of its own examples while its notes used kana. Measured dictionary-wide (occurrences/entries): て行く 222/200, て来る 203/34, て見る 168/138, て置く 7/7. **Deliberately filed as NOT batch-ready**: those counts are a superset — the same strings are correct when the verb is the MAIN verb of a te-form sequence (持って{来|き}て) — so only the ておく row (7 entries) is a clean batch and the rest needs a documented house convention first. Queued `kanji-written-auxiliary-verbs` as `needs-decision`.
- **NEW Tooling item 34 (`comprehensive_polish.md:107` names two cross-reference types the schema rejects)**: the prompt tells the polisher to use `formality_variant` and `transitivity_pair`; `schema.json`'s enum admits neither, so following the prompt as written fails validation. The observation attributed this to `CLAUDE.md`, where the strings do **not** appear (verified this run) — the live source is `prompts/comprehensive_polish.md:107`, which is why it recurs: that is the prompt `polish` mode follows every run. **Reported as a `[skill]` observation on 2026-05-09 and never fixed** (wiki runs may not edit prompts) — routed explicitly to the curator with the one-line fix.
- **Tooling item 24 update (the furigana screener's noise is now DIAGNOSED, not just measured)**: the 17911–18345 screen quoted readings **cut off mid-word with a stray closing parenthesis** (`{配布物|はいふぶ)`, `{茶店|さて)`, `{防腐剤|ぼうふざ)`) and flagged the truncation it had itself produced; 20 flagged entries were verified against their files as carrying the full correct reading, and **~37 of 48 flags** trace to this one artifact (precision **1/48 ≈ 2%**). The stray `)` localises the bug to prompt-builder context assembly and quantifies the payoff: ~3/4 of all screening flags would vanish.
- **Tooling item 21 update (twelfth confirmation — first side-by-side throughput measurement)**: screening ran **~8 entries/min vs `review_accuracy.py`'s ~29/min** on identical input in the same run (3.6× gap; screening truncated at 421/490 while accuracy completed the full range). Same API, same host — so the bottleneck is the screener's serial request pattern, not the network. Practical cap **~350 entries/run**.
- **Tooling item 23 update (reinforcement + a new intake gap in the *good* lane)**: ~200 candidates scanned to curate a clean batch of 15 (the standard OCR/compositional junk families). The new datum: two **"seen in entry" priority candidates were variant readings of existing entries** — 雪ぐ/すすぐ duplicates 30089 (and the source entry actually uses そそぐ), 裏面/うらめん duplicates 18245 (裏面/りめん) — because the polish-path candidate logger never checks the reading against existing entries. `check_duplicate.py` already does exactly this check but runs one stage too late (at entry creation). Small fix; protects the one candidate lane that still has signal.
- **Cleanup P8 update (new "sense-vs-entry split" sub-family) + 2 Entry Follow-ups**: 06626 見栄 carried a sense 2 "kabuki dramatic pose" (three 見栄を切る examples) that is the entire subject of the existing entry 29012 見得 — removed and cross-linked in-run. The shape is invisible to whole-entry merge checks: the entries genuinely differ, only one *sense* is misplaced, so the comparison must be per-sense on top of `find_merge_candidates.py`'s existing reading grouping (reinforces Tooling item 7 with a worked example). Filed 01385_kimochi / 02485_kimochi (duplicate 気持ち entries) and 00969_mata (sense 3 "or" used bare また where または is required; fixed in-run, with the generalisation to other bare-adverb-with-compound-only-sense entries) to Entry Follow-ups.
- **Cleanup P21 update (the band is confirmed to continue PAST the frontier, with a first per-entry cost figure)**: 06627–06632 spot-checked at **zero `⟦⟧` coverage** — the create-era zero-link band does not end at the cursor, it simply has not been reached — and the run puts the frontier lane's cost at **10–15 min/entry** for a 9-example entry. At ~4–5 entries/run the frontier cannot outpace new-entry inflow, so the dedicated sweep is the only instrument that can close the band. Band unbroken ~06150 → at least 06632.
- **Cleanup P20 update (second run of the day)**: the off-vocab cohort continues into the **18250–18300** pocket (security/vision/speech/group/tourism/place/posture/strategy/event/shape/body/biology/reading); detector `unknown-semantic` **6,721 → 6,696**. Recorded the observing run's throughput judgment: where an accuracy-review is already pointed at a band, its tag flags convert at near-100% and should always be worked, even though the dedicated sweep remains higher-throughput per dollar. Mirrored in `backlog-queue.json`.
- **NEW Informational (Cleanup Backlog) + Expository Articles entry — `ている`**: verified **37 entries** carry `ている：noentry` in their ASPECT notes. Framed as a standing **curator decision** (grammar-form entries vs. a documented never-link convention vs. an article) rather than a backlog item a Routine run can work, and filed as a **High-priority article topic** — the cheapest option that serves the learner without changing what the dictionary is, with the 37 ASPECT notes as ready-made source material.
- **Activity E**: moved two P21 updates that the 2026-07-24 / 2026-07-25 wiki runs had appended to the **Priority 23** section into Priority 21 where they belong; synced `backlog-queue.json` (`unknown-semantic-tags` scope 6,721→6,696, three new items). **Activity A**: refreshed `project/overview.md` General-tier and total counts (27,092 / 29,895).
- **Activity H (metrics trend) — twenty-fifth refresh** of `topics/quality-metrics.md` (12 new metrics lines, 341→353 runs / ~9,133 adjudicated flags): the escalation-free window extends to a **second consecutive refresh — 26 straight runs (328–353)**, `tags` apply-among-decided **62.0%** (142/87) as the sweeps run the off-vocab cohort into 17911–18345, furigana screening **1.1%** (1/88) now diagnosed rather than merely observed, review queue set a **new floor at 12,496**, OpenRouter roughly doubled to ~$0.44/day (still <9% of cap), detectors `furigana_format` 1,032 / `artifacts` 12 / `tag_drift` 11,339 (unknown-semantic 6,696). The one metric moving the wrong way is **off-ledger** — the nine silent dead links above — and it was filed to Tooling item 11 this same run rather than logged as a fresh `[pattern]` observation, which would only round-trip back to the next harvest.
All 15 observations cleared.)_

_(2026-07-26 wiki (Routine v2) harvest: processed all **29** loose observations from three 2026-07-26 routine polish runs, the 2026-07-25 new-entries run, two accuracy-review sweeps (18346–18652 and 18653–19200), and a 21000–21999 systemic-fix sweep. Unusually productive: one observation was turned into a **fully-sized new defect class** by running the scan it implied, and a second long-diagnosed bug was **measured for the first time**.
- **NEW Cleanup P27 + major Tooling 11 update — dead inline-link target IDs, measured dictionary-wide.** Two runs reported writing bad target IDs that `validate.py` passed clean (10 in one run, 2 in another). Rather than file a fourth reinforcement, this run executed the dictionary-wide scan Tooling 11 has been requesting since 2026-06-10: **292 dead links / 144 distinct bad IDs / 160 entries**, out of 262,189 inline links (0.11%). **217 (74%) are unambiguous 1:1 repairs** via `word_id_lookup.json`; 74 are ambiguous homographs (こと/いる/から/後/体); 1 (逆転する) has no target at all. Two structural findings the per-run reports could not see: every occurrence falls in **00000–07999**, the inline-link-polished band (densest 05000–05999 at 112) — so the population is **iatrogenic, created by polishing rather than by entry creation** — and the failure mode is **number invention, not word confusion** (the romaji is right, only the digits are wrong: `00433_miru`→`00283_miru`), which is exactly why no semantic check sees it. Filed `blocked` in `backlog-queue.json` on the `validate.py` gate: repairing before the gate ships would simply refill.
- **Tooling 20 — scorer-bug #1 quantified, and the notes-lane debate settled.** Reported twice more from the entry side; measured directly here: `has_bare_kanji` counts inline-link *base forms* as bare kanji, mis-scoring **6,351 of the 6,555 entries (96.9%)** whose notes contain links — ~21% of the dictionary — and the penalty lands precisely on the *most-polished* entries, so `priority/notes.txt` is **inverted with respect to link coverage**. That is the mechanical explanation for the ~68-run no-op streak. With the lane now running **5/5 productive** for a second consecutive run past the closed-tier basics, the disposition becomes **fix the one-line scorer bug, keep the lane** (not retire it).
- **Two new Tooling items**: **36** — `verify_furigana.py` resolves through `entries_index.json` and so cannot see entries created earlier in the same session (fix: filesystem fallback, the convention `get_next_id.py` already follows); **37** — detector + skill rule for copula て-form `で` mislinked to the particle `で` (`元気で`/`頑固で` → `09496_da`, not `00502_de`).
- **Reviewer-noise items sharpened with counts**: **17** — the `general`-too-broad family counted for the first time at **95 instances in one 548-entry sweep** (28% flag rate), ~two-thirds of all tag-dimension noise; **24** — two more 100%-FP screens (49/49, 9/9) and both noise families confirmed **decidable without a model**; **26** — **9/9 formality FPs** where the entry's own REGISTER text already stated the register → prompt fix, else retire the dimension; **21** — first side-by-side throughput figures (~3–5 vs ~3 entries/min, halved when concurrent) plus a concrete **cursor-desync**: screening killed at 437/548 while accuracy finished, the shared cursor recorded the accuracy endpoint, and the un-screened tail is silently orphaned; **23** — the candidate purge specified as **three judgment-free rules**, and the seen-in-entry lane measured **self-feeding at ~10 in / 9 out per run** (it holds the pool, it cannot grow it).
- **Cohort extensions**: **P20** — off-vocab cohort unbroken to 19200, **and the model shown to be the wrong detector** (32 caught of 51 that a free set-membership scan found instantly → run `check_tag_drift.py --check unknown-semantic` first in every accuracy-review); **P21** — zero-link band unbroken ~06150→06649, with `・` bullets as a co-occurring template defect and a strong batch-sweep case (the block's vocabulary repeats, so lookups amortize); **P9** — density **~2× higher above ID 21000**, so scope must be estimated per-slice; **P17** and **P18** — new sub-families in the same **066xx** cohort as P21, arguing for one combined 06600–06700 sweep rather than three passes; **Tooling 8** — a fourth degenerate wrapper sub-pattern (Latin script left of the pipe).
- **Entry follow-ups**: **18554 訓読** (conflates くんどく with 訓読み — split is a curator call), **00475/00765/02640 やさしい** (three entries across two words), **04467_shichou** (bound morphemes routed through `noentry`, permanently unresolvable). Lint: marked the duplicate 気持ち filing and recorded its third report.
- **Activity A**: `project/overview.md` counts refreshed (29,935 / 27,132 general / ~116,900 examples / ~16,600 cross-refs). **Activity H — metrics trend NOT due**: 362 metrics lines vs the 353 covered by `topics/quality-metrics.md`, i.e. 9 new, below the ≥10 threshold.
- **Routed to the curator** (a `wiki` run may not touch prompts, skills, entries, or build scripts): the one-line `score_note_quality.py` fix; the `validate.py` link-resolution gate; `prompts/comprehensive_polish.md:107`'s two schema-invalid cross-reference types (**third** consecutive cycle — and the 2026-07-25 misattribution to `CLAUDE.md` has now propagated into the observation stream, re-verified false this run); and two `inline-word-links` skill rules (copula `で`, bound morphemes).
All 29 observations cleared.)_
_(2026-07-27 wiki (Routine v2) harvest: processed all 17 loose observations from the 2026-07-27 routine polish (00908–07441 priority lane / 06650–06655 frontier), systemic-fix (22000–23499) and accuracy-review (19701–19950) runs. Filed:
- **Cleanup Backlog new Priority 28** + **`backlog-queue.json` `notes-bullet-nakaguro` (needs-decision, batch_ready:false)**: mixed bullet markers inside `notes` — the older `・` convention measured dictionary-wide this session at **18,272 line-initial instances across 2,524 entries** (~1/12 of the dictionary). Normalization rule is doubly anchored (line-initial AND inside `notes` only, since `・` is genuine punctuation as a compound-name/loanword separator and as a mid-line list separator), but sequenced behind a count + 30-entry sample rather than swept blind.
- **Cleanup Backlog P20 update 2026-07-27**: the off-vocab band measured at **124 of 250 entries (49.6%)** in 19701–19950 (143 occurrences / 83 distinct off-list tags; 130 of the run's 131 flags). Operational finding: **the model is the wrong instrument** — the large families are 1:1 synonym renames `TAG_MIGRATION` covers only nine of, so the ~50 safe renames belong in the map and only the ~7% judgment-dependent residue (`safety`, `logic`, `degree`, … plus non-category labels `figurative`/`loanword`/`yojijukugo` to drop) belongs in a review.
- **Cleanup Backlog P17 update 2026-07-27**: a seventh formality sub-family — 〜甲斐 nouns auto-tagged `informal` (06653 やり甲斐, 06654 生き甲斐, both corrected to `neutral`). Notable for being a *morphological* rather than semantic cluster, which makes the detector cut unusually cheap.
- **Cleanup Backlog P21 update 2026-07-27**: zero-link band unbroken through **06655** (~fifteenth consecutive frontier confirmation), with `・` bullets co-occurring in the same notes fields — cross-linked to the new P28.
- **Tooling Backlog new item 38**: `review_accuracy.py --ids` overwrites `reviews/accuracy/{id}.json`, so a §4 self-check destroys the §A review record for exactly the entries that changed; fix is a `--phase` suffix that keeps the artifact tree joinable with `decisions.jsonl`'s `src` values.
- **Tooling Backlog new item 39**: cross-reference-pair tag consistency check (06528 連勝 `formal`/`action` vs 06529 連敗 `neutral`/`leisure`) — free, small population, and a disagreement proves *one of two* entries wrong, a far stronger prior than any single-entry tag heuristic. Natural home: `check_semantic_clusters.py`.
- **Tooling Backlog new item 40**: the conjugation-table-vs-headword invariant behind 22070 走り続ける, whose whole-word furigana wrapper hid the ichidan tail from `add_conjugations.py` and doubled the stem in all 33 generated forms — validating cleanly from creation (2026-04-04) until this week's wrapper sweep.
- **Tooling Backlog item 8 update 2026-07-27**: the no-pipe brace-span family finally measured (**887 instances / 616 entries**), with its two sub-shapes and its documented reject family (set notation, `{X}` placeholders, `{emotion}` labels). Mirrored as **`backlog-queue.json` `furigana-no-pipe-span` (needs-detector, scope 887)**.
- **Tooling Backlog item 24 update 2026-07-27**: a 102-entry screen at 13 flagged / **0 applicable**, the truncated-reading hallucination now the dominant family, ~5× slower than `review_accuracy.py` and throttling it when concurrent — plus the two deterministic fixes (stop scheduling screening past the accuracy frontier; drop flags whose quoted reading isn't verbatim in the file).
- **Tooling Backlog item 11 update 2026-07-27**: a *second* consecutive cycle in which a polish run improvised its own link checker and found real dead links (00494_aru + six wrong IDs) while `validate.py --id` printed "Entry is valid!".
- **Tooling Backlog item 6 update 2026-07-27**: the ~50-rename `TAG_MIGRATION` extension, plus a free `domain-tag-in-semantic-slot` sub-check (19769/19782/19798/19814/19847 carried `medical`/`legal`/`academic`/`business`/`technical` in the semantic slot).
- **Tooling Backlog item 19 update 2026-07-27**: four more dead `noentry` markers (03754 命令文→28285; 06529 スランプ→29125 / 喫する→29124 / 一勝→29129) plus 03682 百万人 as a splittable compound — the recurrence rate argues for the bulk re-resolve pass on a schedule rather than per-entry discovery.
- **Tooling Backlog item 20 update 2026-07-27**: the exact heading strings behind scorer bug #2 ("SIMILAR WORDS:" not satisfying *similar adjectives*, "REGIONAL USE:" not satisfying *usage*), and the argument that widening the matcher and documenting the expected headings in the `vocabulary-notes` skill are complements, not alternatives.
- **Tooling Backlog item 23 update 2026-07-27**: the candidate pool quantified — **~1,030 of 1,044** non-"seen in entry" candidates are corpus residue in four decidable families (inflected forms, numeral+counter, phrase fragments, coinages/mis-glosses), costing a 20-word new-entries run several hundred lines of hand-sifting to find seven usable words.
- **Tooling Backlog item 34 update 2026-07-27**: fourth consecutive report of the schema-invalid cross-reference types; the `CLAUDE.md` attribution **re-verified false** (grep over `CLAUDE.md`, `prompts/`, `.claude/`, `schema.json`: `formality_variant` occurs only at `prompts/comprehensive_polish.md:107`).
- **Entry Follow-ups**: **03794/12672 悪口** (same word under two standard readings — a variant-reading consolidation, not a delete; curator call on which reading leads) and **08169/17946 中火** (中火 is read ちゅうび; なかび is the reading of 中日, so 17946 is either a mis-created duplicate or an entry meant to be 中日 — notable because a 2026-07-20 furigana screen flagged its reading and the run *correctly* rejected the flag, the real defect being invisible from inside the entry).
- **Already filed by the observing run (no new action)**: the P9 no-pipe and over-wrapped-headword findings were written into Cleanup P9 by the 2026-07-27 systemic-fix run itself; this harvest added only their *tooling* counterparts (items 8 and 40).
- **Activity A**: `project/overview.md` counts refreshed (29,955 entries / 27,152 general). **Activity H — twenty-sixth metrics refresh** of `topics/quality-metrics.md` (16 new metrics lines, 353→369 runs / ~9,923 adjudicated flags): the 26-run escalation-free window ends at **2** single judgment calls, `tags` apply-among-decided climbs to **71.1%** on the 19701–19950 off-vocab cohort, furigana screening holds at **2.1%** (3/143), review queue sets a new floor at **12,352**, and OpenRouter's daily peak nearly doubles to **$0.86**. The refresh's headline is off-ledger for the second time running: the window's three largest defects (887 no-pipe brace spans, 18,272 nakaguro bullets, and 22070's four-months-corrupt conjugation table) were all found by string scans, not by the external reviewer — logged there as a maintenance principle rather than as a new `[pattern]` observation, since every instance is now a filed item.
- **Routed to the curator** (a `wiki` run may not touch prompts, skills, entries, or build scripts): `prompts/comprehensive_polish.md:107`'s two schema-invalid cross-reference types (**fourth** consecutive cycle); the exact-headings addition to the `vocabulary-notes` skill (item 20); and the two Entry Follow-ups above, both of which turn on a reading/headword decision that changes an entry's identity.
All 17 observations cleared.)_

_(2026-07-28 wiki (Routine v2) harvest: processed all **16** loose observations from the 2026-07-27 routine polish run (00908–07441 priority lane / 06656–06668 frontier), the 2026-07-28 accuracy-review (19951–20450), and the 2026-07-28 polish run. Three of the sixteen resolved long-open diagnoses rather than reinforcing them. Filed:
- **Tooling 20 — scorer bug #2's root cause found, and it is a substring match.** Reported without a mechanism since 2026-07-04 (まあ scored as `verb-godan`). `normalize_pos()` tests `'verb' in pos.split(',')[0]`, and **`"adverb"` contains `"verb"`** — so every `adverb, …` entry is scored against the verb template and required to have TRANSITIVITY/ASPECT/COMMON PATTERNS sections it cannot have (00266_maido stuck at 54 after a full rewrite). With bug #1 (6,351 entries mis-flagged for bare kanji) this **completes the diagnosis of the no-op streak** — the lane was fed entries that were already good *and* entries that could never be improved — and both halves are now one-line fixes in the same file. Escalated as a curator action, together with regenerating `priority/notes.txt` and resetting the cursor (the current position indexes a ranking the buggy scorer produced).
- **Tooling 24 — the FP mechanism located in the source, and the proposed lint beat the screener 7:1 in a head-to-head.** The truncation is the screening prompt's **`followed by:` context snippet, clipped at a fixed width** mid-`{kanji|reading}`; the model reads the fragment as the entry's reading. Measured twice the same day: 47/48 flags (~2%) on 19951–20388, and 7/18 on **brand-new** entries 30165–30175 — so the artifact is not a property of stale data. Separately, the deterministic charset scan this item has proposed since June was run by hand and found **8** Latin-letter readings dictionary-wide where the paid screener had found **one**, with zero false positives. Recommendation firmed: ship the lint as CI first; it is not a supplement to the screener but a strict improvement on this class.
- **Tooling 11 — third consecutive cycle, and the gate as filed is now shown to be insufficient.** Both new dead links point at **real entries for the wrong word** (何→`00294_motomoto`, でも→`09528_tanaka`), so they render as working links to unrelated pages — strictly worse than P27's 292 nonexistent IDs, which at least fail visibly. Existence-checking the target would not catch either; the complete check is **base-form agreement** (resolve the link's own base through `word_id_lookup.json` and warn when the declared ID isn't among the candidates), which the item's existing detect snippet already computes as a hint.
- **Tooling 17 — a *second* invented rule, changing the shape of the fix.** The 44%-flagged 19951–20450 sweep put **234 of 244 issues (96%) in the `tags` dimension**, and alongside the twenty-times-confirmed "too broad/narrow" family the reviewer asserted that **`verb-suru` entries must carry `action`** — a rule that exists nowhere. Two independently-invented rules suggest the model is inferring editorial policy from the tag distribution and enforcing it, which per-family suppression will never get ahead of; filed a **positive closed-scope** prompt clause to replace the growing prohibition list.
- **Tooling 19 — the drip is a clustered distribution, not a Poisson one.** Ten more stale `noentry` markers, **seven of them in a single entry** (05091_ryoukai: です/分かる/かかる/明日/時/メール/いい) plus 00587→27472, 03436→28570, and mis-split 06662. Old entries mark *everything* `noentry` and the markers go stale together, so the population is concentrated by entry age — larger than "hundreds", but cheaper to clear, and the detector should run **entry-major, oldest-first**.
- **Tooling 21 — thirteenth confirmation at the widest ratio yet (~6×)**: screening ~8–9/min vs `review_accuracy.py` ~55/min, i.e. **~55 min of wall clock for a 500-entry pass**, dominating the run. The screener's rate is invariant across every measurement since 2026-07-03 while the accuracy script's varies with the network — the signature of a fixed serial per-entry cost. Items 21 and 24 have converged: **cost and noise share one home in `review_runner.py`.**
- **NEW Tooling 41** — `manage_candidates.py` keys its duplicate check on (surface, reading) and so **cannot queue a homograph**: でも was refused as a duplicate of the conjunction 00925. The gap is self-concealing — the one mechanism for recording "this word needs an entry" refuses precisely the words whose absence is hardest to notice — and it converts every homograph gap into a permanent dead `noentry`.
- **NEW Cleanup P29** — adjective examples teaching a phrase where the language uses a set compound (×青い信号 for 青信号). Invisible to every check the project has, because the phrase is grammatical, well-formed, and faithfully translated; the defect is idiomaticity. Bounded to enumerable colour/temperature clusters. Also written up as a research finding in `research/collocations.md` (the *blocking* case of L1-incongruence, and why model-written examples are structurally prone to it).
- **NEW Cleanup P30 — RESOLVED in-run**: 8 Latin-letter furigana readings, class now empty; kept as a queue entry because it can refill and the check is free.
- **Cleanup P20 update** — the band holds at 44% into 19951–20450 (221/498), but the **mappable/unmappable split has inverted**: only 99 have a 1:1 target, 129 need a taxonomy decision, against ~7% judgment-dependent at 19701–19950 one band earlier. Two readings (different creation-batch vocabulary vs. the map absorbing the easy families as it grows) with different consequences; filed the cheap discriminating test — compare the distinct off-list tag *sets* of the two halves before sizing the next sweep.
- **Entry Follow-ups**: **00719/02574 込む** (duplicate lemma — plus the compound-forming suffix 〜込む as a genuinely third item with no entry, so the merge does not resolve the `noentry` that surfaced it); **でも** (particle, unqueueable per Tooling 41); **00475/00765/02640 やさしい** — two runs reported *opposite* entries as the offender, so this harvest read all three files: **both were right**, 00765 and 02640 are mirror images each documenting both words in full (ten examples apiece, several sentences literally shared), and 00475 is a third combined copy. Corrected the follow-up's table. 00304_nandemo needed no filing (fixed in-run, siblings verified clean).
- **Activity A**: `project/overview.md` counts refreshed (29,973 entries / 27,170 general). **Activity C**: deepened `research/collocations.md` with the set-compound finding. **Activity E**: `backlog-queue.json` resynced against a fresh `check_tag_drift.py --summary` (`unknown-semantic` 6,696→**6,218**, `sole-general` 3,876→**3,789**, `semantic-mismatch` 977→**825**, `concrete-noun-domain-mismatch` 6→**8**, `proverb-idiom-mismatch` 0→**1**, so that check is live again rather than exhausted) plus the two new items. **Activity H — metrics trend NOT due**: 374 metrics lines vs the 369 covered by `topics/quality-metrics.md`, i.e. 5 new, below the ≥10 threshold.
- **Routed to the curator** (a `wiki` run may not touch prompts, skills, entries, or build scripts): the two one-line `score_note_quality.py` fixes **plus the priority-file regeneration and cursor reset they require**; the `validate.py` base-form-agreement gate; the `review_runner.py` context-snippet fix and the Latin-letter CI lint; the `review_accuracy.py` closed-scope tag clause; and the three follow-ups above that turn on an entry-identity decision.
All 16 observations cleared.)_

_(2026-07-29 wiki (Routine v2) harvest: processed all **29** loose observations from the 2026-07-28 accuracy-review (20451–21050), the two 2026-07-28 polish runs, and the three 2026-07-29 runs (accuracy-review 20703–21300, new-entries 30203–30221, polish 06681–06683). **Three of them closed long-open curator items, and all three were verified in the source this run rather than taken on report.** Filed:
- **Tooling 20 — RESOLVED.** Both scorer one-liners shipped: `normalize_pos()` now uses a `\bverb\b` word-boundary test (so `"adverb"` no longer matches `verb`), and `has_bare_kanji()` strips `INLINE_LINK_TAIL_PATTERN` before the furigana pattern. Blast radius of the two bugs together: **6,529 of 29,993 entries (22%) mis-scored**; 1,039 adverb-first entries, of which 334 changed template. Priorities regenerated, cursor reset (now `line: 57`). Recorded the standing caveat that **every pre-2026-07-28 priority-lane conclusion was drawn against the buggy ranking** — including this item's own staleness hypothesis, which is therefore re-opened rather than answered. 25 days from first symptom to a two-line fix.
- **Tooling 34 — RESOLVED after 81 days and five cycles.** `prompts/comprehensive_polish.md:107` now lists only schema-valid cross-reference types, points at `build/constants.py`, and names `transitivity_pair`/`formality_variant` explicitly as invalid. Verified by grep: the two strings now occur nowhere else in the repo.
- **Tooling 11 — the corpus swept, and the item finally has a number**: **292 dead inline links across 160 entries, 144 distinct non-existent IDs** (`00347_de` ×47, `00421_de` ×12, `00511_mo` ×10 — pre-renumbering stragglers). Reframed the ask as a **ratchet** (baseline the 292, fail on new) so it ships without waiting on the cleanup, and kept the 2026-07-28 finding that existence-checking is only half the gate — base-form agreement is the half that catches links pointing at real entries for the wrong word.
- **Tooling 19 — the first case where the decay was self-inflicted inside the Routine.** A `new-entries` run created 30216/30217 (十四日/二十四日) in the same 24 hours a polish run was reading 02985's `noentry` markers for those exact words. Reframed: the detector is not deferrable cleanup, it is **the missing back-edge of the entry-creation loop**, and the cheap version belongs at the end of every `new-entries` run over the ~20 words it just wrote.
- **Tooling 21 — a concrete API replaces the vague ask.** A run sharded `review_accuracy.py` by disjoint `--range` across concurrent processes and it worked (per-entry output files are shard-safe); only `--budget` division is manual. Filed as a **`--workers N`** flag, with the sequencing caveat that parallelising the screener before taking item 24's deterministic substitution buys throughput on a ~3–5%-precision pass.
- **Tooling 24 — two more measurements (3%, ~5%), and a true-positive class that argues against retiring the screener outright.** The truncated-`followed by:` artifact is now diagnostic on sight (`{分別|ふんべ)`, `{発狂|はっ)` — stray `)` closing a clipped span). But the same pass caught **20908's `{急|きゅう}がれている`** — 急 wrapped with its on'yomi where the verb is 急ぐ — which no charset lint can see, since every character is in the right script. Proposed a third narrow deterministic check (on'yomi reading + inflectional okurigana) that would have caught it.
- **Tooling 23 — the pool measured as two pools.** `seen in entry` candidates: 12–14 at a time, ~86% write rate. Corpus remainder: ~1,000, failing in three separable ways (hallucinated non-words / free syntax / transparent compounds). Sharpest statement of the cost: **the selector's `candidates_low` signal reads 1,021 while the writable pool is 12** — the Routine's low-candidate alarm is measuring the wrong number by two orders of magnitude.
- **Tooling 28 — counter-evidence.** Re-ran all four detectors for the queue resync: `artifact-missing-target-id` (recorded `resolved`, 0) is at **12**, and `example-headword-missing` (recorded 0) is at **33**. Scope-0 standing checks refill as the dictionary grows into them, so "skip scope-0 items" as filed would have hidden both indefinitely; proposed a stale-count-aware variant (`scope_measured_at`; treat a zero older than ~7 days as unknown).
- **NEW Tooling 42** (container image lacks `jsonschema` and `pytest` — the second half means **no unattended run has ever executed `build/tests/`**, which bounds what a Routine may safely ship); **NEW Tooling 43** (`check_duplicate.py` returned `OK` for のこぎり and 折りたたみ傘, both plain orthographic variants of 05477/20390 — a reading-identical hit needs a `LIKELY VARIANT` verdict, not a footnote; inverted failure mode of item 41, same (surface, reading) identity key); **NEW Tooling 44** (consistency check for non-neutral `formality` with no REGISTER note).
- **Cleanup P20 update** — the two bands measured at **40%** (237/599) and **27%** (159/598) off-vocab, and the run recorded the **~19-pair 1:1 migration table** that would mechanise most of the remaining 5,939. Also the durable distinction: an off-list tag naming a *category* is mappable; **`place`**, a superordinate splitting between `building` and `geography` by headword, never is.
- **Cleanup P17 update** — the class splits in two: `formal` *contradicted by the entry's own notes* (adjudicable today; 06682 じわじわ fixed in-run, plus the high-precision onomatopoeia∧formal prior) versus `formal` with **no register statement at all** (21031, 21146, 21258, 21265, 21279 — correctly rejected by policy and therefore **re-flagged forever**; that half needs Tooling 44, not adjudication).
- **Cleanup P21 update** — the frontier's link-free stretch mapped ahead of the lane (06678–06680, 06973/06981, and all of 06681–06690), with a **pace warning: ~3–4 entries per run, not the usual rate**, since half-linked is worse than untouched.
- **Cleanup P24 update + NEW P32** — the finding that reframes both: **`docs/styles.css:245` renders `content: attr(data-baseform)` as the hover tooltip**, so inline-link baseforms are *user-visible*. **254 links / 39 entries** show literal `{漢字|かんじ}`; **3,567 links / 1,712 entries** show kana where the dictionary form belongs. Both fixable from `word_id_lookup.json` touching only link metadata — among the few genuine candidates for §B's mechanical exception.
- **NEW Cleanup P31** (redundant leading conjugation bullets duplicating the rendered table; sequence *after* P21 on the same cohort, since removing them raises the score of entries that still have zero links).
- **Entry Follow-up 20891 {紆余|うよ}** — the entry's note says the word is "rarely used on its own", and examples 1–2 use it standalone. The gloss flag was correctly rejected (the caveat is present), so the defect is invisible to the dimension that found it: prose and examples each right in isolation, wrong together.
- **[C] Deepened `topics/furigana-wrapper-anomalies.md`** with the measured 23500–23999 slice: 100 of 110 findings were pure-kana wrappers *in notes*; the four genuinely-damaged strings all carried **`suggestion: null`** (so sort nulls **first**, not last); empty-reading wrappers clustered in the contiguous 23798–23809 creation run, so linear extrapolation over-counts. Plus the 丸ノコ mixed-script trap.
- **[A]** `project/overview.md` refreshed — **the dictionary crossed 30,000 entries**: 30,012 / 27,209 general / 117,198 examples / 16,821 cross-references.
- **[E]** `backlog-queue.json` resynced against fresh detector runs (`unknown-semantic` 6,218→**5,939** — the first refresh where the sweeps clearly outrun new-entry growth in that class; `sole-general` 3,789→3,791; `semantic-mismatch` 825→834; wrappers 761→763) plus the two refills above and the new P31 item.
- **[H] Twenty-seventh metrics refresh** (383 runs, 14 new lines): `tags` apply-among-decided a **new series high 73.9%**; furigana screening **5.4%**; **the largest escalation event in the series at 162** — 161 of them the single "off-vocab tag, no destination in a 9-pair map" cause; and **the first rise in the review queue** (12,634→12,915, no new floor). Added findings **10** (the queue's convergence rate is bounded by the sweep's own apply rate — it falls fastest when the reviewer finds nothing) and **11** (escalation volume is a queue signal, not a quality signal; weight by distinct cause).
- **Routed to the curator** (a `wiki` run may not modify prompts, skills, entries, or build scripts): the `TAG_MIGRATION` extension (the 19-pair table is written out and ready); the ratcheted link-target check in `validate.py` plus its base-form-agreement half; the `review_runner.py` context-snippet fix; the `--workers N` flag; the image's missing `jsonschema`/`pytest`; the `check_duplicate.py` verdict change; the Tooling 44 consistency rule; the P24/P32 baseform sweep; and 20891 紆余, which turns on an entry-identity decision.
All 29 observations cleared.)_

## 2026-07-30 (routine wiki harvest — all prior observations cleared)

_(Harvested by the 2026-07-30 routine `wiki` run: 21 observations from the 2026-07-29 wiki
harvest's own raised notes, the 2026-07-29 polish and systemic-fix runs, the 2026-07-30 polish
run, and the 2026-07-30 accuracy-review. Filed as: **Tooling 24** context-snippet half RESOLVED
(the four-cycle screener FP family fixed at source — a 10-char context window cutting inside
`{kanji|reading}`, with the annotation's `)` reading as the wrapper's `}`); **Tooling 19**
(`manage_candidates.py sync` already computes the stale-`noentry` work list as a side effect);
**Tooling 23** (the writable candidate pool reached zero; `candidates_low` is anti-correlated);
**Tooling 6** (275 off-vocab tags over ~100 distinct strings — map the head, review the tail,
gate the inflow); **Tooling 43** (okurigana variants enter the queue as new words);
**new Tooling 45** (extend the ledger's `n` aggregation to `flag` decisions), **46** (the
reviewer missed ~11% of a set-membership class), **47** (cross-reference `headword` fields are
scanned by no furigana instrument — 7 genuine defects found via the self-checking `reading`
field); **new Cleanup P33** (77 entries whose notes say ONOMATOPOEIA but whose tags omit it);
**Cleanup P9** (the katakana wrapper check already exists as `pure-kana`, 258 of 373 — split the
subpattern), **P13**, **P21**; **Entry Follow-up** for the conditional particle ば. The
queue-depth and metrics-finding observations needed no new action — both were already written up
as findings 10 and 11 on `topics/quality-metrics.md`. New page: `topics/instrument-defects.md`.
All 21 observations cleared.)_

## 2026-07-30 (routine wiki harvest, run 2 — all prior observations cleared)

_(Harvested by the second 2026-07-30 routine `wiki` run: 19 observations from that day's own §7
CI-gate note, the two polish runs (frontier 06694–06697 and 06698–06704), the new-entries run, and
the accuracy-review run. Four of them were **measured against the corpus before filing**, which
changed three of the recommendations:
- **new Tooling 51** — the proposed one-line schema `required: [target_id]` on cross-references
  **would have broken 59 intentional refs**: of 64 target-less reference objects dictionary-wide,
  59 carry a `label` and are deliberate pointers to entry-less words; only **5** are defects
  (06057/06060/06063/29601/29610). The rule the schema wants is "`target_id` **or** `label`".
- **new Cleanup P34** — sole-`action`-on-a-verb, proposed as a frontier-band observation, is
  **2,085 entries** dictionary-wide (~7%), the largest tag family after sole-`general`. Invisible
  to every detector because `action` *is* in `VALID_SEMANTIC`: the defect is tautology, not
  invalidity.
- **Tooling 44 update** — the formality-contradicts-its-own-REGISTER-note check is **6 entries** at
  high precision when anchored to the position of the word in the REGISTER line, and **1,238** of
  mostly noise when not. The anchor is the whole check.
- **Cleanup P24 update** — the braced-base-form family re-measured at **36 entries**, and found for
  the *third* time by a *third* run that did not know the item existed. Promoted in
  `backlog-queue.json` from priority 24 to 5 and its duplicate (`link-baseform-braces`) marked as
  such: batch-ready, provably-safe, user-visible, 36 entries wide, worked zero times.
Also filed: **new Tooling 48** (the §7 CI gate cannot distinguish "CI is slow" from "CI never
started" — and its `actions_list` cross-check *agreed with it when it was wrong*; added as case 7
on `topics/instrument-defects.md`, the first in the merge path); **new Tooling 49** (read-only
inline-link *suggester* — the measured 90/10 lookup-to-judgment split on 06702 is the argument);
**new Tooling 50** (`find_missing_furigana.py --json` accepted but not machine-readable);
**new Tooling 52** (does `check_semantic_clusters.py` count a `prominent_see_also` mention as
satisfying the pair requirement? 407 entries have the suspicious combination); **Tooling 24
update** — the post-fix screener measurement this item asked for arrived: **0 applied of 29 across
three consecutive post-fix runs**, plus a self-refuting flag (22097, expected == provided) and the
screener now rate-limiting `accuracy-review` at ~1.9 entries/min vs the accuracy pass's ~3.4 —
recommendation is now **retire or heavily downsample**; **Tooling 6 update** (the reviewer's `tags`
dimension is a source of *destinations*, not just detections: 34 tags resolved, one block's curator
escalation cut 87→46 — run a `--dimensions tags` sweep over the `needs_curator.txt` backlog before
asking the curator, with a standing rejection of `→ general` suggestions); **Cleanup P11**
(wrong-category sole tags are dense at the frontier, 3 of 4 entries, not only in the 5700–6340
block), **P13** (a quarter of reviewer tag suggestions push off-vocab tags into `general` — a
taxonomy question about spatial/metadata concepts, not 100 per-entry ones), **P21** (band confirmed
unbroken ~06150→06704; entries too large for a slot should be filed, not half-linked), **P31** (the
detector specified: notes line matching `(ない|ます|て|た)\s*\(` *while `conjugation` is
populated*; band signature = zero links + `・` bullets + duplicate conjugation block, one cohort,
three queues); **Entry Follow-up** 06703_furikiru (15 examples, zero links, core tier — deliberately
skipped rather than half-linked); **topics/cross-references.md** gained the two field-level traps
(katakana headword needs a *transliterated* hiragana `reading`; prose + `prominent_see_also` is not
a substitute for the structured pair link). `backlog-queue.json` gained four items
(`tag-sole-action-verb`, `crossref-missing-target-id-unlabeled`, `notes-duplicate-conjugation-block`,
`tag-formality-contradicts-register-note`).
**Closed with no action**: the variant-okurigana finding (00463 分かる listing `{解|わ}かる`) — the
run grepped the corpus and found **0 remaining**, a one-off rather than a family.
**[skill] recommendations (log only, not acted on here)**: `vocabulary-notes` — kanji named as
objects of discussion in English etymology prose ("the 仮 element") still need furigana wrappers,
4 of 18 new entries missed this; `cross-reference-entry` — a katakana headword's `reading` must be
transliterated to hiragana, not copied.
All 19 observations cleared.)_
## 2026-08-01 (routine wiki harvest — all prior observations cleared)

_(Harvested by the 2026-08-01 routine `wiki` run: 31 observations from the two 2026-07-31
accuracy-review runs, the two 2026-07-31 polish runs, the 2026-07-31 systemic-fix run, the
2026-08-01 polish run, and the previous harvest's own raised notes. **Two observations that
proposed new backlog items were measured against the corpus before filing, and the measurements
went in opposite directions:**
- **new Cleanup P35** — stale `noentry` inline links, filed as "estimated hundreds", measured at
  **3,797 of 7,320 (52%) now resolving**. Of those, **2,887 have a full headword match with
  exactly one candidate entry** (mechanical, near-1.0 precision) and **883 match only a single
  character or a reading alone** — homograph traps (角→つの when the text means かど; ば→場 when
  it means the conditional particle) that the naive sweep would have written as wrong links.
  **85% point at target entries in bands 26000+**, i.e. the population was created by the last
  few months of `new-entries` runs and is still growing, which makes Tooling 19's
  `manage_candidates.py sync` hook the half that matters. Queued as
  `inline-link-stale-noentry`, priority 2, batch-ready.
- **the zero-inline-link observation CLOSED with no action** — two runs filed a frontier block as
  "a creation batch that predates the inline-link requirement" and proposed a
  `check_link_coverage.py` detector plus a targeted backfill. The band counts show no batch:
  0-1.2% zero-link below ID 06000, 62.7% in 06000-07999 (the frontier sits at 06723), ~100%
  above 08000, with essentially all 265,750 links below ID 08000. It is a **cliff at the polish
  frontier**; `CLAUDE.md` already forbids linking at creation time, so the frontier lane *is* the
  backfill and the proposed detector would report "77% of the dictionary". Recorded as a Cleanup
  Informational so it is not filed a fourth time.

Also filed: **new page `topics/inline-link-integrity.md`** (all six link defect/coverage classes
with measured scopes, plus the strategic finding that 23,294 unlinked entries against a lane
advancing 4-8 entries/run cannot be closed by the lane — Tooling 49's read-only suggester is the
only filed item attacking the ~90% of a linking slot that is dictionary lookup);
**`topics/homographs.md` deepened** with neighbour substitution across three instruments in one
week (reviewer → homophone 講読/購読; reviewer → homograph 激高/げきたか vs げきこう and 悪感/あくかん
vs おかん, 4 and 5 error flags, all rejected; corpus → 87 links pointing at homophones' entries),
with the prediction that an entry documenting a homograph's minority reading will reliably draw a
full sweep of error-severity flags, and the corollary that a rejected flag is still a coverage
signal (激高/げきこう was genuinely missing → C22661; 悪寒/おかん already at 12670);
**`topics/register.md` gained the datedness gap** (23060 外套 — `formal` is a register axis,
datedness a currency axis; curator decision, a Routine cannot add a schema field);
**new Tooling 53** (`review_accuracy.py` wrote an empty `description` on all 26 issues in one
run), **54** (candidate-list noise filter — ~1 usable headword per 10 outside `seen in entry`),
**55** (detector for contrast words named in notes prose but absent from `cross_references`);
**Tooling 24 update** (fourth and fifth consecutive post-fix screener runs at zero yield —
cumulative 0 applied of ~35 across five runs — and the shared cursor means its ~2 entries/min
pins the accuracy pass's ~13), **Tooling 46 update** (two more blocks: 110 of 118 and 38 of 54
reviewer tag flags were already found by the free `VALID_SEMANTIC` diff — five consecutive blocks
agree that the free scan is the detector and the paid pass a destination oracle);
**Cleanup P31 update** (the na-adjective half confirmed — all eight of 06705-06712; blocked on a
curator decision, not on detection); **Entry Follow-ups** for 00759 飛ぶ (only 'fly' and 'jump';
missing 帽子が飛ぶ / ページが飛ぶ / データが飛ぶ / 現場に飛ぶ, and two 'jump' examples were wrong
enough to rewrite), 00711 かかる (missing 罠にかかる and 病気にかかる, which 06716 まんまと has to
link to it anyway), 06718 かりかり, and the calendar family's 9 remaining entries (queued as
`crossref-calendar-family`).
**Carried forward without an owner**: the two adverse metrics from the twenty-eighth refresh —
the rising review queue and the 337-item curator-escalation backlog — remain open questions for
the curator rather than items a Routine run can work.
All 31 observations cleared.)_

_(Harvested by the 2026-08-02 routine `wiki` run: all 25 loose observations from the 2026-08-01 wiki run's own §7 CI gate, the two 2026-08-01 polish runs, the 2026-08-01 systemic-fix run, the 2026-08-01 new-entries run, and the 2026-08-01 accuracy-review run. Filed:
- **Cleanup P36 (new)** + **Tooling 56 (new)** + queue item `headword-missing-furigana`: bare-kanji headwords. The systemic-fix run reported one entry (27889); the harvest measured **248**, against 25,773 braced (99.05% of kanji-bearing headwords). Renders the page `<h1>` without ruby; invisible to `validate.py`, `find_missing_furigana.py` and the screener. **Active, not legacy** — 126 created 2026-07, 13 in 2026-08, newest block 30298–30317 — so the ratchet (Tooling 56) matters more than the sweep. 197 of 248 are a provably safe `{headword|reading}` rewrite.
- **Cleanup P20 update** + **Tooling 6 update**: the dictionary-wide off-vocab tag measurement — 4,900 instances / 3,874 entries / **818 labels** (345 singletons). **The nine mappings already in `TAG_MIGRATION` cover 660 live instances (13.5%) and have never been swept**, while runs migrate 35–104 apiece by paid review. 46.7% of the residue sits *inside* ranges accuracy-review already covered. Three-step sequencing filed (sweep the shipped nine → extend to top-50 → escalate the ~2,500 tail as one taxonomy decision).
- **Cleanup P37 (new)** + queue item `tag-politeness-polite-on-plain-vocab`: 174 `polite` entries remain, but 99 carry an overt honorific marker and a sample of the other 75 is largely correct (こちら-series, すみません, よろしく) — a per-entry review of a few dozen, **not** the sweep the observation proposed. The instrument finding is the larger one: `check_tag_drift --check politeness-unsupported` reports **0** because its predicate only tests humble/honorific, so it was green through the whole batch defect.
- **Tooling 48 update (third failure mode)**: `get_check_runs` served a stale `in_progress` for ~19 minutes on a check that had completed in 57 seconds. A pending reading is not evidence the check is pending. The stale payloads omitted `completed_at` entirely — that absence, plus an old `started_at`, is a one-line staleness predicate that would have merged PR #3084 on the third poll.
- **`topics/inline-link-integrity.md` — new section "The unlinkable residue"**: bound morphemes, copula/auxiliary inflections, morphemes whose surface form is already occupied, and metalinguistic mentions, unified as *Japanese that is not a word-token*. Measured: `⟦で→です⟧` occurs **0** times against 2,384 links to `だ`, and only **225** polished examples (0.6%) contain an unlinked て-form `で、` — so the cost is rediscovery, not corpus damage, and the fix is four lines in a skill file.
- **Tooling 57 (new)**: closed-paradigm cross-reference symmetry (demonstratives, the ない family, the calendar series) — three runs, one failure, and a declared-paradigm table cannot produce false positives.
- **Tooling 58/59/60/61/62 (new)**: review-cursor advance rule (the cursor regressed 23608→22900; it should point at the first entry with no `reviews/accuracy` file, which also exposes the holes below the frontier); `check_link_baseform.py` should suppress reading-changing proposals and document `--by-base`; **`onomatopoeia` is valid in both `pos` and `semantic` and the corpus uses both (172/116/71 overlap) — the convention the observation assumed does not exist**, and Cleanup P33 and the proposed reviewer-prompt rule now pull in opposite directions until the curator decides; i-adjective duplicate-conjugation blocks; and `find_missing_furigana.py` cannot tell "wrap this" from "rewrite this".
- **Tooling 21 update**: the screener is serial and `review_accuracy.py` is concurrent — 566 entries in ~75 min vs ~13 min — so `--workers` is not a symmetric ask.
- **Entry Follow-ups**: the 00680–00760 calendar band (naked series lists in notes; same ~20 entries as two other filings, cheaper as one pass); prohibitive sentence-final な, a real gap the candidate tooling actively prevents recording; and **the 義-family invented address forms measured clear — zero `{義|ぎ}の` remain**, closed so it is not investigated a third time.
- **Activity H — twenty-ninth metrics refresh** (411 runs): both adverse metrics reversed (escalations 175→0, queue 13,375→13,172), furigana screening hit six consecutive zero-precision windows, and a new adverse metric appeared underneath — see the observation below.
All 25 observations cleared.)_

_(Harvested by the 2026-08-02 routine `wiki` run (second of the day): all 18 loose observations from the metrics-refresh note, the two 2026-08-02 polish runs, the 2026-08-02 accuracy-review run, and the 2026-08-02 new-entries run. **Two observations were measured against the corpus before filing, and both came back smaller and better-shaped than proposed:**
- **`noentry` markers that were *never* correct** — proposed as a new detector after `01004_tsu` marked 一二三四五六八九 `noentry` when all eight are basic-tier entries older than the marker. Measured by comparing each resolving marker's target `created` date against the source entry's: **447 markers in 317 entries were wrong when written** (a floor, not an estimate) against **3,362 that genuinely went stale**. The wrong-when-written subclass is **closed** — 12/13/35/78/97/45/21 by ID band up to 06999 and **zero above 07000**, because above the polish frontier there are no links at all — while the stale class grows with every `new-entries` run. 301 of the 447 meet the existing A1/A2 mechanical criterion. **No second detector filed**: it is Cleanup P35's scan with one extra `wrong_when_written` column, which removes a check rather than adding one. Failure mode confirmed from the samples (the linker looked up the surface form, not the lemma: 形→`02193_katachi`, 間→`00914_aida`, 家→`00612_ie`).
- **the `Xする` link-label convention** — filed as "worth a decision before a sweep". Measured: 822 links target a real `Xする` entry, 441 label the base `Xする` while targeting the bare noun — but **174 of those 441 have no `Xする` entry to point at**, so a "label must match the target" rule would delete a する the sentence actually contains. Only 267 are decidable, and only the "prefer the する entry where one exists" option is a sweep. Filed as a **Cleanup Informational** with the three coherent options, since the decision is the curator's.

Also filed: **new Cleanup P38** + queue item `tag-lexical-family-incoherence` — tableware measured at **32 vessel entries carrying 12 distinct tag-sets with no plurality** (7 `["general"]`, 7 `["tool"]`, 6 `["food"]`, 3 `["culture","food"]`, nine one-offs of which five use off-vocabulary labels), generalising the observing run's four-皿 fix; the shape is Tooling 57's closed-paradigm argument applied to lexical families, and it needs 2–3 more families sized before an instrument is worth building. **Cleanup P20 update** — the accuracy-review run's migration-map split into *forced* renames (destination follows from the tag name) and *context-dependent* labels (no entry-independent destination; the first-draft map produced `education` for 立証, `nature` for 焼却炉, `time-season` for ゲレンデ, `business` for 溶鉱炉), resolved by the asymmetry that **dropping an off-vocab tag never adds a false claim while migrating one can** — so `drop` is the safe default for that class, and step 2 should extend the map with forced renames only, not the top 50 by frequency; plus the named `interrogative` residue (3 entries: 00534, 00543, 23898). **New Tooling 63** (`validate_tags.py` collapses 13,037 warnings into one number — second harvest running to write the same throwaway script), **64** (`manage_candidates.py add` does not echo the rejected word or say entry-vs-candidate), **65** (`validate.py` accepts a link whose base form contradicts its target — これ→`00959_kiiroi` and 同じ→`00591_isogashii` both validated cleanly; the comparison already exists in `check_link_baseform.py`, what is missing is the ratchet). **Tooling 24 update** — a fourth post-fix run at zero precision with the itemised disposition (4 documented false-positive families, 1 毎年 variant, 1 self-refuting flag, 1 escalated), and the rate gap at ~1.4 vs ~7 entries/min. **Tooling 54 update** — the ~1-in-10 usable-candidate ratio measured a second time the same way (15 good "seen in entry", 7 hand-picked from ~990), with the note that teaching the selector to score changes *reporting*, not supply. **`topics/inline-link-integrity.md`** gained both measurements plus the partial-vs-zero coverage distinction (below the frontier an entry shows the linker its own conventions; above it every token is an open question — which is why the 4–8 entries/run figure is the right one to plan against). **`topics/deterministic-vs-semantic-tasks.md` deepened** (first update since April) with a measured sort of the four paid review dimensions by whether *detection* is mechanical: `tags` (free scan finds 110/118 and 38/54 of what the reviewer flags — paying for detection is waste), `translation` (the 23893 romaji-in-English and 23894 contradicted-translation defects are truth-conditional and irreducibly semantic — this is what the money is for), `furigana` (six zero-precision windows: *semantic* does not imply *worth a model*). **Entry Follow-ups** for 06742 告白 (告白記 removed; 告白文/告白録 are the likely intents, worth one second opinion) and 04477 大皿 (`→得：07739_otoku` — label and target are different words). **The 06000–07999 zero-link block was filed a fourth and fifth time** and is marked as such on the existing Informational so it is not filed a sixth.
**Carried forward without an owner**: the `Xする` convention decision; the P20 step-1 sweep of the nine shipped `TAG_MIGRATION` mappings, still unswept after three harvests recommending it; and the frontier-vs-growth rate gap from the twenty-ninth metrics refresh, which remains a scheduling decision rather than Routine work.
All 18 observations cleared.)_

_(Harvested by the 2026-08-03 routine `wiki` run: all 22 loose observations from the 2026-08-02 accuracy-review (23908–24500), the 2026-08-02 polish run, and the 2026-08-03 accuracy-review (24501–25100). **Three observations were measured against the corpus before filing; two came back with a different shape than proposed and one came back empty:**
- **`explanation` that is a verbatim copy of `gloss`** — proposed as a one-line detector after 24542 突出 and 24544 可憐. Measured: **201 senses in 179 entries** of 36,153 senses carrying an explanation, with **zero** further hits under normalised comparison, and — the useful part — **zero occurrences outside six contiguous creation blocks** (04470–04563 from 2026-01; 24159–24188, 24539–24558, 24786–24815, 25222–25245, 25301–25330 from 2026-04). Filed as **new Cleanup P39** + queue item `definition-explanation-duplicates-gloss` (batch_ready) + **Tooling 68**. The fix is safe by construction: `schema.json` requires only `sense_number` and `gloss`, so dropping a verbatim duplicate removes no information — the same drop-vs-migrate asymmetry the tag work established.
- **inline links whose surface reading disagrees with the target's reading** — proposed from a 20-entry number/date repair ({十|とお}→`00708_juu`, {間|かん}→`00914_aida`). Measured across all 266,899 links: the naive rule returns **28,906** hits and is unusable (inflection: した→する ×1,016). Restricting to non-conjugating targets and stripping particle tails leaves **2,113**; requiring that **an entry with exactly the surface reading exists** leaves **998** — the shippable slice, and it reproduces the reported family exactly (何/なん, 会社/がいしゃ, 通り/どおり, では). Filed as **Tooling 66** with the ±3 adjacent-ID slip variant, plus a **P35 update** noting the three angles are one cluster.
- **`〜の前で` where `〜の前に` is meant** — proposed as a detector after fixing 06757. Measured: **100 occurrences in 90 entries, not one** with an event/temporal noun in front. Every remaining instance is the correct locative (上司の前で, 仏壇の前で). Filed as a Cleanup **Informational: no detector, no sweep**, so it is not re-proposed.

Also filed: **Cleanup P20 update** — the drop-vs-migrate rule promoted from principle to procedure after its first deliberate test (the 24501–25100 run split 138 labels into forced renames vs context-dependent, audited the finished diff, and caught **8 wrong destinations, all context-dependent, zero forced renames** — `place`→`building` turning パリ into a building), plus the density-holding-at-40–53%-for-three-blocks datum and the finding that the reviewer independently caught one of the run's own migrations (`math`→`number` on 直方体). **Cleanup P38 update** — the counter/day-of-month sole-`general` retagging is the **second lexical family**, and unlike tableware it is *not* blocked on a taxonomy decision, so closed enumerable paradigms are where the family-aware detector should start. **Cleanup P37 update** — register drift and tag-vocabulary drift **dissociate**: 24501–25100 carried 1 politeness and 1 sole-`general` defect in 600 entries against 41% off-vocabulary tags, so register sweeps should work up from low IDs and tag sweeps down from high ones. **Tooling 24 update** — two more zero windows (seventh consecutive; ~0 of ~86 post-fix) with throughput at **~1.3–1.4 entries/min vs ~3 for the accuracy pass**, and the false positives now collapsed to two regex-shaped families (okurigana reading-splits; katakana adjacency) — three runs have now independently recommended gating or retiring the pass. **Tooling 54 update** — the candidate variant-orthography check measured: reading-match alone returns 28 hits that are mostly homophones, but **shared reading AND ≥1 shared character returns 13, of which ~11 are actionable**. **Tooling 59 update** — the reading test is a *triage axis*, not just a suppression rule (56 items → 44 fast + 12 careful), and rewriting to `noentry` plus a candidate is the honest fix when no correct target exists. **New Tooling 67** — a per-range off-vocabulary tag *density* report, because the CI ratchet is a gate and cannot target. **Tooling 20 update** — the first post-scorer-fix priority lane found real work, and what it found was **inventory-shaped notes** (SIMILAR WORDS lists with no contrasts), not missing ones. **Entry Follow-ups** for 24314 等身 (bound morpheme; headword change is a curator/URL decision) and 07994 陳謝 (off-vocab `apology`/`official`, sweep with its block).
**Reinforcement only**: the 06700s zero-inline-link frontier was filed for the sixth and seventh time and is already marked as such on the existing Informational.
**Activity H (metrics trend) — thirtieth refresh** of `topics/quality-metrics.md` (12 new lines, 411→423 runs): `tags` back to **91.5%** apply-among-decided, confirming last refresh's cohort reading; new queue floor **12,625**; escalations still closed at 2; furigana screening's seventh zero window; and the frontier-vs-growth gap **reproduced** (+40 entries vs +19 frontier IDs), which is logged below as the one metric moving the wrong way.
All 22 observations cleared.)_

_(Harvested by the 2026-08-04 routine `wiki` run: all 27 loose observations from the 2026-08-03 metrics refresh, the 2026-08-03 polish and new-entries runs, the 2026-08-04 systemic-fix run (link-target-baseform batch 4), the 2026-08-04 polish run (06769–06774), and the 2026-08-04 accuracy-review (25101–25600). **Four proposed detectors were measured against the corpus before filing; two came back with a different shape than proposed, one came back at scope 1, and one turned out to contradict an item already in the backlog:**
- **the free-text `part_of_speech` field** — proposed as "a candidate for a mechanical normalization pass driven by `metadata.tags.pos`". Measured: **401 distinct values across 30,187 entries**, with 6,573 (21.8%) deviating from their own tag-set's plurality spelling and one category (`noun`+`verb-suru`) carrying 39 spellings. But the important result contradicts what [Cleanup P22](../planning/wiki/ideas/cleanup-backlog.md) and Tooling 29 already assert: the rewrite is **not** display-only. The field is the sole record of transitivity for **50** verbs with no `tags.transitivity`, of `proverb` for 8 entries and `idiom` for 13, plus a "verb phrase" qualifier on 19 with no schema home. Filed as a **P22 update** that inverts the sequencing — the batch-ready half is a **backfill** (71 entries, new queue item `pos-freetext-transitivity-backfill`) that is worth doing whether or not the normalizer ever runs, since it turns English prose into queryable tags.
- **`body-part` on words that are not body parts** — proposed after six corrections in one 531-entry range. Measured: because the project's tags are denotational, the provable slice is `body-part` on entries whose `pos` is a verb class — **41 entries**, splitting into **30 with no body part anywhere** (調査 "investigation", 舞う, 描く, 溢れる, なびく, ときめく, 火傷, 閉経, 大便 — pure drift) and **11 whose headword contains one** (目を伏せる, 首を傾げる, 手術, 洗髪 — a topical-vs-denotational convention question to decide once). In-list destinations exist (`health`, `appearance`, `action`, `body-internal`), so this is not the P20 vocabulary gap. Filed as **new Cleanup P40** + queue item `tag-bodypart-non-denotational`, generalised to: any concrete-thing tag on a verb-only entry is a type error.
- **potential-of-a-potential conjugation rows** — proposed as "a flag could suppress those rows" after 30367 待ちきれる. Measured, and the scope reaches **basic tier**: `00557 できる` publishes **できられる** and **できろ**, 見える publishes 見えられる, 聞こえる publishes 聞こえられる. The headword-shape test (`-きれる`, 9 hits) is unusable — it mixes lexicalized potentials with ordinary intransitive pair members (途切れる, 千切れる) — while the **entry-internal self-declaration test returns 6 with no false positives**. Filed as **new Cleanup P41** + queue item `conjugation-potential-of-potential` + **Tooling 70**.
- **literal `\n` stored in a notes field** — proposed as a cheap `check_consistency.py` addition. Measured: **exactly 1 entry in 30,187** (`17662_kakuyasushimu`, one collocation bullet). Filed as **Tooling 74** explicitly as a permanent guard rather than a sweep, plus the single instance on Entry Follow-ups.

Also filed: **new Tooling 69** (`add_conjugations.py` tests the *reading* for a する ending — the family is exactly 4 entries and **2 are native verbs**, こする and すする, so a "skip katakana" guard would miss half of it; the reliable tests are `verb_class` and the headword), **71** (`pos` vs `verb_class` disagreement — 0 live after the observing run's fixes, so a ratchet not a queue), **72** (a "naked Japanese" detector for link coverage, with the note that particle/copula mentions in notes prose must not be treated as noise), **73** (screening records parse failures as flags — 3 of 217, inflating the flag rate item 24's precision argument depends on). **Tooling 24 update** — eighth consecutive zero-precision window (11/217 flagged, 0% precision, 3 of the 11 not flags at all). **Tooling 29 update** — the normalizer needs a step 0. **Tooling 20 update** — three entries (00755, 06481, 00118) that top the priority list and are skipped every run, with the test that would turn this into a concrete scorer bug. **Tooling 54 update** — the candidate pool's usable supply is *inside* the compound candidates (換気扇掃除 → 換気扇), so the filter should split rather than only reject. **Tooling 59 update** — the "imprecise base label, correct target" benign family stated as a rule, plus the noun↔suru-verb cross-linked pairs the reading test cannot catch. **Cleanup P13 update** — 350 pure-katakana entries carry sole-`general`. **P20 update** — a fourth consecutive high-ID block at 41% off-vocabulary density (25101–25600), and the ">20% flagged means reviewer noise" heuristic misfires on this cohort. **P37 update** — 24 katakana entries carry `formality: "formal"`, several contradicted by their own notes (06773 バスケ). **New Informational** — the 105 entries with no semantic tag at all are two populations (53 closed-class function words where `grammatical` is the convention, 52 open-class omissions), small and bounded, needing a convention rather than an instrument. **Entry Follow-ups** — 17662 (the literal `\n`) and 03654 豊か (a 採れる link with no correct target — the honest fix is `noentry` plus a candidate). **The 06000–07999 zero-link block was filed an eighth and ninth time**; the answer is unchanged, but its cost estimate has now been taken three times independently and agrees (~25–40 links/entry, ~3x a normal polish entry).
**[C] `topics/entry-consistency.md` deepened** (first update since 2026-05-17) with the synthesis this harvest produced: the **entry-internal contradiction** as a defect class — six measured instances where two fields of the *same* entry disagree, detectable with one file open and no corpus comparison, unarguable by construction, and generator-created rather than inherited, which is why the recurring recommendation is a ratchet rather than a sweep.
**Carried forward to the curator**: the frontier-versus-growth scheduling gap (third refresh in a row, still ownerless); the furigana-screener retire-or-gate decision (now eight zero windows plus a throughput argument); the `part_of_speech` house-style choice that blocks the normalizer; the topical-vs-denotational tag convention that blocks 11 of the 41 P40 entries; and the standing P20 step-1 sweep.
All 27 observations cleared.)_

_(Harvested by the 2026-08-05 routine `wiki` run: all 16 loose observations from the 2026-08-04 polish session 007, the 2026-08-04 accuracy-review (25601–26200), the 2026-08-05 new-entries run, and the 2026-08-05 polish run (frontier 06781–06786). **Three premises were measured against the corpus before filing; one turned a six-times-filed detector into a sized queue item, one refuted the observing run's own reading of the defect, and one corrected a tool complaint that was half right:**
- **neighbours named in notes prose but missing from `cross_references`** — filed for the sixth and seventh time (a priority lane that hit it 6/6; 00486 年, 00507 部屋, 00631 一月 with rich notes and empty `cross_references`). The detector [Tooling 55](../planning/wiki/ideas/tooling-backlog.md) specifies was run against all 30,205 entries: **2,795 entries / 5,391 refs** where a link *leads its bullet* inside a relation-bearing note section and is absent from the structured field. It splits into **1,402 entries / 2,395 refs in discrimination sections** (`SIMILAR WORDS`/`CONTRAST`/`OPPOSITE` — batch-ready, the header supplies the `type`) and 1,470 / 2,999 in thematic `RELATED*` rosters (a convention question of P38's shape — promoting 噴火's four `RELATED VOLCANIC TERMS` links would make `cross_references` a topic index). Bullet-leading position is the filter that makes it usable: it removes 1,364 raw hits, and inspection says the right ones — 00053 学科's `学科試験 vs 実技試験` bullet otherwise proposes a `contrast` ref to 試験. 858 affected entries have an empty array; 676 need exactly one ref, none more than five; 3,043 of 3,050 sit below ID 07000, so the queue grows as the frontier advances. Filed as **new Cleanup P42** + queue item now `open`/`batch_ready`/scope 1,402, and written up as a design finding on **`topics/cross-references.md`** (new section "The prose/structure gap": this is a field-choice failure, not a coverage failure — the lexicographic work is already done in all 2,795).
- **`formality: formal` contradicted by the entry's own notes** — proposed as a sweep after 06776/06779/06780. The naive predicate returns **1,560 of 5,068 `formal` entries and is unusable**, because a formal word listing its CASUAL EQUIVALENTS is correct content: 06779 いずれにせよ's own REGISTER note reads "written/formal … sounds stiff in casual conversation", so the run's second example was not a defect at all (its real finds, 06780 and 06776's sole-`general`, it fixed). The sound predicate — the REGISTER/FORMALITY section describing *the headword itself* as Casual/Neutral — returns **exactly 5**, all in one 07352–07411 cohort, and only **555 of 5,068** `formal` entries have such a section, so it is a ratchet for new entries rather than a sweep. Filed as a **P37 update** + queue scope 6→5.
- **`word_id_lookup.json` "keys katakana under the hiragana reading"** — half right, and the half that is wrong is the actionable one. `by_reading` holds **0** pure-katakana keys, but `by_headword` holds **2,159**, ピンク among them. The lookup is *asymmetric*, not missing, so the failure mode is a caller consulting `by_reading` first (natural when working from furigana) and writing a spurious `noentry`. Filed as **new Tooling 76** with the two-line skill note as the cheap fix, plus a `[skill]` recommendation for `inline-word-links`.

Also filed: **new Tooling 75** — the accuracy reviewer assigns `error` to some "tag not in the valid list" findings and `warn` to others within one range, on a class that is binary and machine-checkable; this matters because routine2.md §A triages *by severity*, so the dimension currently running at 83% apply-among-decided is partly routed into the bulk-reject bucket. **Tooling 24 update** — the screener's zero streak ends at one (0 of 78 on 25601–25792 post-context-fix, but 1 real hit at 24842: katakana プロ inside a kanji group), which separates the evidence cleanly: **retire on cost, not on precision**. **Cleanup P20 update** — a fifth consecutive high-ID block (25601–26200 at 197/~600 = 33%, 45 migrated), the first reading below the 40–53% band, with the standing step-1 sweep of the nine already-shipped `TAG_MIGRATION` mappings still unrun after four harvests. **Tooling 54 update** — the ~1-in-10 usable-candidate ratio measured a third time by a third method (~200 sampled, almost nothing entry-worthy, against 16 high-value "seen in entry"); three agreeing measurements make ~980 candidates safe to plan against as ~100 usable words. **Entry Follow-ups** — 30380 使いやすい (a `cross_references` object with no `target_id`; self-resolving once 使いにくい exists) and 00486 年 (a basic-tier entry whose sense-1 examples all illustrate 今年/去年/来年 rather than the headword). **The 06000–07999 zero-link block was filed a tenth and eleventh time** (06775–06780, 06781–06786) and is marked as such on the existing Informational — the band is now traced continuously from ~06150 to 06786.
**Activity H — thirty-first metrics refresh** (14 new lines, 423→437 runs): new queue floor **12,018**, escalations closed a third refresh, `tags` at 83.0%, and the frontier-versus-growth gap reproduced a third time at a stable ~50% (dictionary +57 entries, frontier +29 IDs).
**Carried forward to the curator**: the frontier-versus-growth rate, now a three-refresh trend and a mode-mix decision; the furigana-screener retire-on-cost call; and the thematic-`RELATED*` convention that gates half of P42.
All 16 observations cleared.)_

_(Harvested by the 2026-08-06 routine `wiki` run: all 25 loose observations from the 2026-08-05 accuracy-review (25872–26440), the 2026-08-05 polish, new-entries and systemic-fix runs, and the 2026-08-06 accuracy-review (26189–26700). **Three premises were measured against the whole corpus before filing, and each measurement closed an instrument rather than refining it:**
- **"extend `TAG_MIGRATION` with ~55 more 1:1 mappings and the remaining ~2,500 entries become batch-fixable"** — the repo scan that premise implies had never been run. It returns **2,530 entries / 3,208 off-list instances / 687 distinct tag names** (down from 2,808 entries, so the lane is converging). The nine shipped mappings cover **364 instances (11.3%)**, which sizes the standing step-1 sweep for the first time: it is one bounded batch, deferred five harvests on the assumption it was large. 55 more head mappings reach **40.6%**, leaving 623 names / 1,540 instances; every judgment-free mechanical rule (depluralize, strip qualifier, add `-general`, normalize separators) covers just **78 names / 196 instances**. The head is not spelling variants but the taxonomy gap — `place`(54), `location`(50), `object`(46), `state`(32), `quality`(32), `manner`(30), `degree`(30), `document`(20), `position`(14), `objects`(14) = **322 instances** in the region `VALID_SEMANTIC` has no slot for, the same ten strings P13's 2026-07-30 update reached from the *reviewer* side. Filed as a **P20 update**, queue scope 4900→2530, with the new prioritization datum that **1,121 of the 2,530 carry off-list tags and nothing else** (functionally untagged) against 1,409 that also carry a valid tag.
- **"a gloss-keyword suggester would propose a defensible tag for most of the sole-`general` queue"** — the oldest recommendation on P13 (Tooling 6 proposes the same instrument, unbuilt since 2026-05-23). Built empirically (899 gloss tokens concentrating ≥80% on one tag across 20,257 tagged entries) and run against the 3,741 sole-`general` entries: **14.8%** coverage at that threshold, **2.9%** at ≥90%/n≥10, and ~1 proposal in 5 wrong. Every error has one shape — 眉→`nature` ("ridge"), 保険料→`transportation` (the gloss illustrates car insurance), 負け惜しみ→`food` — the tag taken from *context the gloss mentions* rather than what the headword *denotes*, i.e. the P11 defect the lane exists to clear. **An instrument that infers from surrounding prose cannot be denotational.** Filed as a **P13 update** closing the instrument question; the surviving levers (350 katakana entries, within-block inconsistency, frontier applies) none of which read the gloss.
- **"scan for `{かな|same-かな}` wrappers inside link surfaces"** — measured at **108 instances / 94 entries**, a subset of P9's existing 373 `pure-kana` findings, but **84 of them katakana** rather than the hiragana case that prompted it. Filed as a **P9 targeting hint**: link surfaces are where the defect stops being cosmetic, the katakana majority inherits P9's unconditional fix rule, and the shape is the belief **Tooling 76** documents in `word_id_lookup.json` (`by_reading` holds zero katakana keys).

Also filed: **Tooling 53 resolved as misdiagnosed** (there is no `description` field — `review_accuracy.py:185` specifies `concern`, populated on every issue in recent reports; kept rather than deleted because as written it sends someone to patch a correct script, and its residual point belongs with Tooling 75). **Tooling 46 update** — the 81%/19% split confirmed a sixth time, and the map measurement now bounds the item: detect exhaustively, suggest for the ~11% the map reaches, hand the rest over as detected-but-undestined. **Tooling 24 update** — throughput measured directly (**~8 entries/min screening vs ~50/min accuracy**; 512 entries = ~65 min vs ~10 min), precision 1/9 on 26189–26418 with all eight rejects in documented false-positive families, and the second-order datum that the *accuracy* pass fell short in the same run (316 of 569) — the screener is now slow at the expense of the paying pass. Both true positives this month came from **notes** furigana, the least-swept surface. **Tooling 59 update** — the 13 "ambiguous" findings four batches deferred to the curator were all decidable by the reading test the detector already implements (後 あと→09580, 分 ぶん→26216, 船 せん→09875, 方 かた→10665, 館 かん→17308): *lookup ambiguity is not decision ambiguity*. **Entry Follow-ups** — 26031 格上 (built on a reading that does not exist; curator-only because every repair changes the live URL), 04230 打ち明ける (etymology note whose 明ける gloss matches no entry), 02918/10077 とき (near-duplicates, and the sole cause of the last ambiguous baseform finding), and the missing hundreds 二百…九百 (a scope decision to write down, not a task). **The 06000–07999 zero-link band was filed a twelfth and thirteenth time** (06787–06792, 06793–06798), now traced continuously from ~06150 to 06798.
**Activity H not run**: 7 new metrics lines since the thirty-first refresh, below the ≥10 threshold.
**Carried forward to the curator**: the taxonomy question (spatial/positional and document-type tags), now sized at 322 instances and blocking the largest block of the P20 queue; the 364-instance step-1 sweep, now known to be small; the furigana-screener retire-on-cost call; and the frontier-versus-growth rate, a fourth time.
All 25 observations cleared.)_

_(2026-08-07 wiki (Routine v2) harvest: processed all 39 loose observations from the 2026-08-06 polish run, the 2026-08-06 priority-lane polish run, the 2026-08-06 systemic-fix batch 6, and the 2026-08-07 polish / new-entries / accuracy-review runs. **Two premises were measured against the corpus before filing, and both changed the item.**

- **"inline-link base forms are furigana-braced; 220 occurrences repo-wide"** — measured at **226 instances across 36 entries** (6.3 per affected entry), with **33 of the 36 below ID 01000**, clustered in 00697–00716 (numerals and counters) and 00966–00984. The queue field counts entries and the observation counted instances; both were right, and the real finding is that this is **one basic-tier authoring cohort and one regex**, not a dictionary-wide sweep. Filed as a **P24 update** + queue `scope_measured_at`, and the unit ambiguity itself as **new Tooling 79** (`scope_unit`).
- **"GitHub Actions has dispatched no workflow run repo-wide; three consecutive Routine runs unable to reach the CI gate"** — measured against the workflow-run history. The outage was **real and bounded** (a single 8 h 54 m gap, 2026-08-06T15:43Z → 2026-08-07T00:37Z, in an otherwise perfectly regular series where 30 of the last 30 `Validate Entries` runs concluded `success`), it is **over** (three green runs since), and **no work was lost**: #3130/#3131 never merged as themselves but their commits were absorbed into #3132's branch and are on main (verified — `build/check_link_baseform.py` present; 00445/02627 both link 的 → `09839_teki`). The `workflow_dispatch` proposal survives as **preparedness, not repair** (new Tooling 80). The recovery that actually worked — absorb a stranded branch's commits into your own before pushing — was written down for the first time in `project/content-pipeline.md`.

Also filed: **new Cleanup P43** (the 06800–07100 block measured at 288 of 301 entries / 96% zero-link — filed *against* the standing "zero links are the frontier, not a defect" position because the frontier crawls through it at ~⅕ speed, so it is a bounded batch rather than a backlog entry) + queue item `inline-link-block-06800-07100`; **new Cleanup P44** (naked sentence-final です/だ in the 00700–00900 basic block, needs-detector and a convention decision first); **new Tooling 77** (the reviewer's `tags.formality` sub-family at 10%, with the queue item `reviewer-formality-noise`), **78** (detector for links that resolve to the *wrong word* — the 店長→転調 homophone shape and the 〜的→敵 bound-suffix shape, one pass answers both), **79** (`scope_unit`), **80** (`workflow_dispatch` escape hatch), **81** (the §0b sweep can discard `systemic-fix` work — confirmed by two runs that had to leave manual "do not sweep me" comments), **82** (`build/propose_inline_links.py`, the prototype a polish run wrote and threw away), **83** (na-adjective normalization in `check_link_baseform.py`). **Updates**: P20 (density series now five points, 53→41→33→28%, plus the counter sub-slice 27625 二回 `time`); P35 (whole-corpus rescan: 7,386 markers, **2,633 resolving on 2,351 multi-character bases**, and the 403 single-character instances that must NOT be bulk-fixed); P42 (8 of 8 again, twice — and the reason it keeps resurfacing is that the `notes` priority score cannot see it, because the notes are *good*); P13 (settled — 44 corrected in one accuracy-review block; needs the lane, not an instrument); Tooling 24 (fourth consecutive early stop; ~14 entries vs ~150 in the same wall clock; its one flag self-annotated "technically not an error"), 46 (the reviewer *is* the migration-map generator the 2026-08-06 measurement said could not exist — it chooses a destination per **entry**, not per **tag name**), 73 (parse failures quantified at ~4%), 6/P13. **Entry Follow-ups**: 01385/02485 気持ち refiled after two months, 02586/25544 巨大 added to `entry-pair-consolidation` (scope 7 → 9), plus four fixes recorded so they are not refiled. **Two headword-scope questions routed to the curator** and written into `project/vocabulary-tiers.md`: are person names in scope (C22806 夏目漱石), and when is a number+counter compound entry-worthy (two consecutive runs decided C22795 三十人 differently). **Thirty-second metrics refresh** run (17 new lines; 437 → 454 runs).

All 39 observations cleared.)_

## 2026-08-08 (routine wiki harvest — all prior observations cleared)

_(Harvested by the 2026-08-08 routine `wiki` run: all **20** loose observations from the two
2026-08-07 polish runs (priority + frontier lanes) and the 2026-08-07 accuracy-review run.
**Three premises were measured against the whole corpus before filing, and all three changed
their item — one of them by retiring it.**

- **"a tightened detector could separate cosmetic kana wrappers from ones whose reading is
  actually wrong"** (from 27447's `{弟|おとうと}{さん|くん}`) — measured at **5 instances
  corpus-wide** against 339 cosmetic, and they are three different shapes, not one: two genuine
  wrong readings (23394 `{カキ|がき}`, 28929 `{に|み}`) and three empty reading slots (`{X|}`).
  The proposed category would have **mislabelled the worst of the five**: 28929 is not a
  mis-wrapped kana but a **dropped kanji** — 苦悶に満ちた声 lost the 満 out of `{満|み}ちた` —
  which leaves a well-formed-looking wrapper behind. Filed as a fix-on-sight list in
  **Entry Follow-ups**, not a detector.

- **"a lint for unbalanced `{`/`}` in furigana wrappers would catch residue like 06824's"** —
  measured, and it turns out to settle a **seven-week-old bundled backlog item**. Tooling 8 has
  carried two proposed rules since 2026-06-17, never sized. Rule (b) unbalanced braces =
  **34 instances / 33 entries**, real, deterministic, and **visible on the live site**
  (`08385` renders "**ぎ}**" in English prose; `04471` has a furigana wrapper and a `⟦…⟧` link
  interleaved into each other). Filed as **new Cleanup P45** + queue item
  `furigana-unbalanced-braces`, batch-ready at 33 files.

- **Rule (a) of the same item — "flag any `{…}` span with no `|`" — is measured at 931
  instances / 623 entries and RETIRED.** It collides with an **undocumented convention**:
  braces are also used as **mention-quotes** around a word, reading, or character under
  discussion (`The reading {じゅうぶん} means 'enough'`; `Usually read as {だて}, sometimes
  {たて}`; `The kanji {匂} is used for general smells, while {臭} …`). 855 kana mentions in
  notes prose, 54 kanji mentions, 168 grouping wrappers, 22 in link surfaces, 7 pattern
  placeholders. The obvious repair — "flag only spans containing kanji" — does **not** rescue
  it: in the kanji cases a reading is often actively *wrong*, since 00319 exists to contrast
  匂 and 臭, which share the reading にお. **The convention is written down for the first time**
  in `topics/furigana-wrapper-anomalies.md`, because its absence is the measurable cause of a
  recurring cost — three sessions across two months have now proposed detectors against it.

Also filed: **new Tooling 84** (`review_runner.py`'s `RATE_LIMIT_INTERVAL = 6.0` measured as
the binding constraint on accuracy-review coverage — ~6.6 entries/min vs `review_accuracy.py`'s
~19/min, same model, run concurrently with no throttling for $0.31, which is why recent runs
cover their whole range on the accuracy side and ~62% on the furigana side), **85** (the §A
20%-noise heuristic misreads a tag-contaminated block: 41% blended becomes gloss 3.4% /
translation 0.9% once off-vocabulary tag flags are removed — converging independently on
`quality-metrics.md` §14, which retired the blended `tags` figure for the same reason in the
same week), **86** (Hangul-outside-loanword-etymology as a permanent one-line validator check;
scope 1, false-positive set enumerable at 3). **Updates**: **P35** — the affix cohort measured
at **159 instances / 47 bases** resolving only through a tilde form (全 → 全〜), essentially all
of it the 28xxx suffix batch, and **blocked** behind Tooling 83 because applying it manufactures
159 new baseform findings; **Tooling 19** filed a fifth and sixth time by two runs that did not
know it existed, now the longest-standing gap between a sized item and its instrument;
**Tooling 76** reinforced by the same tilde measurement; **P42** at 8-of-8 and 7-of-7 (third and
fourth consecutive 100%), with both runs independently restating the diagnosis — the `notes`
score ranks these entries low *because the notes are good*; **P43** confirmed at the frontier
(7 of 7 zero-link, ~4× normal cost, and the batching technique that made it affordable).
**Entry Follow-ups**: the five mismatch wrappers, 00823/01525 若い (which is also the entry
missing its conjugation table for the *same* over-wrapped headword), 02005/02458 にくい, and
30493 百十番's figure-form headword question.

**Activity H not run**: 5 new metrics lines since the thirty-second refresh (454 → 459), below
the ≥10 threshold.

**Carried forward to the curator**: the proper-noun scope question (C22806 夏目漱石, C22820
成田 — second filing, and every new-entries run will keep re-picking them until a policy exists);
the figure-form-headword question (110番 vs 百十番), which is the same question as the
already-routed number+counter one; the taxonomy question (spatial/positional and document-type
tags, 322 instances); and the frontier-versus-growth rate, now a fifth time.

All 20 observations cleared.)_
## 2026-08-08 (routine wiki harvest, run 2 — all prior observations cleared)

_(Harvested by the second 2026-08-08 routine `wiki` run: all **23** loose observations from the
2026-08-08 polish run (priority + frontier lanes), the 2026-08-08 new-entries run, and the
2026-08-08 accuracy-review (28351–28900). **Five premises were measured against the whole corpus
before filing, and four of the five came back a different size or a different shape than
proposed — one of them inverting its own diagnosis.**

- **"a detector for entry has ⟦…⟧ in notes but none in any example would find the rest of that
  block cheaply"** — measured at **33 entries**, and the observing run's own block is not among
  them (it fixed it in-run). What remains inverts the diagnosis: **32 of the 33 sit BEHIND the
  polish frontier** (`next: 06842`) in six contiguous runs (06038–06047, 06457–06462,
  06631–06638, 06669, 06723–06729) plus one outlier at 18725, with `modified` stamps that are
  polish-run dates. So it is not a creation-era batch signature but a **session-shape** one —
  the frontier linked the notes and ran out of context before the examples. Filed as
  **Cleanup P46**, and worth keeping as a standing check rather than a one-off sweep, because
  no cursor ever returns to entries the frontier already passed.

- **"a detector could flag any adjacent link pair whose concatenated surface matches an existing
  headword"** — measured at **1,579 pairs / 1,296 entries**, and **more than half is a
  false-positive family the naive rule cannot survive**: 847 pairs are content word + short kana
  grammatical element (に 291, する 204, も 96, の 54, な 45 …), where 前+に and 少し+ずつ are
  correct links that merely concatenate into a lexicalized entry. With both halves required to
  be ≥2 characters the real class is **443 pairs / 391 entries** (写真+撮影, 身分+証明書,
  婚約+指輪). Also settled: this is **already project policy** — the `inline-word-links` skill
  has said "link as single compound if entry exists" since it was written, so the observation
  rediscovered a documented standard that has no instrument. Filed as **Cleanup P47**; the
  204-instance する sub-family is split out for a separate decision.

- **"17 malformed `⟦surface→noentry⟧` links, concentrated in 064xx"** — confirmed at exactly
  **17 instances**, but across only **7 entries**, and the scan found a shape the observation
  did not: two of the seventeen (both in **03022**) are `⟦{観光|かんこう}⟧` with **no arrow at
  all**, so they need a lookup rather than the mechanical base-form re-insertion that fixes the
  other fifteen. Filed as **Cleanup P48**. The observation's key point held: these are invisible
  to every `noentry` scan in the project, because all of them anchor on the `→base：` segment
  these links are missing, so they would have survived the P35 sweep silently.

- **"`domain: business` reads as a template default; worth a pass over `domain` tags the way
  check_tag_drift.py handles `semantic`"** — measured at **3,593 instances / 3,278 entries**,
  with `business` alone at **1,162 (32%)**. The premise is sound and the scale is large, but the
  proposed method cannot work: **every instrument that made the `semantic` cleanup tractable
  keys on off-vocabulary values, and `domain` has none** — all 3,593 are in `VALID_DOMAIN`, just
  sometimes wrong. Filed to the **Cleanup Backlog 2026-08-08 run-2 updates** and as a tooling
  note; the only viable instrument is the reviewer's `tags` dimension pointed at `domain`, to be
  tried on a 100-entry sample before anything is sized.

- **"`VALID_SEMANTIC` has no category for sound/acoustic phenomena … candidate vocabulary
  addition"** (filed from 3 instances) — measured at **896 entries whose gloss names a sound,
  voice, noise or acoustic concept**, currently absorbed by catch-alls (`general` 92, `action`
  77, `descriptive` 48). The keyword net is loose and 896 is an upper bound, but it is enough to
  move this off the minor-addition pile: it joins the spatial/positional and document-type gaps
  (322 instances) already with the curator as **one taxonomy decision, not three small ones**.

- **The `〜的` templated-linker proposal** was measured too: **281 `〜的` entries, 47 already
  linking `09839_teki` in their notes and 234 not**. Recorded as an Informational sizing rather
  than a queue item — 234 is the opportunity, but only the subset carrying the full
  ETYMOLOGY/FORMS skeleton takes all five links positionally.

Also filed: **new Cleanup P49** (wrong furigana inside inline-link *surfaces*, 40 pairs, found
by accident by `check_stale_noentry.py`'s class R — 来春/らいはる, 農作物/のうさくもつ,
墓石/はかいし and others; the **third confirmed member of the Tooling 47 family**, where a field
outside `examples`/`notes` falls through every furigana instrument the project owns); **new
Tooling 87** (`review_accuracy.py` parallel workers — measured ~2.4 entries/min serial against
**~30/min across four processes** with no rate-limit errors) and **88** (`get_next_id.py` should
print the target directory; the 500-boundary trap cost a session when 30495–30499 were written
into `entries/30500/`). **Updates**: **P11** — the largest single migration yet (236 of 549
entries in 28351–28900, 270 instances, 101 distinct invented labels), with **1,902 entries
dictionary-wide still carrying baselined off-vocab tags**; **Tooling 84** — a second and larger
throughput bound, cross-pass concurrency starving the furigana screener to **~1.2 entries/min**
against the accuracy pass's ~19 on the same model, so §A should run the two passes sequentially
or on distinct models (and Tooling 87 must land with a shared throttle, not on its own);
**reviewer formality noise** at **5 of 5** for a third window, §A's notes-contradiction guard
holding perfectly; **P43** confirmed at **9 of 9**; **P42** reinforced by six priority-lane
basic-tier entries with zero cross-references and three template-default tags.
**Entry Follow-ups**: 28655's contradictory headword readings, the proper-noun scope
contradiction (six live place-name entries against the standing "no place names" policy — third
filing, blocking C22806 and C22820; C22851 画期 is a simple drop), and 06830's `domain: medical`.

**Activity H run** (12 new metrics lines, 454 → 466): thirty-third refresh written to
`topics/quality-metrics.md` as Finding §15. Headlines — the frontier-versus-growth gap broke its
four-refresh 44–50% band to **76%**, but **on the supply side**: the frontier column barely moved
(26 → 29 IDs) while new-entry growth fell 59 → 38 because the "seen in entry" candidate lane
drained. **§14's mixture-weight reading reproduced with the prediction made first** — pointed at
a 43%-contaminated block, the blended `tags` figure rose 71.0% → 76.2% while off-vocabulary
migration held at 97.2% and the in-list remainder ran 5.0%. Third consecutive record
review-queue floor (**10,297**, −839). Escalations light (319 → 323). OpenRouter peak day
**$0.551** of $5.

**Carried forward to the curator**: the proper-noun scope question (third filing); the taxonomy
question, now three gaps (sound/acoustic ~896, spatial/positional and document-type 322); and
the frontier-versus-growth rate, which this window's 76% does **not** close.

All 23 observations cleared.)_

## 2026-08-09 (routine wiki harvest — all prior observations cleared)

_(Harvested by the 2026-08-09 routine `wiki` run: all **24** loose observations from the
2026-08-09 polish run, the 2026-08-09 accuracy-review (28901–29294), and the 2026-08-09
systemic-fix run (the 180-pair stale-`noentry` sweep). **Six premises were measured against the
whole corpus before filing. Two were retired, two were re-scoped by an order of magnitude, one
was cut from 82 to 16, and one confirmed exactly.**

- **"a detector for entries with Japanese examples containing no ⟦⟧ at all would size this
  block precisely — a pure absence test, no judgment needed"** (filed **twice** independently
  this run) — measured at **23,404 of 30,316 entries (77%)**, i.e. the detector returns the
  polish frontier. That is already documented with a standing "do not file" instruction, making
  these the **sixth and seventh** rediscoveries. **But splitting the same scan at the frontier
  produced the item six earlier filings had missed**: **55 entries sit BEHIND `next: 06845`
  with zero links**, work the cursor passed and will never revisit. Filed as **Cleanup P50**,
  the strict sibling of P46. Mostly contiguous blocks — 21 of the 55 are the single-kanji
  `〜` run 03949–03969, whose bound-morpheme headwords are the likely reason a linking pass
  skipped the batch as a unit. Generalised rule recorded on the topic page: **when a coverage
  detector returns most of the dictionary, the useful query is that detector intersected with a
  cursor position.**

- **"extend `check_tag_drift.py`'s `TAG_MIGRATION` with these eight families so a systemic-fix
  run can sweep the rest"** — the backlog size confirmed exactly (**1,848 entries / 2,436
  uses**), but the proposed method measured and **re-scoped**: the uses spread over **643
  distinct invented labels**, of which **300 are used exactly once** and 486 are used ≤3 times.
  The current 9 rules cover **7%**; the ten families named cover **8%**; reaching 75% needs
  ~200 hand-written rules. Head-only instrument. Prescription: extend with the top ~25 labels
  (7% → 29%, nearly free) and plan the tail as accuracy-review coverage, whose off-vocabulary
  flag already runs at ~97% apply rate and names a destination per instance without anyone
  enumerating the vocabulary first.

- **"a detector for a furigana wrapper whose left side contains no kanji is cheap and
  high-precision"** — measured across all **1,110,639** wrappers: **391 hits, at most 3 real —
  under 1% precision**, and the trigger case (28929) is not among them because the filing run
  fixed it. **RETIRED.** The 47-item residue is a **fourth undocumented brace convention**:
  numerals are wrapped to supply their spoken reading (`{1990|せんきゅうひゃくきゅうじゅう}`,
  `{3|さん}`, `{〇|まる}`), so a mechanical sweep on this rule would have *stripped* useful
  reading data. Four detector proposals in three months are now dead by undocumented
  convention; documenting the two extensions is filed as the highest-value fix on that page.

- **The one rule that survived**: wrappers with an **empty side** — `{どこ|}`, `{キャンプ|}`,
  `{うまく|}`. **3 instances, zero false-positive family.** Queued as a permanent
  `check_furigana_format.py` line rather than a sweep.

- **"274 wrappers give katakana a hiragana reading; worth a policy decision"** — confirmed at
  **276 / 230 entries / 208 distinct surfaces**, only 2 of them identity wrappers, so this is
  deliberate and consistent. Two project rules collide on it. Queued as **blocked on a curator
  decision**, explicitly not as cleanup.

- **"similar keigo-label drift may sit on other family-term entries"** (from 00806 両親) — the
  obvious rule (honorific/humble with no お/ご prefix) returns **82 and is mostly correct**,
  because suppletive keigo verbs take no prefix. Adding "noun POS" + "gloss does not say so"
  cuts it to **16**, roughly half genuine. The distinguishing error is named on
  `topics/register.md`: **tagging a word that *denotes* deference (尊敬 "respect", 謙遜
  "modesty") as one that *encodes* it** — the register-axis twin of the meaning-versus-use
  confusion already documented for semantic tags.

Also filed: **new Tooling 89** (an explicit `"fam"` key on `tags` lines in
`reviews/decisions.jsonl` — the off-vocab / in-list / formality split is the headline of two
consecutive metrics refreshes and is currently re-derived each time by keyword-matching
free-text notes, which is why the in-list figure moved 28.1% → 5.0% without necessarily moving);
**new Tooling 90** (`review_accuracy.py --dimensions links` — §4 reviews whole *entries*, so a
link-only run verifies everything except the change under test; 180 link edits merged with zero
independent review while the pass usefully surfaced 6 unrelated pre-existing errors); **new
Tooling 91** (the **GitHub MCP check-run status is cached and can be ~30 minutes stale** — PR
#3152's `validate` completed `success` in 67 s while `get_check_runs` reported `in_progress`
for half an hour; a direct, measured cause of stranded PRs, with three mitigations proposed for
§7's polling loop). **Updates**: **Tooling 27** (off-vocab tags print only under `--verbose`,
collapsing 11,013 warnings to one integer — the reason the largest tag backlog stayed invisible;
`--list-unknown` is the fix and the 643-label distribution is why); **Tooling 17** (in-list
substitution flags **0 of 12** — twelfth-plus confirmation, still unshipped); **Tooling 84**
(a backgrounded `review_runner.py` **survived `pkill -f`** and kept writing after `git add -A`,
stranding 25 artifacts — confirm termination by PID, or stage results and promote on clean
exit); **P35** (three independent sightings in one day; detector state 6,026 instances / 2,689
entries, mechanical A1+A2 at 1,423 pairs — plus the method note that ID-order sweeps beat
detector-order ones, 180 pairs at zero false positives).
**Entry Follow-ups**: 04262 擦る `basic` tier mislabel (tier-audit item, not a polish fix);
02992 色んな (連体詞 has no schema slot — `noun` removed, the category question is a curator
call affecting こんな/そんな/大きな/あらゆる); the 16-entry keigo list; 06844 切り崩す parked
at the frontier cursor for a dedicated run; the proper-noun scope question, **fourth filing**.

**Activity H not run** (6 new metrics lines, 466 → 472 — below the ≥10 threshold).

**Carried forward to the curator**: the katakana-wrapper convention; the 連体詞 category
question; the proper-noun scope contradiction (fourth filing); and the link-coverage rate,
which this run measured moving the **wrong way** — the zero-link population grew 23,294 →
23,404 while the frontier advanced 122 IDs, so the linking lane is running at break-even
against new-entry supply.

All 24 observations cleared.)_

## 2026-08-10 (routine wiki harvest — all prior observations cleared)

_(Harvested by the 2026-08-10 routine `wiki` run: all **27** loose observations from the
2026-08-09/10 polish, accuracy-review and new-entries runs. **Seven premises were measured
against the whole corpus before filing. Two confirmed to the entry, one was bounded from
"dictionary-wide convention" to 37, one was measured 4.5× larger than filed, one was retired,
and one proposed instrument was answered by a re-scan that made it unnecessary.**

- **"29 entries link the calendar-month suffix at the moon entry — a provably-safe exact-string
  sweep"** — measured at **exactly 29**, and it is one of the rare items that genuinely earns
  the §B mechanical carve-out: がつ is unambiguously the counter-suffix reading of 月, so the
  surface cannot denote `02230_tsuki`. Filed as **Cleanup P51**, batch-ready. The *cause* is the
  more valuable half: `30418_gatsu` was created after those links were written, so every link
  authored in the interval had nowhere correct to point. That trap is reset every time a suffix
  or counter entry is created after its homographic free noun, which generalises to
  **Tooling 97** — compare each inline link's surface reading against the target entry's
  `reading`, a pure string comparison that finds the family as a class.

- **"259 entries have kanji headwords with no furigana, and new-entry runs keep adding more"** —
  measured at **exactly 259**, and the mechanism confirmed in the source:
  `find_missing_furigana.py` reads `headword` at line 101 only to label its output and **never
  appends it to `fields_to_scan`**, so `make check-furigana` reports these as clean. Filed as
  **Cleanup P52** + **Tooling 96** (one line). Two things the filing did not have: the defect is
  **presentational, not data loss** — the reading still renders on its own `entry-reading` line,
  what is lost is ruby and per-kanji attribution — and it is an **active regression**, 126
  created in 2026-07 and 24 in the first ten days of 2026-08 (~70/month), so a sweep without the
  validator fix would be re-filed within a quarter.

- **"a detector that reports contiguous runs of zero-link entries so systemic-fix can target the
  densest block"** (filed **twice** this window) — the premise is right: the zero-link population
  really is creation-batch-shaped. The prescription is not. The 23,420 zero-link entries
  decompose into **34 runs, of which three cover 96.9%** (18726–30554: 11,810; 09809–18724:
  8,847; 07442–09477: 2,036). A run-length detector renders "everything above the frontier" in
  three rows instead of 23,420 — the eighth and ninth rediscovery of the standing
  **"do not file a zero-link detector"** instruction. **The cursor split is the good news**:
  zero-link entries *behind* the frontier are **55**, identical to 2026-08-09, with **zero** of
  the 15 IDs the frontier crossed since entering the set. **P50 is a fixed, non-growing queue** —
  the polish lane is linking what it passes.

- **"`reviews/queue.txt` holds 9,855 including 776 already-current entries"** — the predicate is
  right and the size was **4.5× larger than filed**: of 9,932 queued entries, **3,513 (35.4%)
  already carry a review newer than the entry's last modification**, 6,187 are genuinely stale,
  232 have no report. Four consecutive refreshes have led with a new queue floor while the
  metric was a third padding. Filed as **Tooling 94** (one predicate, two call sites) and
  recorded as the headline caveat of the metrics page's 34th refresh.

- **"the accuracy sweep is re-litigating settled decisions — 26 of 26 flagged entries already
  had a decision"** — corpus-wide the rate is lower but still structural: of **10,613** open
  (entry, dimension) pairs, **4,479 (42.2%)** already carry a decision on that dimension and
  **1,081 (10.2%)** already carry a REJECT. Filed as **Tooling 93** with the filing's own two
  options separated by what they cover: suppression handles the 10% REJECT set, but **both
  documented oscillations (29451 塁打, 29634 ネガティブ) were prior APPLYs**, so only feeding
  prior decisions into the prompt closes the flip-flop loop.

- **"compound-verb entries open their notes with a negative/te-form/past triad — worth a curator
  decision on stripping it dictionary-wide"** (filed twice) — measured at **37 entries**. That
  reverses the filing's own reasoning for deferring: it is a creation-batch habit, not a house
  style spanning hundreds of entries, so **either decision executes in one run**. Filed as
  **Cleanup P54**, `needs-decision`, batch-ready the moment it is taken.

- **RETIRED: "formality `formal` with no supporting REGISTER note" as a detector** — measured
  at **4,357 of 5,079 `formal` entries (85.8%)**. Third instance of the standing rule that a
  detector returning most of its population is measuring a documentation habit, not a defect;
  the discriminating rule (flag only when the entry's own notes contradict the label) is one §A
  already applies and needs no instrument. The filing run had itself checked the band's `formal`
  share (14% vs the dictionary's 16.7%) and concluded it was not contaminated — the right check,
  reaching the right answer, before filing.

**Also filed. Cleanup**: **P53** (counter entries with an empty `cross_references` array —
measured 39 of 79 after the 2026-08-10 polish run fixed the basic-tier four; the counters are
the project's cleanest closed set, and each entry's own notes name its contrasts);
**P11 update** (contamination extends into **06926–07265**: 147 flags on 135 of 240 entries,
56%, and **none of the wrong tags is off-vocabulary**, so `validate_tags.py` and the
`--check-no-new-unknown` ratchet are blind to the whole class — argues for a dedicated
systemic-fix pass over 07266+ rather than letting the sweep crawl there at ~240 entries/run);
**P35 update** (two more stale markers — 02052 狂気→27800, 04438 各→00449 — plus the class the
detector cannot see: エリア in 04438, naked with no marker at all).
**Tooling**: **92** — *the §7 CI-wait loop does not wait*: a backgrounded Bash call returns its
tool result immediately, so a run following the documented procedure literally burns its whole
~16-poll budget in under a minute against CI that needs 60–90 s to run; verified on PR #3156
(check ran 15:32:04→15:33:12, all eight polls fell in 15:32–15:35). This supersedes **Tooling 91**
(the "MCP check-run cache is 30 minutes stale" report came from a run following the same
zero-wait procedure), now downgraded to unconfirmed. **95** (constrain the reviewer's tag
*suggestion* field to `VALID_SEMANTIC` and tell it `general` is a legal fallback — the two
families are 27% and ~10% of tag volume and are rejected at 11.1% and 12.5%; note the asymmetry
that a flag about the *entry's existing* tag being off-vocabulary is the project's
highest-precision signal); **98** (naked-katakana detector — the tractable, tokenizer-free slice
of the unlinked-word problem); **99** (screening and accuracy passes contend for one rate limit:
28 entries/40 min against ~200 — run them sequentially); **100** (`manage_candidates.py add`
should run the duplicate check itself, without `--skip-candidates` — 4 of 20 "seen in entry"
candidates were variant-orthography duplicates; fixing the tool beats instructing every prompt
that captures candidates).
**Entry Follow-ups**: 01328 内 (ex13/ex17 use 内 for a physical interior against the entry's own
note that 中 is required there); the conflict/dispute cluster (01450 戦争, 04500 対立, 09992 争い
left for one consistent decision after 05758 紛争 was fixed); transitive/intransitive leakage in
the 06850s block (06853 焼き付ける fixed with its missing `pair` link; neighbours unchecked);
sole-`general` on {湿疹|しっしん} and {音符|おんぷ} as the concrete two-entry version of the
policy question; the proper-noun scope question, **fifth filing**.

**Activity H run** (14 new metrics lines, 466 → 480): metrics page 34th refresh — new queue
floor **9,832**, the first under 10,000, alongside the measurement that 35% of the queue is
already current; the growth gap **reopened to 42%** exactly as the 33rd refresh predicted and
for the predicted reason (supply recovered 38→43, frontier slowed 29→18); and §14 reproduced a
third time one level deeper — the in-list `tags` family ran **65.9%** against 5.0% last window
purely because the sweep reached a virgin band, so the unit of precision is
**family × band review history**, not family.

**Carried forward to the curator**: the compound-verb preamble decision (37 entries, cheap
either way); the sole-`general` policy, where the reviewer's 40 rejected proposals per sweep are
either 40 errors or a policy that is too broad; the candidate-pool contamination, filed twice
this window with a `new-entries` run again unable to reach 20 (a `clean_up_candidates_list.md`
pass is the ask); and the proper-noun scope contradiction, now re-filed roughly once every two
days.

All 27 observations cleared.)_

_(2026-08-11 wiki (Routine v2) harvest: processed all 27 observations from the 2026-08-10
metrics refresh, the 2026-08-10 polish (008) and stale-`noentry` runs, the 2026-08-11 polish
06865-06875 run, and the 2026-08-11 accuracy-review of 07566-08065. Two of them did not survive
verification and the corrections are the most valuable output of this harvest.

**Verified before filing, and the observation was wrong — twice.**
- *"A contiguous block of 25 entries (07832-07861) with no semantic tags at all, which no
  current check reports."* Re-measured across all 30,365 entry files: **zero** such entries in
  07566-08065; the dictionary-wide population is **79** (19 basic / 4 core / 56 general, down
  from 105 on 2026-08-04) and its real blocks are 08635-08659 (13), 03948-03969 (12),
  02814-02924 (10), 08812-08840 (10). The reporting run's own `[pattern]` note explains it: its
  census read `entry["tags"]` instead of `entry["metadata"]["tags"]`, which returns `{}` silently
  — the same bug that made it report 0 off-vocabulary tags for a band that had 208. One buggy
  census produced a false negative and a false positive in the same run and both were filed as
  findings. Filed as a bounded 79-entry queue item + tooling 101 (assert the field was found).
- *"The furigana screener's prompt builder still passes a truncated window; 85 flags, 0 true
  positives, third consecutive sweep."* The prompt builder is **correct** — `trim_context()` was
  fixed 2026-07-30 and the pair itself was never windowed. The quoted flag lives in
  `reviews/screening/07586.json` dated **2026-06-19**. Measured: **19,368 of 22,822 stored
  screening results (85%) predate the fix**, carrying 1,950 flags; post-fix results flag at
  **4.9%** against **10.1%** before, i.e. the fix worked and halved the rate. Three sweeps have
  been re-adjudicating June output and attributing its 0% precision to the current instrument,
  so *every* post-fix precision figure on record — including the retirement case's "0 applied of
  ~158 flags" — is contaminated. Filed as instrument-defects case 8 + tooling 102 (version-stamp
  the cache); tooling 24's retire-or-downsample decision is explicitly not yet evaluable.

**Filed to the backlogs.** P20 off-vocabulary tags re-measured post-migration (2,065 flags /
1,603 entries) and confirmed as a class distinct from P11, with the ratchet blind by design;
P11 in-vocabulary wrong-category tags confirmed continuous 06926-07430+ (57 corrected, second
band at ~30%) — both pointing at one dedicated `systemic-fix` sweep instead of per-band review;
P43 took a third confirming cohort (06865-06875 at zero link coverage) alongside 5 sole-general
tags and 5 notes-name-a-word-but-`cross_references`-is-empty cases in the same eleven entries;
formality-vs-REGISTER recorded as a *cost* argument (19/19 adjudications reproducible for free)
without overturning the 2026-08-10 finding that the rule itself needs no change. New tooling
items 101-104 (census assertions, screening-cache expiry, `proper_name_risk` column, the
copula-で / na-adjective-な linking traps + the single-kanji-morpheme skill gap).

**Curator decisions recorded.** Proper nouns are IN scope as of 2026-08-11 — written into
project/open-issues.md (both the proper-name section and the candidate-quality section, now
RESOLVED), ideas/dictionary-growth.md (a decision table: no schema change, no relaxed examples,
ordinary tags), project/vocabulary-tiers.md (the person-name question, sixth filing, answered),
and ideas/entry-followups.md (thread closed; 夏目漱石 needs no ruling). The candidate-pool
contamination thread closes with it: the corpus-harvested bulk was purged, so the raw candidate
count is now the usable count and the requested quality-weighted signal is resolved by
construction. Two entry follow-ups added: 03515 日光 (add the Nikko sense) and the prohibitive
な, which cannot be queued at all because `check_duplicate.py` sees an exact word+reading match
against 09497_na — the same homograph-collision class as 日光.

**Escalated.** The "general is too broad" reviewer-flag family, at ~25-30% of tag-flag volume
for the fifth consecutive filing, went to `reviews/needs_curator.txt` as a two-option decision
rather than a sixth observation.

All 27 observations cleared.)_

## 2026-08-12 (routine wiki harvest — all prior observations cleared)

_(All 26 observations from the 2026-08-11 polish / candidates / accuracy-review runs and the
2026-08-12 polish, new-entries, systemic-fix and accuracy-review runs have been harvested by the
wiki maintenance session of 2026-08-12.

**Nothing new was filed as a priority.** Two filings that read as discoveries were re-discoveries
of open, batch-ready queue items: the braced inline-link base forms are `inline-link-braced-base-form`
(fourth independent re-discovery, measured 35 entries, priority-5 since 2026-07-30 and worked by
none of the four runs that found it), and the zero-link idiom block is `inline-link-block-06800-07100`
— re-measured at 79 of 101 IDs in 06880-06980, with the news that the unbroken run starts at **06896**,
which is the polish frontier itself, so that item's routing decision is now live rather than deferred.

**Three retirements/closures.** The katakana `word_id_lookup` gap does not exist
(`by_reading['べてらん']` resolves; `by_headword['ベテラン']` already carries the hiragana reading —
a katakana query against a hiragana-keyed index). The `style: ["literary"]` template hypothesis
measured **zero** entries in 06800-06999. And the proposal to extend `TAG_MIGRATION` — implied again
by the 2026-08-11 "cheaper from a deterministic membership check than a paid model call" observation —
is closed against the 2026-08-07 decision on the queue item: the map's nine rows clear **8.1%** of the
1,364 off-vocabulary-tagged entries, which is that decision confirmed, not overturned. Fourth proposal.

**Two measurements worth carrying.** Off-vocabulary tags are concentrated as hypothesised, but not
where they were measured: 09000-09499 (48%) and 08000-08499 (40%) hold a third of the population and
23 of 62 blocks are completely clean — so the consequence is *routing* the reviewer by density, since
the reviewer is the chosen instrument. And the 59 dangling cross-references `check_artifacts.py`
correctly suppresses are a candidate vein with a ~2% duplicate rate by construction, only 1 of 59
already queued — against the 72-100% duplicate rates the candidates run measured on common-vocabulary
lenses. Filed as Tooling 108.

Also filed: Tooling 106 (a `links` dimension for `review_accuracy.py`, fourth request, second
measurement at 0 of 13 flags concerning a link), Tooling 107 (check for existing accuracy reviews
before paying for a pass), an update to Tooling 100, and four entry follow-ups (28358 〜ぶり's second
sense; 06886's derived-form spot-check; 00823/01525 若い re-filed a second time; a `time-period` +
`proper-noun` ruling recommendation for historical era names). One curator escalation.

All 26 observations cleared.)_

## 2026-08-13 (routine wiki harvest — all prior observations cleared)

_(All observations from the 2026-08-12 wiki/polish/accuracy-review runs and the 2026-08-13
new-entries/polish runs have been harvested by the wiki maintenance session of 2026-08-13.

**Two new cleanup priorities, both from measuring the local sighting dictionary-wide.**
P55: the 04231 顧みる→省みる wrong-target link is one of **23** links dictionary-wide whose base
form is a homophone of the target — measured over all 273,656 links, after four normalisation
filters that remove 97% of a naive comparison's output (full cascade in
topics/inline-link-integrity.md). P56: the idiom↔body-part cross-reference gap (6 of 6 frontier
entries, both directions bare), scope unmeasured, detector-friendly shape.

**One hypothesis refuted, one proposal overtaken, one lane measured as succeeding.** The
"contiguous off-vocabulary tag band" inferred from two adjacent 46% blocks does not exist: IDs
span 00333–27818, 24 of 62 blocks are completely clean, five blocks hold 54% of the mass. The
proposed drop rule for `positive`/`negative`/`neutral` is overtaken — all three now measure zero
dictionary-wide. And the queue itself fell **2,530 → 1,134 entries in seven days** (55%), the
fastest sustained progress of any cleanup lane on this wiki; `TAG_MIGRATION`'s coverage fell
11.3% → 9.2% as it did, which is the expected direction and closes any fifth proposal to extend
the map.

**Four tooling items and one escalation.** Tooling 109 (escalated): the CI-gate poll loop's
backgrounded `sleep` returns immediately, which explains all three "stale `get_check_runs`"
reports — filed as instrument-defects case 9, and as a curator item because it is a prompt fix.
Tooling 110 (`reviewed_at` not stamped at write time, blocking items 94 and 107), 111 (the
reviewer's `tags` dimension should report only off-vocabulary tags: 87–99% applied vs ~5% for
in-list substitutions), 112 (`check_duplicate.py` blind to kanji/kana variants, kana-headword
entries queried by kanji, and new senses of existing words — 4 of 24 candidates in one batch).
Item 20 gains its first throughput number: 39 priority lines read to find 4 workable entries.

**Two metrics suspended** (quality-metrics §18): the review-queue length cannot be read in either
direction until Tooling 94 ships (a productive window raises it), and the frontier-versus-growth
ratio measures the selector's mode mix, not productivity. Both were asked for by the 35th
refresh's own observations.

**Second curator ruling requested**: `VALID_SEMANTIC` has no place/location and no
sound/perception tag, so ~75 off-list instances have no destination and 音/物音/騒音/足音 cycle
through the sole-`general` detector forever.

Also filed: five entry follow-ups (08989 車席, 08985 日日, 17576 摺り寄る, 06899 顔を出す,
00743 音), and a fifth re-discovery of `inline-link-block-06800-07100` — now being paid for
one entry at a time, since the frontier has entered the block.

All observations cleared.)_

## 2026-08-14 (routine wiki harvest — all prior observations cleared)

_(All 34 observations from the two 2026-08-13 accuracy-review/polish runs, the 2026-08-13
new-entries run, and the 2026-08-14 accuracy-review and polish runs have been harvested by the
wiki maintenance session of 2026-08-14.

**Two new cleanup priorities, both from measuring the sighting instead of filing it.** P57: the
"empty `cross_references` on basic/core nouns" filing came with a hypothesis — that the asymmetry
report is blind to entries holding no references — which is wrong (it iterates sources and
reports every A→B with no B→A). Measuring its output gave the item the hypothesis was reaching
for: of 8,633 one-way pairs, **2,183 (1,550 distinct entries) point at a target with no
references at all**, where the back-reference decision is already made. P58: baseball vocabulary
at **83 `sports` vs 24 `leisure`** of 132 entries, with the false-positive family inside the
cohort (キャップ, ノック, アウト are polysemous). Also sized: register markedness at **231
basic/core nouns**, a review queue rather than a fix list.

**Half a curator escalation closed without a ruling.** The off-list place family (~40 instances)
maps to `geography`, already used by **617 entries** for exactly these words — a `TAG_MIGRATION`
row. The sound/perception half (29 instances) still has no destination, and 04095 足跡 adds a
third gap (physical trace/mark). The off-vocabulary queue re-measured at 998 entries / 1,161
instances / 394 names.

**One retirement retired.** The 2026-08-12 note retiring the `style: ["literary"]` template
hypothesis states "zero entries in 06800–06999"; five carry it, three unmodified since. The
verdict survives (443 entries dictionary-wide; the `literary`+`informal` contradiction is 3
entries corpus-wide, so no sweep) but the number does not — filed as Instrument Defects case 10,
with the rule that a filing which *retires* an item must quote the command it ran.

**Five tooling items and one metrics refresh.** Tooling 113 (`--bare-targets` grouping for the
asymmetry report), 114 (the screening cache holds 1,002 `flagged` of 10,888 under one file-level
timestamp, so `--rescreen-before DATE` is unimplementable until entries are stamped individually),
115 (`--notes-only` link checks), 116 (rendaku warning in `manage_candidates.py add`), 117 (two
furigana detectors); updates to 111 (severity is arbitrary for a set-membership property) and 84
(screening is latency-bound at ~9/min against accuracy review's ~37/min). Metrics 36th refresh:
the off-vocabulary tag family escalated 74 flags for the first time, which makes its apply rate a
leading indicator of taxonomy coverage.

Entry follow-ups filed: 01420/02368 幸せ, 03605 武器 (核武器), 03459 図書カード, 02206 草,
04095 足跡. Re-discoveries needing no item: `inline-link-block-06800-07100` (6th–8th),
`inline-link-split-compound`, `inline-link-stale-noentry` + `stale-calendar-month-links` — the
last already the lowest-numbered open batch-ready queue item, so the next `systemic-fix` run
takes it.

All observations cleared.)_

## 2026-08-15 (routine wiki harvest — all prior observations cleared)

_(All 19 observations from the 2026-08-14 accuracy-review, polish, new-entries and systemic-fix
runs and the 2026-08-15 accuracy-review run have been harvested by the wiki maintenance session
of 2026-08-15.

**The run's largest finding replaced an argument, not an item.** Two polish runs filed the
06900–07000 zero-inline-link band as "a creation batch that skipped linking, worth a targeted
sweep" — the eighth and ninth time that non-item has been filed. It is the comprehensive-polish
frontier, which sat at 06936 when they filed: they were inside the frontier's own bucket
describing the cliff edge (06900–06999 is 59% zero-link, 07000+ is 97–100%). The page arguing
this had been resting on a two-day delta; it now rests on **66 days and 516 runs of
`metrics-history.jsonl`** — the frontier advances **14.3 IDs/day** against **24.1 entries/day**
of growth, net **+9.8/day**, and the gap has not closed in any 7-, 14-, 30- or 66-day window.
Zero-link is now **23,444** against **23,508** entries ahead of the frontier: the same set to
within 64. The "two years to reach ID 30,000" estimate treats a moving target as fixed — at
measured rates the frontier does not converge at all. Escalated to the curator as a strategy
call.

**Two new mechanical priorities, both visible on the live site.** P59: 32 single-kanji サ変 verbs
whose generated potential form is 愛できる / 発できる / 接できる — not possible Japanese; the
class takes 〜せる. P60: 275 instances / 229 entries wrapping katakana in furigana braces, which
renders as `<ruby>ニュース<rt>にゅーす</rt></ruby>` on the live site; 274 of the 275 are provably
lossless to strip, and the 275th is a genuine reading error (23394 `{カキ|がき}`) that no
furigana instrument could ever have found.

**Two proposed detectors retired, and both were the same sighting filed from opposite ends.**
The REGISTER-line formality contradiction returns 8 entries of which ~6 are correct as tagged
("Neutral **to** formal"); the collocation-reading variant returns 419 dominated by the correct
case (寺院, 価格, 苦情, 給与 — where the formal word *is* the headword). Its three named
witnesses had already been fixed by the run that filed them.

**Two filings corrected by counting.** The "small closed set" of grammar terms drifting to
`education` is a five-way convention gap (grammatical 8, language 8, education 6, general 4,
communication 3) whose filing run fixed 名詞 and 音読み to *different* tags in the same pass —
escalated for a ruling. The "11 validate_tags errors: five 〜ずる verbs plus a proper-noun entry"
is 5 + **3** proper nouns + the 3 irregular verbs, where the validator is arguably the one at
fault.

**One "dedicated backlog item" request answered by an item open since 2026-08-01**:
`tag-sole-general`, re-measured at 3,642 entries (from 3,681), i.e. hand-clearing at ~40/day
against a class of 3,600.

**Five tooling items.** 118 (`review_accuracy.py --dimensions tags` is 0% precision *and* 0%
recall over 411 entries — invents tags, misses all 22 real off-vocabulary ones; fix the prompt,
and until then don't run the dimension), 119 (screening truncates the reading in its own report
then flags the truncation it invented — 43/43 false positives), 120 (`conjugation.type` vs POS
check: 3 lines, 2 hits, one of them a wholly wrong conjugation table on 20837 さする), 121
(katakana-base furigana detector), 122 (`add_conjugations.py` generator fix, which must land
before P59 sweeps or `--force` reintroduces all 32). Plus measured throughput for item 84
(accuracy ~4.5 entries/min, screening ~5× slower, and running them concurrently collapses
screening) and a prompt-wording recommendation ("casual" is not a schema `formality` value).

Entry follow-ups filed: 20837 さする, 23394 二枚貝, 10166 寿司屋, 10951 ショート, 04946/04951,
and the January-2026 core-noun note-shape batch.

**Metrics trend (activity H) not run**: `metrics-history.jsonl` holds 516 lines against
`quality-metrics.md`'s last refresh at 509 — 7 new, below the ≥10 threshold. Due next run.

All observations cleared.)_

---

## 2026-08-15 (routine wiki harvest, run 2 — all prior observations cleared)

_(Harvested the 12 observations from the three runs since the midday harvest: polish
05012/06936–06941/06966/07289/07399, accuracy-review 11008–11500, new-entries 30654–30673, and
polish 06942–06947. Five claims were measured dictionary-wide before filing, and three of the
five changed shape under measurement.

**Cleanup P62 filed** (`・` note bullets): confirmed at **2,496 entries / 18,089 lines**, with the
useful new number being that **130 of the top 500** entries on `polishing/priority/notes.txt`
(26%) carry the shape — the largest single distortion measured on that ranking. Added to
`backlog-queue.json` as `notes-nakaguro-bullets`, batch-ready, mechanical.

**P50 re-measured** at **54** (from 55) and, more usefully, found to be six contiguous ID runs
(03949–03969 is 21 consecutive entries) rather than scattered singletons — work it run-by-run.

**The zero-link "January 18/19 creation cohort" is the polish frontier seen through the
creation-date axis.** The cliff is real (2026-01-17: 1.0% zero-link; 2026-01-19: 97.5%) and it
sits on top of the frontier: by ID band the same cliff falls between 06000–06999 (7.5%) and
07000–07999 (98.9%), i.e. at `next: 06947`. Entries were created in ID order, so *any* field
correlated with ID returns a perfect-looking cluster. This is the eighth rediscovery of a
finding with a standing "do not file" note, and the first to explain the recurrence: filed as
**Tooling 124** — print the frontier in the tools sessions already run, rather than in a document
they must recall.

**The `verify_furigana.py` filing was corrected and got worse.** The checker *does* read
`headword` (proved on 01310). What it does is exit 0 with a clean-looking "Entries checked: 0"
summary when its argument matches nothing — and the argument form that matches nothing,
`verify_furigana.py 06940`, is the one CLAUDE.md documents. Filed as **Tooling 123**. The
`validate.py` half stands: schema validation does not gate on furigana, which is why P52's 258
bare-kanji headwords survive.

**The `word_id_lookup` slash-variant gap is 3 headwords, not a class** (3 slash-containing keys
of 28,546; 4 unindexed variant sides). Real, three-line fix, but de-scoped — the third headword-index
hypothesis in three weeks to shrink under measurement.

Also filed: **note-header kanji** without furigana measured at 8 surviving entries, all already
reported by `find_missing_furigana.py`, so a small undrained queue rather than a detector gap;
**Tooling 84 update** reconciling two throughput measurements that disagreed 14× (the 4.5
entries/min figure was measured under concurrent screening — uncontended, `review_accuracy.py`
runs ~62/min, so routine2 §A's 400–600 range target is correct after all and it was the
*screening* pass, at ~8.5/min, that needed the smaller range); **Tooling 111/118 update** (74 of
this window's 108 tag flags are one family, "`general` is too broad", raised at error severity
against a tracked info-level backlog item — four sentences of prompt would remove 82 of 108).
Entry follow-ups filed for the ていうか/というか/つーか cluster (06920, 16105) and 06946.
Two recurrences noted — the empty `description` field and "casual" as a `formality` value were
both filed this morning and re-observed within hours; the "casual" one is escalated to the
curator, since it is one line in `prompts/newentries.md` and wiki sessions do not edit prompts.

All observations cleared.)_

---

## 2026-08-16 (routine wiki harvest — all prior observations cleared)

_(2026-08-16 wiki (Routine v2) harvest: processed all 30 observations from the six runs of
2026-08-15/16 — the wiki metrics-refresh-37 run, two accuracy-review runs (11501–12000,
12001–12341), and three polish runs. Filed: **Tooling 125** (`check_consistency.py --issue
no-collocations` measured 55% false-positive — 3,717 of 6,759 — with the filing run's proposed
dictionary-wide heading rename refused, because it would merge three genuinely different note
sections), **126** (`check_semantic_clusters.py` reads only `prominent_see_also` for
transitivity pairs — confirmed from the code, blind spot measured at 17 entries and de-scoped),
**127** (post-filter the accuracy reviewer's own tag suggestions against `VALID_SEMANTIC`; it
proposed `magic`, `mythology`, `organization-name`), **128** (carry the run's mode into
`reviews/decisions.jsonl` so the §4 self-check precision split stops requiring a hand sort each
refresh), **129** (a swapped-translation detector for examples, after 12305 官邸), **130**
(`check_furigana_format.py` is blind to okurigana swallowed into the ruby — verified on 04651,
with a working detection rule); **update to Tooling 109**, whose stated root cause does not
explain PR #3216's 40-minute stale read. **Cleanup P63** (730 entries with near-synonym
collocation/pattern headings) and **P64** (okurigana-in-ruby, 90 pairs / 123 instances);
**P20 relocated** — 934 entries carry off-vocabulary semantic tags and the hot spot is
08000–08999 (201), not the 11750+ band its filing run named. **Entry follow-ups**: 03647 優勝
(`food` tag), 05212 忍耐 (off-list `endurance`/`psychology`), 04651 関節痛 (`{痛|いたみ}`),
04165 先程 (先ほど orthography) — each verified still-unfixed at harvest time. **Queue**:
`collocation-heading-synonyms` and `furigana-okurigana-in-ruby` added; `unknown-semantic-tags`
re-measured to 934; `crossref-missing-from-notes-prose` re-measured to 1,828 and noted as the
answer to the polish run's request for a "possible new systemic-fix item". **Escalated**: the
notes-opening convention (7,810 entries) and the CI-gate cross-check amendment.
**Re-discoveries needing no new item**: the zero-link block at 06947+ for the tenth time
(Tooling 124 already addresses it); the sole-`general` and stale-`noentry` families, both
already open and batch-ready. **Not filed because measurement refuted them**: the
"notes never state the meaning" premise (all 7,810 such entries have definitions); the
katakana-ruby count of "50 entry files" (a shell-regex artifact — the real figure is 271
instances / 225 files, matching P60's 275/229); and the transitivity `PAIR:`-paragraph template
said to be shared by six named priority-lane verbs (24 entries dictionary-wide carry the shape,
and none of the six is among them).)_

_(2026-08-21 wiki (Routine v2) harvest: processed all 18 observations from the 2026-08-16
accuracy-review run, the 2026-08-17 polish run, and the three 2026-08-20 runs (new-entries,
systemic-fix P35, polish). **Filed**: Cleanup **P65** (conjugation tables transcribed into
notes — measured at 46 entries dictionary-wide) and **P66** (`⟦ください⟧` links split 1,323
`ください` / 237 `下さい`, needs a curator ruling before any sweep); Tooling **131** (promote the
2026-08-20 run's scratchpad longest-match linker into `build/`, with its two hard-won guards),
**132** (`duplicate-conjugation-in-notes` class for `check_artifacts.py`), **133** (point
polishing sessions at the standing rulings they keep re-proposing), **134** (demote same-reading
self-declared homophones out of `check_stale_noentry.py`'s mechanical bucket — third firing,
first identical-pair repeat), **135** (`--pass screening` needs backgrounding/chunking at
~2.3 s/entry, with a "read Quality Metrics §21 first" caveat); Entry Follow-ups 06970 つまずく
(`domain: business` on a literal stumble verb) and the 13-entry "transitive verb glossed
'to be …'" class; candidate-vetting findings added to Word Discovery Strategies; Quality Metrics
refresh 38 (runs 522–536) plus a recompute of the stale all-time by-source table.
**Not filed because measurement refuted them**: the zero-link coverage detector (23,460 entries
dictionary-wide — sixth and seventh re-discovery of a class carrying an explicit *do not file*
ruling; the actionable residue is P50, re-measured at 57); the "several movement verbs share
06970's over-broad `business` domain" class (4 entries dictionary-wide carry `movement` +
`business`, and the other 3 are legitimately business-domain); "`check_stale_noentry.py`
under-weights notes" (it scans `notes`/`usage_notes` at line 135, before examples — the three
sightings were outside the swept band, and all three had already been fixed by their filing run);
"medical compounds harvested from a parent entry" as a candidate-vetting class (exactly 1 of 163
queued words matches); and "CLAUDE.md and comprehensive_polish.md both describe
`word_id_lookup.json` as a flat map" (half-refuted — `comprehensive_polish.md:82` is already
correct; only CLAUDE.md's file-listing line is loose).
**Sharpened rather than filed**: the P35 proper-name false-positive boundary — the test is
whether the target entry documents the proper-noun sense *anywhere*, not whether its lead gloss
carries it (05387 ⟦日光⟧ → 03515_nikkou looks like a member and is not).)_

## 2026-08-23 (routine wiki harvest — all prior observations cleared)

_(The 12 observations from the 2026-08-21 wiki run, the 2026-08-21 polish run, and the 2026-08-22 accuracy-review run were harvested by the 2026-08-23 wiki maintenance session. Filed: Cleanup **P67** (the interrogative family — 12 basic-tier entries, six semantic labels, four POS labels, `needs-decision` on one convention ruling); Tooling **136** (`kanji_list.json`'s stale legacy `count` field, verified 2794 against an actual 2798); four **Entry Follow-ups** (30385 間に合わせる missing transitivity; 12735 突く's 嘘を突く example; and the four katakana nouns tagged `formal` — 05081 バイク, 06960 デバイス, 08988 オペレーティングシステム, 03855 タイトル); a **Register** page section on per-sense formality (12766 念); two **curator escalations** (the interrogative-family tag ruling; whether formality may be set per sense); and an interim note on **Quality Metrics** resolving the 74-hour scheduling gap — the Routine ran on a ~3.0 h cadence for twenty consecutive intervals to 2026-08-17, then resumed on a ~12.0 h cadence held for four consecutive intervals, so it was a schedule change, not an outage, and per-window rates on that page have a ~4× throughput discontinuity at 2026-08-17. Updated with measurements: **P20** — the 08000–08999 hot spot is the 2026-01-25 creation run (191 of 330 entries, 57.9%); **P50** — creation-batch keying refuted, the 03900–03999 block is 5× tighter, and at 57 entries neither keying is needed; **P62** — `・` entries are 24 of the top 100 priority lines against an 8.1% base rate; **entry-pair-consolidation** — the 気持ち merge direction settled by inbound-link count (01385 has 187, 02485 has 19). **Refuted**: the 2026-02-22 creation cohort as a tag hot spot (2.0%, below the 3.0% dictionary-wide rate); a `formality: formal` detector for everyday concrete nouns (214 flags, precise cut of 4); and the suggestion that the sole-`general` check filters 06985–06994 (the observing run had already fixed all ten). **Re-discoveries needing no new item**: duplicate conjugation blocks in verb notes (P31/P54, fifth filing); candidate-queue okurigana twins (Tooling 41/43, third sighting); the note scorer's `・` blindness (inside Tooling 20 since 2026-07-02); and the zero-link observation on 06995–07003, which is above the polish frontier and therefore the standing structural fact, not a defect.)_

## 2026-08-27 (routine wiki harvest — all prior observations cleared)

_(The 29 observations from the 2026-08-24 accuracy-review run, the 2026-08-24 polish run and the
2026-08-26 accuracy-review run were harvested by the 2026-08-27 wiki maintenance session. Filed
with measurements: a **P50** re-measurement (the "zero links in the mid-07000s" band is the
unpolished 99.4%, not a cohort; below the frontier the real population is **57**, unchanged at a
frontier 38 IDs further on, and it sits in blocks of 21 and 9 consecutive entries), Cleanup
**P68** (sole-`education` on discipline names, ~20 of 461), **P69** (kana-only furigana braces,
**753 instances in 529 entries**, two sub-families needing different fixes); Tooling **137** (`screening_status.json` is
a strict subset of the results on disk, short by **12,016** — one end-of-loop `save` is the whole
cause), **138** (screening skips print nothing, which is why the filing run inverted which blocks
were unscreened; its "glob order" diagnosis is refuted — `resolve_entry_ids` emits ascending IDs),
**139** (two clerical flag inflators: 69 parse failures recorded as flags, plus verdicts inferred
from prose); updates to **114** (the per-entry `screened_at` has existed all along, so
`--rescreen-before` is implementable today; whole-disk pre/post-fix flag rates 8.6% vs 5.7%, a
1.5× improvement rather than the 3× a single range suggested), **118** (the reviewer misreports
`politeness` too, not just `semantic`), **111/118** (`general`-is-too-broad measured a third time
at 53 of 93 tag flags), **20** (the scorer credits ALL-CAPS headers only), **134** (the
self-declaration test measured at 7 of 175 with 1 true positive, and the refinement that keeps the
6 good pairs), **135** (a second, 4×-divergent throughput number, and the timeout-loses-the-index
argument); the ten missing `TAG_MIGRATION` entries (all absent, all off-vocabulary, the project's
highest-precision family bottlenecked on a dictionary literal); three prompt recommendations for
the curator (resolve own `noentry` markers in `newentries.md`; check before writing a `noentry`
marker; a naked-Japanese check scoped below the frontier); Entry Follow-ups (07015/16878
{敷|し}き{布団|ぶとん} duplicate; the P19 substring blind spot that made 00126 undetectable, with
the detector's dictionary-wide population measured at 16 entries; 07010's invented 髪抜き).
**Refuted**: `existence` as a batch-fixable catch-all (112 lead-tag entries, but 死ぬ/滅亡/現存
and most of the other 92 verbs are correctly tagged; the crisp state-change cut is **6** entries).
**Re-discoveries needing no new item**: `・` bullets (P62, third filing), the duplicate
conjugation stub in verb notes (P31/P54 + Tooling 132, sixth filing), sole-`general` clusters (a
polish-lane side task by standing ruling, never a sweep), and the zero-link 07013–07022 band (the
fourth filing of the standing structural fact).)_

## 2026-08-31 (routine wiki harvest — all prior observations cleared)

_(The 35 observations from the 2026-08-27 metrics refresh, the 2026-08-27 polish run (07023–07042),
the 2026-08-28 new-entries run (30754–30773) and the 2026-08-29/30 polish and accuracy-review runs
were harvested by the 2026-08-31 wiki maintenance session. Filed with measurements: Tooling **140**
(`score_note_quality.py` does not credit `COMMON COLLOCATIONS` as a patterns section — **5,748
entries** carry substantive notes missing a required section, 2,499 of the 2,965 する-verb cases use
that one heading, and **76 of the worst-scoring 100 in `priority/notes.txt`** are this class against
an 18.8% base rate); **141** (the deep furigana pass runs ~1 entry per 15 min because `DEEP_MODELS`
carries `gemini-2.5-pro`; rate limiting explains ~12 s of it); **142** (`reviews/accuracy/*.json`
carry no staleness marker); **143** (demote katakana base forms out of `check_stale_noentry.py`'s
mechanical bucket — **22 of 123 pairs**, holding **8** sense mismatches including every ロック and
the パート case, and needing no denylist); Cleanup **P70** (shop nouns tagged sole-`building`,
measured at **22**); updates to **112** (the bare-suffix/tilde duplicate shape — 99 tilde-form
headwords, 42 product-classifier `noentry` markers), **123** (bare numeric ID + the
`entries_index.json` dependency), **138** (the standing rule: filter `reviews/screening/` by
`screened_at`, never by which files exist), **111/118** (the `general`-is-too-broad family measured
a fourth time — 37 of 38 tag flags, 4 real errors in 500 entries); a rescope of
`artifact-missing-target-id` (12 → **44**); the katakana-brace **duplicate-item resolution** (273
instances filed simultaneously as an open mechanical fix and a blocked policy question); Entry
Follow-ups (28575 式's missing suffix sense, 00529's invented 目が遠い and the notes-block idiom
class, 13981 義弟's referentially unclear example); a new inline-link family on
`topics/inline-link-integrity.md` (**Shape 3** — the target entry silently covers a different
sense); a taxonomy section on `topics/schema-tag-reliability.md` (**`existence`**, 129 entries, no
denotation); three curator escalations. **Refuted**: the legacy ALL-CAPS notes template as a
January-cohort artifact (**21,073 of 30,564 entries, 69%**, and the rate is *higher* on recent
creation days — 89% on 2026-03-28 against 59% on 2026-01-18); the copied "colour words are
na-adjectives" family (**2 sightings dictionary-wide, both correct**); and the premise that the
product classifiers 製/系/用 "have no entries" (they exist as 〜製, 〜系, 〜用). **Re-discoveries
needing no new item**: sole-`general` in 07026–07042 (P13, standing polish-lane ruling), the
気持ち and 次々 duplicate pairs (`entry-pair-consolidation`, already decided), the review-queue
rise (Tooling 94, unshipped), the furigana screener's fourth 0–5% window, and the `by_reading`
homograph-list truncation.)_

## 2026-09-23 (routine wiki harvest — all prior observations cleared)

_(The 40 observations from 2026-08-31 to 2026-09-22 (the polish, accuracy-review, new-entries, candidates and systemic-fix runs) were harvested by the 2026-09-23 wiki run. Filed as backlog-queue items `priority-lane-skip-window`, `noentry-marker-legacy`, `inline-link-braced-base-okurigana`, `auto-link-kanji-surface-ledger`, `reviewer-notes-fact-quote-prefix` and `tag-language-on-loanwords` (resolved). Also written up as Tooling items 144–146 with prompt recommendations, and as seven Entry Follow-ups. One skill clarification (`formality` values in entry-guidelines).)_

## 2026-10-05 (routine wiki harvest — all prior observations cleared)

_(The 133 observation lines from 2026-09-28 to 2026-10-05 were harvested by the 2026-10-05 wiki run (routine_2026-10-05_010). Filed as backlog-queue items `auto-link-kana-function-split`, `pos-missing-verb-suru`, `reading-missing-suru`, `notes-forms-holds-etymology`, `furigana-doubled-okurigana`, `reviewer-sees-furigana-stripped`, `audio-quoted-particle-reading`, `inline-link-own-form-other-entry` (new) and five updated; one Tooling line; the [entry] lines went to ideas/entry-followups.md "Harvested 2026-10-05", and 23 of them were fixed in the same run.)_

## 2026-10-12 (routine wiki harvest — all prior observations cleared)

_(The 121 observation lines from 2026-10-05 to 2026-10-12 were harvested by the 2026-10-12 wiki run (routine_2026-10-12_014): 14 new backlog-queue items and 4 updated; Tooling 152–154; 30 audio-found furigana errors fixed in the same run; the remaining [entry] lines are in ideas/entry-followups.md "Harvested 2026-10-12".)_


- 2026-10-12 [tooling] harvest_crossrefs.py treats example word pairs listed under RELATED WORDS in a grammar-term entry (自動詞 10977: 開く/開ける, 閉まる/閉める …) as related words and writes reciprocal "related → 自動詞" links onto the eight basic verbs. Reverted by hand and the list moved under COMMON PATTERNS. Worth a guard: skip reciprocals when the source entry is a metalanguage term (tag `language`, grammar noun).
- 2026-10-13 [tooling] auto_link.py honours `unlink` decisions only for pure-hiragana surfaces, so a kanji-surface link to the wrong lexeme comes back on the next mechanical pass. Case: the novel title 『{坊|ぼ}っちゃん』 in 31977 (道後温泉) and 31986 (吾輩は猫である) links to 16357 坊っちゃん "young boy"; unlinked with `--apply-decisions --no-relink` and logged in link_decisions.jsonl, but a later auto_link run will relink it. Worth either honouring decisions for kanji surfaces or skipping text inside 『』 (work titles).
- 2026-10-13 [tooling] harvest_crossrefs.py resolved "{坊|ぼ}っちゃん, こころ" (Soseki novel titles under RELATED WORDS in 31986) to the common nouns 16357 坊っちゃん and 01321 心 and wrote reciprocal links on both. Reverted by hand; the titles were moved under CULTURAL NOTE.
- 2026-10-13 [entry] 20732: audio checks heard まっぷたつ for {真|ま}っ{二|ふた}つ in 20732_mafutatsu_ex1–ex6 (all six examples, and probably the headword furigana); check the furigana ({二|ぷた}).
- 2026-10-13 [entry] 20854: audio checks heard よくぶかい for {欲深|よくふか}い in 20854_yokufukai_ex1–ex4; check the reading (よくぶかい is the commoner reading; the entry is よくふかい throughout).
- 2026-10-13 [entry] 20889: audio checks heard みつぼし for {三|み}つ{星|ほし} in 20889_yoyakukonnan_ex3; check the furigana ({星|ぼし}). (fixed in routine #006)
- 2026-10-13 [entry] 20902: audio checks heard すき for {好|す}み in 20902_hosome_ex2 (パスタは細めが好みです); the furigana should be {好|この}み. (fixed in routine #006)
- 2026-10-13 [entry] 21164: audio checks heard きます for {来|く}ます in 21164_omise_ex3 (よく来ます); the furigana should be {来|き}ます.
- 2026-10-13 [entry] 21206: audio checks heard よくげつばらい for {翌月|よくげつ}{払|はら}い in 21206_yokugetsu_ex2; check the furigana ({払|ばら}い, rendaku).
- 2026-10-13 [entry] 21226: audio checks heard きゅうむ / いそがれ for {急|きゅう}がれている in 21226_koujouteki_ex3; the furigana should be {急|いそ}がれている.
- 2026-10-13 [entry] 21470: audio checks heard りゅうこうして for {流行|りゅうこう}っている in 21470_autaa_ex2; the furigana should be {流行|はや}っている.
- 2026-10-13 [entry] 21540: audio checks heard しんしへい for {新|しん}しい{紙幣|しへい} in 21540_zugara_ex3; the furigana should be {新|あたら}しい.
- 2026-10-13 [entry] 01795: the 痛み entry's examples include 果物の傷みが早い and 床の傷みが激しい, which are 傷み (damage, spoilage), a different word; move or replace them once 傷み has an entry (candidate added).
- 2026-10-13 [entry] 21850: audio checks heard たてよこ for {縦横|じゅうおう} in 21850_juuou_ex1 (縦横十メートルの部屋); dimensions are read たてよこ, so this example belongs to a たてよこ sense, not じゅうおう; fix the furigana or replace the example.
- 2026-10-13 [entry] 21881: audio checks stumbled on {私事|しじ} in 21881_shiji_ex2 (私事ではございますが、この度結婚いたしました); this set phrase is normally read わたくしごと; check the reading.
- 2026-10-13 [tooling] auto_link.py: unlink decisions in reviews/link_decisions.jsonl only guard hiragana surfaces (the guard returns early for katakana), so a katakana link the ledger unlinked comes back on the next mechanical pass. Seen in 09261: ⟦ビート⟧{板|ばん} (kickboard) is relinked to ビート "beat (music)" despite unlink lines from 2026-10-01 and 2026-10-13. Either honour unlink decisions for katakana too, or create ビート板 (candidate C24406) so the compound wins.
- 2026-10-13 [entry] 16962: 日和 sense 2 "opportunism; fence-sitting" belongs to 日和見 (22684), which has its own entry; 日和 alone never means that. Remove sense 2 and its three examples, leaving a pointer to 日和見 in RELATED WORDS.
- 2026-10-13 [entry] 17241 / 14783: ひき肉 and 挽肉 are two entries for the same word (ground meat); a resolve-duplicates decision for the curator (retire one into the other).
- 2026-10-14 [entry] 22364: audio checks heard とりこしぐろう for 取り越し苦労 in 22364_torikosu_ex1; check the furigana (dictionaries give とりこしぐろう).
- 2026-10-14 [entry] 22019: audio checks heard ライバルがいしゃ for ライバル会社 in 22019_jussaku_ex3; check the furigana.
- 2026-10-14 [entry] 22395: examples 1 and 2 read 約束したなのに / 勉強したなのに, which is ungrammatical (したのに); all four checkers dropped the な. The entry's examples need rewriting.
- 2026-10-14 [entry] 22361: 浅まる is a rare word; checkers stumbled on 水位 (すいい) in 22361_asamaru_ex2; worth checking whether the example is natural.
- 2026-10-14 [entry] 01101: 無くなる carries 'pass away' examples written 亡くなる (ex 4, 12, 13 and others); they belong to 02639 亡くなる. Move or replace them, leaving the WATCH OUT pointer.
- 2026-10-14 [entry] 22590: audio checks heard はなしかた for はなししかた in 22590_jirettai_ex1; check the furigana ({話|はなし}し{方|かた} should be {話|はな}し{方|かた})
- 2026-10-14 [entry] 22935: audio checks heard とまり for とままり in 22935_tomari_ex2 and ex3; check the furigana ({泊|とま}まり should be {泊|と}まり)
- 2026-10-14 [entry] 22971: audio checks heard あたらしい for あらしい in 22971_soan_ex2; check the furigana ({新|あら}しい should be {新|あたら}しい)
- 2026-10-14 [entry] 23069: audio checks heard あかるみ for あきるみ in 23069_akugyou_ex2; check the furigana ({明|あき}るみ should be {明|あか}るみ)
- 2026-10-14 [entry] 23088: audio checks heard じゅってんぽ for じゅうてんぽ in 23088_tenanto_ex1; check the furigana on {十|じゅう}{店舗|てんぽ}
- 2026-10-14 [entry] 23182: audio checks heard あっかん for あくかん in 23182_akukan_ex3; check the entry's reading (悪感 is usually read あっかん)
- 2026-10-14 [entry] 03292: example 3 writes {一|ひと}りの青年; the usual spelling is {一人|ひとり}.
- 2026-10-15 [entry] 23307: audio checks heard はんぷくよことび for はんぷくよことびび in 23307_hanpukuyokotobi_ex1–ex4; check the furigana ({反復横跳|はんぷくよことび}び should be {反復横跳|はんぷくよこと}び) — fixed in routine_2026-10-15_002
- 2026-10-15 [entry] 23467: audio checks heard いっぱくぶん for いちはくぶん in 23467_hatsuon_ex3; check the furigana ({一拍分|いちはくぶん} should be {一拍分|いっぱくぶん}) — fixed in routine_2026-10-15_002
- 2026-10-15 [entry] 23262: audio checks objected to すうひゃくぱつ in 23262_kakudantou_ex2; check the furigana ({百|ひゃく}{発|ぱつ} should read すうひゃっぱつ) — fixed in routine_2026-10-15_002
- 2026-10-15 [tooling] review_accuracy.py: in 02101–02900, about 10 of 56 notes-fact flags misread notes that contrast two readings of one kanji (抱く だく/いだく 02131, 汚す よごす/けがす 02327, 面 めん/おもて 02231, 額 がく/ひたい 02607, 金 かね/きん 02666, 問うた 02299, 二階建て 02455). The reviewer appears to see the kanji without the furigana, so "抱く ... 抱く" looks contradictory. Sending the readings in the prompt (or rendering {漢字|かな} as 漢字(かな)) would remove this class of noise.
- 2026-10-15 [pattern] Family terms carry inconsistent politeness/formality tags: お父さん 02855 informal/polite, お母さん 02851 neutral/honorific, お兄さん 02858 and お姉さん 02859 informal/honorific, 妹さん 27448 formal/polite. Pick one convention for respectful family terms and apply it to the set.
- 2026-10-15 [entry] 24004: audio checks heard わかりやすい for ぶんかりやすい in 24004_daiyaguramu_ex1; check the furigana ({分|ぶん}かりやすい should be {分|わ}かりやすい)
- 2026-10-15 [entry] 24323: audio checks heard さいこうび for さいごび in 24323_saigobi_ex1–ex3; the checkers are right: 最後尾 is read さいこうび. The entry's reading, furigana and romaji (saigobi) are wrong; the fix renames the entry (curator decision).
- 2026-10-15 [tooling] audio_pipeline.py run: after the 8-minute recording window the end-of-call billed-cost lookups (generation_cost, 8 tries with growing sleeps, f.result(timeout=180) per future) stalled for 20+ minutes although the endpoint answered a fresh session at once; give that phase an overall deadline and fall back to the estimate.
- 2026-10-16 [entry] 24596: audio checks heard なんぼんも for なんほんも in 24596_tanmono_ex3; 何本 is なんぼん — check the furigana.
- 2026-10-16 [entry] 24742: audio checks heard いときりばさみ for いときりりばさみ in 24742_saihoudougu_ex3; the furigana seems to double the り — check it.
- 2026-10-16 [entry] 24812: audio checks heard かしおりの for かしおりりの in 24812_shinjou_ex3; the furigana seems to double the り — check it.
- 2026-10-16 [entry] 24455: audio checks heard じゅっかしょ for じゅうかしょ in 24455_shuin_ex3; じゅっかしょ is the usual reading — check the furigana.
- 2026-10-16 [entry] 24643: audio checks heard のうさくもつ for のうさくぶつ in 24643_choujuu_ex3; both exist but のうさくもつ is usual — check the furigana.
- 2026-10-16 [tooling] audio_pipeline.py run: the end-of-call stall noted 2026-10-15 recurred on both run calls today (no new results for 8+ and 5+ minutes after the recording window); both were killed and resumed/published. Killing loses the call's billed cost, so runs.jsonl and the ledger recorded $0 until corrected by hand to an estimate ($4.65 for 1,432 examples). The fix (an overall deadline on the cost lookups, falling back to the estimate) is still open.
- 2026-10-16 [tooling] audio_pipeline.py run: the end-of-call stall recurred on all three run calls of cycle routine_2026-10-16_008 (killed each time; 1,820 examples recorded, cost $5.97 estimated by hand). Likely cause: after the pool finishes, run() waits on each pending billed-cost future in turn with f.result(timeout=180), so a slow generation-cost endpoint costs up to 180 s per pending TTS call. One overall deadline for the whole loop (falling back to api.tts_estimate) would fix it.
- 2026-10-16 [entry] 25195: audio checks heard かたしき for けいしき (型式) in 25195_keishiki_ex1 and ex2; for vehicle model designations かたしき is the usual reading — check the furigana and whether the entry should mention it.
- 2026-10-16 [entry] 25219: audio checks heard おすめす for ゆうし (雄雌) in 25219_yuushi_ex1 and ex2; 雄雌 is usually read おすめす (the Sino reading is normally 雌雄 しゆう) — check the headword reading.
- 2026-10-17 [entry] 11250: ルート lacks the math sense "square root" (ルート2, ルートを開く), which is very common; needs a third sense with three examples.
- 2026-10-17 [entry] 25498: audio checks heard さしおさえ for さしおささえ in 25498_shikkousuru_ex5; the furigana reads {押|おさ}さえ — should be {押|お}さえ.
- 2026-10-17 [entry] 25422: audio checks heard だされた for でされた in 25422_touronkai_ex3; 意見が出された is read だされた — check the furigana {出|で}.
- 2026-10-17 [entry] 25684: audio checks heard とおして for とおじて in 25684_nakamaishiki_ex2; 通じて is read つうじて — the furigana {通|とお}じて is wrong.
- 2026-10-17 [entry] 26299: audio checks heard とおして/つうじて for とおじて in 26299_bunryuu_ex3; 通じて is read つうじて — the furigana {通|とお}じて is wrong.
- 2026-10-17 [entry] 26540: audio checks heard あきらか/あきらみ for あきるみ in 26540_yuchakukankei_ex2; 明るみに出る is あかるみ — the furigana {明|あき}るみ is wrong.
- 2026-10-17 [entry] 25875: audio checks heard てっせい for てつせい in 25875_tetsusei_ex2; 鉄製 is normally てっせい — check the headword reading and furigana.
- 2026-10-17 [entry] 26419: audio checks heard ごしちちょう for ごしっちょう in 26419_goshicchou_ex1 and ex3; dictionaries give 五七調 as ごしちちょう — check the headword reading (curator: romaji change).
- 2026-10-17 [entry] 26508: audio checks heard がっしょう/がんしょう for ごうしょう in 26508_goushou_ex2 and ex3; the camera term 合焦 is read がっしょう — check the headword reading (curator: romaji change).
- 2026-10-17 [entry] 26649: audio checks heard こんはいいろ/こうはいいろ for のうはいいろ in 26649_nouhaiiro_ex1 and ex3; 濃灰色 is usually のうかいしょく — check the headword reading.
- 2026-10-17 [entry] 26578: audio checks heard みずばしら for すいちゅう in 26578_suichuu_ex1; both readings exist, みずばしら is the commoner one — check which the entry should lead with.
- 2026-10-17 [entry] 26352: audio checks heard よこめ for よこみ in 26352_yokomi_ex3; "glanced at the neighbour's answers" is 横目で, not 横見で — check the example.
- 2026-10-17 [entry] 26349: audio checks heard のうさくもつ for のうさくぶつ in 26349_gaichou_ex2; 農作物 is usually のうさくもつ — check the furigana.
- 2026-10-18 [pattern] In 11302–11341 (general tier, Sept 2 notes), about one entry in three ends with a headerless paragraph after the last bulleted section, and about one in four has a SIMILAR WORDS or RELATED WORDS bullet naming the headword itself (11303, 11307, 11311, 11321, 11323, 11326, 11328, 11330, 11331, 11333). Both are mechanical to detect; a detector would let systemic-fix clear them ahead of the polish frontier.
- 2026-10-18 [entry] 03717 / 00110: 頬 has two entries, ほお (03717) and ほほ (00110), with overlapping notes; now cross-referenced as synonyms. Whether to merge is a curator call.
- 2026-10-18 [tooling] 32041 緑化: the notes sentence "Also read りょくか, but りょっか is the usual reading" had the final か of each reading linked to the particle か (09473). Two `unlink` lines were logged and applied with `review_links.py --apply-decisions --no-relink`; without `--no-relink` the relink step put both links straight back, and `auto_link.py --dry-run --ids 32041` still reports 2 function-word links to add. The function-word rule appears not to honour per-occurrence unlink decisions, so the next mechanical pass on 32041 will relink them.
- 2026-10-18 [tooling] A SudachiPy scan of unlinked example and notes text finds many unlinked occurrences of compounds that have entries: 交感神経 (13), 句読点 (12), 机上の空論 (10), 新約聖書 / 旧約聖書, 快気祝い, 水耕栽培, 純米酒 and others. The tokenizer splits them (交感 + 神経), and the linker appears not to rejoin the pieces into the compound's entry. A compound-rejoin pass in auto_link.py would close many links at once.
- 2026-10-18 [entry] 27033: audio checks heard じゅっ for じゅう in 27033_genshouritsu_ex2; 十パーセント is read じゅっ(じっ)パーセント — check the furigana on 十.
- 2026-10-18 [entry] 27104: audio checks heard がっこうがえり for がっこうかえり in 27104_geemusentaa_ex2; 学校帰り takes rendaku (がえり) — check the furigana on 帰り.
- 2026-10-18 [entry] 04369: in 04369_kaben_ex2 the TTS voice read 花弁 as はなびら although the furigana says かべん; the furigana is right (botanical sense), the example is held for a human.
- 2026-10-18 [entry] 01210 植える: sense 2 (to instill) is illustrated only by 植えつける, which has its own entry 19913; consider dropping the sense or using bare 植える examples.
- 2026-10-18 [entry] 27566: audio checks rejected 27566_mizuame_ex1; its furigana is {祭|まつり}り (reads まつりり) and should be {祭|まつ}り — fix the furigana. [done 2026-10-18 routine #012]
- 2026-10-19 [entry] 28470: audio checks heard いちわりびき for {一|いっ}{割|わり}{引|び}き in 28470_biki_ex3; check the furigana (一割引き is いちわりびき).
- 2026-10-19 [entry] 28475: audio checks heard おねがいします in 28475_juunin_ex2; the markup {お願|ねが}い puts お inside the braces so the reading drops it; check the furigana (お{願|ねが}い).
- 2026-10-19 [entry] 28659: audio checks heard くちょう for {口|くち}{調|ちょう} in 28659_mukatte_ex3; check the furigana ({口調|くちょう}).
- 2026-10-19 [entry] 28889: audio checks heard ながおし for {長押|なが}し in 28889_nagaoshi_ex1–ex3; check the furigana ({長押|ながお}し), probably the headword too.
- 2026-10-19 [entry] 28671: audio checks heard まぬけだ in 28671_manukeru_ex3 (…{自分|じぶん}でも{間抜|まぬ}けたと{思|おも}う); the sentence wants the noun 間抜けだ, so the example does not show the verb; rewrite it.
- 2026-10-19 [entry] 28618: audio checks heard しょうしかたいさく for {少子|しょうし}{対策|たいさく} in 28618_shoushi_ex3; the usual phrase is 少子化対策; consider rewording.
- 2026-10-19 [tooling] audio_pipeline.py plan sized 2,164 examples for a $5.40 budget at its per-example estimate, but the run cost $0.00285 per accepted example and finished at $6.08 (13 percent over); `run` did not stop for budget because the plan was already fixed. Consider planning with the measured cost per example (drift reports 0.00287).
- 2026-10-20 [entry] 29215: audio checks heard じょうずな for {上手|じょうず}い in 29215_fashiriteeshon_ex3; 上手い reads うまい — check the furigana (or write 上手な)
- 2026-10-20 [entry] 29368: audio checks heard あきらかに for {明|あき}るみに in 29368_akutoku_ex3; 明るみ reads あかるみ — check the furigana
- 2026-10-20 [entry] 29226: audio checks heard じゅっかい for {十|じゅう}{階建|かいだ}て in 29226_kaidate_ex2; usual readings are じっかい / じゅっかい — check the furigana
- 2026-10-20 [entry] 29409: audio checks heard なん for {何|なに}ですか in 29409_hantaigo_ex1; なんですか is the natural reading — check the furigana
- 2026-10-20 [entry] 29061: audio checks heard いっかい-like readings for {一街区|ひとがいく} in 29061_gaiku_ex2; the usual reading is いちがいく — check the furigana
- 2026-10-20 [tooling] audio_pipeline.py run hung for over 12 minutes (no results written after 01:01Z) and ignored its 8-minute stop; it had to be killed, and the run then finished at $6.28 against a $5.40 plan (16 percent over, second day running). Requests inside a call need a hard wall-clock timeout, and plan should size by the measured cost per example (about $0.0030).
- 2026-10-20 [entry] 29840: audio checks heard ごじ for {誤|ご}り in 29840_yominaosu_ex3; 誤り reads あやまり — fix the furigana
- 2026-10-20 [entry] 29935: audio checks heard よばん for {四番|よんばん}{打者|だしゃ} in 29935_datenou_ex3; baseball usage is usually よばん — check the furigana
- 2026-10-20 [entry] 30049: audio checks heard おきゃくさま for {お客様|きゃくさま} in 30049_nyuukinzumi_ex2; the kana お sits inside the furigana brace — write お{客様|きゃくさま}
- 2026-10-20 [entry] 30392: audio checks heard にげる/にじめる for {辞|じ}める in 30392_tekizentoubou_ex6; 辞める reads やめる — fix the furigana
- 2026-10-20 [entry] 30009: audio checks heard よばん for {四番|よんばん} in 30009_yonban_ex5; 四番バッター is usually よばん — check the furigana (and the entry's reading)
- 2026-10-20 [entry] 30107: audio checks heard ろくてんに for {六|ろく}・{二|に} in 30107_kishouchou_ex3; the nakaguro stands for a decimal point — write it so the reading is fixed
- 2026-10-20 [pattern] audio checks hear the sound change (じゅっ, ひゃっ) where furigana gives the citation form: {十|じゅう}パーセント (30143_joushouritsu_ex3), {六十|ろくじゅう}パーセント (30019_kenpeiritsu_ex1), {三十|さんじゅう}キロ (30389_sokudoihan_ex3), {九百|きゅうひゃく}{件|けん} (30453_kyuuhyaku_ex3); consider furigana that matches speech
- 2026-10-21 [entry] 30594: audio checks heard くしょうした for {苦笑|くしょう}いした in 30594_zuboshi_ex4; the word is 苦笑い (にがわらい), so the furigana should be {苦笑|にがわら}い — fixed in routine_2026-10-21_005
- 2026-10-21 [entry] 31979: audio checks heard だじょうだいじん for {太政大臣|だいじょうだいじん} in 31979_tairanokiyomori_ex2; check the furigana (school texts use だじょうだいじん).
- 2026-10-21 [entry] 31165: audio checks heard ごかっけい for {五角形|ごかくけい} in 31165_gokakukei_ex1/ex2; check the furigana (ごかっけい is the common spoken reading).
- 2026-10-22 [entry] 32084: audio checks heard ておりりする for {手織|ており}りする in 32084_nishijinori_ex3; check the furigana (the り is doubled; should be {手織|てお}り). — fixed in routine_2026-10-22_007
- 2026-10-22 [entry] 32139: audio checks heard ろくじゅっ for {六十|ろくじゅう}キロ in 32139_houtei_ex3; check the furigana (ろくじゅっキロ is the usual spoken form).
- 2026-10-23 [tooling] 00869: auto_link.py links the headword's own kanji forms in 直す (00869) — {直|なお}して, {直|なお}せます, {直|なお}している, 12 places in examples and notes — to the suffix entry 〜直す (18371). The link_decisions ledger cannot stop it because the guard covers kana surfaces only; unlink lines get re-linked by --apply-decisions. The linker should treat a suffix entry's forms as the host entry's own headword (no link) inside that entry. — fixed in routine_2026-10-23_004
- 2026-10-23 [tooling] linker: a scan of unlinked example text finds thousands of uses of existing entries written in another spelling, never linked: 子ども 355 (entry 子供), 子どもたち 140, 引っ越し 94 (引越し), 気づく 54 (気付く), 売り上げ 53 (売上), 怪我 49 (けが), 辞める 45 (やめる), 支払い 29 (支払), 入口 26 (入り口), 可愛い 14 (かわいい), 名字 8 (苗字), 玉ねぎ 9 (玉葱). auto_link.py appears to match headword spellings only; a variant-spelling table (or the entries' own variant lists) would close most of these.
- 2026-10-23 [tooling] review_accuracy.py: 9 of 40 flags in 17441–18440 came from the reviewer seeing notes with the furigana stripped, so a sentence contrasting two readings of one spelling reads as nonsense ("two readings: 茶店 and 茶店", 18069; 銅/銅 18355; 弦/弦 18409; 公爵/侯爵 17797). Sending readings in the prompt (e.g. 茶店(さてん)) would remove this noise family.
- 2026-10-23 [entry] 01153 止む: ASPECT line is garbled ("ている indicates ongoing cessation is not applicable"; 止んでいる = has stopped), and SIMILAR WORDS lists 止む itself; SET EXPRESSION repeats 止むを得ない from COMMON PATTERNS.
- 2026-10-23 [entry] 00421: example 1 このシャツは綿100%です uses 綿 in the めん sense (fabric) in the entry for 綿 (わた, wadding); the audio checks disagree on the reading. Replace it with a わた example (布団の綿) or move it to a めん entry.
- 2026-10-23 [entry] 07560: example 3 IPA（アイピーエー） spells the reading out in parentheses, so a reading of the sentence says it twice; drop the parenthesis (the furigana-like gloss belongs in the English or a note).
- 2026-10-23 [entry] 01923 降ろす (core): sense 3 'to withdraw (money)' and its examples ex2, ex10, ex11, ex12, ex15 teach 降ろす for withdrawing money, which is written 下ろす (02029 already has that sense); the notes call 降ろす 'also seen'. Move the money sense to 02029 (examples rewritten with {下|お}ろす), drop it from 01923, and say in WRITING that money is 下ろす. Sense 1 'lower, take down' (棚から箱を, 旗, カーテン, ブラインド) is also usually 下ろす: check it in the same pass. (self-check, interactive 2026-10-23)
- 2026-10-23 [tooling] prompts/newentries.md listed brainstorm candidates with `grep '"brainstorm:'`, which matches nothing: the brainstorm notes put the gloss first ("sweet bun, sweet bread; brainstorm: compound of 00191 菓子"). Fixed the grep and the wording in the prompt this run. routine_next.py's signals report only `seen_in_entry_count`; a brainstorm count there would make the mix visible.
- 2026-10-23 [tooling] audio_digit_readings.py: 19 of the 21 examples the audio run held for a human today are digit examples whose stored reading in audio/digit_readings.json keeps じゅう/ひゃく before a k/s/t/p counter (30センチ さんじゅうせんち, 60% ろくじゅうぱーせんと, 10周年 じゅうしゅうねん, 時速100キロ ひゃくきろ) while the TTS and all checkers say じゅっ/ひゃっ (00047, 00128 ×2, 00142, 00159, 01135, 01193, 01537, 02872, 02984, 03181 ×2, 03263, 03565, 04066, 04280, 04287, 05437 四角形, 05585). The readings follow the old furigana habit; the convention ruled 2026-10-23 (example-sentences skill #11) is じゅっ/いっ. The generator prompt should give the sound-changed form, and the existing confirmed readings with じゅう+[kstp] should be regenerated.

## 2026-10-24 [tooling] make gate needs build/requirements-audio.txt installed
`routine2.md`'s run-start step installs only `build/requirements.txt`, but
`build/tests/test_audio.py` imports `build/audio_api.py`, which imports `requests`
(listed in `build/requirements-audio.txt`). `make gate` therefore fails with three
ModuleNotFoundError test errors in a fresh container until `requests` is installed.
CI installs both requirements files, so this never reaches a PR — it just costs a run
a confusing gate failure. Fix: have the run-start step install both files (or add
`requests` to `build/requirements.txt`). Note that `pip install -r build/requirements-audio.txt`
as a whole fails in this container (`unidic-lite` has no wheel and cannot build), so
installing `requests` alone is the working remedy.

## 2026-10-24 [tooling] digit readings spell じゅう where the skill rules じゅっ
The model-written readings in `audio/digit_readings.json` give 50% as ごじゅうぱーせんと,
60キロ as ろくじゅうきろ, 20ページ as にじゅうぺーじ. The example-sentences skill (item 11,
2026-10-23) rules that 十 before a k/s/t/p counter is じゅっ, and the TTS says じゅっ, so every
such example fails its check and lands in `audio/needs_human.jsonl`. Three were corrected by
hand in the 2026-10-24 systemic-fix cycle, but the whole file should be swept: either regenerate
the readings with the rule in the prompt, or post-process them (a deterministic じゅう→じゅっ /
いち→いっ pass before a counter in katakana or kanji), keeping the old form in `alt_kana`.

## 2026-10-24 audio run: examples held for a human
- 2026-10-24 [entry] 07823: audio checks heard かく for {描|えが}く in 07823_sukeeru_ex6 (15 votes); 絵を描く is said えをかく. Same error as 12174_tenshi_ex1, fixed this run — check the other 描く examples.
- 2026-10-24 [entry] 06176: audio checks heard ほしてき for {保守的|ほしゅてき} in 06176_hoshuteki_ex3 (12 votes); likely a TTS slip, but worth a look at the furigana.
- 2026-10-24 [entry] 06297: audio checks heard はつねつ where the phonetic reading says わつねつ in 06297_hatsunetsu_ex3; the は of 発熱 is being treated as the particle は.
- 2026-10-24 [tooling] Six of the thirteen examples held this run (05331, 05443, 05475, 05480, 08082, 08381) are the じゅう/じゅっ digit-reading class described in the 2026-10-24 systemic-fix observation above. Sweeping audio/digit_readings.json would clear them.
- 2026-10-24 [pattern] Three of nineteen entries in 11621–11639 had a SIMILAR WORDS bullet listing the entry's own headword (11622 元来, 11635 事象, 11636 入手), as did four in cycle 1's batch (04133 夜間, 06453 部下 and others). A detector is easy — a bullet under SIMILAR WORDS or RELATED WORDS whose word matches the entry's headword — and would clear the class in one systemic-fix cycle. Suggest adding it to the cleanup backlog.

- [tooling] 2026-10-24 (routine 2026-10-24_010): furigana spans whose ruby base starts or ends with hiragana that the reading omits (`{お願|ねが}い`, `{お金|かね}`, `{長押|なが}し`) make the audio expected reading drop that kana. 27 spans in 32 entries fixed by moving the kana outside the ruby; a check in validate.py (base's leading/trailing hiragana must appear in the reading) would stop new ones. Careful: digits inside the base (`{3日|みっか}`) are house style and must not be flagged.

- [tooling] 2026-10-24 (routine 2026-10-24_011, audio): 16 of the 18 examples held for a human this run are digit examples whose model-written reading in audio/digit_readings.json uses じゅう/ひゃく before a p/k/s/t counter (90歳 きゅうじゅうさい, 80% はちじゅうぱーせんと, 100キロ ひゃくきろ, 30センチ, 50キロ …) where the house rule (example-sentences #11) and the checkers say じゅっ/ひゃっ. Same class as noted 2026-10-24_004; a sweep of digit_readings.json (regenerate under the rule, or post-process with the old reading kept in alt_kana) would clear these and stop new ones. Others: 12464_komoji_ex6 (ゃ heard や), 15156_beihan_ex3 (米飯 heard as ごはん).
- 2026-10-25 [entry] 21887 先立って: ex4 now reads お{話|はな}した (おはなした, linked to 話す) after routine 2026-10-25_001 replaced {話|はなし}し with {話|はな}し; the original was お{話|はなし}した (お話した). Write お{話|はな}ししたい / お{話|はな}しした (お話しした) and relink; the audio checks heard おはなしした (14 votes).
- 2026-10-25 [entry] 18068 尾: audio checks heard ごひゃっぴ(き) for ごひゃくび in 18068_bi_ex3 and っぴき in ex2 (fish counted with 尾); check whether the examples should read び or be rephrased with 匹.
- [tooling] 2026-10-25 (routine 2026-10-25_009, accuracy-review 22474–23073): with two reviewers, 171 of 600 entries (28.5%) were flagged by at least one (Opus 150, sol 77), above the §A step 4 "25% = noise" line, yet precision was high: 206 of 208 grouped decisions applied. The 25% threshold predates the second reviewer and should be raised or applied per reviewer. The flags clustered on SIMILAR WORDS lines that over-restrict a neighbour word ("specifically", "always", "only"; e.g. 視聴者 only for broadcast, 非行 only juvenile, 啓示 only Christian) and on wrong register labels for neighbours (不気味, スタジオ, 仲間 called literary/casual/informal). Two senses were invented outright and removed: 卓上 "theoretical" (from 机上の空論) and 招き入れる "bring about (trouble)" (from 招く).
- [tooling] 2026-10-26 (routine 2026-10-26_002, accuracy-review 23274–24003): 288 of 730 entries (39%) flagged by at least one reviewer (sol 160, Opus 254), well above the §A "25% = noise" line, yet 388 of 394 grouped decisions were applied (4 rejected, 2 flagged). As on 2026-10-25, the 25% threshold does not indicate noise with two reviewers; it reflects real errors in this older range (overstated "only/never" claims, wrong similar-word glosses).
- 2026-10-26 [entry] 30162 南極圏: explanation leads with "the latitude line at about 66.5 degrees south"; 北極圏 (23417) was corrected to mean the region (the line is 南極線/北極線). Apply the same fix.
- 2026-10-26 [entry] 23470 設定温度: examples 2–3 still present 28°C / 20°C as 設定温度 guidelines, while the notes now say the Cool Biz / Warm Biz figures are room temperatures.
- 2026-10-26 [entry] 23406–23434: 24 entries have notes over the 1,200 / 2,000-character ceiling (pre-existing); a trimming pass is due.
- 2026-10-26 [entry] 02176 息: senses 1 (breath) and 2 (breathing) are one meaning split in two; examples like 息が合う / 息を抜く sit under sense 2. A curator may want to merge them (not done; polish rules forbid restructuring senses).
- 2026-10-26 [entry] 24083 立方: audio checks heard いっかげつ for {一|いち}か{月|げつ} in 24083_rippou_ex3; check the furigana (いっかげつ is the standard reading).
- 2026-10-26 [entry] 23517 メーター: audio checks heard ひゃっきろ for 100キロ (read ひゃくきろ) in 23517_meetaa_ex3; check the digit reading in audio/digit_readings.json.
- 2026-10-26 [entry] 23664 正三角形: audio checks heard せいさんかっけい for せいさんかくけい in 23664_seisankakukei_ex2; both readings are in use, consider a PRONUNCIATION note.
- 2026-10-26 [tooling] accuracy review 24004–24503: 165 of 498 entries (33%) flagged by sol or Opus, over the 25% noise line, but the flags were mostly real: of about 200 adjudicated, 3 rejected/flagged. The excess is Opus `warn` flags on overstated notes ("always", "specifically", "only"): 74 of 85 warns applied. Examples: 24046 四十代 "always よんじゅうだい", 24122 河川敷 "no permanent buildings", 24166 授乳 "specifically breastfeeding".
- 2026-10-26 [entry] 24083 立方 ex3 一か月: fixed to いっかげつ (routine 2026-10-26_005); the observation above is resolved.
- 2026-10-26 [entry] 30066 拍 (はく) has only the musical-beat sense; the phonological sense (mora, as in 五拍) is missing.
- 2026-10-26 [entry] 13144 案ずる and 19881 案じる are two entries for one verb (ずる vs. じる dictionary form); now linked both ways in prominent_see_also. Consolidation is a curator-level call, not a pure spelling duplicate.
- 2026-10-26 [tooling] accuracy review 24504–24763: 68 of 258 entries (26%) flagged by sol or Opus, just over the 25% noise line, but again the flags were real: 81 decisions, 80 applied, 1 to curator, 0 rejected. Most are overstated restrictions in SIMILAR WORDS bullets ("specifically", "exclusively", "almost always"): 24542 傑出, 24548 ペンキ, 24600 賽銭, 24694 割り勘, 24722 押す.
- 2026-10-26 [tooling] check_link_newcomers.py after the 4th new-entries batch: 93 hits, all ⟦ぶり→〜ぶり⟧ suffix links (久しぶり, 三年ぶり) that now share a reading with ブリ 32296 (created earlier today). A grep found none in a fish context; the hits will recur every run until the links are marked keep or the tool learns that ブリ (katakana noun) and 〜ぶり (suffix) cannot collide.
- 2026-10-28 [entry] 01920 否 (core) is headed 否 with the reading いや, and all its examples write the spoken interjection いや as 否 (否、待って). Modern usage writes the interjection in kana, and the kanji alone is normally read いな (か否か, 否めない). A polish cycle fixed the two misread examples (賛成か否か, 否と言えない) and added a WATCH OUT; the headword and the other examples remain a curator-level question (core-tier headword).
- 2026-10-28 [tooling] update_indexes.py did not clear the queued candidates for new 〜-headed entries (〜ずに, 〜ないで, 〜としても, 〜であれ): the candidate word has no 〜 and the headword does. Removed by hand; the sync could strip a leading 〜 before matching.
- 2026-10-28 [tooling] accuracy review 26079–26478: 131 of 399 entries (33%) flagged by sol or Opus, over the 25% noise line, but again the flags were real: 167 decisions, 161 applied, 2 rejected, 4 to curator. Recurring kinds in this 2026-09 creation block: wrong furigana in note compounds (三位一体 さんい, 小花柄 こはながら, 摂り過ぎ せっり, 分け ぶんけ, 男色大鑑 たいかん), invented collocations (鮒の仲間には鮒, 小型車免許, 遅進国, 防音防塀, 膝行後退, 一人付き), and overstated "only/always/specifically" restrictions. The 25% rule reads as noise a rate that this block earns.
- 2026-10-28 [entry] 02004 〜続ける (core) and 02457 ～続ける (core) are two entries for the same auxiliary (same reading and meaning; the headwords differ only in 〜 vs ～). They point at each other in prominent_see_also. A pure spelling duplicate by §E, but both are core-tier, so the merge was left for a dedicated cycle (resolve-duplicates skill).
- 2026-10-29 [tooling] accuracy review 26879–27648: 225 of 744 entries (30%) flagged by sol or Opus, over the 25% noise line, but the flags were not noise: 263 of 265 decisions applied (Opus alone 133, sol alone 46, both 84). The 25% line no longer separates noise from a real error rate in this ID band; consider raising it or measuring precision instead.
- 2026-10-29 [entry] 32138 無双 is tagged noun + adjective-na, but every example uses 無双の; adjective-no may be the right POS tag.
- 2026-10-29 [entry] 02231 面 (つら) sense 2 "surface": examples 4 and 6 (板の面を削る) would normally be read めん; つら is real in carpentry (面一), but the examples need checking.
- 2026-10-29 [entry] 01877 影響: senses 1 (influence, effect) and 2 (impact) are one meaning split in two; merging is beyond a polish.
- 2026-10-29 [entry] 32034 在外: part_of_speech "noun" while tags include adjective-no.
- 2026-10-29 [entry] 29715 剥げる: TRANSITIVITY names 剥がす as its transitive pair; the usual pairs are 剥ぐ/剥げる and 剥がす/剥がれる. The wrong self-link (剥げ → 剥ぐ) in its ASPECT section was unlinked this cycle; the pair statement remains.
- 2026-10-29 [pattern] Harvested cross-reference labels cut off at the first parenthesis ("(broader", "(gentler" in 11908, 11913): check harvest_crossrefs.py label extraction.
- 2026-10-30 [tooling] accuracy-review 28419–29188 (sol + Opus): 242 of 763 entries flagged (32%, above the 25% noise line), yet adjudication applied 284 of 294 decisions: the flags were mostly real older errors (wrong readings 毛糸/四部/多角形/前編/古今, false etymologies, overstated 'always/never' rules, mistranslated glosses), not noise. One applied reading 'fix' was wrong (示威 → しい; it is じい) and was reverted. The 28000s cohort looks error-dense; worth keeping both reviewers on it.
- 2026-10-30 [entry] 28715 捕る: example 2 uses 捕らえた, which is a different verb (捕らえる) from the headword.

- 2026-10-30 [entry] 02199 気 sense 3 (air, atmosphere): several examples (山の頂上は気が澄んでいて, この場所は気がいい) read unnaturally; most speakers would say 空気. The sense and its five examples need a rethink, not a polish pass.
- 2026-10-31 [pattern] accuracy-review 29789–30554 (sol + Opus): 169 of 766 entries flagged (22%), 180 of 183 decisions applied. Most were false absolutes in notes written at creation ('only', 'always', 'never', 'not standard': 増収する/増益する/減収する called non-standard, 今週末に marked ×, 自身 'cannot stand alone', 万 alone 'not used', しちこ/しちせん 'not used'), plus wrong contrasts in SIMILAR WORDS (未収金/未払金 as 'accrued', 本格派 as 'full-repertoire'). The new-entries prompt could warn against restriction claims the writer cannot back with a counterexample check.
- 2026-10-31 [tooling] accuracy-review 30555–30949 (sol + Opus): 136 of 395 entries flagged (34%, above the 25% noise line), but adjudication applied 151 of 158 decisions; as in the 28000s, the flags were real creation-era errors (Yamanote inner/outer loop directions reversed, 主夫 called gender-neutral, 一俵-type readings such as 本瓦葺き ほんかわらぶき and 馬乗り袴 はかま, geckos given suction organs, 税を科す, 品不足 contrasted with 品薄, false 'only/never' rules), not reviewer noise. The 30000s cohort is as error-dense as the 28000s; keep both reviewers on it.
- 2026-10-31 [entry] 11995 哀れむ and 16875 憐れむ look like a pure spelling duplicate (same reading, same 'to pity' sense; 11995 also has a literary sense 2). A polish run should compare them and retire one into the other per routine2.md §E.
- 2026-11-02 [pattern] accuracy-review 00001–00607 (first sol pass over the oldest entries): verb notes from the early batches repeatedly misstate aspect and pairs. Transitive action verbs were said to give a resulting state with ている (閉める, 開ける, 払う, 作る, 編む; the state is てある or the intransitive partner), and "No pair verb" was written for verbs that have one (乗る/乗せる, 脱ぐ/脱げる; 干す was paired with 乾く, 浮く with 浮かべる). A detector over the ASPECT and TRANSITIVITY lines of verb notes in 00001–05000 (ている "resulting state" on a transitive verb; "No pair verb" where the pair list has a partner) would make a good systemic-fix item before the review reaches them.
- 2026-11-02 [entry] 00263 急に had a sense "quickly, hurriedly" with five examples that meant 急いで; the sense is now "sharply (of a change)" and the examples were replaced. Other old adverb entries may confuse 急に/急いで or すぐ/早く the same way.
- 2026-11-02 [entry] 32573 瑠璃: audio checks (all four) heard しちほう for {七宝|しっぽう} in 32573_ruri_ex2; in the Buddhist "seven treasures" sense しちほう is the usual reading (しっぽう is cloisonné). Check the furigana.
- 2026-11-02 [entry] 32606 二等辺三角形: audio checks heard さんかっけい for さんかくけい in ex1 and ex3 (same as 23664 正三角形); both readings are in use, consider a PRONUNCIATION note.
- 2026-11-02 [tooling] auto_link.py links the intransitive ほどける/ほどけ to 10504 ほどく though 18700 解ける (ほどける) exists (07102 縫い目, retargeted by hand this cycle); other entries may carry the same mislink.
- 2026-11-02 [tooling] Accuracy review 00708–00807: 27 of 100 entries flagged (above the 25% noise line), but all 32 flags were real and applied, so this is not reviewer noise: the old basic-tier notes carry many errors. One template error recurs: "TRANSITIVITY: … No pair verb." was false for 曇る (曇らす), すく (すかす), 立つ (立てる), 飛ぶ (飛ばす). 76 entries carry the phrase (00283 見る, 00396 食べる, 00660 登る, 00757 座る (座らせる?) …); a systemic-fix item could check each claim.
- 2026-11-03 [tooling] Accuracy review 00808–01557: 184 of 743 entries flagged (24.8%), 221 of 226 decisions applied, so again not noise: the old basic/core-tier notes carry template errors. Recurring: "ASPECT: ている indicates resulting state" on transitive action verbs (盗む, 足す, 塗る, 建てる, 壊す, 折る, 届ける, 伝える, 変える, 並べる, 入れる, 謝る …: ている is progressive/habitual there; the state is てある or the intransitive partner), and "No pair verb" claims that were false (慣れる/慣らす, 降る/降らす, 生きる/生かす, 受ける/受かる). A systemic-fix detector over the ASPECT line of transitive verbs would catch the rest.
- 2026-11-03 [tooling] auto_link.py links verb stems to noun entries: 別れた → 03788 別れ in 01113, 投げ → 21942 投げ throughout 01135. Check whether the verb-stem guard misses these.
- 2026-11-03 [tooling] auto_link.py links the compound {七五三|しちごさん}参り to the verb 01322 参る (06185 notes); the noun お参り/参り is meant. Check the verb-stem guard for 〜参り compounds.
- 2026-11-03 [tooling] auto_link.py links ichidan stems to the godan verb of the same kanji: 詰め(る) → 27840 詰む (02078 examples 4–5, also in 07707 and 19030), 済ませ(る) → 01950 済む and 傷め(る) → 10061 傷む in the notes of 02064 and 02098 (the headwords themselves). Fixed by unlink decisions in 02064/02078/02098; 07707 and 19030 still need checking. The resolver may prefer the godan reading of an -e stem when the ichidan verb is the current entry (self-link suppressed, so it falls through).
- 2026-11-03 [tooling] accuracy-review 02108–02315: 51 of 201 entries flagged (25.4%, just over the 25% noise line), but 79 of 81 issues were real and applied (the 2 rejects were furigana misreads of ひき{肉|にく} and お{肉|にく} in 02240). Not reviewer noise: the basic-tier 02100s carry many over-absolute notes claims (県 'always' a suffix, 碁 'not する', 列 'more formal than' 行列) and folk etymologies (名前 'front name', 鯉 'near villages', 屋根 'root').
- 2026-11-04 [tooling] harvest_crossrefs.py resolves a katakana-only term by reading to a kanji headword: ダッシュ (dash) in 22558's SIMILAR WORDS became a contrast to 12214 奪取 (だっしゅ), plus the reciprocal. Both removed by hand in this cycle, and 22558/12214 kept out of the harvest step; a re-harvest of 22558 would re-add it. Guard: in resolve_term, when the term is all katakana, drop kana candidates whose headword has kanji. ダッシュ is now candidate C25666.
- 2026-11-04 [tooling] review_links.py (Claude Opus) flags ころ after の or a clause (子どものころ, 小さいころ) as "the noun 頃, not 03091 〜ころ" in nearly every self-check; 15 keep decisions now say 03091 covers that use. Either widen 03091's gloss to "time (when)" so the judge stops flagging it, or give the judge prompt the entry's full sense list.
- 2026-11-04 [entry] 26062 抜け込む is glossed "to slip into; to sneak into", but 抜け込む is not a common verb (忍び込む, 潜り込む are the usual ones); check whether the entry should be retired or rewritten (curator).
- 2026-11-05 [entry] 32770: audio checks heard かろやか for 軽やか (furigana かるやか) in 32770_kamoshika_ex3; check the furigana (軽やか is read かろやか).
- 2026-11-05 [entry] 24806 跳ね返し: after the curator dropped sense 2, sense 1's examples 批判を跳ね返しにする and 逆境からの跳ね返し read as unnatural; a polish pass should replace them.
- 2026-11-05 [tooling] accuracy-review 04122–04330: 52 of 201 entries (26%) flagged by either reviewer, over the 25% noise line, but 68 of 69 adjudicated flags were genuine (04279 内線 carried a whole bogus 'civil war' sense belonging to 内戦; 04301 乗換 examples used malformed 乗換ました; 04145 高層雲 read こうそうくも). Not reviewer noise: this early-2026 block (04100s–04300s) is simply error-dense, and Claude Opus found about twice as many real issues as gpt-6.1-sol (48 vs 24 entries flagged).
- 2026-11-06 [entry] 05827 惣菜 and 16739 総菜 are two entries for the same word (そうざい, prepared side dish), differing only in spelling: a pure spelling duplicate for a systemic-fix or polish cycle to merge under §E (keep the commoner spelling, move the other under WRITING).

- 2026-11-07 [pattern] [tooling] Creation-era entries around 12400 put the kanji breakdown of a compound ("{対|たい} (facing) + {話|わ} (talk)") under a COMMON PATTERNS: header as the first notes section; 9 of 18 frontier entries in 12397–12414 had it, fixed to WRITING by hand. A detector for notes that begin "COMMON PATTERNS:\n" followed by a single non-bullet line containing " + " would find the rest; the fix (rename the header to WRITING) is mechanical.
- 2026-11-07 [tooling] accuracy-review 06611–07380: 193 of 688 entries (28%) flagged by either reviewer, over the 25% noise line, but about 220 of 230 adjudicated decisions were applied: not noise. The dominant family was notes-fact (229 of 301 issues), mostly false absolutes ("never", "always", "only") in SIMILAR WORDS contrasts and doubtful etymologies (まんまと, ふてぶてしい, 横柄, 新米); several wrong readings (初日-type: 中目 ちゅうめ, 夏掛け なつがけ, 長細い ながほそい) and malformed ruby (馴染(な)じむ, 高(た)か飛び込み). A detector for notes absolutes ("never", "only ever", "always", "not interchangeable") in this 06000–07000 creation era would find more.
- 2026-11-08 [entry] 32996: audio checks heard ひゃくななじゅっセンチ for {百七十|ひゃくななじゅう}センチ in 32996_tanpatsu_ex3; check the furigana (ななじゅっ before a counter is the common spoken form).
- 2026-11-08 [entry] 24479 仔猫: the closure candidate 子猫 was dropped because this entry covers the word, but its own notes say 子猫 is the commoner spelling. The headword should probably be 子猫, with 仔猫 under WRITING (the ID 24479_koneko stays the same).
- 2026-11-08 [tooling] accuracy-review 07381–07630: 66 of 250 entries (26%) flagged by either reviewer, just over the 25% noise line, but 78 of 79 decisions were applied: not noise. Claude Opus raised most (53 alone vs 7 for sol alone, 18 both). Two recurring patterns in this creation era: antonyms listed under SIMILAR WORDS without an '(opposite)' label (衰退, 臆病, 大胆, よそよそしい, 満席, 滞る), and wrong kanji etymologies (散策 策 = cane, 台頭 from 擡頭, 刷新 刷 = sweep clean, 格上げ かくあげ). A detector for SIMILAR WORDS bullets whose target is an antonym in cross_references would find more.

- [entry] 33121: audio checks heard こうざんじ for 高山寺 (furigana こうさんじ) in 33121_choujuugiga_ex2; check the furigana — the Kyoto temple of the Chōjū-giga is usually read こうざんじ. (routine 2026-11-08 #023, audio)
- [tooling] 33157: audio checks heard ひゃっきろ for 100キロ (stored digit reading ひゃくきろ) in 33157_houteisokudo_ex2; the digit reading should allow the sound change before キロ (ひゃっキロ). (routine 2026-11-08 #023, audio)
- [tooling] 2026-11-09 routine 019: auto_link split kana inside a quoted reading (やまと|こく → コク) and katakana compounds (ブルー|インパルス, ベッド|タウン); review_links (Opus) passed all three. Consider skipping kana tokens inside a quoted reading and inside an unbroken katakana run.
- [entry] 33240: audio checks heard はちじゅうはっかしょ for {八十八|はちじゅうはち}か{所|しょ} in 33240_kouboudaishi_ex3 (all four checkers); check the furigana: the furigana should give the っ (はっ) form, e.g. {八十八|はちじゅうはっ}か{所|しょ} or {八十八箇所|はちじゅうはっかしょ}. (2026-11-09 routine 021)
- 2026-11-10 [tooling] build/brainstorm_candidates.py filter raises TypeError when an own-list row has seed_id null (field lens); sort key should coerce None to ''. (routine 2026-11-10 #001)
- 2026-11-10 [entry] 12642 幾多 is tagged pre-noun-adjectival, but it takes の (幾多の困難) and is a noun in most analyses (also adverbial: 幾多ある); the POS needs a decision. (routine 2026-11-10 #002)
- 2026-11-10 [entry] 13904 翻る sense 2 (判決が翻った, 態度が翻った): verdicts and decisions are usually 覆る, and reversing them is 翻す (前言を翻す); the intransitive 翻る for a reversed verdict is doubtful. The sense and its examples need checking. (routine 2026-11-10 #006)
- [tooling] 2026-11-10: `make gate` before `git add` validates only tracked changes, so brand-new (untracked) entry files skip the --changed-only checks; CI then failed PR #4308 on kana-only braces the linker wrapped ({バブル|ばぶる}). Stage new entries before `make gate`, or have validate.py --changed-only include untracked files.
- [entry] 33322: audio checks heard せんぷ for {先負|せんぶ} in 33322_senbu_ex1 (TTS read せんぷ; all four checkers agreed); check the furigana. せんぷ is a recognized variant reading, so the notes may want to mention it. (routine 2026-11-11 08:15 run, audio cycle)
- [tooling] 2026-11-11 auto_link links the negative auxiliary ない (and contractions なきゃ, なく in なくちゃ) to 01118_nai, whose senses cover only the adjective ない (nonexistent; not have); seen in new entry 33420. Either add an auxiliary sense to 01118 or have the linker skip auxiliary ない.
- [entry] 2026-11-11 04582 老いる: sense 2 (to become worn, decline) examples 組織が老いてきている and 文化が老いて read unnaturally; one building example replaced this run; the sense may need rethinking (figurative 老いる is mostly of people's spirit or towns).
- [entry] 2026-11-12 13147 格: sense 2 "standard, norm" now has one example (格に則って進める) after its 格に合わない example moved to sense 1; the sense itself is doubtful (格式/規格 territory) and needs a rewrite or merge.
- [entry] 2026-11-14 03423 だって covers only 'but/because' and 'even'; sentence-final だって (だ + quotative って, 本当だって 'it's true, I tell you') has no sense or entry. Link in 03347 ex3 unlinked.
- [tooling] 2026-11-14 pipeline/metrics_snapshot.py rejects --mode explore-groups (not in its choices), so explore-groups cycles record no metrics line.
- [tooling] 2026-11-14 Older examples keep bare kanji words whose entries were created later (冷戦 31609 bare in 7 examples, 強豪, 和平, 国際社会, 学生時代, 今季 likewise): auto_link runs only on changed IDs. A periodic whole-dictionary auto_link pass, or a pass over entries that use a newcomer's surface, would link them.
- [entry] 2026-11-14 01300 ございます is tagged verb-godan / verb_class godan-su, but it is the ます form of ござる (an irregular godan-ru verb); the class tag and any conjugation table need a look.
- [entry] 2026-11-14 Possible overlapping entries with the same spelling: 13040 号 (noun, suffix) and 04024 〜号 (suffix); 13041 和 (noun, prefix) and 00418 和〜 (prefix). Each pair is linked by prominent_see_also; a merge would be a curator decision (not a pure spelling duplicate).
- [tooling] 2026-11-15 pipeline/metrics_snapshot.py rejects --mode explore-groups (its choices predate the mode), so explore-groups cycles record no metrics line; add the mode to its choices.
- [entry] 2026-11-15 13144 案ずる: pos verb-irregular (ずる verb) but metadata verb_class is "ichidan"; check which class the conjugation table and checker expect before changing (conjugation-check mode).
- [tooling] 2026-11-15 build/brainstorm_candidates.py filter: TypeError in the sort when a proposal's seed_id is null (field lens, own proposals). Use "" or make the sort key tolerate None.
- [entry] 2026-11-16 13199 歴代: pos lists pre-noun-adjectival, but 歴代 is a noun used with の or as a prefix (歴代最高), not a 連体詞; check whether the tag should go.
- [entry] 2026-11-16 33625 合板: audio checks heard ごうばん for 合板 in 33625_gouhan_ex1 and ex3; the furigana ごうはん is the dictionary reading, but ごうばん is common in speech; consider naming it under WATCH OUT or PRONUNCIATION.
- [tooling] 2026-11-17 auto_link.py links an ichidan verb entry's own stem to another entry when the stem is not a separate entry of its own: 06853 焼き付ける had every 焼き付け(た/て/たい) in its examples and notes linked to intransitive 焼き付く (26882); unlinked via link_decisions. A rough scan finds about 170 ichidan entries whose own stem links elsewhere (空ける→空く, 休める→休む, 沈める→沈む, 近づける→近づく, 売れる→売る …); some point to a real noun (眺め, まとめ) and may be right. Candidate detector: link surface == headword minus る, target ≠ the entry itself.
- [entry] 2026-11-17 00770 勉強: metadata.tags.pos is [noun] only, though the notes and sense 2 (勉強する "to give a discount") use it as a suru verb; adding verb-suru needs transitivity and a conjugation table, so left for a polish pass that can add them.
- [entry] 2026-11-19 11995 哀れむ / 16875 憐れむ: same reading あわれむ, same meaning "to pity"; a pure spelling duplicate (§E): keep the commoner spelling, merge, retire the other. Both now sit in emotion's "Sympathy and compassion" group.
- [entry] 2026-11-19 07844 物悲しい (ものがなしい) / 18990 物悲しい (ものかなしい): two entries for one word under two readings; consider merging under ものがなしい with ものかなしい named as a variant reading (a reading change, so a curator call if it means retiring 18990).
- 2026-11-21 [tooling] [pattern] Inline links to 続く that are really forms of 続ける: 427 links in 389 entries (119 `⟦{続|つづ}ける→続く：00903_tsuzuku⟧`, 308 `⟦{続|つづ}け…→続く：00903⟧` such as 続けて, 続けた). Only 24 links point at 01231 続ける. 01231 seems to be a later entry, and the linker never touches an existing link, so the old links stay wrong (entry-followups.md already notes one for 08032 足踏み "for want of a 続ける entry"). `check_link_baseform.py` cannot see it because the stored base form says 続く. Fix is a retarget sweep (systemic-fix): every link whose surface starts with {続|つづ}け → 01231_tsuzukeru (or 02004 〜続ける where it follows a verb stem); {続|つづ}けば → 続く is correct and stays. Worth a general detector: links whose surface's Sudachi lemma differs from the stored base form. Seen in 11192 リハビリ (polish 2026-11-21).

- [entry] 2026-11-22 explore-groups: 18855 流し (kitchen sink) carries the semantic tag movement; it belongs under daily-life/building. 00326 縫う is tagged movement (for 人ごみを縫う) but its main sense is sewing; check the tags.
- [tooling] 2026-11-26: the selector chose systemic-fix with the standing check `tag-proverb-idiom-mismatch` twice in one run (cycles 2 and 8); both times the detector returned 0 flags, so each cycle produced only a re-measurement note. A standing check at scope 0 could be skipped by `routine_next.py` until new entries arrive (or until N days pass), so systemic-fix picks an item with work.
- [tooling] 2026-11-27: fixed. `select_backlog_item` in pipeline/routine_next.py now passes over an open item measured at scope 0 within the last 7 days while any other batch-ready item is available (unit test added). The next systemic-fix pick is entry-pair-consolidation.
- [entry] 2026-11-27 explore-groups: 32795 甲 is tagged body-part but its gloss is "the first party (A)" (contract sense); if the entry also covers 甲 "back of the hand/shell", the gloss should say so, otherwise the tag is wrong. 06815 かぶれる (to get a rash; to be infatuated with) is tagged cognition; health fits sense 1 better. Both left at tag level.
- [tooling] 2026-11-29 polish: in 14002 聞かす the notes' 聞かせて/聞かせた/聞かせている and 聞かせる are auto-linked to 00483 聞く, although 20926 聞かせる has its own entry. The linker reduces causative-looking ichidan verbs to the base verb; a lexicalized causative with its own entry (聞かせる, 見せる?) should probably win. Left as linked.
- [pattern] 2026-11-29 (routine polish, 14020–14044): most entries in this block open with a headerless "A compound of X and Y." line and end with a headerless prose paragraph that visually falls under the preceding COMMON COLLOCATIONS list. A detector for "headerless paragraph after a section" (not the opening one) would find the rest of the block mechanically; the fix needs a header choice (usually USAGE or CULTURAL NOTE), so it is judgment work.
- [tooling] 2026-11-29 polish (routine #022): several definitions carry bare kanji in `explanation` (14058 英気を養う, 14069 習慣, 14079 蘊蓄を傾ける, 14853 漢語/外来語/和語, 18100 日本赤十字社, 18334 華族制度; 14083 本 still open). verify_furigana / validate do not seem to check the explanation field; a detector over `definitions[].explanation` for kanji outside {…|…} would find the rest.
- [entry] 34144: audio checks heard にじゅっぷん for {二十分|にじっぷん} in 34144_yakiiro_ex3; both readings are standard, but にじゅっぷん is the commoner one; consider changing the furigana (2026-11-30 audio)
- [entry] 34090: audio held 34090_nagaburo_ex1 (姉は長風呂だ。): all checkers heard an extra は/く in the TTS reading; furigana ながぶろ is right, a TTS failure (2026-11-30 audio)
- [tooling] 2026-11-30 systemic-fix (kana-surface-kanji-base-links): 3 links of かむ in 鼻をかむ (05254 塵紙 and two others) pointed at 01205 噛む 'bite'; I unlinked them, but an entry for 鼻をかむ exists (20073), and the linker did not link the phrase on relink. A later pass could hand-link 鼻をかむ there (a retarget line cannot be added once the link is gone).
