"""Tests for build/ezfurigana_lookups.py (triage of ezFurigana lookup reports)."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import brainstorm_candidates as bc  # noqa: E402
import ezfurigana_lookups as ez  # noqa: E402

HEADER = "surface\treading\tcategory\ttkgje_existing_spelling\tlookups\tfirst_seen_utc\tlast_seen_utc\n"


class EzfuriganaTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.saved = (bc.ENTRIES_INDEX, bc.CANDIDATES)
        bc.ENTRIES_INDEX = root / "entries_index.json"
        bc.CANDIDATES = root / "candidate_words.json"
        bc.ENTRIES_INDEX.write_text(json.dumps({"entries": [
            {"id": "00426_yomu", "headword": "{読|よ}む", "reading": "よむ", "gloss": "to read"},
            {"id": "02249_hi", "headword": "{日|ひ}", "reading": "ひ", "gloss": "sun"},
        ]}), encoding="utf-8")
        bc.CANDIDATES.write_text(json.dumps({"candidates": [
            {"id": "C1", "word": "ペリカン", "reading": "ぺりかん"}]}), encoding="utf-8")
        self.received = root / "received"
        self.received.mkdir()
        self.ledger = root / "ledger.jsonl"
        # the real entries' alternate_forms are not part of these fixtures
        self.saved_keys = ez.alternate_form_keys
        ez.alternate_form_keys = lambda: set()

    def tearDown(self):
        ez.alternate_form_keys = self.saved_keys
        bc.ENTRIES_INDEX, bc.CANDIDATES = self.saved
        self.tmp.cleanup()

    def write(self, name, rows):
        (self.received / name).write_text(HEADER + "".join("\t".join(map(str, r)) + "\n" for r in rows),
                                          encoding="utf-8")

    def test_pending_drops_entries_candidates_and_decided(self):
        self.write("2026-10-26_a.tsv", [
            ("読む", "よむ", "not in TKGJE", "", 2, "2026-06-01T00:00:00Z", "2026-06-02T00:00:00Z"),
            ("ペリカン", "ぺりかん", "not in TKGJE", "", 1, "2026-06-01T00:00:00Z", "2026-06-02T00:00:00Z"),
            ("陽", "ひ", "not in TKGJE", "", 3, "2026-06-01T00:00:00Z", "2026-06-02T00:00:00Z"),
            ("幽閉", "ゆうへい", "not in TKGJE", "", 6, "2026-06-01T00:00:00Z", "2026-06-02T00:00:00Z"),
        ])
        out, counts = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual([x["surface"] for x in out], ["幽閉", "陽"])
        self.assertEqual(out[1]["same_reading"], ["02249_hi 日"])
        self.assertEqual(counts["entry_now"], 1)
        self.assertEqual(counts["candidate_now"], 1)
        ez.record([{"surface": "陽", "reading": "ひ", "verdict": "variant", "entry_id": "02249_hi"}],
                  received=self.received, ledger=self.ledger, store=False)
        out, counts = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual([x["surface"] for x in out], ["幽閉"])
        self.assertEqual(counts["decided_before"], 1)
        line = json.loads(self.ledger.read_text(encoding="utf-8"))
        self.assertEqual((line["lookups"], line["category"]), (3, "not in TKGJE"))

    def test_latest_report_wins(self):
        self.write("2026-10-26_a.tsv", [
            ("幽閉", "ゆうへい", "not in TKGJE", "", 6, "2026-06-01T00:00:00Z", "2026-09-30T00:00:00Z")])
        self.write("2026-12-01_b.tsv", [
            ("幽閉", "ゆうへい", "not in TKGJE", "", 9, "2026-06-01T00:00:00Z", "2026-11-20T00:00:00Z")])
        out, _ = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual(out[0]["lookups"], 9)

    def test_a_spelling_an_entry_lists_is_served(self):
        self.write("2026-10-26_a.tsv", [
            ("陽", "ひ", "not in TKGJE", "", 3, "2026-06-01T00:00:00Z", "2026-06-02T00:00:00Z")])
        ez.alternate_form_keys = lambda: {("陽", "ひ")}
        out, counts = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual(out, [])
        self.assertEqual(counts["entry_now"], 1)

    def test_missing_words_layout_counts_as_not_in(self):
        """The 2026-12 list: surface, reading, count, first_seen_utc, last_seen_utc."""
        (self.received / "missing.tsv").write_text(
            "surface\treading\tcount\tfirst_seen_utc\tlast_seen_utc\n"
            "成す\tなす\t6\t2026-11-06T14:17:37Z\t2026-11-30T01:32:42Z\n"
            "膳\tぜん\t0\t\t\n", encoding="utf-8")
        out, _ = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual([(x["surface"], x["lookups"], x["category"]) for x in out],
                         [("成す", 6, "not in TKGJE"), ("膳", 0, "not in TKGJE")])

    def test_alternate_spelling_rows_are_not_candidates(self):
        """surface, reading, entry_id, entry_headword, relation: a spelling of an existing entry."""
        (self.received / "spellings.tsv").write_text(
            "surface\treading\tentry_id\tentry_headword\trelation\n"
            "陽\tひ\t02249_hi\t日\tother spelling or reading\n"
            "讀む\tよむ\t00426_yomu\t読む\tother spelling or reading\n", encoding="utf-8")
        out, counts = ez.pending(received=self.received, ledger=self.ledger)
        self.assertEqual((out, counts["rows"]), ([], 0))
        rows = ez.pending_spellings(probe=False, received=self.received, ledger=self.ledger)
        self.assertEqual([(x["surface"], x["entry_id"]) for x in rows],
                         [("陽", "02249_hi"), ("讀む", "00426_yomu")])
        self.assertTrue(rows[0]["entry"].startswith("日(ひ)"))
        ez.record([{"surface": "陽", "reading": "ひ", "verdict": "variant", "entry_id": "02249_hi"}],
                  received=self.received, ledger=self.ledger, store=False)
        rows = ez.pending_spellings(probe=False, received=self.received, ledger=self.ledger)
        self.assertEqual([x["surface"] for x in rows], ["讀む"])
        line = json.loads(self.ledger.read_text(encoding="utf-8"))
        self.assertEqual(line["category"], "alternate spelling")

    def test_unknown_layout_is_an_error(self):
        (self.received / "odd.tsv").write_text("word\tyomi\nx\ty\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            ez.pending(received=self.received, ledger=self.ledger)

    def test_bad_verdict_refused(self):
        with self.assertRaises(SystemExit):
            ez.record([{"surface": "陽", "reading": "ひ", "verdict": "maybe"}],
                      received=self.received, ledger=self.ledger)


if __name__ == "__main__":
    unittest.main()
