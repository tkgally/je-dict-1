#!/usr/bin/env python3
"""Triage the lookup reports sent by ezFurigana (https://www.ezfurigana.com/).

ezFurigana adds furigana to texts its users paste in and links the words to
this dictionary's entries (with Tom's permission, since mid-2026). Its owner
sends Tom a TSV of the words his users met that the dictionary could not
serve, one row per surface form and reading:

    surface  reading  category  tkgje_existing_spelling  lookups  first_seen_utc  last_seen_utc

with category one of "not in TKGJE", "TKGJE has another kanji spelling",
"TKGJE has kana form only", "TKGJE has this word with another reading" and
"grammar expression/particle". These are words real learners met in real
texts: a demand signal, not a word list to copy. Every row is vetted one by
one against the find-candidates gates (G1–G7) like any other proposal, and
only the survivors go to candidate_words.json (prompts/newcandidates.md,
stream 3).

    python3 build/ezfurigana_lookups.py ingest <file.tsv>      # file it under external/ezfurigana/received/
    python3 build/ezfurigana_lookups.py pending [--n 100] [--category not-in] > /tmp/ez.json
    python3 build/ezfurigana_lookups.py record /tmp/ez_verdicts.json
    python3 build/ezfurigana_lookups.py stats
    python3 build/ezfurigana_lookups.py variants > /tmp/variants.tsv   # surface → existing entry
    python3 build/ezfurigana_lookups.py queue --n 40    # queued ezFurigana candidates, most looked-up first
    python3 build/ezfurigana_lookups.py spellings       # alternate-spelling rows still to vet
    python3 build/ezfurigana_lookups.py variants --store   # make every accepted variant findable by search

A second kind of file lists spellings ezFurigana matched to an existing entry
(surface, reading, entry_id, entry_headword, relation). Those rows are never
candidates. `spellings` serves the ones without a verdict, each marked with
whether the search form already finds its entry from that spelling; each gets
the verdict `variant` (it is this entry's word) or `rejected`.

Whenever a `variant` verdict is recorded, for either kind of row, the spelling
is made findable: if the search form does not already reach the entry from it
(build/search_probe.py), it is added to the entry's `alternate_forms`
(build/alternate_forms.py). A reading that differs from the entry's (明日 read
あす) is stored the same way.

`pending` reads every file in received/, keeps for each (surface, reading)
the row with the latest last_seen_utc, and drops rows already decided in
external/ezfurigana/ledger.jsonl and rows whose surface and reading are now an
entry or a candidate. It ranks the rest by lookups and annotates each with
the entries that share its surface or reading (`same_surface`,
`same_reading`), so a variant spelling or an inflected form is easy to see.

`record` takes [{surface, reading, verdict, reason, entry_id?, word?}], with
verdict one of:

  added      a candidate was added (word/reading if they differ from the row)
  exists     the word has an entry the row's form should reach (an inflected
             or bare-stem form, an affix use); entry_id names it
  variant    another spelling or reading of an existing entry; entry_id
  queued     already in candidate_words.json
  rejected   fails a gate (reason says which: proper noun of no weight,
             affix, archaic, too technical, free phrase, …)

A decided row is not served again. A rejected word that keeps being looked up
can be reconsidered with `pending --include-decided`.
"""
import argparse
import csv
import json
import re
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

import brainstorm_candidates as bc  # noqa: E402
from brainstorm_candidates import bare, load_entries, load_json, plain  # noqa: E402

BASE = ROOT / "external" / "ezfurigana"
RECEIVED = BASE / "received"
LEDGER = BASE / "ledger.jsonl"

COLUMNS = ["surface", "reading", "category", "tkgje_existing_spelling", "lookups",
           "first_seen_utc", "last_seen_utc"]
CATEGORIES = {
    "not-in": "not in TKGJE",
    "kanji-spelling": "TKGJE has another kanji spelling",
    "kana-only": "TKGJE has kana form only",
    "reading": "TKGJE has this word with another reading",
    "grammar": "grammar expression/particle",
}
VERDICTS = {"added", "exists", "variant", "queued", "rejected"}
# Every candidate this stream adds carries this in its notes (pipeline/routine_next.py counts it)
MARK = "ezfurigana: looked up"
LOOKED_UP = re.compile(MARK + r" (\d+)")


def now():
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


SPELLING_COLUMNS = ["surface", "reading", "entry_id", "entry_headword", "relation"]
SPELLING_CATEGORY = "alternate spelling"


def read_tsv(path):
    """Rows of one received file, in the layout of the first report.

    Three layouts have arrived so far, told apart by their header:
      - the first report: COLUMNS above;
      - a missing-words list (2026-12): surface, reading, count, first_seen_utc,
        last_seen_utc. `count` is the lookups, and every row is "not in TKGJE";
      - an alternate-spellings list (2026-12): SPELLING_COLUMNS. These rows name an
        existing entry, so they are not candidates: each gets kind "spelling" and
        is worked by the `spellings` command, never served by `pending`.
    """
    with open(path, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    if not rows:
        return []
    header = set(rows[0])
    if not set(SPELLING_COLUMNS) - header:
        kind = "spelling"
    elif not {"surface", "reading"} - header and header & {"lookups", "count"}:
        kind = "lookup"
    else:
        raise ValueError(f"{path}: unknown layout; columns {sorted(header)}")
    for r in rows:
        r["kind"] = kind
        r["surface"] = (r["surface"] or "").strip()
        r["reading"] = (r["reading"] or "").strip()
        if kind == "spelling":
            r["category"] = SPELLING_CATEGORY
            r["entry_id"] = (r["entry_id"] or "").strip()
        else:
            r["category"] = (r.get("category") or "").strip() or CATEGORIES["not-in"]
            r.setdefault("tkgje_existing_spelling", "")
        try:
            r["lookups"] = int(r.get("lookups") or r.get("count") or 0)
        except ValueError:
            r["lookups"] = 0
    return [r for r in rows if r["surface"]]


def received_rows(received=RECEIVED, kind="lookup"):
    """Every received row of one kind, one per (surface, reading): the most recently seen.

    kind "lookup": words the dictionary could not serve (the candidate stream).
    kind "spelling": spellings ezFurigana matched to an existing entry.
    kind None: both (a lookup row wins a shared key).
    """
    best = {}
    for path in sorted(received.glob("*.tsv")):
        for r in read_tsv(path):
            if kind and r["kind"] != kind:
                continue
            k = (r["surface"], r["reading"])
            r["file"] = path.name
            old = best.get(k)
            if old and old["kind"] == "lookup" and r["kind"] == "spelling":
                continue
            if (not old or old["kind"] != r["kind"]
                    or (r.get("last_seen_utc") or "") >= (old.get("last_seen_utc") or "")):
                best[k] = r
    return best


def load_ledger(ledger=LEDGER):
    out = {}
    if ledger.exists():
        for line in ledger.read_text(encoding="utf-8").splitlines():
            if line.strip():
                r = json.loads(line)
                out[(r.get("surface"), r.get("reading"))] = r
    return out


# --------------------------------------------------------------------------- ingest
def cmd_ingest(args):
    src = Path(args.file)
    rows = read_tsv(src)
    RECEIVED.mkdir(parents=True, exist_ok=True)
    day = args.date or datetime.now(timezone.utc).date().isoformat()
    name = re.sub(r"[^A-Za-z0-9_.-]+", "_", src.stem).strip("_") or "lookups"
    dest = RECEIVED / f"{day}_{name}.tsv"
    if dest.exists() and dest.read_bytes() != src.read_bytes():
        raise SystemExit(f"{dest} exists with other content; pass --date")
    shutil.copyfile(src, dest)
    cats = {}
    for r in rows:
        cats[r["category"]] = cats.get(r["category"], 0) + 1
    print(f"filed {len(rows)} rows as {dest.relative_to(ROOT)}")
    print(json.dumps(cats, ensure_ascii=False))
    return 0


# --------------------------------------------------------------------------- pending
def alternate_form_keys():
    """{(form, reading)} of every entry's alternate_forms."""
    import alternate_forms as af
    out = set()
    for _p, e in af.load_all().values():
        out.update(af.forms_of(e))
    return out


def pending(include_decided=False, category=None, received=RECEIVED, ledger=LEDGER):
    entries = load_entries()
    exact, by_word, by_reading = set(), {}, {}
    for e in entries:
        for w in {e["headword"], bare(e["headword"])}:
            exact.add((w, e["reading"]))
            by_word.setdefault(w, []).append(e)
        by_reading.setdefault(e["reading"], []).append(e)
    exact |= alternate_form_keys()      # a spelling an entry already lists is served
    cands = {(plain(c.get("word", "")), c.get("reading", "")): c.get("id")
             for c in load_json(bc.CANDIDATES, {}).get("candidates", [])}
    decided = load_ledger(ledger)
    want = CATEGORIES.get(category, category)
    counts = {"rows": 0, "decided_before": 0, "entry_now": 0, "candidate_now": 0, "pending": 0}
    out = []
    for (s, r), row in received_rows(received).items():
        if want and row["category"] != want:
            continue
        counts["rows"] += 1
        if (s, r) in decided and not include_decided:
            counts["decided_before"] += 1
            continue
        if (s, r) in exact:
            counts["entry_now"] += 1
            continue
        if (s, r) in cands:
            counts["candidate_now"] += 1
            continue
        item = {"surface": s, "reading": r, "category": row["category"],
                "existing": row.get("tkgje_existing_spelling", ""), "lookups": row["lookups"]}
        same_s = [f'{e["id"]} {e["headword"]}({e["reading"]})' for e in by_word.get(s, [])]
        same_r = [f'{e["id"]} {e["headword"]}' for e in by_reading.get(r, [])]
        if same_s:
            item["same_surface"] = same_s[:4]
        if same_r:
            item["same_reading"] = same_r[:6]
        if (s, r) in decided:
            item["decided_before"] = decided[(s, r)].get("verdict")
        out.append(item)
    counts["pending"] = len(out)
    out.sort(key=lambda x: (-x["lookups"], x["reading"], x["surface"]))
    return out, counts


def cmd_pending(args):
    out, counts = pending(args.include_decided, args.category)
    if args.n:
        out = out[:args.n]
    print(json.dumps(out, ensure_ascii=False, indent=1))
    print(json.dumps(counts, ensure_ascii=False), file=sys.stderr)
    return 0


def pending_count():
    """Rows still waiting for a verdict (for pipeline/routine_next.py): lookups and
    alternate spellings together."""
    if not RECEIVED.exists() or not any(RECEIVED.glob("*.tsv")):
        return 0
    return len(pending()[0]) + len(pending_spellings(probe=False))


# --------------------------------------------------------------------------- spellings
def pending_spellings(probe=True, received=RECEIVED, ledger=LEDGER):
    """Alternate-spelling rows without a verdict, each with its entry's headword
    and gloss and, when Node is there to run the search form, whether the search
    already reaches the entry from this spelling (`reached`)."""
    decided = load_ledger(ledger)
    by_id = {e["id"][:5]: e for e in load_entries()}
    out = []
    for (s, r), row in received_rows(received, kind="spelling").items():
        if (s, r) in decided:
            continue
        e = by_id.get(row["entry_id"][:5])
        out.append({"surface": s, "reading": r, "entry_id": e["id"] if e else row["entry_id"],
                    "entry": f'{e["headword"]}({e["reading"]}): {e.get("gloss", "")}' if e else "NO SUCH ENTRY",
                    "relation": row.get("relation", "")})
    if probe and out:
        import search_probe
        if search_probe.available():
            results = search_probe.run([{"query": x["surface"], "expect": x["entry_id"]} for x in out])
            for x, res in zip(out, results):
                x["reached"] = search_probe.reached(res)
    return out


def cmd_spellings(args):
    out = pending_spellings()
    print(json.dumps(out[:args.n or None], ensure_ascii=False, indent=1))
    print(json.dumps({"pending_spellings": len(out),
                      "already_reached": sum(1 for x in out if x.get("reached"))}), file=sys.stderr)
    return 0


def store_variants(pairs):
    """Make each accepted spelling findable. pairs: [(surface, reading, entry_id)].

    A spelling the search form already reaches (by rule, or because it is the
    headword) needs nothing; the rest go into the entry's alternate_forms. A
    reading that differs from the entry's is tested and stored too. Without
    Node nothing can be tested, so every spelling is offered to
    alternate_forms.add_many, which itself skips a headword or a plain reading.
    """
    import alternate_forms as af
    import search_probe
    entries = af.load_all()
    by_num = {i[:5]: i for i in entries}
    todo = []
    for s, r, eid in pairs:
        eid = by_num.get((eid or "")[:5])
        if eid:
            e = entries[eid][1]
            todo.append({"entry_id": eid, "form": s, "reading": r if r and r != e["reading"] else None})
    items = todo
    if todo and search_probe.available():
        probes = []
        for t in todo:
            probes.append({"query": t["form"], "expect": t["entry_id"]})
            probes.append({"query": t["reading"] or t["form"], "expect": t["entry_id"]})
        res = search_probe.run(probes, [e for _p, e in entries.values()])
        items = [t for i, t in enumerate(todo)
                 if not (search_probe.reached(res[2 * i]) and search_probe.reached(res[2 * i + 1]))]
    added, skipped = af.add_many(items, entries)
    return {"variants": len(todo), "already_found_by_search": len(todo) - len(items),
            "added_to_alternate_forms": len(added),
            "not_added": [f"{eid} {form}: {why}" for eid, form, why in skipped]}


# --------------------------------------------------------------------------- record
def cmd_record(args):
    record(load_json(args.verdicts, []))
    return 0


def record(verdicts, received=RECEIVED, ledger=LEDGER, store=True):
    rows = received_rows(received, kind=None)
    bad = [v for v in verdicts if v.get("verdict") not in VERDICTS or not v.get("surface")]
    if bad:
        raise SystemExit(f"bad verdicts (need surface and one of {sorted(VERDICTS)}): {bad[:3]}")
    ledger.parent.mkdir(parents=True, exist_ok=True)
    ts = now()
    with open(ledger, "a", encoding="utf-8") as f:
        for v in verdicts:
            row = rows.get((v["surface"], v.get("reading", "")), {})
            rec = {"ts": ts, "surface": v["surface"], "reading": v.get("reading", ""),
                   "category": row.get("category", ""), "lookups": row.get("lookups"),
                   "verdict": v["verdict"], "reason": v.get("reason", "")}
            for k in ("entry_id", "word", "word_reading"):
                if v.get(k):
                    rec[k] = v[k]
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    tally = {}
    for v in verdicts:
        tally[v["verdict"]] = tally.get(v["verdict"], 0) + 1
    print(f"recorded {len(verdicts)} verdicts: {json.dumps(tally)}")
    variants = [(v["surface"], v.get("reading", ""), v["entry_id"]) for v in verdicts
                if v["verdict"] == "variant" and v.get("entry_id")]
    if store and variants:
        print("spellings made findable: " + json.dumps(store_variants(variants), ensure_ascii=False))


# --------------------------------------------------------------------------- stats / variants
def cmd_stats(args):
    rows = received_rows(kind=None)
    led = load_ledger()
    by_cat = {}
    for k, r in rows.items():
        c = by_cat.setdefault(r["category"], {"rows": 0})
        v = led.get(k, {}).get("verdict", "undecided")
        c["rows"] += 1
        c[v] = c.get(v, 0) + 1
    files = sorted(p.name for p in RECEIVED.glob("*.tsv")) if RECEIVED.exists() else []
    print(json.dumps({"files": files, "rows": len(rows), "by_category": by_cat},
                     ensure_ascii=False, indent=1))
    return 0


def cmd_variants(args):
    if args.store:
        pairs = [(s, r, v["entry_id"]) for (s, r), v in load_ledger().items()
                 if v.get("verdict") == "variant" and v.get("entry_id")]
        print(json.dumps(store_variants(pairs), ensure_ascii=False, indent=1))
        return 0
    print("surface\treading\tentry_id\tverdict")
    for (s, r), v in sorted(load_ledger().items(), key=lambda kv: kv[0][1]):
        if v.get("verdict") in ("variant", "exists") and v.get("entry_id"):
            print(f"{s}\t{r}\t{v['entry_id']}\t{v['verdict']}")
    return 0


def cmd_queue(args):
    """The ezFurigana candidates in the queue, most looked-up first (for new-entries)."""
    cands = [c for c in load_json(bc.CANDIDATES, {}).get("candidates", [])
             if MARK in c.get("notes", "")]
    count = lambda c: int((LOOKED_UP.search(c["notes"]) or [0, 0])[1])  # noqa: E731
    cands.sort(key=lambda c: (-count(c), c["id"]))
    for c in cands[:args.n or None]:
        print(f'{c["id"]}  {c["word"]} ({c["reading"]}): {c["notes"]}')
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("ingest", help="file a received TSV under external/ezfurigana/received/")
    p.add_argument("file")
    p.add_argument("--date", help="date prefix for the filed copy (default: today, UTC)")
    p.set_defaults(fn=cmd_ingest)
    p = sub.add_parser("pending", help="rows still to vet, most looked-up first (writes nothing)")
    p.add_argument("--n", type=int, default=0)
    p.add_argument("--category", help="not-in | kanji-spelling | kana-only | reading | grammar")
    p.add_argument("--include-decided", action="store_true")
    p.set_defaults(fn=cmd_pending)
    p = sub.add_parser("record", help="append verdicts to the ledger")
    p.add_argument("verdicts")
    p.set_defaults(fn=cmd_record)
    p = sub.add_parser("stats", help="rows and verdicts by category")
    p.set_defaults(fn=cmd_stats)
    p = sub.add_parser("variants", help="TSV of rows decided as a form of an existing entry")
    p.add_argument("--store", action="store_true",
                   help="instead: add every accepted variant the search form cannot find to its entry's alternate_forms")
    p.set_defaults(fn=cmd_variants)
    p = sub.add_parser("spellings", help="alternate-spelling rows still to vet (writes nothing)")
    p.add_argument("--n", type=int, default=0)
    p.set_defaults(fn=cmd_spellings)
    p = sub.add_parser("queue", help="queued ezFurigana candidates, most looked-up first")
    p.add_argument("--n", type=int, default=40)
    p.set_defaults(fn=cmd_queue)
    args = ap.parse_args()
    return args.fn(args)


if __name__ == "__main__":
    sys.exit(main())
