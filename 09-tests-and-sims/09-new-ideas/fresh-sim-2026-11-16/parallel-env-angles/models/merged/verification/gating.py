#!/usr/bin/env python3
"""Section 23.15: laser gating coordinated with the top latch (the idea). Engineering estimates; gating hardware = implementation options.
Assumptions (flagged): electrical laser power split 35 % shared comb / 65 % per-lane SOA boosters; SOA gate ~1 ns -> 32-bit gate windows at 16-18 Gb/s;
whole-comb gating only in stack-idle periods >=100 us, ~5 us wake/settle (5 % loss of idle time); bursty traffic: stack-idle fraction = 0.5*(1-a);
lit duty inside on-time = min(1, 1.15*a/(1-I)) (15 % guard/burst overhead). Random (iid) traffic: no stack idle, window duty = 1-(1-a)^32."""
import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
COMB, SOA, N, GUARD, IDLE_K, WAKE = 0.35, 0.65, 32, 1.15, 0.5, 0.95
fam=json.load(open("rebalance_results.json"))["family"]
def save_frac(a, traffic):
    if traffic=="iid": I=0.0; duty=1-(1-a)**N
    else: I=IDLE_K*(1-a)*WAKE; duty=min(1.0, GUARD*a/(1-I)) if I<1 else 0
    laser_kept = (1-I)*(COMB + SOA*duty)       # fraction of laser electrical power still drawn
    light_kept = (1-I)*duty                    # fraction of light still entering the stack
    return 1-laser_kept, 1-light_kept
OPT_IN_FRAC = 10**(-0.7)*0.15                  # in-stack light per W electrical laser (opt_in = opt_W*10^-0.7, laser_W = opt_W/0.15)
out={"assumptions":__doc__,"rows":{}}
for k,x in fam.items():
    g,t,i=k.split("|"); L=float(x["laser_W"]); P=float(x["package"]); S=float(x["instack"])
    r={"model":f'{g} {t}-{x["bits"]} ({x["tier"]}, {x["combo"]})',"package_W":P,"laser_W":L,"instack_W":S}
    for a in (0.10,0.25,0.50,1.00):
        for tr in ("bursty","iid"):
            sl,sh=save_frac(a,tr); dL=L*sl; dS=L*OPT_IN_FRAC*sh
            r[f"{int(a*100)}%|{tr}"]=dict(laser_saved_W=round(dL,1),package_after_W=round(P-dL-dS,1),pct_package=round(100*(dL+dS)/P,1),instack_saved_W=round(dS,2),instack_after_W=round(S-dS,1))
    out["rows"][k]=r
json.dump(out,open("gating_results.json","w"),indent=1)
top=[k for k in fam if k.endswith("|3")]
for k in top:
    r=out["rows"][k]; print(r["model"],"pkg",r["package_W"],"laser",r["laser_W"],"instack",r["instack_W"])
    for a in ("10%","25%","50%","100%"):
        b=r[f"{a}|bursty"]; c=r[f"{a}|iid"]
        print(f"   {a}: bursty -> pkg {b['package_after_W']} (-{b['pct_package']}%), instack -{b['instack_saved_W']} W | iid -> pkg {c['package_after_W']} (-{c['pct_package']}%)")
# FIG 17
fig,ax=plt.subplots(figsize=(8,4)); acts=[10,25,50,100]
for k,col in zip(top,["#36c","#a44","#3a8","#69c","#c77","#6b9"]):
    r=out["rows"][k]; ax.plot(acts,[r[f"{a}%|bursty"]["package_after_W"] for a in acts],"o-",color=col,label=r["model"].split(" (")[0]+" bursty")
    ax.plot(acts,[r[f"{a}%|iid"]["package_after_W"] for a in acts],"x--",color=col,alpha=0.6)
ax.set_xlabel("Data-change activity (%)"); ax.set_ylabel("Package W per stack incl. laser"); ax.legend(fontsize=6)
ax.set_title("FIG. 17 - Latch-coordinated laser gating: package power vs activity (solid bursty, dashed random); estimate",fontsize=8)
fig.tight_layout(); fig.savefig("../fig17-laser-gating.png",dpi=120)
