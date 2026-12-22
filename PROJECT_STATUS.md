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

### 2026-12-22 (20 new entries: words the dictionary uses, everyday compounds and ezFurigana words)

A new-entries cycle added 20 entries (34589–34608). Closure: 襲名, エスカレーター式, 作り付け. Brainstorm: 隣町, 瓶ビール, 缶ビール, すまない, 鍋焼きうどん, 隣り合う, 腕が立つ. From ezFurigana lookups: じっとり, 実生活, 重点的, 常軌, 知れる, 弱冠, 時節, 人民元, 地鳴り, 若輩. 訳する and 準じる were dropped from the queue as spellings of 訳す and 準ずる.

### 2026-12-22 (8 new entries: formal する verbs and ezFurigana words)

A short new-entries cycle at the end of a run added 8 entries (34581–34588). Brainstorm (one-kanji する verbs): 冠する, 抗する, 模する, 浴する. From ezFurigana lookups: 社会性, 殊勝, 所業 (also 所行), 神官. Self-check: 1 flag, applied.

### 2026-12-22 (18 new entries: affixes, formal する verbs and ezFurigana words)

A new-entries cycle added 18 entries (34563–34580). Brainstorm (affixes and one-kanji verbs): 真っ〜, 素〜, 被〜, 貴〜, 解する, 資する, 損じる, 先んじる, 窮する. From ezFurigana lookups: 汚れる (けがれる, also 穢れる), 頭 (こうべ), 〜祭, 〜産, 視聴覚 (its candidate had the typo しちようかく), 死に目, しぶき (also 飛沫), 染み出る, 誌面. Self-check: 2 flags, both applied.

### 2026-12-21 (28 new candidates: stem nouns and basic-headword seeds)

A candidates cycle queued 28 words. Internal closure had nothing to offer. Gap lens (verb-stem nouns with meanings of their own): 15 words, such as 受け, 凌ぎ, 取り決め, 埋め合わせ, 抜け駆け, 持ちきり, 見立て, 儲け, 張り and 緩み. Seeds lens (basic headwords 今回 to あんな): 13 words, such as 現住所, 話にならない, えっ, おっ, おや, 最後通牒, 目抜き通り, 〜殿, 〜ども, 今宵 and 通りすがり. 後れ went onto the existing 遅れ entry as another spelling. Most proposals were existing entries.

### 2026-12-21 (11 new entries: formal one-kanji する verbs and ezFurigana words)

A new-entries cycle added 11 entries (34552–34562). Brainstorm (one-kanji する verbs): 欲する, 略する, 託する, 際する, 奏する (with 功を奏する), 排する. From ezFurigana lookups: ゲテモノ, 棍棒, サステナビリティ, サンプリング, しこり. The candidate 黄金 (こがね) became another reading on the existing 黄金 (おうごん) entry instead of a new entry. New kanji 棍 added to the kanji index. Closure candidates: none queued.
