#!/usr/bin/env python3
"""Charts for the redo report. Reads results/*.json only."""
import json, os
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent; C=OUT/"charts"; C.mkdir(exist_ok=True)
R=lambda n: json.load(open(OUT/f"results/{n}.json"))
M=R("media"); S=R("media_stack"); G=R("gaps"); RK=R("media_rank")
plt.rcParams.update({"font.size":8,"axes.spines.top":False,"axes.spines.right":False})
# 8: TIM resistance vs filler size
fig,ax=plt.subplots(figsize=(7,3.4))
for name,v in M["tim_size_curves"].items():
    ax.plot([p["d"] for p in v["curve"]],[p["R"] for p in v["curve"]],marker="o",ms=3,label=name)
ax.axhline(4,color="k",ls="--",lw=0.7); ax.text(0.06,4.3,"saved liquid-metal value 4",fontsize=7)
ax.set_xscale("log"); ax.set_yscale("log"); ax.set_xlabel("Filler size, um"); ax.set_ylabel("Top-path resistance, mm2K/W (lower is better)")
ax.set_title("Chart 8. Filler size: best near 1 to 3 um, then the layer gets thick; the floor is contact, not the paste"); ax.legend(fontsize=6)
fig.tight_layout(); fig.savefig(C/"c8_tim_size.png",dpi=130); plt.close(fig)
# 9: heat per tower by class
cls=[(k,v,"saved") for k,v in S["saved"].items()]+[(c["name"].split(" (")[0],c["W"],"derived" if c["valid"] else "invalid") for c in S["classes"]]
fig,ax=plt.subplots(figsize=(10,3.8)); colr={"saved":"#7a9cc6","derived":"#3a7d5c","invalid":"#c44"}
ax.bar(range(len(cls)),[w if k!="invalid" else max(w,60) for _,w,k in cls],color=[colr[k] for *_,k in cls]); ax.set_xticks(range(len(cls)))
ax.set_xticklabels([n for n,_,_ in cls],rotation=60,ha="right",fontsize=6.5); ax.set_ylabel("Heat one tower can shed, W (model)"); ax.set_yscale("log")
ax.set_title("Chart 9. Cooling classes: saved (blue), built from named media (green), shown but invalid by the vapour-flow cap (red)")
fig.tight_layout(); fig.savefig(C/"c9_classes.png",dpi=130); plt.close(fig)
# 10: heat stores
st=[x for x in M["store"] if x["win"]=="inpkg" and x["kind"]=="pure"]; st=sorted(st,key=lambda x:-x["E"])[:14]
fig,ax=plt.subplots(1,2,figsize=(10,3.4)); ax[0].barh([x["id"] for x in st][::-1],[x["E"] for x in st][::-1],color="#b08a4a"); ax[0].set_xlabel("Stored energy over the package window, J/cm3"); ax[0].set_title("Chart 10a. Heat stores (pure)")
hh=sorted(M["heater"],key=lambda x:-x["Whkg"])[:10]; ax[1].barh([x["id"] for x in hh][::-1],[x["Whkg"] for x in hh][::-1],color="#7a9cc6"); ax[1].set_xlabel("Heater, Wh/kg"); ax[1].set_title("Chart 10b. Heat-on-demand")
fig.tight_layout(); fig.savefig(C/"c10_stores.png",dpi=130); plt.close(fig)
# 11: Moon / Mars radiator
mr=G["X04_moon_radiator"]; rows=[x for x in mr if x["geom"].startswith("horizontal")]
fig,ax=plt.subplots(1,2,figsize=(10,3.4))
for surf,ph,c in (("clean OSR","noon","#3a7d5c"),("dust-coated","noon","#c44"),("clean OSR","night","#555")):
    rr=[x for x in rows if x["surface"]==surf and x["phase"]==ph]; ax[0].plot([x["T_loop_C"] for x in rr],[x["q_W_m2"] for x in rr],marker="o",label=f"{surf}, {ph}",color=c)
ax[0].set_xlabel("Radiator temperature, C"); ax[0].set_ylabel("Heat out, W/m2"); ax[0].set_title("Chart 11a. Moon equator radiator (horizontal)"); ax[0].legend(fontsize=6)
mp=G["X04_moon_pole"]; ax[1].bar([str(x["radiator_C"]) for x in mp],[x["q_W_m2_two_sided"] for x in mp],color="#6a6"); ax[1].set_yscale("log"); ax[1].set_xlabel("Radiator temperature, C"); ax[1].set_title("Chart 11b. Moon pole, two-sided: cold radiators barely shed heat")
fig.tight_layout(); fig.savefig(C/"c11_moon.png",dpi=130); plt.close(fig)
# 12: deep sea wall, Miles g, filter days
fig,ax=plt.subplots(1,3,figsize=(11,3.2))
d=G["X03_deep"]; ax[0].plot([x["depth_m"]/1000 for x in d],[x["sealed_cyl_wall_mm_steel"] for x in d],marker="o",label="sealed steel cylinder"); ax[0].set_yscale("log"); ax[0].set_xlabel("Depth, km"); ax[0].set_ylabel("Wall, mm"); ax[0].set_title("12a. Deep sea wall"); ax[0].legend(fontsize=6)
ms=G["X06_miles"]; meds=sorted({x["medium"] for x in ms})
for m in meds:
    rr=[x for x in ms if x["medium"]==m]; ax[1].plot([x["fn"] for x in rr],[x["disp_3sigma_um"] for x in rr],marker="o",ms=3,label=m)
ax[1].axhline(G["X06_steinberg_limit_um"],color="k",ls="--",lw=0.7); ax[1].set_xscale("log"); ax[1].set_xlabel("Natural frequency, Hz"); ax[1].set_ylabel("3-sigma displacement, um"); ax[1].set_title("12b. Vibration vs limit"); ax[1].legend(fontsize=5.5)
fl=G["X02_filter"]; ax[2].bar([x["env"] for x in fl],[x["days_to_full"] for x in fl],color="#b08a4a"); ax[2].set_yscale("log"); ax[2].set_ylabel("Days until filter is full"); ax[2].set_title("12c. Dust")
plt.setp(ax[2].get_xticklabels(),rotation=30,fontsize=6)
fig.tight_layout(); fig.savefig(C/"c12_gaps.png",dpi=130); plt.close(fig)
# 13: P-line TB/s by class (stage 1)
P=R("pkg_stage1"); best={}
for x in P:
    if x.get("feasible") and x.get("P"):
        k=(x["key"],x["cool"])
        if k not in best or x["P"]["TBs"]>best[k]["P"]["TBs"]: best[k]=x
keys=[k for k in ["Gen-1|today","Gen-1|near","Gen-1|ceiling","Gen-2|near","Gen-2|ceiling","Gen-2.5 (A)","Gen-3 low (A)","Gen-3 mid (A)","Gen-3 high (A)","Gen-4 low (A)","Gen-4 high (A)"] if any(kk[0]==k for kk in best)]
fig,ax=plt.subplots(figsize=(10,3.8)); cl_order=["C1","MA","C4","MB","C5","C6a","C6b","C7","MC-r","MC-p","MC-a"]
w=0.8/len(cl_order)
import itertools
cmap=plt.get_cmap("tab20")
for j,c in enumerate(cl_order):
    ys=[best[(k,c)]["P"]["TBs"] if (k,c) in best else 0 for k in keys]
    if any(ys): ax.bar([i+j*w for i in range(len(keys))],ys,w,label=c,color=cmap(j))
ax.set_xticks([i+0.4 for i in range(len(keys))]); ax.set_xticklabels(keys,rotation=25,ha="right",fontsize=7); ax.set_yscale("log"); ax.set_ylabel("P line, TB/s (best shape, inlet 30 C)"); ax.legend(fontsize=6,ncol=6); ax.set_title("Chart 13. Package speed by cooling class: media raise the heat ceiling and density")
fig.tight_layout(); fig.savefig(C/"c13_classes_pline.png",dpi=130); plt.close(fig)
print("charts ok")
