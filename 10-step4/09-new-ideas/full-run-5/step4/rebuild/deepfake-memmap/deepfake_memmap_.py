""" task 4b: staged walk of sim_q385_deepfake_learning_curve_ (sims_.py lines 84-97) at nF feature counts that do not fit in RAM.
Same code path and RNG stream (default_rng(3960); rows drawn in order), X kept as float64 np.memmap on disk, row-chunked math (one read per pass).
Only the summation order of X.T@g differs (chunks), so results are compared after the sim's own 3-decimal rounding. Checkpoint: CKPT-deepfake.jsonl (append).
Usage: python3 deepfake_memmap_.py <nF> [check]"""
import sys,os,json,time,numpy as np
H=os.path.dirname(os.path.abspath(__file__))+'/'
nF=int(sys.argv[1]); CH=max(1,int(2.5e8//(8*nF)))
C=('worst','mid','best')
def run(nF,mem=True):
    rng=np.random.default_rng(3960); curve={}
    def make(n,sep,tag):
        y=rng.integers(0,2,n)
        X=np.lib.format.open_memmap(H+'X-%s-%d.npy'%(tag,nF),mode='w+',dtype='float64',shape=(n,nF)) if mem else np.empty((n,nF))
        for i in range(0,n,CH):
            j=min(n,i+CH); X[i:j]=rng.normal(0,1,(j-i,nF))
        u=rng.uniform(0.2,1.0,nF); s=(y*2-1)*sep
        for i in range(0,n,CH):
            j=min(n,i+CH); X[i:j]+=s[i:j,None]*u
        return X,y
    for c,sep in zip(C,(0.05,0.15,0.3)):
        Xtr,ytr=make(4000,sep,'tr'); Xte,yte=make(4000,sep,'te'); w=np.zeros(nF); b=0.0; accs=[]
        for p in range(20):
            gw=np.zeros(nF); gs=0.0
            for i in range(0,4000,CH):
                j=min(4000,i+CH); z=Xtr[i:j]@w+b; g=1/(1+np.exp(-z))-ytr[i:j]; gw+=Xtr[i:j].T@g; gs+=g.sum()
            w-=0.1*gw/4000; b-=0.1*gs/4000
            ok=0
            for i in range(0,4000,CH):
                j=min(4000,i+CH); ok+=int((((Xte[i:j]@w+b)>0)==yte[i:j]).sum())
            accs.append(round(ok/4000,3))
        curve[c]=accs
        del Xtr,Xte
        for t in ('tr','te'):
            f=H+'X-%s-%d.npy'%(t,nF)
            if os.path.exists(f): os.remove(f)        # own scratch matrices only
    return curve
t0=time.time(); cur=run(nF,mem=nF>40000); dt=time.time()-t0
rec=dict(nF=nF,worst=cur['worst'][-1],mid=cur['mid'][-1],best=cur['best'][-1],curve=cur,seconds=round(dt,1),chunk_rows=CH)
fd=os.open(H+'CKPT-deepfake.jsonl',os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600); os.write(fd,(json.dumps(rec)+'\n').encode()); os.close(fd)
print(json.dumps({k:rec[k] for k in ('nF','worst','mid','best','seconds')}))
