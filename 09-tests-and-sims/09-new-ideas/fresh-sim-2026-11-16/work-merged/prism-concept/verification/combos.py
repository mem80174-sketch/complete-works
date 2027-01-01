#!/usr/bin/env python3
"""Section 23.13: combinations of speed-neutral thermal levers on top of a+b+d (implementation options, NOT the conception).
Engineering estimates. Extends the calibrated 1-D ladder from thermal2.py with side paths and interlayer coolant sinks."""
import json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import redesign as R, simulate as S, thermal2 as T
DT=T.DT; RIF_HB=T.R_IF_HB; RTOP=T.Rtop; RIF_MUF=T.Rif_muf
def solve(q,Rif,Rtop,Rbot,g_side=0.0,cav=()):
    n=len(q); G=np.zeros((n,n)); b=np.array(q,float)
    for i in range(n-1):
        g=1/(Rif+T.R_SI); G[i,i]+=g; G[i+1,i+1]+=g; G[i,i+1]-=g; G[i+1,i]-=g
    G[-1,-1]+=1/Rtop; G[0,0]+=1/Rbot
    for i in range(1,n): G[i,i]+=g_side/16          # copper sidewall frame: per-die edge path to the cold plate
    for i in cav: G[i,i]+=1/0.30                     # interlayer coolant cavity at die i (0.30 K/W each, assumption from IBM 100-180 W/cm2)
    return np.linalg.solve(G,b)
def ceiling(q,cfg): t=solve(q/q.sum(),**cfg); return DT/t.max()
# calibrate copper sidewall: JSTS 2025 FEA, 16-die HBM max temp 115.4->99.8 C (-15.6 K); with ~25 C ambient => ~17 % lower rise
uni=T.dist(1,0,0,0)
def rise(gs): return solve(uni,RIF_MUF,RTOP,T.RBOT_1S,gs).max()
lo,hi=0,50
for _ in range(60):
    m=(lo+hi)/2
    if rise(m)>0.83*rise(0): lo=m
    else: hi=m
G_SIDE=m
# lever settings (assumption factors flagged in the concept file)
E_TTSV=0.70   # e: aligned copper thermal TSV + dummy-bump pillars cut die-to-die R ~30 % beyond hybrid bonding (Xylem: local D2D R ~30x lower at 0.6-0.8 % area)
RBOT_VC=0.70  # f: copper / vapor-chamber base & bottom cold plate (vs 1.0 two-sided default; VC lids ~10-25 % lower R)
RBOT_AI=0.40  # f+: thermally active (liquid-cooled) interposer under the stack (IBM benchmark topology) - premium
H_DIA=0.80    # h: CVD-diamond / Cu-diamond spreader under lid (Akash: 10-20 K lower GPU hotspot)
G_LID=0.65    # g: lidless direct-to-silicon liquid cooler on top die (TSMC IMC-Si; Microsoft 2-3x vs cold plates) - central; 0.8/0.5 band
COMBOS={
 "S0 a+b+d (Sec 23.11)":dict(Rif=RIF_HB,Rtop=RTOP,Rbot=1.0),
 "S1 +e Cu thermal pillars":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP,Rbot=1.0),
 "S2 +e+f Cu/VC base":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP,Rbot=RBOT_VC),
 "S3 +e+f+h diamond spreader":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*H_DIA,Rbot=RBOT_VC),
 "S4 +e+f+g lidless liquid top":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*G_LID,Rbot=RBOT_VC),
 "S5 +e+f+g+i Cu sidewall":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*G_LID,Rbot=RBOT_VC,g_side=G_SIDE),
 "P1 premium: S5 + active interposer + g@0.5":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*0.5,Rbot=RBOT_AI,g_side=G_SIDE),
 "P2 premium: P1 + interlayer microfluidics (4 cavities)":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*0.5,Rbot=RBOT_AI,g_side=G_SIDE,cav=(4,8,12,16)),
}
SENS={"S4 g@0.8":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*0.8,Rbot=RBOT_VC),"S4 g@0.5":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*0.5,Rbot=RBOT_VC),
      "S4 f@1.0 (no base gain)":dict(Rif=RIF_HB*E_TTSV,Rtop=RTOP*G_LID,Rbot=1.0)}
LINK={}
def link(t,w):
    k=(t,w)
    if k not in LINK:
        S.P["aging_temp_margin"]=2.0; L=R.link(t,w,"BF",stacks=60); S.P["aging_temp_margin"]=1.0; LINK[k]=L
    return LINK[k]
def evalv(t,w,rate,cfg,e):
    L=link(t,min(w,12288)) if w>=4096 else link(t,2048)
    po=L["laser_opt_W"]/ (min(w,12288) if w>=4096 else 2048); pe=L["laser_W"]/(min(w,12288) if w>=4096 else 2048)
    tb=w*rate*1e9; opt_in=po*w*10**(-0.7)
    Pd=e*1e-12*tb; Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024
    q=T.dist(Pd,Ptop,0,opt_in); c=ceiling(q,cfg); P=q.sum()
    v="feasible" if P<=0.85*c else "marginal" if P<=c else "not feasible"
    pkg=P+pe*w+R.E_TX_BASE*R.ACT*1e-12*tb
    return dict(bits=w,rate=rate,TBs=round(w*rate/8000,2),instack=round(float(P),1),dram=round(Pd,1),ceiling=round(float(c),1),package=round(float(pkg),1),verdict=v,link=L["link"],worst_dBm=L["worst_dBm"])
E_TODAY=2.72; E_ROAD=R.D_ROAD
out={"G_SIDE":G_SIDE,"ceil_uniform":{},"today_max":{},"fam2035":{},"sens":{}}
for name,cfg in {**COMBOS,**SENS}.items():
    out["ceil_uniform"][name]=round(float(ceiling(uni,cfg)),1)
for name,cfg in COMBOS.items():
    out["today_max"][name]={}
    for t,r in [("C",16),("P",18),("M",17),("C",8),("P",11),("M",10)]:
        best=None
        for w in range(1024,8193,128):
            x=evalv(t,w,r,cfg,E_TODAY)
            if x["verdict"]=="feasible": best=x
        out["today_max"][name][f"{t}@{r}"]=best
    out["fam2035"][name]={f"{t}-{w}":evalv(t,w,R.RATES[t],cfg,E_ROAD) for t in "CPM" for w in (8192,10240,12288)}
for name in SENS: out["sens"][name]={f"{t}-{w}":evalv(t,w,R.RATES[t],SENS[name],E_ROAD)["verdict"] for t in "CPM" for w in (8192,10240,12288)}
json.dump(out,open("combos_results.json","w"),indent=1,default=float)
print("G_SIDE",G_SIDE)
for n,c in out["ceil_uniform"].items(): print(f"{c:7.1f}  {n}")
for n in COMBOS:
    tm=out["today_max"][n]; print("TODAY",n,{k:(v["bits"],v["TBs"],v["instack"]) if v else None for k,v in tm.items()})
    print("2035 ",n,{k:(v["instack"],v["ceiling"],v["verdict"][:4]) for k,v in out["fam2035"][n].items()})
print(out["sens"])
# figure
names=list(COMBOS); short=[n.split(" ")[0] for n in names]
fig,ax=plt.subplots(1,2,figsize=(12,4.8))
ax[0].bar(short,[out["ceil_uniform"][n] for n in names],color=["#999","#9bd","#7bc","#3a8","#36c","#239","#c63","#a22"])
ax[0].set_ylabel("Cooling ceiling, W per stack (45 K rise)"); ax[0].set_title("Ceiling by lever combo")
for i,n in enumerate(names):
    v=out["today_max"][n]["C@16"]; ax[1].bar(i-0.2,v["TBs"] if v else 0,0.4,color="#36c",label="Today DRAM: max feasible TB/s (C @16 Gb/s)" if i==0 else None)
ax[1].axhline(4.096,color="k",ls="--",label="HBM4E ~4.1 TB/s")
ax2=ax[1].twinx(); ax2.plot(range(len(names)),[sum(1 for v in out["fam2035"][n].values() if v["verdict"]=="feasible") for n in names],"ro-",label="2035 family: # feasible of 9")
ax2.set_ylim(0,9.5); ax2.set_ylabel("# of 9 feasible (2035 DRAM)")
ax[1].set_xticks(range(len(names)),short); ax[1].set_ylabel("TB/s"); ax[1].legend(loc="upper left",fontsize=7); ax2.legend(loc="lower right",fontsize=7)
fig.suptitle("FIG. 15 - Section 23.13 thermal lever combos (implementation options; engineering estimates)")
fig.tight_layout(); fig.savefig("chart9_sec23_13_combos.png",dpi=130)
