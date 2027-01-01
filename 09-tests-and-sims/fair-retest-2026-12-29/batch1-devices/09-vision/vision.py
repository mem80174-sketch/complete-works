import numpy as np, subprocess, json, os, glob
os.chdir(os.path.dirname(os.path.abspath(__file__)))
clips=sorted(glob.glob('/workspace/x-*.mp4'))+['/workspace/aorus-z990.mp4','/workspace/extropic.mp4','/workspace/logicnlab-led.mp4']+sorted(glob.glob('/workspace/xvid/*.mp4'))
W,H=64,36
def load(p):
    r=subprocess.run(['ffmpeg','-v','error','-t','60','-i',p,'-vf',f'fps=10,scale={W}:{H},format=gray','-f','rawvideo','-'],capture_output=True)
    a=np.frombuffer(r.stdout,np.uint8)
    return a.reshape(-1,H,W).astype(np.float32)
def hold(F,thr,maxhold=50):
    ref=F[0]; last=0; sent=[0]; err=0.0
    for i in range(1,len(F)):
        d=np.abs(F[i]-ref).mean()
        if d>thr or i-last>=maxhold: ref=F[i]; last=i; sent.append(i)
        err+=np.abs(F[i]-ref).mean()
    return sent,err/len(F)
def fixed(F,k):
    idx=np.unique(np.linspace(0,len(F)-1,k,endpoint=False).astype(int))
    err=0.0; j=0
    for i in range(len(F)):
        while j+1<len(idx) and idx[j+1]<=i: j+=1
        err+=np.abs(F[i]-F[idx[j]]).mean()
    return err/len(F)
def scene(F,k):
    # standard scene-change keyframes: top k-1 consecutive-frame differences
    d=np.abs(np.diff(F,axis=0)).mean((1,2))
    idx=np.r_[0,np.sort(np.argsort(-d)[:max(k-1,0)]+1)]
    err=0.0; j=0
    for i in range(len(F)):
        while j+1<len(idx) and idx[j+1]<=i: j+=1
        err+=np.abs(F[i]-F[idx[j]]).mean()
    return err/len(F)
def tiles(F,thr,maxhold=50,T=4):
    th,tw=H//T,W//T
    ref=F[0].copy(); age=np.zeros((T,T)); sent=T*T; err=0.0
    for i in range(1,len(F)):
        d=np.abs(F[i]-ref).reshape(T,th,T,tw).mean((1,3)); age+=1
        m=(d>thr)|(age>=maxhold)
        for a,b in zip(*np.nonzero(m)):
            ref[a*th:(a+1)*th,b*tw:(b+1)*tw]=F[i,a*th:(a+1)*th,b*tw:(b+1)*tw]; age[a,b]=0
        sent+=m.sum(); err+=np.abs(F[i]-ref).mean()
    return sent/(T*T*len(F)),err/len(F)
R={'clips':{}}
for c in clips:
    F=load(c)
    if len(F)<50: continue
    s0,e0=hold(F,-1); assert len(s0)==len(F) and e0==0
    row={'frames':len(F)}
    for thr in (2,5,10,20):
        s,e=hold(F,thr); k=len(s)
        tf,te=tiles(F,thr)
        row[f'thr{thr}']=dict(share=k/len(F),err_hold=e,err_fixed=fixed(F,k),err_scene=scene(F,k),
            tile_share=tf,tile_err=te,tile_err_fixed=fixed(F,max(1,round(tf*len(F)))))
    R['clips'][os.path.basename(c)]=row
    print(os.path.basename(c),{t:(round(v['share'],2),round(v['err_hold'],2),round(v['err_fixed'],2),round(v['err_scene'],2),round(v['tile_err'],2),round(v['tile_err_fixed'],2)) for t,v in row.items() if t!='frames'},flush=True)
agg={}
for thr in (2,5,10,20):
    rs=[r[f'thr{thr}'] for r in R['clips'].values()]
    agg[thr]={k:float(np.mean([r[k] for r in rs])) for k in rs[0]}
    agg[thr]['wins_vs_fixed']=sum(r['err_hold']<r['err_fixed'] for r in rs)
    agg[thr]['wins_vs_scene']=sum(r['err_hold']<r['err_scene'] for r in rs)
R['mean']=agg; R['validation']='threshold below zero sends every frame with zero error on every clip'
json.dump(R,open('results.json','w'),indent=1,default=float); print(json.dumps(agg,indent=1,default=float))
