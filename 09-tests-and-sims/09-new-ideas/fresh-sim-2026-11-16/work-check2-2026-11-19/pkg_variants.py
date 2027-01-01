# Check 2: tower + package results for every tower-side card option (W1, W2, W3), the parts, and the iffy tower items. Writes ck/pkg_variants.json. Check only.
import sys, json, time
from multiprocessing import Pool
W="/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"
sys.path.insert(0,W+"/work-redo-2026-11-18"); sys.path.insert(0,W+"/work-improve-2026-11-19")
import mlib
G=mlib.load; M=G["M"]; SHAPE=G["SHAPE"]; orig=G["cool"]
GR=json.load(open(W+"/work-improve-2026-11-19/ck/graphite.json")); CW=json.load(open(W+"/work-improve-2026-11-19/ck/common_wrap.json")); NM=json.load(open(W+"/work-final-2026-11-19/ck/newmedia_his.json"))
CS={"worst":"worst","mid":"middle","best":"best"}
def gw(t,n,case):
    for r in GR["rows"]:
        if r["case"]==CS[case] and r["t"]==t and r["n"]==n: return r["g"]
def gvc(case): return CW[CS[case]]["vapor-chamber side wall ~300 um"]["g"]
def bm(Gk): return (0.3+1.0/Gk)/(0.3+1.0/1.4)
ALN={"worst":81.9,"mid":86.4,"best":88.6}; OLD={"worst":68,"mid":69,"best":70}
# variant: (label, provenance, wrap g fn(case), bond G fn(case) or None, top paste fn(case) or None)
V={
 "T0 saved (25 um, oxide bond, liquid metal top)":("the (25 um value saved in the files; first drafted)",lambda c:gw(25,1,c),None,None),
 "T1 the parts at 25 um (AlN+Cu film, TS-M01 top)":("the",lambda c:gw(25,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W1-B 40 um + the parts":("COMMON sheet + the",lambda c:gw(40,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W1-C 50 um + the parts":("COMMON sheet + the",lambda c:gw(50,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W1-D 70 um + the parts":("COMMON sheet + the",lambda c:gw(70,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W1-E 3x25 stacked + the parts":("COMMON method + the",lambda c:gw(25,3,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W2-A 50 um on 2 long sides + the parts":("COMMON sheet + the",lambda c:0.5*gw(50,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "W3-B vapor-chamber wall 4 sides + the parts":("COMMON + the",lambda c:gvc(c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "IFFY SI1-1 vapor wall in the 0.9 mm margin, 2 sides + the parts":("optional-engineering",lambda c:0.5*gvc(c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "IFFY SI1-2 vapor 2 long sides + 50 um graphite 2 short + the parts":("optional-engineering",lambda c:0.5*gvc(c)+0.5*gw(50,1,c),lambda c:ALN[c],lambda c:NM["N1_best_all"][c]["R_case"]),
 "IFFY BAs film instead of AlN (50 um, TS-M01)":("COMMON (allowed 19 Nov), lab-only",lambda c:gw(50,1,c),lambda c:200.0,lambda c:NM["N1_best_all"][c]["R_case"]),
 "IFFY old diamond-like stand-in instead of AlN (50 um, TS-M01)":("optional-engineering value",lambda c:gw(50,1,c),lambda c:OLD[c],lambda c:NM["N1_best_all"][c]["R_case"]),
}
def cf_for(name,shape,g,G_b,rp):
    cf=orig(name,shape); cf["g_side"]=g*SHAPE[shape]["side_mm"]/44.0
    if G_b: cf["Rif"]=M.RIF*min(bm(G_b),cf.get("Rif",M.RIF)/M.RIF)
    if name=="C1" and rp is not None: cf["Rtop"]=M.RTOP*0.8-M.mm(15-rp)
    return cf
R=json.load(open(W+"/work-merged/prism-concept/ceiling-v4/results/ceiling_v4.json"))["results"]
TIERS=["Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling"]
def tower_rows:
    out=[]
    for vn,(prov,fg,fb,ft) in V.items:
        for c in CS:
            for cool in ("C1","C2","C3"):
                out.append(dict(variant=vn,case=c,cool=cool,W=round(M.ceiling(cf_for(cool,"square",fg(c),fb(c) if fb else None,ft(c) if ft else None)),1)))
    return out
def job(a):
    tier,vn,c=a; prov,fg,fb,ft=V[vn]; K=dict(R[tier]["knobs"]); gen=tier.split("|")[0]
    g,Gb,rp=fg(c),(fb(c) if fb else None),(ft(c) if ft else None)
    G["cool"]=lambda name,shape="square": cf_for(name,shape,g,Gb,rp); G["_C"].clear
    f=G["family"](gen,K); G["cool"]=orig
    if not f: return (tier,vn,c),None
    return (tier,vn,c),{t:dict(TBs=x["n"]*x["TBs"],wall_kW=x["wall_W"]/1000,bits=x["bits"]) for t,x in f.items}
if __name__=="__main__":
    t0=time.time; TW=tower_rows; print("tower rows",len(TW),flush=True)
    jobs=[(t,v,c) for t in TIERS for v in V for c in CS]
    with Pool(7) as p: res=p.map(job,jobs,chunksize=1)
    out=dict(prov={k:v[0] for k,v in V.items},tower=TW,pkg={"|".join(k):v for k,v in res},wall=time.time-t0)
    json.dump(out,open("ck/pkg_variants.json","w"),indent=1); print("done",time.time-t0)
