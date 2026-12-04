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

### 2026-12-04 (entry pages show an "Also written" line; a sweep to fill it in joins every polishing cycle)

At Tom's request, the other spellings and forms of a word are now shown on its entry page, under the reading: "Also written: 身体" on 体, "Also read: あす" on 明日, "Also: ゆく" on 行く, "Also written: 併せる · Also: 合わす (あわす)" on 合わせる. They are the same data the search form uses (the entry's `alternate_forms`), given as plain text. A form can be marked search-only: the search finds it, but the page does not teach it. Of the 596 forms stored so far, 456 are shown and 140 are search-only: rare, obsolete or nonstandard spellings such as 迚も, 屹度, 其れ, 営養, 附録. Two wrong ones were removed (滔々 on とうとう "finally", 溜め on ため). The guidance changed with this: the field now also takes a kana, mixed or okurigana spelling that is common in print (子ども, 行なう), since the page should show it even though the search finds it by rule.

Most of the 34,000 entries have never been read for their spellings. Every polishing cycle of the scheduled Routine now starts by reading the next 300 entries, in ID order, for this alone (from a listing of headword, reading and gloss), adds what it is sure of, and moves a cursor; at three or four polishing cycles a day the whole dictionary takes about five to six weeks. New entries get their spellings when they are written. This session did the first block (00001–00302) as a trial: 27 forms, on 24 entries (近ごろ, 日射し and 陽射し, 薫り, 書き留め, 缶詰め, 視る, 稔る, むし歯; 近々 also read きんきん). The check that refuses a spelling which is another entry's headword turned up one probable duplicate pair, 附属 (00050) and 付属 (27518), noted for consolidation.

### 2026-12-04 (the search form now finds words from their other spellings; ezFurigana's December lists processed)

**Search.** The home-page search knew each entry only by its headword, its reading and its conjugated forms, so a word typed in any other spelling found nothing: of the 666 spellings in ezFurigana's alternate-spellings list, the old search reached 41. It now reaches 663 (the other three were judged not to be spellings of the entry named), in two ways. Rules in the search script, needing no data, handle kana written for kanji (ため息, けん制), okurigana written longer or shorter (取扱い, 行なう, 入口), old kanji shapes (驛, 龍), 々 written out, 御 for お/ご, ずる for じる, katakana and small-kana variants, conjugated forms in such spellings (行なった), and as a last resort a leading お/ご or a trailing particle. What no rule can know (身体 for 体, 捜す for 探す, 可成 for かなり, 綺麗 for きれい, ばっかり for ばかり, ゆく for 行く) is a new field on the entry, `alternate_forms`: 598 spellings on 566 entries so far. They are search keys only and are not shown on the entry page. A result reached this way says so ("ため息: another spelling of 溜息"). Maintenance: `build/search_probe.py` runs the real search script and reports what a spelling finds; a unit test and a CI check guard it; recording an ezFurigana spelling as a variant now stores it on the entry automatically; the new-entry and polishing prompts ask for the spellings of each word; the duplicate check treats a listed spelling as the word itself. Ordinary searches are unchanged (500 sample queries: 498 identical results, 2 improved).

**Missing words.** Of the 1,021 words on the December missing-words list, 41 were already entries or queued. Of the other 980: 381 queued as candidates (460 now wait), 141 recorded as spellings of existing entries and made findable, 53 already entries under another form, 3 already queued under another spelling, 402 rejected (names, conjugated forms, fragments of longer words, rare or specialized terms).

**Gaps.** The list showed ten kinds of word the dictionary covers thinly (productive affixes such as 〜庁 and 〜産, one-kanji する verbs, mimetic adverbs, compound verbs, nouns from verb stems, written kango, phrases built on bound words, abstract katakana words, connective patterns, clipped names). They are recorded in `polishing/tasks/brainstorm/gap_seeds.json`, and the candidate brainstorming now takes one gap in turn after its headword and semantic-field rounds.

### 2026-12-04 (12 new entries, sixth cycle of the 00:15 UTC run)

34208–34219, all brainstorm from the color field (no closure or ezFurigana candidates queued): アイボリー, エメラルドグリーン, セピア, ワインレッド, 同系色, 色見本, 色覚, 赤紫, 青み, イエロー, パープル, 迷彩. Self-check: gpt-6.1-sol on the 12 plus one back-referenced neighbour; 2 flags applied (ワインレッド tagged clothing; 迷彩 can be figurative too). 6 kana links judged, 0 flagged. おかしな screened unique.

### 2026-12-02 (34 candidates queued, eighth cycle of the 01:16 UTC run)

Candidates mode. No closure candidates (no unresolved no-entry markers) and no ezFurigana rows pending. Brainstorm, field direction (17 of 20 survivors added): 下向き, 南下, 反時計回り, Uターン, うつ伏せ, 上側, 右回り, 左回り, 真正面, 逆向き, 通路側, 斜め後ろ, 上手 (かみて), 下手 (しもて), 北向き, 階上, 階下. Seeds 00955–00976 (17 of 22 added): 〜日間, また今度, またもや, またしても, またまた, またとない, 向こう見ず, 胸囲, 胸に刻む, みどりの日, 二千円札, 数ヶ月, ここだけの話, ここ一番, この度, この辺, ど真ん中. Queue 57 → 91.

### 2026-12-02 (20 new entries, third cycle of the 01:16 UTC run)

34188–34207, all brainstorm (no closure or ezFurigana candidates queued; seeds 近く, 一日, 一時間, 半時間, 膝, あの, 五十, ごちそうさま, 茶色い, 店員, レジ, 塩, 質問, 生まれる; field culture): 近場, 丸一日, 小一時間, 一時間目, 膝をつく, 膝を打つ, あの手この手, 五十歩百歩, 五十音順, お粗末さまでした, きつね色, 手近, 年越しそば, 生まれ故郷, 質問攻め, 岩塩, レジ係, 一日がかり, 五十肩, 塩対応. Queue 77 → 57.
Self-check: gpt-6.1-sol reviewed the 20 plus 7 neighbours that gained back-references; 1 tag fixed (五十肩 not body-part). 16 kana links judged, 0 flagged. ごちそうさまでした screened unique.

### 2026-12-01 (15 new entries, sixth cycle of the 01:16 UTC run)

34173–34187. Closure (words used in recent entries): 焼き上げる, 棚田, 育ての親 (two senses: the parent who raised one; the person who built something up), 酔い覚まし, おじいちゃん子, 自他 (two senses: oneself and others; intransitive and transitive verbs), 粉糖. Brainstorm (seeds ですから, だから, 今, 幾ら, 幾つ, あの, ごめんなさい): ですが, だからといって, 今のうち, いくらでも, いくつも, 今や, あの頃, 平謝り.
Self-check: gpt-6.1-sol reviewed the 15; 1 translation fixed (おじいちゃん子 ex1). 26 kana links judged, 0 flagged. Newly linkable kana bases screened: 2 unique, 2 verify.

### 2026-11-30 (38 candidates queued, eighth cycle of the 01:17 UTC run)

Candidates mode. Closure (words named in this run's new entries): 焼き上げる, 棚田, 育ての親, 酔い覚まし, おじいちゃん子, 自他, 粉糖. Brainstorm, seeds 00909–00930 and 00931–00954 and field daily-life (nearly saturated: 2 of 114 proposals new): 五十歩百歩, あの手この手, 五十肩, ですが, 五十音順, 分秒を争う, お粗末さまでした, あの頃, あれ以来, きつね色, 手近, 近場, だからといって, 一分一秒, アルミホイル, ボディーソープ, 膝を打つ, 膝をつく, 膝を交える, 十三夜, 十二単, 今のうち, 今や, 一時間目, ダース, 平謝り, 小一時間, 一日がかり, 丸一日, いくらでも, いくつも. Queue 54 → 92.
