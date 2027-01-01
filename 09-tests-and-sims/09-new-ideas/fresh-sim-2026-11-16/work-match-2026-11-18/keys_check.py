#  (two keys into the DMZ, , teeth mesh) and  (multi key: 3 or more keys, e.g. the side, vendor side, check key).
# Each key = one tooth per ID bit (m teeth); each tooth sits in a box with its own lock code (L bits). Keys mesh when every tooth of every key fits.
# Variants: k keys, AND (all must mesh) or threshold t-of-k (majority, the check key can outvote one bad key), serial (one channel) or parallel (k channels, split loss 10log10 k).
# Assumptions (A): L=8 lock bits, lock false-reject per tooth 1e-4 / 1e-6 / 1e-8, lock opens in 1 slot per lock bit. Execution reuses the timing model of 4.3e (latch deskew) and the link margins of the digital carrier.
import json, itertools
from math import erfc, sqrt, log10, comb, log2, ceil
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
UI={"worst":100.0,"mid":50.0,"best":20.0}; HOP={"worst":0.22,"mid":0.19,"best":0.16}
M0={"worst":-1.5,"mid":4.5,"best":10.5}; PLOCK={"worst":1e-4,"mid":1e-6,"best":1e-8}
T=json.load(open('timing_check.json'))
L=8
def at_least(n,t,p_ok):
    return sum(comb(n,i)*p_ok**i*(1-p_ok)**(n-i) for i in range(t,n+1))
def mesh(k,t,layout,m,case):
    split=10*log10(k) if layout=="par" else 0.0
    M=M0[case]-split
    pbit=Q(7.0*10**(M/20))+T[case]["latch_deskew"]["p_bit_misarrive"]
    p_tooth_ok=(1-pbit)*(1-PLOCK[case])
    p_key=p_tooth_ok**m
    succ=at_least(k,t,p_key)
    # a wrong instruction accepted by read errors: t keys must each fail into the same specific wrong pattern
    p_wrong_key=(1-p_key)*2.0**(-m)
    fa=comb(k,t)*p_wrong_key**t
    guess_bits=k*m*L+m*t     # work for a guesser without the lock codes: k keys x m teeth x L lock bits, plus the pattern bits of t keys
    slots_key=m*(1+L)
    slots=slots_key*k if layout=="ser" else slots_key
    lat=(slots+1)*UI[case]/1000.0                     # ns, plus one slot for the mesh decision
    energy=slots_key*k*HOP[case]                      # pJ, every key is sent whichever layout
    return dict(success=succ,false_accept_by_errors=fa,guess_work_bits=guess_bits,latency_ns=round(lat,4),energy_pJ=round(energy,3),margin_dB=round(M,2),slots=slots)
variants=[("2 keys, both must mesh ()",2,2),("3 keys, all must mesh (the side, vendor side, check key)",3,3),("3 keys, any 2 mesh",3,2),("4 keys, all must mesh",4,4),("5 keys, any 3 mesh",5,3),("5 keys, all must mesh",5,5)]
out={}
for need in (300,2000,20000):
    m=ceil(log2(need)); out[need]={}
    for name,k,t in variants:
        out[need][name]={}
        for layout in ("ser","par"):
            out[need][name][layout]={c:mesh(k,t,layout,m,c) for c in CASES}
json.dump(out,open('keys_check.json','w'),indent=1)
for need in (20000,):
    for name,k,t in variants:
        for layout in ("ser","par"):
            r=out[need][name][layout]
            print(need,name,layout,[f"{r[c]['success']*100:.3f}%" for c in CASES],[f"{r[c]['latency_ns']}" for c in CASES],[f"{r[c]['guess_work_bits']}" for c in CASES][:1],[f"{r[c]['false_accept_by_errors']:.0e}" for c in CASES],[f"{r[c]['energy_pJ']}" for c in CASES])
