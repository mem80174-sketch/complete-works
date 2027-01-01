# -*- coding: utf-8 -*-
import json, os, collections
from pathlib import Path
import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
import numpy as np
HERE=Path(__file__).resolve().parent; CH=HERE/"charts"; CH.mkdir(exist_ok=True)
R=lambda n: json.load(open(HERE/f"results/{n}.json"))
MR=R("media_rerun"); PL=R("places_rest"); KG=R("keys_gears"); SC=R("screen"); NM=R("newmedia"); CS=R("clocks_space")
plt.rcParams.update({"font.size":8,"axes.spines.top":False,"axes.spines.right":False})
# 1 boiling fluids and classes
def w(i,mode): return [r["W"] for r in MR["fluids"] if r["id"]==i and r["mode"]==mode][0]
items=[("Near-term passive (MA)",PL["tornado_base"]["MA"],"#7a9cc6"),("Water loop",w("water","1ph"),"#7a9cc6"),("R1224 class boil",w("r1224","2ph-mid"),"#3a7d5c"),("R1234yf boil (mild flam.)",w("r1234yf","2ph-mid"),"#3a7d5c"),("R134a boil (safe)",w("r134a","2ph-mid"),"#3a7d5c"),
       ("Propane boil (flammable)",w("propane","2ph-mid"),"#c44"),("Ammonia boil (toxic)",w("ammonia","2ph-mid"),"#c44")]
fig,ax=plt.subplots(figsize=(8,3.4)); ax.barh([i[0] for i in items],[i[1] for i in items],color=[i[2] for i in items])
for k,i in enumerate(items): ax.text(i[1]+40,k,f"{i[1]:,.0f} W",va="center",fontsize=7)
ax.set_xlabel("Heat one tower can shed, W (model, mid boiling band)"); ax.set_title("Chart 1. A safe fluid (R134a class) matches propane and gets 75 percent of ammonia")
fig.tight_layout(); fig.savefig(CH/"p1_safe_fluid.png",dpi=130); plt.close(fig)
# 2 tornado
T=PL["tornado"]; cls=("MA","MB water","MC R134a-class"); fig,axs=plt.subplots(1,3,figsize=(10,3),sharey=True)
for ax,c in zip(axs,cls):
    rows=[(r["parameter"],r[c]["swing_pct"]) for r in T if r[c]]; rows.sort(key=lambda x:x[1])
    ax.barh([x[0][:30] for x in rows],[x[1] for x in rows],color="#b08a4a"); ax.set_title(c,fontsize=8); ax.set_xlabel("heat swing, percent (2x worse to 2x better)")
fig.suptitle("Chart 2. What moves the tower number most: the lab tests to do first",fontsize=9); fig.tight_layout(); fig.savefig(CH/"p2_tornado.png",dpi=130); plt.close(fig)
# 3 material screen
fig,ax=plt.subplots(figsize=(8,3)); x=np.arange(3); wdt=0.25
for k,(lab,key) in enumerate((("inside tower","INT"),("package","PKG"),("outside","EXT"))):
    c=collections.Counter(r[key] for r in SC); bot=0
    for v,col in (("ok","#3a7d5c"),("cond","#d9b44a"),("excl","#c44")):
        ax.bar(k,c[v],bottom=bot,color=col,label=v if k==0 else None); ax.text(k,bot+c[v]/2,str(c[v]),ha="center",va="center",fontsize=7,color="white"); bot+=c[v]
ax.set_xticks(range(3)); ax.set_xticklabels(["inside tower or cavity","package level","outside, covers, fills"]); ax.set_ylabel("materials (341)"); ax.legend(title="verdict")
ax.set_title("Chart 3. Material screen: ok, conditional, excluded (22 are excluded everywhere)"); fig.tight_layout(); fig.savefig(CH/"p3_screen.png",dpi=130); plt.close(fig)
# 4 new media by family
fam=NM["by_family"]; poss=collections.Counter(c["family"] for c in NM["cands"] if c["patent_screen"]=="possible")
fig,ax=plt.subplots(figsize=(8,3.4)); names=list(fam); ax.barh(names,[fam[n] for n in names],color="#bbb",label="trade-secret recipe"); ax.barh(names,[poss[n] for n in names],color="#3a7d5c",label="possible, for counsel screen")
ax.set_xlabel("candidates"); ax.legend(); ax.set_title("Chart 4. New media: 771 candidates, 152 possible (about 6 ideas)"); fig.tight_layout(); fig.savefig(CH/"p4_newmedia.png",dpi=130); plt.close(fig)
# 5 star sweep and open centre
fig,axs=plt.subplots(1,2,figsize=(10,3.2))
rows=KG["star_pump_vs_N_Zs60_Zp12"]; axs[0].plot([r["N"] for r in rows],[r["pump_per_vol"] for r in rows],marker="o",ms=3); axs[0].set_xlabel("planets N (Zs60, Zp12)"); axs[0].set_ylabel("pump volume per footprint volume"); axs[0].set_title("Sun with N planets: pumping grows with N (max 16)",fontsize=8)
nk=[r for r in KG["open_necklace_by_N"]]; axs[1].plot([r["N"] for r in nk],[r["open_frac"]*100 for r in nk],marker="s",ms=3,color="#b08a4a"); axs[1].set_xlabel("gears in the necklace N (even only)"); axs[1].set_ylabel("open centre, percent of area"); axs[1].set_title("Necklace: open centre grows with N",fontsize=8)
fig.suptitle("Chart 5. Centre gear with radiating gears, and open-centre rings",fontsize=9); fig.tight_layout(); fig.savefig(CH/"p5_gears.png",dpi=130); plt.close(fig)
# 6 carry matrix
cm=KG["carry_matrix"]; names=list(cm["sets"]); M=np.array([[cm["sets"][n][c] for c in cm["carry"]] for n in names])
fig,ax=plt.subplots(figsize=(9,3.8)); im=ax.imshow(M,cmap="YlGn",vmin=0,vmax=1,aspect="auto"); ax.set_xticks(range(6)); ax.set_xticklabels(cm["carry"]); ax.set_yticks(range(len(names))); ax.set_yticklabels([n[:48] for n in names],fontsize=6.5)
for i in range(M.shape[0]):
    for j in range(6): ax.text(j,i,f"{M[i,j]:.1f}",ha="center",va="center",fontsize=6.5)
ax.set_title("Chart 6. What each rotor set carries (0 none, 1 best known; scores are judged from the sims)",fontsize=8); fig.tight_layout(); fig.savefig(CH/"p6_carry.png",dpi=130); plt.close(fig)
# 7 bearings
b=KG["bearing_table"]; fig,axs=plt.subplots(1,2,figsize=(9,3)); lab=[f'{r["ball_mm"]:.0f} mm, {r["load_N"]:.0f} N' for r in b]
axs[0].bar(lab,[r["G_heat_W_per_K"] for r in b],color="#7a9cc6"); axs[0].set_ylabel("heat, W/K"); axs[0].axhline(0.5,color="k",ls="--",lw=0.7); axs[0].text(0,0.52,"a 10 W path at 20 K needs 0.5 W/K",fontsize=6.5)
axs[1].bar(lab,[r["C_pF"] for r in b],color="#b08a4a"); axs[1].set_ylabel("capacitance, pF")
for a in axs: a.tick_params(axis="x",labelrotation=45,labelsize=6.5)
fig.suptitle("Chart 7. Touching bearing: weak heat path, small capacitor (carries RF, not data)",fontsize=9); fig.tight_layout(); fig.savefig(CH/"p7_bearing.png",dpi=130); plt.close(fig)
print(sorted(os.listdir(CH)))
