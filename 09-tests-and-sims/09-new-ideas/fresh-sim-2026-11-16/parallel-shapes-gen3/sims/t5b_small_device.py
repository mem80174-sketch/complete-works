#!/usr/bin/env python3
"""Cut-down follow-up: the Gen-1 'today' laptop case was infeasible (the model's smallest family is ~2,048 bits per tower, which needs >150 W
at today's 2.72 pJ/bit). Try the same small device on near-term (Gen-2 near) memory energy. GPU watts and caps are ASSUMPTIONS. Seed 3203."""
import os,sys,json,time
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); import common
G=common.load_c4(); KN=common.known_knobs(); out={}
for nm,gw,cap,around in (("Small device, Gen-2 near memory (GPU 60 W, 1 tower, 150 W cap)",60,150,1),("Small device, Gen-2 near memory (GPU 100 W, 1 tower, 300 W cap)",100,300,1),
                         ("Edge card, Gen-2 near memory (GPU 350 W, 4 towers, 1.2 kW cap)",350,1200,4)):
    common.set_seed(G,3203); K=dict(KN["Gen-2|near"]["knobs"],around=around,topP=0,intercept=None); old=G["GPU"]["Gen-2"]; G["GPU"]["Gen-2"]=gw
    try: f=G["family"]("Gen-2",K,cap)
    finally: G["GPU"]["Gen-2"]=old
    out[nm]=dict(feasible=False) if not f else dict(bits=f["P"]["bits"],rate=f["P"]["rate"],pkg_TBs=round(f["P"]["n"]*f["P"]["TBs"],1),pkg_W=round(f["P"]["pkg_W"]),TBs_per_kW=round(f["P"]["n"]*f["P"]["TBs"]/(f["P"]["pkg_W"]/1000),1))
    print(nm,out[nm],flush=True)
json.dump(out,open(os.path.join(common.RES,"t5b_small_device.json"),"w"),indent=1)
