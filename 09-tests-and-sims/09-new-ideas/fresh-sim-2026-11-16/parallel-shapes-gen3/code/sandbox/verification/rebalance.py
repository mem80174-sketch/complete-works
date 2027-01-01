#!/usr/bin/env python3
"""Section 23.14 rebalance (project 11:48-11:51 PM): tier order Commercial < Military < Private at every matching tier,
on bits AND TB/s, Gen-1 (today DRAM) and Gen-2 (2035 DRAM). Commercial unchanged (C16; S3 standard, S5 premium).
Military 17 Gb/s (+20 % spares), Private 18 Gb/s; both get the cheapest cooling combo on the ladder that keeps >=15 % margin
(Private at least S5). Engineering estimates; cooling combos are implementation options, not the conception."""
import json
import maxw as MW, combos as K, thermal2 as T
CF=dict(MW.CF)
CF["S6"]=dict(Rif=K.RIF_HB*K.E_TTSV,Rtop=K.RTOP*0.5,Rbot=K.RBOT_VC,g_side=K.G_SIDE)   # S5 with lidless top at x0.5 (strong end of cited band; assumption)
CF["P1"]=K.COMBOS["P1 premium: S5 + active interposer + g@0.5"]                      # research tier
LADDER=["S3","S5","S6","P1"]
uni=T.dist(1,0,0,0); ceil={k:round(float(K.ceiling(uni,v)),1) for k,v in CF.items()}
FAM={"today":{"C":[(2048,"S3"),(2560,"S3"),(3072,"S3"),(3584,"S5")],"M":[2560,3072,3584,4096],"P":[3072,3584,4096,4608]},
     "2035": {"C":[(10240,"S3"),(12288,"S3"),(13312,"S3"),(16384,"S5")],"M":[10752,12800,13824,16896],"P":[11264,13312,14336,17408]}}
TIER=["Standard 1","Standard 2","Standard 3","Premium"]
rows={}
for g,d in FAM.items():
    for t in "CMP":
        for i,item in enumerate(d[t]):
            if t=="C":
                w,c=item; x=MW.ev(t,w,CF[c],MW.E[g],stacks=150); x["combo"]=c
            else:
                w=item; start=1 if t=="P" else 0; x=None
                for c in LADDER[start:]:
                    y=MW.ev(t,w,CF[c],MW.E[g],stacks=150); y["combo"]=c
                    x=y
                    if y["overall"]=="feasible" and y["margin_pct"]>=15: break
            x.update(gen=g,tier=TIER[i]); rows[f"{g}|{t}|{i}"]=x
checks={}
for g in FAM:
    for i in range(4):
        c,m,p=(rows[f"{g}|{t}|{i}"] for t in "CMP")
        ok=c["bits"]<m["bits"]<p["bits"] and c["TBs"]<m["TBs"]<p["TBs"]
        checks[f"{g}|{TIER[i]}"]=ok
        for t,x in zip("CMP",(c,m,p)):
            print(g,TIER[i],t,x["bits"],x["TBs"],x["combo"],f'{x["margin_pct"]}%',x["overall"],"pkg",x["package"],"dBm",x["worst_dBm"])
        print("   order C<M<P:",ok)
json.dump(dict(ceilings=ceil,family=rows,order_checks=checks,
   notes="S6 = S5 with lidless liquid top factor 0.5 (strong end of cited band; assumption). P1 = S5 + thermally active interposer + top 0.5 (research tier). Margin = 1 - in-stack W / ceiling."),
   open("rebalance_results.json","w"),indent=1,default=str)
print(ceil)
