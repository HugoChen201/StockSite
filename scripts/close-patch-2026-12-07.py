#!/usr/bin/env python3
"""Close patch 2026-12-07: final closing internals for Dec 7, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 723.27, 10:00 bar close 723.35
  (+0.0117%), 15:00 bar close 719.36, close 721.14 (+0.2474% last hour).
  SMI = 999.10 - 0.0117 + 0.2474 = 999.34 (+0.24). Daily close agrees (721.14).
  Convention confirmed vs Dec 4 (10:00-bar / 15:00-bar). SPY -0.95% on the day
  (728.08 -> 721.14), second straight down day after the Dec 4 jobs selloff.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 23.26 (+7.34% vs 21.67 Dec 4),
  VIX3M 23.80 (+5.59% vs 22.54), ratio 1.02 contango. Phantom Nov 26 ^VIX bar
  (26.80) present again - Thanksgiving, NOT used. ^VXV still returns no Yahoo
  chart data (known issue since Oct 1). Intraday 3:55 PM ET 5-min values
  (23.39/23.92) superseded by the final close.
- Breadth (Barchart live browser, task 16cb7d8b, 17:01-17:03 ET): $S5FI 60.87
  (prev close 64.07 - matches stored restated Dec 4 value, no restatement),
  $S5TH 58.08 (prev 60.27 - matches stored); NYSE A/D ratio 0.33, diff -897
  header (advancing 457 / declining 1355); highs/lows Overall 75/304, NYSE
  30/88, Nasdaq 41/201, Arca 4/15 (Last Updated 12/07/2026 16:56 ET).
  FLAG: Barchart internal 1-unit inconsistency - $ADDN header -897 vs Key
  Turning Points -898; counts 457-1355 = -898, while the $ADVN chart label
  reads 458 (458-1355 = -897, matching the header). Ratio 457/1355 = 0.34
  vs printed $ADRN 0.33. Header values recorded, discrepancy flagged here.
- YCharts P/C re-verified (text fetch crawled 22:01 UTC): Dec 4 finals still
  latest (0.64/1.08/0.91), Dec 3/Dec 2 rows match stored exactly - no
  restatement. Dec 7 finals due 20:00 EST.
- Fear & Greed carried Dec 4 (40 Fear): whit3rabbit CSV latest row still
  Dec 4 (39.83); not yet updated for the Dec 7 close.
- Flows: ETF Action Dec 7 report 'Fixed Income Surges as Large-Cap Blend
  Stumbles' gives SPY 1-day flow ($4.95B). Session attributed to Dec 4 via
  the T+1 pattern (Dec 3 report covered Dec 2; no flows post Dec 4-6) and
  Friday-selloff magnitudes - NOT stated on the page, flagged as inferred.
  QQQ/IWM Dec 4 values are not in the free tables (only top-5 leaders/
  laggards shown), so they stay on Dec 2 last-good, labeled as such.
  Asset-class components sum ~$0.62B, reconciling with the $621.6M headline
  total this time (unlike the Dec 2 report's mismatch).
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
    "spot": 23.26,
    "spotPrev": 21.67,
    "spotChange": 1.59,
    "spotChangePct": 7.34,
    "threeMonth": 23.80,
    "threeMonthPrev": 22.54,
    "threeMonthChangePct": 5.59,
    "ratio": 1.02,
    "state": "Contango (calm)",
    "asof": "Dec 07, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 23.80/23.26 = 1.02 - term structure in contango; "
        "spot VIX rose 7.34% on Dec 7 as SPY fell 0.95% (728.08 -> 721.14), a "
        "second straight down day after the Dec 4 jobs-report selloff. Yahoo "
        "daily closes. CAUTION: Yahoo's ^VIX series again carries a phantom bar "
        "dated Nov 26 (26.80) though Nov 26 was Thanksgiving (market closed) - "
        "NOT used; the move is vs the Dec 4 close 21.67. ^VXV still returns no "
        "Yahoo chart data (known issue since Oct 1). Intraday 3:55 PM ET 5-min "
        "values (23.39/23.92) superseded by the final close."
    ),
})

# --- Put/call (Dec 4 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.64,
    "equityAsOf": "Dec 4, 2026 (ycharts)",
    "index": 1.08,
    "indexAsOf": "Dec 4, 2026 (ycharts)",
    "total": 0.91,
    "totalAsOf": "Dec 4, 2026 (ycharts)",
    "asof": (
        "Dec 4, 2026 finals (ycharts, re-verified Dec 7 ~5:05 PM ET via text fetch "
        "crawled 22:01 UTC; latest rows still Dec 4 on all three pages: equity 0.64, "
        "index 1.08, total 0.91. Dec 3 and Dec 2 rows match stored exactly - 0.47/0.93/0.80 "
        "and 0.55/1.00/0.81, no restatement. Next release Dec 7 20:00 EST.)"
    ),
    "note": (
        "CARRIED Dec 4 finals: equity 0.64, index 1.08, total 0.91 - put buying stayed "
        "elevated after the Dec 4 jobs-report selloff. Dec 7 finals due 20:00 EST tonight."
    ),
})

# --- SMI (finalized from 391 verified SPY 1m bars) ---
mi["smi"].update({
    "status": "Finalized",
    "latest": 999.34,
    "change": 0.24,
    "asof": (
        "Dec 7, 2026 close (391 verified SPY 1m bars: open 723.27, 10:00 bar 723.35 "
        "+0.0117%, 15:00 bar 719.36, close 721.14 +0.2474%; daily close agrees)"
    ),
})
mi["smi"]["series"].append({"date": "Dec 07", "value": 999.34})

# --- Breadth (Barchart live browser, Dec 7 finals) ---
mi["breadth"].update({
    "above50": 60.87,
    "above50Prev": 64.07,
    "above50AsOf": (
        "Dec 7, 2026 close (barchart $S5FI, live browser Dec 7 ~5:01-5:02 PM ET; "
        "Quote Overview Mon Dec 7, 2026, timestamp 16:39 ET; prev close 64.07 matches "
        "stored restated Dec 4 value - no restatement. Reload at ~5:02 PM ET unchanged.)"
    ),
    "above200": 58.08,
    "above200Prev": 60.27,
    "above200AsOf": (
        "Dec 7, 2026 close (barchart $S5TH, live browser Dec 7 ~5:01-5:02 PM ET; "
        "Quote Overview Mon Dec 7, 2026, timestamp 16:52 ET; prev close 60.27 matches "
        "stored restated Dec 4 value - no restatement.)"
    ),
    "advanceDeclineRatio": 0.33,
    "adDifference": -897.0,
    "advanceDeclineAsOf": (
        "Dec 7, 2026 close (barchart $ADRN/$ADDN/$ADVN/$DECN quote pages, live browser "
        "Dec 7 ~5:01-5:03 PM ET; $ADRN 0.33, prev close 1.06; $ADDN -897 header, prev "
        "close +55; advancing 457, declining 1355. FLAG: Barchart internal 1-unit "
        "inconsistency - $ADDN Key Turning Points shows -898 and 457-1355 = -898, while "
        "the $ADVN chart label reads 458 (458-1355 = -897, matching the header); ratio "
        "457/1355 = 0.34 vs printed $ADRN 0.33. Header values recorded.)"
    ),
    "newHighs": 30,
    "newLows": 88,
    "nasdaqHighs": 41,
    "nasdaqLows": 201,
    "highLowAsOf": (
        "Dec 7, 2026 (barchart highs-lows Summary tab, live browser Dec 7 ~5:02 PM ET, "
        "Last Updated 12/07/2026 16:56 ET; 52-week row: Overall 75/304, NYSE 30/88, "
        "Nasdaq 41/201, Arca 4/15.)"
    ),
    "note": (
        "Breadth deteriorated sharply on a -0.95% SPY day: A/D 0.33/-897 (vs 1.06/+55 Dec 4), "
        "above-50-day down 3.20 pts to 60.87, above-200-day down 2.19 pts to 58.08. New "
        "52-week lows jumped to 304 overall (vs 168 Dec 4) while highs fell to 75 (vs 150)."
    ),
})

# --- Fear & Greed: carried Dec 4 (CSV not yet updated for Dec 7 close) ---
mi["fearGreed"].update({
    "value": 40,
    "label": "Fear",
    "asof": "Dec 4, 2026 close",
    "note": (
        "CARRIED Dec 4 close (40 Fear). Checked Dec 7 ~5:05 PM ET: whit3rabbit "
        "fallback CSV latest row still Dec 4 (39.83); Dec 3 row 41.94 (restated) and "
        "Dec 2 row 43.2 unchanged. Dec 7 value due with tomorrow's update."
    ),
})

# --- Flows: SPY updated to Dec 4 session; QQQ/IWM carried Dec 2 ---
mi["flows"] = [
    {"ticker": "SPY", "value": -4.95, "label": "$4.95B outflow (Dec 4 session)"},
    {"ticker": "QQQ", "value": -3.22, "label": "$3.22B outflow (Dec 2 session - last good; Dec 4 value not in ETF Action free tables)"},
    {"ticker": "IWM", "value": -0.92, "label": "$0.92B outflow (Dec 2 session - last good; Dec 4 value not in ETF Action free tables)"},
]
mi["flowsAsOf"] = (
    "SPY: Dec 4, 2026 session (ETF Action report 'Fixed Income Surges as Large-Cap "
    "Blend Stumbles', posted Dec 7; U.S. Size & Style table, SPY 1-day flow ($4.95B). "
    "Session attributed to Dec 4 via the T+1 pattern - Dec 3 report covered Dec 2 and no "
    "flows post appeared Dec 4-6 - and Friday-selloff magnitudes; the report itself states "
    "no data date, so the attribution is inferred, not stated. QQQ/IWM: Dec 2 session "
    "last-good (ETF Action free tables show only top-5 leaders/laggards; etf.com Fund "
    "Flows Tool is JS-gated in text fetch). Asset-class components sum ~$0.62B, "
    "reconciling with the $621.6M headline total this time. CARRIED Dec 7 ~5:05 PM ET "
    "for QQQ/IWM only."
)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f)
print("patch written to /tmp/patch.json")
print("SMI 999.34 (+0.24) | VIX 23.26 (+7.34%) | Breadth $S5FI 60.87 / $S5TH 58.08 / A/D 0.33 (-897) / H/L 75/304 | P/C carried Dec 4 finals 0.64/1.08/0.91 | Flows SPY -$4.95B (Dec 4), QQQ/IWM carried Dec 2")
