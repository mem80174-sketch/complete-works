#!/usr/bin/env python3
"""Section 23.11 addendum: speed-neutral heat levers (implementation options, NOT the conception). Engineering estimates.
1-D thermal ladder: base die + 16 DRAM dies, top cold plate, optional bottom path. Calibrated so the baseline
(single-sided, MR-MUF micro-bump stack) has a 75 W ceiling (published HBM4 ~75 W envelope) at 45 K rise (85 C DRAM limit, 40 C coolant)."""
import json, numpy as np
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import redesign as R, simulate as S
A_MM2=121.0; DT=45.0
R_IF_HB = 1.2/A_MM2            # K/W per interface: hybrid-bond interface 1.2 mm2K/W (review, Electronics 14, 2682)
R_SI = (35e-6/148)/(A_MM2*1e-6) # K/W per 35 um silicon die (k=148 W/mK) -> ~0.002 K/W (negligible)
def solve(q, Rif, Rtop, Rbot):
    n=len(q); G=np.zeros((n,n)); b=np.array(q,float)
    for i in range(n-1):
        g=1/(Rif+R_SI); G[i,i]+=g; G[i+1,i+1]+=g; G[i,i+1]-=g; G[i+1,i]-=g
    G[-1,-1]+=1/Rtop
    if Rbot: G[0,0]+=1/Rbot
    return np.linalg.solve(G,b)
def dist(P_dram, P_top, P_base_tx, P_opt, opt_base_frac=0.5):
    q=np.zeros(17); q[1:]+=P_dram/16; q[16]+=P_top; q[0]+=P_base_tx+P_opt*opt_base_frac; q[1:]+=P_opt*(1-opt_base_frac)/16
    return q
def ceiling(qshape, Rif, Rtop, Rbot):
    t=solve(qshape/qshape.sum(), Rif, Rtop, Rbot); return DT/t.max()
uni=dist(1,0,0,0)
def calib(hb_cut, Rbot_base=3.0):
    best=None
    for Rif in np.linspace(0.005,0.08,301):
        lo,hi=0.01,2.0
        for _ in range(40):
            Rt=(lo+hi)/2
            if ceiling(uni,Rif,Rt,Rbot_base)>75: lo=Rt
            else: hi=Rt
        cut=1-75/ceiling(uni,R_IF_HB,Rt,Rbot_base)
        if best is None or abs(cut-hb_cut)<abs(best[2]-hb_cut): best=(Rif,Rt,cut)
    return best
CAL={k:calib(v) for k,v in {"HB-20%":0.20,"HB-35%":0.35}.items()}
Rif_muf,Rtop,_=CAL["HB-20%"]
RBOT_1S, RBOT_2S = 3.0, 1.0
DRAM_ROAD=R.D_ROAD; FG_ACT=227/909; FG_PRE=0.98/1.51
DRAM_ROAD_FG = DRAM_ROAD*(1.21/2.72*FG_ACT + 1.51/2.72*FG_PRE)
def version(t,w,levers,e_dram=DRAM_ROAD,Rbot2=None):
    off = "d" in levers
    S.P["aging_temp_margin"] = 2.0 if off else 1.0
    L = R.link(t,w,"BF",stacks=60); S.P["aging_temp_margin"]=1.0
    tb=w*R.RATES[t]*1e9; opt_in = L["laser_opt_W"]*10**(-(0.7 if off else 0.35))
    Pd=e_dram*1e-12*tb; Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024; Ptx=0 if off else R.E_TX_BASE*R.ACT*1e-12*tb
    q=dist(Pd,Ptop,Ptx,opt_in)
    Rif = R_IF_HB if "b" in levers else Rif_muf; Rb = (Rbot2 or RBOT_2S) if "a" in levers else RBOT_1S
    ceil=ceiling(q,Rif,Rtop,Rb); P=q.sum()
    v="feasible" if P<=0.85*ceil else "marginal" if P<=ceil else "not feasible"
    pkg=P+L["laser_W"]+(R.E_TX_BASE*R.ACT*1e-12*tb if off else 0)
    return dict(instack=round(P,1),dram=round(Pd,1),ceiling=round(ceil,1),package=round(pkg,1),laser_W=L["laser_W"],worst_dBm=L["worst_dBm"],link=L["link"],verdict=v,le75=bool(P<=75))
if __name__=="__main__":
    out={"cal":{k:[float(x) for x in v] for k,v in CAL.items()},"Rif_muf":Rif_muf,"Rtop":Rtop,"R_IF_HB":R_IF_HB,"R_SI":R_SI,"DRAM_ROAD_FG":DRAM_ROAD_FG,"rows":{}}
    for t in "CPM":
        for w in [8192,10240,12288]:
            k=f"{t}-{w}"; r={}
            r["before"]=version(t,w,""); r["a"]=version(t,w,"a"); r["b"]=version(t,w,"b"); r["ab"]=version(t,w,"ab"); r["abd"]=version(t,w,"abd")
            r["abd_bot2.0"]=version(t,w,"abd",Rbot2=2.0); r["abd_bot0.6"]=version(t,w,"abd",Rbot2=0.6)
            r["abd_FG"]=version(t,w,"abd",DRAM_ROAD_FG); r["abd_today_FG"]=version(t,w,"abd",1.28); r["abd_today"]=version(t,w,"abd",2.72)
            out["rows"][k]=r; print(k,{x:(y["instack"],y["ceiling"],y["verdict"]) for x,y in r.items()})
    out["thin_die_dR_frac"]= float(16*(R_SI*(1-25/35))/(8*Rif_muf+Rtop))
    print("cal",out["cal"],"Rif",Rif_muf,"Rtop",Rtop,"RIF_HB",R_IF_HB,"thin",out["thin_die_dR_frac"],"FGroad",DRAM_ROAD_FG)
    json.dump(out,open("thermal2_results.json","w"),indent=1)
    ids=list(out["rows"]); x=np.arange(9)
    fig,ax=plt.subplots(figsize=(10,5))
    for off,key,lab,c in [(-0.3,"before","Sec. 23 before (in-stack W)","#999"),(0,"abd","After levers a+b+d (in-stack W)","#36c"),(0.3,"abd_FG","After + (c) fine-grained DRAM (optimistic)","#3a3")]:
        ax.bar(x+off,[out["rows"][i][key]["instack"] for i in ids],0.3,label=lab,color=c)
    ax.plot(x,[out["rows"][i]["before"]["ceiling"] for i in ids],"k--",label="Ceiling before (single-sided, MR-MUF)")
    ax.plot(x,[out["rows"][i]["abd"]["ceiling"] for i in ids],"r-o",label="Ceiling after (two-sided + hybrid bonding)")
    ax.axhline(75,color="gray",ls=":"); ax.set_xticks(x,ids,rotation=30); ax.set_ylabel("W per stack"); ax.legend(fontsize=7)
    ax.set_title("FIG. 14 - Section 23.11 heat levers: in-stack heat vs cooling ceiling (engineering estimate, 6.0 dB)")
    fig.tight_layout(); fig.savefig("chart8_sec23_11_levers.png",dpi=130)
