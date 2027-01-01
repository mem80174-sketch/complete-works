#!/usr/bin/env python3
"""LED / 'normal light' alternate source (project first preferred LED, 12 Nov 6:39 PM). Runs the RNG-fixed ceiling-v4 tower model with
LED-like knobs. OPTIMISTIC for LED: the model's lane rate cannot go below 16-18 Gb/s, while practical microLED lanes are a few Gb/s (A).
LED knobs (A): colours per guide 4 or 8 (broad 20-40 nm spectra vs a 0.8 nm comb grid), source-to-guide efficiency 2 % or 5 %
(Lambertian emitter into a waveguide; laser shelf here is 15-30 %). Writes ../results/led_screen.json"""
import os,json
H=os.path.dirname(os.path.abspath(__file__)); W=os.environ.get("PRISM_WORK",os.path.join(H,"..","work-rngfix","prism-concept")); C4=os.path.join(W,"ceiling-v4","sims","ceiling_v4.py")
g={"__file__":C4,"__name__":"c4"}; exec(compile(open(C4).read().split('\nif __name__=="__main__":')[0],C4,"exec"),g)
KN=json.load(open(os.path.join(W,"ceiling-v4","results","ceiling_v4.json")))["results"]; out={}
for key in ("Gen-1|today","Gen-2|near"):
    gen=key.split("|")[0]; K0=dict(KN[key]["knobs"])
    for nm,ch in (("laser/comb (design)",{}),("LED 8 colours, 5 % coupling",dict(lam=8,wpe=0.05,ext_laser=False)),("LED 4 colours, 2 % coupling",dict(lam=4,wpe=0.02,ext_laser=False)),
                  ("LED 8 colours, laser-like 20 % coupling (colour count only)",dict(lam=8,ext_laser=False))):
        K=dict(K0,**ch); g["_C"].clear(); f=g["family"](gen,K)
        out[f"{key}|{nm}"]=(dict(P_TBs=round(f["P"]["n"]*f["P"]["TBs"],1),pkg_kW=round(f["P"]["pkg_W"]/1000,2),wall_kW=round(f["P"]["wall_W"]/1000,2),laser_W=f["P"]["laser_W"],bits=f["P"]["bits"]) if f else dict(feasible=False))
        print(key,nm,out[f"{key}|{nm}"],flush=True)
json.dump(out,open(os.path.join(H,"..","results","led_screen.json"),"w"),indent=1)
