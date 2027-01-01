import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
OUT='/workspace/legal/09-new-ideas/run-pick5-/header/'
TIERS=(('C',2e3),('M',1e4),('P',5e4)); HS=(0.06,0.10,0.15,0.30)
COM=S._COMMON76+S._HIS76
W=tuple(x/1000.0 for x in (1,1.25,1.5,1.75,2,2.5,3,3.5,4,4.5,5,5.5,6,7,8,10,20))
def job(a):
    fl,mat,tier,dP,H,shape,wall=a
    sh='plate (stretched vertical rect duct)' if wall else shape
    ts=S._tlist73(sh); ss=S._slist73(sh); pats=((2e-4,0.10),(2e-4,0.20)) if wall else ((0.0,0.0),)
    # per width: best (over fin geometry, U/Z) of worst-channel foot flux
    bw={wm:None for wm in W}
    for t in ts:
        if (not sh.startswith('open')) and t<2e-4: continue
        for S_ in ss:
            if S_<2e-4: continue
            for pat in pats:
                for wm in W:
                    for cfg in ('U','Z'):
                        r=S._man_eval80(sh,fl,mat,dP,H,t,S_,pat,wall,20.0,0.10,0.10,wm,cfg,1,0.0)
                        if not r or r.get('limited'): continue
                        v=r['q_foot_worst']
                        if bw[wm] is None or v>bw[wm]: bw[wm]=v
    key='|'.join(map(str,(fl,mat,tier,round(H*1e3),'HYB' if wall else shape)))
    return key,{str(k*1000):v for k,v in bw.items()}
if __name__=='__main__':
    jobs=[(fl,mat,tier,dP,H,sh,False) for fl in S._LIQ73 for mat in S._MAT73 for tier,dP in TIERS for H in HS for sh in COM]+[(fl,mat,tier,dP,H,None,True) for fl in S._LIQ73 for mat in S._MAT73 for tier,dP in TIERS for H in HS]
    t=time.time()
    with mp.Pool(8) as p: res=dict(p.map(job,jobs,chunksize=2))
    json.dump(res,open(OUT+'header-scan.json','w')); print('modes',len(res),time.time()-t,flush=True)
