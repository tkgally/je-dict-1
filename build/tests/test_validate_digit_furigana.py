"""validate.find_digit_furigana_errors: bare digits carry no furigana (ruling 2026-10-23)."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from validate import find_digit_furigana_errors  # noqa: E402


class DigitFuriganaTest(unittest.TestCase):
    def test_bare_digits_pass(self):
        entry = {"id": "x", "examples": [{"japanese": "コットン100%の{服|ふく}"}]}
        self.assertEqual(find_digit_furigana_errors(entry), [])

    def test_fused_counter_group_passes(self):
        entry = {"id": "x", "notes": "{3日|みっか}と{2人|ふたり}"}
        self.assertEqual(find_digit_furigana_errors(entry), [])

    def test_digit_group_fails(self):
        entry = {"id": "x", "examples": [{"japanese": "{定員|ていいん}は{50|ごじゅう}{人|にん}"}]}
        errors = find_digit_furigana_errors(entry)
        self.assertEqual(len(errors), 1)
        self.assertIn("{50|ごじゅう}", errors[0])

    def test_fullwidth_digit_group_fails(self):
        self.assertTrue(find_digit_furigana_errors({"id": "x", "notes": "{３|さん}"}))


if __name__ == "__main__":
    unittest.main()
