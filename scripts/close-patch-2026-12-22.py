#!/usr/bin/env python3
"""Close patch 2026-12-22: final closing internals for Dec 22, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 728.88, 10:00 bar close
  726.67 (-0.3032%), 15:00 bar close 727.26, close 728.70 (+0.1980% last
  hour). SMI = 996.94 - (-0.3032) + 0.1980 = 997.44 (+0.50). Daily close
  agrees (728.70; daily open prints 728.90 vs 1m 9:30 open 728.88, 1m used
  per convention). SPY -0.38% on the day (731.48 -> 728.70).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 17.35 (+2.06% vs 17.00 Dec 21),
  VIX3M 20.13 (+1.21% vs 19.89), ratio 1.16 contango (calm).
- Breadth (Barchart live browser, read 17:00-17:02 ET, reload-confirmed):
  $S5FI 40.15 (prev 41.74 matches stored Dec 21), $S5TH 52.68 (prev 51.49
  matches); $ADRN 1.20 / $ADDN +166 (counts 986 adv / 820 dec, internally
  consistent; $ADRN prev-close field 1.00 vs stored 1.90 = placeholder
  error, other prev closes 567/1,191/624 match stored late-revised Dec 21);
  highs/lows Overall 52/193, NYSE 20/40, Nasdaq 29/142, Arca 3/11
  (Last Updated 12/22/2026 16:55 ET).
- YCharts P/C re-verified (text fetch crawled Dec 22 22:00 UTC): Dec 21
  finals still latest (0.57/0.87/0.76), Dec 18 rows match stored - no
  restatement. Dec 22 finals due 20:00 EST - carried Dec 21.
- Flows: etfaction Dec 22-dated "Fixed Income and Blend Equity Lead as
  Growth Lags" Daily ETF Flow Analysis, U.S. Size & Style 1-Day: SPY
  +$29.36B, QQQ +$1.05B; IWM not in top/bottom-5 tables (unavailable).
  Session inferred Dec 21 via T+1 pattern, page states no data date.
- Fear & Greed carried Dec 21 (whit3rabbit CSV tops at Dec 21, 40.14;
  no Dec 22 row yet). AAII / FedWatch carried untouched.
"""
import copy, json
REPO = "/home/hatch/workspace/StockSite"
data = json.load(open(f"{REPO}/data.json"))
mi = copy.deepcopy(data["MARKET_INTERNALS"])
assert mi["smi"]["series"][-1] == {"date": "Dec 21", "value": 996.94}

mi["vixTerm"].update({
    "spot": 17.35, "spotPrev": 17.0, "spotChange": 0.35, "spotChangePct": 2.06,
    "threeMonth": 20.13, "threeMonthPrev": 19.89, "threeMonthChangePct": 1.21,
    "threeMonthChange": 0.24, "ratio": 1.16, "state": "Contango (calm)",
    "asof": "Dec 22, 2026 close",
    "note": ("^VIX3M 3-month VIX. 20.13/17.35 = 1.16 - contango held as "
             "spot VIX rose 2.06% on Dec 22 (SPY -0.38%, 731.48 -> 728.70), "
             "first VIX uptick after three straight drops. Yahoo daily "
             "closes; Dec 21 closes (17.00/19.89) match stored. Supersedes "
             "3:55 PM 5-min intraday values and their stale prev fields. "
             "^VXV still returns no Yahoo chart data (known issue since "
             "Oct 1).")})

mi["putCall"].update({
    "asof": ("Dec 21, 2026 finals (ycharts, text fetch crawled Dec 22 22:00 "
             "UTC; latest rows Dec 21 on all three pages: equity 0.57, index "
             "0.87, total 0.76. Dec 18 rows match stored exactly - no "
             "restatement. Next release Dec 22 20:00 EST.)"),
    "note": ("Dec 21 finals carried: equity 0.57, index 0.87, total 0.76. "
             "Dec 22 finals due 20:00 EST, not yet posted at 17:00 ET close "
             "refresh - Dec 22 put/call unavailable.")})

mi["flows"] = [
    {"label": "$29.36B inflow (Dec 21 session)", "ticker": "SPY", "value": 29.36},
    {"label": "$1.05B inflow (Dec 21 session)", "ticker": "QQQ", "value": 1.05},
    {"label": "unavailable (not in Dec 21-session tables)", "ticker": "IWM", "value": None},
]
mi["flowsAsOf"] = (
    "Dec 21, 2026 session (inferred) - etfaction.com Dec 22-dated Daily ETF "
    "Flow Analysis 'Fixed Income and Blend Equity Lead as Growth Lags' (text "
    "fetch crawled Dec 22 22:00 UTC), U.S. Size & Style 1-Day Flow: SPY "
    "+$29.36B, QQQ +$1.05B; IWM not in the top/bottom-5 tables, so IWM "
    "unavailable (U.S. Small Cap Blend category -$1.35B is not IWM). Session "
    "attribution to Dec 21 inferred via T+1 pattern, page states no data "
    "date. Dec 22 session flows not yet reported - recheck etfaction Dec 23.")

smi = mi["smi"]
smi["series"].append({"date": "Dec 22", "value": 997.44})
smi["inputs"] = ("SPY open 728.88 (Yahoo 1m, 9:30 bar open; daily open "
                 "prints 728.90); 10:00 bar close 726.67 (-0.3032%); 15:00 "
                 "bar close 727.26; final close 728.70 (+0.1980% last hour). "
                 "996.94 - (-0.3032) + 0.1980 = 997.44. 391 bars verified, "
                 "9:30-16:00; daily close agrees (728.70).")
smi.update({"status": "Finalized", "latest": 997.44, "change": 0.5,
            "asof": ("Dec 22, 2026 close (391 verified SPY 1m bars: open "
                     "728.88, 10:00 bar 726.67 -0.3032%, 15:00 bar 727.26, "
                     "close 728.70 +0.1980%; daily close agrees)"),
            "note": ("Self-computed Don Hays-style (SPY proxy), never "
                     "SentimenTrader. Dec 22: -first-30-min (-0.3032%) + "
                     "last-hour (+0.1980%) = +0.50. Soft open and firm last "
                     "hour on a -0.38% SPY day (731.48 -> 728.70) - "
                     "smart-money read improved.")})
for k in ("intraday", "intradayAsOf", "intradayInputs"):
    smi.pop(k, None)

mi["breadth"].update({
    "above50": 40.15, "above50Prev": 41.74,
    "above50AsOf": ("Dec 22, 2026 close (barchart $S5FI, live browser Dec 22 "
                    "17:00-17:02 ET; 40.15, 16:40 ET stamp, stable on "
                    "reload; prev close 41.74 matches stored Dec 21 value - "
                    "no restatement.)"),
    "above200": 52.68, "above200Prev": 51.49,
    "above200AsOf": ("Dec 22, 2026 close (barchart $S5TH, live browser Dec 22 "
                     "17:00-17:02 ET; 52.68, 16:40 ET stamp, stable on "
                     "reload; prev close 51.49 matches stored Dec 21 value "
                     "- no restatement.)"),
    "advanceDeclineRatio": 1.2, "adDifference": 166,
    "advanceDeclineAsOf": ("Dec 22, 2026 close (barchart $ADRN/$ADDN quote "
                           "pages, live browser Dec 22 17:00-17:02 ET; "
                           "$ADRN 1.20 / $ADDN +166 at 16:44 ET, counts "
                           "$ADVN 986 / $DECN 820 (986-820=+166, 986/820="
                           "1.20, internally consistent, stable on reload); "
                           "FLAG $ADRN prev-close field 1.00 vs stored Dec 21 "
                           "1.90 looks like a placeholder error, $ADDN/$ADVN/"
                           "$DECN prev closes 567/1,191/624 match stored "
                           "late-revised Dec 21.)"),
    "newHighs": 52, "newLows": 193, "nasdaqHighs": 29, "nasdaqLows": 142,
    "spHighs": None, "spLows": None,
    "highLowAsOf": ("Dec 22, 2026 (barchart highs-lows summary, live browser "
                    "Dec 22 17:00-17:02 ET, Last Updated 12/22/2026 16:55 "
                    "ET; 52-week row: Overall 52/193, NYSE 20/40, Nasdaq "
                    "29/142, Arca 3/11; components sum to overall.)"),
    "note": ("Breadth mixed on the -0.38% SPY day Dec 22: A/D 1.20/+166 "
             "(986 adv vs 820 dec), above-50-day 40.15 (from 41.74), "
             "above-200-day 52.68 (from 51.49). New 52-week lows 193 vs "
             "highs 52.")})

json.dump({"MARKET_INTERNALS": mi}, open("/tmp/patch.json", "w"), indent=1)
print("patch written; SMI", smi["latest"], smi["change"])
