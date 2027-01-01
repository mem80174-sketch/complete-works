# Finding: identifying WHICH instruction is meant (the key) does not by itself fix the numbers.
# Two plain cases where the opcode is identified correctly and the results still differ: fused vs separate multiply-add, and sum order.
import numpy as np, json
rng=np.random.default_rng(1218)
N=2_000_000
def ulp_diff(x,y):
    xi=x.view(np.int32).astype(np.int64); yi=y.view(np.int32).astype(np.int64)
    xi=np.where(xi<0,-(xi&0x7fffffff),xi); yi=np.where(yi<0,-(yi&0x7fffffff),yi)
    return np.abs(xi-yi)
res={}
for case in ("worst","mid","best"):
    if case=="worst":   # cancellation: a*b nearly equals -c
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=(-(a.astype(np.float64)*b)*(1+rng.normal(0,1e-4,N))).astype(np.float32)
    elif case=="mid":   # plain random data
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=rng.uniform(-1,1,N).astype(np.float32)
    else:               # well-conditioned positive data
        a=rng.uniform(1,2,N).astype(np.float32); b=rng.uniform(1,2,N).astype(np.float32); c=rng.uniform(1,2,N).astype(np.float32)
    fused=(a.astype(np.float64)*b.astype(np.float64)+c.astype(np.float64)).astype(np.float32)   # one rounding
    sep=(a*b).astype(np.float32)+c                                                              # two roundings
    d=ulp_diff(fused,sep)
    # sum order: 1024-term float32 sums, sequential vs pairwise
    M=20000; x=rng.uniform(-1,1,(M,1024)).astype(np.float32) if case!="best" else rng.uniform(1,2,(M,1024)).astype(np.float32)
    if case=="worst": x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
    seq=np.zeros(M,np.float32)
    for k in range(1024): seq=(seq+x[:,k]).astype(np.float32)
    pair=x.copy()
    while pair.shape[1]>1:
        pair=(pair[:,0::2]+pair[:,1::2]).astype(np.float32)
    ex=x.astype(np.float64).sum(axis=1)
    d2=ulp_diff(seq,pair[:,0])
    res[case]=dict(fma_differs_pct=float(100*(d>0).mean()),fma_max_ulp=int(d.max()),fma_mean_ulp=float(d.mean()),
                   sum_order_differs_pct=float(100*(d2>0).mean()),sum_order_max_ulp=int(d2.max()))
    print(case,{k:round(v,4) if isinstance(v,float) else v for k,v in res[case].items()},flush=True)
json.dump(res,open('exact_check.json','w'),indent=1)
