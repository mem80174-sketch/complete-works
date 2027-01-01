# -*- coding: utf-8 -*-
"""Variant sims driven ONLY by the own words ("try both", "all and combos", "all 3", "optimize each place"). Worst / normal / best.
Variants: hollow-core size (Q18: both or combos), coolant inlet / hot-place setting (Q20/place words), laser off-package vs on-package (the 'light: all three... tray lasers plus rack backup'), shape family (the 'all shapes').
Nothing optional-derived is searched; every variant is a value named or a saved class/shape of the."""
import os,sys,json,time
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); DER=os.path.join(os.path.dirname(HERE),"work-derate-2026-11-18"); sys.path.insert(0,DER); sys.path.insert(0,os.path.join(os.path.dirname(HERE),"work-redo2-2026-11-18"))
import der_pkg as D, der_params as DP
def go(t): return D.run(t)
if __name__=="__main__":
    SH=D.best_shapes; tasks=[]
    SETS=["Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near"]
    import pkg_sim as P
    with Pool(8,initializer=D.init) as pool:
        D.init; ST=P.sets
        for sk in SETS:
            cn=D.SAVED[sk]; sh0=SH[(sk,cn)]
            shapes=["square","rect4","rect8","hollow_rect4_c20","hollow_rect4_c30"] if "ceiling" in sk or "near" in sk else ["square","rect4"]
            for c in ("worst","mid","best"):
                tasks.append((f"base|{sk}|{c}",sk,cn,sh0,DP.case(c),None))
                for sh in shapes:
                    if sh!=sh0: tasks.append((f"shape|{sk}|{sh}|{c}",sk,cn,sh,DP.case(c),None))
                for inl in (30,40,45):
                    p=DP.case(c); p["inlet"]=float(inl); tasks.append((f"inlet|{sk}|{inl}|{c}",sk,cn,sh0,p,None))
                for el in (False,True):
                    tasks.append((f"laser|{sk}|{'off-package' if el else 'on-package'}|{c}",sk,cn,sh0,DP.case(c),{"ext_laser":el}))
        res=pool.map(go,tasks,chunksize=1)
    json.dump(res,open(HERE+"/results_vs.json","w"),default=str)
    print("done",len(res))
