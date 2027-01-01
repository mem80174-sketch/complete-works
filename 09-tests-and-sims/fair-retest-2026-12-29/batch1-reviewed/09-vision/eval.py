import cv2, numpy as np, json, os, glob, configparser
cv2.setNumThreads(2)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
def iou(a,b):
    ax2=a[:,0]+a[:,2]; ay2=a[:,1]+a[:,3]; bx2=b[:,0]+b[:,2]; by2=b[:,1]+b[:,3]
    iw=np.clip(np.minimum(ax2[:,None],bx2)-np.maximum(a[:,0,None],b[:,0]),0,None)
    ih=np.clip(np.minimum(ay2[:,None],by2)-np.maximum(a[:,1,None],b[:,1]),0,None)
    I=iw*ih; return I/(a[:,2,None]*a[:,3,None]+b[:,2]*b[:,3]-I+1e-9)
def match(d,g):
    if len(d)==0 or len(g)==0: return 0
    M=iou(d[:,:4],g); tp=0
    used=np.zeros(len(g),bool)
    for i in np.argsort(-d[:,4]):
        row=np.where(used,-1,M[i]); j=row.argmax()
        if row[j]>=0.5: used[j]=True; tp+=1
    return tp
def f1(dets,gts):
    tp=sum(match(d,g) for d,g in zip(dets,gts)); nd=sum(len(d) for d in dets); ng=sum(len(g) for g in gts)
    return 2*tp/max(nd+ng,1)
def diff(a,b): return float(np.abs(a-b).mean())
def sel_hold(F,thr,maxh):
    s=[0]; ref=F[0]
    for i in range(1,len(F)):
        if diff(F[i],ref)>thr or i-s[-1]>=maxh: s.append(i); ref=F[i]
    return s
def sel_full(F,thr,maxh,D):
    # hold plus CUSUM slow lane plus scene log
    sig=np.median(D[1:])+1e-3
    s=[0]; src=[0]; ref=0; cus=0.; log=[]; quiet=0; lastt=0
    for i in range(1,len(F)):
        d=diff(F[i],F[ref])
        cus=max(0.,cus+ (d/thr)*2-0.5) if thr>0 else 0
        if d>thr or cus>=5*2 or i-lastt>=maxh:
            # scene log recall
            hit=None
            for L in log:
                t=np.abs(F[i]-F[L]).reshape(6,30,8,40).mean((1,3))
                if (t<thr).mean()>=0.3 and diff(F[i],F[L])<thr: hit=L; break
            if quiet not in log and all(diff(F[quiet],F[L])>thr for L in log):
                log.append(quiet); log=log[-4:]
            if hit is not None: ref=hit
            else: s.append(i); ref=i
            src.append(ref); lastt=i; cus=0.; quiet=ref
        else: src.append(src[-1])
    return s,src
def sel_reducto(F,thr):
    # fraction of pixels changed by more than 20 gray levels versus last sent frame
    s=[0]; ref=F[0]
    for i in range(1,len(F)):
        if (np.abs(F[i]-ref)>20).mean()>thr: s.append(i); ref=F[i]
    return s
def sel_cum(D,thr):
    s=[0]; acc=0.
    for i in range(1,len(D)):
        acc+=D[i]
        if acc>=thr: s.append(i); acc=0.
    return s
def tune(fn,target,lo,hi):
    best=None
    for _ in range(22):
        m=(lo*hi)**0.5; r=fn(m); n=len(r[0] if isinstance(r,tuple) else r)
        if best is None or abs(n-target)<abs(best[0]-target): best=(n,r)
        if n>target: lo=m
        else: hi=m
    return best[1]
def hold_src(s,n):
    src=np.zeros(n,int); j=0
    for i in range(n):
        while j+1<len(s) and s[j+1]<=i: j+=1
        src[i]=s[j]
    return src
def flow_eval(s,dets,flows,sx,sy,n):
    out=[]; S=set(s); cur=None
    for i in range(n):
        if i in S: cur=dets[i].copy()
        elif len(cur):
            fl=flows[i]
            cx=np.clip(((cur[:,0]+cur[:,2]/2)/sx).astype(int),0,319); cy=np.clip(((cur[:,1]+cur[:,3]/2)/sy).astype(int),0,179)
            cur=cur.copy(); cur[:,0]+=fl[cy,cx,0]*sx; cur[:,1]+=fl[cy,cx,1]*sy
        out.append(cur)
    return out
R={}
for p in sorted(glob.glob('cache/*.npz')):
    sq=os.path.basename(p)[:-4]; z=np.load(p,allow_pickle=True)
    G=z['small']; F=G.astype(np.float32); dets=list(z['dets']); n=len(F)
    root=f'../data/mot/MOT17/train/{sq}'
    cp=configparser.ConfigParser(); cp.read(root+'/seqinfo.ini'); si=cp['Sequence']
    fps=int(si['frameRate']); W=int(si['imWidth']); H=int(si['imHeight'])
    gt=np.loadtxt(root+'/gt/gt.txt',delimiter=',')
    gt=gt[(gt[:,6]==1)&(gt[:,7]==1)&(gt[:,8]>=0.25)]
    gts=[gt[gt[:,0]==i+1][:,2:6] for i in range(n)]
    D=np.r_[0,[diff(F[i],F[i-1]) for i in range(1,n)]]
    flows=[None]+[cv2.calcOpticalFlowFarneback(G[i-1],G[i],None,0.5,3,15,3,5,1.2,0) for i in range(1,n)]
    full=f1(dets,gts)
    assert abs(f1([dets[j] for j in hold_src(list(range(n)),n)],gts)-full)<1e-12
    row={'full_f1':full,'frames':n}
    maxh=2*fps
    for bud in (0.2,0.1):
        k=int(round(bud*n)); res={}
        fx=list(np.linspace(0,n,k,endpoint=False).astype(int))
        sels={'fixed':fx,
          'hold':tune(lambda t:sel_hold(F,t,maxh),k,0.01,200),
          'reducto':tune(lambda t:sel_reducto(F,t),k,1e-4,1.0),
          'cumulative':tune(lambda t:sel_cum(D,t),k,0.01,5000)}
        for nm,s in sels.items():
            res[nm]=dict(f1=f1([dets[j] for j in hold_src(s,n)],gts),share=len(s)/n)
        s,src=tune(lambda t:sel_full(F,t,maxh,D),k,0.01,400)
        res['hold_cusum_log']=dict(f1=f1([dets[j] for j in src],gts),share=len(s)/n)
        res['glimpse']=dict(f1=f1(flow_eval(sels['reducto'],dets,flows,W/320,H/180,n),gts),share=len(sels['reducto'])/n)
        res['fixed_flow']=dict(f1=f1(flow_eval(fx,dets,flows,W/320,H/180,n),gts),share=len(fx)/n)
        res['hold_flow']=dict(f1=f1(flow_eval(sels['hold'],dets,flows,W/320,H/180,n),gts),share=len(sels['hold'])/n)
        row[str(bud)]=res
    R[sq]=row; print(sq,json.dumps(row),flush=True)
agg={}
for bud in ('0.2','0.1'):
    ms=list(next(iter(R.values()))[bud])
    agg[bud]={m:float(np.mean([r[bud][m]['f1'] for r in R.values()])) for m in ms}
    agg[bud+'_share']={m:float(np.mean([r[bud][m]['share'] for r in R.values()])) for m in ms}
    for a in ('hold','hold_cusum_log'):
        agg[bud+'_wins_'+a]={b:int(sum(r[bud][a]['f1']>r[bud][b]['f1'] for r in R.values())) for b in ms if b!=a}
agg['full']=float(np.mean([r['full_f1'] for r in R.values()]))
json.dump(dict(seqs=R,agg=agg),open('results.json','w'),indent=1); print(json.dumps(agg,indent=1))
