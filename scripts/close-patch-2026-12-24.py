#!/usr/bin/env python3
"""Close patch 2026-12-24: final closing internals for Dec 24, 2026 (early close 1:00 PM ET).

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 197 bars 9:30-13:00): open 736.62, 10:00 bar
  close 738.59 (+0.2668%), 12:00 bar close 739.88, close 740.23 (+0.0473%
  last hour). SMI = 997.31 - 0.2668 + 0.0473 = 997.09 (-0.22). Daily close
  agrees (740.23). SPY +0.79% on the day (734.44 -> 740.23).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 14.82 (-5.48% vs 15.68), VIX3M
  18.71 (-2.35% vs 19.16), ratio 1.26 contango (calm).
- Breadth (Barchart live browser ~17:00-17:01 ET): $S5FI 52.28 (prev 46.12
  matches stored Dec 23), $S5TH 58.25 (prev 55.06 matches); $ADRN 3.64 /
  $ADDN +1,031 (16:42 ET, stable on reload; FLAG prev-close fields 1.00/483
  conflict with stored Dec 23 2.09/+642 - known Barchart placeholder issue;
  transient first-load 16:56 ET snapshot prev 1.72 discarded); highs/lows
  Overall 64/98, NYSE 34/10, Nasdaq 30/82, Arca 0/6 (Last Updated
  12/24/2026 16:58 ET).
- CNN Fear & Greed live: 54 Neutral, prev close 48 (FLAG vs stored Dec 23
  49 - CNN revision), 1wk 37, 1mo 10; last updated Dec 24 4:44:49 PM ET.
- YCharts P/C re-verified (text fetch crawled Dec 24 22:00 UTC): Dec 23
  finals still latest (0.53/0.74/0.72), Dec 22 rows match stored. Dec 24
  finals due 20:00 EST - carried Dec 23.
- Flows: etfaction Dec 24-dated "Large-Cap Growth Leads as Sector Flows
  Diverge", disclosure states data as of Dec 23, 2026 (T+1): SPY -$2.29B,
  QQQ +$1.94B; IWM not in tables - unavailable.
- AAII / FedWatch carried untouched.
"""
import copy, json
REPO = "/home/hatch/workspace/StockSite"
data = json.load(open(f"{REPO}/data.json"))
mi = copy.deepcopy(data["MARKET_INTERNALS"])
assert mi["smi"]["series"][-1] == {"date": "Dec 23", "value": 997.31}

mi["vixTerm"].update({
    "spot": 14.82, "spotPrev": 15.68, "spotChange": -0.86,
    "spotChangePct": -5.48,
    "threeMonth": 18.71, "threeMonthPrev": 19.16,
    "threeMonthChangePct": -2.35, "threeMonthChange": -0.45,
    "ratio": 1.26, "state": "Contango (calm)",
    "asof": "Dec 24, 2026 close",
    "note": ("^VIX3M 3-month VIX. 18.71/14.82 = 1.26 - contango widened "
             "further as spot VIX fell 5.48% on the Dec 24 early-close "
             "session (SPY +0.79%, 734.44 -> 740.23). Yahoo daily closes; "
             "prev closes are Dec 23 verified values (15.68/19.16). "
             "Supersedes 3:55 PM 5-min intraday values and their stale "
             "prev fields. ^VXV still returns no Yahoo chart data (known "
             "issue since Oct 1).")})

mi["putCall"].update({
    "asof": ("Dec 23, 2026 finals (ycharts, text fetch crawled Dec 24 22:00 "
             "UTC; latest rows Dec 23 on all three pages: equity 0.53, "
             "index 0.74, total 0.72. Dec 22 rows match stored exactly - "
             "no restatement. Next release Dec 24 20:00 EST.)"),
    "note": ("Dec 23 finals carried: equity 0.53, index 0.74, total 0.72. "
             "Dec 24 finals due 20:00 EST, not yet posted at 17:00 ET "
             "close refresh - Dec 24 put/call unavailable.")})

mi["flows"] = [
    {"label": "$2.29B outflow (Dec 23 session)", "ticker": "SPY", "value": -2.29},
    {"label": "$1.94B inflow (Dec 23 session)", "ticker": "QQQ", "value": 1.94},
    {"label": "unavailable (not in Dec 23-session tables)", "ticker": "IWM", "value": None},
]
mi["flowsAsOf"] = (
    "Dec 23, 2026 session - etfaction.com Dec 24-dated Daily ETF Flow "
    "Analysis 'Large-Cap Growth Leads as Sector Flows Diverge' (live "
    "browser Dec 24 ~17:00 ET); page disclosure states flow data as of "
    "December 23, 2026 (T+1 create/redeem). U.S. Size & Style 1-Day Flow: "
    "SPY -$2.29B, QQQ +$1.94B; IWM not in the top/bottom-5 tables and not "
    "mentioned on the page, so IWM unavailable. Dec 24 session flows not "
    "yet reported - recheck etfaction Dec 28 (Dec 25 market holiday).")

mi["fearGreed"].update({
    "value": 54, "label": "Neutral", "previousClose": 48,
    "oneWeekAgo": 37, "oneMonthAgo": 10,
    "asof": "Dec 24, 2026 close",
    "note": ("Dec 24 close 54 Neutral - CNN official live page (browser "
             "Dec 24 ~17:00 ET, last updated Dec 24 4:44:49 PM ET): "
             "current 54 Neutral, previous close 48 Neutral, 1 week ago "
             "37 Fear, 1 month ago 10 Extreme Fear, 1 year ago 58 Greed. "
             "FLAG CNN previous close 48 vs stored Dec 23 value 49 "
             "(whit3rabbit mirror 48.74) - CNN revision/rounding; stored "
             "previousClose set to CNN's 48.")})

smi = mi["smi"]
smi["series"].append({"date": "Dec 24", "value": 997.09})
smi["inputs"] = ("SPY open 736.62 (Yahoo 1m, 9:30 bar open); 10:00 bar "
                 "close 738.59 (+0.2668%); 12:00 bar close 739.88; final "
                 "close 740.23 (+0.0473% last hour). 997.31 - 0.2668 + "
                 "0.0473 = 997.09. 197 bars verified, 9:30-13:00 "
                 "early-close session; daily close agrees (740.23).")
smi.update({"status": "Finalized", "latest": 997.09, "change": -0.22,
            "asof": ("Dec 24, 2026 close (197 verified SPY 1m bars, "
                     "early close 1:00 PM ET: open 736.62, 10:00 bar "
                     "738.59 +0.2668%, 12:00 bar 739.88, close 740.23 "
                     "+0.0473%; daily close agrees)"),
            "note": ("Self-computed Don Hays-style (SPY proxy), never "
                     "SentimenTrader. Dec 24: -first-30-min (+0.2668%) + "
                     "last-hour (+0.0473%) = -0.22. Early-close session "
                     "(1:00 PM ET); morning strength not matched by a "
                     "quiet last hour on a +0.79% SPY day (734.44 -> "
                     "740.23) - smart-money read eased.")})
for k in ("intraday", "intradayAsOf", "intradayInputs"):
    smi.pop(k, None)

mi["breadth"].update({
    "above50": 52.28, "above50Prev": 46.12,
    "above50AsOf": ("Dec 24, 2026 close (barchart $S5FI, live browser "
                    "Dec 24 ~17:00 ET; 52.28, 16:38 ET stamp, prev close "
                    "46.12 matches stored Dec 23 value - no restatement. "
                    "FLAG Stories widget % change +18.47% conflicts with "
                    "header +13.36%; value/prev consistent.)"),
    "above200": 58.25, "above200Prev": 55.06,
    "above200AsOf": ("Dec 24, 2026 close (barchart $S5TH, live browser "
                     "Dec 24 ~17:00 ET; 58.25, 16:38 ET stamp, prev close "
                     "55.06 matches stored Dec 23 value - no restatement. "
                     "FLAG Stories widget % change +7.33% conflicts with "
                     "header +5.79%.)"),
    "advanceDeclineRatio": 3.64, "adDifference": 1031,
    "advanceDeclineAsOf": ("Dec 24, 2026 close (barchart $ADRN/$ADDN quote "
                           "pages, live browser Dec 24 ~17:00 ET; $ADRN "
                           "3.64 / $ADDN +1,031 at 16:42 ET, stable on "
                           "reload; implied ~1,421 adv / ~390 dec. FLAG "
                           "prev-close fields 1.00 / 483 conflict with "
                           "stored Dec 23 values 2.09 / +642 (known "
                           "Barchart placeholder/stale-field issue); "
                           "transient first-load 16:56 ET snapshot showed "
                           "$ADRN prev 1.72, discarded. Morning recheck "
                           "for late revision.)"),
    "newHighs": 64, "newLows": 98, "nasdaqHighs": 30, "nasdaqLows": 82,
    "spHighs": None, "spLows": None,
    "highLowAsOf": ("Dec 24, 2026 (barchart highs-lows summary, live "
                    "browser Dec 24 ~17:00 ET, Last Updated 12/24/2026 "
                    "16:58 ET; 52-week row: Overall 64/98, NYSE 34/10, "
                    "Nasdaq 30/82, Arca 0/6; components sum to overall.)"),
    "note": ("Breadth improved further on the +0.79% SPY early-close day "
             "Dec 24: A/D 3.64/+1,031, above-50-day 52.28 (from 46.12), "
             "above-200-day 58.25 (from 55.06). New 52-week lows narrowed "
             "to 98 vs highs 64.")})

json.dump({"MARKET_INTERNALS": mi}, open("/tmp/patch.json", "w"), indent=1)
print("patch written; SMI", smi["latest"], smi["change"])
