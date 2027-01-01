# : ""
# One-way relay: vendor (CUDA) -> DMZ wipe to placeholder bits -> the side takes over the placeholder (erasing the previous CUDA as it does) -> continue to the app.
# All numbers (A) are my assumptions. Word = 32 bits. Compared with and without the DMZ ().
import json
from math import erfc, sqrt, comb
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best"); BITS=32
T=json.load(open('timing_check.json'))
tw_ns={"worst":5.0,"mid":1.0,"best":0.1}           # (A) wipe of one word to placeholder bits
tt_ns={"worst":2.0,"mid":0.5,"best":0.05}          # (A) the side's takeover write of the placeholder ("nanoseconds or less, much less")
te_ns={"worst":2.0,"mid":0.5,"best":0.05}          # (A) separate erase of the previous CUDA copy
dwell={"worst":10.0,"mid":2.0,"best":0.2}          # (A) how long the placeholder is held before it is released
pres={"worst":1e-3,"mid":1e-6,"best":1e-9}         # (A) chance one bit survives one erase pass
pcc ={"worst":5e-4,"mid":5e-7,"best":5e-10}        # (A) per-bit disturbance when erase and write run at the same time on neighbouring cells
jit ={"worst":50.0,"mid":10.0,"best":2.0}          # (A) start jitter of the takeover, ps
e_pJ={"worst":0.5,"mid":0.2,"best":0.05}           # (A) energy per bit per erase or write
ADD=0.5                                            # (A) share of residual bits that corrupt a new write (light is additive; 0 for a hard-set medium)
def sync_fail(c):
    slack=(dwell[c]-tt_ns[c])*1000.0/2; sig=sqrt(T[c]['sigma_total_ps']**2+jit[c]**2)
    return 2*Q(slack/sig)
def mode(c,name):
    w,t,e=tw_ns[c],tt_ns[c],te_ns[c]; p=pres[c]; cc=pcc[c]
    if name=="two-way volleys as before (no relay)": return dict(lat=0.0,match=1.0,res_bits=BITS*1.0,window=1e9,energy=0.0,one_way=False,dmz=True)
    if name=="direct pass-through, nothing erased (no DMZ)": return dict(lat=0.0,match=1.0,res_bits=float(BITS),window=1e9,energy=0.0,one_way=True,dmz=False)
    if name=="direct, takeover erases the CUDA as it writes (no DMZ, no placeholder)":
        m=(1-ADD*cc*10)**BITS                          # old data is fully present while it is erased and rewritten: ten times the neighbour disturbance
        return dict(lat=t,match=m,res_bits=BITS*p,window=t,energy=BITS*e_pJ[c]*2,one_way=True,dmz=False)
    if name=="DMZ wipe to placeholder, then the takeover, then separate erase":
        m=(1-ADD*p)**BITS*(1-sync_fail(c))
        return dict(lat=w+t+e,match=m,res_bits=BITS*p*p,window=w,energy=BITS*e_pJ[c]*3,one_way=True,dmz=True)
    if name=="DMZ wipe to placeholder, the takeover erases the CUDA while taking over ()":
        m=(1-ADD*p)**BITS*(1-cc)**BITS*(1-sync_fail(c))
        return dict(lat=w+max(t,e),match=m,res_bits=BITS*p*p,window=w,energy=BITS*e_pJ[c]*3,one_way=True,dmz=True)
    if name=="DMZ wipe to placeholder only, no takeover erase":
        m=(1-ADD*p)**BITS*(1-sync_fail(c))
        return dict(lat=w+t,match=m,res_bits=BITS*p,window=w,energy=BITS*e_pJ[c]*2,one_way=True,dmz=True)
    if name=="DMZ wipe twice, then takeover erasing while taking over (control, mine)":
        m=(1-ADD*p*p)**BITS*(1-cc)**BITS*(1-sync_fail(c))
        return dict(lat=2*w+max(t,e),match=m,res_bits=BITS*p**3,window=2*w,energy=BITS*e_pJ[c]*4,one_way=True,dmz=True)
    if name=="DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends)":
        race=0.05*(1-sync_fail(c))                     # (A) 5 percent of bits are still unwiped when the takeover write lands
        m=(1-ADD*race)**BITS*(1-cc)**BITS*(1-sync_fail(c))
        return dict(lat=max(w,t),match=m,res_bits=BITS*race*p,window=max(w,t),energy=BITS*e_pJ[c]*3,one_way=True,dmz=True)
NAMES=["two-way volleys as before (no relay)","direct pass-through, nothing erased (no DMZ)","direct, takeover erases the CUDA as it writes (no DMZ, no placeholder)","DMZ wipe to placeholder, then the takeover, then separate erase","DMZ wipe to placeholder, the takeover erases the CUDA while taking over ()","DMZ wipe to placeholder only, no takeover erase","DMZ wipe twice, then takeover erasing while taking over (control, mine)","DMZ wipe and takeover overlapped fully (takeover starts before the wipe ends)"]
out={"names":NAMES}
for c in CASES:
    out[c]={}
    for n in NAMES:
        d=mode(c,n); d['p_any_residue']=1-(1-(d['res_bits']/BITS))**BITS if d['res_bits']<BITS else 1.0; d['sync_fail']=sync_fail(c) if d['dmz'] and 'twice' not in n or False else 0.0
        out[c][n]=d
json.dump(out,open('relay_check.json','w'),indent=1)
for c in CASES:
    print(c)
    for n in NAMES:
        d=out[c][n]; print(f"  {n[:70]:70s} lat {d['lat']:7.3f} match {d['match']:.9f} resid bits/word {d['res_bits']:.3e} anyres {d['p_any_residue']:.3e} window {d['window']:.3g}")
