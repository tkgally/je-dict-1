# ezFurigana lookup reports

[ezFurigana](https://www.ezfurigana.com/) adds furigana to Japanese texts that its users paste
in, and links the words in those texts to this dictionary's entries. Its owner does this with
Tom's permission (since mid-2026), and from time to time sends Tom a report of the words his
users met that the dictionary could not serve. The reports are a record of words real learners
looked up in real texts: a demand signal for new entries, not a word list to copy. Every row is
vetted one by one against the `find-candidates` gates before anything reaches
`candidate_words.json` (stream 3 of `prompts/newcandidates.md`).

## Files

- `received/<name>.tsv`: each report as received, unchanged. Three layouts have arrived, and
  `build/ezfurigana_lookups.py` tells them apart by their header line:
  - the first report (2026-10): `surface`, `reading`, `category`, `tkgje_existing_spelling`,
    `lookups`, `first_seen_utc`, `last_seen_utc`, with the categories `not in TKGJE`,
    `TKGJE has another kanji spelling`, `TKGJE has kana form only`,
    `TKGJE has this word with another reading` and `grammar expression/particle`;
  - a missing-words list (2026-12): `surface`, `reading`, `count`, `first_seen_utc`,
    `last_seen_utc`. Every row counts as `not in TKGJE`; rows with count 0 were listed as
    missing without lookup data;
  - an alternate-spellings list (2026-12): `surface`, `reading`, `entry_id`, `entry_headword`,
    `relation`. Each row is a spelling that ezFurigana matched to an existing entry but that
    this site's search form did not find. These rows are never candidates (see below).
- `ledger.jsonl`: one verdict per (surface, reading): `added` (a candidate was queued; `word`
  and `word_reading` name it when it differs from the row, as when 入管法 led to 入管), `exists`
  (an inflected or partial form of an existing entry: 与え → 与える), `variant` (another
  spelling or reading of an existing entry: 身体 → 体), `queued` (already a candidate) or
  `rejected` (with the gate it failed). A decided row is never served again. Alternate-spelling
  rows are decided in the same ledger (category `alternate spelling`): `variant` when the
  spelling is this entry's word, `rejected` when it is not.

## Variants are made findable

Recording a `variant` verdict, for a row of either kind, also makes the spelling work in the
dictionary's own search form. `record` tests it with the real search script
(`build/search_probe.py`); if the search does not already reach the entry from that spelling,
the spelling is added to the entry's `alternate_forms` (`build/alternate_forms.py`). A reading
that differs from the entry's (明日 read あす) is stored the same way. So the test for this
directory is simple: `python3 build/search_probe.py --ledger` must report that every spelling
reaches its entry.

## Adding a new report

Either attach the TSV to a Claude session and ask for it to be processed, or upload it to
`external/ezfurigana/received/` through GitHub (any file name ending in `.tsv`; a date prefix
keeps them in order). The Routine notices rows without a verdict: the selector
(`pipeline/routine_next.py`) keeps the `candidates` mode eligible while any wait, and that mode
works them first. By hand:

```bash
python3 build/ezfurigana_lookups.py ingest <file.tsv>            # copy it into received/ with today's date
python3 build/ezfurigana_lookups.py pending --n 150 > /tmp/ez.json   # rows still to vet, most looked-up first
python3 build/manage_candidates.py add-batch /tmp/ez_cands.json  # the survivors
python3 build/ezfurigana_lookups.py record /tmp/ez_verdicts.json # every verdict, added or not
python3 build/ezfurigana_lookups.py spellings > /tmp/sp.json     # alternate-spelling rows still to vet
python3 build/search_probe.py --ledger                           # every accepted spelling reaches its entry
python3 build/ezfurigana_lookups.py stats                        # verdicts by category
python3 build/ezfurigana_lookups.py variants                     # rows that are forms of existing entries
```

Later reports may repeat earlier rows with higher counts; `pending` keeps the most recently
seen row for each surface and reading and skips those already decided. A rejected word that
keeps being looked up can be reconsidered with `pending --include-decided`.

The `variants` output (surface, reading, entry ID) lists the spellings and forms ezFurigana
could link to an existing entry; Tom may pass it on to ezFurigana's owner.

## History

- 2026-10-26: first report, 1,384 rows, 1,382 distinct (1,076 not in the dictionary, 122
  another kanji spelling, 91 kana only, 45 another reading, 48 grammar). 498 candidates queued,
  228 variants and 48 forms of existing entries, 7 already queued, 601 rejected (mostly personal
  and place names of little weight, bare affixes, transparent compounds, number + counter
  strings and specialized terms).
- 2026-12-04: two files. The missing-words list, 1,021 rows, of which 980 were new: 381
  candidates queued, 141 variants, 53 forms of existing entries, 3 already queued, 402
  rejected. Ten kinds of word that the list showed to be missing as a class (affix entries,
  one-kanji する verbs, mimetic adverbs, compound verbs, stem nouns, written Sino-Japanese
  words, phrases built on bound words, abstract katakana words, connective patterns, clipped
  names) were recorded as gap seeds for brainstorming
  (`polishing/tasks/brainstorm/gap_seeds.json`). The alternate-spellings list, 666 rows: before
  that day the search form found 41 of them; 663 were accepted as spellings of their entry and
  all 663 are now found (about a quarter by new search rules, the rest through
  `alternate_forms`), 3 were refused (為る for なる, 田ぼ, and one whose entry was retired). The
  same was done for the variants of the first report.
