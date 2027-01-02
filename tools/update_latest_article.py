"""Refresh the three homepages from the most recently published Article.

Run before publishing any new article: python tools/update_latest_article.py
Ordinary articles are ordered by datePublished. Explicit editorial selections
may include an updated guide, labelled as updated without changing its publication date.
"""
import argparse
import html
from html.parser import HTMLParser
import json
import os
from pathlib import Path
import re
from urllib.parse import urlsplit, unquote
import xml.etree.ElementTree as ET


MEMORY_REGION_PREFIXES = tuple('/' + region.casefold() + '/' for region in (
    'Auvergne-Rhone-Alpes', 'Bourgogne-Franche-Comte', 'Bretagne',
    'Centre-Val-de-Loire', 'Corse', 'Grand-Est', 'Hauts-de-France',
    'Ile-de-France', 'Normandie', 'Nouvelle-Aquitaine', 'Occitanie',
    'Pays-de-la-Loire', 'Provence-Alpes-Cote-dAzur',
))
NYONS_MEMORY_PREFIX = '/auvergne-rhone-alpes/drome/nyons/'


class Page(HTMLParser):
    def __init__(self, source):
        super().__init__(convert_charrefs=True)
        self.images, self.data, self.capture, self.buffer = [], [], False, []
        # Prepared partner cards are site chrome, not candidates for the
        # photograph and its dimensions on the latest-article card.
        self.feed(re.sub(r'<!-- nyons-layout-partners:start -->.*?<!-- nyons-layout-partners:end -->', '', source, flags=re.S))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'img':
            self.images.append(attrs)
        if tag == 'script' and attrs.get('type') == 'application/ld+json':
            self.capture, self.buffer = True, []

    def handle_data(self, value):
        if self.capture:
            self.buffer.append(value)

    def handle_endtag(self, tag):
        if tag == 'script' and self.capture:
            self.capture = False
            try:
                self.data.append(json.loads(''.join(self.buffer)))
            except json.JSONDecodeError:
                pass


def objects(value):
    if isinstance(value, dict):
        yield value
        for child in value.values():
            yield from objects(child)
    elif isinstance(value, list):
        for child in value:
            yield from objects(child)


def is_nyons_article(path, headline):
    """Only identify the article's subject, never a Nyons mention in its body."""
    if path.casefold().startswith(NYONS_MEMORY_PREFIX):
        return True
    if path.casefold().startswith(MEMORY_REGION_PREFIXES + ('/a-faire-autour-de-nyons/', '/restaurants-autour-nyons/')):
        return False
    # A site's name at the end of a title is not the article's location.
    subject = re.split(r'\s*[|–—]\s*Vivre\s+à\s+Nyons\b', html.unescape(headline), flags=re.I)[0]
    if re.search(r'\b(?:autour|alentours|proximité|près|proche)\s+(?:de\s+)?Nyons\b', subject, re.I):
        return False
    slug = unquote(urlsplit(path).path.rstrip('/').rsplit('/', 1)[-1])
    return bool(re.search(r'(?<![a-z])nyons(?:ais|aise|aises)?(?![a-z])', subject + ' ' + slug, re.I))


def update(root):
    sitemap = ET.parse(root / 'sitemap.xml')
    positions = {urlsplit(e.text).path: i for i, e in enumerate(sitemap.iter('{http://www.sitemaps.org/schemas/sitemap/0.9}loc'))}
    selection_file = root / 'tools/home-editorial-updates.json'
    selection = json.loads(selection_file.read_text(encoding='utf-8')) if selection_file.exists() else {}
    selected_updates = set(selection.get('paths', []))
    excluded_paths = set(selection.get('excluded_paths', []))
    # Explicit owner selections may cover nearby facilities useful to Nyons residents.
    included_paths = set(selection.get('included_paths', []))
    alias_file = root / 'tools/duplicate-canonical-map.json'
    secondary_paths = {urlsplit(p['source']).path for p in json.loads(alias_file.read_text(encoding='utf-8'))['pairs']} if alias_file.exists() else set()
    candidates = []
    for directory, subdirs, files in os.walk(root):
        subdirs[:] = [name for name in subdirs if name not in {'.git', '.github', 'assets', 'tools', 'vivreanyons-test', 'banniere-nyons', '_pont_upload'}]
        if 'index.html' not in files or Path(directory) == root:
            continue
        file = Path(directory) / 'index.html'
        page = Page(file.read_text(encoding='utf-8'))
        path = '/' + file.parent.relative_to(root).as_posix() + '/'
        # An inclusion cannot override the owner's exclusion of memory stories
        # about other towns. Selected Nyons stories remain eligible.
        if path.casefold().startswith(MEMORY_REGION_PREFIXES) and not (
            path.casefold().startswith(NYONS_MEMORY_PREFIX) and path in included_paths
        ):
            continue
        if path in secondary_paths or path in excluded_paths:
            continue
        for item in objects(page.data):
            kind = item.get('@type')
            if not (kind == 'Article' or isinstance(kind, list) and 'Article' in kind):
                continue
            published = item.get('datePublished', '')
            selected_update = path in selected_updates
            if selected_update:
                published = item.get('dateModified', '') or selection.get('update_dates', {}).get(path, '')
            if not re.fullmatch(r'\d{4}-\d{2}-\d{2}(?:T.*)?', published):
                continue
            headline, description = item.get('headline'), item.get('description')
            if not headline or not description or not (path in included_paths or is_nyons_article(path, headline)):
                continue
            sections = item.get('articleSection', [])
            sections = sections if isinstance(sections, list) else [sections]
            if any('mémoire de france' in str(section).casefold() for section in sections) and not is_nyons_article(path, headline):
                continue
            images = item.get('image', [])
            images = images if isinstance(images, list) else [images]
            image_paths = [urlsplit(image.get('url', '') if isinstance(image, dict) else image).path for image in images]
            photo = next((image for image in page.images if urlsplit(image.get('src', '')).path in image_paths and image.get('alt')), None)
            candidates.append((published, positions.get(path, -1), path, headline, description, photo, selected_update))
    if not candidates:
        raise ValueError('No dated Article found; homepages were not changed.')
    main = root / 'index.html'
    main_source = main.read_text(encoding='utf-8')
    # Remove the separate guide card: the owner requested the ordinary article list.
    main_source = re.sub(r'<section class="home-section" id="emploi-nyons-accueil"[^>]*>.*?</section>\s*', '', main_source, flags=re.S)
    if '<!-- HOME_LATEST_START -->' in main_source:
        # The redesigned homepage is the only page authorized for this update.
        cards = []
        for published, _, path, headline, description, photo, selected_update in sorted(candidates, key=lambda item: (item[0][:10], item[6], item[:3]), reverse=True)[:5]:
            if not photo:
                raise ValueError('Missing article photograph: ' + path)
            year, month, day = published[:10].split('-')
            months = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
            date = f'{int(day)} {months[int(month)-1]} {year}'
            if selected_update:
                date = 'Mis à jour le ' + date
            escape = lambda value: html.escape(str(value), quote=True)
            dimensions = ''.join(f' {key}="{escape(photo[key])}"' for key in ['width', 'height'] if key in photo)
            brief = description if len(description) <= 180 else description[:179].rsplit(' ', 1)[0] + '…'
            cards.append(f'<article class="home-latest-card"><a href="{escape(path)}"><img src="{escape(urlsplit(photo["src"]).path)}" alt="{escape(photo["alt"])}"{dimensions} loading="lazy" decoding="async"><div><time datetime="{escape(published[:10])}">{date}</time><h3>{escape(headline)}</h3><p>{escape(brief)}</p></div></a></article>')
        block = '<section class="home-section" id="derniers-articles"><div class="home-section-head"><div><div class="kicker">À lire</div><h2>Les derniers articles de Papy</h2></div></div><div class="home-latest-grid" data-home-latest>' + ''.join(cards) + '</div></section>'
        main_source, count = re.subn(r'<!-- HOME_LATEST_START -->.*?<!-- HOME_LATEST_END -->', lambda _: '<!-- HOME_LATEST_START -->' + block + '<!-- HOME_LATEST_END -->', main_source, count=1, flags=re.S)
        if count != 1:
            raise ValueError('Missing homepage latest article markers')
        main.write_text(main_source, encoding='utf-8')
        print('Refreshed the five published articles on the main homepage only.')
        return
    published, _, path, headline, description, photo, selected_update = max(candidates, key=lambda item: item[:3])
    if not photo:
        raise ValueError('Missing latest article image with alt: ' + path)
    year, month, day = published[:10].split('-')
    months = ['janvier', 'février', 'mars', 'avril', 'mai', 'juin', 'juillet', 'août', 'septembre', 'octobre', 'novembre', 'décembre']
    date = f'{int(day)} {months[int(month)-1]} {year}'
    escape = lambda value: html.escape(str(value), quote=True)
    for prefix in ['', '/vivreanyons-test', '/banniere-nyons/vivreanyons-test']:
        file = root / prefix.lstrip('/') / 'index.html'
        source = file.read_text(encoding='utf-8')
        image_path = urlsplit(photo['src']).path
        dimensions = ''.join(f' {key}="{escape(photo[key])}"' for key in ['width', 'height'] if key in photo)
        card = f'''<section class="new-article" aria-labelledby="new-article-title" data-latest-article="{escape(path)}">
<div><div class="kicker">Dernier article · <time datetime="{escape(published[:10])}">{date}</time></div>
<h2 id="new-article-title"><a class="new-article-link" href="{escape(prefix + path)}">{escape(headline)}</a></h2>
<p>{escape(description)}</p></div>
<a href="{escape(prefix + path)}" tabindex="-1" aria-hidden="true"><img src="{escape(prefix + image_path)}" alt="{escape(photo['alt'])}"{dimensions} decoding="async"></a>
</section>'''
        source, count = re.subn(r'<section class="new-article"[^>]*>.*?</section>', lambda match: card, source, count=1, flags=re.S)
        if count != 1:
            raise ValueError('Cannot find latest-article card: ' + str(file))
        if '.new-article h2 a{' not in source:
            source = source.replace('.new-article-link{font-weight:800}', '.new-article-link{font-weight:800}.new-article h2 a{color:inherit;text-decoration:none}.new-article h2 a:hover,.new-article h2 a:focus-visible{text-decoration:underline;text-underline-offset:4px}')
        file.write_text(source, encoding='utf-8')
    print(f'Latest article: {published[:10]} — {headline} ({path})')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--root', type=Path, default=Path(__file__).resolve().parents[1])
    update(parser.parse_args().root.resolve())
