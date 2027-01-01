import json, os, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
HERE=os.path.dirname(os.path.abspath(__file__)); CH=os.path.join(HERE,"charts"); S=json.load(open(os.path.join(HERE,"results/der_summary.json"))); C=json.load(open(os.path.join(HERE,"results/der_comp.json")))
SETS=S["today_first"]["order"]; COL={"paper":"#444","worst":"#c0392b","mid":"#e0a800","best":"#2e7d5b"}
def sv(sk,c,key="TBs_per_kW",L="P"):
    p=S["sets"][sk][L]["paper"]; x=S["sets"][sk][L][c]; return np.nan if not p or not x else x[key]/p[key]
# d1: survival per set
fig,ax=plt.subplots(figsize=(11,4.6)); w=0.26; xs=np.arange(len(SETS))
for i,c in enumerate(("worst","mid","best")): ax.bar(xs+(i-1)*w,[100*sv(sk,c) for sk in SETS],w,label={"worst":"worst","mid":"normal / middle","best":"best (over-capped)"}[c],color=COL[c])
ax.axhline(100,color="#444",lw=1,ls="--"); ax.text(len(SETS)-0.5,101,"paper = 100",ha="right",fontsize=8)
ax.set_xticks(xs); ax.set_xticklabels([s.replace(" (A)","*") for s in SETS],rotation=30,ha="right",fontsize=8); ax.set_ylabel("TB/s per kW, percent of paper (the saved classes)")
ax.set_title("Chart D1. Package speed per kW: worst, normal, best vs paper (* = projection)"); ax.legend(fontsize=8); fig.tight_layout; fig.savefig(f"{CH}/d1_survival.png",dpi=130); plt.close
# d2 tornado
fig,axs=plt.subplots(1,3,figsize=(13,4.4),sharex=True)
LAB={"loss_db":"optical loss","wpe":"laser efficiency","Rtop":"top contact","gside":"side wrap","Rif":"bond gap","Rcav":"channel","pump_drop":"pump efficiency","hotspot":"hot spot","inlet":"coolant inlet","E":"DRAM energy","rate":"timing margin","deliver":"post-bond loss","pitch":"pitch tolerance"}
for ax,sk in zip(axs,("Gen-1|today","Gen-1|near","Gen-2|ceiling")):
    rows=S["tornado"][sk]["rows"]; ax.barh([LAB[r["key"]] for r in rows][::-1],[100*(1-r["surv"]) for r in rows][::-1],color="#c0392b"); ax.set_title(sk,fontsize=9); ax.set_xlabel("percent of TB/s per kW lost (that loss alone at its worst)",fontsize=7); ax.tick_params(labelsize=7)
fig.suptitle("Chart D2. Which loss costs the most (one at a time, worst value, others at paper)",fontsize=10); fig.tight_layout; fig.savefig(f"{CH}/d2_tornado.png",dpi=130); plt.close
# d3 MC spread
fig,ax=plt.subplots(figsize=(11,4.6)); ys=[]; 
for i,sk in enumerate(SETS):
    m=S["sets"][sk].get("mc"); p=S["sets"][sk]["P"]["paper"]
    if not m or not p: continue
    lo,md,hi=[100*v/p["TBs_per_kW"] for v in m["perkW"]]; ax.plot([i,i],[lo,hi],color="#555",lw=6,alpha=.35); ax.plot(i,md,"o",color="#222")
    for c in ("worst","mid","best"):
        v=sv(sk,c)
        if not np.isnan(v): ax.plot(i,100*v,marker={"worst":"v","mid":"s","best":"^"}[c],color=COL[c],ms=7)
ax.axhline(100,color="#444",ls="--",lw=1); ax.set_xticks(range(len(SETS))); ax.set_xticklabels([s.replace(" (A)","*") for s in SETS],rotation=30,ha="right",fontsize=8)
ax.set_ylabel("TB/s per kW, percent of paper"); ax.set_title("Chart D3. Monte Carlo spread (bar = 5th to 95th percentile, dot = median); markers = worst, middle, best corners"); fig.tight_layout; fig.savefig(f"{CH}/d3_mc.png",dpi=130); plt.close
# d4 tiers
fig,ax=plt.subplots(figsize=(11,4.8)); T=S["tiers"]; xs=np.arange(len(T)); w=0.2
ax.bar(xs-1.5*w,[t["paper"] for t in T],w,color=COL["paper"],label="paper")
for i,c in enumerate(("worst","mid","best")): ax.bar(xs+(i-0.5)*w,[t[c] or 0 for t in T],w,color=COL[c],label=c if c!="mid" else "normal / middle")
ax.axhline(S["commercial"]["strongest"]/S["commercial"]["datasheet"],color="#1f4e9c",ls=":",lw=1.4); ax.text(len(T)-0.5,S["commercial"]["strongest"]/S["commercial"]["datasheet"]+0.2,"strongest commercial reading = 1.13",ha="right",fontsize=8,color="#1f4e9c")
ax.axhline(1.0,color="#1f4e9c",ls="--",lw=1); ax.text(len(T)-0.5,1.05,"datasheet NVL72 = 1.0",ha="right",fontsize=8,color="#1f4e9c")
ax.set_xticks(xs); ax.set_xticklabels([f"{t['gen']}\n{t['tier']}" for t in T],rotation=40,ha="right",fontsize=7); ax.set_ylabel("rack x NVL72 per kW (the saved cells)"); ax.set_title("Chart D4. Tier edge: paper vs worst vs normal vs best"); ax.legend(fontsize=8); fig.tight_layout; fig.savefig(f"{CH}/d4_tiers.png",dpi=130); plt.close
# d5 counters
fig,axs=plt.subplots(1,3,figsize=(13,3.8),sharex=True); CL={"lowloss":"low-loss connector (0.35 dB)","contact":"better contact","inlet40":"inlet 40 C","pump":"pump at paper","hot":"hot spot 3%","rate":"timing 0.95","deliver":"post-bond 0.98","E":"DRAM energy x1.10","wpe":"laser eff 0.92","all":"all counters together"}
for ax,sk in zip(axs,("Gen-1|today","Gen-2|near","Gen-2|ceiling")):
    r=S["counters"].get(sk,{}).get("rows",[]); ax.barh([CL[x["key"]] for x in r][::-1],[100*(x["recovered"] or 0) for x in r][::-1],color="#2e7d5b"); ax.set_title(sk,fontsize=9); ax.tick_params(labelsize=7); ax.set_xlabel("percent of the worst-case loss won back by that counter alone",fontsize=7)
fig.suptitle("Chart D5. Counters (each applied alone to the worst case)",fontsize=10); fig.tight_layout; fig.savefig(f"{CH}/d5_counters.png",dpi=130); plt.close
# d6 components
fig,axs=plt.subplots(1,2,figsize=(11,3.8)); rd=C["radiator"]; 
axs[0].bar(["paper","best","normal","worst"],[rd["paper"]["area_m2_per_MW"],rd["best"]["area_m2_per_MW"],rd["mid"]["area_m2_per_MW"],rd["worst"]["area_m2_per_MW"]],color=[COL["paper"],COL["best"],COL["mid"],COL["worst"]]); axs[0].axhline(1605,color="#1f4e9c",ls="--"); axs[0].text(0,1620,"saved plain panel 1,605",fontsize=7,color="#1f4e9c"); axs[0].set_ylabel("radiator area, m2 per MW at 45 C"); axs[0].set_title("Radiator (K29)",fontsize=9)
rows=[r for r in C["spare_lanes"]["rows"] if r["lanes"]==1080]; lab=[f"{int(r['spare']*100)}% spare" for r in rows]; x=np.arange(len(rows))
for i,c in enumerate(("worst","mid","best")): axs[1].bar(x+(i-1)*.26,[100*r[c] for r in rows],.26,color=COL[c],label=c)
axs[1].set_xticks(x); axs[1].set_xticklabels(lab); axs[1].set_ylabel("towers fully repaired, percent"); axs[1].set_title("Spare lanes (K31), 1,080 lanes per tower",fontsize=9); axs[1].legend(fontsize=7)
fig.suptitle("Chart D6. Component rows",fontsize=10); fig.tight_layout; fig.savefig(f"{CH}/d6_components.png",dpi=130); plt.close; print("charts ok")
