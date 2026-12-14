#!/usr/bin/env python3
"""Close patch 2026-12-14: final closing internals for Dec 14, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 707.55, 10:00 bar close
  709.16 (+0.2275%), 15:00 bar close 702.34, close 697.43 (-0.6991% last
  hour). SMI = 998.53 -0.2275 -0.6991 = 997.60 (-0.93). Daily close
  agrees (697.43). SPY -1.11% on the day (705.29 -> 697.43).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 24.61 (+5.85% vs 23.25 Dec 11),
  VIX3M 25.06 (+3.47% vs 24.22), ratio 1.02 contango (calm). Supersedes
  the 3:55 PM 5-min intraday values (24.17/24.83, stale prev fields).
- Breadth (Barchart live browser, ~17:02-17:05 ET): $S5FI 34.99 (prev
  40.35 matches stored Dec 11), $S5TH 46.91 (prev 49.10 matches);
  $ADRN 0.45 / $ADDN -688 (567 adv / 1,255 dec, internally consistent;
  prev closes 1.03 / +30 match stored; FLAG: first-load $ADRN prev
  close showed 1.00, corrected to 1.03 on reload); highs/lows Overall
  38/451, NYSE 11/146, Nasdaq 26/284, Arca 1/21 (Last Updated
  12/14/2026 16:58 ET, reload identical).
- YCharts P/C re-verified (text fetch crawled Dec 14 22:01 UTC): Dec 11
  finals still latest (0.58/1.11/0.91), Dec 10/9 rows match stored - no
  restatement. Dec 14 finals due 20:00 EST - carried Dec 11.
- Fear & Greed 24 Extreme Fear carried Dec 11 (whit3rabbit CSV latest
  row still Dec 11, 24.46; no Dec 14 row as of 22:01 UTC crawl).
- Flows carried Dec 9 session: ETF Action Dec 14 posts are a volume
  report ('Muted ETF Session as Munis and Managed Futures Pop', no
  flows table) and a Dec 11-session recap ('Tech Rebounds and Oil
  Slides as Markets Stabilize') - no Dec 10/11-session flows table yet.
  Dec 9-session values (SPY -$1.67B, QQQ +$2.05B, IWM +$0.39B) carried,
  marked unavailable.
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
    "spot": 24.61,
    "spotPrev": 23.25,
    "spotChange": 1.36,
    "spotChangePct": 5.85,
    "threeMonth": 25.06,
    "threeMonthPrev": 24.22,
    "threeMonthChangePct": 3.47,
    "threeMonthChange": 0.84,
    "ratio": 1.02,
    "state": "Contango (calm)",
    "asof": "Dec 14, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 25.06/24.61 = 1.02 - contango held but "
        "compressed as spot VIX rose 5.85% on Dec 14 (SPY -1.11%, "
        "705.29 -> 697.43). Yahoo daily closes; Dec 11 closes "
        "(23.25/24.22) match stored. Supersedes 3:55 PM 5-min intraday "
        "24.17/24.83 with stale prev-close fields. ^VXV still returns "
        "no Yahoo chart data (known issue since Oct 1)."
    ),
})

# --- Put/call (Dec 11 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.58,
    "equityAsOf": "Dec 11, 2026 (ycharts)",
    "index": 1.11,
    "indexAsOf": "Dec 11, 2026 (ycharts)",
    "total": 0.91,
    "totalAsOf": "Dec 11, 2026 (ycharts)",
    "asof": (
        "Dec 11, 2026 finals (ycharts, text fetch crawled Dec 14 22:01 "
        "UTC; latest rows Dec 11 on all three pages: equity 0.58, index "
        "1.11, total 0.91. Dec 10/9 rows match stored exactly - no "
        "restatement. Next release Dec 14 20:00 EST.)"
    ),
    "note": (
        "Dec 11 finals carried: equity 0.58, index 1.11, total 0.91. "
        "Dec 14 finals due 20:00 EST, not yet posted at 17:00 ET close "
        "refresh."
    ),
})

# --- Fear & Greed (Dec 11 carried) ---
mi["fearGreed"].update({
    "value": 24,
    "label": "Extreme Fear",
    "previousClose": 24,
    "oneWeekAgo": 34,
    "oneMonthAgo": 36,
    "asof": "Dec 11, 2026 close",
    "note": (
        "Dec 11 close 24 Extreme Fear carried - whit3rabbit mirror CSV "
        "crawled Dec 14 22:01 UTC still tops at Dec 11 (24.46 extreme "
        "fear; Dec 10 24.49, Dec 4 33.66 oneWeekAgo 34, Nov 11 35.94 "
        "oneMonthAgo 36). No Dec 14 row posted yet; Dec 14 close value "
        "unavailable at 17:00 ET refresh."
    ),
})

# --- Flows (Dec 9 session carried; no newer flows report) ---
mi["flowsAsOf"] = (
    "Dec 9, 2026 session, CARRIED - Dec 10/11-session flows unavailable "
    "at Dec 14 17:00 ET: ETF Action's Dec 14 posts are a volume report "
    "('Muted ETF Session as Munis and Managed Futures Pop', volume "
    "tables only, no 1-day flow table) and a Dec 11-session recap "
    "('Tech Rebounds and Oil Slides as Markets Stabilize'); latest "
    "Daily ETF Flow Analysis report remains the Dec 10-dated "
    "'Large-Cap Growth and Value Both Lead Inflows' (text fetch crawled "
    "Dec 14 22:01 UTC). Carried stored Dec 9-session values (SPY "
    "-$1.67B, QQQ +$2.05B, IWM +$392.1M; session attribution inferred "
    "via T+1 pattern, page states no data date). Recheck Dec 15."
)

# --- SMI (finalized Dec 14) ---
smi = mi["smi"]
assert smi["series"][-1]["date"] == "Dec 11", smi["series"][-1]
smi["series"].append({"date": "Dec 14", "value": 997.60})
smi["inputs"] = (
    "SPY open 707.55 (Yahoo 1m, 9:30 bar open); 10:00 bar close 709.16 "
    "(+0.2275%); 15:00 bar close 702.34; final close 697.43 (-0.6991% "
    "last hour). 998.53 - 0.2275 - 0.6991 = 997.60. 391 bars verified, "
    "9:30-16:00; daily close agrees (697.43)."
)
smi.update({
    "status": "Finalized",
    "latest": 997.60,
    "change": -0.93,
    "asof": (
        "Dec 14, 2026 close (391 verified SPY 1m bars: open 707.55, "
        "10:00 bar 709.16 +0.2275%, 15:00 bar 702.34, close 697.43 "
        "-0.6991%; daily close agrees)"
    ),
    "note": (
        "Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
        "Dec 14: -first-30-min (+0.2275%) + last-hour (-0.6991%) = "
        "-0.93. Morning strength faded and smart money sold hard into "
        "the close on a -1.11% SPY day."
    ),
})

# --- Breadth (Barchart live browser, ~17:02-17:05 ET) ---
BREADTH = {
    "above50": 34.99,
    "above50Prev": 40.35,
    "above50AsOf": (
        "Dec 14, 2026 close (barchart $S5FI, live browser Dec 14 "
        "~17:02-17:05 ET; Mon Dec 14, 2026, 34.99 unchanged across "
        "reloads (16:46/17:00 ET stamps); prev close 40.35 matches "
        "stored Dec 11 value - no restatement.)"
    ),
    "above200": 46.91,
    "above200Prev": 49.10,
    "above200AsOf": (
        "Dec 14, 2026 close (barchart $S5TH, live browser Dec 14 "
        "~17:02-17:05 ET; Mon Dec 14, 2026, 46.91 unchanged across "
        "reloads (16:46 ET stamp); prev close 49.10 matches stored "
        "Dec 11 value - no restatement.)"
    ),
    "advanceDeclineRatio": 0.45,
    "adDifference": -688,
    "advanceDeclineAsOf": (
        "Dec 14, 2026 close (barchart $ADRN/$ADDN quote pages, live "
        "browser Dec 14 ~17:02-17:05 ET; $ADRN 0.45, $ADDN -688, "
        "$ADVN 567 / $DECN 1,255 (567-1,255=-688, ratio 0.45, "
        "internally consistent); prev closes 1.03 / +30 match stored "
        "Dec 11. FLAG: first-load $ADRN prev close showed 1.00, "
        "corrected to 1.03 on reload (16:49 ET stamp).)"
    ),
    "newHighs": 38,
    "newLows": 451,
    "nasdaqHighs": 26,
    "nasdaqLows": 284,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 14, 2026 (barchart highs-lows Summary tab, live browser "
        "Dec 14 ~17:02-17:05 ET, Last Updated 12/14/2026 16:58 ET, "
        "unchanged on reload; 52-week row: Overall 38/451, NYSE "
        "11/146, Nasdaq 26/284, Arca 1/21.)"
    ),
    "note": (
        "Breadth deteriorated on the -1.11% SPY drop: A/D 0.45/-688 "
        "(567 adv vs 1,255 dec), above-50-day fell to 34.99, "
        "above-200-day to 46.91. New 52-week lows 451 vs highs 38."
    ),
}
b = mi["breadth"]
b.update(BREADTH)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f, indent=1)
print("patch written; SMI", smi["latest"], "change", smi["change"])
