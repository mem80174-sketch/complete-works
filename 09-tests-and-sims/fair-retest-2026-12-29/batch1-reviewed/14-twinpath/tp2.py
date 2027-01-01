import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('/workspace/legal/fair-retest-2026-12-29/batch1-devices/02-holdgate/qwen_data.npz')
def enc(x):
    q=np.round(x/np.abs(x).max()*127).astype(np.int8).view(np.uint8)
    return np.unpackbits(q[...,None],axis=-1).astype(np.int8)
def m(B):
    ch=(B[1:]!=B[:-1]).sum(-1)
    return dict(rewrite_all=1.0,holdgate=float(ch.mean()/8),flip_n_write=float((np.minimum(ch,8-ch)+(ch>4)).mean()/8))
R={'validation':m(np.zeros((4,4,8),np.int8))}
rows={}
for k in D:
    if not k.endswith('_x'): continue
    x=D[k].astype(float)
    rows[k]=m(enc(x))
    # per-row scaling
    rows[k+'_perrow']=m(enc(x/np.abs(x).max(1,keepdims=True)))
R['cases']=rows
R['mean']={a:float(np.mean([r[a] for r in rows.values()])) for a in ('holdgate','flip_n_write')}
# TwinPath on existing unequal paths
maj=[]
for k in D:
    b=enc(D[k].astype(float)).reshape(-1,64); o=b.mean(1); maj.append(np.maximum(o,1-o).mean())
mj=float(np.mean(maj)); R['majority']=mj
R['twinpath']={str(L):dict(freq=mj+(1-mj)*L,random=(1+L)/2,all_short=1.0,gain_vs_random=1-(mj+(1-mj)*L)/((1+L)/2)) for L in (1.5,2,4)}
json.dump(R,open('results.json','w'),indent=1); print(R['validation'],R['mean'],mj,R['twinpath'])
