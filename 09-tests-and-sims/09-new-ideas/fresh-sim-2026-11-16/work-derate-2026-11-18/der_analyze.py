# -*- coding: utf-8 -*-
import json, os, statistics as st, collections
HERE=os.path.dirname(os.path.abspath(__file__)); RES=os.path.join(HERE,"results")
R=json.load(open(f"{RES}/der_pkg.json")); R2=json.load(open(f"{RES}/der_pkg2.json")) if os.path.exists(f"{RES}/der_pkg2.json") else []
COMP=json.load(open(f"{RES}/der_comp.json"))
DS=1400/227; STRONG=1400*0.93/187; WEAK=1400*0.85/227       # commercial yardsticks TB/s per kW (public)
IDX={r["tid"]:r for r in R+R2}
SETS=["Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling","Gen-2.5 (A)","Gen-3 low (A)","Gen-3 mid (A)","Gen-3 high (A)","Gen-4 low (A)","Gen-4 high (A)"]
def line(tid,L="P"):
    r=IDX.get(tid); 
    if not r or not r.get("feasible"): return None
    return r[L]
def pct(xs,p):
    xs=sorted(xs); k=(len(xs)-1)*p/100; f=int(k); c=min(f+1,len(xs)-1); return xs[f]+(xs[c]-xs[f])*(k-f)
S={}
for sk in SETS:
    d={}
    for L in "CMP":
        row={}
        for c in ("paper","worst","mid","best"):
            x=line(f"the|{sk}|{c}",L); row[c]=x
        d[L]=row
    mc=[]; 
    for i in range(200):
        x=line(f"the|{sk}|mc{i}","P")
        if x is not None or f"the|{sk}|mc{i}" in IDX: mc.append(x)
    mcT=[x["TBs"] if x else 0.0 for x in mc]; mcK=[x["TBs_per_kW"] if x else 0.0 for x in mc]
    d["mc_n"]=len(mc)
    if mc:
        d["mc"]=dict(TBs=[round(pct(mcT,p),1) for p in (5,50,95)],perkW=[round(pct(mcK,p),2) for p in (5,50,95)],
          p_beats_datasheet_perkW=round(sum(1 for v in mcK if v>DS)/len(mcK),3),p_beats_strongest=round(sum(1 for v in mcK if v>STRONG)/len(mcK),3),
          p_infeasible=round(sum(1 for x in mc if x is None)/len(mc),3))
    S[sk]=d
# survival
def surv(sk,c,key="TBs_per_kW",L="P"):
    p=S[sk][L]["paper"]; x=S[sk][L][c]
    return None if not p or not x else x[key]/p[key]
OUTS={"sets":S,"commercial":dict(datasheet=DS,strongest=STRONG,weakest=WEAK)}
# tornado
T={}
for sk in ("Gen-1|today","Gen-1|near","Gen-2|ceiling"):
    paper=line(f"the|{sk}|paper")
    if not paper: continue
    rows=[]
    for k in ["loss_db","wpe","Rtop","gside","Rif","Rcav","pump_drop","hotspot","inlet","E","rate","deliver","pitch"]:
        x=line(f"the|{sk}|only_{k}")
        rows.append(dict(key=k,perkW=None if not x else x["TBs_per_kW"],TBs=None if not x else x["TBs"],surv=0.0 if not x else x["TBs_per_kW"]/paper["TBs_per_kW"]))
    T[sk]=dict(paper=paper,rows=sorted(rows,key=lambda r:r["surv"]))
OUTS["tornado"]=T
# counters
C={}
for sk in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    p=line(f"the|{sk}|paper"); w=line(f"the|{sk}|worst")
    if not p or not w: continue
    rows=[]
    for k in ("lowloss","contact","inlet40","pump","hot","rate","deliver","E","wpe","all"):
        x=line(f"ctr_{k}|{sk}|worst")
        if not x: continue
        gap=p["TBs_per_kW"]-w["TBs_per_kW"]
        rows.append(dict(key=k,perkW=x["TBs_per_kW"],recovered=(x["TBs_per_kW"]-w["TBs_per_kW"])/gap if gap>0 else None))
    C[sk]=dict(paper=p["TBs_per_kW"],worst=w["TBs_per_kW"],rows=rows)
OUTS["counters"]=C
# choices
CH={}
for cid,sk in (("C1","Gen-1|today"),("C2","Gen-1|near"),("C2","Gen-2|near"),("C4","Gen-1|today"),("C4","Gen-1|near"),("C4","Gen-2|near"),("C4","Gen-2|ceiling")):
    row={}
    for c in ("paper","worst","mid","best"):
        row[c]=dict(the=line(f"the|{sk}|{c}"),choice=line(f"{cid}|{sk}|{c}"))
    CH[f"{cid}|{sk}"]=row
OUTS["choices"]=CH
# tiers (saved rack x per kW with vents, Private)
TIERS=[("Gen-1 cheapest","T1 Edge",1.4,"Gen-1|near","nt"),("Gen-1 cheapest","T3 Datacentre",3.2,"Gen-1|near","nt"),("Gen-1 cheapest","Value T4",3.4,"Gen-1|near","full"),("Gen-1 cheapest","Best T4",3.6,"Gen-1|near","full"),
 ("Gen-1 best-in-slot","T3 Datacentre",4.1,"Gen-1|near","nt"),("Gen-1 best-in-slot","Best T4",5.0,"Gen-1|near","full"),
 ("Gen-2 cheapest","T3 Datacentre",4.8,"Gen-2|near","nt"),("Gen-2 cheapest","Value T4",7.8,"Gen-2|near","full"),("Gen-2 cheapest","Best T4",8.7,"Gen-2|near","full"),
 ("Gen-2 best-in-slot","T1 Edge",4.9,"Gen-2|ceiling","nt"),("Gen-2 best-in-slot","T3 Datacentre",13.4,"Gen-2|ceiling","nt"),("Gen-2 best-in-slot","Value T4",14.0,"Gen-2|ceiling","full"),("Gen-2 best-in-slot","Best T4",16.8,"Gen-2|ceiling","full")]
TR=[]
for gen,tier,x,sk,mode in TIERS:
    row=dict(gen=gen,tier=tier,paper=x,set=sk,mode=mode)
    for c in ("worst","mid","best"):
        if mode=="full": s=surv(sk,c)
        else:
            p=line(f"the|{sk}|paper"); y=line(f"nonthermal|{sk}|{c}")
            s=None if not p or not y else y["TBs_per_kW"]/p["TBs_per_kW"]
        row["s_"+c]=s; row[c]=None if s is None else round(x*s,2)
    TR.append(row)
OUTS["tiers"]=TR
OUTS["today_first"]=dict(order=SETS)
json.dump(OUTS,open(f"{RES}/der_summary.json","w"),indent=1)
if __name__=="__main__":
    for sk in SETS:
        p=S[sk]["P"]; 
        if not p["paper"]: continue
        print(sk,"paper",p["paper"]["TBs"],p["paper"]["TBs_per_kW"],"| w/m/b perkW",[ (p[c] or {}).get("TBs_per_kW") for c in ("worst","mid","best")],"| surv",[None if surv(sk,c) is None else round(surv(sk,c),2) for c in ("worst","mid","best")],"mcn",S[sk]["mc_n"])
