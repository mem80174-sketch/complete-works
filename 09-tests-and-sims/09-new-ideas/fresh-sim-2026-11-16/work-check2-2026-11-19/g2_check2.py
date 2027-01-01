# Check 2: group-2 (M1-M7, PPA-1..6) with the new limits (room for M3 / PPA-1 / PPA-2; chip temperature + wear for M1), every card option (C1 V1 I1 H1 S1 T1 P1),
# Lane A (Syldrun) with 40 seeded extra starts + exhaustive truth. usage: g2_check2.py <label> <HIS_INCLUDE list>  -> ck/g2_<label>.json. Check only.
import os, sys, json, itertools, math, random
LABEL=sys.argv[1]; os.environ.update(HISONLY="1", HIS_EXCLUDE=os.environ.get("HIS_EXCLUDE","diamond"), HIS_INCLUDE=sys.argv[2] if len(sys.argv)>2 else "", OMP_NUM_THREADS="1")
G1="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"; sys.path.insert(0,G1); sys.path.insert(0,os.path.abspath(G1+"/../work-race2-2026-11-19"))
_c=os.getcwd; os.chdir(G1); import models2; from lane_util import lane_A; os.chdir(_c)
MAT=models2.MAT; CASE=models2.CASE
CS=("worst","middle","best")
# ---- new limits (A), declared in the report
ENCL_L={"worst":2.0,"middle":3.0,"best":5.0}                  # M3: inner size of the covered enclosure (m); usable volume ((L-2t)/L)^3
PACK_KWH_PER_L={"LFP":0.25,"NMC":0.35,"SSB":0.40,"NaIon":0.18}   # PPA-1 pack energy density (kWh/L, pack level)
DT_MAX={"worst":15,"middle":20,"best":25}; V_MAX={"worst":2.0,"middle":3.0,"best":4.0}   # M1: chip side (inlet 40 C + dT + 15 K wall <= 85 - margin) and channel wear
def room_M3(t,c): L=ENCL_L[c]; return max(0.0,(L-2*t/1000)/L)**3
def room_P1(kwh,cell,t,c):
    inner=(12-2*t/1000)*(2.8-2*t/1000)*(3.0-2*t/1000); dens=PACK_KWH_PER_L.get(cell,0.25)*{"worst":0.85,"middle":1.0,"best":1.1}[c]
    return max(0.0,inner-kwh/dens/1000.0)
REF_P1={c:room_P1(500,"LFP",100,c) for c in CS}
def room_P2(t): return (50-2*t/1000)*(20-2*t/1000)*(6-2*t/1000)/(50*20*6)
def wrapJ(iid,it):
    f0=it["J"]; names=[n for n,_ in it["space"]]
    if iid=="M1-coolant":
        def f(p,c): fid,dT,v,pp=p; return 0.0 if (dT>DT_MAX[c] or v>V_MAX[c]) else f0(p,c)
    elif iid=="M3-cover":
        def f(p,c): return f0(p,c)*room_M3(p[1],c)
    elif iid=="PPA-1":
        def f(p,c): return f0(p,c)*room_P1(p[0],p[1],p[3],c)/REF_P1[c]
    elif iid=="PPA-2":
        def f(p,c): return f0(p,c)*room_P2(p[3])/room_P2(200)
    else: f=f0
    return f
EXT={"M1-coolant":{"dT":[25,30],"v":[4.0]},"M2-heatstore":{"dT":[50,60],"hrs":[12]},"M3-cover":{"t":[300,400]},"M6-baseplate":{"t":[4]},
     "PPA-1":{"kwh":[800,900],"t":[250,300]},"PPA-2":{"t":[400,500]},"PPA-3":{"tf":[1.5],"comp":[0.6]},"PPA-5":{"wkg":[140,160]},"PPA-6":{"mold_reuse":[400,500]}}
CARDS={"C1":("M3-cover","t",[200,300,400]),"V1":("PPA-1",("kwh","t"),[(700,200),(800,250),(900,300)]),"I1":("PPA-2","t",[300,400,500]),
       "H1":("PPA-3",("tf","comp"),[(2,0.4),(1.5,0.4),(2,0.6),(1.5,0.6)]),"S1":("PPA-5","wkg",[120,140,160]),"T1":("M2-heatstore","dT",[40,50,60]),
       "P1":("M6-baseplate",("mat","t"),[("cudia",5),("cudia",4),("cudia",3),("cu",5)])}
def safeJ(f,p,c):
    try:
        j=f(p,c); return float(j) if (j is not None and math.isfinite(j)) else -1e18
    except Exception: return -1e18
out=dict(label=LABEL,include=os.environ["HIS_INCLUDE"],items={},cards={})
for iid,it in models2.ITEMS.items:
    f=wrapJ(iid,it); sp=[(n,list(v)+[x for x in EXT.get(iid,{}).get(n,[]) if x not in v]) for n,v in it["space"]]
    names=[n for n,_ in sp]; size=math.prod(len(v) for _,v in sp)
    for c in CS:
        F=lambda p,c=c: safeJ(f,p,c)
        rg=random.Random(11); nst=40 if iid in ("M1-coolant","M2-heatstore") else 10
        starts=[tuple(it["base"])]+[tuple(rg.choice(v) for _,v in sp) for _ in range(nst)]; bA,jA=None,-1e18
        for s in starts:
            if any(x not in v for x,(n,v) in zip(s,sp)): continue
            b,j,_,_,_=lane_A(sp,F,s,it["pairs"],{})
            if j>jA: bA,jA=b,j
        bE,jE=None,-1e18
        for p in itertools.product(*[v for _,v in sp]):
            j=F(p)
            if j>jE: bE,jE=p,j
        jb=F(tuple(it["base"]))
        out["items"][f"{iid}|{c}"]=dict(base_J=jb,A_J=jA,exh_J=jE,A_best=[str(x) for x in bA],exh_best=[str(x) for x in bE],gain_vs_base=(jE/jb-1) if jb>0 else None,A_ok=jA>=0.995*jE,size=size)
    for card,(cid,knob,opts) in CARDS.items:
        if cid!=iid: continue
        ks=knob if isinstance(knob,tuple) else (knob,); 
        for c in CS:
            F=lambda p,c=c: safeJ(f,p,c); res={}
            for o in opts:
                ov=o if isinstance(o,tuple) else (o,)
                fixed={k:v for k,v in zip(ks,ov)}
                if any(v not in dict(sp)[k] for k,v in fixed.items): res[str(o)]=None; continue
                sub=[(n,[fixed[n]] if n in fixed else v) for n,v in sp]; best=-1e18; bp=None
                for p in itertools.product(*[v for _,v in sub]):
                    j=F(p)
                    if j>best: best,bp=j,p
                res[str(o)]=dict(J=best,pick=[str(x) for x in bp] if bp else None)
            out["cards"][f"{card}|{c}"]=res
    print(iid,{c:round(out["items"][f"{iid}|{c}"]["exh_J"],4) for c in CS},flush=True)
# TS-M08 as a thermal switch (PPA-1 pack link): fixed link vs switched link; TS-M08 (Bi-Sn 138 C, the new media) vs a 62 C fusible alloy switch (COMMON, Field's-metal class)
RATIO={"worst":5,"middle":10,"best":20}; SHARE=0.30                      # on/off conductance ratio (A); share of cabin heat loss through the pack link (A)
it=models2.ITEMS["PPA-1"]; n8={}
for c in CS:
    b=out["items"][f"PPA-1|{c}"]["exh_best"]; p=tuple(next(x for x in v if str(x)==s) for (n,v),s in zip([(n,list(v)+[x for x in EXT["PPA-1"].get(n,[]) if x not in v]) for n,v in it["space"]],b))
    r=models2.p1_core(*p,c if c!="middle" else "middle"); hh={"resistive":1.0,"naac":0.85,"zeolite":0.8}[p[4]]; load=CASE[c]["load"]
    def hours(cut):
        hv=r["hv"]*(1-cut); wh,dod,cold,cst=models2.CELL[p[1]]; cold_f=1-(1-cold)*models2.clip((21-CASE[c]["cold"])/51.0)
        usable=p[0]*dod*cold_f; return (usable-18.0*load)/(hv*hh*load+4.0*load)
    h0=hours(0); hsw=hours(SHARE*(1-1/RATIO[c]))
    n8[c]=dict(fixed_h=h0,common_62C_switch_gain=hsw/h0-1,N8_138C_gain=0.0,N8_note="138 C switch point is above the pack (60 C) and chip (85-110 C) limits: it never turns on in normal use, so it scores 0 as a switch there; it fits only as an over-temperature heat release (fire compartment), which no score counts")
out["N8_switch"]=n8; print("TS-M08",{c:round(100*v["common_62C_switch_gain"],1) for c,v in n8.items})
json.dump(out,open(f"ck/g2_{LABEL}.json","w"),indent=1,default=str)
