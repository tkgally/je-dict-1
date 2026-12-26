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

### 2026-12-26 (20 new entries: idioms, family and money)

A new-entries cycle added 20 entries (34995–35014). ezFurigana: リーディング, 女史, 年鑑, 分間. Brainstorm: 養育費, 実母, 親譲り, 親の脛をかじる, 矢面に立つ, しのぎを削る, 藪から棒, 深爪, 鼻声, おいで, 食事制限, 金融危機, 納税者, 損切り, 舌鼓を打つ, 逆鱗に触れる.

### 2026-12-26 (20 new entries: home, money, set phrases)

A new-entries cycle added 20 entries (34975–34994). ezFurigana: 途上, 泊, 論議, 隔たる, 布告, 紡績. Brainstorm: 最寄り駅, 汗だく, 住宅ローン, 株式市場, 相続税, 家庭内暴力, 母子手帳, 固唾をのむ, 身も蓋もない, 棒に振る, 感じ取る, 引けを取らない, 太刀打ちできない, すりガラス. 詫び was not made an entry: it is listed as a spelling on お詫び.

### 2026-12-26 (candidate queue restocked)

A candidates cycle added 38 words to the queue, now 204: 17 found from 20 basic headwords (such as 最寄り駅, 深爪, 感じ取る) and 21 from the finance field (such as 住宅ローン, 為替介入, 損切り).

### 2026-12-26 (20 new entries: family, child-raising and technical words)

A new-entries cycle added 20 entries (34955–34974). ezFurigana: 静的, 動的, 切開, 僧, 測量, 内陸, 取り調べる, 穂. Brainstorm: よだれかけ, 夜泣き, 孫娘, シングルマザー, 年子, 早産, 臨月, 水入らず, 嫁入り, 児童手当, 金婚式, 銀婚式.

### 2026-12-26 (20 new entries: home, family and set words)

A new-entries cycle added 20 entries (34935–34954). ezFurigana: セシウム, 歩(ふ), 法相, マインドフルネス, モーテル, 悪(わる), 膳, 備わる, 張り切る, 申し分ない. Brainstorm: 矢継ぎ早, 寝かしつける, 親御さん, 結婚記念日, 胎児, 預かり, もってこい, ままならない, 目くじらを立てる, 意表を突く. The queued word そうしたら was not given its own entry: it is the full form of そしたら, and is now listed there as another spelling.
