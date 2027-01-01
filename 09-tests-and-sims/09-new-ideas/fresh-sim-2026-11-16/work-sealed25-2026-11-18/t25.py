import sys, os, itertools, json, re, math
B="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/"
sys.path.insert(0,B+"work-race-g1-2026-11-19"); sys.path.insert(0,"/workspace/legal/10-software-code")
out={}
# --- film (S4-4): the-tagged materials only
import diamond_lanes as DL
sp,J,start,pairs,kinds=DL.film_spec
the=[n for n,(k,t) in DL.KF.items if t=="the"]
for case in ("worst","mid","best"):
    f=J(case); rows=[]
    for n1 in the:
        for n2 in ["-"]+the:
            for pil in sp[2][1]:
                for w in sp[3][1]:
                    v=f((n1,n2,pil,w))
                    if v>0: rows.append((v,n1,n2,pil,w))
    rows.sort(reverse=True); seen=[];top=[]
    for r in rows:
        key=(r[1],r[2])
        if key not in seen: seen.append(key); top.append(r)
        if len(top)==3: break
    out["film|"+case]=top
    bl=f(("diamond-like film","-",0.1,0.5)); out["film_base|"+case]=bl
# --- cold stage: with/without wires (light-fed)
import coldstage_race as C
src=open(B+"work-race-g1-2026-11-19/coldstage_race.py").read
mod=type(sys)("c2"); 
src2=src.replace('wire = 1.0e-9 * N * c["leak"]','wire = 0.0')
src2=src2.split('if __name__')[0]
exec(compile(src2,"c2","exec"),mod.__dict__)
for tag,M in (("wired",C),("lightfed",mod)):
    for case in ("worst","mid","best"):
        rows=[]
        for p in itertools.product(*[v for _,v in C.SB]):
            rows.append((M.model(p,case),p))
        rows.sort(reverse=True); out[f"cold|{tag}|{case}"]=rows[:3]
        out[f"cold_base|{tag}|{case}"]=M.model((5,"stainless tube",0,0,1),case)
json.dump(out,open("t25.json","w"),indent=1,default=str)
for k,v in out.items: print(k,v)
