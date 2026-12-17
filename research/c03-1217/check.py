"""Run python3 check.py de/prints.html on a saved German page. No network."""
from html.parser import HTMLParser
from urllib.parse import urljoin, urlsplit
from pathlib import Path
import sys

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.bad = []
        self.cards = 0

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if tag == 'img' and 'photos-v2/' in d.get('srcset', ''):
            self.cards += 1
            for item in d['srcset'].split(','):
                path = urljoin('/de/prints.html', item.strip().split()[0])
                if not path.startswith('/photos-v2/'):
                    self.bad.append(('path', self.getpos(), path))
        if tag == 'a':
            u = urlsplit(d.get('href') or '')
            if u.hostname == 'buy.stripe.com' and u.path.endswith(('bjW09', 'bjW0a')):
                self.bad.append(('unselected bundle', self.getpos()))
            if u.hostname in ('instagram.com','www.instagram.com') or u.scheme in ('mailto','tel'):
                self.bad.append(('identity review', self.getpos()))

if __name__ == '__main__':
    a = Audit()
    a.feed(Path(sys.argv[1]).read_text(encoding='utf-8'))
    if a.cards != 11:
        a.bad.append(('review changed inventory', a.cards))
    print(*a.bad, sep='\n')
    sys.exit(bool(a.bad))
