"""Check that every project link points to a real public GitHub resource."""
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.parse import urlparse
import json
import re
import sys

def check(text):
    links = re.findall(r'\]\(([^)]+)\)', text)
    projects = set()
    paths = set()
    for link in links:
        url = urlparse(link)
        parts = url.path.strip('/').split('/')
        if url.scheme != 'https' or url.netloc != 'github.com' or len(parts) < 2 or parts[0] != 'Pushpraj5732':
            raise ValueError(f'Unexpected portfolio link: {link}')
        owner, repo, *tail = parts
        base = f'/repos/{owner}/{repo}'
        if not tail:
            projects.add(repo)
            paths.add(base)
        elif tail[:2] == ['actions', 'workflows'] and len(tail) in (3, 4):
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
        request = Request('https://api.github.com' + path, headers={'User-Agent': 'portfolio-check'})
        with urlopen(request, timeout=20) as response:
            item = json.load(response)
        if isinstance(item, dict) and item.get('private'):
            raise ValueError(f'Private project: {path}')
        print('OK', path)
