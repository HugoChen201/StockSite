#!/usr/bin/env python3
"""Morning-refresh patch builder for StockSite data.json (Wed 2026-12-09).

Collectors (all verified by the parent run):
- Finviz screen: LIVE browser fetch 7:28-7:29 AM ET, 61 results (60 on page
  1, 61 on pages 2-4 - gained one between reads). Ranked 13 setups, scored
  on the last completed regular session (Tue Dec 8). Prices/change are Dec 8
  regular-session closes (Yahoo chart JSON), NOT premarket prints. relVolume
  = Dec 8 vol / mean of prior 4 sessions (Dec 7, 4, 3, 2). Distance from 52w
  high from the Dec 8 CLOSE vs Yahoo 1y daily-bar highs. Option volumes are
  total Dec 8 contracts from optioncharts.io; front month Dec 18, 2026.
  Finviz price column stale/wrong AGAIN (AAPL 277.06 vs Yahoo close 354.05;
  NVDA 182.80 vs 129.86; BLDR/BSX show pre-split prices ~2x Yahoo closes
  after 2-for-1 splits) - ranked prices are verified Yahoo closes; ticker
  list used. AAPL tops (82): Morgan Stanley PT $350->$373. IBM 77 (+6.76%,
  NSA post-quantum push, BofA+RBC PT $300, Quantum Day Dec 10). CRWD 75
  (+4.79%, Wedbush/Mizuho/Piper PT $300). PLTR 73 (Poland signed ~$300M
  5-yr Maven deal Dec 8). MOD 71: closed +8.20% at $204.57, then Samsung
  signed a definitive $14.5B all-cash deal at $267.35/share after hours,
  +23.7% to ~$253 - ranked as takeover-arb, -36.7% from June high caps it.
  Dec 8 was an up day (SPY +0.45%, VIX down to 21.83). 18 of 61 screen names
  read "below all SMAs" on the Yahoo unadjusted-close basis despite passing
  Finviz's filter (same class of gap as Dec 8). Excluded: thin chains (CB
  618 / MCK 801 total contracts), down hard Dec 8 (GILD, SYK, FIS, FSLR,
  FICO), too far from highs (NVDA -46.6%, NOW -55.8%, BLDR -57.7%).
- History: Yahoo daily chart, Dec 8 bars, 74 tickers (SQ missing: Yahoo
  404, Block renamed SQ -> XYZ; NO rename). 9 closes cross-checked vs
  stockanalysis - all match exactly. SMI verified EXACTLY: 999.23 (first-30
  +0.0512%, last-hour -0.0566%; naive close-to-close gives 999.15, off by
  0.08 - matching convention uses 9:30 open and 15:59 close).
- Internals: F&G 31 Fear (Dec 8 close; whit3rabbit mirror CSV only - CNN
  JSON 418-blocked; CSV RESTATED Dec 7 31.97 -> 31.29, so previousClose now
  31). VIX 21.83/22.82 ratio 1.05 CONTANGO (verified via Yahoo; identical
  to stored close-refresh values, no change). Put/call Dec 8 finals eq 0.61
  idx 1.11 total 0.92 (YCharts; Dec 7/4/3/2 rows match stored - no
  restatement). Breadth: live Barchart browser read Dec 9 7:30-7:32 AM ET -
  above50 58.28 (prev 60.87), above200 57.28 (prev 58.08), A/D 0.79/-205
  (adv 804 / dec 1009, exact), highs/lows overall 59/370 (NYSE 21/118,
  Nasdaq 36/232, Arca 2/20; Last Updated 12/08/2026 19:42 ET). Evening
  restatement vs the Dec 8 close-refresh snapshot (17:01 ET): $ADDN -204
  -> -205, overall highs 82->59, lows 439->370, Nasdaq 59/301 -> 36/232.
  The $ADVN/$DECN counts now agree with $ADDN, resolving the close
  refresh's Momentum-page conflict (870/955, -85). Flows FRESH Dec 8
  session (ETF Action): SPY -$1.97B, IWM -$0.68B; QQQ NOT reported today
  (absent from top-5 tables) - value null, never invented. AAII CARRIED
  week ending Dec 2: 42.7/22.6/34.7 - re-verified live Dec 9 (aaii.com
  loaded fine, no Imperva block); next week publishes Thu Dec 10. FedWatch
  FRESH live CME read Dec 9 06:20 CT: Dec 9 hike 100.0% (94.6% to 400-425,
  5.4% 50bp tail), Jan 27 2nd hike 68.4% (64.8% to 425-450 + 3.6% to
  450-475); 8 meetings, labels match stored exactly. EFFR 3.89 (FRED DFF
  Dec 7; Dec 8 not yet published).
- IV: optioncharts.io via curl, 62 of 63 refreshed (no 429s). Carried: SQ
  only (page 404s; last-good IV 53.96 / rank 48.61 / pct 59.92). 11 tickers'
  IV percentile diverged >=10 pts from carried - biggest LLY 38.65->5.56,
  STX 100.0->71.83, AAPL 38.25->15.87, SMCI 65.74->83.73. STX rank
  collapsed 137.73->44.38, verified genuine (page prose: IV rank 41,
  30-day IV 81.7%). No ticker rank >100 (max ORCL 94.23, 1-yr IV high
  92.4%). Earnings names hot into prints (ORCL IV 89.41 pct 99.21, MU
  82.73, ADBE 57.53 pct 95.24, AVGO 63.48, NVDA 68.06 pct 98.81).
- Expected moves: optioncharts expiry-table Expected Move column. ADBE
  9.33, AVGO 10.30, COST 3.34 (Dec 11 expiry, DTE 2 from Dec 9), ORCL
  16.55, MU 14.28 (Dec 18 expiry, DTE 9). MU unchanged.
- Analyst: 47 new items across 22 tickers (incl. 13 dated Dec 9, already
  live this morning). Notable: UBER Arete downgrade to Sell PT $74->$46
  Dec 9; COIN BofA/Oppenheimer/Needham PT cuts Dec 8; ORCL post-earnings
  PT cuts Dec 9 (Jefferies $290->$225, Morgan Stanley $210->$180); MU
  Stifel PT $1,500->$1,000 Dec 8; LLY PT raises Dec 8 (TD Cowen
  $1,250->$1,700, JPM $1,650->$1,750); NVDA Citi PT $225->$190 Dec 8.
- Earnings strip: unchanged, 5 names - ADBE/AVGO Dec 9 AMC, COST Dec 10,
  ORCL Dec 14, MU Dec 17 (company-confirmed Nov 19; stored Dec 16 estimate
  superseded, source label updated). No other watchlist ticker reports
  Dec 9-16.
- Macro: 43 events, Dec 9..Jan 8 (2 Dec 8 events dropped, Jan 8 Wholesale
  Trade added; Jan 9 is a Saturday, no releases). FOMC decision + Powell
  presser TODAY Dec 9 2:00/2:30 PM ET; CPI Dec 10; PPI Dec 15; NFP Jan 8.
  ISM Jan dates kept as stored (Jan 5 Mfg / Jan 7 Services) per prior
  verification against ISM's own calendar - rule-based calendars listing
  Jan 4/Jan 6 are contested, not substituted.
"""
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path.home() / "workspace" / "StockSite"
HID = Path.home() / "workspace/goals/stock-watchlist-website/hidden_files"
data = json.loads((REPO / "data.json").read_text())
internals = json.loads((HID / "internals_2026-12-09.json").read_text())
fedwatch = json.loads((HID / "fedwatch_2026-12-09.json").read_text())
breadth_live = json.loads((HID / "breadth_2026-12-09.json").read_text())
ivd = json.loads((HID / "iv_2026-12-09.json").read_text())
analyst = json.loads((HID / "analyst_2026-12-09.json").read_text())
yahoo = json.loads((HID / "history_2026-12-09.json").read_text())
screen = json.loads((HID / "screen_ranked_2026-12-09.json").read_text())
em = json.loads((HID / "earnings_macro_2026-12-09.json").read_text())

RUN_STAMP = datetime.now(ZoneInfo("America/New_York")).strftime(
    "%b %-d, %Y %-I:%M %p ET").replace("  ", " ")
notes = [f"RUN_STAMP {RUN_STAMP}"]

# ---------- validation ----------
assert len(yahoo["bars"]) == 74, len(yahoo["bars"])
assert set(yahoo["missing"]) == {"SQ"}
assert yahoo["skippedAlreadyHaveDec8"] == []
assert all(set(b.keys()) == {"d", "o", "h", "l", "c", "v"}
           for b in yahoo["bars"].values())
assert all(b["d"] == "2026-12-08" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] is True
assert abs(yahoo["smi"]["value"] - 999.23) < 0.01
assert data["MARKET_INTERNALS"]["smi"]["latest"] == 999.23
assert data["MARKET_INTERNALS"]["smi"]["series"][-1] == {
    "date": "Dec 08", "value": 999.23}
# VIX term from history collector matches stored close-refresh values
vx = yahoo["vixTerm"]
assert (vx["spot"], vx["threeMonth"], vx["ratio"]) == (21.83, 22.82, 1.05)
assert vx["state"] == "Contango (calm)"
assert (data["MARKET_INTERNALS"]["vixTerm"]["spot"],
        data["MARKET_INTERNALS"]["vixTerm"]["threeMonth"]) == (21.83, 22.82)
assert len(ivd["iv"]) == 63
assert set(ivd["iv"]) == {s["ticker"] for s in data["STOCKS"]}
assert [c["ticker"] for c in ivd["carried"]] == ["SQ"]
for t, v in ivd["iv"].items():
    assert 0 < v["iv30"] < 300 and 0 <= v["rank"] <= 150 \
        and 0 <= v["percentile"] <= 100, (t, v)
assert ivd["iv"]["SQ"] == {"iv30": data["IV_DATA"]["SQ"]["iv30"],
                           "rank": data["IV_DATA"]["SQ"]["rank"],
                           "percentile": data["IV_DATA"]["SQ"]["percentile"]}
# FedWatch: 8 meetings, same labels as stored, sums ~100
assert len(fedwatch["meetings"]) == 8
for m in fedwatch["meetings"]:
    assert abs(sum(o["pct"] for o in m["outcomes"]) - 100.0) < 0.6, m["decision"]
assert [m["decision"] for m in fedwatch["meetings"]] == \
    [m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
# Macro: 43 events, sorted, full schema, Dec 9..Jan 8
macro = em["macro"]
assert len(macro) == 43, len(macro)
assert all(e["date"] >= "2026-12-09" for e in macro)
assert [e["date"] for e in macro] == sorted(e["date"] for e in macro)
for e in macro:
    assert set(e.keys()) == {"category", "categoryZh", "date", "impact",
                             "impactZh", "time", "title", "titleZh"}, e
# Earnings strip: same 5, all future, all after close
assert [(e["date"], e["ticker"], e["session"]) for e in em["earnings"]] == [
    ("2026-12-09", "ADBE", "after close"),
    ("2026-12-09", "AVGO", "after close"),
    ("2026-12-10", "COST", "after close"),
    ("2026-12-14", "ORCL", "after close"),
    ("2026-12-17", "MU", "after close")]
# Screen: 61 results, 13 ranked + 48 excluded = 61, components sum
assert screen["resultCount"] == 61
assert len(screen["potential"]) == 13
assert len(screen["excluded"]) == 48
assert len(screen["tickers"]) == 61
assert set(screen["tickers"]) == \
    {p["ticker"] for p in screen["potential"]} | \
    {x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c = p["components"]
    assert c["relativeVolume"] + c["distanceFromHigh"] + c["optionLiquidity"] \
        + c["catalyst"] + c["trendStructure"] == p["score"], p["ticker"]
    assert p["catalyst"] and p["company"] and p["relVolume"] is not None
    assert p["frontMonthVol"] is not None and p["frontMonthOI"] is not None
    assert p["optionExpiry"] == "Dec 18, 2026"
    assert set(p.keys()) == {"ticker", "company", "industry", "score",
        "components", "price", "change", "changePct", "day", "volume",
        "relVolume", "relativeVolume", "distanceFromHigh", "distanceHigh",
        "nearHighPct", "optionVolume", "optionOI", "frontMonthVol",
        "frontMonthOI", "marketCap", "trendLabel", "optionExpiry",
        "liquidity", "catalyst", "why", "note", "setup", "optionsSource"}, p["ticker"]
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"] - yahoo["bars"][p["ticker"]]["c"]) < 0.02, p["ticker"]
        assert p["volume"] == yahoo["bars"][p["ticker"]]["v"], p["ticker"]
        prev_close = data["HISTORY"][p["ticker"]][-1]["c"]
        assert abs(p["changePct"] - (p["price"] / prev_close - 1) * 100) < 0.05, p["ticker"]
assert len({p["ticker"] for p in screen["potential"]}) == 13
assert [p["score"] for p in screen["potential"]] == sorted(
    [p["score"] for p in screen["potential"]], reverse=True)
# Sector breadth: change must agree with close/previous (collector change
# is a decimal ratio; stored change is in percent)
for s in yahoo["sectorBreadth"]:
    assert abs(s["close"] / s["previous"] - 1 - s["change"]) < 0.002, s
assert len(yahoo["sectorBreadth"]) == 10
# Breadth live read: internal consistency + restatement vs close refresh
assert breadth_live["advancing"] - breadth_live["declining"] == \
    breadth_live["adDifference"]
assert (breadth_live["above50"], breadth_live["above200"],
        breadth_live["adRatio"]) == (58.28, 57.28, 0.79)
assert data["MARKET_INTERNALS"]["breadth"]["adDifference"] == -204
# Analyst: dict keyed by ticker; patch-level dedup (same rule as Dec 4/7/8)
def norm_action(a):
    a = a.lower().replace("\u2014", "-").replace("\u2013", "-") \
        .replace("\u2192", ">").replace("$", "")
    a = a.replace("maintained", "maintain").replace("maintains", "maintain")
    a = a.replace(">", " > ")
    return re.sub(r"[^a-z0-9>]+", " ", a).strip()
stored_keys = {(t, it["date"], it["firm"], norm_action(it["action"]))
               for t, items in data["ANALYST_REVISIONS"].items()
               for it in items}
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values()) == 1764
new_items, dropped = [], []
for t, items in analyst["new"].items():
    for it in items:
        k = (t, it["date"], it["firm"], norm_action(it["action"]))
        if k in stored_keys:
            dropped.append((t, it))
        else:
            new_items.append({"ticker": t, **it})
            stored_keys.add(k)
assert len(new_items) + len(dropped) == analyst["totalNew"], \
    (len(new_items), len(dropped), analyst["totalNew"])
assert all(it["date"] <= "2026-12-09" for it in new_items)
notes.append(f"validation ok: IV 62 fresh / SQ carried, FedWatch 8 meetings "
             f"fresh (Dec 9 hike 100.0%, 94.6% to 400-425), macro 43 sorted "
             f"Dec 9..Jan 8, analyst +{len(new_items)} net "
             f"({len(dropped)} patch-level dups dropped, total "
             f"{1764 + len(new_items)}), screen 61 results / 13 ranked, "
             f"history 74 Dec 8 bars + SQ missing, SMI kept 999.23 "
             f"(verified exactly from SPY 1m), breadth A/D 0.79/-205 "
             f"(restated from close-refresh -204)")

# ---------- IV_DATA ----------
iv = {t: {"iv30": v["iv30"], "rank": v["rank"], "percentile": v["percentile"]}
      for t, v in ivd["iv"].items()}
assert len(iv) == 63
diverged = []
for t in ("LLY", "STX", "AAPL", "SMCI", "JNJ", "WDC", "CRM", "MS",
          "BRK-B", "HOOD", "TLT"):
    old = data["IV_DATA"][t]["percentile"]
    new = iv[t]["percentile"]
    diverged.append(f"{t} {old}->{new}")
iv_source = ivd["ivSourceNote"] + (
    " 11 tickers' page-shown IV percentile diverged >=10 pts from carried "
    "last-good and were refreshed as shown \u2014 " + ", ".join(diverged) +
    ". STX IV rank collapsed 137.73->44.38, verified genuine (page prose: "
    "IV rank 41, 30-day IV 81.7%). No ticker rank >100 (max ORCL 94.23). "
    f"Earnings names hot into prints (ORCL IV {iv['ORCL']['iv30']}, MU "
    f"{iv['MU']['iv30']}, ADBE {iv['ADBE']['iv30']}, AVGO "
    f"{iv['AVGO']['iv30']}, NVDA {iv['NVDA']['iv30']}).")

# ---------- expected moves (optioncharts expiry-table Expected Move column) ----------
EXP_MOVES = {"ADBE": (9.33, "2026-12-11", 2),
             "AVGO": (10.30, "2026-12-11", 2),
             "COST": (3.34, "2026-12-11", 2),
             "ORCL": (16.55, "2026-12-18", 9),
             "MU": (14.28, "2026-12-18", 9)}
for t, (mv, expiry, dte) in EXP_MOVES.items():
    assert ivd["expectedMoves"][t] == mv, t
exp_moves_new = {t: mv for t, (mv, _, _) in EXP_MOVES.items()}
earn = []
for e in em["earnings"]:
    e = dict(e)
    mv, expiry, dte = EXP_MOVES[e["ticker"]]
    e["expected_move"] = mv
    e["move_as_of"] = "Dec 9, 2026"
    e["move_method"] = (
        f"optioncharts {expiry} expiry-table Expected Move "
        f"(straddle-implied; DTE {dte} from Dec 9). NOTE: the expiry-table "
        f"% drifts intraday with the live underlying.")
    e["move_method_zh"] = "\u671f\u6743\u5230\u671f\u65e5\u9690\u542b\u9884\u671f\u6ce2\u52a8\uff08\u5230\u671f\u65e5\u671f\u6743\u7ec4\u5408\u9690\u542b\u6ce2\u52a8\uff09"
    e["as_of"] = "2026-12-09"
    earn.append(e)
assert [(e["date"], e["ticker"]) for e in earn] == [
    ("2026-12-09", "ADBE"), ("2026-12-09", "AVGO"),
    ("2026-12-10", "COST"), ("2026-12-14", "ORCL"),
    ("2026-12-17", "MU")]
notes.append("expected moves from optioncharts expiry tables: " +
             str(exp_moves_new))

# ---------- SCREEN_SNAPSHOT ----------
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
    "updated": "Dec 9, 2026 7:28 AM ET",
    "scanTime": "2026-12-09 ~7:28 AM (premarket)",
    "resultCount": 61,
    "resultTime": "2026-12-09 ~7:28 AM (premarket)",
    "source": "Finviz screener (live browser) + optioncharts.io",
    "optionsAsOf": "Dec 8, 2026 (optioncharts.io)",
    "note": ("Fetched Wed Dec 9, 2026 7:28 AM ET. " + screen["notes"] +
             " Finviz price column stale/wrong again (AAPL 277.06 vs Yahoo "
             "Dec 8 close 354.05; NVDA 182.80 vs 129.86; BLDR/BSX pre-split "
             "~2x Yahoo closes after 2-for-1 splits) - ranked prices are "
             "verified Yahoo Dec 8 closes; ticker list used. Excluded: " +
             excluded + "."),
    "potential": potential,
    "volumes": volumes,
}
notes.append("SCREEN_SNAPSHOT fresh: 61 results, 13 ranked (AAPL 82 top, "
             "IBM 77, CRWD 75, PLTR 73, MOD 71); volumes rebuilt ranked-only")

# ---------- HISTORY (Dec 8 bars for all HISTORY tickers) ----------
history = {t: list(bars) for t, bars in data["HISTORY"].items()}
appended = 0
for t, bar in yahoo["bars"].items():
    if t not in history:
        continue
    nb = {"d": "2026-12-08", "o": bar["o"], "h": bar["h"], "l": bar["l"],
          "c": bar["c"], "v": bar["v"]}
    existing = {b["d"] for b in history[t]}
    if nb["d"] not in existing:
        history[t] = sorted(history[t] + [nb], key=lambda b: b["d"])
        appended += 1
assert appended == 74, appended
notes.append(f"HISTORY appended {appended} Dec 8 bars (74 HISTORY tickers "
             "ex SQ; includes 12 earnings-calendar names - their Nov 23-"
             "Dec 4 gap is topped up by enrich-calendar-stocks.py); "
             "missing: SQ (Yahoo 404, no rename)")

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
assert mi["fearGreed"]["value"] == 31 and mi["fearGreed"]["label"] == "Fear"
mi["vixTerm"] = {
    "spot": vx["spot"], "spotPrev": vx["spotPrev"],
    "spotChange": vx["spotChange"], "spotChangePct": vx["spotChangePct"],
    "threeMonth": vx["threeMonth"],
    "threeMonthPrev": vx["threeMonthPrev"],
    "threeMonthChangePct": vx["threeMonthChangePct"],
    "threeMonthChange": vx.get("threeMonthChange"),
    "ratio": vx["ratio"], "state": vx["state"], "asof": vx["asof"],
    "note": ("VERIFIED fresh Dec 8 closes via Yahoo chart JSON Dec 9 "
             "~7:30 AM ET - identical to stored close-refresh values, no "
             "change. 22.82/21.83 = 1.05 contango; spot VIX -6.15% on Dec 8 "
             "as SPY rose 0.45% (721.14 -> 724.36). CAUTION: Yahoo ^VIX "
             "series again carries a phantom bar dated Nov 26 (26.80) "
             "though Nov 26 was Thanksgiving (market closed) - NOT used; "
             "move is vs Dec 7 close 23.26. ^VXV still returns no Yahoo "
             "chart data (known since Oct 1)."),
}
assert mi["vixTerm"]["spot"] == 21.83 and mi["vixTerm"]["threeMonth"] == 22.82
assert mi["vixTerm"]["ratio"] == 1.05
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
        mi["putCall"]["total"]) == (0.61, 1.11, 0.92)
# Breadth: live Barchart browser read Dec 9 7:30-7:32 AM ET (evening
# restatement vs the Dec 8 close-refresh snapshot). above50/above200/A-D
# ratio are UNCHANGED from the close-refresh values (58.28/57.28/0.79) -
# only $ADDN and the highs/lows counts restated.
br = mi["breadth"]
br["above50"] = breadth_live["above50"]
br["above50Prev"] = breadth_live["above50Prev"]
br["above50AsOf"] = ("Dec 8, 2026 close (barchart $S5FI, live browser Dec 9 "
    "~7:30 AM ET; Quote Overview Wed Dec 9, 2026, timestamp 21:49 ET - "
    "last price is the Dec 8 close; prev close 60.87 matches stored "
    "Dec 7 value - no restatement. Day Low 57.08, Open/Day High 62.87; "
    "5-day change -5.73, -8.95%.)")
br["above200"] = breadth_live["above200"]
br["above200Prev"] = breadth_live["above200Prev"]
br["above200AsOf"] = ("Dec 8, 2026 close (barchart $S5TH, live browser Dec 9 "
    "~7:30 AM ET; Quote Overview Wed Dec 9, 2026, timestamp 21:49 ET - "
    "last price is the Dec 8 close; prev close 58.08 matches stored "
    "Dec 7 value - no restatement. Open 59.08, Day Low 54.89, Day High "
    "59.08; 5-day change -3.55, -5.84%.)")
br["advanceDeclineRatio"] = breadth_live["adRatio"]
br["adDifference"] = breadth_live["adDifference"]
br["advanceDeclineAsOf"] = ("Dec 8, 2026 close (barchart $ADRN/$ADDN/$ADVN/"
    "$DECN quote pages, live browser Dec 9 ~7:30-7:32 AM ET; $ADRN 0.79, "
    "prev close prints 0.79 (stored Dec 7 0.33 - flagged, not "
    "substituted); $ADDN -205, prev close -895 matches stored Dec 7 "
    "value; advancing 804, declining 1009, 804-1009 = -205 exact. "
    "Evening restatement vs the Dec 8 close-refresh snapshot: $ADDN "
    "-204 -> -205. The $ADVN/$DECN counts now agree with $ADDN, "
    "resolving the close refresh's Momentum-page conflict (870/955, "
    "-85).)")
br["newHighs"] = breadth_live["newHighs"]
br["newLows"] = breadth_live["newLows"]
br["nasdaqHighs"] = breadth_live["nasdaqHighs"]
br["nasdaqLows"] = breadth_live["nasdaqLows"]
br["highLowAsOf"] = ("Dec 8, 2026 (barchart highs-lows Summary tab, live "
    "browser Dec 9 ~7:32 AM ET, Last Updated 12/08/2026 19:42 ET; 52-week "
    "row: Overall 59/370, NYSE 21/118, Nasdaq 36/232, Arca 2/20. Evening "
    "restatement vs the Dec 8 close-refresh snapshot: overall highs "
    "82->59, lows 439->370; Nasdaq 59/301 -> 36/232.)")
br["note"] = ("Breadth weakened further on a +0.45% SPY day: A/D "
    "0.79/-205 (vs 0.33/-895 Dec 7), above-50-day down 2.59 pts to 58.28, "
    "above-200-day down 0.80 pts to 57.28. New 52-week lows rose to 370 "
    "overall (vs 307 Dec 7) while highs fell to 59 (vs 88).")
# Flows: FRESH Dec 8 session (ETF Action). QQQ value is null - not
# reported today, never invented (renderer is null-safe: label shown).
mi["flows"] = internals["flows"]
mi["flowsAsOf"] = internals["flowsAsOf"]
assert [f["ticker"] for f in mi["flows"]] == ["SPY", "QQQ", "IWM"]
assert mi["flows"][1]["value"] is None
# AAII: carried week ending Dec 2 - re-verified live Dec 9; replace whole
# block from the collector file (asof/latest/history/note/url).
mi["aaii"] = internals["aaii"]
assert mi["aaii"]["latest"] == {"bullish": 42.7, "neutral": 22.6,
                                "bearish": 34.7}
# FedWatch: FRESH live CME read Dec 9 06:20 CT.
mi["fedWatch"] = {
    "asof": ("Dec 9, 2026 06:20 CT (CME FedWatch tool page, live browser "
             "read ~7:33 AM ET)"),
    "context": ("Current target rate 375-400. Dec 9 hike 100.0% (94.6% to "
                "400-425, 5.4% 50bp tail to 425-450). Jan 27 second hike "
                "68.4% (64.8% to 425-450 + 3.6% to 450-475)."),
    "effr": internals["effr"]["value"],
    "effrAsOf": ("FRED DFF Dec 7, 2026 (3.89%); Dec 8 value not yet "
                 "published. EFFR not shown on the FedWatch tool page."),
    "meetings": fedwatch["meetings"],
}
assert mi["fedWatch"]["effr"] == 3.89
# SMI: already ends at Dec 8 (999.23) - set by the Dec 8 close refresh and
# independently verified exactly by the history collector. Unchanged.
notes.append("internals: F&G 31 Fear (Dec 8 close, CSV fallback - CNN JSON "
             "418-blocked; CSV restated Dec 7 row 31.97->31.29), VIX "
             "21.83/22.82 ratio 1.05 CONTANGO (unchanged, verified), P/C eq "
             "0.61 idx 1.11 total 0.92 (Dec 8 finals), AAII carried week "
             "ending Dec 2: 42.7/22.6/34.7 (re-verified live Dec 9; next "
             "week publishes Dec 10), flows FRESH Dec 8 session (SPY "
             "-$1.97B / IWM -$0.68B; QQQ not reported today, null), "
             "breadth Dec 8 finals live Barchart (S5FI 58.28 / S5TH 57.28, "
             "A/D 0.79/-205, 52wk 59/370 - evening restatement), SMI kept "
             "999.23, FedWatch FRESH live CME Dec 9 hike 100.0% (94.6% to "
             "400-425) / Jan 27 2nd hike 68.4%, EFFR 3.89 (FRED DFF Dec 7)")

# ---------- SECTOR_BREADTH (Yahoo Dec 8 finals; collector change is a
# decimal ratio, stored change is in percent) ----------
sector_breadth = []
for s in yahoo["sectorBreadth"]:
    st = {x["etf"]: x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({
        "etf": s["etf"], "name": st["name"], "nameZh": st["nameZh"],
        "change": round(s["change"] * 100, 2), "close": s["close"],
        "previous": s["previous"], "url": st["url"],
    })
sector_breadth.sort(key=lambda s: s["change"], reverse=True)
notes.append("sectorBreadth (Dec 8 finals, Yahoo daily closes): " +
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
            "note": it.get("note", ""), "source": it["source"]}
    analyst_revs.setdefault(it["ticker"], []).insert(0, item)
total_analyst = sum(len(v) for v in analyst_revs.values())
assert total_analyst == 1764 + len(new_items), total_analyst
notes.append(f"analyst +{len(new_items)} net ({len(dropped)} patch-level "
             f"dups dropped; total {total_analyst}). Notable: UBER Arete "
             f"downgrade to Sell Dec 9, COIN PT cuts Dec 8, ORCL "
             f"post-earnings PT cuts Dec 9, MU Stifel PT $1,500->$1,000 "
             f"Dec 8, LLY PT raises Dec 8, NVDA Citi PT cut Dec 8")

# ---------- ASOF (read-modify-write) ----------
asof = dict(data["ASOF"])
asof["sectorBreadth"] = RUN_STAMP
asof["macro"] = RUN_STAMP
asof["expectedMoves"] = RUN_STAMP

# ---------- I18N_OVERRIDES (read-modify-write whole object) ----------
i18n = json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"] = (
    "13 ranked setups from the December 9 Finviz screen, with verified "
    "front-month options activity.")
i18n["zh"]["tradesDesc"] = (
    "\u6839\u636e 12 \u6708 9 \u65e5\u7684 Finviz \u7b5b\u9009\uff0c\u5217\u51fa13\u4e2a\u5df2\u9a8c\u8bc1\u8fd1\u6708\u671f\u6743\u6d3b\u8dc3\u5ea6\u7684\u6392\u5e8f\u673a\u4f1a\u3002")
i18n["en"]["ivAsOf"] = (
    "Updated Dec 9, 2026 \u00b7 optioncharts.io 30-day IV readings "
    "(62 of 63 refreshed; 1 carried last-good); stale source pages are "
    "flagged in ticker detail")
i18n["zh"]["ivAsOf"] = (
    "\u66f4\u65b0\u4e8e 12 \u6708 9 \u65e5 \u00b7 optioncharts.io \u9690\u542b\u6ce2\u52a8\u7387\u6570\u636e\uff0863 \u4e2a\u6807\u7684\u4e2d 62 \u4e2a"
    "\u5df2\u5237\u65b0\uff0c1 \u4e2a\u6cbf\u7528\u4e0a\u6b21\u6709\u6548\u503c\uff09")
i18n["en"]["calendarDesc"] = f"Macro calendar refreshed {RUN_STAMP}"
i18n["zh"]["calendarDesc"] = f"\u5b8f\u89c2\u65e5\u5386\u5df2\u4e8e {RUN_STAMP} \u66f4\u65b0"
i18n["en"]["sevenDayWindow"] = "Next 7 days: Dec 9 \u2013 Dec 15, 2026"
i18n["zh"]["sevenDayWindow"] = "\u672a\u67657\u5929\uff1a2026\u5e7412\u67089\u65e5 \u2013 12\u670815\u65e5"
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
