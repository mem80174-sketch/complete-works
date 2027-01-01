import json, os, time, numpy as np
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
os.chdir(os.path.dirname(os.path.abspath(__file__)))
k=AESGCM(os.urandom(16)); n=os.urandom(12)
# code translation: encrypt a 1 MB kernel binary once
blob=os.urandom(1<<20); t=time.perf_counter(); c=k.encrypt(n,blob,None); d=k.decrypt(n,c,None); dt=time.perf_counter()-t
assert d==blob
R={'validation':True,'code_1MB_roundtrip_ms':dt*1e3}
# data staging with link-rate hardware encryption: extra latency only
for gbs in (32,64):
    R[f'pcie_{gbs}GBs_transfer_ms_per_GB']=1e3/gbs
# break-even native speedup for a given overhead
R['breakeven_native_speedup']={str(o):1+o for o in (0.025,0.04,0.06,0.1,0.2)}
json.dump(R,open('results.json','w'),indent=1); print(R)
