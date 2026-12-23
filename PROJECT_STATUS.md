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

### 2026-12-23 (20 new entries: devices, mimetic adverbs and ezFurigana words)

A new-entries cycle added 20 entries (34781–34800). Brainstorm: メモリーカード, ワイヤレスイヤホン, 予測変換, 電動歯ブラシ, 電光掲示板, ぽろり, くるり, にこっと, びくっと, ちかちか. From ezFurigana lookups: ストア, 竹箒, 地検, 電撃, 透視, 日韓, 脳内, 破壊力, ハンディキャップ, バッティング.

### 2026-12-23 (12 new entries: ezFurigana words and compound verbs)

A new-entries cycle added 12 entries (34769–34780): プラネタリウム, 本件, 日ごと, 付け入る, 申し入れる, 呼び覚ます, 落ち合う, 手ひどい, フィールドワーク, 平手, ぶち壊す, ほやほや.

### 2026-12-23 (20 new entries: emotion words, compound verbs and ezFurigana words)

A new-entries cycle added 20 entries (34749–34768). Brainstorm: 高揚感, 解放感, 動転, むくれる, 澄み渡る, 寝静まる, 揺れ動く, 沸き起こる, 眠り込む, 言いよどむ. From ezFurigana lookups: 百姓, 肌身, 腹違い, 脳科学, 方眼紙, 掘り下げる, 踏みしめる, 振りかざす, 似ても似つかない, 星明かり.

### 2026-12-23 (20 new entries: everyday words and suffixes)

A new-entries cycle added 20 entries (34729–34748). Brainstorm: おしまい, 取り乱す, 舞い込む, 差し控える, 生き抜く, 親ばか, 毒親, 着ぐるみ, 子役, 乳母車. From ezFurigana lookups: 〜庁, 〜遣い, 〜丼, ど〜, 伸びやか, 乗り入れる, 卑下, 秘密裏, 評する, ひと手間.

### 2026-12-23 (20 more new entries: ezFurigana words, feelings and mimetics)

A second new-entries cycle added 20 entries (34709–34728). From ezFurigana lookups: チャレンジャー, 打倒, 単体, 電信柱, 名指し, なおかつ, 難破, 独房, たなびく, 繋ぎ止める. Brainstorm: 気を揉む, 胸が躍る, 鬱憤, 感慨深い, 突っ走る, 染み渡る, ぽんと, ひらり, ちょこん, 妬み.

