#!/usr/bin/env python3
"""Run queries through the real search form, without a browser.

Builds the search index from the entries (as the site build does), loads it and
build/templates/search.js under Node, and reports where each query's expected
entry lands. This is how a spelling is tested before and after a change to the
search rules or to an entry's alternate_forms.

    python3 build/search_probe.py ため息 取扱い 可成          # what each query finds
    python3 build/search_probe.py --expect ため息=04502 身体=02390   # exit 1 if not in the top 3
    python3 build/search_probe.py --tsv external/ezfurigana/received/x.tsv   # surface … entry_id columns
    python3 build/search_probe.py --ledger          # every spelling ezFurigana matched to an entry

A query "reaches" its entry when the entry is among the first TOP results (3) and
is not just a prefix or substring match. Needs `node` on the PATH (any recent
version); `available()` says whether it is there, and the unit tests skip
without it.
"""
import argparse
import csv
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "build"))

from search_index_builder import build_search_data, generate_search_index_js  # noqa: E402

SEARCH_JS = ROOT / "build" / "templates" / "search.js"
TOP = 3
# Ranks at or below this are real matches (exact, variant, form, spelling, related);
# keep in step with RANK in search.js.
DIRECT_RANK = 4

HARNESS = r"""
const fs = require('fs'), vm = require('vm');
const [indexFile, searchFile, queryFile] = process.argv.slice(2);
const el = () => ({ addEventListener() {}, style: {}, insertAdjacentHTML() {}, scrollIntoView() {} });
const ctx = { window: { location: { search: '' }, history: {} },
  document: { getElementById: () => el(), querySelector: () => null },
  URLSearchParams, setInterval, clearInterval, setTimeout, console };
ctx.window.window = ctx.window;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(indexFile, 'utf8'), ctx);
vm.runInContext(fs.readFileSync(searchFile, 'utf8'), ctx);
const search = ctx.window.JE_DICT_SEARCH.performSearch;
const out = JSON.parse(fs.readFileSync(queryFile, 'utf8')).map(q => {
  const t0 = Date.now();
  const results = search(q.query, q.type || 'auto');
  return { query: q.query, ms: Date.now() - t0, total: results.length,
    results: results.slice(0, q.keep || 10).map(r => ({ id: r.entry.id, rank: r.rank, form: r.form, kind: r.kind })),
    expect: q.expect ? (() => { const i = results.findIndex(r => r.entry.id.slice(0, 5) === q.expect.slice(0, 5));
      return i < 0 ? null : { position: i, rank: results[i].rank }; })() : undefined };
});
process.stdout.write(JSON.stringify(out));
"""


def available():
    return shutil.which("node") is not None


def load_entries():
    out = []
    for path in sorted((ROOT / "entries").glob("*/*.json")):
        with open(path, encoding="utf-8") as f:
            out.append(json.load(f))
    return out


def run(queries, entries=None):
    """queries: [{"query", "expect"?: entry id, "type"?, "keep"?}] -> list of results.

    Each result: {"query", "total", "results": [{"id", "rank", "form", "kind"}],
    "expect": {"position", "rank"} or None when the expected entry was not found}.
    """
    if not available():
        raise RuntimeError("node is not on the PATH")
    index, entries_data, _tags = build_search_data(entries if entries is not None else load_entries())
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        (tmp / "search-index.js").write_text(generate_search_index_js(index, entries_data), encoding="utf-8")
        (tmp / "harness.js").write_text(HARNESS, encoding="utf-8")
        (tmp / "queries.json").write_text(json.dumps(queries, ensure_ascii=False), encoding="utf-8")
        r = subprocess.run(["node", str(tmp / "harness.js"), str(tmp / "search-index.js"), str(SEARCH_JS),
                            str(tmp / "queries.json")], capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"search.js failed under node:\n{r.stderr[-2000:]}")
    return json.loads(r.stdout)


def reached(result):
    e = result.get("expect")
    return bool(e) and e["position"] < TOP and e["rank"] <= DIRECT_RANK


def ledger_spellings():
    """(surface, entry_id) for every spelling ezFurigana matched to an entry: the
    alternate-spellings files, and the ledger's variant verdicts."""
    import ezfurigana_lookups as ez
    pairs = {}
    for (s, _r), row in ez.received_rows(kind="spelling").items():
        pairs[(s, row["entry_id"][:5])] = row["entry_id"]
    rejected = set()
    for (s, _r), v in ez.load_ledger().items():
        if v.get("verdict") == "variant" and v.get("entry_id"):
            pairs[(s, v["entry_id"][:5])] = v["entry_id"]
        elif v.get("verdict") == "rejected" and v.get("category") == ez.SPELLING_CATEGORY:
            rejected.add(s)
    return [{"query": s, "expect": eid} for (s, _n), eid in sorted(pairs.items()) if s not in rejected]


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("queries", nargs="*")
    ap.add_argument("--expect", nargs="*", default=[], metavar="QUERY=ID")
    ap.add_argument("--tsv", help="TSV with surface and entry_id columns")
    ap.add_argument("--ledger", action="store_true", help="every spelling ezFurigana matched to an entry")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args()
    if not available():
        print("search_probe: node is not installed; nothing run")
        return 2
    queries = [{"query": q} for q in args.queries]
    for pair in args.expect:
        q, _, eid = pair.partition("=")
        queries.append({"query": q, "expect": eid})
    if args.tsv:
        with open(args.tsv, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f, delimiter="\t"):
                queries.append({"query": row["surface"].strip(), "expect": row["entry_id"].strip()})
    if args.ledger:
        queries += ledger_spellings()
    if not queries:
        ap.error("give a query, --expect, --tsv or --ledger")
    results = run(queries)
    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=1))
        return 0
    missed = 0
    for q, r in zip(queries, results):
        if "expect" in q:
            if reached(r):
                continue
            missed += 1
            e = r.get("expect")
            where = "not found" if not e else f"position {e['position'] + 1}, rank {e['rank']}"
            print(f"MISS  {q['query']}  -> {q['expect']}  ({where}; {r['total']} results)")
        else:
            top = ", ".join(f"{x['id']}" + (f" [{x['kind']}]" if x["kind"] else "") for x in r["results"][:5])
            print(f"{q['query']}: {r['total']} results" + (f": {top}" if top else ""))
    expected = sum(1 for q in queries if "expect" in q)
    if expected:
        print(f"{expected - missed} of {expected} spellings reach their entry in the top {TOP}; {missed} do not")
    return 1 if missed else 0


if __name__ == "__main__":
    sys.exit(main())
