import json, math, os
import numpy as np
H=os.path.dirname(os.path.abspath(__file__))
rng=np.random.default_rng(5457)
PHI=(1+5**0.5)/2; G=PHI-1
def vdc(i,b=2):
    r=0.0; f=1/b
    while i: r+=f*(i%b); i//=b; f/=b
    return r
def chaos(n,x=0.1234):
    o=[]
    for _ in range(n):
        x=3.99*x*(1-x); o.append(x)
    return np.array(o)
def mobius(n):
    mu=[1]*(n+1); pr=[True]*(n+1)
    for i in range(2,n+1):
        if pr[i]:
            for j in range(i,n+1,i):
                if j>i: pr[j]=False
                mu[j]=-mu[j]
            for j in range(i*i,n+1,i*i): mu[j]=0
    return np.array(mu[1:])
def fibword(n):
    a,b='0','01'
    while len(b)<n: a,b=b,b+a
    return np.array([int(ch) for ch in b[:n]])
def seq(kind,n,off=0.0):
    k=np.arange(1,n+1)
    if kind=='golden': return (k*G+off)%1
    if kind=='fib': return ((k*610)%987)/987
    if kind=='chaos': return chaos(n,0.1+off%0.8)
    if kind=='golden+chaos': return (k*G+0.1*chaos(n)+off)%1
    if kind=='mobius':
        m=mobius(n); return (np.cumsum(0.381966+0.1*m)+off)%1
    if kind=='golden+fib+chaos+mobius':
        m=mobius(n); fw=fibword(n)
        return (k*G+0.05*chaos(n)+0.03*m+0.02*fw+off)%1
    if kind=='root2': return (k*(2**0.5-1)+off)%1
    if kind=='plastic': return (k*(1.3247179572-1)+off)%1
    if kind=='vdc': return np.array([vdc(i) for i in k])
    if kind=='random': return rng.random(n)
    if kind=='even': return (np.arange(n)/n+off)%1
    if kind=='periodic': return np.full(n,off%1)
    raise ValueError(kind)
KINDS=['golden','fib','chaos','golden+chaos','mobius','golden+fib+chaos+mobius','root2','plastic','vdc','random','even','periodic']
O={}
# 1. routes sharing one crossing: phase offsets
def clash(ph,w=0.02,jit=0.002,T=2000):
    ph=np.asarray(ph)
    tot=0
    for _ in range(20):
        p=np.sort((ph+rng.normal(0,jit,len(ph)))%1)
        d=np.diff(np.r_[p,p[0]+1])
        tot+=np.mean(d<w)
    return tot/20
def mingap(ph):
    p=np.sort(np.asarray(ph)%1); return float(np.min(np.diff(np.r_[p,p[0]+1])))
O['routes']={}
for M in (8,16,32):
    O['routes'][M]={k:dict(gap=mingap(seq(k,M))*M,clash=clash(seq(k,M),w=0.4/M,jit=0.05/M)) for k in KINDS}
# growing set
def grow(k,M=64):
    s=seq(k,M)
    if k=='even': s=np.arange(M)/M
    return min(mingap(s[:n])*n for n in range(2,M+1))
O['growing']={k:grow(k) for k in KINDS}
# 2. two trains with different rates
def coincide(r,N=100000,w=0.01,jit=0.0):
    ph=(np.arange(N)*r+rng.normal(0,jit,N))%1
    return float(np.mean(np.minimum(ph,1-ph)<w))
O['two_trains']={nm:{str(j):coincide(r,jit=j) for j in (0,0.002,0.01)} for nm,r in (('golden',PHI),('root2',2**0.5),('plastic',1.3247),('3/2',1.5),('8/5',1.6),('1.618',1.618))}
# 3. spur level of a dithered clock
def spur(off,N=4096,depth=0.5):
    t=np.arange(N)+depth*(np.asarray(off)-0.5)
    fs=32
    x=np.zeros(N*fs); np.add.at(x,(np.round(t*fs).astype(int))%(N*fs),1)
    S=np.abs(np.fft.rfft(x))/N
    S[0]=0
    return float(20*np.log10(S.max()))
O['spur_dB']={}
for d in (0.1,0.3,0.5,1.0):
    row={}
    for k in KINDS:
        if k=='periodic': row[k]=spur(np.full(4096,0.5),depth=d)
        elif k=='even': row[k]=spur((np.arange(4096)%64)/64,depth=d)
        else: row[k]=spur(seq(k,4096),depth=d)
    # triangular spread spectrum
    tri=np.abs(((np.arange(4096)/64)%2)-1)
    row['triangle spread']=spur(tri,depth=d)
    O['spur_dB'][d]=row
# 4. 3D placement: position, size, rate, formation, shape
def place3d(kind,n=64):
    k=np.arange(1,n+1)
    if kind=='golden':
        a=1/1.2207440846; P=np.c_[(k*a)%1,(k*a*a)%1,(k*a**3)%1]
    elif kind=='golden1d':
        P=np.c_[(k*G)%1,(k*G*G)%1,(k*G**3)%1]
    elif kind=='fib':
        P=np.c_[((k*610)%987)/987,((k*377)%987)/987,((k*233)%987)/987]
    elif kind=='chaos':
        c=chaos(30*n)[::10]; P=c.reshape(n,3)
    elif kind=='golden+chaos':
        a=1/1.2207440846; P=(np.c_[(k*a)%1,(k*a*a)%1,(k*a**3)%1]+0.03*chaos(3*n).reshape(n,3))%1
    elif kind=='mobius':
        m=mobius(3*n).reshape(n,3); P=np.cumsum(np.array([0.618,0.414,0.732])+0.05*m,axis=0)%1
    elif kind=='all4':
        a=1/1.2207440846; m=mobius(3*n).reshape(n,3); fw=fibword(3*n).reshape(n,3)
        P=(np.c_[(k*a)%1,(k*a*a)%1,(k*a**3)%1]+0.02*chaos(3*n).reshape(n,3)+0.01*m+0.01*fw)%1
    elif kind=='halton':
        P=np.array([[vdc(i,2),vdc(i,3),vdc(i,5)] for i in k])
    elif kind=='grid':
        s=int(round(n**(1/3))); g=(np.arange(s)+0.5)/s
        P=np.array(np.meshgrid(g,g,g)).reshape(3,-1).T
    elif kind=='random':
        P=rng.random((n,3))
    elif kind=='sobol':
        from scipy.stats import qmc
        P=qmc.Sobol(3,scramble=False).random(n)
    return P
def mind(P):
    D=P[:,None]-P[None]; D=D-np.round(D)
    d=np.sqrt((D**2).sum(-1)); np.fill_diagonal(d,9); return float(d.min())
O['place3d']={}
for k in ('golden','golden1d','fib','chaos','golden+chaos','mobius','all4','halton','sobol','grid','random'):
    P=place3d(k); O['place3d'][k]=mind(P)*64**(1/3)
# 5. moving pulses in 3D: each pulse travels a path; check closest approach in space-time
DIR=np.random.default_rng(1).normal(size=(64,3)); DIR/=np.linalg.norm(DIR,axis=1,keepdims=True)
def spacetime(kind,D,n=64,size=0.05,steps=120):
    P=place3d(kind,n)
    t0=seq({'golden1d':'golden','all4':'golden+fib+chaos+mobius','halton':'vdc','sobol':'vdc','grid':'even'}.get(kind,kind),n)
    hits=0; near=9
    for s in range(steps):
        tt=s/steps
        X=(P+0.25*D*np.sin(2*np.pi*(tt+t0))[:,None])%1
        d=X[:,None]-X[None]; d=d-np.round(d); dd=np.sqrt((d**2).sum(-1)); np.fill_diagonal(dd,9)
        hits+=np.sum(dd<size)/2; near=min(near,dd.min())
    return hits/steps, float(near)
g2=np.random.default_rng(11)
DIRS=[]
for _ in range(8):
    D=g2.normal(size=(64,3)); D/=np.linalg.norm(D,axis=1,keepdims=True); DIRS.append(D)
O['spacetime']={}
for k in ('golden','golden1d','fib','chaos','golden+chaos','mobius','all4','halton','sobol','grid','random'):
    r=np.array([spacetime(k,D) for D in DIRS])
    O['spacetime'][k]=dict(touches=float(r[:,0].mean()),sd=float(r[:,0].std()),closest=float(r[:,1].mean()))
# software-optimized schedule: greedy repair of golden and of grid
def repair(P,iters=300):
    P=P.copy()
    for _ in range(iters):
        D=P[:,None]-P[None]; D=D-np.round(D); d=np.sqrt((D**2).sum(-1)); np.fill_diagonal(d,9)
        i,j=np.unravel_index(np.argmin(d),d.shape)
        P[i]=(P[i]+0.2*D[i,j])%1; P[j]=(P[j]-0.2*D[i,j])%1
    return P
O['repaired']={k:mind(repair(place3d(k)))*4 for k in ('golden','halton','random','sobol')}
# 6. sampling coverage for unknown count (formation)
def cover(P):
    g=rng.random((2000,3)); D=g[:,None]-P[None]; D=D-np.round(D)
    return float(np.sqrt((D**2).sum(-1)).min(1).max())
O['coverage']={k:[cover(place3d(k,n) if k not in('grid','sobol') else place3d(k,64)[:n]) for n in (16,32,48)] for k in ('golden','halton','sobol','random','chaos','all4')}
# 7. size and shape: pulse width and envelope
def shape_overlap(kind,n=16,width=0.03):
    ph=seq(kind,n)
    w=width*(0.5+seq(kind,n,0.3))
    p=np.argsort(ph); s=ph[p]; ww=w[p]
    d=np.diff(np.r_[s,s[0]+1]); need=(ww+np.roll(ww,-1))/2
    return float(np.mean(d<need))
O['sized_overlap']={k:shape_overlap(k) for k in KINDS}
# 8. integrity check predictability
def predict(kind,n=2000):
    s=seq(kind,n)
    # observer fits a constant step from history
    st=np.median(np.diff(s[:1000])%1)
    pred=(s[999:-1]+st)%1
    err=np.abs((pred-s[1000:]+0.5)%1-0.5)
    return float(np.mean(err<0.01))
O['predictable']={k:predict(k) for k in KINDS}
keyed=(seq('golden',2000)+rng.random(2000))%1
st=np.median(np.diff(keyed[:1000])%1); O['predictable']['keyed golden']=float(np.mean(np.abs(((keyed[999:-1]+st)%1-keyed[1000:]+0.5)%1-0.5)<0.01))

# ---------- split path ----------
S={}
# dual path sensing: differential phase vs single path with common clock noise
def dual(L1=0.1,L2=0.1618,common=1e-9,indep=1e-12,n=20000):
    cm=rng.normal(0,common,n)
    a=cm+rng.normal(0,indep,n); b=cm+rng.normal(0,indep,n)
    return float(np.std(a)), float(np.std(b-a))
S['dual_path']=dual()
# tap
S['tap']={str(t):dict(main_dB=-10*math.log10(1-t),ref_snr_rel=math.sqrt(t)) for t in (0.001,0.01,0.05,0.5)}
# cancellation: Herschel-Quincke style
f=np.linspace(0.2,3,2000)
def cancel(dl):
    return np.abs(0.5+0.5*np.exp(2j*np.pi*f*dl))
def series(dls):
    T=np.ones_like(f)
    for d in dls: T=T*cancel(d)
    return T
def score(T): return dict(mean_dB=float(20*np.log10(np.sqrt(np.mean(T**2)))),worst_dB=float(20*np.log10(T.max())))
S['cancel']={}
def dl(r,tot=2.0):
    w=np.array([r**i for i in range(4)]); return list(tot*w/w.sum())
for nm,r in (('golden',PHI),('root2',2**0.5),('1.5',1.5),('2',2.0),('1.3',1.3),('plastic',1.3247),('e',math.e),('equal',1.0)):
    S['cancel'][nm]=score(series(dl(r)))
best=None
for r in np.linspace(1.0,3,400):
    sc=score(series(dl(r)))
    if best is None or sc['mean_dB']<best[1]: best=(float(r),sc['mean_dB'])
S['cancel_best_ratio']=best
# branch delay identification
def ident(r,levels=6,res=2.0,base=10.0):
    d=np.array([base*r**i for i in range(levels)])
    # sums of two branches
    sums=np.array([d[i]+d[j] for i in range(levels) for j in range(i,levels)])
    allv=np.sort(np.r_[d,sums])
    return float(np.min(np.diff(allv))), float(d[-1]), float(np.min(np.diff(d)))
S['branch_ident']={nm:ident(r) for nm,r in (('golden',PHI),('2',2.0),('root2',2**0.5),('1.5',1.5),('3',3.0),('e',math.e))}
# probe pulse train against periodic noise
def lockin(kind,fn=0.37,N=2000):
    t=np.arange(N)+0.5*(seq(kind,N)-0.5) if kind!='periodic' else np.arange(N,dtype=float)
    out=[]
    for fn in np.r_[np.linspace(0.05,0.95,91),1.0,2.0,3.0,1.0005,2.0003]:
        out.append(abs(np.mean(np.exp(2j*np.pi*fn*t))))
    return float(max(out)), float(np.mean(out))
S['noise_lock']={k:lockin(k) for k in KINDS}
# wave rows
def rows(sp):
    lam=np.linspace(50,300,500)
    R=np.zeros_like(lam,dtype=complex); x=0
    for s in [0]+list(sp):
        x+=s; R+=np.exp(4j*np.pi*x/lam)
    A=np.abs(R)/(len(sp)+1)
    return dict(peak=float(A.max()),mean=float(A.mean()))
S['rows']={'equal':rows([50,50,50]),'golden':rows([150*w/sum([1,PHI,PHI**2]) for w in (1,PHI,PHI**2)]),'root2':rows([150*w/sum([1,2**.5,2]) for w in (1,2**.5,2)]),'1.3':rows([150*w/sum([1,1.3,1.69]) for w in (1,1.3,1.69)])}
# interval reading: successive intervals follow the sequence
def spur_int(kind,N=4096,depth=0.5):
    iv=1+depth*(seq(kind,N)-0.5); t=np.cumsum(iv); t=t*N/t[-1]
    fs=32; x=np.zeros(N*fs); np.add.at(x,(np.round(t*fs).astype(int))%(N*fs),1)
    Sp=np.abs(np.fft.rfft(x))/N; Sp[0]=0; return float(20*np.log10(Sp.max()))
O['spur_interval_dB']={k:spur_int(k) for k in KINDS if k not in ('periodic','even')}
O['split']=S
json.dump(O,open(H+'/raw/timing.json','w'),indent=1,default=float)
print('done')
