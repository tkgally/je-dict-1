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

### 2026-12-22 (20 new entries: formal verbs, mimetics and ezFurigana words)

A new-entries cycle added 20 entries (34649–34668). Brainstorm: 任じる, 配する, 魅する, 文字化け, 電気スタンド, ずらり, ぽろぽろ, ぺこり, 心苦しい, いたたまれない. From ezFurigana lookups: 退室, 大麻, 太刀, 渚, どんでん返し, 能天気, 生え抜き, 鉛, 軟膏, 閉ざす. New kanji 渚. Self-check: 1 flag, applied.

### 2026-12-22 (20 new entries: electronics, age words and ezFurigana words)

A new-entries cycle added 20 entries (34629–34648). Brainstorm: 愛妻, 新妻, 四十路, 不惑, 電気ケトル, SDカード, ルーター, ゲーム機, ドライブレコーダー, ボタン電池. From ezFurigana lookups: 食する, 捨て去る, スピリチュアル, 〜好き, ずんずん, 凄惨, 全粒粉, 大気圏, 滾る, 線画. New kanji 滾. Self-check: no flags.

### 2026-12-22 (57 new candidates: events, news vocabulary and basic-headword seeds)

A candidates cycle queued 57 words. Field lens (event names): 32, such as 憲法記念日, 日露戦争, 天神祭 and 春節. Gap lens (formal two-kanji words): 16, such as 初動, 失脚, 敗訴 and 拮抗. Seeds lens (basic headwords): 9, such as 窓ガラス, そしたら and オセアニア. Internal closure had nothing to offer.

### 2026-12-22 (20 new entries: kitchen and household words, ezFurigana words)

A new-entries cycle added 20 entries (34609–34628). Brainstorm: 薄口醤油, 洋食屋, 隣席, 腕利き, 地ビール, 鍋奉行, 酒癖, 電子辞書, ホットプレート, 電気毛布. From ezFurigana lookups: ずくめ, ずっしり, せっせと, すべからく, 携える, 早計, 端緒, 玉に瑕, 祟る, 手綱. New kanji 瑕 added to the kanji index. Self-check: 1 flag, applied.

### 2026-12-22 (20 new entries: words the dictionary uses, everyday compounds and ezFurigana words)

A new-entries cycle added 20 entries (34589–34608). Closure: 襲名, エスカレーター式, 作り付け. Brainstorm: 隣町, 瓶ビール, 缶ビール, すまない, 鍋焼きうどん, 隣り合う, 腕が立つ. From ezFurigana lookups: じっとり, 実生活, 重点的, 常軌, 知れる, 弱冠, 時節, 人民元, 地鳴り, 若輩. 訳する and 準じる were dropped from the queue as spellings of 訳す and 準ずる.
