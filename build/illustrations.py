#!/usr/bin/env python3
"""Illustrations on entry pages: the catalog, its checks, and the HTML.

`illustrations/catalog.json` is the one record of which drawing goes on which entry
pages and whether Tom has approved it. Entries themselves carry no illustration
field: one drawing can serve several entries (臼 and 杵; the parts of a kimono), and
the closed basic and core tiers stay untouched. The site build (build_flat.py) shows
only drawings whose status is `approved`, and copies their SVGs from
`illustrations/svg/` to `docs/illustrations/`.

    python3 build/illustrations.py validate                # CI gate
    python3 build/illustrations.py list [--status drafted]
    python3 build/illustrations.py show <slug>
    python3 build/illustrations.py add <slug> --kind object --word 風鈴 --alt "…" --entries 09929_fuurin
    python3 build/illustrations.py status <slug> approved|drafted|revise [--note "…"] [--date YYYY-MM-DD]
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

STATUSES = ('drafted', 'approved', 'revise')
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
    return errors


def entry_map(data: dict = None, svg_dir: Path = None) -> dict:
    """entry id -> the approved illustrations shown on its page, each ready to render:
    {slug, kind, alt, caption, placement, width, height}."""
    data = load_catalog() if data is None else data
    svg_dir = svg_dir or SVG_DIR
    out = {}
    for item in data.get('illustrations', []):
        if item.get('status') != 'approved':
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
            f'<a href="{src}" title="Open the illustration at full size">'
            f'<img src="{src}" alt="{html.escape(ill["alt"], quote=True)}" '
            f'width="{ill["width"]}" height="{ill["height"]}" loading="lazy"></a>'
            f'{caption}</figure>')


def copy_to_site(docs_dir: Path, data: dict = None, svg_dir: Path = None) -> int:
    """Copy the approved drawings into docs/illustrations/. Returns how many."""
    data = load_catalog() if data is None else data
    svg_dir = svg_dir or SVG_DIR
    out_dir = docs_dir / 'illustrations'
    if out_dir.exists():
        shutil.rmtree(out_dir)
    n = 0
    for item in data.get('illustrations', []):
        src = svg_dir / f"{item['slug']}.svg"
        if item.get('status') == 'approved' and src.exists():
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
    p = sub.add_parser('status', help='record Tom\'s verdict or a revision')
    p.add_argument('slug')
    p.add_argument('status', choices=STATUSES)
    p.add_argument('--note', default='')
    p.add_argument('--date')
    args = ap.parse_args()

    data = load_catalog()
    if args.cmd == 'validate':
        errors = validate(data)
        for e in errors:
            print(f'ERROR {e}')
        counts = {s: sum(1 for i in data['illustrations'] if i['status'] == s) for s in STATUSES} if not errors else {}
        if errors:
            print(f'{len(errors)} problem(s) in illustrations/catalog.json')
            return 1
        print(f"illustrations/catalog.json: {len(data['illustrations'])} illustrations valid "
              f"({', '.join(f'{n} {s}' for s, n in counts.items())})")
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
