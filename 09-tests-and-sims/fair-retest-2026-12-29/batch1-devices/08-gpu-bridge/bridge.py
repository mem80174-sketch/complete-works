import numpy as np, time, os, json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
os.chdir(os.path.dirname(os.path.abspath(__file__)))
aes=AESGCM(AESGCM.generate_key(128)); nonce=os.urandom(12)
R={}
x=os.urandom(1000); R['validation_roundtrip']=aes.decrypt(nonce,aes.encrypt(nonce,x,None),None)==x
rng=np.random.default_rng(0)
def tm(f,rep=5):
    best=1e9
    for _ in range(rep):
        t=time.perf_counter(); f(); best=min(best,time.perf_counter()-t)
    return best
def stage(buf):
    c=aes.encrypt(nonce,buf.tobytes(),None)
    p=bytearray(aes.decrypt(nonce,c,None))
    p[:]=bytes(len(p))
    assert not any(p[:64])
res={}
for n in (256,512,1024,2048):
    A=rng.standard_normal((n,n),dtype=np.float32); Bm=rng.standard_normal((n,n),dtype=np.float32)
    tc=tm(lambda:A@Bm)
    ts=tm(lambda:(stage(A),stage(Bm),stage(A)))
    res[f'matmul_{n}']=dict(compute_s=tc,staging_s=ts,overhead=ts/tc,native_speedup_needed=1/(1-ts/tc) if ts<tc else None)
# elementwise
v=rng.standard_normal(1<<22,dtype=np.float32)
tc=tm(lambda:v*2+1); ts=tm(lambda:(stage(v),stage(v)))
res['elementwise_16MB']=dict(compute_s=tc,staging_s=ts,overhead=ts/tc)
R['staging']=res
# TwoSum equivalence
a=rng.standard_normal(100000); b=rng.standard_normal(100000)
s=a+b; bb=s-a; err=(a-(s-bb))+(b-bb)
from fractions import Fraction
ok=all(Fraction(float(s[i]))+Fraction(float(err[i]))==Fraction(float(a[i]))+Fraction(float(b[i])) for i in range(2000))
R['twosum_exact']=ok
json.dump(R,open('results.json','w'),indent=1); print(json.dumps(R,indent=1))
