#!/usr/bin/env python3
"""Section 23.14: maximum FEASIBLE width (<=85 % of ceiling) per line at full lane rates (C16/P18/M17), widths in 512-bit steps.
Engineering estimates; cooling combos are implementation options (not the conception)."""
import json, math, numpy as np
import combos as K, redesign as R, simulate as S, thermal2 as T
def ev(t,w,cfg,e,stacks=60):
    S.P["aging_temp_margin"]=2.0; L=R.link(t,w,"BF",stacks=stacks); S.P["aging_temp_margin"]=1.0
    rate=R.RATES[t]; tb=w*rate*1e9; opt_in=L["laser_opt_W"]*10**(-0.7)
    Pd=e*1e-12*tb; Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024
    q=T.dist(Pd,Ptop,0,opt_in); c=float(K.ceiling(q,cfg)); P=float(q.sum())
    v="feasible" if P<=0.85*c else "marginal" if P<=c else "not feasible"
    pkg=P+L["laser_W"]+R.E_TX_BASE*R.ACT*1e-12*tb
    wg=math.ceil(L["lanes"]/32)
    return dict(tier=t,bits=w,rate=rate,TBs=round(w*rate/8000,2),instack=round(P,1),dram=round(Pd,1),ceiling=round(c,1),margin_pct=round(100*(1-P/c),1),
                package=round(pkg,1),laser_W=L["laser_W"],worst_dBm=L["worst_dBm"],link=L["link"],thermal=v,lanes=L["lanes"],
                waveguides_32col=wg,edge_pitch_um=round(44000/wg,1),Wcm2=round(P/1.21,1),
                overall=("feasible" if v=="feasible" and L["link"]=="feasible" else "not feasible" if "not" in (v+L["link"]) else "marginal"))
CF={"S3":K.COMBOS["S3 +e+f+h diamond spreader"],"S5":K.COMBOS["S5 +e+f+g+i Cu sidewall"]}
E={"today":2.72,"2035":R.D_ROAD}
out={}
for en,e in E.items():
    for cn,cfg in CF.items():
        for t in "CPM":
            # quick bracket with thermal-only estimate, then confirm with the link MC at candidates
            best=None
            for w in range(1024,32769,512):
                x=ev(t,w,cfg,e,stacks=12)
                if x["overall"]=="feasible": best=w
                elif best: break
            # confirm best and best+512 with full MC
            for w in (best,best+512):
                x=ev(t,w,cfg,e,stacks=150)
                out.setdefault(f"{en}|{cn}|{t}",{})[w]=x
            fin=[w for w,x in out[f"{en}|{cn}|{t}"].items() if x["overall"]=="feasible"]
            w=best
            while not fin:
                w-=512; x=ev(t,w,cfg,e,stacks=150); out[f"{en}|{cn}|{t}"][w]=x
                if x["overall"]=="feasible": fin=[w]
            out[f"{en}|{cn}|{t}"]["max"]=max(fin)
            print(en,cn,t,"max",max(fin),{w:(x["TBs"],x["instack"],x["ceiling"],x["margin_pct"],x["worst_dBm"],x["overall"]) for w,x in out[f"{en}|{cn}|{t}"].items() if w!="max"})
tim=json.load(open("sim_results.json"))["timing"]
out["timing"]={k:{kk:v[kk] for kk in v if kk.startswith("p") or kk.startswith("frac")} for k,v in tim.items() if k in("fold-equalised","unequalised 0/1 only")}
json.dump(out,open("maxw_results.json","w"),indent=1,default=str)
print(out["timing"])
