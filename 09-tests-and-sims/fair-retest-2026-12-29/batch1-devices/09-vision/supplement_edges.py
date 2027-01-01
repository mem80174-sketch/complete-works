# Supplementary: rescore the main selections with edge-map error, a measure the selector does not use.
import numpy as np, subprocess, json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
clips=sorted(glob.glob('/workspace/x-*.mp4'))+['/workspace/aorus-z990.mp4','/workspace/extropic.mp4','/workspace/logicnlab-led.mp4']+sorted(glob.glob('/workspace/xvid/*.mp4'))
W,H=64,36
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-t','60','-i',p,'-vf',f'fps=10,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(-1,H,W).astype(np.float32)
def edges(F): return np.hypot(np.diff(F,axis=2)[:,:-1,:],np.diff(F,axis=1)[:,:,:-1])
def score(E,idx):
    idx=np.asarray(idx); pos=np.searchsorted(idx,np.arange(len(E)),side='right')-1
    return float(np.abs(E-E[idx[pos]]).mean())
def hold(F,thr,maxhold=50):
    ref=F[0]; last=0; s=[0]
    for i in range(1,len(F)):
        if np.abs(F[i]-ref).mean()>thr or i-last>=maxhold: ref=F[i]; last=i; s.append(i)
    return s
acc={t:[] for t in (2,5,10,20)}
for c in clips:
    F=load(c); E=edges(F); d=np.abs(np.diff(F,axis=0)).mean((1,2))
    for t in acc:
        h=hold(F,t); k=len(h)
        f=np.unique(np.linspace(0,len(F),k,endpoint=False).astype(int))
        sc=np.r_[0,np.sort(np.argsort(-d)[:k-1]+1)]
        acc[t].append((score(E,h),score(E,f),score(E,sc)))
R={t:dict(zip(('hold','fixed','scene'),np.mean(v,0).tolist()),wins_vs_fixed=int(sum(a<b for a,b,_ in v))) for t,v in acc.items()}
json.dump(R,open('supplement_edges.json','w'),indent=1); print(R)
