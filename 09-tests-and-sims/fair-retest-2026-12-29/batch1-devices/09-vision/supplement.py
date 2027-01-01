# Supplementary: score the same selections with a different measure (edge-map difference),
# and compare with ffmpeg's standard mpdecimate duplicate-frame filter.
import numpy as np, subprocess, json, os, glob, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
clips=sorted(glob.glob('/workspace/x-*.mp4'))+['/workspace/aorus-z990.mp4','/workspace/extropic.mp4','/workspace/logicnlab-led.mp4']+sorted(glob.glob('/workspace/xvid/*.mp4'))
W,H=64,36
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-t','60','-i',p,'-vf',f'fps=10,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True)
    return np.frombuffer(r.stdout,np.uint8).reshape(-1,H,W).astype(np.float32)
def edges(F):
    gx=np.diff(F,axis=2)[:,:-1,:]; gy=np.diff(F,axis=1)[:,:,:-1]; return np.hypot(gx,gy)
def score(E,idx):
    idx=np.asarray(idx); pos=np.searchsorted(idx,np.arange(len(E)),side='right')-1
    return float(np.abs(E-E[idx[pos]]).mean())
def hold(F,thr,maxhold=50):
    ref=F[0]; last=0; s=[0]
    for i in range(1,len(F)):
        if np.abs(F[i]-ref).mean()>thr or i-last>=maxhold: ref=F[i]; last=i; s.append(i)
    return s
def mpdec(p,n):
    r=subprocess.run(['ffmpeg','-t','60','-i',p,'-vf','fps=10,mpdecimate,showinfo','-f','null','-'],capture_output=True,text=True)
    t=[float(x) for x in re.findall(r'pts_time:([0-9.]+)',r.stderr)]
    idx=sorted({min(n-1,int(round(x*10))) for x in t}|{0}); return idx
out={}
for c in clips:
    F=load(c); E=edges(F)
    m=mpdec(c,len(F)); k=len(m)
    # pick hold threshold giving about the same count
    lo,hi=0.0,255.0
    for _ in range(18):
        mid=(lo+hi)/2
        if len(hold(F,mid,10**9))>k: lo=mid
        else: hi=mid
    h=hold(F,hi,10**9)
    f=np.unique(np.linspace(0,len(F)-1,k,endpoint=False).astype(int))
    out[os.path.basename(c)]=dict(share=k/len(F),hold_share=len(h)/len(F),edge_hold=score(E,h),edge_mpdecimate=score(E,m),edge_fixed=score(E,f))
    print(os.path.basename(c),{a:round(b,3) for a,b in out[os.path.basename(c)].items()},flush=True)
mean={k:float(np.mean([v[k] for v in out.values()])) for k in next(iter(out.values()))}
json.dump(dict(clips=out,mean=mean),open('supplement.json','w'),indent=1); print(mean)
