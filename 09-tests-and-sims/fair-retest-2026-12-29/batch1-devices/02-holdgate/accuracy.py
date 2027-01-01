import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('qwen_data.npz')
keys=sorted({k[:-2] for k in D.files})

def bf16(x):
    x=np.asarray(x,dtype=np.float32)
    u=x.view(np.uint32).astype(np.uint64)
    u=((u+0x7FFF+((u>>16)&1))&0xFFFF0000).astype(np.uint32)
    return u.view(np.float32)

def quant(M,bits):
    q=(1<<(bits-1))-1
    s=np.abs(M).max(1,keepdims=True); s=np.where(s>0,s,1)
    return np.round(M/s*q).astype(np.int64), s/q

def holdgate(P, W, abits=8, drop=0):
    # P: (K,N) integer products. W total bits. abits high accumulator bits. bucket = W-abits bits.
    # drop: low product bits discarded before entering (0 = exact).
    bb=W-abits
    acc=np.zeros(P.shape[1],np.int64); buc=np.zeros(P.shape[1],np.int64)
    step=1<<bb
    for p in P:
        p=p>>drop
        hi=p>>bb; lo=p&(step-1)
        b=buc+lo
        carry=b>>bb
        buc=b&(step-1)
        acc=acc+hi+carry
    exact=((acc<<bb)+buc)<<drop
    grid=(np.rint((acc*step+buc)/step).astype(np.int64)*step)<<drop
    return exact,grid

def narrow(P,drop):
    acc=np.zeros(P.shape[1],np.int64)
    for p in P: acc+=p>>drop
    return acc<<drop

def bfp(P,mbits=16):
    # block floating point: mantissa mbits, exponent updated to keep range
    acc=np.zeros(P.shape[1]); e=np.zeros(P.shape[1])
    lim=2.0**(mbits-1)
    for p in P:
        v=acc*(2.0**e)+p
        a=np.abs(v)
        ne=np.maximum(0,np.ceil(np.log2(np.maximum(a,1)/ (lim-1))))
        m=np.rint(v/(2.0**ne))
        ov=np.abs(m)>=lim; ne=ne+ov; m=np.where(ov,np.rint(v/(2.0**ne)),m)
        acc,e=m,ne
    return acc*(2.0**e)

res={}
for k in keys:
  X=D[k+'_x'].astype(np.float64); Wm=D[k+'_w'].astype(np.float64)
  ref=X@Wm.T
  for bits in (8,4):
    Xq,sx=quant(X,bits); Wq,sw=quant(Wm,bits)
    K=X.shape[1]
    ex=(Xq@Wq.T)
    scale=sx*sw.T
    # subset of 512 dot products for stepwise methods
    ii=np.repeat(np.arange(0,64,2),16); jj=np.tile(np.arange(0,64,4),32)
    P=(Xq[ii]*Wq[jj]).T  # K x 512
    E=P.sum(0)
    assert np.array_equal(E,ex[ii,jj])
    rms=np.sqrt((E.astype(float)**2).mean())
    W=2*bits+int(np.ceil(np.log2(K)))
    out={}
    def put(n,v):
        v=np.asarray(v,float); out[n]=dict(mae_over_rms=float(np.abs(v-E).mean()/rms), max_abs=float(np.abs(v-E).max()), drift_over_rms=float(abs((v-E).sum())/rms))
    i32=np.zeros(P.shape[1],np.int32)
    for p in P: i32=i32+p.astype(np.int32)
    put('int32',i32)
    h,g=holdgate(P,W,8)
    put('holdgate_exact',h); put('holdgate_grid8',g)
    # standard int32 then round to same 8-bit grid
    st=1<<(W-8)
    put('int32_then_grid8',np.rint(E/st)*st)
    f=np.zeros(P.shape[1],np.float32); b=np.zeros(P.shape[1],np.float32)
    ks=np.zeros(P.shape[1],np.float32); kc=np.zeros(P.shape[1],np.float32)
    for p in P:
        pf=p.astype(np.float32)
        f=f+pf; b=bf16(b+pf)
        y=bf16(pf-kc); t=bf16(ks+y); kc=bf16(bf16(t-ks)-y); ks=t
    put('fp32',f); put('bf16',b); put('kahan_bf16',ks)
    put('bfp16',bfp(P.astype(float),16))
    # equal storage 16 bits
    drop=max(W-16,0)
    h16,_=holdgate(P,16,8,drop); put('holdgate_16bit_total',h16)
    put('narrow_16bit_total',narrow(P,drop))
    # pyramid: groups of 4 in 16-bit, then widen to full
    pyr=np.zeros(P.shape[1],np.int64)
    for s0 in range(0,K,4):
        part=P[s0:s0+4].sum(0)
        lim=1<<15
        pyr+=np.clip(part,-lim,lim-1)
    put('pyramid_4mac_16bit_then_wide',pyr)
    # pooled bucket on grid outputs across lanes of 8: error diffusion along lanes
    G=(np.rint(E/st)*st).astype(float)
    pool=0.0; Q=np.zeros_like(G)
    for n in range(len(E)):
        tgt=E[n]+pool; q=np.rint(tgt/st)*st; pool=tgt-q; Q[n]=q
    put('pooled_error_diffusion_grid8',Q)
    # collector wheel: fine bins of 1/4 quantum collected across lanes
    Wb=0.0; Q2=np.zeros_like(G)
    for n in range(len(E)):
        q=np.trunc(E[n]/st)*st; Wb+=E[n]-q
        if abs(Wb)>=st:
            r=np.trunc(Wb/st)*st; q+=r; Wb-=r
        Q2[n]=q
    put('collector_wheel_grid8',Q2)
    qerr=np.abs(ex*scale-ref).mean()/np.sqrt((ref**2).mean())
    res[f'{k}_{bits}bit']=dict(K=K,exact_width=W,input_quant_mae_over_rms=float(qerr),methods=out)
    print(k,bits,W,round(qerr,4),{n:round(v['mae_over_rms'],5) for n,v in out.items()},flush=True)
json.dump(res,open('accuracy.json','w'),indent=1)
