#!/bin/bash
# Morning refresh 2026-12-11: apply patch + labels + fallback + smoke + push.
# Run under the shared git lock: python3 scripts/git_lock.py -- bash scripts/morning-apply-2026-12-11.sh
set -e
cd /home/hatch/workspace/StockSite
git pull --ff-only
python3 scripts/update-data.py /tmp/patch.json
python3 scripts/morning-labels-2026-12-11.py
python3 scripts/refresh-embedded-fallback.py
cd /home/hatch/workspace/goals/stock-watchlist-website/hidden_files/smoke
node boot.js
cd /home/hatch/workspace/StockSite
python3 - <<'EOF'
from html.parser import HTMLParser
class P(HTMLParser):
    def __init__(self):
        super().__init__()
        self.depth = 0
        self.bad = []
    def handle_starttag(self, tag, attrs):
        if tag == 'section':
            self.depth += 1
    def handle_endtag(self, tag):
        if tag == 'section':
            self.depth -= 1
            if self.depth < 0:
                self.bad.append('extra close')
p = P()
p.feed(open('index.html').read())
print('section depth at EOF:', p.depth, 'bad:', p.bad)
assert p.depth == 0, 'unbalanced <section>'
EOF
git add data.json index.html app.js scripts/morning-patch-2026-12-11.py scripts/morning-labels-2026-12-11.py scripts/morning-apply-2026-12-11.sh
git commit -m "Morning refresh 2026-12-11"
git push origin main
