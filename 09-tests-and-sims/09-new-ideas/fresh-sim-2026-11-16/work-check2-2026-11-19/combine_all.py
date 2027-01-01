# Check 2: the final combine with EVERY card option. New knobs: tower (W1/W2/W3 + the parts; package TB/s and TB/s per kW from ck/pkg_variants.json),
# msg (L1: A keep, B the light lanes carry GPU-to-GPU messages, C common in-network method, D both), ql (secure link / timing), and the Q1 weightings as objectives.
# Lane A (Syldrun, multi-start) on the full space + exhaustive local scan (tower x msg x ql x mem x m x base) around the Lane A best. usage: combine_all.py <mode>  (the | hisonly | iffy | no[REDACTED media A]). Check only.
import os, sys, json, itertools, random, time
os.environ["FM_MODE"]="the"; os.environ["OMP_NUM_THREADS"]="1"
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"; FIN=W+"/work-final-2026-11-19"; CMB=W+"/work-combine-2026-11-19"
sys.path.insert(0,FIN); sys.path.insert(0,CMB); sys.path.insert(0,W+"/work-race-g1-2026-11-19")
import fm as M
from lane_util import lane_A
from multiprocessing import Pool
MODE=sys.argv[1]; g=M.evaluate.__globals__; HIS0=g["the"]; PC=g["PUBCASE"]; ALPHA0={c:PC[c]["alpha"] for c in M.CASES}
PV=json.load(open("ck/pkg_variants.json")); VAR=list(PV["prov"]); CK={"worst":"worst","mid":"mid","best":"best"}
HISV=["T0 saved (25 um, oxide bond, liquid metal top)","T1 the parts at 25 um (AlN+Cu film, TS-M01 top)"]
COMV=[v for v in VAR if v.startswith(("W1","W2","W3"))]; IFV=[v for v in VAR if v.startswith("IFFY")]
TOW={"the":HISV+COMV,"hisonly":HISV,"iffy":HISV+COMV+IFV,"no[REDACTED media A]":HISV+COMV}[MODE]
MSG={"the":["A","B","C","D"],"hisonly":["A","B"],"iffy":["A","B","C","D"],"no[REDACTED media A]":["A","B","C","D"]}[MODE]
TIMS=[t for t in M.TIMS if not (MODE=="no[REDACTED media A]" and t in ("saved","tuned","U1"))]
# package ratios per (variant, tier, line, case) vs T0
def ratios:
    R={}
    for v in VAR:
        for t in ("Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"):
            for c in CK:
                a=PV["pkg"].get(f"{t}|{v}|{c}"); b=PV["pkg"].get(f"{t}|{HISV[0]}|{c}")
                for L in "CMP":
                    if a and b and a.get(L) and b.get(L): R[(v,t,L,c)]=(a[L]["TBs"]/b[L]["TBs"],(a[L]["TBs"]/a[L]["wall_kW"])/(b[L]["TBs"]/b[L]["wall_kW"]))
                    else: R[(v,t,L,c)]=(1.0,1.0) if v==HISV[0] else (0.0,0.0)
    return R
RAT=ratios
HISD={}
for v in VAR:
    om=dict(HIS0["om"])
    for (t,L,tune,c),val in HIS0["om"].items:
        r=RAT[(v,t,L,c)]; om[(t,L,tune,c)]=(val[0]*r[1],val[1]*r[0],val[2])
    HISD[v]=dict(HIS0,om=om)
# L1 message path (A): alpha = hardware share h + software/sync share (1-h); B cuts the hardware share, C the sync share
H={"worst":0.3,"mid":0.4,"best":0.5}; CUT_B={"worst":0.3,"mid":0.5,"best":0.6}; CUT_C={"worst":0.2,"mid":0.35,"best":0.5}; MSG_KW={"A":0,"B":0.3,"C":0.5,"D":0.8}
def amult(m,c):
    x=1.0
    if m in ("B","D"): x-=H[c]*CUT_B[c]
    if m in ("C","D"): x-=(1-H[c])*CUT_C[c]
    return x
R0={"worst":0.10,"mid":0.05,"best":0.02}                                 # Q1 (A): residual link-compromise risk per year without secure link
def risk(cfg,c): return R0[c]*(0.5 if cfg["ql"]&1 else 1.0)*(0.9 if cfg["ql"]&2 else 1.0)
SP=[]
for n,v in M.SPACE:
    if n=="tim": v=TIMS
    if n=="qp": v=[0,1]
    if n=="qubit": v=[0]
    if n=="ql": v=[0,1,2,3]
    SP.append((n,v))
SP+= [("tower",TOW),("msg",MSG)]; NAMES=[n for n,_ in SP]
def ev(p,wl,c,mmax):
    cfg=dict(zip(NAMES,p)); tw=cfg.pop("tower"); ms=cfg.pop("msg")
    if cfg["m"]>mmax: return None
    g["the"]=HISD[tw]; PC[c]["alpha"]=ALPHA0[c]*amult(ms,c)
    if cfg["mem"]!="HBM":
        t,L=cfg["mem"].split("/"); rb=RAT[(tw,t,L,c)][0]
        if rb<=0: g["the"]=HIS0; PC[c]["alpha"]=ALPHA0[c]; return None
        cfg=dict(cfg,m=cfg["m"]*rb) if rb!=1.0 else cfg       # package bandwidth headroom scales the delivered multiple
    try: r=M.evaluate(cfg,wl,c)
    finally: g["the"]=HIS0; PC[c]["alpha"]=ALPHA0[c]
    r["P"]+=MSG_KW[ms]; r["risk"]=risk(cfg,c); return r
def obj(r,o,base):
    if r is None: return -1.0
    if o=="speed": return r["J"]
    if o=="energy": return r["J"]/r["P"]
    rr=base["risk"]/r["risk"]
    if o=="equal": return (r["J"]/base["J"]*rr)**0.5
    return rr*1e3+r["J"]/base["J"]                                           # security first, then speed
TIERS={"iso-bandwidth (m=1)":1,"m up to 2":2,"m up to 8 (free)":8}; OBJS=("speed","energy","equal","security-first")
BASEP=tuple({**M.BASE,"tower":HISV[0],"msg":"A"}.get(n,0) for n in NAMES); BASEP=tuple(M.BASE.get(n,x) if n in M.BASE else x for n,x in zip(NAMES,BASEP))
SAVED=json.load(open(FIN+"/ck/fm_his.json"))["rows"]
def task(a):
    wl,tier,o=a; mmax=TIERS[tier]; out={}
    sp=[(n,[x for x in v if n!="m" or x<=mmax]) for n,v in SP]
    for c in M.CASES:
        base=ev(BASEP,wl,c,mmax); F=lambda p,c=c: obj(ev(p,wl,c,mmax),o,base)
        sk=f"{wl}|{tier}|{'energy' if o=='energy' else 'speed'}"; sv=tuple(SAVED[sk][c]["truth"]["best"])
        svp=tuple(dict(zip(M.NAMES,sv)).get(n,{"tower":HISV[0],"msg":"A"}.get(n,0)) for n in NAMES)
        svp=tuple(x if x in dict(sp)[n] else dict(sp)[n][0] for n,x in zip(NAMES,svp))
        rg=random.Random(5); starts=[svp,BASEP]+[tuple(rg.choice(v) for _,v in sp) for _ in range(10)]; bA,jA=None,-2
        for s in starts:
            b,j,_,_,_=lane_A(sp,F,s,(("mem","m"),("tower","mem"),("msg","route"),("ql","msg"),("base","tim")),{})
            if j>jA: bA,jA=b,j
        idx={n:i for i,n in enumerate(NAMES)}; d=dict(sp); bE,jE=bA,jA
        for tw,ms,ql,mem,m,bs in itertools.product(d["tower"],d["msg"],d["ql"],d["mem"],d["m"],d["base"]):
            p=list(bA); p[idx["tower"]]=tw; p[idx["msg"]]=ms; p[idx["ql"]]=ql; p[idx["mem"]]=mem; p[idx["m"]]=m if mem!="HBM" else 1; p[idx["base"]]=bs
            j=F(tuple(p))
            if j>jE: bE,jE=tuple(p),j
        rb=ev(bE,wl,c,mmax); rs=ev(svp,wl,c,mmax)
        out[c]=dict(A_J=jA,exh_local_J=jE,A_ok=jA>=0.995*jE,best=list(bE),tps=rb["tps"],P=rb["P"],risk=rb["risk"],saved_tps=rs["tps"],saved_P=rs["P"],
                    tps_gain_vs_saved=rb["tps"]/rs["tps"]-1,ept_gain_vs_saved=(rs["P"]/rs["tps"])/(rb["P"]/rb["tps"])-1,base_tps=base["tps"],x_vs_baseline=rb["tps"]/base["tps"])
    return "|".join(a),out
if __name__=="__main__":
    t0=time.time; jobs=[(wl,t,o) for o in OBJS for wl in M.WL for t in TIERS]
    with Pool(7) as pl: R=dict(pl.map(task,jobs,chunksize=1))
    json.dump(dict(mode=MODE,towers=TOW,msg=MSG,tims=TIMS,rows=R,wall=time.time-t0),open(f"ck/combine_{MODE}.json","w"),indent=1,default=str)
    n=sum(len(r) for r in R.values); ok=sum(1 for r in R.values for x in r.values if x["A_ok"])
    print(MODE,"cells",n,"Lane A within 0.5% of local exhaustive",ok,"wall %.0f"%(time.time-t0))
