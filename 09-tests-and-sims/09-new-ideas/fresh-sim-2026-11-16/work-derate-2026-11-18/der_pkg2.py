# -*- coding: utf-8 -*-
"""Extra runs: non-thermal-only corners (for tiers that are power-capped or not heat-limited) with the saved classes."""
import os, sys, json, time
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import der_pkg as D, der_params as DP
THERMAL=("Rtop","gside","Rif","Rcav","pump_drop","hotspot","inlet","pitch")
if __name__=="__main__":
    SH=D.best_shapes; tasks=[]
    for sk in ("Gen-1|today","Gen-1|near","Gen-2|near","Gen-2|ceiling"):
        cn=D.SAVED[sk]; sh=SH[(sk,cn)]
        for c in ("worst","mid","best"):
            p=DP.case(c)
            for k in THERMAL: p[k]=DP.PAPER[k]
            tasks.append((f"nonthermal|{sk}|{c}",sk,cn,sh,p,None))
    with Pool(8,initializer=D.init) as pool: res=pool.map(D.run,tasks)
    json.dump(res,open(os.path.join(HERE,"results/der_pkg2.json"),"w")); print("done",len(res))
