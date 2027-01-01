# -*- coding: utf-8 -*-
"""Three new tier axes (internal labels only): manufacturability, time to build, cost. The saved tier table (FRESH-SIM-REPORT 18.1) is the baseline; the rubric is the optional (A) and the owner can change it."""
import re, json, os
HERE=os.path.dirname(os.path.abspath(__file__)); FS=os.path.dirname(HERE)
txt=open(FS+"/FRESH-SIM-REPORT.md",encoding="utf-8").read
sec=txt.split("### 18.1 Spread table")[1].split("**Honest reading:**")[0]
rows=[]
for l in sec.split("\n"):
    if l.startswith("| Gen-"):
        c=[x.strip for x in l.strip.strip("|").split("|")]
        # Gen|Version|Cell (contains '|' inside cell name -> split shifts)
        gen,ver=c[0],c[1]; cell=c[2]+"|"+c[3]; rest=c[4:]
        build,tb,kw,rack,xvr,yld,idx,months,first,cm,run=rest[:11]
        rows.append(dict(gen=gen,ver=ver,cell=cell,build=build,TBs=float(tb.replace(",","")),kW=float(kw),x=float(xvr) if re.match(r"^[\d.]+$",xvr) else None,yield_=float(yld.replace("%","")),idx=float(idx),months=int(months),first=first,cm=cm,run=run))
SCALE={"T1 Edge":0,"T2 Workstation":0,"T3 Datacentre":1,"T4 Hyperscale":None}
def feats(r):
    f=[]; s=0
    if r["ver"].startswith("Best"): s+=3; f.append("glass-core base (3)")
    else: s+=1; f.append("bridge base (1)")
    if not r["ver"].startswith("Cheap"): s+=2; f.append("tray lasers + hub + gated fibre (2)")
    s+=1 if r["gen"]=="Gen-1" else 2; f.append("64 to 128 colour optics (2)" if r["gen"]=="Gen-2" else "32 colour optics (1)")
    v,t=r["cell"].split("|")
    if r["gen"]=="Gen-1": s+=1; f.append("cold plate class cooling (1)")
    else:
        k=3 if (v in ("Best","Middle") and "T4" in t) else 2; s+=k; f.append(f"coolant cavities ({k})")
    sc=0 if ("T1" in t or "T2" in t) else (1 if "T3" in t else (3 if v=="Best" else (2 if v=="Middle" else 1))); s+=sc
    if sc: f.append(f"big package ({sc})")
    if "merged" in r["run"]: s+=2; f.append("hollow core (2)")
    return s,f
def label_make(s): return "Easiest" if s<=6 else ("Middle" if s<=10 else "Hardest")
def label_time(m): return "Fastest" if m<=18 else ("Middle" if m<=24 else "Slowest")
Y_F={"worst":0.80,"mid":0.95,"best":1.03}
out=[]
for r in rows:
    s,f=feats(r); r["make_score"]=s; r["make"]=label_make(s); r["make_why"]="; ".join(x for x in f if not x.endswith("(1)")) or "all parts basic"
    r["time"]=label_time(r["months"]); r["months_case"]=dict(worst=r["months"]+18,mid=r["months"]+6,best=r["months"])
    Y=r["yield_"]/100; r["cost_per_TBs_idx"]=dict(paper=r["idx"],**{c:round(r["idx"]*Y/min(0.99,Y*k),2) for c,k in Y_F.items})
    r["price_idx"]=dict(paper=round(r["idx"]*r["TBs"]),**{c:round(r["cost_per_TBs_idx"][c]*r["TBs"]) for c in Y_F})
tot=sorted(r["price_idx"]["paper"] for r in rows); a,b=tot[len(tot)//3],tot[2*len(tot)//3]; vs=sorted(r["idx"] for r in rows); va,vb=vs[len(vs)//3],vs[2*len(vs)//3]
for r in rows:
    p=r["price_idx"]["paper"]; r["price_tier"]="Cheapest" if p<=a else ("Middle" if p<=b else "Most costly")
    r["value_tier"]="Cheapest per TB/s" if r["idx"]<=va else ("Middle per TB/s" if r["idx"]<=vb else "Most costly per TB/s")
# components (rubric labels; no $ modelled except where saved)
COMP=[("0 Core optical-memory IP (TwinPath, HoldGate, prism, colour, latch-gated light)","Easiest","no hardware; a licence","Fastest","can be licensed after filing","Cheapest","no part cost; legal cost only",""),
("0b Latch-BIST / known-good-tile sort","Middle","needs a test line and tile handling","Middle","test line must be built","Middle","tester capital; saved effect: yield 60-68% to 66-78%, cost -8 to -12% (A)",""),
("0c Latch-timed controller / firmware","Easiest","standard electronics and code","Fastest","known parts","Cheapest","low parts count",""),
("1 Latch cell / IP block (HoldGate cell, two-way latch)","Middle","silicon cell in a standard process; two-way version adds area","Fastest","standard CMOS flow","Cheapest","tiny silicon area",""),
("2 Prism / turning element","Middle","45 degree faces to tight angle tolerance","Middle","needs a precision optics line","Middle","precision optics",""),
("3 Light-shaft module (shaft-to-edge path)","Hardest","glass or silicon-nitride waveguides aligned through the stack","Slowest","needs lab proof","Most costly","precision alignment",""),
("4 Laser / LED source module","Easiest","existing comb and LED parts","Fastest","buyable","Middle","III-V parts; LED cheaper but loses 18 to 85%",""),
("5 Detector","Easiest","standard photodiode and latch","Fastest","buyable","Cheapest","cost not modelled",""),
("6 Ceramic / LTCC / AlN base","Middle","known ceramic processes; large sheets are the limit","Middle","sheet-size limit","Middle","ceramic tooling",""),
("7 Heat spreader","Easiest","copper plus indium, known","Fastest","buyable","Cheapest","commodity metals",""),
("8 Oval-pin cold plate","Middle","machined or etched pins; needs 3-D CFD first","Middle","design proof first","Middle","machining",""),
("9 Vented case","Easiest","sheet and moulding","Fastest","buyable","Cheapest","commodity",""),
("10 MHD / magnetic-bearing pump","Hardest","liquid metal, magnets, sealed loop","Slowest","space and rugged niche","Most costly","gallium supply risk, cost not modelled",""),
("11 Latch-timed controller (hardware)","Easiest","standard electronics","Fastest","buyable","Cheapest","low parts count",""),
("12 Radiator panel with sunshade / OSR","Middle","coated panel and shade; space qualification","Middle","space qualification","Middle","space-grade coatings",""),
("13 Heat-store module","Easiest","sealed wax or salt pack","Fastest","known","Cheapest","commodity wax",""),
("14 Electrical buffer (tray / rack)","Easiest","capacitor or battery pack","Fastest","buyable","Cheapest","commodity",""),
("15 Single memory tower","Hardest","16 dies with hollow core, cavities and 3-D bonding","Slowest","18 months or more for first unit","Most costly","hollow core needs invention",""),
("16 Tower array / base (12 sites)","Hardest","many towers on a glass or bridge base","Slowest","18 to 30 months","Most costly","glass-core base is the yield risk",""),
("17 Small device (150 W / 300 W)","Middle","few towers, air or conduction cooling","Middle","18 months class","Middle","small package",""),
("18 Edge card","Middle","1 to 2 towers on a card","Middle","18 months class","Middle","small package",""),
("19 Optical CPU package","Hardest","processor plus towers on a bridge base","Middle","first unit 18 months (saved)","Middle","+$470 to +$1,410 on a bridge base (A, saved)",""),
("25 Board","Middle","fibre count is the wall at T3/T4","Middle","after packages","Middle","fibre and connectors",""),
("26 Tray / node","Middle","4 packages and 2 CPUs per tray at T3","Middle","after packages","Middle","tray lasers and manifold",""),
("27 Rack, 12-site (preferred)","Hardest","7 packages per 1 MW with loop and power","Slowest","after packages and trays","Most costly","rack COGS $10.5 to 11.0 M (saved, A)",""),
("29 Pod / data-centre module","Hardest","a hall of racks plus plant","Slowest","not modelled","Most costly","not modelled",""),
("31 Full turnkey equipment","Hardest","site, racks, 800 V, plant","Slowest","not modelled","Most costly","site extras not modelled",""),
("36 to 38 Gen-2.5, Gen-3, Gen-4 packages (projections)","Hardest","cooling past C5 and lab proofs","Slowest","about 2030, 2031-35, 2036+","Most costly","not modelled; projections (A)","")]
VAR=[("Coolant path: straight / H-tree manifold","Middle","machined or etched channels in a tree of equal splits","Middle","known art","Middle"),
("Coolant path: nautilus (the shape)","Middle","curved channel, milled or etched","Middle","design proof","Middle"),
("Coolant path: leaf-vein manifold (the words 'leaf veins'; pumping 0.744 vs H-tree)","Hardest","nested, variable-width channels need etching, 3-D printing or layered plates","Slowest","process development","Most costly"),
("Coolant path: Murray tree manifold (optional choice, not in baseline)","Hardest","same as leaf-vein; needs 3-D printing or deep etching of graded channels","Slowest","process development","Most costly")]
json.dump(dict(rows=rows,components=COMP,variants=VAR,terciles=dict(price=[a,b],value=[va,vb]),rubric="make: bridge base 1, glass core 3, tray/hub/gated fibre +2, optics Gen-1 1 / Gen-2 2, cooling Gen-1 1 / Gen-2 2-3, scale 0-3, hollow core +2; <=6 Easiest, 7-10 Middle, >=11 Hardest. time: saved months to first unit 18 or less Fastest, 19-24 Middle, over 24 Slowest; cases +0/+6/+18 months. cost: price index = saved cost-per-TB/s index x TB/s, terciles."),open(HERE+"/results/tier_labels.json","w"),indent=1)
from collections import Counter
print(len(rows),Counter(r["make"] for r in rows),Counter(r["time"] for r in rows),Counter(r["price_tier"] for r in rows))
for r in rows[:3]+rows[-3:]: print(r["gen"],r["ver"],r["cell"],r["make_score"],r["make"],r["time"],r["price_tier"],r["price_idx"])
