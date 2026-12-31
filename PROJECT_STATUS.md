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

### 2026-12-31 (20 new entries: advanced grammar patterns and everyday words)

A new-entries cycle added 20 entries (35222–35241): patterns such as あっての, とあって, にかけては, が早いか and てやまない, and words such as 森林浴, 県警, 都庁, 丸椅子 and 上戸. 有休 was added to 有給 as another spelling.

### 2026-12-30 (20 new entries: idioms, finance and everyday words)

A new-entries cycle added 20 entries (35202–35221): words such as ご愁傷様, 屋根裏部屋, 軍配が上がる, 三途の川, 焦げ付き, 地銀 and 追徴課税.

### 2026-12-30 (candidate restock: 44 newspaper abbreviations)

A candidates cycle queued 44 clipped names newspapers use as ordinary words, such as 米中, 経産省, 府警, 簡裁 and 選管.

### 2026-12-29 (13 new entries: household and everyday words)

A second new-entries cycle of the run added 13 entries (35189–35201): words such as 土いじり, へっぴり腰, 猫も杓子も, 温野菜, 二段ベッド, 羽毛布団 and 衝立.

### 2026-12-29 (20 new entries: weather, health, set phrases and patterns)

A new-entries cycle added 20 entries (35169–35188): words such as つゆ, 夏風邪, うろこ雲, 里山 and 水増し, and the patterns としたら, ずじまい, に越したことはない and や否や.
