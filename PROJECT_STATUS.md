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

### 2026-12-26 (20 new entries: home, family and set words)

A new-entries cycle added 20 entries (34935–34954). ezFurigana: セシウム, 歩(ふ), 法相, マインドフルネス, モーテル, 悪(わる), 膳, 備わる, 張り切る, 申し分ない. Brainstorm: 矢継ぎ早, 寝かしつける, 親御さん, 結婚記念日, 胎児, 預かり, もってこい, ままならない, 目くじらを立てる, 意表を突く. The queued word そうしたら was not given its own entry: it is the full form of そしたら, and is now listed there as another spelling.

### 2026-12-25 (20 new entries: court, office and family words)

A new-entries cycle added 20 entries (34915–34934). ezFurigana: 供する, 梢, 冴える, 失調, 称する, 親善, 蒸留. Brainstorm: 兼任, 勝訴, 敗訴, 失脚, 辞意, 窓ガラス, そしたら, 血が騒ぐ, ガラス張り, ひとり親, 子連れ, 扶養家族, あやす.

### 2026-12-25 (20 new entries: phone, shipping and set words)

A new-entries cycle added 20 entries (34895–34914). ezFurigana: 有意, まさぐる, 待ち人, 仮名遣い, お宮, 海運, リンチ. Closure: 差し止める, 見立てる. Brainstorm: 待ち受け, ほろほろ, 思い余る, 乳飲み子, 今一度, 腹話術, 通い, 今宵, 電話口, 通りすがり, 飲み友達.

### 2026-12-25 (20 new entries: change, trade, transport and set words)

A new-entries cycle added 20 entries (34875–34894). ezFurigana: 改まる, 埋め込む, 賢明, 運輸, 元首, 交易, 陸橋, 揺さぶり, 流動性, 砂上の楼閣. Own queue: ガールフレンド, 人形劇, 興行収入, 受け, 咎め, 差し止め, 見立て, 最後通牒, 米どころ, 旗艦店. The self-check found nothing.

### 2026-12-24 (20 new entries: police bodies, set words and ezFurigana words)

A new-entries cycle added 20 entries (34855–34874). ezFurigana: 〜焼き, 毛頭, 連行, ユネスコ, レール, 三つ星, 分(ぶ), 門戸, ユダヤ人, メンバーシップ. Brainstorm: 現住所, 〜殿, 警察庁, 警視庁, 眠りこける, 盛り下がる, 子離れ, 聖地巡礼, 抜け駆け, 目抜き通り. The self-check found two errors in notes, fixed.

