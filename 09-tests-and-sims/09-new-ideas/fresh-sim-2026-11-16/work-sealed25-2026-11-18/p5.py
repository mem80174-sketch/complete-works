import sys, itertools
sys.path.insert(0,"/workspace/legal/09-new-ideas/fresh-sim-2026-11-16/work-race2-2026-11-19")
import models2 as M
sp=M.ITEMS["PPA-5"]["space"]; pts=[p for p in itertools.product(*[v for _,v in sp]) if p[1] in ("whitepaint","basaltdust","osr","goldfoil","blackpaint","polal","vo2") ]
his_surf=set(M.MAT.keys())
def J(p,case,okf):
    r=M.p5_core(*p,case)
    if r["net"]<=0 or r["mass"]>1e8: return 0.0
    return 1000*M.CASE[case]["load"]/r["mass"]*okf(p[0])
for name,okf in (("cap70 (current: <=70 full, 75 at 0.6)",lambda T:1.0 if T<=70 else (0.0 if T>85 else 0.6)),
                 ("cap 85 no penalty",lambda T:1.0 if T<=85 else 0.0),
                 ("cap 65 hard",lambda T:1.0 if T<=65 else 0.0),("cap 55 hard",lambda T:1.0 if T<=55 else 0.0)):
    for case in ("worst","middle","best"):
        rows=sorted(((J(p,case,okf),p) for p in itertools.product(*[v for _,v in sp])),reverse=True)
        print(name,case,round(rows[0][0],5),rows[0][1])
