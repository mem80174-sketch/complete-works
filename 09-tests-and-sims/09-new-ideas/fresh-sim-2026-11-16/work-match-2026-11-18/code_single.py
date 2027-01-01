# Single-code test ( to ): (1) how well each of the codes can name 300 / 2,000 / 20,000 instructions, (2) exact (no-rounding) arithmetic vs vendor-style float results.
import json, math, numpy as np
from math import erfc, sqrt, log10, fsum
from codes import *
def Q(x): return 0.5*erfc(x/sqrt(2))
M_BASE={"worst":-1.5,"mid":4.5,"best":10.5}      # the saved 8.54 dB link, same single-link margins as the engine's digital carrier
out={"codes":{},"exact":{}}
for c in NAMES:
    out["codes"][c]={}
    for need in (300,2000,20000):
        row={}
        for case in CASES:
            km=kmax(c,case); cov=km>=need
            Lm=lmax(c,min(need,km)); La=lavg(c,min(need,km))
            ber=Q(7.0*10**(M_BASE[case]/20)); err=1-(1-ber)**Lm
            row[case]=dict(covers=bool(cov),slots_max=Lm,slots_avg=round(La,1),latency_ns_max=round(Lm*SLOT_NS[case],3),latency_ns_avg=round(La*SLOT_NS[case],3),err=err,kmax=min(km,10**9))
        out["codes"][c][need]=row
# ---------------- exact arithmetic vs float
rng=np.random.default_rng(1250)
def ulp(x,y):
    xi=x.view(np.int32).astype(np.int64); yi=y.view(np.int32).astype(np.int64)
    xi=np.where(xi<0,-(xi&0x7fffffff),xi); yi=np.where(yi<0,-(yi&0x7fffffff),yi)
    return np.abs(xi-yi)
def pct(u,v): d=ulp(u,v); return dict(match_pct=round(float(100*(d==0).mean),3),max_ulp=int(d.max))
M=4000; N=1000000
for case in CASES:
    if case=="worst": x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
    elif case=="mid": x=rng.uniform(-1,1,(M,1024)).astype(np.float32)
    else: x=rng.uniform(1,2,(M,1024)).astype(np.float32)
    seq=np.zeros(M,np.float32)
    for k in range(1024): seq=(seq+x[:,k]).astype(np.float32)                  # vendor-style sequential float32
    pair=x.copy
    while pair.shape[1]>1: pair=(pair[:,0::2]+pair[:,1::2]).astype(np.float32)
    pair=pair[:,0]
    exact=np.array([fsum(r.astype(np.float64)) for r in x]).astype(np.float32)   # exact sum, rounded once (the canonical exact answer)
    # fixed-point integer sum: scale 2^SC, round each input once, add as integers (order free), convert back
    res={}
    for SC in (24,32):
        xi=np.rint(x.astype(np.float64)*2.0**SC).astype(np.int64)
        s1=xi.sum(axis=1); s2=xi[:,::-1].sum(axis=1); s3=np.cumsum(xi,axis=1)[:,-1]
        res[f"fixedpoint_2^{SC}_order_independent_pct"]=round(float(100*((s1==s2)&(s1==s3)).mean),3)
        fx=(s1.astype(np.float64)/2.0**SC).astype(np.float32)
        res[f"fixedpoint_2^{SC}_vs_exact_pct"]=pct(fx,exact)["match_pct"]
        res[f"fixedpoint_2^{SC}_max_abs_int"]=int(np.abs(np.cumsum(xi,axis=1)).max)
    res["exact_vs_vendor_sequential_float32"]=pct(exact,seq)
    res["exact_vs_pairwise_float32"]=pct(exact,pair)
    res["vendor_sequential_vs_pairwise_float32"]=pct(seq,pair)
    # int32 inputs, int64 multiply-add: fused or not gives the same exact integer
    ia=rng.integers(-2**20,2**20,N).astype(np.int64); ib=rng.integers(-2**20,2**20,N).astype(np.int64); ic=rng.integers(-2**40,2**40,N).astype(np.int64)
    res["integer_muladd_fused_vs_unfused_pct"]=round(float(100*((ia*ib+ic)==((ia*ib)+ic)).mean),3)
    # same data as float multiply-add: exact (once rounded) vs vendor unfused float
    a=x[:,0].copy; b=x[:,1].copy; c=x[:,2].copy
    a=np.tile(a,N//M).astype(np.float32); b=np.tile(b,N//M).astype(np.float32); c=np.tile(c,N//M).astype(np.float32)
    exa=(a.astype(np.float64)*b+c).astype(np.float32); unf=((a*b).astype(np.float32)+c).astype(np.float32)
    res["exact_muladd_vs_vendor_unfused_float32"]=pct(exa,unf)
    # things the integer route does not remove: division, shift, overflow
    d=rng.integers(1,2**15,M*10).astype(np.int64); n=rng.integers(-2**30,2**30,M*10).astype(np.int64)
    fl=n//d; tr=np.trunc(n/d).astype(np.int64); rn=np.rint(n/d).astype(np.int64)
    res["integer_divide_floor_vs_truncate_pct"]=round(float(100*(fl==tr).mean),3)
    res["integer_divide_floor_vs_nearest_pct"]=round(float(100*(fl==rn).mean),3)
    s32=x.astype(np.float64).__mul__(2.0**16).astype(np.int64).sum(axis=1)
    res["int32_overflow_pct_at_2^16_scale"]=round(float(100*(np.abs(s32)>2**31-1).mean),3)
    out["exact"][case]=res; print(case,json.dumps(res),flush=True)
json.dump(out,open('code_single.json','w'),indent=1,default=float)
