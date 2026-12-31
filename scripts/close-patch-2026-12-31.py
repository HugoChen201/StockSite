#!/usr/bin/env python3
"""Close patch 2026-12-31: final closing internals for Dec 31, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars 9:30-16:00): open 728.30, 10:00 bar
  close 726.93 (-0.1881%), 15:00 bar close 722.15, close 723.41 (+0.1745%
  last hour). SMI = 997.59 + 0.1881 + 0.1745 = 997.95 (+0.36). Daily close
  agrees (723.41). SPY -0.85% on the day (729.61 -> 723.41).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 17.69 (+5.17% vs 16.82), VIX3M
  19.80 (+3.56% vs 19.12), ratio 1.12 contango (calm).
- Breadth (Barchart live browser ~17:00 ET): $S5FI 35.78 (prev 42.14
  matches stored Dec 30), $S5TH 50.49 (prev 54.07 matches); $ADRN 0.32 /
  $ADDN -915 (16:37 ET; FLAG $ADDN Key Turning Points -914 vs headline
  -915 stored, $ADRN prev-close 1.00 placeholder vs stored 0.15, $ADDN
  prev -1,317 matches stored late-revised Dec 30); highs/lows
  Overall 20/325, NYSE 9/100, Nasdaq 10/211, Arca 1/14 (Last Updated
  12/31/2026 16:55 ET).
- CNN Fear & Greed live: 41 Fear, prev close 44 (matches stored Dec 30),
  1wk 52, 1mo 30; last updated Dec 31 4:43:16 PM ET.
- YCharts P/C re-verified (text fetch crawled Dec 31 21:59 UTC): Dec 30
  finals still latest (eq 0.63 / idx 1.08 / total 0.98), Dec 29 index row
  0.94 matches stored. Dec 31 finals due 20:00 EST - carried Dec 30.
- Flows: etfaction Dec 31-dated Daily ETF Flow Analysis, data as of
  Dec 30 session (87.4% coverage, may revise): QQQ +$2.63B, IWM -$266.6M,
  SPY not in tables - unavailable, not zero.
- AAII / FedWatch carried untouched.
"""
import copy, json
REPO = "/home/hatch/workspace/StockSite"
data = json.load(open(f"{REPO}/data.json"))
mi = copy.deepcopy(data["MARKET_INTERNALS"])
assert mi["smi"]["series"][-1] == {"date": "Dec 30", "value": 997.59}

mi["vixTerm"].update({
    "spot": 17.69, "spotPrev": 16.82, "spotChange": 0.87,
    "spotChangePct": 5.17,
    "threeMonth": 19.80, "threeMonthPrev": 19.12,
    "threeMonthChangePct": 3.56, "threeMonthChange": 0.68,
    "ratio": 1.12, "state": "Contango (calm)",
    "asof": "Dec 31, 2026 close",
    "note": ("^VIX3M 3-month VIX. 19.80/17.69 = 1.12 - contango narrowed "
             "as spot VIX rose 5.17% on the Dec 31 session (SPY -0.85%, "
             "729.61 -> 723.41) while the 3-month rose 3.56%. Yahoo daily "
             "closes; prev closes are Dec 30 verified values "
             "(16.82/19.12). Supersedes 3:55 PM 5-min intraday values "
             "(17.87/19.87) and their stale prev fields. ^VXV still "
             "returns no Yahoo chart data (known issue since Oct 1).")})

mi["putCall"].update({
    "asof": ("Dec 30, 2026 finals (ycharts, text fetch crawled Dec 31 "
             "21:59 UTC; latest rows Dec 30: equity 0.63, index 1.08, "
             "total 0.98; Dec 29 index row 0.94 matches stored - no "
             "restatement. Next release Dec 31 20:00 EST.)"),
    "note": ("Dec 30 finals carried: equity 0.63, index 1.08, total 0.98. "
             "Dec 31 finals due 20:00 EST, not yet posted at 17:00 ET "
             "close refresh - Dec 31 put/call unavailable.")})

mi["flows"] = [
    {"label": "unavailable (not in Dec 30-session tables)", "ticker": "SPY",
     "value": None},
    {"label": "$2.63B inflow (Dec 30 session)", "ticker": "QQQ",
     "value": 2.63},
    {"label": "$266.6M outflow (Dec 30 session)", "ticker": "IWM",
     "value": -0.27},
]
mi["flowsAsOf"] = (
    "Dec 30, 2026 session - etfaction.com Dec 31-dated Daily ETF Flow "
    "Analysis 'Large-Cap Growth and Blend Lead Strong Equity Day' (page "
    "states data as of Dec 30, 87.4% coverage, figures may revise): QQQ "
    "+$2.63B, IWM -$266.6M; SPY not in leaders/laggards tables - "
    "unavailable, not zero. Supersedes carried Dec 28 session.")

mi["fearGreed"].update({
    "value": 41, "label": "Fear", "previousClose": 44,
    "oneWeekAgo": 52, "oneMonthAgo": 30,
    "asof": "Dec 31, 2026 close",
    "note": ("Dec 31 close 41 Fear - CNN official live page (browser "
             "Dec 31 ~17:00 ET, last updated Dec 31 4:43:16 PM ET): "
             "current 41 Fear, previous close 44 Fear (matches stored "
             "Dec 30), 1 week ago 52 Neutral, 1 month ago 30 Fear.")})

smi = mi["smi"]
smi["series"].append({"date": "Dec 31", "value": 997.95})
smi["inputs"] = ("SPY open 728.30 (Yahoo 1m, 9:30 bar open); 10:00 bar "
                 "close 726.93 (-0.1881%); 15:00 bar close 722.15; final "
                 "close 723.41 (+0.1745% last hour). 997.59 - (-0.1881) + "
                 "0.1745 = 997.95. 391 bars verified, 9:30-16:00; daily "
                 "close agrees (723.41).")
smi.update({"status": "Finalized", "latest": 997.95, "change": 0.36,
            "asof": ("Dec 31, 2026 close (391 verified SPY 1m bars: open "
                     "728.30, 10:00 bar 726.93 -0.1881%, 15:00 bar "
                     "722.15, close 723.41 +0.1745%; daily close agrees)"),
            "note": ("Self-computed Don Hays-style (SPY proxy), never "
                     "SentimenTrader. Dec 31: -first-30-min (-0.1881%) + "
                     "last-hour (+0.1745%) = +0.36. Soft open and a firm "
                     "last-hour bounce on a -0.85% SPY day "
                     "(729.61 -> 723.41) - smart-money read firmed "
                     "despite broad selling.")})
for k in ("intraday", "intradayAsOf", "intradayInputs"):
    smi.pop(k, None)

mi["breadth"].update({
    "above50": 35.78, "above50Prev": 42.14,
    "above50AsOf": ("Dec 31, 2026 close (barchart $S5FI, live browser "
                    "Dec 31 ~17:00 ET; 35.78, 16:34 ET stamp, prev close "
                    "42.14 matches stored Dec 30 value - no restatement.)"),
    "above200": 50.49, "above200Prev": 54.07,
    "above200AsOf": ("Dec 31, 2026 close (barchart $S5TH, live browser "
                     "Dec 31 ~17:00 ET; 50.49, 16:34 ET stamp, prev close "
                     "54.07 matches stored Dec 30 value - no restatement.)"),
    "advanceDeclineRatio": 0.32, "adDifference": -915,
    "advanceDeclineAsOf": ("Dec 31, 2026 close (barchart $ADRN/$ADDN quote "
                           "pages, live browser Dec 31 ~17:00 ET; both "
                           "16:37 ET stamps; $ADDN prev close -1,317 "
                           "matches stored late-revised Dec 30; FLAG "
                           "$ADDN Key Turning Points last price -914 vs "
                           "headline -915 stored, $ADRN prev-close field "
                           "1.00 placeholder vs stored Dec 30 0.15 (known "
                           "Barchart issue). No advancer/decliner counts "
                           "shown.)"),
    "newHighs": 20, "newLows": 325, "nasdaqHighs": 10, "nasdaqLows": 211,
    "spHighs": None, "spLows": None,
    "highLowAsOf": ("Dec 31, 2026 (barchart highs-lows summary, live "
                    "browser Dec 31 ~17:00 ET, Last Updated 12/31/2026 "
                    "16:55 ET; 52-week row: Overall 20/325, NYSE 9/100, "
                    "Nasdaq 10/211, Arca 1/14; components sum to overall.)"),
    "note": ("Breadth deteriorated further on the -0.85% SPY day Dec 31: "
             "A/D 0.32/-915, above-50-day 35.78 (from 42.14), "
             "above-200-day 50.49 (from 54.07). New 52-week lows expanded "
             "to 325 vs highs 20.")})

json.dump({"MARKET_INTERNALS": mi}, open("/tmp/patch.json", "w"), indent=1)
print("patch written; SMI", smi["latest"], smi["change"])
