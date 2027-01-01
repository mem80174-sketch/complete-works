# Supplementary: the original stream idea, carrying rounding leftovers across successive outputs of a lane.
# Compared with round-to-nearest, stochastic rounding and the known error-feedback (delta-sigma) quantizer.
import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('/workspace/legal/fair-retest-2026-12-29/batch1-devices/02-holdgate/qwen_data.npz'); rng=np.random.default_rng(0)
R={}
for k in D:
    if not k.endswith('_x'): continue
    x=D[k].astype(float).T  # lanes x time
    s=np.abs(x).max(1,keepdims=True)/7
    u=x/s
    rn=np.rint(u); sr=np.floor(u+rng.random(u.shape))
    hg=np.zeros_like(u); b=np.zeros(len(u))
    ef=np.zeros_like(u); e=np.zeros(len(u))
    for t in range(u.shape[1]):
        q=np.rint(u[:,t]); b+=u[:,t]-q
        rel=np.where(np.abs(b)>=1,np.sign(b),0); b-=rel; hg[:,t]=q+rel
        v=u[:,t]+e; ef[:,t]=np.rint(v); e=v-ef[:,t]
    f=lambda q:dict(mae=float(np.abs(q-u).mean()),drift=float(np.abs((q-u).sum(1)).mean()))
    R[k]=dict(round=f(rn),stochastic=f(sr),holdgate=f(hg),error_feedback=f(ef))
agg={m:{a:float(np.mean([r[m][a] for r in R.values()])) for a in ('mae','drift')} for m in ('round','stochastic','holdgate','error_feedback')}
json.dump(dict(cases=R,mean=agg),open('stream.json','w'),indent=1); print(agg)
