import json, numpy as np, matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
m=json.load(open("maxw_results.json")); r=json.load(open("rebalance_results.json"))["family"]
fig,ax=plt.subplots(1,3,figsize=(15,4.8),gridspec_kw=dict(width_ratios=[1.2,1,1]))
col={"C":"#36c","M":"#a44","P":"#3a8"}; i=0; xt=[]; xl=[]
for g in ["today","2035"]:
    for c in ["S3","S5"]:
        for t in "CPM":
            w=int(m[f"{g}|{c}|{t}"]["max"]); ax[0].bar(i,w,color=col[t],hatch="//" if c=="S5" else None)
            ax[0].text(i,w+200,f"{w:,}",ha="center",fontsize=6,rotation=90); xt.append(i); xl.append(f"{g}\n{c} {t}"); i+=1
        i+=0.6
ax[0].set_xticks(xt,xl,fontsize=6); ax[0].axhline(2048,color="k",ls="--",lw=0.8); ax[0].set_ylabel("bits")
ax[0].set_title("(a) Max feasible width (>=15 % margin)",fontsize=9)
tiers=["Standard 1","Standard 2","Standard 3","Premium"]
for k,g in enumerate(["today","2035"]):
    a=ax[k+1]; x=np.arange(4)
    for j,t in enumerate("CMP"):
        rows=[r[f"{g}|{t}|{q}"] for q in range(4)]
        a.bar(x+(j-1)*0.27,[z["TBs"] for z in rows],0.27,color=col[t],label={"C":"Commercial (16 Gb/s)","M":"Military (17, separate app.)","P":"Private (18)"}[t])
        for q,z in enumerate(rows): a.text(q+(j-1)*0.27,z["TBs"]+0.3,f'{z["bits"]:,}\n{z["combo"]}',ha="center",fontsize=5.5)
    a.set_xticks(x,tiers,fontsize=7); a.set_ylabel("TB/s"); a.legend(fontsize=6,loc="upper left")
    a.set_title(f"({'b' if k==0 else 'c'}) {'Gen-1, today DRAM' if k==0 else 'Gen-2, 2035 DRAM'}: C < M < P",fontsize=9)
    a.set_ylim(0,max(r[f"{g}|P|3"]["TBs"],1)*1.25)
fig.suptitle("FIG. 16 - Section 23.14: maximum widths and the tiered family (Commercial < Military < Private); engineering estimate",fontsize=10)
fig.tight_layout(); fig.savefig("chart10_sec23_14_maxwidth.png",dpi=130)
