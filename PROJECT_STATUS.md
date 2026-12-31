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

### 2026-12-31 (15 new entries: everyday, geography and abstract words)

A new-entries cycle added 15 entries (35272–35286): words such as どこかしら, 挨拶回り, 金回り, 海流, 県庁所在地, 家財道具 and イデオロギー.

### 2026-12-31 (candidate restock: 59 words)

A candidates cycle queued 59 brainstormed words: related words of basic headwords, geography terms such as 扇状地 and 海流, and one-kanji する verbs such as 与する and 御する.

### 2026-12-31 (20 new entries: patterns, home furnishings and news words)

A new-entries cycle added 20 entries (35252–35271): words such as アンバランス, 言葉の端々, B級グルメ, ともなく, ものを, ベビーベッド, 間接照明 and 為替介入.

### 2026-12-31 (10 new entries: patterns and news words)

A second new-entries cycle added 10 entries (35242–35251), among them ともなると, を余儀なくされる, ものともせず, パラドックス, 選管 and 月面.

### 2026-12-31 (20 new entries: advanced grammar patterns and everyday words)

A new-entries cycle added 20 entries (35222–35241): patterns such as あっての, とあって, にかけては, が早いか and てやまない, and words such as 森林浴, 県警, 都庁, 丸椅子 and 上戸. 有休 was added to 有給 as another spelling.
