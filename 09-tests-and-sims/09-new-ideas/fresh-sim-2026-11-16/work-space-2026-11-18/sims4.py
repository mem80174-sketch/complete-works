#!/usr/bin/env python3
"""PHASE 2d: shape and hollow-core size sweep on the saved ceiling_v4 model (Gen-2 ceiling, Gen-2 near, Gen-1 today knobs; P line and C/M too).
Adds custom SHAPE rows to the in-memory model dict only (edge_um = outer perimeter used for lane pitch, side_mm = cooled wall = outer + inner perimeter), exactly how the model's own hollow rows are built
(checked: model c20 side 89.0 = outer 61.5 + core 27.5). Seed 3203. No model file edited."""
import sys, json, math
from pathlib import Path
H=Path("/workspace/legal/09-new-ideas/fresh-sim-2026-11-16"); OUT=Path(__file__).resolve().parent
sys.argv=[sys.argv[0]]
import importlib.util
spec=importlib.util.spec_from_file_location("a13",H/"sims/a13_gen1_levers_run_2026_11_17.py"); a13=importlib.util.module_from_spec(spec); spec.loader.exec_module(a13)
Gmod=a13.Gmod; WORK=a13.WORK; Gmod["load_work"](WORK); Gw,_,W=Gmod["WORKS"][WORK]; g=Gw["g"]
KN=json.load(open(H/"work-a13-levers/prism-concept/ceiling-v4/results/ceiling_v4.json"))["results"]
a13.set_seed(g,3203)
def ell(a,b): h=((a-b)/(a+b))**2; return math.pi*(a+b)*(1+3*h/(10+math.sqrt(4-3*h)))
S=g["SHAPE"]
# check model's own hollow construction
def hollow(c,aspect=4.0,si=121.0):
    A=si/(1-c); w=math.sqrt(A/aspect); l=aspect*w; Po=2*(w+l)
    ac=c*A; wi=math.sqrt(ac/aspect); li=aspect*wi; Pi=2*(wi+li); return A,Po,Po+Pi
chk={c:hollow(c) for c in (0.2,0.3)}
RES={"model_c20_check":dict(built=chk[0.2],model=(S["hollow_rect4_c20"]["mm2"],S["hollow_rect4_c20"]["edge_um"]/1000,S["hollow_rect4_c20"]["side_mm"])),
     "model_c30_check":dict(built=chk[0.3],model=(S["hollow_rect4_c30"]["mm2"],S["hollow_rect4_c30"]["edge_um"]/1000,S["hollow_rect4_c30"]["side_mm"]))}
def rect(asp,A=121.0): w=math.sqrt(A/asp); return 2*(w+asp*w)
w=math.sqrt(121/1.618); gold=2*(w+121/w); w=math.sqrt(121/2.618); gold2=2*(w+121/w)
b=math.sqrt(121/(2*math.pi)); egg2=ell(2*b,b); b=math.sqrt(121/(1.3*math.pi)); egg13=ell(1.3*b,b)
s=math.sqrt(121/(1.5*math.sqrt(3))); hexa=6*s; circ=2*math.pi*math.sqrt(121/math.pi)
new={"golden_1.618":(gold,gold),"golden_2.618":(gold2,gold2),"egg_2:1":(egg2,egg2),"egg_1.3:1":(egg13,egg13),"hexagon":(hexa,hexa),"circle":(circ,circ),
     "slot_hollow_12.8x11":(47.6,47.6+4*math.sqrt(140.8-121.0)*0+2*(math.sqrt(19.8*12.8/11)+math.sqrt(19.8*11/12.8)))}
for k,(po,side) in new.items(): S[k]=dict(edge_um=po*1000,side_mm=side,mm2=121.0)
sweep=[]
for c in (0.0,0.05,0.10,0.15,0.20,0.25,0.30,0.35,0.40,0.50):
    A,Po,side=hollow(c) if c>0 else (121.0,55.0,55.0)
    S[f"hc{int(c*100)}"]=dict(edge_um=Po*1000,side_mm=side,mm2=A)
    sweep.append((c,f"hc{int(c*100)}",A))
shape_names=["square","rect4","rect8","hollow_rect4_c20","hollow_rect4_c30"]+list(new)+[x[1] for x in sweep]
res={}
for hz in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen=hz.split("|")[0]; K0=dict(KN[hz]["knobs"]); K0["g1fixed"]=hz.endswith("today"); res[hz]={}
    for sh in shape_names:
        K=dict(K0,shape=sh)
        if sh.startswith("hollow") or sh.startswith("hc") or sh.startswith("slot"): pass
        g["_C"].clear(); f=g["family"](gen,K)
        if f and "P" in f and f["P"]:
            r={}
            for L in "CMP":
                x=f[L]; r[L]=dict(TBs=round(x["n"]*x["TBs"],1),kW=round(x["wall_W"]/1e3,2),margin=x["margin"],pitch_um=x.get("pitch_um"),bits=x.get("bits"))
            res[hz][sh]=r
        else: res[hz][sh]=None
    print(hz,"done",flush=True)
RES["shapes"]=res
RES["sweep"]=[dict(core=c,name=n,outer_mm2=round(A,1)) for c,n,A in sweep]
RES["new_shape_geometry"]={k:dict(edge_mm=round(v[0],2),side_mm=round(v[1],2)) for k,v in new.items()}
json.dump(RES,open(OUT/"results/space_sims_part4.json","w"),indent=1)
for hz in res:
    print(hz,{k:(v["P"]["TBs"] if v else None) for k,v in res[hz].items()})
