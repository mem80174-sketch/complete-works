#!/usr/bin/env python3
"""Manufacturing / packaging screen (project 17 Nov 12:14 AM). Uses the base-v6 yield structure (panel/base yield x 99.5 % per tile attach,
44 tiles Gen-2 Best T4 on glass, 22 on B0opt) and PUBLIC cost data (sources in report §26):
 - CoWoS-L ~$1,000-1,100 per chip (B200 class), CoWoS-S ~$750 (Silicon Analysts 2026 estimate)
 - KGD test $5-15 per chiplet; wafer sort $5-15/die, final test $20-50+, burn-in $15-30+, system-level test $10-50+ for ~800 mm2 AI parts (same source)
 - rework is impossible once bonded in CoWoS-class flows (same source); a failed AI package is worth $30k-50k at rack stage (Teradyne via SemiEngineering)
Every Project-tooling Bot assumption is marked A. Writes ../results/mfg_screen.json"""
import json,os
H=os.path.dirname(os.path.abspath(__file__)); out={}
A=dict(attach_now=0.995, attach_kgd=(0.997,0.998), attach_rework=0.9995, bist_test_cut=(0.30,0.50))   # A: latch-BIST KGD sorting removes part of the per-attach loss caused by bad tiles; BIST cuts external tester time 30-50 %
for nm,base,n in (("Gen-2 Best T4, glass B2",(0.75,0.85),44),("Gen-2 Best T4, bridge B0opt",(0.98,0.98),22),("Gen-1 Value T3, glass B2",(0.75,0.85),17)):
    r={}
    for lab,att in (("today 99.5 %/attach",A["attach_now"]),("latch-BIST KGD sort 99.7 %",A["attach_kgd"][0]),("latch-BIST KGD sort 99.8 %",A["attach_kgd"][1]),("tile rework 99.95 %",A["attach_rework"])):
        r[lab]=[round(100*b*att**n,1) for b in base]
    r["good-package cost change vs today (packaging + tiles share), KGD 99.7-99.8 %"]=[round(100*(A["attach_now"]**n/A["attach_kgd"][i]**n-1),1) for i in (0,1)]
    out[nm]=r
# external test cost per package with N chiplets (sourced unit costs) and BIST share (A)
for n in (24,46):
    lo=n*5+20+15+10; hi=n*15+50+30+50
    out[f"test $ per package, {n} chiplets (KGD + final + burn-in + SLT)"]=dict(range_usd=[lo,hi],bist_saving_usd=[round(lo*A["bist_test_cut"][0]),round(hi*A["bist_test_cut"][1])])
out["assumptions"]=A
json.dump(out,open(os.path.join(H,"..","results","mfg_screen.json"),"w"),indent=1); print(json.dumps(out,indent=1))
