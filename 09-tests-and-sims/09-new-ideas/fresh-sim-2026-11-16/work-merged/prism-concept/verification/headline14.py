import json, maxw as MW, redesign as R
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt, numpy as np
H={"today":{"S3":{"C":[2048,2560,3072],"P":[1536,2048,2560],"M":[2048,2560]},"S5":{"C":[3584],"P":[3072],"M":[3072,3584]}},
   "2035":{"S3":{"C":[8192,10240,12288,13312],"P":[8192,10240,12288],"M":[8192,10240,12288,12800]},"S5":{"C":[16384],"P":[14336,14848],"M":[14336,15360]}}}
res={}
for g,d in H.items():
    for c,dd in d.items():
        for t,ws in dd.items():
            for w in ws:
                x=MW.ev(t,w,MW.CF[c],MW.E[g],stacks=100); res[f"{g}|{c}|{t}-{w}"]=x
                print(g,c,t,w,x["TBs"],x["instack"],x["ceiling"],x["margin_pct"],x["package"],x["worst_dBm"],x["overall"],x["waveguides_32col"],x["edge_pitch_um"],x["Wcm2"])
json.dump(res,open("headline14_results.json","w"),indent=1)
m=json.load(open("maxw_results.json"))
fig,ax=plt.subplots(figsize=(10,4.5)); labels=[]; i=0
for g in ["today","2035"]:
    for c in ["S3","S5"]:
        for k,t in enumerate("CPM"):
            w=int(m[f"{g}|{c}|{t}"]["max"]); ax.bar(i,w,color={"C":"#36c","P":"#3a8","M":"#a44"}[t],hatch="//" if c=="S5" else None)
            ax.text(i,w+150,f"{w:,}",ha="center",fontsize=7); labels.append(f"{g}\n{c} {t}"); i+=1
        i+=0.5
ax.set_xticks([j for j in np.arange(len(labels))+np.repeat([0,0.5,1,1.5],3)][:len(labels)],labels,fontsize=7)
ax.axhline(2048,color="k",ls="--",lw=0.8); ax.text(0,2300,"HBM4E 2,048 bits",fontsize=7)
ax.set_ylabel("Max feasible width (bits, >=15 % thermal margin)")
ax.set_title("FIG. 16 - Section 23.14 maximum feasible width at full lane rates (C16/P18/M17); engineering estimate")
fig.tight_layout(); fig.savefig("chart10_sec23_14_maxwidth.png",dpi=130)
