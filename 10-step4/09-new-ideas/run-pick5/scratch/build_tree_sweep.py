import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/run-pick5-/scratch')
from build_manifold2 import *
if __name__=='__main__':
    jobs=[]
    for fl in S._LIQ73:
        for tier,dP in TIERS:
            for H in (0.06,0.10,0.30):
                for W_ in (0.19,0.30,0.45,1.0):
                    for L in (0.10,0.30):
                        for sh in COM: jobs.append((fl,'Al',tier,dP,H,sh,W_,L,False))
    t=time.time()
    def key(a): return '|'.join(map(str,a))
    with mp.Pool(8) as p: res=p.map(job,jobs,chunksize=4)
    out={}
    for a,(k,v) in zip(jobs,res): out['|'.join(map(str,a[:8]))]=v
    json.dump(out,open(OUT+'tree-sweep.json','w')); print(len(out),time.time()-t)
