"""Offline checks for the static portfolio. Run with python3 -I -S .site/test_site.py."""
import copy
import json
import re
import runpy
import unittest
import xml.etree.ElementTree as ET
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urljoin, urlsplit

TOOLS = Path(__file__).resolve().parent
ROOT = TOOLS.parent
PAGE = ROOT / 'publications/index.html'
BIB = ROOT / 'damiano.bib'
DATA = json.loads((TOOLS / 'publications.json').read_text(encoding='utf-8'))
render = runpy.run_path(str(TOOLS / 'update_publications.py'))['render']


class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.ids = set()
        self.urls = []
        self.feed(path.read_text(encoding='utf-8'))
        self.close()

    def handle_starttag(self, tag, attrs):
        for name, val in attrs:
            if name == 'id':
                self.ids.add(val)
            if name in ('src', 'href') and val:
                self.urls.append(val)


class Site(unittest.TestCase):
    def test_pages(self):
        self.assertTrue((ROOT / '.nojekyll').exists())
        files = ['index.html', '404.html'] + [f'{name}/index.html' for name in
                 ('about', 'publications', 'projects', 'ExoReL', 'ExoTR', 'tags', 'blog')]
        pages = {ROOT / p: Links(ROOT / p) for p in files}
        for page, links in pages.items():
            text = page.read_text(encoding='utf-8')
            self.assertIn('<footer', text)
            self.assertNotIn('Built with', text)
            self.assertNotIn('jekyllrb.com', text)
            self.assertNotIn('%%ENTRIES%%', text)
            for href in links.urls:
                u = urlsplit(urljoin('https://mdamiano.github.io/' + page.relative_to(ROOT).as_posix(), href))
                if u.hostname != 'mdamiano.github.io':
                    continue
                target = (ROOT / unquote(u.path).lstrip('/')).resolve()
                target.relative_to(ROOT)
                if target.is_dir():
                    target /= 'index.html'
                self.assertTrue(target.is_file(), (page, href))
                if u.fragment and target in pages:
                    self.assertIn(unquote(u.fragment), pages[target].ids, (page, href))
        self.assertTrue(ET.parse(ROOT / 'feed.xml').findall('{http://www.w3.org/2005/Atom}entry'))

    def test_publications(self):
        files = render(DATA)
        for path, text in files.items():
            self.assertEqual(path.read_bytes(), text.encode('utf-8'), str(path))
        keys = [e['cite_key'] for section in DATA['sections'] for e in section['entries']]
        self.assertEqual(re.findall(r'<li id="([^"]+)"', files[PAGE]), keys)
        self.assertEqual(re.findall(r'(?m)^@\w+\{ ([^,]+),', files[BIB]), keys)

    def test_metric_only(self):
        data = copy.deepcopy(DATA)
        data['stats']['h_index'] += 1
        self.assertNotEqual(render(data)[PAGE], render(DATA)[PAGE])
        self.assertEqual(render(data)[BIB], render(DATA)[BIB])

    def test_required_publication_fields(self):
        for field in ('year', 'month', 'title', 'link_url', 'authors_html', 'authors_bibtex'):
            for value in (None, '', ' \t ', ...):
                with self.subTest(field=field, value=value):
                    data = copy.deepcopy(DATA)
                    entry = data['sections'][0]['entries'][0]
                    entry.pop('author_literal', None)
                    if value is ...:
                        entry.pop(field, None)
                    else:
                        entry[field] = value
                    with self.assertRaises(ValueError):
                        render(data)

    def test_invalid_author_literal_cannot_fall_back_to_byline(self):
        for literal in (None, '', '  ', '{}', '{  }', 'The Team', '{A} and {B}'):
            with self.subTest(literal=literal):
                data = copy.deepcopy(DATA)
                entry = data['sections'][0]['entries'][0]
                entry['authors_bibtex'] = 'Smith, A.'
                entry['author_literal'] = literal
                with self.assertRaises(ValueError):
                    render(data)

    def test_reject_bad_input(self):
        for changes in ({'link_url': 'javascript:invalid'}, {'entry_type': 'article{bad'},
                        {'cite_key': DATA['sections'][0]['entries'][1]['cite_key']}):
            with self.subTest(changes=changes):
                data = copy.deepcopy(DATA)
                data['sections'][0]['entries'][0].update(changes)
                with self.assertRaises(ValueError):
                    render(data)


if __name__ == '__main__':
    unittest.main()
