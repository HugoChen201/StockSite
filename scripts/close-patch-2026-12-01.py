#!/usr/bin/env python3
"""Close refresh patch for Tue Dec 1, 2026.
Builds /tmp/patch.json from verified Dec 1 close data; MARKET_INTERNALS
replaced wholesale (carried blocks copied from current data.json).
Yahoo blocks verified via query1 chart API; Barchart/CNN/ETF Action blocks
from live-browser task browser-task:df26124c-0b1d-51a4-a938-af763154cb4f
(read Dec 1 ~5:01-5:07 PM ET); YCharts P/C cross-verified by text fetch
(crawled 17:03 ET) and the live-browser read.
"""
import json, copy

DATA = "/home/hatch/workspace/StockSite/data.json"
data = json.load(open(DATA))
mi = copy.deepcopy(data["MARKET_INTERNALS"])

# --- vixTerm: Yahoo daily closes, Dec 1 (verified via query1 chart API) ---
# ^VIX 19.26 (prev true close Nov 30: 21.96, -2.70, -12.30%).
# ^VIX3M 20.78 (prev 22.63, -1.85, -8.17%). Ratio 20.78/19.26 = 1.08.
# CAUTION: Yahoo's ^VIX series again carries a PHANTOM bar dated Nov 26
# (26.80) though Nov 26 was Thanksgiving (market closed) — NOT used.
# SPY +0.84% on the day (732.92 -> 739.05).
mi["vixTerm"] = {
    "spot": 19.26,
    "spotPrev": 21.96,
    "spotChange": -2.70,
    "spotChangePct": -12.30,
    "threeMonth": 20.78,
    "threeMonthPrev": 22.63,
    "threeMonthChangePct": -8.17,
    "ratio": 1.08,
    "state": "Contango (calm)",
    "asof": "Dec 1, 2026 close",
    "note": ("^VIX3M 3-month VIX. 20.78/19.26 = 1.08 — term structure in "
             "contango; spot VIX fell 12.30% on Dec 1 as SPY rose 0.84% "
             "(732.92 -> 739.05). Yahoo daily closes. CAUTION: Yahoo's "
             "^VIX series again carries a phantom bar dated Nov 26 (26.80) "
             "though Nov 26 was Thanksgiving (market closed) — NOT used; "
             "the move is vs the Nov 30 close 21.96. ^VIX3M has no Nov 26 bar."),
}

# --- smi: FINALIZED Dec 1 ---
# SPY 1m bars verified via Yahoo chart API (391 bars, 9:30-16:00).
# Open (9:30 bar open) 735.52; 10:00 bar close 736.99 (+0.1999%);
# 15:00 bar close 739.26; final close 739.05 (-0.0284% last hour).
# 999.78 - 0.1999 + (-0.0284) = 999.55 (delta -0.23).
smi = copy.deepcopy(mi["smi"])
smi.update({
    "status": "Finalized",
    "latest": 999.55,
    "change": -0.23,
    "asof": "Dec 1, 2026 close",
    "note": ("Self-computed Don Hays-style (SPY proxy), never SentimenTrader. "
             "Dec 1: -first-30-min (-0.1999%) + last-hour (-0.0284%) = -0.23. "
             "Smart money faded both the open ramp and the close despite "
             "SPY +0.84% on the day."),
    "inputs": ("SPY open 735.52 (Yahoo 1m, 9:30 bar open); 10:00 bar close "
               "736.99 (+0.1999%); 15:00 bar close 739.26; final close 739.05 "
               "(-0.0284% last hour). 999.78 - 0.1999 - 0.0284 = 999.55. "
               "391 bars verified, 9:30-16:00; daily close agrees (739.05)."),
})
smi["series"] = smi["series"] + [{"date": "Dec 01", "value": 999.55}]
smi.pop("intraday", None)
smi.pop("intradayAsOf", None)
smi.pop("intradayInputs", None)
mi["smi"] = smi

# --- fearGreed: Dec 1 final, CNN live (browser, ~5:01-5:07 PM ET) ---
# 35 Fear; previous close 29 Fear (matches stored Nov 30 print — no
# restatement); 1 week ago 10 Extreme Fear; 1 month ago 26 Fear;
# 1 year ago 22 Extreme Fear. Last updated Dec 1 4:51:11 PM ET.
# Fallback CSV (whit3rabbit/fear-greed-data) Dec 1 row repeats Nov 30's
# 28.83 exactly — lagging mirror, not a fresh print; CNN live is authoritative.
mi["fearGreed"] = {
    "value": 35,
    "label": "Fear",
    "previousClose": 29,
    "oneWeekAgo": 10,
    "oneMonthAgo": 26,
    "asof": "Dec 1, 2026 close (CNN live, last updated 4:51:11 PM ET)",
    "note": ("CNN official print read live Dec 1 ~5:01-5:07 PM ET (two reads, "
             "identical values): 35 Fear, previous close 29 Fear, 1 week ago "
             "10 Extreme Fear, 1 month ago 26 Fear, 1 year ago 22 Extreme "
             "Fear. Fear eased 6 points on the up day (S&P 500 +0.81% per "
             "CNN strip) but stays in Fear. CNN's previous-close field (29) "
             "matches the stored Nov 30 print — no restatement. Fallback CSV "
             "(whit3rabbit/fear-greed-data) Dec 1 row repeats Nov 30's 28.83 "
             "exactly — lagging mirror, not used as primary."),
    "url": "https://www.cnn.com/markets/fear-and-greed",
}

# --- putCall: CARRIED Nov 30 finals (ycharts), re-verified twice Dec 1 ---
# Dec 1 finals NOT posted at ~5:07 PM ET (Next Release Dec 1 20:00 EST;
# Last Updated Nov 30 21:59 EST on all three pages).
# Equity 0.57 / index 1.06 / total 0.89 — confirmed by live-browser read
# AND by text fetch (crawled 17:03 ET); Nov 30 finals agree across all reads.
# FLAG: the live-browser read reported Nov 27 rows of 1.16 (index) / 0.93
# (total), conflicting with the Dec 1 text fetch (1.08 / 0.83) and the
# Nov 30 live read (1.08 / 0.83). Nov 30 finals are unaffected; the Nov 27
# rows are historical context only — re-check in the morning read.
mi["putCall"] = {
    "equity": 0.57,
    "equityAsOf": "Nov 30, 2026 (ycharts)",
    "equityUrl": "https://ycharts.com/indicators/cboe_equity_put_call_ratio",
    "index": 1.06,
    "indexAsOf": "Nov 30, 2026 (ycharts)",
    "indexUrl": "https://ycharts.com/indicators/cboe_index_put_call_ratio",
    "total": 0.89,
    "totalAsOf": "Nov 30, 2026 (ycharts)",
    "totalUrl": "https://ycharts.com/indicators/total_putcall_ratio",
    "asof": ("Nov 30, 2026 finals (ycharts, re-verified Dec 1 ~5:07 PM ET by "
             "live browser AND text fetch crawled 17:03 ET; latest rows Nov 30 "
             "on all three pages: equity 0.57, index 1.06, total 0.89. Dec 1 "
             "finals not yet posted; Next Release Dec 1 20:00 EST. FLAG: "
             "live-browser read reported Nov 27 rows 1.16/0.93 (idx/total) vs "
             "text fetch 1.08/0.83 — Nov 30 finals agree across all reads.)"),
}

# --- breadth: ALL UPDATED Dec 1 close (live browser) ---
# $S5FI 62.82 (prev 62.22 = Nov 30 close, matches stored exactly);
# $S5TH 58.44 (prev 57.65, matches stored exactly).
# $ADVN 937 / $DECN 883, net +54, ratio 1.06 (prev Nov 30: 725 adv / 1,087
# dec per Barchart's prev-close fields — restates the stored 728/1,090 by
# -3 issues each; net -362 and ratio 0.66 unchanged).
# Highs-lows Summary tab (https://www.barchart.com/stocks/highs-lows/summary,
# Last Updated 12/01/2026 16:57 ET): 52-week row Overall 58/115, NYSE 14/20,
# Nasdaq 44/91, Arca 0/4. Sums check: 14+44+0=58, 20+91+4=115.
# NOTE: the /stocks/market-data/advances-declines and /highs-lows URLs 404;
# individual quote pages + /stocks/highs-lows/summary were used instead.
b = copy.deepcopy(mi["breadth"])
b.update({
    "above50": 62.82,
    "above50Prev": 62.22,
    "above50AsOf": ("Dec 1, 2026 close (barchart $S5FI, live browser, 16:59 ET; "
        "prev close 62.22 = Nov 30 close, matches stored exactly. Stored: "
        "62.82, +0.60 pts vs Nov 30.)"),
    "above200": 58.44,
    "above200Prev": 57.65,
    "above200AsOf": ("Dec 1, 2026 close (barchart $S5TH, live browser, 16:59 ET; "
        "prev close 57.65 = Nov 30 close, matches stored exactly. Stored: "
        "58.44, +0.79 pts vs Nov 30.)"),
    "advanceDeclineRatio": 1.06,
    "adDifference": 54.0,
    "advanceDeclineAsOf": ("Dec 1, 2026 close (barchart $ADVN/$DECN/$ADRN/$ADDN, "
        "live browser, 16:49-17:02 ET; advancing 937, declining 883, net +54; "
        "ratio 1.06. Cross-checks: 937-883=+54, 937/883=1.06. Prev close Nov 30 "
        "restated by Barchart: 725 adv / 1,087 dec (stored 728/1,090, -3 "
        "issues each); net -362 and ratio 0.66 unchanged. $ADRN first load was "
        "a stale snapshot (prev close 1.00) — discarded after reload showed "
        "prev close 0.66.)"),
    "newHighs": 14,
    "newLows": 20,
    "nasdaqHighs": 44,
    "nasdaqLows": 91,
    "highLowAsOf": ("Dec 1, 2026 (barchart highs-lows Summary tab, live browser, "
        "Last Updated 12/01/2026 16:57 ET; 52-week row: Overall 58/115, NYSE "
        "14/20, Nasdaq 44/91, Arca 0/4. Sums check: 14+44+0=58, 20+91+4=115.)"),
    "note": ("Barchart quote pages advanced to the Dec 1 close: $S5FI 62.82 "
        "and $S5TH 58.44 at 16:59 ET, $ADVN/$DECN 937/883 at 16:49 ET. Breadth "
        "improved on the up day (SPY +0.84%): A/D flipped positive to 1.06 "
        "(vs 0.66 Nov 30), above-50-day up 0.60 pts, above-200-day up 0.79 pts. "
        "New highs fell 77->58 and new lows fell 132->115 — Nasdaq still "
        "carries most of the lows (91 of 115). NOTE: Barchart's "
        "/stocks/market-data/advances-declines and /highs-lows URLs 404; "
        "individual quote pages + /stocks/highs-lows/summary used instead."),
})
mi["breadth"] = b

# --- flows: Nov 30 session via ETF Action (T+1 report posted Dec 1) ---
# ETF Action report "Semiconductors and Large-Cap Blend Lead Equity Surge"
# (posted Dec 1): total +$9.74B day (Equity +$9.38B); SPY +$1.86B,
# QQQ +$260.2M, IWM -$54.7M. Dec 1-session report posts Dec 2.
mi["flows"] = [
    {"ticker": "SPY", "value": 1.86, "label": "$1.86B inflow (Nov 30 session)"},
    {"ticker": "QQQ", "value": 0.26, "label": "$0.26B inflow (Nov 30 session)"},
    {"ticker": "IWM", "value": -0.05, "label": "$54.7M outflow (Nov 30 session)"},
]
mi["flowsAsOf"] = ("Nov 30, 2026 session (ETF Action daily flow report "
    "'Semiconductors and Large-Cap Blend Lead Equity Surge' posted Dec 1, "
    "T+1 basis; total +$9.74B day (Equity +$9.38B, Fixed Income +$407.7M). "
    "SPY +$1.86B, QQQ +$260.2M, IWM -$54.7M. Dec 1-session report posts Dec 2.)")

# fedWatch + aaii carried unchanged (fedWatch refreshed this morning Dec 1;
# AAII weekly — week ends Dec 2, published Dec 3).

patch = {"MARKET_INTERNALS": mi}
json.dump(patch, open("/tmp/patch.json", "w"), indent=1)
print("patch written")
