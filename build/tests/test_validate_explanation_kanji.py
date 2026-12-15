"""validate.py: bare kanji in definitions[].explanation are errors (backlog item
definition-explanation-bare-kanji, closed 2026-12-15)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from validate import find_bare_kanji_explanation_errors  # noqa: E402


def entry(*explanations):
    return {"definitions": [{"sense_number": i + 1, "gloss": "x", "explanation": e}
                            for i, e in enumerate(explanations)]}


class TestExplanationKanji(unittest.TestCase):
    def test_furigana_and_links_pass(self):
        e = entry("More formal than {後|うし}ろ and ⟦{前|まえ}→前：00001_mae⟧.")
        self.assertEqual(find_bare_kanji_explanation_errors(e), [])

    def test_bare_kanji_fails(self):
        errs = find_bare_kanji_explanation_errors(entry("Plain English.", "More formal than 後ろ."))
        self.assertEqual(len(errs), 1)
        self.assertIn("definitions[1].explanation", errs[0])

    def test_kana_only_passes(self):
        self.assertEqual(find_bare_kanji_explanation_errors(entry("Compare すみません.")), [])

    def test_missing_fields(self):
        self.assertEqual(find_bare_kanji_explanation_errors({}), [])
        self.assertEqual(find_bare_kanji_explanation_errors({"definitions": [{"gloss": "x"}]}), [])


if __name__ == "__main__":
    unittest.main()
