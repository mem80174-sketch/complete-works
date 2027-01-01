#!/usr/bin/env python3
"""Shape screen part 1 (project 9:45/9:47 PM): tower FOOTPRINT shapes through the unchanged ceiling-v4 tower model (work copy).
Shape enters the model in two places only: (1) edge length for edge lanes (model literal 44,000 um = square 11x11 mm perimeter) and
(2) side-wall cooling g_side (scaled with outer perimeter; hollow coolant core adds an inner wall, A). Die area per layer held at 121 mm2 of silicon.
Hollow shapes: 20 % open core (A); 'light core' counts the inner wall as extra edge-lane length (shaft-to-edge, A); 'coolant core' adds inner g_side.
Writes ../results/shapes/shape_tower.json"""
import os,json,math,time,sys
H=os.path.dirname(os.path.abspath(__file__)); C4=os.path.join(H,"..","work","prism-concept","ceiling-v4","sims","ceiling_v4.py"); OD=os.path.join(H,"..","results","shapes"); os.makedirs(OD,exist_ok=True)
src=open(C4).read().split('\nif __name__=="__main__":')[0]; assert src.count("pitch=44000*")==1
src=src.replace("pitch=44000*","pitch=EDGE_UM*")
g={"__file__":C4,"__name__":"c4","EDGE_UM":44000.0}; exec(compile(src,C4,"exec"),g)
oc=g["cool"]; SF={"f":1.0}
def cool(n): d=dict(oc(n)); d["g_side"]=d.get("g_side",0.0)*SF["f"]; return d
g["cool"]=cool
A=121.0
def per(shape,a):
    return {"square":4*math.sqrt(a),"round":2*math.sqrt(math.pi*a),"hex":math.sqrt(8*math.sqrt(3)*a),"triangle":math.sqrt(12*math.sqrt(3)*a)*1.0,
            "rect 2:1":2*(math.sqrt(a/2)+math.sqrt(2*a)),"rect 4:1":2*(math.sqrt(a/4)+math.sqrt(4*a)),"rect 8:1":2*(math.sqrt(a/8)+math.sqrt(8*a))}[shape]
# triangle perimeter for area a: side s = sqrt(4a/sqrt3) -> P = 3s
def ptri(a): return 3*math.sqrt(4*a/math.sqrt(3))
VAR={}
for s in ("square","round","hex","rect 2:1","rect 4:1","rect 8:1"): VAR[s]=dict(edge=per(s,A),side=per(s,A),foot=A)
VAR["triangle"]=dict(edge=ptri(A),side=ptri(A),foot=A)
f=0.20; Ao=A/(1-f)
for s in ("hex","square","round"):
    Po=per(s,Ao); Pi=per(s,Ao*f)
    VAR[f"hollow {s} (light core)"]=dict(edge=Po+Pi,side=Po,foot=Ao)
    VAR[f"hollow {s} (coolant core)"]=dict(edge=Po,side=Po+Pi,foot=Ao)
KN=json.load(open(os.path.join(H,"..","work","prism-concept","ceiling-v4","results","ceiling_v4.json")))["results"]
out={}
for key in ("Gen-1|today","Gen-2|ceiling"):
    gen=key.split("|")[0]; K=dict(KN[key]["knobs"])
    for nm,v in VAR.items():
        g["EDGE_UM"]=v["edge"]*1000; SF["f"]=v["side"]/44.0; g["_C"].clear(); t0=time.time()
        fam=g["family"](gen,K)
        if not fam: out[f"{key}|{nm}"]=dict(feasible=False); print(key,nm,"infeasible",flush=True); continue
        P=fam["P"]; tbt=P["TBs"]; n=P["n"]
        out[f"{key}|{nm}"]=dict(edge_mm=round(v["edge"],1),side_mm=round(v["side"],1),footprint_mm2=round(v["foot"],1),bits=P["bits"],TBs_per_tower=round(tbt,2),
              pkg_TBs=round(n*tbt,1),pkg_kW=round(P["pkg_W"]/1000,1),TBs_per_mm2_footprint=round(tbt/v["foot"],4),margin=P["margin"],secs=round(time.time()-t0))
        print(key,nm,out[f"{key}|{nm}"],flush=True)
json.dump(out,open(os.path.join(OD,"shape_tower.json"),"w"),indent=1)
