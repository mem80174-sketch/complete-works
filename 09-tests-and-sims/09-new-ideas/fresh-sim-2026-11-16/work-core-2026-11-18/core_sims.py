# -*- coding: utf-8 -*-
"""Sims for the CORE document. The-only supply (saved package TB/s from REDO2, worst/normal/best) against PUBLIC per-core demand (A).
S-A feed bound: how many cores the package feed could serve with no stall (upper bound, not a core count).
S-B lane repair (the spare lanes, the pick A6): chance a tower is whole after bonding, 3 failure rates."""
import json,math
O=json.load(open('../work-redo2-2026-11-18/results/rb_summary.json'))
# public per-core memory bandwidth: EPYC 9965 614 GB/s / 192 cores = 3.2; Xeon 6980P 844.8/128 = 6.6; worst-case bandwidth-hungry (A) 20
DEM={"best":3.2,"mid":6.6,"worst":20.0}
out={"S-A":[],"S-B":[]}
for sk,d in O["sets"].items:
    row=dict(set=sk)
    for c in ("worst","mid","best"):
        tbs=d["TBs"][c]; row[c]=dict(TBs=tbs,cores_fed=None if tbs is None else round(tbs*1000/DEM[c]))
    out["S-A"].append(row)
def pgood(n,spare_frac,p):
    k=int(n*spare_frac); # tower good if failures <= k ; log-space binomial cdf
    lp=math.log(p); lq=math.log(1-p); tot=0.0
    for i in range(0,k+1):
        lc=math.lgamma(n+1)-math.lgamma(i+1)-math.lgamma(n-i+1)
        tot+=math.exp(lc+i*lp+(n-i)*lq)
    return tot
for n in (1024,2048,4096):
    for sp in (0.0,0.05,0.10):
        out["S-B"].append(dict(lanes=n,spare=sp,worst=pgood(n,sp,0.04),mid=pgood(n,sp,0.01),best=pgood(n,sp,0.001)))
json.dump(out,open('core_sims.json','w'),indent=1)
for r in out["S-A"]: print(r['set'],{c:(r[c]['TBs'] and round(r[c]['TBs']),r[c]['cores_fed']) for c in ('worst','mid','best')})
for r in out["S-B"]: print(r['lanes'],r['spare'],'%.4f %.4f %.4f'%(r['worst'],r['mid'],r['best']))
# ---- S-A2: CPU-package towers from cpu_sim.json (the towers, 16 Nov) derated by the REDO2 TB/s survival of the matching set
CS=json.load(open('../results/cpu_sim.json'))["towers"]
out["S-A2"]=[]
for t in CS:
    sk=t["gen_key"]; d=O["sets"][sk]
    row=dict(set=sk,towers=t["towers"],bits=t["bits_per_tower"],rate=t["rate_Gbps"],paper_TBs=t["TBs"],x_vs_EPYC=t["x_vs_EPYC_DDR5"])
    for c in ("worst","mid","best"):
        surv=d["TBs"][c]/d["TBs"]["paper"]; tb=t["TBs"]*surv
        row[c]=dict(surv=round(surv,3),TBs=round(tb,2),cores_fed=round(tb*1000/DEM[c]),x_vs_EPYC=round(tb*1000/614,1))
    out["S-A2"].append(row)
json.dump(out,open('core_sims.json','w'),indent=1)
for r in out["S-A2"]: print(r['set'],r['towers'],r['bits'],r['paper_TBs'],{c:(r[c]['TBs'],r[c]['cores_fed'],r[c]['x_vs_EPYC']) for c in ('worst','mid','best')})
