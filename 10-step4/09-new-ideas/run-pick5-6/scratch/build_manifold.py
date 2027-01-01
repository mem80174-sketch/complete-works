import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
OUT='/workspace/legal/09-new-ideas/run-pick5-/manifold/'
TIERS=(('C',2e3),('M',1e4),('P',5e4)); HS=(0.06,0.10,0.15,0.30)
COM=S._COMMON76+S._HIS76
def job(a):
    fl,mat,tier,dP,H,shape,W_,L,wall=a
    sh='plate (stretched vertical rect duct)' if wall else shape
    ideal=S._best76(fl,mat,sh,dP,H,20.0,L,wall)
    b,bc=S._man_best78(fl,mat,sh,dP,H,20.0,L,W_,wall)
    key='|'.join(map(str,(fl,mat,tier,round(H*1e3),'HYB' if wall else shape,W_,L)))
    if not b or not ideal: return key,None
    return key,{'fluid':fl,'material':mat,'tier':tier,'dP':dP,'H_mm':round(H*1e3),'shape':'HYBRID' if wall else shape,'W':W_,'L':L,'q_ideal':ideal[0],'q_man_mean':b['q_foot_mean'],'q_man_worst':b['q_foot_worst'],'q_fin_after_head':b['q_mean'],'area_factor':b['area_factor'],'man_frac':b['man_frac'],'delta_Pa':b['delta_Pa'],'delta_over_dPfin':b['delta_Pa']/b['dPfin_Pa'],'wm_mm':b['wm']*1e3,'cfg':b['cfg'],'u_header':b['u_header'],'Re_header':b['Re_header'],'t':b['t'],'S':b['S'],'U_better_than_Z':bc.get('U',{}).get('q_foot_mean',0)>=bc.get('Z',{}).get('q_foot_mean',0)}
if __name__=='__main__':
    jobs=[]
    for fl in S._LIQ73:
        for mat in S._MAT73:
            for tier,dP in TIERS:
                for H in HS:
                    for sh in COM: jobs.append((fl,mat,tier,dP,H,sh,0.10,0.10,False))
                    jobs.append((fl,mat,tier,dP,H,None,0.10,0.10,True))
    # width sensitivity for the three default shapes at 100 mm, Al
    for fl in S._LIQ73:
        for tier,dP in TIERS:
            for W_ in (0.05,0.30):
                jobs.append((fl,'Al',tier,dP,0.10,S._DEF76[fl][0],W_,0.10,False))
    t=time.time()
    with mp.Pool(8) as p: res=dict(p.map(job,jobs,chunksize=4))
    json.dump(res,open(OUT+'manifold-modes.json','w'))
    print(len(res),sum(1 for v in res.values() if v),time.time()-t)
