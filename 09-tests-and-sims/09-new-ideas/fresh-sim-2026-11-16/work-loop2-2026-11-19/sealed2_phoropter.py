# cheap sealed check: phoropter (pairs) search in the SEALED option space (optional towers, [REDACTED media A] pastes, Cu-diamond base + all new plug-ins) vs the flagship r7 best. NOT an exhaustive sealed combine. -> ck/sealed2_phoropter.json
import sys, os, json
sys.dont_write_bytecode=True; sys.argv=["ultra_loop2.py","7","sealed2"]; sys.path.insert(0,os.getcwd)
import ultra_loop2 as C
from eye_search_lib import phoropter, Counter
D=json.load(open("ck/combine_f1_r7.json"))["rows"]; out={}; gains=[]
for k,r in D.items:
    wl,tier,o=k.split("|"); mm=C.TIERS[tier]; sp=[(n,[x for x in v if n!="m" or x<=mm]) for n,v in C.SP]
    for c,v in r.items:
        base=C.ev(C.BASEP,wl,c,mm); F=Counter(lambda q,c=c,base=base,o=o,wl=wl,mm=mm: C.obj(C.ev(q,wl,c,mm),o,base))
        start=C.BASEP; b,j=phoropter(F,sp,start,True)
        # also start from the flagship best (valid in the sealed space)
        fb=tuple(v["best"]); j0=F(fb); b2,j2=phoropter(F,sp,fb,True)
        top=max(j,j2,j0); g=top/v["truth_J"]-1; gains.append((g,k,c)); out[f"{k}|{c}"]=dict(flag_J=v["truth_J"],sealed_J=top,gain=g,pick=[str(x) for x in (b2 if j2>=j else b)])
json.dump(out,open("ck/sealed2_phoropter.json","w"),indent=1)
gains.sort(reverse=True); print("cells with sealed ahead by >0.5%:",sum(1 for g,_,_ in gains if g>0.005),"of",len(gains),"max %.2f%%"%(100*gains[0][0]),gains[:4])
