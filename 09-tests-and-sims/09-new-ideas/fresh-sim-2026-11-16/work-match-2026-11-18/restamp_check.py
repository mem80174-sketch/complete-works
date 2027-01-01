#  (rounding goes to their side only / odds-evens / round up and down) and  (zero all values and restamp).
# No Nvidia hardware is used. Proxies for a vendor's float32: sequential float32 sum (RNE), pairwise tree float32 sum (how GPU reductions are often arranged), unfused multiply-add (RNE).
import json, numpy as np
from math import fsum
rng=np.random.default_rng(1303)
def ulp(x,y):
    xi=x.view(np.int32).astype(np.int64); yi=y.view(np.int32).astype(np.int64)
    xi=np.where(xi<0,-(xi&0x7fffffff),xi); yi=np.where(yi<0,-(yi&0x7fffffff),yi)
    return np.abs(xi-yi)
def stat(u,v): d=ulp(u,v); return dict(match_pct=round(float(100*(d==0).mean),3),mean_ulp=round(float(d.mean),3),max_ulp=int(d.max))
def to32(s,mode,step=0):
    f=s.astype(np.float32); fd=f.astype(np.float64)
    if mode=="RNE": return f
    if mode=="UP" or (mode=="ALT" and step%2==0): return np.where(fd<s,np.nextafter(f,np.float32(np.inf)),f).astype(np.float32)
    if mode=="DOWN" or (mode=="ALT" and step%2==1): return np.where(fd>s,np.nextafter(f,np.float32(-np.inf)),f).astype(np.float32)
    if mode=="RZ": return np.where(np.abs(fd)>np.abs(s),np.nextafter(f,np.float32(0)),f).astype(np.float32)
    if mode=="RNO":    # ties go to the odd neighbour
        lo=np.where(fd>s,np.nextafter(f,np.float32(-np.inf)),f); hi=np.where(fd<s,np.nextafter(f,np.float32(np.inf)),f)
        tie=(lo.astype(np.float64)+hi.astype(np.float64))/2==s
        odd=(f.view(np.int32)&1)==1
        other=np.where(fd>s,lo,hi)
        return np.where(tie&~odd,other,f).astype(np.float32)
def seqsum(x,mode):
    s=np.zeros(x.shape[0],np.float32)
    for k in range(x.shape[1]): s=to32(s.astype(np.float64)+x[:,k].astype(np.float64),mode,k)
    return s
def pairsum(x):
    p=x.copy
    while p.shape[1]>1: p=(p[:,0::2]+p[:,1::2]).astype(np.float32)
    return p[:,0]
def wide(x): return np.array([fsum(r.astype(np.float64)) for r in x]).astype(np.float32)
M=4000; N=1_000_000
res={}
for case in ("worst","mid","best"):
    if case=="worst":
        x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=(-(a.astype(np.float64)*b)*(1+rng.normal(0,1e-4,N))).astype(np.float32)
    elif case=="mid":
        x=rng.uniform(-1,1,(M,1024)).astype(np.float32)
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=rng.uniform(-1,1,N).astype(np.float32)
    else:
        x=rng.uniform(1,2,(M,1024)).astype(np.float32)
        a=rng.uniform(1,2,N).astype(np.float32); b=rng.uniform(1,2,N).astype(np.float32); c=rng.uniform(1,2,N).astype(np.float32)
    r={}
    ref=seqsum(x,"RNE"); ex=wide(x); pw=pairsum(x)
    # ---- : rounding policies, sum order fixed (sequential), reference = vendor-style RNE sequential
    r["policy_vs_vendor_sequential_RNE"]={m:stat(seqsum(x,m),ref) for m in ("RNE","RNO","UP","DOWN","ALT","RZ")}
    r["his_side_whole_round_once_at_boundary_vs_vendor_sequential"]=stat(ex,ref)
    r["his_side_whole_round_once_at_boundary_vs_vendor_pairwise"]=stat(ex,pw)
    # muladd: reference unfused RNE
    sa=lambda m:to32(to32(a.astype(np.float64)*b,m).astype(np.float64)+c,m)
    refm=sa("RNE")
    r["muladd_policy_vs_vendor_unfused_RNE"]={m:stat(sa(m),refm) for m in ("RNE","RNO","UP","DOWN","RZ")}
    r["muladd_boundary_only_vs_vendor_unfused"]=stat((a.astype(np.float64)*b+c).astype(np.float32),refm)
    # ---- : zero all values and restamp: float32 accumulator is zeroed every K adds, block sum restamped into a wide total (rounded once at the end)
    z={}
    for K in (8,32,128,1024):
        blocks=[]
        for s0 in range(0,1024,K):
            blk=np.zeros(M,np.float32)
            for k in range(s0,s0+K): blk=(blk+x[:,k]).astype(np.float32)          # accumulator starts from 0
            blocks.append(blk)
        tot=np.array([fsum(np.array([bb[i] for bb in blocks],np.float64)) for i in range(M)]).astype(np.float32)   # restamp into the wide total
        nb=1024//K
        z[f"K={K}"]=dict(vs_exact=stat(tot,ex),vs_vendor_sequential=stat(tot,ref),vs_vendor_pairwise=stat(tot,pw),
                         extra_wide_adds_pct=round(100*nb/1024,2),resets=nb,critical_path_steps=K+nb,serial_steps=1024)
    z["no_restamp_sequential_vs_exact"]=stat(ref,ex); z["pairwise_vs_exact"]=stat(pw,ex)
    r["zero_and_restamp"]=z
    # overflow in 32-bit fixed point (scale 2^16): accumulator zeroed every K adds and restamped into a 64-bit total
    xi=np.rint(x.astype(np.float64)*2.0**16).astype(np.int64); ov={}
    for K in (8,32,128,1024):
        worst_block=np.zeros(M,np.int64)
        for s0 in range(0,1024,K): worst_block=np.maximum(worst_block,np.abs(np.cumsum(xi[:,s0:s0+K],axis=1)).max(axis=1))
        ov[f"K={K}"]=round(float(100*(worst_block>2**31-1).mean),3)
    ov["no_restamp"]=round(float(100*(np.abs(np.cumsum(xi,axis=1)).max(axis=1)>2**31-1).mean),3)
    r["int32_overflow_pct_by_K"]=ov
    # conversion chain: after every add the float32 accumulator is converted to a fixed grid (2^-20) and back; restamp = block accumulated wide then converted once
    g=2.0**20; xs=x[:,:256]; truth=np.array([fsum(r_.astype(np.float64)) for r_ in xs])
    acc=np.zeros(M)
    for k in range(256): acc=np.rint((acc+xs[:,k].astype(np.float64))*g)/g
    e0=np.abs(acc-truth)
    out={"no_restamp_mean_abs_err":float(e0.mean)}
    for K in (8,32,128):
        tot=np.zeros(M)
        for s0 in range(0,256,K):
            blk=np.zeros(M)
            for k in range(s0,s0+K): blk=np.rint((blk+xs[:,k].astype(np.float64))*g)/g
            tot+=blk
        out[f"restamp_K={K}_mean_abs_err"]=float(np.abs(tot-truth).mean)
    out["restamp_from_master_once_mean_abs_err"]=float(np.abs(np.rint(truth*g)/g-truth).mean)
    r["conversion_chain_error"]=out
    res[case]=r; print(case,"done",flush=True)
json.dump(res,open("restamp_check.json","w"),indent=1,default=float)
