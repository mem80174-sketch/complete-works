# SUPER phase: the other invention families (original six life/overhaul 363 cells, coldest stage, quantum memory A/B, linked holders, photon source + selectors, nuclear -> separate file).
# Lane A (Syldrun, multi-start: the start + 10 seeded random) + exhaustive truth on the full (refined) grid. Refinement: midpoints next to the best on continuous knobs. usage: ultra_fam.py <round>
import os, sys, json, itertools, math, random, time
R=int(sys.argv[1]); os.environ.update(HISONLY="1",HIS_EXCLUDE="diamond",HIS_INCLUDE="naion,cfrp,bas,aerographite,radfilm,cudia,fesc,basalt",OMP_NUM_THREADS="1")
FS="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; G1=FS+"/work-race-g1-2026-11-19"; HERE=os.getcwd
sys.path.insert(0,G1); sys.path.insert(0,FS+"/work-race2-2026-11-19"); os.chdir(G1); sys.argv=["supermax.py","super"]
import supermax as S
from lane_util import lane_A
os.chdir(HERE)
from multiprocessing import Pool
ST=json.load(open("state.json")); ADD=ST.get("fam_add",{})
REFINE={"ppa":{"s":0.005},"cold":{"r":0.25,"tf":5},"link2":{"win":0.01},"photon2":{"mu":0.0025,"delta":0.05}}   # continuous knobs only (counts, levels and bit-masks are not refined)
SPECS=[s for s in S.specs if s["cls"]!="g2"]
def job(i):
    s=SPECS[i]; add=ADD.get(s["name"],{}); sp=[]
    for n,v in s["sp"]:
        vals=list(v)+[x for x in add.get(n,[]) if x not in v]
        if all(isinstance(x,(int,float)) and not isinstance(x,bool) for x in vals): vals=sorted(set(vals))
        sp.append((n,vals))
    f=s["f"]
    def F(p):
        try:
            j=f(tuple(p)); return float(j) if j is not None and math.isfinite(j) else -1e18
        except Exception: return -1e18
    rg=random.Random(100+R); starts=[tuple(s["start"])]+[tuple(rg.choice(v) for _,v in sp) for _ in range(10)]; bA,jA=None,-1e18
    if R>=2:   # FIX round 2: Syldrun stage 1 (the scaled-down screen: every second value of every knob, <= 3000 points) seeds the top 3 starts
        coarse=[v[::2] if len(v)>3 else v for _,v in sp]; cp=list(itertools.product(*coarse))
        if len(cp)>3000: cp=random.Random(7).sample(cp,3000)
        starts+=sorted(cp,key=lambda p:-F(p))[:3]
    for st in starts:
        st=tuple(x if x in v else v[0] for x,(n,v) in zip(st,sp))
        b,j,_,_,_=lane_A(sp,F,st,s["pairs"],{})
        if j>jA: bA,jA=b,j
    bE,jE=None,-1e18
    for p in itertools.product(*[v for _,v in sp]):
        j=F(p)
        if j>jE: bE,jE=p,j
    prop={}
    for (n,v),x in zip(sp,bE):
        rs=REFINE.get(s["cls"],{}).get(n)
        if rs is None or not isinstance(x,(int,float)): continue
        i=v.index(x)
        for k in (i-1,i+1):
            if 0<=k<len(v) and isinstance(v[k],(int,float)) and abs(v[k]-x)>=2*rs:
                m=round(round((v[k]+x)/2/rs)*rs,6)
                if m not in v: prop.setdefault(n,[]).append(m)
    return s["name"],dict(cls=s["cls"],A_J=jA,exh_J=jE,A_ok=jA>=0.995*jE if jE>0 else jA>=jE-1e-12,A_best=[str(x) for x in bA],exh_best=[str(x) for x in bE],start_J=F(tuple(x if x in v else v[0] for x,(n,v) in zip(s["start"],sp))),size=math.prod(len(v) for _,v in sp),refine=prop)
if __name__=="__main__":
    t0=time.time
    with Pool(7) as pl: rows=dict(pl.map(job,range(len(SPECS)),chunksize=2))
    nuc={k:v for k,v in rows.items if v["cls"]=="nuc"}; rest={k:v for k,v in rows.items if v["cls"]!="nuc"}
    json.dump(dict(round=R,rows=rest,wall=time.time-t0),open(f"ck/fam_r{R}.json","w"),indent=1,default=str)
    json.dump(dict(round=R,rows=nuc),open(f"ck/NUC-SECURE-fam_r{R}.json","w"),indent=1,default=str)
    ok=sum(1 for v in rows.values if v["A_ok"]); print("fam round",R,"cells",len(rows),"A_ok",ok,"refine proposals",sum(1 for v in rows.values if v["refine"]),"wall %.0f"%(time.time-t0))
