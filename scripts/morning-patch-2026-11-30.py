#!/usr/bin/env python3
"""Morning-refresh patch builder for StockSite data.json (Mon 2026-11-30).

Collectors (all verified by the parent run):
- Finviz screen: LIVE browser fetch 7:28-7:41 AM ET, 88 results (last read
  total; delivered table held 86 rows, 2 churned/not captured; total drifted
  83 -> 88 across loads, membership churned). Ranked 14 setups, scored on
  the last completed regular session (Fri Nov 27, early close 1 PM ET;
  Thu Nov 26 Thanksgiving, market closed). Prices/change are Nov 27
  regular-session closes (Yahoo chart JSON), NOT premarket prints.
  relVolume = Nov 27 vol / mean of prior 4 sessions (half-day volumes
  compress relVolume across the screen, median ~0.45). Distance from
  52w high from the Nov 27 CLOSE vs Yahoo 52w high. Option volumes are
  total Nov 27 contracts from optioncharts.io; front month Dec 18, 2026.
  Thin-print artifacts excluded: BNTX (+7.61% premarket, -1.96% in
  session), AVAH (+4.29% on 1,954 shares); no-options names GGB/QLYS/
  EXTR/SW/GRFS/MANE. ANT VERIFIED REAL (not a glitch): Yahoo lists ANT
  as Anthropic PBC Class A, IPO Nov 19, 2026 at $83 (opened $111.50,
  52w high $115.10); optioncharts carries a full ANT options page
  (488.6K contracts Nov 27, 996K OI); multiple outlets confirm the
  +10.98% Nov 27 move to $91.88 reclaiming IPO price, Wedbush $120 /
  Canaccord $135 / Oppenheimer $150 initiations. Real glitch dropped:
  ELVN (Finviz $25.12 "Elevance Health" vs Yahoo ELVN Enliven
  Therapeutics $50.87). All 14 catalysts headline-verified.
- History: Yahoo daily chart, Nov 27 bars, 62 watchlist tickers (SQ
  missing: Yahoo 404, Block renamed SQ -> XYZ; NO rename). SNDK clean
  this time (O 79.92 H 85.44 L 77.10 C 85.36 V 97,928,204, +15.96%,
  corroborated by stockanalysis.com). Sector ETFs all green (XLK
  +2.80% top). ^VIX 23.81 / ^VIX3M 23.82, ratio 1.00 flat.
  SMI: series ALREADY ends at Nov 27 (999.78, +0.94) — set by the Nov 27
  close refresh; history collector independently verified 999.78 from
  SPY 1m (both bar-alignment variants round to 999.78). Kept unchanged.
- Internals: F&G 25 Extreme Fear (Nov 27 close, FALLBACK CSV 24.89 —
  CNN official JSON 418-blocked again; CSV restated its Nov 25 row
  15.60 -> 20.91 and carries an impossible Nov 26 row, so provisional).
  VIX 23.81/23.82 ratio 1.00 FLAT (backwardation ended). Put/call Nov 27
  finals eq 0.58 idx 1.08 total 0.83 (YCharts live). AAII CARRIED
  (no new week; latest week ending Nov 25: 37.1/17.5/45.4; next week
  ends Dec 2, published Dec 3). Flows Nov 27 session: QQQ +$1.10B,
  IWM -$0.35B, SPY not reported (ETFIQ counts only through Nov 25;
  ETF Action tables gated). Breadth carried Nov 24 closes (Barchart
  text fetch still serves Sep 2 cached snapshots, 88-89 days stale):
  %>50d 55.06 %>200d 53.47, A/D 1.49/+359; Nov 25 highs/lows held
  (NYSE 28/144, Nasdaq 27/417). FedWatch FRESH live CME read Nov 30
  7:28-7:30 AM ET (see fedwatch_2026-11-30.json): Dec 9 hike 100.0%
  (98.1% to 400-425, 1.9% 50bp tail), Jan 27 2nd hike 66.0%; 8 meetings
  through Nov 17, 2027; EFFR carried 3.88 (not shown on page).
  Macro: 36 events, Dec 1..Dec 30; dropped Dec 5 PCE (September) —
  BEA released Sep PCE Oct 29 and Oct PCE Nov 25, next PCE (Nov) is
  Dec 23; moved Dec 3 Industrial Production (September) -> Dec 16,
  9:15 AM ET as November data per Fed G.17 schedule; added 9
  (Factory Orders Dec 3, Pending Home Sales Dec 17, Current Account
  Dec 18, Durable Goods + New Home Sales Dec 23, claims Dec 24,
  Advance Econ Indicators Dec 28, Case-Shiller + FOMC Minutes Dec 30).
- IV: optioncharts.io, 61 of 63 refreshed (Part A 32/32 fresh, Part B
  30 fresh + 2 carried; CRWV fetched by both, identical values
  110.74/63.64/88.84 — deduped). Carried: SQ (stale Sahakol page, no
  IV block) and ANET (browser.open RECV_EOF, not retried). Broad IV
  fade continued on Nov 27 (NVDA rank 77.74 -> 71.97, AVGO 78.9 ->
  62.22, TSLA 64.94 -> 40.75, MU 72.84 -> 59.51, VRT 78.44 -> 61.49).
  UBER percentile unstable again (48.02 -> 34.66); stored as read.
- Expected moves recomputed from merged fresh IV (IV-formula fallback:
  30-day IV x sqrt(DTE/365) to the first Friday weekly expiry ON/AFTER
  the earnings date, DTE counted from Nov 30).
- Analyst: 63 new items (15 new since Nov 27 + 48 gap-fills Nov 3-25
  surfaced by first-time stockanalysis.com cross-check). Total 1245.
"""
import json
import math
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path.home() / "workspace" / "StockSite"
HID = Path.home() / "workspace/goals/stock-watchlist-website/hidden_files"
data = json.loads((REPO / "data.json").read_text())
internals = json.loads((HID / "internals_2026-11-30.json").read_text())
fedwatch = json.loads((HID / "fedwatch_2026-11-30.json").read_text())
iva = json.loads((HID / "iv_part_a_2026-11-30.json").read_text())
ivb = json.loads((HID / "iv_part_b_2026-11-30.json").read_text())
analyst = json.loads((HID / "analyst_2026-11-30.json").read_text())
yahoo = json.loads((HID / "history_2026-11-30.json").read_text())
screen = json.loads((HID / "screen_2026-11-30.json").read_text())

RUN_STAMP = datetime.now(ZoneInfo("America/New_York")).strftime(
    "%b %-d, %Y %-I:%M %p ET").replace("  ", " ")
notes = [f"RUN_STAMP {RUN_STAMP}"]

# ---------- validation ----------
assert yahoo["date"] == "2026-11-27"
assert len(yahoo["bars"]) == 62, len(yahoo["bars"])
assert yahoo["missing"] == ["SQ"]
assert set(yahoo["bars"]) == {s["ticker"] for s in data["STOCKS"]} - {"SQ"}
iv_merged_raw = {}
for part in (iva["iv"], ivb["iv"]):
    for t, v in part.items():
        if t in iv_merged_raw:
            # CRWV fetched by both collectors; values must agree exactly.
            assert t == "CRWV", t
            for k in ("iv", "rank", "percentile"):
                assert iv_merged_raw[t][k] == v[k], (t, k)
            continue
        iv_merged_raw[t] = v
assert set(iv_merged_raw) == {s["ticker"] for s in data["STOCKS"]}
fresh = [t for t, v in iv_merged_raw.items() if v["status"] == "fresh"]
assert len(fresh) == 61, len(fresh)
assert {t for t, v in iv_merged_raw.items()
        if v["status"] == "carried"} == {"SQ", "ANET"}
for t in ("SQ", "ANET"):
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
assert len(macro) == 36, len(macro)
assert all(e["date"] >= "2026-11-30" for e in macro)
assert [e["date"] for e in macro] == sorted(e["date"] for e in macro)
for e in macro:
    assert set(e.keys()) == {"category", "categoryZh", "date", "impact",
                             "impactZh", "time", "title", "titleZh"}, e
assert analyst["totalNew"] == 63 and len(analyst["newItems"]) == 63
stored_keys = {(t, it["date"], it["firm"])
               for t, items in data["ANALYST_REVISIONS"].items()
               for it in items}
new_keys = set()
for it in analyst["newItems"]:
    k = (it["ticker"], it["date"], it["firm"])
    assert k not in stored_keys, it
    assert k not in new_keys, it
    new_keys.add(k)
    assert it["date"] <= "2026-11-30", it
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values()) == 1182
assert screen["resultCount"] == 88
assert len(screen["potential"]) == 14
for p in screen["potential"]:
    c = p["components"]
    assert c["relativeVolume"] + c["distanceFromHigh"] + c["optionLiquidity"] \
        + c["catalyst"] + c["trendStructure"] == p["score"], p["ticker"]
    assert p["catalyst"] and p["name"] and p["relVolume"] is not None
    assert p["frontMonthVol"] is not None and p["frontMonthOI"] is not None
    assert p["ticker"] in screen["marketCaps"], p["ticker"]
# SMI already extended to Nov 27 by the Nov 27 close refresh; keep as-is.
assert data["MARKET_INTERNALS"]["smi"]["latest"] == 999.78
assert data["MARKET_INTERNALS"]["smi"]["series"][-1] == {
    "date": "Nov 27", "value": 999.78}
notes.append("validation ok: IV 61 fresh / SQ+ANET carried, FedWatch 8 "
             "meetings fresh (Dec 9 hike 100.0%), macro 36 sorted "
             "Nov 30..Dec 30, analyst +63 (total 1245), screen 88 results "
             "/ 14 ranked, history 62 Nov 27 bars + SQ missing, SMI kept "
             "999.78 (already extended by Nov 27 close refresh)")

# ---------- IV_DATA (normalized to stored {iv30, rank, percentile}) ----------
iv = {}
for t, v in iv_merged_raw.items():
    if v["status"] == "fresh":
        iv[t] = {"iv30": v["iv"], "rank": v["rank"],
                 "percentile": v["percentile"]}
    else:
        iv[t] = dict(data["IV_DATA"][t])  # SQ + ANET carried last-good
assert len(iv) == 63

iv_source = (
    "Nov 30, 2026 · 61 of 63 refreshed from optioncharts.io (live overview "
    "pages, Nov 27 close data; 30-day IV, IV rank AND IV percentile all "
    "refreshed from the IV block); 2 carried last-good: SQ (optioncharts "
    "returns the stale Sahakol page, no IV block; Block now XYZ there, not "
    "applied pending the ticker-rename decision) and ANET (overview fetch "
    "failed upstream, not retried). Broad IV fade continued across most "
    "names on Nov 27 (NVDA rank 77.74 → 71.97, AVGO 78.9 → 62.22, TSLA "
    "64.94 → 40.75, MU 72.84 → 59.51, VRT 78.44 → 61.49). UBER percentile "
    "unstable again (48.02 → 34.66) — optioncharts percentiles look "
    "unstable for this name; stored as read. FAQ text on most pages quotes "
    "a different, higher IV rank than the structured IV block; IV-block "
    "values used throughout.")

# ---------- expected moves (recomputed from merged fresh IV) ----------
DTE = {"2026-12-01": ("2026-12-04", 4), "2026-12-02": ("2026-12-04", 4),
       "2026-12-09": ("2026-12-11", 11), "2026-12-10": ("2026-12-11", 11),
       "2026-12-14": ("2026-12-18", 18), "2026-12-17": ("2026-12-18", 18)}
exp_moves_new = {}
earn = []
for e in data["EARNINGS_DATES"]:
    e = dict(e)
    assert e["date"] >= "2026-12-01", e  # nothing past-date in the strip
    expiry, dte = DTE[e["date"]]
    mv = round(iv[e["ticker"]]["iv30"] * math.sqrt(dte / 365), 2)
    exp_moves_new[e["ticker"]] = mv
    e["expected_move"] = mv
    e["move_as_of"] = "Nov 30, 2026"
    e["move_method"] = (
        f"30-day IV × √(DTE/365) to Friday weekly expiry {expiry} "
        f"(DTE {dte} from Nov 30); optioncharts expiry-table % not readable "
        "in text fetch — IV-formula fallback per refresh rules")
    e["move_method_zh"] = "期权隐含预期波动（30日隐含波动率×√(DTE/365)）"
    earn.append(e)
assert [(e["date"], e["ticker"]) for e in earn] == [
    ("2026-12-01", "MRVL"), ("2026-12-02", "CRM"),
    ("2026-12-02", "SNOW"), ("2026-12-09", "ADBE"),
    ("2026-12-09", "AVGO"), ("2026-12-10", "COST"),
    ("2026-12-14", "ORCL"), ("2026-12-17", "MU")]
# cross-check against the collectors' independently computed moves
for t, mv in exp_moves_new.items():
    coll = (iva["expectedMoves"].get(t) or ivb["expectedMoves"].get(t))
    assert coll is not None, t
    coll_mv = coll.get("expectedMove", coll.get("expectedMovePct"))
    assert coll_mv == mv, (t, coll_mv, mv)
notes.append("expected moves recomputed from merged IV: " +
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
    "updated": screen.get("updated", "Nov 30, 2026 7:35 AM ET"),
    "scanTime": "2026-11-30 ~7:35 AM (premarket)",
    "resultCount": 88,
    "resultTime": "2026-11-30 ~7:35 AM (premarket)",
    "source": "https://finviz.com/screener?v=211&f=cap_midover,sh_opt_option,"
              "ta_change_u,ta_highlow52w_b10h,ta_sma20_pa,ta_sma200_pa,"
              "ta_sma50_pa&ft=3",
    "optionsAsOf": "Nov 27, 2026 (optioncharts.io)",
    "note": ("Fetched Mon Nov 30, 2026 7:28-7:41 AM ET. Finviz v=111 Overview "
             "via live browser: 88 results at last read (total drifted "
             "83 -> 88 across loads, membership churned; delivered table "
             "held 86 rows, 2 not captured — a premarket snapshot, not a "
             "settled close-based screen). Prices/change are Nov 27 "
             "regular-session closes (Yahoo chart JSON), NOT premarket "
             "prints; Nov 27 was a half-day session, so relVolume is "
             "compressed across the screen (median ~0.45). Distance from "
             "52-week high is computed from the Nov 27 CLOSE vs the Yahoo "
             "52w high. Option volumes are total Nov 27 contracts traded "
             "from optioncharts.io overview pages; front month Dec 18, "
             "2026. Thin-print artifacts excluded: BNTX (+7.61% premarket, "
             "-1.96% in session), AVAH (+4.29% on 1,954 shares). ANT "
             "verified real, not a Finviz glitch: Anthropic PBC Class A, "
             "IPO Nov 19 at $83, +10.98% Nov 27 reclaiming IPO price. "
             "Real glitch dropped: ELVN (Finviz $25.12 vs Yahoo $50.87). "
             "All 14 catalysts verified via headline search. TSLA tops "
             "(79): EMAG/Optimus acquisition filing + Seaport $475 Buy; "
             "ANT 76, MRNA 76, PANW 76."),
    "potential": potential,
    "volumes": volumes,
}
notes.append("SCREEN_SNAPSHOT fresh: 88 results, 14 ranked (TSLA 79 top, "
             "ANT/MRNA/PANW 76); entries populate the full renderer schema")

# ---------- HISTORY (Nov 27 bars for HISTORY tickers only) ----------
history = {t: list(bars) for t, bars in data["HISTORY"].items()}
appended = 0
for t, bar in yahoo["bars"].items():
    if t not in history:
        continue
    nb = {"d": "2026-11-27", "o": bar["o"], "h": bar["h"], "l": bar["l"],
          "c": bar["c"], "v": bar["v"]}
    existing = {b["d"] for b in history[t]}
    if nb["d"] not in existing:
        history[t] = sorted(history[t] + [nb], key=lambda b: b["d"])
        appended += 1
notes.append(f"HISTORY appended {appended} Nov 27 bars (62 watchlist ex SQ; "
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
mi["breadth"] = internals["breadth"]  # carried Nov 24 closes, as-of unavailable
mi["aaii"] = internals["aaii"]  # CARRIED week ending Nov 25
mi["flows"] = internals["flows"]  # Nov 27 session (SPY not reported)
mi["flowsAsOf"] = internals["flowsAsOf"]
mi["fedWatch"] = {k: fedwatch[k] for k in
                  ("asof", "context", "effr", "effrAsOf", "meetings")}
# SMI: already ends at Nov 27 (999.78, +0.94) — set by Nov 27 close
# refresh and independently verified by the history collector. Unchanged.
assert mi["smi"]["latest"] == 999.78
notes.append("internals: F&G 25 Extreme Fear (Nov 27 close, fallback CSV — "
             "CNN 418-blocked, provisional), VIX 23.81/23.82 FLAT 1.00, "
             "P/C eq 0.58 idx 1.08 total 0.83 (Nov 27 finals), AAII carried "
             "37.1/17.5/45.4 (week ending Nov 25), flows Nov 27 QQQ +$1.10B "
             "/ IWM -$0.35B / SPY not reported, breadth carried (Barchart "
             "stale), SMI kept 999.78, FedWatch FRESH live CME Dec 9 hike "
             "100.0% (98.1% to 400-425) / Jan 27 2nd hike 66.0%")

# ---------- SECTOR_BREADTH (Yahoo Nov 27 finals) ----------
sector_breadth = []
for s in internals["sectorBreadth"]:
    sector_breadth.append({
        "etf": s["etf"], "name": s["name"], "nameZh": s["nameZh"],
        "change": s["change"], "close": s["close"], "previous": s["previous"],
        "url": s.get("url", f"https://finnhub.io/?q=%22{s['etf']}%22"),
    })
notes.append("sectorBreadth (Nov 27 finals, Yahoo daily closes): " +
             str([(s["etf"], s["change"]) for s in sector_breadth]))

# ---------- EXPECTED_MOVES ----------
exp_moves = dict(data["EXPECTED_MOVES"])
for t, mv in exp_moves_new.items():
    exp_moves[t] = mv

# ---------- ANALYST_REVISIONS (prepend new, newest-first) ----------
analyst_revs = json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in analyst["newItems"]:
    item = {"date": it["date"], "firm": it["firm"], "action": it["action"],
            "note": it.get("note", ""), "source": it["source"]}
    analyst_revs.setdefault(it["ticker"], []).insert(0, item)
total_analyst = sum(len(v) for v in analyst_revs.values())
assert total_analyst == 1245, total_analyst
notes.append("analyst +63 (15 new since Nov 27: CRM x3 + AVGO Nov 30, "
             "DELL/AMD/CRM/JNJ/SNDK/TSM/HOOD Nov 26-27; 48 gap-fills "
             "Nov 3-25 via first stockanalysis.com cross-check); "
             f"total {total_analyst}")

# ---------- ASOF (read-modify-write) ----------
asof = dict(data["ASOF"])
asof["sectorBreadth"] = RUN_STAMP
asof["macro"] = RUN_STAMP
asof["expectedMoves"] = RUN_STAMP

# ---------- I18N_OVERRIDES (read-modify-write whole object) ----------
i18n = json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"] = (
    "14 ranked setups from the November 30 Finviz screen, with verified "
    "front-month options activity.")
i18n["zh"]["tradesDesc"] = (
    "根据 11 月 30 日的 Finviz 筛选，列出14个已验证近月期权活跃度的排序机会。")
i18n["en"]["ivAsOf"] = (
    "Updated Nov 30, 2026 · optioncharts.io 30-day IV readings "
    "(61 of 63 refreshed; 2 carried last-good); stale source pages are "
    "flagged in ticker detail")
i18n["zh"]["ivAsOf"] = (
    "更新于 11 月 30 日 · optioncharts.io 隐含波动率数据（63 个标的中 61 个"
    "已刷新，2 个沿用上次有效值）")
i18n["en"]["calendarDesc"] = f"Macro calendar refreshed {RUN_STAMP}"
i18n["zh"]["calendarDesc"] = f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"] = "Next 7 days: Nov 30 – Dec 6, 2026"
i18n["zh"]["sevenDayWindow"] = "未来7天：2026年11月30日 – 12月6日"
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
