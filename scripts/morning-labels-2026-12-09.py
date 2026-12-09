#!/usr/bin/env python3
"""Apply Dec 9, 2026 morning-refresh UI date labels to index.html.

Screen is FRESH this run (live-browser Finviz fetch 7:28 AM ET, 61
results, 13 ranked), so the Potential Trades pane stamp and tradesDesc move
to Dec 9 too. Internals/calendar stamps use the run stamp (7:45 AM ET,
matching ASOF in data.json).
"""
from pathlib import Path

p = Path.home() / "workspace" / "StockSite" / "index.html"
html = p.read_text()
RUN_STAMP = "Dec 9, 2026 7:45 AM ET"
SCREEN_STAMP = "Dec 9, 2026 7:28 AM ET"

# Potential Trades pane: tradesDesc paragraph.
old_desc = ("15 ranked setups from the December 8 Finviz screen, with "
            "verified front-month options activity.")
assert html.count(old_desc) == 1, f"tradesDesc: {html.count(old_desc)}"
html = html.replace(old_desc,
                    "13 ranked setups from the December 9 Finviz screen, "
                    "with verified front-month options activity.")

# Potential Trades pane stamp (context: "Intraday scan" tag follows).
old_trades = ('<div class="pane-stamp"><strong>Updated Dec 8, 2026 7:28 AM ET'
              '</strong><br><span class="morning-tag">Intraday scan</span></div>')
assert html.count(old_trades) == 1, f"trades stamp ctx: {html.count(old_trades)}"
html = html.replace(old_trades, old_trades.replace(
    "Updated Dec 8, 2026 7:28 AM ET", f"Updated {SCREEN_STAMP}"))

# Market Internals pane stamp (context: "Closing snapshot" tag follows).
old_int = ('<div class="pane-stamp"><strong>Updated Dec 8, 2026 7:41 AM ET'
           '</strong><br><span class="morning-tag" '
           'data-i18n="closingSnapshot">Closing snapshot</span></div>')
assert html.count(old_int) == 1, f"internals stamp ctx: {html.count(old_int)}"
html = html.replace(old_int, old_int.replace(
    "Updated Dec 8, 2026 7:41 AM ET", f"Updated {RUN_STAMP}"))

# Earnings calendar stamp (context: calendar-source div).
old_cal = '<div class="calendar-source"><strong>Updated Dec 8, 2026 7:41 AM ET</strong>'
assert html.count(old_cal) == 1, f"calendar stamp ctx: {html.count(old_cal)}"
html = html.replace(old_cal, old_cal.replace(
    "Updated Dec 8, 2026 7:41 AM ET", f"Updated {RUN_STAMP}"))

# 7-day window text.
old_win = "Dec 8 \u2013 Dec 14, 2026 window"
assert html.count(old_win) == 1, f"window: {html.count(old_win)}"
html = html.replace(old_win, "Dec 9 \u2013 Dec 15, 2026 window")

# Overview IV note.
old_iv = ("Updated Dec 8, 2026 \u00b7 optioncharts.io 30-day IV readings "
          "(62 of 63 refreshed; 1 carried last-good); stale source pages are "
          "flagged in ticker detail")
assert html.count(old_iv) == 1, f"iv note: {html.count(old_iv)}"
html = html.replace(old_iv,
                    "Updated Dec 9, 2026 \u00b7 optioncharts.io 30-day IV readings "
                    "(62 of 63 refreshed; 1 carried last-good); stale source "
                    "pages are flagged in ticker detail")

# Final sanity: no Dec 8 stamps left in the four stamp spots.
assert "Updated Dec 8, 2026" not in html, "stale Dec 8 stamp remains"
assert "December 8 Finviz screen" not in html, "stale tradesDesc remains"
assert "Dec 8 \u2013 Dec 14, 2026 window" not in html, "stale window remains"
p.write_text(html)
print("labels applied: RUN_STAMP", RUN_STAMP, "| SCREEN_STAMP", SCREEN_STAMP)
