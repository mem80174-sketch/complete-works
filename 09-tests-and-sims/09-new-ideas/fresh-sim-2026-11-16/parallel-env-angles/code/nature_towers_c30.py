#!/usr/bin/env python3
"""Add-on to nature_towers.py: Gen-2 ceiling chose hollow_rect4_c30 in the merged model, so re-test the nature core variants on the c30 core.
Same method and seed (PRISM_SEED=1116107)."""
import os,sys,json
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H)
import nature_towers as N
Po=65.7; Pi=101.7-65.7
N.NEW.clear(); N.NEW.update({
 "hollow_rect4_c30 (control, merged ceiling choice)":dict(edge_um=65700,side_mm=101.7,mm2=172.9),
 "hollow 4:1 c30 + ribbed core (inner wall x1.5, A)":dict(edge_um=65700,side_mm=Po+1.5*Pi,mm2=172.9),
 "hollow 4:1 c30 + nautilus spiral septum (inner wall x3, A upper bound)":dict(edge_um=65700,side_mm=Po+3*Pi,mm2=172.9),
 "scallop-ribbed hollow 4:1 c30 (outer x1.3 + inner x1.5, A)":dict(edge_um=65700,side_mm=1.3*Po+1.5*Pi,mm2=172.9)})
if __name__=="__main__":
    from multiprocessing import Pool
    OUT=os.path.join(os.environ.get("OUTDIR",os.path.join(H,"..","results")),"nature_towers_c30.json"); out={"seed":int(os.environ.get("PRISM_SEED","23")),"rows":{}}
    with Pool(2) as P:
        for key,nm,r in P.imap_unordered(N.job,[("Gen-2|ceiling",n) for n in N.NEW]+[("Gen-2|near",n) for n in N.NEW]):
            out["rows"][f"{key}|{nm}"]=r; print(key,nm,r,flush=True); json.dump(out,open(OUT,"w"),indent=1)
    print("DONE")
