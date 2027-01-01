#!/usr/bin/env python3
"""Hot-loop screen using ONLY the existing methods (the direction, 12:47 AM 17 Nov 2026). Problem/goal from Project-tooling Bot analysis (hot-tolerant
towers to shrink space radiators and avoid chillers); combination/direction = project; mechanisms = the existing methods. Generic materials = options.
Model: work-merged fixed-seed ceiling-v4 (RNG keyed by crc32, deterministic). Chip limits UNCHANGED (DRAM/tower 85 C, GPU 105 C): the methods are
tested for how hot the coolant LOOP can run, not for raising silicon limits (that part is §28's optional-suggested option).
Handles (each alone and combined):
  shape   : the tower shapes (Gen-1 rect4, Gen-2 hollow_rect4_c30) vs square
  ribbed  : the nature-shape idea, ribbed walls (parallel-env-angles SHAPE entries; upper bound, linear side-cooling assumption, A)
  predict : latch-activity predictive cooling/power -> thermal margin cut 5 points (A: 0.10->0.05 Gen-2, 0.15->0.10 Gen-1)
  tray    : the tray lasers (ext_laser=True) -> laser heat moved off the hot package
Radiator (space): panel at loop temperature (A), two-sided, ε 0.92 with the ceramic coat, the latch heat store x0.839, pointing x0.986, EOL margin 1.15 (A)
vs plain panel ε 0.9, EOL 1.40, pointing ±10 deg (parallel-env-angles §2.3 factors). Writes ../results/hot_combo_screen.json"""
import os,json,itertools
from multiprocessing import Pool
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work-merged","prism-concept"); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
INLETS=(30,45,60,70,80)
CFG={"none (square, no the extras)":dict,
     "the shapes":dict(shape=1),"ribbed walls":dict(rib=1),"predictive margin":dict(pred=1),"tray lasers":dict(tray=1),
     "cheapest (rect4 + tray lasers)":dict(rect=1,tray=1),
     "mid (the shapes + predictive + tray)":dict(shape=1,pred=1,tray=1),
     "best (all: ribbed the shapes + predictive + tray)":dict(rib=1,pred=1,tray=1)}
g=None
def init:
    global g
    g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read.split('\nif __name__=="__main__":')[0],C4,"exec"),g)
    g["SHAPE"]["rect4_ribbed"]=dict(edge_um=55000,side_mm=71.5,mm2=121.0)
    g["SHAPE"]["hollow_rect4_c30_ribbed"]=dict(edge_um=65700,side_mm=139.4,mm2=172.9)
def job(a):
    key,cn,t=a; gen=key.split("|")[0]; today=key.endswith("today")
    KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; K=dict(KN[key]["knobs"]); K["g1fixed"]=today
    c=CFG[cn]; the="rect4" if today else "hollow_rect4_c30"
    K["shape"]="square"
    if c.get("rect"): K["shape"]="rect4"
    if c.get("shape"): K["shape"]=the
    if c.get("rib"): K["shape"]=the+"_ribbed"
    if c.get("pred"): K["margin"]=round(K["margin"]-0.05,2)
    if c.get("tray"): K["ext_laser"]=True
    K["inlet"]=t; g["_C"].clear
    try: f=g["family"](gen,K)
    except ZeroDivisionError: return (key,cn,t,None)   # no thermal headroom left at this inlet: infeasible
    if not f: return (key,cn,t,None)
    P=f["P"]; tb=P["n"]*P["TBs"]; kw=P["wall_W"]/1e3
    return (key,cn,t,dict(TBs=round(tb,1),wall_kW=round(kw,2),TBs_per_kW=round(tb/kw,2),shape=K["shape"],margin=K["margin"],ext_laser=K["ext_laser"]))
if __name__=="__main__":
    jobs=[(k,c,t) for k in ("Gen-1|today","Gen-2|ceiling") for c in CFG for t in INLETS]
    with Pool(6,initializer=init) as p: res=p.map(job,jobs,chunksize=1)
    out={"sim":{}}
    for k,c,t,r in res: out["sim"].setdefault(k,{}).setdefault(c,{})[str(t)]=r
    s=5.670374419e-8; q=lambda T,e:2*e*s*(T+273.15)**4-150
    rad={}
    for t in INLETS:
        plain=1e6/q(t,0.90)*1.40*1.028; the=1e6/q(t,0.92)*1.15*0.839*1.028*0.986
        rad[str(t)]=dict(plain_m2_per_MW=round(plain),his_m2_per_MW=round)
    out["radiator_m2_per_MW"]=rad
    out["note"]="pointing factor 1.028 = plain ±10 deg (A, back-solved so 45 C plain = parallel 1,605 m2); EOL 1.40 plain / 1.15 ceramic (A)"
    json.dump(out,open(os.path.join(H,"..","results","hot_combo_screen.json"),"w"),indent=1)
    for k in out["sim"]:
        for c in out["sim"][k]: print(k,c,{t:(v["TBs"] if v else None) for t,v in out["sim"][k][c].items})
    print(rad)
