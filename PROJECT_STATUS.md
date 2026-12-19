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

### 2026-12-19 (27 new candidates: brainstorm, two lenses)

A candidates cycle queued 27 words. Internal closure again had nothing (no entry marks a missing word). Seeds lens (basic headwords 520–539): 20 words, such as 眠り込む, 滑り落ちる, 大事を取る, 盛り下がる, 親離れ, 子離れ, 親ばか, おしまい, 警察庁 and 警視庁. Entertainment field: 7 words (着ぐるみ, 聖地巡礼, 人形劇, 子役, 封切り, 腹話術, 興行収入); most proposals were existing entries.

### 2026-12-18 (8 new entries: school words and ezFurigana words)

A short new-entries cycle at the end of a run added 8 entries (34520–34527). School words: 学年末, 学童保育, 学級崩壊, 校章, 夏期講習. From ezFurigana lookups: コミカル, 小料理屋 (shows 小料理, the form looked up), 国花.

### 2026-12-18 (20 new entries: school words, two verbs and ezFurigana words)

A new-entries cycle added 20 entries (34500–34519). Closure: 卑劣 (named in 下劣). School words: 教職, 飛び級, 合格発表, 学級閉鎖, 登校拒否, 修士課程, 博士課程. Brainstormed verbs: 免じる (〜に免じて), 律する. From ezFurigana lookups: ごった返す, 語弊, こよなく, こびりつく, 転げ落ちる, 今世紀, 懇切丁寧, 厳戒, これ見よがし, 再訪.

### 2026-12-17 (19 new entries: affixes, school words and ezFurigana words)

A new-entries cycle added 19 entries (34480–34499; 34496 unused). Closure: 地方公共団体 (named in 地方自治体). Brainstormed affixes: 真〜, 〜ぶる, 〜心, 多〜, 当〜. School words: 学級委員, シラバス, 学部生, 身体測定, 三者面談. From ezFurigana lookups: 活 (活を入れる; 就活, 婚活), クリエイティブ, ぐるり, 〜げ, 劇場版, 下劣, 減退, 紅潮. The candidate 激高 was already entry 09005 激昂, so 激高 is now listed there as another spelling.

### 2026-12-17 (45 new candidates: brainstorm, three lenses)

A candidates cycle queued 45 words. The internal-closure stream had nothing left: no entry marks a missing word. Seeds lens (basic headwords 500–519): 6 words, such as 置き忘れる, ためになる, お手柔らかに and 受け答え; the basic seeds are now well covered, so most proposals were existing entries. Emotion field: 22 words, such as 心苦しい, いたたまれない, やりきれない, 気を揉む, 癪に障る, 胸を打つ, 鬱憤 and 解放感 (distinct from 開放感). Compound-verb gap: 17 words, such as 付け入る, 立ち塞がる, 舞い込む, 取り乱す, 差し控える and 落ち合う. The queue now holds 445 candidates.

