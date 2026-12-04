#!/usr/bin/env python3
"""Maintain the `alternate_forms` field of entries: the other ways a word is written.

Japanese words are written in more than one way in real texts, and a reader
types what the text shows. The search form (build/templates/search.js) reaches
an entry from a spelling in two ways:

  1. By rule, with no data: kana in place of kanji (ため息, けん制 for 溜息, 牽制),
     okurigana written longer or shorter (取扱い, 行なう, 入口), katakana for
     hiragana (ウサギ), 御 for お/ご, ずる for じる, 々 written out, old kanji
     shapes (龍 for 竜; build/data/kanji_shape_variants.json), a trailing particle
     (わずかに).
  2. From this field, for what no rule can know: other kanji (身体 for 体, 捜す
     for 探す), a kanji spelling of a kana headword (可成 for かなり, 綺麗 for
     きれい), variant forms (ばっかり for ばかり, ゆく for 行く), another reading
     of the same spelling (明日 read あす).

    python3 build/alternate_forms.py add 02390_karada 身体            # reading = the entry's
    python3 build/alternate_forms.py add 00119_iku ゆく --reading ゆく   # a form read differently
    python3 build/alternate_forms.py add-batch forms.json   # [{"entry_id", "form", "reading"?}, ...]
    python3 build/alternate_forms.py remove 02390_karada 身体
    python3 build/alternate_forms.py list [--ids 02390,00119]
    python3 build/alternate_forms.py check     # every form is valid and collides with no headword (CI gate)
    python3 build/alternate_forms.py stats

`add` refuses a form that is the entry's own headword or reading (nothing to
add), and one that is another entry's headword with the same reading (that is a
second entry, a question for consolidate-entries, not a spelling). It does not
change `metadata.modified`, and a change to this field alone does not send the
entry back to accuracy review (build/queue_reviews.py).
"""
import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ENTRIES = ROOT / "entries"
FIELD = "alternate_forms"
HIRAGANA = re.compile(r"^[ぁ-んーゝゞ]+$")
BAD_FORM = re.compile(r"[{}|⟦⟧\s]")
FURIGANA = re.compile(r"\{([^|{}]+)\|([^}]+)\}")


def plain(text):
    """Headword without furigana markup: '{溜|ため}{息|いき}' -> '溜息'."""
    return FURIGANA.sub(r"\1", text or "")


def to_hiragana(text):
    return "".join(chr(ord(c) - 0x60) if "ァ" <= c <= "ヶ" else c for c in text)


def entry_path(entry_id):
    num = int(entry_id[:5])
    path = ENTRIES / f"{num // 500 * 500:05d}" / f"{entry_id}.json"
    if path.exists():
        return path
    hits = list(ENTRIES.glob(f"*/{entry_id[:5]}_*.json"))
    return hits[0] if len(hits) == 1 else None


def load_all():
    """{entry_id: (path, entry)} for every entry."""
    out = {}
    for path in sorted(ENTRIES.glob("*/*.json")):
        with open(path, encoding="utf-8") as f:
            e = json.load(f)
        out[e["id"]] = (path, e)
    return out


_BLOCK = re.compile(r'^  "alternate_forms": \[\n.*?^  \],\n', re.S | re.M)
_READING = re.compile(r'^  "reading": .*,\n', re.M)


def write_entry(path, entry):
    """Write the entry, touching only the alternate_forms block of the file.

    About one entry file in thirty is not laid out exactly as json.dumps would
    (older tools), so the block is spliced into the text; the result is parsed
    and compared, and only if that fails is the whole file rewritten.
    """
    canonical = json.dumps(entry, ensure_ascii=False, indent=2) + "\n"
    try:
        raw = _BLOCK.sub("", path.read_text(encoding="utf-8"), count=1)
        if entry.get(FIELD):
            block = json.dumps({FIELD: entry[FIELD]}, ensure_ascii=False, indent=2)
            block = block[2:-2] + ",\n"       # drop the outer braces, keep the 2-space indent
            m = _READING.search(raw)
            raw = raw[:m.end()] + block + raw[m.end():]
        if json.loads(raw) == entry and list(json.loads(raw)) == list(entry):
            path.write_text(raw, encoding="utf-8")
            return
    except (AttributeError, ValueError, OSError):
        pass
    path.write_text(canonical, encoding="utf-8")


def forms_of(entry):
    """[(form, reading)] of an entry's alternate forms, reading filled in."""
    return [(a["form"], a.get("reading") or entry["reading"]) for a in entry.get(FIELD, [])]


def problem(entry, form, reading=None):
    """Why this form cannot be listed on this entry, or None."""
    if not form or BAD_FORM.search(form):
        return "empty, or contains furigana markup or spaces"
    if reading and not HIRAGANA.match(reading):
        return f"reading {reading!r} is not hiragana"
    head = plain(entry["headword"])
    same_reading = not reading or reading == entry["reading"]
    if form == head and same_reading:
        return "is the headword"
    if same_reading and to_hiragana(form) == to_hiragana(entry["reading"]) and form != head:
        return "is the reading in kana (the search form already finds it)"
    return None


def set_forms(entry, forms):
    """Put the field right after `reading`, sorted, or drop it when empty."""
    items = []
    for form, reading in sorted(set(forms)):
        item = {"form": form}
        if reading and reading != entry["reading"]:
            item["reading"] = reading
        items.append(item)
    out = {}
    for k, v in entry.items():
        if k == FIELD:
            continue
        out[k] = v
        if k == "reading" and items:
            out[FIELD] = items
    entry.clear()
    entry.update(out)


def add_form(entry, form, reading=None, headwords=None):
    """Add one form to an entry dict in place. Returns (added, reason)."""
    form = unicodedata.normalize("NFC", form.strip())
    reading = (reading or "").strip() or None
    if reading == entry["reading"]:
        reading = None
    why = problem(entry, form, reading)
    if why:
        return False, why
    key = (form, reading or entry["reading"])
    if headwords is not None:
        other = [i for i in headwords.get(key, []) if i != entry["id"]]
        if other:
            return False, f"is the headword of {other[0]} with the same reading"
    current = forms_of(entry)
    if key in current:
        return False, "already listed"
    set_forms(entry, current + [key])
    return True, ""


def headword_map(entries):
    """{(plain headword, reading): [entry ids]}."""
    out = {}
    for eid, (_p, e) in entries.items():
        out.setdefault((plain(e["headword"]), e["reading"]), []).append(eid)
    return out


def add_many(items, entries=None, write=True):
    """items: [{"entry_id", "form", "reading"?}]. Returns (added, skipped) lists."""
    entries = entries or load_all()
    heads = headword_map(entries)
    added, skipped, touched = [], [], set()
    for it in items:
        eid = it.get("entry_id", "")
        if eid not in entries:
            hits = [i for i in entries if i[:5] == eid[:5]] if eid[:5].isdigit() else []
            if len(hits) != 1:
                skipped.append((eid, it.get("form", ""), "no such entry"))
                continue
            eid = hits[0]
        ok, why = add_form(entries[eid][1], it.get("form", ""), it.get("reading"), heads)
        if ok:
            added.append((eid, it["form"]))
            touched.add(eid)
        else:
            skipped.append((eid, it.get("form", ""), why))
    if write:
        for eid in sorted(touched):
            write_entry(*entries[eid])
    return added, skipped


def check(entries=None):
    """Problems across the whole dictionary (the CI gate)."""
    entries = entries or load_all()
    heads = headword_map(entries)
    out = []
    for eid, (_p, e) in entries.items():
        seen = set()
        for a in e.get(FIELD, []):
            form, reading = a.get("form", ""), a.get("reading")
            why = problem(e, form, reading)
            if reading == e["reading"]:
                why = why or "reading repeats the entry's reading (leave it out)"
            key = (form, reading or e["reading"])
            if key in seen:
                why = why or "listed twice"
            seen.add(key)
            other = [i for i in heads.get(key, []) if i != eid]
            if other:
                why = why or f"is the headword of {other[0]} with the same reading"
            if why:
                out.append(f"{eid}: alternate form {form!r} {why}")
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("entry_id")
    p.add_argument("form")
    p.add_argument("--reading")
    p = sub.add_parser("add-batch")
    p.add_argument("file")
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("remove")
    p.add_argument("entry_id")
    p.add_argument("form")
    p = sub.add_parser("list")
    p.add_argument("--ids")
    sub.add_parser("check")
    sub.add_parser("stats")
    args = ap.parse_args()

    if args.cmd in ("add", "add-batch"):
        items = ([{"entry_id": args.entry_id, "form": args.form, "reading": args.reading}]
                 if args.cmd == "add" else json.loads(Path(args.file).read_text(encoding="utf-8")))
        added, skipped = add_many(items, write=not getattr(args, "dry_run", False))
        for eid, form in added:
            print(f"  + {eid}  {form}")
        for eid, form, why in skipped:
            print(f"  - {eid}  {form}: {why}")
        print(f"added {len(added)}, skipped {len(skipped)}")
        return 0 if added or not skipped or args.cmd == "add-batch" else 1
    entries = load_all()
    if args.cmd == "remove":
        hits = [i for i in entries if i == args.entry_id or i[:5] == args.entry_id[:5]]
        if len(hits) != 1:
            raise SystemExit(f"no such entry: {args.entry_id}")
        path, e = entries[hits[0]]
        keep = [(f, r) for f, r in forms_of(e) if f != args.form]
        if len(keep) == len(forms_of(e)):
            raise SystemExit(f"{hits[0]} does not list {args.form}")
        set_forms(e, keep)
        write_entry(path, e)
        print(f"removed {args.form} from {hits[0]}")
        return 0
    if args.cmd == "list":
        want = {i.strip()[:5] for i in args.ids.split(",")} if args.ids else None
        for eid, (_p, e) in entries.items():
            if e.get(FIELD) and (not want or eid[:5] in want):
                forms = ", ".join(f if r == e["reading"] else f"{f} ({r})" for f, r in forms_of(e))
                print(f"{eid}  {plain(e['headword'])}: {forms}")
        return 0
    if args.cmd == "check":
        problems = check(entries)
        for line in problems:
            print(line)
        n = sum(len(e.get(FIELD, [])) for _p, e in entries.values())
        print(f"alternate forms: {n} on {sum(1 for _p, e in entries.values() if e.get(FIELD))} entries, "
              f"{len(problems)} problem(s)")
        return 1 if problems else 0
    if args.cmd == "stats":
        n = sum(len(e.get(FIELD, [])) for _p, e in entries.values())
        print(json.dumps({"entries": len(entries),
                          "entries_with_alternate_forms": sum(1 for _p, e in entries.values() if e.get(FIELD)),
                          "alternate_forms": n}))
        return 0


if __name__ == "__main__":
    sys.exit(main())
