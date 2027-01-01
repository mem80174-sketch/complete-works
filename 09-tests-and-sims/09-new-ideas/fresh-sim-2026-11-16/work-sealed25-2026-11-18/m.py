import sys, itertools
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race2-2026-11-19")
import models2 as M
for iid in ("M3-cover","M4-surface","M7-superconductor-link"):
    it=M.ITEMS[iid]; sp=it["space"]; names=[n for n,_ in sp]
    for case in ("worst","middle","best"):
        rows=[]
        for p in itertools.product(*[v for _,v in sp]):
            v=it["J"](p,case)
            if v>0:
                ad=any(getattr(M,'MAT',{}).get(x,{}).get('added') for x in p if isinstance(x,str))
                rows.append((v,p,ad))
        rows.sort(reverse=True); top=[]; seen=set
        for v,p,ad in rows:
            if ad: continue
            if p[0] in seen: continue
            seen.add(p[0]); top.append((round(v,2),p))
            if len(top)==3: break
        print(iid,case,"the-ONLY",top, "base",round(it["J"](it["base"],case),2))
