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

### 2026-12-28 (20 new entries: connecting patterns and everyday words)

A new-entries cycle added 20 entries (35093–35112): ten connecting patterns such as にかかわらず, ざるを得ない and を踏まえて, and words such as 風邪気味, オムライス, 肉声 and 特等席.

### 2026-12-27 (18 new entries: family words and set phrases)

A new-entries cycle added 18 entries (35075–35092): 愛妻家, 義父母, こけら落とし, and phrases such as おくびにも出さない, 手ぐすねを引く and 御多分に漏れず.

### 2026-12-27 (20 new entries: news words, family words and set phrases)

A new-entries cycle added 20 entries (35055–35074): 初動, 拮抗, 検挙, 父子家庭, 里子, and phrases such as 二の句が継げない, 水泡に帰する and 言わずもがな.

### 2026-12-27 (candidate queue: 95 words and grammar patterns)

A candidates cycle added 95 brainstormed candidates: words around basic nouns such as 風邪, 腰 and 猫, food words, and 49 written-Japanese patterns (にかかわらず, を余儀なくされる, ざるを得ない); the queue now holds 251.

### 2026-12-27 (20 more new entries: money, business words and idioms)

A new-entries cycle added 20 entries (35035–35054): ドル安, ドル高, コンセンサス, ボトルネック, 株主優待, ネグレクト, 立役 (たちやく), and idioms such as 琴線に触れる and ぐうの音も出ない.

