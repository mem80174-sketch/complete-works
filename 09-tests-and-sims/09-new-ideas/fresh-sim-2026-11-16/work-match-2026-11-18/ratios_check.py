# - (organic designs, nautilus whole/split/sliced, periodic table, molecules, weights, golden ratio and pi as ratios).
# This file: the ratio tests. (A) = assumption of mine.
import json, numpy as np
from math import erfc, sqrt, log, pi, ceil
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
PHI=(1+5**0.5)/2
UI={"worst":100.0,"mid":50.0,"best":20.0}; SPREAD={"worst":20.307,"mid":8.016,"best":2.001}      # ps, from timing_check.json (total timing spread)
SPUR={"worst":0.10,"mid":0.03,"best":0.01}                                                          # (A) clock-harmonic spur amplitude relative to the signal (-20/-30/-40 dB)
N=32; WIN=0.349
out={}
# --- A. timing intervals / path spacing: assigned delays for 32 bits over a period of 64 UI
def delays(kind,P=64.0):
    P=128.0 if kind.endswith("128") else 64.0
    i=np.arange(N)
    if kind=="uniform": return i*(P/N)
    th={"golden":1/PHI,"pi":pi%1,"golden128":1/PHI,"pi128":pi%1}[kind]
    return np.sort(P*((i*th)%1.0))
sp={}
for kind in ("uniform","golden","pi","golden128","pi128"):
    d=delays(kind); PP=128.0 if kind.endswith("128") else 64.0; gaps=np.diff(np.concatenate([d,[d[0]+PP]])); sp[kind]=dict(min_gap_UI=float(gaps.min()),max_gap_UI=float(gaps.max()),gap_ratio=float(gaps.max()/gaps.min()),distinct_gap_lengths=int(len(set(np.round(gaps,9)))))
out["spacing_geometry"]=sp
out["spacing"]={}
for c in CASES:
    out["spacing"][c]={}
    for kind in ("uniform","golden","pi","golden128","pi128"):
        mg=sp[kind]["min_gap_UI"]; sig=SPREAD[c]/UI[c]                  # jitter in UI
        pcoll=2*Q((mg/2)/sig) if sig>0 else 0.0                          # two neighbouring assigned delays cross, per neighbouring pair; N pairs
        pcoll=min(1.0,pcoll*N)
        s=SPUR[c]
        spur_db=20*np.log10(1+s) if kind=="uniform" else 20*np.log10(1+s/np.sqrt(N))   # a periodic spacing stacks the clock-harmonic spur on one line; an irrational spacing spreads it over N lines
        dM=float(20*np.log10(1+s)-spur_db)
        out["spacing"][c][kind]=dict(min_gap_UI=mg,p_collision_per_word=pcoll,margin_gain_dB=dM)
# --- B. spirals for the long path of the 32-slot assignment (64 / 32 / 12.8 cm of glass) and for padding
def spiral(L_mm,growth_per_turn,r_in=0.5):
    b=np.log(growth_per_turn)/(2*pi)
    # arc length of r=a e^{b theta}: L=(sqrt(1+b^2)/b)(r_out-r_in)
    r_out=r_in+L_mm*b/np.sqrt(1+b*b)
    turns=np.log(r_out/r_in)/(2*pi*b)
    return r_out,turns,pi*r_out**2
out["spiral"]={}
for name,g in (("golden (x phi per quarter turn = x6.85 per turn)",PHI**4),("pi (x pi per turn, about a real nautilus)",pi)):
    out["spiral"][name]={}
    for L_mm in (640.0,320.0,128.0,10.0):
        r,t,a=spiral(L_mm,g); out["spiral"][name][str(L_mm)]=dict(outer_radius_mm=r,turns=t,area_mm2=a)
for L_mm in (640.0,320.0,128.0,10.0):          # comparators: tight Archimedean coil at 25 um pitch and a serpentine at 25 um pitch
    out["spiral"].setdefault("Archimedean coil, 25 um pitch",{})[str(L_mm)]=dict(area_mm2=L_mm*0.025,turns=sqrt(L_mm*0.025/pi)/0.025 if L_mm>0 else 0)
BEND_DB_TURN={"worst":0.05,"mid":0.02,"best":0.01}   # (A) bend loss per turn of a spiral with radius above 0.5 mm
out["nautilus"]={c:dict(bend_dB_per_turn=BEND_DB_TURN[c]) for c in CASES}
for c in CASES:
    Lmm={"worst":640.0,"mid":320.0,"best":128.0}[c]
    for name,g in (("golden",PHI**4),("pi",pi)):
        r,t,a=spiral(Lmm,g)
        out["nautilus"][c][name]=dict(long_path_mm=Lmm,outer_radius_mm=r,turns=t,area_mm2=a,bend_loss_dB=t*BEND_DB_TURN[c],straight_loss_dB=0.034*Lmm/10)
    pad_mm={"worst":20.0,"mid":10.0,"best":4.0}[c]
    for name,g in (("golden",PHI**4),("pi",pi)):
        r,t,a=spiral(pad_mm,g); out["nautilus"][c][name]["pad_turns"]=t; out["nautilus"][c][name]["pad_bend_dB"]=t*BEND_DB_TURN[c]
# --- C. key shapes: out-of-phase agreement of a 15-tooth ring pattern (rotating keys can mesh at the wrong turn)
m=15
def fibword(n):
    a,b="0","01"
    while len(b)<n: a,b=b,b+a
    return [int(x) for x in b[:n]]
pidig=[int(x) for x in "3141592653589793"][:m]; pi_bits=[d%2 for d in pidig]
def sidelobes(w):
    w=np.array(w); return [int((w==np.roll(w,s)).sum()) for s in range(1,m)]
rng=np.random.default_rng(7)
rand=[ [int(x) for x in rng.integers(0,2,m)] for _ in range(2000)]
mx_r=[max(sidelobes(w)) for w in rand]
out["autocorr"]=dict(m=m,fibonacci_word=dict(max_agreement=max(sidelobes(fibword(m))),pattern="".join(map(str,fibword(m)))),pi_digit_parity=dict(max_agreement=max(sidelobes(pi_bits)),pattern="".join(map(str,pi_bits))),
    random_mean_max_agreement=float(np.mean(mx_r)),random_worst_max_agreement=int(max(mx_r)),
    shifts_with_agreement_ge_m_minus_2=dict(fibonacci=sum(1 for v in sidelobes(fibword(m)) if v>=m-2),pi=sum(1 for v in sidelobes(pi_bits) if v>=m-2),random_mean=float(np.mean([sum(1 for v in sidelobes(w) if v>=m-2) for w in rand]))))
json.dump(out,open('ratios_check.json','w'),indent=1)
print(json.dumps(out["spacing_geometry"],indent=0)); 
for c in CASES: print(c,{k:(round(v['p_collision_per_word'],4),round(v['margin_gain_dB'],3)) for k,v in out["spacing"][c].items()})
for n,v in out["spiral"].items(): print(n,{k:(round(x.get('outer_radius_mm',0),1),round(x['area_mm2'],1)) for k,x in v.items()})
print(out["autocorr"])
