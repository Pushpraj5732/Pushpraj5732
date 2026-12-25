"""Check that every project link points to a real public GitHub resource."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse, unquote
from html.parser import HTMLParser
import json
import re
import sys
from xml.etree import ElementTree


class Cards(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        fields = dict(attrs)
        if tag == 'a' and 'href' in fields:
            self.links.append(fields['href'])
        if tag == 'img':
            source = fields.get('src', '')
            if not re.fullmatch(r'\./art/[a-z-]+\.svg', source) or not fields.get('alt'):
                raise ValueError(f'Expected a local SVG with alt text: {source}')
            file = Path(__file__).parent / source
            if ElementTree.parse(file).getroot().tag != '{http://www.w3.org/2000/svg}svg':
                raise ValueError(f'Invalid SVG: {source}')

class Anchors(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()

    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name == 'id' and value:
                self.ids.add(value)


def check_anchor(html, fragment):
    parser = Anchors()
    parser.feed(html)
    if not {fragment, 'user-content-' + fragment} & parser.ids:
        raise ValueError(f'Missing README section: #{fragment}')


def check(text):
    cards = Cards()
    cards.feed(text)
    links = cards.links + re.findall(r'\]\(([^)]+)\)', text)
    projects = set()
    paths = set()
    for link in links:
        url = urlparse(link)
        parts = url.path.strip('/').split('/')
        if url.scheme != 'https' or url.netloc != 'github.com' or len(parts) < 2 or parts[0] != 'Pushpraj5732':
            raise ValueError(f'Unexpected portfolio link: {link}')
        owner, repo, *tail = parts
        base = f'/repos/{owner}/{repo}'
        if url.fragment:
            if tail:
                raise ValueError(f'Unsupported section link: {link}')
            paths.add(base + '/readme#' + unquote(url.fragment))
        if not tail:
            projects.add(repo)
            paths.add(base)
        elif tail[:2] == ['actions', 'workflows'] and (len(tail) == 3 or tail[3:] == ['badge.svg']):
            paths.add(base + '/actions/workflows/' + tail[2])
        elif tail[0] in ('tree', 'blob') and len(tail) > 2:
            paths.add(base + '/contents/' + '/'.join(tail[2:]) + '?ref=' + tail[1])
        else:
            raise ValueError(f'Unrecognized project path: {link}')
    if len(projects) < 3:
        raise ValueError('Expected at least three featured projects')
    return sorted(paths)

if __name__ == '__main__':
    paths = check(Path(__file__).with_name('README.md').read_text(encoding='utf-8'))
    for path in paths:
        if '--preview' in sys.argv and path.startswith('/repos/Pushpraj5732/Pushpraj5732/'):
            continue
        resource, _, fragment = path.partition('#')
        headers = {'User-Agent': 'portfolio-check'}
        if fragment:
            headers['Accept'] = 'application/vnd.github.html+json'
        request = Request('https://api.github.com' + resource, headers=headers)
        with urlopen(request, timeout=20) as response:
            if fragment:
                check_anchor(response.read().decode('utf-8'), fragment)
            else:
                item = json.load(response)
                if isinstance(item, dict) and item.get('private'):
                    raise ValueError(f'Private project: {path}')
        print('OK', path)
