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

### 2026-11-29 (15 new entries, sixth cycle of the 12:38 UTC run)

34103–34117. Closure (words named in this run's accuracy and polish fixes): 糧食, 退去強制, 他言無用, 再興, 〜なくなる (verb negative + なる, "no longer"; contrasted with 〜のをやめる and 〜ようになる). Brainstorm (field color; seeds コーヒー, 下げる, 触る; fields consumption, cooking): ネイビー, えんじ, 山吹色 (the period-drama bribe), 琥珀色, 薄紫, エスプレッソ, 飲ん兵衛, 溜飲を下げる (溜飲を晴らす is a common mistake), 触らぬ神に祟りなし, ピーラー. New kanji 琥 and 珀 added to the kanji index.
Self-check: gpt-6.1-sol reviewed the 15 plus two neighbours, 2 flags on 34099 ブラックコーヒー, both applied (ブラック usually, not always, means no sugar; sweetened black cans exist). 1 kana link removed (すっとする is not とする).

### 2026-11-29 (6 new entries, eighth cycle of the 01:16 UTC run)

34097–34102, a short cycle at the end of the run. Brainstorm (seeds おじさん, おばさん, コーヒー, 教室; field consumption): おじさま, おばさま (a pair, each with a REGISTER list from the child's word up), ブラックコーヒー (WATCH OUT: Japanese "black" also means no sugar), インスタントコーヒー, 音楽室, 断食 (the reading じき).
Self-check: gpt-6.1-sol reviewed the 6, clean. 13 kana links judged, 0 flagged; 1 link removed by my own decision (ハンガー in ハンガーストライキ had gone to the clothes-hanger entry).

### 2026-11-29 (20 new entries, first cycle of the 01:16 UTC run)

34077–34096. Closure: ～にすぎない (seen in entry 00367). Brainstorm (fields color, communication, consumption; seeds コーヒー, おじさん, 汚い, 重い, お風呂, 背中, たぶん, あさって, 出かける, 最近): ブラウン, 浅黒い, どす黒い, 白黒をつける, 紅一点, 黄色い声, 歓談, 誤訳, 缶コーヒー, おじちゃん, 薄汚い, 口が重い, 長風呂, がぶ飲み, 背を向ける, 多分に (distinguished from たぶん "probably"), 翌々日, 出歩く, このところ. The harvester added reciprocal cross-references in 20 existing entries.
Self-check: gpt-6.1-sol reviewed the 20 new entries, 5 flags, all applied (wrong furigana {出歩|であ}く → {出歩|である}く; どす黒い血 is a color, not "clotted"; 薄- in 薄汚い means "vaguely"; その次の日 is not "two days later"; a dropped "every morning"). 31 kana links judged, 0 flagged; 2 links removed by hand-decision (あったか～い in 缶コーヒー).

### 2026-11-28 (17 candidates queued, fourth cycle of the 07:12 UTC run)

Candidates mode. Brainstorm, seeds 380–400 (眠い, おかしい, 怒る, おととい, お釣り, レジ, 最近, 最初, 皿, 砂糖, 島, 塩, 質問, 正しい, 助ける, 店員, 手伝う, 生まれる, 売る, 悪い): 330 proposals (124 mine, 111 from gpt-6.1-sol, 95 from gemini-3.8-flash), of which 166 were already entries and 11 were other spellings of entries (眠たい, 売上, 欠伸, 寝惚ける, ムカつく, 頭に来る …); 17 queued (目が冴える, 眠気覚まし, おかしな, お釣りが来る, レジ係, レジ打ち, このところ, 受け皿, 粉砂糖, 岩塩, 塩対応, 質問攻め, 助け舟, 生まれ故郷, 喧嘩を売る, 売り物, 売り込む), 5 rejected as free phrases or transparent compounds (塩を振る, 砂糖水, 質問票, お釣りを渡す, キャッシュレジスター). Closure: nothing new. Queue 111 → 128. Model spend $0.09.

### 2026-11-28 (16 new entries, third cycle of the 07:12 UTC run)

34061–34076. Closure (queued from the previous new-entries cycle's notes): 悔し涙, 感涙, 日増しに, 触れ回る. Brainstorm (fields brand-name, color): ヤフー, サントリー, シーチキン, ホワイト, レッド, シルバー (with its "for the elderly" sense: シルバー人材センター, シルバーシート), カーキ, モノトーン (a false friend: not English "monotone"), 真っ黄色, 乳白色, 色むら, 色移り. The harvester added reciprocal cross-references in ツナ缶 and ベージュ.
Self-check: gpt-6.1-sol reviewed 18 (16 new + 2 neighbours), 2 applied: 日増しに also describes a deepening decline; モノトーン's rare "monotonous" sense is now acknowledged. 8 kana links judged, 0 flagged.
