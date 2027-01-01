""" (Item 2, 4th card): vendor load/store -> the memory plus a direct cloud server, then add/subtract/multiply/divide or conversion to the codes.
Uses the real swstack code (codes, rounding, overflow, shadows.SealedLink). Stand-ins (A): flip rates, access times, loss rates, uptimes."""
import sys, random, json, time, math
sys.path.insert(0,'/workspace/legal/10-software-code')
import numpy as np
from fractions import Fraction
from swstack.translator.codes import CodeBook
from swstack.translator import rounding as R
from swstack.translator.shadows import SealedLink, LinkDenied
C=['worst','mid','best']
FLIP={'worst':3e-3,'mid':3e-4,'best':3e-5}              # (A) per-slot flip chance on the local path (same as the pipeline model)
LOCAL_NS={'worst':20.0,'mid':5.0,'best':1.0}            # (A) local memory access
CLOUD_NS={'worst':50e6,'mid':10e6,'best':1e6}           # (A) cloud round trip: 50 ms / 10 ms / 1 ms
SLOT_NS={'worst':0.10,'mid':0.05,'best':0.02}           # (A) time per code slot
LOSS_LOCAL={'worst':1e-4,'mid':1e-6,'best':1e-8}        # (A) chance a stored word is lost locally
LOSS_CLOUD={'worst':1e-3,'mid':1e-5,'best':1e-7}        # (A) chance the cloud copy is lost/unreachable when needed
TAP=7.8e-6
rng=random.Random(58); N=4000
out={}
# ---- (1) conversion of stored words into the codes: round trip with noise, domino-style end check, 2 retries
def run_code(code,case):
    bk=CodeBook(code,256); wrong=0; fails=0; slots_tot=0
    for _ in range(N):
        w=[rng.randrange(1,257) for _ in range(4)]            # a 32-bit word as 4 bytes (index 1..256)
        ok=False
        for attempt in range(3):
            dec=[]; good=True
            for b in w:
                sl=list(bk.slots(b)); slots_tot+=len(sl)
                noisy=[ (s if rng.random>FLIP[case] else None) for s in sl]
                if any(x is None for x in noisy):                # damaged slot is caught by the check (single-slot damage caught 100%, the domino/mahjong tests)
                    good=False; break
                dec.append(bk.from_slots(noisy))
            if good and dec==w: ok=True; break
        if not ok: fails+=1
    return dict(round_trip_exact_pct=100*(1-fails/N),gave_up_pct=100*fails/N,mean_slots_per_word=slots_tot/N/ (1+0))
out['codes']={}
for code in ('binary','oddeven','braille','alphabet','roman','prime'):
    try:
        out['codes'][code]={c:run_code(code,c) for c in C}
    except Exception as e:
        out['codes'][code]={'error':str(e)[:100]}
# multi-number: several small numbers in one word as prime powers (Goedel numbering) -- my reading of 'multiple numbers'
P=[2,3,5,7]
def pack(v): return math.prod(p**x for p,x in zip(P,v))
def unpack(n):
    v=[]
    for p in P:
        k=0
        while n%p==0: n//=p; k+=1
        v.append(k)
    return v if n==1 else None
ok=0
for _ in range(N):
    v=[rng.randrange(0,16) for _ in P]; ok+= unpack(pack(v))==v
out['multi_number']={'values_per_word':4,'range_each':16,'round_trip_exact_pct':100*ok/N,'max_packed_bits':max(pack([15]*4).bit_length,0)}
# ---- (2) arithmetic after load: add, subtract, multiply, divide with  rule vs vendor float32
f32=np.float32
def rf:
    return f32(rng.uniform(-1e6,1e6)*10**rng.uniform(-6,3))
res={}
for name in ('add','subtract','multiply','divide'):
    match=exact=0
    for _ in range(N):
        a,b=rf,rf
        if name=='add': t=R.add_totaled(a,b); v=f32(a+b)
        elif name=='subtract': t=R.add_totaled(a,f32(-b)); v=f32(a-b)
        elif name=='multiply': t=R.mul_totaled(a,b); v=f32(a*b)
        else:
            t=R.divide_totaled(a,b); v=f32(a/b)
        if t.vendor==v or (np.isnan(t.vendor) and np.isnan(v)): match+=1
        ex={'add':Fraction(float(a))+Fraction(float(b)),'subtract':Fraction(float(a))-Fraction(float(b)),'multiply':Fraction(float(a))*Fraction(float(b)),'divide':Fraction(float(a))/Fraction(float(b))}[name]
        exact+= t.exact==ex
    res[name]=dict(vendor_bit_match_pct=100*match/N,his_exact_rebuild_pct=100*exact/N)
out['arith']=res
# ---- (3) memory paths: latency, availability, exposure
link=SealedLink; sealed_ok=0
for _ in range(2000):
    d=bytes(rng.randrange(256) for _ in range(4)); blob=link.seal(d); sealed_ok+= link.open_(blob)==d
bad=0
for _ in range(500):
    d=bytes(rng.randrange(256) for _ in range(4)); blob=bytearray(link.seal(d)); blob[rng.randrange(len(blob))]^=1
    try: link.open_(bytes(blob)); bad+=1
    except LinkDenied: pass
out['sealed_cloud_link']={'round_trip_exact_pct':100*sealed_ok/2000,'damaged_blob_accepted_pct':100*bad/500}
paths={}
for c in C:
    pl,pc=LOSS_LOCAL[c],LOSS_CLOUD[c]; L,Cl=LOCAL_NS[c],CLOUD_NS[c]
    paths[c]={
     'local only (the memory)':dict(load_ns=L,store_ns=L,survive=1-pl,plaintext_exposure=0.0,tap=0.0,cloud_holds_data=False),
     'cloud only (direct, sealed)':dict(load_ns=Cl+L,store_ns=Cl+L,survive=1-pc,plaintext_exposure=0.0,tap=TAP,cloud_holds_data=True),
     'store both (local now, cloud in background), load local, cloud as fallback':dict(load_ns=L*(1-pl)+(Cl+L)*pl,store_ns=L,survive=1-pl*pc,plaintext_exposure=0.0,tap=TAP,cloud_holds_data=True),
     'store both (wait for cloud), load cloud (control)':dict(load_ns=Cl+L,store_ns=Cl+L,survive=1-pl*pc,plaintext_exposure=0.0,tap=TAP,cloud_holds_data=True),
     'cloud direct, open link (control, breaks /)':dict(load_ns=Cl+L,store_ns=Cl+L,survive=1-pc,plaintext_exposure=1.0,tap=1.0,cloud_holds_data=True)}
out['paths']=paths
json.dump(out,open('mem_check.json','w'),indent=1)
print(json.dumps(out['codes'],indent=0)[:1500]); print(out['multi_number'],out['arith'],out['sealed_cloud_link'])
for c in C:
    for k,v in paths[c].items: print(c,k[:60],'load',v['load_ns'],'store',v['store_ns'],'survive',v['survive'],'tap',v['tap'])
