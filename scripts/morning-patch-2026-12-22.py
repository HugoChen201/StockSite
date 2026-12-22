#!/usr/bin/env python3
"""Morning-refresh patch builder Tue 2026-12-22. Collectors in hidden_files *_2026-12-22.json.
Screen 59/15 ranked IMAX 74 (live browser 7:35-7:37 ET, count drifted 54->59; optioncharts chains,
Nasdaq API timed out). IV 62/63 refreshed (SQ 404). Analyst +22 (all 58 checkable, no 429).
Internals Dec 21 finals; F&G 40 Fear (Dec 18 restated 40.43->44.49), P/C 0.57/0.87/0.76, AAII carried,
flows carried Dec 18 session; FedWatch fresh Dec 22 Jan hike 85.0%; breadth late revisions applied."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-22.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-22.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-22.json").read_text())
ivd=json.loads((HID/"iv_2026-12-22.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-22.json").read_text())
yahoo=json.loads((HID/"history_2026-12-22.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-22.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-22.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-21" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-996.94)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 21","value":996.94}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(17.0,19.89,1.17)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert carried==["SQ"]
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==46 and all(e["date"]>="2026-12-22" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
assert screen["resultCount"]==59 and len(screen["potential"])==15 and len(screen["excluded"])==44
assert set(screen["tickers"])=={p["ticker"] for p in screen["potential"]}|{x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c=p["components"]
    assert c["relativeVolume"]+c["distanceFromHigh"]+c["optionLiquidity"]+c["catalyst"]+c["trendStructure"]==p["score"],p["ticker"]
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"]-yahoo["bars"][p["ticker"]]["c"])<0.02,(p["ticker"],p["price"],yahoo["bars"][p["ticker"]]["c"])
        assert p["volume"]==yahoo["bars"][p["ticker"]]["v"],p["ticker"]
assert [p["score"] for p in screen["potential"]]==sorted([p["score"] for p in screen["potential"]],reverse=True)
for s in yahoo["sectorBreadth"]: assert abs(s["close"]/s["previous"]-1-s["change"])<0.002,s
assert len(yahoo["sectorBreadth"])==10
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(41.74,51.49,1.90,567)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2163
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]==22,(len(new_items),len(dropped))
assert all(it["date"]<="2026-12-22" for it in new_items)
notes.append(f"validation ok: IV 62 fresh/1 carried, FedWatch Jan hike 85.0%, macro 46, analyst +{len(new_items)} net ({len(dropped)} dups, total {base_total+len(new_items)}), screen 59/15, history 74 Dec21 bars, SMI 996.94, breadth revisions ADDN +567 hi/lo 79/186")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
potential=screen["potential"]
screen_snapshot={"updated":"Dec 22, 2026 7:35 AM ET","scanTime":"2026-12-22 ~7:35 AM (premarket)","resultCount":59,"resultTime":"2026-12-22 ~7:35 AM (premarket)","source":"Finviz screener (live browser) + optioncharts.io option chains (Nasdaq API timed out)","optionsAsOf":"Dec 21, 2026 (optioncharts.io)","note":("Fetched Tue Dec 22, 2026 7:35-7:37 AM ET (count drifted 54->59 during the read; 59-name coherent pass). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-21","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==40 and mi["fearGreed"]["previousClose"]==44
mi["vixTerm"]={"spot":vx["spot"],"spotPrev":vx["spotPrev"],"spotChange":vx["spotChange"],"spotChangePct":vx["spotChangePct"],"threeMonth":vx["threeMonth"],"threeMonthPrev":vx["threeMonthPrev"],"threeMonthChangePct":vx["threeMonthChangePct"],"threeMonthChange":round(vx["threeMonth"]-vx["threeMonthPrev"],2),"ratio":vx["ratio"],"state":vx["state"],"asof":vx["asof"],"note":"VERIFIED Dec 21 closes via Yahoo Dec 22 — identical to stored close-refresh values. 19.89/17.00 = 1.17 contango (calm): spot VIX -2.24% Dec 21 on the +0.56% SPY day, third straight drop. ^VXV still returns no Yahoo chart data."}
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.57,0.87,0.76)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(41.74,51.49,1.9)
br["adDifference"]=567; br["newHighs"]=79; br["newLows"]=186; br["nasdaqHighs"]=56; br["nasdaqLows"]=137
br["highLowAsOf"]="Dec 21, 2026 (barchart highs-lows summary, live browser Dec 22 7:32-7:33 AM ET, Last Updated 12/21/2026 19:42 ET; 52-week row: Overall 79/186, NYSE 21/35, Nasdaq 56/137, Arca 2/14. LATE REVISION of the Dec 21 16:58 ET close snapshot 75/185, Nasdaq 52/135, Arca 2/15.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 22 ~7:32 AM ET (41.74, prev 41.74, 18:13 ET stamp, no restatement)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 22 ~7:32 AM ET (51.49, prev 50.09, 18:13 ET stamp, no restatement)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 22 ~7:32 AM ET live Barchart (18:18 ET stamps): $ADRN 1.90 (prev 2.43), $ADDN +567 (prev 758), $ADVN 1,191 / $DECN 624 — decliners revised 626->624 and difference +565->+567 vs the 17:00 ET close snapshot; internally consistent (1191-624=567)."
br["note"]="Breadth held up on the +0.56% SPY day Dec 21: A/D 1.90/+567 (1,191 adv vs 624 dec, late-revised), above-50-day 41.74 (unch), above-200-day 51.49 (from 50.09). New 52-week lows 186 (19:42 ET final, from 160) vs highs 79."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[5.03,0.5,None]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":39.2,"neutral":20.6,"bearish":40.2}
mi["fedWatch"]={"asof":"Dec 22, 2026 06:19:27-06:24:28 CT (CME FedWatch tool page, live browser read 7:34-7:35 AM ET; per-contract stamps Jan/Mar 06:19:27 CT, Jun/Jul/Nov 06:20:31 CT, Apr/Sep 06:24:28 CT)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 85.0% (to 425-450, up from 82.7% Dec 21); Mar 17 modal 450-475 at 62.6% (two hikes).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 18, 2026 (4.14%, unchanged Dec 10-18, inside the 4.00-4.25 range); Dec 21 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
# EXPECTED_MOVES carried: strip empty Dec 22-28; next watchlist reporters JPM/MS Jan 14,
# BAC Jan 15, GS Jan 19, UNH Jan 20. Stored BAC/MS carried; JPM/GS/UNH still missing rather
# than mixing IV-formula values with stored expiry-table moves. Flagged in run log.
exp_moves=dict(data["EXPECTED_MOVES"])
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 22 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 22 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 22, 2026 · optioncharts.io 30-day IV readings (62 of 63 refreshed; 1 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 22 日 · optioncharts.io 隐含波动率数据（63 个标的中 62 个已刷新，1 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 22 – Dec 28, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月22日 – 12月28日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
