#!/usr/bin/env python3
"""Morning-refresh patch builder Thu 2026-12-24. Collectors in hidden_files *_2026-12-24.json.
Screen 83/15 ranked MRNA/RBLX 76 (live Finviz frozen 7:30 AM ET pass, count drifted 82->83;
Barchart nearest-expiry chains Dec 23 session; IQMX/AGLT negative-catalyst excluded).
IV 61/63 refreshed, 2 carried (SPY no IV block, SQ). Analyst +8 (58/58 checked).
Internals Dec 23 finals; F&G 49 Neutral (Dec 22 restated 44.11->48.89), P/C 0.53/0.74/0.72,
AAII NEW week ending Dec 23 41.5/25.4/33.2, flows carried Dec 22 session; FedWatch fresh
Dec 24 06:15:30 CT Jan hike 85.0%; breadth late revisions (A/D +642, hi/lo 49/167)."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-24.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-24.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-24.json").read_text())
ivd=json.loads((HID/"iv_2026-12-24.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-24.json").read_text())
yahoo=json.loads((HID/"history_2026-12-24.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-24.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-24.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-23" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.31)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 23","value":997.31}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(15.68,19.16,1.22)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert sorted(carried)==["SPY","SQ"]
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==43 and all(e["date"]>="2026-12-24" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
assert screen["resultCount"]==83 and len(screen["potential"])==15 and len(screen["excluded"])==68
assert set(screen["tickers"])=={p["ticker"] for p in screen["potential"]}|{x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c=p["components"]
    assert c["relativeVolume"]+c["distanceFromHigh"]+c["optionLiquidity"]+c["catalyst"]+c["trendStructure"]==p["score"],p["ticker"]
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"]-yahoo["bars"][p["ticker"]]["c"])<0.02,(p["ticker"],p["price"],yahoo["bars"][p["ticker"]]["c"])
assert [p["score"] for p in screen["potential"]]==sorted([p["score"] for p in screen["potential"]],reverse=True)
for s in yahoo["sectorBreadth"]: assert abs(s["close"]/s["previous"]-1-s["change"])<0.002,s
assert len(yahoo["sectorBreadth"])==10
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(46.12,55.06,2.09,642)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2195,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]==8,(len(new_items),len(dropped))
assert all(it["date"]<="2026-12-24" for it in new_items)
notes.append(f"validation ok: IV 61 fresh/2 carried, FedWatch Jan hike 85.0%, macro 43, analyst +{len(new_items)} net ({len(dropped)} dups, total {base_total+len(new_items)}), screen 83/15, history 74 Dec23 bars, SMI 997.31, breadth revisions ADDN +642 hi/lo 49/167")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
potential=screen["potential"]
screen_snapshot={"updated":"Dec 24, 2026 7:30 AM ET","scanTime":"2026-12-24 ~7:30 AM (premarket)","resultCount":83,"resultTime":"2026-12-24 ~7:30 AM (premarket)","source":"Finviz screener (live browser) + Barchart nearest-expiry option chains","optionsAsOf":"Dec 23, 2026 (Barchart)","note":("Fetched Thu Dec 24, 2026 7:30 AM ET frozen pass (count drifted 82->83; detail pass 7:44-7:45 AM ET; Christmas Eve early close). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-23","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==49 and mi["fearGreed"]["previousClose"]==49
mi["vixTerm"]["note"]+=" Morning-verified Dec 24 via Yahoo daily closes (Dec 22 row now present in Yahoo series; prevs 17.35/20.13 are real daily closes, identical values)."
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.53,0.74,0.72)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(46.12,55.06,2.09)
br["adDifference"]=642; br["newHighs"]=49; br["newLows"]=167; br["nasdaqHighs"]=27; br["nasdaqLows"]=132
br["highLowAsOf"]="Dec 23, 2026 (barchart highs-lows summary, live browser Dec 24 7:28-7:33 AM ET, Last Updated 12/23/2026 19:36 ET; 52-week row: Overall 49/167, NYSE 21/23, Nasdaq 27/132, Arca 1/12. LATE REVISION of the Dec 23 16:58 ET close snapshot 46/160, NYSE 20/22, Nasdaq 25/127, Arca 1/11.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 24 ~7:30 AM ET (46.12, prev 40.15, no restatement)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 24 ~7:30 AM ET (55.06, prev 52.68, no restatement)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 24 ~7:30 AM ET live Barchart: $ADRN 2.09 (prev 1.20), $ADDN +642 (prev 169, revised -1 from +643 close snapshot), advancers 1,227 (Key Turning Points last; header stale 1,153) / decliners 585 (prev 818) — 1,227-585=642 internally consistent."
br["note"]="Breadth improved on the +0.79% SPY day Dec 23: A/D 2.09/+642 (1,227 adv vs 585 dec, late-revised), above-50-day 46.12 (from 40.15), above-200-day 55.06 (from 52.68). New 52-week lows 167 (19:36 ET final) vs highs 49."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[-7.46,-0.34,0.52]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":25.4,"bearish":33.2}
mi["fedWatch"]={"asof":"Dec 24, 2026 06:15:30 CT (CME FedWatch tool page, live browser read 7:28-7:33 AM ET; same stamp for every meeting)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 85.0% (to 425-450, unchanged from Dec 23); Mar 17 modal 450-475 at 62.6% (two hikes, up from 60.8%).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 22, 2026 (4.14%, unchanged Dec 10-22, inside the 4.00-4.25 range); Dec 23 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
# EXPECTED_MOVES carried: strip empty Dec 24-30; next watchlist reporters JPM/MS Jan 14,
# BAC/UNH Jan 15, GS Jan 19, NFLX Jan 21. Stored BAC/MS/NFLX carried; JPM/GS/UNH still
# missing rather than mixing IV-formula values. Flagged in run log.
exp_moves=dict(data["EXPECTED_MOVES"])
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 24 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 24 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 24, 2026 · optioncharts.io 30-day IV readings (61 of 63 refreshed; 2 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 24 日 · optioncharts.io 隐含波动率数据（63 个标的中 61 个已刷新，2 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 24 – Dec 30, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月24日 – 12月30日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
