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

### 2026-12-06 (20 new entries: brainstorm and ezFurigana words)

The Routine added 20 entries (34248–34267): ささがき, 合わせ調味料, プロデュース, 縫製, 習作, レジ打ち, こけし, 分秒を争う, あれ以来 and 一分一秒 (brainstormed from the cooking, creation and culture fields and from レジ, 分 and あれ), and シティ, 市電, 全景, 素粒子, 二極化, ひれ伏す, 震わせる, 労組, イスラム and 炎天下 (looked up on ezFurigana and not found). No closure candidates were waiting. The independent self-check found nothing to fix.

### 2026-12-05 (17 new entries: closure, brainstorm and ezFurigana words)

The Routine added 17 entries (34231–34247): 微増, 絶筆, 棟上げ, 別棟 and 捻じ曲げる (words the dictionary already used without defining), ベーキングパウダー, プロトタイプ, 縫い合わせる, 匠, 練り直す and アルミホイル (brainstormed from the cooking, creation and daily-life fields), and 冷然, 前出, カモノハシ, 言説, 光速 and 半減 (looked up on ezFurigana and not found). The independent self-check found nothing to fix.

### 2026-12-05 (19 candidates queued from the economics field)

A candidates cycle brainstormed the economics field (308 entries already in it) with two independent models: 97 proposals, 72 already entries, 19 of the other 25 queued (国内総生産, 貿易摩擦, 景気後退, 為替相場, 財政赤字, 購買力, 独占禁止法, 上振れ / 下振れ, 値崩れ, …); 6 rejected as transparent compounds or specialist terms. No words marked as missing inside entries remain to be queued.

### 2026-12-05 (11 new entries: closure, brainstorm and ezFurigana words)

The Routine added 11 entries (34220–34230): させていただく and さておき (words the dictionary already used without defining), 天板, 合作, 遺作 and リメイク (words missing from the cooking and creation fields), and 微減, 終身, 賞味, 棟 and 仇 (words ezFurigana users looked up and did not find). 成す, also looked up, is the same word as the existing 為す entry and is now listed there as another spelling. The dictionary has 33,975 entries.

### 2026-12-04 (entry pages show an "Also written" line; a sweep to fill it in joins every polishing cycle)

At Tom's request, the other spellings and forms of a word are now shown on its entry page, under the reading: "Also written: 身体" on 体, "Also read: あす" on 明日, "Also: ゆく" on 行く, "Also written: 併せる · Also: 合わす (あわす)" on 合わせる. They are the same data the search form uses (the entry's `alternate_forms`), given as plain text. A form can be marked search-only: the search finds it, but the page does not teach it. Of the 596 forms stored so far, 456 are shown and 140 are search-only: rare, obsolete or nonstandard spellings such as 迚も, 屹度, 其れ, 営養, 附録. Two wrong ones were removed (滔々 on とうとう "finally", 溜め on ため). The guidance changed with this: the field now also takes a kana, mixed or okurigana spelling that is common in print (子ども, 行なう), since the page should show it even though the search finds it by rule.

Most of the 34,000 entries have never been read for their spellings. Every polishing cycle of the scheduled Routine now starts by reading the next 300 entries, in ID order, for this alone (from a listing of headword, reading and gloss), adds what it is sure of, and moves a cursor; at three or four polishing cycles a day the whole dictionary takes about five to six weeks. New entries get their spellings when they are written. This session did the first block (00001–00302) as a trial: 27 forms, on 24 entries (近ごろ, 日射し and 陽射し, 薫り, 書き留め, 缶詰め, 視る, 稔る, むし歯; 近々 also read きんきん). The check that refuses a spelling which is another entry's headword turned up one probable duplicate pair, 附属 (00050) and 付属 (27518), noted for consolidation.

