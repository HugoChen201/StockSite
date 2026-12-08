#!/usr/bin/env python3
"""Close patch 2026-12-08: final closing internals for Dec 8, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 722.79, 10:00 bar close 723.16
  (+0.0512%), 15:00 bar close 724.76, close 724.36 (-0.0552% last hour).
  SMI = 999.34 - 0.0512 - 0.0552 = 999.23 (-0.11). Daily close agrees (724.36).
  Convention confirmed vs Dec 7/4/3 (10:00-bar / 15:00-bar closes).
  SPY +0.45% on the day (721.14 -> 724.36), bouncing after two down days.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 21.83 (-6.15% vs 23.26 Dec 7),
  VIX3M 22.82 (-4.12% vs 23.80), ratio 1.05 contango. Intraday 3:55 PM ET
  5-min values (21.63/22.70) superseded by the final close.
- Breadth (Barchart live browser, task b173173f, 17:00-17:04 ET): $S5FI 58.28
  (prev close 60.87 - matches stored Dec 7 value, no restatement), $S5TH 57.28
  (prev 58.08 - matches stored); $ADRN 0.79 / $ADDN -204 (prev closes 0.33 /
  -895 match stored); highs/lows Overall 82/439, NYSE 21/118, Nasdaq 59/301,
  Arca 2/20 (Last Updated 12/08/2026 17:01 ET). FLAGS: Momentum-page counts
  (870 adv / 955 dec -> 0.91/-85) conflict with $ADRN/$ADDN (0.79/-204);
  $ADRN/$ADDN kept for series consistency. Highs/lows first snapshot (16:50
  ET) showed Overall 162/457, revised to 82/439 by 17:01 ET.
- YCharts P/C re-verified (text fetch crawled Dec 8 21:59 UTC): Dec 7 finals
  still latest (0.60/1.03/0.92), Dec 4/3/2 rows match stored exactly - no
  restatement. Dec 8 finals due 20:00 EST - carried Dec 7.
- Fear & Greed carried Dec 7 (32 Fear): whit3rabbit CSV latest row Dec 8
  still duplicates Dec 7 exactly (31.97) - NOT a close, ignored (same as AM).
- Flows carried Dec 7 session (SPY +2.22/QQQ -2.00/IWM -0.87): ETF Action
  Dec 8 report is a volume/activity report with no SPY/QQQ/IWM 1-day flow
  table; the Dec 8-session flow report posts Dec 9 (T+1 pattern). The Dec 8
  morning flow report ("Fixed Income Dominates...") noted flow data delayed.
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
    "spot": 21.83,
    "spotPrev": 23.26,
    "spotChange": -1.43,
    "spotChangePct": -6.15,
    "threeMonth": 22.82,
    "threeMonthPrev": 23.80,
    "threeMonthChangePct": -4.12,
    "ratio": 1.05,
    "state": "Contango (calm)",
    "asof": "Dec 08, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 22.82/21.83 = 1.05 - term structure in contango; "
        "spot VIX fell 6.15% on Dec 8 as SPY rose 0.45% (721.14 -> 724.36), "
        "bouncing after two straight down days. Yahoo daily closes. Intraday "
        "3:55 PM ET 5-min values (21.63/22.70) superseded by the final close. "
        "^VXV still returns no Yahoo chart data (known issue since Oct 1)."
    ),
})

# --- Put/call (Dec 7 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.60,
    "equityAsOf": "Dec 7, 2026 (ycharts)",
    "index": 1.03,
    "indexAsOf": "Dec 7, 2026 (ycharts)",
    "total": 0.92,
    "totalAsOf": "Dec 7, 2026 (ycharts)",
    "asof": (
        "Dec 7, 2026 finals (ycharts, text fetch crawled Dec 8 21:59 UTC; "
        "latest rows Dec 7 on all three pages: equity 0.60, index 1.03, total "
        "0.92. Dec 4/3/2 rows match stored exactly - no restatement. Next "
        "release Dec 8 20:00 EST.)"
    ),
    "note": (
        "Dec 7 finals carried: equity 0.60, index 1.03, total 0.92 - put buying "
        "eased slightly from Dec 4 (0.64/1.08/0.91) but index P/C stayed above "
        "1.00. Dec 8 finals due 20:00 EST, not yet posted at 17:00 ET close "
        "refresh."
    ),
})

# --- Fear & Greed (Dec 7 carried; Dec 8 not yet posted) ---
mi["fearGreed"].update({
    "value": 32,
    "label": "Fear",
    "previousClose": 34,
    "oneWeekAgo": 32,
    "oneMonthAgo": 24,
    "asof": "Dec 7, 2026 close",
    "note": (
        "CARRIED Dec 7 close 32 Fear - Dec 8 value not yet posted at 17:00 ET: "
        "CNN official JSON blocked (HTTP 418) and the whit3rabbit mirror CSV's "
        "Dec 8 row still duplicates Dec 7 exactly (31.97) - NOT a close, "
        "ignored (same as the Dec 8 morning check). Mirror CSV is a "
        "7-day-average series and RESTATED Dec 4: 39.83 (as seen Dec 7) -> "
        "33.66, so previousClose now 34 (was 42 official). Rows: Dec 7 31.97, "
        "Dec 4 33.66, Dec 3 41.94, Dec 2 43.2, Dec 1 32.46 (oneWeekAgo), Nov 6 "
        "24.35 (oneMonthAgo, closest trading day to Nov 7)."
    ),
})

# --- Flows (Dec 7 session carried; Dec 8 session posts Dec 9) ---
mi["flowsAsOf"] = (
    "Dec 7, 2026 session (ETF Action daily flow report, text fetch crawled "
    "Dec 8 12:29 UTC; U.S. Size & Style table: SPY +$2,224M, QQQ -$1,996M, "
    "IWM -$868M. Session attributed to Dec 7 via the T+1 pattern - prior "
    "report posted Dec 7 covered Dec 4, and these values are entirely new vs "
    "that report (total 1-day flows $10,705M vs $621.6M) - but the page states "
    "no data date, so the attribution is inferred, not stated. CARRIED Dec 8 "
    "evening: the Dec 8 ETF Action report ('Equities Lag as Fixed Income and "
    "Digital Assets Hold Firm', crawled 22:00 UTC) is a volume/activity "
    "report with no SPY/QQQ/IWM 1-day flow table; the Dec 8-session flow "
    "report posts Dec 9. The Dec 8 morning flow report noted flow data delayed.)"
)

# --- SMI (finalized Dec 8) ---
smi = mi["smi"]
smi["series"].append({"date": "Dec 08", "value": 999.23})
smi.update({
    "status": "Finalized",
    "latest": 999.23,
    "change": -0.11,
    "asof": (
        "Dec 8, 2026 close (391 verified SPY 1m bars: open 722.79, 10:00 bar "
        "723.16 +0.0512%, 15:00 bar 724.76, close 724.36 -0.0552%; daily close "
        "agrees)"
    ),
})

# --- Breadth (Barchart live browser, task b173173f, 17:00-17:04 ET) ---
# $ADRN/$ADDN quote pages used for the ratio/difference series (consistent with
# prior runs). Momentum-page counts conflict - flagged in the note.
BREADTH = {
    "above50": 58.28,
    "above50Prev": 60.87,
    "above50AsOf": (
        "Dec 8, 2026 close (barchart $S5FI, live browser Dec 8 ~17:01-17:04 ET; "
        "Quote Overview Tue Dec 8, 2026, timestamp 16:44 ET first load / 16:57 "
        "ET reload, last price and prev close unchanged 58.28/60.87; prev close "
        "60.87 matches stored Dec 7 value - no restatement. Day Low 57.08; "
        "Open/Day High revised 62.87 -> 60.67 on reload.)"
    ),
    "above200": 57.28,
    "above200Prev": 58.08,
    "above200AsOf": (
        "Dec 8, 2026 close (barchart $S5TH, live browser Dec 8 ~17:01-17:04 ET; "
        "Quote Overview Tue Dec 8, 2026, timestamp 16:44 ET; prev close 58.08 "
        "matches stored Dec 7 value - no restatement. Open 59.08, Day Low "
        "54.89, Day High 59.08; reload header did not finish but news widget "
        "confirmed 57.28, -1.38%.)"
    ),
    "advanceDeclineRatio": 0.79,
    "adDifference": -204,
    "advanceDeclineAsOf": (
        "Dec 8, 2026 close (barchart $ADRN/$ADDN quote pages, live browser "
        "Dec 8 ~17:00-17:04 ET; $ADRN 0.79, prev close 0.33 matches stored "
        "Dec 7 value; $ADDN -204, prev close -895 matches stored restated "
        "Dec 7 value. FLAG: Momentum page counts conflict - advancing 870 / "
        "declining 955 (ratio 0.91, net -85) vs $ADRN/$ADDN 0.79/-204 "
        "(implies ~767 adv / 971 dec). $ADRN/$ADDN series kept for "
        "consistency with prior runs; discrepancy flagged, not substituted.)"
    ),
    "newHighs": 82,
    "newLows": 439,
    "nasdaqHighs": 59,
    "nasdaqLows": 301,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 8, 2026 (barchart highs-lows Summary tab, live browser Dec 8 "
        "~17:01-17:04 ET, Last Updated 12/08/2026 17:01 ET; 52-week row: "
        "Overall 82/439, NYSE 21/118, Nasdaq 59/301, Arca 2/20. FLAG: first "
        "load of the same page (Last Updated 16:50 ET) showed Overall 162/457 "
        "(NYSE 70/133, Nasdaq 60/301, Arca 32/23) - Barchart revised the "
        "figures after the close; the 17:01 snapshot is the latest and was "
        "stable across two reloads, but the Momentum page's own summary table "
        "(Overall 83/437) is within 1-2 of it, so treat the counts as "
        "Barchart-revised, not a single clean final.)"
    ),
    "note": (
        "Breadth weakened further on a +0.45% SPY day: A/D 0.79/-204 (vs "
        "0.33/-895 Dec 7, but the Momentum-page counts imply 0.91/-85 - see "
        "advanceDeclineAsOf flag), above-50-day down 2.59 pts to 58.28, "
        "above-200-day down 0.80 pts to 57.28. New 52-week lows jumped to 439 "
        "overall (vs 307 Dec 7) while highs fell to 82 (vs 88)."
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
