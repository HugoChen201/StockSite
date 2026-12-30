#!/usr/bin/env python3
"""Morning-refresh patch builder Wed 2026-12-30. Collectors in hidden_files *_2026-12-30.json.
Screen: Finviz Dec 30 premarket, 73 at 7:29/7:32 AM ET (drifted to 72 by 7:39); ranked fields
Dec 29 close (Yahoo) + Barchart nearest-expiry chains Dec 29. IV 17/63 refreshed, 46 carried
(optioncharts 429 at ARM). Analyst +3 net (stockanalysis 429). Internals Dec 29 finals:
F&G 49 confirmed, P/C NEW 0.60/0.94/0.83, AAII/flows carried, EFFR Dec 28; FedWatch fresh
Dec 30 06:20:40 CT Jan hike 84.96%; breadth late revisions ADDN -224, 52wk lows 169."""
import json, re
from pathlib import Path
REPO=Path.home()/"workspace/StockSite"; HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-30.json").read_text())
ivd=json.loads((HID/"iv_2026-12-30.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-30.json").read_text())
yahoo=json.loads((HID/"history_2026-12-30.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-30.json").read_text())
cats=json.loads((HID/"catalysts_2026-12-30.json").read_text())
scr=json.load(open("/tmp/screen_yahoo.json"))
RUN_STAMP="Dec 30, 2026 7:45 AM ET"
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-29" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.29)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 29","value":997.29}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(15.55,18.45,1.19),vx
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert len(carried)==46,len(carried)
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
macro=em["macro"]; assert len(macro)==54 and all(e["date"]>="2026-12-30" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
fed_meetings=[
 {"decision":"Jan 27, 2027","outcomes":[{"label":"400-425","pct":15.04},{"label":"425-450","pct":84.96},{"label":"450-475","pct":0.0},{"label":"475-500","pct":0.0}]},
 {"decision":"Mar 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":41.47},{"label":"450-475","pct":58.53},{"label":"475-500","pct":0.0}]},
 {"decision":"Apr 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":5.04},{"label":"450-475","pct":94.96},{"label":"475-500","pct":0.0}]},
 {"decision":"Jun 9, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":66.11},{"label":"475-500","pct":33.89}]},
 {"decision":"Jul 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":55.04},{"label":"475-500","pct":44.96}]},
 {"decision":"Sep 15, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":55.04},{"label":"475-500","pct":44.96}]},
 {"decision":"Nov 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":73.50},{"label":"475-500","pct":26.50}]},
]
for m in fed_meetings: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fed_meetings]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
json.dump({"currentTarget":"400-425","asof":"Dec 30, 2026 06:20:40 CT (CME FedWatch, live browser read 7:30-7:32 AM ET)","effrShown":None,"meetings":fed_meetings},open(HID/"fedwatch_2026-12-30.json","w"),indent=1)
json.dump({"above50":50.09,"above50PrevShown":51.68,"above200":56.85,"above200PrevShown":58.44,"adRatio":0.77,"adDifference":-224,"advancers":None,"decliners":None,"highs":{"overall":53,"nyse":19,"nasdaq":33,"arca":1},"lows":{"overall":169,"nyse":16,"nasdaq":143,"arca":10},"asof":"Dec 29, 2026 finals rechecked live Barchart Dec 30 ~7:30 AM ET; S5FI 50.09/S5TH 56.85 and ADRN 0.77 unchanged; LATE REVISIONS vs Dec 29 close snapshot: $ADDN -223->-224, 52wk lows 165->169 (Nasdaq 140->143, Arca 9->10), highs 53 unchanged, highs-lows summary Last Updated 12/29/2026 19:40 ET."},open(HID/"breadth_2026-12-30.json","w"),indent=1)
META={
"MRNA":("Moderna Inc","Biotechnology","101.72B"),"AKAM":("Akamai Technologies Inc","Software - Infrastructure","18.24B"),
"LPG":("Dorian LPG Ltd","Oil & Gas Midstream","2.21B"),"PSX":("Phillips 66","Oil & Gas Refining & Marketing","102.20B"),
"YOU":("Clear Secure Inc","Software - Application","7.99B"),"TPR":("Tapestry Inc","Luxury Goods","26.53B"),
"SEI":("Solaris Energy Infrastructure Inc","Oil & Gas Equipment & Services","5.88B"),"CEG":("Constellation Energy Corp","Utilities - Independent Power Producers","98.10B"),
"SU":("Suncor Energy Inc","Oil & Gas Integrated","80.49B"),"IBM":("International Business Machines Corp","Information Technology Services","270.12B"),
"MCD":("McDonald's Corp","Restaurants","204.82B"),"RBLX":("Roblox Corp","Electronic Gaming & Multimedia","57.04B"),
"ESLT":("Elbit Systems Ltd","Aerospace & Defense","39.46B"),"NTAP":("Netapp Inc","Software - Infrastructure","39.58B"),
"SNOW":("Snowflake Inc","Software - Application","109.03B"),"TM":("Toyota Motor Corp ADR","Auto Manufacturers","260.30B"),
"BR":("Broadridge Financial Solutions Inc","Information Technology Services","22.41B"),"PH":("Parker-Hannifin Corp","Specialty Industrial Machinery","120.97B"),
"SPCX":("Space Exploration Technologies Corp","Aerospace & Defense","2105.88B"),"TXG":("10x Genomics Inc","Medical Devices","9.82B")}
OPT={  # ticker: (expiry, vol, oi, optLiqScore)
"MRNA":("2026-12-31",43377,65201,20),"AKAM":("2026-12-31",706,2279,11),"LPG":("2027-01-15",24,585,3),
"PSX":("2026-12-31",266,1280,9),"YOU":("2027-01-15",759,7558,11),"TPR":("2026-12-31",82,504,5),
"SEI":("2027-01-15",652,44495,11),"CEG":("2026-12-31",627,4891,11),"SU":("2026-12-31",434,1301,10),
"IBM":("2026-12-31",12183,17723,18),"MCD":("2026-12-31",3483,10058,15),"RBLX":("2026-12-31",6388,27709,17),
"ESLT":("2027-01-15",9,180,2),"NTAP":("2027-01-15",160,17059,7),"SNOW":("2026-12-31",4642,15607,16),
"TM":("2027-01-15",74,6987,5),"BR":("2027-01-15",5,596,2),"PH":("2027-01-15",8,1129,2),
"SPCX":("2026-12-30",492911,52669,20),"TXG":("2027-01-15",233,3356,8)}
def rel_score(r): return min(20,round(4+8*r))
def dist_score(d): return max(2,round(20-max(0,abs(d)-10)*0.55))
def trend_score(d): return 16 if abs(d)<15 else 15 if abs(d)<20 else 13 if abs(d)<30 else 11
potential=[]
for t,(exp,vol,oi,olq) in OPT.items():
    s=scr[t]; assert s["date"]=="2026-12-29",t
    cat=cats[t]["strength"]
    comp={"relativeVolume":rel_score(s["relVol"]),"distanceFromHigh":dist_score(s["distHighPct"]),"optionLiquidity":olq,"catalyst":cat,"trendStructure":trend_score(s["distHighPct"])}
    comp.update({"relVol":comp["relativeVolume"],"distHigh":comp["distanceFromHigh"],"optLiq":olq,"trend":comp["trendStructure"]})
    why=(f"{cats[t]['headline']} ({cats[t]['source']}, {cats[t]['date']}) "
         f"{s['changePct']:+.2f}% Dec 29 on {s['relVol']:.2f}x relative volume, {abs(s['distHighPct']):.1f}% below its 52-week high, "
         f"screen-passed above 20/50/200-day SMAs on Finviz, Barchart nearest-expiry ({exp}) chain {vol:,} contracts / {oi:,} OI Dec 29.")
    potential.append({"ticker":t,"company":META[t][0],"industry":META[t][1],"score":sum(comp[k] for k in
        ["relativeVolume","distanceFromHigh","optionLiquidity","catalyst","trendStructure"]),"components":comp,
        "price":s["close"],"change":round(s["close"]-s["prevClose"],2),"changePct":s["changePct"],"day":s["changePct"],
        "volume":s["volume"],"relVolume":s["relVol"],"relativeVolume":s["relVol"],"distanceFromHigh":s["distHighPct"],
        "distanceHigh":abs(s["distHighPct"]),"nearHighPct":round(100+s["distHighPct"],2),"optionVolume":vol,"optionOI":oi,
        "frontMonthVol":vol,"frontMonthOI":oi,"marketCap":META[t][2],"trendLabel":"Above 20/50/200-day","optionExpiry":exp,
        "liquidity":"Deep" if vol>=3000 else "Liquid" if vol>=500 else "Moderate" if vol>=100 else "Thin",
        "catalyst":why,"why":why,"note":why,"setup":why,"optionsSource":f"https://www.barchart.com/stocks/quotes/{t}/options"})
potential.sort(key=lambda p:(-p["score"],-p["optionVolume"]))
ranked,rest=potential[:15],potential[15:]
all_tickers=sorted(scr.keys()); assert len(all_tickers)==73
excluded=[{"ticker":p["ticker"],"reason":f"ranked below top 15 (score {p['score']}); chain {p['optionVolume']:,} contracts Dec 29"+(" ; negative catalyst" if cats[p['ticker']]['negative'] else "")} for p in rest]
for t in all_tickers:
    if t in OPT: continue
    s=scr[t]
    if s["changePct"]<0: r=f"down {s['changePct']:.2f}% Dec 29 (screen membership from Dec 30 premarket tick); option chain not verified"
    elif abs(s["distHighPct"])>28: r=f"{abs(s['distHighPct']):.1f}% below 52-week high; option chain not verified"
    else: r="option chain not verified in this pass; deprioritized vs verified-liquid names"
    excluded.append({"ticker":t,"reason":r})
assert len(ranked)==15 and len(excluded)==58,(len(ranked),len(excluded))
screen_notes=("Finviz was on Dec 30 premarket at the 7:29 AM ET read: 73 names at 7:29 and 7:32 AM ET (no drift between reads; "
 "screener total had drifted to 72 by the 7:39 AM ET meta read, all 20 chain-checked names still present). Ranked fields are Dec 29 "
 "close-based (Yahoo daily bars; relVol vs 63-day average volume, distance vs 52-week intraday high) with Barchart nearest-expiry "
 "option chains for the Dec 29 session. MRNA ranked on the Dec 29 appeals-court ruling (+6.89%); LPG/BR/PH/ESLT excluded from top 15 "
 "on dead/thin chains (24/5/8/9 contracts), TM on thin chain plus Dec 30 Zacks downgrade; SPCX nearest expiry Dec 30 (today).")
json.dump({"resultCount":73,"fetchTime":"Dec 30, 2026 ~7:29-7:39 AM ET (premarket membership; Dec 29 close fields)","tickers":all_tickers,
 "potential":ranked,"excluded":excluded,"notes":screen_notes},open(HID/"screen_ranked_2026-12-30.json","w"),indent=1)
json.dump({"resultCount":73,"tickers":all_tickers,"yahooDec29":scr},open(HID/"screen_list_2026-12-30.json","w"),indent=1)
notes.append("screen ranked: "+", ".join(f"{p['ticker']} {p['score']}" for p in ranked))
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2215,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)==3,(len(new_items),dropped)
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
screen_snapshot={"updated":"Dec 30, 2026 7:30 AM ET","scanTime":"2026-12-30 ~7:30 AM (premarket)","resultCount":73,
 "resultTime":"2026-12-30 ~7:32 AM (premarket, snapshot read)","source":"Finviz screener (live browser, Dec 30 premarket membership) + Yahoo Dec 29 closes + Barchart nearest-expiry option chains",
 "optionsAsOf":"Dec 29, 2026 (Barchart)","note":("Fetched Wed Dec 30, 2026 7:29-7:39 AM ET. "+screen_notes+" Excluded: "+
 "; ".join(f"{x['ticker']}: {x['reason']}" for x in excluded)+"."),
 "potential":ranked,"volumes":{p["ticker"]:p["optionVolume"] for p in ranked}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-29","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],
 "oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==49
mi["vixTerm"]["note"]+=" Morning-verified Dec 30 via Yahoo daily closes (15.55/18.45, ratio 1.19; Dec 28 prevs 15.43/18.25 confirmed)."
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.60,0.94,0.83)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(50.09,56.85,0.77)
br["adDifference"]=-224; br["newHighs"]=53; br["newLows"]=169; br["nasdaqHighs"]=33; br["nasdaqLows"]=143
br["highLowAsOf"]="Dec 29, 2026 (barchart highs-lows summary, live browser Dec 30 ~7:30 AM ET, Last Updated 12/29/2026 19:40 ET; 52-week row: Overall 53/169, NYSE 19/16, Nasdaq 33/143, Arca 1/10. LATE REVISION of the Dec 29 close snapshot 53/165, Nasdaq 33/140, Arca 1/9.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 30 ~7:30 AM ET (50.09 unchanged, prev close 51.68 matches stored Dec 28)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 30 ~7:30 AM ET (56.85 unchanged, prev close 58.44 matches stored Dec 28)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 30 ~7:30 AM ET live Barchart: $ADRN 0.77 unchanged, $ADDN -224 (revised -1 from -223 close snapshot)."
br["note"]="Breadth softened further on the -0.31% SPY day Dec 29: A/D 0.77/-224 (late-revised), above-50-day 50.09 (from 51.68), above-200-day 56.85 (from 58.44). New 52-week lows 169 (19:40 ET final) vs highs 53."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[0.3,-6.6,-0.58]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":25.4,"bearish":33.2}
mi["fedWatch"]={"asof":"Dec 30, 2026 06:20:40 CT (CME FedWatch aggregated table, live browser read 7:30-7:32 AM ET; same stamp for every meeting)",
 "context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 84.96% (to 425-450, up from 82.67%); Mar 17 modal 450-475 at 58.53% (two hikes, up from 57.95%); Apr 28 modal 450-475 at 94.96% in the aggregated view.",
 "effr":internals["effr"]["value"],
 "effrAsOf":"NY Fed EFFR Dec 28, 2026 (4.14%, unchanged since Dec 10, inside the 4.00-4.25 range); Dec 29 value not yet published as of Dec 30 check. EFFR not shown on FedWatch.",
 "meetings":fed_meetings}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
exp_moves=dict(data["EXPECTED_MOVES"])  # strip empty Dec 30-Jan 5; next TSM/JPM/MS Jan 14, BAC/UNH Jan 15, GS Jan 19, NFLX Jan 21
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 30 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 30 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 30, 2026 · optioncharts.io 30-day IV readings (17 of 63 refreshed; 46 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 30 日 · optioncharts.io 隐含波动率数据（63 个标的中 17 个已刷新，46 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 30, 2026 – Jan 5, 2027"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月30日 – 2027年1月5日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,
 "IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,
 "ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
notes.append(f"validation ok: IV 17 fresh/46 carried, FedWatch Jan hike 84.96%, macro 54, analyst +{len(new_items)} net (total {total_analyst}), screen 73/15, history 74 Dec29 bars, SMI 997.29, breadth revisions ADDN -224 hi/lo 53/169")
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
