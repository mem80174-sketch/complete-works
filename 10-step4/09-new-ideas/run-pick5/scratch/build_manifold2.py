import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
OUT='/workspace/legal/09-new-ideas/run-pick5-/manifold2/'
TIERS=(('C',2e3),('M',1e4),('P',5e4)); HS=(0.06,0.10,0.15,0.30)
COM=S._COMMON76+S._HIS76
def ser(b): 
    if not b: return None
    return {k:(v if not isinstance(v,tuple) else list(v)) for k,v in b.items()}
def job(a):
    fl,mat,tier,dP,H,shape,W_,L,wall=a
    sh='plate (stretched vertical rect duct)' if wall else shape
    o=S._man_best80(fl,mat,sh,dP,H,20.0,L,W_,wall)
    key='|'.join(map(str,(fl,mat,tier,round(H*1e3),'HYB' if wall else shape,W_,L)))
    return key,{str(f):{k:ser(v) for k,v in d.items()} for f,d in o.items()}
def hjob(a):
    fl,H,dP=a
    h=S._man_best80(fl,'Al','plate (stretched vertical rect duct)',dP,H,20.0,0.10,0.10,True)
    pl={}
    for sh in S._SH73:
        b=S._man_best80(fl,'Al',sh,dP,H,20.0,0.10,0.10,False)
        for f,d in b.items():
            if d['all'] and d['all']['q_foot_mean']>pl.get(f,(0,None))[0]: pl[f]=(d['all']['q_foot_mean'],sh)
    return (fl,H,dP),{str(f):{'hyb':ser(h[f]['all']),'plain_q':pl.get(f,(0,None))[0],'plain_shape':pl.get(f,(0,None))[1]} for f in h}
if __name__=='__main__':
    jobs=[]
    for fl in S._LIQ73:
        for mat in S._MAT73:
            for tier,dP in TIERS:
                for H in HS:
                    for sh in COM: jobs.append((fl,mat,tier,dP,H,sh,0.10,0.10,False))
                    jobs.append((fl,mat,tier,dP,H,None,0.10,0.10,True))
    t=time.time()
    with mp.Pool(8) as p: res=dict(p.map(job,jobs,chunksize=4))
    json.dump(res,open(OUT+'manifold2-modes.json','w'))
    print('modes',len(res),time.time()-t,flush=True)
    grid=(500,1000,2000,3000,5000,10000,20000,50000)
    hj=[(fl,H,dP) for fl in S._LIQ73 for H in (0.06,0.10) for dP in grid]
    with mp.Pool(8) as p: hr=p.map(hjob,hj,chunksize=2)
    json.dump({'|'.join(map(str,k)):v for k,v in hr},open(OUT+'hybrid2-grid.json','w'))
    print('hybrid',len(hr),time.time()-t)
