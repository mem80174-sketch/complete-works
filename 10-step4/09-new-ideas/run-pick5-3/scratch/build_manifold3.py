import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
OUT='/workspace/legal/09-new-ideas/run-pick5-/manifold3/'
TIERS=(('C',2e3),('M',1e4),('P',5e4)); HS=(0.06,0.10,0.15,0.30)
COM=S._COMMON76+S._HIS76
FLAT=tuple(x/1000.0 for x in (2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,9,10,20,40,80))
BR=tuple(x/1000.0 for x in (2,2.5,3,3.5,4,4.5,5,5.5,6))
WT=tuple(x/1000.0 for x in (2,3,4,5,6,10))
def job(a):
    fl,mat,tier,dP,H,shape,wall=a
    sh='plate (stretched vertical rect duct)' if wall else shape
    ts=S._tlist73(sh); ss=S._slist73(sh)
    pats=((2e-4,0.10),(2e-4,0.20)) if wall else ((0.0,0.0),)
    best={'mean':{'flat':None,'tree':None},'worst':{'flat':None,'tree':None}}
    for t in ts:
        if (not sh.startswith('open')) and t<2e-4: continue
        for S_ in ss:
            if S_<2e-4: continue
            for pat in pats:
                combos=[(1,wm,0.0) for wm in FLAT]+[(k,wm,wt) for k in (2,4,8) for wm in BR for wt in WT]
                for (k,wm,wt) in combos:
                    for cfg in ('U','Z'):
                        r=S._man_eval80(sh,fl,mat,dP,H,t,S_,pat,wall,20.0,0.10,0.10,wm,cfg,k,wt)
                        if not r or r.get('limited'): continue
                        kk='flat' if k==1 else 'tree'
                        rr=dict(q_foot_mean=r['q_foot_mean'],q_foot_worst=r['q_foot_worst'],q_mean=r['q_mean'],q_worst=r['q_worst'],wm=wm,wt=wt,k=k,cfg=cfg,t=t,S=S_,pat=list(pat),man_frac=r['man_frac'],area=r['area_factor'])
                        for obj,fld in (('mean','q_foot_mean'),('worst','q_foot_worst')):
                            b=best[obj][kk]
                            if b is None or r[fld]>b[fld]: best[obj][kk]=rr
    key='|'.join(map(str,(fl,mat,tier,round(H*1e3),'HYB' if wall else shape)))
    return key,best
if __name__=='__main__':
    jobs=[]
    for fl in S._LIQ73:
        for mat in S._MAT73:
            for tier,dP in TIERS:
                for H in HS:
                    for sh in COM: jobs.append((fl,mat,tier,dP,H,sh,False))
                    jobs.append((fl,mat,tier,dP,H,None,True))
    t=time.time()
    with mp.Pool(8) as p: res=dict(p.map(job,jobs,chunksize=2))
    json.dump(res,open(OUT+'manifold3-modes.json','w'))
    print('modes',len(res),time.time()-t,flush=True)
