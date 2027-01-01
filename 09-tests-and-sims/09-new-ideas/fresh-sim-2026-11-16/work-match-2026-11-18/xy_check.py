# : "". Keys with two axes: an X-axis row of teeth and a Y-axis column of teeth; the keys mesh on both axes.
# Variants: XY split (the ID bits are split across the two axes; axes run at the same time = 2 channels, 3 dB split loss, half the slots),
#           XY full, both axes must mesh (each axis carries the whole ID: twice the teeth, AND),
#           XY full, either axis may mesh (an axis can cover for a bad one; weaker against forgery).
# Combined with every k-key rule and layout of keys_check.py; all assumptions (A) as in keys_check.py.
import json
from math import erfc, sqrt, log10, comb, ceil, log2
def Q(x): return 0.5*erfc(x/sqrt(2))
CASES=("worst","mid","best")
UI={"worst":100.0,"mid":50.0,"best":20.0}; HOP={"worst":0.22,"mid":0.19,"best":0.16}
M0={"worst":-1.5,"mid":4.5,"best":10.5}; PLOCK={"worst":1e-4,"mid":1e-6,"best":1e-8}
T=json.load(open('timing_check.json')); L=8
def at_least(n,t,p): return sum(comb(n,i)*p**i*(1-p)**(n-i) for i in range(t,n+1))
def mesh(k,t,layout,m,case,axmode):
    ch_keys=k if layout=="par" else 1
    ch_axes=1 if axmode=="1D" else 2
    split=10*log10(ch_keys*ch_axes); M=M0[case]-split
    pbit=Q(7.0*10**(M/20))+T[case]["latch_deskew"]["p_bit_misarrive"]
    pt=(1-pbit)*(1-PLOCK[case])
    if axmode=="1D": mx=m; p_key=pt**m; teeth=m; p_wrong=(1-p_key)*2.0**(-m); guess=k*m*L+m*t; slots_key=m*(1+L)
    elif axmode=="XY split":
        mx=ceil(m/2); p_key=pt**m; teeth=m; p_wrong=(1-p_key)*2.0**(-m); guess=k*m*L+m*t; slots_key=mx*(1+L)
    elif axmode=="XY full, both axes must mesh":
        p_key=pt**(2*m); teeth=2*m; p_wrong=(1-p_key)*2.0**(-2*m); guess=k*2*m*L+2*m*t; slots_key=m*(1+L)
    elif axmode=="XY full, either axis may mesh":
        p_ax=pt**m; p_key=1-(1-p_ax)**2; teeth=2*m; p_wrong=2*(1-p_ax)*2.0**(-m); guess=k*m*L+m*t; slots_key=m*(1+L)
    succ=at_least(k,t,p_key); fa=comb(k,t)*p_wrong**t
    slots=slots_key*k if layout=="ser" else slots_key
    lat=(slots+1)*UI[case]/1000.0
    energy=teeth*(1+L)*k*HOP[case]
    return dict(success=succ,false_accept_by_errors=fa,guess_work_bits=guess,latency_ns=round(lat,4),energy_pJ=round(energy,3),margin_dB=round(M,2),slots=slots)
variants=[("2 keys, both must mesh ()",2,2),("3 keys, all must mesh (the side, vendor side, check key)",3,3),("3 keys, any 2 mesh",3,2),("4 keys, all must mesh",4,4),("5 keys, any 3 mesh",5,3),("5 keys, all must mesh",5,5)]
AX=["XY split","XY full, both axes must mesh","XY full, either axis may mesh"]
out={}
for need in (300,2000,20000):
    m=ceil(log2(need)); out[str(need)]={}
    for ax in AX:
        for name,k,t in variants:
            out[str(need)][f"{ax} | {name}"]={lay:{c:mesh(k,t,lay,m,c,ax) for c in CASES} for lay in ("ser","par")}
json.dump(out,open('keys_xy.json','w'),indent=1)
for ax in AX+["1D"]:
    for name,k,t in variants:
        for lay in ("ser","par"):
            r={c:mesh(k,t,lay,15,c,ax) for c in CASES}
            print(f"{ax[:28]:28} {name[:30]:30} {lay} "+" / ".join(f"{r[c]['success']*100:.3f}" for c in CASES)+" | fa "+" / ".join(f"{r[c]['false_accept_by_errors']:.0e}" for c in CASES)+f" | guess {r['worst']['guess_work_bits']} | lat "+" / ".join(str(r[c]['latency_ns']) for c in CASES)+" | E "+str(r['worst']['energy_pJ']))

# ---- - key families (organic / periodic table / molecule / weights / golden ratio / pi): tooth alphabets
def mesh_alpha(k,t,layout,need,case,A,s,axes=1,acc=None):
    acc=acc or A
    m=max(1,ceil(log(need)/log(A)))
    ch=(k if layout=="par" else 1)*axes; M=M0[case]-10*log10(ch)
    pbit=Q(7.0*10**(M/20))+T[case]["latch_deskew"]["p_bit_misarrive"]
    pt=((1-pbit)**s)*(1-PLOCK[case]); p_key=pt**m
    succ=at_least(k,t,p_key); p_wrong=(1-p_key)*float(acc)**(-m); fa=comb(k,t)*p_wrong**t
    slots_key=m*((s if axes==1 else ceil(s/2))+L); slots=slots_key*k if layout=="ser" else slots_key
    return dict(success=succ,false_accept_by_errors=fa,guess_work_bits=int(k*m*L+m*t*log2(acc)),latency_ns=round((slots+1)*UI[case]/1000.0,4),energy_pJ=round(m*(s+L)*k*HOP[case],3),margin_dB=round(M,2),slots=slots)
from math import log
FAM=[("Puzzle-piece key (2-D pieces join only by matching edge shapes; the whole picture checks)",256,8,2,16),("Puzzle-piece key, jigsaw (pieces join on four edges, whole picture checks)",256,8,2,256),("Chess piece-on-square key (file and rank axes)",768,10,2,768),("Checkers key (32 dark squares x piece)",128,7,1,128),("Go point key (19x19, x and y axes)",361,9,2,361),("Mahjong tile key (34 tile kinds)",34,6,1,34),("Domino end-match key (a tile fits if its end matches)",28,5,2,7),("Connect-4 stacking key (column order, gravity)",7,3,1,7),("Maze key (turns at 4-way junctions, wrong turn is a dead end)",4,2,1,4),("Dos pair-sum key (number pair adds to centre card, colour bonus)",400,10,1,66),("Weight key (base-16 mass digits)",16,4,1,None),("Periodic-table grid key (group x period on two axes)",118,8,2,None),("Molecule shape key (element x geometry x bond order)",118*11*3,12,1,None),
     ("Golden-ratio shape key (Fibonacci-word teeth)",2,1,1,None),("Pi-digit key (pi-digit teeth)",2,1,1,None)]
for need in (300,2000,20000):
    for fam,A,s,ax,acc in FAM:
        for name,k,t in variants:
            out[str(need)][f"{fam} | {name}"]={lay:{c:mesh_alpha(k,t,lay,need,c,A,s,ax,acc) for c in CASES} for lay in ("ser","par")}
json.dump(out,open('keys_xy.json','w'),indent=1)
for fam,A,s,ax,acc in FAM:
    r=mesh_alpha(3,2,"ser",20000,"worst",A,s,ax,acc); r2=mesh_alpha(3,2,"ser",20000,"best",A,s,ax,acc); print(fam,'3 any 2 ser worst',round(r['success']*100,4),r['guess_work_bits'],r['latency_ns'],r['energy_pJ'],'best fa',f"{r2['false_accept_by_errors']:.1e}")
