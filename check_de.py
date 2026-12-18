"""C03 · offline check of saved German print HTML. Run python3 check_de.py FILE.
Exit 1 means hold. Exit 0 still needs runtime, privacy and fulfillment review.
Only checks the known gallery URL convention. Never prints URLs or visitor data.
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

PAGE = "https://example.invalid/de/prints.html"


class Review(HTMLParser):
    def __init__(self):
        super().__init__()
        self.groups = []
        self.packs = self.social = 0
        self.label = None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a":
            host = urlsplit(a.get("href") or "").hostname or ""
            self.social += host == "instagram.com" or host.endswith(".instagram.com")
            self.label = [] if host == "buy.stripe.com" else None
        if tag in ("img", "source") and "srcset" in a:
            urls = re.findall(r"(?:^|,\s*)([^\s,]+)\s+\d+w(?=\s*(?:,|$))",
                              (a["srcset"] or "").strip())
            self.groups.append(urls)

    def handle_data(self, data):
        if self.label is not None:
            self.label.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self.label is not None:
            self.packs += bool(re.search(r"\b(?:3|6)\s+Fotos\b", "".join(self.label)))
            self.label = None


def inspect(html):
    parser = Review()
    parser.feed(html)
    parser.close()
    urls = [urljoin(PAGE, u) for group in parser.groups for u in group]
    wrong = sum(not u.startswith("https://example.invalid/photos-v2/") for u in urls)
    shape = len(parser.groups) == 11 and all(len(g) == 3 for g in parser.groups)
    print(len(parser.groups), len(urls), wrong, parser.packs, parser.social)
    return int(not shape or wrong or parser.packs or parser.social)


if __name__ == "__main__":
    sys.exit(inspect(Path(sys.argv[1]).read_text(encoding="utf-8")))
