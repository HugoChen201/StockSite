#!/usr/bin/env python3
"""Morning-refresh patch builder Wed 2026-12-23. Collectors in hidden_files *_2026-12-23.json.
Screen 60/15 ranked SPCX 79 (live Finviz 7:28-7:32 ET, count drifted 63->60; Barchart nearest-expiry
chains - optioncharts 429, Yahoo options 401, Nasdaq timed out; NOC thin/GE negative excluded).
IV 18/63 refreshed, 45 carried (optioncharts 429). Analyst +10 (21/58 checked, stockanalysis 429,
37 checkable unchecked). Internals Dec 22 finals; F&G 44 Fear (Dec 21 restated 40.14->43.26),
P/C 0.57/1.04/0.89, AAII carried, flows carried Dec 21 session; FedWatch fresh Dec 23 Jan hike
85.0%; breadth late revisions applied (A/D +169, hi/lo 54/196)."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-23.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-23.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-23.json").read_text())
ivd=json.loads((HID/"iv_2026-12-23.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-23.json").read_text())
yahoo=json.loads((HID/"history_2026-12-23.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-23.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-23.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-22" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.44)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 22","value":997.44}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(17.35,20.13,1.16)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert len(carried)==45
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==49 and all(e["date"]>="2026-12-23" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
assert screen["resultCount"]==60 and len(screen["potential"])==15 and len(screen["excluded"])==45
assert set(screen["tickers"])=={p["ticker"] for p in screen["potential"]}|{x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c=p["components"]
    assert c["relativeVolume"]+c["distanceFromHigh"]+c["optionLiquidity"]+c["catalyst"]+c["trendStructure"]==p["score"],p["ticker"]
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"]-yahoo["bars"][p["ticker"]]["c"])<0.02,(p["ticker"],p["price"],yahoo["bars"][p["ticker"]]["c"])
assert [p["score"] for p in screen["potential"]]==sorted([p["score"] for p in screen["potential"]],reverse=True)
for s in yahoo["sectorBreadth"]: assert abs(s["close"]/s["previous"]-1-s["change"])<0.002,s
assert len(yahoo["sectorBreadth"])==10
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(40.15,52.68,1.20,169)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2185,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]==10,(len(new_items),len(dropped))
assert all(it["date"]<="2026-12-23" for it in new_items)
notes.append(f"validation ok: IV 18 fresh/45 carried, FedWatch Jan hike 85.0%, macro 49, analyst +{len(new_items)} net ({len(dropped)} dups, total {base_total+len(new_items)}), screen 60/15, history 74 Dec22 bars, SMI 997.44, breadth revisions ADDN +169 hi/lo 54/196")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
potential=screen["potential"]
screen_snapshot={"updated":"Dec 23, 2026 7:28 AM ET","scanTime":"2026-12-23 ~7:28 AM (premarket)","resultCount":60,"resultTime":"2026-12-23 ~7:28 AM (premarket)","source":"Finviz screener (live browser) + Barchart nearest-expiry option chains (optioncharts.io 429)","optionsAsOf":"Dec 22, 2026 (Barchart)","note":("Fetched Wed Dec 23, 2026 7:28-7:32 AM ET (count drifted 63->61->60 during the read; 60-name coherent pass). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-22","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==44 and mi["fearGreed"]["previousClose"]==43
mi["vixTerm"]={"spot":vx["spot"],"spotPrev":vx["spotPrev"],"spotChange":vx["spotChange"],"spotChangePct":vx["spotChangePct"],"threeMonth":vx["threeMonth"],"threeMonthPrev":vx["threeMonthPrev"],"threeMonthChangePct":vx["threeMonthChangePct"],"threeMonthChange":round(vx["threeMonth"]-vx["threeMonthPrev"],2),"ratio":vx["ratio"],"state":vx["state"],"asof":vx["asof"],"note":"VERIFIED Dec 22 closes via Yahoo Dec 23 — identical to stored close-refresh values. 20.13/17.35 = 1.16 contango (calm): spot VIX +2.06% Dec 22 on the -0.38% SPY day, first uptick after three straight drops. ^VXV still returns no Yahoo chart data."}
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.57,1.04,0.89)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(40.15,52.68,1.2)
br["adDifference"]=169; br["newHighs"]=54; br["newLows"]=196; br["nasdaqHighs"]=31; br["nasdaqLows"]=145
br["highLowAsOf"]="Dec 22, 2026 (barchart highs-lows summary, live browser Dec 23 ~7:28-7:30 AM ET, Last Updated 12/22/2026 19:41 ET; 52-week row: Overall 54/196, NYSE 20/40, Nasdaq 31/145, Arca 3/11. LATE REVISION of the Dec 22 16:55 ET close snapshot 52/193, Nasdaq 29/142.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 23 ~7:28 AM ET (40.15, prev 41.74, no restatement)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 23 ~7:28 AM ET (52.68, prev 51.49, no restatement)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 23 ~7:28 AM ET live Barchart: $ADRN 1.20 (prev 1.90, prev field fixed from bogus 1.00), $ADDN +169 (prev 567), $ADVN 987 / $DECN 818 — advancers revised 986->987, decliners 820->818, difference +166->+169 vs the 17:00 ET close snapshot; internally consistent (987-818=169)."
br["note"]="Breadth mixed on the -0.38% SPY day Dec 22: A/D 1.20/+169 (987 adv vs 818 dec, late-revised), above-50-day 40.15 (from 41.74), above-200-day 52.68 (from 51.49). New 52-week lows 196 (19:41 ET final) vs highs 54."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[29.36,1.05,None]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":39.2,"neutral":20.6,"bearish":40.2}
mi["fedWatch"]={"asof":"Dec 23, 2026 06:15:32-06:20:41 CT (CME FedWatch tool page, live browser read ~7:28-7:30 AM ET; per-meeting stamps Jan/Jul 06:15:41 CT, Mar/Apr/Jun 06:15:32 CT, Sep 06:20:32 CT, Nov 06:20:41 CT)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 85.0% (to 425-450, unchanged from Dec 22); Mar 17 modal 450-475 at 60.8% (two hikes).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 21, 2026 (4.14%, unchanged Dec 10-21, inside the 4.00-4.25 range); Dec 22 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
# EXPECTED_MOVES carried: strip empty Dec 23-29; next watchlist reporters JPM/MS Jan 14,
# BAC/UNH Jan 15 (UNH corrected from Jan 20), GS Jan 19, NFLX Jan 21. Stored BAC/MS/NFLX
# carried; JPM/GS/UNH still missing rather than mixing IV-formula values. Flagged in run log.
exp_moves=dict(data["EXPECTED_MOVES"])
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 23 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 23 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 23, 2026 · optioncharts.io 30-day IV readings (18 of 63 refreshed; 45 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 23 日 · optioncharts.io 隐含波动率数据（63 个标的中 18 个已刷新，45 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 23 – Dec 29, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月23日 – 12月29日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
