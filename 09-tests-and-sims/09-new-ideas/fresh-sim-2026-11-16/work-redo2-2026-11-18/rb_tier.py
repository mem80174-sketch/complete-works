# -*- coding: utf-8 -*-
import os, sys, json
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18"); sys.path.insert(0,DER)
import der_pkg as D, der_params as DP
THERMAL=("Rtop","gside","Rif","Rcav","pump_drop","hotspot","inlet","pitch")
def nt(p):
    for k in THERMAL: p[k]=DP.PAPER[k]
    return p
if __name__=="__main__":
    SH=D.best_shapes(); tasks=[]
    for sk in ("Gen-1|today","Gen-1|near","Gen-2|near","Gen-2|ceiling"):
        cn=D.SAVED[sk]; sh=SH[(sk,cn)]
        w=DP.case("worst"); w.update(loss_db=0.35,rate=0.95,deliver=0.98,E=1.10,wpe=0.92); tasks.append((f"ntcw|{sk}",sk,cn,sh,nt(w),None))
        m=DP.case("mid"); m.update(loss_db=0.30,E=1.0,deliver=1.0,wpe=0.95); tasks.append((f"ntcm|{sk}",sk,cn,sh,nt(m),None))
    with Pool(8,initializer=D.init) as pool: res=pool.map(D.run,tasks)
    json.dump(res,open(HERE+"/results/rb_tier.json","w")); print("done",len(res))
