#!/usr/bin/env python3
"""Close patch 2026-12-11: final closing internals for Dec 11, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 702.84, 10:00 bar close
  702.35 (-0.0697%), 15:00 bar close 707.12, close 705.29 (-0.2595% last
  hour). SMI = 998.72 +0.0697 -0.2595 = 998.53 (-0.19). Daily close
  agrees (705.29). SPY +0.25% on the day (703.50 -> 705.29), small bounce
  after the Dec 10 selloff.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 23.25 (-11.36% vs 26.23 Dec 10),
  VIX3M 24.22 (-6.23% vs 25.83), ratio 1.04 - back to contango.
  Supersedes the 3:55 PM 5-min intraday values (23.61/24.44, whose
  prev-close fields were stale: spotPrev 20.73 / threeMonthPrev 22.08
  were Dec 9 closes).
- Breadth (Barchart live browser, 17:00-17:02 ET): $S5FI 40.35 (prev
  41.31 matches stored Dec 10), $S5TH 49.10 (prev 50.89 matches);
  $ADRN 1.03 / $ADDN +30 (918 adv / 888 dec, internally consistent;
  prev closes 0.11 / -1,450 match stored; FLAG: first-load snapshots
  showed $ADRN prev close 1.00 and $ADDN +31 - later 16:52 ET snapshots
  kept, prev closes match stored and counts agree); highs/lows Overall
  30/417, NYSE 9/136, Nasdaq 20/256, Arca 1/25 (Last Updated
  12/11/2026 16:52 ET, reload identical).
- YCharts P/C re-verified (text fetch crawled Dec 11 21:59 UTC): Dec 10
  finals still latest (0.63/0.95/0.83), Dec 9/8 rows match stored - no
  restatement. Dec 11 finals due 20:00 EST - carried Dec 10.
- Fear & Greed 24 Extreme Fear Dec 11 (TickStock/FearGreedFlow mirror of
  CNN, as of Dec 11 4:24 PM ET; previous close 24 = stored Dec 10,
  1 week ago 34, 1 month ago 36).
- Flows carried Dec 9 session: ETF Action Dec 11 posted only a volume
  report and a Dec 10-session recap (text fetch crawled Dec 11 22:00
  UTC) - no Dec 10-session flows table yet. Dec 9-session values
  (SPY -$1.67B, QQQ +$2.05B, IWM +$0.39B) carried, marked unavailable.
- AAII carried: week ending Dec 9 already in data (next Thu Dec 17).
"""
import copy
import json

REPO = "/home/hatch/workspace/StockSite"
with open(f"{REPO}/data.json") as f:
    data = json.load(f)

mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- VIX term structure (Yahoo daily closes) ---
mi["vixTerm"].update({
    "spot": 23.25,
    "spotPrev": 26.23,
    "spotChange": -2.98,
    "spotChangePct": -11.36,
    "threeMonth": 24.22,
    "threeMonthPrev": 25.83,
    "threeMonthChangePct": -6.23,
    "threeMonthChange": -1.61,
    "ratio": 1.04,
    "state": "Contango (calm)",
    "asof": "Dec 11, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 24.22/23.25 = 1.04 - term structure flipped "
        "back to contango as spot VIX fell 11.36% on Dec 11 (SPY +0.25%, "
        "703.50 -> 705.29) after the Dec 10 spike into backwardation. "
        "Yahoo daily closes; Dec 10 closes (26.23/25.83) match stored. "
        "^VXV still returns no Yahoo chart data (known issue since Oct 1)."
    ),
})

# --- Put/call (Dec 10 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.63,
    "equityAsOf": "Dec 10, 2026 (ycharts)",
    "index": 0.95,
    "indexAsOf": "Dec 10, 2026 (ycharts)",
    "total": 0.83,
    "totalAsOf": "Dec 10, 2026 (ycharts)",
    "asof": (
        "Dec 10, 2026 finals (ycharts, text fetch crawled Dec 11 21:59 "
        "UTC; latest rows Dec 10 on all three pages: equity 0.63, index "
        "0.95, total 0.83. Dec 9/8 rows match stored exactly - no "
        "restatement. Next release Dec 11 20:00 EST.)"
    ),
    "note": (
        "Dec 10 finals carried: equity 0.63, index 0.95, total 0.83. "
        "Dec 11 finals due 20:00 EST, not yet posted at 17:00 ET close "
        "refresh."
    ),
})

# --- Fear & Greed (Dec 11) ---
mi["fearGreed"].update({
    "value": 24,
    "label": "Extreme Fear",
    "previousClose": 24,
    "oneWeekAgo": 34,
    "oneMonthAgo": 36,
    "asof": "Dec 11, 2026 close",
    "note": (
        "Dec 11 reading 24 Extreme Fear, unchanged from Dec 10 close 24 "
        "(TickStock/FearGreedFlow mirror of CNN, as of Dec 11 4:24 PM ET; "
        "previous close 24 matches stored, 1 week ago 34 (Dec 4), 1 month "
        "ago 36 (Nov 11)). Intraday print was 25 at 2:59 PM ET, settled "
        "back to 24 after the close."
    ),
})

# --- Flows (Dec 9 session carried; Dec 10-session report not posted) ---
mi["flowsAsOf"] = (
    "Dec 9, 2026 session, CARRIED - Dec 10-session flows unavailable at "
    "Dec 11 17:00 ET: ETF Action's Dec 11 posts are a volume report "
    "('Energy, Europe and Micron-Driven Leverage Headline Quiet Session') "
    "and a Dec 10-session recap ('Hot CPI and Hawkish Fed Trigger Broad "
    "Risk-Off Selloff', SPY -2.93% 1-day) with no flows table (text fetch "
    "crawled Dec 11 22:00 UTC). Carried stored Dec 9-session values from "
    "the Dec 10 ETF Action report (SPY -$1.67B, QQQ +$2.05B, IWM "
    "+$392.1M; session attribution inferred via T+1 pattern, page states "
    "no data date). Recheck for the Dec 10-session flows report Dec 12+."
)

# --- SMI (finalized Dec 11) ---
smi = mi["smi"]
assert smi["series"][-1]["date"] == "Dec 10", smi["series"][-1]
smi["series"].append({"date": "Dec 11", "value": 998.53})
smi["inputs"] = (
    "SPY open 702.84 (Yahoo 1m, 9:30 bar open); 10:00 bar close 702.35 "
    "(-0.0697%); 15:00 bar close 707.12; final close 705.29 (-0.2595% "
    "last hour). 998.72 + 0.0697 - 0.2595 = 998.53. 391 bars verified, "
    "9:30-16:00; daily close agrees (705.29)."
)
smi.update({
    "status": "Finalized",
    "latest": 998.53,
    "change": -0.19,
    "asof": (
        "Dec 11, 2026 close (391 verified SPY 1m bars: open 702.84, "
        "10:00 bar 702.35 -0.0697%, 15:00 bar 707.12, close 705.29 "
        "-0.2595%; daily close agrees)"
    ),
    "note": (
        "Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
        "Dec 11: -first-30-min (-0.0697%) + last-hour (-0.2595%) = "
        "-0.19. Smart money sold the last hour on a +0.25% SPY bounce day "
        "after the Dec 10 selloff."
    ),
})

# --- Breadth (Barchart live browser, 17:00-17:02 ET) ---
BREADTH = {
    "above50": 40.35,
    "above50Prev": 41.31,
    "above50AsOf": (
        "Dec 11, 2026 close (barchart $S5FI, live browser Dec 11 "
        "~17:00-17:02 ET; Fri Dec 11, 2026, 40.35 unchanged across "
        "reloads (16:36/16:49 ET stamps); prev close 41.31 matches "
        "stored Dec 10 value - no restatement.)"
    ),
    "above200": 49.10,
    "above200Prev": 50.89,
    "above200AsOf": (
        "Dec 11, 2026 close (barchart $S5TH, live browser Dec 11 "
        "~17:00-17:02 ET; Fri Dec 11, 2026, 49.10 unchanged across "
        "reloads (16:36/16:49 ET stamps); prev close 50.89 matches "
        "stored Dec 10 value - no restatement.)"
    ),
    "advanceDeclineRatio": 1.03,
    "adDifference": 30,
    "advanceDeclineAsOf": (
        "Dec 11, 2026 close (barchart $ADRN/$ADDN quote pages, live "
        "browser Dec 11 ~17:00-17:02 ET; $ADRN 1.03, $ADDN +30, "
        "$ADVN 918 / $DECN 888 (918-888=+30, ratio 1.03, internally "
        "consistent); prev closes 0.11 / -1,450 match stored Dec 10. "
        "FLAG: first-load 16:39 ET snapshots showed $ADRN prev close "
        "1.00 and $ADDN +31 - later 16:52 ET snapshots kept: prev "
        "closes match stored, Key Turning Points last price +30, and "
        "adv/dec counts agree.)"
    ),
    "newHighs": 30,
    "newLows": 417,
    "nasdaqHighs": 20,
    "nasdaqLows": 256,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 11, 2026 (barchart highs-lows Summary tab, live browser "
        "Dec 11 ~17:00-17:02 ET, Last Updated 12/11/2026 16:52 ET, "
        "unchanged on reload; 52-week row: Overall 30/417, NYSE 9/136, "
        "Nasdaq 20/256, Arca 1/25.)"
    ),
    "note": (
        "Breadth barely repaired on the +0.25% SPY bounce: A/D 1.03/+30 "
        "(918 adv vs 888 dec), above-50-day slipped further to 40.35, "
        "above-200-day fell to 49.10 (below half). New 52-week lows 417 "
        "vs highs 30 - lows expanded again despite the green close."
    ),
}
b = mi["breadth"]
b.update(BREADTH)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f, indent=1)
print("patch written; SMI", smi["latest"], "change", smi["change"])
