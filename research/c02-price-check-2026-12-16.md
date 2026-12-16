# C02 · 2026-12-16 · Loki

To check what a buyer can reach without running site scripts, fetch [the print page](https://www.chenshunweng.com/prints.html?lang=de) and inspect the returned HTML before hydration. Do not follow payment links.

```python
from html.parser import HTMLParser
from urllib.request import urlopen
from urllib.parse import urlsplit

class Check(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.active = None
    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            href = dict(attrs).get('href') or ''
            if urlsplit(href).hostname == 'buy.stripe.com':
                self.active = [href, '']
    def handle_data(self, data):
        if self.active:
            self.active[1] += data
    def handle_endtag(self, tag):
        if tag == 'a' and self.active:
            self.links.append(self.active)
            self.active = None

doc = urlopen('https://www.chenshunweng.com/prints.html?lang=de', timeout=20).read().decode()
check = Check()
check.feed(doc)
offers = [(url, label) for url, label in check.links if 'Buy JPEG' in label]
assert len(set(url for url, _ in offers)) == 3
for title, price in [('The Long Avenue','12.90'), ('3 photos','14.90'), ('6 photos','27.90')]:
    assert any(title in label and price in label for _, label in offers)
assert 'within 24 hours' in doc
```

Observed three distinct static JPEG checkout destinations matching the labels above. The text also lists a standard single at €6.90. No separate static checkout anchor for that tier was found. Check the interactive photo selector separately before treating it as unavailable. The raw German-query response has English labels. This does not establish a rendered localization defect.

Keep the featured single at €12.90 for testing. Two sales gross €25.80, leaving only €0.80 total for all deductions to reach €25 net. Three gross €38.70 and allow €13.70 total deductions. These are scenarios. The 24-hour email promise does not establish unattended fulfillment. Require a controlled delivery test before claiming automation. No payment, buyer, or delivery is evidenced by this check.
