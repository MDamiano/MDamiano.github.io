"""Regenerate the publications page and BibTeX file. Python 3, standard library only."""
import argparse
import json
import re
from html import escape
from pathlib import Path
from tempfile import NamedTemporaryFile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent
SITE = ROOT.parent
FIELDS = ('year', 'month', 'journal', 'booktitle', 'volume', 'number', 'pages', 'doi', 'eprint', 'archiveprefix')


def markup(value):
    # Allow the bibliography's emphasis and chemical subscripts, but no attributes.
    return ''.join(s if re.fullmatch(r'</?(?:strong|sub|sup|em|i)>', s) else escape(s, quote=False)
                   for s in re.split(r'(</?(?:strong|sub|sup|em|i)>)', value)).replace('&amp;mu;', '&mu;')


def link(url, label):
    u = urlsplit(url)
    if u.scheme not in ('http', 'https') or not u.hostname:
        raise ValueError('Invalid publication URL: ' + url)
    return f'<a href="{escape(url)}">{escape(label, quote=False)}</a>'


def bibtex(e):
    if not re.fullmatch(r'[a-zA-Z]+', e['entry_type']):
        raise ValueError('Invalid entry type for ' + e['cite_key'])
    author_field = 'author_literal' if 'author_literal' in e else 'authors_bibtex'
    for field in ('title', 'year', 'month', 'link_url', 'authors_html', author_field):
        value = e.get(field)
        if value is None or (isinstance(value, str) and not value.strip()):
            raise ValueError('Empty ' + field + ' for ' + e['cite_key'])
        if field not in ('year', 'month') and not isinstance(value, str):
            raise ValueError('Invalid ' + field + ' for ' + e['cite_key'])
    for field in ('title', 'author_literal', 'authors_bibtex', 'link_url') + FIELDS:
        value = str(e.get(field, ''))
        if field == 'author_literal' and field in e:
            value = value.strip(' \t')
            if not (value.startswith('{') and value.endswith('}') and re.search(r'[^{}\s]', value)):
                raise ValueError('Invalid author_literal for ' + e['cite_key'])
            value = value[1:-1]  # Check brace balance inside the enclosing pair.
        depth = 0
        for char in value:
            depth += (char == '{') - (char == '}')
            if depth < 0 or char in '\r\n':
                raise ValueError('Invalid ' + field + ' for ' + e['cite_key'])
        if depth:
            raise ValueError('Unbalanced braces in ' + e['cite_key'])
    author = e['author_literal'] if 'author_literal' in e else '{ ' + e['authors_bibtex'] + ' }'
    fields = ['author = ' + author]
    for key in ('title',) + FIELDS + ('link_url',):
        if key not in e:
            continue
        name = {'link_url': 'url', 'archiveprefix': 'archivePrefix'}.get(key, key)
        fields.append(name + ' = { ' + str(e[key]) + ' }')
    return '\n@' + e['entry_type'] + '{ ' + e['cite_key'] + ',\n  ' + ',\n  '.join(fields) + '\n}'


def render(data):
    stats = data['stats']
    metrics = ['<div class="metrics">']
    for key, label in [('refereed_publications', 'Refereed publications'), ('first_author_papers', 'First-author papers'), ('h_index', 'h-index (Google Scholar)')]:
        metrics.append(f'<span><strong>{int(stats[key])}</strong> {label}</span>')
    metrics.append('</div>')
    rows, bib, seen = [], [], set()
    for section in data['sections']:
        sid = escape(section['id'])
        rows.append(f'<section class="bibliography__section" aria-labelledby="{sid}"> <h2 id="{sid}">{escape(section["title"], quote=False)}</h2> <ol reversed="">')
        for e in section['entries']:
            key = e['cite_key']
            if key in seen or not re.fullmatch(r'[a-zA-Z0-9._:+-]+', key):
                raise ValueError('Duplicate or invalid citation key: ' + key)
            seen.add(key)
            bib.append(bibtex(e))
            title = markup(e.get('title_html') or e['title'])
            authors = markup(e['authors_html'])
            links = [link(e['link_url'], e['link_label'])]
            links.extend(link(i['url'], i['label']) for i in e.get('additional_links', []))
            date = escape(e['display_date'], quote=False)
            rows.append(f'<li id="{key}"> <div class="bibliography__row"> <div> <h3>{title}</h3> <p class="bibliography__authors">{authors}</p> </div> <div class="bibliography__references"> <span>{date}</span> {" ".join(links)} </div> </div> </li>')
        rows.append('</ol> </section>')
    if not bib:
        raise ValueError('Empty bibliography')
    page = (ROOT / 'publications.template.html').read_text(encoding='utf-8')
    for marker, values in [('%%METRICS%%', metrics), ('%%ENTRIES%%', rows)]:
        if page.count(marker) != 1:
            raise ValueError('Missing or duplicate template marker: ' + marker)
        page = page.replace(marker, '\n'.join(values))
    return {SITE / 'publications/index.html': page, SITE / 'damiano.bib': ''.join(bib)}


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--check', action='store_true', help='Check generated files without writing')
    args = cli.parse_args()
    data = json.loads((ROOT / 'publications.json').read_text(encoding='utf-8'))
    for path, text in render(data).items():
        if args.check:
            if not path.is_file() or path.read_bytes() != text.encode('utf-8'):
                raise SystemExit('Outdated: ' + str(path))
        else:
            if path.is_file() and path.read_bytes() == text.encode('utf-8'):
                continue
            with NamedTemporaryFile(dir=path.parent, delete=False) as handle:
                tmp = Path(handle.name)
                handle.write(text.encode('utf-8'))
            tmp.chmod(0o644)
            tmp.replace(path)
    print(sum(len(s['entries']) for s in data['sections']), 'publications:', 'verified' if args.check else 'generated')
