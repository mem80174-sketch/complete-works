#!/usr/bin/env python3
"""Rack-level power + cooling built from the methods (pt474u). Reuses ceiling_v4.py (sandboxed model). Inputs: results/ceiling_v4.json.
Sourced anchors: GB200 NVL72 rack 132 kW (HPE/Supermicro datasheets), 576 TB/s HBM3E per rack (nvidia.com GB200 NVL72 specs),
45 C max inlet (QCT), 800 VDC: up to +5 % end-to-end efficiency, 1 MW racks from 2027 (NVIDIA technical blog), AC chains can be <90 % (NVIDIA).
ASSUMPTIONS: chain efficiency 0.88 (54 V/AC) -> 0.93 (800 VDC); 85 % of rack power reaches memory packages (rest CPUs, switches, pumps);
rack comb-laser shelf WPE 0.30 with +1.5 dB fibre/connector loss; predictive (latch-signal) control lets the tower margin go 15 % -> 10 %."""
import os, json, copy
H=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(H,"ceiling_v4.py")
exec(open(os.path.join(H,"ceiling_v4.py")).read().split("if __name__")[0])
RES=json.load(open(os.path.join(H,"..","results","ceiling_v4.json")))["results"]
NVL72=dict(rack_kW=132,TBs=576)
VRNVL72=dict(rack_kW=227,TBs=1400)  # fresh-sim 16 Nov 2026: Vera Rubin NVL72 yardstick (NVIDIA), added alongside the old GB200 field
def summ(f,eta,gated=0.0):
    tb=sum(x["n"]*x["TBs"] for x in f.values())/3; wall=sum(x["wall_W"]-gated*x["laser_W"] for x in f.values())/3/1000
    pkg=sum(x["pkg_W"] for x in f.values())/3/1000; p=f["P"]
    per_kW=p["n"]*p["TBs"]/((p["wall_W"]-gated*p["laser_W"])/1000)*eta*0.85
    return dict(P_pkg_TBs=round(p["n"]*p["TBs"]),P_pkg_kW=round(p["pkg_W"]/1000,1),P_wall_kW=round((p["wall_W"]-gated*p["laser_W"])/1000,1),
                laser_kW=round(p["laser_W"]/1000,1),rack_TBs_per_kW=round(per_kW,1),TBs_132kW_rack=round(per_kW*132),TBs_1MW_rack=round(per_kW*1000),
                x_NVL72_same_rack_power=round(per_kW*132/NVL72["TBs"],1),x_VR_NVL72_per_kW=round(per_kW/(VRNVL72["TBs"]/VRNVL72["rack_kW"]),1),margin_P=p["margin"])
out={"anchors":NVL72,"steps":{},"capped":{}}
for key in ("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
    gen,hz=key.split("|"); K=dict(RES[key]["knobs"]); st=[]
    base=dict(K,inlet=40,margin=0.15,ext_laser=False)
    steps=[("S0 baseline (40 C inlet, 15 % margin, 54 V/AC chain)",base,0.88,0.0),
           ("S1 + 800 VDC + on-package/backside VR (known)",base,0.93,0.0),
           ("S2 + predictive coolant/VR from latch+gating signal (margin 10 %)",dict(base,margin=0.10),0.93,0.0),
           ("S3 + latch-coordinated laser gating, 50 % average activity (energy, not peak)",dict(base,margin=0.10),0.93,gm),
           ("S4 + rack comb-laser shelf over fibre (lasers off package)",dict(base,margin=0.10,ext_laser=True,wpe=0.30),0.93,gm),
           ("S5 warm-water 45 C inlet for heat reuse (instead of 40 C)",dict(base,margin=0.10,ext_laser=True,wpe=0.30,inlet=45),0.93,gm),
           ("S6 cold 30 C inlet (max speed, chiller energy)",dict(base,margin=0.10,ext_laser=True,wpe=0.30,inlet=30),0.93,gm)]
    for name,KK,eta,gt in steps:
        f=family(gen,KK)
        st.append(dict(step=name,**(summ(f,eta,gt) if f else {"infeasible":True})))
        print(key,st[-1],flush=True)
    out["steps"][key]=st
    if hz!="today":
        cap=[]
        for kW in (6,12,25):
            for ext in (False,True):
                KK=dict(base,margin=0.10,ext_laser=ext,wpe=0.30 if ext else K["wpe"]); f=family(gen,KK,cap_W=kW*1000)
                cap.append(dict(pkg_cap_kW=kW,ext_laser=ext,P_pkg_TBs=None if not f else round(f["P"]["n"]*f["P"]["TBs"])))
        out["capped"][key]=cap; print(key,cap,flush=True)
json.dump(out,open(os.path.join(H,"..","results","rack_v4.json"),"w"),indent=1)
