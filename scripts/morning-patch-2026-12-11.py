#!/usr/bin/env python3
"""Morning-refresh patch builder for StockSite data.json (Fri 2026-12-11).

Collectors (all verified by the parent run):
- Finviz screen: LIVE browser 7:29-7:31 AM ET premarket, 75 results
  (relative-strength survivors after Thu Dec 10 selloff SPY -2.9%,
  VIX 26.23). Ranked 15 on Dec 10 Yahoo closes, relVol vs prior 4
  sessions, front-month Dec 18 option volume/OI from Nasdaq API
  (optioncharts 429 rate-limited, CBOE JSON 403). NET 75 top
  (Jefferies upgrade to Buy PT $500), CCL/GE/CSCO 73.
- History: Yahoo Dec 10 bars, 74 tickers (SQ 404). SMI 998.72
  re-verified exactly (first30 +0.2355%, lastHour -0.2722%).
- Internals: F&G 24 Extreme Fear Dec 10 close (mirror CSV; CNN 418;
  Dec 9 restated 28.83->27.91). VIX 26.23/25.83 ratio 0.98
  BACKWARDATION. P/C Dec 10 finals eq 0.63 idx 0.95 total 0.83.
  Breadth Dec 10 finals confirmed live Barchart Dec 11 7:29 AM:
  S5FI 41.31, S5TH 50.89, A/D 0.11/-1450 (187/1637 consistent),
  NYSE 52wk 7/126 vs stored summary 6/124 (overall 21/359 kept).
  Flows CARRIED Dec 9 session (SPY -1.67/QQQ +2.05/IWM +0.39;
  etfaction fetch 429, Dec 10 report posting unconfirmed). AAII
  carried week ending Dec 9: 41.5/22.6/35.8. FedWatch FRESH live
  CME Dec 11 06:20 CT: target 400-425, Jan 27 hike 71.2%.
  EFFR 3.89 (FRED DFF Dec 9).
- IV: optioncharts 45/63 refreshed, 18 carried (429 hard stop).
  Expected moves ORCL 16.06 carried (page 429), MU 13.26 fresh.
- Analyst: 52 items Dec 10-11 collected; patch dedups vs stored 1872.
- Earnings strip: ORCL Dec 14, MU Dec 17 (COST dropped post-print).
- Macro: 38 events Dec 11..Jan 8.
"""
import json
import re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

REPO = Path.home() / "workspace" / "StockSite"
HID = Path.home() / "workspace/goals/stock-watchlist-website/hidden_files"
data = json.loads((REPO / "data.json").read_text())
internals = json.loads((HID / "internals_2026-12-11.json").read_text())
fedwatch = json.loads((HID / "fedwatch_2026-12-11.json").read_text())
breadth_live = json.loads((HID / "breadth_2026-12-11.json").read_text())
ivd = json.loads((HID / "iv_2026-12-11.json").read_text())
analyst = json.loads((HID / "analyst_2026-12-11.json").read_text())
yahoo = json.loads((HID / "history_2026-12-11.json").read_text())
screen = json.loads((HID / "screen_ranked_2026-12-11.json").read_text())
em = json.loads((HID / "earnings_macro_2026-12-11.json").read_text())

RUN_STAMP = datetime.now(ZoneInfo("America/New_York")).strftime(
    "%b %-d, %Y %-I:%M %p ET").replace("  ", " ")
notes = [f"RUN_STAMP {RUN_STAMP}"]

# ---------- validation ----------
assert len(yahoo["bars"]) == 74, len(yahoo["bars"])
assert set(yahoo["missing"]) == {"SQ"}
assert yahoo["skippedAlreadyHaveDec10"] == []
assert all(b["d"] == "2026-12-10" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] is True
assert abs(yahoo["smi"]["value"] - 998.72) < 0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1] == {
    "date": "Dec 10", "value": 998.72}
vx = yahoo["vixTerm"]
assert (vx["spot"], vx["threeMonth"], vx["ratio"]) == (26.23, 25.83, 0.98)
assert len(ivd["iv"]) == 63
assert set(ivd["iv"]) == {s["ticker"] for s in data["STOCKS"]}
carried = [c["ticker"] for c in ivd["carried"]]
assert len(carried) == 18 and "SQ" in carried, carried
for t in carried:
    assert ivd["iv"][t] == data["IV_DATA"][t], t
for t, v in ivd["iv"].items():
    assert 0 < v["iv30"] < 300 and 0 <= v["rank"] <= 150 \
        and 0 <= v["percentile"] <= 100, (t, v)
assert fedwatch["currentTarget"] == "400-425"
assert len(fedwatch["meetings"]) == 7
for m in fedwatch["meetings"]:
    assert abs(sum(o["pct"] for o in m["outcomes"]) - 100.0) < 0.6, m
assert [m["decision"] for m in fedwatch["meetings"]] == \
    [m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro = em["macro"]
assert len(macro) == 38, len(macro)
assert all(e["date"] >= "2026-12-11" for e in macro)
assert [e["date"] for e in macro] == sorted(e["date"] for e in macro)
for e in macro:
    assert set(e.keys()) == {"category", "categoryZh", "date", "impact",
                             "impactZh", "time", "title", "titleZh"}, e
assert [(e["date"], e["ticker"], e["session"]) for e in em["earnings"]] == [
    ("2026-12-14", "ORCL", "after close"),
    ("2026-12-17", "MU", "after close")]
assert screen["resultCount"] == 75
assert len(screen["potential"]) == 15
assert len(screen["excluded"]) == 60
assert set(screen["tickers"]) == \
    {p["ticker"] for p in screen["potential"]} | \
    {x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c = p["components"]
    assert c["relativeVolume"] + c["distanceFromHigh"] + c["optionLiquidity"] \
        + c["catalyst"] + c["trendStructure"] == p["score"], p["ticker"]
    assert p["optionExpiry"] == "Dec 18, 2026"
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"] - yahoo["bars"][p["ticker"]]["c"]) < 0.02, p
        assert p["volume"] == yahoo["bars"][p["ticker"]]["v"], p["ticker"]
assert [p["score"] for p in screen["potential"]] == sorted(
    [p["score"] for p in screen["potential"]], reverse=True)
for s in yahoo["sectorBreadth"]:
    assert abs(s["close"] / s["previous"] - 1 - s["change"]) < 0.002, s
assert len(yahoo["sectorBreadth"]) == 10
assert (breadth_live["above50"], breadth_live["above200"],
        breadth_live["adRatio"], breadth_live["adDifference"]) == \
    (41.31, 50.89, 0.11, -1450)


def norm_action(a):
    a = a.lower().replace("—", "-").replace("–", "-") \
        .replace("→", ">").replace("$", "")
    a = a.replace("maintained", "maintain").replace("maintains", "maintain")
    a = a.replace("reiterates", "maintain").replace("reiterated", "maintain")
    a = a.replace(">", " > ")
    return re.sub(r"[^a-z0-9>]+", " ", a).strip()


stored_keys = {(t, it["date"], it["firm"], norm_action(it["action"]))
               for t, items in data["ANALYST_REVISIONS"].items()
               for it in items}
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values()) == 1872
new_items, dropped = [], []
for t, items in analyst["new"].items():
    for it in items:
        k = (t, it["date"], it["firm"], norm_action(it["action"]))
        if k in stored_keys:
            dropped.append((t, it))
        else:
            new_items.append({"ticker": t, **it})
            stored_keys.add(k)
assert len(new_items) + len(dropped) == analyst["totalNew"]
assert all(it["date"] <= "2026-12-11" for it in new_items)
notes.append(f"validation ok: IV 45 fresh / 18 carried (optioncharts 429), "
             f"FedWatch 7 meetings fresh (target 400-425, Jan 27 hike "
             f"71.2%), macro 38 sorted Dec 11..Jan 8, analyst "
             f"+{len(new_items)} net ({len(dropped)} dups dropped, total "
             f"{1872 + len(new_items)}), screen 75 results / 15 ranked, "
             f"history 74 Dec 10 bars, SMI kept 998.72 verified, breadth "
             f"Dec 10 finals confirmed S5FI 41.31 A/D 0.11/-1450")

# ---------- IV_DATA ----------
iv = {t: {"iv30": v["iv30"], "rank": v["rank"], "percentile": v["percentile"]}
      for t, v in ivd["iv"].items()}
iv_source = ivd["ivSourceNote"]

# ---------- expected moves ----------
EXP_MOVES = {"ORCL": (16.06, "2026-12-18", 7, "Dec 10, 2026",
                      "CARRIED last-good (Dec 9 close data) - optioncharts "
                      "ORCL page 429 rate-limited Dec 11, re-fetch pending. "),
             "MU": (13.26, "2026-12-18", 7, "Dec 11, 2026", "")}
for t, (mv, *_rest) in EXP_MOVES.items():
    assert ivd["expectedMoves"][t] == mv, t
exp_moves_new = {t: mv for t, (mv, *_r) in EXP_MOVES.items()}
earn = []
for e in em["earnings"]:
    e = dict(e)
    mv, expiry, dte, move_asof, carry = EXP_MOVES[e["ticker"]]
    e["expected_move"] = mv
    e["move_as_of"] = move_asof
    e["move_method"] = (
        carry + f"optioncharts {expiry} expiry-table Expected Move "
        f"(straddle-implied; DTE {dte} from Dec 11). NOTE: the expiry-table "
        f"% drifts intraday with the live underlying.")
    e["move_method_zh"] = "期权到期日隐含预期波动（到期日期权组合隐含波动）"
    e["as_of"] = "2026-12-11"
    earn.append(e)
notes.append("expected moves: " + str(exp_moves_new))

# ---------- SCREEN_SNAPSHOT ----------
potential = screen["potential"]
volumes = {p["ticker"]: p["optionVolume"] for p in potential}
excluded = "; ".join(f"{x['ticker']}: {x['reason']}"
                     for x in screen["excluded"])
screen_snapshot = {
    "updated": "Dec 11, 2026 7:30 AM ET",
    "scanTime": "2026-12-11 ~7:30 AM (premarket)",
    "resultCount": 75,
    "resultTime": "2026-12-11 ~7:30 AM (premarket)",
    "source": "Finviz screener (live browser) + Nasdaq option chain",
    "optionsAsOf": "Dec 10, 2026 (Nasdaq API; optioncharts 429)",
    "note": ("Fetched Fri Dec 11, 2026 7:29-7:31 AM ET. " + screen["notes"] +
             " Excluded: " + excluded + "."),
    "potential": potential,
    "volumes": volumes,
}
notes.append("SCREEN_SNAPSHOT fresh: 75 results, 15 ranked (NET 75 top, "
             "CCL/GE/CSCO 73, IBM 71)")

# ---------- HISTORY ----------
history = {t: list(bars) for t, bars in data["HISTORY"].items()}
appended = 0
for t, bar in yahoo["bars"].items():
    if t not in history:
        continue
    nb = {"d": "2026-12-10", "o": bar["o"], "h": bar["h"], "l": bar["l"],
          "c": bar["c"], "v": bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t] = sorted(history[t] + [nb], key=lambda b: b["d"])
        appended += 1
assert appended == 74, appended
notes.append(f"HISTORY appended {appended} Dec 10 bars; missing SQ (404)")

# ---------- MARKET_INTERNALS ----------
mi = json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg = internals["fearGreed"]
mi["fearGreed"] = {
    "value": fg["value"], "label": fg["label"],
    "previousClose": fg["previousClose"], "oneWeekAgo": fg["oneWeekAgo"],
    "oneMonthAgo": fg["oneMonthAgo"], "asof": fg["asof"],
    "note": fg["note"],
    "url": data["MARKET_INTERNALS"]["fearGreed"].get("url"),
}
assert mi["fearGreed"]["value"] == 24
mi["vixTerm"] = {
    "spot": vx["spot"], "spotPrev": vx["spotPrev"],
    "spotChange": vx["spotChange"], "spotChangePct": vx["spotChangePct"],
    "threeMonth": vx["threeMonth"],
    "threeMonthPrev": vx["threeMonthPrev"],
    "threeMonthChangePct": vx["threeMonthChangePct"],
    "threeMonthChange": vx.get("threeMonthChange"),
    "ratio": vx["ratio"], "state": vx["state"], "asof": vx["asof"],
    "note": ("VERIFIED fresh Dec 10 closes via Yahoo chart JSON Dec 11 "
             "~7:30 AM ET - identical to stored close-refresh values. "
             "25.83/26.23 = 0.98 BACKWARDATION (stress): spot VIX +26.53% "
             "to 26.23 on the Dec 10 selloff (SPY -2.9%), term structure "
             "inverted. Dec 11 partial ^VIX bar not used. ^VXV still "
             "returns no Yahoo chart data."),
}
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
        mi["putCall"]["total"]) == (0.63, 0.95, 0.83)
br = mi["breadth"]
assert (br["above50"], br["above200"], br["advanceDeclineRatio"],
        br["adDifference"]) == (41.31, 50.89, 0.11, -1450)
br["above50AsOf"] += (" Re-confirmed live Barchart Dec 11 ~7:29 AM ET "
                      "(Quote Overview Thu Dec 10, 2026, 41.31, -15.77).")
br["above200AsOf"] += (" Re-confirmed live Barchart Dec 11 ~7:29 AM ET "
                       "(50.89, -5.99).")
br["advanceDeclineAsOf"] += (" Re-read Dec 11 ~7:29-7:30 AM ET: $ADRN "
                             "0.11, $ADDN -1,450, $ADVN 187 / $DECN 1,637 "
                             "(187-1637=-1450 exactly, internally "
                             "consistent) - Dec 10 finals confirmed.")
br["highLowAsOf"] += (" Dec 11 re-read: $MAHN/$MALN NYSE 7/126 vs "
                      "summary-tab NYSE 6/124 - overall 21/359 kept.")
mi["flows"] = internals["flows"]
mi["flowsAsOf"] = internals["flowsAsOf"]
assert [f["ticker"] for f in mi["flows"]] == ["SPY", "QQQ", "IWM"]
assert [f["value"] for f in mi["flows"]] == [-1.67, 2.05, 0.39]
mi["aaii"] = internals["aaii"]
assert mi["aaii"]["latest"] == {"bullish": 41.5, "neutral": 22.6,
                                "bearish": 35.8}
mi["fedWatch"] = {
    "asof": ("Dec 11, 2026 06:20 CT (CME FedWatch tool page, live browser "
             "read ~7:31-7:32 AM ET)"),
    "context": ("Current target rate 400-425 after the unanimous Dec 9 "
                "25bp hike. Jan 27 next hike 71.2% (to 425-450, down from "
                "75.8% Dec 10); Mar 17 modal 425-450 at 45.0% with 43.9% "
                "at 450-475 (two hikes)."),
    "effr": internals["effr"]["value"],
    "effrAsOf": ("FRED DFF Dec 9, 2026 (3.89%); Dec 10 value not yet "
                 "published, lags the hike. EFFR not shown on FedWatch."),
    "meetings": fedwatch["meetings"],
}
assert mi["fedWatch"]["effr"] == 3.89
notes.append("internals: F&G 24 Extreme Fear (Dec 10 close, CSV fallback; "
             "Dec 9 restated 28.83->27.91), VIX 26.23/25.83 ratio 0.98 "
             "BACKWARDATION, P/C eq 0.63 idx 0.95 total 0.83 (Dec 10 "
             "finals), AAII carried week ending Dec 9: 41.5/22.6/35.8, "
             "flows CARRIED Dec 9 session (SPY -1.67/QQQ +2.05/IWM +0.39; "
             "etfaction 429, Dec 10 report unconfirmed), breadth Dec 10 "
             "finals confirmed (S5FI 41.31/S5TH 50.89, A/D 0.11/-1450, "
             "52wk overall 21/359), SMI kept 998.72, FedWatch target "
             "400-425 / Jan 27 hike 71.2%, EFFR 3.89 (FRED DFF Dec 9)")

# ---------- SECTOR_BREADTH ----------
sector_breadth = []
for s in yahoo["sectorBreadth"]:
    st = {x["etf"]: x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({
        "etf": s["etf"], "name": st["name"], "nameZh": st["nameZh"],
        "change": round(s["change"] * 100, 2), "close": s["close"],
        "previous": s["previous"], "url": st["url"],
    })
sector_breadth.sort(key=lambda s: s["change"], reverse=True)
notes.append("sectorBreadth (Dec 10 finals, Yahoo): " +
             str([(s["etf"], s["change"]) for s in sector_breadth]))

# ---------- EXPECTED_MOVES / ANALYST ----------
exp_moves = dict(data["EXPECTED_MOVES"])
exp_moves.update(exp_moves_new)
analyst_revs = json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items, key=lambda x: x["date"], reverse=True)):
    analyst_revs.setdefault(it["ticker"], []).insert(0, {
        "date": it["date"], "firm": it["firm"], "action": it["action"],
        "note": it.get("note", ""), "source": it["source"]})
total_analyst = sum(len(v) for v in analyst_revs.values())
assert total_analyst == 1872 + len(new_items)
notes.append(f"analyst +{len(new_items)} net ({len(dropped)} dups dropped; "
             f"total {total_analyst}). Notable: COST post-earnings PT "
             f"raises Dec 11, NFLX Piper downgrade to Hold, UBER Wells "
             f"downgrade PT $87->$64, MU Goldman upgrade to Buy")

# ---------- ASOF / I18N ----------
asof = dict(data["ASOF"])
asof["sectorBreadth"] = RUN_STAMP
asof["macro"] = RUN_STAMP
asof["expectedMoves"] = RUN_STAMP
i18n = json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"] = (
    "15 ranked setups from the December 11 Finviz screen, with verified "
    "front-month options activity.")
i18n["zh"]["tradesDesc"] = (
    "根据 12 月 11 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。")
i18n["en"]["ivAsOf"] = (
    "Updated Dec 11, 2026 · optioncharts.io 30-day IV readings "
    "(45 of 63 refreshed; 18 carried last-good); stale source pages are "
    "flagged in ticker detail")
i18n["zh"]["ivAsOf"] = (
    "更新于 12 月 11 日 · optioncharts.io 隐含波动率数据（63 个标的中 45 个"
    "已刷新，18 个沿用上次有效值）")
i18n["en"]["calendarDesc"] = f"Macro calendar refreshed {RUN_STAMP}"
i18n["zh"]["calendarDesc"] = f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"] = "Next 7 days: Dec 11 – Dec 17, 2026"
i18n["zh"]["sevenDayWindow"] = "未来7天：2026年12月11日 – 12月17日"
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
