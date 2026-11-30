#!/usr/bin/env python3
"""Close refresh patch for Mon Nov 30, 2026.
Builds /tmp/patch.json from verified Nov 30 close data; MARKET_INTERNALS
replaced wholesale (carried blocks copied from current data.json).
Yahoo blocks verified via query1 chart API; CNN/Barchart/YCharts/ETF Action
blocks from live-browser task browser-task:f6270a41-e0ad-5bb6-a4d2-41fdda31a11a
(read Nov 30 ~5:06 PM ET).
"""
import json, copy

DATA = "/home/hatch/workspace/StockSite/data.json"
data = json.load(open(DATA))
mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- vixTerm: Yahoo daily closes, Nov 30 (verified via query1 chart API) ---
# ^VIX 21.96 (prev true close Nov 27: 23.81, -1.85, -7.77%).
# ^VIX3M 22.63 (prev 23.82, -1.19, -5.00%). Ratio 22.63/21.96 = 1.03.
# CAUTION: Yahoo's ^VIX series again carries a PHANTOM bar dated Nov 26
# (26.80) though Nov 26 was Thanksgiving (market closed) — NOT used.
# SPY +0.63% on the day (728.32 -> 732.92).
mi["vixTerm"] = {
    "spot": 21.96,
    "spotPrev": 23.81,
    "spotChange": -1.85,
    "spotChangePct": -7.77,
    "threeMonth": 22.63,
    "threeMonthPrev": 23.82,
    "threeMonthChangePct": -5.00,
    "ratio": 1.03,
    "state": "Contango (calm)",
    "asof": "Nov 30, 2026 close",
    "note": ("^VIX3M 3-month VIX. 22.63/21.96 = 1.03 — term structure in "
             "contango; spot VIX fell 7.77% on Nov 30 as SPY rose 0.63% "
             "(728.32 -> 732.92). Yahoo daily closes. CAUTION: Yahoo's "
             "^VIX series again carries a phantom bar dated Nov 26 (26.80) "
             "though Nov 26 was Thanksgiving (market closed) — NOT used; "
             "the move is vs the Nov 27 close 23.81. ^VIX3M has no Nov 26 bar."),
}

# --- smi: FINALIZED Nov 30 ---
# SPY 1m bars verified via Yahoo chart API (391 bars, 9:30-16:00).
# Open (9:30 bar open) 731.83; 10:00 bar close 731.29 (-0.0738%);
# 15:00 bar close 733.47; final close 732.92 (-0.0750% last hour).
# 999.78 - (-0.0738) + (-0.0750) = 999.78 (delta -0.0012, rounds to 0.00).
smi = copy.deepcopy(mi["smi"])
smi.update({
    "status": "Finalized",
    "latest": 999.78,
    "change": 0.00,
    "asof": "Nov 30, 2026 close",
    "note": ("Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
             "Nov 30: -first-30-min (+0.0738%) + last-hour (-0.0750%) = -0.00. "
             "Flat day for the SMI despite SPY +0.63%: the early dip and the "
             "late fade cancelled out."),
    "inputs": ("SPY open 731.83 (Yahoo 1m, 9:30 bar open); 10:00 bar close "
               "731.29 (-0.0738%); 15:00 bar close 733.47; final close 732.92 "
               "(-0.0750% last hour). 999.78 + 0.0738 - 0.0750 = 999.78. "
               "391 bars verified, 9:30-16:00; daily close agrees (732.92)."),
})
smi["series"] = smi["series"] + [{"date": "Nov 30", "value": 999.78}]
smi.pop("intraday", None)
smi.pop("intradayAsOf", None)
smi.pop("intradayInputs", None)
mi["smi"] = smi

# --- fearGreed: Nov 30 final, CNN live (browser, ~5:06 PM ET) ---
# 29 Fear; previous close 24 Extreme Fear; 1 week ago 14; 1 month ago 26;
# 1 year ago 21. Last updated Nov 30 4:44:15 PM ET.
# NOTE: CNN's previous-close field (24) restates the stored Nov 27 print
# (25, from the Nov 27 live read) down 1 pt — the fallback CSV's Nov 27
# figure was 24.89, consistent with 24. Stored Nov 27 value left as-is in
# history; going forward the series uses CNN's current fields.
mi["fearGreed"] = {
    "value": 29,
    "label": "Fear",
    "previousClose": 24,
    "oneWeekAgo": 14,
    "oneMonthAgo": 26,
    "asof": "Nov 30, 2026 close (CNN live, last updated 4:44:15 PM ET)",
    "note": ("CNN official print read live Nov 30 ~5:06 PM ET: 29 Fear, "
             "previous close 24 Extreme Fear, 1 week ago 14 Extreme Fear, "
             "1 month ago 26 Fear, 1 year ago 21 Extreme Fear. Fear eased 4 "
             "points on the up day (SPY +0.63%) but stays in Fear. NOTE: "
             "CNN's previous-close field (24) restates the stored Nov 27 "
             "print (25, from the Nov 27 live read) down 1 pt — the "
             "fallback CSV's Nov 27 figure was 24.89, consistent with 24. "
             "Components: Market Momentum Extreme Fear, Stock Price Strength "
             "Fear, Stock Price Breadth Fear, Put/Call Fear, Market "
             "Volatility Neutral, Safe Haven Extreme Fear, Junk Bond Extreme "
             "Fear. Page shows whole numbers only."),
    "url": "https://www.cnn.com/markets/fear-and-greed",
}

# --- putCall: CARRIED Nov 27 finals (ycharts), re-verified live Nov 30 ---
# Nov 30 finals NOT posted at ~5:06 PM ET (Next Release Nov 30 20:00 EST).
# All three pages: Latest Period Nov 27 2026, Last Updated Nov 27 21:52 EST.
# Equity 0.58 / index 1.08 / total 0.83, unchanged from the morning read.
mi["putCall"] = {
    "equity": 0.58,
    "equityAsOf": "Nov 27, 2026 (ycharts)",
    "equityUrl": "https://ycharts.com/indicators/cboe_equity_put_call_ratio",
    "index": 1.08,
    "indexAsOf": "Nov 27, 2026 (ycharts)",
    "indexUrl": "https://ycharts.com/indicators/cboe_index_put_call_ratio",
    "total": 0.83,
    "totalAsOf": "Nov 27, 2026 (ycharts)",
    "totalUrl": "https://ycharts.com/indicators/total_putcall_ratio",
    "asof": ("Nov 27, 2026 finals (ycharts, re-verified live Nov 30 ~5:06 PM ET; "
             "latest rows Nov 27 on all three pages: equity 0.58, index 1.08, "
             "total 0.83 — unchanged from the morning read. Nov 30 finals not "
             "yet posted; Next Release Nov 30 20:00 EST.)"),
}

# --- breadth: ALL UPDATED Nov 30 close (live browser) ---
# $S5FI 62.22 (prev 63.41 = Nov 27 close); $S5TH 57.65 (prev 59.64).
# $ADVN 728 / $DECN 1,090, net -362, ratio 0.66 (prev Nov 27: 1,520/300,
# net +1,220, ratio 5.06 — Barchart's prev-close figures restate the Nov 27
# close commit's 301 dec / +1,219 / 5.04 by one issue).
# Highs-lows Summary tab: Last Updated 11/30/2026 16:55 ET; 52-week row
# Overall 77/132, NYSE 29/18, Nasdaq 47/105, Arca 1/9. Sums check.
# REPAIR: this restores the Nov 27 Barchart closes (63.41/59.64, A/D 5.04)
# that the Nov 30 morning refresh overwrote with Nov 24 values; the
# stored Nov 24 closes are superseded, Nov 27 now sits in the prev fields.
b = copy.deepcopy(mi["breadth"])
b.update({
    "above50": 62.22,
    "above50Prev": 63.41,
    "above50AsOf": ("Nov 30, 2026 close (barchart $S5FI, live browser, 16:54 ET; "
        "prev close 63.41 = Nov 27 close. Stored: 62.22, -1.19 pts vs Nov 27.)"),
    "above200": 57.65,
    "above200Prev": 59.64,
    "above200AsOf": ("Nov 30, 2026 close (barchart $S5TH, live browser, 16:54 ET; "
        "prev close 59.64 = Nov 27 close. Stored: 57.65, -1.99 pts vs Nov 27.)"),
    "advanceDeclineRatio": 0.66,
    "adDifference": -362.0,
    "advanceDeclineAsOf": ("Nov 30, 2026 close (barchart $ADVN/$DECN/$ADRN/$ADDN, "
        "live browser, 16:57 ET; advancing 728, declining 1,090, net -362; "
        "ratio 0.66. Prev close Nov 27: 1,520 adv / 300 dec, net +1,220, ratio "
        "5.06 — Barchart's prev-close figures restate the Nov 27 close "
        "commit's 301 dec / +1,219 / 5.04 by one issue. Cross-checks: "
        "728/1,090 = 0.668 vs quoted 0.66 (rounding); 728-1,090 = -362.)"),
    "newHighs": 29,
    "newLows": 18,
    "nasdaqHighs": 47,
    "nasdaqLows": 105,
    "highLowAsOf": ("Nov 30, 2026 (barchart highs-lows Summary tab, live browser, "
        "Last Updated 11/30/2026 16:55 ET; 52-week row: Overall 77/132, NYSE "
        "29/18, Nasdaq 47/105, Arca 1/9. Sums check: 29+47+1=77, 18+105+9=132.)"),
    "note": ("Barchart quote pages advanced to the Nov 30 close: $S5FI 62.22 "
        "and $S5TH 57.65 at 16:54 ET, $ADVN/$DECN 728/1,090 at 16:57 ET. "
        "Breadth flipped negative on the up day (SPY +0.63%): A/D ratio 0.66 "
        "(vs 5.06 Nov 27), above-50-day down 1.19 pts, above-200-day down "
        "1.99 pts. New lows rose to 132 overall (from 86 Nov 27) while new "
        "highs held at 77 (from 74) — Nasdaq still carries most of the lows "
        "(105 of 132). REPAIR: restores the Nov 27 Barchart closes "
        "(63.41/59.64, A/D 5.04) that the Nov 30 morning refresh overwrote "
        "with Nov 24 values; Nov 27 now sits in the prev fields."),
})
mi["breadth"] = b

# --- flows: Nov 27 session via ETF Action (T+1 report posted Nov 30) ---
# ETF Action report "Large-Cap Blend and Ultrashort Govvies Lead Inflows"
# (posted Nov 30): total +$10.09B day; SPY +$1.51B, QQQ +$1.08B,
# IWM -$349.7M. Source switch from ETFIQ: ETFIQ's Nov 27 QQQ +$1.10B /
# IWM -$350m cross-check within $0.02B; ETFIQ had no SPY 1-day figure
# (counts only through Nov 25). Nov 30-session report posts Dec 1.
mi["flows"] = [
    {"ticker": "SPY", "value": 1.51, "label": "$1.51B inflow (Nov 27 session)"},
    {"ticker": "QQQ", "value": 1.08, "label": "$1.08B inflow (Nov 27 session)"},
    {"ticker": "IWM", "value": -0.35, "label": "$0.35B outflow (Nov 27 session)"},
]
mi["flowsAsOf"] = ("Nov 27, 2026 session (ETF Action daily flow report "
    "'Large-Cap Blend and Ultrashort Govvies Lead Inflows' posted Nov 30, "
    "T+1 basis; total +$10.09B day. SPY +$1.51B, QQQ +$1.08B, IWM -$349.7M. "
    "Source switch from ETFIQ: ETFIQ's Nov 27 QQQ +$1.10B / IWM -$350m "
    "cross-check within $0.02B; ETFIQ had no SPY 1-day figure (share counts "
    "only through Nov 25). Nov 30-session report posts Dec 1.)")

# fedWatch + aaii carried unchanged (fedWatch refreshed this morning;
# AAII weekly — next week ends Dec 2, published Dec 3).

patch = {"MARKET_INTERNALS": mi}
json.dump(patch, open("/tmp/patch.json", "w"), indent=1)
print("patch written")
