# Japanese-English Learner's Dictionary - Project Status

**Last updated**: 2026-10-26
**Current phase**: Phase 6 - Continued Expansion & Polish

**Live site**: https://www.tkgje.jp/

> **Full history**: Older change logs are archived in [PROJECT_STATUS-archive.md](PROJECT_STATUS-archive.md).
> **Quick reference**: See [PROJECT_CONTEXT_BRIEF.md](PROJECT_CONTEXT_BRIEF.md) for a concise session-start overview.
> **Project setup**: See [CLAUDE.md](CLAUDE.md) for commands, file placement, and skills.

## Current State

**Phase 6: Continued Expansion & Polish** — Adding vocabulary while maintaining v2 quality standards, with an automated pipeline for batch maintenance tasks. The dictionary uses an original three-tier vocabulary classification (basic, core, general) instead of JLPT levels.

### Content Status

These counts are approximate. Run `make report` for accurate, up-to-date numbers.

| Metric | Value |
|--------|-------|
| Total entries | ~30,764 |
| Basic tier | 801 (closed) |
| Core tier | ~1,982 (closed) |
| General tier | ~27,981 (open) |
| Candidate words | ~188 (all vetted; queue cleaned 2026-08-11) |
| Cross-references | ~19,000 |
| Example sentences | ~119,000 |

## v2 Quality Standards

Based on multi-model LLM evaluation (Claude Haiku 4.5, GPT-5.2, Gemini 3 Flash), these are the priority enhancements:

### HIGH PRIORITY
1. **Verb transitivity** - Add 自動詞/他動詞 and pair verbs to all verb entries
2. **Aspect notes** - Explain ている behavior for verbs with non-obvious meanings
3. **Particle predicate lists** - List verbs/adjectives requiring each particle
4. **Collocation patterns** - Add common noun-verb pairings

### MEDIUM PRIORITY
1. **Register labels** - Mark casual/neutral/formal for all entries
2. **Similar words** - Add contrastive sections for semantic neighbors
3. **Adjective forms** - Add adverbial (〜く/〜に) and noun forms (〜さ)
4. **Example progression** - Ensure simple → complex ordering

### LOW PRIORITY
1. **Kanji orthography notes** - When to use kanji vs. hiragana
2. **Cultural notes** - Expand where significant
3. **Keigo references** - Link to honorific forms

## Recent Changes

### 2026-12-14 (71 candidates queued: compounds of basic words, electronics, mimetic adverbs)

A candidates cycle queued 71 words from three brainstorm batches: compounds and register partners of basic headwords (両隣, 隣近所, 四十肩, 夕刻, 不惑, 愛妻, 腕利き, 腕が立つ, 鍋奉行, 地ビール, 酒癖, すまない), the electronics field (電子辞書, 電気ケトル, ルーター, ドライブレコーダー, 文字化け, 予測変換, 待ち受け), and mimetic adverbs (めっきり, くよくよ, ずらり, しんと, ぽんと, にやり, ぺこり). No closure words were waiting: every undefined word found in the examples was a fragment, a spelling of an entry, or part of an idiom that has its own entry. すいません and ファミリーレストラン were added as spellings of すみません and ファミレス instead of entries.

### 2026-12-13 (7 more new entries: suffixes and ezFurigana words)

A short new-entries cycle at the end of the run added 7 entries (34429–34435): 〜順, 〜署, 〜回目 (affixes gap), and かつら, からすると, カーネーション, 〜街 (looked up on ezFurigana and not found). 21 existing links where 順 is used as a suffix (年齢順, 番号順, 小さい順) now point to 〜順. The candidate 丸〜 was dropped (丸 already has the sense "whole, entire"). Self-check: nothing to fix.

### 2026-12-13 (20 new entries: affixes and ezFurigana words)

A new-entries cycle added 20 entries (34409–34428). From the "affixes" gap: 〜園, 〜院, 〜別, 〜柄, 〜汁, 〜漬け, 〜病, 〜症, 〜難. From ezFurigana lookups: 大〜 (おお), おぼろ, 〜回戦, 海戦, 係官, 化する, 過多, カタルシス, 片割れ, カトリック, 喝. 30 existing links where 別, 柄 or 難 was used as a suffix (男女別, チェック柄, 経営難) were pointed to the new suffix entries. The candidate 〜鍋 was dropped (鍋 already has the hot-pot sense). Self-check: 2 flags, both applied.

### 2026-12-12 (14 new entries: brainstorm and ezFurigana words)

A new-entries cycle added 14 entries (34395–34408). Brainstormed (economics field and the "affixes" gap): 独占禁止法, 値崩れ, 新〜, 〜人前, 〜流, 準〜, 〜力. From ezFurigana lookups: お手元, 思い起こす, お約束, オレンジ色, オーソドックス, 帰りがけ, 返り咲く. No closure candidates were queued. The candidate 〜層 was dropped (the entry 層 already covers the suffix). Self-check: 2 flags, both applied.

### 2026-12-11 (8 more new entries: brainstorm and ezFurigana words)

A short new-entries cycle at the end of the run added 8 entries (34386–34388, 34390–34394): 貿易収支, 上振れ, 下振れ (economics field), 帰する (one-kanji する verbs), and お告げ, 怖じ気, オフィシャル, エノキダケ (looked up on ezFurigana and not found). 乗じる was written and then discarded before commit: it is the same verb as the existing entry 乗ずる (18394), so it was listed there as another form instead, as were 殉じる (under 殉ずる) and 断じる (under 断ずる), which were also removed from the queue. The self-check found nothing to fix.

