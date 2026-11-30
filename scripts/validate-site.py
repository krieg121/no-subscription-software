"""Check the static release's local asset links and fragment destinations."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1] / 'site'

class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = []
        self.links = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if 'id' in attrs:
            self.ids.append(attrs['id'])
        for key in ('href', 'src'):
            if key in attrs:
                self.links.append(attrs[key])

def main():
    errors = []
    pages = {}
    for file in ROOT.rglob('*.html'):
        page = Page()
        page.feed(file.read_text(encoding='utf-8'))
        pages[file.resolve()] = page
        if len(page.ids) != len(set(page.ids)):
            errors.append(f'{file.name}: duplicate id')
    if not (ROOT / 'index.html').is_file():
        errors.append('Missing index.html')
    for file, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            target = ((ROOT / unquote(url.path).lstrip('/')) if url.path.startswith('/') else (file.parent / unquote(url.path))).resolve() if url.path else file
            if not target.is_relative_to(ROOT.resolve()) or not target.is_file():
                errors.append(f'{file.name}: missing or out-of-root link {link}')
            elif url.fragment and target in pages and unquote(url.fragment) not in pages[target].ids:
                errors.append(f'{file.name}: missing fragment {link}')
    if errors:
        raise SystemExit('\n'.join(errors))
    print(f'Validated {len(pages)} HTML page(s): local assets and fragments exist; IDs are unique.')

if __name__ == '__main__':
    main()
