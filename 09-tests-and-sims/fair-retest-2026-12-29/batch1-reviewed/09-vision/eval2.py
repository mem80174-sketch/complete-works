import cv2, numpy as np, json, os, glob
cv2.setNumThreads(1)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('eval.py').read(); exec(src[:src.index('R={}')])
cv2.setNumThreads(1)
R={}
for p in sorted(glob.glob('cache2/*.npz')):
    z=np.load(p,allow_pickle=True); G=z['small']; F=G.astype(np.float32); dets=list(z['dets']); n=len(F)
    if np.mean([len(d) for d in dets])<0.5: continue
    gts=[d[:,:4] for d in dets]
    D=np.r_[0,[diff(F[i],F[i-1]) for i in range(1,n)]]
    flows=[None]+[cv2.calcOpticalFlowFarneback(G[i-1],G[i],None,0.5,3,15,3,5,1.2,0) for i in range(1,n)]
    row={'frames':n}
    for bud in (0.2,0.1):
        k=int(round(bud*n)); res={}
        fx=list(np.linspace(0,n,k,endpoint=False).astype(int))
        sels={'fixed':fx,'hold':tune(lambda t:sel_hold(F,t,20),k,0.01,200),
          'reducto':tune(lambda t:sel_reducto(F,t),k,1e-4,1.0),'cumulative':tune(lambda t:sel_cum(D,t),k,0.01,5000)}
        for nm,s in sels.items(): res[nm]=dict(f1=f1([dets[j] for j in hold_src(s,n)],gts),share=len(s)/n)
        s,sr=tune(lambda t:sel_full(F,t,20,D),k,0.01,400)
        res['hold_cusum_log']=dict(f1=f1([dets[j] for j in sr],gts),share=len(s)/n)
        for nm,s in (('glimpse',sels['reducto']),('fixed_flow',fx),('hold_flow',sels['hold'])):
            res[nm]=dict(f1=f1(flow_eval(s,dets,flows,2,2,n),gts),share=len(s)/n)
        row[str(bud)]=res
    R[os.path.basename(p)[:-4]]=row; print(p,flush=True)
agg={}
for bud in ('0.2','0.1'):
    ms=list(next(iter(R.values()))[bud])
    agg[bud]={m:float(np.mean([r[bud][m]['f1'] for r in R.values()])) for m in ms}
    agg[bud+'_share']={m:float(np.mean([r[bud][m]['share'] for r in R.values()])) for m in ms}
    for a in ('hold','hold_cusum_log'):
        agg[bud+'_wins_'+a]={b:int(sum(r[bud][a]['f1']>r[bud][b]['f1'] for r in R.values())) for b in ms if b!=a}
json.dump(dict(clips=R,agg=agg),open('results2.json','w'),indent=1); print(json.dumps(agg,indent=1))
