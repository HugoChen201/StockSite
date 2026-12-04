#!/usr/bin/env python3
"""Close patch 2026-12-04: final closing internals for Dec 4, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 734.11, 10:00 bar close 732.23
  (-0.2560%), 15:00 bar close 728.32, close 728.08 (-0.0330% last hour).
  SMI = 998.88 + 0.2560 - 0.0330 = 999.10 (+0.22). Daily close agrees (728.08).
  Convention confirmed vs Dec 3 (10:00-bar / 15:00-bar). SPY -1.50% on the day
  (739.18 -> 728.08), jobs-report selloff.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 21.67 (+17.39% vs 18.46),
  VIX3M 22.54 (+10.98% vs 20.31), ratio 1.04 contango. Phantom Nov 26 bar ignored.
- Breadth (Barchart live browser, task fffe01f3, 22:03-22:07 UTC): $S5FI 64.14
  (prev close 63.94), $S5TH 60.35 (prev 61.75); NYSE A/D 931 adv / 876 dec,
  ratio 1.06, diff +55; highs/lows Overall 143/162, NYSE 58/48, Nasdaq 84/110
  (Last Updated 12/04/2026 16:58 ET). RESTATEMENTS: Barchart prev closes now
  show Dec 3 $S5FI 63.94 (stored 64.01) and $S5TH 61.75 (stored 61.82) - both
  -0.07 vs stored; $ADRN prev close prints 1.00 vs stored 1.01 (911/901 = 1.011,
  rounding). A/D pages served an earlier 16:42 ET snapshot on re-load
  (928/879/49/1.05); finals used are the later 16:54 ET header values,
  corroborated by Key Turning Points Last Price (931/876/55/1.06).
- YCharts P/C re-verified (text fetch crawled 22:03-22:04 UTC): Dec 3 finals still
  latest (0.47/0.93/0.80), Dec 2/Dec 1 rows match stored exactly; Dec 4 finals
  due 20:00 EST.
- Fear & Greed carried Dec 3 (47 Neutral): whit3rabbit CSV Dec 4 row still
  repeats 47.11, not yet updated for the Dec 4 close.
- Flows carried Dec 2 session: no Dec 4 ETF Action flows report for the Dec 3
  session posted yet (Dec 4 posts are macro overviews only).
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
    "spot": 21.67,
    "spotPrev": 18.46,
    "spotChange": 3.21,
    "spotChangePct": 17.39,
    "threeMonth": 22.54,
    "threeMonthPrev": 20.31,
    "threeMonthChangePct": 10.98,
    "ratio": 1.04,
    "state": "Contango (calm)",
    "asof": "Dec 04, 2026 close",
    "note": (
        "^VIX3M 3-month VIX. 22.54/21.67 = 1.04 - term structure in contango; "
        "spot VIX jumped 17.39% on Dec 4 as SPY fell 1.50% (728.08 vs 739.18) "
        "on the jobs report. Yahoo daily closes. CAUTION: Yahoo's ^VIX series "
        "again carries a phantom bar dated Nov 26 (26.80) though Nov 26 was "
        "Thanksgiving (market closed) - NOT used; the move is vs the Dec 3 "
        "close 18.46. ^VXV still returns no Yahoo chart data (known issue "
        "since Oct 1). Intraday 3:55 PM ET 5-min values (21.71/22.30) superseded "
        "by the final close."
    ),
})

# --- Put/call (Dec 3 finals carried, re-verified) ---
mi["putCall"].update({
    "equity": 0.47,
    "equityAsOf": "Dec 3, 2026 (ycharts)",
    "index": 0.93,
    "indexAsOf": "Dec 3, 2026 (ycharts)",
    "total": 0.80,
    "totalAsOf": "Dec 3, 2026 (ycharts)",
    "asof": (
        "Dec 3, 2026 finals (ycharts, re-verified Dec 4 ~5:05 PM ET via text fetch "
        "crawled 22:03-22:04 UTC; latest rows still Dec 3 on all three pages: equity 0.47, "
        "index 0.93, total 0.80. Dec 2 and Dec 1 rows match stored exactly - 0.55/1.00/0.81 "
        "and 0.56/1.10/0.88, no restatement. Next release Dec 4 20:00 EST.)"
    ),
})

# --- SMI (finalized from 391 verified SPY 1m bars) ---
mi["smi"].update({
    "status": "Finalized",
    "latest": 999.10,
    "change": 0.22,
    "asof": (
        "Dec 4, 2026 close (391 verified SPY 1m bars: open 734.11, 10:00 bar 732.23 "
        "-0.2560%, 15:00 bar 728.32, close 728.08 -0.0330%; daily close agrees)"
    ),
})
mi["smi"]["series"].append({"date": "Dec 04", "value": 999.10})

# --- Breadth (Barchart live browser, Dec 4 finals) ---
mi["breadth"].update({
    "above50": 64.14,
    "above50Prev": 63.94,
    "above50AsOf": (
        "Dec 4, 2026 close (barchart $S5FI, live browser; Quote Overview Fri Dec 4, 2026, "
        "16:39-16:51 ET loads, value unchanged. RESTATEMENT: prev close now prints 63.94 "
        "vs stored Dec 3 close 64.01.)"
    ),
    "above200": 60.35,
    "above200Prev": 61.75,
    "above200AsOf": (
        "Dec 4, 2026 close (barchart $S5TH, live browser; Quote Overview Fri Dec 4, 2026, "
        "16:39-16:51 ET loads, value unchanged. RESTATEMENT: prev close now prints 61.75 "
        "vs stored Dec 3 close 61.82.)"
    ),
    "advanceDeclineRatio": 1.06,
    "adDifference": 55.0,
    "advanceDeclineAsOf": (
        "Dec 4, 2026 close (barchart $ADVN/$DECN/$ADRN/$ADDN quote pages, live browser, "
        "16:54 ET header; advancing 931, declining 876; ratio 931/876 = 1.06 and diff "
        "931-876 = +55, both match Barchart's printed $ADRN 1.06 / $ADDN 55. FLAG: pages "
        "served an earlier 16:42 ET snapshot on re-load (928/879/49/1.05); finals used are "
        "the later 16:54 ET values, corroborated by Key Turning Points Last Price. "
        "$ADRN prev close prints 1.00 vs stored Dec 3 1.01 (911/901 = 1.011, rounding); "
        "$ADDN prev close 10.00 matches stored +10.)"
    ),
    "newHighs": 58,
    "newLows": 48,
    "nasdaqHighs": 84,
    "nasdaqLows": 110,
    "highLowAsOf": (
        "Dec 4, 2026 (barchart highs-lows Summary tab, live browser, Last Updated "
        "12/04/2026 16:58 ET; 52-week row: Overall 143/162, NYSE 58/48, Nasdaq 84/110, "
        "Arca 1/4. Highs list page corroborates 143 total, Last Updated 17:04 ET.)"
    ),
    "note": (
        "Breadth held up better than the index on a -1.50% SPY day: A/D 1.06/+55 "
        "(vs 1.01/+10 Dec 3), above-50-day up 0.20 pts to 64.14, above-200-day down "
        "1.40 pts to 60.35. New highs jumped 92->143 overall while new lows fell "
        "184->162 - breadth improved under the surface despite the index selloff. "
        "Barchart restated Dec 3 closes: $S5FI 64.01->63.94, $S5TH 61.82->61.75."
    ),
})

# --- Fear & Greed: carried Dec 3 (CSV not yet updated for Dec 4 close) ---
mi["fearGreed"].update({
    "value": 47,
    "label": "Neutral",
    "asof": "Dec 3, 2026 close",
    "note": (
        "CARRIED Dec 3 close (47 Neutral). Checked Dec 4 ~5:05 PM ET: whit3rabbit "
        "fallback CSV Dec 4 row still repeats 47.11 (not yet updated for the Dec 4 "
        "close); CNN direct JSON curl blocked ('I'm a teapot'). Stored CNN JSON 47.17 "
        "vs CSV 47.11 unchanged. Dec 4 value due with tomorrow's update."
    ),
})

# --- Flows: carried Dec 2 session (Dec 3-session report not yet posted) ---
mi["flowsAsOf"] = (
    "Dec 2, 2026 session (ETF Action report 'Large-Cap Value and Blend Lead Broad "
    "Equity Inflows', posted Dec 3; T+1 disclosure: data as of Dec 2, 2026, "
    "create/redeem activity from Wed Dec 2, 2026. Corroborated by etf.com Fund Flows "
    "Tool to rounding: SPY +$5,319.80M, QQQ -$3,215.28M, IWM -$922.30M. CARRIED Dec 4 "
    "~5:05 PM ET: no Dec 4 ETF Action flows report for the Dec 3 session posted yet "
    "(Dec 4 posts are macro overviews only). FLAG: ETF Action headline total $11.84B "
    "does NOT reconcile with its own asset-class components (~$12.53B: Equity $7.61B + "
    "Fixed Income $4.53B + Alternatives $0.47B + Asset Allocation $0.22B - Currency "
    "$0.30B) or etf.com's component sum ($12.52B); headline total recorded with the "
    "mismatch flagged.)"
)

patch = {"MARKET_INTERNALS": mi}
with open("/tmp/patch.json", "w") as f:
    json.dump(patch, f)
print("patch written to /tmp/patch.json")
print("SMI 999.10 (+0.22) | VIX 21.67 (+17.39%) | Breadth $S5FI 64.14 / $S5TH 60.35 / A/D 1.06 (+55) / H/L 143/162 | P/C carried Dec 3 finals 0.47/0.93/0.80")
