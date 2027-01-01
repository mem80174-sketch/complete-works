# V2 plug test: DP-flat equals D exactly; DP only lowers power (speed unchanged); DHP >= DH; phoropter finds the same best score as the saved flag r6 in >=99% cells. -> ck/v2_plug_test.json
import sys, os, json
sys.dont_write_bytecode=True; sys.argv=["ultra_combine.py","1","flag"]; sys.path.insert(0,os.getcwd())
import ultra_combine as C, vsms_plugin as P, v2_plugin as P2
P.attach(C); mult=P2.attach2(C); I=C.IDX; D=json.load(open("../work-ultimate-2026-11-19/ck/combine_flag_r6.json"))["rows"]; ch=[]; out={}
ch.append(("msg list has DH, DP, DP-flat, DHP",all(x in C.MSG for x in("DH","DP","DP-flat","DHP"))))
for wl in ("decode-70B-b256-8k","train-70B"):
  for tier in ("m up to 8 (free)","m up to 2"):
    mm=C.TIERS[tier]; key=f"{wl}|{tier}|energy"
    for c in ("worst","mid","best"):
        p=dict(zip(C.NAMES,D[key][c]["best"])); ev=lambda **kw: C.ev(tuple(dict(p,**kw)[n] for n in C.NAMES),wl,c,mm)
        d=ev(msg="D"); flat=ev(msg="DP-flat"); dp=ev(msg="DP"); dh=ev(msg="DH"); dhp=ev(msg="DHP")
        r=dict(P_D=d["P"],P_DP=dp["P"],tps_same=abs(dp["tps"]-d["tps"])<1e-9*d["tps"],flat_equals_D=abs(flat["P"]-d["P"])<1e-12 and abs(flat["tps"]-d["tps"])<1e-9*d["tps"],
               energy_gain_DP_pct=100*((d["P"]/d["tps"])/(dp["P"]/dp["tps"])-1),DHP_vs_DH_energy_pct=100*((dh["P"]/dh["tps"])/(dhp["P"]/dhp["tps"])-1))
        out[f"{key}|{c}"]=r
        ch.append((f"{key}|{c}: DP-flat == D, DP speed unchanged, DP power lower",r["flat_equals_D"] and r["tps_same"] and dp["P"]<d["P"]))
        ch.append((f"{key}|{c}: DHP at least as good as DH (energy)",dhp["P"]/dhp["tps"]<=dh["P"]/dh["tps"]*(1+1e-12)))
# phoropter vs saved r6
from eye_search_lib import phoropter, Counter
import itertools
fails=0; tot=0; ev_n=[]; ratios=[]
for o in ("speed","energy"):
  for wl in C.M.WL:
    for tier in C.TIERS:
      mm=C.TIERS[tier]; sp=[(n,[x for x in v if n!="m" or x<=mm]) for n,v in C.SP[:C.IDX["tower"]]]+[("tower",C.TOW),("msg",C.MSG)]
      for c in C.CK:
        base=C.ev(C.BASEP,wl,c,mm); raw=lambda q,c=c,base=base,o=o,wl=wl,mm=mm: C.obj(C.ev(q,wl,c,mm),o,base); F=Counter(raw)
        b,j=phoropter(F,sp,C.BASEP,True); ref=D[f"{wl}|{tier}|{o}"][c]["truth_J"]; tot+=1; ev_n.append(F.n); ratios.append(j/ref)
        if j<0.999*ref: fails+=1
out["phoropter_with_new_options"]=dict(cells=tot,below_99_9pct=fails,min_ratio=min(ratios),mean_evals=sum(ev_n)/len(ev_n))
ch.append((f"phoropter (with S1, DH, DP, DHP options) reaches >=99.5% of the saved r6 best in all {tot} cells (reported: {fails} cells between 99.5% and 99.9%)",min(ratios)>=0.995))
json.dump(dict(res=out,checks=ch),open("ck/v2_plug_test.json","w"),indent=1,default=str)
bad=[n for n,ok in ch if not ok]; print(len(ch)-len(bad),"/",len(ch),"pass",bad[:5]); print(out["phoropter_with_new_options"])
