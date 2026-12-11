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

### 2026-12-11 (8 more new entries: brainstorm and ezFurigana words)

A short new-entries cycle at the end of the run added 8 entries (34386–34388, 34390–34394): 貿易収支, 上振れ, 下振れ (economics field), 帰する (one-kanji する verbs), and お告げ, 怖じ気, オフィシャル, エノキダケ (looked up on ezFurigana and not found). 乗じる was written and then discarded before commit: it is the same verb as the existing entry 乗ずる (18394), so it was listed there as another form instead, as were 殉じる (under 殉ずる) and 断じる (under 断ずる), which were also removed from the queue. The self-check found nothing to fix.

### 2026-12-11 (29 candidates queued: one-kanji する and じる verbs)

A candidates cycle queued 29 words from the "one-kanji する verbs" gap (verbs such as 称する and 準じる, which ezFurigana lookups showed the dictionary lacked as a class): 乗じる, 免じる, 帰する, 律する, 念じる, 擁する, 服する, 欲する, 殉じる, 略する, 解する, 託する, 資する, 際する, 任じる, 奏する, 排する, 損じる, 先んじる, 冠する, 抗する, 断じる, 模する, 浴する, 窮する, 訳する, 賭する, 配する, 魅する. Four proposals were rejected as rare or not standard. No closure words were waiting.

### 2026-12-11 (20 new entries: closure, brainstorm and ezFurigana words)

A new-entries cycle added 20 entries (34366–34385). Closure (words already used in the dictionary): 国民総生産, 御伽衆, 別嬪. Brainstormed from the economics field: 財政赤字, 貿易赤字, 貿易黒字, 購買力, 保護貿易, 個人消費, 直接税, 間接税. Looked up on ezFurigana and not found: 穿つ, 膿む, 浮つく, 似非, 追い立てる, 陥れる, 落とし込む, 驚くべき, 恐るべき. The self-check found no errors; one wrong inline link (として in 減らそうとしている) was removed.

### 2026-12-10 (20 new entries: brainstorm and ezFurigana words)

A new-entries cycle added 20 entries (34346–34365). Brainstormed: 上手(かみて) and 下手(しもて) (the sides of a stage and of a river, with a warning that 上手 is English "stage left"), ～日間, またまた, and six economics terms (国内総生産, 自由貿易, 景気後退, 経済制裁, 貿易摩擦, 為替相場). Looked up on ezFurigana and not found: 作り, 床(とこ), 開き, アイコンタクト, 泡(あぶく), アルミ缶, 至り, イタリアン, 逸する, 曰く. The self-check found one error, which was fixed: 14 and 24 days are じゅうよっか and にじゅうよっか, not にち.

### 2026-12-09 (8 more new entries: brainstorm and ezFurigana words)

A short new-entries cycle at the end of the run added 8 entries (34338–34345): 二千円札, ここ一番, みどりの日, その場 and 例の (brainstormed from 二千, ここ, 緑 and その), and 愛し合う, 意識的 and 言い草 (looked up on ezFurigana and not found). The self-check found one error, which was fixed: あの can also point to something both people know, so the contrast with 例の was reworded.
