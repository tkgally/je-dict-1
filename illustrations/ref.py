"""Fetch reference photographs from Wikimedia Commons for looking at, and read their licenses.

    python3 illustrations/ref.py <out-dir> "File:Edo_Hibachi.JPG" "File:Zori.jpg" ...
    python3 illustrations/ref.py <out-dir> --search "石灯籠"        # list file names a Commons search finds

For each file it reads the file's own page, prints the author and every license named there, and
saves a 640-pixel copy of the photograph in <out-dir> (which must be outside the repository:
photographs are never committed). It prints a row ready for SOURCES.md; fill in "Used for" by hand.
A file whose page names no free license prints NO FREE LICENSE FOUND: do not use it.

Wikimedia's API refuses this cloud environment (HTTP 429), so this reads ordinary pages.
"""
import html
import os
import re
import subprocess
import sys
import time
import urllib.parse
from datetime import date

UA = "Mozilla/5.0 (X11; Linux x86_64) dictionary-illustration-reference-check"
FREE = re.compile(r"^(CC[ -]BY|CC0|GFDL|Public domain|PD|FAL|Attribution|OGL|KOGL|GODL|Copyrighted free use)", re.I)


def get(url, out=None):
    cmd = ["curl", "-sL", "--max-time", "60", "-A", UA, "-w", "%{http_code}", url, "-o", out or "-"]
    for wait in (0, 8, 20, 45):                      # Commons answers 429 in bursts: wait and try again
        time.sleep(wait)
        r = subprocess.run(cmd, capture_output=True)
        if r.stdout[-3:] != b"429":
            break
    if out:
        return r.stdout.decode()[-3:], None
    return r.stdout[-3:].decode(), r.stdout[:-3].decode("utf8", "replace")


def text(fragment):
    fragment = re.sub(r"<style.*?</style>", " ", fragment, flags=re.S)
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", fragment))).strip()


def file_info(name):
    code, page = get("https://commons.wikimedia.org/wiki/" + urllib.parse.quote(name))
    if code != "200":
        return None, None, code
    page_u = page.replace("&#95;", "_")
    lic = []
    for m in re.findall(r'licensetpl_short"[^>]*>([^<]+)<', page_u):
        m = html.unescape(m).strip()
        if m not in lic:
            lic.append(m)
    m = re.search(r'id="fileinfotpl_aut"[^>]*>.*?</td>\s*<td[^>]*>(.*?)</td>', page_u, re.S)
    author = text(m.group(1)) if m else "?"
    return author, lic, code


def main():
    out = sys.argv[1]
    if os.path.abspath(out).startswith(os.path.dirname(os.path.abspath(__file__))):
        sys.exit("out-dir must be outside the repository's illustrations/ folder")
    os.makedirs(out, exist_ok=True)
    args = sys.argv[2:]
    if args and args[0] == "--search":
        q = urllib.parse.quote(args[1])
        code, page = get(f"https://commons.wikimedia.org/w/index.php?search={q}&title=Special:MediaSearch&type=image")
        names = []
        for m in re.findall(r'href="(?:https://commons\.wikimedia\.org)?/wiki/(File:[^"?#]+)"', page):
            m = urllib.parse.unquote(m)
            if m not in names:
                names.append(m)
        print(code, len(names), "files")
        for nm in names[:int(args[2]) if len(args) > 2 else 40]:
            print(nm)
        return
    for name in args:
        name = name.replace(" ", "_")
        author, lic, code = file_info(name)
        if author is None:
            print(f"{name}: page returned {code}")
            continue
        base = name.split(":", 1)[1]
        dest = os.path.join(out, re.sub(r"[^\w.\-]", "_", base))
        if not dest.lower().endswith((".jpg", ".jpeg", ".png")):
            dest += ".jpg"
        if os.path.exists(dest) and os.path.getsize(dest) > 5000:
            c2 = "kept"
        else:
            c2, _ = get("https://commons.wikimedia.org/wiki/Special:FilePath/" + urllib.parse.quote(base) + "?width=640", dest)
            if c2 != "200" and os.path.exists(dest):
                os.remove(dest)
        free = [x for x in lic if FREE.match(x)]
        flag = "" if free else "   <-- NO FREE LICENSE FOUND"
        url = "https://commons.wikimedia.org/wiki/" + urllib.parse.quote(name, safe=":/(),")
        print(f"| ? | [{name}]({url}) | {author} | {'; '.join(lic) or '?'} | {date.today().isoformat()} | ? |{flag}  [image {c2}]")
        time.sleep(2.0)


if __name__ == "__main__":
    main()
