#!/usr/bin/env python3
"""Morning-refresh patch builder Mon 2026-12-28. Collectors in hidden_files *_2026-12-28.json.
Screen: Finviz already on Dec 28 premarket (count drifted 43-51, final consistent read 43 at
~8:00 AM ET); ranked fields use Dec 24 close (Yahoo) + Barchart nearest-expiry chains Dec 24.
IV 61/63 refreshed, 2 carried (SPY, SQ). Analyst +10 net (stockanalysis 429, 15 unchecked).
Internals Dec 24 finals: F&G 54 confirmed, P/C NEW 0.44/0.74/0.61, AAII/EFFR/flows carried;
FedWatch fresh Dec 28 06:45:46 CT Jan hike 82.67%; breadth late revisions ADRN 3.65/ADDN +1032,
52wk lows 97 (Nasdaq 81)."""
import json, re
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
REPO=Path.home()/"workspace/StockSite"; HID=Path.home()/"workspace/goals/stock-watchlist-website/hidden_files"
data=json.loads((REPO/"data.json").read_text())
internals=json.loads((HID/"internals_2026-12-28.json").read_text())
ivd=json.loads((HID/"iv_2026-12-28.json").read_text())
analyst=json.loads((HID/"analyst_2026-12-28.json").read_text())
yahoo=json.loads((HID/"history_2026-12-28.json").read_text())
em=json.loads((HID/"earnings_macro_2026-12-28.json").read_text())
scr=json.load(open("/tmp/screen_yahoo.json"))
RUN_STAMP=datetime.now(ZoneInfo("America/New_York")).strftime("%b %-d, %Y %-I:%M %p ET").replace("  "," ")
notes=[f"RUN_STAMP {RUN_STAMP}"]
# --- validation of collectors
assert len(yahoo["bars"])==74 and set(yahoo["missing"])=={"SQ"}
assert all(b["d"]=="2026-12-24" for b in yahoo["bars"].values())
assert yahoo["smi"]["verified"] and abs(yahoo["smi"]["value"]-997.09)<0.01
assert data["MARKET_INTERNALS"]["smi"]["series"][-1]=={"date":"Dec 24","value":997.09}
vx=yahoo["vixTerm"]; assert (vx["spot"],vx["threeMonth"],vx["ratio"])==(14.82,18.71,1.26),vx
assert len(ivd["iv"])==63 and set(ivd["iv"])=={s["ticker"] for s in data["STOCKS"]}
carried=[c["ticker"] for c in ivd["carried"]]; assert sorted(carried)==["SPY","SQ"]
for t in carried: assert ivd["iv"][t]==data["IV_DATA"][t],t
macro=em["macro"]; assert len(macro)==52 and all(e["date"]>="2026-12-28" for e in macro)
assert [e["date"] for e in macro]==sorted(e["date"] for e in macro)
for e in macro: assert set(e)=={"category","categoryZh","date","impact","impactZh","time","title","titleZh"},e
assert em["earnings"]==[]
# --- FedWatch (live browser Dec 28, aggregated table, stamp 06:45:46 CT)
fed_meetings=[
 {"decision":"Jan 27, 2027","outcomes":[{"label":"400-425","pct":17.33},{"label":"425-450","pct":82.67},{"label":"450-475","pct":0.0},{"label":"475-500","pct":0.0}]},
 {"decision":"Mar 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":43.76},{"label":"450-475","pct":56.24},{"label":"475-500","pct":0.0}]},
 {"decision":"Apr 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":7.33},{"label":"450-475","pct":92.67},{"label":"475-500","pct":0.0}]},
 {"decision":"Jun 9, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":68.62},{"label":"475-500","pct":31.38}]},
 {"decision":"Jul 28, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":55.33},{"label":"475-500","pct":44.67}]},
 {"decision":"Sep 15, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":55.33},{"label":"475-500","pct":44.67}]},
 {"decision":"Nov 17, 2027","outcomes":[{"label":"400-425","pct":0.0},{"label":"425-450","pct":0.0},{"label":"450-475","pct":78.41},{"label":"475-500","pct":21.59}]},
]
for m in fed_meetings: assert abs(sum(o["pct"] for o in m["outcomes"])-100)<0.6,m
assert [m["decision"] for m in fed_meetings]==[m["decision"] for m in data["MARKET_INTERNALS"]["fedWatch"]["meetings"]]
json.dump({"currentTarget":"400-425","asof":"Dec 28, 2026 06:45:46 CT (CME FedWatch aggregated table, live browser read 7:59-8:00 AM ET)","effrShown":None,"meetings":fed_meetings},open(HID/"fedwatch_2026-12-28.json","w"),indent=1)
json.dump({"above50":52.28,"above50PrevShown":44.13,"above200":58.25,"above200PrevShown":54.27,"adRatio":3.65,"adDifference":1032,"advancers":None,"decliners":None,"highs":{"overall":64,"nyse":34,"nasdaq":30,"arca":0},"lows":{"overall":97,"nyse":10,"nasdaq":81,"arca":6},"asof":"Dec 24, 2026 finals rechecked live Barchart Dec 28 ~7:30-8:00 AM ET; S5FI 52.28/S5TH 58.25 unchanged (prev-close fields shown 44.13/54.27 conflict with verified Dec 23 values 46.12/55.06 - known Barchart stale-field issue, stored prevs kept); LATE REVISIONS: $ADRN 3.64->3.65, $ADDN +1031->+1032, 52wk lows 98->97 (Nasdaq 82->81), highs-lows summary Last Updated 12/24/2026 19:42 ET (was 16:58 ET snapshot)."},open(HID/"breadth_2026-12-28.json","w"),indent=1)
# --- Screen ranking
META={ # ticker: company, industry, mktcap (Finviz premarket read Dec 28 ~8:00 AM ET)
"ABT":("Abbott Laboratories","Medical Devices","187.66B"),"CHTR":("Charter Communications Inc","Telecom Services","23.80B"),
"CMCSA":("Comcast Corp","Telecom Services","97.93B"),"DG":("Dollar General Corp","Discount Stores","30.80B"),
"DPZ":("Dominos Pizza Inc","Restaurants","12.56B"),"ISRG":("Intuitive Surgical Inc","Medical Instruments & Supplies","152.10B"),
"KHC":("Kraft Heinz Co","Packaged Foods","29.21B"),"MCD":("McDonald's Corp","Restaurants","203.79B"),
"MCO":("Moody's Corp","Financial Data & Stock Exchanges","84.39B"),"MOD":("Modexus Solutions Inc","Building Products & Equipment","13.45B"),
"NOC":("Northrop Grumman Corp","Aerospace & Defense","83.89B"),"PEP":("PepsiCo Inc","Beverages - Non-Alcoholic","194.21B"),
"T":("AT&T Inc","Telecom Services","165.55B"),"TDG":("Transdigm Group Incorporated","Aerospace & Defense","70.87B"),
"TEL":("TE Connectivity plc","Electronic Components","63.29B"),"TSCO":("Tractor Supply Co","Specialty Retail","19.01B"),
"UHS":("Universal Health Services Inc","Medical Care Facilities","11.43B"),"VLO":("Valero Energy Corp","Oil & Gas Refining & Marketing","102.53B"),
"VMC":("Vulcan Materials Co","Building Materials","36.92B"),"XIFR":("XPLR Infrastructure LP","Utilities - Renewable","n/a (premarket read)")}
OPT={ # ticker: expiry, vol, OI, optLiqScore, catalystScore, catalyst text (Barchart Dec 24 + Finviz headline)
"ABT":("2026-12-31",823,4844,12,8,"No direct catalyst seen (Finviz headline Dec 18: Nyra Medical mitral-valve raise, sector-adjacent)"),
"CHTR":("2026-12-31",389,3929,10,9,"Dec 24 headline: stock outperformed competitors on a strong trading day (+2.95% Dec 24)"),
"CMCSA":("2026-12-31",1294,8906,14,11,"Versant Media rose Dec 22 after Len Blavatnik agreed to buy one-third voting stake from Roberts vehicle"),
"DG":("2026-12-31",569,1409,10,11,"Dec 24 analyst-wrap headline lists DG among analyst-favored names (but -0.81% Dec 24)"),
"DPZ":("2027-01-15",255,10124,11,8,"No direct catalyst seen (Dec 22 analyst-reports roundup)"),
"ISRG":("2026-12-31",250,2769,9,7,"No fresh catalyst seen (latest Finviz headline Dec 14)"),
"KHC":("2026-12-31",2408,49841,16,8,"No direct catalyst seen; +2.80% Dec 24 on defensive rotation"),
"MCD":("2026-12-31",3132,5764,15,13,"Dec 23 headline: 'Home Alone' deal gave McDonald's a huge week, Snoopy holiday promo also cited"),
"MCO":("2027-01-15",23,7383,7,10,"Dec 18: Moody's lifted PS Logistics outlook to positive on flatbed rate strength (ratings-business read-through)"),
"MOD":("2026-12-31",29,1572,5,6,"No fresh catalyst seen; -0.46% Dec 24, thin chain"),
"NOC":("2026-12-31",20,546,4,7,"No direct catalyst seen; thin chain (20 contracts)"),
"PEP":("2026-12-31",2098,9242,15,7,"Dec 23 headline: Varun Beverages pulled out of Dairibord deal (mild negative read-through)"),
"T":("2026-12-31",13527,19785,18,8,"Dec 23: AT&T agreed to spend at least $75M on cybersecurity to settle FCC breach probe (overhang clearing)"),
"TDG":("2027-01-15",1086,543,11,12,"Dec 23: TransDigm's Extant Aerospace completed acquisition of Woodward product lines"),
"TEL":("2027-01-15",31,5136,7,7,"No fresh catalyst seen (Dec 10 dividend declaration); thin chain volume"),
"TSCO":("2026-12-31",965,715,11,9,"Dec 24 headline: stock outperformed competitors on a strong trading day (+3.31% Dec 24)"),
"UHS":("2027-01-15",56,5563,7,7,"No fresh catalyst seen (Dec 10 beaten-down healthcare piece); highest relVol among liquid names"),
"VLO":("2026-12-31",428,1933,9,8,"No direct catalyst seen; -0.48% Dec 24 despite premarket screen membership"),
"VMC":("2027-01-15",17,4409,6,7,"Dec 11: chairman Tom Hill retirement announced; thin chain volume"),
"XIFR":("2027-01-15",13579,74764,19,12,"Ares fund agreed Dec 23-24 to take XPLR private at $11/unit cash (~100% premium); +95.64% Dec 24 to $10.78, ~2% below offer - merger-arb capped, guidance withdrawn")}
def rel_score(r): return min(20,round(4+8*r))
def dist_score(d): return max(2,round(20-max(0,abs(d)-10)*0.55))
def trend_score(d): return 16 if abs(d)<15 else 15 if abs(d)<20 else 13 if abs(d)<30 else 11
potential=[]
for t,(exp,vol,oi,olq,cat,ctext) in OPT.items():
    s=scr[t]; assert s["date"]=="2026-12-24",t
    comp={"relativeVolume":rel_score(s["relVol"]),"distanceFromHigh":dist_score(s["distHighPct"]),"optionLiquidity":olq,"catalyst":cat,"trendStructure":trend_score(s["distHighPct"])}
    comp.update({"relVol":comp["relativeVolume"],"distHigh":comp["distanceFromHigh"],"optLiq":olq,"trend":comp["trendStructure"]})
    why=(f"{ctext}: {s['changePct']:+.2f}% Dec 24 on {s['relVol']:.2f}x relative volume, {abs(s['distHighPct']):.1f}% below its 52-week high, "
         f"above 20/50/200-day SMAs, Barchart nearest-expiry ({exp}) chain {vol:,} contracts / {oi:,} OI Dec 24.")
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
all_tickers=sorted(scr.keys()); assert len(all_tickers)==43
excluded=[{"ticker":p["ticker"],"reason":f"ranked below top 15 (score {p['score']})"} for p in rest]
for t in all_tickers:
    if t in OPT: continue
    s=scr[t]
    if s["changePct"]<0: r=f"down {s['changePct']:.2f}% Dec 24 (screen membership from Dec 28 premarket tick); option chain not verified"
    elif abs(s["distHighPct"])>28: r=f"{abs(s['distHighPct']):.1f}% below 52-week high; option chain not verified"
    else: r="option chain not verified in this pass; deprioritized vs verified-liquid names"
    excluded.append({"ticker":t,"reason":r})
assert len(ranked)==15 and len(excluded)==28
screen_notes=("Finviz had already rolled to Dec 28 premarket at the 7:30 AM ET read (header 'Premarket / Mon DEC 28'), so screen membership "
 "fluctuated on premarket ticks: 48-51 at 7:29-7:46 AM ET, 43 in the final consistent read ~8:00 AM ET (AMTM/AMX/AVEX/CPRT/GEHC/HII/HWM/MIRM/PWR/SYY/XENE "
 "dropped out during the pass). Ranked fields are Dec 24 close-based (Yahoo daily bars; relVol vs 63-day average volume, distance vs 52-week intraday high) "
 "with Barchart nearest-expiry option chains for the Dec 24 session. Dec 24 was a holiday-thinned early-close session; most relVols <1.0x. "
 "XIFR ranked on verified Ares $11 cash take-private (capped ~2% below offer).")
json.dump({"resultCount":43,"fetchTime":"Dec 28, 2026 ~7:30-8:00 AM ET (premarket membership; Dec 24 close fields)","tickers":all_tickers,
 "potential":ranked,"excluded":excluded,"notes":screen_notes},open(HID/"screen_ranked_2026-12-28.json","w"),indent=1)
json.dump({"resultCount":43,"tickers":all_tickers,"yahooDec24":scr},open(HID/"screen_list_2026-12-28.json","w"),indent=1)
notes.append("screen ranked: "+ ", ".join(f"{p['ticker']} {p['score']}" for p in ranked))
# --- analyst dedupe
def norm_action(a):
    a=a.lower().replace("—","-").replace("–","-").replace("→",">").replace("$","")
    a=a.replace("maintained","maintain").replace("maintains","maintain").replace("reiterates","maintain").replace("reiterated","maintain")
    return re.sub(r"[^a-z0-9>]+"," ",a.replace(">"," > ")).strip()
stored_keys={(t,it["date"],it["firm"],norm_action(it["action"])) for t,items in data["ANALYST_REVISIONS"].items() for it in items}
base_total=sum(len(v) for v in data["ANALYST_REVISIONS"].values()); assert base_total==2203,base_total
new_items,dropped=[],[]
for t,items in analyst["new"].items():
    for it in items:
        k=(t,it["date"],it["firm"],norm_action(it["action"]))
        if k in stored_keys: dropped.append((t,it))
        else: new_items.append({"ticker":t,**it}); stored_keys.add(k)
assert len(new_items)==10 and analyst["totalNew"]==10,(len(new_items),len(dropped))
# --- build patch
iv={t:{"iv30":v["iv30"],"rank":v["rank"],"percentile":v["percentile"]} for t,v in ivd["iv"].items()}
screen_snapshot={"updated":"Dec 28, 2026 7:30 AM ET","scanTime":"2026-12-28 ~7:30 AM (premarket)","resultCount":43,
 "resultTime":"2026-12-28 ~8:00 AM (premarket, final consistent read)","source":"Finviz screener (live browser, Dec 28 premarket membership) + Yahoo Dec 24 closes + Barchart nearest-expiry option chains",
 "optionsAsOf":"Dec 24, 2026 (Barchart)","note":("Fetched Mon Dec 28, 2026 7:29-8:00 AM ET. "+screen_notes+" Excluded: "+
 "; ".join(f"{x['ticker']}: {x['reason']}" for x in excluded)+"."),
 "potential":ranked,"volumes":{p["ticker"]:p["optionVolume"] for p in ranked}}
history={t:list(b) for t,b in data["HISTORY"].items()}; appended=0
for t,bar in yahoo["bars"].items():
    if t not in history: continue
    nb={"d":"2026-12-24","o":bar["o"],"h":bar["h"],"l":bar["l"],"c":bar["c"],"v":bar["v"]}
    if nb["d"] not in {b["d"] for b in history[t]}:
        history[t]=sorted(history[t]+[nb],key=lambda b:b["d"]); appended+=1
assert appended==74,appended
mi=json.loads(json.dumps(data["MARKET_INTERNALS"]))
fg=internals["fearGreed"]
mi["fearGreed"]={"value":fg["value"],"label":fg["label"],"previousClose":fg["previousClose"],"oneWeekAgo":fg["oneWeekAgo"],
 "oneMonthAgo":fg["oneMonthAgo"],"asof":fg["asof"],"note":fg["note"],"url":data["MARKET_INTERNALS"]["fearGreed"].get("url")}
assert mi["fearGreed"]["value"]==54
mi["vixTerm"]["note"]+=" Morning-verified Dec 28 via Yahoo daily closes (14.82/18.71, ratio 1.26; Dec 23 prevs 15.68/19.16 confirmed)."
mi["putCall"]=internals["putCall"]
assert (mi["putCall"]["equity"],mi["putCall"]["index"],mi["putCall"]["total"])==(0.44,0.74,0.61)
br=mi["breadth"]
assert (br["above50"],br["above200"])==(52.28,58.25)
br["advanceDeclineRatio"]=3.65; br["adDifference"]=1032; br["newHighs"]=64; br["newLows"]=97; br["nasdaqHighs"]=30; br["nasdaqLows"]=81
br["highLowAsOf"]="Dec 24, 2026 (barchart highs-lows summary, live browser Dec 28 ~7:30-8:00 AM ET, Last Updated 12/24/2026 19:42 ET; 52-week row: Overall 64/97, NYSE 34/10, Nasdaq 30/81, Arca 0/6. LATE REVISION of the Dec 24 16:58 ET snapshot 64/98, Nasdaq 30/82.)"
br["above50AsOf"]+=" Re-confirmed live Barchart Dec 28 ~7:30 AM ET (52.28 unchanged; prev-close field shown 44.13 conflicts with verified Dec 23 value 46.12 - stale-field issue, stored prev kept)."
br["above200AsOf"]+=" Re-confirmed live Barchart Dec 28 ~7:30 AM ET (58.25 unchanged; prev-close field shown 54.27 conflicts with verified Dec 23 value 55.06 - stale-field issue, stored prev kept)."
br["advanceDeclineAsOf"]+=" LATE REVISION Dec 28 ~7:30 AM ET live Barchart: $ADRN 3.65 (revised +0.01 from 3.64 close snapshot), $ADDN +1,032 (revised +1 from +1,031); advancer/decliner counts not shown on quote pages."
br["note"]="Breadth improved further on the +0.79% SPY early-close day Dec 24: A/D 3.65/+1,032 (late-revised), above-50-day 52.28 (from 46.12), above-200-day 58.25 (from 55.06). New 52-week lows narrowed to 97 (19:42 ET final) vs highs 64."
mi["flows"]=internals["flows"]; mi["flowsAsOf"]=internals["flowsAsOf"]
assert [f["value"] for f in mi["flows"]]==[-2.29,1.94,None]
mi["aaii"]=internals["aaii"]; assert mi["aaii"]["latest"]=={"bullish":41.5,"neutral":25.4,"bearish":33.2}
mi["fedWatch"]={"asof":"Dec 28, 2026 06:45:46 CT (CME FedWatch aggregated table, live browser read 7:59-8:00 AM ET; same stamp for every meeting)",
 "context":"Current target rate 400-425 after the unanimous Dec 9 25bp hike. Jan 27 next hike 82.67% (to 425-450, down from 85.0% Dec 24); Mar 17 modal 450-475 at 56.24% (two hikes, down from 62.6%); Apr 28 modal 450-475 at 92.67% in the aggregated view.",
 "effr":internals["effr"]["value"],
 "effrAsOf":"FRED DFF Dec 22, 2026 (4.14%, unchanged Dec 10-22, inside the 4.00-4.25 range); Dec 23-27 values not yet published as of Dec 28 check. EFFR not shown on FedWatch.",
 "meetings":fed_meetings}
assert mi["fedWatch"]["effr"]==4.14
sector_breadth=[]
for s in yahoo["sectorBreadth"]:
    st={x["etf"]:x for x in data["SECTOR_BREADTH"]}[s["etf"]]
    sector_breadth.append({"etf":s["etf"],"name":st["name"],"nameZh":st["nameZh"],"change":round(s["change"]*100,2),"close":s["close"],"previous":s["previous"],"url":st["url"]})
sector_breadth.sort(key=lambda s:s["change"],reverse=True)
# EXPECTED_MOVES carried: strip empty Dec 28-Jan 3; next watchlist reporters TSM/JPM/MS Jan 14,
# BAC/UNH Jan 15, GS Jan 19, NFLX Jan 21. Stored values carried; JPM/GS/UNH/TSM moves still missing.
exp_moves=dict(data["EXPECTED_MOVES"])
analyst_revs=json.loads(json.dumps(data["ANALYST_REVISIONS"]))
for it in reversed(sorted(new_items,key=lambda x:x["date"],reverse=True)):
    analyst_revs.setdefault(it["ticker"],[]).insert(0,{"date":it["date"],"firm":it["firm"],"action":it["action"],"note":it.get("note",""),"source":it["source"]})
total_analyst=sum(len(v) for v in analyst_revs.values()); assert total_analyst==base_total+len(new_items)
asof=dict(data["ASOF"]); asof["sectorBreadth"]=RUN_STAMP; asof["macro"]=RUN_STAMP; asof["expectedMoves"]=RUN_STAMP
i18n=json.loads(json.dumps(data["I18N_OVERRIDES"]))
i18n["en"]["tradesDesc"]="15 ranked setups from the December 28 Finviz screen, with verified front-month options activity."
i18n["zh"]["tradesDesc"]="根据 12 月 28 日的 Finviz 筛选，列出15个已验证近月期权活跃度的排名机会。"
i18n["en"]["ivAsOf"]="Updated Dec 28, 2026 · optioncharts.io 30-day IV readings (61 of 63 refreshed; 2 carried last-good); stale source pages are flagged in ticker detail"
i18n["zh"]["ivAsOf"]="更新于 12 月 28 日 · optioncharts.io 隐含波动率数据（63 个标的中 61 个已刷新，2 个沿用上次有效值）"
i18n["en"]["calendarDesc"]=f"Macro calendar refreshed {RUN_STAMP}"; i18n["zh"]["calendarDesc"]=f"宏观日历已于 {RUN_STAMP} 更新"
i18n["en"]["sevenDayWindow"]="Next 7 days: Dec 28, 2026 – Jan 3, 2027"; i18n["zh"]["sevenDayWindow"]="未来7天：2026年12月28日 – 2027年1月3日"
i18n["en"]["checked"]=f"Checked {RUN_STAMP}"; i18n["zh"]["checked"]=f"检查于 {RUN_STAMP}"
patch={"SCREEN_SNAPSHOT":screen_snapshot,"HISTORY":history,"MARKET_INTERNALS":mi,"SECTOR_BREADTH":sector_breadth,"IV_DATA":iv,
 "IV_SOURCE":ivd["ivSourceNote"],"EXPECTED_MOVES":exp_moves,"EARNINGS_DATES":[],"MACRO_EVENTS":macro,
 "ANALYST_REVISIONS":analyst_revs,"ASOF":asof,"I18N_OVERRIDES":i18n}
json.dump(patch,open("/tmp/patch.json","w"))
notes.append(f"validation ok: IV 61 fresh/2 carried, FedWatch Jan hike 82.67%, macro 52, analyst +{len(new_items)} net (total {total_analyst}), screen 43/15, history 74 Dec24 bars, SMI 997.09, breadth revisions ADRN 3.65/ADDN +1032 hi/lo 64/97")
print("\n".join(notes)); print("patch keys:",sorted(patch)); print("RUN_STAMP:",RUN_STAMP)
print("sector",[(s["etf"],s["change"]) for s in sector_breadth])
