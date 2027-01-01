# Supplementary: count scene-log recalls and compare with a generic nearest-cached-frame reuse baseline.
import cv2, numpy as np, json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('eval.py').read(); exec(src[:src.index('R={}')])
cv2.setNumThreads(1)
def cache_sel(F,thr,maxh,K=4):
    # generic: keep the last K processed frames; reuse one if close enough
    s=[0]; src=[0]; ref=0; lt=0
    for i in range(1,len(F)):
        if diff(F[i],F[ref])>thr or i-lt>=maxh:
            c=min(s[-K:],key=lambda j:diff(F[i],F[j]))
            if diff(F[i],F[c])<thr: ref=c
            else: s.append(i); ref=i
            src.append(ref); lt=i
        else: src.append(src[-1])
    return s,src
R={}
for p in sorted(glob.glob('cache2/*.npz')):
    z=np.load(p,allow_pickle=True); F=z['small'].astype(np.float32); dets=list(z['dets']); n=len(F)
    if np.mean([len(d) for d in dets])<0.5: continue
    gts=[d[:,:4] for d in dets]; D=np.r_[0,[diff(F[i],F[i-1]) for i in range(1,n)]]
    row={}
    for bud in (0.2,0.1):
        k=int(round(bud*n))
        s,sr=tune(lambda t:sel_full(F,t,20,D),k,0.01,400)
        S=set(s); rec=sum(1 for i in range(1,n) if sr[i]!=sr[i-1] and sr[i]!=i)
        s2,sr2=tune(lambda t:cache_sel(F,t,20),k,0.01,400)
        row[str(bud)]=dict(recalls=rec,calls=len(s),cache4=f1([dets[j] for j in sr2],gts),cache_share=len(s2)/n)
    R[os.path.basename(p)[:-4]]=row; print(p,row,flush=True)
agg={b:float(np.mean([r[b]['cache4'] for r in R.values()])) for b in ('0.2','0.1')}
json.dump(dict(clips=R,agg=agg),open('logcheck.json','w'),indent=1); print(agg)
