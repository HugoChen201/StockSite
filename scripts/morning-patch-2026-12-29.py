#!/usr/bin/env python3
"""Morning-refresh patch builder Tue 2026-12-29. Collectors in hidden_files *_2026-12-29.json.
Screen: Finviz Dec 29 premarket, count drifted 47-51, snapshot 47 at 7:32-7:33 AM ET;
ranked fields Dec 28 close (Yahoo) + Barchart nearest-expiry chains Dec 28.
IV 17/63 refreshed, 46 carried (optioncharts 429). Analyst +2 net (stockanalysis 429, NBIS
Cantor Dec 28 dropped as redated duplicate of stored Dec 21). Internals Dec 28 finals:
F&G 52 confirmed, P/C NEW 0.62/0.95/0.85, AAII/flows carried, EFFR Dec 25; FedWatch fresh
Dec 29 06:15:42 CT Jan hike 82.67% unchanged; breadth late revisions ADRN 0.81/ADDN -178,
52wk 40/170."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"; HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-29.json").read_text())
ivd=json.loads((HID/"iv_2026-12-29.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-29.json").read_text())
yahoo=json.loads((HID/"history_2026-12-29.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-29.json").read_text())
scr=json.load(open("/tmp/screen_yahoo.json"))
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-28" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.25)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 28","value":997.25}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(15.43,18.25,1.18),vx
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert len(carried)==46,len(carried)
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
macro=em["macro"]; assert len(macro)==54 and all(e["date"]>="2026-12-29" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
fed_meetings=[
 {"decision":"Jan 27, 2027","outcomes":[{"label":"400-425","pct":17.33},{"label":"425-450","pct":82.67},{"label":"450-475","pct":0.0},{"label":"475-500","pct":0.0}]},
 {"decision":"Mar 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":42.05},{"label":"450-475","pct":57.95},{"label":"475-500","pct":0.0}]},
 {"decision":"Apr 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":1.33},{"label":"450-475","pct":98.67},{"label":"475-500","pct":0.0}]},
 {"decision":"Jun 9, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":60.83},{"label":"475-500","pct":39.17}]},
 {"decision":"Jul 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":45.33},{"label":"475-500","pct":54.67}]},
 {"decision":"Sep 15, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":43.33},{"label":"475-500","pct":56.67}]},
 {"decision":"Nov 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":61.79},{"label":"475-500","pct":38.21}]},
]
for m in fed_meetings: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fed_meetings]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
json.dump({"currentTarget":"400-425","asof":"Dec 29, 2026 06:15:42 CT (CME FedWatch aggregated table, live browser read 7:30-7:33 AM ET)","effrShown":None,"meetings":fed_meetings},open(HID/"fedwatch_2026-12-29.json","w"),indent=1)
json.dump({"above50":51.68,"above50PrevShown":52.28,"above200":58.44,"above200PrevShown":58.25,"adRatio":0.81,"adDifference":-178,"advancers":None,"decliners":None,"highs":{"overall":40,"nyse":19,"nasdaq":21,"arca":0},"lows":{"overall":170,"nyse":22,"nasdaq":138,"arca":10},"asof":"Dec 28, 2026 finals rechecked live Barchart Dec 29 ~7:30 AM ET; S5FI 51.68/S5TH 58.44 unchanged, prev closes 52.28/58.25 match stored Dec 24; LATE REVISIONS vs Dec 28 close snapshot: $ADRN 0.82->0.81, $ADDN -177->-178, 52wk highs 38->40 (Nasdaq 19->21), lows 172->170 (Nasdaq 140->138), highs-lows summary Last Updated 12/28/2026 19:37 ET."},open(HID/"breadth_2026-12-29.json","w"),indent=1)
META={
"NLST":("Netlist Inc","Semiconductors","2.43B"),"YOU":("Clear Secure Inc","Software - Application","7.82B"),
"BSP":("Bending Spoons","Software - Application","28.36B"),"COP":("ConocoPhillips","Oil & Gas E&P","164.12B"),
"TDG":("Transdigm Group Incorporated","Aerospace & Defense","71.46B"),"MCO":("Moody's Corp","Financial Data & Stock Exchanges","84.41B"),
"INSW":("International Seaways","Oil & Gas Midstream","5.75B"),"FRO":("Frontline","Oil & Gas Midstream","11.63B"),
"RBLX":("Roblox Corp","Electronic Gaming & Multimedia","56.25B"),"GNRC":("Generac Holdings Inc","Specialty Industrial Machinery","14.30B"),
"CMCSA":("Comcast Corp","Telecom Services","98.11B"),"SNOW":("Snowflake Inc","Software - Application","108.13B"),
"VLO":("Valero Energy Corp","Oil & Gas Refining & Marketing","103.16B"),"PSX":("Phillips 66","Oil & Gas Refining & Marketing","100.11B"),
"HTGC":("Hercules Capital Inc","Asset Management","3.08B"),"NOVT":("Novanta Inc","Scientific & Technical Instruments","5.51B"),
"APP":("AppLovin Corp","Advertising","165.64B"),"ISRG":("Intuitive Surgical Inc","Medical Instruments & Supplies","151.31B"),
"IBM":("International Business Machines Corp","Information Technology Services","267.30B"),"JCI":("Johnson Controls International plc","Building Products & Equipment","86.33B")}
OPT={
"NLST":("2027-01-15",3960,1301,16,16,"Dec 29 headline: memory underdog crushed MU/WDC/DRAM in 2026, Street sees another 140% upside (Stocktwits); +17.04% Dec 28"),
"YOU":("2027-01-15",168,7558,7,11,"Dec 23 IBD: airport-security stock forms bullish chart as company expands beyond travel; +6.54% Dec 28"),
"BSP":("2027-01-15",781,40525,11,8,"No direct catalyst seen (Dec 24 Stocktwits IPO-year piece); +4.16% Dec 28, deep OI"),
"COP":("2026-12-31",1325,5106,13,9,"Dec 28 energy-sector headline; +1.02% Dec 28, closest to 52-week high in screen"),
"TDG":("2027-01-15",1076,1540,13,10,"Dec 23: Extant Aerospace completed Woodward product-lines acquisition; +0.45% Dec 28"),
"MCO":("2027-01-15",434,7383,10,8,"No fresh catalyst seen (Dec 18 headline); +0.12% Dec 28"),
"INSW":("2027-01-15",117,1681,7,9,"Dec 19: 7 tanker stocks to watch in 2027; +1.88% Dec 28"),
"FRO":("2027-01-15",757,41301,11,8,"No fresh catalyst seen (Nov 30 OPEC+ piece); +1.50% Dec 28, deep OI"),
"RBLX":("2026-12-31",7848,27107,17,9,"No fresh catalyst seen in headline scan; +1.12% Dec 28, deep chain"),
"GNRC":("2026-12-31",668,2892,11,12,"Dec 24 Barron's: Generac jumps on two catalysts that could drive 2027 gains; +1.11% Dec 28"),
"CMCSA":("2026-12-31",1496,9584,14,9,"Dec 28 headline (Versant stake follow-through); +0.62% Dec 28"),
"SNOW":("2026-12-31",6722,14010,17,8,"No fresh catalyst seen (Dec 18 headline); +1.29% Dec 28, deep chain"),
"VLO":("2026-12-31",1006,2128,12,8,"Dec 27 headline, no direct catalyst; +0.15% Dec 28"),
"PSX":("2026-12-31",238,1103,8,8,"Dec 27 headline, no direct catalyst; +0.45% Dec 28"),
"HTGC":("2027-01-15",27,7131,4,9,"Dec 2: S&P BBB- investment-grade rating; +0.81% Dec 28 but thin chain volume (27)"),
"NOVT":("2027-01-15",3,77,2,9,"Dec 14: JPM Healthcare Conference Jan 13 presentation; +2.48% Dec 28 but chain essentially dead (3 contracts)"),
"APP":("2026-12-31",4073,10718,16,8,"Dec 27 Fortune creator-economy piece; -1.30% Dec 28 despite premarket screen membership"),
"ISRG":("2026-12-31",976,2932,11,7,"No fresh catalyst seen (Dec 14 headline); -0.43% Dec 28"),
"IBM":("2026-12-31",10117,15407,18,10,"Dec 28 quantum/lunar helium-3 piece (Daily Upside); -0.96% Dec 28 but deepest chain in screen"),
"JCI":("2026-12-31",61,648,5,8,"No fresh catalyst seen (Dec 15 headline); -0.24% Dec 28, thin chain")}
def rel_score(r): return min(20,round(4+8*r))
def dist_score(d): return max(2,round(20-max(0,abs(d)-10)*0.55))
def trend_score(d): return 16 if abs(d)<15 else 15 if abs(d)<20 else 13 if abs(d)<30 else 11
potential=[]
for t,(exp,vol,oi,olq,cat,ctext) in OPT.items():
    s=scr[t]; assert s["date"]=="2026-12-28",t
    comp={"relativeVolume":rel_score(s["relVol"]),"distanceFromHigh":dist_score(s["distHighPct"]),"optionLiquidity":olq,"catalyst":cat,"trendStructure":trend_score(s["distHighPct"])}
    comp.update({"relVol":comp["relativeVolume"],"distHigh":comp["distanceFromHigh"],"optLiq":olq,"trend":comp["trendStructure"]})
    why=(f"{ctext}: {s['changePct']:+.2f}% Dec 28 on {s['relVol']:.2f}x relative volume, {abs(s['distHighPct']):.1f}% below its 52-week high, "
         f"screen-passed above 20/50/200-day SMAs on Finviz, Barchart nearest-expiry ({exp}) chain {vol:,} contracts / {oi:,} OI Dec 28.")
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
all_tickers=sorted(scr.keys()); assert len(all_tickers)==47
excluded=[{"ticker":p["ticker"],"reason":f"ranked below top 15 (score {p['score']})"} for p in rest]
for t in all_tickers:
    if t in OPT: continue
    s=scr[t]
    if s["changePct"]<0: r=f"down {s['changePct']:.2f}% Dec 28 (screen membership from Dec 29 premarket tick); option chain not verified"
    elif abs(s["distHighPct"])>28: r=f"{abs(s['distHighPct']):.1f}% below 52-week high; option chain not verified"
    else: r="option chain not verified in this pass; deprioritized vs verified-liquid names"
    excluded.append({"ticker":t,"reason":r})
assert len(ranked)==15 and len(excluded)==32
screen_notes=("Finviz was on Dec 29 premarket at the 7:28 AM ET read, so screen membership fluctuated on premarket ticks: "
 "47-51 during 7:28-7:36 AM ET, 47 in the 7:32-7:33 AM ET snapshot used here (ABT/AFRM/CNH/CPNG/COP/FRO/CMCSA/STT/T rotated in/out; "
 "STT premarket prints erratic on 15 shares, excluded as thin-print artifact). Ranked fields are Dec 28 close-based (Yahoo daily bars; "
 "relVol vs 63-day average volume, distance vs 52-week intraday high) with Barchart nearest-expiry option chains for the Dec 28 session. "
 "NLST ranked on +17.04% Dec 28 on 3.96x relative volume with a fresh Dec 29 headline; NOVT/HTGC excluded from top 15 on dead/thin chains "
 "despite strong Dec 28 moves.")
json.dump({"resultCount":47,"fetchTime":"Dec 29, 2026 ~7:28-7:44 AM ET (premarket membership; Dec 28 close fields)","tickers":all_tickers,
 "potential":ranked,"excluded":excluded,"notes":screen_notes},open(HID/"screen_ranked_2026-12-29.json","w"),indent=1)
json.dump({"resultCount":47,"tickers":all_tickers,"yahooDec28":scr},open(HID/"screen_list_2026-12-29.json","w"),indent=1)
notes.append("screen ranked: "+", ".join(f"{p['ticker']} {p['score']}" for p in ranked))
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2213,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        if t=="NBIS": dropped.append((t,it)); continue  # redated dup of stored Dec 21 Cantor downgrade
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)==2,(len(new_items),dropped)
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
screen_snapshot={"updated":"Dec 29, 2026 7:30 AM ET","scanTime":"2026-12-29 ~7:30 AM (premarket)","resultCount":47,
 "resultTime":"2026-12-29 ~7:33 AM (premarket, snapshot read)","source":"Finviz screener (live browser, Dec 29 premarket membership) + Yahoo Dec 28 closes + Barchart nearest-expiry option chains",
 "optionsAsOf":"Dec 28, 2026 (Barchart)","note":("Fetched Tue Dec 29, 2026 7:28-7:44 AM ET. "+screen_notes+" Excluded: "+
 "; ".join(f"{x['ticker']}: {x['reason']}" for x in excluded)+"."),
 "potential":ranked,"volumes":{p["ticker"]:p["optionVolume"] for p in ranked}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-28","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],
 "oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==52
mi["vixTerm"]["note"]+=" Morning-verified Dec 29 via Yahoo daily closes (15.43/18.25, ratio 1.18; Dec 24 prevs 14.82/18.71 confirmed)."
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.62,0.95,0.85)
br=mi["breadth"]
assert (br["above50"],br["above200"])==(51.68,58.44)
br["advanceDeclineRatio"]=0.81; br["adDifference"]=-178; br["newHighs"]=40; br["newLows"]=170; br["nasdaqHighs"]=21; br["nasdaqLows"]=138
br["highLowAsOf"]="Dec 28, 2026 (barchart highs-lows summary, live browser Dec 29 ~7:30 AM ET, Last Updated 12/28/2026 19:37 ET; 52-week row: Overall 40/170, NYSE 19/22, Nasdaq 21/138, Arca 0/10. LATE REVISION of the Dec 28 close snapshot 38/172, Nasdaq 19/140.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 29 ~7:30 AM ET (51.68 unchanged, prev close 52.28 matches stored Dec 24)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 29 ~7:30 AM ET (58.44 unchanged, prev close 58.25 matches stored Dec 24)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 29 ~7:30 AM ET live Barchart: $ADRN 0.81 (revised -0.01 from 0.82 close snapshot), $ADDN -178 (revised -1 from -177)."
br["note"]="Breadth softened on the -0.22% SPY day Dec 28: A/D 0.81/-178 (late-revised), above-50-day 51.68 (from 52.28), above-200-day 58.44 (from 58.25). New 52-week lows 170 (19:37 ET final) vs highs 40."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[1.76,-1.42,-0.47]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":25.4,"bearish":33.2}
mi["fedWatch"]={"asof":"Dec 29, 2026 06:15:42 CT (CME FedWatch aggregated table, live browser read 7:30-7:33 AM ET; same stamp for every meeting)",
 "context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 82.67% (to 425-450, unchanged from Dec 28); Mar 17 modal 450-475 at 57.95% (two hikes, up from 56.24%); Apr 28 modal 450-475 at 98.67% in the aggregated view.",
 "effr":internals["effr"]["value"],
 "effrAsOf":"FRED DFF Dec 25, 2026 (4.14%, unchanged since Dec 10, inside the 4.00-4.25 range; Dec 23-25 newly published); Dec 26-28 values not yet published as of Dec 29 check. EFFR not shown on FedWatch.",
 "meetings":fed_meetings}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
exp_moves=dict(data["EXPECTED_MOVES"])  # strip empty Dec 29-Jan 4; next TSM/JPM/MS Jan 14, BAC/UNH Jan 15, GS Jan 19, NFLX Jan 21
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 29 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 29 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 29, 2026 · optioncharts.io 30-day IV readings (17 of 63 refreshed; 46 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 29 日 · optioncharts.io 隐含波动率数据（63 个标的中 17 个已刷新，46 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 29, 2026 – Jan 4, 2027"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月29日 – 2027年1月4日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,
 "IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,
 "ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
notes.append(f"validation ok: IV 17 fresh/46 carried, FedWatch Jan hike 82.67%, macro 54, analyst +{len(new_items)} net (total {total_analyst}), screen 47/15, history 74 Dec28 bars, SMI 997.25, breadth revisions ADRN 0.81/ADDN -178 hi/lo 40/170")
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
