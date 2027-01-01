# The 12:48 PM idea: numbered IDs (primes or odds/evens) in a fixed order. Test: with the operation order FIXED, how often do two implementations give the exact same float32 result when the rounding mode is the same vs different. Plain finding only.
import numpy as np, json
rng=np.random.default_rng(1248)
def ulp(x,y):
    xi=x.view(np.int32).astype(np.int64); yi=y.view(np.int32).astype(np.int64)
    xi=np.where(xi<0,-(xi&0x7fffffff),xi); yi=np.where(yi<0,-(yi&0x7fffffff),yi)
    return np.abs(xi-yi)
def to32(s,mode):
    f=s.astype(np.float32)
    if mode=="RNE": return f
    # toward zero: if the nearest float32 is larger in magnitude than the exact value, step back toward zero
    big=np.abs(f.astype(np.float64))>np.abs(s)
    return np.where(big,np.nextafter(f,np.float32(0)),f).astype(np.float32)
def add(a,b,mode): return to32(a.astype(np.float64)+b.astype(np.float64),mode)
def mul(a,b,mode): return to32(a.astype(np.float64)*b.astype(np.float64),mode)       # exact in float64
def fma(a,b,c,mode): return to32(a.astype(np.float64)*b.astype(np.float64)+c.astype(np.float64),mode)  # one rounding (float64 is near-exact here)
def seqsum(x,mode):
    s=np.zeros(x.shape[0],np.float32)
    for k in range(x.shape[1]): s=add(s,x[:,k],mode)
    return s
def stat(u,v):
    d=ulp(u,v); return dict(match_pct=round(float(100*(d==0).mean),3),mean_ulp=round(float(d.mean),3),max_ulp=int(d.max))
res={}
N=1_000_000; M=20000
for case in ("worst","mid","best"):
    if case=="worst":
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=(-(a.astype(np.float64)*b)*(1+rng.normal(0,1e-4,N))).astype(np.float32)
        x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
    elif case=="mid":
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=rng.uniform(-1,1,N).astype(np.float32)
        x=rng.uniform(-1,1,(M,1024)).astype(np.float32)
    else:
        a=rng.uniform(1,2,N).astype(np.float32); b=rng.uniform(1,2,N).astype(np.float32); c=rng.uniform(1,2,N).astype(np.float32)
        x=rng.uniform(1,2,(M,1024)).astype(np.float32)
    r={}
    # sums: fixed order = index order 1..1024 (sequential)
    r["sum_fixed_order_same_mode_RNE_vs_RNE"]=stat(seqsum(x,"RNE"),seqsum(x,"RNE"))
    r["sum_fixed_order_different_mode_RNE_vs_toward_zero"]=stat(seqsum(x,"RNE"),seqsum(x,"RZ"))
    # multiply-add: fixed order = a*b first, then +c, fused or not fixed by rule
    r["muladd_fused_same_mode"]=stat(fma(a,b,c,"RNE"),fma(a,b,c,"RNE"))
    r["muladd_fused_different_mode_RNE_vs_toward_zero"]=stat(fma(a,b,c,"RNE"),fma(a,b,c,"RZ"))
    un=lambda m: add(mul(a,b,m),c,m)
    r["muladd_unfused_same_mode"]=stat(un("RNE"),un("RNE"))
    r["muladd_unfused_different_mode_RNE_vs_toward_zero"]=stat(un("RNE"),un("RZ"))
    r["muladd_fused_vs_unfused_same_mode_RNE"]=stat(fma(a,b,c,"RNE"),un("RNE"))
    res[case]=r; print(case,json.dumps(r),flush=True)
json.dump(res,open('prime_order_check.json','w'),indent=1)
