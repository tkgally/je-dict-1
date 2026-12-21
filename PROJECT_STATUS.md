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

### 2026-12-21 (28 new candidates: stem nouns and basic-headword seeds)

A candidates cycle queued 28 words. Internal closure had nothing to offer. Gap lens (verb-stem nouns with meanings of their own): 15 words, such as 受け, 凌ぎ, 取り決め, 埋め合わせ, 抜け駆け, 持ちきり, 見立て, 儲け, 張り and 緩み. Seeds lens (basic headwords 今回 to あんな): 13 words, such as 現住所, 話にならない, えっ, おっ, おや, 最後通牒, 目抜き通り, 〜殿, 〜ども, 今宵 and 通りすがり. 後れ went onto the existing 遅れ entry as another spelling. Most proposals were existing entries.

### 2026-12-21 (11 new entries: formal one-kanji する verbs and ezFurigana words)

A new-entries cycle added 11 entries (34552–34562). Brainstorm (one-kanji する verbs): 欲する, 略する, 託する, 際する, 奏する (with 功を奏する), 排する. From ezFurigana lookups: ゲテモノ, 棍棒, サステナビリティ, サンプリング, しこり. The candidate 黄金 (こがね) became another reading on the existing 黄金 (おうごん) entry instead of a new entry. New kanji 棍 added to the kanji index. Closure candidates: none queued.

### 2026-12-20 (8 new entries: school words and ezFurigana words)

A short new-entries cycle at the end of a run added 8 entries (34544–34551). Brainstorm (school words): 一般入試, オープンキャンパス. From ezFurigana lookups: 榊, 山河, 算術, 在京, 刺殺, 晒し者. New kanji 榊 added to the kanji index.

### 2026-12-20 (16 new entries: school words, formal verbs and ezFurigana words)

A new-entries cycle added 16 entries (34528–34543). Brainstorm: 念じる, 擁する, 服する (formal one-kanji する verbs), 教員免許, 卒業アルバム, 給食当番, 受験戦争, 高専 (school words). From ezFurigana lookups: ことなく, 作中, 惨禍, 燦然, 刺客, しがない, 師事, 時化. New kanji 燦 added to the kanji index. Closure candidates: none queued.

### 2026-12-19 (27 new candidates: brainstorm, two lenses)

A candidates cycle queued 27 words. Internal closure again had nothing (no entry marks a missing word). Seeds lens (basic headwords 520–539): 20 words, such as 眠り込む, 滑り落ちる, 大事を取る, 盛り下がる, 親離れ, 子離れ, 親ばか, おしまい, 警察庁 and 警視庁. Entertainment field: 7 words (着ぐるみ, 聖地巡礼, 人形劇, 子役, 封切り, 腹話術, 興行収入); most proposals were existing entries.
