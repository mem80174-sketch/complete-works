#!/usr/bin/env python3
"""Charts for the full report. Reads results/*.json only."""
import json, math, os
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent; C=OUT/"charts"; C.mkdir(exist_ok=True)
P1=json.load(open(OUT/"results/space_sims_part1.json")); P2=json.load(open(OUT/"results/space_sims_part2.json")); P3=json.load(open(OUT/"results/space_sims_part3.json"))
P4=json.load(open(OUT/"results/space_sims_part4.json")) if (OUT/"results/space_sims_part4.json").exists() else None
col={"C":"#7a9cc6","M":"#b08a4a","P":"#3a7d5c"}
plt.rcParams.update({"font.size":8,"axes.spines.top":False,"axes.spines.right":False})
# 1 endpoint area waste per config
led=P1["B_endpoint_ledger"]; labs=[f'{l["key"].split("|")[0][4:]}{l["key"].split("|")[1][0]}-{l["key"].split("|")[2].split()[0]}{l["line"]}' for l in led]
fig,ax=plt.subplots(figsize=(10,3.6)); ax.bar(range(len(led)),[l["waste_pct"] for l in led],color=[col[l["line"]] for l in led])
ax.axhline(0,color="k",lw=0.6); ax.set_xticks(range(len(led))); ax.set_xticklabels(labs,rotation=90,fontsize=5.5)
ax.set_ylabel("Endpoint area left over, % of allocated (below 0 = too small)"); ax.set_title("Chart 1. Endpoint area ledger, 36 saved builds (blue C, gold M, green P)")
fig.tight_layout(); fig.savefig(C/"c1_endpoint_waste.png",dpi=130); plt.close(fig)
# 2 latch placement P line + gains from re-size
rows=[r for r in P1["L_place_saved"]["rows"] if r["line"]=="P"]
fig,ax=plt.subplots(1,2,figsize=(10,3.4))
ax[0].bar(range(len(rows)),[r["both_pct"] for r in rows],color="#a44"); ax[0].set_xticks(range(len(rows))); ax[0].set_xticklabels([r["cell"].replace("|"," ").replace("Hyperscale","Hyp").replace("Workstation","Wks").replace("Datacentre","DC") for r in rows],rotation=90,fontsize=5.5)
ax[0].set_ylabel("Two-ends latch vs receiving-end + hub, TB/s %"); ax[0].set_title("Chart 2a. Two latches per lane (P line)")
rz=[r for r in P1["B_resize"] if r["gain_pct"]>0.05]
ax[1].bar(range(len(rz)),[r["gain_pct"] for r in rz],color=[col[r["line"]] for r in rz]); ax[1].set_xticks(range(len(rz))); ax[1].set_xticklabels([f'{r["key"].split("|")[0]} {r["key"].split("|")[1]} {r["key"].split("|")[2].split()[0]} {r["line"]}' for r in rz],rotation=60,ha="right",fontsize=6)
ax[1].set_ylabel("TB/s gain, %"); ax[1].set_title("Chart 2b. Gain if each line gets its own endpoint area")
fig.tight_layout(); fig.savefig(C/"c2_latch_and_resize.png",dpi=130); plt.close(fig)
# 3 environment heat map (P line, TB/s vs baseline) three horizons
envs=list(P2["env"]["Gen-2|ceiling"]["P"].keys()); hz=["Gen-1|today","Gen-2|near","Gen-2|ceiling"]
fig,axs=plt.subplots(1,3,figsize=(11,3.8),sharey=True)
for a,h in zip(axs,hz):
    for L,off in (("C",-0.27),("M",0),("P",0.27)):
        base=P2["env"][h][L][envs[0]]["TBs"]
        v=[P2["env"][h][L][e]["TBs"]/base*100 for e in envs]
        a.barh([i+off for i in range(len(envs))],v,height=0.26,color=col[L],label=L)
    a.axvline(100,color="k",lw=0.6); a.set_title(h); a.set_xlabel("TB/s, % of baseline data centre")
axs[0].set_yticks(range(len(envs))); axs[0].set_yticklabels([e[:34] for e in envs],fontsize=6); axs[0].invert_yaxis(); axs[0].legend(fontsize=6)
fig.suptitle("Chart 3. Every climate and space, C / M / P, three horizons (all 36 rows feasible)",fontsize=9); fig.tight_layout(); fig.savefig(C/"c3_climates.png",dpi=130); plt.close(fig)
# 4 ladder
fig,ax=plt.subplots(1,2,figsize=(10,3.6),sharey=True)
for a,gen in zip(ax,("Gen-1","Gen-2")):
    xs=sorted([x for x in P3["table"] if x["gen"]==gen and x["line"]=="P"],key=lambda z:z["TBs"])
    a.semilogy(range(len(xs)),[x["TBs"] for x in xs],"o-",color=col["P"])
    for i,x in enumerate(xs): a.annotate(f'{x["level"][0]}-{x["tier"].split()[0]}',(i,x["TBs"]),fontsize=5.5,rotation=40,xytext=(2,4),textcoords="offset points")
    gp=[g for g in P3["ladder_gaps"] if g["gen"]==gen and g["line"]=="P"][0]; a.set_title(f"{gen} Private ladder; biggest step {gp['ratio']}x ({gp['lo']} to {gp['hi']})",fontsize=7)
    a.set_xlabel("ladder slots (V Value, M Middle, B Best; T1 to T4)")
ax[0].set_ylabel("package TB/s (log)"); fig.suptitle("Chart 4. Tier ladder and where it jumps",fontsize=9); fig.tight_layout(); fig.savefig(C/"c4_ladder.png",dpi=130); plt.close(fig)
# 5 gating group
gg=P1["L_gating_group"]
fig,ax=plt.subplots(figsize=(6,3.2)); 
for tr,ls in (("bursty","-"),("iid","--")):
    for cg,cc in ((0.01,"#3a7d5c"),(0.03,"#b08a4a"),(0.10,"#a44")):
        xs=[0.1,0.25,0.5]; ys=[[g for g in gg if g["traffic"]==tr and g["activity"]==a and g["gate_cost_frac"]==cg][0]["power_one_gate_per_lane"] for a in xs]
        ax.plot([100*a for a in xs],ys,ls,color=cc,label=f"{tr}, gate cost {int(cg*100)}%")
ax.set_xlabel("Data-change activity, %"); ax.set_ylabel("Laser power, 1 = no gating"); ax.legend(fontsize=5.5); ax.set_title("Chart 5. One gate per lane: power vs activity (math, A)",fontsize=8)
fig.tight_layout(); fig.savefig(C/"c5_gating.png",dpi=130); plt.close(fig)
# 6 shapes + core sweep
if P4:
    s=P4["shapes"]["Gen-2|ceiling"]; geo={}
    import sys
    sh=P1["G_shapes"]
    pts=[]
    names={"square":"square","rect4":"rect4","rect8":"rect8","hollow_rect4_c20":"hollow c20","hollow_rect4_c30":"hollow c30","golden_1.618":"golden","golden_2.618":"golden²","egg_2:1":"egg 2:1","egg_1.3:1":"egg 1.3","hexagon":"hexagon","circle":"circle","slot_hollow_12.8x11":"slot-fill hollow"}
    outer={"square":121,"rect4":121,"rect8":121,"hollow_rect4_c20":151.2,"hollow_rect4_c30":172.9,"golden_1.618":121,"golden_2.618":121,"egg_2:1":121,"egg_1.3:1":121,"hexagon":121,"circle":121,"slot_hollow_12.8x11":140.8}
    fig,ax=plt.subplots(figsize=(7,3.8))
    for k,n in names.items():
        if s.get(k): ax.scatter(outer[k],s[k]["P"]["TBs"],color=col["P"]); ax.annotate(n,(outer[k],s[k]["P"]["TBs"]),fontsize=6,xytext=(3,3),textcoords="offset points")
    ax.axvline(140.8,color="#a44",lw=0.7,ls="--"); ax.text(141,ax.get_ylim()[0],"HBM4-class slot 140.8 mm2",fontsize=6,color="#a44")
    ax.set_xlabel("outer footprint of one column, mm2"); ax.set_ylabel("Gen-2 ceiling package TB/s (P)"); ax.set_title("Chart 6. Tower shape: speed vs footprint (model)",fontsize=9)
    fig.tight_layout(); fig.savefig(C/"c6_shapes.png",dpi=130); plt.close(fig)
    sw=[(x["core"],P4["shapes"]["Gen-2|ceiling"].get(x["name"]),x["outer_mm2"]) for x in P4["sweep"]]
    fig,ax=plt.subplots(figsize=(6,3.4)); xs=[a for a,b,c in sw if b]; ys=[b["P"]["TBs"] for a,b,c in sw if b]
    ax.plot([100*x for x in xs],ys,"o-",color=col["P"]); ax.set_xlabel("hollow core, % of outer area (121 mm2 silicon kept)"); ax.set_ylabel("Gen-2 ceiling package TB/s (P)"); ax.set_title("Chart 7. How big should the hollow core be? (model, 4:1 outer)",fontsize=8)
    fig.tight_layout(); fig.savefig(C/"c7_core.png",dpi=130); plt.close(fig)
print("charts ok",sorted(os.listdir(C)))
