#!/usr/bin/env python3
"""Close patch 2026-12-10: final closing internals for Dec 10, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 719.88, 10:00 bar close
  721.58 (+0.2355%), 15:00 bar close 705.42, close 703.50 (-0.2722% last
  hour). SMI = 999.23 - 0.2355 - 0.2722 = 998.72 (-0.51). Daily close
  agrees (703.50). SPY -2.93% on the day (724.75 -> 703.50), sharp
  selloff the day after the Dec 9 FOMC hike.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 26.23 (+26.53% vs 20.73 Dec 9),
  VIX3M 25.83 (+16.98% vs 22.08), ratio 0.98 - flipped to backwardation.
  ^VXV still returns no Yahoo chart data (known since Oct 1). Supersedes
  the 3:55 PM 5-min intraday values (25.52/25.40, whose prev-close fields
  were also stale).
- Breadth (Barchart live browser, task 9d292304, 17:00-17:04 ET): $S5FI
  41.31 (prev 57.08 matches stored Dec 9), $S5TH 50.89 (prev 56.88
  matches); $ADRN 0.11 / $ADDN -1,450 (prev closes 1.50 / +363 match
  stored); highs/lows Overall 21/359, NYSE 6/124, Nasdaq 14/216, Arca
  1/19 (Last Updated 12/10/2026 16:57 ET). Momentum page: NYSE 202 adv /
  1,620 dec.
  FLAGS: $ADRN/$ADDN snapshots conflicted - later loads showed $ADRN prev
  close 1.00 (16:37 ET stamp) vs first-load 1.50 (16:50 ET), and $ADDN
  header -1,453 vs -1,450 first-load/KTP. First-load (16:50 ET) values
  kept: prev closes match stored Dec 9 and KTP agrees. Momentum counts
  imply -1,418 / 0.12 vs $ADDN/$ADRN -1,450 / 0.11 - universe/timing
  difference, flagged, $ADRN/$ADDN kept for series consistency. Momentum
  page's own highs/lows table also differs (Overall 22/374) - Summary
  tab values kept.
- YCharts P/C re-verified (text fetch crawled Dec 10 22:00 UTC): Dec 9
  finals still latest (0.62/1.11/0.99), Dec 8/7 rows match stored exactly
  - no restatement. Dec 10 finals due 20:00 EST - carried Dec 9.
- Fear & Greed carried Dec 9 (29 Fear): whit3rabbit CSV Dec 10 row still
  duplicates Dec 9 exactly (28.8286) - NOT a close, ignored. CNN official
  JSON still blocked (HTTP 418, curl Dec 10 ~17:00 ET).
- Flows updated to Dec 9 session (ETF Action Dec 10 report 'Large-Cap
  Growth and Value Both Lead Inflows', text fetch crawled Dec 10 22:00
  UTC): SPY -$1.67B, QQQ +$2.05B, IWM +$392.1M. Session inferred via T+1
  pattern (companion Dec 10 recap covers the flat Dec 9 FOMC session);
  page states no data date.
- AAII carried: week ending Dec 9 already in data (published Dec 10).
"""
import copy
import json

REPO = "/home/hatch/workspace/StockSite"
with open(f"{REPO}/data.json") as f:
    data = json.load(f)

mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- VIX term structure (Yahoo daily closes) ---
mi["vixTerm"].update({
    "spot": 26.23,
    "spotPrev": 20.73,
    "spotChange": 5.50,
    "spotChangePct": 26.53,
    "threeMonth": 25.83,
    "threeMonthPrev": 22.08,
    "threeMonthChangePct": 16.98,
    "threeMonthChange": 3.75,
    "ratio": 0.98,
    "state": "Backwardation (stress)",
    "asof": "Dec 10, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 25.83/26.23 = 0.98 - term structure flipped "
        "into backwardation as spot VIX spiked 26.53% on Dec 10 (SPY "
        "-2.93%, 724.75 -> 703.50, day after the Dec 9 FOMC hike). Yahoo "
        "daily closes. ^VXV still returns no Yahoo chart data (known "
        "issue since Oct 1)."
    ),
})

# --- Put/call (Dec 9 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.62,
    "equityAsOf": "Dec 9, 2026 (ycharts)",
    "index": 1.11,
    "indexAsOf": "Dec 9, 2026 (ycharts)",
    "total": 0.99,
    "totalAsOf": "Dec 9, 2026 (ycharts)",
    "asof": (
        "Dec 9, 2026 finals (ycharts, text fetch crawled Dec 10 22:00 "
        "UTC; latest rows Dec 9 on all three pages: equity 0.62, index "
        "1.11, total 0.99. Dec 8/7 rows match stored exactly - no "
        "restatement. Next release Dec 10 20:00 EST.)"
    ),
    "note": (
        "Dec 9 finals carried: equity 0.62, index 1.11, total 0.99 - "
        "index put buying stayed elevated above 1.10 through the FOMC "
        "decision. Dec 10 finals due 20:00 EST, not yet posted at 17:00 "
        "ET close refresh."
    ),
})

# --- Fear & Greed (Dec 9 carried; Dec 10 not yet posted) ---
mi["fearGreed"].update({
    "value": 29,
    "label": "Fear",
    "previousClose": 29,
    "oneWeekAgo": 43,
    "oneMonthAgo": 32,
    "asof": "Dec 9, 2026 close",
    "note": (
        "CARRIED Dec 9 close 29 Fear - Dec 10 value not yet posted at "
        "17:00 ET: CNN official JSON blocked (HTTP 418, curl Dec 10 "
        "~17:00 ET) and the whit3rabbit mirror CSV's Dec 10 row still "
        "duplicates Dec 9 exactly (28.8286) - NOT a close, ignored (same "
        "as the Dec 10 morning check). Mirror CSV is a 7-day-average "
        "series and RESTATES past rows: Dec 8 29.29 (previousClose 29), "
        "Dec 7 31.29, Dec 4 33.66, Dec 3 41.94, Dec 2 43.2 (oneWeekAgo), "
        "Nov 9 31.51 (oneMonthAgo). Rows: Dec 10 28.83 (dup), Dec 9 "
        "28.83, Dec 8 29.29, Dec 7 31.29."
    ),
})

# --- Flows (Dec 9 session, ETF Action Dec 10 report) ---
mi["flows"] = [
    {"ticker": "SPY", "value": -1.67,
     "label": "$1.67B outflow (Dec 9 session)"},
    {"ticker": "QQQ", "value": 2.05,
     "label": "$2.05B inflow (Dec 9 session)"},
    {"ticker": "IWM", "value": 0.39,
     "label": "$0.39B inflow (Dec 9 session)"},
]
mi["flowsAsOf"] = (
    "Dec 9, 2026 session (ETF Action Dec 10 report 'Large-Cap Growth and "
    "Value Both Lead Inflows', text fetch crawled Dec 10 22:00 UTC; U.S. "
    "Size & Style table: SPY -$1.67B, QQQ +$2.05B, IWM +$392.1M; total "
    "1-day flows $14.49B, VOO +$9.14B / IVV -$5.39B the big movers). "
    "Session attributed to Dec 9 via the T+1 pattern - the companion "
    "Dec 10-dated recap covers the flat Dec 9 FOMC session and these "
    "values are entirely new vs the Dec 8-session report (SPY -$3.75B, "
    "QQQ +$3.70B, IWM not reported) - but the page states no data date, "
    "so the attribution is inferred, not stated. Dec 10-session report "
    "posts Dec 11."
)

# --- SMI (finalized Dec 10) ---
smi = mi["smi"]
assert smi["series"][-1]["date"] == "Dec 09", smi["series"][-1]
smi["series"].append({"date": "Dec 10", "value": 998.72})
smi["inputs"] = (
    "SPY open 719.88 (Yahoo 1m, 9:30 bar open); 10:00 bar close 721.58 "
    "(+0.2355%); 15:00 bar close 705.42; final close 703.50 (-0.2722% "
    "last hour). 999.23 - 0.2355 - 0.2722 = 998.72. 391 bars verified, "
    "9:30-16:00; daily close agrees (703.50)."
)
smi.update({
    "status": "Finalized",
    "latest": 998.72,
    "change": -0.51,
    "asof": (
        "Dec 10, 2026 close (391 verified SPY 1m bars: open 719.88, "
        "10:00 bar 721.58 +0.2355%, 15:00 bar 705.42, close 703.50 "
        "-0.2722%; daily close agrees)"
    ),
    "note": (
        "Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
        "Dec 10: -first-30-min (+0.2355%) + last-hour (-0.2722%) = "
        "-0.51. Smart money faded the small opening pop and sold the "
        "close on a -2.93% SPY day."
    ),
})

# --- Breadth (Barchart live browser, task 9d292304, 17:00-17:04 ET) ---
BREADTH = {
    "above50": 41.31,
    "above50Prev": 57.08,
    "above50AsOf": (
        "Dec 10, 2026 close (barchart $S5FI, live browser Dec 10 "
        "~17:00-17:04 ET; Quote Overview Thu Dec 10, 2026, 41.31 stable "
        "across reloads (16:34/16:47 ET stamps); prev close 57.08 "
        "matches stored Dec 9 value - no restatement. Open/Day High "
        "53.29, Day Low 41.11.)"
    ),
    "above200": 50.89,
    "above200Prev": 56.88,
    "above200AsOf": (
        "Dec 10, 2026 close (barchart $S5TH, live browser Dec 10 "
        "~17:00-17:04 ET; Quote Overview Thu Dec 10, 2026, 50.89 stable "
        "across reloads (16:34-17:00 ET stamps); prev close 56.88 "
        "matches stored Dec 9 value - no restatement. Open/Day High "
        "53.91, Day Low 50.70.)"
    ),
    "advanceDeclineRatio": 0.11,
    "adDifference": -1450,
    "advanceDeclineAsOf": (
        "Dec 10, 2026 close (barchart $ADRN/$ADDN quote pages, live "
        "browser Dec 10 ~17:00-17:04 ET; $ADRN 0.11, prev close 1.50 "
        "matches stored Dec 9 value; $ADDN -1,450, prev close +363 "
        "matches stored. FLAG: later loads conflicted - $ADRN prev "
        "close flipped to 1.00 (16:37 ET stamp vs 16:50 ET first load) "
        "and $ADDN header showed -1,453 vs -1,450 first-load/Key "
        "Turning Points. First-load 16:50 ET values kept: prev closes "
        "match stored Dec 9 and KTP agrees. Momentum page counts (202 "
        "adv / 1,620 dec, implying -1,418 / 0.12) conflict with "
        "$ADRN/$ADDN - flagged; $ADRN/$ADDN kept for series "
        "consistency.)"
    ),
    "newHighs": 21,
    "newLows": 359,
    "nasdaqHighs": 14,
    "nasdaqLows": 216,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 10, 2026 (barchart highs-lows Summary tab, live browser "
        "Dec 10 ~17:00-17:04 ET, Last Updated 12/10/2026 16:57 ET, "
        "unchanged on reload; 52-week row: Overall 21/359, NYSE 6/124, "
        "Nasdaq 14/216, Arca 1/19. FLAG: Momentum page's own "
        "highs/lows table differs (Overall 22/374, NYSE 7/126, Nasdaq "
        "14/229) - Summary tab values kept.)"
    ),
    "note": (
        "Breadth collapsed on the -2.93% SPY selloff: A/D 0.11/-1,450 "
        "(202 adv vs 1,620 dec on Momentum page), above-50-day plunged "
        "15.77 pts to 41.31, above-200-day fell 5.99 pts to 50.89. New "
        "52-week lows 359 vs highs 21. A/D finals are the first-load "
        "Barchart snapshots - see advanceDeclineAsOf flag for the "
        "conflicting later reads."
    ),
}
b = mi["breadth"]
b.update(BREADTH)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f, indent=1)
print("patch written; SMI", smi["latest"], "change", smi["change"])
