#!/usr/bin/env python3
"""Fit / integration check (project 12:10 AM: 'make sure all fits'): do the winning shapes physically fit together? Deterministic geometry.
GPU T3 1,600 mm2 and T4 3,200 mm2 square-equivalent (shapes job); tower gap 1.0 mm (A); pin D 0.2 mm at 4 D pitch (A)."""
import os,json,math
H=os.path.dirname(os.path.abspath(__file__)); OUT=os.environ.get("OUTDIR",os.path.join(H,"..","results"))
def rect(a,r): w=math.sqrt(a/r); return w,r*w
T={"rect4 121":(121,0),"hollow c20 151.2":(151.2,0.2),"hollow c30 172.9":(172.9,0.3)}
out={"towers":{}}
for gpu_mm2,lab in ((1600,"T3"),(3200,"T4")):
    side=math.sqrt(gpu_mm2); per=4*side
    for nm,(a,f) in T.items():
        w,L=rect(a,4); cw,cl=(rect(a*f,4) if f else (0,0)); first=int(per//(w+1.0))
        out["towers"][f"{lab}|{nm}"]=dict(outer_w_mm=round(w,2),outer_L_mm=round(L,1),core_w_mm=round(cw,2),core_L_mm=round(cl,1),
            first_ring_sites_pointing_at_GPU=first,ring_outer_square_mm=round(side+2*(L+1),1),
            pin_rows_across_core=(int(cw/(4*0.2)) if f else None))
out["htree_outlets"]={n:dict(power_of_2=(n&(n-1))==0,note=("equal-path H-tree fits" if (n&(n-1))==0 else "use 32 + centre-fed 4, or 3-way splits (36 = 4x9)")) for n in (24,32,36)}
json.dump(out,open(os.path.join(OUT,"fit_check.json"),"w"),indent=1); print(json.dumps(out,indent=1))
