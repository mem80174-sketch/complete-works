import os, sys, json
from multiprocessing import Pool
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import der_pkg as D, der_params as DP
if __name__=="__main__":
    SH=D.best_shapes(); tasks=[]
    for sk in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
        cn=D.SAVED[sk]; sh=SH[(sk,cn)]; w=DP.case("worst")
        tasks.append((f"ctr_E|{sk}|worst",sk,cn,sh,dict(w,E=1.10),None))
        tasks.append((f"ctr_wpe|{sk}|worst",sk,cn,sh,dict(w,wpe=0.92),None))
        al=dict(w,loss_db=0.35,Rtop=1.15,gside=0.90,inlet=40.0,pump_drop=0.0,hotspot=0.03,rate=0.95,deliver=0.98,E=1.10,wpe=0.92)
        tasks.append((f"ctr_all|{sk}|worst",sk,cn,sh,al,None))
    with Pool(6,initializer=D.init) as p: res=p.map(D.run,tasks)
    r=json.load(open(HERE+"/results/der_pkg.json")); json.dump(r+res,open(HERE+"/results/der_pkg.json","w")); print("added",len(res))
