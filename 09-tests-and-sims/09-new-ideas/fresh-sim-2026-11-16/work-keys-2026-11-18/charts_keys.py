# -*- coding: utf-8 -*-
import json, math, os, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
O=json.load(open(HERE+"/results/keys_sim.json")); D=HERE+"/charts/"
pd=json.load(open(HERE+"/results/pump_eta_pkg_diff.json"))
# the full X1 rows are not stored; use summaries
def save(n): plt.tight_layout(); plt.savefig(D+n,dpi=110); plt.close()
# k1 gain vs size
sz=O["X1_by_size"]; vb=O["X1_vs_copper_bar"]["by_size"]
xs=[float(k) for k in sz]; fig,ax=plt.subplots(figsize=(7,3.6))
ax.plot(xs,[sz[k]["max_gain"] for k in sz],"o-",label="best rotating vs same set held still"); ax.plot(xs,[vb[k] for k in sz],"s-",label="best rotating vs a plain copper bar"); ax.axhline(1,color="k",lw=0.8,ls="--")
ax.set_xscale("log"); ax.set_xlabel("rotor diameter (m)"); ax.set_ylabel("heat-flow gain (x)"); ax.set_title("Rotation gain grows with size; vs a copper bar, 3.8x at best"); ax.legend(fontsize=8); save("k1_gain_vs_size.png")
# k2 pattern table
pat=O["X0_geometry"]; names=[r["pattern"].replace("_"," ") for r in pat]; fig,ax=plt.subplots(figsize=(7.5,4))
cols=["#3a7d5c" if r["meshable"] else "#c0504d" for r in pat]; ax.barh(names,[O["X1_by_pattern"][r["pattern"]]["max_gain"] for r in pat],color=cols)
ax.set_xlabel("best heat gain vs stationary (x)"); ax.set_title("Green = meshes in one plane; red = odd ring (needs layers)"); save("k2_patterns.png")
# k3 aperture windows
A=O["X2_aperture"]; fig,ax=plt.subplots(figsize=(7,3.8))
for var,mk in (("mesh-like (move together)","o"),("same-sense (cross at relative speed)","^")):
    r=[x for x in A if x["variant"]==var and 0<x["duty"]<0.9 and x["window_s"]>0]
    ax.scatter([x["rpm"] for x in r],[x["window_s"] for x in r],s=8,marker=mk,alpha=0.5,label=var)
ax.axhline(1e-11,color="r",ls="--"); ax.text(110,1.5e-11,"one bit at 100 Gb/s = 10 ps",color="r",fontsize=8)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("rpm"); ax.set_ylabel("aperture window (s)"); ax.set_title("Shortest mechanical window is ~45 ns: ~4,500 bit times, not 1"); ax.legend(fontsize=7); save("k3_aperture.png")
# k4 limits: rpm for 15 y and event ceiling
L=O["X5_limits"]["rpm_life_15y"]; fig,ax=plt.subplots(figsize=(7.5,3.6)); nm=[k[:26] for k in L]
ax.barh(nm,[L[k] for k in L],color="#4a6fa5"); ax.set_xscale("log"); ax.axvline(60*O["X6_clocks"]["gigahertz_gap"]["ceiling_Hz"]/1e6,color="r",ls=":"); ax.set_xlabel("continuous rpm for 15 years (per rotor)"); ax.set_title("Bearing life: only contactless or flexure supports kilo-rpm for years"); save("k4_bearing_life.png")
# k5 ceilings
ev=O["X6_clocks"]["event_rate_ceiling"]; fig,ax=plt.subplots(figsize=(6.5,3.4))
ax.bar([f"{e['min_feature_m']*1e6:g} um" for e in ev],[e["max_event_rate_Hz"] for e in ev],color="#8a6d3b"); ax.axhline(1e9,color="r",ls="--"); ax.text(0,1.2e9,"1 GHz target",color="r"); ax.set_yscale("log"); ax.set_ylabel("max events per second"); ax.set_xlabel("smallest feature"); ax.set_title("Mechanical event-rate ceiling vs a 1 GHz clock"); save("k5_ceiling.png")
# k6 heat wheel
hw=O["X1_heat_wheel_best_each_D"]; xs=[float(k) for k in hw]; fig,ax=plt.subplots(figsize=(6.5,3.4))
ax.plot(xs,[hw[k]["Q_per_20K"] for k in hw],"o-"); ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("wheel diameter (m)"); ax.set_ylabel("heat moved at 20 K (W)"); ax.set_title("Heat wheel (air to air) at its best rpm; model eps ~0.93-0.999, real wheels 0.70-0.85"); save("k6_heatwheel.png")
# k7 pump eta
fig,ax=plt.subplots(figsize=(7,3.4)); lab=[f"{r['key'].split('|')[0]} {r['cool']} {r['shape'].replace('hollow_rect4_c20','hollow')[:6]}" for r in pd]
ax.barh(lab,[(r["sens"]/r["base"]-1)*100 for r in pd],color="#c0504d"); ax.set_xlabel("change in TBs-class number if pump total efficiency is 0.25 (%)"); ax.set_title("Pump efficiency only hits the near-term MB classes (to -18%)"); save("k7_pump_eta.png")
# k8 mismatch by place
P=O["X7_places"]; fig,ax=plt.subplots(figsize=(7.5,4.2)); nm=[p["name"][:28] for p in P]
ax.barh(nm,[p["mismatch_Al_housing_um"] for p in P],color="#4a6fa5",label="Al housing"); ax.barh(nm,[p["mismatch_invar_housing_um"] for p in P],color="#3a7d5c",label="Invar housing"); ax.axvline(10,color="r",ls="--"); ax.text(10.3,0,"10 um gap",color="r",fontsize=8)
ax.set_xlabel("gap change, silicon rotor 30 mm wide vs housing (um)"); ax.set_title("Rotor-gap shift by place"); ax.legend(fontsize=7); ax.invert_yaxis(); save("k8_mismatch.png")
print("ok")
