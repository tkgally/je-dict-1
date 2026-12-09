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

### 2026-12-09 (38 candidates queued: brainstorm from この, その, 喉 and others, and the education field)

A candidates cycle queued 38 words. From the headwords 喉 to そして: そこら, そこら中, そちら様, 三百, 例の, 喉を潤す, のど自慢, その分, その場, その頃. From the education field: school life and exams (給食当番, 赤点, 校歌, 校章, 学級委員, 学級閉鎖, 学級崩壊, 三者面談, 身体測定, 登校拒否, 卒業アルバム, 合格発表, 推薦入試, 一般入試, 受験戦争, 夏期講習, 飛び級, 学年末, 学童保育, オープンキャンパス, シラバス) and teaching and degrees (教育実習, 教員免許, 教職, 学部生, 修士課程, 博士課程, 高専). No closure words were waiting.

### 2026-12-09 (15 new entries: closure, brainstorm and ezFurigana words)

A new-entries cycle added 15 entries (34323–34337): 連れてくる (used in 連れる without an entry), この辺, この度, ど真ん中, ここだけの話, またとない, 数ヶ月 and 胸に刻む (brainstormed from この, ここ, 真ん中, また, ヶ月 and 胸), and 性器, 全裸, 取り合い, 笑える, へんてこ, 石ころ and 開け放つ (looked up on ezFurigana and not found). The self-check found nothing to fix.

### 2026-12-08 (15 more new entries: brainstorm and ezFurigana words)

A second new-entries cycle added 15 entries (34308–34322): 北向き, 階上, 階下, また今度, 向こう見ず, 胸囲 and またしても (brainstormed from the direction field and from 階, 向こう, 胸 and また), and 取り沙汰, 取り巻き, 鈍器, 年功, 脈々, 蝕む, 呂律 and 悪態 (looked up on ezFurigana and not found). No closure candidates were waiting. The self-check found one error, which was fixed: 虫歯 does not come from 食む.

### 2026-12-08 (20 new entries: closure, brainstorm and ezFurigana words)

The Routine added 20 entries (34288–34307): 焦げ and 看板屋 (words the dictionary already used without defining), 上側, 右回り, 左回り, 真正面, 逆向き, 通路側, 斜め後ろ and またもや (brainstormed from the direction field and from また), and 辛気臭い, 事物, 頭上, 成否, 立ち行く, 通り越す, 聴講, 出先, ターミナル駅 and ターン (looked up on ezFurigana and not found). The candidate か国 already had an entry and was dropped. The self-check found two errors, both fixed: ターン does also mean a player's turn in games, and a ターミナルデパート is the station's department store, not the district.

### 2026-12-07 (35 candidates queued: affixes, and 25 spellings found in examples)

A candidates cycle queued 34 affix entries from the "affixes" gap (〜力, 〜心, 〜症, 〜難, 〜順, 〜別, 〜署, 不〜, 準〜, 真っ〜, 被〜, 弊〜, 〜がましい, 〜めく and others) and 焦げ, a word an example used without an entry. A scan for undefined words in examples found mostly other spellings of existing entries (引っ越し, 売り上げ, 支払い, 玉ねぎ, 人混み, 朝ごはん, 椎茸 …); those 25 spellings were added to their entries' "Also written" line. Queue: 453.

