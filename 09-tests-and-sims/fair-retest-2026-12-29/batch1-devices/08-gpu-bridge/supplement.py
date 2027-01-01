# Supplementary: leaner staging (in-place wipe, no extra copies) and a session-level case.
import numpy as np, time, os, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
os.chdir(os.path.dirname(os.path.abspath(__file__)))
aes=AESGCM(AESGCM.generate_key(128)); nonce=os.urandom(12)
rng=np.random.default_rng(0)
def tm(f,rep=7):
    best=1e9
    for _ in range(rep):
        t=time.perf_counter(); f(); best=min(best,time.perf_counter()-t)
    return best
R={}
for n in (1024,2048,4096):
    A=rng.standard_normal((n,n),dtype=np.float32); buf=A.tobytes()
    tc=tm(lambda:A@A)
    te=tm(lambda:aes.decrypt(nonce,aes.encrypt(nonce,buf,None),None))
    w=np.ones_like(A); tw=tm(lambda:w.fill(0))
    st=3*(te+tw)
    R[f'matmul_{n}']=dict(compute_s=tc,lean_staging_s=st,overhead=st/tc,aes_GBps=2*A.nbytes/te/1e9,
        native_speedup_needed=(1/(1-st/tc) if st<tc else 'impossible if staging is serial'))
json.dump(R,open('supplement.json','w'),indent=1); print(json.dumps(R,indent=1))
