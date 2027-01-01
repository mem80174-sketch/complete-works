# Supplementary: tile-based trigger (largest tile change) and a shorter refresh, to give hold-until-change its best reading.
import cv2, numpy as np, json, os, glob, configparser
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('eval.py').read(); exec(src[:src.index('R={}')])
cv2.setNumThreads(1)
def tiles(a,b): return np.abs(a-b).reshape(6,30,8,40).mean((1,3))
def sel_tile(F,thr,maxh,q):
    s=[0]; ref=F[0]
    for i in range(1,len(F)):
        t=tiles(F[i],ref)
        if np.quantile(t,q)>thr or i-s[-1]>=maxh: s.append(i); ref=F[i]
    return s
R={}
for p in sorted(glob.glob('cache/*.npz')):
    sq=os.path.basename(p)[:-4]; z=np.load(p,allow_pickle=True); F=z['small'].astype(np.float32); dets=list(z['dets']); n=len(F)
    root=f'../data/mot/MOT17/train/{sq}'; cp=configparser.ConfigParser(); cp.read(root+'/seqinfo.ini'); fps=int(cp['Sequence']['frameRate'])
    gt=np.loadtxt(root+'/gt/gt.txt',delimiter=','); gt=gt[(gt[:,6]==1)&(gt[:,7]==1)&(gt[:,8]>=0.25)]
    gts=[gt[gt[:,0]==i+1][:,2:6] for i in range(n)]
    row={}
    for bud in (0.2,0.1):
        k=int(round(bud*n)); res={}
        for nm,fn in (('tile90',lambda t:sel_tile(F,t,2*fps,0.9)),('tilemax',lambda t:sel_tile(F,t,2*fps,1.0)),
                      ('hold_short_refresh',lambda t:sel_hold(F,t,int(round(1.5/bud))))):
            s=tune(fn,k,0.01,400); res[nm]=dict(f1=f1([dets[j] for j in hold_src(s,n)],gts),share=len(s)/n)
        row[str(bud)]=res
    R[sq]=row; print(sq,flush=True)
agg={b:{m:float(np.mean([r[b][m]['f1'] for r in R.values()])) for m in ('tile90','tilemax','hold_short_refresh')} for b in ('0.2','0.1')}
agg['share']={b:{m:float(np.mean([r[b][m]['share'] for r in R.values()])) for m in ('tile90','tilemax','hold_short_refresh')} for b in ('0.2','0.1')}
json.dump(dict(seqs=R,agg=agg),open('tiles.json','w'),indent=1); print(agg)
