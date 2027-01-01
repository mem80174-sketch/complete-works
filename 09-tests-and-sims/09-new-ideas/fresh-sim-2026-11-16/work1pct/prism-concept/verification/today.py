#!/usr/bin/env python3
"""Section 23.12: what is buildable with TODAY's DRAM energy (engineering estimates). Uses redesign/thermal2 models.
Today's DRAM core energy = 2.72 pJ/bit (HBM2 activation 1.21 + on-die data movement 1.51, O'Connor & Chatterjee MICRO 2017)."""
import json, numpy as np
import redesign as R, simulate as S, thermal2 as T
E_TODAY=2.72; E_FG=1.28
# per-lane laser (optical W at laser, per lit lane) from the link MC, with/without lever d (+1 dB coupler)
def per_lane(tier, d):
    S.P["aging_temp_margin"]=2.0 if d else 1.0
    L=R.link(tier,2048,"BF",stacks=60); S.P["aging_temp_margin"]=1.0
    return L["laser_opt_W"]/2048, L["laser_W"]/2048, L["worst_dBm"], L["link"]
PL={(t,d):per_lane(t,d) for t in "CM" for d in (0,1)}
def calc(tier,w,rate,levers,e=E_TODAY):
    d="d" in levers; po,pe,worst,lk=PL[("M" if tier=="M" else "C",int(d))]
    tb=w*rate*1e9; opt_in=po*w*10**(-(0.7 if d else 0.35))
    Pd=e*1e-12*tb; Ptop=R.E_LATCH*1e-12*tb+R.CLK_W_PER_KBIT*w/1024; Ptx=0 if d else R.E_TX_BASE*R.ACT*1e-12*tb
    q=T.dist(Pd,Ptop,Ptx,opt_in); Rif=T.R_IF_HB if "b" in levers else T.Rif_muf; Rb=T.RBOT_2S if "a" in levers else T.RBOT_1S
    ceil=T.ceiling(q,Rif,T.Rtop,Rb); P=q.sum()
    v="feasible" if P<=0.85*ceil else "marginal" if P<=ceil else "not feasible"
    pkg=P+pe*w+(R.E_TX_BASE*R.ACT*1e-12*tb if d else 0)
    return dict(tier=tier,bits=w,rate=rate,TBs=round(w*rate/8000,3),instack=round(P,1),dram=round(Pd,1),ceiling=round(ceil,1),
                package=round(pkg,1),laser_W=round(pe*w,1),pJ_instack=round(P/(tb*1e-12),2),pJ_package=round(pkg/(tb*1e-12),2),verdict=v,link=lk,worst_dBm=worst)
COOL={"single-sided (MR-MUF) + d":"d","two-sided + hybrid bonding + d":"abd"}
out={"sec19":{},"sec20":{},"max":{},"hbm4e":{}}
for cname,lv in COOL.items():
    out["sec19"][cname]=[calc(t,w,r,lv) for t,r in [("C",8),("P",11),("M",10)] for w in [2000,2250,2500,2750,3000]]
    out["sec20"][cname]=[calc(t,w,r,lv) for t,r in [("C",16),("P",20),("M",18)] for w in [4096,5120,6144,7168,8192]]
    # largest feasible width (step 128) at each tier's older and newer rates
    for t,rates in [("C",[8,16]),("P",[11,18,20]),("M",[10,17,18])]:
        for r in rates:
            best=None
            for w in range(1024,16385,128):
                x=calc(t,w,r,lv)
                if x["verdict"]=="feasible": best=x
            out["max"][f"{cname}|{t}@{r}"]=best
# HBM4E reference (published: 2,048 bits, 16 Gbps, ~4 TB/s; ~75-80 W class per stack from secondary roadmap sources)
out["hbm4e"]=dict(TBs=4.096,W_class=(75,80),pJ=(round(75/32.768,2),round(80/32.768,2)))
# same-bandwidth comparison: the stack at 2,048 bits x 16 Gb/s today
for cname,lv in COOL.items():
    out["hbm4e"][f"design_2048x16|{cname}"]=calc("C",2048,16,lv)
json.dump(out,open("today_results.json","w"),indent=1)
for c in COOL:
    print("==",c)
    for x in out["sec19"][c]+out["sec20"][c]: print(f'{x["tier"]}-{x["bits"]}@{x["rate"]} {x["TBs"]} in {x["instack"]} ceil {x["ceiling"]} {x["verdict"]} pkg {x["package"]} pJ {x["pJ_instack"]}/{x["pJ_package"]}')
for k,v in out["max"].items(): print("MAX",k, v and (v["bits"],v["TBs"],v["instack"],v["ceiling"],v["package"]))
print(out["hbm4e"]); print({k:v for k,v in PL.items()})
