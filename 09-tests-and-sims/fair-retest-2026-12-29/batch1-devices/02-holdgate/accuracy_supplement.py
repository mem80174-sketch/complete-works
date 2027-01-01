# Supplementary: same comparison but with the accumulator scale set from the observed block maximum,
# as the original design did. Added after seeing that worst-case width wasted most bits on real data.
import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('qwen_data.npz'); keys=sorted({k[:-2] for k in D.files})
def quant(M,bits):
    q=(1<<(bits-1))-1; s=np.abs(M).max(1,keepdims=True); s=np.where(s>0,s,1)
    return np.round(M/s*q).astype(np.int64)
res={}
for k in keys:
  for bits in (8,4):
    Xq=quant(D[k+'_x'].astype(float),bits); Wq=quant(D[k+'_w'].astype(float),bits)
    P=(Xq[:,None,:]*Wq[None,:,:])  # 64x64xK
    E=P.sum(2); rms=np.sqrt((E.astype(float)**2).mean())
    W=int(np.ceil(np.log2(np.abs(E).max()+1)))+1
    o={'observed_width':W}
    def put(n,v): o[n]=dict(mae=float(np.abs(v-E).mean()/rms), drift=float(abs((v-E).sum())/rms))
    # grid output of 'bits' width scaled to observed max
    st=2.0**max(W-bits,0)
    g=np.rint(E/st)*st; put('holdgate_grid_and_int32_grid',g)
    # pooled error diffusion along each row
    Q=np.zeros(E.shape)
    for i in range(64):
        pool=0.0
        for j in range(64):
            t=E[i,j]+pool; q=np.rint(t/st)*st; pool=t-q; Q[i,j]=q
    put('pooled_grid',Q)
    # equal storage: total 12 bits, products rounded
    drop=max(W-12,0)
    if drop:
        pr=np.rint(P/2.0**drop).astype(np.int64)
        acc=pr.sum(2)*2**drop
    else: acc=E
    put('both_12bit_rounded_products',acc)
    res[f'{k}_{bits}']=o
    print(k,bits,o)
json.dump(res,open('accuracy_supplement.json','w'),indent=1)
