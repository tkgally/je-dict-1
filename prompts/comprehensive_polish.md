# Comprehensive Polish (the Routine's `polish` mode)

The default ongoing-improvement task for je-dict-1. Each run reads a batch of
entries and does the work only judgment can do: fix what is wrong, add the one
thing a learner needs, trim what is padding, and set the tags. Everything
mechanical (inline links, cross-references named in the notes, header and
bullet normalization) is done by scripts at wrap-up, so do not spend the
budget on it.

This prompt runs as `prompts/routine2.md`'s `polish` mode. Run standalone only
in an interactive session; the pre-flight, self-check, and merge steps are in
routine2.md and are not repeated here.

## Budget

- Target **25–40 entries** per run. Finish the content work by about 55 percent
  of the context window; the mechanical pass, self-check, indexes, and merge
  need the rest.
- Take stock every ten entries. Wrap up early if tool output is truncating.
- Open a neighbour only to add a back-link or to check a claim about it; do not
  polish the neighbour. Every neighbour you open goes into the self-check list.
- If an entry needs a rewrite bigger than a few minutes (wrong part of speech,
  conflated words, senses that belong to different entries), make the quick
  fixes, log it as `[entry]` in `polishing/observations.md`, and move on.

## Entry selection: two lanes

1. **Priority lane** (about half the budget). `polishing/priority/notes.txt`
   ranks entries by substantive need: never modified since creation, verbs
   without transitivity, notes that name words without cross-referencing them,
   missing register tags, unresolved reviewer flags, thin or bloated notes.
   Get this cycle's entries with
   `python3 pipeline/priority_lane.py next --n 15`: it starts at the priority
   cursor, skips entries any polish cycle read in the last 30 days (the ledger
   `polishing/tasks/comprehensive/polished.jsonl`), and regenerates the list
   itself when it is used up or more than 14 days old. Read them in the order
   given.
2. **Frontier lane** (the rest). Sequential from `params.start_id` (or the
   `next:` value in `polishing/tasks/comprehensive/progress.txt`); skip IDs
   with no file. At wrap-up set `next:` to the ID after the last one you read.

At wrap-up, record what you read in both lanes (this also advances the
priority cursor past the last priority entry you read):

```bash
python3 pipeline/priority_lane.py record --priority <ids read from the priority lane> --frontier <ids read from the frontier>
```

## Spellings sweep (every polish cycle, until it has covered the dictionary)

Since 2026-12-04 every entry page shows an "Also written" line: the other
spellings and forms of the word, from the entry's `alternate_forms`, which are
also what lets the search form find the word from them. Most entries have never
been read for this. So each polish cycle, besides its 25–40 entries, reads one
block of entries for their spellings only, in ID order, until every entry has
been read once (about 34,000 entries at 300 a cycle: a few months at most).

```bash
python3 build/alternate_forms.py sweep next --n 300   # id, headword, reading, part of speech, gloss, forms already listed
# write the forms you decide on to a JSON file: [{"entry_id": "00784", "form": "身体"}, {"entry_id": "00593", "form": "迚も", "search_only": true}, {"entry_id": "00119", "form": "ゆく", "reading": "ゆく"}]
python3 build/alternate_forms.py add-batch <file>     # refuses a headword, a plain reading, another entry's headword
python3 build/alternate_forms.py sweep record --through <last id read> --added <n>
python3 build/alternate_forms.py sweep status         # how far it has got
```

Do it first in the cycle, before the entry-by-entry work, and from the listing
alone (do not open the entry files; open one only when the gloss leaves the
word in doubt). When `sweep next` says the sweep is complete, this section no
longer applies and only the checklist item remains. For each word ask: how is
this word written in the texts a learner reads? Most entries need nothing
(a katakana loanword, a kanji compound with one spelling). Otherwise:

- **List, shown on the page** (the default): another kanji in real use (身体 for
  体, 捜す for 探す, 逢う for 会う, 想い for 思い); the kanji spelling of a headword
  we give in kana (綺麗 for きれい, 沢山 for たくさん, 出来る for できる); the kana or
  mixed spelling of a headword we give in kanji when that spelling is common
  in print, not merely possible (子ども for 子供, ため息 for 溜息, ひと休み for 一休み);
  an okurigana variant in real use (行なう for 行う, 受付 for 受け付け, 取扱い for
  取り扱い); a variant form (ばっかり for ばかり, やっぱ for やっぱり); another reading
  of the word, with `"reading"` (ゆく for 行く, 明日 read あす: the same word, not a
  different word that shares the spelling).
- **List as `"search_only": true`** (found by the search form, not shown): a
  spelling a reader may meet but a learner should not be taught as current:
  rare, obsolete or nonstandard (迚も for とても, 屹度 for きっと, 其れ for それ, 営養
  for 栄養, 附録 for 付録).
- **Leave out**: the plain kana reading (the page shows it, and the search
  finds it); katakana for a hiragana or kanji word; old kanji shapes (驛, 國);
  a spelling you would have to guess at; a different word (a near-synonym with
  the same reading that differs in meaning, such as 夏期 beside 夏季, belongs in
  SIMILAR WORDS or its own entry); anything that is another entry's headword
  (`add-batch` refuses it: if the two entries are one word, note it as an
  `[entry]` observation for consolidation).
- A form already listed that is wrong, or shown when it should be search-only:
  `python3 build/alternate_forms.py remove <id> <form>` or `hide <id> <form>`
  (`show` to reverse).

List only what you are sure of from your own knowledge of written Japanese;
never copy a list of variants from another dictionary. These changes do not
touch `metadata.modified`, are not sent to accuracy review, and need no
mechanical pass; `make gate` checks them. In the session log, give the range
read, the number of forms added, and four or five of the more interesting ones.

## Per-entry checklist

Read the whole entry first. Then, in this order:

### 1. Correctness (always)

- Headword, reading, romaji, and every gloss are right; the definitions match
  the examples; each example's English says what the Japanese says.
- Every factual, grammatical, and usage claim in the notes is true. This is
  where past errors were found (a reversed 内回り/外回り, "ものの attaches only to
  the past tense"). If you are not sure a claim is true, remove or soften it;
  do not leave a confident sentence you cannot vouch for.
- Furigana is present and correct on every kanji in headword, examples, and
  notes (`python3 build/verify_furigana.py <id>`).
- Tags reflect the word: `semantic` from the closed list in
  `build/validate_tags.py` (never leave a sole `general` when a concrete tag
  fits), `formality`, `politeness`, `transitivity` on every verb,
  `verb_class`. Never invent a tag.
- The entry lists the other ways its word is written (`alternate_forms`; the
  page shows them as "Also written"): see "Spellings sweep" below for what to
  list, what to mark search-only and what to leave out.
- Cross-references and `prominent_see_also` point at the right entries with
  the right type (`cross-reference-entry` skill). Transitivity pairs and
  N/Nする pairs go in `prominent_see_also`, both directions.

### 2. What a learner needs (add only if missing)

Ask: what would an intermediate learner get wrong with this word? Add exactly
that, in the section where it belongs:

- the near-synonym or contrast that matters (SIMILAR WORDS), with the rule
  that separates them, not a list;
- the pitfall (WATCH OUT): a homophone trap, a false friend, a register
  mismatch, a collocation that does not transfer from English;
- for verbs: transitivity and pair (TRANSITIVITY) and, when non-obvious, what
  ている means with this verb (ASPECT (ている));
- for particles and grammar words: the distinct functions with a pattern each
  (FUNCTIONS, COMMON PATTERNS);
- collocations only if the entry has fewer than three (COMMON COLLOCATIONS).

Section headers must come from `build/data/note_headers.json` (the canonical
list is in the `vocabulary-notes` skill). Do not add a section the word does
not need.

### 3. Trim (always)

- Delete sentences that restate the gloss, repeat another section, or say
  nothing ("often used in literary contexts"). Delete a SIMILAR WORDS bullet
  that lists the entry itself.
- Notes ceiling: 1,200 characters for a single-sense entry, 2,000 for a
  multi-sense entry. A polish pass may not grow notes by more than 300
  characters unless it is adding a missing required section; if the entry is
  over the ceiling, cut before adding.
- Do not add a new sense unless the examples show a distinct meaning; do not
  split one meaning into two senses.
- Examples: at least 3 per sense (5 for basic and core), short to long, natural,
  each containing the headword. Replace a weak example rather than adding a
  fourth. New Japanese text gets furigana; do not hand-link it.

### 4. Timestamp

If you changed anything: `python3 build/get_timestamp.py` → `metadata.modified`.
Then `python3 build/validate.py --id <id>`.

## Capture as you go

- A word used in an example or note that has no entry: add it as a candidate
  with the source (`python3 build/manage_candidates.py add "語" "ご" "gloss; seen
  in entry NNNNN"`). Do not write `noentry` markers by hand.
- Systemic observations → `polishing/observations.md` with the usual tags
  (`[pattern] [wiki] [article] [tooling] [skill] [entry]`).

## Wrap-up (standalone runs; Routine runs follow routine2.md §3–§7)

1. Mechanical pass on the changed IDs: `normalize_notes.py`, `auto_link.py`,
   `harvest_crossrefs.py` with `--ids … --apply`, then `validate.py --id` for each.
2. Update both cursors (`priority_lane.py record`, and `next:` in `progress.txt`),
   and the spellings sweep's (`alternate_forms.py sweep record`).
3. Session log `polishing/sessions/comprehensive_{YYYY-MM-DD}_{NNN}.md`: range,
   one bullet per entry (what was wrong, what was added, what was cut),
   candidates added, observations, next cursor values.
4. `make index`, commit, push, PR, CI, merge (CLAUDE.md → "End-of-session PR
   and merge workflow"). The site builds itself after the merge.

## Useful commands

```bash
python3 build/verify_furigana.py <id>
python3 build/validate.py --id <id>
python3 build/check_duplicate.py "word" "reading"
python3 build/manage_candidates.py add "word" "reading" "gloss; seen in NNNNN"
python3 build/get_timestamp.py
make mechanical IDS=<id,id>     # notes, inline links, cross-references, validation
```
