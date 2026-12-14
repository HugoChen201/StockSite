#!/usr/bin/env python3
"""Morning-refresh patch builder Mon 2026-12-14. Collectors in hidden_files *_2026-12-14.json.
Screen 83/15 ranked DAL 81 (live browser 7:28-7:29 ET, Nasdaq Dec18 options).
IV 10/63 (optioncharts 429 at META, hard stop). Analyst partial 39 (stockanalysis 429, 25 unchecked).
Internals Dec11 finals; FedWatch fresh Dec14 Jan hike 82.7%; breadth highs/lows corrected 32/433."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-14.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-14.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-14.json").read_text())
ivd=json.loads((HID/"iv_2026-12-14.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-14.json").read_text())
yahoo=json.loads((HID/"history_2026-12-14.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-14.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-14.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-11" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-998.53)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 11","value":998.53}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(23.25,24.22,1.04)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert len(carried)==53 and "SQ" in carried
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==47 and all(e["date"]>="2026-12-14" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert [(e["date"],e["ticker"],e["session"]) for e in em["earnings"]]==[("2026-12-14","ORCL","after close"),("2026-12-17","MU","after close")]
assert screen["resultCount"]==83 and len(screen["potential"])==15 and len(screen["excluded"])==68
assert set(screen["tickers"])=={p["ticker"] for p in screen["potential"]}|{x["ticker"] for x in screen["excluded"]}
for p in screen["potential"]:
    c=p["components"]
    assert c["relativeVolume"]+c["distanceFromHigh"]+c["optionLiquidity"]+c["catalyst"]+c["trendStructure"]==p["score"],p["ticker"]
    assert p["optionExpiry"]=="Dec 18, 2026"
    if p["ticker"] in yahoo["bars"]:
        assert abs(p["price"]-yahoo["bars"][p["ticker"]]["c"])<0.02,p
        assert p["volume"]==yahoo["bars"][p["ticker"]]["v"],p["ticker"]
assert [p["score"] for p in screen["potential"]]==sorted([p["score"] for p in screen["potential"]],reverse=True)
for s in yahoo["sectorBreadth"]: assert abs(s["close"]/s["previous"]-1-s["change"])<0.002,s
assert len(yahoo["sectorBreadth"])==10
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(40.35,49.10,1.03,30)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values())==1924
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]
assert all(it["date"]<="2026-12-14" for it in new_items)
notes.append(f"validation ok: IV 10 fresh/53 carried (429), FedWatch Jan hike 82.7%, macro 47, analyst +{len(new_items)} net ({len(dropped)} dups, total {1924+len(new_items)}), screen 83/15, history 74 Dec11 bars, SMI 998.53, breadth corrected highs/lows 32/433")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
EXP_MOVES={"ORCL":(14.28,4),"MU":(11.08,4)}
for t,(mv,_) in EXP_MOVES.items(): assert ivd["expectedMoves"][t]==mv
earn=[]
for e in em["earnings"]:
    e=dict(e); mv,dte=EXP_MOVES[e["ticker"]]
    e["expected_move"]=mv; e["move_as_of"]="Dec 14, 2026"
    e["move_method"]=f"optioncharts 2026-12-18 expiry-table Expected Move (straddle-implied; DTE {dte} from Dec 14, Dec 11 close data). NOTE: the expiry-table % drifts intraday with the live underlying."
    e["move_method_zh"]="期权到期日隐含预期波动（到期日期权组合隐含波动）"; e["as_of"]="2026-12-14"; earn.append(e)
potential=screen["potential"]
screen_snapshot={"updated":"Dec 14, 2026 7:29 AM ET","scanTime":"2026-12-14 ~7:29 AM (premarket)","resultCount":83,"resultTime":"2026-12-14 ~7:29 AM (premarket)","source":"Finviz screener (live browser) + Nasdaq option chain","optionsAsOf":"Dec 11, 2026 (Nasdaq API; optioncharts 429)","note":("Fetched Mon Dec 14, 2026 7:28-7:29 AM ET (count churned 84->82->83 during read). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-11","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==24
mi["vixTerm"]={"spot":vx["spot"],"spotPrev":vx["spotPrev"],"spotChange":vx["spotChange"],"spotChangePct":vx["spotChangePct"],"threeMonth":vx["threeMonth"],"threeMonthPrev":vx["threeMonthPrev"],"threeMonthChangePct":vx["threeMonthChangePct"],"threeMonthChange":vx.get("threeMonthChange"),"ratio":vx["ratio"],"state":vx["state"],"asof":vx["asof"],"note":"VERIFIED Dec 11 closes via Yahoo chart JSON Dec 14 - identical to stored close-refresh values. 24.22/23.25 = 1.04 contango (calm): spot VIX fell 11.36% Dec 11 after Dec 10 backwardation spike. ^VXV still returns no Yahoo chart data."}
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.58,1.11,0.91)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"],br["adDifference"])==(40.35,49.1,1.03,30)
br["newHighs"]=32; br["newLows"]=433; br["nasdaqHighs"]=20; br["nasdaqLows"]=269
br["highLowAsOf"]="Dec 11, 2026 (barchart highs-lows Summary tab, live browser Dec 14 ~7:31 AM ET, Last Updated 12/11/2026 19:44 ET; 52-week row: Overall 32/433, NYSE 11/139, Nasdaq 20/269, Arca 1/25. CORRECTS stored 30/417, NYSE 9/136, Nasdaq 20/256 from Dec 11 16:52 ET snapshot.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 14 ~7:31 AM ET (40.35, prev 41.31)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 14 ~7:31 AM ET (49.10, prev 50.89)."
br["advanceDeclineAsOf"]+=" Re-confirmed live Barchart Dec 14 ~7:31 AM ET ($ADRN 1.03, $ADDN +30, $ADVN 918/$DECN 888)."
br["note"]="Breadth barely repaired on the +0.25% SPY bounce Dec 11: A/D 1.03/+30 (918 adv vs 888 dec), above-50-day 40.35, above-200-day 49.10 (below half). New 52-week lows 433 vs highs 32 (19:44 ET revised summary) - lows expanded again despite the green close."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[-1.67,2.05,0.39]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":22.6,"bearish":35.8}
mi["fedWatch"]={"asof":"Dec 14, 2026 06:15-06:21 CT (CME FedWatch tool page, live browser read 7:30-7:31 AM ET)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 82.7% (to 425-450, up from 71.2% Dec 11); Mar 17 modal 450-475 at 54.4% (two hikes).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 10, 2026 (4.14%, first print inside new 4.00-4.25 range); Dec 11 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
exp_moves=dict(data["EXPECTED_MOVES"]); exp_moves.update({t:mv for t,(mv,_) in EXP_MOVES.items()})
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==1924+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 14 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 14 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 14, 2026 · optioncharts.io 30-day IV readings (10 of 63 refreshed; 53 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 14 日 · optioncharts.io 隐含波动率数据（63 个标的中 10 个已刷新，53 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 14 – Dec 20, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月14日 – 12月20日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":earn,"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
