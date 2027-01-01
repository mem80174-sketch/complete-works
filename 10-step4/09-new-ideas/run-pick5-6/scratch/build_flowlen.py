import sys,json,time,multiprocessing as mp
sys.path.insert(0,'/workspace/legal/09-new-ideas/STEP4-SIM-LIBRARY')
import simlib as S
exec(open('/workspace/legal/09-new-ideas/run-pick5-/step4/sims__a.py').read(),S.__dict__)
OUT='/workspace/legal/09-new-ideas/run-pick5-/flowlen/'
TIERS=(('C',2e3),('M',1e4),('P',5e4))
S._MAT73['Si']=(148.0,2330.0)
def cell(j):
    return S._flow_cell78(j)
def refrow(r):
    G=S._ref_G78(r); W_=r['W']; S._BUILD78['REF']=(W_,(r['L'],),r['Hs'],'ref')
    rows={}
    best={}
    for tier,dP in TIERS+(('own',r['dP_Pa']),):
        if tier=='own' and not r['dP_Pa']: continue
        bs=0;info=None
        for H in r['Hs']:
            for sh in S._COMMON76+S._HIS76:
                b,_=S._man_best78('water',r['mat'],sh,dP,H,20.0,r['L'],W_,False)
                if b and b['q_foot_mean']/20>bs: bs=b['q_foot_mean']/20; info=(sh,H)
        best[tier]=(bs,info)
    # head needed by the model to reach the product G (any shape, mid H)
    need=None
    for dP in [500*1.25**k for k in range(0,40)]:
        ok=False
        for H in r['Hs']:
            for sh in S._COMMON76+S._HIS76:
                b,_=S._man_best78('water',r['mat'],sh,dP,H,20.0,r['L'],W_,False)
                if b and b['q_foot_mean']/20>=G: ok=True;break
            if ok:break
        if ok: need=dP;break
    return {'id':r['id'],'G_product':G,'src':r['src'],'flow':r['flow'],'dP_product_Pa':r['dP_Pa'],'L':r['L'],'W':W_,'mat':r['mat'],'Hs':r['Hs'],
            'G_C':best['C'][0],'G_M':best['M'][0],'G_P':best['P'][0],'shape_C':best['C'][1],'shape_M':best['M'][1],'shape_P':best['P'][1],'G_own':best.get('own',(None,None))[0],'shape_own':best.get('own',(None,None))[1],
            'ratio_C':best['C'][0]/G,'ratio_M':best['M'][0]/G,'ratio_P':best['P'][0]/G,'ratio_own':(best['own'][0]/G if 'own' in best else None),'head_needed_Pa':need}
if __name__=='__main__':
    jobs=[]
    for b,(W_,Ls,Hs,_) in S._BUILD78.items():
        for tier,dP in TIERS:
            for L in Ls:
                for H in Hs:
                    for fl in S._LIQ73:
                        for mat in S._MAT73:
                            if mat=='Si': continue
                            jobs.append((b,tier,dP,L,H,fl,mat))
    t=time.time()
    with mp.Pool(8) as p: res=p.map(cell,jobs,chunksize=2)
    cells={}
    for j,v in res:
        if v: cells['|'.join(map(str,(j[0],j[1],j[3],round(j[4]*1e3,1),j[5][:5],j[6])))]=dict(v,build=j[0],tier=j[1],dP=j[2],L=j[3],H_mm=j[4]*1e3,fluid=j[5],mat=j[6])
    # ratio of longest to shortest L at tier M, default shape, per build (mean over fluids/mats/H)
    ratio={}
    for b,(W_,Ls,Hs,_) in S._BUILD78.items():
        rs=[]
        for k,v in cells.items():
            pass
        for H in Hs:
            for fl in S._LIQ73:
                for mat in ('Al','Cu'):
                    ks=[v for v in cells.values() if v['build']==b and v['tier']=='M' and v['H_mm']==H*1e3 and v['fluid']==fl and v['mat']==mat]
                    lo=[v for v in ks if v['L']==min(Ls)]; hi=[v for v in ks if v['L']==max(Ls)]
                    if lo and hi: rs.append(hi[0]['q_best']/lo[0]['q_best'])
        ratio[b]=[round(min(rs),2),round(sum(rs)/len(rs),2),round(max(rs),2)]
    json.dump({'cells':cells,'ratio_L':ratio},open(OUT+'flowlen-cells.json','w'))
    rows=[refrow(r) for r in S._REF78]
    json.dump({'rows':rows},open(OUT+'commercial-compare.json','w'),indent=1)
    print(len(cells),ratio,time.time()-t)
    for r in rows: print(r['id'][:40],'G prod',round(r['G_product']),'C/M/P',round(r['G_C']),round(r['G_M']),round(r['G_P']),'own',r['G_own'] and round(r['G_own']),'ratios',round(r['ratio_C'],2),round(r['ratio_M'],2),round(r['ratio_P'],2),'head needed',r['head_needed_Pa'])
