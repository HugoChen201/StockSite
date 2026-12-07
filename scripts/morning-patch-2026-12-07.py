#!/usr/bin/env python3
"""Morning-refresh patch builder for StockSite data.json (Mon 2026-12-07).

Collectors (all verified by the parent run):
- Finviz screen: LIVE browser fetch 7:28 AM ET, 79 results (78 on first
  load, 79 on later pages - set grew by one during premarket). Ranked 14
  setups (not 15 - tail after AIG/NVS genuinely thin), scored on the last
  completed regular session (Fri Dec 4). Prices/change are Dec 4
  regular-session closes (Yahoo chart JSON), NOT premarket prints.
  relVolume = Dec 4 vol / mean of prior 4 sessions (Dec 3, Dec 2, Dec 1,
  Nov 30). Distance from 52w high from the Dec 4 CLOSE vs Yahoo 52w high
  (intraday-high basis). Option volumes are total Dec 4 contracts from
  optioncharts.io narrative totals; front month Dec 18, 2026. Market caps
  are optioncharts.io cross-checks (Finviz caps stale nearly everywhere).
  FLAG: Finviz's price column was broadly stale this run (NOW $801.66 vs
  Yahoo Dec 4 close $84.46, ORCL $197.26 vs $97.52, APH $145.14 vs
  $79.33, NDAQ $203.66 vs $111.24) - the ticker LIST is what the screen
  is used for; all ranked prices are verified Yahoo closes. 52-WEEK-HIGH
  BASIS GAP (same as Dec 2-4): most names sit 10-56% below their Yahoo
  52w high on the Dec 4 close despite passing Finviz's within-10%
  screen - distances reported as-is, scored on the Yahoo basis, no mass
  exclusion. Several screen names were DOWN Dec 4 (screen 'up on the
  day' reflects Dec 7 premarket prints). MOD: Bloomberg Dec 4 after
  close - Samsung in advanced talks to buy Modexus Solutions (formerly
  Modine, renamed Nov 16) for ~$15B cash, ~2x the $7.6B market cap;
  +62-65% after hours to ~$230-236. Finviz's MOD premarket row (+51.06%
  at $105.99) is its stale November price - NOT used; MOD scored on the
  Dec 4 close ($142.59, -3.66%, 2.15x volume). Excluded: K (delisted),
  HOLX/MMC (Yahoo 404), KVUE (last bar Oct 30, acquisition close), NVDA
  (-7.81% Dec 4; 10-Q delayed, material weaknesses disclosed after
  close - verified via Investopedia/Fool/WSJ), ORCL (-9.44% to a 3-year
  low on WSJ OpenAI revenue-stall report), NKE (-3.69%, Moody's A3
  downgrade Dec 3 still a negative driver), plus thin chains (H fm vol
  1, ACM 16, ALV 2, L 6, IEX 9, J 58, MSCI 98, IQV 142, IT 107,
  ITT fm 1, NWSA 14, MUSA 4) and structure fails (KDP P/C 3.77, LYB
  below 50/200-day, KD -36.7% from high, AOS -18.2% from high).
  optioncharts.io internal discrepancy: stats-block 'Today's Volume'
  disagrees with its own dated narrative total for AMGN (5,630 vs
  6,520), LLY (25,842 vs 41,670), MCD (22,907 vs 30,930), NDAQ (1,751
  vs 2,890) - narrative totals used. LLY tops (83): Guggenheim PT
  $1,284->$1,553 Dec 4 + orforglipron China launch Dec 4. AMGN 80
  (Wells Fargo upgrade Dec 2 + Wolfe Dec 3; intraday 52w high $488.53).
  Dec 4 was risk-off (S&P -1.50%, Nasdaq -2.37%; Nov payrolls -6K vs
  +90K expected), so most ranked names are defensive outperformers.
- History: Yahoo daily chart, Dec 4 bars, 62 watchlist tickers (SQ
  missing: Yahoo 404, Block renamed SQ -> XYZ; NO rename). Sector ETFs:
  XLV +1.57% top, XLP +1.00%, XLRE +1.07%; XLK -3.76% worst. SMI:
  stored Dec 4 value 999.1 VERIFIED EXACTLY by the history collector
  from SPY 1m (first-30-min -0.256%, last-hour -0.033%; computed
  999.1); kept unchanged.
- Internals: F&G 40 Fear (Dec 4 close; whit3rabbit fallback CSV -
  CNN JSON curl blocked, CNN JSON text fetch is a 9-day-stale Nov 27
  crawl; CSV Dec 4 row 39.83. FLAG: CSV RESTATED its Dec 3 row from
  47.11 (seen Dec 4 AM, matching CNN JSON 47.17) to 41.94 - stored Dec 3
  close 47 Neutral is superseded by the restated series; previousClose
  now 42). VIX 21.67/22.54 ratio 1.04 CONTANGO (verified via Yahoo).
  Put/call Dec 4 finals eq 0.64 idx 1.08 total 0.91 (YCharts live;
  Dec 3/Dec 2 rows match stored - no restatement). Breadth Dec 4
  finals, live browser 19:41 ET update: above50 64.07 (prev 63.94),
  above200 60.27 (prev 61.75), A/D 1.06/+55, highs/lows overall 150/168
  (NYSE 61/48, Nasdaq 88/115). RESTATEMENTS vs the Dec 4 close
  refresh (16:58 ET snapshot): $S5FI 64.14->64.07, $S5TH 60.35->60.27,
  overall highs 143->150, lows 162->168. Flows CARRIED Dec 2 session
  (SPY +$5.32B / QQQ -$3.22B / IWM -$0.92B; no Dec 3/Dec 4 report
  posted as of Dec 7 ~7:30 AM ET). AAII CARRIED week ending Dec 2:
  42.7/22.6/34.7 - NOT re-verified live (aaii.com blocked by Imperva
  Error 15 in the live browser Dec 7); next week publishes Dec 10.
  FedWatch FRESH live CME read Dec 7 06:20 CT: Dec 9 hike 100.0%
  (94.6% to 400-425, 5.4% 50bp tail), Jan 27 2nd hike 68.4%; 8
  meetings, labels match stored exactly. EFFR 3.89 (FRED DFF Dec 3;
  Dec 4 value not yet published).
  Macro: 37 events, Dec 4..Dec 31 (2 Dec 4 events dropped, none added;
  Jan 5 JOLTS / Jan 6 ISM Services fall just inside the ~30-day window
  but were not added this run - Dec 4 precedent, list ends Dec 31).
- IV: optioncharts.io via curl, 62 of 63 refreshed (no 429s). Carried:
  SQ only (its /options/SQ page now 404s - Block is XYZ; last-good IV
  53.96 / rank 48.61 / pct 59.92). IV rank AND percentile refreshed
  from the IV block for all 62 (30 tickers diverge >=10 pts from
  carried - broad post-selloff IV-percentile jump, e.g. JPM
  36.11->84.52, SPY 56.75->84.92, QQQ 65.87->90.87, TSLA 43.25->78.17;
  page-shown values used per standing method). BRK-B via
  /options/BRKB redirect. Earnings names hot into prints (ORCL IV
  85.35, MU 79.01, ADBE 56.30, AVGO 61.07).
- Expected moves: optioncharts expiry-table Expected Move column.
  ADBE 9.83, AVGO 10.80, COST 3.53 (Dec 11 expiry, DTE 4 from Dec 7),
  ORCL 16.89, MU 15.67 (Dec 18 expiry, DTE 11).
- Analyst: 94 reported (Dec 7: 20, Dec 6: 1, Dec 5: 1, Dec 4: 39
  late-reported, Dec 3: 33); collector pre-skipped 12 stored
  duplicates + 7 PT-extraction artifacts. FLAG: 2 possible re-dates
  kept as new per the date+firm+action dedup rule (AMZN Rosenblatt
  Dec 3 PT $310->$360 vs stored Dec 2 identical move; SNOW Guggenheim
  Dec 4 Neutral vs stored Dec 3 Reiterates Neutral). MU Bernstein
  downgrade to Hold PT $1,300->$760 Dec 7; NVDA Citi PT $240->$190
  Dec 7; TSLA Jefferies PT $375->$435 Dec 7; CRM/SNOW post-earnings
  PT-cut waves; AVGO Goldman $540->$460 Dec 4; ADBE Jefferies
  $275->$250 Dec 6, Morgan Stanley Sell $240 Dec 7.
- Earnings strip: unchanged, 5 names (all dates Dec 9+).
"""
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path.home() / "workspace" / "StockSite"
HID = Path.home() / "workspace/goals/stock-watchlist-website/hidden_files"
data = json.loads((REPO / "data.json").read_text())
internals = json.loads((HID / "internals_2026-12-07.json").read_text())
fedwatch = json.loads((HID / "fedwatch_2026-12-07.json").read_text())
ivd = json.loads((HID / "iv_2026-12-07.json").read_text())
analyst = json.loads((HID / "analyst_2026-12-07.json").read_text())
yahoo = json.loads((HID / "history_2026-12-07.json").read_text())
screen = json.loads((HID / "screen_2026-12-07.json").read_text())
yahoo_screen = json.loads((HID / "yahoo_2026-12-07.json").read_text())
oc = json.loads((HID / "oc_2026-12-07.json").read_text())

RUN_STAMP = datetime.now(ZoneInfo("America/New_York")).strftime(
    "%b %-d, %Y %-I:%M %p ET").replace("  ", " ")
notes = [f"RUN_STAMP {RUN_STAMP}"]

# ---------- validation ----------
assert yahoo["missing"] == ["SQ"]
assert len(yahoo["bars"]) == 62, len(yahoo["bars"])
assert set(yahoo["bars"]) == {s["ticker"] for s in data["STOCKS"]} - {"SQ"}
assert all(set(b.keys()) == {"o", "h", "l", "c", "v"}
           for b in yahoo["bars"].values())
assert yahoo["smi"]["match"] is True
assert abs(yahoo["smi"]["computed"] - 999.1) < 0.01
assert abs(yahoo["vix"]["spot"] - 21.67) < 0.01
assert abs(yahoo["vix"]["threeMonth"] - 22.54) < 0.01
assert len(ivd["iv"]) == 63
assert set(ivd["iv"]) == {s["ticker"] for s in data["STOCKS"]}
assert ivd["carried"] == ["SQ"]
for t, v in ivd["iv"].items():
    assert 0 < v["iv"] < 300 and 0 <= v["rank"] <= 100 \
        and 0 <= v["pct"] <= 100, (t, v)
assert (ivd["iv"]["SQ"]["iv"], ivd["iv"]["SQ"]["rank"],
        ivd["iv"]["SQ"]["pct"]) == (53.96, 48.61, 59.92)
assert ivd["iv"]["SQ"] == {"iv": data["IV_DATA"]["SQ"]["iv30"],
                           "rank": data["IV_DATA"]["SQ"]["rank"],
                           "pct": data["IV_DATA"]["SQ"]["percentile"]}
assert ivd["expectedMovesExpiry"] == {
    "ADBE": "2026-12-11", "AVGO": "2026-12-11", "COST": "2026-12-11",
    "ORCL": "2026-12-18", "MU": "2026-12-18"}
# FedWatch: 8 meetings, same labels as stored, sums ~100
assert len(fedwatch["meetings"]) == 8
for m in fedwatch["meetings"]:
    assert abs(sum(o["pct"] for o in m["outcomes"]) - 100.0) < 0.5, m["decision"]
assert [m["decision"] for m in fedwatch["meetings"]] == \
    [m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
assert set(fedwatch.keys()) == {"asof", "context", "effr", "effrAsOf", "meetings"}
assert fedwatch["effr"] == 3.89
# Macro: stored 37 minus the 2 Dec 4 events = 35, sorted, full schema
macro = [dict(e) for e in data["MACRO_EVENTS"] if e["date"] != "2026-12-04"]
assert len(data["MACRO_EVENTS"]) == 37 and len(macro) == 35
assert all(e["date"] >= "2026-12-07" for e in macro)
assert [e["date"] for e in macro] == sorted(e["date"] for e in macro)
for e in macro:
    assert set(e.keys()) == {"category", "categoryZh", "date", "impact",
                             "impactZh", "time", "title", "titleZh"}, e
# Screen: 79 results, 14 ranked, components sum; tickers unique; all
# numeric fields verified against the ranker's Yahoo 1y bars + oc file.
assert screen["resultCount"] == 79
assert len(screen["potential"]) == 14
assert screen["scanTime"] == "2026-12-07 ~7:28 AM (premarket)"
for p in screen["potential"]:
    c = p["components"]
    assert c["relativeVolume"] + c["distanceFromHigh"] + c["optionLiquidity"] \
        + c["catalyst"] + c["trendStructure"] == p["score"], p["ticker"]
    assert p["catalyst"] and p["company"] and p["relVolume"] is not None
    assert p["frontMonthVol"] is not None and p["frontMonthOI"] is not None
    assert p["trendLabel"] == "Above all SMAs"
    assert p["optionExpiry"] == "Dec 18, 2026"
    assert set(p.keys()) == {"ticker", "company", "industry", "score",
        "components", "price", "change", "changePct", "day", "volume",
        "relVolume", "relativeVolume", "distanceFromHigh", "distanceHigh",
        "nearHighPct", "optionVolume", "optionOI", "frontMonthVol",
        "frontMonthOI", "marketCap", "trendLabel", "optionExpiry",
        "liquidity", "catalyst", "why", "note", "setup", "optionsSource"}, p["ticker"]
    bars = {b["date"]: b for b in yahoo_screen[p["ticker"]]["bars"]}
    d4, d3 = bars["2026-12-04"], bars["2026-12-03"]
    assert abs(p["price"] - d4["close"]) < 0.02, p["ticker"]
    assert abs(p["changePct"] - (d4["close"] / d3["close"] - 1) * 100) < 0.06, p["ticker"]
    prev4 = [bars[d]["volume"] for d in
             ("2026-12-03", "2026-12-02", "2026-12-01", "2026-11-30")]
    assert abs(p["relVolume"] - d4["volume"] / (sum(prev4) / 4)) < 0.02, p["ticker"]
    assert p["volume"] == d4["volume"], p["ticker"]
    o = oc[p["ticker"]]
    assert p["optionVolume"] == o["narr_total"], p["ticker"]
    assert p["optionOI"] == o["oi_total"], p["ticker"]
    assert p["frontMonthVol"] == o["fm_vol"], p["ticker"]
    assert p["frontMonthOI"] == o["fm_oi"], p["ticker"]
    def _cap_num(s):
        return float(s.rstrip("BT"))
    assert abs(_cap_num(p["marketCap"]) - _cap_num(o["marketCap"])) < 0.01, p["ticker"]
assert len({p["ticker"] for p in screen["potential"]}) == 14
assert [p["ticker"] for p in screen["potential"]] == [
    "LLY", "AMGN", "NDAQ", "MSI", "OKE", "MCD", "MOH", "MCK", "LH",
    "LIN", "ORLY", "MOD", "NVS", "AIG"]
assert [p["score"] for p in screen["potential"]] == sorted(
    [p["score"] for p in screen["potential"]], reverse=True)
assert len(screen["excluded"]) == 23
# Analyst: 94 reported; patch-level dedup (same rule as Dec 4)
def norm_action(a):
    a = a.lower().replace("\u2014", "-").replace("\u2013", "-") \
        .replace("\u2192", ">").replace("$", "")
    a = a.replace("maintained", "maintain").replace("maintains", "maintain")
    a = a.replace(">", " > ")
    return re.sub(r"[^a-z0-9>]+", " ", a).strip()
stored_keys = {(t, it["date"], it["firm"], norm_action(it["action"]))
               for t, items in data["ANALYST_REVISIONS"].items()
               for it in items}
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values()) == 1599
new_items, dropped = [], []
for it in analyst["new"]:
    k = (it["ticker"], it["date"], it["firm"], norm_action(it["action"]))
    if k in stored_keys:
        dropped.append(it)
    else:
        new_items.append(it)
        stored_keys.add(k)
assert len(analyst["new"]) == 94, len(analyst["new"])
assert all(it["date"] <= "2026-12-07" for it in new_items)
# Earnings strip unchanged (5 names, all future)
assert [(e["date"], e["ticker"], e["session"]) for e in data["EARNINGS_DATES"]] == [
    ("2026-12-09", "ADBE", "after close"),
    ("2026-12-09", "AVGO", "after close"),
    ("2026-12-10", "COST", "after close"),
    ("2026-12-14", "ORCL", "after close"),
    ("2026-12-17", "MU", "after close")]
# SMI already extended to Dec 4 (999.1) by the Dec 4 close refresh and
# independently verified exactly by the history collector from SPY 1m.
assert data["MARKET_INTERNALS"]["smi"]["latest"] == 999.1
assert data["MARKET_INTERNALS"]["smi"]["series"][-1] == {
    "date": "Dec 04", "value": 999.1}
# Sector breadth must agree with the history collector's Yahoo closes.
# NOTE: the five-minute updater overwrote stored SECTOR_BREADTH with Dec 4
# 3:55 PM ET intraday values (e.g. XLK 160.92, -3.69%) - so "previous"
# here is the Dec 3 close from the Dec 4 history file, not the stored
# close. The morning refresh stores final Yahoo daily closes.
yahoo_prev = json.loads((HID / "history_2026-12-04.json").read_text())
prev3 = {s["etf"]: s["close"] for s in yahoo_prev["sector"]}
assert set(prev3) == {s["etf"] for s in yahoo["sector"]}
for s in yahoo["sector"]:
    prev = prev3[s["etf"]]
    assert abs(s["close"] / prev - 1 - s["change"] / 100) < 0.002, s
notes.append(f"validation ok: IV 62 fresh / SQ carried, FedWatch 8 meetings "
             f"fresh (Dec 9 hike 100.0%, 94.6% to 400-425), macro 35 sorted "
             f"Dec 7..Dec 31, analyst +{len(new_items)} net "
             f"({len(dropped)} patch-level dups dropped, total "
             f"{1599 + len(new_items)}), screen 79 results / 14 ranked, "
             f"history 62 Dec 4 bars + SQ missing, SMI kept 999.1 "
             f"(verified exactly from SPY 1m)")

# ---------- IV_DATA (normalized to stored {iv30, rank, percentile}) ----------
iv = {}
for t, v in ivd["iv"].items():
    iv[t] = {"iv30": v["iv"], "rank": v["rank"], "percentile": v["pct"]}
assert len(iv) == 63

iv_source = (
    "Dec 7, 2026 \u00b7 62 of 63 refreshed from optioncharts.io (live overview "
    "pages, Dec 4 close data; 30-day IV, IV rank AND IV percentile all "
    "refreshed from the IV block); 1 carried last-good: SQ (its "
    "optioncharts page now 404s \u2014 Block is XYZ there, not applied pending "
    "the ticker-rename decision; last-good IV 53.96 / rank 48.61 / pct "
    "59.92). BRK-B read via the /options/BRKB redirect. No 429s this run. "
    "30 tickers' page-shown IV percentile diverged >=10 pts from carried "
    "last-good and were refreshed as shown \u2014 broad post-selloff "
    "IV-percentile jump (JPM 36.11->84.52, SPY 56.75->84.92, QQQ "
    "65.87->90.87, TSLA 43.25->78.17, HOOD 50.79->80.56). Earnings names "
    f"hot into prints (ORCL IV {ivd['iv']['ORCL']['iv']}, MU "
    f"{ivd['iv']['MU']['iv']}, ADBE {ivd['iv']['ADBE']['iv']}, AVGO "
    f"{ivd['iv']['AVGO']['iv']}).")

# ---------- expected moves (optioncharts expiry-table Expected Move column) ----------
EXP_MOVES = {"ADBE": (9.83, "2026-12-11", 4),
             "AVGO": (10.80, "2026-12-11", 4),
             "COST": (3.53, "2026-12-11", 4),
             "ORCL": (16.89, "2026-12-18", 11),
             "MU": (15.67, "2026-12-18", 11)}
for t, (mv, expiry, dte) in EXP_MOVES.items():
    assert ivd["expectedMoves"][t] == mv, t
    assert ivd["expectedMovesExpiry"][t] == expiry, t
exp_moves_new = {t: mv for t, (mv, _, _) in EXP_MOVES.items()}
earn = []
for e in data["EARNINGS_DATES"]:
    e = dict(e)
    mv, expiry, dte = EXP_MOVES[e["ticker"]]
    e["expected_move"] = mv
    e["move_as_of"] = "Dec 7, 2026"
    e["move_method"] = (
        f"optioncharts {expiry} expiry-table Expected Move "
        f"(straddle-implied; DTE {dte} from Dec 7). NOTE: the expiry-table "
        f"% drifts intraday with the live underlying.")
    e["move_method_zh"] = "\u671f\u6743\u5230\u671f\u65e5\u9690\u542b\u9884\u671f\u6ce2\u52a8\uff08\u5230\u671f\u65e5\u671f\u6743\u7ec4\u5408\u9690\u542b\u6ce2\u52a8\uff09"
    earn.append(e)
assert [(e["date"], e["ticker"]) for e in earn] == [
    ("2026-12-09", "ADBE"), ("2026-12-09", "AVGO"),
    ("2026-12-10", "COST"), ("2026-12-14", "ORCL"),
    ("2026-12-17", "MU")]
notes.append("expected moves from optioncharts expiry tables: " +
             str(exp_moves_new))

# ---------- SCREEN_SNAPSHOT (fresh live-browser screen, renderer schema) ----------
potential = []
volumes = {}
for p in screen["potential"]:
    c = p["components"]
    comps = {"relativeVolume": c["relativeVolume"],
             "distanceFromHigh": c["distanceFromHigh"],
             "optionLiquidity": c["optionLiquidity"],
             "catalyst": c["catalyst"],
             "trendStructure": c["trendStructure"],
             "relVol": c["relativeVolume"],
             "distHigh": c["distanceFromHigh"],
             "optLiq": c["optionLiquidity"],
             "trend": c["trendStructure"]}
    entry = {
        "ticker": p["ticker"],
        "company": p["company"],
        "industry": p["industry"],
        "score": p["score"],
        "components": comps,
        "price": p["price"],
        "change": p["change"],
        "changePct": p["changePct"],
        "day": p["changePct"],
        "volume": p["volume"],
        "relVolume": p["relVolume"],
        "relativeVolume": p["relVolume"],
        "distanceFromHigh": p["distanceFromHigh"],
        "distanceHigh": abs(p["distanceFromHigh"]),
        "nearHighPct": p["nearHighPct"],
        "optionVolume": p["optionVolume"],
        "optionOI": p["optionOI"],
        "frontMonthVol": p["frontMonthVol"],
        "frontMonthOI": p["frontMonthOI"],
        "marketCap": p["marketCap"],
        "trendLabel": p["trendLabel"],
        "optionExpiry": p["optionExpiry"],
        "liquidity": p["liquidity"],
        "catalyst": p["catalyst"],
        "why": p["catalyst"],
        "note": p["catalyst"],
        "setup": p["catalyst"],
        "optionsSource": "https://optioncharts.io/options/" + p["ticker"],
    }
    potential.append(entry)
    volumes[p["ticker"]] = p["optionVolume"]

excluded = "; ".join(f"{x['ticker']}: {x['reason']}"
                     for x in screen["excluded"])
screen_snapshot = {
    "updated": "Dec 7, 2026 7:28 AM ET",
    "scanTime": "2026-12-07 ~7:28 AM (premarket)",
    "resultCount": 79,
    "resultTime": "2026-12-07 ~7:28 AM (premarket)",
    "source": "Finviz screener (live browser) + optioncharts.io",
    "optionsAsOf": "Dec 4, 2026 (optioncharts.io)",
    "note": ("Fetched Mon Dec 7, 2026 7:28 AM ET. " + screen["notes"] +
             " Excluded: " + excluded + "."),
    "potential": potential,
    "volumes": volumes,
}
notes.append("SCREEN_SNAPSHOT fresh: 79 results, 14 ranked (LLY 83 top, "
             "AMGN 80, NDAQ 72, MSI 71); volumes rebuilt ranked-only")

# ---------- HISTORY (Dec 4 bars for HISTORY tickers only) ----------
history = {t: list(bars) for t, bars in data["HISTORY"].items()}
appended = 0
for t, bar in yahoo["bars"].items():
    if t not in history:
        continue
    nb = {"d": "2026-12-04", "o": bar["o"], "h": bar["h"], "l": bar["l"],
          "c": bar["c"], "v": bar["v"]}
    existing = {b["d"] for b in history[t]}
    if nb["d"] not in existing:
        history[t] = sorted(history[t] + [nb], key=lambda b: b["d"])
        appended += 1
assert appended == 62, appended
notes.append(f"HISTORY appended {appended} Dec 4 bars (62 watchlist ex SQ; "
             "sector-ETF / ^VIX / ^VIX3M bars are not HISTORY keys - they "
             "feed sectorBreadth / vixTerm only); missing: SQ (Yahoo 404, "
             "no rename); 12 earnings-calendar names untouched "
             "(enrich-calendar-stocks.py tops them up)")

# ---------- MARKET_INTERNALS (read-modify-write whole object) ----------
mi = json.loads(json.dumps(data["MARKET_INTERNALS"]))  # deep copy
fg = internals["fearGreed"]
mi["fearGreed"] = {
    "value": fg["value"], "label": fg["label"],
    "previousClose": fg["previousClose"], "oneWeekAgo": fg["oneWeekAgo"],
    "oneMonthAgo": fg["oneMonthAgo"], "asof": fg["asof"],
    "note": fg["note"],
    "url": data["MARKET_INTERNALS"]["fearGreed"].get("url"),
}
assert mi["fearGreed"]["value"] == 40 and mi["fearGreed"]["label"] == "Fear"
vx = internals["vixTerm"]
mi["vixTerm"] = {
    "spot": vx["spot"], "spotPrev": vx["spotPrev"],
    "spotChange": vx["spotChange"], "spotChangePct": vx["spotChangePct"],
    "threeMonth": vx["threeMonth"], "threeMonthPrev": vx["threeMonthPrev"],
    "threeMonthChangePct": vx["threeMonthChangePct"],
    "ratio": vx["ratio"], "state": vx["state"], "asof": vx["asof"],
    "note": vx["note"],
}
assert mi["vixTerm"]["spot"] == 21.67 and mi["vixTerm"]["threeMonth"] == 22.54
assert mi["vixTerm"]["ratio"] == 1.04
pc = internals["putCall"]
mi["putCall"] = {
    "equity": pc["equity"], "equityAsOf": pc["equityAsOf"],
    "equityUrl": "https://ycharts.com/indicators/cboe_equity_put_call_ratio",
    "index": pc["index"], "indexAsOf": pc["indexAsOf"],
    "indexUrl": "https://ycharts.com/indicators/cboe_index_put_call_ratio",
    "total": pc["total"], "totalAsOf": pc["totalAsOf"],
    "totalUrl": "https://ycharts.com/indicators/total_putcall_ratio",
    "asof": pc["asof"], "note": pc["note"],
}
assert (mi["putCall"]["equity"], mi["putCall"]["index"],
        mi["putCall"]["total"]) == (0.64, 1.08, 0.91)
# Breadth: Dec 4 finals from the live browser (19:41 ET update); carry the
# cross-check blocks and URLs.
br = internals["breadth"]
mi["breadth"]["above50"] = br["above50"]
mi["breadth"]["above50Prev"] = br["above50Prev"]
mi["breadth"]["above50AsOf"] = br["above50AsOf"]
mi["breadth"]["above200"] = br["above200"]
mi["breadth"]["above200Prev"] = br["above200Prev"]
mi["breadth"]["above200AsOf"] = br["above200AsOf"]
mi["breadth"]["advanceDeclineRatio"] = br["advanceDeclineRatio"]
mi["breadth"]["adDifference"] = br["adDifference"]
mi["breadth"]["advanceDeclineAsOf"] = br["advanceDeclineAsOf"]
mi["breadth"]["newHighs"] = br["newHighs"]
mi["breadth"]["newLows"] = br["newLows"]
mi["breadth"]["nasdaqHighs"] = br["nasdaqHighs"]
mi["breadth"]["nasdaqLows"] = br["nasdaqLows"]
mi["breadth"]["highLowAsOf"] = br["highLowAsOf"]
mi["breadth"]["note"] = br["note"]
# Flows: CARRIED Dec 2 session (no Dec 3/Dec 4 report posted); update the
# as-of note to this run's check.
mi["flows"] = internals["flows"]
mi["flowsAsOf"] = internals["flowsAsOf"]
# AAII: carried week ending Dec 2 - update asof/latest/note, keep history + url.
mi["aaii"]["asof"] = internals["aaii"]["asof"]
mi["aaii"]["latest"] = internals["aaii"]["latest"]
mi["aaii"]["note"] = internals["aaii"]["note"]
mi["fedWatch"] = {k: fedwatch[k] for k in
                  ("asof", "context", "effr", "effrAsOf", "meetings")}
# SMI: already ends at Dec 4 (999.1) - set by Dec 4 close refresh and
# independently verified exactly by the history collector. Unchanged.
notes.append("internals: F&G 40 Fear (Dec 4 close, CSV fallback - CSV "
             "restated Dec 3 row 47.11->41.94), VIX 21.67/22.54 ratio 1.04 "
             "CONTANGO, P/C eq 0.64 idx 1.08 total 0.91 (Dec 4 finals), "
             "AAII carried week ending Dec 2: 42.7/22.6/34.7 (aaii.com "
             "blocked, Imperva Error 15), flows CARRIED Dec 2 session "
             "(no Dec 3/Dec 4 report posted), breadth Dec 4 finals "
             "(S5FI 64.07 / S5TH 60.27, A/D 1.06/+55, 52wk 150/168 - "
             "restated vs close refresh), SMI kept 999.1, FedWatch FRESH "
             "live CME Dec 9 hike 100.0% (94.6% to 400-425) / Jan 27 2nd "
             "hike 68.4%, EFFR 3.89 (FRED DFF Dec 3)")

# ---------- SECTOR_BREADTH (Yahoo Dec 4 finals) ----------
sector_breadth = []
for s in yahoo["sector"]:
    st = {x["etf"]: x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({
        "etf": s["etf"], "name": st["name"], "nameZh": st["nameZh"],
        "change": s["change"], "close": s["close"],
        "previous": prev3[s["etf"]], "url": st["url"],
    })
sector_breadth.sort(key=lambda s: s["change"], reverse=True)
notes.append("sectorBreadth (Dec 4 finals, Yahoo daily closes): " +
             str([(s["etf"], s["change"]) for s in sector_breadth]))

# ---------- EXPECTED_MOVES ----------
exp_moves = dict(data["EXPECTED_MOVES"])
for t, mv in exp_moves_new.items():
    exp_moves[t] = mv

# ---------- ANALYST_REVISIONS (prepend new, newest-first) ----------
analyst_revs = json.loads(json.dumps(data["ANALYST_REVISIONS"]))
new_items_sorted = sorted(new_items, key=lambda it: it["date"], reverse=True)
for it in reversed(new_items_sorted):
    item = {"date": it["date"], "firm": it["firm"], "action": it["action"],
            "note": "", "source": it["url"]}
    analyst_revs.setdefault(it["ticker"], []).insert(0, item)
total_analyst = sum(len(v) for v in analyst_revs.values())
assert total_analyst == 1599 + len(new_items), total_analyst
notes.append(f"analyst +{len(new_items)} net ({len(dropped)} patch-level "
             f"dups dropped; total {total_analyst}); 2 possible re-dates "
             f"kept as new per dedup rule (AMZN Rosenblatt Dec 3, SNOW "
             f"Guggenheim Dec 4). Clusters: MU Bernstein downgrade Dec 7, "
             f"NVDA Citi PT cut Dec 7, CRM/SNOW post-earnings PT cuts, "
             f"AVGO Goldman Dec 4, ADBE Dec 6-7")

# ---------- ASOF (read-modify-write) ----------
asof = dict(data["ASOF"])
asof["sectorBreadth"] = RUN_STAMP
asof["macro"] = RUN_STAMP
asof["expectedMoves"] = RUN_STAMP

# ---------- I18N_OVERRIDES (read-modify-write whole object) ----------
i18n = json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"] = (
    "14 ranked setups from the December 7 Finviz screen, with verified "
    "front-month options activity.")
i18n["zh"]["tradesDesc"] = (
    "\u6839\u636e 12 \u6708 7 \u65e5\u7684 Finviz \u7b5b\u9009\uff0c\u5217\u51fa14\u4e2a\u5df2\u9a8c\u8bc1\u8fd1\u6708\u671f\u6743\u6d3b\u8dc3\u5ea6\u7684\u6392\u5e8f\u673a\u4f1a\u3002")
i18n["en"]["ivAsOf"] = (
    "Updated Dec 7, 2026 \u00b7 optioncharts.io 30-day IV readings "
    "(62 of 63 refreshed; 1 carried last-good); stale source pages are "
    "flagged in ticker detail")
i18n["zh"]["ivAsOf"] = (
    "\u66f4\u65b0\u4e8e 12 \u6708 7 \u65e5 \u00b7 optioncharts.io \u9690\u542b\u6ce2\u52a8\u7387\u6570\u636e\uff0863 \u4e2a\u6807\u7684\u4e2d 62 \u4e2a"
    "\u5df2\u5237\u65b0\uff0c1 \u4e2a\u6cbf\u7528\u4e0a\u6b21\u6709\u6548\u503c\uff09")
i18n["en"]["calendarDesc"] = f"Macro calendar refreshed {RUN_STAMP}"
i18n["zh"]["calendarDesc"] = f"\u5b8f\u89c2\u65e5\u5386\u5df2\u4e8e {RUN_STAMP} \u66f4\u65b0"
i18n["en"]["sevenDayWindow"] = "Next 7 days: Dec 7 \u2013 Dec 13, 2026"
i18n["zh"]["sevenDayWindow"] = "\u672a\u67657\u5929\uff1a2026\u5e7412\u67087\u65e5 \u2013 12\u670813\u65e5"
i18n["en"]["checked"] = f"Checked {RUN_STAMP}"
i18n["zh"]["checked"] = f"\u68c0\u67e5\u4e8e {RUN_STAMP}"

patch = {
    "SCREEN_SNAPSHOT": screen_snapshot,
    "HISTORY": history,
    "MARKET_INTERNALS": mi,
    "SECTOR_BREADTH": sector_breadth,
    "IV_DATA": iv,
    "IV_SOURCE": iv_source,
    "EXPECTED_MOVES": exp_moves,
    "EARNINGS_DATES": earn,
    "MACRO_EVENTS": macro,
    "ANALYST_REVISIONS": analyst_revs,
    "ASOF": asof,
    "I18N_OVERRIDES": i18n,
}
json.dump(patch, open("/tmp/patch.json", "w"))
print("\n".join(notes))
print("patch keys:", sorted(patch.keys()))
print("analyst total entries:", total_analyst)
print("RUN_STAMP:", RUN_STAMP)
