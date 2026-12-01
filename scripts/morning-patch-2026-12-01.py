#!/usr/bin/env python3
"""Morning-refresh patch builder for StockSite data.json (Tue 2026-12-01).

Collectors (all verified by the parent run):
- Finviz screen: LIVE browser fetch 7:28-7:30 AM ET, 73 results (total
  drifted 74 -> 73 during read, one ticker left the screen). Ranked 15
  setups, scored on the last completed regular session (Mon Nov 30, full
  session; Fri Nov 27 half-day, Thu Nov 26 Thanksgiving closed).
  Prices/change are Nov 30 regular-session closes (Yahoo chart JSON),
  NOT premarket prints. relVolume = Nov 30 vol / mean of prior 4
  sessions. Distance from 52w high from the Nov 30 CLOSE vs Yahoo 52w
  high (note: several screen members sit >10% below Yahoo's 52w high,
  e.g. TSLA -17.06% — same Finviz/Yahoo basis gap as Nov 30, when TSLA
  scored -19.81%; membership comes from Finviz, distance from Yahoo).
  Option volumes are total Nov 30 contracts from optioncharts.io;
  front month Dec 18, 2026. MRNA VERIFIED REAL (not a glitch): Yahoo
  Nov 30 close $243.80, +6.63%, 37.2M shares. Thin-print artifacts
  excluded: GGB (+1.89% on 1 share), TKO/SPHR/OMF/WDFC/CSW/TEL/VSXY/
  MOH premarket prints on <100 shares (VSXY judged on its real Nov 30
  session +9.39% / 2.3M shares, demoted to last: score 70, no verified
  catalyst). Session-down names not ranked: AAPL/COIN/IBM/BKNG/CHTR
  (down Nov 30, up only in thin premarket). PTGX excluded on thin chain
  (front OI 98). All 15 catalysts headline-verified.
- History: Yahoo daily chart, Nov 30 bars, 62 watchlist tickers (SQ
  missing: Yahoo 404, Block renamed SQ -> XYZ; NO rename). SNDK clean
  again (C 89.83 corroborated by stockanalysis.com). Sector ETFs 5/10
  green (XLC +1.66% top, XLP -1.59% worst). ^VIX 21.96 / ^VIX3M 22.63,
  ratio 1.03 contango. SMI: stored Nov 30 value 999.78 VERIFIED EXACTLY
  by the history collector from SPY 1m (first-30-min -0.0738%,
  last-hour -0.0750%); kept unchanged.
- Internals: F&G 29 Fear (Nov 30 close; CNN official JSON 418-blocked
  again — stored value is the verified Nov 30 ~5:06 PM ET live print,
  corroborated by fallback CSV 28.83). VIX 21.96/22.63 ratio 1.03
  CONTANGO (calm). Put/call Nov 30 finals eq 0.57 idx 1.06 total 0.89
  (YCharts live). Breadth = stored Nov 30 live-browser closes (above50
  62.22 / above200 57.65, A/D 0.66 / -362, NYSE highs/lows 29/18,
  Nasdaq 47/105), verified fresh by the internals collector (Barchart
  text fetch still unusable). AAII CARRIED (no new week; latest week
  ending Nov 25: 37.1/17.5/45.4; next week ends Dec 2, published Dec 3).
  Flows CARRIED Nov 27 session (SPY +$1.51B / QQQ +$1.08B / IWM
  -$0.35B) — Nov 30 report not posted yet (ETFIQ 404, ETF Action
  Cloudflare-blocked, etf.com still Nov 27); close refresh should pick
  it up. FedWatch FRESH live CME read Dec 1 06:15 CT: Dec 9 hike 100.0%
  (94.6% to 400-425, 5.4% 50bp tail), Jan 27 2nd hike 68.4%; 8 meetings
  through Nov 17, 2027; EFFR carried 3.88 (not shown on page).
  Macro: 38 events, Dec 1..Dec 31; 2 added (Dec 31 claims, Dec Chicago
  PMI); none dropped.
- IV: optioncharts.io, 59 of 63 refreshed. Carried: LRCX (429 rate
  limit), QQQ + SPY (text fetch returns expiry list only, no IV block
  — parent re-verified SPY page directly), SQ (stale Sahakol page).
  Broad IV fade continued on Nov 30 (NVDA IV 65.10 -> 57.38, rank
  71.97 -> 56.72; TSM 51.48 -> 45.35; MRVL 88.68 -> 79.48; MU 82.32 ->
  76.21). Earnings names rose into prints (ADBE 54.11 -> 58.41, rank
  75.2 -> 85.44; COST 24.95 -> 26.28). Percentile swings stored as
  read (TSLA 94.82 -> 56.57, SMCI 76.89 -> 42.23, UBER 34.66 -> 13.15).
- Expected moves: METHOD CHANGE this run — optioncharts expiry-table
  implied moves (each expiry's own IV x sqrt(DTE/365)) instead of the
  30-day-IV formula fallback used Nov 30, because the collectors could
  read the expiry tables this run. The formula badly understates
  this-week earnings (CRM 5.00% vs expiry-table 9.76% on Dec 4 weekly
  IV 124.11%). Stored: MRVL 10.34, CRM 9.76, SNOW 13.04, ADBE 10.53,
  AVGO 10.32, COST 4.37, ORCL 15.65, MU 14.76.
- Analyst: 127 new items (29 dated Nov 30-Dec 1 + 98 gap-fills Nov 2-29
  via stockanalysis.com cross-check). Total 1372. BRK-B unchecked
  (ratings page 404s on brk-b slug). BE Bernstein Hold $306 vs stored
  Buy $282->$306 conflicting label flagged, no change made.
"""
import json
import math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path.home() / "workspace" / "StockSite"
HID = Path.home() / "workspace/goals/stock-watchlist-website/hidden_files"
data = json.loads((REPO / "data.json").read_text())
internals = json.loads((HID / "internals_2026-12-01.json").read_text())
fedwatch = json.loads((HID / "fedwatch_2026-12-01.json").read_text())
iva = json.loads((HID / "iv_part_a_2026-12-01.json").read_text())
ivb = json.loads((HID / "iv_part_b_2026-12-01.json").read_text())
analyst = json.loads((HID / "analyst_2026-12-01.json").read_text())
earnings = json.loads((HID / "earnings_2026-12-01.json").read_text())
yahoo = json.loads((HID / "history_2026-12-01.json").read_text())
screen = json.loads((HID / "screen_2026-12-01.json").read_text())

RUN_STAMP = datetime.now(ZoneInfo("America/New_York")).strftime(
    "%b %-d, %Y %-I:%M %p ET").replace("  ", " ")
notes = [f"RUN_STAMP {RUN_STAMP}"]

# ---------- validation ----------
assert yahoo["date"] == "2026-11-30"
assert len(yahoo["bars"]) == 62, len(yahoo["bars"])
assert yahoo["missing"] == ["SQ"]
assert set(yahoo["bars"]) == {s["ticker"] for s in data["STOCKS"]} - {"SQ"}
iv_merged_raw = {}
for part in (iva["iv"], ivb["iv"]):
    for t, v in part.items():
        assert t not in iv_merged_raw, t
        iv_merged_raw[t] = v
assert set(iv_merged_raw) == {s["ticker"] for s in data["STOCKS"]}
fresh = [t for t, v in iv_merged_raw.items() if v["status"] == "fresh"]
assert len(fresh) == 59, len(fresh)
assert {t for t, v in iv_merged_raw.items()
        if v["status"] == "carried"} == {"LRCX", "QQQ", "SPY", "SQ"}
for t in ("LRCX", "QQQ", "SPY", "SQ"):
    assert (iv_merged_raw[t]["iv"], iv_merged_raw[t]["rank"],
            iv_merged_raw[t]["percentile"]) == (
        data["IV_DATA"][t]["iv30"], data["IV_DATA"][t]["rank"],
        data["IV_DATA"][t]["percentile"]), t
for t, v in iv_merged_raw.items():
    if v["status"] == "fresh":
        assert 0 < v["iv"] < 300 and 0 <= v["rank"] <= 100, (t, v)
assert len(fedwatch["meetings"]) == 8
for m in fedwatch["meetings"]:
    assert abs(sum(o["pct"] for o in m["outcomes"]) - 100.0) < 0.5, m["decision"]
assert [m["decision"] for m in fedwatch["meetings"]] == \
    [m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
assert set(fedwatch.keys()) == {"asof", "context", "effr", "effrAsOf", "meetings"}
assert fedwatch["effr"] == 3.88
macro = internals["macroEvents"]
assert len(macro) == 38, len(macro)
assert all(e["date"] >= "2026-12-01" for e in macro)
assert [e["date"] for e in macro] == sorted(e["date"] for e in macro)
for e in macro:
    assert set(e.keys()) == {"category", "categoryZh", "date", "impact",
                             "impactZh", "time", "title", "titleZh"}, e
assert analyst["totalNew"] == 127 and len(analyst["newItems"]) == 127
stored_keys = {(t, it["date"], it["firm"])
               for t, items in data["ANALYST_REVISIONS"].items()
               for it in items}
new_keys = set()
for it in analyst["newItems"]:
    k = (it["ticker"], it["date"], it["firm"])
    assert k not in stored_keys, it
    assert k not in new_keys, it
    new_keys.add(k)
    assert it["date"] <= "2026-12-01", it
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values()) == 1245
assert screen["resultCount"] == 73
assert len(screen["potential"]) == 15
for p in screen["potential"]:
    c = p["components"]
    assert c["relativeVolume"] + c["distanceFromHigh"] + c["optionLiquidity"] \
        + c["catalyst"] + c["trendStructure"] == p["score"], p["ticker"]
    assert p["catalyst"] and p["name"] and p["relVolume"] is not None
    assert p["frontMonthVol"] is not None and p["frontMonthOI"] is not None
    assert p["ticker"] in screen["marketCaps"], p["ticker"]
assert [(e["date"], e["ticker"], e["session"]) for e in earnings["entries"]] == \
    [(e["date"], e["ticker"], e["session"]) for e in data["EARNINGS_DATES"]]
# SMI already extended to Nov 30 (999.78) by the Nov 30 close refresh and
# independently verified exactly by the history collector from SPY 1m.
assert data["MARKET_INTERNALS"]["smi"]["latest"] == 999.78
assert data["MARKET_INTERNALS"]["smi"]["series"][-1] == {
    "date": "Nov 30", "value": 999.78}
# Breadth in the internals file must equal the stored Nov 30 closes.
for k in ("above50", "above200", "advanceDeclineRatio", "adDifference"):
    assert internals["breadth"][k] == data["MARKET_INTERNALS"]["breadth"][k], k
# Sector breadth must agree with the history collector's Yahoo closes.
for s in internals["sectorBreadth"]:
    h = yahoo["sector_etfs"][s["etf"]]
    assert abs(s["change"] - h["changePct"]) < 0.02, s["etf"]
    assert abs(s["close"] - h["close"]) < 0.02, s["etf"]
notes.append("validation ok: IV 59 fresh / LRCX+QQQ+SPY+SQ carried, FedWatch 8 "
             "meetings fresh (Dec 9 hike 100.0%), macro 38 sorted "
             "Dec 1..Dec 31, analyst +127 (total 1372), screen 73 results "
             "/ 15 ranked, history 62 Nov 30 bars + SQ missing, SMI kept "
             "999.78 (verified exactly from SPY 1m), breadth = stored "
             "Nov 30 closes")

# ---------- IV_DATA (normalized to stored {iv30, rank, percentile}) ----------
iv = {}
for t, v in iv_merged_raw.items():
    if v["status"] == "fresh":
        iv[t] = {"iv30": v["iv"], "rank": v["rank"],
                 "percentile": v["percentile"]}
    else:
        iv[t] = dict(data["IV_DATA"][t])  # LRCX + QQQ + SPY + SQ carried
assert len(iv) == 63

iv_source = (
    "Dec 1, 2026 · 59 of 63 refreshed from optioncharts.io (live overview "
    "pages, Nov 30 close data; 30-day IV, IV rank AND IV percentile all "
    "refreshed from the IV block); 4 carried last-good: LRCX (fetch hit a "
    "429 rate limit), QQQ and SPY (text fetch returns the expiry list "
    "only, no IV block — parent re-verified the SPY page directly), SQ "
    "(optioncharts returns the stale Sahakol page, no IV block; Block now "
    "XYZ there, not applied pending the ticker-rename decision). Broad IV "
    "fade continued across most names on Nov 30 (NVDA IV 65.10 → 57.38, "
    "rank 71.97 → 56.72; TSM 51.48 → 45.35; MRVL 88.68 → 79.48; MU 82.32 "
    "→ 76.21). Earnings names rose into prints (ADBE 54.11 → 58.41, rank "
    "75.2 → 85.44; COST 24.95 → 26.28). UBER percentile unstable again "
    "(34.66 → 13.15) — optioncharts percentiles look unstable for this "
    "name; stored as read. FAQ text on most pages quotes a different, "
    "higher IV rank than the structured IV block; IV-block values used "
    "throughout.")

# ---------- expected moves (expiry-table implied moves this run) ----------
# Part A carries expiryTableMove in the file; Part B's values are in its
# file notes string ("MRVL Dec 4 +/-10.34%, SNOW Dec 4 +/-13.04%, ORCL
# Dec 18 +/-15.65%, MU Dec 18 +/-14.76%"). Assert both sources agree.
EXP_MOVES = {"MRVL": (10.34, "2026-12-04", 3),
             "CRM": (9.76, "2026-12-04", 3),
             "SNOW": (13.04, "2026-12-04", 3),
             "ADBE": (10.53, "2026-12-11", 10),
             "AVGO": (10.32, "2026-12-11", 10),
             "COST": (4.37, "2026-12-11", 10),
             "ORCL": (15.65, "2026-12-18", 17),
             "MU": (14.76, "2026-12-18", 17)}
for t, (mv, expiry, dte) in EXP_MOVES.items():
    coll = (iva["expectedMoves"].get(t) or ivb["expectedMoves"].get(t))
    assert coll is not None, t
    assert coll["expiry"] == expiry and coll["dte"] == dte, t
    if t in iva["expectedMoves"]:
        assert iva["expectedMoves"][t]["expiryTableMove"] == mv, t
    else:
        assert f"{t} Dec {expiry[8:]} +/-{mv}%" in " ".join(ivb["notes"]) or \
            f"{t} Dec {int(expiry[8:])} +/-{mv}%" in " ".join(ivb["notes"]), t
exp_moves_new = {t: mv for t, (mv, _, _) in EXP_MOVES.items()}
earn = []
for e in data["EARNINGS_DATES"]:
    e = dict(e)
    assert e["date"] >= "2026-12-01", e  # nothing past-date in the strip
    mv, expiry, dte = EXP_MOVES[e["ticker"]]
    exp_moves_new[e["ticker"]] = mv
    e["expected_move"] = mv
    e["move_as_of"] = "Dec 1, 2026"
    e["move_method"] = (
        f"optioncharts {expiry} expiry-table implied move (expiry IV × "
        f"√(DTE/365), DTE {dte} from Dec 1); 30-day-IV formula would "
        f"understate this-week earnings (CRM 5.00% vs 9.76% on Dec 4 "
        f"weekly IV 124.11%)")
    e["move_method_zh"] = "期权到期日隐含预期波动（到期日隐含波动率×√(DTE/365)）"
    earn.append(e)
assert [(e["date"], e["ticker"]) for e in earn] == [
    ("2026-12-01", "MRVL"), ("2026-12-02", "CRM"),
    ("2026-12-02", "SNOW"), ("2026-12-09", "ADBE"),
    ("2026-12-09", "AVGO"), ("2026-12-10", "COST"),
    ("2026-12-14", "ORCL"), ("2026-12-17", "MU")]
notes.append("expected moves from optioncharts expiry tables: " +
             str(exp_moves_new))

# ---------- SCREEN_SNAPSHOT (fresh live-browser screen, renderer schema) ----------
def liquidity_label(opt_vol, opt_oi):
    # Badge rule as stated on the site: High OI >= 50K and V/OI >= 15%;
    # Medium OI >= 10K and V/OI >= 8%; else Thin. Applied to TOTAL
    # option volume / total OI (the V/OI the card displays).
    if opt_oi is None or opt_vol is None or opt_oi == 0:
        return "Thin"
    ratio = opt_vol / opt_oi
    if opt_oi >= 50000 and ratio >= 0.15:
        return "High"
    if opt_oi >= 10000 and ratio >= 0.08:
        return "Medium"
    return "Thin"


potential = []
volumes = {}
for p in screen["potential"]:
    c = p["components"]
    comps = {"relativeVolume": c["relativeVolume"],
             "distanceFromHigh": c["distanceFromHigh"],
             "optionLiquidity": c["optionLiquidity"],
             "catalyst": c["catalyst"],
             "trendStructure": c["trendStructure"],
             # short keys actually read by app.js normalizePotentialRow
             "relVol": c["relativeVolume"],
             "distHigh": c["distanceFromHigh"],
             "optLiq": c["optionLiquidity"],
             "trend": c["trendStructure"]}
    entry = {
        "ticker": p["ticker"],
        "company": p["name"],
        "industry": "",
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
        "nearHighPct": p["distanceFromHigh"],
        "optionVolume": p["optionVolume"],
        "optionOI": p["optionOI"],
        "frontMonthVol": p["frontMonthVol"],
        "frontMonthOI": p["frontMonthOI"],
        "marketCap": p["marketCap"],
        "trendLabel": "Above all SMAs",
        "optionExpiry": "Dec 18, 2026",
        "liquidity": liquidity_label(p["optionVolume"], p["optionOI"]),
        "catalyst": p["catalyst"],
        "why": p["why"],
        "note": p["note"],
        "setup": p["catalyst"],
        "optionsSource": "https://optioncharts.io/options/" + p["ticker"],
    }
    potential.append(entry)
    volumes[p["ticker"]] = p["optionVolume"]

screen_snapshot = {
    "updated": screen.get("updated", "Dec 1, 2026 7:29 AM ET"),
    "scanTime": "2026-12-01 ~7:29 AM (premarket)",
    "resultCount": 73,
    "resultTime": "2026-12-01 ~7:29 AM (premarket)",
    "source": "https://finviz.com/screener?v=211&f=cap_midover,sh_opt_option,"
              "ta_change_u,ta_highlow52w_b10h,ta_sma20_pa,ta_sma200_pa,"
              "ta_sma50_pa&ft=3",
    "optionsAsOf": "Nov 30, 2026 (optioncharts.io)",
    "note": ("Fetched Tue Dec 1, 2026 7:28-7:30 AM ET. Finviz v=111 Overview "
             "via live browser: 73 results at last read (total drifted "
             "74 -> 73 during the read, one ticker left the screen — a "
             "premarket snapshot, not a settled close-based screen). "
             "Prices/change are Nov 30 regular-session closes (Yahoo "
             "chart JSON), NOT premarket prints; relVolume is Nov 30 "
             "volume / mean of the prior 4 sessions. Distance from "
             "52-week high is computed from the Nov 30 CLOSE vs the Yahoo "
             "52w high. Option volumes are total Nov 30 contracts traded "
             "from optioncharts.io overview pages; front month Dec 18, "
             "2026. Thin-print artifacts excluded: GGB (+1.89% on 1 "
             "share), TKO/SPHR/OMF/WDFC/CSW/TEL/MOH premarket prints on "
             "<100 shares. Session-down names not ranked (AAPL/COIN/IBM/"
             "BKNG/CHTR down Nov 30, up only in thin premarket). PTGX "
             "excluded on a thin chain (front-month OI 98). MRNA verified "
             "real, not a Finviz glitch: Yahoo Nov 30 close $243.80, "
             "+6.63%, 37.2M shares. All 15 catalysts verified via headline "
             "search. MRNA tops (83): MSCI World inclusion at the Nov 30 "
             "close + Ebola trial start + intismeran BLA filing due by "
             "year-end. TSLA 80 (WSJ Tesla-SpaceX merger nearing, CLSA "
             "upgrade to Buy $520), BMY 79 (Jefferies PT $79), BE 77 "
             "(SpaceX permit lists ~4.3 GW Bloom fuel cells at Starbase; "
             "UBS Buy $350), VSAT 76 (Barclays OW, PT $49->$100). VSXY "
             "70 placed last on purpose: no verified catalyst for its "
             "+9.39% session."),
    "potential": potential,
    "volumes": volumes,
}
notes.append("SCREEN_SNAPSHOT fresh: 73 results, 15 ranked (MRNA 83 top, "
             "TSLA 80, BMY 79, BE 77, VSAT 76); entries populate the full "
             "renderer schema")

# ---------- HISTORY (Nov 30 bars for HISTORY tickers only) ----------
history = {t: list(bars) for t, bars in data["HISTORY"].items()}
appended = 0
for t, bar in yahoo["bars"].items():
    if t not in history:
        continue
    nb = {"d": "2026-11-30", "o": bar["o"], "h": bar["h"], "l": bar["l"],
          "c": bar["c"], "v": bar["v"]}
    existing = {b["d"] for b in history[t]}
    if nb["d"] not in existing:
        history[t] = sorted(history[t] + [nb], key=lambda b: b["d"])
        appended += 1
notes.append(f"HISTORY appended {appended} Nov 30 bars (62 watchlist ex SQ; "
             "sector-ETF / ^VIX / ^VIX3M bars are not HISTORY keys — they "
             "feed sectorBreadth / vixTerm only); missing: SQ (Yahoo 404, "
             "no rename); 12 earnings-calendar names untouched "
             "(enrich-calendar-stocks.py tops them up); SNDK bar clean "
             "this run (no stockanalysis patch needed)")

# ---------- MARKET_INTERNALS (read-modify-write whole object) ----------
mi = json.loads(json.dumps(data["MARKET_INTERNALS"]))  # deep copy
mi["fearGreed"] = internals["fearGreed"]
mi["vixTerm"] = internals["vixTerm"]
mi["putCall"] = internals["putCall"]
mi["breadth"] = internals["breadth"]  # stored Nov 30 closes, verified fresh
mi["aaii"] = internals["aaii"]  # CARRIED week ending Nov 25
# Flows CARRIED Nov 27 session (stored): Nov 30 report not posted yet.
assert mi["flows"][0]["value"] == 1.51 and mi["flows"][1]["value"] == 1.08 \
    and mi["flows"][2]["value"] == -0.35
mi["fedWatch"] = {k: fedwatch[k] for k in
                  ("asof", "context", "effr", "effrAsOf", "meetings")}
# SMI: already ends at Nov 30 (999.78) — set by Nov 30 close refresh and
# independently verified exactly by the history collector. Unchanged.
assert mi["smi"]["latest"] == 999.78
notes.append("internals: F&G 29 Fear (Nov 30 close, verified live print — "
             "CNN JSON 418-blocked, CSV 28.83 corroborates), VIX 21.96/22.63 "
             "ratio 1.03 CONTANGO, P/C eq 0.57 idx 1.06 total 0.89 (Nov 30 "
             "finals), AAII carried 37.1/17.5/45.4 (week ending Nov 25), "
             "flows CARRIED Nov 27 (SPY +$1.51B / QQQ +$1.08B / IWM "
             "-$0.35B; Nov 30 report not posted), breadth stored Nov 30 "
             "closes (62.22/57.65), SMI kept 999.78, FedWatch FRESH live "
             "CME Dec 9 hike 100.0% (94.6% to 400-425) / Jan 27 2nd hike "
             "68.4%")

# ---------- SECTOR_BREADTH (Yahoo Nov 30 finals) ----------
sector_breadth = []
for s in internals["sectorBreadth"]:
    sector_breadth.append({
        "etf": s["etf"], "name": s["name"], "nameZh": s["nameZh"],
        "change": s["change"], "close": s["close"], "previous": s["previous"],
        "url": s.get("url", f"https://finnhub.io/?q=%22{s['etf']}%22"),
    })
notes.append("sectorBreadth (Nov 30 finals, Yahoo daily closes): " +
             str([(s["etf"], s["change"]) for s in sector_breadth]))

# ---------- EXPECTED_MOVES ----------
exp_moves = dict(data["EXPECTED_MOVES"])
for t, mv in exp_moves_new.items():
    exp_moves[t] = mv

# ---------- ANALYST_REVISIONS (prepend new, newest-first) ----------
analyst_revs = json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(analyst["newItems"]):
    item = {"date": it["date"], "firm": it["firm"], "action": it["action"],
            "note": it.get("note", ""), "source": it["source"]}
    analyst_revs.setdefault(it["ticker"], []).insert(0, item)
total_analyst = sum(len(v) for v in analyst_revs.values())
assert total_analyst == 1372, total_analyst
notes.append("analyst +127 (29 new Nov 30-Dec 1: TSLA CLSA upgrade Buy $520, "
             "META Scotiabank upgrade Buy $750, MRVL pre-earnings PT-cut "
             "cluster, PLTR Stifel/Bernstein initiations, DELL Truist Hold "
             "PT $505->$365, COST BTIG Buy $1,275; 98 gap-fills Nov 2-29); "
             f"total {total_analyst}; BRK-B unchecked (ratings page 404s)")

# ---------- ASOF (read-modify-write) ----------
asof = dict(data["ASOF"])
asof["sectorBreadth"] = RUN_STAMP
asof["macro"] = RUN_STAMP
asof["expectedMoves"] = RUN_STAMP

# ---------- I18N_OVERRIDES (read-modify-write whole object) ----------
i18n = json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"] = (
    "15 ranked setups from the December 1 Finviz screen, with verified "
    "front-month options activity.")
i18n["zh"]["tradesDesc"] = (
    "根据 12 月 1 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排序机会。")
i18n["en"]["ivAsOf"] = (
    "Updated Dec 1, 2026 · optioncharts.io 30-day IV readings "
    "(59 of 63 refreshed; 4 carried last-good); stale source pages are "
    "flagged in ticker detail")
i18n["zh"]["ivAsOf"] = (
    "更新于 12 月 1 日 · optioncharts.io 隐含波动率数据（63 个标的中 59 个"
    "已刷新，4 个沿用上次有效值）")
i18n["en"]["calendarDesc"] = f"Macro calendar refreshed {RUN_STAMP}"
i18n["zh"]["calendarDesc"] = f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"] = "Next 7 days: Dec 1 – Dec 7, 2026"
i18n["zh"]["sevenDayWindow"] = "未来7天：2026年12月1日 – 12月7日"
i18n["en"]["checked"] = f"Checked {RUN_STAMP}"
i18n["zh"]["checked"] = f"检查于 {RUN_STAMP}"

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
