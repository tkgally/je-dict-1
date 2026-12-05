#!/usr/bin/env python3
"""Illustrations on entry pages: the catalog, its checks, and the HTML.

`illustrations/catalog.json` is the one record of which drawing goes on which entry
pages and whether Tom has approved it. Entries themselves carry no illustration
field: one drawing can serve several entries (臼 and 杵; the parts of a kimono), and
the closed basic and core tiers stay untouched. The site build (build_flat.py) shows
the drawings whose status is `published` (made by the Routine, waiting for Tom's
review), `approved` or `revise`, and copies their SVGs from `illustrations/svg/` to
`docs/illustrations/`. `drafted` and `withdrawn` drawings stay off the site.

`illustrations/queue.json` is the list of words waiting to be drawn (the Routine's
`illustrations` mode, prompts/illustrations.md).

    python3 build/illustrations.py validate                # CI gate
    python3 build/illustrations.py list [--status drafted]
    python3 build/illustrations.py show <slug>
    python3 build/illustrations.py add <slug> --kind object --word 風鈴 --alt "…" --entries 09929_fuurin
    python3 build/illustrations.py status <slug> drafted|published|approved|revise|withdrawn [--note "…"]
    python3 build/illustrations.py queue                    # words waiting to be drawn, redraws first
    python3 build/illustrations.py queue add 扇子 --entries 04039_sensu --kind object [--note "…"]
    python3 build/illustrations.py queue done 扇子 --slug sensu
    python3 build/illustrations.py queue skip 扇子 --reason "…"
    python3 build/illustrations.py suggest [--n 80]         # entries that might suit a drawing (to be judged)
"""

import argparse
import html
import json
import re
import shutil
import sys
from datetime import date
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from path_utils import get_directory_range  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
CATALOG = ROOT / 'illustrations' / 'catalog.json'
SVG_DIR = ROOT / 'illustrations' / 'svg'
SCHEMA = Path(__file__).resolve().parent / 'illustration_schema.json'

QUEUE = ROOT / 'illustrations' / 'queue.json'
INDEX = ROOT / 'entries_index.json'

STATUSES = ('drafted', 'published', 'approved', 'revise', 'withdrawn')
# On the site: published (the Routine made it and an independent check passed; Tom has not
# reviewed it yet), approved (Tom has), revise (Tom asked for changes; it stays up meanwhile).
SHOWN = ('published', 'approved', 'revise')
# Semantic tags whose noun entries `suggest` offers as possible subjects for a drawing
CONCRETE_TAGS = ('tool', 'furniture', 'clothing', 'cooking', 'food', 'music', 'culture', 'religion',
                 'daily-life', 'building', 'leisure', 'sports', 'art', 'transportation', 'plant-general',
                 'animal-general', 'body-part')
# Display width in CSS pixels when the catalog gives none: by kind, then by canvas shape.
# Objects were judged at 200 to 300 px; diagrams carry text and need more room.
DEFAULT_WIDTH = {'object': {'square': 240, 'wide': 300, 'tall': 160},
                 'diagram': {'square': 360, 'wide': 480, 'tall': 280}}
DEFAULT_PLACEMENT = {'object': 'side', 'diagram': 'block'}

_VIEWBOX = re.compile(r'<svg\b[^>]*\bviewBox="\s*[-\d.]+[\s,]+[-\d.]+[\s,]+([\d.]+)[\s,]+([\d.]+)\s*"')
_FURIGANA = re.compile(r'\{([^{}|]+)\|([^{}|]+)\}')
_KANJI = re.compile(r'[㐀-鿿々]')


def load_catalog(path: Path = None) -> dict:
    path = path or CATALOG
    if not path.exists():
        return {'illustrations': []}
    return json.loads(path.read_text(encoding='utf-8'))


def save_catalog(data: dict, path: Path = None) -> None:
    (path or CATALOG).write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def svg_size(svg_path: Path):
    """(width, height) of the drawing's canvas, from its viewBox; None if unreadable."""
    try:
        m = _VIEWBOX.search(svg_path.read_text(encoding='utf-8')[:2000])
    except OSError:
        return None
    return (float(m.group(1)), float(m.group(2))) if m else None


def canvas_shape(size) -> str:
    w, h = size
    return 'wide' if w > h * 1.2 else 'tall' if h > w * 1.2 else 'square'


def display_size(item: dict, size) -> tuple:
    """Width and height in CSS pixels at which the page shows the drawing."""
    width = item.get('width') or DEFAULT_WIDTH[item['kind']][canvas_shape(size)]
    return int(width), int(round(width * size[1] / size[0]))


def placement(item: dict) -> str:
    return item.get('placement') or DEFAULT_PLACEMENT[item['kind']]


def entry_file_exists(entry_id: str, entries_dir: Path = None) -> bool:
    entries_dir = entries_dir or ROOT / 'entries'
    return (entries_dir / get_directory_range(entry_id) / f'{entry_id}.json').exists()


def validate(data: dict = None, svg_dir: Path = None, entries_dir: Path = None) -> list:
    """Every problem in the catalog, as plain sentences. Empty list = valid."""
    data = load_catalog() if data is None else data
    svg_dir = svg_dir or SVG_DIR
    errors = []
    try:
        import jsonschema
        schema = json.loads(SCHEMA.read_text(encoding='utf-8'))
        for e in jsonschema.Draft7Validator(schema).iter_errors(data):
            where = '/'.join(str(p) for p in e.absolute_path) or '(top level)'
            errors.append(f'schema: {where}: {e.message}')
    except ImportError:
        pass
    if errors:
        return errors
    seen = set()
    for item in data['illustrations']:
        slug = item['slug']
        if slug in seen:
            errors.append(f'{slug}: listed twice')
        seen.add(slug)
        svg = svg_dir / f'{slug}.svg'
        if not svg.exists():
            errors.append(f'{slug}: no drawing at illustrations/svg/{slug}.svg')
        elif svg_size(svg) is None:
            errors.append(f'{slug}: illustrations/svg/{slug}.svg has no readable viewBox')
        if len(set(item['entries'])) != len(item['entries']):
            errors.append(f'{slug}: an entry is listed twice')
        for eid in item['entries']:
            if not entry_file_exists(eid, entries_dir):
                errors.append(f'{slug}: entry {eid} does not exist')
        caption = item.get('caption', '')
        if _KANJI.search(_FURIGANA.sub('', caption)):
            errors.append(f'{slug}: caption has kanji without furigana')
        history = item.get('history') or []
        if item['status'] == 'approved' and not any(h['event'] == 'approved' for h in history):
            errors.append(f'{slug}: status is approved but the history records no approval')
        if item['status'] == 'published' and not any(
                h['event'] == 'published' and 'blind check' in h.get('note', '') for h in history):
            errors.append(f'{slug}: status is published but the history records no blind check '
                          '(status <slug> published --note "blind check: …")')
    return errors


def entry_map(data: dict = None, svg_dir: Path = None) -> dict:
    """entry id -> the illustrations shown on its page (status in SHOWN), each ready to render:
    {slug, kind, alt, caption, placement, width, height}."""
    data = load_catalog() if data is None else data
    svg_dir = svg_dir or SVG_DIR
    out = {}
    for item in data.get('illustrations', []):
        if item.get('status') not in SHOWN:
            continue
        size = svg_size(svg_dir / f"{item['slug']}.svg")
        if size is None:
            continue
        width, height = display_size(item, size)
        ready = {'slug': item['slug'], 'kind': item['kind'], 'alt': item['alt'],
                 'caption': item.get('caption', ''), 'placement': placement(item),
                 'width': width, 'height': height}
        for eid in item['entries']:
            out.setdefault(eid, []).append(ready)
    return out


def figure_html(ill: dict, relative_path: str = '../../', furigana=None) -> str:
    """The <figure> for one illustration on an entry page. `furigana` turns {漢字|かな}
    in the caption into ruby (entry_renderer.process_furigana)."""
    src = f"{relative_path}illustrations/{ill['slug']}.svg"
    caption = ''
    if ill.get('caption'):
        text = furigana(ill['caption']) if furigana else html.escape(_FURIGANA.sub(r'\1', ill['caption']))
        caption = f'<figcaption>{text}</figcaption>'
    return (f'<figure class="entry-illustration entry-illustration-{ill["placement"]} '
            f'entry-illustration-{ill["kind"]}" style="--illustration-width: {ill["width"]}px">'
            f'<a href="{src}" title="Enlarge the illustration">'
            f'<img src="{src}" alt="{html.escape(ill["alt"], quote=True)}" '
            f'width="{ill["width"]}" height="{ill["height"]}" loading="lazy"></a>'
            f'{caption}</figure>')


def zoom_script() -> str:
    """Script for entry pages that carry an illustration: a click on the drawing lifts it
    above the entry and enlarges it, in about a second, until it is as wide as the entry
    (less, if the window is too short to show it whole); a click anywhere, or Escape,
    shrinks it back into place. Without the script the link opens the drawing itself."""
    return """<script>
(function() {
    var links = document.querySelectorAll('.entry-illustration a');
    if (!links.length) return;
    var MS = window.matchMedia('(prefers-reduced-motion: reduce)').matches ? 200 : 1000;
    var EASE = 'cubic-bezier(0.4, 0, 0.2, 1)';
    var current = null;

    function bigRect(img) {
        var art = document.querySelector('.entry-display') || document.body;
        var a = art.getBoundingClientRect();
        var r = img.getBoundingClientRect();
        var ratio = r.height / r.width;
        var vw = document.documentElement.clientWidth, vh = window.innerHeight;
        var w = Math.min(a.width, vw - 16, (vh - 32) / ratio);
        var left = Math.max(8, Math.min(a.left + (a.width - w) / 2, vw - 8 - w));
        return {left: left, top: (vh - w * ratio) / 2, width: w, height: w * ratio};
    }

    function shrunk(img, big) {
        var r = img.getBoundingClientRect();
        return 'translate(' + (r.left - big.left) + 'px,' + (r.top - big.top) + 'px) scale(' + (r.width / big.width) + ')';
    }

    function open(link) {
        var img = link.querySelector('img');
        var big = bigRect(img);
        var veil = document.createElement('div');
        veil.className = 'illustration-zoom-veil';
        veil.style.transition = 'opacity ' + MS + 'ms ' + EASE;
        var copy = document.createElement('img');
        copy.src = img.currentSrc || img.src;
        copy.alt = img.alt;
        copy.className = 'illustration-zoom';
        copy.style.left = big.left + 'px';
        copy.style.top = big.top + 'px';
        copy.style.width = big.width + 'px';
        copy.style.height = big.height + 'px';
        copy.style.transform = shrunk(img, big);
        document.body.appendChild(veil);
        document.body.appendChild(copy);
        img.style.visibility = 'hidden';
        copy.getBoundingClientRect();  // start from the small size
        copy.style.transition = 'transform ' + MS + 'ms ' + EASE + ', box-shadow ' + MS + 'ms ' + EASE;
        copy.style.transform = 'none';
        copy.classList.add('illustration-zoom-open');
        veil.style.opacity = '1';
        current = {img: img, big: big, veil: veil, copy: copy, link: link};
        document.addEventListener('click', close, true);
        document.addEventListener('keydown', onKey);
    }

    function close(ev) {
        if (!current) return;
        if (ev && ev.type === 'click') { ev.preventDefault(); ev.stopPropagation(); }
        var z = current;
        current = null;
        document.removeEventListener('click', close, true);
        document.removeEventListener('keydown', onKey);
        z.copy.style.transform = shrunk(z.img, z.big);
        z.copy.classList.remove('illustration-zoom-open');
        z.veil.style.opacity = '0';
        setTimeout(function() {
            z.img.style.visibility = '';
            z.copy.remove();
            z.veil.remove();
        }, MS);
        if (ev && ev.type === 'keydown') z.link.focus();
    }

    function onKey(ev) {
        if (ev.key === 'Escape') close(ev);
    }

    Array.prototype.forEach.call(links, function(link) {
        link.addEventListener('click', function(ev) {
            if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey || ev.button) return;
            ev.preventDefault();
            if (!current) open(link);
        });
    });
    window.addEventListener('resize', function() { if (current) close(); });
})();
</script>"""


def copy_to_site(docs_dir: Path, data: dict = None, svg_dir: Path = None) -> int:
    """Copy the drawings the site shows into docs/illustrations/. Returns how many."""
    data = load_catalog() if data is None else data
    svg_dir = svg_dir or SVG_DIR
    out_dir = docs_dir / 'illustrations'
    if out_dir.exists():
        shutil.rmtree(out_dir)
    n = 0
    for item in data.get('illustrations', []):
        src = svg_dir / f"{item['slug']}.svg"
        if item.get('status') in SHOWN and src.exists():
            out_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, out_dir / src.name)
            n += 1
    return n


def replace_entry(old: str, new: str, dry_run: bool = False, path: Path = None) -> list:
    """Point illustrations of a retired or renamed entry `old` at `new` (dropping `old`
    where `new` already has the drawing). Returns the files changed. Called by retire_entry.py."""
    path = path or CATALOG
    if not path.exists() or f'"{old}"' not in path.read_text(encoding='utf-8'):
        return []
    data = load_catalog(path)
    for item in data['illustrations']:
        if old in item['entries']:
            item['entries'] = list(dict.fromkeys(new if e == old else e for e in item['entries']))
    if not dry_run:
        save_catalog(data, path)
    return ['illustrations/catalog.json']


def set_status(data: dict, slug: str, status: str, note: str = '', when: str = None) -> dict:
    """Change one illustration's status and add the event to its history."""
    if status not in STATUSES:
        raise ValueError(f'status must be one of {", ".join(STATUSES)}')
    item = find(data, slug)
    item['status'] = status
    event = {'date': when or date.today().isoformat(), 'event': status}
    if note:
        event['note'] = note
    item.setdefault('history', []).append(event)
    return item


# ── The queue of words waiting to be drawn ────────────────────────────────

def load_queue(path: Path = None) -> dict:
    path = path or QUEUE
    return json.loads(path.read_text(encoding='utf-8')) if path.exists() else {'items': []}


def save_queue(queue: dict, path: Path = None) -> None:
    (path or QUEUE).write_text(json.dumps(queue, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def waiting(queue: dict = None, data: dict = None) -> dict:
    """What the next illustration cycle should work on: drawings Tom wants redrawn first,
    then queued words in the order they were added."""
    queue = load_queue() if queue is None else queue
    data = load_catalog() if data is None else data
    return {'revise': [i for i in data.get('illustrations', []) if i.get('status') == 'revise'],
            'queued': [q for q in queue.get('items', []) if q.get('status') == 'queued'],
            'unreviewed': [i for i in data.get('illustrations', []) if i.get('status') == 'published']}


def queue_find(queue: dict, word: str) -> dict:
    for q in queue['items']:
        if q['word'] == word:
            return q
    raise KeyError(f'{word!r} is not in illustrations/queue.json')


def validate_queue(queue: dict = None, entries_dir: Path = None) -> list:
    queue = load_queue() if queue is None else queue
    errors, seen = [], set()
    for q in queue.get('items', []):
        word = q.get('word', '?')
        for key in ('word', 'entries', 'kind', 'status', 'added'):
            if key not in q:
                errors.append(f'queue: {word}: no "{key}"')
        if word in seen:
            errors.append(f'queue: {word}: listed twice')
        seen.add(word)
        if q.get('kind') not in ('object', 'diagram'):
            errors.append(f'queue: {word}: kind must be object or diagram')
        if q.get('status') not in ('queued', 'done', 'skipped'):
            errors.append(f'queue: {word}: status must be queued, done or skipped')
        if q.get('status') == 'skipped' and not q.get('reason'):
            errors.append(f'queue: {word}: skipped without a reason')
        for eid in q.get('entries') or []:
            if not entry_file_exists(eid, entries_dir):
                errors.append(f'queue: {word}: entry {eid} does not exist')
    return errors


def replace_entry_in_queue(old: str, new: str, dry_run: bool = False, path: Path = None) -> list:
    path = path or QUEUE
    if not path.exists() or f'"{old}"' not in path.read_text(encoding='utf-8'):
        return []
    queue = load_queue(path)
    for q in queue['items']:
        if old in q.get('entries', []):
            q['entries'] = list(dict.fromkeys(new if e == old else e for e in q['entries']))
    if not dry_run:
        save_queue(queue, path)
    return ['illustrations/queue.json']


def suggest(n: int = 80, offset: int = None) -> list:
    """Noun entries with a concrete semantic tag that have no drawing and are not in the
    queue: raw material for the judgement in prompts/illustrations.md, not a recommendation.
    A different stretch of the dictionary each day."""
    index = json.loads(INDEX.read_text(encoding='utf-8'))['entries']
    taken = {e for i in load_catalog()['illustrations'] for e in i['entries']}
    taken |= {e for q in load_queue()['items'] for e in q.get('entries', [])}
    pool = []
    for e in index:
        if e['id'] in taken or 'noun' not in (e.get('pos_tags') or [e.get('part_of_speech', '')]):
            continue
        try:
            entry = json.loads((ROOT / e['path']).read_text(encoding='utf-8'))
        except (OSError, ValueError):
            continue
        tags = entry.get('metadata', {}).get('tags', {}).get('semantic') or []
        if any(t in CONCRETE_TAGS for t in tags):
            pool.append((e['id'], _FURIGANA.sub(r'\1', e['headword']), e['reading'], e['gloss'], ','.join(tags)))
    if not pool:
        return []
    offset = date.today().toordinal() * 997 if offset is None else offset
    start = offset % len(pool)
    return (pool + pool)[start:start + min(n, len(pool))]


def find(data: dict, slug: str) -> dict:
    for item in data['illustrations']:
        if item['slug'] == slug:
            return item
    raise KeyError(f'no illustration with slug {slug!r} in the catalog')


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    sub.add_parser('validate', help='check the catalog (CI gate)')
    p = sub.add_parser('list', help='one line per illustration')
    p.add_argument('--status', choices=STATUSES)
    p = sub.add_parser('show', help='one illustration in full')
    p.add_argument('slug')
    p = sub.add_parser('add', help='add a drawing to the catalog as drafted')
    p.add_argument('slug')
    p.add_argument('--kind', choices=('object', 'diagram'), required=True)
    p.add_argument('--word', required=True, help='the Japanese word or words drawn, e.g. 風鈴')
    p.add_argument('--alt', required=True, help='English description for readers who cannot see the drawing')
    p.add_argument('--entries', nargs='+', required=True, help='entry ids whose pages show it')
    p.add_argument('--caption', default='', help='optional caption; kanji as {漢字|かな}')
    p.add_argument('--width', type=int, help='display width in px, if the default for its kind does not suit')
    p.add_argument('--placement', choices=('side', 'block'))
    p.add_argument('--date')
    p = sub.add_parser('queue', help='words waiting to be drawn')
    p.add_argument('action', nargs='?', choices=('add', 'done', 'skip'))
    p.add_argument('word', nargs='?')
    p.add_argument('--entries', nargs='+')
    p.add_argument('--kind', choices=('object', 'diagram'), default='object')
    p.add_argument('--note', default='')
    p.add_argument('--slug')
    p.add_argument('--reason', default='')
    p = sub.add_parser('suggest', help='entries that might suit a drawing (to be judged, not taken as given)')
    p.add_argument('--n', type=int, default=80)
    p = sub.add_parser('status', help='record a check, Tom\'s verdict or a redraw')
    p.add_argument('slug')
    p.add_argument('status', choices=STATUSES)
    p.add_argument('--note', default='')
    p.add_argument('--date')
    args = ap.parse_args()

    data = load_catalog()
    if args.cmd == 'validate':
        errors = validate(data) + validate_queue()
        for e in errors:
            print(f'ERROR {e}')
        counts = {s: sum(1 for i in data['illustrations'] if i['status'] == s) for s in STATUSES} if not errors else {}
        if errors:
            print(f'{len(errors)} problem(s) in illustrations/catalog.json or queue.json')
            return 1
        print(f"illustrations/catalog.json: {len(data['illustrations'])} illustrations valid "
              f"({', '.join(f'{n} {s}' for s, n in counts.items() if n)}); "
              f"queue.json: {len(waiting(data=data)['queued'])} words waiting")
        return 0
    if args.cmd == 'suggest':
        for row in suggest(args.n):
            print('\t'.join(row))
        return 0
    if args.cmd == 'queue':
        queue = load_queue()
        if not args.action:
            w = waiting(queue, data)
            for i in w['revise']:
                note = next((h.get('note', '') for h in reversed(i['history']) if h['event'] == 'revise'), '')
                print(f"REDRAW  {i['slug']:<14} {i['word']}  {note}")
            for q in w['queued']:
                print(f"QUEUED  {q['kind']:<8} {q['word']}  -> {', '.join(q['entries'])}  {q.get('note', '')}")
            print(f"{len(w['revise'])} to redraw, {len(w['queued'])} queued, "
                  f"{len(w['unreviewed'])} published and waiting for Tom's review")
            return 0
        if not args.word:
            print('queue add|done|skip needs the word')
            return 1
        if args.action == 'add':
            if any(q['word'] == args.word for q in queue['items']):
                print(f'{args.word} is already in the queue')
                return 1
            if not args.entries:
                print('queue add needs --entries')
                return 1
            q = {'word': args.word, 'entries': args.entries, 'kind': args.kind, 'status': 'queued',
                 'added': date.today().isoformat()}
            if args.note:
                q['note'] = args.note
            queue['items'].append(q)
        elif args.action == 'done':
            if not args.slug:
                print('queue done needs --slug')
                return 1
            q = queue_find(queue, args.word)
            q.update(status='done', slug=args.slug)
        else:
            if not args.reason:
                print('queue skip needs --reason')
                return 1
            q = queue_find(queue, args.word)
            q.update(status='skipped', reason=args.reason)
        errors = validate_queue(queue)
        if errors:
            for e in errors:
                print(f'ERROR {e}')
            print('Nothing written.')
            return 1
        save_queue(queue)
        print(f'{args.word}: {q["status"]}')
        return 0
    if args.cmd == 'list':
        for item in data['illustrations']:
            if args.status and item['status'] != args.status:
                continue
            print(f"{item['slug']:<14} {item['status']:<9} {item['kind']:<8} {item['word']}  -> {', '.join(item['entries'])}")
        return 0
    if args.cmd == 'show':
        print(json.dumps(find(data, args.slug), ensure_ascii=False, indent=2))
        return 0
    if args.cmd == 'add':
        if any(i['slug'] == args.slug for i in data['illustrations']):
            print(f'{args.slug} is already in the catalog')
            return 1
        item = {'slug': args.slug, 'kind': args.kind, 'word': args.word, 'alt': args.alt, 'entries': args.entries}
        if args.caption:
            item['caption'] = args.caption
        if args.width:
            item['width'] = args.width
        if args.placement:
            item['placement'] = args.placement
        item['status'] = 'drafted'
        item['history'] = [{'date': args.date or date.today().isoformat(), 'event': 'drafted'}]
        data['illustrations'].append(item)
    elif args.cmd == 'status':
        set_status(data, args.slug, args.status, args.note, args.date)
    errors = validate(data)
    if errors:
        for e in errors:
            print(f'ERROR {e}')
        print('Nothing written.')
        return 1
    save_catalog(data)
    print(f'{args.slug}: {find(data, args.slug)["status"]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
