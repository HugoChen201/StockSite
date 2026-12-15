#!/usr/bin/env python3
"""Close patch 2026-12-15: final closing internals for Dec 15, 2026.

Verified sources:
- SPY 1m bars (Yahoo v8 chart, 391 bars): open 701.15, 10:00 bar close
  698.48 (-0.3808%), 15:00 bar close 693.92, close 688.57 (-0.7710% last
  hour). SMI = 997.60 +0.3808 -0.7710 = 997.21 (-0.39). Daily close
  agrees (688.57). SPY -1.27% on the day (697.43 -> 688.57).
- ^VIX / ^VIX3M daily closes (Yahoo): VIX 25.40 (+3.21% vs 24.61 Dec 14),
  VIX3M 25.83 (+3.07% vs 25.06), ratio 1.02 contango (calm). Supersedes
  3:55 PM 5-min intraday values with stale prev fields.
- Breadth (Barchart live browser, 17:00-17:02 ET): $S5FI 26.24 (prev
  34.99 matches stored Dec 14), $S5TH 43.73 (prev 46.91 matches);
  $ADRN 0.23 / $ADDN -1,133 (343 adv / 1,476 dec, internally consistent;
  prev closes 0.45 / -687 match stored; FLAG transient $ADRN change
  field -0.77 on one re-read, value/prev stable); highs/lows Overall
  23/562, NYSE 6/220, Nasdaq 17/324, Arca 0/18 (Last Updated
  12/15/2026 16:54 ET, reload identical).
- YCharts P/C re-verified (text fetch crawled Dec 15 22:00 UTC): Dec 14
  finals still latest (0.67/1.15/1.01), Dec 11 rows match stored - no
  restatement. Dec 15 finals due 20:00 EST - carried Dec 14.
- Fear & Greed 23 Extreme Fear Dec 15 (whit3rabbit mirror CSV crawled
  Dec 15 22:00 UTC: Dec 15 22.94 extreme fear, Dec 14 25.77 previous
  close 26, Dec 8 29.29 oneWeekAgo 29, Nov 16 31.07 oneMonthAgo 31).
  FLAG: CSV restates Dec 11 to 27.8 vs stored 24.46.
- Flows carried Dec 9 session: ETF Action Dec 15 posts are a volume
  report ('Equity Risk-Off Session as Municipals and Financials Lead',
  no flows table) and a Dec 14-session recap ('Tech and Metals Lead
  Broad Risk-Off Retreat', return tables only) - no newer flows table.
  Dec 9-session values (SPY -$1.67B, QQQ +$2.05B, IWM +$0.39B) carried,
  marked unavailable.
- AAII carried: week ending Dec 9 already in data (next Thu Dec 17).
"""
import copy, json
REPO="/home/hatch/workspace/StockSite"
data=json.load(open(f"{REPO}/data.json"))
mi=copy.deepcopy(data["MARKET_INTERNALS"])

mi["vixTerm"].update({
 "spot":25.40,"spotPrev":24.61,"spotChange":0.79,"spotChangePct":3.21,
 "threeMonth":25.83,"threeMonthPrev":25.06,"threeMonthChangePct":3.07,
 "threeMonthChange":0.77,"ratio":1.02,"state":"Contango (calm)",
 "asof":"Dec 15, 2026 close",
 "note":("^VIX3M 3-month VIX. 25.83/25.40 = 1.02 - contango held as spot "
  "VIX rose 3.21% on Dec 15 (SPY -1.27%, 697.43 -> 688.57). Yahoo daily "
  "closes; Dec 14 closes (24.61/25.06) match stored. Supersedes 3:55 PM "
  "5-min intraday values with stale prev-close fields. ^VXV still returns "
  "no Yahoo chart data (known issue since Oct 1).")})

mi["putCall"].update({
 "equity":0.67,"equityAsOf":"Dec 14, 2026 (ycharts)",
 "index":1.15,"indexAsOf":"Dec 14, 2026 (ycharts)",
 "total":1.01,"totalAsOf":"Dec 14, 2026 (ycharts)",
 "asof":("Dec 14, 2026 finals (ycharts, text fetch crawled Dec 15 22:00 "
  "UTC; latest rows Dec 14 on all three pages: equity 0.67, index 1.15, "
  "total 1.01. Dec 11 rows match stored exactly - no restatement. Next "
  "release Dec 15 20:00 EST.)"),
 "note":("Dec 14 finals carried: equity 0.67, index 1.15, total 1.01. "
  "Dec 15 finals due 20:00 EST, not yet posted at 17:00 ET close refresh.")})

mi["fearGreed"].update({
 "value":23,"label":"Extreme Fear","previousClose":26,"oneWeekAgo":29,
 "oneMonthAgo":31,"asof":"Dec 15, 2026 close",
 "note":("Dec 15 close 23 Extreme Fear - whit3rabbit mirror CSV crawled "
  "Dec 15 22:00 UTC tops at Dec 15 (22.94 extreme fear; Dec 14 25.77 "
  "previousClose 26, Dec 8 29.29 oneWeekAgo 29, Nov 16 31.07 "
  "oneMonthAgo 31). FLAG: CSV restates Dec 11 to 27.8 vs stored 24.46.")})

mi["flowsAsOf"]=(
 "Dec 9, 2026 session, CARRIED - newer-session flows unavailable at "
 "Dec 15 17:00 ET: ETF Action's Dec 15 posts are a volume report "
 "('Equity Risk-Off Session as Municipals and Financials Lead', volume "
 "tables only, no 1-day flow table) and a Dec 14-session recap ('Tech "
 "and Metals Lead Broad Risk-Off Retreat', return tables only); latest "
 "Daily ETF Flow Analysis report remains the Dec 10-dated 'Large-Cap "
 "Growth and Value Both Lead Inflows' (text fetch crawled Dec 15 22:00 "
 "UTC). Carried stored Dec 9-session values (SPY -$1.67B, QQQ +$2.05B, "
 "IWM +$392.1M; session attribution inferred via T+1 pattern, page "
 "states no data date). Recheck Dec 16.")

smi=mi["smi"]
assert smi["series"][-1]["date"]=="Dec 14", smi["series"][-1]
smi["series"].append({"date":"Dec 15","value":997.21})
smi["inputs"]=("SPY open 701.15 (Yahoo 1m, 9:30 bar open); 10:00 bar close "
 "698.48 (-0.3808%); 15:00 bar close 693.92; final close 688.57 "
 "(-0.7710% last hour). 997.60 + 0.3808 - 0.7710 = 997.21. 391 bars "
 "verified, 9:30-16:00; daily close agrees (688.57).")
smi.update({"status":"Finalized","latest":997.21,"change":-0.39,
 "asof":("Dec 15, 2026 close (391 verified SPY 1m bars: open 701.15, "
  "10:00 bar 698.48 -0.3808%, 15:00 bar 693.92, close 688.57 -0.7710%; "
  "daily close agrees)"),
 "note":("Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
  "Dec 15: -first-30-min (-0.3808%) + last-hour (-0.7710%) = -0.39. "
  "Weak open faded further; smart money sold into the close on a "
  "-1.27% SPY day.")})

mi["breadth"].update({
 "above50":26.24,"above50Prev":34.99,
 "above50AsOf":("Dec 15, 2026 close (barchart $S5FI, live browser Dec 15 "
  "17:00-17:02 ET; Tue Dec 15, 2026, 26.24 unchanged on reload (16:41/"
  "16:54 ET stamps); prev close 34.99 matches stored Dec 14 value - no "
  "restatement.)"),
 "above200":43.73,"above200Prev":46.91,
 "above200AsOf":("Dec 15, 2026 close (barchart $S5TH, live browser Dec 15 "
  "17:00-17:02 ET; Tue Dec 15, 2026, 43.73 unchanged on reload (16:41 ET "
  "stamp); prev close 46.91 matches stored Dec 14 value - no "
  "restatement.)"),
 "advanceDeclineRatio":0.23,"adDifference":-1133,
 "advanceDeclineAsOf":("Dec 15, 2026 close (barchart $ADRN/$ADDN quote "
  "pages, live browser Dec 15 17:00-17:02 ET; $ADRN 0.23, $ADDN -1,133, "
  "$ADVN 343 / $DECN 1,476 (343-1,476=-1,133, ratio 0.23, internally "
  "consistent); prev closes 0.45 / -687 match stored Dec 14. FLAG: "
  "transient $ADRN change field -0.77 on one re-read; value/prev stable "
  "across first load and reload.)"),
 "newHighs":23,"newLows":562,"nasdaqHighs":17,"nasdaqLows":324,
 "spHighs":None,"spLows":None,
 "highLowAsOf":("Dec 15, 2026 (barchart highs-lows Summary tab, live "
  "browser Dec 15 17:00-17:02 ET, Last Updated 12/15/2026 16:54 ET, "
  "unchanged on reload; 52-week row: Overall 23/562, NYSE 6/220, Nasdaq "
  "17/324, Arca 0/18.)"),
 "note":("Breadth collapsed further on the -1.27% SPY drop: A/D 0.23/"
  "-1,133 (343 adv vs 1,476 dec), above-50-day fell to 26.24, "
  "above-200-day to 43.73. New 52-week lows 562 vs highs 23.")})

json.dump({"MARKET_INTERNALS":mi},open("/tmp/patch.json","w"),indent=1)
print("patch written; SMI",smi["latest"],smi["change"])
