#!/usr/bin/env python3
"""Maintain the `alternate_forms` field of entries: the other ways a word is written.

Japanese words are written in more than one way in real texts. An entry lists
the other spellings and forms of its word here, and they do two jobs:

  * The entry page shows them in an "Also written" line under the reading
    (build/entry_renderer.py), unless a form is marked `search_only`.
  * The search form (build/templates/search.js) finds the entry from any of
    them. It also finds many spellings by rule, with no data: kana in place of
    kanji (ため息 for 溜息), okurigana written longer or shorter (取扱い, 行なう),
    katakana for hiragana, 御 for お/ご, old kanji shapes (龍 for 竜), a trailing
    particle.

List what a reader really meets: other kanji (身体 for 体, 捜す for 探す), a kanji
spelling of a kana headword (綺麗 for きれい), a common mixed or okurigana
spelling even though the search rule finds it (子ども for 子供, 行なう for 行う),
variant forms (ばっかり for ばかり, ゆく for 行く), another reading of the same
spelling (明日 read あす). Mark `search_only` what should be found but not
taught: rare, obsolete or nonstandard spellings (迚も for とても, 営養 for 栄養).
Do not list the plain kana reading or an old kanji shape (both are found by
rule, and the page already shows the reading).

    python3 build/alternate_forms.py add 02390_karada 身体            # reading = the entry's
    python3 build/alternate_forms.py add 00119_iku ゆく --reading ゆく   # a form read differently
    python3 build/alternate_forms.py add 00593 迚も --search-only       # found, not shown
    python3 build/alternate_forms.py hide 00593 迚も | show 00593 迚も   # change the mark
    python3 build/alternate_forms.py add-batch forms.json   # [{"entry_id", "form", "reading"?, "search_only"?}, ...]
    python3 build/alternate_forms.py remove 02390_karada 身体
    python3 build/alternate_forms.py list [--ids 02390,00119]
    python3 build/alternate_forms.py sweep next [--n 300] | record --through <id> --added <n> | status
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
SWEEP = ROOT / "polishing" / "tasks" / "alternate-forms" / "progress.json"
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


def hidden_of(entry):
    """{(form, reading)} of the forms marked search_only (found by search, not shown)."""
    return {(a["form"], a.get("reading") or entry["reading"])
            for a in entry.get(FIELD, []) if a.get("search_only")}


def shown_forms(entry):
    """[(form, reading)] of the forms the entry page shows in its "also written" line."""
    hidden = hidden_of(entry)
    return [k for k in forms_of(entry) if k not in hidden]


def set_forms(entry, forms, hidden=None):
    """Put the field right after `reading`, sorted, or drop it when empty.

    `hidden` is the set of (form, reading) to mark search_only; by default the
    marks the entry already carries are kept.
    """
    hidden = hidden_of(entry) if hidden is None else hidden
    items = []
    for form, reading in sorted(set(forms)):
        item = {"form": form}
        if reading and reading != entry["reading"]:
            item["reading"] = reading
        if (form, reading or entry["reading"]) in hidden:
            item["search_only"] = True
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


def add_form(entry, form, reading=None, headwords=None, search_only=None):
    """Add one form to an entry dict in place. Returns (added, reason).

    search_only True or False also sets the mark on a form already listed
    (that counts as a change); None leaves a listed form's mark alone and adds
    a new form as shown.
    """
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
    hidden = hidden_of(entry)
    if key in current:
        if search_only is None or (key in hidden) == bool(search_only):
            return False, "already listed"
    if search_only:
        hidden.add(key)
    elif search_only is False:
        hidden.discard(key)
    set_forms(entry, current + [key], hidden)
    return True, ""


def headword_map(entries):
    """{(plain headword, reading): [entry ids]}."""
    out = {}
    for eid, (_p, e) in entries.items():
        out.setdefault((plain(e["headword"]), e["reading"]), []).append(eid)
    return out


def add_many(items, entries=None, write=True):
    """items: [{"entry_id", "form", "reading"?, "search_only"?}]. Returns (added, skipped) lists."""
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
        ok, why = add_form(entries[eid][1], it.get("form", ""), it.get("reading"), heads,
                           it.get("search_only"))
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


# ---------------------------------------------------------------- the sweep
# Every entry is read once for the ways its word is written (the polish mode's
# second job, prompts/comprehensive_polish.md "Spellings sweep"). The cursor is
# the next entry number; entries created after the sweep passed their number
# got their spellings when they were written (prompts/newentries.md).

def load_sweep():
    if SWEEP.exists():
        return json.loads(SWEEP.read_text(encoding="utf-8"))
    return {"next": 0, "entries_read": 0, "forms_added": 0, "cycles": 0, "finished": None}


def sweep_block(entries, start, n):
    """The next n entries at or after number `start`, as rows for the reader."""
    rows = []
    for eid in sorted(entries):
        if int(eid[:5]) < start:
            continue
        e = entries[eid][1]
        hidden = hidden_of(e)
        rows.append({
            "id": eid, "headword": plain(e["headword"]), "reading": e["reading"],
            "pos": e.get("part_of_speech", ""), "gloss": e.get("gloss", ""),
            "listed": [f if r == e["reading"] else f"{f}({r})" for f, r in forms_of(e)
                       if (f, r) not in hidden],
            "search_only": [f if r == e["reading"] else f"{f}({r})" for f, r in sorted(hidden)],
        })
        if len(rows) >= n:
            break
    return rows


def cmd_sweep(args):
    state = load_sweep()
    entries = load_all()
    last = max(int(i[:5]) for i in entries)
    if args.action == "status":
        left = sum(1 for i in entries if int(i[:5]) >= state["next"])
        print(json.dumps({**state, "entries_left": left, "entries": len(entries)}, ensure_ascii=False))
        return 0
    if args.action == "next":
        rows = sweep_block(entries, state["next"], args.n)
        if not rows:
            print("sweep complete: every entry has been read for its spellings")
            return 0
        if args.json:
            print(json.dumps(rows, ensure_ascii=False, indent=1))
            return 0
        for r in rows:
            extra = ""
            if r["listed"]:
                extra += "  [listed: " + ", ".join(r["listed"]) + "]"
            if r["search_only"]:
                extra += "  [search only: " + ", ".join(r["search_only"]) + "]"
            print(f'{r["id"][:5]}\t{r["headword"]}\t{r["reading"]}\t{r["pos"]}\t{r["gloss"]}{extra}')
        print(f'# {len(rows)} entries, {rows[0]["id"][:5]} to {rows[-1]["id"][:5]}; '
              f'record with: sweep record --through {rows[-1]["id"][:5]} --added <n>')
        return 0
    if args.action == "record":
        if args.through is None:
            raise SystemExit("sweep record needs --through <last entry number read>")
        through = int(str(args.through)[:5])
        if through < state["next"]:
            raise SystemExit(f"--through {through:05d} is before the cursor ({state['next']:05d})")
        read = sum(1 for i in entries if state["next"] <= int(i[:5]) <= through)
        state["next"] = through + 1
        state["entries_read"] += read
        state["forms_added"] += args.added
        state["cycles"] += 1
        if through >= last and not state.get("finished"):
            import datetime
            state["finished"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%d")
        SWEEP.parent.mkdir(parents=True, exist_ok=True)
        SWEEP.write_text(json.dumps(state, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
        left = sum(1 for i in entries if int(i[:5]) >= state["next"])
        print(f"spellings sweep: read {read} entries through {through:05d}, {args.added} forms added; "
              f"{left} of {len(entries)} entries left")
        return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("entry_id")
    p.add_argument("form")
    p.add_argument("--reading")
    p.add_argument("--search-only", action="store_true",
                   help="found by the search form but not shown on the entry page")
    p = sub.add_parser("add-batch")
    p.add_argument("file")
    p.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("remove")
    p.add_argument("entry_id")
    p.add_argument("form")
    p = sub.add_parser("list")
    p.add_argument("--ids")
    for name in ("hide", "show"):
        p = sub.add_parser(name, help="mark a listed form search-only, or shown on the page again")
        p.add_argument("entry_id")
        p.add_argument("form")
    p = sub.add_parser("sweep", help="the one-time read of every entry for its spellings")
    p.add_argument("action", choices=["next", "record", "status"])
    p.add_argument("--n", type=int, default=300)
    p.add_argument("--json", action="store_true")
    p.add_argument("--through")
    p.add_argument("--added", type=int, default=0)
    sub.add_parser("check")
    sub.add_parser("stats")
    args = ap.parse_args()

    if args.cmd == "sweep":
        return cmd_sweep(args)

    if args.cmd in ("add", "add-batch"):
        items = ([{"entry_id": args.entry_id, "form": args.form, "reading": args.reading,
                   "search_only": True if args.search_only else None}]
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
    if args.cmd in ("hide", "show"):
        hits = [i for i in entries if i == args.entry_id or i[:5] == args.entry_id[:5]]
        if len(hits) != 1:
            raise SystemExit(f"no such entry: {args.entry_id}")
        path, e = entries[hits[0]]
        keys = [k for k in forms_of(e) if k[0] == args.form]
        if not keys:
            raise SystemExit(f"{hits[0]} does not list {args.form}")
        hidden = hidden_of(e)
        hidden = hidden | set(keys) if args.cmd == "hide" else hidden - set(keys)
        set_forms(e, forms_of(e), hidden)
        write_entry(path, e)
        print(f"{args.form} on {hits[0]}: {'search only' if args.cmd == 'hide' else 'shown'}")
        return 0
    if args.cmd == "list":
        want = {i.strip()[:5] for i in args.ids.split(",")} if args.ids else None
        for eid, (_p, e) in entries.items():
            if e.get(FIELD) and (not want or eid[:5] in want):
                hidden = hidden_of(e)
                forms = ", ".join((f if r == e["reading"] else f"{f} ({r})")
                                  + (" [search only]" if (f, r) in hidden else "") for f, r in forms_of(e))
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
                          "alternate_forms": n,
                          "shown_on_page": sum(len(shown_forms(e)) for _p, e in entries.values()),
                          "sweep": load_sweep()}, ensure_ascii=False))
        return 0


if __name__ == "__main__":
    sys.exit(main())
