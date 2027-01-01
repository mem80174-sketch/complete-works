#!/usr/bin/env python3
"""Recheck pass 2: with the climbed knobs, let each line reach its OWN maximum (instead of the fixed P-512 / P-1024 offsets), then enforce
C < M < P (C = min(Cmax, M-512), M = min(Mmax, P-512)). Military keeps its robust derating (+5 % margin, +5 C coolant, 20 % spare lanes, +0.5 dB)."""
import os, json
H=os.path.dirname(os.path.abspath(__file__)); __file__=os.path.join(H,"ceiling_v4.py")
exec(open(__file__).read().split("if __name__")[0])
P=os.path.join(H,"..","results","ceiling_v4.json"); D=json.load(open(P)); out={}
for key,v in D["results"].items():
    gen,hz=key.split("|"); K=v["knobs"]; mx={t:best_w(t,gen,K) for t in "PMC"}
    wP=mx["P"]; wM=min(mx["M"],wP-512); wC=min(mx["C"],wM-512); fam={}
    for t,w in (("C",wC),("M",wM),("P",wP)):
        x=ev(t,w,gen,K,stacks=30)
        while not x["ok"] and w>1536: w-=512; x=ev(t,w,gen,K,stacks=30)   # MC boundary recheck
        fam[t]=x
    rows={t:dict(bits=x["bits"],rate=x["rate"],towers=x["n"],pkg_TBs=round(x["n"]*x["TBs"],1),x_8HBM4E=round(x["n"]*x["TBs"]/32,1),pkg_kW=round(x["pkg_W"]/1000,2),
                 wall_kW=round(x["wall_W"]/1000,2),laser_kW=round(x["laser_W"]/1000,2),margin=x["margin"],margin_ontop=x["margin_ontop"],pitch_um=x["pitch"],ok=x["ok"]) for t,x in fam.items()}
    out[key]=dict(own_max_bits=mx,family=rows,order_ok=all(rows[a]["bits"]<rows[b]["bits"] and rows[a]["pkg_TBs"]<rows[b]["pkg_TBs"] for a,b in (("C","M"),("M","P"))),all_ok=all(r["ok"] for r in rows.values()))
    print(key,mx,{t:(r["bits"],r["pkg_TBs"],r["pkg_kW"],r["margin"],r["ok"]) for t,r in rows.items()},out[key]["order_ok"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","line_max_v4.json"),"w"),indent=1)
