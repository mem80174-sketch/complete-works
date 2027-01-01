#!/usr/bin/env python3
"""Logic check (project 11:51 PM "improve any logic"): the ceiling-v4 climb keeps a knob change only if it gains >= 2 %, so smaller real
gains are silently dropped (found: 25 Gb/s latch +1.1 %, 4:1 rectangle +1.0 % at Gen-2 ceiling). This scan tries every single-knob
change from the final merged settings (all allowed values for that horizon) and reports every change >= +0.5 % in TB/s or TB/s per kW.
Read-only on the model. Writes ../results/near_miss_scan.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); W=os.path.join(H,"..","work-merged","prism-concept"); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; out={}
def ev(gen,K):
    g["_C"].clear(); f=g["family"](gen,K)
    return (f["P"]["n"]*f["P"]["TBs"], f["P"]["n"]*f["P"]["TBs"]/(f["P"]["wall_W"]/1e3)) if f else (0,0)
for key in ("Gen-1|today","Gen-2|near","Gen-2|ceiling"):
    gen,hz=key.split("|"); K0=dict(KN[key]["knobs"]); K0["g1fixed"]=(hz=="today"); b,be=ev(gen,K0); res=[]
    for k,vals in g["KNOBS"][hz].items():
        for v in vals:
            if v==K0.get(k): continue
            t,e=ev(gen,dict(K0,**{k:v}))
            if t and (t>=b*1.005 or e>=be*1.005): res.append(dict(knob=k,value=v,TBs=round(t,1),dTBs_pct=round(100*(t/b-1),2),TBs_per_kW=round(e,2),deff_pct=round(100*(e/be-1),2)))
    out[key]=dict(base=dict(TBs=round(b,1),TBs_per_kW=round(be,2),knobs=K0),near_misses=res); print(key,b,res,flush=True)
json.dump(out,open(os.path.join(H,"..","results","near_miss_scan.json"),"w"),indent=1,default=str); print("DONE")
