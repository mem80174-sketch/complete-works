# : "".
# Vendor side gets the rounded total (vendor-style float32). The side keeps difference d = (vendor result) - (exact) as a whole number (integer count of the smallest unit), so exact = vendor result - d.
# Variant B: the vendor side runs its own per-step rounding (sequential float32, round half even); every step's rounding error is caught exactly (Knuth TwoSum) and totalled.
# Variant A: the vendor side gets the correctly rounded total of the exact sum (rounded once).
import json, numpy as np
rng=np.random.default_rng(1318)
CASES=("worst","mid","best")
def bl(v): return int(abs(v)).bit_length
def stats(vals):
    b=np.array([bl(v)+1 for v in vals])                       # +1 sign bit
    return dict(max_bits=int(b.max),p99_bits=int(np.percentile(b,99)),mean_bits=round(float(b.mean),1))
M=1500
out={}
for case in CASES:
    if case=="worst": x=(rng.normal(0,1,(M,1024))*10.0**rng.integers(-3,4,(M,1024))).astype(np.float32)
    elif case=="mid": x=rng.uniform(-1,1,(M,1024)).astype(np.float32)
    else: x=rng.uniform(1,2,(M,1024)).astype(np.float32)
    mant,ex=np.frexp(x); lsb=(ex.astype(np.int64)-24); lsb=np.where(x==0,10**6,lsb)
    F=int(-lsb.min)                                          # smallest unit is 2^-F (exact fixed point for every input)
    X=[[int(v) for v in (row.astype(np.float64)*2.0**F)] for row in x]
    E=[sum(r) for r in X]                                      # exact sums, whole numbers in units of 2^-F
    # variant B: vendor-style sequential float32 with every step's rounding error caught (TwoSum) and totalled
    s=np.zeros(M,np.float32); dtot=np.zeros(M,dtype=object)
    for k in range(1024):
        xk=x[:,k]; t=(s+xk).astype(np.float32); bp=(t-s).astype(np.float32)
        err=((s-(t-bp).astype(np.float32)).astype(np.float32)+(xk-bp).astype(np.float32)).astype(np.float32)   # exact: s + xk = t + err
        e_int=(err.astype(np.float64)*2.0**F)
        dtot=dtot+np.array([int(v) for v in e_int],dtype=object)
        s=t
    S=[int(v) for v in (s.astype(np.float64)*2.0**F)]
    # exact = vendor result minus the total of the differences?  S = E + sum(err)  ->  E = S - dtot
    recon=sum(1 for i in range(M) if S[i]+dtot[i]==E[i])
    vend_match_B=100.0   # the vendor side runs its own chain, so it is the vendor-style result itself
    # variant A: correctly rounded once
    ex32=np.array([float(np.float32(float(e)/2.0**F)) if abs(e)<2**1000 else 0.0 for e in E])   # note float(e)/2^F: e up to ~2^70 converts to float64 with rounding; float32 rounding then double-rounds only at exact ties
    A_int=[int(v) for v in (ex32*2.0**F)]
    dA=[E[i]-A_int[i] for i in range(M)]
    matchA=float(100*np.mean(np.array([A_int[i]==S[i] for i in range(M)])))
    dB=[E[i]-S[i] for i in range(M)]
    sB=stats(dB); sA=stats(dA); sE=stats(E)
    ov=lambda vals,b:round(float(100*np.mean([abs(v)>=2**(b-1) for v in vals])),2)
    # multiply-add, vendor-style unfused float32 (round after multiply, round after add)
    N=60000
    if case=="worst":
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=(-(a.astype(np.float64)*b)*(1+rng.normal(0,1e-4,N))).astype(np.float32)
    elif case=="mid":
        a=rng.uniform(-1,1,N).astype(np.float32); b=rng.uniform(-1,1,N).astype(np.float32); c=rng.uniform(-1,1,N).astype(np.float32)
    else:
        a=rng.uniform(1,2,N).astype(np.float32); b=rng.uniform(1,2,N).astype(np.float32); c=rng.uniform(1,2,N).astype(np.float32)
    V=((a*b).astype(np.float32)+c).astype(np.float32)
    def ratio(v): 
        n,dn=float(v).as_integer_ratio; return n,dn
    dm=[]; Em=[]
    for i in range(N):
        na,da=ratio(a[i]); nb,db=ratio(b[i]); nc,dc=ratio(c[i]); nv,dv=ratio(V[i])
        den=max(da*db,dc,dv)
        e=na*nb*(den//(da*db))+nc*(den//dc)
        vv=nv*(den//dv)
        dm.append(e-vv); Em.append(e)
    # difference measured in the smallest unit of the product (2^-(ka+kb)) = a whole number
    sm=stats(dm); sEm=stats(Em)
    out[case]=dict(unit_exponent_F=F,sum_exact_reconstructs_pct=round(100*recon/M,2),
        B_vendor_side_matches_vendor_pct=vend_match_B,B_difference_bits=sB,B_overflow32_pct=ov(dB,32),B_overflow64_pct=ov(dB,64),
        A_vendor_side_matches_vendor_sequential_pct=round(matchA,2),A_difference_bits=sA,A_overflow32_pct=ov(dA,32),A_overflow64_pct=ov(dA,64),
        exact_sum_bits=sE,exact_overflow32_pct=ov(E,32),exact_overflow64_pct=ov(E,64),
        muladd_unfused_difference_bits=sm,muladd_exact_bits=sEm,muladd_diff_overflow32_pct=ov(dm,32),muladd_diff_overflow64_pct=ov(dm,64),muladd_exact_overflow64_pct=ov(Em,64),
        cost_float_ops_per_add_with_TwoSum=6,cost_float_ops_per_add_plain=1)
    print(case,json.dumps(out[case]),flush=True)
json.dump(out,open('totaled_check.json','w'),indent=1)
