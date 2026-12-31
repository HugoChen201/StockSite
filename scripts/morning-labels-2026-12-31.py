#!/usr/bin/env python3
"""Apply Dec 31, 2026 morning-refresh UI date labels to index.html."""
from pathlib import Path
p=Path.home()/"workspace"/"StockSite"/"index.html"
html=p.read_text()
RUN_STAMP="Dec 31, 2026 7:40 AM ET"; SCREEN_STAMP="Dec 31, 2026 7:30 AM ET"
def rep(old,new):
    global html
    assert html.count(old)==1,f"{old[:60]}: {html.count(old)}"
    html=html.replace(old,new)
rep("19 ranked setups: December 30 Finviz screen plus Hugo swing watch (AMZN, ANET, PLTR, SNOW, MCHP), with trigger/invalidation levels.",
    "15 ranked setups from the December 31 Finviz screen, with verified front-month options activity.")
rep('<div class="pane-stamp"><strong>Updated Dec 30, 2026 7:30 AM ET</strong><br><span class="morning-tag">Intraday scan</span></div>',
    f'<div class="pane-stamp"><strong>Updated {SCREEN_STAMP}</strong><br><span class="morning-tag">Intraday scan</span></div>')
rep('<div class="pane-stamp"><strong>Updated Dec 30, 2026 7:45 AM ET</strong><br><span class="morning-tag" data-i18n="closingSnapshot">Closing snapshot</span></div>',
    f'<div class="pane-stamp"><strong>Updated {RUN_STAMP}</strong><br><span class="morning-tag" data-i18n="closingSnapshot">Closing snapshot</span></div>')
rep('<div class="calendar-source"><strong>Updated Dec 30, 2026 7:45 AM ET</strong>',
    f'<div class="calendar-source"><strong>Updated {RUN_STAMP}</strong>')
rep("Dec 30, 2026 – Jan 5, 2027 window","Dec 31, 2026 – Jan 6, 2027 window")
rep("Updated Dec 30, 2026 · optioncharts.io 30-day IV readings (17 of 63 refreshed; 46 carried last-good); stale source pages are flagged in ticker detail",
    "Updated Dec 31, 2026 · optioncharts.io 30-day IV readings (61 of 63 refreshed; 2 carried last-good); stale source pages are flagged in ticker detail")
assert "Updated Dec 30, 2026" not in html
assert "December 30 Finviz screen" not in html
p.write_text(html)
print("labels applied:",RUN_STAMP,SCREEN_STAMP)
