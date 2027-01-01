# -*- coding: utf-8 -*-
"""Numbered choice S-1: supercritical CO2 in the cavity classes (Gen-2 near C4, Gen-2 ceiling C5). Rcav multiplied by 1/h_ratio from sf_study (laminar micro-gap). Choice, not adopted."""
import os,sys,json
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18"); sys.path.insert(0,DER)
import der_pkg as D, der_params as DP
if __name__=="__main__":
    SH=D.best_shapes; tasks=[]
    for sk in ("Gen-2|near","Gen-2|ceiling"):
        cn=D.SAVED[sk]; sh=SH[(sk,cn)]
        for lab,hr in (("base",1.0),("best",1/0.11),("mid",1/0.07),("worst",1/0.06)):
            p=DP.case("paper"); p["Rcav"]=hr; tasks.append((f"S1|{sk}|paper|{lab}",sk,cn,sh,p,None))
            m=DP.case("mid"); m["Rcav"]=1.1*hr; tasks.append((f"S1|{sk}|mid|{lab}",sk,cn,sh,m,None))
    with Pool(2,initializer=D.init) as pool: res=pool.map(D.run,tasks)
    json.dump(res,open(HERE+"/results/sf_pkg.json","w")); print("done")
