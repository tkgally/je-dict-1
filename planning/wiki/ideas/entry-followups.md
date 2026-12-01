# Entry Follow-ups

**Last updated**: 2026-08-23 (added six entries from the 2026-08-21/22 harvest, each verified still-unfixed: **30385 間に合わせる**, missing `transitivity` while its own `pair` link to 01142 states the answer; **12735 突く**, whose example writes 嘘を突く in kanji for a sense the entry does not have, though its notes already document 嘘をつく correctly — so the fix is the example, not a new sense; and the **four katakana nouns tagged `formality: "formal"`** that survive the refuted formality detector (05081 バイク, 06960 デバイス, 08988 オペレーティングシステム, plus 03855 タイトル, whose real defect is a four-domain contaminated tag set). **01484 なぜ**'s `pos: ["noun"]` was filed as [Cleanup P67](cleanup-backlog.md#p67-the-interrogative-family--12-basic-tier-entries-six-semantic-labels-and-four-pos-labels) instead, since it is one member of a twelve-entry family that needs one ruling rather than twelve separate fixes.) Prior 2026-08-16 (added four entries from the 2026-08-15/16 harvest, **each verified still-unfixed at harvest time**: **03647 優勝** tagged `food`; **05212 忍耐** carrying the off-vocabulary tags `endurance`/`psychology`, whose own lexical family disagrees three ways; **04651 関節痛**, whose `{痛|いたみ}` wrapper survived the run that repaired its tags and is the head of the new P64 class; and **04165 先程**, missing the 先ほど orthography line that keeps re-proposing a duplicate candidate. Entries whose filing run had already repaired them — 12305 官邸's swapped example translations, 06965 不協和音's dangling cross-reference — were checked and deliberately not listed.) Prior 2026-08-13 (2026-08-13 (added **08989 車席**, a probably-fabricated headword flagged five times by the reviewer and escalated rather than deleted; **08985 日日**, the wrong orthography for ひにち; **17576 摺り寄る**, a rare spelling as headword, found only because a duplicate-check mislabelled its common variant as a homophone; **06899 顔を出す**, whose top-level gloss covers one of two senses and which needs a convention ruling before it needs an edit; and **00743 音**, parked at sole-`general` because the tag vocabulary has no sound/perception slot. Also corrected a dangling "Cleanup P56" forward reference in the 06886 follow-up.) Prior 2026-08-12 (added **28358_buri** — the manner/style sense of 〜ぶり belongs in the existing time-interval entry, the second instance after 03515 日光 of a candidate that is real, is not a duplicate entry, and cannot be created because `check_duplicate.py` sees the headword as taken; **06886 haragatatsu** — 腹が立たしい corrected to 腹立たしい, with the sibling-idiom spot-check deferred to the frontier pass over the same creation cohort (P56); **00823/01525 若い** re-filed, a *second* report of a duplicate already on this page since 2026-08-08, recorded to make the re-filing cost visible — polish runs can only file consolidations, never perform them, so four are now open here; and a ruling recommendation for **historical era names**, filed as `event-name` for want of a fit when `time-period` + `proper-noun` are both already in `VALID_SEMANTIC` and say what an era actually is.) Prior 2026-07-27 (added **03794_warukuchi / 12672_waruguchi 悪口** — the same word split across two standard readings (わるくち / わるぐち), a variant-reading consolidation rather than a delete, needing a curator call on which reading leads the headword; and **08169_chuubi / 17946_nakabi 中火** — one of the two is simply wrong: 中火 is read ちゅうび, and なかび is the reading of 中日, so 17946 is either a mis-created duplicate or an entry that was meant to be 中日 and got the wrong kanji, notable because a 2026-07-20 furigana screen flagged its reading and the run *correctly* rejected the flag as an alternate reading — the real defect was invisible from inside the entry.) Prior 2026-07-26

Specific entries identified during comprehensive-polish sessions as needing work beyond what fits a single polishing pass. Items below 00607 are likely to be addressed by the comprehensive-polish task as it advances. Each item includes the entry ID, the issue, and a recommended fix.

## 00004_aogu — Conflated verbs

**Source**: Comprehensive-polish 2026-05-08 session 001

Entry 00004_aogu (扇ぐ) conflates two distinct verbs:
- Sense 1: 扇ぐ (godan-gu, "to fan")
- Sense 2: 煽る/扇る (godan-ru, "to incite") — examples ex3, ex5, ex6 use the form 扇る with okurigana る, which is the wrong conjugation class for the godan-gu headword

Entry 07924_aoru already covers fan/incite/tailgate comprehensively.

**Recommended fix**: Remove sense 2 and its three examples from 00004_aogu; let 07924_aoru carry the incite meaning. A cross-reference between the two has already been added.

## 00007_auto — フライ missing baseball sense

**Source**: Comprehensive-polish 2026-05-08 session 002

The existing entry 11124_furai is glossed only as "deep-fried food." The baseball sense (fly ball) is missing. An example sentence in 00007_auto uses a `noentry` marker for this sense.

**Recommended fix**: Add sense 2 (baseball fly ball) to 11124_furai, since both senses share the katakana form フライ.

## 00040_fubuki — しかける suffix-verb sense undocumented

**Source**: Comprehensive-polish 2026-05-09 session 001

Example ex3 in 00040_fubuki references しかける (04243_shikakeru) for the auxiliary "almost did" sense (`{遭難|そうなん}しかけた`). Entry 04243 is glossed only as "to set up; to start; to challenge" — the suffix-verb sense ("almost ~", "be on the verge of ~ing") is distinct.

**Options**: Expand 04243 with an additional sense, or create a separate grammar-pattern entry for 〜しかける.

## 00051_ga — Particle structured fields need dedicated polish

**Source**: Comprehensive-polish 2026-05-09 session 002

Entry 00051_ga (が) received tier-1 notes linking but its structured fields (`predicates_requiring`, `particle_contrasts`, `fixed_patterns`, `common_mistakes`) contain dozens of bare Japanese phrase fragments. Same applies to 00079_ha (は). See [Cleanup Backlog](cleanup-backlog.md) → Priority 5 for the broader particle-polish proposal.

## 00084_haitatsu — Split-compound 宅配便

**Source**: Comprehensive-polish 2026-05-09 session 003

Had a split-compound issue: `{宅配|たくはい}{便|びん}` appeared as two adjacent furigana spans with no link, while 09534_takuhaibin (宅配便) exists. Fixed to use the compound as a single link target.

**Action needed**: Check if other entries mentioning 宅配便 have the same split. See [Tooling Backlog](tooling-backlog.md) → item 4 for the general split-compound detector proposal.

## 02008_ikuratemo & 02461_ikuratemo — Duplicate expression entries

**Source**: Wiki maintenance 2026-05-11 entry exploration

Both entries cover いくら〜ても ("no matter how much…"). They are linked via `prominent_see_also` but never merged. The two entries have overlapping examples (`いくら食べても太らない`, `いくら待っても来なかった`) and similar notes; differences are cosmetic. Two parallel sources of truth that will keep diverging on every polishing pass.

Additionally, 02008_ikuratemo carries `semantic: ["furniture"]` — a clearly stale auto-label. The expression has nothing to do with furniture.

**Recommended fix**: Merge into a single entry (likely keep 02008's lower ID; rewrite the notes to combine the best of both; transfer 02461's unique examples) and remove 02461. Follow the `consolidate-entries` skill. As part of the same edit, drop the `furniture` semantic tag and replace it with something appropriate (`grammatical` or `descriptive`).

See also: [Schema Tag Reliability](../topics/schema-tag-reliability.md) → "Stale auto-labels" for the broader pattern.

## Twelve onomatopoeia entries — Strip spurious godan conjugations

**Status (resolved 2026-06-08):** The spurious `conjugation` field and stray `verb_class` tag were removed from all twelve by the one-time non-verb conjugation sweep (`build/prune_nonverb_conjugations.py`; 133 entries cleaned in total). Eleven were stripped by this sweep; 05646_gyuugyuu had already been cleaned by the 2026-06-07 comprehensive-polish session. The exact-enum verb-POS guard now in `build/add_conjugations.py` prevents regeneration (the old guard's `'verb' in p` substring test matched "adverb"). See [Cleanup Backlog](cleanup-backlog.md) → Priority 6 and [Tooling Backlog](tooling-backlog.md) → item 5.

**Source**: Wiki maintenance 2026-05-11 entry exploration

The following adverbial onomatopoeia entries have a full godan conjugation block with nonsense forms (e.g., ぐつぐつ → ぐつぐたない). They have `pos: ["adverb", "onomatopoeia"]` (no verb POS) and a stray `verb_class: "godan-tsu"` tag that triggered `add_conjugations.py` at some point.

| Entry ID | Headword |
|----------|----------|
| 05646_gyuugyuu | ぎゅうぎゅう |
| 05723_pakupaku | ぱくぱく |
| 05724_jabujabu | じゃぶじゃぶ |
| 05726_boubou | ぼうぼう |
| 06683_potsupotsu | ぽつぽつ |
| 08432_gotsugotsu | ごつごつ |
| 18531_gutsugutsu | ぐつぐつ |
| 21888_mukumuku | むくむく |
| 22356_gougou | ごうごう |
| 26081_pukupuku | ぷくぷく |
| 26864_buruburu | ぶるぶる |
| 27085_kotsukotsu | こつこつ |

**Recommended fix**: Remove the `conjugation` field and the `verb_class` tag from each. Best done as a single deterministic pass (see [Tooling Backlog](tooling-backlog.md) → item 5) rather than as separate polishing-session work. Then add a defensive guard in `add_conjugations.py` so this can't regenerate.

## 01525_wakai (若い) — Missing conjugation table due to malformed headword

**Source**: Wiki maintenance 2026-05-12 entry exploration

Basic-tier i-adjective 若い is currently on the live site **without** an i-adjective conjugation table. The cause is the headword `{若い|わかい}`: the okurigana い is inside the wrapper, so `add_adjective_conjugations.py` couldn't extract a clean stem and skipped the entry. The other 453 i-adjective entries have conjugation tables; only this one is missing because of the format issue.

**Recommended fix**: Change the headword from `{若い|わかい}` to `{若|わか}い`, then re-run `python3 build/add_adjective_conjugations.py --start 1525 --end 1525` to backfill the conjugation table. The same pattern applies to the other 21 entries listed in [Tooling Backlog](tooling-backlog.md) → item 9.

## 08261_totonoenaosu (整え直す) — Mis-tagged POS

**Source**: Wiki maintenance 2026-05-12 entry exploration

Entry 08261_totonoenaosu (整え直す) is tagged `pos: ["verb-ichidan"]` but its headword ends in す and it is in fact a godan-su verb (compound of 整える + 直す, where 直す is godan-su). The mis-tag prevents `add_conjugations.py` from generating a conjugation table: the script sees `verb-ichidan` but the form doesn't end in る, so it skips.

**Recommended fix**: Change `verb-ichidan` to `verb-godan` in the POS tag, set `verb_class: "godan-su"`, then run `add_conjugations.py` on just that entry.

A similar review may be needed for 17582_urazuke (裏付け), 08385_moushiokuri (申し送り), and 08016_sashiosae (差し押さえ) — these are tagged with verb POS but the headwords are noun (連用形) forms rather than verb citation forms, so the conjugation pipeline skips them. Either retag (drop the verb POS, keep noun) or replace the headword with the verb citation form.

## 00565_toru sense 2 — Overlap with 00760_toru (撮る)

**Source**: Wiki maintenance 2026-05-11 entry exploration

Entry 00565_toru (取る) has sense 2 explicitly glossed "to take (a photo)" with three examples that all write the verb as 撮る (`{撮|と}る`), not 取る. Meanwhile 00760_toru exists as a dedicated entry for 撮る. The relationship is captured in `prominent_see_also` ({撮|と}る → 00760_toru, "take a photo"), but the duplicated sense and examples mean any future polish/revision will need to keep two locations synchronized.

This is a representative case of the polysemic kanji-variant overlap pattern documented in [Word Variants](../topics/word-variants.md) and surfaced for tooling in [Tooling Backlog](tooling-backlog.md) → item 7.

**Options**:
1. Demote sense 2 to a brief pointer ("for the 'take a photo' sense, see 撮る") and remove the sense's examples.
2. Keep the redundant sense but mark it explicitly as "covered also at 00760_toru" and accept that the two entries are kept in sync by hand.
3. Merge 00760_toru into 00565_toru and pivot 00760 into a redirect-only entry.

Option 1 is closest to existing project practice for kanji-variant near-synonyms; option 3 would conflict with the policy of keeping different kanji as separate entries documented in [Handling Homographs](../topics/homographs.md). Decision needed from the curator.

## 03537_nou — Semantic tag "clothing" should be "body"

**Source**: Comprehensive-polish 2026-05-11 session 003

Entry 03537_nou ({脳|のう}, brain) has `semantic: ["clothing"]` — clearly wrong. The brain is a body part.

**Recommended fix**: Change `semantic: ["clothing"]` to `semantic: ["body"]`.

## 00536_itsu — Spurious godan-tsu conjugation on an adverb

**Status (resolved 2026-06-08):** The `conjugation` field and stray `verb_class` tag were removed by the one-time non-verb conjugation sweep, and the new exact-enum verb-POS guard in `add_conjugations.py` prevents regeneration.

**Source**: Comprehensive-polish 2026-05-11 session 006

Entry 00536_itsu ({何時|いつ}, when) has `part_of_speech: "adverb"` but carries a full godan-tsu conjugation block with nonsensical forms (`いちます`, `いたない`) and a stray `verb_class: "godan-tsu"` tag. This is another instance of the broader pattern documented in [Cleanup Backlog](cleanup-backlog.md) → Priority 6 (130 non-verb entries with spurious conjugations).

**Recommended fix**: Remove the `conjugation` field and the `verb_class` tag. Will be covered by the one-shot pruner proposed in [Tooling Backlog](tooling-backlog.md) → item 5.

## 00601_yoku and 00602_mou — Spurious godan conjugations on adverbs

**Status (resolved 2026-06-08):** The `conjugation` field and stray `verb_class` tag were removed from both by the one-time non-verb conjugation sweep, and the new exact-enum verb-POS guard in `add_conjugations.py` prevents regeneration.

**Source**: Comprehensive-polish 2026-05-12 session 001

Two more adverb entries carrying fabricated godan conjugation forms:
- 00601_yoku ({良|よ}く, well/often): forms like `よかない`, `よきます`
- 00602_mou ({もう}, already/soon): forms like `もわない`

Same pattern as 00536_itsu and the 130-entry set in [Cleanup Backlog](cleanup-backlog.md) → Priority 6.

**Recommended fix**: Same as 00536 — remove `conjugation` and `verb_class` tag. Will be covered by the one-shot pruner.

## 01026_hashi — Example sentence word order error

**Source**: Comprehensive-polish 2026-05-13 session 007

Example ex5 in 01026_hashi ({箸|はし}) has a word order error: `ご飯を箸の中に立てること` should be `ご飯の中に箸を立てること` — the subjects 箸 and ご飯 are swapped. The intended meaning is "sticking chopsticks upright in rice" (a funeral taboo), so 箸 should be the object being inserted and ご飯の中 should be the location.

**Recommended fix**: Swap the particles in ex5 so that 箸を is the direct object and ご飯の中に is the locative. Needs human review to confirm the exact phrasing.

## 01300_gozaimasu — Conjugation table uses wrong template

**Source**: Comprehensive-polish 2026-05-14 session 007

Entry 01300_gozaimasu (ございます) has a conjugation table generated using the regular godan/ichidan verb template. ございます is a polite-only verb (the polite form of ある/ござる) and doesn't follow standard conjugation patterns — it has no plain form, no te-form, no imperative in normal use. The current conjugation table likely contains inappropriate forms like a dictionary form or casual negative that learners would never use.

**Recommended fix**: Either (a) remove the conjugation table entirely and rely on the notes to explain the limited paradigm, or (b) create a custom conjugation template for polite-only verbs that lists only the forms actually used (ございます, ございません, ございました, ございませんでした). This is an edge case that `add_conjugations.py` doesn't handle.

## 01293_yogoreru — POS misclassification (godan → ichidan)

**Source**: Comprehensive-polish 2026-05-14 session 007

Entry 01293_yogoreru ({汚|よご}れる) was misclassified as `verb-godan` in its POS tag and `verb_class`; the originating polish session corrected it to `verb-ichidan` and regenerated conjugations. The note recommends spot-checking other entries near this range for similar misclassifications.

**Status**: Fixed in the originating session. No further action needed on this entry. Logged here to note the spot-check recommendation for nearby entries.

## 01495_hatsumei — Unicode replacement character in cross-reference headword

**Source**: Comprehensive-polish 2026-05-15 sessions 001–007

Entry 01495_hatsumei ({発明|はつめい}) has a Unicode replacement character (U+FFFD) in a cross-reference headword — likely introduced during a bulk edit. This may indicate a broader data-corruption issue in entries within similar ID ranges that were bulk-edited at the same time.

**Recommended fix**: Open the entry JSON and replace or remove the U+FFFD character in the cross-reference. Also run a grep across the entry set to check for other U+FFFD occurrences:

```bash
grep -r $'\xef\xbf\xbd' entries/ | head -20
```

## Semantic tag "furniture" misapplied in 01490–01511 range

**Source**: Comprehensive-polish 2026-05-15 sessions 001–007

Several entries in the 01490–01511 range had wrong semantic tags: `furniture` applied to non-furniture items. This is the same stale-auto-label pattern documented in [Schema Tag Reliability](../topics/schema-tag-reliability.md) — `furniture` as a semantic tag keeps appearing on entries with no connection to furniture (cf. 02008_ikuratemo above). The polish session fixed individual entries, but this observation suggests the mislabeling may be systematic in this ID range.

**Recommended fix**: Spot-check entries in the 01400–01600 range for `semantic: ["furniture"]` tags that don't match the entry content. If the pattern is widespread, it may warrant a targeted scanner or batch fix.

## 02617_kondeiru (混んでいる) — Conjugation table generated incorrectly

**Status (resolved 2026-06-08):** The one-time non-verb conjugation sweep applied **option (a)** — the bogus `conjugation` table and stray `verb_class` tag were removed. The entry already links its base verb {混|こ}む (00719_komu) in both the notes and a `related` cross-reference labeled "(base verb)", which carries the real conjugation, so no further linking was needed. The exact-enum verb-POS guard in `add_conjugations.py` now skips `expression`-tagged compound-ている entries. (Edge-case note retained below for the curator: a custom ている template for these compounds remains a possible future enhancement, but option (a) is the project-standard handling.)

**Source**: Comprehensive-polish 2026-05-21 session 004

Entry 02617_kondeiru ({混|こ}んでいる, "to be crowded") has a badly wrong conjugation table. The conjugation was generated as if いる were a standalone godan verb rather than recognizing the entry as a compound ている form. Results include forms like {混}んでいった (past) instead of {混}んでいた, and {混}んでいります (polite) instead of {混}んでいます.

**Recommended fix**: Either (a) remove the conjugation table and rely on the notes to explain that this is a ている stative form of {混|こ}む (godan), or (b) manually write a custom conjugation table that treats the いる portion as ichidan rather than godan. Option (a) is simpler and more consistent with how other compound-ている entries are handled. Cross-reference to the base verb {混|こ}む for full conjugation.

**Connection**: This is an edge case for `add_conjugations.py` — the script cannot correctly conjugate entries whose headword is a compound ている form. Similar to the 01300_gozaimasu issue (polite-only verb template).

## 02525_suiteiru (空いている) — Spurious conjugation on a compound-ている expression

**Source**: One-time non-verb conjugation sweep 2026-06-08

Entry 02525_suiteiru ({空|す}いている, "to be empty/uncrowded") is the known sibling of 02617_kondeiru: it had a bogus godan table generated as if it were a `godan-ru` verb (forms like {空}いていらない, {空}いていります, {空}いていった) plus a stray `verb_class: "godan-ru"` tag. It is tagged `pos: ["expression"]`.

**Status (resolved 2026-06-08):** The one-time sweep removed the `conjugation` field and the stray `verb_class` tag (option (a), matching 02617). The base verb {空|す}く (00756_suku) — which carries the real conjugation — is already linked in the notes ("BASE VERB:" section and inline) and the entry has antonym cross-references, so no further linking was needed. The new verb-POS guard in `add_conjugations.py` prevents regeneration.

## 22190_oaisuru (お会いする) — Humble keigo expression stripped; possible re-tag

**Source**: One-time non-verb conjugation sweep 2026-06-08

Entry 22190_oaisuru (お{会|あ}いする, the humble form of {会|あ}う) is tagged `pos: ["expression"]` and had a generated `suru` conjugation table plus a stray `verb_class` tag, both removed by the sweep. Unlike the other 31 swept expressions (multi-word idioms, proverbs, adverbial phrases, and two compound-ている forms), this one is a fixed honorific お〜する construction that *does* inflate like a する verb (お会いします, お会いした). The sweep stripped it (per the prompt's "when unsure, strip and log") rather than re-tagging it `verb-suru`.

**Recommended action (curator):** decide whether お会いする (and any sibling お〜する humble entries) should stay `expression` with the paradigm explained in notes, or be re-tagged `verb-suru` + `verb_class: "suru"` and given a real (correct) conjugation table. The project convention so far treats keigo constructions as expressions, which is why the table was removed rather than regenerated.

## 03032_doukyuusei (同級生) — Near-duplicate example sentences

**Source**: Comprehensive-polish 2026-05-23 session 003

Entry 03032_doukyuusei ({同級生|どうきゅうせい}, classmate) has examples 2 and 3 that are nearly identical ("I ran into a high school classmate" vs. "I met a classmate"). The examples don't offer enough variety to demonstrate different usage contexts.

**Recommended fix**: Replace one of the near-duplicate examples with a sentence showing 同級生 in a different context — e.g., a reunion, nostalgia, comparing professional trajectories, or childhood memories. Maintain progressive length.

## 03370_zureru — Verb conjugation class misclassification (godan → ichidan)

**Source**: Comprehensive-polish 2026-05-25 session 012

Entry 03370_zureru ({ずれる}) was classified as godan but is actually ichidan (ズレる follows the ichidan pattern: ずれない, ずれます, ずれて). The originating polish session corrected the classification. This is the same class of error as 01293_yogoreru (also misclassified godan → ichidan). Both are -eru ending verbs where the godan/ichidan distinction is ambiguous from the romaji alone.

**Recommended action**: Spot-check other -eru/-iru ending verbs in the 03300–03500 range for godan/ichidan misclassification. The pattern suggests batch creation may have defaulted to godan for ambiguous endings.

## 03591_fuukei — Furigana error with 描 kanji; check other entries

**Source**: Comprehensive-polish 2026-05-26 session 004

Entry 03591_fuukei ({風景|ふうけい}) had the furigana error `{描|か}く` (wrong reading for 描 in the "depict" sense) — corrected to `{描|えが}く` (egaku). Worth checking other entries that use 描 kanji, as the wrong reading か is from the homograph 書く/描く ambiguity (かく = "to write/draw" vs. えがく = "to depict/portray").

**Recommended fix**: Grep for `{描|か}` across all entries and verify each instance uses the correct reading for context: かく for informal "to draw" and えがく for "to depict/portray."

## 03707_hitei — Duplicate example sentences

**Source**: Comprehensive-polish 2026-05-26 session 010

Entry 03707_hitei ({否定|ひてい}) has ex2 and ex4 as identical Japanese sentences: both read `{否定|ひてい}{形|けい}を{使|つか}って{文|ぶん}を{作|つく}りなさい。` One should be replaced with a different example showing 否定 in another context (e.g., denying a rumor, negative attitude, negation in logic).

## Compound entries as inline link targets (observation)

**Source**: Comprehensive-polish 2026-05-26 session 008

When compound entries like 天気予報 (01678) or 予防接種 (11068) appear in examples or notes, they should be linked as whole compounds pointing to their own entry, not as separate links to individual components. This is a general linking principle: if a compound has its own entry, the compound is the right link target.

**Status**: Not a single-entry fix but a principle for inline-link polishing sessions to follow.

## 03881_kugi — Semantic tag "body-part" should be "tool"

**Source**: Comprehensive-polish 2026-05-27 session 009

Entry 03881_kugi ({釘|くぎ}, nail) has `semantic: ["body-part"]` — clearly wrong. A nail is a tool/hardware item.

**Recommended fix**: Change `semantic: ["body-part"]` to `semantic: ["tool"]`. Another instance of the wrong-semantic-tag pattern documented in [Cleanup Backlog](cleanup-backlog.md) → Priority 11, extending the confirmed range into the 03800s.

## 03883_kuzu — Semantic tag "furniture" misapplied

**Source**: Comprehensive-polish 2026-05-27 session 009

Entry 03883_kuzu ({屑|くず}, scrap/waste/worthless person) has `semantic: ["furniture"]` — does not match meaning. The word refers to scraps, waste material, or (derogatorily) a worthless person.

**Recommended fix**: Change `semantic: ["furniture"]` to `semantic: ["general"]` or a more appropriate tag. Another instance of the stale-auto-label pattern in [Cleanup Backlog](cleanup-backlog.md) → Priority 11.

## 04312_hatsuden — Semantic tags "geography"/"time-general" incorrect

**Source**: Comprehensive-polish 2026-05-30 session 005

Entry 04312_hatsuden ({発電|はつでん}, power generation) has semantic tags "geography" and "time-general" — neither fits a power-generation entry. Should be "action" or "technology" or a similar neutral tag.

**Recommended fix**: Replace the semantic tags with something appropriate for the entry's domain.

## 04316_same — Semantic tag "general" should be "animal-fish"

**Source**: Comprehensive-polish 2026-05-30 session 005

Entry 04316_same ({鮫|さめ}, shark) has `semantic: ["general"]` while neighboring entries 04319_ika (squid) and 04323_tako (octopus) use `"animal-fish"`. Should be updated for consistency with the same cluster.

**Recommended fix**: Change `semantic: ["general"]` to `semantic: ["animal-fish"]`.

## 04347_shika — Redundant/wrong furigana in example sentence

**Source**: Comprehensive-polish 2026-05-30 session 006

Entry 04347_shika ({鹿|しか}, deer) has ex2 with the unusual furigana `{あげ|あげ}た` — already-hiragana text wrapped in a furigana wrapper with the same reading. Likely should be `{上|あ}げた`. Should be corrected in a future polish pass.

**Recommended fix**: Change `{あげ|あげ}た` to `{上|あ}げた` or simply leave as bare hiragana `あげた`.

## 挙げる (27889) vs 上げる (02443) — Distinct entries, linking awareness

**Source**: Comprehensive-polish 2026-05-30 session 001

挙げる (27889, "to cite/name") is distinct from 上げる (02443, "to raise/give"). Both exist as separate entries with different meanings. Future inline-linking sessions should be aware of the distinction to avoid linking to the wrong entry when either かな form あげる appears in examples or notes.

**Status**: Informational — no entry fix needed, but noting for linking-session awareness.

## 04730_foroo — Semantic tags "building"/"transportation" incorrect

**Source**: Comprehensive-polish 2026-06-02 session (entry 04730)

Entry 04730_foroo (フォロー) had semantic tags "building" and "transportation" — corrected to "communication" and "action" during the polishing session. Another instance of the wrong-semantic-tag pattern in [Cleanup Backlog](cleanup-backlog.md) → Priority 11, extending the confirmed range into the 04700s.

**Status**: Already fixed in the originating session.

## 04770 十人十色 — Furigana reading error pattern ({好|す}み → {好|この}み)

**Source**: Comprehensive-polish 2026-06-02 session 003

Entry 04770 十人十色 had `{好|す}み` — the wrong reading for 好み (should be このみ from 好む = このむ, not すみ). This type of error (wrong on'yomi/kun'yomi choice for a kanji in context) may appear elsewhere in the 04700–05000 range.

**Status**: Already fixed in the originating session. Worth a spot-check for similar wrong-reading furigana errors in neighboring entries.

## 05037_kyoukoku — 浸食 vs 侵食 kanji variant in notes

**Source**: Comprehensive-polish 2026-06-03 session 008

Entry 05037_kyoukoku ({峡谷|きょうこく}, canyon/gorge) uses `{浸食|しんしょく}` (浸 kanji, "soak/permeate") in its notes, but the dictionary only has entry 10927_shinshoku for {侵食|しんしょく} (侵 kanji, "erode/encroach"). The entry was marked `noentry` for 浸食.

Both kanji are used for しんしょく in geological contexts (浸食 emphasizes water seepage, 侵食 emphasizes erosion/encroachment), but 侵食 is the standard geological term. The two are near-synonyms with overlapping usage.

**Recommended fix**: Either (a) add 浸食 as a kanji-variant cross-reference or note in entry 10927_shinshoku, or (b) create a separate entry for 浸食 if the distinction between water-driven erosion (浸食) and general encroachment (侵食) is pedagogically valuable. Option (a) is simpler and aligns with the dictionary's handling of other kanji variants.

## 05124_shiwa — Furigana reading error ({笑|え}い → {笑|わら}い)

**Source**: Comprehensive-polish 2026-06-04 session 013

Entry 05124_shiwa ({皺|しわ}, wrinkle) notes contain `{笑|え}い{皺|じわ}` — the reading え for 笑 looks wrong. In 笑い皺 (laugh lines/crow's feet), the correct reading is `{笑|わら}い{皺|じわ}` (from 笑う = わらう). The え reading of 笑 does not apply in this compound.

**Recommended fix**: Change `{笑|え}い{皺|じわ}` to `{笑|わら}い{皺|じわ}` in the notes field.

## 05134_nouhin — Semantic tag "communication" incorrect

**Source**: Comprehensive-polish 2026-06-04 session 013

Entry 05134_nouhin ({納品|のうひん}, delivery of goods) has semantic tag "communication" — delivery of goods is logistics/action, not communication. Part of the business/logistics cluster (05132–05138: 受注, 発注, 納品, 出荷, 関税, 物流, 流通).

**Recommended fix**: Replace "communication" with "action" or a logistics-appropriate tag.

## 05173/05175 — Spurious verb_class and conjugation on mimetic adverbs

**Status (resolved 2026-06-08):** The stray `verb_class` tag and `conjugation` field were removed from both by the one-time non-verb conjugation sweep, and the new exact-enum verb-POS guard in `add_conjugations.py` prevents regeneration.

**Source**: Comprehensive-polish 2026-06-04 session 015

Entries 05173_nurunuru (ぬるぬる) and 05175_tsurutsuru (つるつる) had spurious `verb_class: "godan-ru"` and full conjugation tables producing nonsense like ぬるぬらない and つるつらない. These are mimetic adverbs, not verbs.

**Status**: Instances of the broader P6 pattern in [Cleanup Backlog](cleanup-backlog.md). Will be addressed by the batch pruner proposed in [Tooling Backlog](tooling-backlog.md) → item 5.

## 05176_gorogoro — 河原 (riverbed) noentry resolved

**Source**: Comprehensive-polish 2026-06-04 session 015

Entry 05176_gorogoro noted that 河原 (かわら, riverbed) appeared as noentry because 03902_kawara is 瓦 (roof tile), a different word.

**Status**: Resolved — 河原 was created as a new entry in the 2026-06-05 vocabulary expansion batch.

## 05318_tairyoku (体力) — Semantic tag "leisure" should be health/body

**Source**: Comprehensive-polish 2026-06-05 session 022

Entry 05318_tairyoku ({体力|たいりょく}, physical strength/stamina) carries `semantic: ["leisure"]`, which does not fit physical stamina. Should be "health" or "body".

**Recommended fix**: Replace "leisure" with "health" (or "body"). Also check the related 〜力 cluster — 気力, 精力, 忍耐力 — for the same misapplied tag, since they were likely created in the same batch.

## 05332–05335 (足し算, 引き算, 掛け算, 割り算) — Math cluster mis-tagged

**Source**: Comprehensive-polish 2026-06-05 session 023

The four arithmetic-operation entries (addition, subtraction, multiplication, division) all carry wrong semantic tags ("body-part", "furniture", "time-general") instead of "mathematics". Created by claude-opus-4-5, modified 2026-04-14 — the same cross-contaminated batch documented in [Cleanup Backlog](cleanup-backlog.md) → Priority 11.

**Recommended fix**: Set `semantic: ["mathematics"]` on all four. Best handled as a small cluster fix.

## 05381_toshoshitsu (図書室) — Duplicate example sentences

**Source**: Comprehensive-polish 2026-06-05 session 025

Entry 05381 ({図書室|としょしつ}, library room) has ex1 and ex4 as identical Japanese sentences. One should be replaced with a different example showing 図書室 in another context (e.g., school library use, quiet-study rules, borrowing). Maintain progressive length.

## 05478_doraibaa (ドライバー) — Notes reference non-existent sense 4

**Source**: Comprehensive-polish 2026-06-06 session 029

Entry 05478_doraibaa (ドライバー) notes mention a "MEANING 4 - COMPUTING" (device driver) but sense 4 is not listed in the definitions array. Either add a computing sense (device driver) as a fourth definition, or remove the dangling reference from the notes.

**Recommended fix**: If the device-driver sense is worth covering (it is a common meaning of ドライバー), add it as sense 4. If not, remove the notes section that references it.

## 05501_shashinka (写真家) — Stale noentry link for カメラマン

**Source**: Comprehensive-polish 2026-06-06 session 030

Entry 05501_shashinka ({写真家|しゃしんか}) notes contain `⟦カメラマン→カメラマン：noentry⟧` but entry 28387_kameraman now exists. The inline link should be updated to point to the correct entry ID.

**Recommended fix**: Update the inline link from `noentry` to `28387`.

## 05629_shushi (主旨) — Near-duplicate example sentences

**Source**: Comprehensive-polish 2026-06-07 session 037

Entry 05629 has ex2 and ex3 as near-duplicates — both illustrate "understanding the 主旨 of a document." One should be rewritten to show 主旨 in a different context (e.g., the gist of a speech or proposal, the main point of an argument, restating a meeting's purpose). Maintain progressive length.

## 05747_kirisuteru (切り捨てる) — Wrong semantic tag "body-part"

**Source**: Comprehensive-polish sessions 2026-06-08 (sessions 045 and pre-session standalone)

Entry 05747_kirisuteru ({切|き}り{捨|す}てる, "to cut down/discard/round down") carries `semantic: ["body-part"]` — incorrect. The word means to lop off, discard, or abandon, and in math contexts to round down. None of these senses relate to body parts.

**Recommended fix**: Replace `"body-part"` with `"action"` (or remove if the entry already has a more appropriate semantic tag). Standard P11 pattern — wrong tag from a 2026-04-14 batch run.

## 08116_rokku (ロック) — Missing lock/locking sense

**Source**: Comprehensive-polish session 049 (entries 05891–05915), 2026-06-08

Entry 08116_rokku (ロック) currently covers only the rock music sense. A lock/locking sense (as in a door lock, phone screen lock, social media account lock) is missing. These senses are frequent in everyday Japanese (鍵をロックする, スマホがロックされた, アカウントがロックされた).

**Recommended fix**: Expand 08116 to include a second sense covering the lock/locking meaning, with examples across door locks, digital locks, and account locks. This is distinct from the rock-music sense and from any existing 錠前 (jōmae) lock entry, since ロック specifically marks the loanword usage.

## 空前絶後 (くうぜんぜつご) — Missing yojijukugo entry

**Source**: Comprehensive-polish session 050 (entries 05936–05953), 2026-06-09

The four-character compound 空前絶後 (unprecedented and never to be repeated) was referenced in the cross_references field of entry 05949. No entry exists; a noentry inline link was added.

**Recommended fix**: Create an entry for 空前絶後 as a yojijukugo expression. It appears in formal writing and news media to describe historic firsts or unprecedented events. Added as candidate C21844.

## 01385_kimochi & 02485_kimochi (気持ち) — Duplicate entries needing consolidation

**Source**: Routine v2 polish session, 2026-06-10

Two entries cover 気持ち (きもち, "feeling, mood"): **01385_kimochi** (basic tier,
gloss "feeling, sensation", headword `{気持ち|きもち}`) and **02485_kimochi** (core
tier, gloss "feeling, emotion", headword `{気持|きも}ち`). They are the same word
with the same reading and near-identical glosses — almost certainly a duplicate
pair that should be consolidated rather than maintained as two diverging sources
of truth (cf. the いくら〜ても pair in [Cleanup Backlog](cleanup-backlog.md) → P8).

Two complications to resolve during the merge:
- **Tier conflict**: one is `basic`, the other `core` — both closed tiers. The
  curator should decide which entry survives; the lower ID (01385) is basic.
  Inline-link polishing this session pointed links at 01385.
- **Malformed headword on 01385**: `{気持ち|きもち}` has the okurigana inside the
  wrapper (non-canonical; should be `{気持|きも}ち`, which is exactly what 02485
  already uses). 01385 is on the [Tooling Backlog](tooling-backlog.md) → item 9
  headword-fix list for this reason. If 01385 is kept, fix the headword as part
  of the same edit.

**Recommended fix**: Follow the `consolidate-entries` / `resolve-duplicates`
skills. Run `python3 build/find_merge_candidates.py --merge-only` to confirm and
check for sibling duplicates, pick the survivor, transfer unique
examples/notes/cross-refs, fix the survivor's headword to canonical form, and
delete the other. Curator decision needed on which tier/ID survives.

## Compound-verb morpheme gaps: 〜込む suffix and 掛かる "be about to" sense

**Source**: Routine v2 polish session, 2026-06-10

Inline-link polishing of 06xxx godan compound verbs hit two recurring `noentry`
gaps in FORMATION glosses:
- **Productive suffix 〜込む** ("into / thoroughly", as in 放り込む, 浮かび上がる's
  neighbours): only the standalone verb 込む ("to be crowded; to cost / take
  time") has an entry, so the compound-forming suffix sense can't be linked.
- **掛かる "to hang over / be about to (do)" sense**: the existing かかる entry
  covers "to be crowded / to cost / take," not the 差し掛かる-style "be on the
  verge of" sense, forcing `noentry`.

These are the compound-verb-morpheme linkability question — see
[Compound Verb Representation](../topics/compound-verbs.md) for the
entry-vs-pattern design context. If the project wants compound-verb morphemes to
be linkable, candidate additions would be a suffix entry for 〜込む and an added
sense (or grammar-pattern entry) for the 掛かる "be about to" meaning. Otherwise
this is informational — the `noentry` markers are correct given current scope.

## 06917_zo — wrong formality tag and wrong semantic tags for a sentence-final particle

**Source**: accuracy-review session 003 (2026-06-11)

Entry `06917_zo` (ぞ, sentence-final particle) has two tag errors:
- `formality: "formal"` — the notes explicitly say "Casual to rough. Never used in formal situations." This is a P17 error (over-applied `formal` to an informal/rough word).
- `semantic: ["clothing", "time-general", "tool"]` — these tags make no sense for a sentence-final particle. Likely batch tag-drift from an adjacent entry or a creation-time error.

**Recommended fix**: Set `formality: "informal"` (or `"rough"`/`"casual"` if the schema supports it — otherwise `"informal"`). Replace the semantic tags with something appropriate for a masculine/emphatic sentence-final particle (e.g., `["expression"]` or `["grammar"]`). Update the `modified` timestamp.

## 06109_karorii (カロリー) — Inline links needed

**Source**: 2026-06-13 polish session 008 (entry encountered but not processed)

Entry 06109_karorii (カロリー, calorie) was identified during the session covering
entries 06101–06110 but was not processed in that session. It likely needs ⟦...⟧
inline-link wrappers added to content words in its examples and notes.

**Recommended fix**: Review examples and notes for words that have dictionary entries
and add inline links. This is standard tier-2 polishing work; no structural changes
expected.

## 06131_toiawase (問い合わせ) — Noun headword but verb-lemma examples and conjugation

**Source**: 2026-06-14 routine polish session 004

Entry 06131_toiawase has the **noun** headword 問い合わせ (inquiry), but both ex1 and ex2
demonstrate the **compound verb** 問い合わせる (a separate entry, 17737_toiawaseru), and the
conjugation table lists the unnatural 問い合わせする (suru) paradigm — 問い合わせ is a 連用形
noun, not a する-verb. The polish session linked the verb forms to 17737, but the entry
would benefit from restructuring: either separate the noun headword cleanly from the verb
lemma (give the noun its own noun-appropriate examples) or point the verb examples
explicitly at 17737 and drop the spurious 問い合わせする conjugation.

**Recommended fix**: Remove the suru conjugation table (問い合わせ as a noun doesn't conjugate;
the verb lives at 17737). Replace the verb-form examples with genuine noun examples of
問い合わせ (e.g. お問い合わせはこちら, 問い合わせが殺到する) or, if kept, ensure they link to
17737. Needs per-entry judgment.

## 05803_sougyousha & 05720 — Stale `noentry` inline links (now resolvable)

**Source**: 2026-06-16 accuracy-review run

Two more stale `⟦…：noentry⟧` markers surfaced during review, the same class as the
05528/05530/00012 cases under [Tooling Backlog](tooling-backlog.md) → item 19:
- **05803** links `創業者→noentry`, but the entry now exists: **29027_sougyousha** (founder).
- **05720** links `ぼりぼり→noentry`, but the entry now exists: **28996_boribori**.

**Recommended fix**: Re-resolve both markers to the existing IDs (a deterministic
lookup against `build/word_id_lookup.json`). These are concrete instances for the
proposed `check_noentry_links.py` self-healing scan (Tooling item 19); until that ships,
fix them in the next inline-link refresh pass that touches the 0570x–0580x range.

## 00304_nandemo (何でも) — sense 3 "by all means / at any cost" likely not standard usage

**Source**: 2026-06-20 routine polish session (inline-link pass over the priority lane)

00304 何でも carries a sense 3 glossed "by all means / at any cost" (examples ex11–15)
that rests on 何でも **alone** carrying an adverbial "at any cost" meaning. That reading
is dubious as standard usage: the natural phrasings for "at any cost" are 何が何でも or
どうしても, where the force comes from the fuller idiom, not from 何でも by itself. 何でも
on its own means "anything / everything" (sense 1) and "I hear that… / apparently"
(sense 2, 何でも〜らしい).

**Recommended action**: a deeper review of sense 3 — likely either remove it or
re-scope it as the fixed idiom 何が何でも (and add/point to a 何が何でも entry if warranted).
Out of scope for a link-only polish pass; needs a sense-level editorial decision, so
parked here rather than fixed inline. If sense 3 is removed, re-check that ex11–15 are
relocated or dropped, and that no cross-reference points at sense 3.

## 00642_kinyoubi (金曜日, Friday) — no cross_references to the other weekdays

**Source**: 2026-06-22 routine polish session (priority lane)

00642 金曜日 has **no `cross_references` field populated** — it does not link to any of the
other six weekday entries (日曜日 / 月曜日 / 火曜日 / 水曜日 / 木曜日 / 土曜日). Days of the week
are a tight closed thematic cluster and are exactly the kind of set a learner browses
laterally, so each weekday should `cross_references` the other six (the
[Cross-Reference Design](../topics/cross-references.md) thematic-cluster case). The polish
run left it untouched to avoid a **6-entry back-link cascade** in a single-entry pass.

**Recommended action**: a small one-shot pass that adds the symmetric six-way back-links
across all seven weekday entries at once (find them by reading 〜ようび / gloss "…day"),
rather than fixing one in isolation. This is the same thematic-cluster symmetry work as
[Cleanup Backlog](cleanup-backlog.md) → Priority 3.

## 29452 (猿人) — wrong reading さるじん → corrected to えんじん — RESOLVED 2026-06-25

**Status (resolved 2026-06-25 routine new-entries run, harvested 2026-06-26)**: A 2026-06-25 new-entries
run corrected the entry: **reading → えんじん**, the headword and examples were re-furiganaed (the old
headword was also bare/unwrapped), and the file was renamed **29452_sarujin → 29452_enjin**. The standard
reading was confirmed by entry **29467 原人**, which cross-references 猿人 / えんじん. The run took the
filename-romaji change (URL change on the `_sarujin`→`_enjin` suffix; the five-digit ID is unchanged).
Candidate **C22059** (猿人 / えんじん) is now redundant and should be dropped on the next candidate sync.
The observing run flagged a follow-on watch item: **other rare-reading slips may exist in the 29400+
corpus-harvest block** — worth a spot-check as polishing/review reaches that range.

**Source**: 2026-06-24 new-entries run (flagged by the 2026-06-24 routine, harvested 2026-06-25)

Entry 29452 猿人 was created with reading **さるじん**, but the standard paleoanthropology reading
is **えんじん** ("ape-man"), parallel to the established series 原人 (げんじん) / 旧人 (きゅうじん) /
新人 (しんじん). This looks like a wrong-reading slip from the 2026-06-24 new-entries run. The same
run added candidate **猿人 / えんじん (C22059)** with the correct reading, so the dictionary now has the
word queued twice under two readings.

## 書き替える (かきかえる, candidate C22065) — 替-orthography variant of 08225 書き換える, not a distinct word

**Source**: 2026-06-25 routine new-entries run

A new-entries run hit candidate **書き替える (かきかえる, C22065)** and recognised it as a 替-kanji
orthographic variant of the existing entry **08225 書き換える (書き*換*える)** — the same word, same
reading (かきかえる), differing only in the 替/換 kanji choice. The run **skipped it** rather than create
a near-duplicate entry.

**Recommended action (curator)**: fold 書き替える into 08225 as an **alternate-orthography note / variant
headword** (the dictionary's standard handling of kanji variants — see
[Word Variants](../topics/word-variants.md)), then drop candidate C22065 on the next sync. Until then the
candidate is parked for the curator; it should **not** be drawn as a fresh entry by a future new-entries run.

## 07105_enshi (遠視) — no inline links + weak `general` tag, needs a full frontier polish

**Source**: 2026-07-02 routine polish session 004

07105 遠視 (farsightedness) predates the inline-link polishing step: its examples and notes carry **no
`⟦...⟧` links at all**, and its sole semantic tag is the weak catch-all **`general`**, whereas its
sibling ophthalmic-condition entries 近視 (nearsightedness) and 乱視 (astigmatism) use **`health`**. The
observing run only touched it for a back-link (per the no-recurse rule) and did not do the full pass.

**Recommended action**: a full frontier-style polish — add inline links to examples and notes, and
re-tag `general`→`health` to match the 近視/乱視 siblings.

## 06372_hikinobasu (引き伸ばす) — dubious related-compound list in notes

**Source**: 2026-07-02 routine polish session 004

The "RELATED ～伸ばす COMPOUND VERBS" note in 06372 引き伸ばす lists **書き伸ばす** and **押し伸ばす**, which
appear non-standard/rare — neither has an entry and both are dubious as real dictionary words. They were
left marked `noentry` without candidates (correctly, since they may not be real words).

**Recommended action**: revise the note's related-compound list to more common, genuinely-standard
～伸ばす compounds (e.g. 引き伸ばす's actual near-relatives), or drop the questionable entries from the list.

## 04265_kakato (踵, heel) — semantic tag `clothing` should be `body-part`

**Source**: 2026-07-14 routine polish (frontier 06480–06486)

04265 踵 (heel) carries the semantic tag **`clothing`**, which is wrong — it is a body part. Its sibling
body-part entries 足首 (ankle), 爪先 (toe), and 踝 (ankle bone) all use **`body-part`**. The observing run
noticed this while polishing an unrelated frontier range and flagged it as out of scope for that run.

**Recommended action**: re-tag 04265 踵 `clothing`→`body-part` to match the 足首/爪先/踝 siblings, and bump
`modified`. A trivial single-entry fix; also a good candidate for a `check_tag_drift` semantic-mismatch
catch (a `clothing` tag on a body-part word).

## 01385_kimochi / 02485_kimochi (気持ち) — duplicate entries, merge candidate

> **Filing note (2026-07-26)**: this duplicates the earlier section
> [01385_kimochi & 02485_kimochi — Duplicate entries needing consolidation](#01385_kimochi--02485_kimochi-気持ち--duplicate-entries-needing-consolidation),
> which is the **canonical** one (it also records the malformed `{気持ち|きもち}` headword on 01385).
> Both are kept for now because each carries detail the other lacks; merge them the next time this
> page is linted. A **third** report arrived from a 2026-07-26 polish run, adding one operational
> datum: **every polisher that links 気持ち has to pick an ID arbitrarily** — that run linked to
> 01385 (the older/basic one), earlier runs picked 02485 — so inbound inline links are accumulating
> against *both* IDs while the pair stays unresolved. That raises the cost of the eventual merge on
> every polish run, which is the argument for doing it sooner rather than at the frontier's pace.

**Source**: 2026-07-25 routine polish run

Two entries cover 気持ち, both glossed "feeling, mood": **01385_kimochi** and **02485_kimochi**.
This is the classic parallel-sources-of-truth case that
[Cleanup P8](cleanup-backlog.md#priority-8-unconsolidated-duplicate-expression-entries) describes —
each polishing pass improves one of them and they drift further apart.

**Recommended action**: a consolidation session (`prompts/consolidate_entries.md`, `resolve-duplicates`
skill). Keep the lower ID (01385) per the usual rule unless the higher one is materially richer, merge
the senses/examples/notes, and redirect inbound cross-references and inline links to the keeper.
Because 気持ち is a high-frequency word, check `build/word_id_lookup.json` and inbound `⟦…：02485_kimochi⟧`
links before deleting anything. `find_merge_candidates.py --merge-only` should already list this pair.

## 00969_mata (また) — sense 3 "or" required また, not the bare adverb (fixed 2026-07-25; check the pattern elsewhere)

**Source**: 2026-07-25 routine polish run

00969 また's **sense 3 ("or")** carried **four examples using bare また** where the compound **または**
is required. Corrected in-run.

The reason it is filed here is the **generalisation the observing run drew**, which no detector covers:
an entry for a bare adverb can grow a sense that only the *compound* form expresses, and the examples
will then illustrate a form the headword does not have. **Recommended action**: when polishing any entry
that glosses a bare adverb or particle with a sense that feels compound-only (また/または, もし/もしも,
たとえ/たとえば, など/などと), check that each example actually uses the form the headword names. Worth
raising as a checklist line in `prompts/comprehensive_polish.md` (curator call — Routine `wiki` runs may
not edit prompts) rather than a script, since the judgment is semantic.

## 18554_kundoku (訓読) — conflates 訓読 (kanbun kundoku) with 訓読み

**Source**: 2026-07-25 accuracy-review run

18554 訓読 treats two distinct things as one word:

- **訓読 (くんどく)** — reading classical Chinese (漢文) as Japanese, the 漢文訓読 tradition;
- **訓読み (くんよみ)** — the native-Japanese reading of a kanji, as opposed to 音読み.

They are related historically but are not the same lexeme, and a learner looking up either one gets
a muddled answer. The run **corrected the furigana and extended the gloss** so the entry is no longer
wrong, but the underlying conflation remains.

**Recommended fix**: split. Keep 18554 for 訓読 (くんどく) with the 漢文 sense, and create a separate
entry for 訓読み (くんよみ), cross-referenced to 音読み if that entry exists (and to each other via
`contrast`). Check `build/word_id_lookup.json` for inbound links to 18554 that actually meant 訓読み
before splitting. **Curator decision** — an entry split is out of scope for a polish pass.

## 00475 / 00765 / 02640 (やさしい) — three entries across two words

**Source**: 2026-07-26 routine polish run; corrected and re-measured by the 2026-07-28 wiki harvest
after a second 2026-07-27 polish run reported the *opposite* entry as the offender.

やさしい is spread across three entries covering two distinct words (易しい "easy" and 優しい "kind"),
and the split does not follow the words. **The two reports disagreed, so this harvest read all three
files — and both were right.** The structure is worse than either described:

| Entry | Headword | Sense 1 (ex1–5) | Sense 2 (ex6–10) |
|---|---|---|---|
| 00475 | combined 易しい／優しい | easy, simple | kind, gentle, tender |
| 00765 | 易しい | easy (易しい) | **kind (優しい)** |
| 02640 | 優しい | kind (優しい) | **easy (易しい)** |

**All three entries are near-complete treatments of both words** — 00765 and 02640 are mirror images
of each other, each leading with its own headword's sense and then documenting the other word in
full underneath, ten examples apiece. The duplication reaches the example level: 00765's ex1 and
02640's ex7 are the same sentence (この問題は易しい), as are 00765's ex2 and 02640's ex8
(易しい日本語で書いてある). This is not "one entry has some misfiled examples"; it is the same
content written three times under three headwords.

That also explains the contradictory reports, and is worth noting as a general caution: an entry
whose *second* sense belongs to a different lemma looks correct from the inside — each sense is
internally consistent, the examples match their glosses, and the furigana is right. Only a
side-by-side read of the sibling entries reveals it. Any polisher reaching one of these has to
decide the structure before making any per-entry fix, which is why the sequential frontier keeps
deferring it.

**Recommended fix**: decide the target shape first — the natural one is **two entries, one per word**
(易しい and 優しい), with a `homophone` or `contrast` cross-reference between them, retiring or
redirecting the third. Then move the misfiled 優しい examples out of 00765. Follow `/resolve-duplicates`
for the retirement, and check inbound `⟦…⟧` links to all three IDs first — やさしい is high-frequency.
**Curator decision** (which ID survives is an external-URL question — see `CLAUDE.md`, "Never renumber
existing entries").

## 04467_shichou — bound morphemes and honorific prefixes routed through `noentry`

**Source**: 2026-07-26 routine polish run

04467's notes contain `⟦{視|し}→視：noentry⟧` and `⟦ご→ご：noentry⟧` — a bound morpheme and an
honorific prefix marked as "no entry exists." The marker is technically true and permanently
unresolvable: 視 as a bound morpheme and ご- as a prefix will never become headwords, so these links
sit in the `noentry` pool forever, and the [stale-`noentry` re-resolution scan](tooling-backlog.md#19-stale-noentry-inline-link-detector)
will re-check them on every pass with no possible outcome.

This is a **convention gap, not an entry defect**: etymology lines that decompose a compound into its
morphemes have nowhere to point. Three coherent options — (a) don't link bound morphemes at all
(leave them as plain text with furigana); (b) link them to the kanji index rather than to an entry;
(c) keep `noentry` but add a distinct sentinel (e.g. `nolink`) so the re-resolution scan can skip
them permanently.

**Recommended**: (a) or (c). The `inline-word-links` skill should state the rule explicitly — this is
the second skill-level linking gap found in the same cycle (see
[Tooling 37](tooling-backlog.md#37-detector-copula-て-form-で-inline-linked-to-the-particle-で) for the
copula `で` case). **Curator action** — `wiki` runs may not edit skills.

## 03794_warukuchi & 12672_waruguchi (悪口) — same word under two readings, merge candidate

**Source**: 2026-07-27 routine polish observation.

`03794_warukuchi` (わるくち) and `12672_waruguchi` (わるぐち) are the same word — 悪口,
"speaking ill of someone" — split across two entries by reading alone. Both readings are
standard and dictionary-attested (わるぐち is the more common in modern speech; わるくち is
the older/more formal), which makes this a **variant-reading consolidation**, not a
duplicate-and-delete: the surviving entry should document both readings in a VARIANTS
section rather than silently drop one.

**Recommended resolution**: keep the lower ID (`03794`) as the surviving entry per the
consolidation convention, fold in anything `12672` has that it lacks, add both readings to
the notes, and redirect inbound cross-references and inline links. This needs the
`consolidate-entries` skill and a curator decision on which reading leads the headword — the
reading is filename-romaji-affecting, so it is not a Routine-side call.

**Related**: [Cleanup P8](cleanup-backlog.md#priority-8-unconsolidated-duplicate-expression-entries).

## 08169_chuubi & 17946_nakabi (中火) — one entry has the wrong reading entirely

**Source**: 2026-07-27 routine polish observation (found while inline-linking 06656 火加減).

Both entries carry the headword 中火 with the same gloss ("medium heat (cooking)"), under two
different readings:

| Entry | Headword | Reading |
|---|---|---|
| `08169_chuubi` | `{中火\|ちゅうび}` | ちゅうび |
| `17946_nakabi` | `{中火\|なかび}` | なかび |

**中火 is read ちゅうび.** なかび is the reading of **中日** (the middle day of a period —
a different word with different kanji), so `17946` is not a variant reading: it is either a
mis-created duplicate of 08169 or an entry that was *meant* to be 中日 and got the wrong
kanji at creation.

**Two possible resolutions, and the choice is a curator call**:
1. **Duplicate** → delete/merge `17946` into `08169` per the `delete-entry` skill, redirecting
   any inbound references.
2. **Wrong kanji** → fix `17946`'s headword to 中日 and rewrite its gloss/examples, keeping
   the ID and reading.

Resolution (2) preserves an entry for a word the dictionary otherwise lacks, so it is worth
checking whether 中日 has an entry before defaulting to deletion. Note that `17946` was
already touched once, on 2026-07-20, when a furigana screen flagged its reading and the run
**correctly rejected the flag as an alternate reading** — the deeper problem was not visible
from inside the entry.

**Related**: [Cleanup P8](cleanup-backlog.md#priority-8-unconsolidated-duplicate-expression-entries),
`resolve-duplicates` skill.

## 00719_komu & 02574_komu (込む) — duplicate entries, and the 〜込む suffix is a third item with no entry

**Source**: 2026-07-28 routine polish run (noticed while resolving a `込む：noentry` marker in
06852_hourikomu).

`00719_komu` ("to be crowded") and `02574_komu` ("to be crowded, to be congested") are the same
lemma with the same reading and overlapping glosses — a straightforward merge candidate for a
`consolidate_entries` pass. Which ID survives is a curator call (see `CLAUDE.md`, "Never renumber
existing entries"); check inbound `⟦…⟧` links to both first.

**The more interesting half is the third item.** The compound-forming suffix **〜込む** (書き込む,
飛び込む, 放り込む, 話し込む) is a genuinely different morpheme from either entry — it does not mean
"be crowded", it contributes a directional/thoroughness sense to a V1 stem — and it has **no entry
at all**. So the merge does not resolve the `noentry` marker that surfaced this: a compound-verb
entry linking its own 〜込む component has nowhere correct to point, and pointing it at the
"crowded" entry would be actively wrong.

This is the bound-morpheme gap that [04467_shichou](#04467_shichou--bound-morphemes-and-honorific-prefixes-routed-through-noentry)
documents from the other direction, and it is the concrete case behind
[topics/compound-verbs.md](../topics/compound-verbs.md)'s open question about whether productive V2
suffixes deserve entries. Sequence the merge first (it is decidable now), then treat 〜込む as a
separate curator decision.

## でも (particle, "any ~" / "even ~") — no entry, and the candidate list will not accept it

**Source**: 2026-07-28 routine polish run (00304_nandemo).

The particle でも — the one in 何でも / 誰でも / いつでも "any ~", and in the concessive "even ~" —
has no entry. The two entries occupying the surface form are different words: `00925_demo` is the
sentence-initial conjunction "but, however", and `19416_demo` is デモ "demonstration". Inline links
in 00304_nandemo therefore had to fall back to `：noentry⟧`, and the same gap almost certainly
affects `08498_daredemo`, `03826_itsudemo`, and `08499_dokodemo`.

**It cannot be queued through the normal route.** `manage_candidates.py add` rejects でも as a
duplicate of the conjunction, because its duplicate check keys on (surface, reading) and cannot
represent a homograph — see [Tooling item 41](tooling-backlog.md#41-manage_candidatespy-cannot-queue-a-homograph--the-duplicate-check-is-surface-reading-not-surface-reading-sense).
Until that is fixed the curator would need `--force` or a separately-disambiguated candidate.

**Why it is worth the workaround.** This is a high-frequency function word, it is the head of a
small productive family (question word + でも), and the four entries that need it are all already
written — so the `noentry` markers pointing at it are permanent dead ends rather than temporary
ones. A particle entry here would also give the 〜でも cluster a common target, which is exactly
what `particle-entry`'s contrast-and-pattern format is for.

## 20891 {紆余|うよ} — the examples use the word the entry says is not used that way

**Source**: 2026-07-29 routine accuracy-review (20703–21300)

The entry's own explanation states that 紆余 is "rarely used on its own in modern
Japanese" — which is correct; in practice it lives almost entirely inside the
yojijukugo 紆余曲折 (うよきょくせつ, "twists and turns, ups and downs"). But examples 1 and
2 use it as a standalone suru-verb: **紆余した道**, **川は紆余しながら**.

The accuracy reviewer flagged the gloss; the flag was **rejected**, correctly, because
the caveat the reviewer wanted is already in the notes. The defect is therefore invisible
to the review dimension that found it: the *explanation* is right, and the *examples*
contradict it, and nothing checks an entry's examples against its own usage note.

**Why this needs a curator rather than a polish pass**: the fix is not a wording change.
Either the examples are replaced with 紆余曲折 sentences — in which case the headword is
arguably 紆余曲折 and this entry should be about the compound — or the entry keeps 紆余 as
its headword and the examples become citation-style ("紆余 appears in 紆余曲折…"), which is
not the house example format. Both are entry-identity decisions of the same kind as the
やさしい and 込む follow-ups below.

**Generalisable check worth sizing**: entries whose notes contain a "rarely used on its
own" / "mainly in compounds" caveat, where the examples nonetheless use the bare
headword. Probably a small class — bound morphemes and cranberry morphemes — but it is
the one shape where an entry's prose and its examples can each be right in isolation and
wrong together, which is precisely what no current check can see.

## ば (conditional particle) and 逆転する — the two words the dead-link sweep could not link to

**Source**: 2026-07-29 routine systemic-fix (the Tooling 11 dead-link sweep)

The 2026-07-29 sweep repaired all 291 dead inline links by resolving each link's base form
through `word_id_lookup.json`. **Two could not be repaired, because the word has no entry to
link to.** Both were set to `noentry` and queued as candidates:

| Word | Reading | Source entry | Note |
|---|---|---|---|
| 逆転する | ぎゃくてん-する | 05510 | "to reverse a situation" — an ordinary suru-verb gap |
| **ば** | — | 05595 | the **conditional particle** |

**ば is the one worth the curator's attention.** It is a core intermediate grammar point —
one of the four main conditional forms a learner has to distinguish (ば / たら / と / なら) —
and the dictionary has no entry for it at all. Everything else in that group is the kind of
thing this dictionary exists to explain.

Three things make it awkward rather than merely missing:

1. **It is a bound form, not a free word.** ば attaches to a verb stem (行けば, 見れば), so it
   belongs with the `〜` affix headwords (`〜的`, `〜者`, `〜中`) rather than as a bare entry —
   a headword-form decision before it is a writing task.
2. **The candidate list will not accept it**, for the same reason it refused でも: the
   duplicate check keys on (surface, reading), and ば collides with existing entries. See
   [Tooling 41](tooling-backlog.md#41-manage_candidatespy-cannot-queue-a-homograph--the-duplicate-check-is-surface-reading-not-surface-reading-sense).
   So the normal capture path cannot queue it and it will not resurface on its own.
3. **A homophone trap sits directly behind it.** The sweep's own lookup resolved ば to
   `03699_ba` (場, "place") as a *single confident candidate* — the one false resolution in
   111 mappings, caught only because the run read it in situ. Any future automated link repair
   that trusts a single-candidate answer will make this exact mistake again. See
   [P27](cleanup-backlog.md#priority-27-dead-inline-link-target-ids).

**Recommended**: create ば as an affix-form particle entry alongside たら/と/なら (the
`particle-entry` skill covers the predicate-list and contrast structure this needs), and note
that until it exists, links to it must stay `noentry` rather than being resolved.
逆転する is an ordinary candidate needing no decision.

## 06703_furikiru — 15 examples, zero inline links, core tier

**Source**: 2026-07-30 routine polish run (frontier 06698–06704; left untouched deliberately)

振り切る sits in the [P21](cleanup-backlog.md#priority-21-unlinked-自動詞他動詞-labels-and-particles-in-compound-verb-notes)
zero-link band with **15 examples and no `⟦…⟧` links anywhere**, and it is **core tier**, so its
examples are read by more learners than a general-tier entry's. Linking it from scratch is on the
order of 90 dictionary lookups — several times a normal frontier slot.

The polish run made the right call in skipping it rather than half-linking it (a half-linked entry
looks finished and stops attracting attention), but the consequence is that the frontier has now
moved past it and nothing will return to it on its own.

**Recommended**: a dedicated pass for this entry alone, or hold it until
[Tooling 49](tooling-backlog.md#49-read-only-inline-link-suggester-propose--never-write)
(the read-only link suggester) exists — this is precisely the entry that tool would pay for
itself on. Also worth checking while it is open: the entry is a compound verb, so the
`自動詞`/`他動詞` label and particle links that P21 was originally named for apply too.

## 00759 {飛|と}ぶ — only the two literal senses, none of the frequent extended ones

**Source**: 2026-07-31 routine polish run (priority lane)

The entry documents 'fly' and 'jump' and stops there. Missing, all common and all unmarked:

| Pattern | Sense |
|---|---|
| {帽子\|ぼうし}が飛ぶ | to be blown off |
| ページが飛ぶ / {順番\|じゅんばん}が飛ぶ | to be skipped |
| データが飛ぶ | to be lost (data) |
| {現場\|げんば}に飛ぶ | to rush off to |

The polish run also had to **rewrite two of the existing 'jump' examples**, which were wrong
rather than merely thin — 子供が飛んでいます reads as *flying*, not jumping, and the sense the
example was written to teach is 跳ぶ/跳ねる territory.

Adding four senses with examples and reworking the sense ordering is more than a polish slot
affords; this is a rewrite. Basic tier, so it is also high-traffic. Note that 飛ぶ/跳ぶ is a
[homograph pair](../topics/homographs.md) — whatever is added should say which spelling belongs
to which sense.

## 00711 かかる — missing 罠にかかる and 病気にかかる

**Source**: 2026-07-31 routine polish run

The entry glosses only "to take (time/money), to cost". But かかる is the standard verb in
{罠|わな}にかかる (to be caught in a trap) and {病気|びょうき}にかかる (to fall ill), and neither
is covered.

This is already costing other entries: 06716 まんまと has to inline-link 罠にかかる *to this
entry* regardless, so a reader following that link lands on "to cost" and learns nothing.

Either add the senses here, or split — the に-marked "be caught by / come down with" sense is
arguably a different verb from the "require (time, money)" one and is written 罹る in the medical
case. Related: [Tooling 52](tooling-backlog.md) already flags this entry's transitivity pair
(00711 かかる / 00854 かける) as having prose and `prominent_see_also` but no structured
`cross_references` link.

## 06718 かりかり — two obvious mimetic neighbours unlinked

**Source**: 2026-08-01 routine polish run

06718 かりかり links さくさく (05887) but not ぱりぱり (05259) or ばりばり (05720), which are the
nearest members of the same crunchy-texture mimetic set. Left this run to avoid widening the
run's neighbor edits past its frontier block. Small, and best done together with the rest of the
05xxx/067xx mimetic cluster rather than alone.

## The calendar family (00624–00672 and neighbours) — cross-references half-wired

**Source**: 2026-08-01 routine polish run

Before that run, essentially the whole day/month/date family carried **empty
`cross_references`** — 00624, 00625, 00634, 00635, 00653, 00665, 00667, 00672, 00631, 00636,
00640, 00642, 00646, 00657, 00662, 00668, 03877, with only 00621 and 00656 having any. The
series structure — Monday↔Tuesday, January↔February, 何月↔月 — lived entirely in prose notes,
so it was invisible to site navigation and to `check_semantic_clusters.py`.

The run wired up the entries it touched plus their direct neighbours. **Still needing the same
treatment**: 00631 (January), 00636 (December), 00640 (Tuesday), 00642 (Friday), 00646
(September), 00657 (February), 00662 (June), 00668 (April), 22086 (何月).

A second, related gap in the same family: several of these entries' notes are **entirely
kanji-etymology plus a set list, with no usage information at all** — no particle, no "on
Saturday", no frequency expressions (00621 土曜日 is the type specimen). Because the set is
formulaically similar, adding a USAGE section to each is an unusually well-bounded
`systemic-fix` batch: one template, ~17 entries, no per-entry judgment beyond the word itself.

**Resolved 2026-09-28** (routine systemic-fix, queue `crossref-calendar-family`): the nine listed entries now link
their series neighbours (八月 added on 九月, 土曜日 on 金曜日) and each has a USAGE section: に with months and
weekdays, に dropped in casual speech, は for what happens on a day in general, 〜ヶ月 for durations. 何月 has a
WATCH OUT for 何ヶ月. The other calendar entries (00621 土曜日 and the rest of the 00624–00672 family) still lack
the USAGE section; they were outside this item's ID list.

## The 00680–00760 calendar/time band: notes whose series lists are naked Japanese

**Source**: 2026-08-01 routine polish run (priority lane, 00687–00745).

Every entry the notes-priority lane surfaced in this band failed the *same* tier-1 requirement,
and it is not the one the notes scorer thinks it is measuring. Their notes carry a **series list**
— {先月|せんげつ}/{今月|こんげつ}/{来月|らいげつ}, the 毎- series, the 来- series — written as
naked `{漢字|かな}` with **no inline links at all**, while the same entries' example sentences are
fully linked. They are early basic-tier entries created before full note-link coverage became a
requirement.

The band 00680–00760 is dense with them (time words, counters, calendar vocabulary) and the
formulaic shape makes it a good bounded batch rather than one-at-a-time priority-lane work. Note
the overlap with two other filings on the same vocabulary: the closed-paradigm cross-reference gap
([Tooling 57](tooling-backlog.md#57-check_semantic_clusterspy-has-no-closed-paradigm-symmetry-rule))
and the weekday USAGE-section batch above. **All three are the same ~20 entries** and would be
cheaper as one pass than as three.

## Prohibitive sentence-final な has no entry and cannot be queued as a candidate

**Source**: 2026-08-01 routine polish run (06737).

The prohibitive な (⟦{言|い}うな⟧ — "don't say it") is a real gap: high-frequency, distinctly
learner-relevant, and absent from the dictionary. It cannot currently be added to the queue
because `manage_candidates.py` refuses the candidate — `09497_na` (attributive copula な) already
occupies the (surface, reading) key. It was marked `noentry` in 06737, which is the correct
local treatment.

This is [Tooling 41](tooling-backlog.md#41-manage_candidatespy-cannot-queue-a-homograph--the-duplicate-check-is-surface-reading-not-surface-reading-sense)
(sense-keyed duplicate checking) showing up on the *candidate* path rather than the entry path,
and it is the cleanest concrete example that item has: a genuine gap the tooling actively prevents
anyone from recording. Until it is fixed, the entry has to be created directly rather than via a
candidate.

## Checked and clear: the 義-family invented address forms

The same 2026-08-01 run corrected 06724/06725, which documented 「{義|ぎ}のお{母|かあ}さん」/
「{義|ぎ}のお{父|とう}さん」 — not standard Japanese — to 「{義理|ぎり}のお{母|かあ}さん」/
「{義理|ぎり}のお{父|とう}さん」, and flagged that other 義-family entries from the same creation
batch might carry the same invented form. **Measured 2026-08-02: zero remaining occurrences of
`{義|ぎ}の` anywhere in the corpus.** The concern is closed; recorded here so it is not
re-investigated a third time.

## 06742 告白: a removed collocation that may have had a real word behind it

**Source**: 2026-08-02 routine polish run (frontier 06739–06744).

The notes listed `{告白|こくはく}{記|き}` as a collocation. 告白記 is not a standard word, so the
run removed it rather than trying to repair it — the right call for a frontier pass that cannot
research each item. But the shape suggests a mistyped real compound: **告白文** (a written
confession/statement) and **告白録** (a confessional memoir, the usual translation of
*Confessions*) are both plausible intents, and 録 in particular is easy to lose. Worth one
second opinion; if either is right the collocation should come back with the correct kanji, and
if neither is, this note closes the question.

## 04477 大皿: inline link whose base label and target are different words

**Source**: 2026-08-02 routine polish run.

The entry carries `→得：07739_otoku` — the base form is labelled 得 but the target is the お得
entry. Either the label should be お得 (matching the target) or the target should be
`12563_toku` (matching the label); which one depends on what the example sentence actually says.
A concrete instance of the class
[Tooling 65](tooling-backlog.md#65-validatepy-accepts-an-inline-link-whose-base-form-contradicts-its-target)
proposes to catch at validation time, and one that `check_link_baseform.py` should already
surface today.

## 24314 等身: the headword may be a bound morpheme

**Source**: 2026-08-03 routine accuracy-review run (23908–24500 window).

等身 is effectively bound in modern Japanese — every natural example the reviewing run could
construct used 等身大 (life-size), not bare 等身. The run added an example containing the bare
headword so the entry is not self-contradictory, but flagged the real question for the curator:
**should the entry live at 等身大?**

This is a **headword change, so it is not Routine work** — the five-digit ID is part of the live
URL and the romaji is part of the filename, so moving the headword means either a new entry plus
a redirect-by-cross-reference, or an accepted URL change. Related in kind to the 29452 猿人 reading
correction (resolved 2026-06-26), but that one was caught before the entry had been indexed for
long; this one has been live since April.

## 07994 陳謝: off-vocabulary semantic tags

**Source**: 2026-08-02 routine polish run, which spotted `apology` and `official` in
`tags.semantic` while working a different range and correctly left them alone rather than reaching
outside its own range.

Both labels are outside `VALID_SEMANTIC`. This is an instance of
[Cleanup P20](cleanup-backlog-resolved.md#priority-20-out-of-taxonomy-semantic-tags-post-expansion-migration),
recorded here only so the ID is not lost — `apology` is a context-dependent label with no forced
rename (the drop-vs-migrate rule says drop it), while `official` most plausibly maps to `formal`
register rather than a semantic tag at all. It should be swept with the surrounding block rather
than fixed alone.

## 17662 格安SIM: a literal `\n` inside the notes field

**Source**: 2026-08-04 wiki harvest, measuring a 2026-08-03 polish run's warning that notes
rewritten programmatically can store `"\\n"` (backslash + n) where a newline was meant.

**Scope: exactly one entry in 30,187.** `17662_kakuyasushimu` has it in the COMMON COLLOCATIONS
block, one bullet in:

```
- {格安|かくやす}SIMに{乗|の}り{換|か}える: to switch to a budget SIM\n- {格安|かくやす}SIMを{契約|けいやく}する: …
```

The two collocation bullets therefore render as one run-on line with a visible `\n` between them.
The fix is a single character: replace the literal `\n` with a real newline. `validate.py` cannot
see it — a literal backslash-n is a valid JSON string — which is why it is filed as a permanent
cheap guard in [Tooling Backlog item 74](tooling-backlog.md#74-check_consistencypy-literal-n-stored-in-a-notes-field)
rather than as a sweep.

## 03654 豊か: an inline link with no correct target

**Source**: 2026-08-04 systemic-fix run (link-target-baseform batch 4), which stopped rather than
guess.

`03654_yutaka` example [3] uses `{採|と}れる` in the "to be harvested / to be gathered" sense but
links base 取れる to `00565_toru` (取る "to take"). The detector proposed `02376_toreru` (取れる
"to come off"). **Neither fits**: the harvest sense of 採れる is a third word that the dictionary
does not currently have an entry for. The honest resolutions are (a) rewrite the link to `noentry`
and add 採れる as a candidate, or (b) create the entry and link it — the pattern the 2026-08-03
harvest recorded for exactly this situation (see Tooling 59's update: *when the correct word has
no entry and the same-kanji entry would mislead, rewrite to `noentry` and add a candidate, do not
find a less-wrong target*). Left for the curator because 採れる may deserve its own entry.

## 30380 使いやすい: a cross-reference with no `target_id`

**Source**: 2026-08-04 routine polish run.

`30380_tsukaiyasui` carries a `cross_references` entry for 使いにくい with the `target_id` field
absent — `validate.py` reports it as a note rather than an error (the schema gap written up in
[Tooling 51](tooling-backlog-resolved.md)),
so it renders as an unlinked label.

Self-resolving: the run added 使いにくい to the candidate list, and the ref becomes valid the
moment that entry exists. Filed so that whoever creates 使いにくい knows to come back and fill in
the `target_id` — and as one more instance of the pattern that makes 51's "intentional
target-less ref" population hard to separate from the accidental one.

## 00486 年: no sense-1 example uses the headword on its own

**Source**: 2026-08-05 routine polish run (notes-priority lane).

`00486_toshi` 年 is a basic-tier entry, and its sense-1 examples (ex1–ex3) illustrate 今年, 去年
and 来年 — compounds that each have their own entry. The headword never appears standalone in a
sense-1 example, so the entry teaches its own compounds instead of itself.

The fix is one added example using 年 alone (年を取る is the obvious candidate, or a counting use:
三年前). Worth doing carefully because this is a basic-tier, high-traffic entry, and worth noting
as a shape: an entry whose examples are all *compounds containing* the headword is a defect the
example-count checks cannot see, and one that would be mechanically detectable for
single-character noun headwords.

## 26031 {格上|かくじょう} — an entry built on a reading that does not exist (curator, URL-changing)

**Source**: 2026-08-05 routine accuracy-review (25872–26188); already escalated by that run to
`reviews/needs_curator.txt`.

The headword reading is wrong in a way that cannot be patched in place. 格上 is **かくうえ**;
格上げ is **かくあげ**. This entry's ID encodes かくじょう, its gloss and all three examples are
actually 格上げ, and they carry the furigana かくじょうげ — a reading of a word that does not
exist. It also duplicates two entries that are already correct: **07405 格上 / かくうえ** and
**13122 格上げ / かくあげ**.

Every honest repair (fix the reading, or merge into 13122) changes the filename and therefore the
live URL, which CLAUDE.md reserves to the curator. Recorded here so the next reviewer that reaches
this range does not re-derive it. Note the shape for the ratchet pile: **a five-digit ID is a
promise about the reading**, and nothing currently checks that `id`'s romaji agrees with
`reading`.

## 04230_uchiakeru — an etymology note whose component gloss has no correct target

**Source**: 2026-08-05 routine polish.

The notes derive 打ち明ける from 打つ + 明ける and gloss the second component as "(to open)".
Neither existing entry supports that: **00563_akeru is 開ける** "to open", **21288_akeru is 明ける**
"to dawn; to end (a period)". The link currently points at 00563, which matches the English gloss
but the wrong kanji; pointing it at 21288 matches the kanji but contradicts the gloss the note
itself wrote.

The real issue is the note, not the link: in 打ち明ける the 明 component carries a "reveal / bring
into the open" sense that neither entry heads. Either rewrite the etymology to say so without
claiming it is the entry 明ける, or drop the component gloss. A curator call because it is a
content decision, not a link repair.

## 02918_toki ({時|とき}) & 10077_toki (とき) — near-duplicate entries for the same word

**Source**: 2026-08-05 routine systemic-fix (`check_link_baseform.py` batch).

Two entries for とき differing only in whether the headword is written in kanji. Consolidation
candidate for `prompts/consolidate_entries.md`, with the usual "keep the lower ID, redirect the
links" default.

Worth recording *how it surfaced*, because that is the more useful part: the pair is the sole
cause of the one remaining "ambiguous" finding in `check_link_baseform.py`
(05020_youtsuu's 持ち上げたとき). That finding is not a link error at all — it is this duplication
seen from the link side. **A detector's residual ambiguity bucket can be a symptom of a data
defect rather than a limit of the detector.**

## Missing hundreds: 二百 … 九百 (五百 has an entry, its eight siblings do not)

**Source**: 2026-08-05 routine polish (00780).

12738 covers 五百; 二百/三百/四百/六百/七百/八百/九百 have no entries, so 00780's SOUND CHANGES
list mixes one live link with eight `noentry` markers — which is exactly the shape that later gets
refiled as a stale-`noentry` finding ([P35](cleanup-backlog-resolved.md#priority-35-stale-noentry-inline-links--3797-markers-now-resolve-2887-mechanically)).
This is a **decision, not a task**: either the hundreds are in scope (in which case eight entries
close it permanently, and they are among the cheapest entries the project could create, since the
sound changes are the entire content) or they are out of scope, in which case the exclusion should
be written down somewhere the next run will find it. What should not happen is a third run
rediscovering the asymmetry. Related: [Cleanup P35](cleanup-backlog.md), and the number/date
cluster its 2026-08-03 update describes.

## Added 2026-08-07 (wiki harvest)

**01385 気持ち / 02485 気持ち — refiled.** Two entries, same headword, same gloss ("feeling,
mood"). This pair was first filed in the 2026-06-10 harvest and has now been reported again by a
2026-08-06 polish run, which means it survived two months and at least one
`find_merge_candidates.py` pass. It belongs with the `entry-pair-consolidation` queue item
rather than here — the item is a *decision* the curator has not made, not a task waiting for
someone to notice it. Adding **02586 巨大 / 25544 巨大な** to that item's list as well: it is the
same one-word-two-entries shape, and it is also the source of a
`check_link_baseform.py` false-positive class ([Tooling 83](tooling-backlog.md)).

**Fixed in the run that found them** (recorded so a future run does not refile them):

- **00897 店員** — the note linked 店長 to `07537_tenchou`, which is 転調 "modulation (in
  music)": a live link to the wrong word, not a missing one. Corrected to `noentry` and 店長
  added as a candidate. The class is now [Tooling 78](tooling-backlog.md) shape 1.
- **00445 開放的 / 02627 外交的な** — the adjectival suffix 〜的 linked to `03546_teki` 敵
  "enemy" instead of `09839_teki` 〜的. Repaired; the class is [Tooling 78](tooling-backlog.md)
  shape 2.
- **06809 下味** — sole `semantic: ["general"]`, retagged `["cooking","food"]`.
- **03654 豊か** — the 採れる link had sat deferred through two `systemic-fix` batches because
  two candidate targets (取る, `02376_toreru`) were compared against each other and neither fit.
  The answer was a *third* entry nobody had searched for: **20862 採る**. Worth keeping as a
  worked example — when both the declared target and the detector's proposal are wrong, the
  answer is usually a fourth entry rather than `noentry`.

## Added 2026-08-08 (wiki harvest)

### The five furigana wrappers whose reading does not match the wrapped kana

A 2026-08-07 accuracy-review run found `27447` carrying `{弟|おとうと}{さん|くん}` — ruby くん over
the kana さん, where the intended text was 弟くん — and proposed tightening
`check_furigana_format.py` to separate "kana wrapped with its own reading" (cosmetic) from
"kana wrapped with a *different* reading" (a real content error). **Measured: the second class
is 5 instances corpus-wide** (against 339 cosmetic), and 27447 is not among them because that
run fixed it. A five-item list is a fix-on-sight batch, not a detector — and the five are not
even one class:

| Entry | Instance | What it actually is |
|---|---|---|
| 23394 `二枚貝` | `{カキ\|がき}` | Oyster かき given the rendaku form がき, stranded from a compound |
| 28929 `苦悶` | `{に\|み}` | **A dropped kanji**: 苦悶に満ちた声 lost the 満 from `{満\|み}ちた` |
| 00961 `ここ` | `{どこ\|}` | Empty reading slot |
| 23799 `野宿` | `{キャンプ\|}` | Empty reading slot |
| 25376 `循環する` | `{うまく\|}` | Empty reading slot |

The proposed detector category would have **mislabelled the most serious one**: 28929 is not a
mis-wrapped kana at all but a kanji deletion that happens to leave a well-formed-looking
wrapper behind. Three of the remaining four are a third shape — `{X|}`, empty after the pipe —
which is the degenerate form the [P9 update of 2026-06-20](cleanup-backlog.md) flagged as an
open question about whether the detector sees it. It does not, and at scope 3 it does not need
to.

### 00823_wakai / 01525_wakai — 若い held by two entries

Both entries have headword `{若|わか}い`, reading わかい, and the gloss "young". Surfaced twice
independently by 2026-08-07 polish runs, both times via `word_id_lookup.json` returning two
identical-looking hits while linking a frontier entry. Note the pair is already implicated
elsewhere on this page's sibling analysis: `01525_wakai` is the entry
[Furigana Wrapper Anomalies](../topics/furigana-wrapper-anomalies.md) records as **missing its
i-adjective conjugation table** because `{若い|わかい}` over-wraps the okurigana and
`add_adjective_conjugations.py` cannot extract the stem. Whichever entry survives
consolidation, the surviving headword must be `{若|わか}い` or the conjugation table will still
not generate. Candidate for `consolidate_entries.md` / `resolve-duplicates`; add to the
`entry-pair-consolidation` queue item.

### 02005_nikui / 02458_nikui — にくい held by two entries

Same shape, found in the same run: both glossed "hard to ~, difficult to ~". Add to
`entry-pair-consolidation`.

### 30493 {百十番|ひゃくとおばん} — a figure-form headword written in kanji

Created by a 2026-08-07 new-entries run because `01393_keisatsu` referenced it as
`⟦{百十番|ひゃくとおばん}→百十番：noentry⟧`. The standard orthography is **110番**. The entry and the
inline link have to be revisited together — and the underlying question is the curator's, not
a polish run's: **does the dictionary admit figure-form headwords at all?** It bears directly
on the number+counter scope question already routed to the curator (C22795 三十人), because
both are asking when a numeral-containing string is entry-worthy and in what orthography.

## Added 2026-08-08 (wiki harvest, run 2)

**28655 `{高層建|こうそうだ}て` — two model passes read the headword differently, and the entry
now hedges.** An accuracy-review run got directly contradictory readings from two passes: the
construction *style* versus the *building itself*. The gloss was rewritten to cover both and the
entry escalated to `reviews/needs_curator.txt`. Recorded here as well because the hedge is a
holding action, not a resolution — the headword segmentation itself
(`{高層建|こうそうだ}て` for 高層建て) is the thing to check first, since a wrapper spanning
高層建 as a unit is unusual and may be what confused both passes.

**The proper-noun scope question now has corpus evidence against the standing policy — third
filing.** A curator note holds that "the dictionary holds no person or place names", and
new-entries runs use it to reject candidates. The 2026-08-08 accuracy-review found the corpus
disagrees: **28138 {横浜|よこはま}, 28139 {札幌|さっぽろ}, 28144 オーストラリア,
28145 {青森県|あおもりけん}, 28283 イギリス, 28300 {中国|ちゅうごく}** are all live entries, and
all six carried off-vocabulary `place-name`/`country` tags (migrated to `geography` in-run).
Place names are therefore *in* the dictionary in practice while the policy says they are not.
Two candidates are blocked on this and have been re-picked by successive runs: **C22806 夏目漱石**
(personal name) and **C22820 成田**. The policy and the corpus need to be reconciled in one
direction or the other; until then every new-entries run re-litigates it. **C22851 画期** is a
separate and easier call — a bound morpheme occurring only in 画期的, which already exists as
06826, so it should simply be dropped from the candidate list.

**06830 {劇的|げきてき} — fixed in-run, but check its siblings.** The entry carried
`domain: ["medical"]` although only one of its four examples is medical and the word is
general-register; the tag was dropped. The shape is single-example contamination, identical to
the P11 semantic drift, and `〜的` adjectives are a plausible cohort for it — they take their
examples from whatever field the base noun suggests. See
[Cleanup Backlog → Updates 2026-08-08 run 2](cleanup-backlog.md#updates-2026-08-08-wiki-harvest-run-2)
for the corpus-wide `domain` measurement this belongs to.

## 2026-08-09 (wiki harvest)

**04262 {擦|こす}る — `vocabulary_tier: basic` is almost certainly a mislabel.** 擦る (to rub,
to scrub) is not plausibly a member of the closed ~800-word basic tier. The tier lists are
closed and must not be edited casually, so this is a **tier-audit item, not a polish fix**: it
belongs in the next `audit_vocabulary_tiers.md` pass, which produces a report rather than
changing entries. Flagged by the 2026-08-09 polish run, which correctly left it alone.

**02992 {色|いろ}んな — the POS is wrong in a way the schema has no slot for.** The entry's
`part_of_speech` is "adjectival noun" and its `pos` tags were `adjective-na` + `noun`, but
色んな is a **連体詞** (pre-nominal adjectival): it modifies nouns directly and cannot be a
predicate. *The entry's own notes say so.* The 2026-08-09 polish run removed the `noun` tag,
which is unambiguous, and correctly stopped there — the remaining question is whether the
project should have a 連体詞 category at all, which is a curator call with dictionary-wide
consequences (こんな/そんな/あんな/大きな/小さな and the ある/あらゆる set are the same class).
Until then `adjective-na` is a compromise that mislabels the predicate behaviour of every member.

**00806 {両親|りょうしん} — fixed in-run, and it names a class.** The entry was tagged
`formality: formal` + `politeness: honorific`; the honorific form is ご両親, while 両親 itself
is the plain word. The 2026-08-09 polish run fixed it and suggested other family terms may
carry the same drift. **Measured**: 16 noun entries are tagged honorific/humble without an
お/ご prefix and without a gloss that says so —
`03189_riyousha` 利用者 "user, customer" (honorific), `01454_sonkei` 尊敬 "respect, esteem"
(honorific), `04142_kenson` 謙遜 "modesty" (humble), `07430_haiguusha` 配偶者 "spouse" (humble),
`03147_busata` 無沙汰, `04987_chazuke` 茶漬け, `07059_haikanryou` 拝観料, `15316_futoku` 不徳,
`27410_kouhai` 高配, `27411_hikitate` 引き立て, `00987_shujin` 主人, `01902_ousama` 王様,
`02853_okusan` 奥さん, `03597_fujin` 夫人, `14566_heika` 陛下, `23324_sunshi` 寸志.

The list is **not** a fix list — several are correct (陛下, 閣下, 寸志, 高配 and 引き立て are
genuinely deferential in use). The four at the top are the 両親 error repeated: a word whose
*meaning* is deference tagged as a word whose *use* is deferential. Needs per-entry judgment;
sizing and rationale in
[Cleanup Backlog → Updates 2026-08-09](cleanup-backlog.md#updates-2026-08-09-wiki-harvest).

**06844 {切|き}り{崩|くず}す — parked deliberately, and the next polish run should expect it.**
15 examples and a full notes block with **zero** inline-link coverage, too large to link inside
one polish run's budget alongside other entries. The 2026-08-09 run left the frontier cursor at
06844 so the next `polish` run can spend most of its frontier budget on this single entry. The
entry's *content* is good (3 senses, well distributed) — this is a linking cost, not a quality
problem. It is also a member of [Cleanup P50](cleanup-backlog-resolved.md#priority-50-zero-links-anywhere-behind-the-frontier-55-entries--the-other-half-of-p46).

**Proper-noun scope — fourth filing, now with a fresh candidate.** C22806 夏目漱石 was captured
again by the 2026-08-09 polish run ("seen in entry 06801") and left in the candidate list
pending the curator's decision. Nothing new to add to the argument above; recording the repeat
because the re-capture rate is itself the point — every polishing run that meets a proper noun
in an example will keep filing one until the policy and the corpus agree.

## Added 2026-08-10 (wiki harvest)

**01328 {内|うち} — two examples use the entry against its own advice.** ex13
「{建物|たてもの}の{内|うち}は{涼|すず}しかったです」 and ex17
「{箱|はこ}の{内|うち}に{何|なに}が{入|はい}っていますか」 both use 内 for a concrete physical
interior, where natural Japanese takes ⟦{中|なか}⟧ — and the entry's **own notes say so**
("for physical interiors, 中 is more common"). An example that a learner would be marked wrong
for imitating, sitting under a note explaining why. Fix: replace both with sense-1 uses —
abstract or bounded-set interiors such as {心|こころ}の{内|うち} or {予算|よさん}の{内|うち} —
with full inline-link coverage on the replacements. Needs a small rewrite rather than a tweak,
which is why it is here rather than fixed in passing.

**The conflict/dispute cluster — three entries left deliberately for one decision.** 05758 紛争
was tagged `action` and was corrected to `society`/`politics` in the 2026-08-10 polish run. Its
neighbours are no better: **01450 戦争** `action`, **04500 対立** `general`, **09992 争い**
`general`. `action` on an abstract noun is exactly the semantic-mismatch failure
`build/check_tag_drift.py` detects, and sole `general` is its sole-general check, so the whole
cluster is already visible to existing instruments. They were left for a systemic-fix pass so
the four get **one consistent decision** rather than four independent guesses months apart —
which is the right instinct and worth generalising: near-synonym clusters should be retagged
together or not at all.

**Transitive/intransitive leakage in the 06850s compound-verb block.** 06853 {焼|や}き{付|つ}ける
had its ex1 written with the *intransitive* 焼き付いている under a transitive headword; the
2026-08-10 polish run rewrote it and added the missing `pair` link to 26882 焼き付く in both
directions. The block is full of transitive/intransitive compound pairs created in the same
batch, so the same leak plausibly sits in its neighbours. **Targeted check**: examples whose
verb form does not match the headword's transitivity — mechanically approximable by looking for
自動詞-shaped inflections (〜が … 〜ている with no を) in entries tagged transitive, then verifying
per entry.

**Sole-`general` on obviously-specific words — the curator question behind a recurring reject.**
The standing §A policy rejects "sole `general` → specific tag" flags, and this window rejected
40 of them (27% of all tag-flag volume, the third consecutive window at roughly that share). The
policy is defensible, but the examples make the opposite case honestly: {湿疹|しっしん} (eczema)
and {音符|おんぷ} (musical note) carry sole `general` when `medicine` and `music` are sitting
right there in the vocabulary. Either the reviewer is wrong 40 times a sweep, or these entries
should be retagged and the policy narrowed to genuinely-unclassifiable words. Recorded here as
an entry-level question with a concrete two-entry starting sample; the tooling consequence is
[Tooling 95](tooling-backlog.md).

**Proper-noun scope — fifth filing.** C22806 夏目漱石 was re-captured by the 2026-08-10
new-entries run and skipped again, with the reasoning restated independently: the dictionary has
place names (東京, 富士山, 大阪) and award names (芥川賞) but no person names, so admitting an
author name is a scope decision rather than an entry decision. Nothing new in the argument. The
re-filing rate is now roughly one per two days.

## Added 2026-08-11 (wiki harvest)

**Proper-noun scope — RESOLVED, and the thread closes.** The curator ruled on 2026-08-11 that
proper nouns are in scope (place / person / organization / work / event / brand names, with
collocationally and semantically rich ones prioritized), tagged `proper-noun` plus a type tag,
as ordinary entries under the existing schema. **C22806 夏目漱石 no longer needs a ruling** and
can be created by any `new-entries` run that reaches it. This was the sixth filing of the same
question across five sessions; see [open issues](../project/open-issues.md#proper-names-and-encyclopedic-entries)
and [vocabulary tiers](../project/vocabulary-tiers.md) for the decision as recorded.

**03515 {日光|にっこう} — add the place sense (Nikko).** The entry covers only "sunlight". The
place name cannot be routed through the candidate queue at all, because
`check_duplicate.py` sees an exact word+reading match against this entry and rejects it. With
proper nouns now in scope, the fix is a **second sense on the existing entry** rather than a
second entry: sunlight (common noun) + Nikko, the city in Tochigi (proper noun), with
`proper-noun` + `place-name` on the sense's tags and examples showing the usual collocations
(日光に行く, 日光東照宮). Worth doing during polish rather than as a special task; it is the
template case for every future proper-noun/common-noun homograph collision.

**09497_na needs a prohibitive sense — or the duplicate checker needs a way to say "same
surface, different word".** The sentence-final prohibitive な (「{言|い}うな」 "don't say") has
no entry and, as things stand, **cannot be given one**:
`manage_candidates.py check "な" "な"` reports an exact duplicate against 09497_na, the
na-adjective attributive copula, which occupies the same surface and the same reading while
being an entirely different morpheme. The practical consequence is that every prohibitive な in
an example has to be marked `noentry` with no candidate trail behind it — a defect that is
invisible because the marker looks like an ordinary not-yet-created word. Seen in 01674.

Two possible fixes, and they are not equivalent: add a second sense to 09497_na (cheap,
slightly dishonest — these are unrelated morphemes that a learner should not see grouped), or
create a separate entry and give `check_duplicate.py` an override for genuine homographs
(correct, and needed anyway — 日光 above is the same problem wearing different clothes). The
second is the better investment because the class is now known to have at least two members and
the proper-noun decision guarantees more.

## Added 2026-08-13 (wiki harvest)

### 08989 車席 — probably not a word

The 2026-08-12 accuracy-review's reviewer flagged this headword **five times** as not a real
Japanese word, and the entry undermines itself: its own notes give 助手席 and 後部座席 as the
ordinary terms, while its examples invent 助手車席 and 後部車席 to use the headword. The run
escalated rather than deleting, correctly — deletion retires a live URL — and it is in
`reviews/needs_curator.txt`. **This needs a curator decision, not another run's opinion**; the
evidence is unlikely to get better with a fourth reading.

### 08985 日日 — wrong orthography for ひにち

The headword is 日日 with reading ひにち. The ordinary modern spelling is 日にち; 日日 normally
reads ひび ("day after day"). The 2026-08-12 accuracy-review tightened the gloss and left the
orthography alone, on the reasoning that changing a headword deserves the same care as a
deletion. Filed rather than fixed for the same reason.

### 17576_suriyoru — rare orthography as the headword

The entry heads with {摺|す}り{寄|よ}る. 擦り寄る is the far more common modern spelling, and the
entry's KANJI NOTE mentions the hiragana form but not this variant. Found by the 2026-08-13
new-entries run when 擦り寄る arrived as a candidate and duplicate-checking reported only
"homophones exist" (see Tooling 112). Headword/variant review.

### 06899 顔を出す — the top-level gloss covers only sense 1

The entry has two senses, the second ("to peek out", of the sun or a landmark) carrying three
examples, but the top-level `gloss` advertises only sense 1. The `definitions` list both. The
2026-08-12 polish run left it, noting that the convention for two-sense idioms — does the
top-level gloss summarise all senses or lead with the dominant one? — is worth a ruling before
entries start being edited toward one answer. **This is a convention question first and an entry
fix second**; if the ruling is "summarise all senses", it becomes a sweep rather than a
follow-up.

### 00743 音 — kept at sole-`general` for want of a tag

A 2026-08-13 polish run left 音's semantic tag as `general` because `VALID_SEMANTIC` has no
sound or perception tag. Same for 物音 (03633), 騒音 (03315), 足音 (02991). Revisit if the
curator adds one — see the ruling request in
[Cleanup Backlog](cleanup-backlog.md#updates-2026-08-13-wiki-harvest).

## Added 2026-08-12 (wiki harvest)

### 28358_buri — the manner/style sense belongs in the existing entry, not a new one

The 2026-08-12 new-entries run reached candidate C23011 (ぶり, "suffix: manner or style of doing
something", as in {仕事|しごと}ぶり) and correctly declined to create it: `28358_buri` already
holds the headword 〜ぶり, but covers only the time-interval sense ("for the first time in
[period]"). The manner/style sense is a second sense of the same suffix, so it belongs in 28358.
C23011 was left in the candidate queue, which means the next new-entries run will meet the same
decision unless the entry is extended first — the queue has no way to say "this word exists but
one of its senses does not."

That gap is worth noting beyond this row: it is the same shape as the 03515 日光 follow-up filed
2026-08-11 (add the Nikko sense to the existing entry rather than create a second one). Two
instances now of a candidate that is *real*, *not a duplicate entry*, and *not creatable* —
`check_duplicate.py` reports the headword as taken, which is true and not the relevant fact.

### 06886 haragatatsu — malformed derived form, and the spot-check it asks for

The entry's notes gave the adjective form as 腹が立たしい, which is not a word; corrected to
腹立たしい (21455) by the 2026-08-12 polish run. The run asked for a spot-check of sibling idiom
entries for similarly malformed derived forms. Not measured this harvest — the check needs to
read each entry's notes prose to find claimed derived forms, which no existing detector does, and
the natural moment for it is the frontier lane's pass over 06896–06980 (the
`inline-link-block-06800-07100` queue item; the "P56" in the original filing was a forward
reference to an item that was never created — P56 is now the idiom/body-part cross-reference
gap), which is
the same creation cohort and is about to be read entry-by-entry anyway.

### 00823_wakai / 01525_wakai — second filing of the same duplicate

Re-filed by the 2026-08-12 polish run: both entries are 若い / わかい, i-adjective, glossed
"young" (one basic tier, one core), and 01525's headword carries a malformed wrapper
`{若い|わかい}` where it should be `{若|わか}い`. This is already on this page under
"Added 2026-08-08", where it was filed with the same two facts.

Recording the re-filing rather than merging it silently, because the cost is now measurable: a
duplicate that a polish run meets in the priority lane will be re-reported every time the lane
reaches it, and each report costs a run's attention plus a harvest's. Consolidations need an
owner — they are explicitly out of scope for polish sessions (`consolidate-entries` is a
separate task), so a polish run can only ever file them. Three consolidation follow-ups are now
open on this page (悪口, 中火, 若い) plus 02005/02458 にくい.

### Era names (平安時代, 鎌倉時代, 室町時代, 大正時代) — filed as `event-name` for want of a fit

The 2026-08-11 candidates run found no clean category in the find-candidates proper-noun scheme
for historical periods — "neither place, person, organization, work, nor really `event`" — and
filed them as `event-name`.

Checked against `VALID_SEMANTIC`: `event-name`, `time-period`, `history`, and `proper-noun` are
all in the list. So the vocabulary already contains a better fit than the one the run settled
for, and no new tag is needed: **`time-period` + `proper-noun`**, optionally with `history`, says
what an era name is — a named span of time — where `event-name` says it is a happening, which a
250-year period is not. A ruling has to come from the `find-candidates` skill, which this session
cannot edit; recorded here and routed to the curator. Worth settling before the next candidates
run, since that run's own measurement puts proper nouns at ~80% survival against ~10–28% for
common vocabulary, so era names will keep arriving.

## Added 2026-08-14 (wiki harvest)

### 01420_shiawase / 02368_shiawase — fifth open consolidation

Both entries are 幸せ / しあわせ. 01420 is `{幸せ|しあわせ}` (noun, 3 examples); 02368 is
`{幸|しあわ}せ` (noun and na-adjective, 6 examples) and is the fuller, better-formatted one — its
headword also uses the correct wrapper, splitting the okurigana out of the ruby span. The
2026-08-13 polish run judged it a clear merge with 02368 as the keeper.

Filed rather than done, for the reason recorded under the 若い re-filing above: polish runs can
only file consolidations. This makes **five open on this page** (悪口, 中火, 若い, にくい, 幸せ),
which is now a large enough set to be worth one `consolidate_entries.md` session rather than five
future re-discoveries. It is also a second instance of the malformed-headword-wrapper signal
(`{若い|わかい}`, `{幸せ|しあわせ}`) appearing on the *worse* member of a duplicate pair — plausibly
because both members came from different creation eras, which would make the wrapper style a
cheap tiebreaker when deciding which entry to keep.

### 03605 武器 — example 2 uses a non-word

Example 2 reads 「核武器の廃絶を訴える」. 核武器 is not idiomatic Japanese; the standard term is
核兵器. The 2026-08-13 polish run left it as out of scope for an inline-link sweep and flagged
that the fix is a *replacement*, not a patch: the example has to keep containing the headword
武器, and 核兵器 does not contain it. So the example needs rewriting around a different
collocation (武器を捨てる, 武器を手に取る) rather than a one-word substitution.

### 03459 図書 — 図書カード is glossed as "library card"

The notes gloss 図書カード as "library card". A 図書カード is normally a **prepaid book gift
card**; a borrower's card is 図書館カード or 貸出カード. Reported by the 2026-08-13 polish run and
left for the curator to confirm, since it is a factual claim about Japanese usage rather than a
formatting fix. If confirmed, check the sibling entries in the same notes block for the same
conflation.

### 02206 草 — entry-level `style: ["slang"]` for one documented sense

草 carries `style: ["slang"]` for the whole entry because its notes document the internet-slang
"w / lol" usage. The word itself is an ordinary noun (grass). The polish run left it and asked
the right question: **does `style` describe the headword or any documented sense?** Neither the
schema nor the skills say. This is a convention ruling first — the same shape as the 06899
gloss-scope question above — and if the answer is "the headword", it is a detector-friendly
sweep (entries whose marked style is asserted only inside one sense's notes).

### 04095 足跡 — no in-list tag covers "physical trace or mark"

The 2026-08-14 polish run stripped 足跡's incorrect `formality: formal` + `style: literary` and
was left with sole-`general`, because `VALID_SEMANTIC` has no category for a physical trace or
mark. Third taxonomy gap of this kind after place/location (now resolved to `geography`) and
sound/perception (still open). Small — but like 音, it will re-surface in the sole-`general`
detector on every sweep and no sweep can fix it. Revisit if the curator rules on the tag
vocabulary.

## Filed 2026-08-15 (wiki harvest)

### 20837 さする — a godan verb carrying a サ変 conjugation table

Tagged `verb-godan`, which is correct (擦る "to rub, stroke" is a godan verb), but its
`conjugation` block is `type: "suru"` and every row follows 察する: さします, さした, さしよう,
さすれば, さできる. The correct forms are さすります, さすった, さすろう, さすれば, さすれる.
**The whole table on the live page is wrong**, not one row. Found by the `conjugation.type`
vs POS check proposed as [Tooling 120](tooling-backlog.md); it appears in Cleanup P59's list only
because its headword happens to end in する, and it should be fixed by hand rather than swept
with that batch. Highest-value single-entry fix in this harvest.

### 23394 二枚貝 — `{カキ|がき}` should be かき

Oyster (カキ) is given the reading がき inside a furigana wrapper it should not have at all. The
wrapper is Cleanup P60's mechanical class; the reading error is not, and no furigana instrument
could have found it, because they all key on kanji. Fix the reading and drop the wrapper.

### 10166 寿司屋 — notes are bare Japanese throughout

Notes carry 回転寿司, 高級寿司屋, 立ち食い寿司, 板前, 魚屋/花屋/肉屋 with no inline links. The
2026-08-14 polish run touched it only to add a back-link. Needs a full linking pass. Note that
this entry sits **above** the comprehensive frontier (06936), so the lane will not reach it —
this is the below/above-frontier distinction from
[Inline Link Integrity](../topics/inline-link-integrity.md) in its individual form.

### 10951 ショート — ショートケーキ is not a sense of ショート

The entry carries ショートケーキ as an example, but ショートケーキ is a separate compound whose
meaning ("shortcake") is not covered by either of ショート's senses (short / shortstop /
short-circuit). Example-and-sense restructuring, out of scope for the run that found it.

### 04946, 04951 — check for the 04945 かば note shape

The 2026-08-14 polish run rewrote 04945 かば, whose notes were English zoology trivia
(breath-holding time, running speed) with no learner value, around writing conventions, the 頭
counter, and collocations. It flagged 04946 and 04951 as likely siblings from the same creation
batch. Both sit **behind** the frontier, so nothing will revisit them automatically.

### The January 2026 core-noun note-shape batch

Six entries seen in one run (04946, 04951, 04988, 04991, 04994, 04999) use ad-hoc note section
labels ("Components:", "Types:", "Related:") instead of the UPPERCASE headers the note-quality
scorer expects, and none has a collocations section. They score a uniform **75**, which is why
they cluster on the notes priority list, and restructuring lifts them to **94–97**. The run
proposed a detector — "noun entry, no uppercase header, no collocations section" — which would
find the rest of the batch cheaply and is a better route than meeting them one at a time on the
priority lane. Recorded here rather than as a tooling item because the scorer already computes
everything needed; the query is a filter over `build/score_note_quality.py` output.

### 06920, 16105 — check the ていうか / というか / つーか cluster for stacked contractions

The 2026-08-15 polish run found 06941 つーか carrying the example
`難しいっていうか、つーか無理だよ`, which stacks っていうか and つーか in one clause — not natural
Japanese, since the two are the same word at different contraction levels. It rewrote that
example to `難しい、つーか無理だよ` and flagged the two sibling entries in the cluster as likely to
carry the same shape. Both are quick to check: read each example for two members of the cluster
in one clause.

### 06946 をもって — `三月末` is marked `noentry` and probably should stay that way

The example `{三月末|さんがつまつ}をもって…` links 三月末 as `noentry`. The 2026-08-15 polish run
judged it compositional (三月 + 末) and not headword-worthy, so it filed no candidate. Recorded
here only so the decision is visible: if a later run disagrees, the marker is in place and the
entry is the one to revisit.


## Added 2026-08-16 (wiki harvest of the 2026-08-15/16 runs)

All four were verified as still-unfixed at harvest time; entries that their filing run had
already repaired (12305 官邸's swapped translations, 06965 不協和音's dangling cross-reference)
are deliberately not listed.

- **03647 {優勝|ゆうしょう}** — semantic tags `food` and `leisure`. `food` on "winning a
  championship" is a plain error, not a narrowness nit. Noticed by the 2026-08-15
  accuracy-review run while checking house precedent for 勝利, outside its range.
  **Verified still present 2026-08-16** (entry unmodified since 2026-08-08). `leisure` is
  defensible for sport; `food` should simply go.
- **05212 {忍耐|にんたい}** — carries the off-vocabulary semantic tags `endurance` and
  `psychology`, neither in `VALID_SEMANTIC`. **Verified still present 2026-08-16.** Noticed by
  the 2026-08-16 accuracy-review run while checking how the dictionary tags endurance verbs for
  12087 耐える. Worth noting that the same lexical family disagrees with itself:
  19989 忍耐力 carries `character` and 15589 忍耐強い carries `descriptive`, so this is also an
  instance of the lexical-family incoherence item.
- **04651 {関節痛|かんせつつう}** — `{痛|いたみ}` in the notes; correct form `{痛|いた}み`.
  **Verified still present 2026-08-16**, and verified invisible to
  `check_furigana_format.py` (Tooling 130). The entry's tags were repaired on 2026-08-16 by the
  run that filed this, but the wrapper was not. Head of the P64 class.
- **04165 {先程|さきほど}** — no note about the very common kana-kanji variant 先ほど. A
  candidate for 先ほど was queued as a separate word and removed as a stale duplicate; an
  orthography line here would stop it being re-proposed. (Low priority, but it is the cheap fix
  that closes a recurring candidate-queue loop.)

## Added 2026-08-21 (wiki harvest of the 2026-08-16/17/20 runs)

Verified as still-unfixed at harvest time. Three items the harvest expected to file were
**dropped because their filing run had already repaired them**: the stale `noentry` links in
01107 欲しい (`⟦～たい⟧`), 06983 組み込む (`⟦{込|こ}む⟧`), and 01384 君 (`⟦あんた⟧`) are all gone
from those files, which were modified on 2026-08-20.

- **06970 つまずく** — carries `domain: ["business"]`, which fits only the figurative "hit a
  snag" sense, not the literal "to stumble; to trip" that leads the gloss. **Verified still
  present 2026-08-21.** Straight removal of the domain tag, or a split if the figurative sense
  is worth keeping tagged.

  The filing run suspected a class ("several movement verbs in this range may have the same
  over-broad domain tag inherited from their creation batch"). **Measured and refuted**: the
  whole dictionary contains four entries carrying both `movement` and `business`, and the other
  three — 13067 来店, 17274 お見えになる, 26986 出張する — are legitimately business-domain.
  06970 is the only member.

- **Transitive verbs whose gloss opens "to be …"** — 13 entries dictionary-wide, filed as one
  small class from the 2026-08-16 accuracy-review run's `[entry]` note that such glosses read as
  intransitive to learners. Measured this harvest (`transitivity: transitive` and gloss starting
  `to be `):

  | ID | Headword | Gloss |
  |---|---|---|
  | 02042 | {悲\|かな}しむ | to be sad, to grieve, to mourn |
  | 02469 | {具\|そな}える | to be equipped with, to possess |
  | 05685 | {受\|う}け{持\|も}つ | to be in charge of; to take charge |
  | 07574 | {怖\|こわ}がる | to be afraid of; to fear |
  | 07701 | {踏\|ふ}まえる | to be based on; to take into account; to consider |
  | 09771 | {気\|き}をつける | to be careful, to pay attention |
  | 12797 | {授\|さず}かる | to be granted, to be blessed with |
  | 16360 | {勘繰\|かんぐ}る | to be suspicious of; to read too much into |
  | 17465 | {確信\|かくしん}する | to be convinced; to be certain; to have confidence |
  | 17974 | {意識\|いしき}する | to be conscious of; to be aware of |
  | 18731 | {謹\|つつし}む | to be respectful; to humbly do |
  | 19530 | {愛想\|あいそ}を{尽\|つ}かす | to be fed up with; to lose patience with |
  | 27011 | {楽観\|らっかん}する | to be optimistic |

  **This is a review, not a sweep.** Several are correct as written — English simply has no
  transitive verb for 悲しむ or 怖がる, and "to be convinced" is the natural gloss for 確信する.
  The ones worth fixing are those where a transitive English gloss exists and was passed over:
  02469 具える ("to be equipped with" → "to be equipped with; to have (a facility, feature)"),
  05685 受け持つ ("to be in charge of" → "to take charge of; to be responsible for" — the entry
  already offers the transitive alternative second), and 07701 踏まえる ("to be based on" → "to
  base (something) on; to take into account", where the passive gloss actively inverts the
  direction: 踏まえる is what the *speaker* does to the evidence).

  Worth doing as one small polish batch, with the note that adding a transitive alternative
  alongside the existing gloss is usually better than replacing it.

## Added 2026-08-23 (wiki harvest of the 2026-08-21/22 runs)

Each verified still-unfixed at harvest time.

### 30385 {間|ま}に{合|あ}わせる — no `transitivity` tag, on the transitive half of a linked pair

`tags.transitivity` is absent, while the entry carries an explicit `pair` cross-reference to
**01142 {間|ま}に{合|あ}う**, which *is* tagged `intransitive`. The pair link states the answer the
missing field should hold, so this needs no semantic judgment at all — it is a one-field
backfill, and the kind of case
[Tooling 39](tooling-backlog.md) argues should be a free consistency check rather than a
follow-up. Filed by the 2026-08-21 polish run under the no-neighbour-polishing rule.

### 12735 {突|つ}く — the example uses kanji its own notes say to avoid, for a sense it does not have

The entry's two senses are "to poke, to thrust, to stab" and "to prop, to lean on". Its
**example sentence reads `{嘘|うそ}を{突|つ}く。` ("to tell a lie")**, which neither sense covers.

The 2026-08-22 run filed this as needing "a third sense, a kana rewrite of the example, or
removal". Reading the entry narrows it: the notes **already handle the lexical problem** — they
say "{嘘|うそ}をつく is a fixed expression. Often written in kana only", list it under COMMON
EXPRESSIONS beside 肘をつく / 杖をつく / 溜め息をつく, and carry a NOTE that many of these are
written in kana rather than with 突. So the entry knows what it is doing everywhere except in
the example, which writes the kanji form the notes warn against, for a meaning the sense list
does not offer.

**Recommended fix**: rewrite the example to kana (嘘をつく) or replace it with one of the senses
the entry actually documents (肘をつく, 杖をつく). Adding a third sense is not needed — the
expression is already documented as an expression. No new sense, no deletion.

### Four katakana nouns tagged `formality: "formal"`

The residue of the [refuted formality detector](cleanup-backlog-resolved.md#refuted-a-formality-formal-detector-for-everyday-concrete-nouns):
restricting "everyday concrete noun tagged `formal`" to pure-katakana headwords leaves exactly
four entries dictionary-wide, and three are wrong on sight.

- **05081 バイク** (core, `transportation`) — a motorbike is not a formal word. Clearly `neutral`.
- **06960 デバイス** (`electronics`) — technical, not formal. Also a member of
  [P50](cleanup-backlog.md#p50-is-growing-and-its-members-were-visited-not-skipped--57-from-54)
  (zero inline links behind the frontier) and still carrying its 2026-01-19 creation-cleanup
  `modified` date.
- **08988 オペレーティングシステム** (`electronics`) — same reading; technical register, not formal.
- **03855 タイトル** — a bonus find rather than a formality case. Its semantic tags read
  **`communication`, `food`, `leisure`, `tool`**, which is a textbook
  [P11](cleanup-backlog.md#priority-11-batch-creation-semantic-tag-transportation-misapplied) example-topic contamination: four unrelated domains
  harvested from four example sentences. The formality tag is the smaller of its two problems.

Four entries, one field each (three of them), plus one tag-set rewrite. Worth one small batch.

## Added 2026-08-27 (wiki harvest of the 2026-08-24/26 runs)

### 07015 {敷|し}き{布団|ぶとん} and 16878 {敷布団|しきぶとん} — the same word, twice

Two orthographies of one word ({敷|し}き{布団|ぶとん} against {敷布団|しきぶとん}), both `general`
tier, both with three examples. Filed by the 2026-08-24 polish run as a
`prompts/consolidate_entries.md` case.

The run also fixed a symptom while it was there: **07014 listed 16878 as an `antonym`**, which is
plainly wrong for a spelling variant, and was corrected to `contrast`. That correction papers over
the duplication rather than resolving it — the merge is what fixes it. Direction should be settled
the way the 気持ち pair was, by inbound-link count, before either entry is touched.

### P19's detector is defeated by headwords that are substrings of other words

The 2026-08-24 polish run found **00126 {人事|じんじ}** carrying a second sense ("other people's
affairs") whose three examples all contained **{他人事|ひとごと}** and never the headword — and
他人事 already has its own entry, **09570**. The run removed sense 2 and its examples, kept the
reading trap as a note, and cross-linked the two entries. It then recommended running
`check_example_headword.py` (P19) over the whole dictionary rather than waiting for the polish
frontier, on the grounds that a sense whose examples never contain its headword is almost always
two words merged.

Both halves are worth recording, and the second half needs a caveat:

- **The dictionary-wide run is cheap and the population is small**: `--summary` reports
  **39 suspect examples in 16 noun entries** (22 headword-absent, 17 reading-only). That is a
  finishable batch, not a sweep — worth doing in one `systemic-fix` pass.
- **But the detector could never have found 00126.** `classify_entry` tests
  `if headword in jp: continue` — plain substring containment — and 人事 *is* a substring of
  他人事. Every case of this shape (a headword that is a substring of the compound its examples
  actually illustrate) passes clean. That is the same class as the entries the check is for, so
  the 16 it reports are a lower bound, and the substring exemption is the interesting half of
  the gap.

### 07010 {栓抜|せんぬ}き — fixed in flight, recorded for the pattern

The entry gave 「髪抜き」 as "tweezers". The word is **{毛抜|けぬ}き**; 髪抜き is not a word. The
2026-08-24 run corrected it and added 毛抜き as a candidate. No action needed — filed because an
invented compound sitting inside a correct entry is a failure mode no current detector covers.

## Filed 2026-08-31 (wiki harvest)

### 28575 {式|しき} — the productive suffix sense is missing

The entry is glossed only "formula; expression; equation; ceremony" and does not cover the
suffix use that names a type or mechanism: スプレー{式|しき} "spray type", {置|お}き{型|がた} vs
〜{式|しき}. Two household-product entries in the 07000 block (07036, 07037) had to mark their
式 uses `noentry` rather than link them to a gloss that does not match, so this is costing live
links, not just coverage. Add the suffix sense to 28575.

### 00529 {遠|とお}い — an invented idiom, fixed, and the class it belongs to

The entry's FORMS/EXPRESSIONS block gave `{目|め}が{遠|とお}い` as "farsighted; hard of hearing".
The real idiom is `{耳|みみ}が{遠|とお}い` (hard of hearing); 目が遠い is not standard. Fixed by
the 2026-08-29 run.

Worth recording as a class rather than an entry: idiom lines inside FORMS/EXPRESSIONS blocks of
basic-tier entries are **invented more often than glosses are**, and no review dimension looks at
them — `review_accuracy.py` covers glosses, example translations and tags. The same run's 07010
髪抜き / 毛抜き case (recorded above) is the same failure mode in a different field. A
`set-phrases` dimension over notes-block idioms is the natural fix; recorded here rather than
filed as tooling because two instances is not yet a measured population.

### 13981 {義弟|ぎてい} — example 1 is grammatical but referentially unclear

Example 1 reads {妻|つま}の{義弟|ぎてい}, which does not pick out a definite person: from the
wife's own point of view her 義弟 is either the speaker's own younger brother or her younger
sister's husband. The English translation was corrected on 2026-08-28 (it had rendered 義弟 as
plain {弟|おとうと}, dropping "-in-law"); the Japanese sentence still wants rebuilding around the
speaker's own 義弟. The entry's separate gloss question — whether "stepbrother" belongs as a
co-equal gloss — is already with the curator.

## Harvested 2026-09-23

- **19274 {板|いた}に{着|つ}く**: the standard spelling is 板に付く (the entry's own etymology is the 付く sense). Change the headword, conjugation table and examples to 付く, and keep the ID and romaji.
- **Administrative documents**: 10284 転居届, 10285 印鑑証明 and 10286 戸籍謄本 changed from formal to neutral on 2026-09-23, matching 09628 住民票 and 10287 訂正印. Their notes make no register claim.
- **Bags tagged `clothing`**: 01375, 08987, 23089, 23796, 24193 and 27565 are tagged `clothing`, but 04541 リュック is tagged `daily-life`. Pick one convention for the six, not one entry at a time.
- **Braced base forms, the resolved item's residue**: 00975/00976/00984/00985 `→人：00658` lacks the tilde of 〜人. 00707 links 話上手 to 08467 話し上手. 00966/00973 use 早い against 速い／早い. 00965 uses 〜 where the headword has ～.
- **Stray `domain` tags from idioms**: 04305 トカゲ carried `business` from 蜥蜴の尻尾切り, and 02977 もしもし carried `business` although its notes say the word is avoided in business (both fixed 2026-09-14/15). This belongs to the queue's `tag-domain-single-example-contamination`.
- **Zodiac signs**: 亥 is candidate C23414. The other eleven (子丑寅卯辰巳午未申酉戌) have not been checked. A candidates run should probe all twelve at once.
- **Brace mention-quotes**: 00319 {匂}/{臭} and 21046 {疑いない} are the documented mention-quote convention, not errors. 22988 has had its transitivity set since then.

## Harvested 2026-09-28

- **00111 本 ex5**: its 本 (book) links to 00688 〜本 (the counter). Check the entry's other examples for the same link.
- **01312 一度 ex10** 三十七度一度の熱: 37.1 degrees is 三十七度一分. Replacing it removes the headword, so write a new example for this sense.
- **00784 ex10**: reported ようににね (doubled に); not found on 2026-09-28, probably already fixed.
- **Audio: checkers heard the standard reading** — 00682 ex6 二つ上 (につ); 00732 ex2–4 毎月一回 (いちかい); 00923 ex9 一週間近く; 00930 ex5 五十歳; 00948 ex5 十八歳; 01452 ex5 八十歳; 00955 ex3 二月十四日; 00975 ex3 二十ページ; 01009 ex5 四十ページ, 十ページ; 00925 ex7 何でも (なんでも); 00995 ex9 何と (なんと). Most are the detector gaps in `numeral-readings-detector-gaps`. 00734 ex1 七時 ななじ is an accepted reading and can wait.
- **01810 ex4** {皆|みな}で: the voice read みんな twice. みなで is valid, so either keep it and leave it for Tom, or change the furigana to みんな.
- **01194 ex9** 携帯会社: all four checkers heard けいたいがいしゃ on every take. Decide whether the furigana should show がいしゃ.
- **01294 ex8** 百キロ: the natural reading ひゃっキロ cannot be shown with furigana on 百 alone. Leave it for the digit/counter reading workflow.
- **04339 万歳 sense 2** ("giving up"): five examples read as invented. The real figurative uses are 万歳する "to throw up one's hands" and the baseball fielder misjudging a fly ball. Rewrite the sense and its examples.
- **Fixed 2026-09-28** (wiki harvest): {話|はなし}し{方|かた} → {話|はな}し in 00875 and 01628, {話|はな}し{合|あ}い in 04226, {今週|こんしゅう} in 00957. 03092 ex4 一枚 and 00111 少なくとも were already fixed.

## Harvested 2026-10-05

- **Fixed 2026-10-05** (wiki harvest, routine_2026-10-05_010): typos 04318 ex5 (とと), 01770 ex2 and 01771 ex3 (かか), 03626 ex2 (すれは), 06231 ex1 (和食のには), 06160 ex6 ({話|はな}し合い); furigana 00002 ex5 三本 さんぼん, 01620 お{守|まも}り, 03362 ex8 {年|とし}の末, 06748 ex6 {何|なん}でも, 06863 ex4 {一|ひと}つ, 01800 {格好|かっこ}いい, 00087 {手持|ても}ち; rendaku 03437 銀行/会社{勤|づと}め, 03520 近所{付|づ}き合い, 02552 〜{係|がかり} (ex1, 2, 4, 5, 6), 04239 電力{会社|がいしゃ}, 05137 物流{会社|がいしゃ}, 00410 段ボール{箱|ばこ}, 05886 ざあざあ{降|ぶ}り; 04160 ex4 now 百枚もの; 01856 ex2 体を暖まろう → 暖まろう, transitivity both → intransitive; 04646 寝付く (core) sense 2 "take root" removed with its five examples (that is 根付く 13113), WATCH OUT added. The other audio typos in the 2026-09-29 to 2026-10-04 observations (02812, 02909, 03207, 03635, 03997, 04113, 04118, 04295, 03948, 05153, 05509, 05515, 05938, 06702, 07312, 07450, 07611, 07664, 08028, 08093, 08295, 08340, 02545, 02768, 02052, 01194 ex9) were already fixed when checked.
- **Number readings the furigana cannot show** (leave for the digit/counter workflow): 01294 ex8 and 02397 ex11 百キロ; 00346 ex5 十パーセント; 01350 ex2–3 and 01372 ex1, ex3; 01964 ex3 三十センチ; 03373 ex1 二十一世紀; 03802 ex2 五十パーセント; 00956 ex5 十ヶ月; 06233 ex3 二百個; 08507 ex3 十キロ (that example also uses 半月 as はんげつ in the time sense, which the entry's own note says is usually はんつき).
- **18785 仮装** sense 2 (disguise): examples use it for criminals and spies, where 変装 is the everyday word; trim sense 2 to the camouflage/formal use.
- **26031 格上 (かくじょう)**: looks like a non-word duplicating 13122 格上げ with wrong furigana; in needs_curator.txt.
- **04987 鮭茶漬け**: checkers hear しゃけちゃづけ; しゃけ is common for this dish. Tom's call.
- **01300 ございます**: tagged godan-su; it is ござる + ます. Class and table need a curator decision.
- **08985 日日 (ひにち)**: the usual spelling is 日にち; changing the headword needs its examples and the 3 entries linking to base 日日 updated together.
- **08986 店屋**: sense 2 "shopkeeper" doubtful; both its examples mean the shop.
- **08970 AC**: sense 1 "air conditioning" is panel/switch text; the spoken examples may be unnatural; consider retiring the sense.
- **09009 刷り込む**: sense 2 "rub in" is 擦り込む; a separate 擦り込む entry would be cleaner.
- **28333 我**: mixes readings (我を通す/我を張る が; 我を忘れる/我に返る われ); in needs_curator.txt.
- **04265 踵**: 踵を返す / 踵を接して read きびす; an entry for きびす or 踵を返す would define it.
- **00969 また**: ex10–14 and the notes split または into また + は; relink as または (01808) or unlink the は. See backlog `auto-link-kana-function-split`.
- **09225 書き込み**: missing the everyday sense "notes written in a book or form" (教科書の書き込み).
- **00110 頬 (ほほ) / 03717 頬 (ほお)**: one word, two entries, no cross-reference. Consolidate or link.
- **02007 〜まま**: tagged noun + particle; it is a formal noun. Pending a convention for formal nouns.
- **01920 否 (core)**: every example writes the interjection いや as 否, which modern Japanese does not do. Rewrite the examples with いや or around 否か / 否と.
- **01913 恐る**: entry is the classical verb, but the examples use 恐れる. Use 恐るべき, 恐るに足りない, 恐る恐る, or merge.
- **02013 描く ex4**: a child drawing a flower is normally かく; pick a sentence where えがく is natural.
- **02771 差** has three examples; **18069 茶店**: collocations put さてん on teahouse uses that fit ちゃみせ.
- **03054 研究所**: checkers hear けんきゅうじょ; both are in use; note the variant.
- **07659 賜る**: the honorific "bestow" sense (陛下がお言葉を賜る) is missing.
- **04526 ワンピース**: top gloss names a swimsuit that no definition or example covers.
- **26515 お召し上がり**: glossed "please help yourself"; gloss the noun and move the request to a pattern.
- **03496 お名**: check that お名は何とおっしゃいますか is natural (checkers kept hearing お名前).
- **06004 倦怠 ex2**: the voice keeps adding 感 (倦怠感を感じる); consider 倦怠感 or another verb.
- **08032 足踏み**: 続ける links to 続く (00903) for want of a 続ける entry.
- **18384 熟す**: 機が熟す links 機 to the machine suffix 09843; needs a 機 (chance) entry or a linker exception.
- **07463 不可思議 ex4**: 七不可思議 should be 七不思議; rewrite the example.
- **09724 お弁当温め**: not a set item; two examples unnatural. Curator: retire or retitle around 温め / 温める.
- **08903 SE**: needs the everyday sense システムエンジニア (systems engineer) with examples and the occupation tag.
- **00618 暖かい** sense 2 (warm personality) uses 暖かい where 温かい (13395) is standard; consider moving the sense and its examples.
- **06163 取り締まる** sense 2 is now marked old-fashioned; its examples are period-flavoured by design (no action).
- **The ご飯 words**: 昼ご飯 02950 and 夜ご飯 12332 are informal while 朝ご飯 and 晩ご飯 are neutral; one consistent decision.

## Harvested 2026-10-12

From observations 2026-10-05 to 2026-10-12. Thirty audio-reported furigana errors were fixed in the
harvest run itself (routine_2026-10-12_014); the lines below are what is left.

- **11062 空く ex4**: お腹が空いた is read すいた, so the example belongs under すく, not あく; move or replace it.
- **10054 控える**: missing the sense "to make a note of" (電話番号を控える, メモを控える).
- **14297 軽やか**: the headword reading かるやか looks wrong (standard かろやか); a reading change renames the entry (curator).
- **12698 悪名高い / 悪名**: 悪名高い is usually あくみょうだかい; the entry reads 悪名 as あくめい (curator).
- **12930 / 30009 四番**: the cleanup hitter is usually よばん; should 30009 mention it? (curator).
- **20142 一味違う** (ひとあじちがう?) and **20226 役立たず** (やくたたず?): headword readings, with the curator.
- **19661 施術**: せじゅつ is the more common reading; consider giving it first.
- **14008 ex3** 数百機 should read すうひゃっき and **14369 ex3** 百分 ひゃっぷん: both split across inline links, so a hand fix must unlink first.
- **11030 ex5** 三十セーブ and **13064 ex3** 二十ページ: さんじゅっ / にじゅっ are the spoken forms; optional.
- **13984 ex6** 罪人 in a Bible sentence is usually つみびと.
- **14706 ex6** 鬱とした天気 looks wrong (鬱陶しい天気?).
- **15271 農作物**: mention the reading のうさくもつ.
- **16961 年頃 ex5** 五十歳年頃に見える is unnatural.
- **17545 上向く**: examples 上を向く read うえ, not うわ; fix the furigana or the examples.
- **18069 茶店**: in the slang sense, should it be written サテン?
- **18245 裏面**: everyday "back of a form" is often うらめん; mention it.
- **18361 牌**: standalone 牌 may want はい or katakana パイ.
- **03382 対(たい)**: sense 1 "pair" belongs to 対(つい) 00411; moving it restructures a core entry (curator).
- **03915 為す**: sense 2 is 成す, which has no entry (curator).
- **07663 ちょくちょく**: めったに has its に linked to the particle.
- **09352 / 16740 ため口 / タメ口**: duplicate pair, in needs_curator.txt.

## Harvested 2026-12-01

The 137 `[entry]` lines from polishing/observations.md (2026-10-12 to 2026-11-30), in the order observed. Status checked on 2026-12-01: 12 fixed when observed, 33 no longer show the quoted furigana, 4 entries retired since, 88 still to check.

- 2026-10-13 20732: audio checks heard まっぷたつ for {真|ま}っ{二|ふた}つ in 20732_mafutatsu_ex1–ex6 (all six examples, and probably the headword furigana); check the furigana ({二|ぷた}). **[retired since]**
- 2026-10-13 20854: audio checks heard よくぶかい for {欲深|よくふか}い in 20854_yokufukai_ex1–ex4; check the reading (よくぶかい is the commoner reading; the entry is よくふかい throughout). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-13 20889: audio checks heard みつぼし for {三|み}つ{星|ほし} in 20889_yoyakukonnan_ex3; check the furigana ({星|ぼし}). (fixed in routine #006) **[fixed when observed]**
- 2026-10-13 20902: audio checks heard すき for {好|す}み in 20902_hosome_ex2 (パスタは細めが好みです); the furigana should be {好|この}み. (fixed in routine #006) **[fixed when observed]**
- 2026-10-13 21164: audio checks heard きます for {来|く}ます in 21164_omise_ex3 (よく来ます); the furigana should be {来|き}ます. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-13 21206: audio checks heard よくげつばらい for {翌月|よくげつ}{払|はら}い in 21206_yokugetsu_ex2; check the furigana ({払|ばら}い, rendaku).
- 2026-10-13 21226: audio checks heard きゅうむ / いそがれ for {急|きゅう}がれている in 21226_koujouteki_ex3; the furigana should be {急|いそ}がれている. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-13 21470: audio checks heard りゅうこうして for {流行|りゅうこう}っている in 21470_autaa_ex2; the furigana should be {流行|はや}っている. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-13 21540: audio checks heard しんしへい for {新|しん}しい{紙幣|しへい} in 21540_zugara_ex3; the furigana should be {新|あたら}しい. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-13 01795: the 痛み entry's examples include 果物の傷みが早い and 床の傷みが激しい, which are 傷み (damage, spoilage), a different word; move or replace them once 傷み has an entry (candidate added).
- 2026-10-13 21850: audio checks heard たてよこ for {縦横|じゅうおう} in 21850_juuou_ex1 (縦横十メートルの部屋); dimensions are read たてよこ, so this example belongs to a たてよこ sense, not じゅうおう; fix the furigana or replace the example.
- 2026-10-13 21881: audio checks stumbled on {私事|しじ} in 21881_shiji_ex2 (私事ではございますが、この度結婚いたしました); this set phrase is normally read わたくしごと; check the reading.
- 2026-10-13 16962: 日和 sense 2 "opportunism; fence-sitting" belongs to 日和見 (22684), which has its own entry; 日和 alone never means that. Remove sense 2 and its three examples, leaving a pointer to 日和見 in RELATED WORDS.
- 2026-10-13 17241 / 14783: ひき肉 and 挽肉 are two entries for the same word (ground meat); a resolve-duplicates decision for the curator (retire one into the other).
- 2026-10-14 22364: audio checks heard とりこしぐろう for 取り越し苦労 in 22364_torikosu_ex1; check the furigana (dictionaries give とりこしぐろう).
- 2026-10-14 22019: audio checks heard ライバルがいしゃ for ライバル会社 in 22019_jussaku_ex3; check the furigana.
- 2026-10-14 22395: examples 1 and 2 read 約束したなのに / 勉強したなのに, which is ungrammatical (したのに); all four checkers dropped the な. The entry's examples need rewriting.
- 2026-10-14 22361: 浅まる is a rare word; checkers stumbled on 水位 (すいい) in 22361_asamaru_ex2; worth checking whether the example is natural. **[retired since]**
- 2026-10-14 01101: 無くなる carries 'pass away' examples written 亡くなる (ex 4, 12, 13 and others); they belong to 02639 亡くなる. Move or replace them, leaving the WATCH OUT pointer.
- 2026-10-14 22590: audio checks heard はなしかた for はなししかた in 22590_jirettai_ex1; check the furigana ({話|はなし}し{方|かた} should be {話|はな}し{方|かた}) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-14 22935: audio checks heard とまり for とままり in 22935_tomari_ex2 and ex3; check the furigana ({泊|とま}まり should be {泊|と}まり) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-14 22971: audio checks heard あたらしい for あらしい in 22971_soan_ex2; check the furigana ({新|あら}しい should be {新|あたら}しい) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-14 23069: audio checks heard あかるみ for あきるみ in 23069_akugyou_ex2; check the furigana ({明|あき}るみ should be {明|あか}るみ) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-14 23088: audio checks heard じゅってんぽ for じゅうてんぽ in 23088_tenanto_ex1; check the furigana on {十|じゅう}{店舗|てんぽ} **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-14 23182: audio checks heard あっかん for あくかん in 23182_akukan_ex3; check the entry's reading (悪感 is usually read あっかん)
- 2026-10-14 03292: example 3 writes {一|ひと}りの青年; the usual spelling is {一人|ひとり}. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-15 23307: audio checks heard はんぷくよことび for はんぷくよことびび in 23307_hanpukuyokotobi_ex1–ex4; check the furigana ({反復横跳|はんぷくよことび}び should be {反復横跳|はんぷくよこと}び) — fixed in routine_2026-10-15_002 **[fixed when observed]**
- 2026-10-15 23467: audio checks heard いっぱくぶん for いちはくぶん in 23467_hatsuon_ex3; check the furigana ({一拍分|いちはくぶん} should be {一拍分|いっぱくぶん}) — fixed in routine_2026-10-15_002 **[fixed when observed]**
- 2026-10-15 23262: audio checks objected to すうひゃくぱつ in 23262_kakudantou_ex2; check the furigana ({百|ひゃく}{発|ぱつ} should read すうひゃっぱつ) — fixed in routine_2026-10-15_002 **[fixed when observed]**
- 2026-10-15 24004: audio checks heard わかりやすい for ぶんかりやすい in 24004_daiyaguramu_ex1; check the furigana ({分|ぶん}かりやすい should be {分|わ}かりやすい) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-15 24323: audio checks heard さいこうび for さいごび in 24323_saigobi_ex1–ex3; the checkers are right: 最後尾 is read さいこうび. The entry's reading, furigana and romaji (saigobi) are wrong; the fix renames the entry (curator decision). **[retired since]**
- 2026-10-16 24596: audio checks heard なんぼんも for なんほんも in 24596_tanmono_ex3; 何本 is なんぼん — check the furigana.
- 2026-10-16 24742: audio checks heard いときりばさみ for いときりりばさみ in 24742_saihoudougu_ex3; the furigana seems to double the り — check it.
- 2026-10-16 24812: audio checks heard かしおりの for かしおりりの in 24812_shinjou_ex3; the furigana seems to double the り — check it.
- 2026-10-16 24455: audio checks heard じゅっかしょ for じゅうかしょ in 24455_shuin_ex3; じゅっかしょ is the usual reading — check the furigana.
- 2026-10-16 24643: audio checks heard のうさくもつ for のうさくぶつ in 24643_choujuu_ex3; both exist but のうさくもつ is usual — check the furigana.
- 2026-10-16 25195: audio checks heard かたしき for けいしき (型式) in 25195_keishiki_ex1 and ex2; for vehicle model designations かたしき is the usual reading — check the furigana and whether the entry should mention it.
- 2026-10-16 25219: audio checks heard おすめす for ゆうし (雄雌) in 25219_yuushi_ex1 and ex2; 雄雌 is usually read おすめす (the Sino reading is normally 雌雄 しゆう) — check the headword reading.
- 2026-10-17 11250: ルート lacks the math sense "square root" (ルート2, ルートを開く), which is very common; needs a third sense with three examples.
- 2026-10-17 25498: audio checks heard さしおさえ for さしおささえ in 25498_shikkousuru_ex5; the furigana reads {押|おさ}さえ — should be {押|お}さえ. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-17 25422: audio checks heard だされた for でされた in 25422_touronkai_ex3; 意見が出された is read だされた — check the furigana {出|で}.
- 2026-10-17 25684: audio checks heard とおして for とおじて in 25684_nakamaishiki_ex2; 通じて is read つうじて — the furigana {通|とお}じて is wrong. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-17 26299: audio checks heard とおして/つうじて for とおじて in 26299_bunryuu_ex3; 通じて is read つうじて — the furigana {通|とお}じて is wrong. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-17 26540: audio checks heard あきらか/あきらみ for あきるみ in 26540_yuchakukankei_ex2; 明るみに出る is あかるみ — the furigana {明|あき}るみ is wrong. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-17 25875: audio checks heard てっせい for てつせい in 25875_tetsusei_ex2; 鉄製 is normally てっせい — check the headword reading and furigana.
- 2026-10-17 26419: audio checks heard ごしちちょう for ごしっちょう in 26419_goshicchou_ex1 and ex3; dictionaries give 五七調 as ごしちちょう — check the headword reading (curator: romaji change).
- 2026-10-17 26508: audio checks heard がっしょう/がんしょう for ごうしょう in 26508_goushou_ex2 and ex3; the camera term 合焦 is read がっしょう — check the headword reading (curator: romaji change).
- 2026-10-17 26649: audio checks heard こんはいいろ/こうはいいろ for のうはいいろ in 26649_nouhaiiro_ex1 and ex3; 濃灰色 is usually のうかいしょく — check the headword reading.
- 2026-10-17 26578: audio checks heard みずばしら for すいちゅう in 26578_suichuu_ex1; both readings exist, みずばしら is the commoner one — check which the entry should lead with.
- 2026-10-17 26352: audio checks heard よこめ for よこみ in 26352_yokomi_ex3; "glanced at the neighbour's answers" is 横目で, not 横見で — check the example.
- 2026-10-17 26349: audio checks heard のうさくもつ for のうさくぶつ in 26349_gaichou_ex2; 農作物 is usually のうさくもつ — check the furigana.
- 2026-10-18 03717 / 00110: 頬 has two entries, ほお (03717) and ほほ (00110), with overlapping notes; now cross-referenced as synonyms. Whether to merge is a curator call.
- 2026-10-18 27033: audio checks heard じゅっ for じゅう in 27033_genshouritsu_ex2; 十パーセント is read じゅっ(じっ)パーセント — check the furigana on 十.
- 2026-10-18 27104: audio checks heard がっこうがえり for がっこうかえり in 27104_geemusentaa_ex2; 学校帰り takes rendaku (がえり) — check the furigana on 帰り.
- 2026-10-18 04369: in 04369_kaben_ex2 the TTS voice read 花弁 as はなびら although the furigana says かべん; the furigana is right (botanical sense), the example is held for a human.
- 2026-10-18 01210 植える: sense 2 (to instill) is illustrated only by 植えつける, which has its own entry 19913; consider dropping the sense or using bare 植える examples.
- 2026-10-18 27566: audio checks rejected 27566_mizuame_ex1; its furigana is {祭|まつり}り (reads まつりり) and should be {祭|まつ}り — fix the furigana. [done 2026-10-18 routine #012] **[fixed when observed]**
- 2026-10-19 28470: audio checks heard いちわりびき for {一|いっ}{割|わり}{引|び}き in 28470_biki_ex3; check the furigana (一割引き is いちわりびき). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-19 28475: audio checks heard おねがいします in 28475_juunin_ex2; the markup {お願|ねが}い puts お inside the braces so the reading drops it; check the furigana (お{願|ねが}い). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-19 28659: audio checks heard くちょう for {口|くち}{調|ちょう} in 28659_mukatte_ex3; check the furigana ({口調|くちょう}). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-19 28889: audio checks heard ながおし for {長押|なが}し in 28889_nagaoshi_ex1–ex3; check the furigana ({長押|ながお}し), probably the headword too. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-19 28671: audio checks heard まぬけだ in 28671_manukeru_ex3 (…{自分|じぶん}でも{間抜|まぬ}けたと{思|おも}う); the sentence wants the noun 間抜けだ, so the example does not show the verb; rewrite it. **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-19 28618: audio checks heard しょうしかたいさく for {少子|しょうし}{対策|たいさく} in 28618_shoushi_ex3; the usual phrase is 少子化対策; consider rewording.
- 2026-10-20 29215: audio checks heard じょうずな for {上手|じょうず}い in 29215_fashiriteeshon_ex3; 上手い reads うまい — check the furigana (or write 上手な) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29368: audio checks heard あきらかに for {明|あき}るみに in 29368_akutoku_ex3; 明るみ reads あかるみ — check the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29226: audio checks heard じゅっかい for {十|じゅう}{階建|かいだ}て in 29226_kaidate_ex2; usual readings are じっかい / じゅっかい — check the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29409: audio checks heard なん for {何|なに}ですか in 29409_hantaigo_ex1; なんですか is the natural reading — check the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29061: audio checks heard いっかい-like readings for {一街区|ひとがいく} in 29061_gaiku_ex2; the usual reading is いちがいく — check the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29840: audio checks heard ごじ for {誤|ご}り in 29840_yominaosu_ex3; 誤り reads あやまり — fix the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 29935: audio checks heard よばん for {四番|よんばん}{打者|だしゃ} in 29935_datenou_ex3; baseball usage is usually よばん — check the furigana
- 2026-10-20 30049: audio checks heard おきゃくさま for {お客様|きゃくさま} in 30049_nyuukinzumi_ex2; the kana お sits inside the furigana brace — write お{客様|きゃくさま} **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 30392: audio checks heard にげる/にじめる for {辞|じ}める in 30392_tekizentoubou_ex6; 辞める reads やめる — fix the furigana **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-20 30009: audio checks heard よばん for {四番|よんばん} in 30009_yonban_ex5; 四番バッター is usually よばん — check the furigana (and the entry's reading)
- 2026-10-20 30107: audio checks heard ろくてんに for {六|ろく}・{二|に} in 30107_kishouchou_ex3; the nakaguro stands for a decimal point — write it so the reading is fixed **[fixed when observed]**
- 2026-10-21 30594: audio checks heard くしょうした for {苦笑|くしょう}いした in 30594_zuboshi_ex4; the word is 苦笑い (にがわらい), so the furigana should be {苦笑|にがわら}い — fixed in routine_2026-10-21_005 **[fixed when observed]**
- 2026-10-21 31979: audio checks heard だじょうだいじん for {太政大臣|だいじょうだいじん} in 31979_tairanokiyomori_ex2; check the furigana (school texts use だじょうだいじん).
- 2026-10-21 31165: audio checks heard ごかっけい for {五角形|ごかくけい} in 31165_gokakukei_ex1/ex2; check the furigana (ごかっけい is the common spoken reading).
- 2026-10-22 32084: audio checks heard ておりりする for {手織|ており}りする in 32084_nishijinori_ex3; check the furigana (the り is doubled; should be {手織|てお}り). — fixed in routine_2026-10-22_007 **[fixed when observed]**
- 2026-10-22 32139: audio checks heard ろくじゅっ for {六十|ろくじゅう}キロ in 32139_houtei_ex3; check the furigana (ろくじゅっキロ is the usual spoken form). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-23 01153 止む: ASPECT line is garbled ("ている indicates ongoing cessation is not applicable"; 止んでいる = has stopped), and SIMILAR WORDS lists 止む itself; SET EXPRESSION repeats 止むを得ない from COMMON PATTERNS.
- 2026-10-23 00421: example 1 このシャツは綿100%です uses 綿 in the めん sense (fabric) in the entry for 綿 (わた, wadding); the audio checks disagree on the reading. Replace it with a わた example (布団の綿) or move it to a めん entry.
- 2026-10-23 07560: example 3 IPA（アイピーエー） spells the reading out in parentheses, so a reading of the sentence says it twice; drop the parenthesis (the furigana-like gloss belongs in the English or a note).
- 2026-10-23 01923 降ろす (core): sense 3 'to withdraw (money)' and its examples ex2, ex10, ex11, ex12, ex15 teach 降ろす for withdrawing money, which is written 下ろす (02029 already has that sense); the notes call 降ろす 'also seen'. Move the money sense to 02029 (examples rewritten with {下|お}ろす), drop it from 01923, and say in WRITING t…
- 2026-10-24 07823: audio checks heard かく for {描|えが}く in 07823_sukeeru_ex6 (15 votes); 絵を描く is said えをかく. Same error as 12174_tenshi_ex1, fixed this run — check the other 描く examples. **[fixed when observed]**
- 2026-10-24 06176: audio checks heard ほしてき for {保守的|ほしゅてき} in 06176_hoshuteki_ex3 (12 votes); likely a TTS slip, but worth a look at the furigana.
- 2026-10-24 06297: audio checks heard はつねつ where the phonetic reading says わつねつ in 06297_hatsunetsu_ex3; the は of 発熱 is being treated as the particle は.
- 2026-10-25 21887 先立って: ex4 now reads お{話|はな}した (おはなした, linked to 話す) after routine 2026-10-25_001 replaced {話|はなし}し with {話|はな}し; the original was お{話|はなし}した (お話した). Write お{話|はな}ししたい / お{話|はな}しした (お話しした) and relink; the audio checks heard おはなしした (14 votes). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-25 18068 尾: audio checks heard ごひゃっぴ(き) for ごひゃくび in 18068_bi_ex3 and っぴき in ex2 (fish counted with 尾); check whether the examples should read び or be rephrased with 匹.
- 2026-10-26 30162 南極圏: explanation leads with "the latitude line at about 66.5 degrees south"; 北極圏 (23417) was corrected to mean the region (the line is 南極線/北極線). Apply the same fix.
- 2026-10-26 23470 設定温度: examples 2–3 still present 28°C / 20°C as 設定温度 guidelines, while the notes now say the Cool Biz / Warm Biz figures are room temperatures.
- 2026-10-26 23406–23434: 24 entries have notes over the 1,200 / 2,000-character ceiling (pre-existing); a trimming pass is due.
- 2026-10-26 02176 息: senses 1 (breath) and 2 (breathing) are one meaning split in two; examples like 息が合う / 息を抜く sit under sense 2. A curator may want to merge them (not done; polish rules forbid restructuring senses).
- 2026-10-26 24083 立方: audio checks heard いっかげつ for {一|いち}か{月|げつ} in 24083_rippou_ex3; check the furigana (いっかげつ is the standard reading). **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-10-26 23517 メーター: audio checks heard ひゃっきろ for 100キロ (read ひゃくきろ) in 23517_meetaa_ex3; check the digit reading in audio/digit_readings.json.
- 2026-10-26 23664 正三角形: audio checks heard せいさんかっけい for せいさんかくけい in 23664_seisankakukei_ex2; both readings are in use, consider a PRONUNCIATION note.
- 2026-10-26 24083 立方 ex3 一か月: fixed to いっかげつ (routine 2026-10-26_005); the observation above is resolved. **[fixed when observed]**
- 2026-10-26 30066 拍 (はく) has only the musical-beat sense; the phonological sense (mora, as in 五拍) is missing.
- 2026-10-26 13144 案ずる and 19881 案じる are two entries for one verb (ずる vs. じる dictionary form); now linked both ways in prominent_see_also. Consolidation is a curator-level call, not a pure spelling duplicate.
- 2026-10-28 01920 否 (core) is headed 否 with the reading いや, and all its examples write the spoken interjection いや as 否 (否、待って). Modern usage writes the interjection in kana, and the kanji alone is normally read いな (か否か, 否めない). A polish cycle fixed the two misread examples (賛成か否か, 否と言えない) and added a WATCH OUT; the headword and… **[fixed when observed]**
- 2026-10-28 02004 〜続ける (core) and 02457 ～続ける (core) are two entries for the same auxiliary (same reading and meaning; the headwords differ only in 〜 vs ～). They point at each other in prominent_see_also. A pure spelling duplicate by §E, but both are core-tier, so the merge was left for a dedicated cycle (resolve-duplicates ski…
- 2026-10-29 32138 無双 is tagged noun + adjective-na, but every example uses 無双の; adjective-no may be the right POS tag.
- 2026-10-29 02231 面 (つら) sense 2 "surface": examples 4 and 6 (板の面を削る) would normally be read めん; つら is real in carpentry (面一), but the examples need checking.
- 2026-10-29 01877 影響: senses 1 (influence, effect) and 2 (impact) are one meaning split in two; merging is beyond a polish.
- 2026-10-29 32034 在外: part_of_speech "noun" while tags include adjective-no.
- 2026-10-29 29715 剥げる: TRANSITIVITY names 剥がす as its transitive pair; the usual pairs are 剥ぐ/剥げる and 剥がす/剥がれる. The wrong self-link (剥げ → 剥ぐ) in its ASPECT section was unlinked this cycle; the pair statement remains.
- 2026-10-30 28715 捕る: example 2 uses 捕らえた, which is a different verb (捕らえる) from the headword.
- 2026-10-30 02199 気 sense 3 (air, atmosphere): several examples (山の頂上は気が澄んでいて, この場所は気がいい) read unnaturally; most speakers would say 空気. The sense and its five examples need a rethink, not a polish pass.
- 2026-10-31 11995 哀れむ and 16875 憐れむ look like a pure spelling duplicate (same reading, same 'to pity' sense; 11995 also has a literary sense 2). A polish run should compare them and retire one into the other per routine2.md §E.
- 2026-11-02 00263 急に had a sense "quickly, hurriedly" with five examples that meant 急いで; the sense is now "sharply (of a change)" and the examples were replaced. Other old adverb entries may confuse 急に/急いで or すぐ/早く the same way.
- 2026-11-02 32573 瑠璃: audio checks (all four) heard しちほう for {七宝|しっぽう} in 32573_ruri_ex2; in the Buddhist "seven treasures" sense しちほう is the usual reading (しっぽう is cloisonné). Check the furigana.
- 2026-11-02 32606 二等辺三角形: audio checks heard さんかっけい for さんかくけい in ex1 and ex3 (same as 23664 正三角形); both readings are in use, consider a PRONUNCIATION note.
- 2026-11-04 26062 抜け込む is glossed "to slip into; to sneak into", but 抜け込む is not a common verb (忍び込む, 潜り込む are the usual ones); check whether the entry should be retired or rewritten (curator). **[retired since]**
- 2026-11-05 32770: audio checks heard かろやか for 軽やか (furigana かるやか) in 32770_kamoshika_ex3; check the furigana (軽やか is read かろやか).
- 2026-11-05 24806 跳ね返し: after the curator dropped sense 2, sense 1's examples 批判を跳ね返しにする and 逆境からの跳ね返し read as unnatural; a polish pass should replace them.
- 2026-11-06 05827 惣菜 and 16739 総菜 are two entries for the same word (そうざい, prepared side dish), differing only in spelling: a pure spelling duplicate for a systemic-fix or polish cycle to merge under §E (keep the commoner spelling, move the other under WRITING).
- 2026-11-08 32996: audio checks heard ひゃくななじゅっセンチ for {百七十|ひゃくななじゅう}センチ in 32996_tanpatsu_ex3; check the furigana (ななじゅっ before a counter is the common spoken form).
- 2026-11-08 24479 仔猫: the closure candidate 子猫 was dropped because this entry covers the word, but its own notes say 子猫 is the commoner spelling. The headword should probably be 子猫, with 仔猫 under WRITING (the ID 24479_koneko stays the same).
- 33121: audio checks heard こうざんじ for 高山寺 (furigana こうさんじ) in 33121_choujuugiga_ex2; check the furigana — the Kyoto temple of the Chōjū-giga is usually read こうざんじ. (routine 2026-11-08 #023, audio)
- 33240: audio checks heard はちじゅうはっかしょ for {八十八|はちじゅうはち}か{所|しょ} in 33240_kouboudaishi_ex3 (all four checkers); check the furigana: the furigana should give the っ (はっ) form, e.g. {八十八|はちじゅうはっ}か{所|しょ} or {八十八箇所|はちじゅうはっかしょ}. (2026-11-09 routine 021) **[the quoted form is no longer in the entry (fixed by a later cycle)]**
- 2026-11-10 12642 幾多 is tagged pre-noun-adjectival, but it takes の (幾多の困難) and is a noun in most analyses (also adverbial: 幾多ある); the POS needs a decision. (routine 2026-11-10 #002)
- 2026-11-10 13904 翻る sense 2 (判決が翻った, 態度が翻った): verdicts and decisions are usually 覆る, and reversing them is 翻す (前言を翻す); the intransitive 翻る for a reversed verdict is doubtful. The sense and its examples need checking. (routine 2026-11-10 #006)
- 33322: audio checks heard せんぷ for {先負|せんぶ} in 33322_senbu_ex1 (TTS read せんぷ; all four checkers agreed); check the furigana. せんぷ is a recognized variant reading, so the notes may want to mention it. (routine 2026-11-11 08:15 run, audio cycle)
- 2026-11-11 04582 老いる: sense 2 (to become worn, decline) examples 組織が老いてきている and 文化が老いて read unnaturally; one building example replaced this run; the sense may need rethinking (figurative 老いる is mostly of people's spirit or towns).
- 2026-11-12 13147 格: sense 2 "standard, norm" now has one example (格に則って進める) after its 格に合わない example moved to sense 1; the sense itself is doubtful (格式/規格 territory) and needs a rewrite or merge.
- 2026-11-14 03423 だって covers only 'but/because' and 'even'; sentence-final だって (だ + quotative って, 本当だって 'it's true, I tell you') has no sense or entry. Link in 03347 ex3 unlinked.
- 2026-11-14 01300 ございます is tagged verb-godan / verb_class godan-su, but it is the ます form of ござる (an irregular godan-ru verb); the class tag and any conjugation table need a look.
- 2026-11-14 Possible overlapping entries with the same spelling: 13040 号 (noun, suffix) and 04024 〜号 (suffix); 13041 和 (noun, prefix) and 00418 和〜 (prefix). Each pair is linked by prominent_see_also; a merge would be a curator decision (not a pure spelling duplicate).
- 2026-11-15 13144 案ずる: pos verb-irregular (ずる verb) but metadata verb_class is "ichidan"; check which class the conjugation table and checker expect before changing (conjugation-check mode).
- 2026-11-16 13199 歴代: pos lists pre-noun-adjectival, but 歴代 is a noun used with の or as a prefix (歴代最高), not a 連体詞; check whether the tag should go.
- 2026-11-16 33625 合板: audio checks heard ごうばん for 合板 in 33625_gouhan_ex1 and ex3; the furigana ごうはん is the dictionary reading, but ごうばん is common in speech; consider naming it under WATCH OUT or PRONUNCIATION.
- 2026-11-17 00770 勉強: metadata.tags.pos is [noun] only, though the notes and sense 2 (勉強する "to give a discount") use it as a suru verb; adding verb-suru needs transitivity and a conjugation table, so left for a polish pass that can add them.
- 2026-11-19 11995 哀れむ / 16875 憐れむ: same reading あわれむ, same meaning "to pity"; a pure spelling duplicate (§E): keep the commoner spelling, merge, retire the other. Both now sit in emotion's "Sympathy and compassion" group.
- 2026-11-19 07844 物悲しい (ものがなしい) / 18990 物悲しい (ものかなしい): two entries for one word under two readings; consider merging under ものがなしい with ものかなしい named as a variant reading (a reading change, so a curator call if it means retiring 18990).
- 2026-11-22 explore-groups: 18855 流し (kitchen sink) carries the semantic tag movement; it belongs under daily-life/building. 00326 縫う is tagged movement (for 人ごみを縫う) but its main sense is sewing; check the tags.
- 2026-11-27 explore-groups: 32795 甲 is tagged body-part but its gloss is "the first party (A)" (contract sense); if the entry also covers 甲 "back of the hand/shell", the gloss should say so, otherwise the tag is wrong. 06815 かぶれる (to get a rash; to be infatuated with) is tagged cognition; health fits sense 1 better. Both left…
- 34144: audio checks heard にじゅっぷん for {二十分|にじっぷん} in 34144_yakiiro_ex3; both readings are standard, but にじゅっぷん is the commoner one; consider changing the furigana (2026-11-30 audio)
- 34090: audio held 34090_nagaburo_ex1 (姉は長風呂だ。): all checkers heard an extra は/く in the TTS reading; furigana ながぶろ is right, a TTS failure (2026-11-30 audio)

## Related pages

- [Cleanup Backlog](cleanup-backlog.md) — systemic patterns
- [Tooling Backlog](tooling-backlog.md) — tool improvements
- [Content Pipeline](../project/content-pipeline.md) — polishing workflow
- [Schema Tag Reliability](../topics/schema-tag-reliability.md) — analysis covering several of these
