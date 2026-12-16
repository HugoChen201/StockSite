#!/usr/bin/env python3
"""Morning-refresh patch builder Wed 2026-12-16. Collectors in hidden_files *_2026-12-16.json.
Screen 50/14 ranked IQMX 74 (live browser 7:33 ET, Nasdaq Dec18 options).
IV 26/63 (429 hard stop at TSM; 37 carried). Analyst +10 partial (429, 41 unchecked).
Internals Dec15 finals; F&G restated 23->22, flows/AAII carried; FedWatch fresh
Dec16 Jan hike 80.4%; breadth A/D corrected -1132, highs/lows final 26/580."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"
HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-16.json").read_text())
fedwatch=json.loads((HID/"fedwatch_2026-12-16.json").read_text())
breadth_live=json.loads((HID/"breadth_2026-12-16.json").read_text())
ivd=json.loads((HID/"iv_2026-12-16.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-16.json").read_text())
yahoo=json.loads((HID/"history_2026-12-16.json").read_text())
screen=json.loads((HID/"screen_ranked_2026-12-16.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-16.json").read_text())
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-15" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.21)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 15","value":997.21}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(25.4,25.83,1.02)
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert len(carried)==37 and "SQ" in carried
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
for t,v in ivd["iv"].items(): assert 0<v["iv30"]<300 and 0<=v["rank"]<=150 and 0<=v["percentile"]<=100,(t,v)
assert fedwatch["currentTarget"]=="400-425" and len(fedwatch["meetings"])==7
for m in fedwatch["meetings"]: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fedwatch["meetings"]]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
macro=em["macro"]; assert len(macro)==50 and all(e["date"]>="2026-12-16" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert [(e["date"],e["ticker"],e["session"]) for e in em["earnings"]]==[("2026-12-17","MU","after close")]
assert screen["resultCount"]==50 and len(screen["potential"])==14 and len(screen["excluded"])==36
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
assert (breadth_live["above50"],breadth_live["above200"],breadth_live["adRatio"],breadth_live["adDifference"])==(26.24,43.73,0.23,-1132)
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+" ," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
assert sum(len(v) for v in data["ANALYST_REVISIONS"].values())==2019
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)+len(dropped)==analyst["totalNew"]==10
assert all(it["date"]<="2026-12-16" for it in new_items)
notes.append(f"validation ok: IV 26 fresh/37 carried (429), FedWatch Jan hike 80.4%, macro 50, analyst +{len(new_items)} net ({len(dropped)} dups, total {2019+len(new_items)}), screen 50/14, history 74 Dec15 bars, SMI 997.21, breadth corrected A/D -1132 highs/lows 26/580")
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
EXP_MOVES={"MU":(9.15,2)}
for t,(mv,_) in EXP_MOVES.items(): assert ivd["expectedMoves"][t]==mv
earn=[]
for e in em["earnings"]:
    e=dict(e); mv,dte=EXP_MOVES[e["ticker"]]
    e["expected_move"]=mv; e["move_as_of"]="Dec 16, 2026"
    e["move_method"]=f"optioncharts 2026-12-18 expiry-table Expected Move (straddle-implied; DTE {dte} from Dec 16, Dec 15 close data). NOTE: the expiry-table % drifts intraday with the live underlying."
    e["move_method_zh"]="期权到期日隐含预期波动（到期日期权组合隐含波动）"; e["as_of"]="2026-12-16"; earn.append(e)
potential=screen["potential"]
screen_snapshot={"updated":"Dec 16, 2026 7:33 AM ET","scanTime":"2026-12-16 ~7:33 AM (premarket)","resultCount":50,"resultTime":"2026-12-16 ~7:33 AM (premarket)","source":"Finviz screener (live browser) + Nasdaq option chain","optionsAsOf":"Dec 15, 2026 (Nasdaq API)","note":("Fetched Wed Dec 16, 2026 7:33 AM ET (count stable at 50; composition churned premarket — 7:28 pass had ANET/CHWY/NET instead of CHTR/CMCSA/ORKA; coherent tickers view used). "+screen["notes"]+" Excluded: "+"; ".join(f"{x['ticker']}: {x['reason']}" for x in screen["excluded"])+"."),"potential":potential,"volumes":{p["ticker"]:p["optionVolume"] for p in potential}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-15","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],"oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==22
mi["vixTerm"]={"spot":vx["spot"],"spotPrev":vx["spotPrev"],"spotChange":vx["spotChange"],"spotChangePct":vx["spotChangePct"],"threeMonth":vx["threeMonth"],"threeMonthPrev":vx["threeMonthPrev"],"threeMonthChangePct":vx["threeMonthChangePct"],"threeMonthChange":vx.get("threeMonthChange"),"ratio":vx["ratio"],"state":vx["state"],"asof":vx["asof"],"note":"VERIFIED Dec 15 closes via Yahoo Dec 16 — identical to stored close-refresh values. 25.83/25.40 = 1.02 contango (calm): spot VIX +3.21% Dec 15 on the -1.15% SPY drop. Yahoo ^VIX Dec 15 daily bar all-null; final 1m bar 25.38 corroborates stored 25.40. ^VXV still returns no Yahoo chart data."}
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.66,1.22,1.04)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(26.24,43.73,0.23)
br["adDifference"]=-1132; br["newHighs"]=26; br["newLows"]=580; br["nasdaqHighs"]=19; br["nasdaqLows"]=339
br["highLowAsOf"]="Dec 15, 2026 (barchart highs-lows Summary tab, live browser Dec 16 ~7:30 AM ET, Last Updated 12/15/2026 19:39 ET; 52-week row: Overall 26/580, NYSE 7/222, Nasdaq 19/339, Arca 0/19. CORRECTS stored 23/562, Nasdaq 17/324 from Dec 15 close snapshot.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 16 ~7:30 AM ET (26.24, prev 34.99)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 16 ~7:30 AM ET (43.73, prev 46.91)."
br["advanceDeclineAsOf"]+=" Re-confirmed live Barchart Dec 16 ~7:30 AM ET ($ADRN 0.23, $ADDN -1,132, $ADVN 343/$DECN 1,475; CORRECTS stored -1,133 / 1,476 decliners — day low/high from close snapshot)."
br["note"]="Breadth washed out on the -1.15% SPY drop Dec 15: A/D 0.23/-1,132 (343 adv vs 1,475 dec), above-50-day 26.24, above-200-day 43.73. New 52-week lows 580 vs highs 26 (19:39 ET final summary)."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[-1.67,2.05,0.39]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":22.6,"bearish":35.8}
mi["fedWatch"]={"asof":"Dec 16, 2026 06:20:37 CT (CME FedWatch tool page, live browser read 7:31-7:32 AM ET)","context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 80.4% (to 425-450, down from 82.7% Dec 15); Mar 17 modal 450-475 at 51.7% (two hikes).","effr":internals["effr"]["value"],"effrAsOf":"FRED DFF Dec 14, 2026 (4.14%, unchanged Dec 10-14, inside the 4.00-4.25 range); Dec 15 value not yet published. EFFR not shown on FedWatch.","meetings":fedwatch["meetings"]}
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
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==2019+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="14 ranked setups from the December 16 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 16 日的 Finviz 筛选，列出14个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 16, 2026 · optioncharts.io 30-day IV readings (26 of 63 refreshed; 37 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 16 日 · optioncharts.io 隐含波动率数据（63 个标的中 26 个已刷新，37 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 16 – Dec 22, 2026"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月16日 – 12月22日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,"IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":earn,"MACRO_EVENTS":macro,"ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("analyst total",total_analyst); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
