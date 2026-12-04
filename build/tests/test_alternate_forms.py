"""Tests for build/alternate_forms.py (the entries' other spellings) and for what
reads the field: the search index, the duplicate check and the review queue."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import alternate_forms as af  # noqa: E402
import queue_reviews  # noqa: E402
from duplicate_utils import check_for_duplicate  # noqa: E402
from search_index_builder import build_search_data  # noqa: E402
from update_entries_index import extract_entry_info  # noqa: E402


def entry(eid, headword, reading, **extra):
    e = {"id": eid, "headword": headword, "reading": reading, "part_of_speech": "noun", "gloss": "gloss",
         "examples": [{"japanese": "x", "english": "y", "has_audio": False}],
         "metadata": {"created": "2026-01-01T00:00:00Z", "modified": "2026-01-01T00:00:00Z"}}
    e.update(extra)
    return e


class AddFormTest(unittest.TestCase):
    def test_adds_after_reading_sorted_without_repeating_the_reading(self):
        e = entry("00784_karada", "{体|からだ}", "からだ")
        self.assertEqual(af.add_form(e, "身体"), (True, ""))
        self.assertEqual(af.add_form(e, "躰", "からだ"), (True, ""))
        self.assertEqual(list(e)[:4], ["id", "headword", "reading", "alternate_forms"])
        self.assertEqual(e["alternate_forms"], [{"form": "身体"}, {"form": "躰"}])
        self.assertEqual(af.add_form(e, "身体")[1], "already listed")

    def test_a_form_read_differently_keeps_its_reading(self):
        e = entry("00119_iku", "{行|い}く", "いく")
        af.add_form(e, "ゆく", "ゆく")
        af.add_form(e, "行く", "ゆく")
        self.assertEqual(e["alternate_forms"], [{"form": "ゆく", "reading": "ゆく"}, {"form": "行く", "reading": "ゆく"}])

    def test_refuses_what_adds_nothing(self):
        e = entry("01854_usagi", "{兎|うさぎ}", "うさぎ")
        self.assertEqual(af.add_form(e, "兎")[1], "is the headword")
        self.assertIn("reading in kana", af.add_form(e, "ウサギ")[1])
        self.assertIn("reading in kana", af.add_form(e, "うさぎ")[1])
        self.assertIn("furigana", af.add_form(e, "{兔|うさぎ}")[1])
        self.assertIn("not hiragana", af.add_form(e, "兔", "ウサギ")[1])
        self.assertNotIn("alternate_forms", e)

    def test_refuses_another_entrys_headword(self):
        entries = {"00784_karada": (None, entry("00784_karada", "{体|からだ}", "からだ")),
                   "03330_shintai": (None, entry("03330_shintai", "{身体|しんたい}", "しんたい")),
                   "09999_karada": (None, entry("09999_karada", "{身体|からだ}", "からだ"))}
        added, skipped = af.add_many([{"entry_id": "00784", "form": "身体"}], entries, write=False)
        self.assertEqual(added, [])
        self.assertIn("headword of 09999_karada", skipped[0][2])
        # the same spelling read another way is not a collision
        del entries["09999_karada"]
        added, _ = af.add_many([{"entry_id": "00784_karada", "form": "身体"}], entries, write=False)
        self.assertEqual(added, [("00784_karada", "身体")])
        self.assertEqual(af.check(entries), [])

    def test_check_reports_bad_fields(self):
        e = entry("00784_karada", "{体|からだ}", "からだ",
                  alternate_forms=[{"form": "体"}, {"form": "身体", "reading": "からだ"}, {"form": "躰"}, {"form": "躰"}])
        problems = af.check({"00784_karada": (None, e)})
        self.assertEqual(len(problems), 3)
        self.assertIn("is the headword", problems[0])
        self.assertIn("repeats the entry's reading", problems[1])
        self.assertIn("listed twice", problems[2])


class WriteTest(unittest.TestCase):
    def test_only_the_block_changes_in_a_file_laid_out_differently(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "00784_karada.json"
            e = entry("00784_karada", "{体|からだ}", "からだ", tags=["a", "b"])
            # an older tool's layout: the short list on one line
            raw = json.dumps(e, ensure_ascii=False, indent=2).replace('[\n    "a",\n    "b"\n  ]', '["a", "b"]') + "\n"
            path.write_text(raw, encoding="utf-8")
            af.add_form(e, "身体")
            af.write_entry(path, e)
            text = path.read_text(encoding="utf-8")
            self.assertIn('"tags": ["a", "b"]', text)
            self.assertIn('  "reading": "からだ",\n  "alternate_forms": [\n    {\n      "form": "身体"\n    }\n  ],\n', text)
            self.assertEqual(json.loads(text), e)
            af.set_forms(e, [])
            af.write_entry(path, e)
            self.assertEqual(path.read_text(encoding="utf-8"), raw)


class ReadersTest(unittest.TestCase):
    def setUp(self):
        self.entries = [
            entry("00784_karada", "{体|からだ}", "からだ", alternate_forms=[{"form": "身体"}]),
            entry("00119_iku", "{行|い}く", "いく", alternate_forms=[{"form": "ゆく", "reading": "ゆく"}]),
            entry("02006_bakari", "〜ばかり", "ばかり"),
            entry("13766_ryuu", "{竜|りゅう}", "りゅう"),
            entry("31011_ryuuma", "{龍馬|りょうま}", "りょうま"),
        ]

    def test_search_index_variants(self):
        index, _entries, _tags = build_search_data(self.entries)
        v = index["variants"]
        self.assertEqual(v["身体"], 784)
        self.assertEqual(v["ゆく"], 119)
        self.assertEqual(v["ばかり"] if "ばかり" in v else None, None)   # it is the reading: already in japanese
        self.assertEqual(index["japanese"]["ばかり"], 2006)
        self.assertEqual(v["竜馬"], 31011)          # a headword in an old shape, modernized
        self.assertEqual(index["romaji"]["yuku"], 119)
        self.assertEqual(index["shapes"]["龍"], "竜")
        self.assertNotIn("体", v)

    def test_duplicate_check_knows_listed_spellings(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "entries" / "00500").mkdir(parents=True)
            p = root / "entries" / "00500" / "00784_karada.json"
            p.write_text(json.dumps(self.entries[0], ensure_ascii=False), encoding="utf-8")
            info = extract_entry_info(p, root)
        self.assertEqual(info["alternate_forms"], [["身体", "からだ"]])
        data = {"entries": [info]}
        hit = check_for_duplicate("身体", "からだ", data)
        self.assertTrue(hit["is_duplicate"])
        self.assertEqual(hit["match_type"], "alternate_form")
        self.assertFalse(check_for_duplicate("身体", "しんたい", data)["is_duplicate"])

    def test_review_queue_ignores_the_field(self):
        old = json.dumps(self.entries[2], ensure_ascii=False)
        new = dict(self.entries[2], alternate_forms=[{"form": "ばっかり", "reading": "ばっかり"}])
        new["examples"] = [dict(new["examples"][0], has_audio=True)]
        self.assertEqual(queue_reviews._reviewed_content(old),
                         queue_reviews._reviewed_content(json.dumps(new, ensure_ascii=False)))
        new["gloss"] = "another gloss"
        self.assertNotEqual(queue_reviews._reviewed_content(old),
                            queue_reviews._reviewed_content(json.dumps(new, ensure_ascii=False)))


if __name__ == "__main__":
    unittest.main()
