#!/usr/bin/env python3
"""Close patch 2026-12-23: final closing internals for Dec 23, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 728.51, 10:00 bar close
  731.08 (+0.3528%), 15:00 bar close 732.82, close 734.44 (+0.2209% last
  hour). SMI = 997.44 - 0.3528 + 0.2209 = 997.31 (-0.13). Daily close
  agrees (734.44). SPY +0.79% on the day (728.70 -> 734.44).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 15.68 (-9.63% vs stored Dec 22
  17.35), VIX3M 19.16 (-4.82% vs 20.13), ratio 1.22 contango (calm).
  FLAG: Yahoo daily series today omits the Dec 22 row entirely (jumps
  Dec 21 -> Dec 23 for SPY/VIX/VIX3M), so prev closes are the stored
  Dec 22 verified values, not Yahoo prev fields.
- Breadth (Barchart live browser, read 17:00-17:01 ET, reload-checked):
  $S5FI 46.12 (prev 40.15 matches stored Dec 22), $S5TH 55.06 (prev
  52.68 matches; page Last Price lagged at 54.87); highs/lows Overall
  46/160, NYSE 20/22, Nasdaq 25/127, Arca 1/11 (Last Updated 16:58 ET,
  stable). FLAG A/D unsettled: headers 16:41 ET showed $ADRN 2.09 /
  $ADDN +643 with corrupted prev fields (1.00 placeholder / 567 = Dec 21
  value), while initial render/Last Price showed 1.89 / +563 at 16:11 ET
  with correct prev closes (1.20 / 169). Latest-timestamp pair stored
  (2.09/+643, implied ~1,233 adv / ~590 dec); morning recheck for late
  revision, as Dec 22 revised +166 -> +169.
- YCharts P/C re-verified (text fetch crawled Dec 23 22:00 UTC): Dec 22
  finals still latest (0.57/1.04/0.89), Dec 21 rows match stored - no
  restatement. Dec 23 finals due 20:00 EST - carried Dec 22.
- Flows: etfaction Dec 23-dated "Health Care and Value Lead as Large-Cap
  Blend Lags" Daily ETF Flow Analysis, U.S. Size & Style 1-Day: SPY
  -$7.46B, QQQ -$339.1M, IWM +$521.5M. Session inferred Dec 22 via T+1
  pattern, page states no data date.
- Fear & Greed carried Dec 22 (44 Fear, set by morning job; Dec 23 row
  not posted at close refresh). AAII / FedWatch carried untouched.
"""
import copy, json
REPO = "/home/hatch/workspace/StockSite"
data = json.load(open(f"{REPO}/data.json"))
mi = copy.deepcopy(data["MARKET_INTERNALS"])
assert mi["smi"]["series"][-1] == {"date": "Dec 22", "value": 997.44}

mi["vixTerm"].update({
    "spot": 15.68, "spotPrev": 17.35, "spotChange": -1.67,
    "spotChangePct": -9.63,
    "threeMonth": 19.16, "threeMonthPrev": 20.13,
    "threeMonthChangePct": -4.82, "threeMonthChange": -0.97,
    "ratio": 1.22, "state": "Contango (calm)",
    "asof": "Dec 23, 2026 close",
    "note": ("^VIX3M 3-month VIX. 19.16/15.68 = 1.22 - contango widened "
             "as spot VIX fell 9.63% on Dec 23 (SPY +0.79%, 728.70 -> "
             "734.44), reversing Dec 22's uptick. Yahoo daily closes; "
             "FLAG Yahoo daily series omits the Dec 22 row today (jumps "
             "Dec 21 -> Dec 23), so prev closes are stored Dec 22 "
             "verified values (17.35/20.13). Supersedes 3:55 PM 5-min "
             "intraday values and their stale prev fields. ^VXV still "
             "returns no Yahoo chart data (known issue since Oct 1).")})

mi["putCall"].update({
    "asof": ("Dec 22, 2026 finals (ycharts, text fetch crawled Dec 23 22:00 "
             "UTC; latest rows Dec 22 on all three pages: equity 0.57, "
             "index 1.04, total 0.89. Dec 21 rows match stored exactly - "
             "no restatement. Next release Dec 23 20:00 EST.)"),
    "note": ("Dec 22 finals carried: equity 0.57, index 1.04, total 0.89. "
             "Dec 23 finals due 20:00 EST, not yet posted at 17:00 ET "
             "close refresh - Dec 23 put/call unavailable.")})

mi["flows"] = [
    {"label": "$7.46B outflow (Dec 22 session)", "ticker": "SPY", "value": -7.46},
    {"label": "$0.34B outflow (Dec 22 session)", "ticker": "QQQ", "value": -0.34},
    {"label": "$0.52B inflow (Dec 22 session)", "ticker": "IWM", "value": 0.52},
]
mi["flowsAsOf"] = (
    "Dec 22, 2026 session (inferred) - etfaction.com Dec 23-dated Daily ETF "
    "Flow Analysis 'Health Care and Value Lead as Large-Cap Blend Lags' "
    "(text fetch crawled Dec 23 22:00 UTC), U.S. Size & Style 1-Day Flow: "
    "SPY -$7.46B, QQQ -$339.1M, IWM +$521.5M. Session attribution to Dec 22 "
    "inferred via T+1 pattern, page states no data date. Dec 23 session "
    "flows not yet reported - recheck etfaction Dec 24.")

smi = mi["smi"]
smi["series"].append({"date": "Dec 23", "value": 997.31})
smi["inputs"] = ("SPY open 728.51 (Yahoo 1m, 9:30 bar open); 10:00 bar "
                 "close 731.08 (+0.3528%); 15:00 bar close 732.82; final "
                 "close 734.44 (+0.2209% last hour). 997.44 - 0.3528 + "
                 "0.2209 = 997.31. 391 bars verified, 9:30-16:00; daily "
                 "close agrees (734.44).")
smi.update({"status": "Finalized", "latest": 997.31, "change": -0.13,
            "asof": ("Dec 23, 2026 close (391 verified SPY 1m bars: open "
                     "728.51, 10:00 bar 731.08 +0.3528%, 15:00 bar 732.82, "
                     "close 734.44 +0.2209%; daily close agrees)"),
            "note": ("Self-computed Don Hays-style (SPY proxy), never "
                     "SentimenTrader. Dec 23: -first-30-min (+0.3528%) + "
                     "last-hour (+0.2209%) = -0.13. Firm open not fully "
                     "matched by the last hour on a +0.79% SPY day (728.70 "
                     "-> 734.44) - smart-money read eased slightly.")})
for k in ("intraday", "intradayAsOf", "intradayInputs"):
    smi.pop(k, None)

mi["breadth"].update({
    "above50": 46.12, "above50Prev": 40.15,
    "above50AsOf": ("Dec 23, 2026 close (barchart $S5FI, live browser Dec 23 "
                    "17:00-17:01 ET; 46.12, 16:38 ET stamp, stable on "
                    "reload though reload stamp moved back to 16:07 ET; "
                    "prev close 40.15 matches stored Dec 22 value - no "
                    "restatement.)"),
    "above200": 55.06, "above200Prev": 52.68,
    "above200AsOf": ("Dec 23, 2026 close (barchart $S5TH, live browser Dec 23 "
                     "17:00-17:01 ET; header 55.06, 16:38 ET stamp, stable "
                     "on reload; prev close 52.68 matches stored Dec 22 "
                     "value - no restatement. FLAG page Last Price lagged "
                     "at 54.87.)"),
    "advanceDeclineRatio": 2.09, "adDifference": 643,
    "advanceDeclineAsOf": ("Dec 23, 2026 close (barchart $ADRN/$ADDN quote "
                           "pages, live browser Dec 23 17:00-17:01 ET; "
                           "headers $ADRN 2.09 / $ADDN +643 at 16:41 ET, "
                           "stable on reload, implied ~1,233 adv / ~590 "
                           "dec; FLAG unsettled - initial render/Last "
                           "Price showed 1.89 / +563 at 16:11 ET with "
                           "correct prev closes 1.20 / 169, while header "
                           "prev fields were corrupted (1.00 placeholder / "
                           "567, the Dec 21 value). Latest-timestamp pair "
                           "stored; morning recheck for late revision.)"),
    "newHighs": 46, "newLows": 160, "nasdaqHighs": 25, "nasdaqLows": 127,
    "spHighs": None, "spLows": None,
    "highLowAsOf": ("Dec 23, 2026 (barchart highs-lows summary, live browser "
                    "Dec 23 17:00-17:01 ET, Last Updated 12/23/2026 16:58 "
                    "ET, stable on reload; 52-week row: Overall 46/160, "
                    "NYSE 20/22, Nasdaq 25/127, Arca 1/11; components sum "
                    "to overall.)"),
    "note": ("Breadth improved on the +0.79% SPY day Dec 23: A/D 2.09/+643 "
             "(unsettled Barchart print, see flag), above-50-day 46.12 "
             "(from 40.15), above-200-day 55.06 (from 52.68). New 52-week "
             "lows 160 vs highs 46.")})

json.dump({"MARKET_INTERNALS": mi}, open("/tmp/patch.json", "w"), indent=1)
print("patch written; SMI", smi["latest"], smi["change"])
