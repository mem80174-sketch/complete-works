#!/usr/bin/env python3
"""v3 upgraded lineup (project pt473u: "Implement all upgrades changes fixes everything").
Value/Middle/Best x Commercial<Military<Private x Gen-1/Gen-2. Built on the inventions; all upgrades are IMPLEMENTATION OPTIONS.
Uses sandboxed copies of the models (no writes to originals). Two results per row: CAPPED (package power <= the v2 lineup Private package
power of the same level = 'same power, more speed') and UNCAPPED (limited only by tower heat >=15 % margin, link, lane pitch)."""
import json, os, sys, math
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from sandbox import load, PC
R,S,T,G,M=load("redesign","simulate","thermal2","gating","prism_materials")
LU=json.load(open(os.path.join(PC,"prism_lineup.json"))); MIN_PITCH=LU["assumptions"]["min_edge_pitch_um"]
CF={"C1":M.LEV["C1 today: S3+L1+L2"],"C2":M.LEV["C2 near: S3+L4+L2"],"C3":M.LEV["C3 future: L4+L5+L3+L2"]}
CF["C3+"]=dict(CF["C3"],cav_every=2)
E={"Gen-1":2.72,"Gen-2":R.D_ROAD}; GPU={"Gen-1":1000,"Gen-2":1200}; GPU_FLUX={"Gen-1":1000/1600,"Gen-2":1200/1600}
R0={"C":16,"M":17,"P":18}
LEVELS={  # upgrades per level (IMPLEMENTATION OPTIONS)
 "Value": dict(cool="C1",around=8,top=dict(C=0,M=0,P=0),rates=dict(C=16,M=17,P=18),loss_cut=1.5,wpe=0.20,lam=32,rows=2,intercept=None,
               upg="2 edge rows; AR coats + sealed glass pillars (-1.5 dB); 20 % WPE lasers (Lumentum UHP >20 % PCE); 32 colours"),
 "Middle":dict(cool="C2",around=12,top=dict(C=0,M=0,P=0),rates=dict(C=22,M=23,P=25),loss_cut=3.0,wpe=0.25,lam=64,rows=2,intercept=None,
               upg="64 comb-locked colours @100 GHz + AWG/flat-top demux; 2 edge rows; NRZ 22/23/25 Gb/s (latch <=3.6 fF or amp); -3 dB loss; 25 % WPE"),
 "Best":  dict(cool="C3+",around=12,top=dict(C=4,M=8,P=12),rates=dict(C=22,M=23,P=25),loss_cut=3.0,wpe=0.25,lam=64,rows=2,intercept=6.0,
               upg="Middle + interlayer cavities every 2 dies (C3+) + on-top towers over graded cooling die (6 mm2K/W avg, <=3 over hotspots)")}
gb=G.save_frac(0.10,"bursty")[0]; gm=G.save_frac(0.50,"bursty")[0]
def ev(t,w,gen,L,stacks=12):
    rate=L["rates"][t] if gen=="Gen-2" else R0[t]   # Gen-1 is heat-bound: faster lanes do not add TB/s, keep 16/17/18 (lower latch risk)
    R.RATES[t]=rate; base=R.RX_AVG_dBm
    R.RX_AVG_dBm=(base[0]+5*math.log10(rate/R0[t])-L["loss_cut"],base[1]); S.P["aging_temp_margin"]=2.0
    Lk=R.link(t,w,"BF",stacks=stacks); S.P["aging_temp_margin"]=1.0; R.RX_AVG_dBm=base; R.RATES[t]=R0[t]
    tb=w*rate*1e9; opt_in=Lk["laser_opt_W"]*10**(-0.7); Pd=E[gen]*1e-12*tb
    Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024*(rate/18)
    q=T.dist(Pd,Ptop,0,opt_in); c=M.ceiling(CF[L["cool"]],q); P=float(q.sum())
    pitch=44000*L["rows"]/math.ceil(Lk["lanes"]/L["lam"]); tx=R.E_TX_BASE*R.ACT*1e-12*tb
    laser=Lk["laser_W"]*0.15/L["wpe"]; n=L["around"]+L["top"][t]
    pkg=GPU[gen]+n*(P+tx)+n*laser
    return dict(line=t,bits=w,rate=rate,TBs=round(w*rate/8000,2),instack=round(P,1),ceiling=round(c,1),margin_pct=round(100*(1-P/c),1),laser_W_tower=round(laser,1),
                tx_W=round(tx,1),worst_dBm=Lk["worst_dBm"],link=Lk["link"],edge_pitch_um=round(pitch,1),n=n,pkg_W=round(pkg),
                ok_tower=bool(P<=0.85*c and Lk["link"]=="feasible" and pitch>=MIN_PITCH),q=q)
def ontop(x,gen,L):
    und=dict(Rlink=M.RIF,Rlink2=M.RIF,Rint=M.mm(L["intercept"]),gpuW=GPU_FLUX[gen]*M.A); lo,hi=0.0,10.0
    for _ in range(40):
        m=(lo+hi)/2; d,g=M.tower(x["q"]*m,under=und,**CF[L["cool"]])
        if d<=M.DT and g<=M.DT_GPU: lo=m
        else: hi=m
    return round(100*(1-1/lo),1) if lo>0 else -100.0
def fits(t,w,gen,L,cap):
    x=ev(t,w,gen,L); ok=x["ok_tower"] and (cap is None or x["pkg_W"]<=cap)
    if ok and L["top"][t]: ok=ontop(x,gen,L)>=15
    return ok
rows=[]
for gen in ("Gen-1","Gen-2"):
    for lv,L in LEVELS.items():
        v2=next(r for r in LU["rows"] if r["gen"]==gen and r["level"]==lv and r["line"]=="Private")
        for mode,cap in (("capped",v2["pkg_W_with_laser"]),("uncapped",None)):
            w=1024
            while fits("P",w+512,gen,L,cap) and w<120000: w+=512
            while w>1536 and not (fits("M",w-512,gen,L,cap) and fits("C",w-1024,gen,L,cap)): w-=512
            for t,ww in (("C",w-1024),("M",w-512),("P",w)):
                x=ev(t,ww,gen,L,stacks=150); mt=ontop(x,gen,L) if L["top"][t] else None
                n=x["n"]; tw=x["instack"]+x["tx_W"]; las=n*x["laser_W_tower"]; nol=GPU[gen]+n*tw
                rows.append(dict(gen=gen,level=lv,line={"C":"Commercial","M":"Military","P":"Private"}[t],mode=mode,bits=ww,rate=x["rate"],TBs_tower=x["TBs"],
                    cool=L["cool"],n_around=L["around"],n_top=L["top"][t],pkg_TBs=round(n*x["TBs"],1),vs_8xHBM4E=round(n*x["TBs"]/32,1),
                    margin_beside_pct=x["margin_pct"],margin_ontop_pct=mt,instack_W=x["instack"],edge_pitch_um=x["edge_pitch_um"],worst_dBm=x["worst_dBm"],link=x["link"],
                    pkg_kW_no_laser=round(nol/1000,2),pkg_kW_with_laser=round((nol+las)/1000,2),pkg_kW_gated50=round((nol+las*(1-gm))/1000,2),
                    pkg_cap_kW=None if cap is None else round(cap/1000,2),v2_pkg_TBs=next(r["pkg_TBs"] for r in LU["rows"] if r["gen"]==gen and r["level"]==lv and r["line"]==x and False) if False else
                        next(r["pkg_TBs"] for r in LU["rows"] if r["gen"]==gen and r["level"]==lv and r["line"][0]==t),upgrades=L["upg"]))
chk={}
for gen in ("Gen-1","Gen-2"):
    for mode in ("capped","uncapped"):
        for lv in LEVELS:
            r={x["line"][0]:x for x in rows if x["gen"]==gen and x["level"]==lv and x["mode"]==mode}
            chk[f"{gen}|{lv}|{mode}"]=dict(bits=r["C"]["bits"]<r["M"]["bits"]<r["P"]["bits"],TBs=r["C"]["pkg_TBs"]<r["M"]["pkg_TBs"]<r["P"]["pkg_TBs"],
                tower_TBs=r["C"]["TBs_tower"]<r["M"]["TBs_tower"]<r["P"]["TBs_tower"],
                margins=all(x["margin_beside_pct"]>=15 and (x["margin_ontop_pct"] is None or x["margin_ontop_pct"]>=15) for x in r.values()),
                links=all(x["link"]=="feasible" for x in r.values()),pitch=all(x["edge_pitch_um"]>=MIN_PITCH for x in r.values()),
                cap=all(x["pkg_cap_kW"] is None or x["pkg_kW_with_laser"]<=x["pkg_cap_kW"]+1e-9 for x in r.values()),
                not_worse_than_v2=all(x["pkg_TBs"]>=x["v2_pkg_TBs"]*0.999 for x in r.values()))
        for t in "CMP":
            s={x["level"]:x for x in rows if x["gen"]==gen and x["mode"]==mode and x["line"][0]==t}
            chk[f"{gen}|{t}|{mode}|levels"]=s["Value"]["pkg_TBs"]<s["Middle"]["pkg_TBs"]<s["Best"]["pkg_TBs"]
out=dict(levels={k:{kk:vv for kk,vv in v.items()} for k,v in LEVELS.items()},assumptions=dict(min_edge_pitch_um=MIN_PITCH,gpu_W=GPU,
   cap_rule="capped = package kW (incl. laser) <= v2 lineup Private package kW of the same gen/level",
   rx_rate_rule="+5*log10(rate/base) dB (thermal-noise-limited receiver)",xt64="sims/xt64_results.json: 64 comb-locked colours @100 GHz AWG p95 0.39-0.53 dB"),
   rows=rows,checks=chk,all_checks_pass=all((v if isinstance(v,bool) else all(v.values())) for v in chk.values()))
json.dump(out,open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"lineup_v3.json"),"w"),indent=1)
for r in rows: print(r["gen"],r["level"][:3],r["line"][0],r["mode"][:3],r["bits"],r["rate"],r["cool"],f'{r["n_top"]}+{r["n_around"]}',"TB/s",r["pkg_TBs"],"(v2",r["v2_pkg_TBs"],")x",r["vs_8xHBM4E"],"m",r["margin_beside_pct"],r["margin_ontop_pct"],"kW",r["pkg_kW_with_laser"],"cap",r["pkg_cap_kW"],"p",r["edge_pitch_um"],r["worst_dBm"])
print("ALL CHECKS PASS:",out["all_checks_pass"]); print({k:v for k,v in chk.items() if not (v if isinstance(v,bool) else all(v.values()))})
