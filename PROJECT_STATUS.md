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

### 2026-12-08 (20 new entries: closure, brainstorm and ezFurigana words)

The Routine added 20 entries (34288–34307): 焦げ and 看板屋 (words the dictionary already used without defining), 上側, 右回り, 左回り, 真正面, 逆向き, 通路側, 斜め後ろ and またもや (brainstormed from the direction field and from また), and 辛気臭い, 事物, 頭上, 成否, 立ち行く, 通り越す, 聴講, 出先, ターミナル駅 and ターン (looked up on ezFurigana and not found). The candidate か国 already had an entry and was dropped. The self-check found two errors, both fixed: ターン does also mean a player's turn in games, and a ターミナルデパート is the station's department store, not the district.

### 2026-12-07 (35 candidates queued: affixes, and 25 spellings found in examples)

A candidates cycle queued 34 affix entries from the "affixes" gap (〜力, 〜心, 〜症, 〜難, 〜順, 〜別, 〜署, 不〜, 準〜, 真っ〜, 被〜, 弊〜, 〜がましい, 〜めく and others) and 焦げ, a word an example used without an entry. A scan for undefined words in examples found mostly other spellings of existing entries (引っ越し, 売り上げ, 支払い, 玉ねぎ, 人混み, 朝ごはん, 椎茸 …); those 25 spellings were added to their entries' "Also written" line. Queue: 453.

### 2026-12-06 (19 more new entries: brainstorm and ezFurigana words)

A second new-entries cycle added 19 entries (34268–34286): ボディーソープ, 十三夜, ダース, 十二単, 膝を交える, 下向き, 南下, 反時計回り and Uターン (brainstormed from 十二, 十三, 膝 and the daily-life and direction fields), and 大蔵省, か国, 偽善者, クイーン, 窪む, 公示, 子機, 賛美, 雑魚 and 深化 (looked up on ezFurigana and not found). The candidate うつ伏せ was the existing 俯せ entry under another spelling; it is now listed there. The self-check found one error, which was fixed: 大蔵省 lost bank supervision in 1998, not 2001. 窪 joined the kanji index.

### 2026-12-06 (20 new entries: brainstorm and ezFurigana words)

The Routine added 20 entries (34248–34267): ささがき, 合わせ調味料, プロデュース, 縫製, 習作, レジ打ち, こけし, 分秒を争う, あれ以来 and 一分一秒 (brainstormed from the cooking, creation and culture fields and from レジ, 分 and あれ), and シティ, 市電, 全景, 素粒子, 二極化, ひれ伏す, 震わせる, 労組, イスラム and 炎天下 (looked up on ezFurigana and not found). No closure candidates were waiting. The independent self-check found nothing to fix.

### 2026-12-05 (17 new entries: closure, brainstorm and ezFurigana words)

The Routine added 17 entries (34231–34247): 微増, 絶筆, 棟上げ, 別棟 and 捻じ曲げる (words the dictionary already used without defining), ベーキングパウダー, プロトタイプ, 縫い合わせる, 匠, 練り直す and アルミホイル (brainstormed from the cooking, creation and daily-life fields), and 冷然, 前出, カモノハシ, 言説, 光速 and 半減 (looked up on ezFurigana and not found). The independent self-check found nothing to fix.

