#!/usr/bin/env python3
"""TASK 1a: tower / die FOOTPRINT shapes through the unchanged ceiling-v4 tower model (private copy).
Silicon area per die held at 121 mm2 (A). Shape enters the model only through (1) edge length available to edge lanes (pitch rule)
and (2) side-wall cooling g_side scaled with the cooled wall length (A). Hollow shapes: open core fraction f of the outer outline (A).
  light core   = inner wall counts as extra edge-lane length (shaft-to-edge), no extra cooling
  coolant core = inner wall counts as extra cooled side wall (same W/K per mm as the outer foil wrap, A: conservative for direct liquid)
Decomposition (second method): 'edge only' and 'side only' variants show which effect gives the gain.
SEEDS: primary 3101, repeat 3102 (reproducibility check). Writes ../results/t1_tower_shapes.json"""
import os,sys,json,math,time
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import common
A=121.0
def P_rect(a,r): w=math.sqrt(a/r); return 2*(w+r*w)
def P_shape(s,a):
    if s=="square": return 4*math.sqrt(a)
    if s=="round": return 2*math.sqrt(math.pi*a)
    if s=="hex": return math.sqrt(8*math.sqrt(3)*a)
    if s=="triangle": return 3*math.sqrt(4*a/math.sqrt(3))
    if s.startswith("rect"): return P_rect(a,float(s.split()[1].split(":")[0]))
    if s.startswith("stadium"):   # rectangle with semicircular ends, overall length:width = r
        r=float(s.split()[1].split(":")[0]); w=math.sqrt(a/(r-1+math.pi/4)); return 2*(r-1)*w+math.pi*w
    if s.startswith("rounded"):   # rect r:1 with 1 mm corner radius
        r=float(s.split()[1].split(":")[0]); rc=1.0; # area loss (4-pi)rc^2 made up by length
        w=math.sqrt(a/r)
        for _ in range(50): L=(a+(4-math.pi)*rc*rc)/w; w=L/r
        return 2*(L+w)-8*rc+2*math.pi*rc
    raise ValueError(s)
VAR={}
for s in ("square","round","hex","triangle","rect 2:1","rect 3:1","rect 4:1","rect 6:1","rect 8:1","stadium 4:1","rounded 4:1"):
    p=P_shape(s,A); VAR[s]=dict(edge=p,side=p,foot=A)
for base in ("square","hex","round","rect 4:1"):
    for f in (0.1,0.2,0.3):
        Ao=A/(1-f); Po=P_shape(base,Ao); Pi=P_shape(base,Ao*f)
        VAR[f"hollow {base} f{f} (light core)"]=dict(edge=Po+Pi,side=Po,foot=Ao)
        VAR[f"hollow {base} f{f} (coolant core)"]=dict(edge=Po,side=Po+Pi,foot=Ao)
        if f==0.2: VAR[f"hollow {base} f{f} (light+coolant split)"]=dict(edge=Po+Pi/2,side=Po+Pi/2,foot=Ao)
for s in ("rect 4:1","rect 8:1"):
    p=P_shape(s,A); VAR[f"{s} EDGE ONLY"]=dict(edge=p,side=44.0,foot=A); VAR[f"{s} SIDE ONLY"]=dict(edge=44.0,side=p,foot=A)
Ao=A/0.8; Pi=P_shape("square",Ao*0.2)
VAR["hollow square f0.2 coolant: SIDE ONLY"]=dict(edge=44.0,side=44.0+Pi,foot=Ao)
VAR["no pitch limit (edge 10 m), square cooling"]=dict(edge=10000.0,side=44.0,foot=A)
G=common.load_c4(); KN=common.known_knobs()
def job(args):
    key,nm,seed=args; v=VAR[nm]; G["EDGE_UM"]=v["edge"]*1000; G["_SF"]["f"]=v["side"]/44.0; common.set_seed(G,seed); t0=time.time()
    gen=key.split("|")[0]; K=dict(KN[key]["knobs"]); fam=G["family"](gen,K)
    if not fam: return (key,nm,seed,dict(feasible=False))
    P=fam["P"]
    return (key,nm,seed,dict(edge_mm=round(v["edge"],1),side_mm=round(v["side"],1),footprint_mm2=round(v["foot"],1),bits=P["bits"],TBs_per_tower=round(P["TBs"],2),
            pkg_TBs=round(P["n"]*P["TBs"],1),pkg_kW=round(P["pkg_W"]/1000,2),margin=P["margin"],pitch_um=P["pitch"],secs=round(time.time()-t0)))
if __name__=="__main__":
    cases=("Gen-1|today","Gen-2|near","Gen-2|ceiling"); tasks=[(c,n,s) for s in (3101,3102) for c in cases for n in VAR]
    out={"seeds":[3101,3102],"variants":VAR,"rows":{}}
    with Pool(int(os.environ.get("NP","5"))) as p:
        for key,nm,seed,r in p.imap_unordered(job,tasks):
            out["rows"][f"{seed}|{key}|{nm}"]=r; print(seed,key,nm,r,flush=True)
            json.dump(out,open(os.path.join(common.RES,"t1_tower_shapes.json"),"w"),indent=1)
    print("DONE",flush=True)
