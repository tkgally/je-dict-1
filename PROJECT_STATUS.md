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

### 2026-12-02 (20 new entries, third cycle of the 01:16 UTC run)

34188–34207, all brainstorm (no closure or ezFurigana candidates queued; seeds 近く, 一日, 一時間, 半時間, 膝, あの, 五十, ごちそうさま, 茶色い, 店員, レジ, 塩, 質問, 生まれる; field culture): 近場, 丸一日, 小一時間, 一時間目, 膝をつく, 膝を打つ, あの手この手, 五十歩百歩, 五十音順, お粗末さまでした, きつね色, 手近, 年越しそば, 生まれ故郷, 質問攻め, 岩塩, レジ係, 一日がかり, 五十肩, 塩対応. Queue 77 → 57.
Self-check: gpt-6.1-sol reviewed the 20 plus 7 neighbours that gained back-references; 1 tag fixed (五十肩 not body-part). 16 kana links judged, 0 flagged. ごちそうさまでした screened unique.

### 2026-12-01 (15 new entries, sixth cycle of the 01:16 UTC run)

34173–34187. Closure (words used in recent entries): 焼き上げる, 棚田, 育ての親 (two senses: the parent who raised one; the person who built something up), 酔い覚まし, おじいちゃん子, 自他 (two senses: oneself and others; intransitive and transitive verbs), 粉糖. Brainstorm (seeds ですから, だから, 今, 幾ら, 幾つ, あの, ごめんなさい): ですが, だからといって, 今のうち, いくらでも, いくつも, 今や, あの頃, 平謝り.
Self-check: gpt-6.1-sol reviewed the 15; 1 translation fixed (おじいちゃん子 ex1). 26 kana links judged, 0 flagged. Newly linkable kana bases screened: 2 unique, 2 verify.

### 2026-11-30 (38 candidates queued, eighth cycle of the 01:17 UTC run)

Candidates mode. Closure (words named in this run's new entries): 焼き上げる, 棚田, 育ての親, 酔い覚まし, おじいちゃん子, 自他, 粉糖. Brainstorm, seeds 00909–00930 and 00931–00954 and field daily-life (nearly saturated: 2 of 114 proposals new): 五十歩百歩, あの手この手, 五十肩, ですが, 五十音順, 分秒を争う, お粗末さまでした, あの頃, あれ以来, きつね色, 手近, 近場, だからといって, 一分一秒, アルミホイル, ボディーソープ, 膝を打つ, 膝をつく, 膝を交える, 十三夜, 十二単, 今のうち, 今や, 一時間目, ダース, 平謝り, 小一時間, 一日がかり, 丸一日, いくらでも, いくつも. Queue 54 → 92.

### 2026-11-30 (20 new entries, fourth cycle of the 01:17 UTC run)

34153–34172, all brainstorm (fields cooking and creation; seeds 祖母, 必要, 岩, 昨日, 場所, だんだん, 選ぶ, 考える, 客, 眠い, 砂糖, おかしい, お釣り, 皿, 売る): おばあちゃん子, 直火, 揉み込む, 焼き上がる, 必要経費, 一枚岩 (two senses), 昨日今日, 場所柄, 段々畑, 選りすぐる, 考えもの, 客商売, 生みの親 (two senses), 目が冴える, 粉砂糖, 眠気覚まし, おかしな, お釣りが来る, 受け皿 (two senses), 売り込む. New kanji 冴 (02886).
Self-check: gpt-6.1-sol reviewed the 20, clean. 31 kana links judged, 0 flagged.

### 2026-11-29 (15 new entries, seventh cycle of the 14:53 UTC run)

34138–34152. Closure: 山吹 (with the 太田道灌 story), 琥珀, 自他ともに認める. Brainstorm (field cooking; seeds 場所, 選ぶ, 考える, 怖い, 売る, 助ける): 計量スプーン, オリーブオイル, トング, 焼き色 (vs 焼き目), 煮立てる (transitive partner of 煮立つ), 場所取り, 選び出す, 考え抜く, 怖いもの知らず, 売り物 (two senses), 助け舟, 喧嘩を売る.
Self-check: gpt-6.1-sol reviewed the 15 plus one back-linked neighbour, clean. 6 kana links judged, 0 flagged. Newly linkable kana bases ぐっとくる (unique) and このところ (verify) screened.

