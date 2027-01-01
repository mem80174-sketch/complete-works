import sys, itertools, json
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race2-2026-11-19")
import models2 as M
src=open("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race2-2026-11-19/models2.py").read()
sp=M.ITEMS["PPA-4"]["space"]; pts=list(itertools.product(*[v for _,v in sp]))
def run(w,thr):
    s=src.split("def p4_core")[1].split("def p4_diag")[0]
    s="def p4_core"+s
    s=s.replace("0.35 *",f"{w} *").replace("lift >= 70",f"lift >= {thr}")
    ns=dict(M.__dict__); exec(s,ns); f=ns["p4_J"]; res={}
    for case in ("worst","middle","best"):
        rows=sorted(((f(p,case),p) for p in pts),reverse=True); res[case]=rows[:3]
    return res
out={}
for w in (0.0,0.15,0.35,0.7,1.0):
    r=run(w,70); out[f"w{w}"]={c:[(round(a,4),b) for a,b in v[:1]] for c,v in r.items()}
for thr in (70,86,95):
    r=run(0.35,thr); out[f"thr{thr}"]={c:[(round(a,4),b) for a,b in v[:1]] for c,v in r.items()}
for k,v in out.items(): print(k,v)
# baseline for context
print("base", {c:round(M.ITEMS['PPA-4']['J'](M.ITEMS['PPA-4']['base'],c),4) for c in ('worst','middle','best')})
