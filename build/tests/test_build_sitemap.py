"""Tests for build/build_sitemap.py, on a small invented site."""

import contextlib
import io
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build_sitemap  # noqa: E402

SITE = build_sitemap.SITE_URL


class TestBuildSitemap(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.docs = self.root / "docs"
        for page in ("index.html", "about.html", "lists/index.html", "lists/basic.html", "kanji/00001_teki.html"):
            (self.docs / page).parent.mkdir(parents=True, exist_ok=True)
            (self.docs / page).write_text("", encoding="utf-8")
        self.index = self.root / "entries_index.json"
        self.index.write_text(json.dumps({"entries": [
            {"id": f"0000{n}_a", "path": f"entries/00000/0000{n}_a.json"} for n in range(5)]}), encoding="utf-8")

    def locs(self, name):
        return re.findall("<loc>(.*?)</loc>", (self.docs / name).read_text(encoding="utf-8"))

    def test_addresses_and_dates(self):
        with contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(build_sitemap.build_sitemap(self.root, {"00001_a": "2026-11-28T07:15:05Z"}), 0)
        self.assertEqual(self.locs("sitemap.xml"),
                         [f"{SITE}/sitemap-{n}.xml" for n in ("pages", "entries", "kanji")])
        self.assertEqual(self.locs("sitemap-pages.xml"),
                         [f"{SITE}/{p}" for p in ("", "about", "lists/", "lists/basic")])
        self.assertEqual(self.locs("sitemap-kanji.xml"), [f"{SITE}/kanji/00001_teki"])
        self.assertEqual(self.locs("sitemap-entries.xml")[0], f"{SITE}/entries/00000/00000_a")
        self.assertEqual(re.findall("<lastmod>(.*?)</lastmod>", (self.docs / "sitemap-entries.xml").read_text()),
                         ["2026-11-28"])

    def test_many_entries_are_split(self):
        with contextlib.redirect_stdout(io.StringIO()):
            count, names = build_sitemap.generate_sitemap_entries(self.docs, self.index, limit=2)
        self.assertEqual((count, names), (5, [f"sitemap-entries-{n}.xml" for n in (1, 2, 3)]))
        self.assertEqual(sum(len(self.locs(n)) for n in names), 5)


if __name__ == "__main__":
    unittest.main()
