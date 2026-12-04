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


class ShownAndSearchOnlyTest(unittest.TestCase):
    def test_search_only_mark_is_kept_set_and_cleared(self):
        e = entry("00593_totemo", "とても", "とても")
        self.assertEqual(af.add_form(e, "迚も", search_only=True), (True, ""))
        af.add_form(e, "とっても", "とっても")
        self.assertEqual(e["alternate_forms"], [{"form": "とっても", "reading": "とっても"},
                                                {"form": "迚も", "search_only": True}])
        self.assertEqual(af.shown_forms(e), [("とっても", "とっても")])
        self.assertEqual(af.add_form(e, "迚も")[1], "already listed")          # None leaves the mark
        self.assertEqual(af.add_form(e, "迚も", search_only=False), (True, ""))
        self.assertEqual(af.hidden_of(e), set())

    def test_entry_page_line(self):
        from entry_renderer import also_written_html
        e = entry("00501_ashita", "{明日|あした}", "あした", alternate_forms=[
            {"form": "明日", "reading": "あす"}, {"form": "明くる日", "search_only": True}])
        line = also_written_html(e)
        self.assertIn("Also read:</span> あす", line)
        self.assertNotIn("明くる日", line)
        e = entry("00784_karada", "{体|からだ}", "からだ", alternate_forms=[{"form": "身体"}, {"form": "躰"}])
        self.assertIn("Also written:</span> 身体、躰", also_written_html(e))
        e = entry("01872_awaseru", "{合|あ}わせる", "あわせる", alternate_forms=[
            {"form": "合わす", "reading": "あわす"}, {"form": "あわす", "reading": "あわす"}])
        self.assertIn("Also:</span> 合わす (あわす)<", also_written_html(e))
        self.assertEqual(also_written_html(entry("1_a", "あ", "あ")), "")
        self.assertEqual(also_written_html(entry("1_a", "あ", "あ", alternate_forms=[
            {"form": "亜", "search_only": True}])), "")

    def test_search_index_keeps_search_only_forms(self):
        e = entry("00593_totemo", "とても", "とても", alternate_forms=[{"form": "迚も", "search_only": True}])
        index = build_search_data([e])[0] if isinstance(build_search_data([e]), tuple) else build_search_data([e])
        self.assertIn("迚も", json.dumps(index, ensure_ascii=False))


class SweepTest(unittest.TestCase):
    def test_blocks_follow_the_cursor_and_record_advances_it(self):
        import contextlib
        import io
        from types import SimpleNamespace
        with tempfile.TemporaryDirectory() as tmp:
            saved = (af.SWEEP, af.load_all)
            af.SWEEP = Path(tmp) / "alternate-forms" / "progress.json"
            ents = {f"{n:05d}_x": (None, entry(f"{n:05d}_x", "{体|からだ}", "からだ")) for n in (1, 2, 5, 9)}
            af.load_all = lambda: ents
            try:
                self.assertEqual([r["id"] for r in af.sweep_block(ents, 2, 2)], ["00002_x", "00005_x"])
                out = io.StringIO()
                with contextlib.redirect_stdout(out):
                    af.cmd_sweep(SimpleNamespace(action="record", through="00005", added=3, n=300, json=False))
                st = af.load_sweep()
                self.assertEqual((st["next"], st["entries_read"], st["forms_added"], st["finished"]),
                                 (6, 3, 3, None))
                with contextlib.redirect_stdout(out):
                    af.cmd_sweep(SimpleNamespace(action="record", through="00009", added=0, n=300, json=False))
                    af.cmd_sweep(SimpleNamespace(action="next", through=None, added=0, n=300, json=False))
                self.assertTrue(af.load_sweep()["finished"])
                self.assertIn("sweep complete", out.getvalue())
            finally:
                af.SWEEP, af.load_all = saved

if __name__ == "__main__":
    unittest.main()
