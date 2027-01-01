# Corrected Flip-N-Write: the stored word keeps its invert state from the previous write.
import numpy as np, json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
src=open('tp2.py').read(); exec(src[:src.index("R={'validation'")])
def fnw(B):
    st=B[0].copy(); flag=np.zeros(st.shape[:-1],np.int8); tot=0
    for t in range(1,len(B)):
        ch=(B[t]!=st).sum(-1)
        inv=ch>4
        new=np.where(inv[...,None],1-B[t],B[t])
        tot+=(new!=st).sum()+(inv.astype(np.int8)!=flag).sum()
        st=new; flag=inv.astype(np.int8)
    return float(tot/B[1:].size)
assert fnw(np.zeros((4,4,8),np.int8))==0
rows={}
for k in D:
    if not k.endswith('_x'): continue
    x=D[k].astype(float)
    for nm,y in ((k,x),(k+'_perrow',x/np.abs(x).max(1,keepdims=True))):
        B=enc(y); rows[nm]=dict(holdgate=m(B)['holdgate'],flip_n_write=fnw(B))
mean={a:float(np.mean([r[a] for r in rows.values()])) for a in ('holdgate','flip_n_write')}
json.dump(dict(cases=rows,mean=mean),open('fnw.json','w'),indent=1); print(mean)
print(min(r['holdgate']-r['flip_n_write'] for r in rows.values()))
