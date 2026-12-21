# Cleanup Backlog — resolved and closed items

Items moved here from [cleanup-backlog.md](cleanup-backlog.md) on 2026-09-26 because they are resolved, shipped, retired or refuted (by their `backlog-queue.json` status where they have one, otherwise by the status the item itself records). Kept for the record and for their measurements. If an item here turns out to be open, move it back.

## Priority 28: Mixed bullet markers (`・` vs `- `) inside notes fields

**RESOLVED (2026-12-10).** Systemic-fix cycle: the detector found one line-initial `・` left in the whole dictionary (06964 {奏者|そうしゃ}, indented with an ideographic space, which `normalize_notes.py`'s bullet pattern, allowing only ASCII spaces and tabs as indent, never matched); it was folded into the preceding bullet. The other 18,271 had been converted in earlier cycles. Zero remain.

**Source**: 2026-07-27 routine polish observation (00908–07441 priority lane, 06650–06655 frontier).

Older `notes` fields use `・` (nakaguro) as their list-bullet marker; newer ones use `- `.
Both render, but the mixed convention is visible on the live site, and
`score_note_quality.py`'s bullet check treats the two alike, so nothing ever surfaces it.
**7 of the 13 entries** polished on 2026-07-27 still carried `・` bullets — consistent with
the co-occurrence noted in [P21](#priority-21-unlinked-自動詞他動詞-labels-and-particles-in-compound-verb-notes)
update 2026-07-23, where `・` bullets travel with the same pre-2026 note templates as the
zero-link band.

**Measured scope (2026-07-27)**: **18,272 line-initial `・` instances across 2,524 entries**
— i.e. the older convention is not a pocket, it is roughly a twelfth of the dictionary.

**Proposed normalization**: line-initial `・` → `- `, **inside the `notes` field only**.

**What must not be touched**: `・` is real Japanese punctuation — the compound-name and
loanword separator (コーヒー・ブレイク, ニュー・ヨーク) and the list separator *within* a line.
The rule is therefore anchored twice: start-of-line **and** inside `notes`. `・` in example
sentences, headwords, glosses, and mid-line inside a notes bullet stays.

**Risk and sequencing**: the anchored rule is close to mechanically safe, but at 18k
instances a blind sweep is exactly the kind of "provably safe" transformation that has
burned this project before (see [P25](#priority-25-fabricated-conjugation-tables-from-a-mis-assigned-verb-class)).
Sequence it as: (1) add the count to a detector so the number is reproducible, (2) sample
~30 entries for line-initial `・` used as genuine punctuation, (3) sweep in ID blocks with
validation after each. Cheap, cosmetic, dictionary-wide — a good low-risk `systemic-fix`
item once step 2 clears.

## P68. Sole-`education` on the names of academic disciplines — ~20 entries

**RESOLVED (2026-12-08).** Systemic-fix cycle: of the 454 entries tagged `education` alone, 26 name a discipline or a fact of one (科学, 医学, 数学, 文学, 哲学, 物理, 工学, 化学, 代数, 幾何学, 経営学, 東洋学, 薬学, 歯学, 歴史学, 社会学, 地理学, 漢学, 中国学, 現代文学, 地域研究, 因数分解, 引算) or are not school words at all (仮説, 論証, 歴史学者). Each now carries the tag of what it denotes first (`science`, `health`, `number`, `art`/`language`, `history`, `geography`, `society`, `culture`, `business`), with `education` kept as a second tag on the disciplines and dropped from 仮説, 論証 and 歴史学者. The other 428 were read by gloss and are schooling words, where `education` is right.

The 2026-08-26 accuracy-review run migrated {漢語|かんご} → `language`, {漢詩|かんし} → `art` and
{紀行|きこう} → `travel`, all three tagged sole-`education`, and named the shared error precisely:
tagging a word by *where a learner would encounter it* rather than by what it denotes. It asked
for a `--check` for sole-`education` entries whose gloss contains no schooling vocabulary.

Measured: **461 entries carry `semantic: ["education"]` alone.** The proposed filter (gloss
without school/class/student/exam/… vocabulary) cuts that to **178**, but the cut is not precise
— it keeps {課題|かだい}, {復習|ふくしゅう}, {黒板|こくばん}, {単位|たんい}, {算数|さんすう},
{習字|しゅうじ}, all of which really are school words whose glosses simply do not repeat the word
"school".

The precise sub-family is **the names of disciplines**. Of the 45 sole-`education` entries whose
reading ends 〜がく/〜ろん/〜じゅつ, roughly half denote a *field of knowledge* rather than a
schooling process, and `science` is in `VALID_SEMANTIC`:

{科学|かがく}, {化学|かがく}, {医学|いがく}, {数学|すうがく}, {幾何学|きかがく},
{物理|ぶつり} (from the wider list), {工学|こうがく}, {薬学|やくがく}, {歯学|しがく},
{生態学|せいたいがく} → `science`; {文学|ぶんがく}, {純文学|じゅんぶんがく},
{現代|げんだい}{文学|ぶんがく} → `art` or `language`; {哲学|てつがく}, {心理学|しんりがく},
{社会学|しゃかいがく}, {経営学|けいえいがく}, {歴史学|れきしがく}, {地理学|ちりがく},
{東洋学|とうようがく}, {中国学|ちゅうごくがく}, {漢学|かんがく} → `science` / `history` /
`geography` / `culture` as the denotation dictates.

The other half of the 45 — {入学|にゅうがく}, {進学|しんがく}, {退学|たいがく}, {通学|つうがく},
{在学|ざいがく}, {休学|きゅうがく}, {就学|しゅうがく}, {復学|ふくがく}, {停学|ていがく},
{共学|きょうがく}, {私学|しがく}, {中学|ちゅうがく}, {小学|しょうがく} — are schooling processes
and institutions, and `education` is correct for every one of them. **The 〜学 shape alone is not
the predicate**; the predicate is "denotes a body of knowledge", which needs a gloss read. At ~20
entries this is a half-hour of judgment, not a sweep — worth doing inside a `systemic-fix` batch
with the entries open.

## Priority 20: Out-of-taxonomy semantic tags (post-expansion migration)

**RESOLVED (2026-10-03).** Systemic-fix cycle: `check_tag_drift.py --check unknown-semantic` returns 0 flags across 0 entries dictionary-wide (31,264 entries), and `validate_tags.py --check-no-new-unknown` reports 0 baselined off-vocabulary tags left. The accuracy-review lane and earlier systemic-fix batches drained the last 24 entries recorded on 2026-08-23. The CI gate already blocks any new off-list tag, so no further migration is needed; the detector stays as a standing check.


**Source**: Curator tag-policy decision 2026-06-11 (see
[Schema Tag Reliability](../topics/schema-tag-reliability.md) → "The
tag-vocabulary contradiction and its resolution")

A 2026-06-11 audit found 17,762 semantic-tag instances across 1,204 distinct
tags outside `VALID_SEMANTIC` — the root cause of the contradictory tag
adjudications in the first Routine v2 runs. The taxonomy was expanded with 30
established categories (≥100 uses each), legitimizing ~49% of those instances.
What remains to migrate (measured at expansion time): **9,036 instances across
7,292 entries**.

- **Near-duplicates with 1:1 targets** (~2,060 instances): `time`→`time-general`,
  `people`→`person`, `social`→`society`, `description`→`descriptive`,
  `medical`/`medicine`→`health`, `transport`→`transportation`,
  `animals`→`animal-general`, `economy`→`economics`. The detector suggests the
  target; still verify per entry (a word tagged `medical` may be better served
  by `body-internal`, etc.).
- **Long tail** (~7,000 instances, 1,160+ distinct tags, 889 of them used <5
  times): no automatic target — choose the best `VALID_SEMANTIC` tag per entry.

**Detection**: `python3 build/check_tag_drift.py --check unknown-semantic
--summary` (or `--json` for the systemic-fix review queue; each record carries
the offending tag and, for near-duplicates, the suggested target).

**Suggested action**: systemic-fix batches with per-entry verification,
starting with the 1:1 near-duplicates (highest confidence). The
accuracy-review mode also drains this organically — reviewer prompt v3 flags
out-of-list tags with suggested in-list replacements, and the standing
adjudication rule (routine2.md §A) is to apply them. Queued as
`unknown-semantic-tags` in `backlog-queue.json`.

**Update 2026-06-21 (the drift extends to a dense 7815–8037 block — a new
creation cohort, 73% out-of-taxonomy)**: A 2026-06-21 accuracy-review run over
**7815–8037** ran a deterministic scan against `build/validate_tags.VALID_SEMANTIC`
and found **163 of 223 entries (73%)** carrying at least one out-of-taxonomy
semantic tag — a far higher density than the 01490–06925 batch P11 documents, and
a different creation cohort (the 7000–8500 band appears to share a free-form
tagging origin, distinct from the 2026-04-14 claude-opus-4-5 batch). The run
migrated only the **43** that the cross-model accuracy reviewer flagged at `error`
severity (architecture/house→building, social/speech→communication,
economy→economics, progress / 'change of state'→change); **120 entries still carry
invalid tags.** The drift families are large and mostly **1:1-mappable**, so this
is **systemic-fix territory, not per-run accuracy-review** (the reviewer surfaces
only a fraction per pass and at high adjudication cost; the deterministic detector
is the scalable instrument):
- **Free-form domain words** (no current 1:1 entry in the migration map):
  `career`, `lifestyle`, `place`, `document`, `accommodation`, `commerce`,
  `accounting`, `employment`, `logistics`, `personnel`.
- **Underscore/space variants**: `daily_life` / `daily life` → `daily-life`;
  `Japanese_cuisine` / `Japanese cuisine` → drop (entries already carry `food`).
- **Body/health splits**: `body` → `body-part`, `sleep` → `health`,
  `injury` → `health`.

**Recommended next action**: expand `build/check_tag_drift.py`'s migration map
(Tooling item 6) to cover these families, commit it, then run a
deterministic+spot-checked systemic-fix sweep over the whole 7815–8037 block **and
the adjacent ~7000–8500 creation cohort** that appears to share the origin. This
is the highest-yield migration target measured to date and is queued under the
existing `unknown-semantic-tags` backlog item.

**Update 2026-06-21 (the cohort continues unbroken into 8038–8237 — even denser)**:
A 2026-06-21 accuracy-review run over **8038–8237** (cross-model-review cursor;
phase furigana) ran the same deterministic `VALID_SEMANTIC` scan and found **177
of 200 entries (88%)** carrying ≥1 out-of-taxonomy semantic tag — **305 instances
across 162 distinct out-of-list tags** — confirming the free-form creation cohort
extends contiguously from 7815 through at least 8237 and is *denser* here than the
7815–8037 block (88% vs 73%). New distinct families seen this block beyond those
already enumerated: `loanword`, `household`, `instrument`/`equipment` (→`tool`/`music`),
`competition`, `office`/`stationery`/`documents`/`writing`, `kitchen`/`ingredient`/
`food-preparation`, `perception`/`clarity`/`meaning`/`vision` (→`cognition`),
`gardening`/`agriculture`/`plants` (→`plant-general`), `anatomy` (→`body-internal`),
`body` (→`body-part`/`health` per sense). The run migrated only a **14-entry
hand-verified slice** of the highest-confidence near-duplicates (per-entry verified,
logged in `reviews/decisions.jsonl`) and **deferred the ~240-instance long tail to
the systemic sweep** — reconfirming this is systemic-fix territory, not per-run
accuracy-review. The recommended 7000–8500 sweep should now be scoped to **at least
7815–8237** (and likely the full 7000–8500 band).

**Update 2026-06-23 (dict-wide scale quantified; the long tail has no 1:1 target and is
now being mass-escalated)**: Two findings sharpen the scope and the remedy.
- **Dict-wide count**: as of 2026-06-22, `check_tag_drift.py --check unknown-semantic`
  reports **8,698 unknown-semantic flags** dictionary-wide. A 2026-06-22 routine polish
  observation spot-measured **8459–8632 at ~95 of 174 entries (55%)** carrying
  non-`VALID_SEMANTIC` tags (ability, medical, kitchen, baseball, psychology, train, …) —
  the free-form creation cohort continues unbroken above 8237.
- **The long tail is judgment-dependent, not mechanically mappable**: a 2026-06-23
  accuracy-review over **8633–9239** found **496 not-in-list semantic tags across 323 of
  607 entries (~180 distinct off-list names**: positive, body, medical, object, aesthetics,
  quality, psychology, concept, childcare, …). Critically, `check_tag_drift`'s
  `unknown-semantic` map returns `-> None` for nearly all of them (no 1:1 target), so they
  need **per-word judgment, not a mechanical migration**. That run applied **102
  provably-safe 1:1 migrations** (plural/synonym/strict-subdomain: emotions→emotion,
  train→transportation, medical→health, etc.) across 91 entries and **escalated 394
  judgment-dependent tags across 288 entries to the curator/systemic-fix lane** (logged in
  `reviews/decisions.jsonl`). Combined with the 2026-06-21 240-flag escalation, the
  decision ledger now carries **635 flags →curator this metrics window** — the first
  large escalation event in the project (all-time →curator was 16 before 2026-06-21).

**Recommended next action (updated)**: the per-run accuracy-review budget cannot drain an
8,698-flag dict-wide backlog one ~600-entry range at a time, and the bulk of it has no 1:1
map. This needs (a) a **dedicated systemic-fix/curator pass with an expanded *curated*
migration table** (more than the deterministic 1:1 families now in `check_tag_drift.py`),
and (b) **promoting unknown-semantic from a `validate_tags.py` warning to a CI error /
pre-commit gate** so new entries stop adding to the backlog (see
[Tooling Backlog](tooling-backlog.md) → item 27). Without (b), the systemic-fix pass drains
a backlog that new-entry creation keeps refilling.

**Update 2026-06-24 (the free-form cohort continues unbroken into 9240–9456)**: A 2026-06-23
accuracy-review over **9240–9456** ran the deterministic `VALID_SEMANTIC` scan and found
**~121 of 217 entries (56%)** carrying out-of-list semantic tags — confirming the pre-March
general-tier creation cohort runs contiguously above 9239 at the same ~55% density. The run
**migrated the 35 error-severity-flagged entries** to in-list tags (5 track-and-field events
`leisure`→`sports`; `place`/`manner`/`behavior`/`location`/`physical-state`→best in-list) and
left **~86 entries still carrying out-of-list tags** (top residual offenders: `location`×11,
`behavior`×10, `urban`×5, `state`/`manner`/`social`/`place`/`degree`×4 each). The observing
run reiterates the standing recommendation: a **dictionary-wide `check_tag_drift` sweep over
the whole pre-March general range** would clear this far faster than per-range accuracy-review,
which migrates only the error-severity flags it surfaces each pass. This is the same
`unknown-semantic-tags` backlog item; the per-run accuracy-review lane is keeping the frontier
honest but cannot drain the dict-wide 8,698-flag backlog one ~200-entry range at a time
(reinforces the [Tooling item 27](tooling-backlog.md) CI-gate sequencing).

**Update 2026-06-25 (the cohort reaches a denser daily-life/errands sub-batch at ~9657–9740)**: A 2026-06-24
routine polish run reported a distinct, even-denser pocket of the same free-form creation cohort: the
**~09689–09740 daily-life/errands batch** (delivery, dining, medical, housing, mobile themes) was created with an
ad-hoc out-of-taxonomy semantic vocabulary, and **48 of 84 entries in 9657–9740 (57%)** carried invalid tags —
`daily_life` underscore form plus `restaurant`/`delivery`/`medical`/`housing`/`payment`/`service`/`lifestyle`/
`real_estate`/`device`/`phone`. The run migrated that batch to the controlled vocabulary, but the observing run
flagged that **adjacent ID ranges from the same thematic creation batch likely carry the same drift** and
recommended a confirming `check_tag_drift.py --check unknown-semantic` sweep over **9600–9800**. This is the same
`unknown-semantic-tags` backlog item — a further data point that the pre-March general-tier cohort is themed in
contiguous blocks (each errands/daily-life sub-batch shares one ad-hoc tag vocabulary), which is exactly the shape
a dictionary-wide `check_tag_drift` migration (vs. per-range accuracy-review) is best suited to drain.

**Update 2026-06-26 (the daily-life/errands cohort continues into 9741–9814; and a *new* shopping/tech cohort at 9815–9849)**: Two more themed sub-batches of the same pre-March free-form creation cohort were measured and migrated this window:
- A 2026-06-25 accuracy-review over **9741–9814** found **14/70 entries (20%)** carrying out-of-list tags, concentrated in two themed blocks — subscriptions/services/promotions at 9741–9748 (`subscription`, `service`, `promotion`, `restaurant`, `facility`, `daily_life`-underscore) and civil-paperwork at 9809–9814 (`administrative`, `documents`, `moving`, `stationery`, `legal`, `housing`, `smartphone`); all migrated to `VALID_SEMANTIC` this run.
- A 2026-06-26 new-entries run reported a **distinct, denser shopping/tech cohort at 9815–9849** (recently-created vocabulary) with **21/35 entries (60%)** carrying off-list tags (`smartphone`, `internet`, `marketing`, `retail`, `housing`, `bathing`, `delivery`, `service`, `medicine`, `environment`, `contract`); all 21 migrated to in-list tags in that run. The observing run recommends sweeping the surrounding range **and adding a note to the new-entry skill**, since entry creation in this period kept reaching for an off-vocabulary tag set.

These reconfirm the cohort's defining shape — **contiguous, theme-named sub-batches each sharing one ad-hoc tag vocabulary** — and that per-range migration keeps the frontier honest but cannot drain the dict-wide backlog (see the enforcement note below for why fresh inflow is now gated). The recommended single systemic-fix `check_tag_drift.py --check unknown-semantic` sweep over ~9600–9850 still stands.

**Update 2026-06-26 (enforce-side shipped — the off-vocab ratchet now blocks *new* drift in CI)**: A 2026-06-25 tooling-fix session closed the inflow half of this problem (the [Tooling item 27](tooling-backlog.md) sequencing). `validate_tags.py` previously only *warned* on out-of-`VALID_SEMANTIC` tags and CI ran only `validate.py` (schema), so the cohort passed CI silently. The session re-measured the live dict-wide scope at **8,267 instances / 6,759 entries / 1,109 distinct tags** and added a **baseline ratchet** — `build/data/unknown_semantic_baseline.json` + `validate_tags.py --check-no-new-unknown`, now a CI step — that fails only when an entry introduces a *new* off-vocab tag, leaving the legacy tail to the gradual accuracy-review/systemic-fix migration. Regenerate the baseline after each migration batch with `--write-unknown-baseline`. This is the partial-and-correctly-sequenced form of Tooling item 27: a hard *error* on the whole legacy tail would block legitimate work on 6,759 existing entries, so the ratchet gates inflow now and the full error-gate flip waits on the curated-migration drain. Documented in [Schema Tag Reliability](../topics/schema-tag-reliability.md). No mass content migration was done in that session — that stays the gradual lane's job.

**Update 2026-06-28 (the free-form cohort reaches the 10400–10700 band — and the reviewer misses ~9 even where it migrates 64)**: Two 2026-06-27 accuracy-review observations push the mapped cohort far above the previously-documented ~9849 ceiling, into the **10xxx** general-tier batch:
- A **10469–10527** sub-batch (created onomatopoeia/adverbs/adjectives) carries an ad-hoc out-of-taxonomy vocabulary — `texture-quality`, `degree-extent`, `emotion-feeling`, `action-physical`, `manner-style`, `quality-evaluation`, `state-change` — with **~50 of 100 entries in 10450–10549** carrying a tag not in `VALID_SEMANTIC`. The accuracy-review migrated this range; adjacent batch blocks (10550+ and similar) very likely share the density.
- A **10550–10715** accuracy-review caught off-vocab tags well (**64 migrated**) but **missed ~9 in the same range** — `emotion-feeling` on 10587/10594/10629/10630, `social` on 10636/10661, `marriage` on 10617, `culture-tradition` on 10691, `action-physical`/`position` on 10613. This is the key new diagnostic: **the reviewer-driven mode leaves a residue even in ranges it has "reviewed,"** so the deterministic `check_tag_drift.py --check unknown-semantic` sweep is still needed to clear unflagged off-vocab drift in nominally-reviewed ranges, not just ahead of the frontier. Reinforces the standing recommendation (a dict-wide deterministic sweep + the [Tooling item 27](tooling-backlog.md) CI gate) over per-range accuracy-review, and confirms the contiguous free-form creation cohort runs at least through 10715. Same `unknown-semantic-tags` backlog item.

**Update 2026-06-28 (the cohort reaches the 10700–11000 katakana/slang/loanword block — a dense, contiguous pocket worth a single scoped sweep)**: Two 2026-06-28 accuracy-review observations push the mapped cohort up another ~300 IDs and pin down a concentrated cluster:
- A **10716–10887** accuracy-review found **45 of 67 tag flags** were off-vocab semantic tags on the 10700–10800 katakana/slang/loanword block (`housing-architecture`, `discourse-connector`, `food-sweets`, `shopping-product`, …) — entries created with a richer-but-off-list tag vocabulary; all migrated. The `general`-too-broad family (12) and formality flags (2) were the usual reviewer noise (rejected), and furigana screening was 0/9 (rendaku/okurigana/alt-reading FPs).
- A **10888–10947** range (spot-measured during a furigana phase) carried off-taxonomy tags on **25 of 60 entries** in a tight 10905–10934 pocket — a **2026-02 creation batch by claude-opus-4-6** with a pre-taxonomy vocabulary: `abstract-concept`→abstract ×9, `people-personality`→personality ×6, `food-ingredient`/`food-dish`/`food-fruit`→food, `nature-plant`→plant-general, `nature-geography`→geography, `place-description`/`people-description`/`body-action`→descriptive/action, `commerce`→business, `group`→society, `reasoning`→cognition, `time`→time-general; all migrated this window.

Together these confirm the free-form cohort runs contiguously through at least **10947**, with the 10700–11000 band a particularly dense, mostly-1:1-mappable katakana/loanword pocket. Both observing runs recommend **a single scoped `check_tag_drift.py --check unknown-semantic` sweep over 10700–11000** rather than chipping at it 25–67 entries per accuracy-review pass — the same `unknown-semantic-tags` backlog item, and another data point that per-range review keeps the frontier honest but cannot drain the dict-wide backlog (reinforces [Tooling item 27](tooling-backlog.md)).

**Update 2026-06-30 (the cohort reaches the 11300s 不-/中-/下-/両- compound band)**: A 2026-06-30 accuracy-review run pushed the mapped cohort into the **11300s**, where the off-vocab drift clusters in negative/positional kanji-prefix compounds (不-, 中-, 下-, 両-). The recurring families are mostly **1:1-mappable**: `quality`→`descriptive`, `position-direction`→`direction`, `people`→`person`, `place`→`geography`, plus one-offs (`information`→`cognition`, `emotion-feeling`→`emotion`, `rank`→`society`, `nature-water`, `time-manner`). The run migrated the genuine cluster (**24 applied / 11 rejected** — the rejects are the in-list `general`-too-broad narrowness family, Tooling item 17). The observing run reiterates the standing recommendation: fold these families into `check_tag_drift.py`'s migration map (Tooling item 6) and clear the band with a deterministic `--check unknown-semantic` sweep rather than the monthly per-range accuracy-review cadence — same `unknown-semantic-tags` backlog item, another data point that the free-form/off-vocab cohort runs contiguously well above 11000.

**Update 2026-07-01 (the cohort reaches the 11500s — a dense ~Feb-2026 claude-opus-4-6 batch)**: A 2026-07-01 accuracy-review run over **11515–11553** found **26 of ~72 entries** carrying at least one tag absent from `VALID_SEMANTIC` — a finer, more granular off-taxonomy tag set than the earlier bands, pointing to the same early batch-creation era (~Feb 2026, `ai_model: claude-opus-4-6`) already documented at 10905–10934. The offending tags were an over-specified hyphenated vocabulary: `action-physical`, `action-consumption`, `action-addition`, `action-repair`, `event`, `sensation`, `work-process`, `deception`, `crime`, `sign-indication`, `quantity-comparison`, `quantity-change`, `religion-buddhism`, `religion-philosophy`, `person-occupation`, `status-rank`, `quality-aesthetic`, `quality-positive`, `cause-reason`, `origin`, `space-room`, `economics-price`, `business-operation`, `politics-diplomacy`, `location`, `behavior`, `attitude`. All migrated 1:1 to in-list tags this run (`action-*`→`action`, `religion-*`→`religion`, `quality-*`→`descriptive`, `person-occupation`→`occupation`, `location`→`geography`, `behavior`/`attitude`→`descriptive`, etc.). The observing run recommends a **targeted systemic-fix sweep over 11500–12500** with `build/validate_tags.py --check-no-new-unknown`, since this granular hyphenated tag set is likely shared across the surrounding claude-opus-4-6 batch. Same `unknown-semantic-tags` backlog item; another data point that the free-form/off-vocab cohort runs contiguously well above 11300, and that its tag vocabulary shifts by creation batch (the 11500s batch used compound `noun-subtype` names rather than the free-form domain words seen lower down).

**Update 2026-07-08 (the cohort reaches the 12507–13199 band — a dense off-list pocket that needs an expanded migration map, not per-range review)**: Two 2026-07-06/08 accuracy-review runs pushed the mapped cohort into the **12507–13199** range and quantified how much of it needs curator judgment rather than a 1:1 map:
- A **12507–12673** run migrated **39** off-vocab tags. The 12520–12577 sub-band is a single creation batch that systematically used compound off-vocab tags — `action-construction`, `action-creation`, `action-coercion`, `thought-cognition`, `thought-intention`, `society-role`, `society-welfare`, `society-population`, `culture-traditional-arts`, `abstract-concept`, `language-writing`, `place-general`, `space-area`, `nature-landscape`, `quality-strength`, `attitude-stance` — the same `noun-subtype` compounding as the 11500s batch, migrated to in-list parents.
- A **12674–13199** run flagged **121 of 526** entries on `tags`; **65** carried genuinely off-list semantic tags (place, war, degree, quality, material, crime, information, sensation, …). **28** were auto-migrated via a provably-safe hyponym→parent map; **37** had no safe 1:1 target and were escalated to `reviews/needs_curator.txt` for per-entry judgment.

The new datum is that this band's long tail is **judgment-dependent** (37 curator escalations in one run), so per-range accuracy-review only partially drains it. Both observing runs recommend a **dedicated systemic-fix pass with an expanded migration map** — `degree`→`quantity`/`general`, `place`→`geography`/`building`, `quality`→`evaluation`, `information`→`cognition`/`communication` — over 12507–13199 and its adjacent same-signature batches, folded into `check_tag_drift.py` (Tooling item 6). Same `unknown-semantic-tags` backlog item; the cohort is now confirmed contiguous well past 13000, and the escalation count is the metric to watch (it feeds the [Quality Metrics](../topics/quality-metrics.md) escalation trend).

**Update 2026-07-09 (the 13200–13299 death/crime/martial-arts cohort — six clean 1:1 mappings to add to the migration map)**: A 2026-07-09 accuracy-review over **13200–13299** (a death/crime/martial-arts vocab cluster) migrated a recurring set of off-taxonomy tags that, unlike the 12674–13199 judgment-dependent tail, are **clean context-independent 1:1 mappings**: `death`→`existence`, `crime`→`law`, `martial-arts`→`sports`, `writing`→`language`, `sport`→`sports`, `body`→`body-part`. They recurred across ~11 entries in the range (13224/13225/13226/13236/13237/13240/13241/13243/13244/13247/13248). None are yet in `check_tag_drift.py`'s `TAG_MIGRATION`, so this is a concrete, safe expansion of the migration map ([Tooling item 6](tooling-backlog.md) update 2026-07-09) that would let `--check unknown-semantic` auto-detect and the systemic-fix mode auto-migrate them dictionary-wide — exactly the deterministic-over-per-range-review argument this priority has made since the 7000–8500 cohort. Same `unknown-semantic-tags` backlog item; the free-form/off-vocab cohort now confirmed contiguous into the 13200s.

**Update 2026-07-10 (the 13300–13549 block is uniformly ~40% off-vocab — the strongest single-batch case yet for a dedicated systemic-fix pass)**: Two 2026-07-09/10 accuracy-review runs measured the density across the whole 13300s block and found it consistent and high: a **13300–13349** run migrated **20 of 50 entries (40%)** and a **13350–13549** run migrated **46 of 200 entries (23%)** carrying off-vocabulary semantic tags, all mapped 1:1 to in-list tags this window. The recurring families are the now-familiar `noun-subtype`/`action-subtype` compound vocabulary plus a batch-specific nature/abstract set: `motion`→`movement`, `nature-water`/`nature-weather`/`nature-geology`/`nature-ocean`→`nature`, `action-general`→`action`, `house`→`building`, `nature-plant`→`plant-general`, `season`→`time-season`, `quality`→`abstract`/`descriptive`, `spatial`→`size`, `conflict`→`action`, `food-cooking`→`food`, `abstract-concept`→`abstract`, and the `*-concept`/`*-speech` families. Both observing runs independently reached the same conclusion the P20 chain has drawn since the 7000–8500 cohort — **the whole 13xxx block (and likely adjacent ranges) is a single mostly-1:1-mappable off-vocab creation batch that a dedicated `check_tag_drift.py --check unknown-semantic` systemic-fix sweep would clear far faster than incremental per-range accuracy-review**, which chips ~20–46 entries at a time at high adjudication cost. This is the same signature and recommendation as the 12507–13199 band above, now confirmed contiguous through **13549**. Same `unknown-semantic-tags` backlog item.

**Update 2026-07-14 (the cohort confirmed contiguous into the 14000s; the systemic-fix mode migrated a 14387–14899 pocket; and the ~6,235-entry dict-wide residue restated)**: A 2026-07-13 systemic-fix run (working the furigana-wrapper item but capturing tag drift in its accuracy-review self-check window) migrated **19 legacy off-vocab semantic tags** across **14387–14899** — place, conflict, relation, time, medicine, transport, household, philosophy, interpersonal, quality — all 1:1-mappable to in-list tags, confirming the free-form/off-vocab creation-batch cohort runs contiguously into the 14000s. The observing run put the dict-wide residue at **~6,235 entries still carrying baselined off-vocab tags** and reiterated the standing conclusion of this whole priority: a single `build/check_tag_drift.py --check unknown-semantic` **systemic-fix sweep with the expanded migration map would migrate them far faster than the accuracy reviewer surfacing them one range at a time** (which, per [Tooling item 17](tooling-backlog.md), also drags ~4× the adjudication cost through the in-list-narrowness noise on these ranges). Same `unknown-semantic-tags` backlog item; reinforces [Tooling item 27](tooling-backlog.md) (promote unknown-semantic to a CI error once the migration drain lands). A separate small P20 instance the same window: **08788 マタハラ** tagged `social-issues` (→`society`) — see the [P11](cleanup-backlog.md#priority-11-batch-creation-semantic-tag-transportation-misapplied) harassment-cluster update 2026-07-14.

**Update 2026-07-15 (the cohort reaches the 15100s; a 15100–15153 accuracy-review migrated ~30/54)**: A 2026-07-15 accuracy-review over **15100–15153** found **~30 of 54 entries** carrying off-vocabulary semantic tags — `people`, `body`, `degree`, `sensation`, `manner`, `behavior`, `place`, `state`, `substance`, `classification`, `housing`, plus a run of compound coinages (`administrative-procedure`, `achievement-success`, `social-behavior`) — and migrated them to in-list tags in-run. This range predates the closed-vocabulary tag policy, extending the contiguous off-vocab creation-batch cohort from the already-mapped 13xxx–14xxx blocks into the **15000s**; the observing run recommends a confirming `check_tag_drift.py --check unknown-semantic` systemic-fix sweep over **15000–15500** to clear the neighbours the sequential accuracy-review lane hasn't reached. Same `unknown-semantic-tags` backlog item; the deterministic-sweep-beats-per-range argument (with the ~6,235-entry dict-wide residue) is unchanged.

**Update 2026-07-18 (the cohort reaches the 15567–15766 band — ~45 genuine off-vocab migrations at a 28% flag rate)**: A 2026-07-17 accuracy-review over **15567–15766** flagged **56 of 200 entries (28%)** on `tags`, above the 20% reviewer-noise line. The breakdown is the now-standard two-regime split: **~45 genuine off-vocab semantic tags** (`object`, `legal`, `behavior`, `medical`, `housing`, `description`, …) migrated to in-list tags in-run — a real, recurring quality issue in this ~2026-03 creation band that predates closed-vocabulary enforcement — versus **~15 low-value in-list `general`-too-broad narrowness substitutions** the reviewer keeps proposing (rejected per §A; see [Tooling item 17](tooling-backlog.md)). The observing run again recommends tuning `review_accuracy.py`'s tags prompt to suppress the in-list narrowness family and focus on the off-vocab tags that are the genuine signal. This extends the contiguous off-vocab creation-batch cohort from the 15100s into the **15700s**; same `unknown-semantic-tags` backlog item, same deterministic-sweep-beats-per-range conclusion. (Furigana screening over the same band ran 19/191, 100% documented false-positive families — okurigana splits, prompt-context truncation, contextual readings like お腹→なか — deep pass skipped per the known-noise shortcut; see [Tooling item 24](tooling-backlog.md).)

**Update 2026-07-18 (second) (the cohort runs contiguous through 16166 — ~35–39% off-vocab across two back-to-back accuracy-review blocks)**: Two 2026-07-18 accuracy-review runs measured the next contiguous slice above the 15700s and found the same dense, mostly-1:1-mappable off-vocab creation-batch signature:
- A **15767–15966** run flagged **85 off-vocab semantic tags across 76 of 197 entries (~39%)** — all `claude-opus-4-6` batch creations carrying the familiar pre-taxonomy vocabulary (`quality`, `thought`, `writing`, `social`, `body`, `time`, `people`, `manner`, …) — migrated 1:1 in-run.
- A **15967–16166** run flagged **~30% of entries (60 of 199)** carrying off-vocabulary tags (`body`, `social`, `place`, `sport`, `animal`, `time`, `thought`, `manner`, `spatial`, `quality`), all 1:1-migratable to in-list tags; the 15900–16200 block "looks systematically pre-enforcement" (created ~2026-03).

Both observing runs independently reach the same conclusion the P20 chain has drawn since the 7000–8500 cohort: the whole **15000–17000 band is a single mostly-1:1-mappable off-vocab creation batch that a dedicated `build/check_tag_drift.py --check unknown-semantic` systemic-fix sweep would clear far faster than incremental per-range accuracy-review** (which chips 60–85 tags at a time at ~4× adjudication cost through the in-list-narrowness noise, [Tooling item 17](tooling-backlog.md)). Cohort now confirmed contiguous through **16166**; the dict-wide `unknown-semantic` residue stands at **7,323** (detector 2026-07-18, down from 7,505 on 2026-07-16 as this window's migrations landed). Same `unknown-semantic-tags` backlog item; reinforces [Tooling item 27](tooling-backlog.md) (promote unknown-semantic to a CI error once the curated-migration drain lands).

**Update 2026-07-20 (the cohort reaches the 16424–16623 band — a dense 92/200 off-list pocket)**: A 2026-07-20 accuracy-review over **16424–16623** found a **dense block of 92 of 200 entries (46%)** carrying off-list semantic tags from an older batch-creation cohort — `social`, `medical`, `linguistics`, `food-drink`, `sport`, `body-part` (e.g. `body-type` on 体型), and similar free-form/compound tags — and migrated them to `VALID_SEMANTIC` in-run (98 applied / 19 rejected that run, the rejects the standing in-list `general`-too-broad narrowness family). This extends the contiguous off-vocab creation-batch cohort from the already-mapped 15767–16166 block into the **16400–16600s** (with a short reviewed gap around 16167–16423). The observing run reiterates the standing conclusion of this whole priority: **adjacent ranges above the polish frontier likely carry the same drift, and a single `build/check_tag_drift.py --check unknown-semantic` systemic-fix sweep would clear it faster than per-range accuracy-review**. Same `unknown-semantic-tags` backlog item; the dict-wide `unknown-semantic` residue stands at **7,211** (detector 2026-07-20, down from 7,323 on 2026-07-18 as this window's migrations land). Reinforces [Tooling item 27](tooling-backlog.md) (promote unknown-semantic to a CI error once the curated-migration drain lands).

**Update 2026-07-21 (the cohort runs contiguous through 16900 — and 16711–16900 is the densest pocket yet, with a judgment-dependent tail that has no clean 1:1 target)**: Two 2026-07-21 accuracy-review blocks measured the slice just above the 16424–16623 pocket and found the off-vocab creation-batch signature continuing, denser than ever:
- A **16624–16710** run flagged **44 of 87 entries (~51%)** carrying off-vocabulary semantic tags (`household`, `object`, `commerce`, `literature`, `social`, `time`, `body`, `game`, …), migrated to `VALID_SEMANTIC` in-run.
- A **16711–16900** run flagged **92 of 173 entries (~53%)** — the densest off-vocab pocket the P20 chain has measured. **54 were auto-migrated in-run via safe 1:1 synonym renames** (`time`→`time-general`, `description`→`descriptive`, `transport`/`vehicle`→`transportation`, `people`→`person`, `medicine`→`health`, `animal`→`animal-general`, `psychology`/`thinking`/`logic`/`perception`→`cognition`, `position`→`direction`, `culture-traditional`→`culture`, `arts`/`craft`→`art`, `life`/`lifestyle`→`daily-life`, `crime`→`law`, `government`→`politics`, `calendar`/`holiday`→`time-general`, `season`→`time-season`, `social`→`society`, `property`→`finance`, `food-eating`→`consumption`), but **47 entries still carry judgment-dependent off-vocab tags with no clean 1:1 target** (`body`, `state`, `degree`, `gift`, `effort`, `achievement`, `ceremony`, `celebration`, `interpersonal`, `household`, `food-cooking`/`ingredient`/`drink`, `material`, `sound`, …) — these need per-entry systemic-fix adjudication, not a mechanical rename. This is the same batch-creation-cohort signature with a consistent off-vocab vocabulary; the observing run recommends a **targeted systemic-fix sweep of 16700–17250** (with the expanded migration map for the 1:1 families and per-entry judgment for the residue) to clear most of it faster than the per-range accuracy-review lane. Cohort now confirmed contiguous through **16900**; same `unknown-semantic-tags` backlog item, same deterministic-sweep-beats-per-range conclusion, reinforcing [Tooling item 27](tooling-backlog.md).

**Update 2026-07-22 (the cohort runs contiguous into 17085 — a 45/150 off-list pocket migrated in-run; detector 7,103→7,041)**: A 2026-07-22 accuracy-review over the next contiguous slice found the off-vocab creation-batch signature continuing just above the 16900 mark: **16936–17085 carried off-vocabulary semantic tags on 45 of 150 entries (~30%)** — `food-drink`×8, `body`×4, `social`×3, plus architecture / service / community / writing / commerce / mathematics and similar free-form/compound tags — all migrated to in-list `VALID_SEMANTIC` in-run. This extends the contiguous off-vocab cohort from the 16711–16900 densest-pocket band into the **17000s**, consistent with the observing run's read that "ranges just above ~16900 look like a batch-creation cohort with a pre-taxonomy tag vocabulary" — reinforcing the standing recommendation for a **targeted `check_tag_drift.py --check unknown-semantic` systemic-fix sweep of 16700–17250** (the same window the 2026-07-21 update proposed, now with a confirmed second dense block inside it). The dict-wide `unknown-semantic` residue stands at **7,041 flags across 5,718 entries** (detector 2026-07-22, down from 7,103 on 2026-07-21 as this window's migrations land). Same `unknown-semantic-tags` backlog item; reinforces [Tooling item 27](tooling-backlog.md).

**Update 2026-07-23 (the cohort runs contiguous into 17086–17202 — a dense 53/117 off-list pocket migrated in-run)**: A 2026-07-22 accuracy-review over **17086–17202** found **53 of 117 entries (~45%)** carrying semantic tags outside `VALID_SEMANTIC` and migrated all 53 to in-list tags in-run — extending the contiguous off-vocab creation-batch cohort just above the 16936–17085 block into the 17200s. The off-list families were the now-familiar free-form set: `human-relations`, `motion`, `disaster`, `environment`, `medical`/`medicine`, `industry`, `competition`, `hobby`, `literature`, `house`, `object`, `material`, `place`, `social`, `body`, `sensation`, `grammar`, `formal-writing`, `keigo`, `behavior`, `children`, `people`, `time` — nearly all cleanly 1:1-mappable (the observing run's suggested additions to `check_tag_drift.py`'s `TAG_MIGRATION` are recorded in the [Tooling item 6](tooling-backlog.md) update 2026-07-23). The run reiterated the standing conclusion of this whole priority: **adjacent ranges from the same creation batch (roughly 16000–18000) likely carry the same drift, and a single `check_tag_drift.py --check unknown-semantic` systemic-fix sweep across that band would clear it faster than the accuracy-review frontier**. Same `unknown-semantic-tags` backlog item; reinforces [Tooling item 27](tooling-backlog.md).

**Update 2026-07-24 (the cohort runs contiguous through 17203–17560 — two more dense off-list pockets migrated in-run)**: A 2026-07-23 accuracy-review continued the sweep above 17202 and found the off-vocab creation-batch signature unbroken: **17203–17301** carried a high density of off-vocab semantic tags (`time`, `thinking`, `decision`, `learning`, `body`, `people`, `relationships`, `space`, `behavior`, `news`, `vehicle`, `transport`, `cleaning`, `manufacturing`, `life-stage`, `documents`, `energy`, `infrastructure`, `writing`, `calligraphy`, `academic`, `martial-arts`, `hospitality`, `position`, `place`, `house`, `sensation`, `time-frequency`) — 30 entries migrated in one run — and **17374–17560** carried a further dense block (**56 entries / 76 invalid tags in one 250-ID range**: `medicine`, `culture-tradition`, `social-interaction`, `stationery`, `body-sensation`, `commerce`, `writing`, `place`, `degree`, …), migrated to in-list tags in the same run. This extends the contiguous off-vocab cohort from the 17086–17202 block through **17560**, reconfirming the whole ~16000–18000 band predates closed-vocabulary enforcement. The dict-wide `unknown-semantic` residue stands at **6,875 flags** (detector 2026-07-24, down from 6,983 on 2026-07-23 as this window's migrations land) with semantic-mismatch 809 alongside. Same `unknown-semantic-tags` backlog item; the observing runs again recommend a **dedicated `check_tag_drift.py --check unknown-semantic` systemic-fix sweep of the 17000–17999 band** over incremental per-range accuracy-review, reinforcing [Tooling item 27](tooling-backlog.md).

**Update 2026-07-25 (the cohort runs contiguous into the 17561–17760 band — 75 entries migrated in-run; detector 6,875→6,721)**: A 2026-07-24 accuracy-review continued the sweep above 17560 and found the off-vocab creation-batch signature unbroken into the **17561–17760** band, with the now-standard free-form pre-taxonomy vocabulary — `celestial`, `ability`, `memory`, `martial-arts`, `culture-tradition`, `location`, `place`, `land`, `property`, `equipment`, `audio`, `housing`, `rooms`, … — and **migrated 75 entries** to in-list `VALID_SEMANTIC` tags in the same run. This extends the contiguous off-vocab cohort from the 17203–17560 block through **17760**; the observing run notes the broader **17000–17700 band likely needs the same treatment** and reiterates the standing conclusion of this whole priority — a **dedicated `check_tag_drift.py --check unknown-semantic` systemic-fix `unknown-semantic` batch over the 17000–17999 band would clear it faster than incremental per-range accuracy-review**. The dict-wide `unknown-semantic` residue stands at **6,721 flags across ~10,060 entries** (detector 2026-07-25, down from 6,875 on 2026-07-24 as this window's migrations land; semantic-mismatch 813, sole-general 3,825 alongside). Same `unknown-semantic-tags` backlog item; reinforces [Tooling item 27](tooling-backlog.md).

**Update 2026-07-25 (second run of the day — the cohort continues into 18250–18300; detector 6,721→6,696)**: A 2026-07-25 accuracy-review over the 17911–18345 band reported the off-vocab cluster continuing into the **18250–18300** block (`security`, `vision`, `speech`, `group`, `tourism`, `place`, `posture`, `strategy`, `event`, `shape`, `body`, `biology`, `reading`). The observing run adds a **throughput judgment worth recording**: the `tags` dimension of `review_accuracy.py` "reliably surfaces them and the migrations are unambiguous, so this is the cheapest remaining lever on the off-vocab backlog." That is a *qualified* counterpoint to this priority's standing recommendation — the dedicated `check_tag_drift --check unknown-semantic` sweep is still the higher-throughput instrument per dollar, but where an accuracy-review is already pointed at a band, its tag flags convert to migrations at near-100% and should always be worked rather than deferred to the eventual sweep. Dict-wide `unknown-semantic` residue now **6,696** (detector 2026-07-25 second reading, down from 6,721 earlier the same day; total `tag_drift` 11,339 across 10,037 entries — sole-general 3,823, semantic-mismatch 813, concrete-noun-domain-mismatch 6, proverb-idiom-mismatch 1). Same backlog item; reinforces [Tooling item 27](tooling-backlog.md).

**Update 2026-07-26 (the cohort runs unbroken through 19200 — and the decisive measurement that the *model* is the wrong detector for this class)**: Two sweeps this cycle extend the cohort and settle a method question.

**Extent.** 18550–18660 came back dense with off-vocab tags (location, people, place, thing, object, commerce, character, thought, quality, organization, event, method, desire, judgment, assistance, environment, degree) — **37 migrated in-run from reviewer flags alone**. The next sweep, over **18653–19200**, found **51 of 548 entries (9.3%)** carrying tags absent from `VALID_SEMANTIC` (`body`, `transport`, `time`, `thought`, `interpersonal`, `event`, `commerce`, `crime`, `state`, …). The contaminated creation-batch cohort is therefore contiguous from the 15000s (2026-07-18 update) through **19200** with no clean gap.

**Method — the finding that should change how every accuracy-review run starts.** In that same 548-entry range the cross-model reviewer caught **32 of the 51**. A deterministic scan of `metadata.tags.semantic` against `VALID_SEMANTIC` found **all 51, in seconds, for free**. The model missed 37% of a defect class that is decidable by set membership.

> **Run the deterministic off-vocab scan first in every accuracy-review run, and treat the model's tag flags as corroboration rather than as the detector.**

`build/check_tag_drift.py --check unknown-semantic` already implements the scan — nothing needs building. What is missing is the **run-level habit**, which belongs in routine2.md §A step 3 (do the free scan, migrate the 1:1 cases, *then* spend model budget on the residue). This also explains part of the chronic tag-dimension noise measured in [Tooling 17](tooling-backlog.md#17-accuracy-review-prompt-suppress-general-tag-noise-false-positives): the reviewer spends its attention proposing in-list narrowness substitutions while under-detecting the one tag defect that actually matters.

**Recommended next sweep**: `unknown-semantic` over **18500–19000**, which the 2026-07-25 run flagged as clearable far faster by systemic-fix than by accumulating accuracy-review flags.

**Update 2026-07-27 (the band measures 50% of *entries* at 19701–19950 — and the ~50 safe renames each sweep re-derives belong in `TAG_MIGRATION`)**: The 2026-07-27 accuracy-review over **19701–19950** found **124 of 250 entries (49.6%)** carrying at least one tag outside `VALID_SEMANTIC` — **143 occurrences across 83 distinct off-list tags**. The cross-model `tags` dimension produced **130 of the run's 131 flags** in this band, and essentially all were applicable: "tag not in the list" is true by construction, not a judgment call. (Window `tags` apply-among-decided: 71.1% — see [quality-metrics](../topics/quality-metrics.md).)

The operational finding is that **the model is the wrong instrument for most of this work**. The large families are unambiguous 1:1 synonym renames — `time`→`time-general`, `body`→`body-part`, `thought`→`cognition`, `social`→`society`, `medical`/`medicine`→`health`, `people`→`person`, `description`→`descriptive`, `transport`→`transportation`, `grammar`→`grammatical`, `food-drink`/`food-and-drink`→`food` — of which `check_tag_drift.py`'s `TAG_MIGRATION` map covers only **nine**. At ~250 entries per accuracy-review run this band alone would take ~20 runs; a mapped deterministic sweep plus per-entry review of the ambiguous residue (~7% of occurrences) could clear it in a few. Dictionary-wide scope is unchanged in kind and large in size: `validate_tags.py --check-no-new-unknown` reports **5,109 entries / 6,325 tolerated off-vocab uses** still baselined, and `check_tag_drift.py --summary` counts **6,325 unknown-semantic** flags this refresh.

The genuinely judgment-dependent residue splits in two, and neither part is a rename: **compound tags with no in-list synonym** (`safety`, `logic`, `degree`, `object`, `deception`, `event`, `physical`, `material`, `sensation`, `craft`, `quality-*`), and **labels that are not semantic categories at all** (`figurative`, `loanword`, `yojijukugo`) which should simply be dropped. Filed as a map extension to [Tooling item 6](tooling-backlog-resolved.md#6-tag-drift-detector); promoting the mapped portion to a dedicated `systemic-fix` item is the recommended next step.

**Update 2026-07-28 (the band holds at ~44% into 19951–20450, and the *unmappable* residue is now the larger half)**: A 2026-07-28 accuracy-review over **19951–20450** found **221 of 498 entries (44%)** carrying at least one off-vocabulary semantic tag — the cohort is contiguous from 19701 through 20450 at 44–50% of entries, and the observing run calls it "the single largest quality defect in this ID band."

The new datum is the **mappable/unmappable split, which has inverted**. Of the 221 entries, only **99** had a 1:1 migration target (the official `TAG_MIGRATION` map plus orthographic variants such as `food-drink`→`food`); **129 need a taxonomy decision** and cannot be swept. Earlier bands ran the other way — the 2026-07-27 measurement at 19701–19950 put the judgment-dependent residue at ~7% of occurrences. Two readings are consistent with that, and they have different consequences:

- **The 19951+ creation batch used a genuinely different tag vocabulary** from the 19701–19950 one, in which case the residue is a one-band problem and the ~50-rename `TAG_MIGRATION` extension already filed under [Tooling item 6](tooling-backlog-resolved.md#6-tag-drift-detector) still clears most of what lies beyond it.
- **The map extension has been absorbing the easy families as it grows**, so what is left in each successive band is increasingly the hard tail. On this reading the mapped-sweep strategy has a natural stopping point, and the curator taxonomy decision (which off-vocab tags become in-list, which get dropped, which get a nearest-in-list home) becomes the binding constraint rather than tooling.

Distinguishing them is cheap and worth doing before the next sweep is sized: run `check_tag_drift.py --check unknown-semantic` over 19701–20450 and compare the *distinct off-list tag sets* of the two halves. If they overlap heavily, the second reading holds and the taxonomy decision should be escalated to the curator ahead of further migration runs.

**Update 2026-08-02 (dictionary-wide measurement — the shipped map has 660 unapplied hits, and the tail says the map strategy stops near half)**: The 2026-08-02 wiki harvest measured the whole population directly rather than band by band, which answers the 2026-07-28 question above and reframes the sequencing.

**Population**: **4,900 off-vocabulary instances across 3,874 entries and 818 distinct labels.** The distribution is far flatter than any single band suggested — 345 labels occur exactly once, only 199 occur five times or more, and the top 50 labels account for just 48.4% of instances.

| Instrument | Labels | Instances covered | Share |
|---|---|---|---|
| `TAG_MIGRATION` **as shipped today** | 9 | **660** | **13.5%** |
| Shipped 9 + the 22 mappings proposed in the 2026-08-01 observations | 31 | 1,365 | 27.9% |
| A curated map over the top 50 labels | 50 | 2,370 | 48.4% |
| The remaining tail | 768 | 2,530 | 51.6% |

**The first row is the finding.** `TAG_MIGRATION` has covered `time`→`time-general` (204 live instances), `people`→`person` (129), `social`→`society` (73), `medical`/`medicine`→`health` (95), `transport`→`transportation` (52), `description`→`descriptive` (51), `animals`→`animal-general` (34) and `economy`→`economics` (22) since it shipped — and all 660 are still in the corpus. Meanwhile successive accuracy-review runs have been migrating 35–104 tags apiece by paid LLM review, re-deriving decisions the map already encodes. **A deterministic sweep of the nine mappings already in the repo is free, needs no judgment, and clears more instances than the last ten LLM runs combined.** It should run before any further map extension is debated.

**Where the residue sits settles the "reviewed ranges are clean" question**: 79 instances (1.6%) below the polish frontier, **2,290 (46.7%) inside 6739–23607 — the band accuracy-review has already swept** — and 2,531 (51.7%) above the un-reviewed frontier at 23608. Reviewer-driven migration leaves roughly as much behind in the ranges it covered as sits in the ranges it has never seen. The 2026-06-28 observation that a 10550–10715 review "migrated 64 but missed ~9" was not a local miss; it is the dictionary-wide rate. The deterministic sweep should therefore run over the **whole** corpus, not just ahead of the frontier.

**And the tail settles the 2026-07-28 fork** in favour of the second reading: with 818 labels and half the population outside the top 50, the mapped-sweep strategy has a natural ceiling near 50%. Extending the map past the top ~50 labels buys less per entry added, and what remains is not a rename problem — it is the curator taxonomy decision (which off-vocab labels join `VALID_SEMANTIC`, which map to a nearest in-list home, which are not semantic fields at all and get dropped). **Recommended sequencing: (1) sweep the shipped nine, dictionary-wide; (2) extend the map to the top ~50 labels and sweep again; (3) escalate the ~2,500-instance tail as one taxonomy decision rather than 768 individual ones.** Steps 1 and 2 are `systemic-fix` work; step 3 is not Routine work at all.

**Update 2026-08-02 — step 2's map splits into two provably different classes, and `drop` is the correct default for one of them.** A 2026-08-02 accuracy-review run (23608–23907) built a migration map by hand, caught its own first draft producing wrong destinations, and reported the distinction:

- **Forced renames** — the destination is determined by the tag *name alone*, with no reference to the entry: `medicine`→`health`, `linguistics`→`language`, `animals`→`animal-general`, `transport`→`transportation`. These are the shipped nine plus their obvious siblings, and a sweep cannot get them wrong.
- **Context-dependent labels** — `academic`, `safety`, `environment`, `winter`, `conflict`, `industry`, `bureaucracy`, `department`, `statistics`, `innovation` — have **no entry-independent destination**. The run's first-draft map produced `education` for 立証 "proof", `nature` for 焼却炉 "incinerator", `time-season` for ゲレンデ "ski slope", and `business` for 溶鉱炉 "blast furnace": four wrong claims from four plausible-looking map rows.

**The asymmetry that resolves it: dropping an off-vocabulary tag never adds a false claim, while migrating one can.** An entry that loses `environment` is under-tagged; an entry that gains `nature` is wrong. So for the context-dependent class the safe default is **drop**, and migration should be reserved for the cases where the destination is forced. That converts most of step 3's "taxonomy decision" into a mechanical drop plus a much smaller list of labels genuinely worth admitting to `VALID_SEMANTIC` — and it means step 2 should extend the map only with forced renames, not with the top 50 by frequency.

### Update 2026-08-03 — the drop-vs-migrate rule survived its first deliberate test

The 2026-08-03 accuracy-review run (24501–25100) applied the asymmetry above as a *procedure*
rather than a principle: it split the block's 138 off-vocabulary labels into **forced renames**
(destination follows from the label itself) and **context-dependent labels** (destination depends
on the entry), inspected every entry in the second class before choosing, and then **re-audited
the finished diff against the entries**.

The audit caught **8 wrong or weak destinations that the generic map had produced** — the clearest
being `place`→`building`, which turned **パリ** into a building — plus `environment`→`nature` on
焼却場 (an incinerator plant is not about nature) and `material`→`nature` on 銅板. **Every one was
in the context-dependent class; zero forced renames were wrong.** The rule is therefore promoted
from a proposal to a procedure:

> Run forced renames mechanically. For context-dependent labels, either read the entry or drop the
> tag — and **audit the resulting diff against the headwords**, because reading the entry *list* is
> not the same as reading the *diff*.

Two further measurements from the same window:

- **Density is holding at 40–53% for a third consecutive high-ID block** (23908–24500: 315/592
  entries, 374 occurrences over 142 labels; 24501–25100: 246/600 entries over 138 labels). The
  *shape* is what changed: **106 of the 138 labels occur once or twice**, so plural/synonym
  variants (`arts`, `people`, `transport`, `tools`) are now a minority of label *types* even
  though they remain most of the *occurrences*. A frequency-ranked migration map hits diminishing
  returns fast; the residue is all one-off context-dependent labels — which is precisely the class
  the rule above says to drop rather than map.
- **A `--dimensions tags` pass over freshly-migrated entries is an independent check, not a
  redundant one.** The external reviewer caught one of the same run's own migrations (`math`→
  `number` on 直方体 and 交点, both geometry rather than arithmetic) — the same defect class the
  self-audit exists to catch, found from the opposite direction, at ~$0.0004/entry.

**Named residue**: the off-vocabulary tag `interrogative` survives on exactly three entries — 00534 誰, 00543 どう, 23898 でしょうか — after a 2026-08-02 polish run migrated 00536 いつ to `grammatical`. Too small for its own item; fold into the next systemic-fix or accuracy-review pass. Recorded so it is not rediscovered a fourth time.

**Update 2026-08-04 — a fourth consecutive high-ID block at the same density.** The 2026-08-04
accuracy-review over 25101–25600 found **201 of 495 entries (41%) carrying tags outside
`VALID_SEMANTIC`** (top labels: `body` 19, `time` 14, `transport` 8, `people` 7, `material` 7), of
which the reviewer's `tags` dimension independently caught ~136. The run recorded the reading that
matters for adjudication policy: **the standing ">20% of entries flagged means reviewer noise"
heuristic misfires on this cohort**, because the underlying rate really is ~40%. Off-vocabulary
density is now measured at 40–53% across four consecutive 500-entry blocks from 23908 to 25600,
which makes it a property of the high-ID creation cohort rather than of any one batch — and
strengthens the case for tooling item 67 (a per-range density report), since the CI ratchet can
gate but cannot target.

**Update 2026-08-05 — a fifth consecutive block, and the first sign of the density falling.** The
2026-08-04 accuracy-review measured **197 of ~600 entries (33%)** off-vocabulary in 25601–26200
(`time`, `body`, `people`, `social`, `emotions`, `place`, `transport`, `household`) and migrated 45
of them in range. The label families are the same ones the four earlier blocks named, so this is
the same cohort continuing rather than a new one; the datum worth keeping is that 33% is the first
reading below the 40–53% band, on the highest block measured so far. The repo-wide baseline still
counts **2,808 affected entries**, and the arithmetic that has driven this item for three harvests
is unchanged: a per-range paid pass migrates tens per run against a residue in the thousands, so
the **step-1 sweep of the nine mappings already shipped in `TAG_MIGRATION`** — still unrun after
four harvests recommending it — remains the highest-yield action available and needs no new
detector, no budget, and no curator decision.

**Update 2026-08-06 — the whole population counted, and the map-extension premise sized against
it.** The 2026-08-06 accuracy-review proposed extending `TAG_MIGRATION` with "~55 more 1:1
mappings" to make "the remaining ~2,500 baselined entries batch-fixable". The full repo scan that
proposal implies had never been run, so this harvest ran it. Current state of the whole queue:

| measure | value |
|---|---|
| entries carrying ≥1 off-list semantic tag | **2,530** (was 2,808 at the last harvest — the lane *is* converging) |
| off-list tag instances | **3,208** |
| distinct off-list tag *names* | **687** |
| instances the 9 shipped `TAG_MIGRATION` mappings already cover | **364 (11.3%)** |
| names occurring ≤2 times | 438 names / 574 instances |

Four results, in the order they change decisions:

1. **The standing step-1 sweep is a 364-instance job, not a thousands-instance one.** Five
   harvests have recommended sweeping the nine already-shipped mappings without anyone counting
   what they cover. They cover 364 instances — one bounded systemic-fix batch, verifiable per
   entry, needing no detector, no budget and no curator decision. The reason to do it is no
   longer "highest-yield"; it is that it is *small*, and it has been deferred five times on the
   assumption that it was not.
2. **"~55 more mappings" buys 40.6%, not the remainder.** Mapping the 55 highest-frequency
   unmapped names covers 1,304 of 3,208 instances and leaves **1,540 instances across 623
   names**. The distribution is the reason: the top 20 names carry 28.3% of the mass, the top 100
   carry 62.4%, and you need 249 names for 82%. A frequency-ranked map cannot finish this queue;
   it can only decapitate it.
3. **The head is not spelling variants — that family is 6% of the mass.** Applying every
   mechanical rule that could generate a mapping without judgment (depluralize, strip a
   `-qualifier` suffix, add `-general`, normalize separators/case) yields exactly **78 names /
   196 instances (6.1%)** — `arts`→`art`, `tools`→`tool`, `food-drink`/`food-cooking`→`food`,
   `emotion-feeling`→`emotion`, `daily life`/`daily_life`→`daily-life`. Everything above them in
   the ranking requires a decision.
4. **What the head actually is, is the taxonomy gap this backlog already named from the other
   direction.** The ten largest unmapped names after `body`(85) are `place`(54), `location`(50),
   `object`(46), `state`(32), `quality`(32), `manner`(30), `degree`(30), `document`(20),
   `position`(14), `objects`(14) — **322 instances in the spatial/positional/metadata region
   `VALID_SEMANTIC` has no slot for**. [P13](cleanup-backlog.md#priority-13-overuse-of-general-as-sole-semantic-tag)'s
   2026-07-30 update reached the same seven strings (`location, place, position, object, space,
   status, document`) from the *reviewer* side and concluded the model was answering honestly
   about a gap in the list. This count confirms it from the *corpus* side and adds the number:
   the gap is not a reviewer artifact, it is the single largest identifiable block of this
   migration queue, and no mapping work can touch it until the curator answers the taxonomy
   question.

**Prioritization datum, new here**: of the 2,530 affected entries, **1,121 carry off-list tags
*and nothing else*** — they have zero valid semantic tags today, so they are functionally
untagged for search and browse — while 1,409 already carry a valid tag alongside the off-list one.
The two halves are not equally urgent: the migration changes user-visible behaviour for the 1,121
and is bookkeeping for the 1,409. If this queue is ever worked by priority rather than by ID
range, that is the split to use.

## Priority 58: Baseball vocabulary split between `sports` and `leisure` — 24 entries

**RESOLVED (2026-10-01).** Systemic-fix cycle: the detector found 19 entries still tagged `leisure` (アウト, 防御率, ノーヒット, 外野 and 内野 had already moved to `sports`). 17 moved to `sports`, keeping their other tags. Two were judged on the headword: キャップ (cap; lid) is now `clothing`, and ノック is now `daily-life` (door knock) plus `sports` (fungo). 代打 lost its fallback `general`. The detector now returns 0. Not covered: the 12 baseball entries tagged only `general`.


**Source**: 2026-08-13 accuracy-review (09309–09808), which counted "about 30 `sports` and about
12 `leisure`" and proposed a cheap sweep. Measured dictionary-wide over entries whose gloss or
definitions mention baseball: **132 entries — 83 `sports`, 24 `leisure`, 12 sole-`general`, 12
other, 1 both.** `sports` is the convention by better than three to one.

The `leisure` cohort: アウト, 大リーグ, 代打, ソフトボール, 野球 itself, ストライク, 防御率,
ノーヒット, 変化球, ノック, キャップ, フォアボール, ツーストライク, ダッグアウト, スリーボール,
バッター, 野手, 豪速球, 外野, 内野 …

**The false-positive family is inside the cohort, not outside it.** キャップ (a cap), ノック (a
knock) and アウト (out, in several senses) mention baseball in *one* sense of a polysemous entry;
`leisure` may be right for them on other grounds and the tag should be judged against the
headword, not the mention. So this is a per-entry systemic-fix batch of ~24, not a mechanical
substitution — small enough that the verification is the cheap part. **Status**: open,
batch-ready. **Detect**: gloss/definitions match `baseball` AND `semantic` contains `leisure`.

## Priority 6: Spurious conjugation tables on non-verb entries

**RESOLVED (2026-06-08).** The one-time non-verb conjugation sweep cleaned **133 entries** (101 non-expression non-verbs — adverbs, onomatopoeia, noun-adverbs, na-adjectives, nouns, auxiliaries — plus 32 reviewed `expression` entries), removing both the `conjugation` field and the stray `verb_class` tag from each. (133 vs. the 130 estimated here: the audit detector counted only entries with a `conjugation` field, whereas the pruner also catches a few that had a stray `verb_class` tag but no table, e.g. 04214_jisseki; one of the original twelve onomatopoeia, 05646_gyuugyuu, had already been cleaned on 2026-06-07.) The reusable pruner `build/prune_nonverb_conjugations.py` was built and committed, and a **defensive exact-enum verb-POS guard** was added to `add_conjugations.py` — the previous guard used the substring test `'verb' in p`, which is true for `"adverb"` and let adverbs with a stray `verb_class` tag generate godan nonsense. The detector one-liner below now returns **0**; re-running both retrofits re-adds nothing. The 31→32 expression cases were all confirmed as multi-word idioms, proverbs, adverbial phrases, or compound-ている forms (not single mis-tagged verbs); the one borderline keigo case (お会いする, 22190) was stripped and logged for a curator second look in [Entry Follow-ups](entry-followups.md).

**Standing-check re-confirmation (2026-06-24):** the systemic-fix selector surfaced this item again; `check_tag_drift.py --check conjugation-no-verb-pos --json` returned `[]` (0 dictionary-wide), so the `add_conjugations.py` exact-enum verb-POS guard is still holding against regeneration. The backlog-queue.json status was flipped `open`→`resolved` (matching the `tag-politeness-unsupported` guarded-standing-check precedent) so the selector advances to the next actionable item instead of re-picking a clean scope-0 check; the read-only detector stays indexed as a standing guard.

**Source**: Wiki maintenance 2026-05-11 (initial 12-entry onomatopoeia case) + 2026-05-12 (widened audit)

The 2026-05-11 session identified 12 adverbial onomatopoeia entries (ぐつぐつ → ぐつぐたない etc.) carrying full godan conjugation blocks with nonsense forms. The 2026-05-12 follow-up audit shows this was a partial finding: **130 entries currently have a conjugation field while their POS tag contains no `verb-*` or `adjective-i` value**. All 130 carry a stray `verb_class` tag that triggered `add_conjugations.py`.

**Breakdown by primary POS:**

| Primary POS | Count | Example | Generated nonsense |
|-------------|------:|---------|--------------------|
| adverb (non-onomatopoeia) | 79 | 著しく, すごく, おそらく, ますます, あいにく | `著しきます`, `すごかない` |
| adverb + onomatopoeia | 12 | ぐつぐつ, こつこつ, ぱくぱく | `ぐつぐたない` |
| expression | 31 | 反応を見る, 手を打つ, 場を和ませる | `反応を見らない` (mis-classifies 見る as godan) |
| noun + adverb | 5 | 真っ二つ, 多く, 遠く | varies |
| auxiliary | 2 | ～続ける | godan-ku forms |
| na-adj + adverb | 1 | べらぼう | godan forms |
| **Total** | **130** | | |

The original 12-onomatopoeia list is a subset. For the full list of 130, run:

```bash
python3 -c "
import json, glob
for p in glob.glob('entries/*/*.json'):
    d = json.load(open(p))
    pos = (d.get('metadata') or {}).get('tags', {}).get('pos', []) or []
    if d.get('conjugation') and not any(x in pos for x in ['verb-godan','verb-ichidan','verb-suru','verb-irregular','verb-kuru','adjective-i']):
        print(d['id'])
"
```

**Sub-pattern: adverb cases (96 of the 130)** are the cleanest demonstration of failure. These are adverbial forms of i-adjectives (著しく ← 著しい), adverbs derived from other roots (おそらく, ますます), or fixed phrases (あいにく). They have no verb morphology of their own, but `add_conjugations.py` saw the く ending and generated `godan-ku` conjugations like `著しきます` and `すごかない` — forms that are not Japanese.

**Sub-pattern: expression cases (31)** are partly correct, partly broken. Expressions ending in する (頼りにする, お会いする) get suru-conjugations that happen to be correct because the script conjugates する correctly regardless of the surrounding phrase. Expressions whose final verb is ichidan but tagged godan (反応を見る where 見る is ichidan) produce nonsense like `反応を見ります`.

**Suggested actions**:
1. **One-shot pruner** that finds every entry where `pos` contains no `verb-*` value but the entry has a `conjugation` field, prints them for review, and on confirmation removes the `conjugation` field and the stray `verb_class` tag. Replaces the narrower 12-entry list filed earlier. See [Tooling Backlog](tooling-backlog.md) → item 5.
2. **Defensive guard in `add_conjugations.py`**: refuse to write a conjugation block unless the entry has at least one `verb-*` POS tag. Prevents regeneration.
3. **For the 31 expression cases**: review whether they should keep a conjugation block at all. Most idioms don't conjugate as a unit; the underlying verb's conjugation is usually all the learner needs. If a conjugation block is desired, the type must match the final verb's class.
4. See [Schema Tag Reliability](../topics/schema-tag-reliability.md) → "Runaway automation" for the broader pattern.

**Update 2026-06-05**: Comprehensive-polish session 015 (entries 05165–05184) found two more adverb entries (05173_nurunuru, 05175_tsurutsuru) with spurious `verb_class: "godan-ru"` tags and full conjugation tables producing nonsensical forms like ぬるぬらない, つるつらない. These are mimetic adverbs, not verbs. Reinforces the case for the batch pruner and defensive guard. A targeted scan of adverb entries for `verb_class` tags or `conjugation` fields would catch all remaining instances.

**Update 2026-06-06**: Comprehensive-polish session 024 (entries 05349–05373) confirmed a dense cluster of mimetic adverbs with spurious `conjugation` fields and `verb_class` tags (godan-ku, godan-ru, godan-tsu) — confirmed in 05352, 05364, 05372, 05373, likely extending into 05374+. Same claude-opus-4-5 / 2026-04-14 batch signature as the Priority 11 semantic-tag errors, so the two cleanups can be scoped together. Reinforces the case for a defensive guard in `add_conjugations.py` (Tooling Backlog item 5).

## Priority 7: Politeness tag conflation (uchi/soto, bikago, familiar suffixes)

**Source**: Wiki maintenance 2026-05-11 entry exploration

The `politeness` tag's four buckets (plain/polite/humble/honorific) are being applied too loosely. Three sub-issues:

1. **Uchi/soto kinship terms mis-tagged as humble**: 母 (はは), 父 (ちち), 兄 (あに), 姉 (あね), 息子 (むすこ) and several similar entries are tagged `politeness: humble`. They are the plain in-group reference forms, not humble forms in the technical sense. The contrast お母さん/お父さん/お兄さん etc. (out-group reference and address forms) is uchi/soto, not the speech-level politeness scale.

2. **Bikago mis-tagged as honorific**: Words where the お〜/ご〜 prefix has fused into the lexical form (ご飯, お釣り, etc.) are tagged `honorific`. They are 美化語 (bikago, beautifying language) — a separate category in the 2007 五分類 (five-category) reclassification — not productive sonkeigo.

3. **Familiar suffixes mis-tagged as honorific**: 〜ちゃん, 〜くん are tagged `politeness: honorific`. They are diminutive/familiar suffixes marking intimacy or subordinate-status address, not deference.

**Total affected**: ~58 entries with non-verb POS and `politeness: humble`; ~49 entries with non-verb POS and `politeness: honorific`. Not all are wrong, but a meaningful fraction is.

**Suggested actions**:
- These cases need semantic review, not a deterministic pass. They are a natural target for a polish-politeness-labels task (parallel to `polish_semantic_labels.md`).
- In the interim, ensure the notes prose carries the correct nuance even if the tag is coarse. Most well-polished entries (e.g., 00549_haha) already do this.
- Longer term: see [Schema Tag Reliability](../topics/schema-tag-reliability.md) → "Implications for the schema" for the structured-politeness proposal vs. its costs.

**Progress 2026-06-22 (detector slice RESOLVED)**: The mechanically-detectable slice — `check_tag_drift.py --check politeness-unsupported`, which flags `humble`/`honorific` entries whose notes contain none of the keigo support keywords — is at **0** dictionary-wide. The 2 then-open flags were verified and fixed: 23570 つまらないものですが (humble, correct — added a 謙譲 register sentence) and 27145 閣下 (honorific, correct — added a 尊敬 clause). Both tags were right; the notes simply lacked the supporting wording, so the fix was to document the register, not retag. The `backlog-queue.json` item `tag-politeness-unsupported` is marked resolved (kept as a standing check). The **broader** semantic review above (uchi/soto kinship terms, bikago, familiar suffixes mis-tagged) is NOT covered by this detector — those entries do carry supporting notes — and remains an open polish-politeness-labels task.

## Priority 12: Dual-reading furigana with slash separators — RESOLVED 2026-06-16

**RESOLVED (2026-06-16).** A systemic-fix Routine run fixed all **118 entries** (131 slash-reading wrappers) flagged by `build/check_furigana_format.py` (`subpattern == 'slash-reading'`). Each `{漢字|よみ1/よみ2}` wrapper was replaced, per-entry, with the single reading the kanji actually takes in context: the rendaku'd compound reading where the wrapper decomposes the headword ({歩|ぽ} in 散歩, {袋|ぶくろ} in 寝袋, {顔|がお} in ドヤ顔), the inline-link target's reading where the wrapper sat inside a ⟦…⟧ link ({毎年|まいとし}→00731_maitoshi), or the primary reading for standalone/related words ({梅雨|つゆ}, {買春|ばいしゅん}). Notes that explicitly discuss the reading variation (e.g. 七 なな/しち, 分 ふん/ぷん) kept their prose explanation; the wrapper just dropped to one reading. Two malformed English-in-reading wrappers were also repaired (28654 アプリ内課金: `{課金|billing/charging}`→`{課金|かきん}`, `{内|inside}`→`{内|ない}`). The detector now returns **0** slash-reading instances. A furigana self-check screened 59 of the 118 changed IDs before the 540 s `timeout` wrapper killed `review_runner.py` (logged as a `[tooling]` observation); its 11 flags were all false positives (rendaku-in-compound, okurigana/partial readings "correct by design", and screener input-truncation artifacts), 0 applied. Tracked as `furigana-slash-reading` in `backlog-queue.json`.

**Source**: Comprehensive-polish 2026-05-18 session 010 (entries 02251–02273)

Several entries in this range used non-standard dual-reading furigana notation with slash separators, e.g., `{村|むら/そん}`, `{蛍|ほたる/けい}`. These were normalized to single readings during the polishing session.

The slash-separator pattern is not documented in the `{kanji|reading}` convention and is likely ignored or misrendered by the furigana renderer (which expects a single reading string). The correct treatment is to pick the primary reading for the context and mention the alternative reading in notes.

**Detection**: `grep -rP '\{[^|}{]+\|[^}{]*\/[^}{]*\}' entries/ | head -30`

**Suggested action**: One-shot scan across all entries for the slash-in-reading pattern. Each instance needs manual review to select the correct single reading. The scope is unknown — this is the first range where the pattern has been observed.

## Priority 15: `{ている}` furigana brace artifact in ASPECT notes

**RESOLVED (2026-06-10).** Routine systemic-fix session fixed all **49** entries: `{ている}` → plain `ている` in the `ASPECT (...)` section headers (the only context the artifact appeared in — all 49 hits were in `notes`, none in examples). Following the semantic-verification-first rule, each entry was opened and confirmed individually before saving, even though the transform is mechanically safe (`ている` is pure kana, so dropping the braces drops no reading); the `modified` timestamp was bumped on each. A furigana self-check screened the 49 changed IDs and returned 5 flags, **all rejected** as partial-reading false positives / model hallucinations unrelated to the edit (e.g. `捻|ねじ`, `逃|に` for 逃がす, `果|は` in 果てる). `python3 build/check_artifacts.py --issue teiru-brace --json` now returns 0; the `grep` detector below returns 0. Tracked as `artifact-teiru-brace` in `backlog-queue.json`.

**Source**: Comprehensive-polish 2026-06-01 session 003 (entries 04574–04594)

Multiple verb entries use `{ている}` (furigana brace syntax) instead of plain `ている` or `(ている)` in their ASPECT section headers or notes. The furigana brace syntax `{X|Y}` is intended for kanji with readings, not for hiragana-only strings. The wrapped `{ている}` is a template artifact from batch entry creation.

**Scope**: 49 entries confirmed across the entry set — concentrated in the 00000–00500 and 03500–04600 ranges.

**Detection**: `grep -rl '{ている}' entries/ | wc -l`

**Suggested action**: Simple regex replacement: `{ている}` → `ている` across all entries. Pure text substitution, no semantic judgment needed. Low risk.

## Priority 16: `[Register: Neutral]` legacy artifact in notes — RESOLVED 2026-06-10

**Source**: Comprehensive-polish 2026-06-01 session 003 (entries 04574–04594)

Multiple entries have `[Register: Neutral]` or similar `[Register: ...]` strings at the end of their notes field. These are template artifacts from batch creation — the register information should be expressed via the `formality` metadata field rather than as trailing text in notes.

**Scope**: 188 entries confirmed.

**Detection**: `grep -rc '\[Register: ' entries/ | grep -v ':0$' | wc -l`

**Resolution (2026-06-10)**: All 188 entries fixed in one systemic-fix Routine run. Per-entry verification confirmed all `formality` fields already carried the equivalent register info. Schema has no "polite" value (→ "neutral" is correct); "Casual" in trailer maps to "informal" in schema. Furigana self-check on all 188 IDs found 5 flags, all rejected as pre-existing false positives. Detector now reports 0.

## Priority 23: 20 entries (29181–29200) missing `metadata.vocabulary_tier`

**Source**: 2026-07-04 wiki-maintenance tier sync (Activity E / light sync)

A single contiguous new-entries batch created on **2026-06-12** — IDs **29181 through
29200** — shipped with **no `metadata.vocabulary_tier` field at all** (not `null`, absent).
The schema (`build/schema.json`) makes the field optional (`enum` includes `null`, and it
is not in `metadata.required`), so these 20 entries validate cleanly and CI never caught
them; they surface only as a small discrepancy in tier-count reports (`build/audit_tiers.py`
buckets them as `unknown`, so its General total under-counts by 20). Per CLAUDE.md — *"All
new entries go in the general vocabulary tier"* — every one of these should carry
`vocabulary_tier: "general"`. The 20 headwords are ordinary general-tier vocabulary
(一級建築士/二級建築士, 脱サラ, 演奏家, 社会運動/平和運動, 職業訓練校, UFOキャッチャー,
ファッションデザイナー, 絹織物, 抗ウイルス薬, 水泳選手, … ), so the correct tier is
unambiguous for the whole block.

**Scope**: exactly 20 entries (29181–29200); not an ongoing regression — the surrounding
batches (both below 29181 and the later 29338+ restocks) carry the field, so this is a
one-off omission by the single 2026-06-12 batch.

**Detect** (no dedicated detector needed — a one-line scan):
```bash
python3 -c "import json,glob; [print(json.load(open(f)).get('id')) for f in glob.glob('entries/*/[0-9]*.json') if json.load(open(f)).get('metadata',{}).get('vocabulary_tier') not in ('basic','core','general')]"
```

**Suggested action**: a **mechanical-safe** systemic-fix batch — set
`metadata.vocabulary_tier: "general"` on the 20 flagged IDs, bump each `modified` timestamp,
rebuild. No per-entry semantic judgment is required (the tier is `general` by the
new-entry rule and confirmed by the headwords), but the batch is small enough to eyeball in
one pass. A durable follow-up worth considering: have `validate.py` (or the pre-commit hook)
warn on a **missing** `vocabulary_tier`, since the schema's `null`-permissive enum lets the
omission through silently. Tracked as `entry-missing-vocabulary-tier` in
[`backlog-queue.json`](backlog-queue.json) (`batch_ready: true`, scope 20).

## Priority 24: Inline-link base forms written with furigana braces

**Source**: 2026-07-25 routine polish run (frontier; fixed in 00969)

The inline-link syntax is `⟦surface→base：entry_id⟧`, where the **base** segment is meant to be
the plain dictionary form in kanji — `⟦来て→来る：00254_kuru⟧`. **39 entries** instead write the
base form with furigana braces intact — `⟦{来|き}て→{来|く}る：00254_kuru⟧` — carrying wrapper
markup into a field that is never rendered as ruby text.

**Scope**: 39 entries (measured 2026-07-25, dictionary-wide).

**Detect**:
```bash
grep -rl '→[^：⟧]*{[^}]*|[^}]*}[^：⟧]*：' entries/
```
(The character class stops at `：` and `⟧`, so the match is restricted to the segment between
the arrow and the colon — the base-form slot — and cannot be confused with legitimate furigana
in the *surface* slot, where braces are correct and expected.)

**Suggested action**: this is one of the rare **provably-safe mechanical transformations** that
[the systemic-fix playbook](../../../prompts/routine2.md) permits without per-entry semantic
verification: strip `{` , `|reading` and `}` from the base-form segment only, leaving the kanji
run. The regex is anchored on both sides (`→` … `：`) so it cannot escape the slot. Validate with
`build/validate.py` and spot-check ~10 entries before commit. Worth confirming afterwards that
the resulting base forms resolve in `build/word_id_lookup.json` — a braced base form may have been
masking a lookup that never worked, which is exactly the failure mode
[Tooling item 11](tooling-backlog-resolved.md#11-inline-link-target-id-resolution-gate-in-validatepy-or-pre-commitci)
exists to catch.

**Update 2026-07-29 — this is a *user-visible* defect, not link metadata, and the corpus is now measured.** The 2026-07-29 polish run found the fact that reframes this priority: **`docs/styles.css:245` renders `content: attr(data-baseform)` as the hover tooltip.** Whatever sits between `→` and `：` in an inline link is shown to the learner. So `⟦{言|い}う→{言|い}う：00515_iu⟧` puts a literal `{言|い}う` — braces, pipe and all — on screen.

Dictionary-wide sweep, two families:

| Family | Occurrences | Entries |
|---|---|---|
| **Braces left in the baseform** (this priority) | 254 | 39 |
| **Kana instead of the dictionary form** (new, Priority 32 below) | 3,567 | 1,712 |

Both are mechanically fixable from the target entry as ground truth: replace the baseform with the target's furigana-stripped headword. The transformation is decidable from `build/word_id_lookup.json`, touches **only link metadata**, and **cannot alter any Japanese text in an example or note** — which makes this one of the few genuinely safe candidates for the "purely-mechanical application" exception in `routine2.md` §B step 3, rather than the per-entry semantic verification that section defaults to.

The scope estimate in this item's original text (39 entries) was right; what was wrong was the framing. This was filed as cosmetic tidying of an internal field. It is the tooltip a learner sees when they hover a word they do not know.

**Update 2026-07-30 — filed a third time, from a third run, still unworked. Re-measured: 36 entries.** The 2026-07-30 polish run found the same defect in 00711 かかる (every notes link written `⟦{時間|じかん}→{時間|じかん}：00468_jikan⟧`), grepped the corpus, and filed it again — independently, without knowing this priority existed. That is a useful signal about the backlog rather than about the defect: **an item that is batch-ready, provably safe, user-visible, and 36 entries wide has now been discovered three times (2026-07-25, 2026-07-29, 2026-07-30) and worked zero times.** Its `backlog-queue.json` priority is 24, so the `systemic-fix` selector never reaches it; meanwhile each polish run that stumbles across it pays the discovery cost again. Small, safe, cheap items should be *promoted* in the queue precisely because they clear in one run — this one is a candidate for the next `systemic-fix` slot on those grounds alone.

The run also contributed a tighter regex than the one above, anchored on the brace immediately after the arrow:

```bash
grep -rlE '→\{[^}]*\|[^}]*\}：' entries/     # 36 entries, 2026-07-30
```
```python
re.sub(r'→\{([^|}]+)\|[^}]+\}：', r'→\1：', s)   # strips a reading from a slot that must not carry one
```

(The two regexes find the same class; this one cannot match a base form containing a nested brace, the other cannot match past a `：`. Either is safe.)

*(Priorities 31 and 32, both filed from the same 2026-07-29 sweep, are at the end of this page in numeric order.)*

**RESOLVED 2026-09-12 — fifth discovery is the one that finally cleared it.** The 2026-09-12
`systemic-fix` run (backlog item `inline-link-braced-base-form`, priority 5) ran the anchored
detector: 30 entries remained (01484 and 04471 had already cleared since the 08-12 measurement,
leaving the two clustered cohorts 00697-00716 / 00965-00988 plus 09760). Applied the base-form
strip to all 147 matched instances, including two multi-brace bases the single-group regex above
doesn't show (`{紙|かみ}{袋|ぶくろ}` → `紙袋` in 00712, `{話|はなし}{上手|じょうず}` → `話上手` in
00707) — both still anchored between `→` and `：`, so still in scope. `validate.py --changed-only`
came back 30/30 clean. The detect regex now matches zero files dictionary-wide.

The lookup cross-check this item asked for surfaced four **pre-existing, unrelated** cases where
the base form (now plain) still doesn't resolve against `build/word_id_lookup.json` by exact
string match: `人→00658_nin` (four occurrences across 00975/00976/00984/00985 — the entry's own
headword is `〜{人|にん}` and the link is missing the counter tilde, in both slots, since before
this fix), `話上手→08467_hanashijouzu` (the entry's headword is `話し上手` with okurigana; the
note already wrote the kanji-only variant before this fix), and two cosmetic-only mismatches
(`早い` vs. the dual-orthography headword `速い／早い` on 00514; `〜やすい` using a plain tilde
where 18367's headword uses a full-width `～`). None of these are broken links — `validate.py`
confirms every target ID exists — and none were introduced or altered by this run's brace-strip;
they were masked behind braces before and are now just visible as lookup-string mismatches. Not
fixed here (outside this item's anchored, mechanical-safe scope); logged in
`polishing/observations.md` 2026-09-12 for a future item.

Also out of scope, left untouched by design: base forms where furigana wraps only part of a
conjugated form with plain kana outside the braces, e.g. `{書|か}く→{書|か}く：00477_kaku` (the
braces cover only 書, the く sits outside) — the detector's `→\{[^}]*\|[^}]*\}：` requires the
*entire* base segment between arrow and colon to be one or more consecutive brace groups, so a
form with interleaved plain characters (okurigana, or 折り紙-style `{折|お}り{紙|がみ}`) never
matched and was never touched. That is a different, unscoped defect shape (a genuinely braced
tooltip, just not this item's anchored pattern) and would need its own detector.

## Priority 30: Latin characters inside furigana readings — RESOLVED 2026-07-28

**Source**: 2026-07-28 routine accuracy-review (19951–20450).

Eight entries dictionary-wide had Latin letters embedded in a furigana reading —
`{旅|たbi}`, `{形式|けいしiki}`, `{敷金|しikikん}`, `{間違|まちga}`, plus four wrapper
misuses. The cause is mechanical: a romaji-input IME sequence left uncommitted, so the
un-converted keystrokes were written into the reading verbatim.

**All 8 were fixed in that run and the class is now empty.** It is recorded here because
of *how* it was found, which is the more durable lesson: the paid furigana screener caught
**one** instance (in 19961); a one-line regex scan for `[A-Za-z]` inside a reading found the
other **seven** in seconds. A reading containing a Latin letter is a defect **by
construction** — there is no case where it is correct — which makes it the cheapest, most
reliable check the project could run, and precisely the true-positive class that
[Tooling item 24](tooling-backlog.md#24-non-hiragana-reading-lint-cheap-replacement-for-the-furigana-screeners-true-positive-class)
proposes replacing the screener with.

**Recommended follow-up**: promote the scan to a permanent CI check so the class cannot
refill. Unlike most items on this page, that requires no review queue and no judgment —
any match is a failure. Tracked as the concrete first rule of Tooling item 24.

## Priority 35: Stale `noentry` inline links — 3,797 markers now resolve (2,887 mechanically)

**Source**: 2026-08-01 routine polish run (5 hits in a ~14-entry sample, estimated "hundreds");
2026-07-31 routine accuracy-review (spot checks: ロープ 27860, 鉢 29581, ために 28332, 返る 29164);
originally described as [Tooling 19](tooling-backlog.md#19-stale-noentry-inline-link-detector).
**Measured dictionary-wide by the 2026-08-01 wiki harvest.**

A polishing run that meets a word with no entry writes `⟦水→水：noentry⟧`. The marker is correct
when written. A later `new-entries` run creates that word, and nothing sweeps back — so the
reader sees plain text where a working link now exists.

Of **7,320** `noentry` links in the corpus, **3,797 (52%) now resolve** to a real entry.
Stratified by resolution confidence:

| Class | Count | Fix mode | Example |
|---|---|---|---|
| A1 headword match, multi-char, unique target | **2,123** | mechanical | 理容院 → `27288_riyouin` |
| A2 katakana headword, unique target | **764** | mechanical (no reading ambiguity) | ボストンバッグ → `27285_bosutonbaggu` |
| A3 headword match, multi-char, ambiguous | 27 | per-entry | 明日 → `00501_ashita` *or* `27453_myounichi` |
| B headword match, **single character** | 498 | per-entry | 角 → `02158_tsuno` (つの), but the link's 角 is usually かど |
| C reading-only match, multi-char | 337 | per-entry | たち → `01551_tachi` (達) — often the suffix, not the word |
| D reading-only match, single character | 48 | reject by default | ば → `03699_ba` (場) — the link's ば is the conditional particle |

**The batch is A1 + A2 = 2,887 links** with a full headword match and exactly one candidate
entry. The evidence needed to accept each fix is entirely inside the link, so precision should
be near 1.0 — this is the largest provably-safe, user-visible item on this page.

**B, C and D (883) must not ride along.** A match on a single character or on a reading alone is
as likely to be a homograph as the word — the same family (b) trap that made
`link-target-baseform-disagreement` a `verify: per-entry` item.

**This is a live leak, not historical residue.** Grouping A-class links by the band of the entry
that now exists: 441 in 00000–25999, 662 in 26000–27999, **1,678 in 28000–29999**, 133 above
30000. **85% was created by entry creation in the last few months**, and every `new-entries` run
adds more. Tooling 19's incremental half — `manage_candidates.py sync` already computes the
crossed-over word set for free — closes the source; this sweep only clears what has accumulated.

**Related**: [Inline Link Integrity](../topics/inline-link-integrity.md) (full analysis and the
other five link classes), [P24](#priority-24-inline-link-base-forms-written-with-furigana-braces),
[P27](#priority-27-dead-inline-link-target-ids),
[P32](#priority-32-inline-link-base-forms-written-in-kana-instead-of-the-dictionary-form).

### Update 2026-08-02 — provenance split: 12% were *wrong when written*, not stale, and that subclass is closed

A 2026-08-02 polish run found `01004_tsu` marking 一二三四五六八九 as `noentry` when **all eight
are basic-tier entries that predate the linking pass**, and proposed a detector for "`noentry`
false positives" as distinct from stale markers. The harvest measured the distinction rather than
filing a second item, by comparing each resolving marker's target `created` date against the
`created` date of the entry the marker sits in. A target that already existed before the source
entry was even written cannot have been correct when the link was written.

| Class | Markers | Entries | Reading |
|---|---|---|---|
| Target **predates** the source entry | **447** | 317 | provably wrong when written |
| Target **postdates** the source entry | 3,362 | 1,944 | genuinely went stale |
| Do not resolve at all | 3,515 | — | still correct (or unlinkable — see the residue section) |

**447 is a lower bound**, not an estimate: a marker written during a *later* polish pass against a
target created after the source entry is counted as "stale" here even though it was also wrong
when written. The true wrong-when-written count is somewhere between 447 and 3,809; what the
measurement establishes is the floor and, more usefully, the shape.

**The wrong-when-written subclass is bounded and finished.** By ID band: 12 in 00000–00999, 13,
35, 78, 97, 45, and 21 up to 06999 — and **zero above 07000**, because above the polish frontier
there are no inline links at all. It was produced by the January 2026 linking pass over the
earliest entries and cannot grow, which is the opposite of the stale class (85% pointing at bands
26000+, growing with every `new-entries` run).

**301 of the 447 are full-headword matches with exactly one candidate** — the same A1/A2
mechanical criterion as the main batch. The remaining 146 are the reading-only and ambiguous
homograph traps (たち → `01551_tachi`, つる → `01236_tsuru`, うち → `01328_uchi`) and must not
ride along.

The failure mode the observing run guessed is visible in the samples: the linking session looked
up the **surface form as it appeared in the sentence** rather than the dictionary form — 形 →
`02193_katachi`, 間 → `00914_aida`, 家 → `00612_ie`, 本 → `00111_hon`, 都 → `03747_miyako`. These
are common words whose entries existed from the first week of the project.

**Consequence for the sweep: none.** The proposed false-positive detector is this item's detector
with one extra column, and the fix is the identical token substitution. Do not file it separately;
the provenance column is worth emitting because a wrong-when-written marker needs no "does the
sense still match" check — the entry was there all along. `01004_tsu` was fixed by the observing
run and carries no `noentry` markers today.

### Update 2026-08-03 — the number/date cluster, and the reading test that finds the rest

A 2026-08-02 polish run hand-fixed **20 entries in the number/date cluster**, and the breakdown
shows this item and its neighbours are one family seen from three angles:

- `{十|とお}` linked to `00708_juu` (じゅう) when `28376_too` is the とお entry — 8 entries
- `{五日|いつか}` marked `noentry` although `28460_itsuka` exists — 6 entries (this item)
- `{間|かん}` split between `noentry` and `00914_aida` (あいだ) when the duration suffix
  `28469_kan` is correct — 10 entries

Only the middle group is a stale `noentry`; the other two are **live links pointing at an entry
with a different reading**. That second class now has a measured detector spec — 998 links where
the surface reading is exactly some *other* entry's headword reading — filed as
[Tooling 66](tooling-backlog.md#66-detector-an-inline-link-whose-surface-reading-disagrees-with-its-target-entrys-reading).
Run the two scans together when this item is swept: they share the cluster, and fixing only the
`noentry` half leaves the wrong-target half looking correct.

### Update 2026-08-08 — detector built, 999 pairs swept, and the "mechanical" claim is wrong for short bases

The 2026-08-08 `systemic-fix` run built the standing detector this item had been asking for —
**`build/check_stale_noentry.py`** (read-only; classes A1/A2/A3/B/C/D plus a new R, a
`wrong_when_written` column, `--mechanical`, `--json`) — and swept the safe half of the batch:
**999 pairs / 1,129 instances across 739 entries**. An independent model checked a stratified
60-pair sample of the applied fixes and flagged none; the same checker, run as a control over
known-bad class-R cases, did flag them, so the clean result is informative rather than
agreeable.

**What was applied**: every mechanical pair whose base is **4+ characters** (903 pairs — a
45-pair spot check across the whole ID span was clean), plus the 2–3 character pairs below entry
00443 that were hand-read with context.

**What the sweep disproved.** This page predicted precision "near 1.0" for all of A1+A2 because
"the evidence needed to accept each fix is entirely inside the link". That holds for long
compounds and fails for short bases. Hand review of 110 short-base pairs found ~4% false
positives in three families:

| Family | Example | Caught by |
|---|---|---|
| Polysemous loanword in another sense | baseball ⟦フライ⟧ → `11124_furai` *deep-fried food* | judgment only |
| Abbreviation inside a compound | ⟦パン⟧ in 海パン (swim trunks) → `00553_pan` *bread* | judgment only |
| Homograph read differently | ⟦{臭\|にお}い⟧ → `01133_kusai` (くさい) | **detector class R** |
| Bound, rendaku'd compound element | ⟦{張\|ば}る⟧ in 形式張る → `12583_haru` (はる) | **detector class R** |

The last two are now mechanical: class **R** compares the marker's own furigana against the
target entry's reading (with prefix/honorific/suru-verb tolerances) and refuses the substitution
when they contradict. The first two are invisible to any string test, so **the remaining 1,580
pairs — all of them 2–3 character bases — are `verify: per-entry`, not mechanical.** The item's
`fix_type` in `backlog-queue.json` was changed accordingly.

**Free by-product**: class R is a 40-pair queue of *genuine furigana errors in source entries*,
found by an inline-link scan rather than a furigana instrument — 来春/らいはる (らいしゅん),
農作物/のうさくもつ (のうさくぶつ), 墓石/はかいし (ぼせき), 完全試合/かんぜんしあい (かんぜんじあい),
白和え/しろあえ (しらあえ), 部屋干し/へやほし (へやぼし), 言い及ぶ written {言|い}{及|およ}ぶ.
This is the same "a field outside examples/notes falls through every net" shape as P36: the
furigana screener reads example *text*, and these errors sit inside link surfaces.

Remaining after the sweep: 1,580 mechanical-class pairs (1,827 instances), 406 B, 352 C, 42 D,
40 R, 3,082 markers that still do not resolve.

**2026-08-09 systemic-fix run** — first per-entry short-base batch. 180 A1/A2 pairs
(196 instances, 124 entries, IDs 00443–01435) were each read in context before substitution
and applied; the queue is now **1,423 pairs / 1,658 instances**. Sweeping in entry-ID order
turned out to be the right unit of work: consecutive entries repeat the same families
(counter compounds 六千/八百/三十人, day-of-month readings 十四日/十五日, direction and
compass compounds 北側/西日本, katakana loanwords ウール/ミトン/コンポ), so the context read is
cheap once the family is established. **Zero polysemy false positives in 180 pairs** — the
one candidate the batch flagged for a closer look, レア in a steak-doneness sentence, turned
out to be correct because `11251_rea` carries an explicit second sense for doneness. That is
consistent with the ~4% rate measured on the 2026-08-08 hand sample, but suggests the rate is
lower once class R has removed the reading contradictions: the surviving trap is narrow
(polysemous katakana loanwords and abbreviations inside compounds), not diffuse. Resume at
the lowest remaining `entry_id` — everything below 01436 is now swept for A1+A2.

**2026-08-11 systemic-fix run** — second per-entry short-base batch. 178 A1/A2 pairs
(198 instances, 134 entries, IDs 01440–02229) were read in context and applied; the queue is
now **1,256 pairs / 1,471 instances**. Everything below **02230** is swept for A1+A2. The
ID-order finding held: this band's repeating families were faculty compounds (商学部/薬学部/
農学部), style and origin suffixes (日本式/西洋式, 日本製/中国製/金属製), city and ward names
(横浜/札幌/特別区), and 猿/竹/貝 compound clusters, each cheap to judge once the family was
established.

**A new false-positive family: proper names whose target entry carries only the common-noun
sense.** The batch's only two rejections were both in `01440_shinbun`'s newspaper list —
⟦朝日⟧ in 朝日新聞 resolves to `23495_asahi` ("morning sun") and ⟦毎日⟧ in 毎日新聞 to
`00729_mainichi` ("every day"). Each newspaper is named after the word, so the link is
etymologically true and pragmatically wrong: the reader clicking it lands on a sense the
sentence is not using. This family is invisible to class R because the readings agree, and it
is distinct from the polysemous-loanword (フライ) and abbreviation (海パン) families already
documented. It does **not** generalise to place names used as place names — 上野 in 上野動物園
→ `28394_ueno`, and 横浜/札幌 in a list of cities, were all applied without hesitation, because
there the target entry *is* the proper noun. The discriminator is whether the target entry
covers the proper-noun sense, not whether the surface is a name.

Running false-positive rate across the 358 hand-verified short-base pairs (2026-08-09 plus
2026-08-11): **~0.6%** — low, but not zero, which is what keeps this item `verify: per-entry`
rather than mechanical.

**2026-08-12 systemic-fix run** — third per-entry short-base batch, and the first fully clean
one. 180 A1/A2 pairs (214 instances, 147 entries, IDs 02232–03163) were read in a ±45-character
context window and applied, with **zero rejections**; the queue is now **1,101 pairs / 1,287
instances** and everything below **03164** is swept for A1+A2. The band was dominated by
families that are cheap to judge in bulk: date and counter words (十一日/十四日/七人/六人/二枚,
all resolving into the 30xxx counter entries created by recent new-entries runs), meat compounds
(羊肉/馬肉), surname examples inside phone-call and self-introduction entries (田中/山田/鈴木 →
`0952x`), place names used as places (成田/横浜/青森県), and grammar terminology (五段活用 →
`28275_godan`, whose entry covers the grammar sense alongside "fifth dan").

**Figurative compounds are not the proper-name family.** This band contained several markers
whose sentence uses the word metaphorically while the target entry defines it literally —
猫に小判 → `27868` (koban coin), 歩行者天国 → `27976` (heaven), 手玉に転がす → `28101`
(juggling ball), 早起きは三文の徳 → `28481` (three mon / a pittance). All were applied. The
discriminator against the 朝日新聞 family is whether the surface and the target are the *same
lexeme*: in 歩行者天国 the word really is 天国 used figuratively, and the entry is where a
learner should land; in 朝日新聞 the surface is a company name that merely contains the word.
One marginal apply is worth recording for future runs: ソフト飲料 → `01532_sofuto`, whose
sense 2 ("soft; not hard or firm") covers the "non-alcoholic" collocation only approximately.

Running false-positive rate across the 538 hand-verified short-base pairs (2026-08-09,
2026-08-11, 2026-08-12): **~0.4%**.

**2026-08-13 systemic-fix run** — fourth per-entry short-base batch, and the second consecutive
fully clean one. 181 A1/A2 pairs (221 instances, 131 entries, IDs 03167–03756) were read in a
±60-character context window and applied, with **zero rejections**; the queue is now **920 pairs
/ 1,070 instances** and everything below **03757** is swept for A1+A2.

Families that carried this band, all judgeable in bulk once one member is checked:

- **Suffix entries** — 〜家, 〜者, 〜的, 〜代, 〜戦 (→ `28339`, `04662`, `09839`, `28331`,
  `28346`). The marker's *surface* is the bare kanji (`{家|か}`) while its *base* carries the
  tilde, so a context dump that prints the base looks alarming (「思想〜家として」) when the
  rendered text is correct. Future runs should print the surface, not the base, when spot-checking
  these.
- **Compound sets inside one entry's notes** — needles (縫い針/編み針/注射針/釣り針), fences
  (板塀/石塀), multiple births (三つ子/四つ子/双生児), fields (重力場/電磁場).
- **Katakana loanwords whose target entry carries the needed sense as a *later* sense** —
  ベスト → `04681` (sense "best", not "vest"), カード → `03836` (sense 1 "identification,
  payment"), マネー, タイル, シニア. The polysemous-loanword family that produced the フライ
  false positive in 2026-08-08 is the same shape; what separates a keeper from a reject is
  whether the target entry actually *has* the sense, not whether the word is polysemous.

Two marginal applies recorded for future runs. **年寄り臭い → `01133_kusai`**: the target's
glosses cover only "smelly" and "suspicious", neither of which is the suffixal 〜くさい sense in
play — but the entry's notes carry a full "AS A SUFFIX (〜くさい)" section, so the reader does
land in the right place. Gloss text alone would have made this look like a reject; the notes
decided it. **焼き物 → `04974_yakimono`**: lead gloss is "grilled dish" with "pottery, ceramics"
as a later sense, applied on the same reasoning as 五段活用 → `28275`.

Running false-positive rate across the 719 hand-verified short-base pairs (2026-08-09,
2026-08-11, 2026-08-12, 2026-08-13): **~0.3%**. Two consecutive clean bands are now the strongest
argument yet that the per-entry read is cheap insurance rather than the thing finding the errors —
but the two rejections it did catch (朝日新聞, フライ) were both invisible to every mechanical
test, so the item stays `verify: per-entry`.

**2026-08-14 systemic-fix run** — fifth per-entry short-base batch, and the third consecutive
fully clean one. 174 A1/A2 pairs (210 instances, 141 entries, IDs 03757–04458) were read in a
±60-character context window and applied, with **zero rejections**; the queue is now **751 pairs
/ 865 instances** and everything below **04459** is swept for A1+A2.

The band's one genuinely new question was **compound-element markers** — a marker sitting on one
half of a lexicalized compound, pointing at that half's standalone entry. Three 込む pairs
(`04226` 持ち込む, `04229` 打ち込む, `04237` 押し込む, all in "formed from X + 込む (into)"
decomposition notes) target `00719_komu`, whose *gloss* is "to be crowded" — a different sense
from the compound suffix. Likewise `03916`'s 思い浮かぶ targets `10248_omoi` "thought, feeling",
the noun rather than the verb stem. Both were **applied** after opening the target entries:
`00719`'s notes carry an explicit `〜{込|こ}む (compound suffix: into)` line, and `10248`'s notes
list 思い出/思い入れ/思い込み under COMMON COMPOUNDS. This is the 年寄り臭い → `01133_kusai`
precedent again, and the rule it establishes is now firm enough to state generally: **for a
compound-element marker, the test is whether the target entry's notes document the compound role,
not whether its gloss expresses it.** Gloss-only screening would have rejected all four.

Families verified as groups in this band: morphological-decomposition notes in compound-verb
entries (取り除く = 取る + 除く, 振り返る = 振る + 返る, 再生 = 再〜 + 生), kendo and karate
equipment/scoring terms (小手/組み手/面), Tokyo district names used as places
(上野/浅草/新宿/成田), medical term lists (心不全/狭心症/心電図/弁膜症/見当識), plant and food
compounds (甘栗/毬栗/白桃/甘柿/芍薬/藤棚), and katakana loanwords whose target entry carries the
needed sense (ツボ "the right spot", オール "oar", エース "top player") — the same shape as the
2026-08-13 ベスト/カード family.

`04379` 銀杏 is worth recording as a clean demonstration of **class R doing its job**: the entry
documents both readings (いちょう the tree, ぎんなん the nut), and only the `{銀杏|ぎんなん}`
marker was linked to `28490_ginnan`. The homograph family that produced 2026-08-08's rejections
is now genuinely handled mechanically.

Running false-positive rate across the 893 hand-verified short-base pairs (2026-08-09 through
2026-08-14): **~0.2%**.

**2026-08-16 systemic-fix run** — sixth per-entry short-base batch. 177 A1/A2 pairs (212
instances, 120 entries, IDs 04459–04999) were read in a ±60-character context window; **176 were
applied and one was rejected**. The queue is now **602 pairs / 685 instances** and everything
below **05000** is swept for A1+A2 apart from the deliberate rejections.

The single rejection is the cleanest example of the polysemous-katakana family yet, and it points
at a mechanical improvement. `04562` (a home-security entry) has 二重⟦ロック⟧ "double lock", and
the only ロック entry is `08116_rokku`, glossed "rock (music); rock 'n' roll". Its notes end with
the sentence *"ロック as 'lock' (to lock something) is a different word with the same reading.
Context makes the meaning clear."* — i.e. **the target entry itself already declares the
homophone split in prose**. Class R catches contradictions between the marker's furigana and the
target's reading; it cannot catch a same-reading, different-word split. A cheap new class would
be: if the candidate target's notes match a pattern like *"X as 'Y' is a different word"*, demote
the pair out of the mechanical bucket. That would have caught this one without any semantic
judgment, and it is the same shape as the 2026-08-08 フライ/パン rejections.

Marginal applies worth recording, all resolved by opening the target entry rather than trusting
its gloss — the 2026-08-14 rule holding up:

- `04795` 連立⟦方程式⟧ "system of equations" → `14492_renritsu`, glossed "coalition; alliance
  (especially of political parties)". Applied because the entry's notes close with "Also used in
  mathematics: {連立|れんりつ}{方程式|ほうていしき} means simultaneous equations."
- `04703` 年少/年中/年長 as **kindergarten age-group names** → `29613_nenshou` / `29601_nenchou`,
  glossed only "young; junior in age" / "senior in age". Applied: `29613`'s collocation list has
  "{年少|ねんしょう}{組|ぐみ}: the younger group (e.g. in kindergarten)".
- `04969` おしゃれ{着|ぎ}⟦コース⟧ (a washing-machine cycle) → `10864_koosu`, whose SENSE 2 is
  program/set menu. Applied as the nearest documented sense; the appliance-setting use is a
  reasonable extension of it rather than a separate lexeme.
- `04468` {購読|こうどく}⟦{料|りょう}⟧ → `03797_ryoukin` 料金 and ⟦{購|こう}⟧ → `03057_kounyuu`
  購入: bare-kanji markers whose *base* is the full compound word, the same authoring shape as the
  〜{者|しゃ}/〜{家|か} suffix family.

Families verified as groups in this band: 〜{者|しゃ} and 〜{長|ちょう} title lists (`04662`,
`04665` — twelve and nine pairs respectively, each pointing at the entry for that exact title),
Japanese traditional-arts vocabulary (義太夫/長唄/虚無僧/室内楽), bird and plant name lists
(白鷺/青鷺/朱鷺, 唐松/杜若/花菖蒲), kitchen and appliance terms (七輪/蒸籠/中力粉/上新粉/天つゆ),
tax and finance compounds (税別/税率/税込み/年利/月給制/週給), and compound-decomposition notes
({仕|し}+{上|あ}げる, {出|で}る+{迎|むか}える, {申|もう}し+{込|こ}む).

Running false-positive rate across the 1,070 hand-verified short-base pairs (2026-08-09 through
2026-08-16): **~0.2%**.

**2026-08-20 systemic-fix run** — seventh per-entry short-base batch. 181 A1/A2 pairs (210
instances, 139 entries, IDs 05000–05857) were read in a ±70-character context window; **179 were
applied and two were rejected**. The queue is now **453 pairs / 511 instances** and everything
below **05858** is swept for A1+A2 apart from the deliberate rejections.

Both rejections belong to the family the 2026-08-16 run named, and its recurrence is the main
finding of this batch:

- `05053` ({彗星|すいせい}, comet) has an ANATOMY OF A COMET list whose middle item is ⟦コマ⟧ —
  the coma, the gas cloud around the nucleus. The only コマ entry is `11110_koma`, whose senses are
  the manga panel and the class period, and whose notes carry a HOMOPHONE NOTE listing {駒|こま}
  and {独楽|こま} — but not the astronomical term. The prose declares a homophone split; it simply
  does not enumerate this member of it.
- `05762` ({解除|かいじょ}) has ⟦ロック⟧{解除|かいじょ} "unlock" → `08116_rokku` — the *same pair*
  rejected at `04562` four days earlier, on the strength of the same sentence in the same target
  entry's notes.

That makes three occurrences of the family (フライ/パン 2026-08-08, ロック 2026-08-16,
コマ + ロック 2026-08-20) and the second time `08116_rokku` specifically has had to be rejected by
hand. The proposed detector class from 2026-08-16 — *if the candidate target's notes contain a
"X as 'Y' is a different word (with the same reading)" self-declaration, demote the pair out of
the mechanical bucket* — would have caught both of this batch's rejections with no semantic
judgment, and would have prevented the ロック repeat outright. It is now the highest-value
mechanical improvement available to this item.

One marginal apply is worth recording because it sits right on the boundary of the 2026-08-11
proper-name false-positive family and lands on the *other* side of it. `05387` ({紅葉|もみじ})
lists famous viewing spots, one of them ⟦{日光|にっこう}⟧ "Nikko in Tochigi Prefecture", and the
target `03515_nikkou` is glossed only "sunlight". Under the 朝日新聞/毎日新聞 rule that would be a
rejection — except that `03515`'s notes end with *"{日光|にっこう} is also a famous tourist
destination in Tochigi Prefecture, known for Tōshō-gū shrine. Context determines whether the word
refers to the place or sunlight."* The reader clicking the link therefore does land on the place
sense, so the 2026-08-14 rule (open the target entry rather than trusting its gloss) governs and
the pair was applied. The operative distinction for this family is **whether the target entry
documents the proper-noun sense at all**, not whether its lead gloss carries it. ヘビー級 →
`29473_hebii` (`05235`, `05515`) was applied on the same basis: same lexeme, no contradicting note.

Families verified as groups in this band: geometry vocabulary (六角形/内角/角錐/角柱/表面積),
arithmetic and math terms ({四則|しそく}演算, {円周率|えんしゅうりつ}, {対数|たいすう},
{線形|せんけい}代数), medical and anatomy lists (歯周病/胆汁/冠動脈/頸動脈/聴診/三角巾/ガーゼ),
wedding-ceremony types (神前式/教会式/人前式/釣書/余興), school-club and student-council terms
(運動部/文化部/児童会/学生会), milestone-birthday lists (古希/喜寿), banking terms
({当座|とうざ}/ATM/{手数|てすう}), place names used as places (新宿/広島/箱根/軽井沢/鎌倉/富山県/
伊豆諸島), and compound-element markers whose target entry documents that compound role
(しゃがみ⟦{込|こ}む⟧ → `00719_komu`, {寝返|ねがえ}り's ⟦{返|かえ}る⟧ → `29164_kaeru`,
{卸売|おろしうり}'s ⟦{卸|おろ}す⟧ → `02463_orosu`), matching the 2026-08-14 precedent.

Running false-positive rate across the 1,251 hand-verified short-base pairs (2026-08-09 through
2026-08-20): **~0.3%**.

**2026-08-25 systemic-fix run** — eighth per-entry short-base batch. 173 A1/A2 pairs (196
instances) across 116 entries in **05879–06388**, each judged against a ±70-character context
window around the marker. **Two rejections, both polysemous katakana loanwords**: 05909's
スマホの⟦ロック⟧ → `08116_rokku`, which is rock *music* (the fourth firing of this same target,
after 04562, 05762, and the 2026-08-08 フライ/パン pair), and 06183's scrollbar ⟦バー⟧ →
`07060_baa`, a drinking establishment. Everything below **06389** is now swept for A1+A2; the
queue stands at **290 pairs** (a recount; the 453 carried in the item was stale).

**The proposed "target's notes declare a same-reading different word" detector class was tested
against this band and needs one refinement to be usable.** Three previous updates proposed
scanning a link target's `notes` for a self-declaration and demoting such pairs out of the
mechanical bucket. Run naively over this band it fired on **7 of 175 pairs and only 1 was a real
false positive** (ロック). The other six were good entries doing exactly their job: 臨む's notes
distinguish it from 望む, 端午's from 単語, 利く's from 聞く/効く, 生む's from 産む, 五円玉's from
ご縁. The refinement is one clause: **the declaration is a demotion signal only when it names the
marker's own base form.** ロック's notes say "ロック as 'lock' … is a different word" — naming
ロック itself; 臨む's name 望む, a *different* surface. That test keeps all six good pairs, catches
ロック, and would also have caught the 2026-08-08 フライ/パン and 2026-08-20 コマ rejections. It
would **not** have caught this run's バー rejection, whose target contrasts バー only with 居酒屋
and スナック — so the class raises precision without replacing the context read.

Families verified as groups in this band: the twelve zodiac sign names (06313), omikuji fortune
levels (中吉/小吉/末吉), medical and anatomical compounds (胆嚢/膵臓癌/飛沫/胸痛/電解質/熱性痙攣),
corporate-finance terms (監査役/決算書/決算期/不渡り/当座/使用料), funeral and Buddhist vocabulary
(火葬/忌明け/服す/仏事/仏前/香道/聞香), aviation terms (駐機場/降下/降機/航空法/空撮), gardening
supplies (培養土/鉢底石/鉢皿/植木屋), and counter and number words (一曲/何時間/何十年/三大).
Marginal applies resolved by opening the target entry rather than trusting its gloss (the
2026-08-14 rule): ヘビーゲーマー/コアゲーマー → `29473_hebii` / `29474_koa`, whose entries carry
"intense, demanding" and "hardcore, devoted (modifier)"; {当座|とうざ}{小切手|こぎって} →
`29548_touza` sense 2 "current account"; {邪気|じゃき}を{追|お}い{払|はら}う → `29599_jaki`
sense 2 "evil spirit"; and {大器|たいき}{晩成|ばんせい}'s ⟦{大器|たいき}⟧ → `29641_taiki`, the
literal-decomposition precedent.

One incidental repair worth a separate detector: 06303 carried the marker surface `{ローン}` —
kana wrapped in furigana braces with **no reading and no pipe**, which `validate.py` does not
flag as either a furigana or a word-link warning. Fixed while rewriting that marker; two more
instances (06299 `{めまい}`, 06301 `{ふくらはぎ}`) sit in markers this sweep did not touch and
were left in place. This is a `check_furigana_format.py` class: `\{[^|{}]*\}` whose contents are
entirely kana. (Related to the 2026-06-17 no-pipe brace sub-pattern under P9.)

Running false-positive rate across the 1,426 hand-verified short-base pairs (2026-08-09 through
2026-08-25): **~0.4%**.

**2026-08-29 systemic-fix run** — ninth per-entry short-base batch. 177 A1/A2 pairs (203
instances) across 123 entries, entries 06389-06810, each judged against a ±70-character context
window around the marker. **Two rejections, both polysemous katakana loanwords:**

- 06464's `二重のロック` (a door's double lock) → `08116_rokku`, *rock (music)*. This is the
  **fifth** firing of this single target, after 04562, 05762, 05909 and the original 2026-08-08
  フライ/パン pair. The 2026-08-25 refined rule still catches it — 08116's own notes state that
  "ロック as 'lock' is a different word with the same reading", and the declaration names the
  marker's own base form — so the case for shipping that detector class keeps strengthening. In
  the meantime a one-line denylist for `ロック → 08116_rokku` would have saved four adjudications.
- 06574's `コーラスパート` (chorus part, i.e. backup vocals) → `03106_paato`, whose entry covers
  **only** パート = part-time work. This is a **new false-positive family**: *the target entry
  silently covers a different sense*. It is not the self-declaring homophone family (03106 makes
  no disambiguating statement at all) and not the 2026-08-11 proper-name family (the readings and
  the lexeme agree). No notes-scanning rule can see it; the only tell is that the target's glosses
  and every collocation it lists belong to one sense while the marker's context belongs to
  another. Reading the context remains irreplaceable.

Families verified as groups in this band: reference-apparatus terms (頭注/傍注/巻末注/後注 →
2971x), building and infrastructure vocabulary (内壁/遮熱/単管/容積率/揚水/配電), baseball
statistics and roles (打数/奪三振/中継ぎ/抑え/好打者/四番), swimming technique (蛙足/プル/バタ足/
入水), janken hands (グー/チョキ/パー → 29915-29917, plus 後出し), legal-code lists (商法/訴訟法/
判例/法体系), body and medical terms (上腕/前腕/熱性/留置場), emotion nominalizations (悲しさ/
嬉しさ ← 悲しい/嬉しい), and place and proper names used as themselves (長崎, 成田, カナダ,
甲子園, 夏目漱石). Marginal applies resolved by opening the target entry rather than trusting its
gloss (the 2026-08-14 rule): 06783's `一部始終` → `04192_shijuu`, glossed as the adverb
"constantly" but whose notes carry an explicit second usage, "Noun: the whole story/sequence";
06450's `終活` decomposition → `29777_shuumatsu`; and 06798's `デジタル化` → `28335_ka`, the
bare-kanji-surface/tilde-base suffix precedent.

Running false-positive rate across the 1,603 hand-verified short-base pairs (2026-08-09 through
2026-08-29): **~0.4%**.

**The leak is now visible in the residue.** After this band, 123 mechanical pairs remain — but
41 of them sit *below* 06811, in territory already swept. About ten are the accumulated
deliberate rejections; the other ~31 are **new arrivals**, created by later `new-entries` runs
adding the target entry beneath a marker written months earlier (00622 名様, the 00658 counter
words, 01510 北極星, 02273 映画祭, and a run of place names). This is exactly the regrowth this
priority predicted from the start, and it is the standing argument for Tooling 19's
`manage_candidates.py` sync hook. The next sweep should be a low-ID catch-up band from 00007
rather than a continuation above 06810.

### Update 2026-09-02 — RESOLVED: 0 mechanical pairs remain

A 2026-09-02 `systemic-fix` run selected this item and, before opening any entry, re-ran the
detector: `check_stale_noentry.py --summary` and `--mechanical --json` both report **0 A1/A2
pairs dictionary-wide** (4,380 `noentry` instances examined; all fall in classes B/C/D/R/A3 or
unresolved). The 123-pair residue the 2026-08-29 update measured — including the 41 below 06811
and the predicted low-ID leak — is gone. The most likely cause is the 2026-09-02 dictionary-wide
mechanical relink (`build/auto_link.py`, 1,007,002 links placed as part of the Routine v3
overhaul; see `PROJECT_STATUS.md`), which appears to have re-resolved the remaining short-base
`noentry` markers as a side effect of its own headword/reading match, on top of the incidental
9-marker link from the 2026-08-29 new-entries run (30734–30753). No entries were opened or
changed this run. **Status set to `resolved`, `scope_estimate: 0`** in `backlog-queue.json`. The
underlying leak mechanism (new-entries runs creating targets for markers written earlier) is
unchanged, so if `--mechanical --json` ever returns pairs again, reopen this item rather than
filing a duplicate.


## Priority 36: Headwords written as bare kanji with no furigana braces (248 entries)

**Source**: 2026-08-01 routine systemic-fix run, reporting one entry — `27889_ageru`'s headword
is `挙げる`, not `{挙|あ}げる`, and neither `validate.py` nor `find_missing_furigana.py` sees it.
**Measured dictionary-wide by the 2026-08-02 wiki harvest**, where it turned out to be a
250-fold larger and still-active defect.

`headword` is a free-form string with a sibling `reading` field. The schema constrains `reading`
to kana but places no constraint at all on `headword`, so both `{娯楽|ごらく}` and `娯楽`
validate. The corpus has effectively decided the question anyway:

| Headword form | Count | Share of kanji-bearing headwords |
|---|---|---|
| Furigana-braced | **25,773** | **99.05%** |
| Bare kanji | **248** | 0.95% |
| Kana-only (no kanji) | 4,087 | — |

The 248 are a defect, not a variant convention. `entry_renderer.py` builds the entry page's
`<h1>` through `process_headword_with_kanji_links(headword)`, which emits ruby from the braces —
so a bare headword renders **without ruby on the one line of the page a learner reads first**,
in a dictionary whose stated rule is that all kanji carry furigana.

**Why every instrument misses it.** `find_missing_furigana.py` scans examples and notes;
`validate.py` checks the schema, which has no headword pattern; the furigana screener reads
example text. The field is checked by nothing. This is the same shape as
[Tooling 47](tooling-backlog.md#47-cross-reference-headword-fields-are-invisible-to-every-furigana-instrument-7-confirmed-defects)
— a `headword` outside `examples`/`notes` falls through every net — and the two should be fixed
by one pass over "every field that can hold Japanese".

**Fix stratification** — the `reading` field supplies the answer, so most of the batch is
provably safe:

| Class | Count | Fix mode |
|---|---|---|
| Headword is **all kanji** → `{headword\|reading}` is correct by construction | **197** | mechanical |
| Headword **mixes kana and kanji** (okurigana, katakana, 送り仮名) — needs alignment | 51 | per-entry |

The mixed class is where judgment lives: `挙げる`/あげる must become `{挙|あ}げる` (not
`{挙げる|あげる}`), and `エネルギー資源`/えねるぎーしげん must brace only the kanji tail.
51 entries is one comfortable systemic-fix batch.

**This is an active creation-time defect, not a legacy tail.** By creation month: **126 in
2026-07, 83 in 2026-05, 19 in 2026-06, 13 in 2026-08** — and only 7 predate 2026. By ID the
population is a series of recent creation blocks (27882–27906, 28000–28044, 28157–28174,
29443–29462, 29762–29791, 29856–29875, 30029–30048, **30165–30221**, **30298–30317**), with the
newest block created this month. Sweeping the 248 without the check in
[Tooling 56](tooling-backlog-resolved.md#56-nothing-checks-that-a-headword-carries-furigana) refills it
within weeks; the check is the item that matters, and it is a two-line ratchet
(`bare kanji in headword` → error) because 99.05% of the corpus already passes.

**Related**: [Furigana Strategy](../topics/furigana-strategy.md),
[Furigana Wrapper Anomalies](../topics/furigana-wrapper-anomalies.md),
[Tooling 47](tooling-backlog.md#47-cross-reference-headword-fields-are-invisible-to-every-furigana-instrument-7-confirmed-defects).

**RESOLVED 2026-09-06.** A re-detect at run time found 258, not 248 (10 more created since the
2026-08-02 measurement — the active-defect prediction held). All 258 swept: 203 all-kanji
headwords braced mechanically as `{headword|reading}`; 55 mixed kana/kanji headwords braced
per-entry, each new bracing validated by stripping braces and pipes back down to the original
headword and reading before writing. Zero bare-kanji headwords remain dictionary-wide.

**Ratchet shipped 2026-09-13.** [Tooling 56](tooling-backlog-resolved.md#56-nothing-checks-that-a-headword-carries-furigana)
/ [Tooling 96](tooling-backlog-resolved.md#96-find_missing_furiganapy-never-scans-the-headword-field) are
both closed: `build/validate.py` now carries `find_bare_kanji_headword_errors`, a hard ERROR
(no baseline needed — the corpus was already at zero) for any kanji in `headword` outside a
`{kanji|reading}` group; `build/find_missing_furigana.py` now scans `headword` too. Re-verified
0/30,683 entries flagged by either instrument at ship time.

## Priority 41: Conjugation tables generate the potential of a verb that is already potential — RESOLVED 2026-09-07

**Source**: 2026-08-03 routine new-entries run, which noticed `add_conjugations.py` producing
待ちきれられる and 待ちきれろ for `30367 待ちきれる` and suggested a suppression flag.
**Measured 2026-08-04, and the scope reaches basic-tier vocabulary.**

**Resolved 2026-09-07** by a `routine(systemic-fix)` run: `Potential`/`Passive`/`Imperative` rows
deleted from all 7 curated entries (`00557 できる`, `01165 見える`, `01229 聞こえる`, `02376 取れる`,
`06957 いける`, `15166 眠れる`, `30367 待ちきれる`), each verified individually, validated, and
self-checked. No further scope: the 7-entry list below was the whole shippable set. Queue item
`conjugation-potential-of-potential` closed; the generator-side guard remains open as tooling
item 70.

Conjugation tables are hard-coded into the entry JSON and rendered as a full table on the entry
page, so every wrong row is live on the site. Three of the dictionary's most common verbs publish
a potential form of a potential:

| Entry | Headword | Published "Potential" / "Passive" | Published "Imperative" |
|---|---|---|---|
| `00557_dekiru` | できる | できられる | できろ |
| `01165_mieru` | {見\|み}える | 見えられる | 見えろ |
| `01229_kikoeru` | {聞\|き}こえる | 聞こえられる | 聞こえろ |

できる is a **basic-tier** entry — the highest-traffic band in the dictionary.

**Two mechanical tests, and only one of them is usable.**

- *Headword shape* (`-きれる`): returns 9 entries, all carrying a Potential row — but it mixes the
  lexicalized potentials (待ちきれる, 割り切れる) with ordinary intransitive pair members (千切れる,
  途切れる, 振り切れる) whose potential is merely rare, not ungrammatical. **Unusable as a rule.**
- *Self-declaration*: the entry's own notes or gloss describe it as a potential form, and its
  conjugation table still carries a Potential row. Returns **6 — 取れる, 眠れる, いける, 聞こえる,
  できる, 待ちきれる — and all 6 are true positives.** This is an entry-internal contradiction:
  the prose and the generated table disagree with each other, which is exactly the class of defect
  `check_consistency.py` exists for.

The self-declaration test under-generates (見える does not say so in prose), so the shippable form
is: run the contradiction check, hand-add the small list of known lexicalized potentials, and
suppress `Potential`/`Passive`/`Imperative` rows for that set. Suppression is safe by construction
— a row that is not rendered teaches nothing wrong, while a wrong row teaches ungrammatical
Japanese. Queue item: `conjugation-potential-of-potential`; generator-side fix in tooling item 70.

## Priority 43: The 06800–07100 block is 96% unlinked — a bounded batch, not a frontier problem

**Scope**: 288 of 301 entries (**96%**) have zero inline word links in examples or notes
**Status**: open, batch-ready
**Filed**: 2026-08-06 (measured); the underlying band has now been reported by fifteen runs

The 06000–07999 zero-link band is the most-refiled observation in the project — traced
continuously from ~06150 to 06798 with no exception found by any run — and the standing wiki
position has been that it is *not* a defect: zero-link entries are the polish frontier, and
[the informational item below](#informational-entries-with-zero-inline-links-23294-are-the-polish-frontier-not-a-defect)
says so at length. That position is still right about the 23,294 entries as a whole. It is
wrong about this block, for one measured reason.

**The frontier crawls through it at roughly one-fifth normal speed.** These are largely
grammar-expression and advanced-vocabulary entries created in one batch on 2026-01-18 (として,
にとって, に伴い, DM, プライバシー, 運休 …), and a comprehensive-polish run that meets them
spends its entire entry budget writing links from scratch instead of polishing. Runs
immediately below the block (06802–06808) and immediately above it, polished more recently,
are fully linked — so the block is not a frontier position, it is a **wall the frontier is
grinding through at a cost the frontier cadence was not sized for**.

That is what makes it a batch rather than a backlog entry. The work is the same work either
way; doing it as a dedicated `systemic-fix` sweep over 06800–07100 removes it from the
critical path of every polish run for the next several weeks, and it is exactly the workload
[Tooling 82](tooling-backlog.md)'s link proposer was prototyped against — the run that wrote
the prototype reported it cut per-entry cost on 15-example entries "by a large factor".

**Sequencing note**: run [Tooling 78](tooling-backlog.md)'s wrong-target detector and the
[P35](#priority-35-stale-noentry-inline-links--3797-markers-now-resolve-2887-mechanically)
stale-`noentry` resolution *before* the sweep, not after. Writing 288 entries' worth of new
links against a lookup that answers katakana from `by_headword` only
([Tooling 76](tooling-backlog.md#76-word_id_lookupjson-answers-katakana-lookups-from-by_headword-only))
is how a fresh cohort of spurious `noentry` markers gets created — and a `noentry` written
today is a P35 item tomorrow.

## Priority 48: Inline links with the base-form segment missing entirely (17 instances / 7 entries)

**Source**: 2026-08-08 routine polish observation; **sized 2026-08-08**, and the scan found one
shape the observation did not.

`validate.py` already reports these, so they are not undetected — they are unfixed.
The malformed links are `⟦surface→noentry⟧`: the base-form segment and its full-width colon
are gone, where the well-formed shape is `⟦surface→base：entry_id⟧`. Because every `noentry`
scan in the project anchors on `→base：noentry`, **these are invisible to
[P35](#priority-35-stale-noentry-markers)'s sweep and to `check_stale_noentry.py`**, and would
have survived it silently.

**Scope**: **17 instances across 7 entries** — 01340, 03022, 04757, 06443, 06444 (5 instances),
06447 and one other; concentrated in 064xx as reported. **Status**: open, batch-ready.

**Two shapes, not one.** Fifteen are the reported `⟦X→noentry⟧`, repairable mechanically: the
base form equals the de-furigana'd surface in every sampled case
(`⟦{数十万円|すうじゅうまんえん}→noentry⟧` → `…→数十万円：noentry⟧`). The other two, both in
**03022**, are `⟦{観光|かんこう}⟧` — **no arrow at all**, neither base form nor target. Those
need a lookup (観光 has an entry) rather than a rewrite, so handle 03022 by hand.

## Priority 50: Zero links *anywhere*, behind the frontier (55 entries) — the other half of P46

> **Re-measured 2026-08-15: 54 entries**, and they fall in six contiguous ID runs rather than
> scattered — see [Updates 2026-08-15 (run 2)](#p50-re-measured-54-from-55-and-the-residue-is-contiguous-runs).

**Source**: two independent 2026-08-09 routine polish observations, both proposing the same
instrument — "a detector that reports entries with Japanese examples containing no ⟦⟧ at all
would size this block precisely and is cheap to write — it is a pure absence test, no judgment
needed" (on 06842–06844), and "worth a targeted detector for entries with kanji-bearing
examples and no ⟦…⟧ at all" (on 06844/06975/07099). **Sized 2026-08-09 by whole-corpus scan**,
and as with P46 the measurement changes what the item is.

**Run unfiltered, the proposed detector returns 23,404 of 30,316 entries (77%)** — and the
split says exactly what it is measuring:

| Population | Entries |
|---|---|
| Zero-link, **below** the polish frontier (`next: 06845`) | **55** |
| Zero-link, **above** the frontier | 23,349 |

To within 0.2%, "entries with kanji examples and no links" *is* "entries the frontier has not
reached." That is the finding already recorded in the Informational note above and in
[Inline Link Integrity](../topics/inline-link-integrity.md#zero-link-entries--23444-and-not-a-defect),
whose standing instruction is **"do not file a zero-link detector."** These two observations
are its sixth and seventh independent rediscovery, which is itself the item's most useful
signal (see P46 and the "why these keep being rediscovered" section on that page).

**Filtered to below the frontier, however, the same scan yields a real 55-entry queue** — the
strict sibling of [P46](#priority-46-notes-fully-linked-examples-completely-bare--resolved-2026-09-28).
P46 is *half*-linked entries the frontier passed; this is *un*-linked entries the frontier
passed. Both are work no cursor will ever return to. The 55 are almost entirely contiguous
blocks, not scattered singletons:

| IDs | n | Character of the block |
|---|---|---|
| 03949–03969 | **21** | single-kanji `〜` entries (空/元/後/今/最/際/初/所/前/相/…), created 2026-01-13 |
| 06006–06014 | 9 | anatomy block (脊椎, 人体, 毛細血管, リンパ, 骨髄, 呼吸器, 消化器, 循環器, のどぼとけ) |
| 06670–06676 | 7 | i-adjective block (細長い, 平たい, みずみずしい, ずぶとい, かいがいしい, 生真面目, 愚か) |
| 06593–06598 | 6 | mixed nouns (保存料, 納品書, 骨組み, オフサイド, オンデマンド, ペーパーレス) |
| 06363–06367 | 4 | ピント, 編み物, ミシン, 断層 |
| 04620, 04623 | 2 | 乗り越える, 追い越す (15 and 10 examples each) |
| 03100, 03356, 04974, 06109, 06703, 06747 | 6 | isolated |

**Detect**: entry has ≥1 `examples[].japanese` containing kanji, zero `⟦…⟧` anywhere in the
file, and numeric ID < the comprehensive frontier. Mechanical.
**Scope**: **55 entries**. **Status**: open, batch-ready, no cursor needed.

**These are not unlinkable entries.** Spot-checks confirm ordinary linkable vocabulary sitting
bare: 03949 空〜 has 空港/予約/迎える/行く; 06670 細長い has 廊下/指/島国; 06006 脊椎 has
病気/手術/座る. And their `modified` stamps are polish-run dates spread across 2026-03 to
2026-07 (03949: 2026-04-07; 06671: 2026-07-28; 06674: 2026-07-28), so these entries were
*worked on* — repeatedly — and the linking step simply did not run on them.

**Why the block shape matters**: 21 of the 55 are one run of single-kanji `〜` entries, whose
own headword is a bound morpheme rather than a word. A linking pass that reached them may have
stopped because the *headword* is not linkable and treated the entry as done — a plausible
session-shape cause distinct from P46's "ran out of context." Whoever works this queue should
take that block last and decide the convention for bound-morpheme entries once, rather than 21
times.

## Priority 52: Kanji headwords with no furigana at all (259 entries) — invisible to every furigana instrument

**Source**: 2026-08-09 routine polish observation. **Measured 2026-08-10 across all 30,345
entries: 259 entries**, confirming the filed count exactly.

`CLAUDE.md` states the rule without qualification — "All kanji must have furigana:
`{漢字|かんじ}` — in headwords, examples, AND notes." These 259 entries carry a bare kanji
headword: `萼`, `言い値`, `召し上がる`, `ご覧になる`, `赤ん坊`, `瓦礫`, `早炊き`.

**The reason nothing catches them is confirmed in the source.** `build/find_missing_furigana.py`
reads the headword at line 101 — but only to label its output. The `fields_to_scan` list it
builds immediately after contains notes, definition explanations, and examples; **the headword
field is never appended to it**. So the one field every learner reads first is the single field
the project's furigana scanner does not scan, and `make check-furigana` reports these entries as
clean.

**Severity is presentational, not data loss.** The rendered page still shows the reading — it is
emitted as a separate `entry-reading` line under the headword — so the learner is not left
without it. What breaks is the ruby presentation every other entry has, plus per-kanji reading
attribution on multi-kanji headwords (瓦礫 renders as two kanji links with a single がれき
underneath, where 「{瓦|が}{礫|れき}」 would attribute each).

**This is an active regression, not settled debt** — the creation-date distribution says the
leak is in the current entry-creation path:

| Entry created | Bare-kanji headwords |
|---|---|
| 2026-07 | **126** |
| 2026-05 | 83 |
| 2026-08 (10 days) | **24** |
| 2026-06 | 19 |
| 2026-01 | 7 |

At 24 in the first ten days of August the backlog is growing by roughly 70/month, so a cleanup
sweep run without the validator check would be re-filed within a quarter.

**Detect**: `re.search(r'[一-鿿]', headword) and '{' not in headword`. One line.
**Fix**: mechanical where the `reading` field is the whole headword's reading (single kanji:
萼 → `{萼|がく}`; opaque compounds: 瓦礫 → `{瓦|が}{礫|れき}` needs the per-kanji split);
**needs care** for mixed kana/kanji forms — 言い値 → `{言|い}い{値|ね}`, 召し上がる →
`{召|め}し{上|あ}がる` — where the kana in the headword must be aligned out of the reading first.
Roughly half the 259 are the easy class.
**Scope**: **259 entries**. **Status**: open, batch-ready in two passes (easy class first).

**Ship the validator check with the sweep, not after it.** Adding the headword to
`fields_to_scan` costs one line and converts this from a recurring cleanup into a one-time one.
Filed as [Tooling 96](tooling-backlog.md).

**RESOLVED 2026-09-13 (duplicate filing).** This is the same defect as
[Priority 36](#priority-36-headwords-written-as-bare-kanji-with-no-furigana-braces-248-entries)
(same detector regex, same population), which a 2026-09-06 systemic-fix run already swept to
zero — this item's `backlog-queue.json` record was never updated to reflect that, which is why
the scheduler picked it again today. Re-verified 0/30,683 entries at run time. The validator
fix this item asked for is shipped in the same run (see the P36 resolution note): `validate.py`
now hard-errors on bare kanji in `headword`, and `find_missing_furigana.py` scans it.

### Priority 55: Inline links that resolve to a homophone of the intended word — RESOLVED (2026-09-11)

A 2026-09-11 systemic-fix run worked all 23 confirmed occurrences across the 22 source entries
listed below: 12 repointed to the entry the base form actually names (深く→深い, 感→〜感, 系→〜系,
純→純〜), 5 consolidated from a link split across two or three markers (お好み焼き, 吸い物,
終身雇用, 腑に落ちない) into one link on the compound's own entry, and 6 unlinked because no entry
exists for the base form (用地, 専任, 五時, 詩的, 詩集, 詐称, 天賦, 進水, 書架, 科す — each queued
as a candidate) or because the base was a bare kanji-component gloss rather than a word (温 in
温帯's etymology note). `check_link_baseform.py --no-allowlist` now returns 0 DISAGREE cases
outside the allowlist. Decisions logged in `reviews/decisions.jsonl`; see also the self-check's
two unrelated adjudications on 00181 and 02496 logged the same run.

A 2026-08-13 new-entries run found 04231 振り返る linking the base form 顧みる at
`13656_kaerimiru`, which is 省みる — a different verb with the same reading. It asked for a
sweep. This harvest ran the sweep, and the useful result is how small the class is after the
2026-07-31 `systemic-fix` batch already repaired 87 of them (機能→昨日, 性格→正確, 会社→外車).

Of 273,656 inline links, 1,491 have a base form that matches neither the target's headword nor
its reading, and **97% of those are legitimate conventions** — affix headwords (`〜的`),
slash headwords (`速い／早い`), する-verb bases against noun headwords, and orthographic
variants. The residue that is a real defect: **about 23 links whose base form is a different
word that merely shares the target's reading.**

| link base → target | reading |
|---|---|
| 終身 → `09947` 就寝 | しゅうしん |
| 用地 → `04088` 幼稚 | ようち |
| 詩集 → `05411` 刺繍 | ししゅう |
| 詩的 → `05630` 指摘 | してき |
| 詐称 → `18658` 査証 | さしょう |
| 天賦 → `07376` 添付 | てんぷ |
| 進水 → `09238` 心酔 | しんすい |
| 専任 → `11607` 仙人 | せんにん |
| 書架 → `11740` 初夏 | しょか |
| 五時 → `16131` 誤字 | ごじ |
| 深く → `14884` 不覚 | ふかく |
| 科す → `00537` 貸す | かす |
| 感 → `01076` 缶 · 温 → `02550` 恩 · 系 → `02691` 計 · 純 → `03342` 順 · 吸 → `01057` 酢 · 腑 → `09512` 負 · 焼 → `03096` 〜屋 | single kanji |

Source entries: 00181, 00230, 00365, 00445, 00451, 00504, 02139 (×2), 02494, 02496, 02628,
02772, 03445, 03460, 04472, 04475, 04479, 04484, 04489, 04840, 04875, 04955, 05984.

**Why it is worth doing as a batch**: the link resolves, renders and clicks, so nothing in the
project can see it — `validate.py` checks that the ID exists, and the §4 semantic self-check
demonstrably does not read links (the 2026-07-31 batch's self-check returned zero findings on
the dimension it had just repaired). The fix per instance is to repoint or drop one link, and
the evidence is in the two entries. A second, cosmetic residue of ~13 (陽射し/日差し,
産まれる/生まれる, 鍼/針, 龍/竜, 棹/竿 …) is the right word spelled non-canonically in the base
slot; leave it. Full filter cascade and method:
[Inline Link Integrity](../topics/inline-link-integrity.md) → "Shape 1, measured dictionary-wide".

### Priority 57: Cross-reference targets that hold no references of their own — 1,550 entries

**Source**: two polish runs, 2026-08-13 (00812 宿題, 00970 緑, 01392 毛, 01510 星, 02206 草,
02265 野菜 — "six for six") and 2026-08-13 again (02266 休み, 02273 映画, 02883 先, 00151 括弧,
00374 私鉄, 01351 お見舞い — six for six a second time). The second filing added a hypothesis:
*"the asymmetry report may be under-reporting because it only looks at entries that have at
least one reference."*

**The hypothesis is wrong, and the item is real anyway.** `find_asymmetric_references()` in
`build/find_merge_candidates.py` iterates over *sources* and reports every A→B with no B→A, so
a target holding zero references is exactly the case it does report. Nothing is invisible.

What is true is that its output is undifferentiated. Measured over the current corpus:

| | count |
|---|---|
| references with a `target_id` | 21,444 |
| symmetric pairs | 6,242 |
| **asymmetric one-way pairs** | **8,633** |
| …of which the target has **no references at all** | **2,183** |
| distinct such bare targets | **1,550** (19 basic, 202 core, 1,329 general) |
| entries with no references of either kind, dictionary-wide | 17,763 |

The 2,183-pair sub-class is the one worth batching, because for those entries the back-reference
decision is already made: another entry has judged the relationship worth recording, and the
target has no reference list to weigh it against. The remaining 6,450 pairs are genuine
editorial judgment — the target has references and chose differently — and should not be swept.
Most-pointed-at bare entries: 01433 正月 (10 inbound), 01464 注意, 02504 秘密, 04117 温泉 (8
each), 00478 持つ, 02773 裁判, 03663 予算 (7 each).

**Distinct from `crossref-missing-from-notes-prose` (1,402)**, which is about words named in
notes prose; this one needs no text analysis at all — it is two set operations over `target_id`s.
**Detect**: pairs from `--asymmetry-only` whose target's `cross_references` **and**
`prominent_see_also` are both empty. **Scope**: 2,183 pairs / 1,550 entries. **Status**: open.
The twelve entries the two polish runs fixed by hand are already out of the set, which is why
none of them appears in this measurement.

### Re-discoveries needing no new item

- **`inline-link-block-06800-07100`**, sixth, seventh and eighth filings: 06910–06913
  (interjections/fillers), 06915–06918 (colloquial particles), 06919–06925 (っていう, ていうか,
  及び, 並びに, 若しくは, 故に) — all reported as *zero* links in examples and notes. The frontier
  is inside the block and paying per-entry what the sweep would pay once. Unchanged advice.
- **`inline-link-split-compound` (P47, 443 pairs)**: 03795 我々's notes link 私 and たち as two
  adjacent separate links although 28351_watashitachi (私たち) has its own entry. Textbook
  instance, and the shape the polish run proposed as a check — adjacent link pairs whose
  concatenation is itself a headword — is precisely P47's detector.
- **`inline-link-stale-noentry` (P35, 920 pairs)** and **`stale-calendar-month-links` (29)**:
  three more sightings — 06916 ぜ pointing わよ/のよ at `noentry` with 30248/30249 live, 03500
  半ば pointing 月 (がつ) at `noentry` three times with 30418 live, 04091 利害 pointing 利 at
  `noentry` with 29142 live. Both detectors already find these. The 2026-08-13 polish run adds
  the most useful datum yet for scheduling it: **a fourth consecutive band (03167–03756, 181
  pairs) where the external self-check raised zero objections to a link-target substitution**,
  so the context-checked short-base fix is now well evidenced as safe. Four polish runs in three
  days have each cleared a handful by hand; one `systemic-fix` run would clear the class.
- **`tag-sole-general` (3,681)**: two independent density readings this window — 47 of 129 tag
  flags in 09309–09808 were sole-`general` narrowness swaps (all rejected as a family, per
  standing policy), and 7 of a 33-entry self-check sample in the 03xxx band carried
  `semantic: ["general"]` on a word with an obvious in-list category (all seven applied). The
  contrast is the whole argument for working it deterministically: the *detector's* hit rate in
  the 03xxx band is high and the *reviewer's* re-report of the same population is noise the
  project pays for by the range.

### Priority 59: Single-kanji サ変 verbs whose generated potential form is not Japanese — 32 entries

**Source**: the 2026-08-14 `new-entries` run (30635–30653), which hit the bug while creating
30647 処する, fixed that one entry by hand, and filed the class with two named witnesses
(08053 察する, 14629 面する) and a detection rule.

**The rule is right and the scope is 32 entries.** `build/add_conjugations.py` builds the
potential form of every `conjugation.type: "suru"` verb as 〜できる. That is correct for
漢語+する compounds (勉強する → 勉強できる) but wrong for the single-kanji サ変 verbs, which take
〜せる: 愛せる, 発せる, 接せる. 愛できる is not a possible Japanese word, and it is currently
printed in the conjugation table on 32 entry pages of the live site.

Measured 2026-08-15 (`conjugation.type == "suru"`, headword's pre-する portion one character,
reading the `Potential` row out of `conjugation.forms`):

| | count |
|---|---|
| `suru`-type conjugation tables | 4,592 |
| …whose stem is a single character | 33 |
| …**carrying the impossible 〜できる potential** | **32** |
| …already correct | 1 (30647 処する, fixed by hand at creation) |

The 32: 01811 愛する, 02045 関する, 02126 対する, 02129 達する, 02297 適する, 02401 罰する,
08053 察する, 09142 屈する, 09168 臆する, 09794 熱する, 11664 介する, 11906 制する, 11966 反する,
11970 博する, 11971 即する, 12003 呈する, 12402 属する, 12567 徹する, 12776 扮する, 12920 接する,
13400 有する, 13401 瀕する, 13639 発する, 14342 要する, 20837 さする, 21490 没する, 23992 議する,
25545 値する, 27887 害する, 28650 脱する, 29124 喫する.

**Batch-ready and mechanical**: rewrite the `Potential` row's `affirmative`/`negative` from
〜できる/〜できない to 〜せる/〜せない. The transformation cannot introduce an error for this class
because 〜できる is not a possible form of it. Fix `add_conjugations.py` first (Tooling 122) or
the next `--force` run reintroduces all 32.

**One of the 32 is a different and worse defect.** 20837 さする is tagged `verb-godan` (correctly
— 擦る is a godan verb) but carries a **サ変 conjugation table end to end**: さします, さした,
さしよう, さすれば. Every row is wrong, not just the potential. It is in this list only because
its headword happens to end in する. See Entry Follow-ups; the deterministic check that found it
is Tooling 120.

**RESOLVED 2026-09-12.** A 2026-09-12 systemic-fix run fixed `add_conjugations.py` first (Tooling
122), then re-ran this section's own detection rule against the live dictionary rather than
trusting the list above verbatim, and found two discrepancies worth recording. First, the "The
32" list above enumerates only 31 IDs — it omits 14629 面する, which the rule does catch and which
was genuinely still affected. Second, 20837 さする was **already fully correct** (a proper godan
table, no サ変 residue) by the time of this run — some other session fixed it outside this item,
so the "different and worse defect" above is stale and needed no action. Net: 31 entries fixed
(the 30 above still affected, plus 14629; 20837 excluded as already fixed; 30647 excluded as
already correct per the original measurement). One of the 31, 27887 害する, turned out to have
lost furigana across its *entire* conjugation table, not just the Potential row — a separate,
pre-existing defect, fixed by regenerating its whole table with the corrected generator rather
than patching one row. All 31 validate; self-check and link-check ran clean apart from three
unrelated pre-existing flags on two entries (adjudicated, see `reviews/decisions.jsonl`
2026-09-12T00:46:00Z). Status moved to `resolved` in `backlog-queue.json`.

### Priority 60: Katakana wrapped in furigana braces — RESOLVED (was 275 instances / 229 entries)

**Source**: the 2026-08-14 `systemic-fix` run (P35 band 03757–04458), which found
`{ラベル|らべる}` in 03995 宛名, noted that neither `validate.py` nor `find_missing_furigana.py`
can see the inverse case (furigana supplied where none is wanted), proposed the detector cut
("brace groups whose base is all-katakana"), and recorded the scope as unmeasured.

**Measured 2026-08-15: 275 instances across 229 entries**, spread over the whole ID range rather
than one creation batch — 00138 through 30640.

| field | instances |
|---|---|
| `notes` | 135 |
| `examples[].japanese` | 129 |
| `definitions[].explanation` | 11 |

It renders. `docs/entries/00000/00138_kaisetsu.html` currently emits
`<ruby>ニュース<rp>(</rp><rt>にゅーす</rt><rp>)</rp></ruby>` — the live site prints にゅーす as
ruby text above ニュース, which is information-free and reads as a mistake to the learner the
ruby is for. This is the first class on this page that is both invisible to every furigana
instrument *and* visibly wrong to a reader.

**Provably safe to strip.** Of the 275, **271** have a reading that is the exact kana
transliteration of the katakana base, and 3 more repeat the katakana unchanged
(`{ホスト|ホスト}` in 30640, `{コンピュータ|コンピュータ}` in 27356, `{ホルモン|ホルモン}` in
28936) — for all 274, deleting the wrapper and keeping the base loses nothing.

**The 275th is a genuine reading error the class was hiding**: 23394 二枚貝 carries
`{カキ|がき}` — oyster, read がき instead of かき. No furigana instrument could ever have found
it, because they all key on kanji. Fix that one by hand; sweep the other 274.

**Resolved 2026-09-13.** A systemic-fix run re-scanned every entry field directly for a
katakana-only furigana base (not via `check_furigana_format.py`'s `pure-kana` bucket, which also
catches numerals and other non-katakana kana-only bases and does not isolate this class) and found
only the one instance above still standing — the other 274 had already been stripped by
intervening polish/systemic-fix runs without this item being marked resolved. Fixed 23394 by hand
(`{カキ|がき}` → `カキ` in `definitions[].explanation`, matching the correct かき reading already
given elsewhere in the entry's notes) and re-scanned: zero katakana-base furigana wrappers remain
in the dictionary. The merge with `katakana-hiragana-reading-wrappers` proposed below is still an
open queue-hygiene action for whoever owns that item.

### Retired 2026-08-15: both proposed formality detectors

Two runs on 2026-08-14 filed what is recognisably the same sighting from opposite ends, each
proposing a mechanical detector. Neither survives measurement. Per the Instrument Defects case-10
rule, the commands are quoted.

**(a) "`formality: formal` where the entry's own REGISTER line says neutral."** Filed by the
polish run, which saw it on three of four frontier entries (06927, 06928, 06929). Scanning all
**5,067** `formality: formal` entries for a `REGISTER` line containing "neutral" returns **8**,
and six of the eight are correct as tagged — they say "Neutral **to** formal" (01182 尋ねる,
06289 新規, 06938 疎外感, 03103 について), "Formal/polite for sense 1; neutral … for sense 2"
(07801 粗相), or "Somewhat formal/literary; neutral to negative *connotation*" (09232 辟易する),
where "neutral" is describing connotation, not register. At most two are candidates. The class
the run saw was real and the run fixed it; the residue does not justify an instrument. The
existing queue item `tag-formality-contradicts-register-note` (scope 5) is updated to reflect
this rather than left implying a live batch.

**(b) "`formality: formal` where the only 'formal' string in notes attaches to a
cross-referenced word."** Filed by the systemic-fix run from 03922 削る, 04077 火傷, 04222 取り除く.
All three **already read `formality: neutral`** — the same run fixed them, so the filing describes
its own completed work. Testing the proposed rule anyway (formal-tagged entries whose notes
contain "more formal"/"is the formal"/"formal equivalent" preceded by Japanese text) returns
**419** entries, and the sample is dominated by the *correct* case: 00122 寺院 ("寺院 is more
formal than お寺"), 00147 価格 ("the formal term for price"), 00252 苦情, 00264 給与 — all
entries where the formal word being described **is the headword**. Separating "this word is
formal" from "that other word is the formal one" is the semantic judgment, and it is the whole
of the task. Not mechanizable as specified.

### Re-discoveries needing no new item

- **"A dedicated systemic-fix backlog item listing every sole-`general` entry"** (2026-08-14
  accuracy-review; 13 of 39 applied fixes that run were sole-`general` swaps) —
  `tag-sole-general` has been open and `batch_ready` since 2026-08-01. Re-measured 2026-08-15 at
  **3,642 entries** (3,151 general, 442 core, 49 basic), down from 3,681 on 2026-08-14, i.e. the
  hand-clearing is running at roughly 40/day against a class of 3,600. The second sighting the
  same window (systemic-fix: 7 of 36 sampled in 03900–04450, ~19%) is a density reading of the
  same population, consistent with the dictionary-wide 12%.
- **Off-vocabulary tags cluster by creation batch, not ID neighbourhood** (2026-08-15
  accuracy-review, 22 in 10687–11200 concentrated in 10688–10810 and 10968–10975) — a shape note
  on `unknown-semantic-tags` (998 entries), not a new item. The run's own conclusion, that a
  deterministic `VALID_SEMANTIC` sweep finds these far more cheaply than a paid model review,
  is the same finding as Tooling 118 below and is now the third independent measurement of it.
- **Stale `noentry` markers** (2026-08-14 polish, 04930 からし/水戸) — P35 /
  `inline-link-stale-noentry`, already the lowest-numbered open batch-ready item.
- **Compound-element inline links are decided by the target entry's notes, not its gloss**
  (2026-08-14 systemic-fix; 込む → 00719, 思い → 10248, four applies that gloss-only screening
  would have rejected) — the 2026-08-13 年寄り臭い → 01133 臭い precedent, now with three
  witnesses. Recorded on [Inline Link Integrity](../topics/inline-link-integrity.md); no item.
- **The 06900+ zero-link band** (filed twice this window as a "creation batch that skipped
  linking, worth a targeted sweep") — it is not a batch artifact. See
  [Inline Link Integrity](../topics/inline-link-integrity.md#zero-link-entries--23444-and-not-a-defect),
  where this harvest replaced the single-window growth note with a 66-day measurement.

### P63. Collocation-section heading near-synonyms — 730 entries, heading-only rename

**Source**: 2026-08-16 polish run, via [Tooling 125](tooling-backlog.md).

`check_consistency.py --issue no-collocations` flags 6,759 entries, **55% of them wrongly**
(Tooling 125). Most of that is a checker defect and is filed there. What remains here is the
genuinely mechanical residue: headings that are near-synonyms of a heading the dictionary
already uses overwhelmingly, where the rename loses nothing.

**Measured 2026-08-16 (30,484 entries), line-anchored on the `notes` field:**

| Heading | Entries | Action |
|---|---|---|
| `COMMON COLLOCATIONS:` | 19,928 | house standard — leave |
| `COMMON PATTERNS:` | 3,544 | house standard — leave |
| `COLLOCATIONS:` | 330 | → `COMMON COLLOCATIONS:` |
| `PATTERN:` | 154 | → `COMMON PATTERNS:` |
| `PATTERNS:` | 115 | → `COMMON PATTERNS:` |
| `USAGE PATTERNS:` | 92 | → `COMMON PATTERNS:` |
| `KEY PATTERNS:` | 39 | → `COMMON PATTERNS:` |

**Scope: 730 entries.** Transformation is line-anchored on the heading only; no body text moves.

**Explicitly out of scope, and this is the point of the item.** The filing run proposed
standardising *everything* to `COMMON COLLOCATIONS:`. That would destroy real distinctions:
`COMMON EXPRESSIONS:` (1,668), `SIMILAR EXPRESSIONS:` (531), `RELATED EXPRESSIONS:` (257) and
`PARTICLE PATTERNS:` (196) are different sections documenting different things, and merging
3,460 of them into "collocations" to satisfy a checker inverts the dependency. Fix the checker
(Tooling 125); rename only these 730.

### P64. Okurigana swallowed into the furigana ruby — RESOLVED 2026-09-14

**Resolved** by a 2026-09-14 systemic-fix run: shipped `build/check_okurigana_ruby.py` (the rule
below, as a standing script) and hand-verified every hit. 77 of 121 instances (76 entries) were
real bugs and were fixed; 30 across 20 (kanji, reading) pairs were genuine exceptions — complete
atomic readings with no separate kana slot in real orthography (`{冷|ひや}{奴|やっこ}`,
`{源|みなもとの}{頼朝|よりとも}`), name/nanori readings (黒澤`{明|あきら}`), and on-yomi +
sokuon misread as kun-yomi okurigana (`{換|かん}`, `{悪|あっ}化`) — and were left as-is. Detail
in [Tooling 130](tooling-backlog.md). The script stays in `build/` for the next sweep, since new
entries can reintroduce the pattern.

### P64. Okurigana swallowed into the furigana ruby — 123 instances, invisible to every checker

**Source**: 2026-08-16 polish run (04651 {関節痛|かんせつつう} carries `{痛|いたみ}` where the
correct form is `{痛|いた}み`). Detection rule and confirmation that no existing detector sees
it: [Tooling 130](tooling-backlog.md).

Structurally the mirror of P60 (katakana wearing ruby): every furigana instrument asks *"does
this kanji have a reading?"*, and here it does — the reading has simply absorbed the okurigana
that belongs outside the braces. The site renders `<ruby>痛<rt>いたみ</rt></ruby>み` or drops
the okurigana entirely, and the learner reads a wrong reading for the kanji.

**Detection**: for a single-kanji base K with reading R, flag R when a proper prefix of R is a
common reading of K elsewhere (R occurs ≤3×, prefix ≥10×).

**Measured 2026-08-16: 90 distinct (kanji, reading) pairs / 123 instances.** The head of the
distribution is about as strong a signal as this project has produced —
`{切|きり}` ×1 vs `{切|き}` ×3,631; `{入|いれ}` ×1 vs `{入|い}` ×2,785; `{付|つき}` ×1 vs
`{付|つ}` ×2,585; `{受|うけ}` ×1 vs `{受|う}` ×2,236; `{痛|いたみ}` ×1 vs `{痛|いた}` ×810.

**Per-entry verification required — not mechanical.** The same output contains genuine readings:
`{止|とど}` is correct (とどまる), and a few entries deliberately wrap a whole word. 123
instances is small enough to open each one, which is the standard §B batch shape.

### Refuted: `check_stale_noentry.py` under-weights notes

The 2026-08-20 polish run's `[entry]` observation reported three stale `noentry` links living in
*notes* rather than examples (01107 欲しい `⟦～たい⟧`, 06983 組み込む `⟦{込|こ}む⟧`, 01384 君
`⟦あんた⟧`) and asked whether the detector weights notes as heavily as examples.

It does. `build/check_stale_noentry.py:135` scans `notes` and `usage_notes` before it reaches
`examples` at line 139. The three sightings are outside the ID bands the P35 sweep has covered
(the 2026-08-20 run worked 05000–05857), not detector blind spots.

Current P35 population, measured this harvest: **4,877 `noentry` instances / 4,372 distinct
pairs in 2,300 entries**, of which the safe mechanical bucket (A1+A2) is **452 pairs / 510
instances**. The item is healthy and simply has more bands to walk.

### Re-discoveries needing no new item

- **Sole-`general` on basic/core abstract nouns** (2026-08-17: 00770 勉強, 00882 最初 vs.
  legitimately-general 00829 場所) — already open and batch-ready; the observation's genuinely
  new content is the **"location/space" vocabulary gap** it identifies, which is added to the
  standing tag-vocabulary escalation below rather than filed separately.
- **The accuracy reviewer's `tags` dimension is dominated by in-list narrowness nits**
  (2026-08-16: 30 of 38 flagged entries) — this is [Tooling 111/118](tooling-backlog.md)'s
  measured family, reproduced for a sixth window in
  [Quality Metrics §21](../topics/quality-metrics.md).
- **Furigana screening's truncated-reading false positive** (2026-08-16: all 45 flags in
  12342–12900) — [Tooling 119](tooling-backlog.md#119-screening-prompt-should-quote-the-furigana-pair-verbatim-before-judging-it),
  now with two consecutive exactly-zero adjudication windows behind it (§21).
- **The "target's own notes declare a same-reading different word" P35 false positive**
  (2026-08-20, third firing, including the *identical* 08116_rokku pair rejected by hand at
  04562 on 2026-08-16) — the demotion rule proposed on 2026-08-16 is restated with its
  recurrence count as Tooling 134.
- **The 2026-08-11 proper-name P35 false-positive family needs a boundary** (2026-08-20:
  05387 ⟦日光⟧ → 03515_nikkou looks like a member but is not, because 03515's notes document the
  place-name sense). The operative test is **whether the target entry documents the proper-noun
  sense anywhere, not whether its lead gloss carries it** — the same "open the target rather
  than trusting its gloss" rule recorded on 2026-08-14. Added to the family's description in
  the P35 notes; no new item.

### Refuted: a `formality: formal` detector for everyday concrete nouns

The 2026-08-21 polish run fixed **06994 ゴミ箱**, tagged `formality: "formal"` for a household
rubbish bin, and proposed "a cheap detector for `formality: formal` on daily-life concrete
nouns".

As specified the detector would flag **214 entries** (`formal` + `noun` + a concrete/daily-life
semantic tag), and the overwhelming majority are Sino-Japanese words that are *legitimately*
register-marked — 00146 果実, 01616 昼食, 01825 衣服, 02861 お手洗い, 01593 ご主人. Precision would
be very low by construction, because the predicate cannot distinguish "concrete everyday object"
from "formal word for a concrete everyday object", which is exactly what the tag is for.

The high-precision cut inside it is tiny and worth recording: restricted to **pure-katakana
headwords** the population is **4 entries** — 05081 バイク, 06960 デバイス, 08988
オペレーティングシステム, 03855 タイトル — and three of the four look wrong on sight. (03855 タイトル
is a bonus find: its semantic tags read `communication`, `food`, `leisure`, `tool`, a textbook
[P11](#priority-11) example-topic contamination.) Four entries is not a detector, it is a
follow-up, and it is recorded in [Entry Follow-ups](entry-followups.md).

Note also that the 29 basic/core-tier members of the 214 are already inside
[`tag-register-marked-basic-core`](#register-markedness-on-ordinary-vocabulary--231-basiccore-nouns)
(231 entries), so the genuinely actionable slice of this proposal was open before it was made.

### Refuted: the sole-`general` detector is not filtering 06985–06994

The same run observed that 6 of the 10 frontier entries carried sole-`general` semantic tags and
asked whether `check_tag_drift.py`'s sole-`general` check "should be reaching these… worth
confirming they are in its queue rather than being filtered out."

It is not filtering them. The check's current queue holds **3,591 entries** and starts at
00005; none of 06985–06994 appear in it because **that run fixed all ten**, on 2026-08-21
(06985 → `art`/`culture`, 06986 → `leisure`/`entertainment`, 06987–06988 → `music`, 06990 →
`art`/`culture`, 06991 → `tool`/`leisure`, 06992 → `nature`/`leisure`). A detector queue read
after the fix cannot show the entries the fix removed. No defect; no item.

### Re-discoveries needing no new item

- **Verb notes that transcribe the conjugation table** (2026-08-22, entries 06999–07003, fixed
  in that run) — this is [Priority 31 / `notes-duplicate-conjugation-block`](#priority-31),
  measured at 46 entries on 2026-08-21 and waiting on [Tooling 132](tooling-backlog.md#132-a-duplicate-conjugation-in-notes-class-for-check_artifactspy)'s
  detector class, plus its compound-verb sibling [P54](#priority-54-the-compound-verb-conjugation-preamble-37-entries--bounded-pending-a-curator-call)
  (37 entries). Fifth filing of this family.
- **Candidate-queue orthography twins** (2026-08-22: 思いつき queued while
  {思\|おも}い{付\|つ}き 27771 existed) — filed since 2026-07-30 as the okurigana-normalization gap
  in [Tooling 41/43](tooling-backlog.md), whose stated fix is exactly the "reading plus
  normalized okurigana" match the observation proposes. Third sighting.
- **06995–07003 carry no inline links while 07004 is fully linked** (2026-08-22) — above the
  frontier, so this is the standing *do-not-file* zero-link structural fact, not a defect. Its
  genuinely useful content is the cost note (20–40 lookups per frontier entry in this band),
  which belongs with [P43](#priority-43-the-0680007100-block-is-96-unlinked--a-bounded-batch-not-a-frontier-problem)
  and is consistent with it.

### Refuted as a batch item: `existence` as a catch-all for action verbs

The 2026-08-24 accuracy-review run found seven entries in 12913–13412 carrying `existence` as
their sole or lead semantic tag on words denoting actions or events (13290 {浸|つ}かる,
13068 {明|あ}け{暮|く}れる, 13166 {欠|か}く, 13339 {浸|ひた}る, 13226 {殺害|さつがい},
13360 {滅亡|めつぼう}, 13240 {死去|しきょ}), rejected each under the in-list narrowness rule, and
suggested a detector or a `systemic-fix` pass for the cluster.

Measured dictionary-wide: **112 entries lead with `existence`** (129 carry it anywhere) — 0.37%
of the dictionary against 1.4% in that range, so the range really was ~4× enriched. But reading
the 92 verbs among them dissolves the family: 死ぬ, 滅亡, 消失, 現存, 生息, 実在, 尽きる, 絶える,
夭折, 逝去 and most of the rest are *about* existing or ceasing to exist, and `existence` is the
right tag. The tightest defensible cut — lead-`existence` verbs whose gloss opens "to become / to
turn / to grow", i.e. state-change words that belong under `change` — is **6 entries** (00756
すく, 11062 {空|あ}く, 12291 {寂|さび}れる, 14612 {青|あお}ざめる, 14680 {霞|かす}む, 18770
{肥|こ}える).

So there is no detectable family here, only a handful of individually-wrong tags that the
existing in-list narrowness policy correctly declines to sweep. Recorded so the next run that
notices the cluster does not re-propose the pass; fix the six opportunistically if a polish run
lands on them.

### P69. Furigana braces around kana-only text — 529 entries, 753 instances

The 2026-08-24 polish run found three instances of kana wrapped in furigana braces with no
reading (`{ローン}`, `{めまい}`, `{ふくらはぎ}`), noted that `build/validate.py` reports nothing
for them, and asked for a `check_furigana_format.py` class matching `\{[^|{}]*\}` with all-kana
contents.

The class is real and larger than the sighting: **753 instances across 529 entries**. It is not
one family, though, and the two members want different fixes:

- **~29 inside inline links** — `⟦{いい}→いい：00118_ii⟧`, `⟦{おもちゃ}→おもちゃ：01334⟧`,
  `⟦{パソコン}→パソコン：01534⟧`. The braces are pure noise around a link's surface form; deleting
  them is mechanical and safe.
- **~724 outside links**, and a sample shows these split again: some are the same noise in plain
  example text, but others are notes using braces to *quote a reading* — 02002 reads "usually
  read as {だて}, sometimes {たて}". That is a real communicative act being performed with
  furigana syntax the renderer cannot honour (no `|`, so no ruby). Dropping the braces there
  loses the quotation; the right repair is 「だて」.

So: build the detector, and split its output by "inside a `⟦…⟧` marker" before fixing anything.
Only the first bucket is mechanical.

### Re-discoveries needing no new item (2026-08-27)

- **`・` bullets instead of `- ` in 07005–07012 notes** (2026-08-24 polish) — this is
  [P62](#p62-update-the--penalty-is-real-3--and-it-is-not-the-binding-defect), measured at 2,484
  entries with the fix belonging to Tooling 20's structured-note credit. Third filing.
- **Verb notes opening with a conjugation stub that duplicates the `conjugation` field**
  (07005, 07007, 07008, 07009) — P31/P54 and Tooling 132, which already owns the fixed
  three-line shape. Sixth filing.
- **Sole-`general` semantic tags clustering in 07013–07022 and at 03658/03726/03729/03760** —
  `check_tag_drift.py`'s sole-general check already sees these, and Quality Metrics has recorded
  six consecutive windows of the accuracy sweep proposing the same family and the adjudicator
  rejecting it wholesale. The standing ruling stands: sole-`general` is a **polish-lane** side
  task, fixed with the entry open, never a sweep.

### Refuted: the legacy ALL-CAPS notes template is not a January cohort — it is the dictionary's majority style

Three observations across two polish runs (07023–07042, then 07043–07058) reported that the
2026-01 creation batch "predates both conventions" — no inline links, and ALL-CAPS
`FORMATION:` / `COLLOCATIONS:` / `SIMILAR WORDS:` headers with `・` bullets instead of the house
prose-plus-hyphen style — and inferred that entries created on those dates elsewhere in the ID
space would be in the same state.

Half of that is right and half is backwards. **21,073 of 30,564 entries (69%) use ALL-CAPS note
headers**, and the rate is *higher* on recent creation days than on the January ones:

| Creation date | ALL-CAPS notes | Created that day | Rate |
|---|---|---|---|
| 2026-03-28 | 331 | 371 | 89.2% |
| 2026-02-22 | 355 | 399 | 89.0% |
| 2026-04-02 | 359 | 419 | 85.7% |
| 2026-01-18 | 348 | 590 | 59.0% |
| 2026-01-16 | 470 | 1,098 | 42.8% |

So ALL-CAPS headers are not a legacy artifact at all; they are what the dictionary does, and
`score_note_quality.py` awards its 10-point formatting bonus only to that style
([Tooling 20](tooling-backlog.md)) — a polish run that converts them to prose costs the entry
those points. **The link coverage half of the observation stands** (the block genuinely has zero
inline links, which is `inline-link-block-06800-07100`), and so does the `・` bullet half (P62).
The template claim does not, and the frontier lane should not budget for "full notes rewrites"
on the strength of it.

### Refuted: no copied "colour words are na-adjectives" family

A 2026-08-29 run corrected 00959 きいろい, whose notes claimed "many color words function as
na-adjectives (like 緑)" — wrong, since 緑 is a noun used with の — and asked for a grep in case
the claim had been copied across the colour entries of the same batch.

Measured: **two entries in the dictionary pair "colour" with "na-adjective" in the same
sentence**, 10803 カラフル and 18036 華やか, and both are correct — those words *are*
na-adjectives. Eight further entries mention "na-adjective" somewhere near colour vocabulary and
none makes the false claim. 00959 was a one-off, already fixed. No item.

### Re-discoveries needing no new item (2026-08-31)

- **Sole-`general` was the norm in 07026–07042** (eight entries, all with an obvious better tag).
  P13 / `tag-sole-general`; standing ruling unchanged — polish-lane side task, never a sweep.
- **01385 / 02485 {気持|きも}ち duplicate**, re-filed a fourth time. Already decided on
  2026-08-23 by inbound-reference count (187 vs 19: keep 01385, fold in 02485's "intention,
  sentiment" sense, and fix 01385's okurigana-swallowing headword in the same edit). It is on
  `entry-pair-consolidation` and needs execution, not another filing.
- **03522 {次々|つぎつぎ} / 07028 {次々|つぎつぎ}と**, the same adverb with and without the
  particle. Cross-linked both ways as a stopgap by the observing run; belongs on
  `entry-pair-consolidation` with the 気持ち pair.
- **Cross-references with no `target_id`** — reported at "44 across 40 entries", which is exactly
  what `check_artifacts.py` returns today. The queue item `artifact-missing-target-id` still
  carried `scope_estimate: 12` from its filing and is rescoped to 44. The observation's second
  half is a tooling question already covered by 111/127's shape: `validate.py` reports these as a
  *note* rather than an error, so they pass CI silently and render as dead rows.


### Numeral + counter furigana — resolved 2026-09-27 {#numeral-counter-furigana-2026-09-27}

Queue item `furigana-numeral-counter-readings`. The audio checks of 2026-09-26 left about 40
basic-tier examples for a human because the TTS said the standard reading and the furigana gave
another: {一|いち}{本|ぽん} (いっぽん), {九|きゅう}{時|じ} (くじ), {四|よん}{人|にん} (よにん),
{二|に}つ (ふたつ), {十八|じゅうはち}{歳|さい} (じゅうはっさい), {十四|じゅうよん}{日|にち} (じゅうよっか).
`build/check_numeral_readings.py` checks every kanji numeral from 1 to 99 with furigana before a
common counter against the standard readings (accepting common alternatives) and passes over
other words with the same spelling (十分 じゅうぶん, 一回り, 三日月, fractions, 腹八分). First run:
100 findings in 70 entries.

**Resolved 2026-09-27 (routine systemic-fix).** 99 of the 100 findings fixed in 69 entries (each
read in context; 二十歳 in 00975 ex4 became はたち, 00697 五日 became いつか, 00705's "いち before most
counters" line rewritten). Where a numeral was linked to the number entry before つ
(⟦三→三⟧つ), the wrong link was dropped and the linker relinked the whole word (三つ). The one
remaining finding, 00736 notes 二人 (ににん), is deliberate: the note describes that rare reading.
Also fixed on the way: 00697 五十音 was read ごじゅっおん. The detector now returns 1 finding.

## Priority 45: Unbalanced furigana braces — RESOLVED 2026-09-28

**Source**: 2026-08-07 routine polish observation (06824 `magirawashii` carried a stray closing
brace, `{分|わ}かりにくい}`, fixed in-run); sized 2026-08-08 by whole-corpus scan.
**Detect**: for every string field in every entry, compare `count('{')` with `count('}')`.
**Scope**: **34 instances across 33 entries** — 20 in `notes`, 14 in `examples[].japanese`.
**Status**: open, batch-ready, no cursor needed.

This is the smallest genuinely-broken class currently on this page, and the only one on the
furigana side that is **plainly visible to a reader**. `08385`'s rendered page reads
"**ぎ} tends to be used for**" — a literal brace sitting in English prose. The imbalance runs
in both directions (dropped `}` in 04471/09020/09801; extra `}` in 08385/11708/12060/16849),
so the repair is per-entry rather than one regex, but 33 files is a single sitting.

One instance is worse than cosmetic and should be looked at first: **04471** contains
`かき{混→かき{混：noentry⟧|ま}ぜ`, a furigana wrapper and an inline `⟦…⟧` link interleaved into
one another. Neither structure parses; the link cannot be recovered mechanically and the
phrase needs re-authoring.

**Why it went unnoticed for two months**: the check was proposed on 2026-06-17 as half of
[Tooling 8](tooling-backlog-resolved.md#8-furigana-format-validator-check_furigana_formatpy)'s enhancement, bundled with a
second rule that turned out to be worthless (see the Informational entry below). Bundling a
34-instance real defect with a 931-instance false positive is what kept both unbuilt.

**Resolved 2026-09-28** (routine systemic-fix): the 29 fields still unbalanced (29 entries) were fixed one by one. 26 had a single stray `{` or `}`, which was removed; three had a kanji with its reading missing (`{好{勝負|しょうぶ}`, `{荷{積|づ}み`, `{大{移動|いどう}`), which now carry `{好|こう}`, `{荷|に}`, `{大|だい}`. 04471 had already been fixed. The whole-corpus count check now finds none.

## Priority 46: Notes fully linked, examples completely bare — RESOLVED 2026-09-28

**Source**: 2026-08-08 routine polish observation on 06835–06841 ("entries have fully-linked
notes but zero inline links in their examples … looks like a creation-era batch signature").
**Sized 2026-08-08 by whole-corpus scan**, and the measurement changes the diagnosis.

**Detect**: entry has ≥1 `⟦…⟧` in `notes` **and** zero `⟦…⟧` across every
`examples[].japanese`. Mechanical, no judgment.
**Scope**: **33 entries**. **Status**: open, batch-ready, no cursor needed.

The observing run's own block does not appear in the result — it fixed it in-run. What remains
is a different and more interesting population, because **32 of the 33 sit behind the polish
frontier** (`next: 06842`) in six tight consecutive runs, plus one outlier far beyond it:

| Run | IDs | n |
|---|---|---|
| 1 | 06038–06047 | 10 |
| 2 | 06457–06462 | 6 |
| 3 | 06631–06638 | 8 |
| 4 | 06669 | 1 |
| 5 | 06723–06729 | 7 |
| — | 18725 | 1 |

**These are not unlinked entries — they are half-linked ones.** Each carries 8–11 links in its
notes while its examples, which are full of linkable vocabulary, carry none: 06038 `閉め出す`
has ten note links and examples containing 鍵/忘れる/家/猫/外; 06631 `面影` has eleven and
examples containing 町/昔/母親/残る. Their `modified` stamps are polish-run dates
(06631: 2026-07-26; 06723: 2026-08-08), so **the frontier passed them and left the examples
bare** — this is not a creation-era signature but a *session-shape* one. The runs are
contiguous and end abruptly, which is what a session that linked notes for a batch and then
ran out of context before the examples looks like.

**Why it matters beyond 33 entries**: [P43](#priority-43-the-06800-07100-block-is-96-unlinked)
treats unlinked stretches as work the frontier has not yet reached. This class is work the
frontier *did* reach and completed only half of, so no cursor will ever return to it. That
makes the detector worth keeping as a standing check rather than a one-off sweep — it is the
cheapest available audit of whether the inline-link step actually finished.

**Resolved 2026-09-28** (routine systemic-fix): the detector (≥1 link in notes, zero links in every example) now finds no entries; earlier polish and mechanical passes linked the examples.

## Priority 49: Wrong furigana inside inline-link surfaces (40 pairs) — a blind spot in every furigana instrument

**Source**: 2026-08-08 routine polish observation on `check_stale_noentry.py`'s class R
(link surface's furigana contradicts the target entry's reading).

The detector was built to find stale `noentry` markers; class R is an **unintended furigana-error
detector**, and the hand-checked pairs are genuine errors in the source entries:
来春 written らいはる, 農作物 のうさくもつ, 墓石 はかいし, 完全試合 かんぜんしあい,
白和え しろあえ, 部屋干し へやほし, and 言い及ぶ wrapped as `{言|い}{及|およ}ぶ`.

**Scope**: **40 pairs**. **Status**: resolved 2026-09-29 (13 pairs fixed; the remaining 30 class-R pairs are legitimate readings; 犬種 to the curator); verify each against the target entry before applying
(the target's reading is the authority, but a link surface may legitimately carry an inflected
reading).

**Why these survived every net**: all 40 sit inside a `⟦…⟧` link *surface*, and both
`find_missing_furigana.py` and the OpenRouter furigana screener read past link surfaces to the
sentence text. This is the third instance of the same shape —
[P36](#priority-36-headwords-missing-furigana) (headword field) and
[Tooling 47](tooling-backlog.md#47-cross-reference-headword-fields-are-invisible-to-every-furigana-instrument-7-confirmed-defects)
(cross-reference headwords) were the first two: **a field outside `examples[].japanese` and
`notes` falls through every furigana instrument the project owns.** The recurring fix is not 40
edits but folding link surfaces into the instruments, which is why this is filed here *and*
noted against Tooling 47's family.

## Priority 51: Stale calendar-month links — 29 entries point 「月」(がつ) at the *moon* entry

**RESOLVED (2026-09-29).** The routine systemic-fix cycle retargeted every remaining `⟦{月|がつ}→月：02230_tsuki⟧` link to `30418_gatsu` in **28 entries** (the 29th, 00956, was fixed on 2026-08-10); modified dates bumped, all 28 validated, independent self-check clean (2 notes flags, both model misreadings). The detector grep now returns 0. The generalised scan (link surface reading vs target reading) remains open as [Tooling 97](tooling-backlog.md).

**Source**: 2026-08-10 routine polish observation (fixed in 00956 か月 during that run, the rest
left). **Measured 2026-08-10 by whole-corpus grep: 29 entries**, confirming the filing exactly.

The suffix entry `30418_gatsu` (〜{月|がつ}, the calendar-month suffix) was created after the
links were written, so every earlier linking pass had nowhere to point but `02230_tsuki`
({月|つき}, moon / month-as-a-period). The result is 29 entries whose 一月/七月/九月 examples
link the learner to the wrong word.

**Detect**: literal string `がつ}→月：02230_tsuki` anywhere in an entry file.
**Fix**: replace `⟦{月|がつ}→月：02230_tsuki⟧` with `⟦{月|がつ}→月：30418_gatsu⟧`; bump `modified`.
**Scope**: **29 entries**. **Status**: open, batch-ready.

This is one of the rare items that qualifies as **provably safe under the §B "purely-mechanical"
carve-out**: the reading がつ is unambiguously the counter-suffix reading of 月 — the moon sense
is つき and the month-period sense is つき/げつ — so the surface `{月|がつ}` cannot denote the
target the link currently names. No per-entry semantic judgment is required, only the usual
post-sweep validation and spot-check.

**Generalise before running it.** The same shape must exist wherever a suffix, counter, or
bound-morpheme entry was created *after* the homographic free noun it shares a kanji with:
every link written in the interval points at the noun. A worthwhile companion scan is "inline
links whose surface reading disagrees with the reading of the entry they target" — that is a
mechanical string comparison against `entries_index.json` and would find this family and its
siblings in one pass, rather than one stale-suffix filing at a time. Filed as
[Tooling 97](tooling-backlog.md).

## Register backfill holdouts

**RESOLVED (2026-10-02).** Systemic-fix cycle (`register-backfill-holdouts` in `backlog-queue.json`). `build/backfill_register.py` had held 831 entries out of its mechanical default because their notes mention a register word (formal, casual, honorific, humble …). Read one by one, the keyword almost always described a *related* word (a SIMILAR WORDS line), not the headword. Result: politeness set on 48 (35 plain, 6 polite — お墓, お供え, お七夜, お焚き上げ, 仲居さん, お決まり; 5 honorific — 御意, 御霊前, 御仏前, ご労苦, 御神木; 2 humble — 僭越, 手前味噌); formality set on 797 (631 neutral, 145 formal for written or literary kango such as 陥穽, 波濤, 耽溺, 21 informal such as ワンピ, 全集中, こいつら, 外人). The detector now reports 0 held and stays as a standing guard for new entries.

## Priority 39: `definitions[].explanation` is a verbatim copy of its own `gloss` (201 senses, 179 entries)

**Source**: 2026-08-03 routine accuracy-review run, which found `24542 突出` and `24544 可憐`
carrying an `explanation` identical to the sense's `gloss` and proposed a one-line detector.
**Measured dictionary-wide by the 2026-08-03 wiki harvest.**

The check is `definitions[i].explanation == definitions[i].gloss`, string-exact. Across 30,148
entries / 36,199 senses (36,153 of which carry an `explanation`), it fires **201 times in 179
entries** — and normalising whitespace and punctuation adds **zero** further hits, so the defect
is pure duplication rather than near-duplication.

The distribution is the useful part. It is not spread across the dictionary; it sits in **six
tight contiguous blocks**:

| Block | Entries | Created |
|---|---|---|
| 04470–04563 | 49 | 2026-01 |
| 24159–24188 | 29 | 2026-04 |
| 24539–24558 | 20 | 2026-04 |
| 24786–24815 | 30 | 2026-04 |
| 25222–25245 | 21 | 2026-04 |
| 25301–25330 | 30 | 2026-04 |

Zero occurrences outside them. This is the batch-creation signature the project has now seen
several times (P11, P20, P21): a generation run adopts a bad habit, carries it for a few hundred
consecutive IDs, and stops. The 2026-01 block is the loanword/household cohort (お玉, 箸置き,
テーブル, ベッド, シャワー…) where the gloss is a single word and an "explanation" repeating it
is visibly empty; the 2026-04 blocks are Sino-Japanese nouns with multi-clause glosses.

**Why it matters**: the renderer emits gloss and explanation as separate lines, so every one of
these entries shows the learner the same text twice. It is also a silent quality signal — a sense
that has never had an explanation written is indistinguishable, downstream, from one that has.

**The fix has a provably-safe option.** `build/schema.json` requires only `sense_number` and
`gloss` in a definition; `explanation` is optional. Deleting a verbatim-duplicate `explanation`
therefore **removes no information and cannot introduce a false claim** — it is the same asymmetry
the 2026-08-03 accuracy-review run established for off-vocabulary tags (`drop` is safe where
`migrate` is not). Writing a real explanation for 201 senses is the better outcome but is a
content task, not a sweep; the drop is the mechanical action, and it leaves the sense in exactly
the state of the ~99.4% of senses that were never given a duplicate.

**Suggested sequencing**: drop the 201 duplicates as one systemic-fix batch (validated by a
re-scan returning zero), then let the ordinary polish frontier write real explanations for the
04470–04563 block when it arrives. Queue item: `definition-explanation-duplicates-gloss`.


**Update 2026-10-02**: systemic-fix cycle rewrote 24 senses (04470–04524, kitchenware, furniture, bathroom and clothing nouns) with one- or two-sentence English explanations. 193 senses were left before the batch; 169 remain. A second cycle the same day rewrote 19 more (04526–04563, clothing, accessories and workplace nouns), closing the 2026-01 block; 150 remain, all in the 2026-04 blocks. A third cycle rewrote 55 more (24159–24188 and 24539–24558); 95 remain, in 24786–24815, 25222–25245 and 25301–25330. A fourth cycle rewrote the last 95 (24786–24815, 25222–25245, 25301–25330, Sino-Japanese nouns, する-verbs and set phrases).

**RESOLVED (2026-10-02).** All 201 duplicated explanations were replaced by real one- or two-sentence English explanations written for each sense (none dropped). The detector (explanation == gloss) returns 0.

## A "small closed set" that is a five-way convention gap — grammar terminology

**RESOLVED (2026-10-26).** Systemic-fix cycle after Tom's ruling of 2026-10-23 (grammar and writing terms take `language`). A scan of 100 grammar, writing and phonology terms found all but three already on `language`; 発音, 方言 and アクセント moved from `communication` to `language` (方言 keeps `geography`). Five words with a grammar sense beside an everyday one (疑問, 否定, 命令, 原形, 格) gained `language` as an extra tag, and そうや lost a stray `grammatical` (now `expression`). 節 (ふし, joint/melody) and 拍 (musical beat only) are not grammar terms and were left alone.


**Source**: the 2026-08-14 accuracy-review run: "Part-of-speech term entries drift to the
`education` tag. 名詞 and 音読み were both fixed this run; 形容詞 is still tagged `education`
while 動詞 and 助詞 correctly use `grammatical`. A small closed set — worth a one-shot sweep."

**There is no convention to sweep toward.** Measured over 26 grammar-and-writing terminology
headwords, the cohort uses **five different semantic tags**:

| tag | count | examples |
|---|---|---|
| `grammatical` | 8 | 主語, 助詞, 動詞, 名詞, 活用, 命令形, 目的語, 過去形 |
| `language` | 8 | 品詞, 感動詞, 漢字, 自動詞, 音読み, 命令形, 目的語, 過去形 |
| `education` | 6 | 他動詞, 形容詞, 接続詞, 訓読み, 語彙, 送り仮名 |
| `general` | 4 | 助動詞, 平仮名, 片仮名, 述語 |
| `communication` | 3 | 副詞, 敬語, 文法 |

(Three entries carry two tags, which is why the column exceeds 26.)

The sharpest evidence is inside the filing itself. The run reports fixing 名詞 and 音読み
together — and it fixed them to **different tags**: 名詞 is now `grammatical`, 音読み is
`language`. Its sibling 訓読み is still `education`, and 他動詞 (`education`) and 自動詞
(`language`) split the same pair. The reviewer is not drifting toward `education`; it is picking
freely among four in-list tags that all fit, because the project has never chosen one.

**This needs a curator ruling, not a systemic-fix run**: is the house tag for metalinguistic
vocabulary `grammatical` or `language`, and does `education` belong to the学習 sense at all?
Once chosen, the sweep is 26 entries and trivial. Filed to `reviews/needs_curator.txt`.

## Priority 34: `action` as the sole semantic tag on a verb (2,085 entries; resolved 2026-11-22)


**Update 2026-11-22 (12:15 run, systemic-fix, second cycle) — RESOLVED:** forty-sixth and last batch, 29531–33738: 39 read, 36 retagged by meaning (生む→creation, 流し込む→consumption+movement, 仕留める→animal-general+sports, 制覇→sports+military, 雪ぐ→society+emotion, 間に合わせる→time-general, 行き届く→evaluation, 手繰る→movement+cognition, 巻き起こす→society+change, 見せかける→appearance, 細める→size+appearance, 捕らえる→law+animal-general, 傾注→cognition+work, 待ち構える→time-general, 開け放す→building, 立て膝→body-part+daily-life, …); 3 read and left as action (やり切る, 追い求める, 括り付ける). The self-check moved 手に取る from body-part to movement (a hand word in the phrase does not make it a body-part term). Detector 215 → 180. Every verb the detector lists has now been read once; the 180 that remain were each read and kept as action because no tag fits better. New verbs tagged only action should be caught at creation, not by this lane.
**Update 2026-11-21 (12:15 run, systemic-fix, seventh cycle):** forty-fourth batch, 26966–27887: 32 read, 29 retagged by meaning (似せる→appearance+creation, 命中する→sports+military, 設置する→building+technology, 発掘する→history+science, インストールする→technology+electronics, 脅す→communication+emotion, 轢く→transportation, 埋め立てる→geography+building, 巣立つ→animal-bird+education, 患う→health, 害する→health+emotion, …); 3 read and left as action (継続する, 休止する, 続行する: no tag fits better). The self-check corrected a note in 居残る (残る, not 居残る, pairs with 残す). Detector 276 → 247. Next batch after 27887.

**Update 2026-11-22 (00:**15 run, systemic-fix, fourth cycle): forty-fifth batch, 27994–29469: 36 read, 32 retagged by meaning (更新する→technology+change, 入力する→technology+electronics, とかす→appearance+daily-life, 量る→quantity, 張り替える→building+daily-life, 歪める→change+appearance, 切り倒す→plant-tree, 取り押さえる→law, 捕る→animal-general+law, 尖らせる→appearance+emotion, 斬る→military+communication, 臨む→action+geography, 喫する→sports, 鎮める→emotion+military, 噴き出す→nature+emotion, …); 4 read and left as action (着火する, and after the self-check 縛り付ける, 交ぜる, 切り落とす, where tool or person tags were rejected: the reviewer holds that a tool used in the act does not make the verb a tool word). The self-check also corrected a note in 出動 (people, not only vehicles, can be its subject). Detector 247 → 215. Next batch after 29469.

**Update 2026-11-21 (12:15 run, systemic-fix, third cycle):** forty-third batch, 25392–26963: 34 read, 31 retagged by meaning (熟睡する→daily-life+health, 退治する→animal-insect+culture, 削減する→quantity+economics, 誘致→business+politics, 溶く→cooking, 噴く→nature+movement, 解除する→law+technology, 対戦する→sports+entertainment, 設計する→building+technology, 抗議する→communication+politics, 発見する→cognition+science, …; the self-check moved 切断する from tool+technology to technology+health); 3 read and left as action (そのままにする, やり出す, 開始する: no tag fits better). Detector 307 → 276. Next batch after 26963.

**Update 2026-11-21 (00:15 run, systemic-fix, fifth cycle):** forty-second batch, 22365–25386: 32 retagged by meaning (分離する→science+change, 掌握→politics+cognition, 取り分ける→food+cooking, 待ち伏せる→military+movement, 振り付ける→music+entertainment, 辞去する→greeting+movement, 大あくび→body-internal+daily-life, 復興する→society+change, 正座する→culture+daily-life, …); マーキング keeps action beside animal-general. The self-check removed body-part from ウィンク and 愛撫. 307 remain by the raw detector; the next batch starts after 25386.

**Update 2026-11-20 (12:15 run, systemic-fix, ninth cycle):** forty-first batch, 21338–22363: 26 of 30 retagged by meaning (取り逃す→law, 挑戦する→sports+work, 発送する→shopping+business, 適用する/禁止する→law, 貫き通す→personality, …); 敢行, 敢行する, 続行, 中止する left as action. 339 remain by the raw detector; the next batch starts after 22363.

**Update 2026-11-20 (12:15 run, systemic-fix, fourth cycle):** fortieth batch, 19421–21323: 66 retagged by meaning (静める→emotion, 投降→military, 模写→art, 侵す→military+law, 実施する→work, 執り行う→religion+culture, 点灯する→electronics+technology, なりすます→law, 停止する→transportation+technology, 撤去する→building+law, …); the self-check moved 退避 to movement alone. 365 remain by the raw detector; the next batch starts after 21323.

**Update 2026-11-20 (00:15 run, systemic-fix, sixth cycle):** thirty-ninth batch, 17942–19379: 68 retagged by meaning (調節→technology+quantity, 口ずさむ→music, 没収→law, 給油→transportation, 引率→education+travel, 占拠→military+politics, 解凍→cooking+technology, 治す→health, …); 3 left as action (被る, 放っておく, 締まる). The self-check moved しなる to movement. The raw detector counts 431. The next batch starts after 19379.

**Update 2026-11-20 (00:15 run, systemic-fix, first cycle):** thirty-eighth batch, 15621–17849: 66 retagged by meaning (取り壊す→building, 点呼→education+military, 巻き戻す→technology+media, 駆除→animal-insect+daily-life, 払い戻す→money+shopping, 精進する→religion+work, 来襲→military+weather, 身籠る→family+health, 起動する→technology+electronics, 継承する→family+culture, 差す→weather+daily-life, …); 4 left as action (切り抜ける, 回避する, 維持する, 組み合わさる). The self-check moved three `tool` tags that named an object rather than the word (点火, 代用, 結び付ける; 兼用 likewise) and set 仕損じる to formal. The raw detector counts 503. The next batch starts after 17849.

**Update 2026-11-19 (00:15 run, systemic-fix, third cycle):** thirty-sixth batch, 13632–14409: 57 retagged by meaning (破壊→change+building, 直撃/襲来→weather+military, 競う→sports+society, 紡ぐ→clothing+creation, 脱帽→clothing+evaluation, 興す/設立→business+creation, 行使→law+politics, 見舞う→health+society, 転嫁→society+money, 要する→quantity+time-general, 配置→place+work, …); 3 left as `action` (確保, 痛めつける, 遂げる); one reviewer correction to a notes claim in 薄れる (消える can be gradual); the raw detector counts 635. The next batch starts after 14409.

**Update 2026-11-18 (16:15 run, systemic-fix, fourth cycle):** thirty-fifth batch, 12806–13616: 43 retagged by meaning (抑える→emotion+quantity, 拡張→size+change, 放棄→law+politics, 捕獲→animal-general+law, 投与→health, 映す/映る→sense+technology, 換える→change+money, 撃破/激闘→military+sports, 無視→communication+society, 癒す→health+emotion, …; reviewer corrections: 押し込める→movement+place, 振り絞る→emotion); 1 left as `action` (施す); the raw detector counts 693. The next batch starts after 13616.

**Update 2026-11-17 (16:15 run, systemic-fix, ninth cycle):** thirty-third batch, 12001–12482: 26 retagged by meaning (入隊→military, 壊滅→change+military, 失踪→existence+law, 奨励→communication+education, 寝かせる→daily-life+cooking, 対決/対抗→sports+society, 廃棄→daily-life+business, …); 3 left as action (取り去る, 妨げる, 封じる). The raw detector counts 770. The next batch starts after 12482.

**Update 2026-11-17 (16:15 run, systemic-fix, fifth cycle):** thirty-second batch, 11053–12000: 53 retagged by meaning (スタート→time-general, 繕う→clothing+appearance, ばらす→communication+change, 主催→society+leisure, 修復→building+change, 供える→religion+culture, 共有→society+technology, 分裂→politics+science, 制御→technology+science, 勃発→military+existence, 呪う→religion+emotion, 司る→politics+work, …); 7 read and left as action (チャレンジ, 反復, 乗り切る, 併用, 兼ねる, 包み込む, 取りやめる). The raw detector counts 797, including entries earlier batches left as action. The next batch starts after 12000.

**Update 2026-11-17 (08:15 run, systemic-fix, seventh cycle):** thirty-first batch, 10416–10996: 52 retagged by meaning (生み出す→creation, 費やす→time-general+money, 開催→society+leisure, 取得する→law+work, 泊まる→travel+daily-life, 発送→business+transportation, 纏う→clothing+appearance, インプット/アウトプット→technology+education, 償う→law+money, …); 3 left as action (活かす, 交える, ゲット). Detector 775 → 723. Next batch after 10996.

**Update 2026-11-17 (08:15 run, systemic-fix, third cycle):** thirtieth batch, 09682–10407: 52 retagged by meaning (改装→building+change, 追跡→movement+law, 設置→building+technology, 練る→cooking+cognition, 送金→money+finance, 賭ける→money+leisure, 起訴する/犯す→law, 開拓→geography+business, 締める/留める→clothing, 傷む→change+food, 庇う→society+emotion, こだわる→cognition+personality, 育む→family+education, 出来上がる→creation+change, …); 3 left as action (立てかける, 差し置く, 保つ). Detector 832 → 780. Next batch after 10407.

**Update 2026-11-17 (00:15 run, systemic-fix, seventh cycle):** twenty-ninth batch, 07423–09681: 57 retagged by meaning (妥協→communication+society, 介入→politics+society, 取り締まり→law, 蒸発→science+existence, 鳴り響く→sense+music, 装う→appearance+clothing, サボる→work+education, 発令→law+politics, 洗濯する→daily-life+clothing, 改良→change+technology, …); 3 left as action (まねっこ, いじる, 遭う). Detector 1,015 → 958. Next batch starts after 09681.

**Update 2026-11-17 (00:15 run, systemic-fix, first cycle):** twenty-eighth batch, 06721–07418: 67 retagged by meaning (ばれる→communication, 押し寄せる→movement+quantity, 打ち出す→communication+politics, 居住→daily-life+place, 貼り付ける→technology+daily-life, 吸い込む→health+body-internal, 見極める→cognition+evaluation, 手入れ→daily-life+law, ひるむ→emotion, 滞る→time-general+money, …); 3 left as action (持ち堪える, 繰り広げる, 凌ぐ). Detector 1,082 → 1,015. Next batch starts after 07418.

**Update 2026-11-16 (16:15 run, systemic-fix, third cycle):** twenty-seventh batch, 06136–06703: 57 retagged by meaning (デバッグ→technology, 在宅勤務→work+daily-life, テイクアウト→food+shopping, 捏ねる→cooking+communication, 解体→building+change, 切り詰める→money+quantity, 踏み切る→cognition+sports, 見分ける→sense+cognition, 灌漑/脱穀/耕作→plant-general+work, 退去→movement+law, …); 3 left as `action` (取り外す, 食い止める, 嵌め込む); 1,082 remain. The next batch starts after 06703.

**Update 2026-11-16 (08:15 run, systemic-fix, sixth cycle):** twenty-sixth batch 2026-11-16 (08:15 run, sixth cycle, 05908–06135): 43 retagged by meaning (却下→law+communication, 起伏→geography+emotion, お宮参り→religion+family, アンコール→music+entertainment, 稲刈り→plant-general+work, 執着/躊躇う/戸惑う→emotion+cognition, 監査→business+finance, 通院/処方→health, 離陸/着陸→transportation+travel, マウント→communication+society, 陶酔→emotion, 絞り込む→cognition+quantity, 提案する→communication+work, 考慮する→cognition, 否定する→communication+cognition, 予想する→cognition+time-general, 認定→law+evaluation, 駆け上がる/駆け下りる→movement+direction, 問い合わせ→communication+business, the 抜け出す/押し倒す/踏みつける/突き飛ばす motion verbs→movement, …); 4 read and left as action (頂戴する, 差し支える, 拝借する, 取り返す: no tag fits better); the detector counts 1,139 remaining. The next batch starts after 06135.

**Update 2026-11-16 (08:15 run, systemic-fix):** twenty-fifth batch 2026-11-16 (08:15 run, 05347–05907): 60 retagged by meaning (寝惚ける→daily-life+cognition, しゃぶる→consumption+sense, 欠伸する/くしゃみする→body-internal, 入金→money+finance, しゃがむ/跪く/屈む/跨ぐ/押し出す→movement, 見回す→sense+direction, 質問する→communication+education, 説明する/忠告→communication, 賛成する/反対する→communication+cognition, お見合い→family+culture, 邪魔する→society+greeting, 試行錯誤→cognition+science, 受け持つ→work+education, 生き返る→existence+health, 乗りこなす→transportation+sports, 解除→law+change, 免除→law+money, 早退→time-general+work, 加盟/脱退→society+politics, 初詣→religion+culture, 煮込む→cooking, リプライ→media+communication, 判決→law, 仲裁→law+society, …); none left as action; the detector counts 1,182 remaining. The next batch starts after 05907.

**Update 2026-11-16 (00:15 run, systemic-fix, sixth cycle):** twenty-fourth batch (04734–05346): 44 retagged by meaning (バズる→media+communication, 返済→finance+money, 買収→business+law, 介護→health+family, 同盟→politics+military, 微分/積分→science+number, 焦げる→cooking+change, …); 手放す left as action. Detector 1,286 → 1,242. Next batch after 05346.

**Update 2026-11-15 (16:17 run, systemic-fix, seventh cycle):** twenty-third batch (04590–04669): 39 retagged by meaning (思い切る→cognition+emotion, 芽生える→plant-general+change, 着替える→clothing+daily-life, 暴く→communication+law, 排出→science+health, 目覚める→daily-life+cognition, 組み立てる→creation+building, motion compounds→movement, …); 括る, 漁る, 晒す, 逃す, 挟まる left as action. Detector 1,325 → 1,286. Next batch after 04669.

**Update 2026-11-15 (16:17 run, systemic-fix, third cycle):** twenty-second batch (04326–04588): 44 retagged by meaning (漂う→movement+sense, 散らかる→daily-life, 鳴く→animal-general+sense, 測定→science+quantity, 編集→media+creation, 購読→media+shopping, 見逃す/見落とす→sense+cognition, 衰える→change+health, 早まる/早める→time-general+change, …); 絡む read and left as action. Detector 1,371 → 1,327. Next batch after 04588.

**Update 2026-11-15 (00:15 run, systemic-fix, sixth cycle):** twenty-first batch (04006–04322): 39 retagged (略す→language, 整備→technology+building, 低下→change+quantity, 輸血→health, 往復→travel+movement, 解散→society+politics, 開通→transportation, 作成/作製/執筆/制作/製作→creation, 失恋→emotion, 消化→health+body-internal, 振る舞う→personality+society, 見送る→travel+time-general, 潰れる→change+business, 掃く/拭く/濯ぐ→daily-life, 発売→business+shopping, …); 6 left as action (取り入れる, 取り除く, 打ち込む, 切り取る, 仕掛ける, 嵌まる); 1,272 remain. Next batch after 04322.

**Update 2026-11-13 (16:15 run, systemic-fix, fifth cycle):** fifteenth batch (02376–02420): 32 retagged (悩む→emotion+cognition, 煮える→cooking, 怠ける→personality+work, 慣らす→change+education, 映える→appearance+sense, 話し合う→communication, 罰する→law, 冷やす→change+cooking, 広まる/広める→communication, 深まる/深める→change, 含める/省く→quantity, 増やす/減らす→quantity+change, 震える→sense+emotion, 吠える→animal-general+sense, 微笑む→emotion, 任せる→work+society, 蒔く→plant-general, 退く/殴る/離れる/引っ張る/ぶつかる/ぶつける→movement, …); 8 read and left as action (握る, 抜く, 抜ける, 除く, 外す, 外れる, 防ぐ, 巻く: no tag fits better); 1,593 remain. The next batch starts after 02420.

**Update 2026-11-13 (run started 2026-11-12 23:36 UTC, systemic-fix, second cycle):** fourteenth batch 2026-11-13 (run started 2026-11-12 23:36 UTC, 02299–02374): 27 retagged (問う→communication+law, 解く→cognition, 溶ける/破れる/汚す/弱まる/弱める→change, 剥く/茹でる→cooking, 向ける→direction, 持ち上げる/寄せる→movement+communication, 基づく→abstract, 求める→communication, 訳す→language, 雇う→work+business, 破る→change+law, 譲る→society, 許す→society+emotion, 分ける→quantity, 割る→number+change, 通す/戻す/横切る/通り過ぎる/飛ばす/飛び出す→movement); 5 read and left as action (閉じる, 結ぶ, 捲る, 用いる, よす: no tag fits better); 1,625 remain. The next batch starts after 02374.

**Update 2026-11-13 (run started 2026-11-12 23:36 UTC, systemic-fix):** thirteenth batch 2026-11-13 (run started 2026-11-12 23:36 UTC, 02101–02296): 39 retagged (異なる/優れる→evaluation, 好む→emotion, こぼす→movement+communication, 叫ぶ/勧める/黙る/騙す→communication, 裁く→law, 冷ます→cooking+change, 冷める→change+emotion, 去る→movement+time-general, 支払う→money+shopping, 生じる→existence+change, 攻める→military+sports, 炊く→cooking, 達する→movement+quantity, 試す→cognition, 睨む→sense+cognition, 著す→creation+media, 責める→communication+emotion, 通じる→communication+movement, 継ぐ→family+work, 積む→quantity+transportation, 強まる/強める/裂く/裂ける→change, …); 6 read and left as action (刺さる, 刺す, 済ませる, 備える, 対する, 繋げる: no tag fits better); the detector now counts 1,661 (new entries since the last count added some). The next batch starts after 02296.

**Update 2026-11-11 (16:15 run, systemic-fix, second cycle):** eleventh batch 2026-11-11 (16:15 run, 01984–02050): 28 retagged (触れる/見せる→sense+communication, 減る→quantity+change, 守る→law+society, 学ぶ/教わる→education, 至る→movement+change, 裏切る→society+emotion, 追う/追い付く/帰す→movement, 応じる→communication, 恐れる→emotion, 劣る→evaluation, 溺れる→health+emotion, 思い付く→cognition, 輝く→sense+appearance, 隠す/隠れる→existence, 囲む→direction, 重なる→quantity+time-general, 稼ぐ→money+work, 片付く→daily-life+change, 刈る→plant-general+appearance, 組む→creation+society, …); 6 read and left as action (得る, 負う, 覆う, 押さえる, 収める, 抱える); 1,686 remain. The next batch starts after 02050.

**Update 2026-11-12 (00:15 run, systemic-fix, third cycle):**twelfth batch 2026-11-12 (00:15 run, 02051–02100): 33 retagged (蹴る→movement+sports, 指す→direction+communication, 覚ます/覚める→daily-life+cognition, 従う/頼る→society, 過ごす→time-general+daily-life, 高める/高まる/溜まる→change+quantity, 溜める→quantity+money, 戦う→military+sports, 叩く→movement+communication, 畳む→daily-life+business, 散る→nature+movement, 拝見→sense+communication, 出発→travel+movement, 入院/退院→health, 輸出→economics+business, 温める→cooking+change, 現す→existence+appearance, 凍る→weather+change, …); 7 read and left as action (繰り返す, 咥える, 捧げる, 救う, 済ます, 尽くす, 連ねる; 咥える was tagged body-part and reverted on the reviewer's flag: body-part names parts, not what the mouth does); 1,647 remain. The next batch starts after 02100.

**Update 2026-11-11 (16:15 run, systemic-fix):** tenth batch 2026-11-11 (16:15 run, 01932–01983): 31 retagged (効く→health+evaluation, 気付く/確かめる→cognition, 傷つく/傷つける→health+emotion, 暮らす→daily-life, 加わる→society+quantity, 加える→quantity+number, 誘う→communication+leisure, 育つ→family+change, 倒す→sports+movement, 捕まる→law+movement, 積もる→weather+quantity, 流れる→movement+time-general, 煮る→cooking, 乗せる→transportation, 伸ばす/広がる/広げる→size+change, 残す→existence, 含む/揃える→quantity, …); 9 read and left as action (試みる, 殺す, 込める, 支える, 済む, 付く, 繋ぐ, 繋がる, 開く: no tag fits better); 1,725 remain. The next batch starts after 01983.

**Update 2026-11-11 (08:15 run, systemic-fix, second cycle):** ninth batch, 01874–01931: 22 retagged by meaning (慌てる/恐る/驚かす → emotion, 炒める → cooking, 疑う → cognition, 訴える → law + communication, 演奏 → music, 占う → religion + culture, 起こる → existence + change, 降ろす → movement + transportation + money, …); 6 left as `action` (受け取る, 失う, 奪う, 埋まる, 埋める, 襲う); 1,801 remain; the next batch starts after 01931.

**Update 2026-11-11 (08:15 run, systemic-fix):** eighth batch, 01636–01872: 32 retagged by meaning (失敗→evaluation, 注射/退院する→health, 暗記→education+cognition, 貿易→economics+business, 移動→movement, 諦める→cognition+emotion, 飽きる→emotion, 違反→law, 出発する→travel+movement, 相談する→communication, 放送する→media, 現れる→existence, …); 8 read and left as action (使用, 徹底, 用意, 利用, 与える, 当たる, 当てる, 合わせる); 1,826 remain. The next batch starts after 01872.

**Update 2026-11-11 (00:15 run, systemic-fix):** seventh batch, 01237–01634: 34 retagged by meaning (比べる → cognition + evaluation, 驚く → emotion, 壊す/折る/折れる → change, おっしゃる/申す → communication, 故障 → technology + change, 戦争 → military + politics, けがする → health, …); 6 left as `action` (行う, くださる, なさる, いたす, 準備, 差し上げる). Detector 1,893 → 1,859. Next batch starts after 01634.

**Source**: 2026-07-30 routine polish run (00684 歌う, 00711 かかる, 06701 差し引く, 06704 飛び付く — four of the six verbs the run touched); sized by the 2026-07-30 wiki harvest

Four of six verbs in one polish slot carried `semantic: ["action"]` where a specific in-list tag
was available and obvious:

| Entry | Was | Should be | Note |
|---|---|---|---|
| 00684 歌う | `action` | `music` | its own noun 歌 is already tagged `music` |
| 00711 かかる | `action` | `time-general` + `money` | the entry's own notes are about time and cost |
| 06701 差し引く | `action` | `finance` | |
| 06704 飛び付く | `action` | `movement` | |

**Scope**: **2,085 entries** dictionary-wide have `semantic == ["action"]` and a `verb*` POS tag
(measured 2026-07-30, all 30,049 entries). That is ~7% of the dictionary and by a wide margin the
largest single tag-drift family on this page after `tag-sole-general`.

**Why no existing instrument sees it.** `action` **is** in `VALID_SEMANTIC`, so the off-vocabulary
detector (`check_tag_drift.py --check unknown-semantic`, [P20](cleanup-backlog-resolved.md#priority-20-out-of-taxonomy-semantic-tags-post-expansion-migration))
is blind to it by construction, and the semantic-mismatch heuristic has no reason to fire. The
defect is not that the tag is wrong — a verb *is* an action — but that **it carries no information
the POS field did not already carry**. `pos: ["verb-godan"], semantic: ["action"]` is a tautology
occupying the slot that should tell a learner what domain the word belongs to. This is the same
failure as sole-`general` ([P13](#priority-13-overuse-of-general-as-sole-semantic-tag)), one
category over: a placeholder that survives review because it is never *false*.

**Detect** (deterministic, exact):

```bash
python3 - <<'PY'
import json, pathlib
for f in sorted(pathlib.Path("entries").rglob("*.json")):
    d = json.loads(f.read_text(encoding="utf-8"))
    t = (d.get("metadata") or {}).get("tags") or {}
    if t.get("semantic") == ["action"] and any(str(p).startswith("verb") for p in (t.get("pos") or [])):
        print(f.name[:5], d.get("headword"), "|", d.get("gloss"))
PY
```

**Fix requires a model, per entry.** Unlike the off-vocabulary families there is no migration
table — the destination depends on what the verb *means*, and the right answer is often two tags
(かかる → `time-general` + `money`). The detector's job is to produce the queue and the gloss;
the judgment cannot be batched away. Sequence it behind the off-vocabulary drain (P20), which is
mechanisable, and consider capping it per run: at 2,085 entries this is a standing lane, not a
sweep. A reasonable first cut is verbs whose gloss already names a domain the taxonomy has a tag
for.

**Related**: [P13](#priority-13-overuse-of-general-as-sole-semantic-tag) (the sole-`general`
analogue — same shape, different placeholder),
[P11](#priority-11-batch-creation-semantic-tag-transportation-misapplied) (wrong-category tags,
which a detector *can* see).

**Update 2026-11-09**: Routine systemic-fix batches of 25 (00001–00173) and 25 (00178–00330) retagged by meaning; 2,031 remain. Next batch starts after 00330.

**Update 2026-11-10**: third batch of 28 (00355–00615) retagged; six left as `action` because no tag fits better (指定, する, 掘る, 探す, もらう, あげる). 2,001 remain. Next batch starts after 00615.

**Update 2026-11-10 (08:15 run)**: fourth batch of 30 (00649–00898) retagged; four left as `action` (くれる, 付ける, かける, 助ける). 1,961 remain. Next batch starts after 00898.

**Update 2026-11-10 (16:15 run)**: fifth batch (00899–01180) read: 33 retagged, seven left as `action` (やめる, 出す, 並べる, 置く, 入れる, 別れる, 塗る). 1,923 remain. Next batch starts after 01180.

**Update 2026-11-10 (16:15 run, cycle 6)**: sixth batch (01182–01235) read: 32 retagged, three left as `action` (立てる, 受ける, 起こす). 1,891 remain. Next batch starts after 01235.

**Update 2026-11-14 (00:15 run)**: sixteenth batch (02421–02480) read: 28 retagged, two left as `action` (注す, 具える). 1,565 remain. Next batch starts after 02480 (batches seven to fifteen are logged in the backlog item's notes).

**Update 2026-11-14 (08:15 run)**: seventeenth batch (02510–02709) read: 40 retagged, one left as `action` (切る). 1,525 remain. Next batch starts after 02709.

**Update 2026-11-14 (12:15 run)**: eighteenth batch (02710–03168) read: 40 retagged, five left as `action` (行動, 享受, 決行, 克服, やる). 1,485 remain. Next batch starts after 03168.

**Update 2026-11-14 (12:15 run, cycle 5)**: nineteenth batch (03172–03782) read: 41 retagged, four left as `action` (実行, 実施, 挑戦, 真似). 1,441 remain. Next batch starts after 03782.

**Update 2026-11-14 (12:15 run, cycle 9)**: twentieth batch (03785–04005) read: 27 retagged, three left as `action` (為す, 配る, 縛る). 1,411 remain. Next batch starts after 04005.

**Update 2026-11-19 (12:15 run, cycle 2)**: thirty-seventh batch (14410–15618) read: 66 retagged, four left as `action` (阻む, 閉じ込める, 除去, 切り裂く). The raw detector counts 569. Next batch starts after 15618. (Batches 21–36 are recorded in the item's `notes` in backlog-queue.json.)

## Priority 40: `body-part` on entries that cannot denote a body part (41 verb-POS entries) — resolved 2026-11-22

**Update 2026-11-22 (12:15 run, systemic-fix, seventh cycle) — RESOLVED:** the detector found 30 entries; 29 retagged by meaning (噛む→consumption+movement, むくむ→health, うつむく/傾げる/屈める→movement, 凝る→health+leisure, くびれる→descriptive+appearance, 目を伏せる/目を逸らす→emotion+movement, 首を傾げる→cognition+movement, 禿げる→appearance+change, さする→sense+health, 生え変わる→change+nature, 立て膝→daily-life+movement, …). The convention question is settled (§E): tags are denotational, so a verb or verb phrase never takes body-part even when its headword names a body part; ruling written into the entry-guidelines skill. Kept: あんよ (a noun meaning 'foot' in baby talk). Self-check (gpt-6.1-sol) raised one unrelated note fix in 噛む, applied. Detector 30 → 1 (あんよ, correct).

**Source**: 2026-08-03 routine accuracy-review run, which corrected six entries in one 531-entry
range where `body-part` had been applied to actions (脱毛, 除毛, 大あくび, 姿勢矯正), measurements
(体脂肪率), conditions (しもやけ), products (コンディショナー) and physique descriptions (中肉中背),
and proposed a dictionary-wide rule. **Measured 2026-08-04.**

The project's semantic tags are **denotational** — the accuracy reviewer's `tags` dimension judges
each tag against the *headword*, not against the example topics — so a verb can never denote a
body part. That makes one slice of the family mechanically decidable with no judgment at all:
**41 entries carry `body-part` while their `pos` includes a verb class.**

Splitting them by whether a body part appears in the headword separates two very different cases:

- **11 entries name a body part in the headword** — 目を伏せる, 目を逸らす, 目が回る, 首を傾げる,
  息が詰まる, 声が枯れる, 頬杖をつく, 手術, 発汗, 整髪, 洗髪. Here `body-part` is a *topical* read
  of a phrase that contains one. Defensible under a loose reading of the tag, wrong under the
  denotational one, and worth deciding once rather than per entry.
- **30 entries contain no body part anywhere** — and these are pure drift: 調査 "investigation",
  舞う "to dance", 描く "to draw", 溢れる "to overflow", 染まる "to be dyed", なびく "to sway",
  ときめく "to throb", タヌキ寝入り "pretending to be asleep", 火傷, 日焼け, 閉経, 大便, 出産する.

**There are in-list destinations**, so this is not the tag-vocabulary gap that P20 documents:
`health` covers 火傷 / 日焼け / 閉経 / 大便 / 化膿 / しもやけ, `appearance` covers 中肉中背 / カール,
`action` covers あくびをする / さする, and `body-internal` exists for organs. The correct action is
per-entry (migrate or drop), not a single mapping — but the *detection* is free, which is the same
economics P39 and the `VALID_SEMANTIC` diff have: pay for the destination, never for the search.

This is the third measured shape of the same underlying defect after P11 (batch-creation topical
tags) and P38 (families that drift apart when polished at different times). What makes this one
distinct is that the mismatch is provable from the entry's own `pos` tag — no corpus comparison,
no family enumeration. **Generalisable check**: any semantic tag naming a concrete *thing*
(`body-part`, `body-internal`, `tool`, `furniture`, `clothing`, `animal-*`, `plant-*`) on an entry
whose `pos` is verb-only is a type error. Queue item: `tag-bodypart-non-denotational`.

### P70. Shop nouns tagged `building` alone — 22 entries

A 2026-08-29 polish run found 酒屋 (14436) carrying only `building`, while its peers 弁当屋
(28445) and 総菜屋 (21648) use `shopping` plus a domain tag and 百貨店 (18639) uses
`building` + `shopping`. It reported "fifteen shop entries" in that state.

Measured: **115 entries have a shop-shaped headword** (ending 屋 or 店), and **22 of them carry
`semantic: ["building"]` and nothing else** — the run's estimate, slightly low. 00497 店 and
29495 散髪屋 are in the set.

The fix is a judgment the entries themselves settle: a shop is a business first and a structure
second, so `shopping` belongs on all of them, with `building` retained where the word really does
name a structure (百貨店 does; 酒屋 arguably does not). Twenty-two entries is one bounded batch,
and unlike the sole-`general` family it has a definite destination tag, so it is a legitimate
`systemic-fix` item rather than a polish-lane side task. Verify per entry — the 屋 suffix also
forms non-shop words (問屋, 長屋, 部屋 are excluded by the sole-`building` filter but a wider
predicate would catch them).

**RESOLVED 2026-11-27.** The measured family had shrunk to 9 shops by this date (the rest of the 19 sole-`building` 屋/店 headwords are not shops: 部屋, 小屋, 納屋, 平屋, 母屋, 家屋, 廃屋, 空き部屋, 風車小屋, 飼育小屋, left as they are). Tagged by the most common convention among shop entries, a content tag plus `building`: 店 and 専門店 `shopping`; 喫茶店, 居酒屋, 茶屋 `food`; 理髪店, 理容店 `daily-life` (as 散髪屋); お茶屋 `culture`; 遊女屋 `history`. 理髪店 also lost a wrong `colloquial` domain tag.



## kana-surface-kanji-base-links (hand links from a kana surface to a kanji-headed entry)

New queue item **`kana-surface-kanji-base-links`**: the neighbouring class of hand links from a
kana surface to a kanji-headed entry (きて→来る, たち→達, しまう→仕舞う; 7,414 links, 3,596 of them
ください→下さい). The linker never writes these, so they are all old semantic-pass links, never
independently checked. Same review path, no tiering.

**RESOLVED 2026-12-01.** Read in full base by base from 2026-11-28 to 2026-11-30 (3,893 links outside ください: about 270 retargeted to the entry that holds the sense, about 40 unlinked, the rest kept; see the item's notes in backlog-queue.json). The last 3,520 were ください → 02899 下さい, the polite-request word, which 02899 covers in both senses: settled as a convention (routine2.md §E) with one aggregated `keep` line in reviews/link_decisions.jsonl. One link whose surface had swallowed the て of the verb (04579 見直し⟦てください⟧) was corrected.

### P66. `⟦ください⟧` inline links are split across two base forms — 1,560 instances

Filed from the 2026-08-17 polish run. Links to 02899_kudasai are written both ways:

| Base form written | Instances | Share |
|---|---|---|
| `⟦ください→ください：02899_kudasai⟧` | 1,323 | 84.8% |
| `⟦ください→下さい：02899_kudasai⟧` | 237 | 15.2% |

The entry's own headword is `{下|くだ}さい`, so the 237 are the technically-correct form and the
1,323 are the common-practice form. Both resolve, so nothing is broken — this is a consistency
item, not an integrity one.

The observation asked "which base form wins". The recommendation is **`ください`**, on two
grounds: it is 85% of existing usage, and the auxiliary/polite-request ください that these links
almost always mark is conventionally written in kana. Normalising the 237 is a one-line
mechanical sweep once the ruling is made; normalising the 1,323 is not.

**This needs a curator ruling before any sweep runs**, and the ruling belongs in the
`inline-word-links` skill (recorded as a recommendation in Tooling 133's prompt-guidance note),
because the split will otherwise regenerate as fast as it is cleaned.

**Status 2026-12-02.** Tom ruled on 2026-10-23 for the kana base `ください` (inline-word-links skill). The linker already emits it, so the remaining `→下さい` links are legacy, not regenerating. 784 links in 506 entries (00000–00999 and the cycle's other touched entries) swept to `→ください`; 2,964 remain in 2,518 files from 01000 upward.

**Status 2026-12-05.** 01000–05999 swept: 905 links in 683 entries. 2,059 remain from 06000 upward. 06000–06999 swept the same day (124 links, 107 entries); 1,912 remain from 07000 upward. 07000–08999 swept the same day (158 links, 143 entries); 1,777 remain from 09000 upward.

**Status 2026-12-06.** 09000–19999 swept: 866 links in 778 entries. 899 remain from 20000 upward.

**Resolved 2026-12-07** (routine 2026-12-07_004): the last 911 links (20000 upward, 807 entries) moved to the kana base; 0 ⟦ください→下さい⟧ links remain, 3,751 use ⟦ください→ください⟧.



## Priority 26: Auxiliary verbs written in kanji in example sentences

**Source**: 2026-07-25 routine polish run (01092_oku)

Contemporary Japanese writes **auxiliary** (helper) verbs in hiragana — 〜ておく, 〜てみる,
〜ていく, 〜てくる — reserving kanji for the same verbs used as **main** verbs (物を置く,
映画を見る). 01092_oku wrote the auxiliary as 〜て{置|お}く in **5 of its own examples** while its
notes wrote it in kana: the entry contradicts itself, and the examples model a spelling that
learner-facing prose should not.

**Scope** (measured 2026-07-25, dictionary-wide, occurrences / distinct entries):

| Written form | Occurrences | Entries |
|---|--:|--:|
| 〜て{行\|い}く | 222 | 200 |
| 〜て{来\|く}る | 203 | 34 |
| 〜て{見\|み}る | 168 | 138 |
| 〜て{置\|お}く | 7 | 7 |

**This priority is not uniformly actionable and must not be swept mechanically.** The counts
above are a *superset*: the same strings are correct when the verb is the **main** verb of a
te-form sequence (「持って{来|き}て」, 「駅で{見|み}た」 — 見る as a full verb after a te-form
clause is not an auxiliary at all). The 〜ておく row is the cleanest cut (7 entries, and おく is
almost never a main verb in that position); 〜ていく / 〜てくる are the most contested, since 行く
and 来る in kanji after て are common in edited prose and a blanket rewrite would be a style
imposition rather than a correction.

**Suggested action**: treat the **〜ておく family (7 entries) as a bounded, verifiable batch**
— open each, confirm the auxiliary reading, convert to kana, update `modified`. Treat 〜てみる /
〜ていく / 〜てくる as a **documentation question first**: decide and record a house convention
(the `example-sentences` skill is the natural home) before any sweep, then size the work from the
convention. The detector rule — te-form immediately followed by a kanji-written
置く/見る/来る/行く/しまう — is cheap to write but needs the main-verb-vs-auxiliary discrimination
above to be useful, so it is best paired with the convention decision rather than shipped alone.

**RESOLVED 2026-12-09 (routine systemic-fix).** The 〜て置く row had already been cleared (the detector's one remaining hit, 01092 置く, is that entry's own warning "not 〜て置く"). Tom's ruling of 2026-10-23 (example-sentences skill, Common Issues 10) settled the convention for the rest, so a wider scan of notes and examples for て/で followed by kanji 行・来・見・置・上・仕舞・呉・貰 was read line by line: 128 lines, nearly all main verbs or compounds that stay in kanji (歩いて行く, 急いで行く, 透けて見える, 電車で行く, 茹で上がる, 育て上げる, やって来る as the headword of 17013). 18 auxiliary occurrences in 10 entries were converted to kana: 00119, 00254 (〜ていく, 〜てくる), 00562, 01171, 01182, 01240, 02081, 05976, 06791, 15331. 連れてくる (no entry) was queued as a candidate.


### P67. The interrogative family — 12 basic-tier entries, six semantic labels and four POS labels

Two observations arrived from opposite ends of the same family. The 2026-08-21 polish run found
**00534 誰** carrying the off-list semantic tag `interrogative` and guessed it was "likely a small
family (question words) worth migrating together". The 2026-08-22 accuracy-review run found
**01484 なぜ** tagged `pos: ["noun"]` while its near-synonyms どうして and なんで are both `adverb`,
and guessed "worth checking the whole interrogative family for the same slip". Measured, both
guesses are right, and the family is smaller and worse than either run supposed:

| Entry | Tier | `pos` | `semantic` |
|---|---|---|---|
| 00498 {何\|なに} | basic | `pronoun` | *(none)* |
| 00534 {誰\|だれ} | basic | `pronoun` | `interrogative` ← off-list |
| 00536 いつ | basic | `adverb` | `grammatical` |
| 00539 どこ | basic | `pronoun` | `direction`, `grammatical` |
| 00543 どう | basic | `adverb` | `interrogative` ← off-list |
| 00547 どれ | basic | `pronoun` | `grammatical` |
| 00551 どの | basic | `pre-noun-adjectival` | `grammatical` |
| 00834 どうして | basic | `adverb` | `descriptive` |
| 00927 どちら | basic | `pronoun` | `direction` |
| 01484 なぜ | basic | **`noun`** | `general` |
| 02924 どんな | basic | `pre-noun-adjectival` | *(none)* |
| 03875 {何\|なん}で | basic | `adverb` | `descriptive` |

**Twelve entries, all basic tier**, carrying **six different semantic labels** (`interrogative`
×2, `grammatical` ×4, `direction` ×2, `descriptive` ×2, `general` ×1, nothing at all ×2) and
**four POS labels**. This is the same shape as
[P38 (tag incoherence inside a closed lexical family)](#priority-38), but on a far more visible
population: these are among the first words any learner looks up, and they are a genuinely
closed set — there is no judgment call about membership, unlike the tableware family P38 was
measured on.

Three of the labels are defensible on their own and only look wrong beside each other
(`grammatical`, `direction` for the place/choice words, `descriptive` for the manner words).
Three are not:

- **`interrogative` (00534, 00543) is off-list** and therefore a P20 migration by definition;
  both are already in `build/data/unknown_semantic_baseline.json`.
- **`pos: ["noun"]` on 01484 なぜ is plainly wrong** — it is an interrogative adverb, and the two
  entries for the same meaning (00834 どうして, 03875 なんで) are both `adverb`. This is the
  template-default slip the observing run suspected.
- **00498 何 and 02924 どんな carry no semantic tag at all**, which is
  [`tag-missing-semantic-entirely`](#updates-2026-08-11) territory (79 entries dictionary-wide).

**Scope**: 12 entries. **Blocked on one convention decision** — which in-list tag the family
takes. `grammatical` is the plurality (4 of 10 tagged) and is the only candidate that fits all
twelve; adopting it would retire `interrogative` from the off-list tail and give the
`direction`/`descriptive` members a consistent home. Filed at `needs-decision` rather than
`open` for that reason: migrating without a ruling just re-scatters the family.

**RESOLVED 2026-12-09 (routine systemic-fix).** Re-checked all twelve entries: each already carries the semantic tag `grammatical` and the POS the 2026-10-23 ruling gives (pronoun: 何, 誰, どこ, どれ, どちら; adverb: いつ, どう, どうして, なぜ, 何で; pre-noun-adjectival: どの, どんな). The off-list `interrogative` tag and なぜ's `noun` POS were fixed by earlier runs. どこ and どちら also keep `direction`, which the ruling allows. No entry changed.

## Priority 54: The compound-verb conjugation preamble (37 entries) — bounded, pending a curator call

**Source**: filed twice — 2026-08-10 routine polish (removed by hand in 06850, 06853, 06854,
06855) and again on the 06856–06864 block in the same run's second observation.
**Measured 2026-08-10: 37 entries** whose notes open with a negative / te-form / past triad and
also carry a `FORMATION:` section.

Every one of those three lines restates information the entry's `conjugation` field already
holds and the page already renders as a table, so the preamble is duplicated content occupying
the top of the notes — the position a learner reads first and where the FORMATION and USAGE
material should be.

**Detect**: notes contain `FORMATION` and the first ~400 characters mention negative, te-form,
and past. **Scope**: **37 entries** (01935, 03102, 06703, 06856, 06857, 06859, 06861–06864,
06972, 06974, …). **Status**: **needs-decision** — batch-ready the moment it is taken.

**Why it is parked rather than open.** The polish run that removed four of them noted the
consistency risk and left the rest, and that instinct is right in general — but the measurement
changes the calculus. The filing assumed the preamble is a dictionary-wide convention that
would be expensive to break; it is **37 entries**, a creation-batch habit rather than a house
style. Either decision can therefore be executed in a single run, which makes this cheap to
settle rather than something to keep deferring.

**Resolved 2026-12-12** (Routine systemic-fix, Tom's ruling of 2026-10-23): the triad was removed from the 17 entries that still carried it (09333, 10572, 10573, 10585, 10586, 10588, 10589, 10590, 10670, 10679, 12803, 12804, 12805, 12806, 12817, 17622, 17637), and a mid-notes form list in 27378 was cut to one line on the godan class; the others had been cleaned since August. A re-scan for notes listing negative, te-form and past finds none.


## link-baseform-kana-multivariant: kana links to the multi-variant headword 易しい／優しい (resolved 2026-12-17)

The four links filed in 2026-09 (03643, 04419, 04595, 04598; base やさしい) pointed at 00475 易しい／優しい. That entry has since been retired into 00765 易しい and 02640 優しい, and each link now points at the right one: 環境にやさしい, 認知症にやさしい町 and やさしく揺する → 優しい; やさしい和語に言い換える → 易しい. Checked sentence by sentence; nothing to edit.

## Priority 33: Mimetic entries whose notes announce they are onomatopoeia but whose tags do not (77 entries)

**Source**: 2026-07-30 routine polish run (05xxx onomatopoeia block); scope measured by the 2026-07-30 wiki harvest

Entries for mimetic and onomatopoeic words in the 05xxx band carry
`semantic: ["descriptive"]` with **no `onomatopoeia` tag** — including entries whose own notes
open with the literal heading `ONOMATOPOEIA:` or state outright that the word "is an
onomatopoeic word (オノマトペ)". The entry text and the entry's tags disagree, in the same file.

Four were fixed at the frontier this run (**05268 はらはら**, **05836 ひんやり**,
**05837 しっとり**, **05893 がっくり**), with **05374 ひやひや** and **05267 そわそわ** showing the
same shape untouched.

**Scope: 77 entries dictionary-wide**, measured by the harvest with the detector rule below.
The population is not confined to 05xxx as the observing run supposed — it reaches from
**01047 レンジ** and **01161 揺れる** up through the 05xxx block — but the *cause* the run
identified still holds, because **19924 ぱらぱら**, a much later entry, **does** carry
`onomatopoeia`. So this is a creation-era default that was corrected at some point, leaving a
bounded historical population rather than an ongoing leak.

**Detector rule** (deterministic, no semantic judgment beyond confirming the note text):

> the entry's `notes` contain `ONOMATOPOEIA` or `オノマトペ`, **and** `onomatopoeia` is absent
> from `tags.semantic`.

**Why this is a good `systemic-fix` candidate.** It is the rare tag-drift family where the
evidence is *inside the entry being changed* — the fix does not require deciding what the word
means, only reading what the entry already says about itself. That puts it at the mechanical end
of §B's verification spectrum, unlike the sole-`general` and off-vocabulary families where the
destination tag is a judgment. Precision should be near 1.0; the only checks needed are that the
note text is an assertion about the headword rather than a contrast with some other word, and
that `descriptive` is retained alongside rather than replaced.

**Related**: [Tooling 44](tooling-backlog-resolved.md#44-consistency-check-non-neutral-formality-with-no-register-statement-in-the-notes) proposes the mirror check — an `onomatopoeia` entry tagged `formality: formal` is almost certainly wrong, since mimetics are characteristically colloquial. The two run over overlapping populations and would compose well in one pass. See also [research/onomatopoeia-mimetics.md](../research/onomatopoeia-mimetics.md) for why the tag matters to a learner: mimetics are a category learners systematically under-produce, and the tag is what makes them findable as a class.

**Resolved 2026-12-21** (Routine systemic-fix): the last 9 entries tagged (01178 びっくりする, 05273 へとへと, 05368 よろよろ, 05371 おどおど, 06511 げっぷ, 19407 くっきり, 19420 すくすく, 20729 どろどろ, 21965 よろよろする). The five other detector hits are words about onomatopoeia (擬音, 擬態語, 擬音語, オノマトペ, 擬声語) and correctly stay untagged. The queue's detector read a top-level `tags` field that entries do not have; it now reads `metadata.tags`.

