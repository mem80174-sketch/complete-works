# SUPER phase FIX: full exhaustive truth for the lock pass (3,538,944 base settings x 4 game-board x 3 encasing levels) per profile x case, so Lane A is checked against the real best.
# usage: lock_truth.py <round> <share>
import sys, json, itertools, math, time
import numpy as np
from multiprocessing import Pool
R=sys.argv[1]; SH=sys.argv[2]
src=open("ultra_lock.py").read(); src=src[:src.index("saved=json.load")]
sys.argv=["ultra_lock.py",R,SH]; ns={"__name__":"lk"}; exec(compile(src,"ultra_lock_defs","exec"),ns)
L=ns["L"]; ATK=ns["ATK"]; EPG=ns["EPG"]; EPE=ns["EPE"]; EPE2=ns["EPE2"]; SHARE=ns["SHARE"]
GB_L,GB_NS,GB_FP,GB_DOS,GB_Q=ns["GB_L"],ns["GB_NS"],ns["GB_FP"],ns["GB_DOS"],ns["GB_Q"]; EN_NS,EN_FP,EN_DOS=ns["EN_NS"],ns["EN_FP"],ns["EN_DOS"]
J=ns["J"]; iDOS=ATK.index("denial of service"); imz=L.NAMES.index("maze")
def cell(a):
    prof,case=a; wo,wf=L.PROFILES[prof]; es=L.ESC[case]; best=(-1,None); t0=time.time()
    # per-layer multipliers (independent of the base point except the maze overlap)
    LAY=[]
    for gb in range(4):
        for en in range(3):
            for mz in (0,1):
                f=np.ones(len(ATK)); dns=0.0; dfp=0.0; dq=0.0
                if gb:
                    e=np.minimum(.97,EPG*es*GB_L[gb])*(1-SHARE if mz else 1.0); ff=1-e; ff[iDOS]*=GB_DOS[gb]; f*=ff; dq=GB_Q[gb]; dfp+=L.FPM[case]*GB_FP[gb]; dns+=L.NSM[case]*GB_NS[gb]
                if en:
                    e=np.minimum(.97,(EPE if en==1 else EPE2)*es); ff=1-e; ff[iDOS]*=EN_DOS[en]; f*=ff; dfp+=L.FPM[case]*EN_FP[en]; dns+=L.NSM[case]*EN_NS[en]
                LAY.append((gb,en,mz,f,dns,dfp))
    for p in itertools.product(*[v for _,v in L.SP]):
        q,det,fp,ns_=L.probs(p,case); q=np.asarray(q); mz=1 if p[imz] else 0
        for gb,en,m2,f,dns,dfp in LAY:
            if m2!=mz: continue
            qq=np.minimum(q*f,.999); ph=.5*qq.max()+.5*qq.mean()
            j=-math.log(max(ph,1e-12))*math.exp(-wo*(ns_+dns)/100)*math.exp(-wf*(fp+dfp)*100)
            if j>best[0]: best=(j,tuple(p)+(gb,en))
    jj=J(best[1],case,prof)
    return f"{prof}|{case}",dict(truth_J=best[0],recheck_J=jj,best=[str(x) for x in best[1]],secs=time.time()-t0)
if __name__=="__main__":
    cells=[(p,c) for p in L.PROFILES for c in L.CASES]
    with Pool(7) as pl: out=dict(pl.map(cell,cells,chunksize=1))
    json.dump(out,open(f"ck/lock_truth_r{R}_share{SHARE}.json","w"),indent=1)
    for k,v in out.items(): print(k,round(v["truth_J"],5),round(v["recheck_J"],5),v["best"][-2:],round(v["secs"]))
