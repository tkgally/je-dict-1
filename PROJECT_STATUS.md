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

### 2027-01-02 (103 words queued: closure, health, loanwords)

A candidates cycle queued 103 words for future entries: 26 already used in examples but never defined, and 77 from brainstorming (everyday basics, health words such as {口内炎|こうないえん} and はしか, and abstract loanwords such as スタンス and カリスマ).

### 2027-01-02 (20 new entries: furniture, regions, loanwords)

A new-entries cycle added 20 entries (35390–35409), among them {調度品|ちょうどひん}, {飾|かざ}り{棚|だな}, お{邪魔虫|じゃまむし}, {拝復|はいふく}, {西欧|せいおう}, {東日本|ひがしにほん}, {等高線|とうこうせん} and ヒエラルキー.

### 2027-01-02 (23 new entries: greetings, formal する verbs, everyday nouns)

A new-entries cycle added 23 entries (35367–35389), among them お{邪魔|じゃま}, お{元気|げんき}ですか, やあ, お{気|き}の{毒|どく}に, {走|はし}り, {玄関口|げんかんぐち}, {類|るい}する and {同|おな}じ{穴|あな}の{狢|むじな}.

### 2027-01-01 (20 new entries: geography, furniture, New Year)

A new-entries cycle added 20 entries (35347–35366), among them {台地|だいち}, {大陸棚|たいりくだな}, {海溝|かいこう}, ローテーブル, ワードローブ, {年始回|ねんしまわ}り, {大人買|おとなが}い and お{袋|ふくろ}の{味|あじ}.

### 2027-01-01 (20 new entries: character, cards, landforms)

A new-entries cycle added 20 entries (35327–35346), among them {揺|ゆ}らぎ, {触|ふ}れ{込|こ}み, {腕白|わんぱく}, {藪医者|やぶいしゃ}, {喪中|もちゅう}はがき, {流氷|りゅうひょう}, {扇状地|せんじょうち} and ポピュリズム.

