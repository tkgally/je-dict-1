#!/usr/bin/env python3
"""
Build script for generating sitemap.xml and robots.txt for the dictionary website.

Generates:
- robots.txt - crawler directives
- sitemap.xml - sitemap index pointing to sub-sitemaps
- sitemap-pages.xml - main navigation pages
- sitemap-entries.xml - all dictionary entry pages (sitemap-entries-1.xml, -2, ... once there
  are more than MAX_URLS: the sitemap format allows 50,000 addresses in a file)
- sitemap-kanji.xml - kanji index pages

Runs at the end of every site build, so the sitemap is as new as the site. Addresses are written as
Cloudflare serves them (x.html is redirected to x, and index.html to its folder), and <lastmod> is given
only where the real date is known: an entry's metadata.modified.
"""

import json
import os
from pathlib import Path
from datetime import datetime, timezone, timedelta
from typing import Optional

# Japan Standard Time (UTC+9)
JST = timezone(timedelta(hours=9))

# Site configuration
SITE_URL = "https://www.tkgje.jp"

# Most addresses put in one sitemap file (the format allows 50,000)
MAX_URLS = 45000

# Main pages to include (excluding curator/utility pages: random, pending, curator)
MAIN_PAGES = [
    ("index.html", 1.0, "daily"),           # Homepage
    ("browse.html", 0.7, "weekly"),         # All entries by kana row (linked from Lists)
    ("about.html", 0.9, "monthly"),         # About page
    ("kanji.html", 0.8, "weekly"),          # Kanji index
    ("recent.html", 0.6, "daily"),          # Recently added/revised entries
    ("lists/index.html", 0.8, "weekly"),    # Study lists
    ("lists/basic.html", 0.8, "weekly"),
    ("lists/core.html", 0.8, "weekly"),
    ("lists/illustrated.html", 0.8, "weekly"),   # Entries with illustrations
    ("articles/index.html", 0.8, "weekly"), # Article index
]

# Generated page groups (glob relative to docs/; index.html files are already listed above)
GLOB_PAGES = [
    ("articles/*.html", 0.8, "monthly"),
    ("browse/*.html", 0.7, "weekly"),
]


def get_current_date() -> str:
    """Get current date in W3C format (YYYY-MM-DD)."""
    return datetime.now(JST).strftime("%Y-%m-%d")


def page_url(page: str) -> str:
    """The address at which Cloudflare serves docs/<page> without a redirect."""
    address = page.removesuffix(".html")
    if address == "index" or address.endswith("/index"):
        address = address.removesuffix("index")
    return f"{SITE_URL}/{address}"


def generate_robots_txt(docs_dir: Path) -> None:
    """Generate robots.txt file."""
    content = f"""User-agent: *
Allow: /

Sitemap: {SITE_URL}/sitemap.xml
"""
    robots_path = docs_dir / "robots.txt"
    with open(robots_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Generated: {robots_path}")


def generate_sitemap_xml_header() -> str:
    """Generate XML header for sitemap files."""
    return '<?xml version="1.0" encoding="UTF-8"?>\n'


def generate_urlset_open() -> str:
    """Generate opening urlset tag with namespace."""
    return '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'


def generate_urlset_close() -> str:
    """Generate closing urlset tag."""
    return '</urlset>\n'


def generate_url_entry(loc: str, lastmod: Optional[str], changefreq: str, priority: float) -> str:
    """Generate a single URL entry for a sitemap."""
    lastmod_line = f"    <lastmod>{lastmod}</lastmod>\n" if lastmod else ""
    return f"""  <url>
    <loc>{loc}</loc>
{lastmod_line}    <changefreq>{changefreq}</changefreq>
    <priority>{priority:.1f}</priority>
  </url>
"""


def generate_sitemap_index(docs_dir: Path, sitemaps: list) -> None:
    """Generate the main sitemap index file."""
    lastmod = get_current_date()

    content = generate_sitemap_xml_header()
    content += '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'

    for sitemap_name in sitemaps:
        content += f"""  <sitemap>
    <loc>{SITE_URL}/{sitemap_name}</loc>
    <lastmod>{lastmod}</lastmod>
  </sitemap>
"""

    content += '</sitemapindex>\n'

    sitemap_path = docs_dir / "sitemap.xml"
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Generated: {sitemap_path}")


def generate_sitemap_pages(docs_dir: Path) -> int:
    """Generate sitemap for main navigation pages."""
    content = generate_sitemap_xml_header()
    content += generate_urlset_open()

    count = 0
    for page, priority, changefreq in MAIN_PAGES:
        page_path = docs_dir / page
        if page_path.exists():
            loc = page_url(page)
            content += generate_url_entry(loc, None, changefreq, priority)
            count += 1

    for pattern, priority, changefreq in GLOB_PAGES:
        for page_path in sorted(docs_dir.glob(pattern)):
            if page_path.name == "index.html":
                continue
            loc = page_url(page_path.relative_to(docs_dir).as_posix())
            content += generate_url_entry(loc, None, changefreq, priority)
            count += 1

    content += generate_urlset_close()

    sitemap_path = docs_dir / "sitemap-pages.xml"
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Generated: {sitemap_path} ({count} URLs)")
    return count


def generate_sitemap_entries(docs_dir: Path, entries_index_path: Path,
                             modified: Optional[dict] = None, limit: int = MAX_URLS) -> tuple:
    """Generate the sitemap file(s) for all dictionary entry pages.

    `modified` maps an entry ID to its metadata.modified. Returns (number of URLs, file names).
    """
    modified = modified or {}

    # Load entries index
    with open(entries_index_path, "r", encoding="utf-8") as f:
        index_data = json.load(f)

    # "entries/01500/01572_a.json" -> "entries/01500/01572_a.html"
    entries = [e for e in index_data.get("entries", []) if e.get("path")]
    parts = [entries[i:i + limit] for i in range(0, len(entries), limit)] or [[]]
    names = []
    for number, part in enumerate(parts, 1):
        name = "sitemap-entries.xml" if len(parts) == 1 else f"sitemap-entries-{number}.xml"
        content = generate_sitemap_xml_header() + generate_urlset_open()
        content += "".join(
            generate_url_entry(page_url(e["path"].replace(".json", ".html")),
                               (modified.get(e["id"]) or "")[:10] or None, "monthly", 0.7)
            for e in part)
        content += generate_urlset_close()
        with open(docs_dir / name, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  Generated: {docs_dir / name} ({len(part)} URLs)")
        names.append(name)
    return len(entries), names


def generate_sitemap_kanji(docs_dir: Path) -> int:
    """Generate sitemap for kanji index pages."""
    kanji_dir = docs_dir / "kanji"
    if not kanji_dir.exists():
        print(f"  WARNING: Kanji directory not found: {kanji_dir}")
        return 0

    content = generate_sitemap_xml_header()
    content += generate_urlset_open()

    count = 0
    for html_file in sorted(kanji_dir.glob("*.html")):
        loc = page_url(f"kanji/{html_file.name}")
        content += generate_url_entry(loc, None, "monthly", 0.6)
        count += 1

    content += generate_urlset_close()

    sitemap_path = docs_dir / "sitemap-kanji.xml"
    with open(sitemap_path, "w", encoding="utf-8") as f:
        f.write(content)
    print(f"  Generated: {sitemap_path} ({count} URLs)")
    return count


def build_sitemap(project_root: Path, modified: Optional[dict] = None) -> int:
    """
    Main function to build all sitemap files.

    Args:
        project_root: Path to the project root directory
        modified: entry ID -> metadata.modified, for <lastmod>; without it entries have none

    Returns:
        0 on success, 1 on failure
    """
    docs_dir = project_root / "docs"
    entries_index_path = project_root / "entries_index.json"

    if not docs_dir.exists():
        print(f"ERROR: docs directory not found: {docs_dir}")
        return 1

    if not entries_index_path.exists():
        print(f"ERROR: entries_index.json not found: {entries_index_path}")
        return 1

    print("\n[Sitemap] Generating sitemap and robots.txt files...")

    # Generate robots.txt
    generate_robots_txt(docs_dir)

    # Generate sub-sitemaps
    pages_count = generate_sitemap_pages(docs_dir)
    entries_count, entry_sitemaps = generate_sitemap_entries(docs_dir, entries_index_path, modified)
    kanji_count = generate_sitemap_kanji(docs_dir)

    # Generate sitemap index
    sitemaps = ["sitemap-pages.xml", *entry_sitemaps, "sitemap-kanji.xml"]
    generate_sitemap_index(docs_dir, sitemaps)

    # Summary
    total_urls = pages_count + entries_count + kanji_count
    print(f"  Total URLs in sitemap: {total_urls}")

    return 0


def main():
    """Main entry point when run as standalone script."""
    import sys
    script_dir = Path(__file__).parent
    project_root = script_dir.parent

    sys.exit(build_sitemap(project_root))


if __name__ == "__main__":
    main()
