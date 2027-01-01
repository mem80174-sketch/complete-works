import json,os,matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
H=os.path.dirname(os.path.abspath(__file__)); R=os.path.join(H,"..","results"); F=os.path.join(H,"..","figs"); V=os.path.join(R,"variants")
d=json.load(open(os.path.join(R,"base_cells.json"))); br=json.load(open(os.path.join(R,"board_tray_rack.json")))
ks=list(d["cells"]); lab=[k.replace("Hyperscale","Hyp").replace("Datacentre","DC").replace("Workstation","WS").replace("|"," ") for k in ks]
std=[d["cells"][k]["std_base_same_towers"]["P"] for k in ks]; v5=[d["cells"][k]["v5_recheck"]["P"] for k in ks]; v6=[d["cells"][k]["v6"]["P"]["delivered_TBs"] for k in ks]
fig,ax=plt.subplots(figsize=(11,5)); x=np.arange(len(ks)); w=0.27
ax.bar(x-w,std,w,label="Same towers on standard CoWoS-class base (electrical, 2 mm reach)")
ax.bar(x,v5,w,label="gpu-v5 package (base assumed, rechecked)")
ax.bar(x+w,v6,w,label="base-v6 preferred (glass core, short/long paths every lane + in tiles, latch hub)")
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(lab,rotation=35,ha="right",fontsize=8); ax.set_ylabel("Package memory TB/s, Private line (log)")
ax.axhline(19.2,color="k",ls="--",lw=0.8); ax.text(len(ks)-0.5,21,"Rubin HBM4 19.2 TB/s",ha="right",fontsize=8)
ax.set_title("Base-v6 (choices pass): what the base lets the package deliver (estimates, not measured)"); ax.legend(fontsize=8); fig.tight_layout()
fig.savefig(os.path.join(F,"figB1-base-package-TBs.png"),dpi=150)
L=d["link"]
items=[("HBM IO + interposer (electrical)",1.2),("UCIe-A measured on CoWoS",0.29),("Lightmatter Passage (incl. laser)",2.3),("Celestial AI Photonic Fabric",3.1),
       ("project base hop, today (est.)",L["today"]["total"]),("project base hop, ceiling (est.)",L["ceiling"]["total"]),
       ("CPO network link per useful bit (40 % util.)",5.6/0.4),("project gated fibre link per useful bit (est.)",1.0+0.1*1.0*0.6/0.4)]
fig,ax=plt.subplots(figsize=(9,4.5)); ax.barh([i[0] for i in items],[i[1] for i in items],color=["grey"]*4+["tab:green"]*2+["grey","tab:green"])
for i,(n,v) in enumerate(items): ax.text(v,i," %.2f"%v,va="center",fontsize=8)
ax.set_xscale("log"); ax.set_xlabel("pJ per bit (log). Grey = published; green = the methods, estimate"); ax.invert_yaxis()
ax.set_title("Energy per bit: base hop (preferred embodiment) and board/rack links"); fig.tight_layout(); fig.savefig(os.path.join(F,"figB2-energy-per-bit.png"),dpi=150)
# B3: base embodiments
names=[("pref","Glass core + light tiles (preferred)"),("base_B1","One large silicon light interposer"),("base_B0opt","CoWoS-L + light bridges")]
fig,ax=plt.subplots(figsize=(11,5)); w=0.2
ax.bar(x-1.5*w,std,w,label="Standard base, electrical (reference)",color="grey")
for i,(n,l) in enumerate(names):
    dd=d if n=="pref" else json.load(open(os.path.join(V,n+".json")))
    ax.bar(x+(i-0.5)*w,[dd["cells"][k]["v6"]["P"]["delivered_TBs"] for k in ks],w,label=l)
ax.set_yscale("log"); ax.set_xticks(x); ax.set_xticklabels(lab,rotation=35,ha="right",fontsize=8); ax.set_ylabel("Package memory TB/s, Private (log)")
ax.set_title("Choice 1: the three base embodiments (estimates; parameters per base are assumptions)"); ax.legend(fontsize=8); fig.tight_layout()
fig.savefig(os.path.join(F,"figB3-base-embodiments.png"),dpi=150)
# B4: rack lever ladder (unfloored TB/s per kW) for each rack cell
rk=[k for k in br if k!="light_reliability" and "rack" in br[k]]
fig,ax=plt.subplots(figsize=(11,5))
for k in rk:
    h=br[k]["rack"]["loop"]; ax.plot(range(len(h)),[s[2] for s in h],marker="o",label=k.replace("|"," "))
steps=["S0","+800 V","+base IVR","+gated fibre links","+tray laser\n+shelf backup","+L1 coolant\n/power","+L2 storage\n/grid","+L3 light routing\n/job placement"]
ax.set_xticks(range(len(steps))); ax.set_xticklabels(steps,fontsize=7); ax.set_ylabel("Rack memory TB/s per kW (unfloored)")
ax.axhline(1400/227,color="k",ls="--",lw=0.8); ax.text(0,1400/227*1.05,"Vera Rubin NVL72 6.2",fontsize=8)
ax.set_yscale("log"); ax.set_title("Choices 4-6 at rack level: preferred levers added in order (A: assumptions, see BASE-v6.md)"); ax.legend(fontsize=7,ncol=2); fig.tight_layout()
fig.savefig(os.path.join(F,"figB4-rack-levers.png"),dpi=150)
print("ok")
# B5: combination tiers (only if the tiers pass has run)
TP=os.path.join(R,"tiers_v6.json"); AR=os.path.join(R,"tiers_all_rows.json")
if os.path.exists(TP) and os.path.exists(AR):
    T=json.load(open(TP)); rows=json.load(open(AR))
    fig,axs=plt.subplots(1,2,figsize=(13,5.2))
    for ax,gen in zip(axs,("Gen-1","Gen-2")):
        sk=[k for k in T["scenarios"] if k.startswith(gen)][0]; sc=T["scenarios"][sk]; best=sc["best"]
        def pf(r): return (r["pkg_gm"]/best["pkg_gm"]*r["rack_unfl_gm"]/best["rack_unfl_gm"])**0.5*100
        ok14=lambda r: r["base"]!="B1" and r["light"]!="tray" and r["order_ok"] and r["min_yield"]>=0.5
        G=[r for r in rows if r["gen"]==gen]
        feas=[r for r in G if ok14(r) and r["latch"]=="hub"]; lim=[r for r in G if ok14(r) and r["latch"]!="hub"]; inf=[r for r in G if not ok14(r)]
        ax.scatter([r["cost_per_TBs_gm"] for r in inf],[pf(r) for r in inf],s=8,c="lightgrey",label="claimed only / not a product tier (large Si base, tray-only light, C<M<P fail or yield < 50 %)")
        ax.scatter([r["cost_per_TBs_gm"] for r in lim],[pf(r) for r in lim],s=14,facecolors="none",edgecolors="tab:orange",linewidths=0.6,label="droop at 3 % limit, no guard band (cheapest tier only)")
        ax.scatter([r["cost_per_TBs_gm"] for r in feas],[pf(r) for r in feas],s=10,c=[r["months"] for r in feas],cmap="viridis",label="feasible for every tier (colour = months to make)")
        L=sc["ladder"]
        for i,r in enumerate(L):
            nm="BEST-IN-SLOT" if i==len(L)-1 else ("CHEAPEST/FASTEST" if i==0 else f"In-between {i}")
            ax.scatter([r["cost_per_TBs_gm"]],[pf(r)],s=120,facecolors="none",edgecolors="red",linewidths=2)
            ax.annotate(f"{nm}\n{r['months']} mo",(r["cost_per_TBs_gm"],pf(r)),textcoords="offset points",xytext=(8,-4 if i%2 else 6),fontsize=8,color="red")
        ax.set_xscale("log"); ax.set_xlabel("Relative cost per TB/s (assumption-driven index, log)"); ax.set_ylabel("Performance, % of best-in-slot (package TB/s x rack TB/s per kW)")
        ax.set_title(f"{gen}: 486 combinations, tiers in red"); ax.grid(alpha=0.3)
    axs[0].legend(fontsize=7,loc="lower left"); fig.suptitle("Combination tiers (3 % link-protection derate applied; estimates, not measured)",fontsize=10); fig.tight_layout()
    fig.savefig(os.path.join(F,"figB5-combination-tiers.png"),dpi=150); print("figB5 ok")
