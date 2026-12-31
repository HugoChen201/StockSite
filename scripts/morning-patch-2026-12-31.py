#!/usr/bin/env python3
"""Morning-refresh patch builder Thu 2026-12-31. Collectors in hidden_files *_2026-12-31.json.
Screen: Finviz Dec 31 premarket, 32 at 7:28 AM ET, composition drift by 7:30 (DXCM in, RBLX out);
ranked fields Dec 30 close (Yahoo) + Barchart nearest-expiry chains Dec 30. IV 61/63 refreshed,
2 carried (SPY no block, SQ 404). Analyst +5 net (57/57 checkable). Internals Dec 30 finals:
F&G 44 confirmed, P/C NEW 0.63/1.08/0.98, AAII NEW week ending Dec 30 38.7/28.5/32.8, flows
carried Dec 28, EFFR Dec 29 4.14; FedWatch fresh Dec 31 06:15:46 CT Jan hike 87.26%; breadth
late revisions ADDN -1317, 52wk lows 291 (Nasdaq 218)."""
import json, re
from pathlib import Path
REPO=Path.home()/"workspace/StockSite"; HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-31.json").read_text())
ivd=json.loads((HID/"iv_2026-12-31.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-31.json").read_text())
yahoo=json.loads((HID/"history_2026-12-31.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-31.json").read_text())
cats=json.loads((HID/"catalysts_2026-12-31.json").read_text())
scr=json.load(open("/tmp/screen_yahoo.json"))
RUN_STAMP="Dec 31, 2026 7:40 AM ET"
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==89 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-30" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.59)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 30","value":997.59}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(16.82,19.12,1.14),vx
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert sorted(carried)==["SPY","SQ"],carried
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
macro=em["macro"]; assert len(macro)==52 and all(e["date"]>="2026-12-31" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
fed_meetings=[
 {"decision":"Jan 27, 2027","outcomes":[{"label":"400-425","pct":12.74},{"label":"425-450","pct":87.26},{"label":"450-475","pct":0.0},{"label":"475-500","pct":0.0}]},
 {"decision":"Mar 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":35.46},{"label":"450-475","pct":64.54},{"label":"475-500","pct":0.0}]},
 {"decision":"Apr 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":94.74},{"label":"475-500","pct":5.26}]},
 {"decision":"Jun 9, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":52.24},{"label":"475-500","pct":47.76}]},
 {"decision":"Jul 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":36.74},{"label":"475-500","pct":63.26}]},
 {"decision":"Sep 15, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":36.74},{"label":"475-500","pct":63.26}]},
 {"decision":"Nov 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":59.82},{"label":"475-500","pct":40.18}]},
]
for m in fed_meetings: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fed_meetings]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
json.dump({"currentTarget":"400-425","asof":"Dec 31, 2026 06:15:46 CT (CME FedWatch, live browser read ~7:29 AM ET)","effrShown":None,"meetings":fed_meetings},open(HID/"fedwatch_2026-12-31.json","w"),indent=1)
json.dump({"above50":42.14,"above50PrevShown":50.09,"above200":54.07,"above200PrevShown":56.85,"adRatio":0.15,"adDifference":-1317,"advancers":None,"decliners":None,"highs":{"overall":73,"nyse":24,"nasdaq":47,"arca":2},"lows":{"overall":291,"nyse":57,"nasdaq":218,"arca":16},"asof":"Dec 30, 2026 finals rechecked live Barchart Dec 31 ~7:30 AM ET; S5FI 42.14/S5TH 54.07 and ADRN 0.15 unchanged; LATE REVISIONS vs Dec 30 close snapshot: $ADDN -1319->-1317, 52wk lows 289->291 (Nasdaq 216->218), highs 73 unchanged, highs-lows summary Last Updated 12/30/2026 19:42 ET."},open(HID/"breadth_2026-12-31.json","w"),indent=1)
OPT={  # ticker: (expiry, vol, oi, optLiqScore) Barchart Dec 30 session
"FSLY":("2026-12-31",1446,3551,13),"JBS":("2027-01-15",2863,126459,14),"ABT":("2026-12-31",1666,6321,13),
"HAWK":("2027-01-15",939,4688,12),"IQMX":("2027-01-15",521,8807,11),"AKAM":("2026-12-31",966,2607,12),
"PPC":("2027-01-15",5,488,2),"LDOS":("2027-01-15",72,3015,5),"SNOW":("2026-12-31",10763,16089,18),
"NOC":("2026-12-31",41,649,4),"DKL":("2027-01-15",1,651,1),"IBM":("2026-12-31",14259,19355,19),
"CCC":("2027-01-15",1,16,1),"DXCM":("2026-12-31",168,2728,7),"SPGI":("2026-12-31",272,777,9),
"PSX":("2026-12-31",194,1453,8),"VLO":("2026-12-31",1354,2985,13),"WPM":("2026-12-31",537,2712,11),
"FLR":("2027-01-15",5052,60235,16),"HPQ":("2026-12-31",1417,11449,13)}
def rel_score(r): return min(20,round(4+8*r))
def dist_score(d): return max(2,round(20-max(0,abs(d)-10)*0.55))
def trend_score(d): return 16 if abs(d)<15 else 15 if abs(d)<20 else 13 if abs(d)<30 else 11
potential=[]
for t,(exp,vol,oi,olq) in OPT.items():
    s=scr[t]; assert s["date"]=="2026-12-30",t
    cat=cats[t]["strength"]
    comp={"relativeVolume":rel_score(s["relVol"]),"distanceFromHigh":dist_score(s["distHighPct"]),"optionLiquidity":olq,"catalyst":cat,"trendStructure":trend_score(s["distHighPct"])}
    comp.update({"relVol":comp["relativeVolume"],"distHigh":comp["distanceFromHigh"],"optLiq":olq,"trend":comp["trendStructure"]})
    why=(f"{cats[t]['headline']} ({cats[t]['source']}, {cats[t]['date']}) "
         f"{s['changePct']:+.2f}% Dec 30 on {s['relVol']:.2f}x relative volume, {abs(s['distHighPct']):.1f}% below its 52-week high, "
         f"screen-passed above 20/50/200-day SMAs on Finviz, Barchart nearest-expiry ({exp}) chain {vol:,} contracts / {oi:,} OI Dec 30.")
    potential.append({"ticker":t,"company":cats[t]["company"],"industry":cats[t]["industry"],"score":sum(comp[k] for k in
        ["relativeVolume","distanceFromHigh","optionLiquidity","catalyst","trendStructure"]),"components":comp,
        "price":s["close"],"change":round(s["close"]-s["prevClose"],2),"changePct":s["changePct"],"day":s["changePct"],
        "volume":s["volume"],"relVolume":s["relVol"],"relativeVolume":s["relVol"],"distanceFromHigh":s["distHighPct"],
        "distanceHigh":abs(s["distHighPct"]),"nearHighPct":round(100+s["distHighPct"],2),"optionVolume":vol,"optionOI":oi,
        "frontMonthVol":vol,"frontMonthOI":oi,"marketCap":cats[t]["marketCap"],"trendLabel":"Above 20/50/200-day","optionExpiry":exp,
        "liquidity":"Deep" if vol>=3000 else "Liquid" if vol>=500 else "Moderate" if vol>=100 else "Thin",
        "catalyst":why,"why":why,"note":why,"setup":why,"optionsSource":f"https://www.barchart.com/stocks/quotes/{t}/options"})
potential.sort(key=lambda p:(-p["score"],-p["optionVolume"]))
eligible=[p for p in potential if p["optionVolume"]>=100]; assert len(eligible)==15,len(eligible)
ranked=eligible; rest=[p for p in potential if p not in ranked]
all_tickers=sorted(scr.keys()); assert len(all_tickers)==32
excluded=[{"ticker":p["ticker"],"reason":f"thin/dead chain excluded from top 15 (score {p['score']}); chain {p['optionVolume']:,} contracts Dec 30"+(" ; negative catalyst" if cats[p['ticker']]['negative'] else "")} for p in rest]
for t in all_tickers:
    if t in OPT: continue
    s=scr[t]
    if s["changePct"]<0: r=f"down {s['changePct']:.2f}% Dec 30 (screen membership from Dec 31 premarket tick); option chain not verified"
    elif abs(s["distHighPct"])>28: r=f"{abs(s['distHighPct']):.1f}% below 52-week high; option chain not verified"
    else: r="option chain not verified in this pass; deprioritized vs verified-liquid names"
    excluded.append({"ticker":t,"reason":r})
assert len(ranked)==15 and len(excluded)==17,(len(ranked),len(excluded))
screen_notes=("Finviz was on Dec 31 premarket at the 7:28 AM ET read: 32 names; by the 7:30 AM ET recheck count was still 32 "
 "but composition had drifted (DXCM entered, RBLX dropped) — snapshot uses the 7:30 list. Ranked fields are Dec 30 close-based "
 "(Yahoo daily bars; relVol vs 63-day average volume, distance vs 52-week intraday high) with Barchart nearest-expiry option "
 "chains for the Dec 30 session. ABT ranked on the CMS Cologuard reimbursement raise (+4.17% Dec 30); PPC/DKL/CCC excluded "
 "from top 15 on dead chains (5/1/1 contracts; CCC capped by $7.75 take-private), NOC/LDOS thin (41/72).")
json.dump({"resultCount":32,"fetchTime":"Dec 31, 2026 ~7:28-7:30 AM ET (premarket membership; Dec 30 close fields)","tickers":all_tickers,
 "potential":ranked,"excluded":excluded,"notes":screen_notes},open(HID/"screen_ranked_2026-12-31.json","w"),indent=1)
json.dump({"resultCount":32,"tickers":all_tickers,"yahooDec30":scr},open(HID/"screen_list_2026-12-31.json","w"),indent=1)
notes.append("screen ranked: "+", ".join(f"{p['ticker']} {p['score']}" for p in ranked))
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2218,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)==5,(len(new_items),dropped)
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
screen_snapshot={"updated":"Dec 31, 2026 7:30 AM ET","scanTime":"2026-12-31 ~7:30 AM (premarket)","resultCount":32,
 "resultTime":"2026-12-31 ~7:30 AM (premarket, snapshot read)","source":"Finviz screener (live browser, Dec 31 premarket membership) + Yahoo Dec 30 closes + Barchart nearest-expiry option chains",
 "optionsAsOf":"Dec 30, 2026 (Barchart)","note":("Fetched Thu Dec 31, 2026 7:28-7:30 AM ET. "+screen_notes+" Excluded: "+
 "; ".join(f"{x['ticker']}: {x['reason']}" for x in excluded)+"."),
 "potential":ranked,"volumes":{p["ticker"]:p["optionVolume"] for p in ranked}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-30","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==89,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
mi["fearGreed"]=internals["fearGreed"]; assert mi["fearGreed"]["value"]==44
mi["vixTerm"]["note"]+=" Morning-verified Dec 31 via Yahoo daily closes (16.82/19.12, ratio 1.14; Dec 29 prevs 15.55/18.45 confirmed)."
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.63,1.08,0.98)
br=mi["breadth"]
assert (br["above50"],br["above200"],br["advanceDeclineRatio"])==(42.14,54.07,0.15)
br["adDifference"]=-1317; br["newHighs"]=73; br["newLows"]=291; br["nasdaqHighs"]=47; br["nasdaqLows"]=218
br["highLowAsOf"]="Dec 30, 2026 (barchart highs-lows summary, live browser Dec 31 ~7:30 AM ET, Last Updated 12/30/2026 19:42 ET; 52-week row: Overall 73/291, NYSE 24/57, Nasdaq 47/218, Arca 2/16. LATE REVISION of the Dec 30 close snapshot 73/289, Nasdaq 47/216.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 31 ~7:30 AM ET (42.14 unchanged, prev close 50.09 matches stored Dec 29)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 31 ~7:30 AM ET (54.07 unchanged, prev close 56.85 matches stored Dec 29)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 31 ~7:30 AM ET live Barchart: $ADRN 0.15 unchanged (prev close 0.77 matches stored Dec 29), $ADDN -1317 (revised +2 from -1319 close snapshot)."
br["note"]="Breadth deteriorated sharply on the -0.90% SPY day Dec 30: A/D 0.15/-1,317 (late-revised), above-50-day 42.14 (from 50.09), above-200-day 54.07 (from 56.85). New 52-week lows expanded to 291 (19:42 ET final) vs highs 73."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[0.3,-6.6,-0.58]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":38.7,"neutral":28.5,"bearish":32.8}
mi["fedWatch"]={"asof":"Dec 31, 2026 06:15:46 CT (CME FedWatch aggregated table, live browser read ~7:29 AM ET; same stamp for every meeting)",
 "context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 87.26% (to 425-450, up from 84.96%); Mar 17 modal 450-475 at 64.54% (two hikes, up from 58.53%); Apr 28 modal 450-475 at 94.74% in the aggregated view.",
 "effr":internals["effr"]["value"],
 "effrAsOf":"NY Fed EFFR Dec 29, 2026 (4.14%, unchanged, inside the 4.00-4.25 range; FRED DFF agrees); Dec 30 value not yet published as of Dec 31 check. EFFR not shown on FedWatch.",
 "meetings":fed_meetings}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
exp_moves=dict(data["EXPECTED_MOVES"])  # strip empty Dec 31-Jan 6; next TSM/JPM/MS Jan 14, BAC/UNH Jan 15, GS Jan 19, NFLX Jan 21
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 31 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 31 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 31, 2026 · optioncharts.io 30-day IV readings (61 of 63 refreshed; 2 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 31 日 · optioncharts.io 隐含波动率数据（63 个标的中 61 个已刷新，2 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 31, 2026 – Jan 6, 2027"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月31日 – 2027年1月6日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,
 "IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,
 "ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
notes.append(f"validation ok: IV 61 fresh/2 carried, FedWatch Jan hike 87.26%, macro 52, analyst +{len(new_items)} net (total {total_analyst}), screen 32/15, history 89 Dec30 bars, SMI 997.59, breadth revisions ADDN -1317 hi/lo 73/291")
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
