#!/usr/bin/env python3
"""Close patch 2026-12-02: final closing internals for Dec 2, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 737.95, 10:00 bar close 739.70
  (+0.2371%), 15:00 bar close 740.40, close 738.86 (-0.2080% last hour).
  SMI = 999.55 - 0.2371 - 0.2080 = 999.10 (-0.45).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 18.38 (-4.57% vs 19.26),
  VIX3M 20.25 (-2.55% vs 20.78), ratio 1.10 contango. Phantom Nov 26 bar ignored.
- CNN F&G JSON (production.dataviz.cnn.io, 4:48 PM ET): 32.43 -> 32 Fear,
  prev close 34.97 confirms stored Dec 1 = 35.
- Barchart live browser (17:00-17:05 ET): $S5FI 64.01 (prev 62.82),
  $S5TH 60.83 (prev 58.44), NYSE A/D 1,097/728 net +369 ratio 1.51 (calc),
  highs/lows Overall 88/100, NYSE 30/29, Nasdaq 57/67, Arca 1/4.
- YCharts P/C re-verified (text fetch crawled 22:00 UTC): Dec 1 finals still
  latest (0.56/1.10/0.88); Dec 2 finals due 20:00 EST. Nov 27 flag resolved.
- Flows carried: Dec 1 session (ETF Action T+1; Dec 2 session posts Dec 3).
- AAII carried: week ending Dec 2 publishes Dec 3.
"""
import copy
import json

REPO = "/home/hatch/workspace/StockSite"
with open(f"{REPO}/data.json") as f:
    data = json.load(f)

mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- Fear & Greed (CNN live, Dec 2 close) ---
mi["fearGreed"].update({
    "value": 32,
    "label": "Fear",
    "previousClose": 35,
    "oneWeekAgo": 10,
    "oneMonthAgo": 26,
    "asof": "Dec 2, 2026 close (CNN live, last updated 4:48:06 PM ET)",
    "note": (
        "VERIFIED Dec 2 ~5:05 PM ET: CNN official JSON (production.dataviz.cnn.io, "
        "browser UA + Referer) score 32.43 -> 32 Fear; previous_close 34.97 confirms "
        "the stored Dec 1 close of 35. Fear eased 3 points on a flat day (SPY -0.03%) "
        "but stays in Fear. NOTE: CNN's previous_1_week (20.91) and previous_1_month "
        "(19.39) fields diverge from stored closes (same series-vs-close quirk as "
        "Dec 1) - oneWeekAgo/oneMonthAgo carried unchanged."
    ),
})

# --- VIX term structure (Yahoo daily closes) ---
mi["vixTerm"].update({
    "spot": 18.38,
    "spotPrev": 19.26,
    "spotChange": -0.88,
    "spotChangePct": -4.57,
    "threeMonth": 20.25,
    "threeMonthPrev": 20.78,
    "threeMonthChangePct": -2.55,
    "ratio": 1.10,
    "state": "Contango (calm)",
    "asof": "Dec 02, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 20.25/18.38 = 1.10 - term structure in contango; "
        "spot VIX fell 4.57% on Dec 2 as SPY slipped 0.03% (738.86 vs 739.05). "
        "Yahoo daily closes. CAUTION: Yahoo's ^VIX series again carries a phantom "
        "bar dated Nov 26 (26.80) though Nov 26 was Thanksgiving (market closed) - "
        "NOT used; the move is vs the Dec 1 close 19.26. ^VXV still returns no "
        "Yahoo chart data (known issue since Oct 1)."
    ),
})

# --- Put/call (Dec 1 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.56,
    "equityAsOf": "Dec 1, 2026 (ycharts)",
    "index": 1.10,
    "indexAsOf": "Dec 1, 2026 (ycharts)",
    "total": 0.88,
    "totalAsOf": "Dec 1, 2026 (ycharts)",
    "asof": (
        "Dec 1, 2026 finals (ycharts, re-verified Dec 2 ~5:05 PM ET via text fetch "
        "crawled 22:00 UTC; latest rows still Dec 1 on all three pages: equity 0.56, "
        "index 1.10, total 0.88. Nov 30 rows match stored exactly - 0.57/1.06/0.89, "
        "no restatement. FLAG RESOLVED: text fetch confirms Nov 27 index 1.08 / "
        "total 0.83, matching stored - the Dec 1 live-read 1.16/0.93 was the error. "
        "Next release Dec 2 20:00 EST.)"
    ),
})

# --- Breadth (Barchart live browser, Dec 2 close) ---
mi["breadth"].update({
    "above50": 64.01,
    "above50Prev": 62.82,
    "above50AsOf": (
        "Dec 2, 2026 close (barchart $S5FI, live browser, 17:01 ET; prev close 62.82 "
        "= Dec 1 close, matches stored exactly. Stored: 64.01, +1.19 pts vs Dec 1.)"
    ),
    "above200": 60.83,
    "above200Prev": 58.44,
    "above200AsOf": (
        "Dec 2, 2026 close (barchart $S5TH, live browser, 17:01 ET; prev close 58.44 "
        "= Dec 1 close, matches stored exactly. Stored: 60.83, +2.39 pts vs Dec 1.)"
    ),
    "advanceDeclineRatio": 1.51,
    "adDifference": 369.0,
    "advanceDeclineAsOf": (
        "Dec 2, 2026 close (barchart momentum page, live browser; advancing 1,097, "
        "declining 728, unchanged 12; ratio calculated 1,097/728 = 1.51 - Barchart "
        "prints no ratio on this page; $ADRN/$ADDN quote pages not used - the "
        "/stocks/indices/nyse/advances-declines URL 404s on live Barchart)"
    ),
    "newHighs": 30,
    "newLows": 29,
    "nasdaqHighs": 57,
    "nasdaqLows": 67,
    "spHighs": None,
    "spLows": None,
    "highLowAsOf": (
        "Dec 2, 2026 (barchart highs-lows Summary tab, live browser, Last Updated "
        "12/02/2026 17:01 ET; 52-week row: Overall 88/100, NYSE 30/29, Nasdaq 57/67, "
        "Arca 1/4)"
    ),
    "note": (
        "Breadth improved on a flat day (SPY -0.03%): A/D 1.51/+369 (vs 1.06/+54 "
        "Dec 1), above-50-day up 1.19 pts to 64.01, above-200-day up 2.39 pts to "
        "60.83. New highs rose 58->88 and new lows fell 117->100 - Nasdaq still "
        "carries most of the lows (67 of 100). FLAG: momentum-page table showed "
        "Overall 90 highs / Nasdaq 59 highs on reload ~17:04 ET vs dedicated "
        "summary page 88/57 (lows agreed everywhere); summary page used as primary, "
        "re-verify AM. NOTE: A/D sourced from Barchart momentum page this run - "
        "the $ADVN/$DECN quote-page route 404s."
    ),
})

# --- SMI (finalized from 391 verified SPY 1m bars) ---
mi["smi"].update({
    "status": "Finalized",
    "latest": 999.10,
    "change": -0.45,
    "asof": (
        "Dec 2, 2026 close (391 verified SPY 1m bars: open 737.95, 10:00 bar 739.70 "
        "+0.2371%, 15:00 bar 740.40, close 738.86 -0.2080%; daily close agrees)"
    ),
})
mi["smi"]["series"].append({"date": "Dec 02", "value": 999.10})

# --- Flows / AAII / FedWatch / macroEvents: carried (no new data posted yet) ---
# Flows: Dec 2 session report posts Dec 3 (T+1). AAII week ending Dec 2 publishes Dec 3.

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f)
print("patch written to /tmp/patch.json")
print("SMI 999.10 (-0.45) | VIX 18.38 (-4.57%) | F&G 32 Fear | A/D 1.51/+369")
