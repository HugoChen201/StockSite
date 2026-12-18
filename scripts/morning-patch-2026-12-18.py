#!/usr/bin/env python3
"""Morning-refresh patch builder Fri 2026-12-18. Collectors in hidden_files *_2026-12-18.json.
Screen 50/15 ranked MRNA 88 (live browser 7:34-7:35 ET premarket, optioncharts Dec17 chains;
Nasdaq API timed out). IV 62/63 (SQ carried). Analyst +48 collected (14 unchecked).
Internals Dec17 finals; F&G 32 Fear (Dec16 restated 28.2), P/C 0.58/0.81/0.73, AAII carried,
flows carried Dec9; FedWatch fresh Dec18 Jan hike 84.96%; breadth highs/lows final 65/225."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-18.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-18.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-18.json").read_text())
ivd=json.loads((HID/"iv_2026-12-18.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-18.json").read_text())
yahoo=json.loads((HID/"history_2026-12-18.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-18.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-18.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-17" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-996.81)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 17","value":996.81}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(20.38,22.01,1.08)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert set(carried)=={"SQ"}
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==45 and all(e["date"]>="2026-12-18" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
assert screen["resultCount"]==50 and len(screen["potential"])==15 and len(screen["excluded"])==35
assert set(screen["tickers"])=={p["ticker"] for p in screen["potential"]}|{x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c=p["components"]
    assert c["relativeVolume"]+c["distanceFromHigh"]+c["optionLiquidity"]+c["catalyst"]+c["trendStructure"]==p["score"],p["ticker"]
    assert p["optionExpiry"]=="Dec 18, 2026"
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"]-yahoo["bars"][p["ticker"]]["c"])<0.02,(p["ticker"],p["price"],yahoo["bars"][p["ticker"]]["c"])
        assert p["volume"]==yahoo["bars"][p["ticker"]]["v"],p["ticker"]
assert [p["score"] for p in screen["potential"]]==sorted([p["score"] for p in screen["potential"]],reverse=True)
for s in yahoo["sectorBreadth"]: assert abs(s["close"]/s["previous"]-1-s["change"])<0.002,s
assert len(yahoo["sectorBreadth"])==10
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(34.39,47.51,4.51,1161)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2105
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]==48,(len(new_items),len(dropped))
assert all(it["date"]<="2026-12-18" for it in new_items)
notes.append(f"validation ok: IV 62 fresh/1 carried, FedWatch Jan hike 84.96%, macro 45, analyst +{len(new_items)} net ({len(dropped)} dups, total {base_total+len(new_items)}), screen 50/15, history 74 Dec17 bars, SMI 996.81, breadth highs/lows final 65/225")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
potential=screen["potential"]
screen_snapshot={"updated":"Dec 18, 2026 7:35 AM ET","scanTime":"2026-12-18 ~7:35 AM (premarket)","resultCount":50,"resultTime":"2026-12-18 ~7:35 AM (premarket)","source":"Finviz screener (live browser) + optioncharts.io option chains (Nasdaq API timed out)","optionsAsOf":"Dec 17, 2026 (optioncharts.io)","note":("Fetched Fri Dec 18, 2026 7:34-7:35 AM ET (count churned 45->44->46->49->50 premarket; coherent supplied set 50 tickers). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-17","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==32
mi["vixTerm"]={"spot":vx["spot"],"spotPrev":vx["spotPrev"],"spotChange":vx["spotChange"],"spotChangePct":vx["spotChangePct"],"threeMonth":vx["threeMonth"],"threeMonthPrev":vx["threeMonthPrev"],"threeMonthChangePct":vx["threeMonthChangePct"],"threeMonthChange":round(vx["threeMonth"]-vx["threeMonthPrev"],2),"ratio":vx["ratio"],"state":vx["state"],"asof":vx["asof"],"note":"VERIFIED Dec 17 closes via Yahoo Dec 18 — identical to stored close-refresh values. 22.01/20.38 = 1.08 contango (calm): spot VIX -14.26% Dec 17 on the +3.30% SPY rally. ^VXV still returns no Yahoo chart data."}
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.58,0.81,0.73)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"],br["adDifference"])==(34.39,47.51,4.51,1160)
br["adDifference"]=1161
br["newHighs"]=65; br["newLows"]=225; br["nasdaqHighs"]=49; br["nasdaqLows"]=138
br["highLowAsOf"]="Dec 17, 2026 (barchart highs-lows summary, live browser Dec 18 7:29-7:31 AM ET, Last Updated 12/17/2026 19:41 ET; 52-week row: Overall 65/225, NYSE 14/77, Nasdaq 49/138, Arca 2/10. CORRECTS stored 65/203, Nasdaq 49/125 from Dec 17 17:00 ET close snapshot.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 18 ~7:30 AM ET (34.39, prev 28.03)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 18 ~7:30 AM ET (47.51, prev 43.73)."
br["advanceDeclineAsOf"]+=" CORRECTED live Barchart Dec 18 ~7:30 AM ET ($ADRN 4.51, $ADDN +1,161, $ADVN 1,491/$DECN 330; stored close snapshot had +1,160 on 1,490 advancers)."
br["note"]="Breadth repaired sharply on the +3.30% SPY rally Dec 17: A/D 4.51/+1,161 (1,491 adv vs 330 dec), above-50-day 34.39 (from 28.03), above-200-day 47.51 (from 43.73). New 52-week lows collapsed to 225 (from 637, 19:41 ET final summary) vs highs 65, but lows still outnumber highs."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[-1.67,2.05,0.39]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":39.2,"neutral":20.6,"bearish":40.2}
mi["fedWatch"]={"asof":"Dec 18, 2026 06:20:33 CT (CME FedWatch tool page, live browser read 7:31-7:32 AM ET)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 84.96% (to 425-450, up from 82.7% Dec 17); Mar 17 modal 450-475 at 54.96% (two hikes).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 16, 2026 (4.14%, unchanged Dec 10-16, inside the 4.00-4.25 range); Dec 17 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
exp_moves=dict(data["EXPECTED_MOVES"])
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 18 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 18 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 18, 2026 · optioncharts.io 30-day IV readings (62 of 63 refreshed; 1 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 18 日 · optioncharts.io 隐含波动率数据（63 个标的中 62 个已刷新，1 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 18 – Dec 24, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月18日 – 12月24日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
