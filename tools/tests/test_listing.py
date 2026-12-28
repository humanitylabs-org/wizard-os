"""wizard.md `listing:` (spec/WIZARD_MD.md "Listing", rule 8f; wizard-os#1928)."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock
import yaml

ROOT = Path(__file__).resolve().parents[2]
spec = importlib.util.spec_from_file_location('checker', ROOT / 'tools/check_wizard_md.py')
assert spec is not None and spec.loader is not None
checker = importlib.util.module_from_spec(spec)
spec.loader.exec_module(checker)

PNG = b'\x89PNG\r\n\x1a\n' + b'\0' * 20
JPEG = b'\xff\xd8\xff\xe0' + b'\0' * 20
WEBP = b'RIFF\x10\0\0\0WEBPVP8 ' + b'\0' * 20

EXISTS = 'listing file exists'
PARSES = 'listing parses as a JSON object'
VERSION = 'listing version is 1'
HEADLINE = 'listing headline is one line of 1-80 chars'
ABOUT = 'listing about is 1-3 paragraphs of 1-400 chars'
COUNT = 'listing has 2-6 screenshots'
CAPTIONS = 'listing screenshot captions are one line of 1-80 chars'
SHOTS_EXIST = 'listing screenshots exist next to the listing file'
SHOTS_TYPE = 'listing screenshots are PNG, JPEG or WebP'
SHOTS_SIZE = 'listing screenshots are at most 400 KB'
CONNECT = 'listing connect is 1-16 items with name (1-40 chars) and how (1-80)'
FACTS = 'listing has 2-6 facts with q (1-60 chars) and a (1-320)'
PERSONAL = 'listing of an app with personal_data has at least 2 facts'


class Listing(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.repo = Path(tmp.name)
        (self.repo / 'listing').mkdir()
        self.shot('inbox.png', PNG)
        self.shot('thread.webp', WEBP)
        self.doc = {
            'listing': 1,
            'headline': 'Every chat app you use, in one inbox on your Wizard.',
            'about': ['One inbox.', 'Read and reply in one place.'],
            'screenshots': [{'file': 'inbox.png', 'caption': 'One inbox'}, {'file': 'thread.webp', 'caption': 'Reply'}],
            'connect': [{'name': 'WhatsApp', 'how': 'Scan a QR code'}],
            'facts': [{'q': 'Where chats are kept', 'a': 'On your Wizard.'}, {'q': 'What your agent can see', 'a': 'Nothing.'}],
        }
        self.manifest = {'wizard': 0.2, 'id': 'listing-test', 'type': 'view', 'listing': 'listing/listing.json'}

    def shot(self, name, data):
        (self.repo / 'listing' / name).write_bytes(data)

    def failed(self, raw=None):
        """The listing rules that fail, as {name}; the listing file holds `raw` or self.doc."""
        text = json.dumps(self.doc) if raw is None else raw
        (self.repo / 'listing/listing.json').write_text(text)
        return self.check()

    def check(self):
        (self.repo / 'wizard.md').write_text('---\n' + yaml.safe_dump(self.manifest) + '---\n')
        self.rules = {n: ok for n, ok, _ in checker.check(self.repo) if n.startswith('listing')}
        return {n for n, ok in self.rules.items() if not ok}

    def test_valid(self):
        self.assertEqual(self.failed(), set())
        self.assertIn(SHOTS_SIZE, self.rules)

    def test_limits_are_inclusive(self):
        self.doc.update(headline='h' * 80, about=['a' * 400] * 3,
                        screenshots=[{'file': 'inbox.png', 'caption': 'c' * 80}] * 6,
                        connect=[{'name': 'n' * 40, 'how': 'h' * 80}] * 16, facts=[{'q': 'q' * 60, 'a': 'a' * 320}] * 6)
        self.shot('inbox.png', PNG.ljust(400_000, b'\0'))
        self.assertEqual(self.failed(), set())

    def test_connect_is_optional_and_unknown_keys_are_ignored(self):
        del self.doc['connect']
        self.doc['later'] = True
        self.assertEqual(self.failed(), set())
        self.assertNotIn(CONNECT, self.rules)

    def test_missing_file(self):
        self.assertEqual(self.check(), {EXISTS})

    def test_path_stays_inside_the_repo(self):
        self.failed()
        outside = self.repo.parent / (self.repo.name + '-outside.json')
        outside.write_text(json.dumps(self.doc))
        self.addCleanup(outside.unlink)
        (self.repo / 'link.json').symlink_to(outside)
        for value in ['../' + outside.name, str(outside), 'link.json', 'listing', '', None, 1, ['listing/listing.json']]:
            with self.subTest(value=value):
                self.manifest['listing'] = value
                self.assertEqual(self.check(), {EXISTS})

    def test_bad_json(self):
        for raw in ['{"listing": 1,', '', '[]', 'null', '[' * 200_000]:
            with self.subTest(raw=raw[:20]):
                self.assertEqual(self.failed(raw), {PARSES})

    def test_version(self):
        for value in [2, '1', True, None]:
            with self.subTest(value=value):
                self.doc['listing'] = value
                self.assertEqual(self.failed(), {VERSION})

    def test_headline(self):
        for value in ['h' * 81, '', '  ', 'two\nlines', 'bell\x07', 'line\u2028separator', None, 5]:
            with self.subTest(value=value):
                self.doc['headline'] = value
                self.assertEqual(self.failed(), {HEADLINE})

    def test_about(self):
        for value in [[], ['a'] * 4, ['a' * 401], ['tab\there'], [''], 'text', None]:
            with self.subTest(value=value):
                self.doc['about'] = value
                self.assertEqual(self.failed(), {ABOUT})

    def test_only_paragraphs_and_answers_may_break_a_line(self):
        self.doc['about'] = ['one\ntwo']
        self.doc['facts'][0]['a'] = 'one\ntwo'
        self.assertEqual(self.failed(), set())

    def test_screenshot_count(self):
        shot = self.doc['screenshots'][0]
        for value in [[shot], [shot] * 7, [], None]:
            with self.subTest(value=value):
                self.doc['screenshots'] = value
                self.assertEqual(self.failed(), {COUNT})

    def test_screenshot_caption(self):
        for value in ['c' * 81, '', 'two\nlines', None]:
            with self.subTest(value=value):
                self.doc['screenshots'][0]['caption'] = value
                self.assertEqual(self.failed(), {CAPTIONS})

    def test_screenshot_exists_next_to_the_listing(self):
        (self.repo / 'other.png').write_bytes(PNG)
        (self.repo / 'listing/link.png').symlink_to(self.repo / 'other.png')
        for value in ['gone.png', '../other.png', str(self.repo / 'other.png'), 'link.png', '', '.', None]:
            with self.subTest(value=value):
                self.doc['screenshots'][0]['file'] = value
                self.assertEqual(self.failed(), {SHOTS_EXIST})

    def test_screenshot_type_is_read_from_the_bytes(self):
        self.shot('inbox.png', JPEG)
        self.assertEqual(self.failed(), set())
        for data in [b'just text, renamed', b'', b'GIF89a' + b'\0' * 20, b'RIFF\x10\0\0\0WAVEfmt ']:
            with self.subTest(data=data[:8]):
                self.shot('inbox.png', data)
                self.assertEqual(self.failed(), {SHOTS_TYPE})

    def test_screenshot_size(self):
        for size in [400_001, 500_000]:
            with self.subTest(size=size):
                self.shot('inbox.png', PNG.ljust(size, b'\0'))
                self.assertEqual(self.failed(), {SHOTS_SIZE})

    def test_connect(self):
        row = {'name': 'WhatsApp', 'how': 'Scan'}
        for value in [[], [row] * 17, [{**row, 'name': 'n' * 41}], [{**row, 'how': 'h' * 81}], [{'name': 'x'}], ['x'], None]:
            with self.subTest(value=value):
                self.doc['connect'] = value
                self.assertEqual(self.failed(), {CONNECT})

    def test_facts(self):
        row = {'q': 'Where', 'a': 'Here'}
        for value in [[row], [row] * 7, [row, {**row, 'q': 'q' * 61}], [row, {**row, 'a': 'a' * 321}], [row, 'x'], None]:
            with self.subTest(value=value):
                self.doc['facts'] = value
                self.assertEqual(self.failed(), {FACTS})

    def test_personal_data_needs_two_facts(self):
        self.manifest['personal_data'] = 'reads your messages'
        self.assertEqual(self.failed(), set())
        self.assertIn(PERSONAL, self.rules)
        self.doc['facts'].pop()
        self.assertEqual(self.failed(), {FACTS, PERSONAL})
        self.manifest['personal_data'] = False
        self.assertEqual(self.failed(), {FACTS})

    def test_no_listing_is_a_note_not_a_failure(self):
        del self.manifest['listing']
        self.assertEqual(self.failed(), set())
        self.assertEqual(self.rules, {})
        note = 'NOTE  no listing: the Store page shows only the summary'
        for results, code in [([('x', True, '')], 0), ([('x', False, '')], 1)]:
            out = io.StringIO()
            with mock.patch.object(checker, 'check', return_value=results), \
                    mock.patch.object(sys, 'argv', ['check', str(self.repo)]), contextlib.redirect_stdout(out):
                self.assertEqual(checker.main(), code)
            self.assertIn(note, out.getvalue().splitlines())
        self.manifest['listing'] = 'listing/listing.json'
        self.check()
        self.assertEqual(checker.notes(self.repo), [])


if __name__ == '__main__':
    unittest.main()
