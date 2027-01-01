# Supplementary ablation on the clip set: which part of hold_cusum_log helps, and does a baseline with a refresh timer match it?
import cv2, numpy as np, json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('eval.py').read(); exec(src[:src.index('R={}')])
cv2.setNumThreads(1)
def sel_c(F,thr,maxh):
    s=[0]; ref=F[0]; cus=0.
    for i in range(1,len(F)):
        d=diff(F[i],ref); cus=max(0.,cus+d/thr*2-0.5)
        if d>thr or cus>=10 or i-s[-1]>=maxh: s.append(i); ref=F[i]; cus=0.
    return s
def sel_rr(F,thr,maxh):
    s=[0]; ref=F[0]
    for i in range(1,len(F)):
        if (np.abs(F[i]-ref)>20).mean()>thr or i-s[-1]>=maxh: s.append(i); ref=F[i]
    return s
def sel_cr(D,thr,maxh):
    s=[0]; acc=0.
    for i in range(1,len(D)):
        acc+=D[i]
        if acc>=thr or i-s[-1]>=maxh: s.append(i); acc=0.
    return s
R={}
for p in sorted(glob.glob('cache2/*.npz')):
    z=np.load(p,allow_pickle=True); F=z['small'].astype(np.float32); dets=list(z['dets']); n=len(F)
    if np.mean([len(d) for d in dets])<0.5: continue
    gts=[d[:,:4] for d in dets]; D=np.r_[0,[diff(F[i],F[i-1]) for i in range(1,n)]]
    row={}
    for bud in (0.2,0.1):
        k=int(round(bud*n)); res={}
        for nm,fn,lo,hi in (('cusum_only',lambda t:sel_c(F,t,20),0.01,400),('reducto_refresh',lambda t:sel_rr(F,t,20),1e-4,1.0),
            ('cumulative_refresh',lambda t:sel_cr(D,t,20),0.01,5000),('cumulative_short',lambda t:sel_cr(D,t,int(1.5/bud)),0.01,5000),
            ('hold_short',lambda t:sel_hold(F,t,int(1.5/bud)),0.01,400)):
            s=tune(fn,k,lo,hi); res[nm]=f1([dets[j] for j in hold_src(s,n)],gts)
        row[str(bud)]=res
    R[os.path.basename(p)[:-4]]=row
agg={b:{m:float(np.mean([r[b][m] for r in R.values()])) for m in next(iter(R.values()))[b]} for b in ('0.2','0.1')}
json.dump(dict(clips=R,agg=agg),open('ablate.json','w'),indent=1); print(agg)
