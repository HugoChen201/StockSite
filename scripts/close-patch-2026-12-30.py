#!/usr/bin/env python3
"""Close patch 2026-12-30: final closing internals for Dec 30, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars 9:30-16:00): open 736.42, 10:00 bar
  close 735.95 (-0.0638%), 15:00 bar close 727.92, close 729.61 (+0.2322%
  last hour). SMI = 997.29 + 0.0638 + 0.2322 = 997.59 (+0.30). Daily close
  agrees (729.61). SPY -0.90% on the day (736.27 -> 729.61). Convention
  re-verified against stored Dec 29 inputs.
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 16.82 (+8.17% vs 15.55), VIX3M
  19.12 (+3.63% vs 18.45), ratio 1.14 contango (calm).
- Breadth (Barchart live browser ~17:00 ET): $S5FI 42.14 (prev 50.09
  matches stored Dec 29), $S5TH 54.07 (prev 56.85 matches); $ADRN 0.15 /
  $ADDN -1,319 (16:42 ET; FLAG Key Turning Points -1,318, $ADRN prev-close
  1.00 placeholder vs stored 0.77, $ADDN prev -224 matches stored
  late-revised Dec 29); highs/lows Overall 73/289, NYSE 24/57, Nasdaq
  47/216, Arca 2/16 (Last Updated 12/30/2026 16:50 ET).
- CNN Fear & Greed live: 44 Fear, prev close 49 (matches stored Dec 29),
  1wk 51, 1mo 30; last updated Dec 30 4:41:18 PM ET.
- YCharts P/C re-verified (text fetch crawled Dec 30 21:59 UTC): Dec 29
  finals still latest (eq 0.60 / idx 0.94 / total 0.83), Dec 28 rows match
  stored. Dec 30 finals due 20:00 EST - carried Dec 29.
- Flows: no Dec 30-dated etfaction Daily ETF Flow Analysis post (homepage +
  category checked live ~17:00 ET; Dec 30 posts are volume/review only).
  Dec 29 session flows unavailable - carried Dec 28 session.
- AAII / FedWatch carried untouched.
"""
import copy, json
REPO = "/home/hatch/workspace/StockSite"
data = json.load(open(f"{REPO}/data.json"))
mi = copy.deepcopy(data["MARKET_INTERNALS"])
assert mi["smi"]["series"][-1] == {"date": "Dec 29", "value": 997.29}

mi["vixTerm"].update({
    "spot": 16.82, "spotPrev": 15.55, "spotChange": 1.27,
    "spotChangePct": 8.17,
    "threeMonth": 19.12, "threeMonthPrev": 18.45,
    "threeMonthChangePct": 3.63, "threeMonthChange": 0.67,
    "ratio": 1.14, "state": "Contango (calm)",
    "asof": "Dec 30, 2026 close",
    "note": ("^VIX3M 3-month VIX. 19.12/16.82 = 1.14 - contango narrowed "
             "as spot VIX rose 8.17% on the Dec 30 session (SPY -0.90%, "
             "736.27 -> 729.61) while the 3-month rose 3.63%. Yahoo daily "
             "closes; prev closes are Dec 29 verified values "
             "(15.55/18.45). Supersedes 3:55 PM 5-min intraday values "
             "(16.89/19.16) and their stale prev fields. ^VXV still "
             "returns no Yahoo chart data (known issue since Oct 1).")})

mi["putCall"].update({
    "asof": ("Dec 29, 2026 finals (ycharts, text fetch crawled Dec 30 "
             "21:59 UTC; latest rows Dec 29: equity 0.60, index 0.94, "
             "total 0.83; Dec 28 index row 0.95 matches stored - no "
             "restatement. Next release Dec 30 20:00 EST.)"),
    "note": ("Dec 29 finals carried: equity 0.60, index 0.94, total 0.83. "
             "Dec 30 finals due 20:00 EST, not yet posted at 17:00 ET "
             "close refresh - Dec 30 put/call unavailable.")})

mi["flowsAsOf"] = (
    "Dec 28, 2026 session CARRIED - no Dec 30-dated Daily ETF Flow "
    "Analysis on etfaction.com as of Dec 30 ~17:00 ET (homepage + ETF "
    "Flow Report category checked live; Dec 30 posts are volume/review "
    "only, latest flow report is Dec 29-dated Dec 28-session: SPY "
    "+$295.9M / QQQ -$6.60B / IWM -$576.3M). Dec 29 session flows "
    "unavailable.")

mi["fearGreed"].update({
    "value": 44, "label": "Fear", "previousClose": 49,
    "oneWeekAgo": 51, "oneMonthAgo": 30,
    "asof": "Dec 30, 2026 close",
    "note": ("Dec 30 close 44 Fear - CNN official live page (browser "
             "Dec 30 ~17:00 ET, last updated Dec 30 4:41:18 PM ET): "
             "current 44 Fear, previous close 49 Neutral (matches "
             "stored Dec 29), 1 week ago 51 Neutral, 1 month ago "
             "30 Fear.")})

smi = mi["smi"]
smi["series"].append({"date": "Dec 30", "value": 997.59})
smi["inputs"] = ("SPY open 736.42 (Yahoo 1m, 9:30 bar open); 10:00 bar "
                 "close 735.95 (-0.0638%); 15:00 bar close 727.92; final "
                 "close 729.61 (+0.2322% last hour). 997.29 - (-0.0638) + "
                 "0.2322 = 997.59. 391 bars verified, 9:30-16:00; daily "
                 "close agrees (729.61).")
smi.update({"status": "Finalized", "latest": 997.59, "change": 0.3,
            "asof": ("Dec 30, 2026 close (391 verified SPY 1m bars: open "
                     "736.42, 10:00 bar 735.95 -0.0638%, 15:00 bar "
                     "727.92, close 729.61 +0.2322%; daily close agrees)"),
            "note": ("Self-computed Don Hays-style (SPY proxy), never "
                     "SentimenTrader. Dec 30: -first-30-min (-0.0638%) + "
                     "last-hour (+0.2322%) = +0.30. Soft open and a firm "
                     "last-hour bounce off the lows on a -0.90% SPY day "
                     "(736.27 -> 729.61) - smart-money read firmed "
                     "despite broad selling.")})
for k in ("intraday", "intradayAsOf", "intradayInputs"):
    smi.pop(k, None)

mi["breadth"].update({
    "above50": 42.14, "above50Prev": 50.09,
    "above50AsOf": ("Dec 30, 2026 close (barchart $S5FI, live browser "
                    "Dec 30 ~17:00 ET; 42.14, 16:39 ET stamp, prev close "
                    "50.09 matches stored Dec 29 value - no restatement.)"),
    "above200": 54.07, "above200Prev": 56.85,
    "above200AsOf": ("Dec 30, 2026 close (barchart $S5TH, live browser "
                     "Dec 30 ~17:00 ET; 54.07, 16:39 ET stamp, prev close "
                     "56.85 matches stored Dec 29 value - no restatement.)"),
    "advanceDeclineRatio": 0.15, "adDifference": -1319,
    "advanceDeclineAsOf": ("Dec 30, 2026 close (barchart $ADRN/$ADDN quote "
                           "pages, live browser Dec 30 ~17:00 ET; both "
                           "16:42 ET stamps; $ADDN prev close -224 matches "
                           "stored late-revised Dec 29; FLAG $ADDN Key "
                           "Turning Points last price -1,318 vs headline "
                           "-1,319 stored, $ADRN prev-close field 1.00 "
                           "placeholder vs stored Dec 29 0.77 (known "
                           "Barchart issue). No advancer/decliner counts "
                           "shown.)"),
    "newHighs": 73, "newLows": 289, "nasdaqHighs": 47, "nasdaqLows": 216,
    "spHighs": None, "spLows": None,
    "highLowAsOf": ("Dec 30, 2026 (barchart highs-lows summary, live "
                    "browser Dec 30 ~17:00 ET, Last Updated 12/30/2026 "
                    "16:50 ET; 52-week row: Overall 73/289, NYSE 24/57, "
                    "Nasdaq 47/216, Arca 2/16; components sum to overall.)"),
    "note": ("Breadth deteriorated sharply on the -0.90% SPY day Dec 30: "
             "A/D 0.15/-1,319, above-50-day 42.14 (from 50.09), "
             "above-200-day 54.07 (from 56.85). New 52-week lows expanded "
             "to 289 vs highs 73.")})

json.dump({"MARKET_INTERNALS": mi}, open("/tmp/patch.json", "w"), indent=1)
print("patch written; SMI", smi["latest"], smi["change"])
