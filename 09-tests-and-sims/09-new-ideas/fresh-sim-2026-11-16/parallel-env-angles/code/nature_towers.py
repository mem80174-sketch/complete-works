#!/usr/bin/env python3
"""the nature/egg/golden-ratio idea (17 Nov 2026 ): memory-tower FOOTPRINTS through the shape-merged ceiling-v4 model
(private copy models/merged). The model sees a shape only through (1) lane edge length (pitch) and (2) cooled side-wall length (g_side
scaled linearly, A: optimistic for ribs/spirals because fin efficiency and flow sharing are not modelled). 121 mm2 of silicon per die.
Knobs = the merged model's chosen knobs per family, only the shape is swapped. Seed: PRISM_SEED (run with 1116107)."""
import os,json,math,time
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","models","merged"))
C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
def ellP(a,b): return math.pi*(3*(a+b)-math.sqrt((3*a+b)*(a+3*b)))
A=121.0
def rect(r): w=math.sqrt(A/r); return 2*(w+r*w)
b=math.sqrt(A/(1.3*math.pi)); egg13=ellP(1.3*b,b)*1.004       # ovoid ~0.4 % longer outline than the same-ratio ellipse (numerical, A)
b2=math.sqrt(A/(2*math.pi)); egg2=ellP(2*b2,b2)*1.004
P4=rect(4); Po=2*(math.sqrt(151.2/4)*5); Pi=2*(math.sqrt(30.2/4)*5)            # hollow 4:1, 20 % core: outer + inner wall
NEW={
 "square (control)":dict(edge_um=44000,side_mm=44.0,mm2=121),
 "rect4 (control)":dict(edge_um=P4*1000,side_mm=P4,mm2=121),
 "hollow_rect4_c20 (control winner)":dict(edge_um=61500,side_mm=89.0,mm2=151.2),
 "golden rect 1.618:1":dict(edge_um=rect(1.618)*1000,side_mm=rect(1.618),mm2=121),
 "golden^2 rect 2.618:1":dict(edge_um=rect(2.618)*1000,side_mm=rect(2.618),mm2=121),
 "egg / ovoid 1.3:1":dict(edge_um=egg13*1000,side_mm=egg13,mm2=121),
 "egg / ovoid 2:1":dict(edge_um=egg2*1000,side_mm=egg2,mm2=121),
 "scallop-ribbed 4:1 (side wall x1.3, A)":dict(edge_um=P4*1000,side_mm=P4*1.3,mm2=121),
 "hollow 4:1 c20 + ribbed core (inner wall x1.5, A)":dict(edge_um=61500,side_mm=Po+1.5*Pi,mm2=151.2),
 "hollow 4:1 c20 + nautilus spiral septum (inner wall x3, A upper bound)":dict(edge_um=61500,side_mm=Po+3*Pi,mm2=151.2),
}
def job(a):
    key,nm=a; import io,contextlib
    g={"__file__":C4,"__name__":"c4n"}
    with contextlib.redirect_stdout(io.StringIO()): exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
    g["SHAPE"].update({nm:NEW[nm]}); KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]
    gen=key.split("|")[0]; K=dict(KN[key]["knobs"]); K["g1fixed"]=key.endswith("today"); chosen=K.get("shape","square"); K["shape"]=nm
    t0=time.time(); f=g["family"](gen,K)
    r=dict(chosen_in_merged=chosen,edge_mm=round(NEW[nm]["edge_um"]/1000,1),side_mm=round(NEW[nm]["side_mm"],1),footprint_mm2=NEW[nm]["mm2"],secs=round(time.time()-t0))
    if f: r.update(pkg_TBs=round(f["P"]["n"]*f["P"]["TBs"],1),pkg_kW=round(f["P"]["pkg_W"]/1e3,2))
    else: r["feasible"]=False
    return key,nm,r
if __name__=="__main__":
    OUT=os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"nature_towers.json")
    out={"seed":int(os.environ.get("PRISM_SEED","23")),"variants":{k:{kk:round(vv,1) for kk,vv in v.items()} for k,v in NEW.items()},"rows":{}}
    tasks=[(k,n) for k in ("Gen-1|today","Gen-2|near","Gen-2|ceiling") for n in NEW]
    with Pool(int(os.environ.get("NP","2"))) as P:
        for key,nm,r in P.imap_unordered(job,tasks):
            out["rows"][f"{key}|{nm}"]=r; print(key,nm,r,flush=True); json.dump(out,open(OUT,"w"),indent=1)
    print("DONE",flush=True)
