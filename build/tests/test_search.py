"""Tests for the search form's matching (build/templates/search.js), run under Node
through build/search_probe.py on a small made-up dictionary. Skipped without Node."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import search_probe  # noqa: E402


def entry(num, romaji, headword, reading, pos="noun", gloss="gloss", forms=(), alternate=()):
    e = {"id": f"{num:05d}_{romaji}", "headword": headword, "reading": reading, "part_of_speech": pos,
         "gloss": gloss, "metadata": {"vocabulary_tier": "general"}}
    if forms:
        e["conjugation"] = {"forms": [{"label": "Past", "affirmative": f} for f in forms]}
    if alternate:
        e["alternate_forms"] = [a if isinstance(a, dict) else {"form": a} for a in alternate]
    return e


ENTRIES = [
    entry(1, "tameiki", "{溜|ため}{息|いき}", "ためいき"),
    entry(2, "kensei", "{牽制|けんせい}", "けんせい"),
    entry(3, "toriatsukai", "{取|と}り{扱|あつか}い", "とりあつかい"),
    entry(4, "okonau", "{行|おこな}う", "おこなう", pos="verb (godan)", forms=["{行|おこな}った"]),
    entry(5, "torihiki", "{取引|とりひき}", "とりひき"),
    entry(6, "kurikaesu", "{繰|く}り{返|かえ}す", "くりかえす", pos="verb (godan)", forms=["{繰|く}り{返|かえ}した"]),
    entry(7, "karada", "{体|からだ}", "からだ", alternate=["身体"]),
    entry(8, "shintai", "{身体|しんたい}", "しんたい"),
    entry(9, "kanari", "かなり", "かなり", pos="adverb", alternate=["可成"]),
    entry(10, "iku", "{行|い}く", "いく", pos="verb (godan)", forms=["{行|い}った"],
          alternate=[{"form": "ゆく", "reading": "ゆく"}]),
    entry(11, "bakari", "〜ばかり", "ばかり", pos="particle", alternate=[{"form": "ばっかり", "reading": "ばっかり"}]),
    entry(12, "eki", "{駅|えき}", "えき"),
    entry(13, "nazonazo", "{謎々|なぞなぞ}", "なぞなぞ"),
    entry(14, "gochisou", "ご{馳走|ちそう}", "ごちそう"),
    entry(15, "kanjiru", "{感|かん}じる", "かんじる", pos="verb (ichidan)", forms=["{感|かん}じた"]),
    entry(16, "uirusu", "ウイルス", "ういるす"),
    entry(17, "konpyuutaa", "コンピューター", "こんぴゅーたー"),
    entry(18, "nee", "ねえ", "ねえ", pos="interjection"),
    entry(19, "tsuya", "{通夜|つや}", "つや"),
    entry(20, "wazuka", "{僅|わず}か", "わずか", pos="na-adjective"),
    entry(21, "usagi", "{兎|うさぎ}", "うさぎ"),
    entry(22, "mieru", "{見|み}える", "みえる", pos="verb (ichidan)", forms=["{見|み}えた"]),
    entry(23, "miru", "{見|み}る", "みる", pos="verb (ichidan)", forms=["{見|み}た"]),
    entry(24, "ougon", "{黄金|おうごん}", "おうごん"),
    entry(25, "okane", "お{金|かね}", "おかね"),
    entry(26, "ookisa", "{大|おお}きさ", "おおきさ"),
    entry(27, "mitsumori", "{見積|みつ}もり", "みつもり"),
    entry(28, "todoke", "{届|とど}け", "とどけ"),
    entry(29, "ittekimasu", "{行|い}ってきます", "いってきます", pos="expression"),
    entry(30, "otosu", "{落|お}とす", "おとす", pos="verb (godan)", forms=["{落|お}とした"]),
    entry(31, "ichidanraku", "{一段落|いちだんらく}", "いちだんらく", pos="noun, suru verb", forms=["{一段落|いちだんらく}した"]),
    entry(32, "hikkoshi", "{引越|ひっこ}し", "ひっこし"),
    entry(33, "taberu", "{食|た}べる", "たべる", pos="verb (ichidan)", gloss="to eat", forms=["{食|た}べた"]),
    entry(34, "komoru", "{籠|こ}もる", "こもる", pos="verb (godan)", forms=["{籠|こ}もった"]),
]

# query -> (expected first result, kind of match) ; None = the entry must not be found at all
CASES = {
    # kana for kanji
    "ため息": (1, "spelling"), "けん制": (2, "spelling"), "くり返す": (6, "spelling"),
    # okurigana longer or shorter
    "取扱い": (3, "spelling"), "取扱": (3, "spelling"), "行なう": (4, "spelling"), "取り引き": (5, "spelling"),
    "引っ越し": (32, "spelling"), "見積": (27, "spelling"), "届": (28, "spelling"),
    # spellings stored with the entry
    "可成": (9, "spelling"), "ゆく": (10, "spelling"), "ばっかり": (11, "spelling"), "ばかり": (11, ""),
    # old shapes, 々, 御, ずる
    "驛": (12, "spelling"), "謎謎": (13, "spelling"), "御馳走": (14, "spelling"), "感ずる": (15, "spelling"),
    "篭る": (34, "spelling"),
    # katakana and kana variants
    "ウィルス": (16, "spelling"), "コンピュータ": (17, "spelling"), "ねぇ": (18, "spelling"), "ねー": (18, "spelling"),
    "ウサギ": (21, ""), "ｳｻｷﾞ": (21, ""),
    # the word inside a longer string
    "お通夜": (19, "related"), "わずかに": (20, "related"),
    # conjugated forms, also in a variant spelling
    "食べた": (33, "form"), "行なった": (4, "form"), "くり返した": (6, "form"), "落した": (30, "form"),
    # romaji and English still work
    "taberu": (33, ""), "eat": (33, ""), "yuku": (10, ""),
}


@unittest.skipUnless(search_probe.available(), "node is not installed")
class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        extra = ["身体", "見る", "お金", "大", "行", "落した", "生"]
        cls.queries = list(CASES) + [q for q in extra if q not in CASES]
        results = search_probe.run([{"query": q, "keep": 20} for q in cls.queries], ENTRIES)
        cls.results = {r["query"]: r for r in results}

    def ids(self, query):
        return [int(r["id"][:5]) for r in self.results[query]["results"]]

    def test_each_spelling_finds_its_entry_first(self):
        for query, (num, kind) in CASES.items():
            with self.subTest(query=query):
                top = self.results[query]["results"][0] if self.results[query]["results"] else None
                self.assertIsNotNone(top, f"{query}: no results")
                self.assertEqual((int(top["id"][:5]), top["kind"]), (num, kind))

    def test_the_headword_comes_before_a_stored_spelling(self):
        self.assertEqual(self.ids("身体")[:2], [8, 7])

    def test_a_headword_does_not_bring_up_its_neighbours(self):
        self.assertEqual(self.ids("見る"), [23])            # not 見える
        self.assertNotIn(24, self.ids("お金"))              # not 黄金
        self.assertEqual(self.ids("落した"), [30])          # not 一段落

    def test_a_bare_kanji_is_not_a_spelling_of_longer_words(self):
        by_kind = {int(r["id"][:5]): r["kind"] for r in self.results["大"]["results"]}
        self.assertEqual(by_kind.get(26), "")               # 大きさ only as a prefix match
        by_kind = {int(r["id"][:5]): r["kind"] for r in self.results["行"]["results"]}
        self.assertEqual(by_kind.get(29), "")               # 行ってきます likewise
        self.assertEqual(self.results["生"]["total"], 0)


if __name__ == "__main__":
    unittest.main()
