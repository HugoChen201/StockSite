#!/usr/bin/env python3
"""Close patch 2026-12-09: final closing internals for Dec 9, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 722.22, 10:00 bar close 727.04
  (+0.6674%), 15:00 bar close 719.98, close 724.75 (+0.6625% last hour).
  SMI = 999.23 - 0.6674 + 0.6625 = 999.23 (-0.00; precisely -0.0049).
  Daily close agrees (724.75). Convention confirmed vs Dec 8/7/4
  (10:00-bar / 15:00-bar closes, 9:30-bar open reference).
  SPY +0.05% on the day (724.36 -> 724.75) in a volatile FOMC-decision
  session: +0.67% in the first 30 min, faded to 719.98 by 15:00, recovered
  into the close.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 20.73 (-5.04% vs 21.83 Dec 8),
  VIX3M 22.08 (-3.24% vs 22.82), ratio 1.07 contango. ^VXV still returns no
  Yahoo chart data (known since Oct 1).
- Breadth (Barchart live browser, task 12557b24, 17:05-17:14 ET): $S5FI 57.28
  (prev close 58.28 - matches stored Dec 8 value, no restatement), $S5TH
  56.88 (prev 57.28 - matches stored); $ADRN 1.52 / $ADDN +391 (prev closes
  0.79 / -206; $ADRN prev matches stored Dec 8 0.79, $ADDN prev -206 is a
  2-unit restatement vs stored -204); highs/lows Overall 56/271, NYSE 21/81,
  Nasdaq 31/170, Arca 4/20 (Last Updated 12/09/2026 16:58 ET).
  FLAGS: $ADRN snapshots conflicted - first read ~17:08 ET showed 0.52
  (prev 1.19, matches no stored value) vs later 17:12 ET screenshot 1.52
  (prev 0.79). Later snapshot kept: prev close matches stored Dec 8 and it
  is internally consistent with $ADDN +391 (implies ~1143 adv / 752 dec).
  $ADDN intermediate read 377, final 391. $S5FI day low/high/open changed
  between reads (52.89/62.07/58.68 -> 55.08/62.87/62.87); last/prev/5-day
  stable. Barchart text-fetch fallback (browser.open) served Sep-Nov
  cached snapshots on all five pages - unusable, confirms known staleness.
- YCharts P/C re-verified (text fetch crawled Dec 9 22:05-22:06 UTC): Dec 8
  finals still latest (0.61/1.11/0.92), Dec 7/4/3/2 rows match stored
  exactly - no restatement. Dec 9 finals due 20:00 EST - carried Dec 8.
- Fear & Greed carried Dec 8 (31 Fear): whit3rabbit CSV Dec 9 row still
  duplicates Dec 8 exactly (30.6286) - NOT a close, ignored (same as AM).
  CNN official JSON blocked (HTTP 418) per morning check.
- Flows carried Dec 8 session (SPY -1.97/QQQ not reported/IWM -0.68): the
  Dec 9-session flow report posts Dec 10 (T+1 pattern).
- AAII carried: week ending Dec 2 already in data (next publishes Thu Dec 10).
"""
import copy
import json

REPO = "/home/hatch/workspace/StockSite"
with open(f"{REPO}/data.json") as f:
    data = json.load(f)

mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- VIX term structure (Yahoo daily closes) ---
mi["vixTerm"].update({
    "spot": 20.73,
    "spotPrev": 21.83,
    "spotChange": -1.10,
    "spotChangePct": -5.04,
    "threeMonth": 22.08,
    "threeMonthPrev": 22.82,
    "threeMonthChangePct": -3.24,
    "threeMonthChange": -0.74,
    "ratio": 1.07,
    "state": "Contango (calm)",
    "asof": "Dec 09, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 22.08/20.73 = 1.07 - term structure in contango; "
        "spot VIX fell 5.04% on Dec 9 (FOMC decision day) as SPY ended +0.05% "
        "(724.36 -> 724.75) after a volatile session. Yahoo daily closes. "
        "^VXV still returns no Yahoo chart data (known issue since Oct 1)."
    ),
})

# --- Put/call (Dec 8 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.61,
    "equityAsOf": "Dec 8, 2026 (ycharts)",
    "index": 1.11,
    "indexAsOf": "Dec 8, 2026 (ycharts)",
    "total": 0.92,
    "totalAsOf": "Dec 8, 2026 (ycharts)",
    "asof": (
        "Dec 8, 2026 finals (ycharts, text fetch crawled Dec 9 22:05-22:06 "
        "UTC; latest rows Dec 8 on all three pages: equity 0.61, index 1.11, "
        "total 0.92. Dec 7/4/3/2 rows match stored exactly - no restatement. "
        "Next release Dec 9 20:00 EST.)"
    ),
    "note": (
        "Dec 8 finals carried: equity 0.61, index 1.11, total 0.92 - index "
        "put buying stayed elevated above 1.10 into the Dec 9 FOMC decision. "
        "Dec 9 finals due 20:00 EST, not yet posted at 17:00 ET close refresh."
    ),
})

# --- Fear & Greed (Dec 8 carried; Dec 9 not yet posted) ---
mi["fearGreed"].update({
    "value": 31,
    "label": "Fear",
    "previousClose": 31,
    "oneWeekAgo": 32,
    "oneMonthAgo": 24,
    "asof": "Dec 8, 2026 close",
    "note": (
        "CARRIED Dec 8 close 31 Fear - Dec 9 value not yet posted at 17:00 "
        "ET: CNN official JSON blocked (HTTP 418, per morning check) and the "
        "whit3rabbit mirror CSV's Dec 9 row still duplicates Dec 8 exactly "
        "(30.6286) - NOT a close, ignored (same as the Dec 9 morning check). "
        "Mirror CSV is a 7-day-average series and RESTATES past rows: Dec 7 "
        "31.29 (so previousClose now 31, was 32 official), Dec 4 33.66 "
        "unchanged, Dec 3 41.94, Dec 2 43.2, Dec 1 32.46 (oneWeekAgo), Nov 6 "
        "24.35 (oneMonthAgo, closest trading day to Nov 7). Rows: Dec 9 "
        "30.63 (dup), Dec 8 30.63, Dec 7 31.29, Dec 4 33.66."
    ),
})

# --- Flows (Dec 8 session carried; Dec 9 session posts Dec 10) ---
mi["flowsAsOf"] = (
    "Dec 8, 2026 session (ETF Action daily flow report, text fetch crawled "
    "Dec 9 12:28 UTC; U.S. Size & Style table: SPY -$1,968M, IWM -$678M; "
    "QQQ not in the top-5 leaders/laggards tables so no 1-day flow reported. "
    "Session attributed to Dec 8 via the T+1 pattern - prior report posted "
    "Dec 8 covered Dec 7 (SPY +$2,224M, QQQ -$1,996M, IWM -$868M) and these "
    "values are entirely new (total 1-day flows $5,473M vs $10,705M) - but "
    "the page states no data date, so the attribution is inferred, not "
    "stated. QQQ carried value is null: not reported today, never invented. "
    "CARRIED Dec 9 evening: the Dec 9-session flow report posts Dec 10.)"
)

# --- SMI (finalized Dec 9) ---
smi = mi["smi"]
smi["series"].append({"date": "Dec 09", "value": 999.23})
smi["inputs"] = (
    "SPY open 722.22 (Yahoo 1m, 9:30 bar open); 10:00 bar close 727.04 "
    "(+0.6674%); 15:00 bar close 719.98; final close 724.75 (+0.6625% last "
    "hour). 999.23 - 0.6674 + 0.6625 = 999.23. 391 bars verified, 9:30-16:00; "
    "daily close agrees (724.75)."
)
smi.update({
    "status": "Finalized",
    "latest": 999.23,
    "change": -0.0,
    "asof": (
        "Dec 9, 2026 close (391 verified SPY 1m bars: open 722.22, 10:00 bar "
        "727.04 +0.6674%, 15:00 bar 719.98, close 724.75 +0.6625%; daily close "
        "agrees)"
    ),
})

# --- Breadth (Barchart live browser, task 12557b24, 17:05-17:14 ET) ---
BREADTH = {
    "above50": 57.28,
    "above50Prev": 58.28,
    "above50AsOf": (
        "Dec 9, 2026 close (barchart $S5FI, live browser Dec 9 ~17:06-17:13 "
        "ET; Quote Overview Wed Dec 9, 2026, timestamp 16:38 ET, last price "
        "and prev close unchanged 57.28/58.28 across two reads; prev close "
        "58.28 matches stored Dec 8 value - no restatement. Day Low 55.08, "
        "Day High 62.87, Open 62.87 (first read showed 52.89/62.07/58.68 - "
        "day range fields unstable, flagged); 5-day change -8.93, -13.95%.)"
    ),
    "above200": 56.88,
    "above200Prev": 57.28,
    "above200AsOf": (
        "Dec 9, 2026 close (barchart $S5TH, live browser Dec 9 ~17:06-17:13 "
        "ET; Quote Overview Wed Dec 9, 2026, timestamp 16:38 ET; prev close "
        "57.28 matches stored Dec 8 value - no restatement. Open 59.08, Day "
        "Low 54.89, Day High 59.08; 5-day change -4.75, -7.81%.)"
    ),
    "advanceDeclineRatio": 1.52,
    "adDifference": 391,
    "advanceDeclineAsOf": (
        "Dec 9, 2026 close (barchart $ADRN/$ADDN quote pages, live browser "
        "Dec 9 ~17:08-17:12 ET; $ADRN 1.52, prev close 0.79 matches stored "
        "Dec 8 value; $ADDN +391, prev close -206 vs stored -204 - 2-unit "
        "restatement, flagged. FLAG: $ADRN snapshots conflicted - first "
        "read ~17:08 ET showed 0.52 (prev 1.19, matches no stored value) vs "
        "later 17:12 ET screenshot 1.52 (prev 0.79). Later snapshot kept: "
        "prev close matches stored Dec 8 and it is internally consistent "
        "with $ADDN +391 (implies ~1143 adv / 752 dec). $ADDN intermediate "
        "read 377, final 391. No advancing/declining counts shown on the "
        "quote pages; Momentum-page counts not substituted.)"
    ),
    "newHighs": 56,
    "newLows": 271,
    "nasdaqHighs": 31,
    "nasdaqLows": 170,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 9, 2026 (barchart highs-lows Summary tab, live browser Dec 9 "
        "~17:08-17:14 ET, Last Updated 12/09/2026 16:58 ET; 52-week row: "
        "Overall 56/271, NYSE 21/81, Nasdaq 31/170, Arca 4/20. Counts stable "
        "across two reads (earlier read Last Updated 16:41 ET).)"
    ),
    "note": (
        "Breadth flipped positive on a flat FOMC-decision day (+0.05% SPY): "
        "A/D 1.52/+391 (vs 0.79/-204 Dec 8), though above-50-day slipped "
        "1.00 pts to 57.28 and above-200-day 0.40 pts to 56.88. New 52-week "
        "lows fell to 271 overall (vs 439 Dec 8) while highs fell to 56 "
        "(vs 82). A/D final values are the later Barchart snapshots - see "
        "advanceDeclineAsOf flag for the conflicting early read."
    ),
}
if BREADTH is not None:
    b = mi["breadth"]
    b.update(BREADTH)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f, indent=1)
print("patch written; SMI", smi["latest"], "change", smi["change"])
print("breadth filled:", BREADTH is not None)
