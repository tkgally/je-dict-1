"""Tests for build/illustrations.py: the illustration catalog, its checks, the
figure an entry page shows, and what happens when an entry is retired."""

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import illustrations as ill  # noqa: E402

SVG = '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"></svg>'


def item(slug='furin', kind='object', entries=('09929_fuurin',), status='approved', **extra):
    history = [{'date': '2026-12-03', 'event': 'drafted'}]
    if status == 'approved':
        history.append({'date': '2026-12-03', 'event': 'approved'})
    return {'slug': slug, 'kind': kind, 'word': '風鈴', 'alt': 'A glass wind chime with a paper strip.',
            'entries': list(entries), 'status': status, 'history': history, **extra}


class Sandbox(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        root = Path(self.tmp.name)
        self.svg_dir = root / 'svg'
        self.entries_dir = root / 'entries'
        self.svg_dir.mkdir()
        self.add_svg('furin', 160, 320)
        self.add_entry('09929_fuurin')

    def tearDown(self):
        self.tmp.cleanup()

    def add_svg(self, slug, w, h):
        (self.svg_dir / f'{slug}.svg').write_text(SVG.format(w=w, h=h), encoding='utf-8')

    def add_entry(self, eid):
        d = self.entries_dir / ill.get_directory_range(eid)
        d.mkdir(parents=True, exist_ok=True)
        (d / f'{eid}.json').write_text('{}', encoding='utf-8')

    def check(self, *items):
        return ill.validate({'illustrations': list(items)}, self.svg_dir, self.entries_dir)


class ValidateTest(Sandbox):
    def test_a_good_catalog_has_no_problems(self):
        self.assertEqual(self.check(item()), [])

    def test_the_real_catalog_is_valid(self):
        self.assertEqual(ill.validate(), [])

    def test_missing_drawing_and_missing_entry_are_reported(self):
        errors = self.check(item(slug='koma', entries=('10104_koma',)))
        self.assertTrue(any('no drawing' in e for e in errors))
        self.assertTrue(any('10104_koma does not exist' in e for e in errors))

    def test_duplicate_slug_is_reported(self):
        self.assertTrue(any('listed twice' in e for e in self.check(item(), item())))

    def test_approved_needs_a_recorded_approval(self):
        bad = item()
        bad['history'] = bad['history'][:1]
        self.assertTrue(any('records no approval' in e for e in self.check(bad)))

    def test_caption_kanji_need_furigana(self):
        self.assertEqual(self.check(item(caption='{臼|うす} (mortar)')), [])
        self.assertTrue(any('furigana' in e for e in self.check(item(caption='臼 (mortar)'))))

    def test_schema_rejects_an_unknown_status_and_a_missing_alt(self):
        self.assertTrue(self.check(item(status='published')))
        no_alt = item()
        del no_alt['alt']
        self.assertTrue(self.check(no_alt))


class PageTest(Sandbox):
    def test_only_approved_drawings_reach_a_page(self):
        self.add_svg('koma', 240, 240)
        data = {'illustrations': [item(), item(slug='koma', entries=('10104_koma',), status='drafted')]}
        m = ill.entry_map(data, self.svg_dir)
        self.assertEqual(list(m), ['09929_fuurin'])

    def test_size_follows_kind_and_canvas_and_can_be_overridden(self):
        self.add_svg('kimono', 240, 240)
        self.add_svg('ojioba', 320, 160)
        data = {'illustrations': [item(), item(slug='kimono', kind='diagram', entries=('01309_kimono',)),
                                  item(slug='ojioba', kind='diagram', entries=('00979_oji',), width=400)]}
        m = ill.entry_map(data, self.svg_dir)
        self.assertEqual((m['09929_fuurin'][0]['width'], m['09929_fuurin'][0]['height']), (160, 320))
        self.assertEqual(m['09929_fuurin'][0]['placement'], 'side')
        self.assertEqual((m['01309_kimono'][0]['width'], m['01309_kimono'][0]['placement']), (360, 'block'))
        self.assertEqual((m['00979_oji'][0]['width'], m['00979_oji'][0]['height']), (400, 200))

    def test_one_drawing_can_serve_several_entries(self):
        data = {'illustrations': [item(entries=('26038_usu', '26037_kine'))]}
        m = ill.entry_map(data, self.svg_dir)
        self.assertIs(m['26038_usu'][0], m['26037_kine'][0])

    def test_figure_html(self):
        data = {'illustrations': [item(caption='{臼|うす} & <b>')]}
        fig = ill.figure_html(ill.entry_map(data, self.svg_dir)['09929_fuurin'][0])
        self.assertIn('src="../../illustrations/furin.svg"', fig)
        self.assertIn('width="160" height="320"', fig)
        self.assertIn('alt="A glass wind chime with a paper strip."', fig)
        self.assertIn('entry-illustration-side', fig)
        self.assertIn('<figcaption>臼 &amp; &lt;b&gt;</figcaption>', fig)

    def test_entry_page_carries_the_figure(self):
        import entry_renderer as er
        entry = {'id': '09929_fuurin', 'headword': '{風鈴|ふうりん}', 'reading': 'ふうりん', 'gloss': 'wind chime',
                 'part_of_speech': 'noun', 'definitions': [{'sense_number': 1, 'gloss': 'wind chime'}],
                 'examples': [], 'metadata': {'tags': {'pos': ['noun'], 'semantic': []}}}
        m = ill.entry_map({'illustrations': [item()]}, self.svg_dir)
        page = er.generate_entry_html(entry, {entry['id']: entry}, {}, illustration_map=m)
        self.assertIn('<div class="entry-header-row">', page)
        self.assertIn('illustrations/furin.svg', page)
        plain = er.generate_entry_html(entry, {entry['id']: entry}, {})
        self.assertNotIn('entry-illustration', plain)
        self.assertNotIn('entry-header-row', plain)

    def test_copy_to_site_takes_only_approved_drawings(self):
        self.add_svg('koma', 240, 240)
        data = {'illustrations': [item(), item(slug='koma', entries=('10104_koma',), status='drafted')]}
        docs = Path(self.tmp.name) / 'docs'
        (docs / 'illustrations').mkdir(parents=True)
        (docs / 'illustrations' / 'old.svg').write_text('x', encoding='utf-8')
        self.assertEqual(ill.copy_to_site(docs, data, self.svg_dir), 1)
        self.assertEqual([p.name for p in (docs / 'illustrations').iterdir()], ['furin.svg'])


class CatalogEditsTest(Sandbox):
    def test_status_change_is_recorded_in_the_history(self):
        data = {'illustrations': [item(status='drafted')]}
        ill.set_status(data, 'furin', 'revise', note='paper strip too short', when='2026-12-10')
        ill.set_status(data, 'furin', 'approved', when='2026-12-11')
        got = data['illustrations'][0]
        self.assertEqual(got['status'], 'approved')
        self.assertEqual([h['event'] for h in got['history']], ['drafted', 'revise', 'approved'])
        self.assertEqual(got['history'][1]['note'], 'paper strip too short')
        with self.assertRaises(KeyError):
            ill.set_status(data, 'nothere', 'approved')

    def test_retired_or_renamed_entry_is_followed(self):
        path = Path(self.tmp.name) / 'catalog.json'
        ill.save_catalog({'illustrations': [item(entries=('26038_usu', '26037_kine'))]}, path)
        self.assertEqual(ill.replace_entry('26037_kine', '26037_kinee', dry_run=True, path=path),
                         ['illustrations/catalog.json'])
        self.assertIn('26037_kine"', path.read_text(encoding='utf-8'))
        ill.replace_entry('26037_kine', '26037_kinee', path=path)
        self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['illustrations'][0]['entries'],
                         ['26038_usu', '26037_kinee'])
        ill.replace_entry('26037_kinee', '26038_usu', path=path)       # merged into an entry that has the drawing
        self.assertEqual(json.loads(path.read_text(encoding='utf-8'))['illustrations'][0]['entries'], ['26038_usu'])
        self.assertEqual(ill.replace_entry('00001_x', '00002_y', path=path), [])


class ListPageTest(Sandbox):
    def entries(self, n):
        out = []
        for i in range(n):
            eid = f'{i + 1:05d}_w{i}'
            out.append({'id': eid, 'headword': f'w{i}', 'reading': f'か{i:03d}', 'gloss': 'thing',
                        'metadata': {'tags': {'semantic': ['food' if i % 2 else 'tool']}}})
        return out

    def page(self, n, **kw):
        import page_generators as pg
        entries = self.entries(n + 1)
        m = ill.entry_map({'illustrations': [item(entries=[e['id'] for e in entries[:n]])]}, self.svg_dir)
        return pg.generate_illustrated_list_page(entries, m, {'food': 'food', 'tool': 'tool'}, **kw)

    def test_each_drawing_once_beside_its_entries(self):
        page = self.page(3)
        self.assertEqual(page.count('class="illustrated-row"'), 1)
        self.assertEqual(page.count('src="../illustrations/furin.svg"'), 1)
        self.assertEqual(page.count('<li><a href="../entries/'), 3)
        self.assertNotIn('browse-reading', page)
        self.assertIn('src="../illustrations/furin.svg"', page)
        self.assertNotIn('00004_w3', page)
        self.assertNotIn('id="topic-', page)

    def test_groups_by_topic_past_the_threshold(self):
        import page_generators as pg
        entries = self.entries(3)
        data = {'illustrations': [item(slug='furin', entries=[entries[0]['id']]),
                                  item(slug='furin2', entries=[entries[1]['id'], entries[2]['id']])]}
        (self.svg_dir / 'furin2.svg').write_text((self.svg_dir / 'furin.svg').read_text())
        m = ill.entry_map(data, self.svg_dir)
        page = pg.generate_illustrated_list_page(entries, m, {'food': 'food', 'tool': 'tool'}, group_threshold=1)
        self.assertIn('id="topic-food"', page)
        self.assertIn('id="topic-tool"', page)
        self.assertEqual(page.count('class="illustrated-row"'), 2)
        self.assertEqual(page.count('<li><a href="../entries/'), 3)

    def test_zoom_script(self):
        self.assertIn('illustration-zoom', ill.zoom_script())

    def test_lists_index_features_the_link(self):
        import page_generators as pg
        page = pg.generate_lists_index_page({}, {}, {'entries': 30, 'thumbnails': ['furin']})
        self.assertIn('href="illustrated.html"', page)
        self.assertNotIn('illustrated.html', pg.generate_lists_index_page({}, {}))

    def test_no_page_links_to_explore_while_it_is_on_hold(self):
        import html_utils
        self.assertNotIn('explore.html', html_utils.generate_nav_header('../', explore_word='00001_x'))


class RoutineTest(Sandbox):
    def test_published_shows_on_the_site_but_needs_a_blind_check(self):
        it = item(status='drafted')
        data = {'illustrations': [it]}
        ill.set_status(data, 'furin', 'published', when='2026-12-05')
        self.assertTrue(any('blind check' in e for e in self.check(it)))
        it['history'][-1]['note'] = 'blind check: identified as a wind chime; no faults'
        self.assertEqual(self.check(it), [])
        self.assertIn('09929_fuurin', ill.entry_map(data, self.svg_dir))
        ill.set_status(data, 'furin', 'revise', note='Tom: strip too short')
        self.assertIn('09929_fuurin', ill.entry_map(data, self.svg_dir))
        ill.set_status(data, 'furin', 'withdrawn')
        self.assertEqual(ill.entry_map(data, self.svg_dir), {})

    def test_waiting_puts_redraws_first(self):
        data = {'illustrations': [item(status='drafted'), item(slug='koma', status='drafted')]}
        ill.set_status(data, 'koma', 'revise', note='thicker cord')
        queue = {'items': [{'word': '扇子', 'entries': ['09929_fuurin'], 'kind': 'object', 'status': 'queued', 'added': '2026-12-03'},
                           {'word': '傘', 'entries': ['09929_fuurin'], 'kind': 'object', 'status': 'done', 'added': '2026-12-03'}]}
        w = ill.waiting(queue, data)
        self.assertEqual([i['slug'] for i in w['revise']], ['koma'])
        self.assertEqual([q['word'] for q in w['queued']], ['扇子'])

    def test_queue_checks(self):
        ok = {'word': '扇子', 'entries': ['09929_fuurin'], 'kind': 'object', 'status': 'queued', 'added': '2026-12-03'}
        self.assertEqual(ill.validate_queue({'items': [ok]}, self.entries_dir), [])
        bad = dict(ok, entries=['00001_none'], status='skipped')
        errors = ill.validate_queue({'items': [ok, dict(ok), bad]}, self.entries_dir)
        self.assertTrue(any('listed twice' in e for e in errors))
        self.assertTrue(any('does not exist' in e for e in errors))
        self.assertTrue(any('without a reason' in e for e in errors))

    def test_the_real_queue_is_valid(self):
        self.assertEqual(ill.validate_queue(), [])


if __name__ == '__main__':
    unittest.main()
