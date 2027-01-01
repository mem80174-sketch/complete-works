#!/usr/bin/env python3
"""SECOND METHOD for Task 2 (Gen-3/4): first-principles power floor. Memory-array power = E (pJ/bit) x bits moved per second;
plus GPU watts. The model's package kW must sit ABOVE this floor (the rest is latch, clock, transmitters, on-package lasers).
Also: rack-level estimate = package TB/s per kW x 0.868 (the Gen-2 ceiling rack/package ratio 125.6 / 144.7 from the fresh report, A),
expressed against Vera Rubin NVL72 = 6.17 TB/s per kW. No random numbers. Writes ../results/t7_gen3_check.json"""
import os,json
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","results"); d=json.load(open(os.path.join(R,"t5_gen3_gen4.json"))); out={}
for k,r in d["rows"].items():
    sd,kind,nm,sh=k.split("|")
    if kind!="gen" or "pkg_TBs" not in r: continue
    E=r["knobs"]["E"]; floor_kW=E*1e-12*r["pkg_TBs"]*8e12/1000+1.2
    out[k]=dict(pkg_TBs=r["pkg_TBs"],model_pkg_kW=r["pkg_kW"],memory_floor_kW=round(floor_kW,1),floor_share=round(floor_kW/r["pkg_kW"],2),
                pkg_TBs_per_kW=r["TBs_per_pkg_kW"],rack_TBs_per_kW_est=round(r["TBs_per_pkg_kW"]*125.6/144.7,1),x_VR_NVL72_rack_est=round(r["TBs_per_pkg_kW"]*125.6/144.7/6.17,1),
                per_tower_W=r["instack_W_per_tower"],per_tower_W_per_mm2=round(r["instack_W_per_tower"]/121,1))
json.dump(out,open(os.path.join(R,"t7_gen3_check.json"),"w"),indent=1)
for k,v in out.items():
    if k.startswith("3201"): print(k,v)
