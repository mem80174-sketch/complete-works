import json, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); O=json.load(open(HERE+"/results/rb_summary.json"))
T=O["tiers"]; DS=O["DS"]; lab=[f"{t['gen'].replace('Gen-','G')}\n{t['tier'].replace('Datacentre','DC').replace('Hyperscale','').replace('Workstation','WS')}" for t in T]
x=np.arange(len(T)); w=0.16
fig,ax=plt.subplots(figsize=(13,5))
def g(k): return [t[k] if t.get(k) else 0 for t in T]
for i,(k,l,c) in enumerate((("paper","paper","#555"),("worst","worst","#c0392b"),("mid","normal","#e5a50a"),("best","best","#2e8b57"),("ceiling","model ceiling","#2c6fbb"))):
    ax.bar(x+(i-2)*w,g(k),w,label=l,color=c)
ax.axhline(1,color="k",ls="--",lw=1); ax.axhline(3,color="#999",ls=":",lw=1); ax.text(len(T)-0.5,3.2,"3x line (my 'vastly' test)",ha="right",fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(lab,fontsize=6.5); ax.set_ylabel("x NVL72 datasheet per kW (6.17 TB/s per kW = 1.0)")
ax.set_title("Chart R1. The saved designs by tier: paper, worst, normal, best, and the model ceiling (a limit, not a design)",fontsize=9); ax.legend(fontsize=7)
plt.tight_layout; plt.savefig(HERE+"/charts/r1_tiers.png",dpi=130); plt.close
fig,ax=plt.subplots(figsize=(13,4.2))
a=[t["bb_mid"] or 0 for t in T]; b=[t["mid"] for t in T]; c=[t["ceiling"] or 0 for t in T]
ax.bar(x-0.2,b,0.2,label="normal",color="#e5a50a"); ax.bar(x,a,0.2,label="normal with the counters",color="#8e6bbf"); ax.bar(x+0.2,c,0.2,label="model ceiling",color="#2c6fbb")
for i,t in enumerate(T):
    if t.get("bbmid_pct_of_ceiling"): ax.text(i,max(a[i],b[i])+0.2,f"{t['bbmid_pct_of_ceiling']}%",ha="center",fontsize=6)
ax.set_xticks(x); ax.set_xticklabels(lab,fontsize=6.5); ax.set_ylabel("x NVL72 datasheet per kW")
ax.set_title("Chart R2. Gap to the model ceiling per tier (label = normal with the counters as % of ceiling)",fontsize=9); ax.legend(fontsize=7)
plt.tight_layout; plt.savefig(HERE+"/charts/r2_gap.png",dpi=130); plt.close
print("charts ok")
