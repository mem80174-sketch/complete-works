"""Recompute only the rack_v4 steps that came back None at the Monte-Carlo boundary (usage saver), patch rack_v4.json."""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); src=open(os.path.join(H,"rack_v4.py")).read().split("out={")[0]; g={"__file__":os.path.join(H,"rack_v4.py")}; exec(src,g)
P=os.path.join(H,"..","results","rack_v4.json"); D=json.load(open(P))
RES=g["RES"]; gm=g["gm"]
for key,st in D["steps"].items():
    gen,hz=key.split("|"); K=dict(RES[key]["knobs"]); base=dict(K,inlet=40,margin=0.15,ext_laser=False)
    KK={"S4":dict(base,margin=0.10,ext_laser=True,wpe=0.30),"S5":dict(base,margin=0.10,ext_laser=True,wpe=0.30,inlet=45)}
    for i,s in enumerate(st):
        if s.get("infeasible"):
            f=g["family"](gen,KK[s["step"][:2]]); st[i]=dict(step=s["step"],**(g["summ"](f,0.93,gm) if f else {"infeasible":True})); print(key,st[i],flush=True)
json.dump(D,open(P,"w"),indent=1)
