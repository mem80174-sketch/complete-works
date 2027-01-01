# Supplementary: per-row scaling and offset-binary coding, to check the result is not an artifact of one encoding.
import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
D=np.load('../02-holdgate/qwen_data.npz')
def m(b):
    b=b.astype(np.int8); W=b.reshape(-1,8).sum(1)
    return [b.mean(), np.r_[1,b[1:]!=b[:-1]].mean(), (np.minimum(W,8-W)+(W>4)).sum()/len(b)]
out={}
for enc in ('twos','offset'):
    r=[]
    for k in D:
        x=D[k].astype(float); q=np.round(x/np.abs(x).max(1,keepdims=True)*127).astype(np.int16)
        u=(q.astype(np.int8).view(np.uint8) if enc=='twos' else (q+128).astype(np.uint8))
        r.append(m(np.unpackbits(u.reshape(-1))))
    r=np.array(r); out[enc]=dict(ook=r[:,0].mean(),change_only=r[:,1].mean(),bus_invert=r[:,2].mean(),cases_change_beats_invert=int((r[:,1]<r[:,2]).sum()),n=len(r))
json.dump(out,open('supplement.json','w'),indent=1); print(out)
