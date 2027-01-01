import json, math, os, itertools, time, csv, random
import numpy as np
os.chdir(os.path.dirname(os.path.abspath(__file__)))
I=json.load(open('inputs.json'))
rng=np.random.default_rng(I['workload']['seed'])
R={}
def save:
    json.dump(R,open('raw/results.json','w'),indent=1,default=float)

# ---------- cost primitives ----------
E=I['energy_45nm_pJ']
def e_add(b): return E['int32_add']*b/32.0
def e_fmul(mb,eb=8): return 0.4+1.75*(e_mul(mb)+e_add(eb))  # fitted to Horowitz fp16 and fp32 multiply
def e_fadd(mb): return 0.9*mb/24
def e_mul(b): return E['int8_mul']*(b/8.0)**2   # array multiplier ~ b^2
def d_add(b): return 2*math.ceil(math.log2(max(b,2)))+2   # prefix adder gate depth
def d_mul(b): return int(2.5*math.ceil(math.log(max(b,2))/math.log(1.5)))+d_add(2*b)  # Wallace tree
W=I['wire']; FJ_BIT_MM=W['C_pF_mm']*W['V']**2*W['activity']*1000
def e_wire(bits,mm): return bits*mm*FJ_BIT_MM/1000.0
G=I['gate_ps']['value']

# validation
R['validation']={
 'int32_mul_model_pJ':e_mul(32),'int32_mul_horowitz_pJ':E['int32_mul'],
 'fp32_mul_model_pJ':e_fmul(24),'fp16_mul_model_pJ':e_fmul(11,5),'fp16_mul_horowitz_pJ':E['fp16_mul'],'fp32_mul_horowitz_pJ':E['fp32_mul'],
 'wire_fJ_bit_mm':FJ_BIT_MM,
 'fp16_rel_err':None}
x=rng.uniform(1,2,20000)
R['validation']['fp16_rel_err']=float(np.mean(np.abs(x.astype(np.float16).astype(float)-x)/x))
assert 2.5<e_mul(32)<3.5 and R['validation']['fp16_rel_err']<3e-4

# ---------- number formats ----------
def qfloat(x,mb,base=2.0,ebits=None):
    """mantissa of mb significant bits, exponent in given base. Returns (value, residual)."""
    x=np.asarray(x,float); s=np.sign(x); a=np.abs(x)
    a0=np.where(a==0,1,a)
    e=np.floor(np.log(a0)/math.log(base))
    m=a0/base**e
    # mantissa in [1,base); quantize with mb bits over that span
    if base==2.0: levels=2.0**(mb-1)
    else: levels=(2.0**mb)/(base-1.0)
    q=np.round(m*levels)/levels
    v=s*q*base**e
    v=np.where(a==0,0,v)
    return v,x-v

def qblock(x,mb,blk=32):
    sh=x.shape; y=x.reshape(-1,blk)
    mx=np.max(np.abs(y),axis=1,keepdims=True)
    e=np.floor(np.log2(np.maximum(mx,1e-300)))
    step=2.0**(e-(mb-2))
    q=np.clip(np.round(y/step),-(2**(mb-1)),2**(mb-1)-1)*step
    return q.reshape(sh)

def relerr(v,x): return float(np.sqrt(np.mean((v-x)**2))/np.sqrt(np.mean(x**2)))
def mrel(v,x): return float(np.mean(np.abs(v-x)/np.abs(x)))

N=I['workload']['n']
def workload(kind):
    if kind=='ordinary': return rng.standard_normal(N)
    if kind=='heavy_tail': return rng.standard_t(3,N)
    if kind=='wide': return rng.choice([-1,1],N)*np.exp2(rng.uniform(-60,60,N))
WL={k:workload(k) for k in ('ordinary','heavy_tail','wide')}

# ---------- carry modes ----------
def carry_stream(x,step,mode):
    out=np.empty_like(x); b=0.0
    for i,v in enumerate(x):
        if mode=='trunc': q=math.trunc(v/step)*step
        elif mode=='nearest': q=round(v/step)*step
        elif mode=='carry':   # the bucket: truncate, hold leftover, release whole unit at 1
            q=math.trunc(v/step)*step; b+=v-q
            if b>=step: q+=step; b-=step
            elif b<=-step: q-=step; b+=step
        elif mode=='errfb':
            t=v+b; q=round(t/step)*step; b=t-q
        elif mode=='oddeven':  # odd/even split sides each with own bucket
            pass
        out[i]=q
    return out,b
cm={}
for name,xs in (('positive',rng.uniform(0.05,4,4000)),('signed',rng.uniform(-4,4,4000))):
    step=4/7; cm[name]={}
    for md in ('trunc','nearest','carry','errfb'):
        o,b=carry_stream(xs,step,md)
        cm[name][md]={'drift_q':float((o.sum-xs.sum)/step),'mae_q':float(np.mean(np.abs(o-xs))/step),'conservation':float(abs(o.sum+b-xs.sum)) if md in('carry','errfb') else None}
    # odd/even split (): two buckets on alternating entries
    o=np.empty_like(xs); o[0::2],b0=carry_stream(xs[0::2],step,'carry'); o[1::2],b1=carry_stream(xs[1::2],step,'carry')
    cm[name]['odd_even_split']={'drift_q':float((o.sum-xs.sum)/step),'mae_q':float(np.mean(np.abs(o-xs))/step)}
    # whole-difference (): total the rounding and return the difference whole at the end
    o=np.trunc(xs/step)*step; diff=xs.sum-o.sum
    cm[name]['whole_difference_end']={'drift_q':float((o.sum+round(diff/step)*step-xs.sum)/step),'mae_q':float(np.mean(np.abs(o-xs))/step)}
R['carry_modes']=cm

# ---------- trays ----------
xs=rng.uniform(-4,4,4000); step=4/7
o=np.round(xs/step)*step; res=xs-o
tr={}
for bins in (1,4,8):
    # trays collect residuals into bins; each tray releases whole units
    edges=np.linspace(0,step/2+1e-9,bins+1); acc=np.zeros(bins); rel=0.0; out=o.copy
    for i,r_ in enumerate(res):
        k=min(bins-1,int(abs(r_)/(step/2)*bins)); acc[k]+=r_
        while abs(acc[k])>=step:
            s_=math.copysign(step,acc[k]); out[i]+=s_; acc[k]-=s_
    tr[bins]={'drift_q':float((out.sum-xs.sum)/step),'mae_q':float(np.mean(np.abs(out-xs))/step),'held_q':float(acc.sum/step)}
R['trays']=tr

# ---------- scale down and boost ----------
sb={}
A=rng.standard_normal((64,64)); Bm=rng.standard_normal((64,64)); ref=A@Bm
for bits in (4,7,8):
    for nm,blk in (('global',4096),('block32',32)):
        qa=qblock(A,bits,blk); qb=qblock(Bm,bits,blk)
        sb[f'{bits}b_{nm}']=relerr(qa@qb,ref)
# the .02 scale: 50 levels each side
sc=np.max(np.abs(A)); qa=np.round(A/sc/0.02)*0.02*sc; sc2=np.max(np.abs(Bm)); qb=np.round(Bm/sc2/0.02)*0.02*sc2
sb['his_0.02_global']=relerr(qa@qb,ref)
R['scale_boost']=sb

# ---------- pyramid ----------
py={}
x=rng.standard_normal((256,64)); y=rng.standard_normal((256,64)); prod=x*y
def tree_sum(widths):
    # reduction tree: each level has its own width; widths[-1] is the output width
    v=prod.copy; en=0.0; lvl=0
    while v.shape[1]>1:
        b=widths[min(lvl,len(widths)-1)]
        v=v[:,0::2]+v[:,1::2]; en+=v.size*e_add(b)
        st=2.0**(np.floor(np.log2(np.maximum(np.abs(v),1e-12)))+1-(b-1))
        v=np.round(v/st)*st; lvl+=1
    return v[:,0],en/len(prod)
ref_=prod.sum(1)
for nm,wd in (('flat16',[16]*6),('ramp_up',[8,10,12,14,16,16]),('pyramid_up_down',[8,12,16,16,12,8]),('flat12',[12]*6),('flat8',[8]*6),('ramp_to_8out',[8,10,12,12,10,8]),('flat10',[10]*6),('flat11',[11]*6)):
    o,en=tree_sum(wd); py[nm]={'rel_err':relerr(o,ref_),'energy_pJ':en,'widths':wd}
R['pyramid']=py
save

# ---------- negative exponent / float ----------
def chain(mb,L,res_bits=0,base=2.0,trials=400):
    f=rng.uniform(0.5,2.0,(trials,L))
    exact=np.prod(f,axis=1)
    v=np.ones(trials); lo=np.zeros(trials)
    for j in range(L):
        fj,fr=qfloat(f[:,j],mb,base)
        if res_bits:
            st_=2.0**(np.floor(np.log2(np.abs(fj)))-(mb+res_bits-1)); fj=fj+np.round(fr/st_)*st_
            # underlane carries res_bits extra; product uses both
            t=(v+lo)*fj
            v,r_=qfloat(t,mb,base)
            st_=2.0**(np.floor(np.log2(np.abs(v)))-(mb+res_bits-1)); lo=np.round(r_/st_)*st_
        else:
            v,_=qfloat(v*fj,mb,base)
    return float(np.mean(np.abs((v+lo)-exact)/exact))
ne={}
for mb in (8,11,16,24):
    ne[mb]={L:chain(mb,L) for L in (4,16,64)}
# underlane residual vs simply widening the mantissa by the same bits
ul={}
for rb in (4,8,12):
    ul[rb]={'main16_plus_underlane':chain(16,16,rb),'single_mantissa_same_bits':chain(16+rb,16)}
# huge range: beyond float64
def big_chain(ebits,L=200,mb=24):
    e=0; m=1.0; over=False
    for _ in range(L):
        m*=1.5; e+=10
        if m>=2: m/=2; e+=1
        if e>=2**(ebits-1): over=True
    return {'exponent':e,'overflow':over,'bits':1+mb-1+ebits}
R['negexp']={'chain_rel_err':ne,'underlane_vs_wider':ul,'huge':{eb:big_chain(eb) for eb in (11,16,32)},
 'note':'negative-exponent mantissa below 1 and IEEE mantissa in [1,2) differ only by exponent bias'}

# ---------- power jumps ----------
pj={}
xw=WL['wide']
for base in (2,3,4,5,8,10,16,32,64,256,1024):
    lg=math.log2(base)
    # equal total bits budget 32, range +-2^1024
    eb=math.ceil(math.log2(2048/lg))+1
    mb=32-1-eb
    v,_=qfloat(xw,mb,float(base))
    # cost of a jump by k: exponent add. For non power-of-two bases normalization needs a multiply.
    pow2=(base&(base-1))==0
    norm_e=e_add(mb) if pow2 else e_mul(mb)
    norm_d=d_add(mb) if pow2 else d_mul(mb)
    pj[base]={'exp_bits':eb,'mant_bits':mb,'rel_err':mrel(v,xw),'mul_energy_pJ':e_fmul(mb,eb)+(0 if pow2 else e_mul(mb)),'mul_depth':d_mul(mb)+norm_d}
# jump steps
def sq_ops(k): return k.bit_length-1+bin(k).count('1')-1
R['power_jump']={'bases':pj,'steps':{k:{'linear':k,'repeated_squaring':sq_ops(k),'exponent_add':1} for k in (10,32,64,256,1024)}}

# ---------- split and grow ----------
sg={}
vals=np.exp2(rng.uniform(-40,40,2000))
fmt_max=2.0**15; fmt_min=2.0**-14; mb=11
for mode in ('split_unlimited','size_shift','split_then_shift'):
    bits=0; errs=[]
    for v in vals:
        if v<fmt_min:   # grow in every mode
            q=qfloat(np.array([v]),mb)[0][0]; bits+=24
        elif v<=fmt_max:
            q=float(np.float16(v)); bits+=16
        else:
            k=math.ceil(v/fmt_max)
            if mode=='split_unlimited' or (mode=='split_then_shift' and k<=4):
                q=float(np.float16(v/k))*k; bits+=16*k
            else:
                q=qfloat(np.array([v]),mb)[0][0]; bits+=24
        errs.append(abs(q-v)/v)
    sg[mode]={'bits_per_value':bits/len(vals),'mean_rel_err':float(np.mean(errs)),'max_rel_err':float(np.max(errs))}
# grow small values
small=np.exp2(rng.uniform(-40,-15,1000))
sg['small_without_grow']=float(np.mean(np.abs(small.astype(np.float16).astype(float)-small)/small))
sg['small_with_grow']=float(np.mean(np.abs(qfloat(small,11)[0]-small)/small))
# sliced high precision (split into limbs) vs one wide multiplier
sg['limb_split_energy']={'four_8b_limbs_mul':16*e_mul(8)+8*e_add(16),'one_32b_mul':e_mul(32)}
R['split_grow']=sg

# ---------- safety nets ----------
sn={}
xo=rng.standard_normal(N); oi=rng.choice(N,N//100,replace=False); xo[oi]*=30; WL['outliers']=xo
for kind in ('ordinary','heavy_tail','outliers'):
    x=WL[kind]; sn[kind]={}
    for mb in (3,4,5,6):
        sn[kind][f'block{mb}']={'bits':mb+8/32,'err':relerr(qblock(x,mb),x)}
    for mb in (3,4,5):
        q=qblock(x,mb); r_=x-q
        for frac in (0.02,0.05,0.1):
            idx=np.argsort(-np.abs(r_))[:int(frac*len(x))]
            v=q.copy; v[idx]+=qfloat(r_[idx],4)[0]
            bits=mb+8/32+frac*(4+4+math.log2(32))
            sn[kind][f'block{mb}_net{frac}']={'bits':bits,'err':relerr(v,x)}
        # dense underlane: 2 extra bits for every value
        v=qblock(x,mb+2); sn[kind][f'block{mb}_dense2']={'bits':mb+2+8/32,'err':relerr(v,x)}
    # outlier net: catch the largest values before the block scale is chosen
    for mb in (3,4,5):
        y=x.reshape(-1,32).copy; j=np.argmax(np.abs(y),1); big=y[np.arange(len(y)),j].copy; y[np.arange(len(y)),j]=0
        q=qblock(y.reshape(-1),mb).reshape(-1,32).copy; q[np.arange(len(y)),j]=qfloat(big,8)[0]
        sn[kind][f'block{mb}_outlier_net']={'bits':mb+8/32+(8+6+5)/32,'err':relerr(q.reshape(-1),x)}
    # predictive net: flag blocks whose max/rms is high before quantizing
    y=x.reshape(-1,32); ratio=np.max(np.abs(y),1)/np.sqrt(np.mean(y**2,1))
    flag=ratio>np.quantile(ratio,0.9)
    v=qblock(x,4).reshape(-1,32).copy; v[flag]=qblock(x,6).reshape(-1,32)[flag]
    sn[kind]['predictive_block_net']={'bits':4+8/32+flag.mean*2+1/32,'err':relerr(v.reshape(-1),x)}
R['safety_net']=sn
save

# ---------- Collatz ----------
def collatz_fold(n,target_bits=64,limit=200000):
    trace=[]; steps=0
    while n.bit_length>target_bits and steps<limit:
        if n&1: n=3*n+1; trace.append(1)
        else: n>>=1; trace.append(0)
        steps+=1
    return n,trace
def collatz_unfold(n,trace):
    for t in reversed(trace):
        n=(n-1)//3 if t else n<<1
    return n
cz=[]
rr=random.Random(7)
for _ in range(20):
    n=rr.getrandbits(512)|(1<<511)
    f,tr_=collatz_fold(n)
    assert collatz_unfold(f,tr_)==n
    # parity trace can be stored as one bit per (3n+1)/2 shortcut step
    short=sum(1 for t in tr_ if t==0)
    cz.append((f.bit_length,len(tr_),short))
cz=np.array(cz)
# chunked table
def table_lookups(n,w):
    c=0
    while n.bit_length>64:
        for _ in range(w):
            n=(3*n+1)//2 if n&1 else n>>1
        c+=1
    return c
samp=[rr.getrandbits(512)|(1<<511) for _ in range(8)]
the=[6174,6147,4171885,417181985,13,18]
def csteps(n):
    s=0
    while n!=1: n=3*n+1 if n&1 else n>>1; s+=1
    return s
R['collatz']={'folded_bits':float(cz[:,0].mean),'trace_bits':float(cz[:,1].mean),'shortcut_trace_bits':float(cz[:,2].mean),
 'total_bits_to_recover':float((cz[:,0]+cz[:,2]).mean),'plain_binary_bits':512,
 'lookups':{w:float(np.mean([table_lookups(n,w) for n in samp])) for w in (8,13,16)},
 'his_samples_steps':{h:csteps(h) for h in the},
 'exact_roundtrip':True}
# multiple of 4
m4=[csteps(n) for n in range(1000,9000,4)]; od=[csteps(n) for n in range(1001,9000,4)]
R['collatz']['mult4_steps']=float(np.mean(m4)); R['collatz']['odd_steps']=float(np.mean(od))

# ---------- banks ----------
def bank_depth(nb,mode):
    ds=[]
    for stride in range(1,65):
        addr=np.arange(16)*stride
        if mode=='mod': b=addr%nb
        elif mode=='xor': b=(addr^(addr>>4)^(addr>>8))%nb
        elif mode=='rau':
            b=np.array([bin(int(a)&0xFFFF).count('1')&1 | (bin(int(a)&0xAAAA).count('1')&1)<<1 | (bin(int(a)&0xCCCC).count('1')&1)<<2 | (bin(int(a)&0xF0F0).count('1')&1)<<3 for a in addr])
        elif mode=='golden': b=((addr*0x9E3779B1)&0xffffffff)>>28
        elif mode=='chaos': b=np.array([int((math.sin(a*12.9898)*43758.5453)%1*nb) for a in addr])
        ds.append(np.bincount(b,minlength=nb).max/math.ceil(16/nb))
    return float(np.mean(ds))
R['banks']={'pow2_16':bank_depth(16,'mod'),'prime_17':bank_depth(17,'mod'),'xor_16':bank_depth(16,'xor'),'rau_xor_16':bank_depth(16,'rau'),'golden_16':bank_depth(16,'golden'),'chaos_16':bank_depth(16,'chaos'),'fib_13':bank_depth(13,'mod')}
save

# ---------- hub geometry ----------
def grid(nx=8,nz=4,p=1.0,pz=0.05):
    return np.array([(i*p,j*p,k*pz) for i in range(nx) for j in range(nx) for k in range(nz)])
def manh(a,b): return abs(a[0]-b[0])+abs(a[1]-b[1])
def octo(a,b):
    dx,dy=abs(a[0]-b[0]),abs(a[1]-b[1]); return math.sqrt(2)*min(dx,dy)+abs(dx-dy)
def eucl(a,b): return math.hypot(a[0]-b[0],a[1]-b[1])
def tree(nx,nz,f,balanced,levels=None,root=None):
    """recursive 4-way tree from the center; returns leaf path lengths and unique wire"""
    P=grid(nx,nz); c=( (nx-1)/2,(nx-1)/2 )
    leaves={}; U=[0.0]
    def rec(cx,cy,half,acc,lv):
        if half<=0.5 or (levels is not None and lv>=levels):
            for i in range(nx):
                for j in range(nx):
                    if abs(i-cx)<=half and abs(j-cy)<=half and (i,j) not in leaves:
                        d=f((cx,cy),(i,j)); U[0]+=d; leaves[(i,j)]=acc+d
            return
        h=half/2
        for sx in (-1,1):
            for sy in (-1,1):
                n_=(cx+sx*h,cy+sy*h); d=f((cx,cy),n_); U[0]+=d; rec(n_[0],n_[1],h,acc+d,lv+1)
    pre=0.0
    if root is not None: pre=f(root,c); U[0]+=pre
    rec(c[0],c[1],nx/2,pre,0)
    U[0]+=nx*nx*(nz-1)*0.05
    L=np.array([leaves[(int(q[0]),int(q[1]))]+q[2] for q in P])
    if balanced:
        U[0]+=float(sum(L.max-v for v in leaves.values)); L=np.full_like(L,L.max)
    return L,U[0]
def hub_metrics(kind,nx=8,nz=4):
    P=grid(nx,nz); c=np.array([(nx-1)/2,(nx-1)/2,0.0]); edge=np.array([0.0,(nx-1)/2,0.0])
    z=lambda q:q[2]
    if kind=='tbus':
        L=np.array([manh(edge,q)+z(q) for q in P]); U=(nx-1)+nx*(nx-1)+nx*nx*(nz-1)*0.05
    elif kind=='htree': L,U=tree(nx,nz,manh,True)
    elif kind=='xtree45': L,U=tree(nx,nz,octo,True)
    elif kind=='roots': L,U=tree(nx,nz,octo,False)
    elif kind=='cone':
        L=np.array([eucl(edge,q)+z(q) for q in P]); U=float(sum(eucl(edge,q) for q in P if q[2]==0))+nx*nx*(nz-1)*0.05
    elif kind=='cone_center':
        L=np.array([eucl(c,q)+z(q) for q in P]); U=float(sum(eucl(c,q) for q in P if q[2]==0))+nx*nx*(nz-1)*0.05
    elif kind=='direct_center45':
        L=np.array([octo(c,q)+z(q) for q in P]); U=float(sum(octo(c,q) for q in P if q[2]==0))+nx*nx*(nz-1)*0.05
    elif kind=='xhub': L,U=tree(nx,nz,octo,False,levels=1)
    elif kind=='xhub_w': L,U=tree(nx,nz,octo,True,levels=1)
    elif kind=='xhub_2zone':
        L,U=tree(nx,nz,octo,False,levels=1); med=np.median(L); L2=L.copy
        for msk in (L<=med,L>med): L2[msk]=L[msk].max
        U+=float((L2-L)[P[:,2]==0].sum); L=L2
    elif kind=='cone_miniH':
        qs=[((nx/4-0.5),(nx/4-0.5)),((nx/4-0.5),(3*nx/4-0.5)),((3*nx/4-0.5),(nx/4-0.5)),((3*nx/4-0.5),(3*nx/4-0.5))]
        U=sum(eucl(edge,h) for h in qs); L=[]
        for q in P:
            h=min(qs,key=lambda h:manh(h,q)); L.append(eucl(edge,h)+manh(h,q)+z(q))
            if q[2]==0: U+=manh(h,q)
        U+=nx*nx*(nz-1)*0.05; L=np.array(L)
    return {'mean_mm':float(L.mean),'max_mm':float(L.max),'skew_ps':float((L.max-L.min)*W['ps_per_mm']),'unique_wire_mm':float(U),'latency_ps':float(L.max*W['ps_per_mm'])}
HUBS=['tbus','htree','xtree45','cone','cone_center','cone_miniH','xhub','xhub_w','xhub_2zone','direct_center45','roots']
R['hub']={h:hub_metrics(h) for h in HUBS}

# ---------- clusters ----------
from collections import deque
def hops(nodes,nbr,hexg=False):
    idx={n:i for i,n in enumerate(nodes)}; tot=0; cnt=0; diam=0; dist=0
    k_=1/math.sqrt(0.866) if hexg else 1.0  # equal area per node
    def xy(u): return ((u[0]+0.5*u[1])*k_, u[1]*0.866*k_) if hexg else (u[0],u[1])
    def ln_(u,v):
        (a1,b1),(a2,b2)=xy(u),xy(v); return math.hypot(a1-a2,b1-b2)+0.05*abs(u[2]-v[2])
    for s in nodes[::max(1,len(nodes)//40)]:
        d={s:0}; D={s:0.0}; dq=deque([s])
        while dq:
            u=dq.popleft
            for v in nbr(u):
                if v in idx and v not in d: d[v]=d[u]+1; D[v]=D[u]+ln_(u,v); dq.append(v)
        tot+=sum(d.values); dist+=sum(D.values); cnt+=len(d)-1; diam=max(diam,max(d.values))
    return tot/cnt,diam,dist/cnt
def cube_n(n):
    return [(i,j,k) for i in range(n) for j in range(n) for k in range(n)]
C6=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
H8=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(1,-1,0),(-1,1,0),(0,0,1),(0,0,-1)]
def nb(D): return lambda u:[(u[0]+a,u[1]+b,u[2]+c) for a,b,c in D]
def hexp(r,h,inner=-1):
    return [(q,s,z) for q in range(-r,r+1) for s in range(-r,r+1) if max(abs(q),abs(s),abs(q+s))<=r and max(abs(q),abs(s),abs(q+s))>inner for z in range(h)]
cl={}
for nm,nodes,D,hg in (('flat2d',[(i,j,0) for i in range(19) for j in range(19)],C6,0),('cube',cube_n(7),C6,0),('hex',hexp(4,6),H8,1),('hollow_hex_nodoor',hexp(5,5,2),H8,1)):
    m_,d_,mm_=hops(nodes,nb(D),hg); cl[nm]={'nodes':len(nodes),'mean_hops':m_,'diam':d_,'degree':len(D),'mean_mm':mm_}
hh=hexp(5,5,2); base_=nb(H8)
def door(u):
    out=base_(u)
    if max(abs(u[0]),abs(u[1]),abs(u[0]+u[1]))==3: out=out+[(-u[0],-u[1],u[2])]
    return out
m_,d_,mm_=hops(hh,door,1); cl['hollow_hex']={'nodes':len(hh),'mean_hops':m_,'diam':d_,'degree':8,'mean_mm':mm_}
D8=C6+[(1,1,0),(-1,-1,0)]
m_,d_,mm_=hops(cube_n(7),nb(D8)); cl['cube_8links']={'nodes':343,'mean_hops':m_,'diam':d_,'degree':8,'mean_mm':mm_}
R['clusters']=cl

# cube rooms: 3D vs 2D and tailored rooms
R['cube']={'flat_hops':cl['flat2d']['mean_hops'],'cube_hops':cl['cube']['mean_hops']}
# tailored vs identical rooms on a mixed workload
mix=rng.choice(3,5000,p=[0.6,0.3,0.1])
def rooms(assign):
    load=np.zeros(len(assign))
    for t in mix:
        cand=[i for i,a in enumerate(assign) if a==t or a==-1]
        i=min(cand,key=lambda i:load[i]); load[i]+=1.0 if assign[i]==t else 1.5
    return float(load.max)
R['cube']['identical_rooms']=rooms([-1]*10); R['cube']['tailored_matched']=rooms([0]*6+[1]*3+[2]); R['cube']['tailored_mismatched']=rooms([0]*3+[1]*3+[2]*4)

# ---------- letters ----------
lt={}
for nm,pts in (('parallel',[(1,0),(1,0.5),(1,-0.5)]),('120deg',[(1,0),(-0.5,0.866),(-0.5,-0.866)])):
    o=(0,0); lt[nm]={}
    lt[nm]['V']=sum(eucl(o,p) for p in pts)
    lt[nm]['F_E_comb']=sum(manh(o,p) for p in pts)
    # Y: best Steiner-like junction
    best=min(eucl(o,(jx,jy))+sum(eucl((jx,jy),p) for p in pts) for jx in np.linspace(-0.5,1,31) for jy in np.linspace(-0.5,0.5,21))
    lt[nm]['Y']=best
    lt[nm]['K']=eucl(o,pts[0])+sum(eucl((0.5*pts[0][0],0.5*pts[0][1]),p) for p in pts[1:])
R['letters']=lt

# ---------- lanes ----------
def lane_layout(kind,n=8):
    # positions of fast F, sub-1 S, wide W lanes
    if kind=='triad': seq=['F','S','W']*(n//2)
    elif kind=='every': seq=sum((['F','S','W','S'] for _ in range(n//2)),[])
    elif kind=='segregated': seq=['F']*(n//2)+['W']*(n//2)+['S']*(n//2)
    elif kind=='under': seq=['F','W']*(n//2)
    elif kind=='fused': seq=['F','W']*(n//2)
    S=[i for i,c in enumerate(seq) if c=='S']; Pm=[i for i,c in enumerate(seq) if c!='S']
    lat=np.mean([min(abs(i-j) for j in S) for i in Pm]) if S else 0.0
    return {'width_tracks':len(seq),'sub1_lanes':len(S) if S else len(Pm),'lateral_hops':float(lat)}
ln={k:lane_layout(k) for k in ('triad','every','segregated','under','fused')}
# inverse path lengths at equal total length budget
widths=np.array([8,16,512,1024.]); 
uni=np.full(4,10.0)
inv=np.array([9,7.5,3.5,2.0]); inv_eq=inv/inv.sum*uni.sum
# standard placer: put widest nearest, same total length
opt=np.sort(inv_eq)[::-1]
ln['inverse_path']={'uniform_bitmm':float((widths*uni).sum),'inverse_as_filed_bitmm':float((widths*inv).sum),'inverse_equal_total_length_bitmm':float((widths*inv_eq).sum),'standard_placer_widest_nearest_bitmm':float((widths*opt).sum)}
R['lanes']=ln

# in-road switching
R['inroad']={'tollbooth_cycles_per_switch':5,'inroad_cycles_per_switch':1,'note':'a pipelined decoder that reads the mode from the packet header is standard; in-road equals that'}

# ---------- underlanes ----------
R['underlanes']={'side_by_side_width':ln['every']['width_tracks'],'under_width':ln['under']['width_tracks'],
 'extra_metal_layers':1,'vias_per_bit':2,'via_delay_ps':2*W['via_ps'],
 'standard_multilayer_router_width':ln['under']['width_tracks']}

# ---------- roots ----------
def tree_cost(taper,payload,n=256):
    # 4-ary tree, 4 levels; each segment carries traffic for its subtree
    cost=0; segs=[3.536,1.768,0.884,0.442]
    for lvl,L in enumerate(segs):
        k=4**(lvl+1); sub=n//k
        wdt=payload*sub if taper else payload*n//4
        cost+=k*L*wdt
    return cost
R['roots']={'uniform_bitmm':tree_cost(False,32),'tapered_bitmm':tree_cost(True,32),'traffic_sized_standard_bitmm':tree_cost(True,32)}
# branching factor sweep for roots (the many trees)
bf={}
for b in (2,3,4,6,8):
    lv=math.ceil(math.log(256,b)); bf[b]={'levels':lv,'switch_delay_ps':lv*(2+math.ceil(math.log2(b)))*G}
R['roots']['branching']=bf

# ---------- flashpoint ----------
def flash_cost(pos,compact=32,wide=512,L=5.0):
    return e_wire(compact,L*pos)+e_wire(wide,L*(1-pos))
R['flashpoint']={nm:flash_cost(p) for nm,p in (('root',0.0),('mid',0.5),('exit_bay',0.9),('exit',1.0))}
R['flashpoint']['standard_float_bus_decoded_at_consumer']=flash_cost(1.0)
save

# ---------- overflow ----------
def traffic(T=6000,load=0.75,seed=1):
    g=np.random.default_rng(seed); a=np.zeros(T,int); burst=False
    for t in range(T):
        if g.random<(0.02 if not burst else 0.08): burst=not burst
        a[t]=g.poisson(8*load*(2.2 if burst else 0.7))
    return a
def lanes_sim(a,mode,base=8,extra=4,wake=2,hi=16,lo=4):
    q=0; on=False; waking=0; powered=0; waits=[]; switches=0; idle=0
    for t,x in enumerate(a):
        q+=x
        if mode=='narrow': cap=base; pw=base
        elif mode=='always': cap=base+extra; pw=base+extra
        elif mode in ('shoulder','idle_gate'):
            # same wake delay for both; idle_gate wakes as soon as work exceeds base lanes
            H,Lo=(hi,lo) if mode=='shoulder' else (base,base)
            if not on and waking==0 and q>H: waking=wake; switches+=1
            if waking>0:
                waking-=1
                if waking==0: on=True
            if on and q<=Lo: on=False
            cap=base+(extra if on else 0); pw=cap+(extra if waking>0 else 0)
        elif mode=='side_circle':
            cap=base+extra//2; pw=base+max(0,min(q,cap)-base)
        s=min(q,cap); q-=s; powered+=pw; waits.append(q/max(cap,1))
    return {'powered_lane_cycles':int(powered),'p99_wait':float(np.percentile(waits,99)),'mean_wait':float(np.mean(waits)),'switches':switches}
ov={}
for ld in (0.6,0.75,0.95):
    a=traffic(load=ld); ov[ld]={m_:lanes_sim(a,m_) for m_ in ('narrow','always','shoulder','idle_gate','side_circle')}
R['overflow']=ov

# ---------- exits ----------
def exit_sim(mode,T=3000,regroup=0,seed=3):
    g=np.random.default_rng(seed); pool=32; q=deque; waits=[]; pw=0; done=0; tot=0
    phases=[[1,1,1,4],[4,4,4,1],[8,8,4,1],[1,4,8,4]]
    fixed=[4]*8; static=[1,1,1,4,4,4,8,8]
    for t in range(T):
        ph=phases[(t//500)%4]
        for _ in range(g.poisson(0.75*pool/np.mean(ph))):
            w_=int(g.choice(ph)); q.append([w_,t]); tot+=w_
        nq=deque
        if mode in ('morph','shared_bus'):
            avail=pool-regroup*4
            while q and avail>0:
                it=q.popleft; s_=min(avail,it[0]); it[0]-=s_; avail-=s_; done+=s_; pw+=s_
                if it[0]>0: nq.append(it)
                else: waits.append(t-it[1])
            nq.extend(q)
        else:
            ex=list(fixed if mode=='fixed' else static); pw+=sum(ex)
            for it in q:
                c_=[i for i in range(8) if ex[i]>0]
                if not c_: nq.append(it); continue
                if mode=='static_steer': i=min(c_,key=lambda i:(ex[i]<it[0],ex[i]))
                else: i=c_[0]
                s_=min(ex[i],it[0]); it[0]-=s_; ex[i]-=s_; done+=s_
                if it[0]>0: nq.append(it)
                else: waits.append(t-it[1])
        q=nq
    return {'delivered':done/tot,'mean_wait':float(np.mean(waits)),'powered':pw}
R['exits']={m_:exit_sim(m_) for m_ in ('fixed','static','static_steer','morph','shared_bus')}
R['exits']['morph_regroup_cost']=exit_sim('morph',regroup=1)
def doors(n,load,T=4000):
    g=np.random.default_rng(5); q=0; w=[]
    for t in range(T):
        q+=g.poisson(load); q-=min(q,n); w.append(q/n)
    return float(np.mean(w))
R['exits']['doors']={f'{n}@{l}':doors(n,l) for n in (1,8) for l in (0.77,3.8)}

# ---------- bypass ----------
def bypass(kind,faults=2,T=3000,nl=32):
    g=np.random.default_rng(9); q=np.zeros(nl); held=0; arr=0; w=[]
    cap=np.ones(nl); cap[:faults]=0
    for t in range(T):
        x=g.random(nl)<0.6; arr+=x.sum
        if kind=='none':
            q+=x; s=np.minimum(q,cap); q-=s
        else:
            tot=x.sum+q.sum; q[:]=0; s=min(tot,cap.sum); rem=tot-s; q[faults]=rem
        w.append(q.sum)
    return {'held_end':float(q.sum),'mean_queued':float(np.mean(w))}
R['bypass']={k:bypass(k) for k in ('none','dp_loop','standard_bypass')}

# ---------- boost and slow ----------
# pendulum-like: slow lanes when slack exists and reuse the saved power for busy lanes (DVFS)
def boost_slow(T=2000,mode='dvfs'):
    g=np.random.default_rng(11); load=g.uniform(0.2,1.0,(T,8)); en=0; done=0
    for l in load:
        if mode=='fixed': f=np.ones(8)
        else: f=np.clip(l,0.4,1.0)
        v=0.5+0.5*f; st=I['static_share']['value']; en+=np.sum((1-st)*v**2*f+st*v); done+=np.sum(np.minimum(f,l))
    return {'energy':float(en),'work':float(done),'energy_per_work':float(en/done)}
R['boost_slow']={'fixed':boost_slow(mode='fixed'),'boost_slow':boost_slow,'standard_dvfs':boost_slow}

# ---------- interconnect ----------
def link_e(kind,mm,opt=None):
    cu=FJ_BIT_MM*mm
    o=(opt if opt is not None else I['optical']['cpo_fJ_bit'])
    wl=I['wireless']['fJ_bit']
    if kind=='copper': return cu
    if kind=='optical': return o
    if kind=='wireless': return wl
    if kind=='3tier': return min(cu,o)
    if kind=='std': return min(cu,I['optical']['cpo_fJ_bit'])
ic={}
for o in I['optical']['sweep_fJ_bit']:
    ic[o]={'crossover_mm_onchip':o/FJ_BIT_MM}
R['interconnect']={'crossover':ic,'wireless_crossover_mm':I['wireless']['fJ_bit']/FJ_BIT_MM,
 'cladding_resistance_cut_pct_per_K':0.39,
 'note':'copper resistance changes about 0.39% per K, so a few K of cladding cooling saves about 1%'}

# ---------- carrier b^k ----------
cr={}
for nch in (4,8,16):
    # carrier-encoded: channel identity carries log2(nch) exponent bits
    saved=math.log2(nch); payload=24
    # if each value picks one channel, the other channels idle unless scheduled
    g=np.random.default_rng(2); tiers=g.integers(0,nch,20000)
    occ=np.bincount(tiers,minlength=nch)
    cr[nch]={'bits_saved_per_value':saved,'fraction_saved':saved/(payload+saved),
      'uniform_util':float(occ.mean/occ.max),
      'skewed_util':float(1/ (nch*np.max(np.bincount(np.minimum(g.geometric(0.4,20000)-1,nch-1),minlength=nch))/20000)),
      'wdm_parallel_speedup':nch}
R['carrier']=cr
save

# ---------- security (defensive overhead and availability) ----------
sec={}
# overhead of markers and checks: count the actual check operations per packet
pkt=64
sec['overhead']={
 'entry_exit_marker_pJ':e_add(16)*2,
 'trace_log_pJ':E['sram8k_64b']/4,
 'collatz_state_gate_pJ':e_add(16)*3,
 'slot_remap_pJ':e_add(8),
 'scrub_pJ':E['sram8k_64b']/8,
}
sec['overhead_total_pJ']=sum(sec['overhead'].values)
sec['standard_mac_check_pJ']=E['sram8k_64b']/2   # keyed integrity check of similar width
# fallback planes: availability with independent and common-mode failure
fb={}
for n in range(1,7):
    p=0.05; cm_=0.001
    fb[n]={'independent':1-p**n,'with_common_mode_0.1pct':(1-cm_)*(1-p**n),'area_planes':n}
sec['fallback']=fb
# decoy doors: chance a blind probe hits a decoy among d decoys and r real doors
sec['decoy']={d:d/(d+8) for d in (1,2,4,8,16)}
# temp cloud undo: protection equals checker recall
tc={}
for rec in (0.5,0.8,0.95,0.99):
    tc[rec]={'residual_bad_commits':1-rec}
sec['tempcloud']=tc
sec['tempcloud_overhead']={'copy_on_write_pJ_per_64b':E['sram8k_64b'],'note':'staging each write costs one extra memory write, same as a transactional sandbox'}
# path cut: isolation switch insertion loss
sec['pathcut']={'switch_delay_ps':2*G,'optical_switch_loss_dB_assumed':1.0,'optical_energy_penalty':10**(1/10)-1}
# crystal wrap: shielding of a conductive shell is set by material; unmeasured for the crystal
sec['wrap']={'note':'shielding depends on the shell material; a conductive shield of the same thickness gives the same result'}
R['security']=sec

# ---------- sensing ----------
def detect(nch,snr,corr=0.0,fpr=0.001,n=40000,seed=4):
    g=np.random.default_rng(seed)
    def draw(mu):
        c_=g.standard_normal((n,1)); i_=g.standard_normal((n,nch))
        return mu+math.sqrt(corr)*c_+math.sqrt(1-corr)*i_
    h0=draw(0).sum(1); h1=draw(snr).sum(1)
    th=np.quantile(h0,1-fpr)
    return float((h1>th).mean)
sn_={}
for corr in (0.0,0.5,0.9):
    sn_[corr]={k:detect(k,1.5,corr) for k in (1,2,3,4)}
# wrong-sized bits seen through heat: power change from extra toggling bits
def heat_signal(extra_bits,total_bits=64,noise=0.01):
    return (extra_bits/total_bits)/noise
R['sensing']={'detect_at_0.1pct_fpr':sn_,'wrong_size_snr':{b:heat_signal(b) for b in (1,2,4,8)},
 'sensor_energy_pJ_per_sample':E['sram8k_64b']}
# closed loop hotspot steering
def steer(on,T=2000):
    g=np.random.default_rng(8); temp=np.zeros(8); work=0
    for t in range(T):
        i=int(np.argmin(temp)) if on else int(g.integers(8))
        if temp[i]<1.0: temp[i]+=0.12; work+=1
        temp*=0.99
    return work
R['sensing']['hotspot_steering_work']={'off':steer(False),'on':steer(True)}

# ---------- backups and hopping ----------
def hop_cover(seq,n): return len(set(seq))/n
def predict(seq):
    # next-state predictability from observed transitions
    from collections import Counter,defaultdict
    tr=defaultdict(Counter)
    for a_,b_ in zip(seq,seq[1:]): tr[a_][b_]+=1
    return sum(c_.most_common(1)[0][1] for c_ in tr.values)/(len(seq)-1)
bk={}
for n in (8,16,7,13):
    pj_=[pow(3,k+1,n) for k in range(400)]  # filed formula, default base 3
    pj2=[(k*k+k)%n for k in range(400)]
    best_c=max(((hop_cover([pow(b_,k+1,n) for k in range(200)],n),b_) for b_ in range(2,n+3)))
    g=random.Random(1); rnd=[g.randrange(n) for _ in range(400)]
    keyed=[(pow(3,k,n*4+1)+g.randrange(n))%n for k in range(400)]
    bk[n]={'filed_cover':hop_cover(pj_,n),'filed_predict':predict(pj_),'best_base_cover':best_c[0],'best_base':best_c[1],'keyed_random_cover':hop_cover(rnd,n),'keyed_random_predict':predict(rnd),'keyed_power_cover':hop_cover(keyed,n),'keyed_power_predict':predict(keyed)}
R['backups']={'hopping':bk,'sealed_copy_storage_x':2,'color_tag_bits':3}
save
