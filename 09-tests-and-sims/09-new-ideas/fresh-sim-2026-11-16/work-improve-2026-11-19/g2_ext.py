# Improvements check 1: group-2 (M1-M7, PPA-1..6) knobs that sit at the edge of their tested range: one or two steps beyond the edge (sizing of the knobs),
# BAs now allowed (19 Nov), plus the M6 buildable-plate workaround. Lane A (Syldrun) from the saved best + exhaustive scan of the extended space. Writes ck/g2_ext.json (nuclear to ck/nuc_ext.json, separate).
import os, sys, json, itertools, math
os.environ.update(HISONLY="1", HIS_EXCLUDE="diamond", HIS_INCLUDE="naion,cfrp,radfilm,aerographite,[REDACTED media B],sc7,fesc,sall,cudia,bas", OMP_NUM_THREADS="1")
G1="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race-g1-2026-11-19"; sys.path.insert(0,G1); sys.path.insert(0,os.path.abspath(G1+"/../work-race2-2026-11-19"))
_cwd=os.getcwd; os.chdir(G1); import models2, nuc2; from lane_util import lane_A; os.chdir(_cwd)
SAVED=json.load(open("../work-final-2026-11-19/ck/g2_hisonly_main.json"))["rows"]
EXT={"M1-coolant":{"dT":[25,30],"v":[4.0]},"M2-heatstore":{"dT":[50,60],"hrs":[12]},"M3-cover":{"t":[300,400]},"M4-surface":{"TC":[75,80]},
     "M6-baseplate":{"t":[4]},"M7-superconductor-link":{"margin":[0.9]},"PPA-1":{"kwh":[800,900],"t":[250,300]},"PPA-2":{"t":[400,500]},
     "PPA-3":{"tf":[1.5],"comp":[0.6]},"PPA-4":{"supply":[60,65],"lift":[60],"approach":[3],"battery":[1]},"PPA-5":{"wkg":[140,160]},"PPA-6":{"mold_reuse":[400,500],"pads":[3]}}
NEXT={"N1-extraction-cooling":{"MWt":[25,30],"T_extract":[70,170]},"N2-ice-store":{"hours":[10,12],"dT_sensible":[15]}}   # N3 conservatism not extended (safety margin)
def run(ITS,EX,tag):
    out={}
    for iid,it in ITS.items:
        if iid not in EX: continue
        sp=[(n,list(v)+[x for x in EX[iid].get(n,[]) if x not in v]) for n,v in it["space"]]
        for case in ("worst","middle","best"):
            sv=SAVED[f"{tag}|{iid}|{case}"]; J0=float(sv["truth"]) if not isinstance(sv["truth"],dict) else float(sv["truth"]["J"])
            def f(p,c=case):
                try: j=it["J"](p,c); return float(j) if j is not None and math.isfinite(j) else -1e18
                except Exception: return -1e18
            start=tuple(next(x for x in v if str(x)==s) for (n,v),s in zip(it["space"],sv["A_best"]))
            bA,jA,_,_,_=lane_A(sp,f,start,it["pairs"],{})
            size=math.prod(len(v) for _,v in sp); bE,jE=None,-1e18
            if size<=200000:
                for p in itertools.product(*[v for _,v in sp]):
                    j=f(p)
                    if j>jE: bE,jE=p,j
            drivers=[(n,x) for (n,v),x in zip(sp,bE or bA) if x in EX[iid].get(n,[])]
            out[f"{iid}|{case}"]=dict(J_saved=J0,J_ext=max(jA,jE),gain=max(jA,jE)/J0-1 if J0>0 else None,A_J=jA,exh_J=jE,best=[str(x) for x in (bE or bA)],saved=sv["A_best"],drivers=[(n,str(x)) for n,x in drivers],size=size)
        print(tag,iid,{c:round(100*out[f"{iid}|{c}"]["gain"],2) for c in ("worst","middle","best")},out[f"{iid}|middle"]["drivers"],flush=True)
    return out
R=run(models2.ITEMS,EXT,"g2")
# M6 buildable workaround: Cu-diamond capped at 3 mm and 4 mm (5 mm not confirmed by any maker), and plain copper / silver at 5 mm
it=models2.ITEMS["M6-baseplate"]; W6={}
for case in ("worst","middle","best"):
    J5=it["J"](("cudia",5),case); W6[case]={f"{m} {t} mm":(it["J"]((m,t),case)/J5-1) for m in ("cudia","cu","ag","al") for t in (2,3,4,5) if not (m=="cudia" and t==5)}
R["M6-workaround"]=W6; print("M6",{c:{k:round(100*v,1) for k,v in d.items if k.startswith("cudia") or "5" in k} for c,d in W6.items})
json.dump(R,open("ck/g2_ext.json","w"),indent=1,default=str)
N=run(nuc2.NITEMS,NEXT,"nuc"); json.dump(N,open("ck/nuc_ext.json","w"),indent=1,default=str)
